"""Logic of the image processing: (fake) classification and preprocessing."""

import random

from PIL import Image

CLASS_NAMES = ["cat", "dog", "bird", "horse", "fish"]


def _check_image(image: Image.Image) -> None:
    """Raise TypeError if the object is not a PIL image."""
    if not isinstance(image, Image.Image):
        raise TypeError("image must be a PIL.Image.Image")


def predict_class(image: Image.Image, class_names: list[str] | None = None) -> str:
    """Predict the class of an image (in this lab, randomly chosen)."""
    _check_image(image)
    names = CLASS_NAMES if class_names is None else class_names
    if not names:
        raise ValueError("class_names cannot be empty")
    return random.choice(names)


def resize_image(image: Image.Image, width: int, height: int) -> Image.Image:
    """Resize an image to (width, height)."""
    _check_image(image)
    if width <= 0 or height <= 0:
        raise ValueError("width and height must be positive")
    return image.resize((width, height))


def to_grayscale(image: Image.Image) -> Image.Image:
    """Convert an image to grayscale."""
    _check_image(image)
    return image.convert("L")
