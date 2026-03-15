from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from image_service.config import GENERATED_IMAGES_DIR
from image_service.generator import generate, load_pipeline

app = FastAPI(title="DreamShaper Image Service")

GENERATED_IMAGES_DIR.mkdir(parents=True, exist_ok=True)
app.mount("/images", StaticFiles(directory=str(GENERATED_IMAGES_DIR)), name="images")


class GenerateRequest(BaseModel):
    prompt: str = Field(..., min_length=1)
    negative_prompt: str = ""
    width: int = 512
    height: int = 512
    steps: int = 8
    guidance_scale: float = 5.0
    count: int = 1
    seed: int = -1


pipeline = None


@app.on_event("startup")
def startup_event():
    global pipeline
    pipeline = load_pipeline()


@app.get("/")
def root():
    return {"service": "dreamshaper-image-service", "status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/generate")
def generate_endpoint(req: GenerateRequest):
    global pipeline
    images, paths = generate(
        pipe=pipeline,
        prompt=req.prompt,
        negative_prompt=req.negative_prompt,
        width=req.width,
        height=req.height,
        steps=req.steps,
        guidance_scale=req.guidance_scale,
        count=req.count,
        seed=req.seed,
    )

    image_urls = [f"http://127.0.0.1:8502/images/{Path(p).name}" for p in paths]
    return {
        "ok": True,
        "prompt": req.prompt,
        "paths": [str(p) for p in paths],
        "image_urls": image_urls,
        "count": len(paths),
    }
