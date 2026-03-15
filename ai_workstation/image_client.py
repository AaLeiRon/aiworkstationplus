import requests

try:
    from config import IMAGE_SERVICE_API
except ImportError:
    from ai_workstation.config import IMAGE_SERVICE_API

def generate_image_via_service(
    prompt: str,
    negative_prompt: str,
    width: int,
    height: int,
    steps: int,
    guidance_scale: float,
    count: int,
    seed: int = -1,
) -> dict:
    payload = {
        "prompt": prompt,
        "negative_prompt": negative_prompt,
        "width": width,
        "height": height,
        "steps": steps,
        "guidance_scale": guidance_scale,
        "count": count,
        "seed": seed,
    }
    r = requests.post(f"{IMAGE_SERVICE_API}/generate", json=payload, timeout=3600)
    r.raise_for_status()
    return r.json()
