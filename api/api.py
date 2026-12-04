"""REST API (FastAPI) to classify and preprocess images."""

import io
from pathlib import Path

import uvicorn
from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.responses import HTMLResponse, Response
from fastapi.templating import Jinja2Templates
from PIL import Image

from mylib.image_processing import predict_class, resize_image, to_grayscale

BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")

app = FastAPI(
    title="Image Classifier API",
    description="API to classify and preprocess images using mylib",
    version="1.0.0",
)


async def read_image(file: UploadFile) -> Image.Image:
    """Read an uploaded file as a PIL image or raise HTTP 400."""
    try:
        content = await file.read()
        image = Image.open(io.BytesIO(content))
        image.load()
    except OSError as exc:  # includes UnidentifiedImageError
        raise HTTPException(status_code=400, detail="Invalid image file") from exc
    return image


def image_response(image: Image.Image) -> Response:
    """Encode an image as a JPEG HTTP response."""
    if image.mode not in ("RGB", "L"):
        image = image.convert("RGB")
    buffer = io.BytesIO()
    image.save(buffer, format="JPEG")
    return Response(content=buffer.getvalue(), media_type="image/jpeg")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """Home page of the API."""
    return templates.TemplateResponse(request=request, name="home.html")


@app.get("/health")
def health():
    """Health check: it answers while the API is running."""
    return {"status": "ok"}


@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    """Predict the class of the uploaded image."""
    image = await read_image(file)
    return {"class": predict_class(image)}


@app.post("/resize")
async def resize(
    file: UploadFile = File(...),
    width: int = Form(..., gt=0, le=5000),
    height: int = Form(..., gt=0, le=5000),
):
    """Resize the uploaded image to width x height and return it."""
    image = await read_image(file)
    return image_response(resize_image(image, width, height))


@app.post("/grayscale")
async def grayscale(file: UploadFile = File(...)):
    """Convert the uploaded image to grayscale and return it."""
    image = await read_image(file)
    return image_response(to_grayscale(image))


if __name__ == "__main__":  # pragma: no cover
    uvicorn.run("api.api:app", host="127.0.0.1", port=8000, reload=True)
