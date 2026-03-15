from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
GENERATED_IMAGES_DIR = PROJECT_ROOT / "generated_images"
MODELS_DIR = PROJECT_ROOT / "models" / "dreamshaper"

MODEL_FILE = MODELS_DIR / "dreamshaperXL_lightningDPMSDE.safetensors"
