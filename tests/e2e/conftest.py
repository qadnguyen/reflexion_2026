"""Browser-Tests (Playwright). Werden übersprungen, wenn Playwright nicht installiert ist.

Lokal: .venv/bin/python -m playwright install chromium firefox
Browser wählen: REFLEXION_BROWSER=firefox python3 -m pytest tests/e2e
"""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from typing import Iterator

import pytest

sync_api = pytest.importorskip("playwright.sync_api")

ROOT = Path(__file__).resolve().parents[2]


def _free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


@pytest.fixture(scope="session")
def base_url() -> Iterator[str]:
    port = _free_port()
    proc = subprocess.Popen([sys.executable, str(ROOT / "serve.py"), str(port)],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    deadline = time.time() + 10
    while time.time() < deadline:
        try:
            socket.create_connection(("127.0.0.1", port), timeout=0.2).close()
            break
        except OSError:
            time.sleep(0.1)
    yield f"http://127.0.0.1:{port}/"
    proc.terminate()
    proc.wait()


@pytest.fixture(scope="session")
def browser() -> Iterator["sync_api.Browser"]:
    name = os.environ.get("REFLEXION_BROWSER", "chromium")
    with sync_api.sync_playwright() as playwright:
        browser = getattr(playwright, name).launch()
        yield browser
        browser.close()


class PageLog:
    """Sammelt Requests und Konsolenfehler (für CSP- und Fremd-Request-Prüfung)."""

    def __init__(self) -> None:
        self.requests: list[str] = []
        self.errors: list[str] = []


@pytest.fixture()
def page(browser: "sync_api.Browser", base_url: str) -> Iterator[tuple["sync_api.Page", PageLog]]:
    context = browser.new_context(accept_downloads=True)
    page = context.new_page()
    log = PageLog()
    page.on("request", lambda r: log.requests.append(r.url))
    page.on("console", lambda m: log.errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: log.errors.append(str(e)))
    yield page, log
    context.close()
