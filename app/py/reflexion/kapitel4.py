"""Kapitel 4 – Monate (Einstieg, 12 Monatsbildschirme, Jahresband)."""

from __future__ import annotations

from . import charts, forms, icons
from .chapters import MONTH_NAMES
from .lists import ListSpec, list_editor, register_list
from .markup import Markup, h, join
from .model import (CUSTOM_FACE, FACES, MONTH_KEYS, Doc, active_areas, find_area, month_data,
                    month_is_filled, mood_face, mood_label, set_month_field, year_data)
from .registry import action, field
from .texts import rich, t
from .views import Context, help_details, region, register_step

EVENTS = register_list(ListSpec(
    name="events", prefix="ev", max_items=5, has_sub=True,
    items=lambda doc, month: month_data(doc, month or "")["events"],
    extras={"life_area_id": None}, defaults={"life_area_id": None, "unplanned": False},
))
MONTH_LETTERS = "JFMAMJJASOND"


def month_title(month: str) -> str:
    name = MONTH_NAMES[int(month) - 1]
    return f"{name} (bis heute)" if month == "12" else name


def visits_in_month(doc: Doc, month: str) -> list[str]:
    """Orte mit Datum in diesem Monat (Erinnerungshilfe; Daten aus Kapitel 1.4)."""
    labels = []
    for visit in year_data(doc).get("place_visits", []):
        start = (visit.get("date_from") or "")[:7]
        end = (visit.get("date_to") or start)[:7]
        if start and start <= f"2026-{month}" <= end:
            place = next((p for p in doc["places"] if p.get("id") == visit.get("place_id")), None)
            if place and place.get("label"):
                labels.append(place["label"])
    return labels


def month_bar(doc: Doc, current: str) -> Markup:
    items = [
        h("li", None,
          h("button", {"type": "button", "class_": "month-btn", "data-action": "goto_month", "data-arg": key,
                       "aria-current": "step" if key == current else None,
                       "aria-label": MONTH_NAMES[i] + (" (ausgefüllt)" if month_is_filled(doc, key) else "")},
            MONTH_LETTERS[i], h("span", {"class_": "dot", "aria-hidden": "true"},
                                "•" if month_is_filled(doc, key) else "")))
        for i, key in enumerate(MONTH_KEYS)
    ]
    return h("nav", {"class_": "month-bar", "aria-label": t("kap4.monatsleiste")}, h("ol", None, join(items)))


@register_step("monate", "einstieg")
def step_einstieg(ctx: Context) -> Markup:
    return join(
        rich("kap4.einstieg.text"),
        h("details", {"class_": "help"}, h("summary", None, t("kap4.einstieg.help_toggle")),
          rich("kap4.einstieg.help_text")),
        region("month-bar", month_bar(ctx.doc, "")),
    )


def _face_options(month: str, mood: dict) -> Markup:
    options = [(str(k), icons.face_svg(k), label) for k, (_, label, _) in FACES.items()]
    options.append((str(CUSTOM_FACE), icons.pencil_svg(), t("kap4.stimmung.eigene")))
    name = f"face-{month}"
    return h("div", {"class_": "options faces"}, join(
        h("label", {"class_": "choice face"},
          h("input", {"type": "radio", "name": name, "value": value, "checked": str(mood.get("face")) == value,
                      "data-field": "month.face", "data-arg": month}),
          icon, h("span", None, label))
        for value, icon, label in options))


def _area_select(ctx: Context, spec: ListSpec, arg: str, item: dict) -> Markup:
    areas = [(a["id"], a["label"]) for a in active_areas(ctx.doc)]
    current = item.get("life_area_id")
    if current and current not in dict(areas):  # abgewählter Bereich bleibt sichtbar
        area = find_area(ctx.doc, current)
        if area:
            areas.append((current, area["label"]))
    return forms.select("list.item", "Lebensbereich", areas, current, arg=f"{arg}/{item['id']}/life_area_id",
                        empty_label=t("kap4.ereignisse.bereich"), label_hidden=True)


def month_step(month: str):
    def render(ctx: Context) -> Markup:
        entry = month_data(ctx.doc, month)
        mood = entry["mood"]
        name = MONTH_NAMES[int(month) - 1]
        visits = visits_in_month(ctx.doc, month)
        return join(
            region("month-bar", month_bar(ctx.doc, month)),
            h("p", {"class_": "memory-hint"}, t("kap4.orte.hinweis", monat=name, orte=", ".join(visits)))
            if visits else None,
            h("fieldset", {"class_": "field choices"},
              h("legend", None, t("kap4.stimmung.frage", monat=name)), _face_options(month, mood)),
            region("custom-mood", forms.text_input(
                "month.custom_label", t("kap4.stimmung.eigene_label"), mood.get("custom_label"), arg=month,
                maxlength=40, placeholder=t("kap4.stimmung.eigene_platzhalter"))
                if mood.get("face") == CUSTOM_FACE else None),
            region("mood-value", forms.scale_input(
                "month.value", t("kap4.stimmung.wert"), mood.get("value"), arg=month,
                low_label=t("kap4.stimmung.wert_low"), high_label=t("kap4.stimmung.wert_high"),
                reset_action="mood_value_reset", reset_label=t("kap4.stimmung.wert_entfernen"))),
            forms.text_input("month.motto", t("kap4.motto.frage", monat=name), entry.get("motto"), arg=month,
                             maxlength=40, help=t("kap4.motto.hilfe"), placeholder=t("kap4.motto.platzhalter")),
            list_editor(ctx, EVENTS, month, t("kap4.ereignisse.frage", monat=name),
                        help=t("kap4.ereignisse.empty_hint"), extras=_area_select,
                        full_text=t("kap4.ereignisse.full")),
        )
    return render


for _month in MONTH_KEYS:
    register_step("monate", _month)(month_step(_month))


def year_band_data(doc: Doc) -> charts.YearBand:
    months = year_data(doc).get("months", {})
    areas = active_areas(doc)
    area_ids = [a["id"] for a in areas]
    events: list[charts.BandEvent] = []
    for key in MONTH_KEYS:
        for event in months.get(key, {}).get("events", []):
            area = find_area(doc, event.get("life_area_id"))
            events.append(charts.BandEvent(int(key), event.get("text") or "",
                                           area["label"] if area else None,
                                           area_ids.index(area["id"]) + 1 if area and area["id"] in area_ids else 0))
    moods, faces = [], []
    for key in MONTH_KEYS:
        mood = months.get(key, {}).get("mood") or {}
        face = mood_face(mood)
        moods.append((mood.get("value"), None if face else mood_label(mood)))
        faces.append(face)
    mottos = [months.get(key, {}).get("motto") for key in MONTH_KEYS]
    pins = [[label for label in visits_in_month(doc, key)] for key in MONTH_KEYS]
    return charts.YearBand(moods, mottos, events, pins, faces)


def year_band_figure(doc: Doc) -> Markup:
    band = year_band_data(doc)
    if band.is_empty():
        return h("p", {"class_": "empty-state"}, t("kap4.jahresband.leer"))
    return join(h("figure", {"class_": "chart band"}, charts.year_band_svg(band)), band_event_list(band))


def band_event_list(band: charts.YearBand) -> Markup | None:
    """Ereignisse als Liste unter dem Band (UX W7: nicht nur per Maus-Tooltip erreichbar)."""
    if not band.events:
        return None
    rows = []
    for month in range(1, 13):
        texts = [e.text + (f" ({e.area})" if e.area else "") for e in band.events if e.month == month]
        if texts:
            rows.append(h("li", None, h("strong", None, MONTH_NAMES[month - 1], ": "), "; ".join(texts)))
    return h("details", {"class_": "band-events"}, h("summary", None, f"Alle Ereignisse als Liste ({len(band.events)})"),
             h("ul", None, join(rows)))


@register_step("monate", "jahresband")
def step_jahresband(ctx: Context) -> Markup:
    return join(region("band", year_band_figure(ctx.doc)), h("p", None, t("kap4.jahresband.text")))


@field("month")
def on_month(ctx: Context, name: str, value: object, arg: str | None) -> None:
    set_month_field(ctx.doc, arg or "", name, value)


@action("mood_value_reset")
def on_mood_reset(ctx: Context, arg: str | None) -> None:
    set_month_field(ctx.doc, arg or "", "value", None)


@action("goto_month")
def on_goto_month(ctx: Context, arg: str | None) -> bool:
    if arg in MONTH_KEYS:
        ctx.doc["ui"]["current"] = {"chapter": "monate", "step": arg}
    return True  # Navigation
