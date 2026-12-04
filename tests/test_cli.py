import pytest
from click.testing import CliRunner
from PIL import Image

from cli.cli import cli
from mylib.image_processing import CLASS_NAMES


@pytest.fixture
def runner():
    return CliRunner()


@pytest.fixture
def image_path(tmp_path):
    path = tmp_path / "img.jpg"
    Image.new("RGB", (100, 80), color="blue").save(path)
    return path


def test_predict(runner, image_path):
    result = runner.invoke(cli, ["predict", str(image_path)])
    assert result.exit_code == 0
    assert result.output.strip() in CLASS_NAMES


def test_predict_missing_file(runner, tmp_path):
    result = runner.invoke(cli, ["predict", str(tmp_path / "nothing.jpg")])
    assert result.exit_code != 0


def test_predict_invalid_image(runner, tmp_path):
    fake = tmp_path / "fake.jpg"
    fake.write_text("this is not an image")
    result = runner.invoke(cli, ["predict", str(fake)])
    assert result.exit_code != 0
    assert "not a valid image" in result.output


def test_resize_default_output(runner, image_path, tmp_path):
    result = runner.invoke(cli, ["resize", str(image_path), "50", "40"])
    assert result.exit_code == 0
    with Image.open(tmp_path / "img_resized.jpg") as img:
        assert img.size == (50, 40)


def test_resize_custom_output_png(runner, image_path, tmp_path):
    out = tmp_path / "out.png"
    result = runner.invoke(cli, ["resize", str(image_path), "20", "30", "-o", str(out)])
    assert result.exit_code == 0
    with Image.open(out) as img:
        assert img.size == (20, 30)


@pytest.mark.parametrize("width, height", [("0", "10"), ("10", "-1"), ("a", "10")])
def test_resize_invalid_size(runner, image_path, width, height):
    result = runner.invoke(cli, ["resize", str(image_path), width, height])
    assert result.exit_code != 0


def test_grayscale(runner, image_path, tmp_path):
    result = runner.invoke(cli, ["grayscale", str(image_path)])
    assert result.exit_code == 0
    with Image.open(tmp_path / "img_gray.jpg") as img:
        assert img.mode == "L"


def test_grayscale_custom_output(runner, image_path, tmp_path):
    out = tmp_path / "gray.png"
    result = runner.invoke(cli, ["grayscale", str(image_path), "-o", str(out)])
    assert result.exit_code == 0
    assert out.exists()
