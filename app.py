"""Launch the personal agent with a linked research module."""
import json
import os
import shutil
import sys
import threading
import webbrowser
import urllib.request
from pathlib import Path


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    root = Path(__file__).resolve().parent
    os.chdir(root)
    (root / "data").mkdir(exist_ok=True)
    for name in ("model_config", "lab_config", "personal_config", "intelligence_config"):
        target = root / f"{name}.json"
        if not target.exists():
            shutil.copyfile(root / f"{name}.example.json", target)
    arguments = sys.argv[1:]
    open_browser = "--open" in arguments
    arguments = [arg for arg in arguments if arg != "--open"]
    if "--port" not in arguments:
        arguments.extend(["--port", "9890"])
    port = int(arguments[arguments.index("--port") + 1])
    url = f"http://127.0.0.1:{port}"
    try:
        with urllib.request.urlopen(url + "/api/research/status", timeout=1) as response:
            running = json.loads(response.read())
        if running.get("retrieval_backend") == "BM25 / 中文双字词":
            print(f"Lab Assistant is already running: {url}", flush=True)
            if open_browser:
                webbrowser.open(url)
            return
    except (OSError, ValueError):
        pass
    sys.argv = ["server.py", *arguments]
    if open_browser:
        threading.Timer(1.5, lambda: webbrowser.open(f"http://127.0.0.1:{port}")).start()
    print(f"Lab Assistant: http://127.0.0.1:{port}", flush=True)
    import server
    try:
        server.main()
    finally:
        from research.engine import close_services
        close_services()


if __name__ == "__main__":
    main()
