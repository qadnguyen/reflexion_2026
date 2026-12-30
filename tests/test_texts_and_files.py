"""Konsistenz: Texte, Manifest, Pyodide-Hashes, keine verbotenen Muster in app/."""

import importlib.util
import json
import re
from pathlib import Path

from reflexion import texts

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app"


def _load_script(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_all_used_text_keys_exist():
    used = set()
    for path in list((APP / "py").rglob("*.py")) + [APP / "js" / "bridge.js"]:
        used |= set(re.findall(r'\bt(?:ext)?\("([a-z0-9_.]+)"', path.read_text(encoding="utf-8")))
        used |= set(re.findall(r'rich\("([a-z0-9_.]+)"', path.read_text(encoding="utf-8")))
    used |= set(re.findall(r'data-text="([a-z0-9_.]+)"', (APP / "index.html").read_text(encoding="utf-8")))
    used |= {f"nav.state.{s}" for s in ("offen", "begonnen", "fertig")}
    missing = sorted(k for k in used if k not in texts.keys() and "." in k)
    assert missing == []


def test_rich_text_escapes_and_formats():
    html = texts.rich("help.text")
    assert "<strong>" in html
    assert "<script>" not in texts.rich("start.title", name="<script>")


def test_manifest_is_up_to_date():
    build_manifest = _load_script("build_manifest")
    assert (APP / "py" / "manifest.json").read_text(encoding="utf-8") == build_manifest.render()


def test_pyodide_files_match_pinned_hashes():
    fetch_pyodide = _load_script("fetch_pyodide")
    if not (fetch_pyodide.TARGET / "pyodide.mjs").exists():
        import pytest
        pytest.skip("Pyodide nicht vorhanden – scripts/fetch_pyodide.py ausführen")
    assert fetch_pyodide.verify_files(fetch_pyodide.read_target()) == []


def test_no_inline_scripts_styles_or_foreign_urls():
    html = (APP / "index.html").read_text(encoding="utf-8")
    assert "'unsafe-eval'" not in html and "'unsafe-inline'" not in html
    assert not re.search(r"<script(?![^>]*\bsrc=)", html)
    assert not re.search(r"\son[a-z]+=", html)
    assert "style=" not in html
    assert not re.search(r'(src|href)="https?:', html)
    for path in (APP / "py").rglob("*.py"):
        assert "style=" not in path.read_text(encoding="utf-8"), path


def test_texts_file_is_flat_strings():
    data = json.loads((APP / "content" / "texte.json").read_text(encoding="utf-8"))
    assert all(isinstance(v, str) for v in data.values())
