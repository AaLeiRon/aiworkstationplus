import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
python_exe = sys.executable

subprocess.Popen(
    [
        "cmd",
        "/k",
        f'"{python_exe}" -m uvicorn image_service.app:app --host 127.0.0.1 --port 8502'
    ],
    cwd=ROOT,
)

subprocess.Popen(
    [
        "cmd",
        "/k",
        f'"{python_exe}" -m streamlit run "{ROOT / "ai_workstation" / "app.py"}" --server.port 8501'
    ],
    cwd=ROOT,
)