import os
import sys
import threading
import time
import webbrowser
import uvicorn

# Ensure bundled root is importable under PyInstaller --onefile
if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
    os.chdir(os.path.dirname(sys.executable))
    if sys._MEIPASS not in sys.path:
        sys.path.insert(0, sys._MEIPASS)

from backend.main import app  # noqa: E402


def _open_browser_when_ready():
    time.sleep(1.5)
    webbrowser.open("http://127.0.0.1:8000")


def main():
    port = int(os.getenv("PORT", "8000"))
    print("==========================================================")
    print("  Nexora POS — Homeopathic Pharmacy & Clinic Edition v2.6 ")
    print("==========================================================")
    print(f"  Local URL   : http://127.0.0.1:{port}")
    print(f"  LAN / Wi-Fi : http://<THIS-PC-IP>:{port} (for Android APK)")
    print("  Keep this window open while using Nexora POS.")
    print("==========================================================")

    threading.Thread(target=_open_browser_when_ready, daemon=True).start()
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")


if __name__ == "__main__":
    main()
