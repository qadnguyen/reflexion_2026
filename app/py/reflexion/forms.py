"""Formular-Bausteine. Eingaben tragen ``data-field`` (+ optional ``data-arg``);
die JS-Brücke meldet Änderungen mit genau diesen Werten an ``webapp.field``."""

from __future__ import annotations

import re
from typing import Sequence

from .markup import Markup, h, join

Options = Sequence[tuple[str, str]]


def field_id(field: str, arg: object = None) -> str:
    raw = f"f-{field}" + (f"-{arg}" if arg is not None else "")
    return re.sub(r"[^a-zA-Z0-9_-]", "-", raw)


def help_text(text: str | None, for_id: str) -> Markup:
    return h("p", {"class_": "help", "id": f"{for_id}-help"}, text) if text else Markup("")


def text_input(field: str, label: str, value: str | None, *, arg: object = None,
               help: str | None = None, maxlength: int = 80, input_type: str = "text",
               placeholder: str | None = None, datalist: str | None = None) -> Markup:
    fid = field_id(field, arg)
    return h("div", {"class_": "field"},
             h("label", {"for": fid}, label),
             help_text(help, fid),
             h("input", {"type": input_type, "id": fid, "value": value or "",
                         "maxlength": maxlength if input_type == "text" else None,
                         "placeholder": placeholder, "autocomplete": "off", "list": datalist,
                         "aria-describedby": f"{fid}-help" if help else None,
                         "data-field": field, "data-arg": arg}))


def textarea(field: str, label: str, value: str | None, *, arg: object = None,
             help: str | None = None, maxlength: int = 500, rows: int = 3) -> Markup:
    fid = field_id(field, arg)
    return h("div", {"class_": "field"},
             h("label", {"for": fid}, label),
             help_text(help, fid),
             h("textarea", {"id": fid, "maxlength": maxlength, "rows": rows,
                            "aria-describedby": f"{fid}-help" if help else None,
                            "data-field": field, "data-arg": arg}, value or ""))


def radio_group(field: str, legend: str, options: Options, current: str | None, *,
                arg: object = None, help: str | None = None, compact: bool = False) -> Markup:
    name = field_id(field, arg)
    items = [
        h("label", {"class_": "choice"},
          h("input", {"type": "radio", "name": name, "value": value,
                      "checked": value == current, "data-field": field, "data-arg": arg}),
          h("span", None, label))
        for value, label in options
    ]
    return h("fieldset", {"class_": "field choices compact" if compact else "field choices"},
             h("legend", None, legend), help_text(help, name),
             h("div", {"class_": "options"}, join(items)))


def select(field: str, label: str, options: Options, current: str | None, *,
           arg: object = None, help: str | None = None, empty_label: str | None = None,
           label_hidden: bool = False) -> Markup:
    fid = field_id(field, arg)
    choices = [h("option", {"value": ""}, empty_label)] if empty_label is not None else []
    choices += [h("option", {"value": v, "selected": v == current}, lbl) for v, lbl in options]
    return h("div", {"class_": "field inline" if label_hidden else "field"},
             h("label", {"for": fid, "class_": "sr-only" if label_hidden else None}, label),
             help_text(help, fid),
             h("select", {"id": fid, "data-field": field, "data-arg": arg}, join(choices)))


def checkbox(field: str, label: str, checked: bool, *, arg: object = None) -> Markup:
    fid = field_id(field, arg)
    return h("div", {"class_": "field check"},
             h("input", {"type": "checkbox", "id": fid, "checked": checked,
                         "data-field": field, "data-arg": arg}),
             h("label", {"for": fid}, label))


def button(label: str, action: str | None, *, arg: object = None, kind: str = "secondary",
           extra: dict[str, str] | None = None) -> Markup:
    """Knopf; ``action`` geht an Python, ``extra={"data-js": …}`` an eine reine JS-Funktion (z. B. Drucken)."""
    return h("button", {"type": "button", "class_": f"btn {kind}", "data-action": action,
                        "data-arg": arg, **(extra or {})}, label)


def scale_input(field: str, legend: str, current: int | None, *, arg: object = None,
                low: int = 1, high: int = 10, low_label: str = "", high_label: str = "",
                reset_action: str | None = None, reset_label: str = "") -> Markup:
    """Skala als Segment-Knöpfe (Radio-Gruppe). Ohne Wert ist nichts gewählt – leer wird nie zu 5."""
    name = field_id(field, arg)
    items = [
        h("label", {"class_": "choice"},
          h("input", {"type": "radio", "name": name, "value": value, "checked": value == current,
                      "data-field": field, "data-arg": arg}),
          h("span", None, value))
        for value in range(low, high + 1)
    ]
    reset = (button(reset_label, reset_action, arg=arg, kind="link")
             if reset_action and current is not None else None)
    return h("fieldset", {"class_": "field choices"},
             h("legend", None, legend),
             h("div", {"class_": "options scale"}, join(items)),
             h("div", {"class_": "scale-ends", "aria-hidden": "true"}, h("span", None, low_label),
               h("span", None, high_label)),
             reset)
