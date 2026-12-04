import pytest
from PIL import Image

from mylib.image_processing import (
    CLASS_NAMES,
    predict_class,
    resize_image,
    to_grayscale,
)


@pytest.fixture
def image():
    return Image.new("RGB", (100, 80), color="red")


def test_predict_class_returns_valid_class(image):
    assert predict_class(image) in CLASS_NAMES


def test_predict_class_custom_names(image):
    assert predict_class(image, ["a", "b"]) in ["a", "b"]


def test_predict_class_empty_names(image):
    with pytest.raises(ValueError):
        predict_class(image, [])


def test_predict_class_invalid_type():
    with pytest.raises(TypeError):
        predict_class("not an image")


def test_resize_image(image):
    assert resize_image(image, 50, 40).size == (50, 40)


@pytest.mark.parametrize("width, height", [(0, 10), (10, 0), (-5, 10)])
def test_resize_image_invalid_size(image, width, height):
    with pytest.raises(ValueError):
        resize_image(image, width, height)


def test_resize_image_invalid_type():
    with pytest.raises(TypeError):
        resize_image(None, 10, 10)


def test_to_grayscale(image):
    assert to_grayscale(image).mode == "L"


def test_to_grayscale_invalid_type():
    with pytest.raises(TypeError):
        to_grayscale(123)
