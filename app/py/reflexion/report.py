"""Druckansicht „Mein Jahr 2026“ (Browser: „Als PDF speichern“). Alle Nutzertexte escaped (markup.h)."""

from __future__ import annotations

from datetime import date

from .chapters import MONTH_NAMES
from .kapitel1 import EXPECTATION_KINDS, lifetime_figure, map_figure, map_pins, profile_card
from .kapitel2 import wheel_data, wheel_figure
from .kapitel3 import network_figure, network_stats
from .kapitel4 import year_band_data, year_band_figure
from .kapitel5 import three_columns
from .kapitel6 import closing_card, closing_card_has_content
from .markup import Markup, h, join
from .model import MONTH_KEYS, Doc, find_area, mood_label, year_data
from .texts import rich, t
from .views import Context


def _section(title: str, *content: object) -> Markup:
    body = join(*content)  # type: ignore[arg-type]
    if not body:
        return Markup("")
    return h("section", {"class_": "report-section"}, h("h2", None, title), body)


def _expectations(doc: Doc) -> Markup:
    kinds = dict(EXPECTATION_KINDS)
    items = [h("li", None, e.get("text"), f" ({kinds[e['kind']]})" if e.get("kind") in kinds else "")
             for e in year_data(doc)["expectations"]]
    return h("ul", None, join(items)) if items else Markup("")


def _favorite(doc: Doc) -> Markup:
    favorite = year_data(doc).get("favorite_place") or {}
    label = next((p["label"] for p in doc["places"] if p.get("id") == favorite.get("place_id")), None)
    if not label:
        return Markup("")
    return h("p", None, h("strong", None, "Lieblingsort 2026: "), label,
             f" – {favorite['why']}" if favorite.get("why") else "")


def _wheel_notes(doc: Doc) -> Markup:
    notes = []
    for area_id, entry in year_data(doc)["life_wheel"].items():
        area = find_area(doc, area_id)
        if area and area.get("active") and entry.get("note"):
            notes.append(h("li", None, h("strong", None, area["label"]), ": ", entry["note"]))
    return h("ul", None, join(notes)) if notes else Markup("")


def _months(doc: Doc) -> Markup:
    months = year_data(doc).get("months", {})
    rows = []
    for index, key in enumerate(MONTH_KEYS):
        entry = months.get(key) or {}
        mood = entry.get("mood") or {}
        label = mood_label(mood)
        events = [e.get("text") for e in entry.get("events", []) if e.get("text")]
        if not (mood.get("value") or label or entry.get("motto") or events):
            continue
        head = [MONTH_NAMES[index]]
        if entry.get("motto"):
            head.append(f"„{entry['motto']}“")
        if mood.get("value") or label:
            head.append(" ".join(str(x) for x in (label, mood.get("value")) if x))
        rows.append(h("li", None, h("strong", None, " · ".join(head)),
                      h("ul", None, join(h("li", None, e) for e in events)) if events else None))
    return h("ul", {"class_": "report-months"}, join(rows)) if rows else Markup("")


def report_html(doc: Doc, today: date) -> Markup:
    ctx = Context(doc, today)
    profile = doc["profile"]
    data = year_data(doc)
    birth = (h("p", None, "Geboren am ", date.fromisoformat(profile["birth_date"]).strftime("%d.%m.%Y"))
             if profile.get("birth_date") and doc["settings"].get("pdf_include_birth_date") else None)
    has_wheel = any(v is not None for _, v in wheel_data(doc))
    band = year_band_data(doc)
    return h("article", {"class_": "report-body"},
             h("header", {"class_": "report-head"},
               h("h1", None, t("pdf.titel")),
               h("p", None, t("pdf.untertitel", name=profile.get("name") or "",
                              datum=today.strftime("%d.%m.%Y")).strip(" ·")),
               rich("pdf.intro")),
             _section("Ich & Ort", profile_card(ctx), birth,
                      h("h3", None, "Erwartungen an 2026") if data["expectations"] else None, _expectations(doc),
                      lifetime_figure(doc, today) if data["lifetime"].get("shown") else None,
                      map_figure(doc) if any(map_pins(doc)) else None, _favorite(doc)),
             _section("Lebensbereiche", wheel_figure(doc) if has_wheel else None, _wheel_notes(doc)),
             _section("Menschen", network_figure(doc) if data.get("people") else None,
                      network_stats(doc),
                      h("p", {"class_": "small"}, t("pdf.hinweis_anonym")) if data.get("people") else None),
             _section("Monate", None if band.is_empty() else year_band_figure(doc), _months(doc)),
             _section("Dankbarkeit", three_columns(doc)),
             _section("Abschluss", closing_card(doc) if closing_card_has_content(doc) else None),
             h("footer", {"class_": "report-foot"}, t("pdf.fusszeile")))
