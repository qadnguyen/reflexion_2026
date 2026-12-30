"""Kapitel 5 – Dankbarkeit (Überblick, Erwartet/Eingetreten/Ungeplant, Dankbarkeit, Überraschung)."""

from __future__ import annotations

from typing import Any

from . import forms
from .chapters import CHAPTERS, MONTH_NAMES
from .kapitel1 import EXPECTATION_KINDS, EXPECTATIONS, lifetime_figure, map_figure, map_pins, profile_card
from .kapitel2 import wheel_figure
from .kapitel4 import year_band_data, year_band_figure
from .lists import ListSpec, list_editor, register_list
from .markup import Markup, h, join
from .model import MONTH_KEYS, Doc, ModelError, active_areas, clean_text, new_id, year_data
from .registry import action, field
from .texts import t
from .views import Context, help_details, region, register_step

OUTCOMES = (("eingetreten", "eingetreten"), ("teilweise", "teilweise"),
            ("nicht_eingetreten", "nicht eingetreten"), ("anders", "ganz anders gekommen"))
# Herkunft der Dankbarkeit → (Gruppenname, Farbslot 1–5)
ORIGINS = {"person": ("Menschen", 1), "event": ("Erlebnisse", 2), "place": ("Orte", 3),
           "life_area": ("Lebensbereiche", 4), "custom": ("Eigenes", 5)}
MAX_GRATITUDE = 5

UNPLANNED = register_list(ListSpec(
    name="unplanned", prefix="u", max_items=10,
    items=lambda doc, _sub: year_data(doc).setdefault("unplanned_custom", []),
))
GRATITUDE = register_list(ListSpec(
    name="gratitude", prefix="g", max_items=MAX_GRATITUDE,
    items=lambda doc, _sub: year_data(doc).setdefault("gratitude", []),
    extras={"because": None}, defaults={"source": {"type": "custom", "id": None}, "because": None},
))


# --- Datenzugriff ---------------------------------------------------------------

def all_events(doc: Doc) -> list[tuple[str, dict[str, Any]]]:
    months = year_data(doc).get("months", {})
    return [(key, event) for key in MONTH_KEYS for event in months.get(key, {}).get("events", [])]


CHIP_LIMIT = 40


def chip_label(label: str) -> Markup:
    """Chip-Text höchstens ~40 Zeichen; der volle Text steht im title (UX W3)."""
    if len(label) <= CHIP_LIMIT:
        return h("span", None, label)
    return h("span", {"title": label}, label[: CHIP_LIMIT - 1] + "…")


def events_by_month(doc: Doc) -> list[tuple[str, list[tuple[str, dict[str, Any]]]]]:
    """[(Monat, [(Monatsschlüssel, Ereignis)])] – nur Monate mit Ereignissen."""
    groups: dict[str, list[tuple[str, dict[str, Any]]]] = {}
    for key, event in all_events(doc):
        if event.get("text"):
            groups.setdefault(key, []).append((key, event))
    return [(MONTH_NAMES[int(key) - 1], items) for key, items in groups.items()]


def gratitude_sources(doc: Doc) -> list[tuple[str, list[tuple[str, str]]]]:
    """Gesammeltes nach Herkunft: [(typ, [(id, label)])]. Leere Gruppen entfallen."""
    data = year_data(doc)
    groups = [
        ("person", [(p["id"], p.get("name") or "") for p in data.get("people", []) if p.get("name")]),
        ("event", [(e["id"], e.get("text") or "") for _, e in all_events(doc) if e.get("text")]),
        ("place", [(p["id"], p["label"]) for p in doc["places"] if p.get("label")]),
        ("life_area", [(a["id"], a["label"]) for a in active_areas(doc)]),
    ]
    return [(kind, items) for kind, items in groups if items]


def source_label(doc: Doc, item: dict[str, Any]) -> str:
    """Aktuelles Label der Quelle (Umbenennungen wirken nach); sonst gespeicherter Text."""
    source = item.get("source") or {}
    for kind, items in gratitude_sources(doc):
        if kind == source.get("type"):
            for item_id, label in items:
                if item_id == source.get("id"):
                    return label
    return item.get("text") or ""


def toggle_gratitude(doc: Doc, kind: str, item_id: str) -> None:
    items = year_data(doc).setdefault("gratitude", [])
    for item in items:
        source = item.get("source") or {}
        if source.get("type") == kind and source.get("id") == item_id:
            items.remove(item)
            return
    labels = dict(next((entries for k, entries in gratitude_sources(doc) if k == kind), []))
    if item_id not in labels:
        raise ModelError("Unbekannte Auswahl.")
    if len(items) >= MAX_GRATITUDE:
        raise ModelError("Höchstens fünf Einträge.")
    items.append({"id": new_id("g"), "source": {"type": kind, "id": item_id},
                  "text": labels[item_id], "because": None})


# --- Darstellung ------------------------------------------------------------------

def mosaic(doc: Doc) -> Markup:
    """Dankbarkeits-Mosaik: Kacheln nach Herkunft eingefärbt, Herkunft auch als Wort."""
    items = year_data(doc).get("gratitude", [])
    if not items:
        return Markup("")
    tiles = []
    for item in items:
        kind = (item.get("source") or {}).get("type", "custom")
        name, slot = ORIGINS.get(kind, ORIGINS["custom"])
        tiles.append(h("li", {"class_": f"tile o{slot}"},
                       h("span", {"class_": "origin"}, name),
                       h("strong", None, source_label(doc, item)),
                       h("span", {"class_": "because"}, f"… weil {item['because']}") if item.get("because") else None))
    return h("ul", {"class_": "mosaic", "aria-label": "Dankbarkeits-Mosaik"}, join(tiles))


def _tile(title: str, chapter_number: int, content: Markup, *, full: bool = False) -> Markup:
    if not content:
        return Markup("")
    chapter = CHAPTERS[chapter_number - 1]
    return h("section", {"class_": "card overview-tile full" if full else "card overview-tile"},
             h("h2", None, title), content,
             forms.button(t("kap5.ueberblick.zum_kapitel", n=chapter_number), "goto", arg=chapter.id,
                          kind="link"))


@register_step("dankbarkeit", "ueberblick")
def step_ueberblick(ctx: Context) -> Markup:
    lifetime = (lifetime_figure(ctx.doc, ctx.today, mini=True)
                if year_data(ctx.doc)["lifetime"].get("shown") else Markup(""))
    has_wheel = any(v.get("score") for v in year_data(ctx.doc)["life_wheel"].values())
    band = Markup("") if year_band_data(ctx.doc).is_empty() else year_band_figure(ctx.doc)
    tiles = [
        _tile("Steckbrief", 1, profile_card(ctx)),
        _tile("Karte", 1, map_figure(ctx.doc) if any(map_pins(ctx.doc)) else Markup("")),
        _tile("Lebensrad", 2, wheel_figure(ctx.doc) if has_wheel else Markup("")),
        _tile("Jahresband", 4, band, full=True),
        _tile("Lebenszeit", 1, lifetime),
    ]
    tiles = [tile for tile in tiles if tile]
    return join(h("p", {"class_": "lead"}, t("kap5.ueberblick.uebergang")),
                h("div", {"class_": "overview"}, join(tiles)) if tiles
                else h("p", {"class_": "empty-state"}, t("kap5.ueberblick.leer")))


def _expectation_kind(item: dict[str, Any]) -> str:
    return dict(EXPECTATION_KINDS).get(item.get("kind") or "", "")


def three_columns(doc: Doc) -> Markup:
    expectations = year_data(doc)["expectations"]
    outcomes = dict(OUTCOMES)
    unplanned = [e.get("text") for _, e in all_events(doc) if e.get("unplanned")]
    unplanned += [u.get("text") for u in year_data(doc).get("unplanned_custom", [])]
    if not expectations and not unplanned:
        return Markup("")

    def column(title: str, rows: list[Markup]) -> Markup:
        return h("section", None, h("h2", None, title), h("ul", None, join(rows)))

    expected = [h("li", None, e.get("text"), " ",
                  h("span", {"class_": "kind"}, _expectation_kind(e)) if e.get("kind") else None)
                for e in expectations]
    came = [h("li", {"class_": "relief" if e.get("kind") == "fear" and e.get("outcome") == "nicht_eingetreten"
                     else None},
              f"{e.get('text')} → ", outcomes.get(e.get("outcome") or "", "–")) for e in expectations]
    return h("div", {"class_": "columns3"},
             column(t("kap5.spalte.erwartet"), expected),
             column(t("kap5.spalte.eingetreten"), came),
             column(t("kap5.spalte.ungeplant"), [h("li", None, text) for text in unplanned if text]))


@register_step("dankbarkeit", "erwartet")
def step_erwartet(ctx: Context) -> Markup:
    expectations = year_data(ctx.doc)["expectations"]
    rows = [forms.radio_group("expect.outcome", f"„{e.get('text')}“ – {t('kap5.erwartet.frage')}",
                              OUTCOMES, e.get("outcome"), arg=e["id"]) for e in expectations]
    groups = events_by_month(ctx.doc)
    event_chips = h("div", {"class_": "month-chips"}, join(
        h("section", {"class_": "month-group"}, h("h3", None, month_name), h("ul", {"class_": "chips"}, join(
            h("li", None, h("button", {"type": "button", "class_": "chip", "data-action": "event_unplanned",
                                       "data-arg": f"{month}/{event['id']}",
                                       "aria-pressed": "true" if event.get("unplanned") else "false"},
                            ("✓ " if event.get("unplanned") else "+ "), chip_label(event.get("text") or "")))
            for month, event in items)))
        for month_name, items in groups)) if groups else None
    return join(
        h("p", {"class_": "lead"}, t("kap5.erwartet.uebergang")),
        join(rows) if rows else join(h("p", None, t("kap5.erwartet.nachtragen")),
                                     list_editor(ctx, EXPECTATIONS, None, t("kap1.erwartungen.frage"))),
        h("h2", None, t("kap5.ungeplant.frage")),
        help_details(t("kap5.ungeplant.hilfe")),
        event_chips,
        list_editor(ctx, UNPLANNED, None, t("kap5.ungeplant.eigene")),
        region("columns", three_columns(ctx.doc)),
    )


def _because(ctx: Context, spec: ListSpec, arg: str, item: dict[str, Any]) -> Markup:
    return forms.text_input("list.item", t("kap5.dank.weil"), item.get("because"),
                            arg=f"{arg}/{item['id']}/because", maxlength=200)


def _gratitude_rows(ctx: Context) -> Markup:
    items = year_data(ctx.doc).get("gratitude", [])
    rows = []
    for item in items:
        kind = (item.get("source") or {}).get("type", "custom")
        name, slot = ORIGINS.get(kind, ORIGINS["custom"])
        rows.append(h("li", {"class_": f"gratitude-row o{slot}"},
                      h("p", None, h("span", {"class_": "origin"}, name), " ", h("strong", None, source_label(ctx.doc, item))),
                      _because(ctx, GRATITUDE, "gratitude", item),
                      h("button", {"type": "button", "class_": "btn icon", "data-action": "list_remove",
                                   "data-arg": f"gratitude/{item['id']}",
                                   "aria-label": f"„{source_label(ctx.doc, item)}“ entfernen"}, "✕")))
    return h("ol", {"class_": "gratitude-rows"}, join(rows)) if rows else Markup("")


@register_step("dankbarkeit", "dank")
def step_dank(ctx: Context) -> Markup:
    selected = {((g.get("source") or {}).get("type"), (g.get("source") or {}).get("id"))
                for g in year_data(ctx.doc).get("gratitude", [])}
    full = len(year_data(ctx.doc).get("gratitude", [])) >= MAX_GRATITUDE
    def chips(kind: str, items: list[tuple[str, str]]) -> Markup:
        return h("ul", {"class_": "chips"}, join(h("li", None, h("button", {
            "type": "button", "class_": "chip", "data-action": "gratitude_toggle", "data-arg": f"{kind}/{item_id}",
            "aria-pressed": "true" if (kind, item_id) in selected else "false",
            "disabled": full and (kind, item_id) not in selected},
            ("✓ " if (kind, item_id) in selected else "+ "), chip_label(label))) for item_id, label in items))

    groups = []
    for kind, items in gratitude_sources(ctx.doc):
        if kind == "event":  # Ereignisse nach Monat gruppiert (UX W3)
            body = h("div", {"class_": "month-chips"}, join(
                h("section", {"class_": "month-group"}, h("h4", None, month_name),
                  chips(kind, [(e["id"], e.get("text") or "") for _, e in items]))
                for month_name, items in events_by_month(ctx.doc)))
        else:
            body = chips(kind, items)
        groups.append(h("section", {"class_": "source-group"}, h("h3", None, ORIGINS[kind][0]), body))
    return join(
        h("p", {"class_": "lead"}, t("kap5.dank.uebergang")),
        help_details(t("kap5.dank.hilfe")),
        h("h2", None, t("kap5.dank.auswahl")) if groups else None,
        join(groups),
        list_editor(ctx, GRATITUDE, None, t("kap5.dank.eigenes"), placeholder=t("kap5.dank.eigenes_platzhalter"),
                    full_text=t("kap5.dank.voll"), hide_rows=True),
        _gratitude_rows(ctx),
        region("mosaic", mosaic(ctx.doc)),
    )


@register_step("dankbarkeit", "ueberraschung")
def step_ueberraschung(ctx: Context) -> Markup:
    return forms.textarea("year.surprise", t("kap5.ueberraschung.frage"), year_data(ctx.doc).get("surprise"),
                          help=t("kap5.ueberraschung.hilfe"), rows=4)


# --- Ereignisse aus der Oberfläche ----------------------------------------------

@field("expect")
def on_expect(ctx: Context, name: str, value: object, arg: str | None) -> None:
    if name != "outcome":
        raise ModelError("Unbekanntes Feld.")
    for item in year_data(ctx.doc)["expectations"]:
        if item.get("id") == arg:
            item["outcome"] = value if value in dict(OUTCOMES) else None
            return
    raise ModelError("Erwartung nicht gefunden.")


@field("year")
def on_year(ctx: Context, name: str, value: object, arg: str | None) -> None:
    if name != "surprise":
        raise ModelError("Unbekanntes Feld.")
    year_data(ctx.doc)["surprise"] = clean_text(value, 1000)


@action("event_unplanned")
def on_event_unplanned(ctx: Context, arg: str | None) -> None:
    month, _, event_id = (arg or "").partition("/")
    for key, event in all_events(ctx.doc):
        if key == month and event.get("id") == event_id:
            event["unplanned"] = not event.get("unplanned")
            return
    raise ModelError("Ereignis nicht gefunden.")


@action("gratitude_toggle")
def on_gratitude_toggle(ctx: Context, arg: str | None) -> None:
    kind, _, item_id = (arg or "").partition("/")
    toggle_gratitude(ctx.doc, kind, item_id)
