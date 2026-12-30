"""Kapitel 6 – Wünsche 2027 und Abschlusskarte (Mosaik → Überraschung → Wünsche → Schlusszeile)."""

from __future__ import annotations

from . import forms
from .kapitel5 import mosaic
from .lists import ListSpec, list_editor, register_list
from .markup import Markup, h, join
from .model import Doc, year_data
from .texts import t
from .views import Context, help_details, register_step

WISHES = register_list(ListSpec(
    name="wishes", prefix="w", max_items=3,
    items=lambda doc, _sub: year_data(doc).setdefault("wishes_next_year", []),
    defaults={"life_area_id": None},
))


@register_step("wuensche_2027", "wuensche")
def step_wuensche(ctx: Context) -> Markup:
    return join(
        h("p", {"class_": "lead"}, t("kap6.uebergang")),
        help_details(t("kap6.hilfe")),
        list_editor(ctx, WISHES, None, t("kap6.frage"), placeholder=t("kap6.platzhalter")),
    )


def closing_card_has_content(doc: Doc) -> bool:
    data = year_data(doc)
    return bool(data.get("gratitude") or data.get("surprise") or
                any(w.get("text") for w in data.get("wishes_next_year", [])))


def closing_card(doc: Doc) -> Markup:
    """Abschlusskarte (auch im Bericht): Mosaik, Überraschung, Wünsche, Schlusszeile."""
    data = year_data(doc)
    name = doc["profile"].get("name")
    wishes = [w.get("text") for w in data.get("wishes_next_year", []) if w.get("text")]
    tiles = mosaic(doc)
    surprise = data.get("surprise")
    sections = [
        h("section", None, h("h3", None, t("karte.dank_titel")), tiles) if tiles else None,
        h("section", None, h("h3", None, t("karte.ueberraschung_titel")),
          h("blockquote", None, surprise)) if surprise else None,
        h("section", None, h("h3", None, t("karte.wuensche_titel")),
          h("ul", None, join(h("li", None, w) for w in wishes))) if wishes else None,
    ]
    has_content = any(sections)
    return h("article", {"class_": "closing-card card"},
             h("h2", None, t("karte.titel")),
             h("p", {"class_": "subtitle"}, t("karte.untertitel", name=name)) if name else None,
             join(sections) if has_content else h("p", {"class_": "empty-state"}, t("kap6.karte_leer")),
             h("p", {"class_": "closing-line"}, t("karte.schluss")))


@register_step("wuensche_2027", "abschlusskarte")
def step_abschlusskarte(ctx: Context) -> Markup:
    return join(closing_card(ctx.doc),
                h("p", None, t("kap6.abschluss")),
                forms.button(t("kap6.drucken"), None, extra={"data-js": "print"}))
