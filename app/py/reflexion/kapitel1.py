"""Kapitel 1 – Ich & Ort (Steckbrief, Erwartungen, Lebenszeit, Orte)."""

from __future__ import annotations

from datetime import date

from . import charts, forms, geo, lifetime
from .chapters import MONTH_NAMES
from .lists import ListSpec, list_editor, register_list
from .markup import Markup, h, join
from .model import (Doc, add_trip, home_labels, place_label, remove_trip, set_favorite, set_profile_field,
                    set_setting, set_visit_field, year_data)
from .registry import action, arg_index, field
from .texts import rich, t
from .views import Context, help_details, region, register_step

GENDER_OPTIONS = (("female", "weiblich"), ("male", "männlich"),
                  ("diverse", "divers"), ("not_specified", "keine Angabe"))
TABLE_OPTIONS = (("mean", "Mittelwert"), ("female", "Frauen"), ("male", "Männer"))
EXPECTATION_KINDS = (("hope", "Hoffnung"), ("fear", "Befürchtung"), ("plan", "Vorhaben"))

EXPECTATIONS = register_list(ListSpec(
    name="expectations", prefix="e", max_items=3,
    items=lambda doc, _sub: year_data(doc)["expectations"],
    extras={"kind": tuple(k for k, _ in EXPECTATION_KINDS)},
    defaults={"kind": None, "outcome": None},
))


def de_number(value: int) -> str:
    """Ganzzahl mit deutschem Tausenderpunkt."""
    return f"{value:,}".replace(",", ".")


def age_years(birth: date, today: date) -> int:
    return today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))


def profile_card(ctx: Context) -> Markup:
    """Steckbrief-Karte „Ich 2026“ (nur vorhandene Angaben)."""
    profile = ctx.doc["profile"]
    rows = []
    if profile.get("birth_date"):
        rows.append(("Alter", f"{age_years(date.fromisoformat(profile['birth_date']), ctx.today)} Jahre"))
    residence = place_label(ctx.doc, profile.get("residence_place_id"))
    if residence:
        rows.append(("Wohnort", residence))
    homes = [label for label in home_labels(ctx.doc) if label]
    if homes:
        rows.append(("Heimat", ", ".join(homes)))
    title = f"{profile['name']} 2026" if profile.get("name") else "Ich 2026"
    if not rows and not profile.get("name"):
        return Markup("")
    return h("section", {"class_": "card profile-card", "aria-label": "Steckbrief"},
             h("h2", None, title),
             h("dl", None, join(join(h("dt", None, k), h("dd", None, v)) for k, v in rows)))


def _table_choice(ctx: Context) -> Markup:
    if ctx.doc["profile"].get("gender") not in ("diverse", "not_specified"):
        return Markup("")
    current = ctx.doc["settings"].get("lifetime_table")
    return forms.radio_group(
        "settings.lifetime_table", "Welche Statistik sollen wir für deine Lebenszeit verwenden?",
        TABLE_OPTIONS, current if current in ("female", "male", "mean") else "mean",
        help="Die amtliche Sterbetafel gibt es nur für Frauen und Männer. Der Mittelwert liegt dazwischen.")


@register_step("ich_ort", "ueber_dich")
def step_ueber_dich(ctx: Context) -> Markup:
    profile = ctx.doc["profile"]
    homes = home_labels(ctx.doc)
    # UX W9: nur so viele Heimat-Felder wie belegt, mindestens eins; weitere per Knopf.
    filled = max((i + 1 for i, label in enumerate(homes) if label), default=0)
    shown = min(len(homes), max(1, filled, ctx.doc["ui"].get("home_slots", 1)))
    return join(
        place_datalist(),
        help_details("Alles ist freiwillig und bleibt verschlüsselt auf deinem Gerät."),
        forms.text_input("profile.name", "Wie sollen wir dich nennen?", profile.get("name"),
                         help="Wird nur für Überschriften genutzt, z. B. „Lenas Jahr 2026“."),
        forms.text_input("profile.birth_date", "Wann bist du geboren?", profile.get("birth_date"),
                         input_type="date",
                         help="Brauchen wir für deine Lebenszeit-Grafik."),
        forms.radio_group("profile.gender", "Welches Geschlecht hast du?", GENDER_OPTIONS,
                          profile.get("gender"),
                          help="Wird nur für die statistische Lebenserwartung verwendet."),
        region("table-choice", _table_choice(ctx)),
        forms.text_input("profile.residence", "Wo wohnst du?",
                         place_label(ctx.doc, profile.get("residence_place_id")),
                         help="Stadt oder Ort reicht.", datalist="place-options"),
        h("fieldset", {"class_": "field"},
          h("legend", None, "Wo ist deine Heimat?"),
          h("p", {"class_": "help"}, "Wo du herkommst oder wo du dich verwurzelt fühlst – gern auch mehrere Orte."),
          join(forms.text_input("profile.home", f"Heimat {i + 1}", homes[i], arg=i, datalist="place-options")
               for i in range(shown)),
          forms.button("+ weiteren Ort", "home_more", extra={"data-focus": forms.field_id("profile.home", shown)})
          if shown < len(homes) else None),
        region("profile-card", profile_card(ctx)),
    )


@field("profile")
def on_profile(ctx: Context, name: str, value: object, arg: str | None) -> None:
    set_profile_field(ctx.doc, name, value, arg_index(arg), ctx.today)


@field("settings")
def on_settings(ctx: Context, name: str, value: object, arg: str | None) -> None:
    set_setting(ctx.doc, name, value)


def _kind_select(ctx: Context, spec: ListSpec, arg: str, item: dict) -> Markup:
    return forms.select("list.item", "Typ", EXPECTATION_KINDS, item.get("kind"),
                        arg=f"{arg}/{item['id']}/kind", empty_label="+ Typ", label_hidden=True)


@register_step("ich_ort", "erwartungen")
def step_erwartungen(ctx: Context) -> Markup:
    return join(
        help_details(t("kap1.erwartungen.hilfe")),
        list_editor(ctx, EXPECTATIONS, None, t("kap1.erwartungen.frage"),
                    placeholder=t("kap1.erwartungen.platzhalter"), extras=_kind_select),
    )


def lifetime_for(doc: Doc, today: date) -> lifetime.Lifetime | None:
    birth = doc["profile"].get("birth_date")
    if not birth:
        return None
    table = lifetime.choose_table(doc["profile"].get("gender"), doc["settings"].get("lifetime_table"))
    return lifetime.compute(date.fromisoformat(birth), today, table)


def lifetime_figure(doc: Doc, today: date, *, mini: bool = False) -> Markup:
    """Text + Grafik (auch für Kapitel 5 und den Bericht). ``mini``: nur kleine Grafik und gelebte Tage."""
    life = lifetime_for(doc, today)
    if life is None:
        return Markup("")
    show_remaining = bool(doc["settings"].get("lifetime_show_remaining", True))
    if mini:
        return h("figure", {"class_": "chart mini"}, charts.lifetime_svg(life, show_remaining=show_remaining),
                 h("figcaption", None, f"{de_number(life.lived_days)} Tage gelebt"))
    caption = (rich("kap1.lebenszeit.text", gelebte_tage=de_number(life.lived_days),
                    rest_tage=de_number(life.remaining_days_rounded))
               if show_remaining else rich("kap1.lebenszeit.text_nur_gelebt",
                                           gelebte_tage=de_number(life.lived_days)))
    # UX W2: Text mit den Zahlen vor der Grafik; ab 1100 px nebeneinander.
    return h("figure", {"class_": "chart wide lifetime-figure"},
             h("figcaption", None, caption, h("p", {"class_": "small"}, t("kap1.lebenszeit.quelle"))),
             charts.lifetime_svg(life, show_remaining=show_remaining))


@register_step("ich_ort", "lebenszeit")
def step_lebenszeit(ctx: Context) -> Markup:
    if not ctx.doc["profile"].get("birth_date"):
        return h("p", {"class_": "empty-state"}, t("kap1.lebenszeit.ohne_geburtsdatum"))
    if not year_data(ctx.doc)["lifetime"].get("shown"):
        return join(h("p", None, t("kap1.lebenszeit.intro")),
                    forms.button(t("kap1.lebenszeit.button"), "lifetime_show", kind="primary"))
    return join(
        help_details(t("kap1.lebenszeit.info")),
        forms.checkbox("settings.lifetime_only_lived", t("kap1.lebenszeit.nur_gelebt"),
                       not ctx.doc["settings"].get("lifetime_show_remaining", True)),
        region("lifetime", lifetime_figure(ctx.doc, ctx.today)),
    )


@action("home_more")
def on_home_more(ctx: Context, arg: str | None) -> None:
    ctx.doc["ui"]["home_slots"] = min(len(home_labels(ctx.doc)), ctx.doc["ui"].get("home_slots", 1) + 1)


@action("lifetime_show")
def on_lifetime_show(ctx: Context, arg: str | None) -> None:
    year_data(ctx.doc)["lifetime"]["shown"] = True
    year_data(ctx.doc)["lifetime"]["life_table_source"] = lifetime.life_table()["tafel"]


# --- 1.4 Orte & Karte ---------------------------------------------------------------

def place_datalist() -> Markup:
    return h("datalist", {"id": "place-options"}, join(h("option", {"value": label}) for label in geo.option_labels()))


def _visit_month(visit: dict) -> str | None:
    start = visit.get("date_from") or ""
    return start[5:7] if len(start) == 7 else None


def _trip_row(doc: Doc, visit: dict) -> Markup:
    place = next((p for p in doc["places"] if p.get("id") == visit.get("place_id")), {})
    vid = visit["id"]
    exact = len(visit.get("date_from") or "") == 10
    month_options = tuple((f"{i:02d}", name) for i, name in enumerate(MONTH_NAMES, start=1))
    return h("li", {"class_": "trip-row"},
             h("span", None, h("strong", None, place.get("label")),
               h("span", {"class_": "nopin"}, " · ", t("kap1.orte.ohne_pin")) if place.get("lat") is None else None),
             forms.select("visit.month", t("kap1.orte.monat"), month_options, _visit_month(visit), arg=vid,
                          empty_label=t("kap1.orte.monat") + " …", label_hidden=True),
             h("button", {"type": "button", "class_": "btn icon", "data-action": "trip_remove", "data-arg": vid,
                          "aria-label": f"„{place.get('label')}“ entfernen"}, "✕"),
             h("details", {"open": exact}, h("summary", None, t("kap1.orte.genau")),
               h("div", {"class_": "trip-dates"},
                 forms.text_input("visit.date_from", t("kap1.orte.von"), visit.get("date_from") if exact else None,
                                  arg=vid, input_type="date"),
                 forms.text_input("visit.date_to", t("kap1.orte.bis"),
                                  visit.get("date_to") if exact else None, arg=vid, input_type="date"))))


def map_pins(doc: Doc) -> tuple[list[charts.MapPin], list[str]]:
    """Pins für die Karte und Orte außerhalb des Ausschnitts bzw. ohne Koordinaten."""
    profile = doc["profile"]
    kinds: dict[str, list[str]] = {}
    if profile.get("residence_place_id"):
        kinds.setdefault(profile["residence_place_id"], []).append("residence")
    for pid in profile.get("home_place_ids") or []:
        if pid:
            kinds.setdefault(pid, []).append("home")
    for visit in year_data(doc).get("place_visits", []):
        kinds.setdefault(visit["place_id"], []).append("trip")
    favorite = (year_data(doc).get("favorite_place") or {}).get("place_id")
    if favorite:
        kinds.setdefault(favorite, []).append("favorite")
    names = {"residence": "Wohnort", "home": "Heimat", "trip": "Reise", "favorite": "Lieblingsort"}
    pins, outside = [], []
    for place in doc["places"]:
        place_kinds = kinds.get(place["id"])
        if not place_kinds:
            continue
        point = geo.project(place["lat"], place["lon"]) if place.get("lat") is not None else None
        if point is None:
            outside.append(place["label"])
            continue
        title = f"{place['label']} ({', '.join(names[k] for k in dict.fromkeys(place_kinds))})"
        for kind in dict.fromkeys(place_kinds):
            pins.append(charts.MapPin(point[0], point[1], kind, title))
    return pins, outside


def map_figure(doc: Doc) -> Markup:
    pins, outside = map_pins(doc)
    if not pins and not outside:
        return h("p", {"class_": "empty-state"}, t("kap1.karte.leer"))
    data = geo.europe_map()
    return h("figure", {"class_": "chart map"},
             charts.europe_map_svg(data["countries"], data["width"], data["height"], pins),
             h("figcaption", None,
               h("p", None, t("kap1.karte.ausserhalb", orte=", ".join(outside))) if outside else None,
               h("p", {"class_": "small"}, t("kap1.karte.quelle"))))


@register_step("ich_ort", "orte")
def step_orte(ctx: Context) -> Markup:
    trips = year_data(ctx.doc).get("place_visits", [])
    favorite = year_data(ctx.doc).get("favorite_place") or {}
    referenced = {v["place_id"] for v in trips}
    for pid in [ctx.doc["profile"].get("residence_place_id"), *(ctx.doc["profile"].get("home_place_ids") or [])]:
        if pid:
            referenced.add(pid)
    choices = [(p["id"], p["label"]) for p in ctx.doc["places"] if p["id"] in referenced]
    draft = ctx.doc["ui"].setdefault("drafts", {}).get("trip", "")
    return join(
        place_datalist(),
        help_details(t("kap1.orte.hilfe")),
        h("div", {"class_": "list-editor"},
          h("label", {"for": "f-trip-draft", "class_": "list-label"}, t("kap1.orte.frage")),
          h("div", {"class_": "list-add"},
            h("input", {"type": "text", "id": "f-trip-draft", "list": "place-options", "value": draft,
                        "maxlength": 80, "autocomplete": "off", "placeholder": t("kap1.orte.platzhalter"),
                        "data-field": "trip.draft", "data-enter-action": "trip_add"}),
            forms.button("Hinzufügen", "trip_add", extra={"data-focus": "f-trip-draft"}))),
        h("ul", {"class_": "list-rows"}, join(_trip_row(ctx.doc, v) for v in trips)) if trips else None,
        h("h2", None, t("kap1.lieblingsort.frage")),
        h("p", {"class_": "help"}, t("kap1.lieblingsort.hilfe")),
        forms.select("favorite.place_id", "Lieblingsort", choices, favorite.get("place_id"), empty_label="–",
                     label_hidden=True) if choices else None,
        forms.text_input("favorite.why", t("kap1.lieblingsort.warum"), favorite.get("why"), maxlength=200),
        region("map", map_figure(ctx.doc)),
    )


@field("trip")
def on_trip_draft(ctx: Context, name: str, value: object, arg: str | None) -> None:
    ctx.doc["ui"].setdefault("drafts", {})["trip"] = str(value)[:80]


@action("trip_add")
def on_trip_add(ctx: Context, arg: str | None) -> None:
    drafts = ctx.doc["ui"].setdefault("drafts", {})
    if add_trip(ctx.doc, drafts.get("trip")):
        drafts["trip"] = ""


@action("trip_remove")
def on_trip_remove(ctx: Context, arg: str | None) -> None:
    remove_trip(ctx.doc, arg or "")


@field("visit")
def on_visit(ctx: Context, name: str, value: object, arg: str | None) -> None:
    set_visit_field(ctx.doc, arg or "", name, value)


@field("favorite")
def on_favorite(ctx: Context, name: str, value: object, arg: str | None) -> None:
    set_favorite(ctx.doc, name, value)
