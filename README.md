# Local AI Workstation + DreamShaper Image Service (fixed)

Architecture:

AI Workstation (Streamlit)
    -> HTTP call
DreamShaper Image Service (FastAPI)

## Ports

- AI Workstation UI: `http://localhost:8501`
- Image Service API: `http://localhost:8502`
- Ollama API: `http://localhost:11434`

## Start

### 1. Install dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Put your DreamShaper model here

```text
models/dreamshaper/dreamshaperXL_v21TurboDPMSDE.safetensors
```

If your filename differs, update:

- `image_service/config.py`

### 3. Start image service

```powershell
uvicorn image_service.app:app --host 127.0.0.1 --port 8502
```

Test:

```text
http://127.0.0.1:8502/health
```

### 4. Start AI workstation

```powershell
streamlit run ai_workstation/app.py
```

Open:

```text
http://localhost:8501
```

## Usage

### Chat
Ask anything normally.

### Image generation
Use prompts like:

- `/image a futuristic neon skyline`
- `generate an image of a robot city`
- `create an image of a sunset over mountains`

Generated images are saved in:

```text
generated_images/
```
