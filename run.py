#!/usr/bin/env python3
"""Launcher script for the YouTube Downloader application.
Starts the Flask server and opens the web UI in the default browser.
"""

import os
import subprocess
import sys
import threading
import time
import webbrowser


def update_ytdlp(timeout: int = 15) -> bool:
    """Automatically check and upgrade yt-dlp to the latest version on startup."""
    if os.environ.get("SKIP_YTDLP_UPDATE", "").lower() in ("1", "true", "yes"):
        print("Skipping yt-dlp update check (SKIP_YTDLP_UPDATE set).")
        return False

    print("Checking for yt-dlp updates...")
    try:
        res = subprocess.run(
            [sys.executable, "-m", "pip", "install", "--upgrade", "--no-input", "yt-dlp"],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if "Successfully installed" in line:
                    print(f"Updated: {line.strip()}")
                    return True
            print("yt-dlp is up to date.")
            return True
        print(f"yt-dlp update check returned exit code {res.returncode}.")
        return False
    except Exception as e:
        print(f"yt-dlp update check skipped ({e}). Continuing with installed version.")
        return False


def open_browser(port: int):
    """Wait for server to bind then launch browser."""
    time.sleep(1.0)
    webbrowser.open(f"http://127.0.0.1:{port}")


def main():
    update_ytdlp()

    from app import app

    port = int(os.environ.get("PORT", 5050))
    print(f"Starting YouTube Downloader on http://127.0.0.1:{port}")
    print("Press Ctrl+C to stop the server.")

    # Launch browser automatically in a separate thread
    threading.Thread(target=open_browser, args=(port,), daemon=True).start()

    # Run Flask server
    app.run(host="127.0.0.1", port=port, debug=False)


if __name__ == "__main__":
    main()
