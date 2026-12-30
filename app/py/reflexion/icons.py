"""Kleine Inline-SVG-Symbole (statt Emoji, die ohne Emoji-Schrift als leere Kästchen erscheinen)."""

from __future__ import annotations

from .markup import Markup, h, join

# Mund je Stimmung 1–5 (Bogen von links nach rechts, Kontrollpunkt bestimmt Lächeln/Traurigkeit)
_MOUTHS = {1: "M7 17Q12 12 17 17", 2: "M8 16.5Q12 14 16 16.5", 3: "M8 15.5H16",
           4: "M8 14.5Q12 17.5 16 14.5", 5: "M7 14Q12 20 17 14"}
_STROKE = {"fill": "none", "stroke": "currentColor", "stroke-width": 1.8, "stroke-linecap": "round"}


def face_shapes(level: int) -> Markup:
    """Gesicht in einem 24×24-Feld, nur Linien in currentColor."""
    return join(
        h("circle", {"cx": 12, "cy": 12, "r": 10, **_STROKE}),
        h("circle", {"cx": 8.5, "cy": 9.5, "r": 1.2, "fill": "currentColor"}),
        h("circle", {"cx": 15.5, "cy": 9.5, "r": 1.2, "fill": "currentColor"}),
        h("path", {"d": _MOUTHS.get(level, _MOUTHS[3]), **_STROKE}),
    )


def face_svg(level: int, css_class: str = "face-icon") -> Markup:
    return h("svg", {"class_": css_class, "viewBox": "0 0 24 24", "width": 28, "height": 28,
                     "aria-hidden": "true", "focusable": "false"}, face_shapes(level))


def pencil_svg(css_class: str = "face-icon") -> Markup:
    return h("svg", {"class_": css_class, "viewBox": "0 0 24 24", "width": 28, "height": 28,
                     "aria-hidden": "true", "focusable": "false"},
             h("path", {"d": "M5 19l1-4L15.5 5.5l3 3L9 18z M13.5 7.5l3 3", **_STROKE}))
