#!/usr/bin/env python3
"""Launch the Flask backend (app.py) and open `test.html` in the browser.

Usage:
    python3 run.py [--port PORT]

This script imports `app.py` and runs the Flask app. It also attempts to
open the browser to `test.html` after the server starts.
"""
import argparse
import os
import subprocess
import time
import webbrowser


def open_browser(url: str) -> None:
    browser_cmd = os.environ.get("BROWSER")
    if browser_cmd:
        try:
            subprocess.Popen([browser_cmd, url])
            return
        except Exception as e:
            print(f"Failed to open with $BROWSER='{browser_cmd}': {e}")
    webbrowser.open(url)


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve the Simple Task/Goal Tracker (Flask)")
    parser.add_argument("--port", "-p", type=int, default=8000, help="Port to serve on (default: 8000)")
    args = parser.parse_args()

    # Ensure we run from project dir
    cwd = os.path.dirname(os.path.abspath(__file__))
    os.chdir(cwd)

    # Import the app dynamically
    try:
        from app import make_app
    except Exception as e:
        print("Failed to import app.py. Have you installed dependencies?", e)
        raise

    app = make_app()

    url = f"http://localhost:{args.port}/test.html"
    print(f"Starting Flask app on port {args.port} — opening {url}")

    # Try to open browser shortly after server starts
    def open_later():
        time.sleep(0.3)
        try:
            open_browser(url)
        except Exception:
            pass

    # Start browser opener
    try:
        import threading

        t = threading.Thread(target=open_later, daemon=True)
        t.start()
    except Exception:
        pass

    app.run(host="0.0.0.0", port=args.port)


if __name__ == "__main__":
    main()
