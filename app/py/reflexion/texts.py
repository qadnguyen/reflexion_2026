"""UI-Texte aus app/content/texte.json (eine Quelle für Python und JS).

Format: flaches Objekt Schlüssel → Text, Platzhalter ``{name}``,
Auszeichnung nur ``**fett**`` und Absätze per Leerzeile.
"""

from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path

from .markup import Markup, esc, h

TEXT_FILE = Path(__file__).resolve().parents[2] / "content" / "texte.json"
_BOLD = re.compile(r"\*\*(.+?)\*\*")


@lru_cache(maxsize=1)
def _texts() -> dict[str, str]:
    data = json.loads(TEXT_FILE.read_text(encoding="utf-8"))
    return {k: v for k, v in data.items() if isinstance(v, str) and not k.startswith("_")}


def t(key: str, **params: object) -> str:
    """Text mit eingesetzten Platzhaltern (unescaped – per ``h()`` ausgeben)."""
    text = _texts().get(key, key)
    for name, value in params.items():
        text = text.replace("{" + name + "}", str(value))
    return _BOLD.sub(r"\1", text)


def rich(key: str, **params: object) -> Markup:
    """Text als HTML-Absätze; ``**fett**`` → <strong>. Platzhalterwerte werden escaped."""
    paragraphs = [p.strip() for p in _texts().get(key, key).split("\n\n") if p.strip()]
    html_parts = []
    for paragraph in paragraphs:
        inner = _BOLD.sub(r"<strong>\1</strong>", esc(paragraph))
        for name, value in params.items():  # erst nach der Auszeichnung einsetzen
            inner = inner.replace("{" + name + "}", esc(value))
        html_parts.append(str(h("p", None, Markup(inner))))
    return Markup("".join(html_parts))


def keys() -> frozenset[str]:
    return frozenset(_texts())
