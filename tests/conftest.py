"""Gemeinsame pytest-Konfiguration: app/py in den Importpfad legen."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "app" / "py"))
