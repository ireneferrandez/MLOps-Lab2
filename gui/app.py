import os
import gradio as gr
import requests

API_URL = os.environ.get("API_URL", "http://localhost:8000").rstrip("/")


def predict_image(image):
    if image is None:
        return "Sube una imagen primero."
    with open(image, "rb") as f:
        resp = requests.post(
            f"{API_URL}/predict",
            files={"file": ("image.png", f, "image/png")},
            timeout=75,
        )
    resp.raise_for_status()
    data = resp.json()
    return str(data.get("prediction", data))


demo = gr.Interface(
    fn=predict_image,
    inputs=gr.Image(type="filepath", label="Imagen"),
    outputs=gr.Textbox(label="Clase predicha"),
    title="Clasificador de imágenes",
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", "7860")),
    )
