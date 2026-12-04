import io

import pytest
from fastapi.testclient import TestClient
from PIL import Image

from api.api import app
from mylib.image_processing import CLASS_NAMES


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def img_bytes():
    img = Image.new("RGB", (100, 80), color="green")
    buffer = io.BytesIO()
    img.save(buffer, format="JPEG")
    buffer.seek(0)
    return buffer


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Welcome" in response.text


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict(client, img_bytes):
    response = client.post(
        "/predict", files={"file": ("test.jpg", img_bytes, "image/jpeg")}
    )
    assert response.status_code == 200
    assert response.json()["class"] in CLASS_NAMES


def test_predict_without_file(client):
    assert client.post("/predict").status_code == 422


def test_predict_invalid_file(client):
    response = client.post(
        "/predict", files={"file": ("fake.jpg", io.BytesIO(b"hello"), "image/jpeg")}
    )
    assert response.status_code == 400


def test_resize(client, img_bytes):
    response = client.post(
        "/resize",
        files={"file": ("test.jpg", img_bytes, "image/jpeg")},
        data={"width": "50", "height": "40"},
    )
    assert response.status_code == 200
    assert response.headers["content-type"] == "image/jpeg"
    assert Image.open(io.BytesIO(response.content)).size == (50, 40)


@pytest.mark.parametrize(
    "data",
    [
        {"width": "abc", "height": "40"},
        {"width": "0", "height": "40"},
        {"width": "-5", "height": "40"},
        {"width": "50"},
        {},
    ],
)
def test_resize_invalid_parameters(client, img_bytes, data):
    response = client.post(
        "/resize",
        files={"file": ("test.jpg", img_bytes, "image/jpeg")},
        data=data,
    )
    assert response.status_code == 422


def test_resize_invalid_file(client):
    response = client.post(
        "/resize",
        files={"file": ("fake.jpg", io.BytesIO(b"hello"), "image/jpeg")},
        data={"width": "50", "height": "40"},
    )
    assert response.status_code == 400


def test_grayscale(client, img_bytes):
    response = client.post(
        "/grayscale", files={"file": ("test.jpg", img_bytes, "image/jpeg")}
    )
    assert response.status_code == 200
    assert Image.open(io.BytesIO(response.content)).mode == "L"
