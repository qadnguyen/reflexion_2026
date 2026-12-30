#!/usr/bin/env python3
"""Schreibt app/py/manifest.json: Liste der Dateien, die die JS-Brücke ins Pyodide-Dateisystem lädt.

Nach dem Hinzufügen/Entfernen von Python- oder Datendateien ausführen.
Ein Test (tests/test_manifest.py) prüft, dass das Manifest aktuell ist.
"""

from __future__ import annotations

import json
from pathlib import Path

APP = Path(__file__).resolve().parent.parent / "app"
PATTERNS = ("py/reflexion/**/*.py", "py/reflexion/data/*.json", "content/*.json", "content/geo/*.json")
MANIFEST = APP / "py" / "manifest.json"


def collect() -> list[str]:
    files = {p.relative_to(APP).as_posix() for pattern in PATTERNS for p in APP.glob(pattern)}
    return sorted(f for f in files if "__pycache__" not in f)


def render() -> str:
    return json.dumps({"files": collect()}, indent=2, ensure_ascii=False) + "\n"


def main() -> None:
    MANIFEST.write_text(render(), encoding="utf-8")
    print(f"{MANIFEST.relative_to(APP.parent)}: {len(collect())} Dateien")


if __name__ == "__main__":
    main()
