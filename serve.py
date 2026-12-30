#!/usr/bin/env python3
"""Lokaler Dev-Server für app/ – lauscht nur auf 127.0.0.1.

    python3 serve.py          # http://127.0.0.1:8000/
    python3 serve.py 8765     # anderer Port
"""

from __future__ import annotations

import argparse
import functools
import http.server
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent / "app"
HOST = "127.0.0.1"

EXTRA_TYPES = {
    ".wasm": "application/wasm",
    ".mjs": "text/javascript",
    ".js": "text/javascript",
    ".json": "application/json",
    ".toml": "application/toml",
    ".py": "text/x-python",
    ".svg": "image/svg+xml",
    ".zip": "application/zip",
}


class Handler(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, **EXTRA_TYPES}

    def end_headers(self) -> None:
        # Kein Caching im Dev-Betrieb, damit Änderungen sofort sichtbar sind.
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()


def main() -> None:
    parser = argparse.ArgumentParser(description="Lokaler Dev-Server (nur 127.0.0.1)")
    parser.add_argument("port", nargs="?", type=int, default=8000)
    args = parser.parse_args()
    handler = functools.partial(Handler, directory=str(APP_DIR))
    with http.server.ThreadingHTTPServer((HOST, args.port), handler) as server:
        print(f"Reflexion 2026 läuft auf http://{HOST}:{args.port}/  (Strg+C beendet)")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
