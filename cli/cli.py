"""Command Line Interface (click) to interact with the image logic."""

from pathlib import Path

import click
from PIL import Image

from mylib.image_processing import predict_class, resize_image, to_grayscale


def load_image(path: str) -> Image.Image:
    """Load an image from disk or raise a click error."""
    try:
        image = Image.open(path)
        image.load()
    except OSError as exc:
        raise click.ClickException(f"'{path}' is not a valid image") from exc
    return image


def save_image(image: Image.Image, path: Path) -> None:
    """Save an image, converting the mode if the format needs it."""
    if path.suffix.lower() in (".jpg", ".jpeg") and image.mode not in ("RGB", "L"):
        image = image.convert("RGB")
    image.save(path)


def default_output(image_path: str, suffix: str) -> Path:
    """Build the default output path next to the input image."""
    path = Path(image_path)
    return path.with_name(f"{path.stem}_{suffix}{path.suffix}")


@click.group()
def cli():
    """Image tools: predict the class, resize and convert to grayscale."""


@cli.command()
@click.argument("image_path", type=click.Path(exists=True, dir_okay=False))
def predict(image_path):
    """Predict the class of IMAGE_PATH."""
    image = load_image(image_path)
    click.echo(predict_class(image))


@cli.command()
@click.argument("image_path", type=click.Path(exists=True, dir_okay=False))
@click.argument("width", type=click.IntRange(min=1))
@click.argument("height", type=click.IntRange(min=1))
@click.option("--output", "-o", type=click.Path(dir_okay=False), help="Output file.")
def resize(image_path, width, height, output):
    """Resize IMAGE_PATH to WIDTH x HEIGHT."""
    image = resize_image(load_image(image_path), width, height)
    out_path = Path(output) if output else default_output(image_path, "resized")
    save_image(image, out_path)
    click.echo(f"Image saved to {out_path} with size {image.size}")


@cli.command()
@click.argument("image_path", type=click.Path(exists=True, dir_okay=False))
@click.option("--output", "-o", type=click.Path(dir_okay=False), help="Output file.")
def grayscale(image_path, output):
    """Convert IMAGE_PATH to grayscale."""
    image = to_grayscale(load_image(image_path))
    out_path = Path(output) if output else default_output(image_path, "gray")
    save_image(image, out_path)
    click.echo(f"Image saved to {out_path}")


if __name__ == "__main__":  # pragma: no cover
    cli()
