from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import List, Tuple
import random

import torch
from diffusers import StableDiffusionXLPipeline

from image_service.config import GENERATED_IMAGES_DIR, MODEL_FILE


def pick_device_and_dtype() -> Tuple[str, torch.dtype]:
    if torch.cuda.is_available():
        return "cuda", torch.float16
    return "cpu", torch.float32


@torch.inference_mode()
def load_pipeline() -> StableDiffusionXLPipeline:
    if not MODEL_FILE.exists():
        raise FileNotFoundError(
            f"DreamShaper checkpoint not found at: {MODEL_FILE}\n"
            "Put your .safetensors file there or update image_service/config.py."
        )

    device, dtype = pick_device_and_dtype()

    pipe = StableDiffusionXLPipeline.from_single_file(
        str(MODEL_FILE),
        torch_dtype=dtype,
        use_safetensors=True,
    )

    pipe.safety_checker = None

    if device == "cuda":
        pipe = pipe.to(device)
    else:
        pipe = pipe.to("cpu")

    try:
        pipe.enable_attention_slicing()
    except Exception:
        pass

    return pipe


def make_generator(seed: int, device: str) -> torch.Generator:
    if seed < 0:
        seed = random.randint(0, 2**31 - 1)
    return torch.Generator(device=device).manual_seed(seed)


def save_images(images, prompt: str) -> List[Path]:
    GENERATED_IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_prompt = "".join(ch for ch in prompt[:40] if ch.isalnum() or ch in (" ", "-", "_")).strip()
    safe_prompt = safe_prompt.replace(" ", "_") or "image"

    saved_paths: List[Path] = []
    for idx, image in enumerate(images, start=1):
        out_path = GENERATED_IMAGES_DIR / f"{stamp}_{safe_prompt}_{idx}.png"
        image.save(out_path)
        saved_paths.append(out_path)
    return saved_paths


def generate(
    pipe: StableDiffusionXLPipeline,
    prompt: str,
    negative_prompt: str,
    width: int,
    height: int,
    steps: int,
    guidance_scale: float,
    count: int,
    seed: int,
):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    generator = make_generator(seed=seed, device=device)

    result = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        width=width,
        height=height,
        num_inference_steps=steps,
        guidance_scale=guidance_scale,
        num_images_per_prompt=count,
        generator=generator,
    )
    paths = save_images(result.images, prompt)
    return result.images, paths
