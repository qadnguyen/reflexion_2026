"""UX-Screenshots: Laptop 1366x768 + 1920x1080, hell + dunkel.

    .venv/bin/python docs/ux_screenshots/shoot.py [URL]   # Default http://127.0.0.1:8000/
Vorher: python3 serve.py. Sammelt außerdem Konsolenfehler/CSP-Verstöße und fremde Requests.
"""
import sys
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/"
OUT = Path(__file__).resolve().parent
SIZES = {"1366": (1366, 768), "1920": (1920, 1080)}

with sync_playwright() as p:
    browser = p.chromium.launch()
    for scheme in ("light", "dark"):
        for name, (w, h) in SIZES.items():
            ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme=scheme, locale="de-DE")
            page = ctx.new_page()
            problems, foreign = [], set()
            page.on("console", lambda m: problems.append(f"{m.type}: {m.text}") if m.type in ("error", "warning") else None)
            page.on("request", lambda r: foreign.add(r.url) if urlparse(r.url).hostname not in ("127.0.0.1", None) and not r.url.startswith(("data:", "blob:")) else None)
            page.goto(URL, wait_until="networkidle")
            page.wait_for_timeout(1500)
            page.screenshot(path=str(OUT / f"start_{name}_{scheme}.png"))
            page.screenshot(path=str(OUT / f"start_{name}_{scheme}_full.png"), full_page=True)
            print(scheme, name, "console:", problems or "ok", "| fremd:", sorted(foreign) or "keine")
            ctx.close()
    browser.close()
