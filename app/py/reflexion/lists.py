"""Einheitlicher Listen-Baustein (Erwartungen, Ereignisse, Wünsche, Dankbarkeit …).

Eingabefeld + „Hinzufügen“ (Enter fügt hinzu, Fokus bleibt), Einträge als Zeilen mit
Zusatzfeldern und ✕-Knopf. ``data-arg`` adressiert die Liste: ``name`` oder ``name/sub``
(z. B. ``events/03``), Einträge zusätzlich mit ``/<id>/<feld>``.
Der Entwurf im Eingabefeld liegt in ``ui.drafts`` (geht beim Neuladen nicht verloren).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

from . import forms
from .markup import Markup, h, join
from .model import Doc, ModelError, clean_text, new_id
from .registry import action
from .registry import field as field_handler
from .views import Context

Item = dict[str, Any]
ExtraRenderer = Callable[[Context, "ListSpec", str, Item], Markup]


@dataclass(frozen=True)
class ListSpec:
    name: str
    prefix: str                               # ID-Präfix der Einträge
    max_items: int
    items: Callable[[Doc, str | None], list[Item]]
    text_limit: int = 200
    # Zusatzfelder: Feldname → erlaubte Werte (None = Freitext mit text_limit)
    extras: dict[str, tuple[str, ...] | None] = field(default_factory=dict)
    defaults: dict[str, Any] = field(default_factory=dict)
    has_sub: bool = False


LISTS: dict[str, ListSpec] = {}


def register_list(spec: ListSpec) -> ListSpec:
    LISTS[spec.name] = spec
    return spec


def list_arg(spec: ListSpec, sub: str | None) -> str:
    return f"{spec.name}/{sub}" if spec.has_sub else spec.name


def _resolve(arg: str | None) -> tuple[ListSpec, str | None, list[str]]:
    parts = (arg or "").split("/")
    spec = LISTS.get(parts[0])
    if spec is None:
        raise ModelError("Unbekannte Liste.")
    sub = parts[1] if spec.has_sub and len(parts) > 1 else None
    if spec.has_sub and not sub:
        raise ModelError("Liste ohne Unterschlüssel.")
    return spec, sub, parts[2 if spec.has_sub else 1:]


def _drafts(doc: Doc) -> dict[str, str]:
    return doc["ui"].setdefault("drafts", {})


def add_item(doc: Doc, spec: ListSpec, sub: str | None, text: str | None) -> Item | None:
    items = spec.items(doc, sub)
    cleaned = clean_text(text, spec.text_limit)
    if cleaned is None or len(items) >= spec.max_items:
        return None
    item = {"id": new_id(spec.prefix), "text": cleaned, **spec.defaults}
    items.append(item)
    return item


def find_item(items: list[Item], item_id: str) -> Item:
    for item in items:
        if item.get("id") == item_id:
            return item
    raise ModelError("Eintrag nicht gefunden.")


def set_item_field(doc: Doc, spec: ListSpec, sub: str | None, item_id: str, name: str, value: object) -> None:
    item = find_item(spec.items(doc, sub), item_id)
    if name == "text":
        item["text"] = clean_text(value, spec.text_limit) or item.get("text")
    elif name in spec.extras:
        allowed = spec.extras[name]
        if allowed is None:
            item[name] = clean_text(value, spec.text_limit)
        else:
            item[name] = value if value in allowed else None
    else:
        raise ModelError(f"Unbekanntes Feld: {name}")


@field_handler("list")
def on_list_field(ctx: Context, name: str, value: object, arg: str | None) -> None:
    spec, sub, rest = _resolve(arg)
    if name == "draft":
        _drafts(ctx.doc)[list_arg(spec, sub)] = clean_text(value, spec.text_limit) or ""
    elif name == "item" and len(rest) == 2:
        set_item_field(ctx.doc, spec, sub, rest[0], rest[1], value)
    else:
        raise ModelError("Unbekanntes Listenfeld.")


@action("list_add")
def on_list_add(ctx: Context, arg: str | None) -> None:
    spec, sub, _ = _resolve(arg)
    key = list_arg(spec, sub)
    if add_item(ctx.doc, spec, sub, _drafts(ctx.doc).get(key)):
        _drafts(ctx.doc)[key] = ""


@action("list_remove")
def on_list_remove(ctx: Context, arg: str | None) -> None:
    spec, sub, rest = _resolve(arg)
    items = spec.items(ctx.doc, sub)
    item = find_item(items, rest[0] if rest else "")
    items.remove(item)


def list_editor(ctx: Context, spec: ListSpec, sub: str | None, label: str, *,
                placeholder: str | None = None, extras: ExtraRenderer | None = None,
                full_text: str | None = None, help: str | None = None, hide_rows: bool = False) -> Markup:
    """Listen-Editor; ``hide_rows``: Einträge zeigt der Aufrufer selbst (z. B. Dankbarkeit)."""
    arg = list_arg(spec, sub)
    items = spec.items(ctx.doc, sub)
    full = len(items) >= spec.max_items
    draft_id = forms.field_id("list-draft", arg)
    rows = [
        h("li", {"class_": "list-row"},
          h("label", {"class_": "sr-only", "for": forms.field_id("item", f"{arg}-{item['id']}")}, f"Eintrag {i + 1}"),
          h("input", {"type": "text", "id": forms.field_id("item", f"{arg}-{item['id']}"),
                      "value": item.get("text") or "", "maxlength": spec.text_limit,
                      "data-field": "list.item", "data-arg": f"{arg}/{item['id']}/text"}),
          extras(ctx, spec, arg, item) if extras else None,
          h("button", {"type": "button", "class_": "btn icon", "data-action": "list_remove",
                       "data-arg": f"{arg}/{item['id']}", "data-focus": draft_id,
                       "aria-label": f"„{item.get('text')}“ entfernen"}, "✕"))
        for i, item in enumerate(items)
    ]
    return h("div", {"class_": "list-editor"},
             h("label", {"for": draft_id, "class_": "list-label"}, label),
             h("p", {"class_": "help"}, help) if help else None,
             h("div", {"class_": "list-add"},
               h("input", {"type": "text", "id": draft_id, "maxlength": spec.text_limit,
                           "value": _drafts(ctx.doc).get(arg, ""), "placeholder": placeholder,
                           "disabled": full, "autocomplete": "off",
                           "data-field": "list.draft", "data-arg": arg, "data-enter-action": "list_add",
                           "aria-describedby": f"{draft_id}-count"}),
               h("button", {"type": "button", "class_": "btn", "data-action": "list_add",
                            "data-arg": arg, "data-focus": draft_id, "disabled": full}, "Hinzufügen")),
             h("p", {"class_": "list-count", "id": f"{draft_id}-count"},
               f"{len(items)} von {spec.max_items}",
               (" · " + (full_text or f"Maximal {spec.max_items} – entferne einen, um zu tauschen."))
               if full else ""),
             h("ul", {"class_": "list-rows"}, join(rows)) if rows and not hide_rows else None)
