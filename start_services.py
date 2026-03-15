import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYTHON = sys.executable

def main():
    print("Starting services...\n")

    image_cmd = [
        PYTHON,
        "-m",
        "uvicorn",
        "image_service.app:app",
        "--host",
        "127.0.0.1",
        "--port",
        "8502",
    ]

    workstation_cmd = [
        PYTHON,
        "-m",
        "streamlit",
        "run",
        str(ROOT / "ai_workstation" / "app.py"),
        "--server.port",
        "8501",
    ]

    print("Starting image service (8502)...")
    image_proc = subprocess.Popen(image_cmd, cwd=ROOT)

    time.sleep(3)

    print("Starting AI workstation (8501)...")
    ui_proc = subprocess.Popen(workstation_cmd, cwd=ROOT)

    print("\nServices running:")
    print("AI workstation → http://localhost:8501")
    print("Image service  → http://127.0.0.1:8502\n")
    print("Press CTRL+C to stop everything.\n")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping services...")

        image_proc.terminate()
        ui_proc.terminate()

        image_proc.wait()
        ui_proc.wait()

        print("Services stopped.")

if __name__ == "__main__":
    main()