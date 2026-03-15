OLLAMA_API = "http://127.0.0.1:11434/api/generate"
IMAGE_SERVICE_API = "http://127.0.0.1:8502"

AVAILABLE_MODELS = [
    "qwen3-coder:30b",
    "qwen3.5:9b",
    "qwen3:32b",
    "deepseek-r1:32b",
    "gpt-oss:20b",
    "gemma3:1b",
]

MAX_TOKENS = 300
TEMPERATURE = 0.7

DEFAULT_IMAGE_WIDTH = 512
DEFAULT_IMAGE_HEIGHT = 512
DEFAULT_IMAGE_STEPS = 8
DEFAULT_IMAGE_GUIDANCE = 5.0
DEFAULT_IMAGE_COUNT = 1
DEFAULT_IMAGE_NEGATIVE_PROMPT = "blurry, low quality, distorted, deformed, watermark, text"
