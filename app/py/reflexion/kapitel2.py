"""Kapitel 2 – Lebensbereiche (Auswahl, Lebensrad)."""

from __future__ import annotations

from . import charts, forms
from .markup import Markup, h, join
from .model import (MAX_ACTIVE_AREAS, MIN_ACTIVE_AREAS, Doc, active_areas, add_custom_area,
                    set_wheel_value, toggle_area, wheel_score, year_data)
from .registry import action, field
from .texts import t
from .views import Context, help_details, region, register_step


def _area_chip(area: dict, active_count: int) -> Markup:
    pressed = bool(area.get("active"))
    blocked = (pressed and active_count <= MIN_ACTIVE_AREAS) or (not pressed and active_count >= MAX_ACTIVE_AREAS)
    return h("li", None,
             h("button", {"type": "button", "class_": "chip", "aria-pressed": "true" if pressed else "false",
                          "data-action": "area_toggle", "data-arg": area["id"], "disabled": blocked},
               ("✓ " if pressed else "+ "), area["label"]))


@register_step("lebensbereiche", "auswahl")
def step_auswahl(ctx: Context) -> Markup:
    areas = sorted(ctx.doc["life_areas"], key=lambda a: a.get("order", 0))
    count = len(active_areas(ctx.doc))
    status = t("kap2.auswahl.zaehler", n=count)
    if count >= MAX_ACTIVE_AREAS:
        status += " · " + t("kap2.auswahl.max")
    draft = ctx.doc["ui"].setdefault("drafts", {}).get("area", "")
    return join(
        h("p", None, t("kap2.auswahl.frage")),
        help_details(t("kap2.auswahl.empfehlung")),
        h("ul", {"class_": "chips", "aria-label": "Lebensbereiche"}, join(_area_chip(a, count) for a in areas)),
        h("p", {"class_": "list-count", "role": "status"}, status),
        h("div", {"class_": "list-editor"},
          h("label", {"for": "f-area-draft", "class_": "list-label"}, t("kap2.auswahl.eigener")),
          h("div", {"class_": "list-add"},
            h("input", {"type": "text", "id": "f-area-draft", "maxlength": 40, "value": draft,
                        "placeholder": t("kap2.auswahl.eigener_platzhalter"), "autocomplete": "off",
                        "data-field": "areas.draft", "data-enter-action": "area_add"}),
            forms.button("Hinzufügen", "area_add", extra={"data-focus": "f-area-draft"}))),
        h("p", {"class_": "help"}, t("kap2.auswahl.hinweis")),
    )


def wheel_data(doc: Doc) -> list[tuple[str, int | None]]:
    return [(a["label"], wheel_score(doc, a["id"])) for a in active_areas(doc)]


def wheel_figure(doc: Doc) -> Markup:
    data = wheel_data(doc)
    if not any(value is not None for _, value in data):
        return h("p", {"class_": "empty-state"}, t("kap2.rad.leer"))
    return h("figure", {"class_": "chart wheel"}, charts.life_wheel_svg(data))


def _rating(ctx: Context, area: dict) -> Markup:
    entry = year_data(ctx.doc)["life_wheel"].get(area["id"], {})
    note = entry.get("note")
    return h("section", {"class_": "rating"},
             forms.scale_input("wheel.score", t("kap2.rad.frage", bereich=area["label"]), entry.get("score"),
                               arg=area["id"], low_label=t("kap2.rad.min_label"),
                               high_label=t("kap2.rad.max_label"), reset_action="wheel_reset",
                               reset_label=t("kap2.rad.zuruecksetzen")),
             h("details", {"class_": "note", "open": bool(note)},
               h("summary", None, "+ ", t("kap2.rad.notiz")),
               forms.textarea("wheel.note", t("kap2.rad.notiz"), note, arg=area["id"], rows=2)))


@register_step("lebensbereiche", "lebensrad")
def step_lebensrad(ctx: Context) -> Markup:
    # UX W1: ab 1100 px zweispaltig, Rad rechts mitlaufend; schmaler steht das Rad oben.
    return join(
        help_details(t("kap2.rad.hilfe")),
        h("div", {"class_": "split"},
          h("div", {"class_": "split-main"}, join(_rating(ctx, area) for area in active_areas(ctx.doc))),
          h("div", {"class_": "split-aside"}, region("wheel", wheel_figure(ctx.doc)))),
    )


@action("area_toggle")
def on_area_toggle(ctx: Context, arg: str | None) -> None:
    toggle_area(ctx.doc, arg or "")


@field("areas")
def on_area_draft(ctx: Context, name: str, value: object, arg: str | None) -> None:
    ctx.doc["ui"].setdefault("drafts", {})["area"] = str(value)[:40]


@action("area_add")
def on_area_add(ctx: Context, arg: str | None) -> None:
    drafts = ctx.doc["ui"].setdefault("drafts", {})
    if add_custom_area(ctx.doc, drafts.get("area")):
        drafts["area"] = ""


@field("wheel")
def on_wheel(ctx: Context, name: str, value: object, arg: str | None) -> None:
    set_wheel_value(ctx.doc, arg or "", name, value)


@action("wheel_reset")
def on_wheel_reset(ctx: Context, arg: str | None) -> None:
    set_wheel_value(ctx.doc, arg or "", "score", None)
