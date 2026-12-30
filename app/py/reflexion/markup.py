"""Kleiner HTML-Baukasten mit automatischem Escaping.

Jeder Text wird escaped, außer er ist ausdrücklich als ``Markup`` markiert
(also selbst von diesem Baukasten erzeugt). Nutzereingaben können so nicht
als HTML interpretiert werden – auch nicht in Attributen.
"""

from __future__ import annotations

from html import escape
from typing import Iterable, Union

VOID_TAGS = frozenset({"br", "hr", "img", "input", "meta", "link"})


class Markup(str):
    """Bereits sicheres HTML (wird nicht erneut escaped)."""


Child = Union["Markup", str, int, float, None, Iterable["Child"]]
AttrValue = Union[str, int, float, bool, None]


def esc(value: object) -> str:
    """Escaped Text für HTML-Inhalt und Attributwerte (inkl. Anführungszeichen)."""
    return escape(str(value), quote=True)


def _render_child(child: Child) -> str:
    if child is None or child is False:
        return ""
    if isinstance(child, Markup):
        return str(child)
    if isinstance(child, (str, int, float)):
        return esc(child)
    return "".join(_render_child(c) for c in child)


def _render_attrs(attrs: dict[str, AttrValue]) -> str:
    parts = []
    for key, value in attrs.items():
        name = key.rstrip("_").replace("_", "-")
        if value is None or value is False:
            continue
        if value is True:
            parts.append(f" {name}")
        else:
            parts.append(f' {name}="{esc(value)}"')
    return "".join(parts)


def h(tag: str, attrs: dict[str, AttrValue] | None = None, *children: Child) -> Markup:
    """Erzeugt ein Element. Attributnamen: ``class_`` → ``class``, ``data_x`` → ``data-x``."""
    attr_html = _render_attrs(attrs or {})
    if tag in VOID_TAGS:
        return Markup(f"<{tag}{attr_html}>")
    return Markup(f"<{tag}{attr_html}>{_render_child(list(children))}</{tag}>")


def join(*children: Child) -> Markup:
    """Fügt Kinder (escaped bzw. als Markup) zu einem Fragment zusammen."""
    return Markup(_render_child(list(children)))
