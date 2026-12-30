"""Kapitel 3 – Menschen (innerer Kreis, Kreise, Menschen je Kreis, Distanz, Netzwerk, Reflexion)."""

from __future__ import annotations

from . import charts, forms
from .markup import Markup, h, join
from .model import Doc, ModelError, clean_text, year_data
from .people import (BANDS, DECEASED, STATUSES, add_circle, add_person, assign, band_of, circle_label, circles,
                     delete_circle, ensure_circles, find_person, parse_distance, people, person_circle_ids,
                     remove_from_inner, rename_circle, rename_person, set_status, statistics, unassign)
from .registry import action, field
from .texts import t
from .views import Context, help_details, region, register_step


def _drafts(doc: Doc) -> dict[str, str]:
    return doc["ui"].setdefault("drafts", {})


def _add_row(draft_key: str, field_name: str, arg: str, label: str, enter_action: str,
             placeholder: str, value: str) -> Markup:
    input_id = forms.field_id(field_name, arg)
    return h("div", {"class_": "list-editor"},
             h("label", {"for": input_id, "class_": "list-label"}, label),
             h("div", {"class_": "list-add"},
               h("input", {"type": "text", "id": input_id, "maxlength": 60, "value": value,
                           "placeholder": placeholder, "autocomplete": "off", "data-field": field_name,
                           "data-arg": arg, "data-enter-action": enter_action}),
               forms.button("Hinzufügen", enter_action, arg=arg, extra={"data-focus": input_id})))


def _chip(label: str, action_name: str, arg: str, aria: str) -> Markup:
    return h("li", {"class_": "chip static"}, label,
             h("button", {"type": "button", "class_": "chip-remove", "data-action": action_name, "data-arg": arg,
                          "aria-label": aria}, "✕"))


# --- 3.1 Innerer Kreis ---------------------------------------------------------------

@register_step("menschen", "innerer_kreis")
def step_innerer_kreis(ctx: Context) -> Markup:
    inner = [p for p in people(ctx.doc) if p.get("inner_circle")]
    return join(
        help_details(t("kap3.innerer.hilfe")),
        _add_row("person/inner", "people.draft", "inner", t("kap3.innerer.frage"), "person_add",
                 t("kap3.name_platzhalter"), _drafts(ctx.doc).get("person/inner", "")),
        h("ul", {"class_": "chips"}, join(_chip(p["name"], "inner_remove", p["id"], f"{p['name']} entfernen")
                                          for p in inner)) if inner else None,
    )


# --- 3.2 Kreise ------------------------------------------------------------------------

@register_step("menschen", "kreise")
def step_kreise(ctx: Context) -> Markup:
    ensure_circles(ctx.doc)
    rows = [h("li", {"class_": "list-row"},
              h("label", {"class_": "sr-only", "for": forms.field_id("circle.label", c["id"])}, "Kreisname"),
              h("input", {"type": "text", "id": forms.field_id("circle.label", c["id"]), "value": c["label"],
                          "maxlength": 60, "data-field": "circle.label", "data-arg": c["id"]}),
              h("button", {"type": "button", "class_": "btn icon", "data-action": "circle_delete",
                           "data-arg": c["id"], "aria-label": f"Kreis „{c['label']}“ löschen"}, "✕"))
            for c in circles(ctx.doc)]
    return join(
        h("p", None, t("kap3.kreise.frage")),
        help_details(t("kap3.kreise.hilfe")),
        h("ul", {"class_": "list-rows"}, join(rows)) if rows else None,
        _add_row("circle", "circles.draft", "new", t("kap3.kreise.neu"), "circle_add",
                 t("kap3.kreise.neu_platzhalter"), _drafts(ctx.doc).get("circle", "")),
    )


# --- 3.3 Menschen je Kreis --------------------------------------------------------------

def _status_options(doc: Doc, current: str | None) -> tuple[tuple[str, str], ...]:
    if doc["settings"].get("people_show_deceased") or current == DECEASED[0]:
        return STATUSES + (DECEASED,)
    return STATUSES


def _person_row(ctx: Context, person: dict, circle_id: str) -> Markup:
    others = [circle_label(ctx.doc, c) for c in person_circle_ids(person) if c != circle_id]
    role = "Hauptkreis" if person.get("main_circle_id") == circle_id else "weiterer Kreis"
    return h("li", {"class_": "person-row"},
             h("span", {"class_": "name"}, person["name"]),
             h("span", {"class_": "tags"}, role + (f" · auch: {', '.join(others)}" if others else "")),
             forms.select("person.status", t("kap3.status.label"), _status_options(ctx.doc, person.get("status")),
                          person.get("status"), arg=f"{person['id']}/{circle_id}", label_hidden=True),
             h("button", {"type": "button", "class_": "btn icon", "data-action": "unassign",
                          "data-arg": f"{person['id']}/{circle_id}",
                          "aria-label": f"{person['name']} aus „{circle_label(ctx.doc, circle_id)}“ entfernen"}, "✕"))


def _circle_block(ctx: Context, circle: dict) -> Markup:
    members = [p for p in people(ctx.doc) if circle["id"] in person_circle_ids(p)]
    quick = [p for p in people(ctx.doc) if p.get("inner_circle") and circle["id"] not in person_circle_ids(p)]
    return h("section", {"class_": "circle-block"},
             h("h2", None, circle["label"]),
             _add_row(f"person/{circle['id']}", "people.draft", circle["id"],
                      t("kap3.menschen.frage", kreis=circle["label"]), "person_add", t("kap3.name_platzhalter"),
                      _drafts(ctx.doc).get(f"person/{circle['id']}", "")),
             join(h("p", {"class_": "help"}, t("kap3.menschen.schnellwahl")),
                  h("ul", {"class_": "chips"}, join(
                      h("li", None, h("button", {"type": "button", "class_": "chip", "aria-pressed": "false",
                                                 "data-action": "assign", "data-arg": f"{p['id']}/{circle['id']}"},
                                      "+ ", p["name"])) for p in quick))) if quick else None,
             h("ul", {"class_": "list-rows"}, join(_person_row(ctx, p, circle["id"]) for p in members))
             if members else None)


@register_step("menschen", "menschen")
def step_menschen(ctx: Context) -> Markup:
    ensure_circles(ctx.doc)
    if not circles(ctx.doc):
        return h("p", {"class_": "empty-state"}, t("kap3.menschen.keine_kreise"))
    return join(
        help_details(t("kap3.menschen.hilfe")),
        h("details", {"class_": "help"}, h("summary", None, t("kap3.status.weitere")),
          forms.checkbox("settings.people_show_deceased", t("kap3.status.verstorben_anbieten"),
                         bool(ctx.doc["settings"].get("people_show_deceased")))),
        join(_circle_block(ctx, c) for c in circles(ctx.doc)),
    )


# --- 3.4 Distanz (Runde 6: ein Zahlenfeld pro Person, Tab/Enter → nächste Person) ----------

def _distance_errors(doc: Doc) -> dict[str, bool]:
    return doc["ui"].setdefault("distance_errors", {})


def _band_cell(distance: float | None, invalid: bool | None) -> Markup:
    """Bandname live neben dem Distanzfeld; ⚠ bei ungültiger Eingabe (Leitfaden §15)."""
    if invalid:
        return h("span", {"class_": "band-name invalid"}, "⚠ 0 bis 10")
    if distance is None:
        return h("span", {"class_": "band-name empty"}, "keine Angabe")
    name = next(label for key, _, label, _ in BANDS if key == band_of(distance))
    return h("span", {"class_": "band-name"}, name[:1].upper() + name[1:])


@register_step("menschen", "distanz")
def step_distanz(ctx: Context) -> Markup:
    everyone = people(ctx.doc)
    if not everyone:
        return h("p", {"class_": "empty-state"}, t("kap3.distanz.leer"))
    errors = _distance_errors(ctx.doc)
    ids = [forms.field_id("person.distance", p["id"]) for p in everyone]
    rows = []
    for index, person in enumerate(everyone):
        value = person.get("distance")
        rows.append(h("tr", None,
                      h("th", {"scope": "row"}, person["name"]),
                      h("td", None, circle_label(ctx.doc, person.get("main_circle_id"))),
                      h("td", None, h("input", {
                          "type": "text", "inputmode": "decimal", "id": ids[index], "autocomplete": "off",
                          "value": f"{value:g}".replace(".", ",") if value is not None else "",
                          "aria-label": f"Distanz zu {person['name']} (0 bis 10)",
                          "aria-invalid": "true" if errors.get(person["id"]) else None,
                          "data-field": "person.distance", "data-arg": person["id"], "data-commit": "change",
                          "data-enter-next": ids[index + 1] if index + 1 < len(ids) else None})),
                      h("td", None, region(f"band-{person['id']}", _band_cell(value, errors.get(person["id"]))))))
    messages = [t("kap3.distanz.fehler", name=p["name"]) for p in everyone if errors.get(p["id"])]
    return join(
        h("p", None, t("kap3.distanz.frage")),
        help_details(t("kap3.distanz.hilfe")),
        h("p", {"class_": "help"}, t("kap3.distanz.baender")),
        region("distance-errors", h("div", {"role": "status"},
                                    join(h("p", {"class_": "field-error"}, "⚠ ", m) for m in messages))),
        h("table", {"class_": "distance"},
          h("thead", None, h("tr", None, h("th", {"scope": "col"}, "Name"), h("th", {"scope": "col"}, "Hauptkreis"),
                             h("th", {"scope": "col"}, "Distanz 0–10"), h("th", {"scope": "col"}, "Band"))),
          h("tbody", None, join(rows))),
    )


# --- 3.5 Netzwerk --------------------------------------------------------------------------

def network_nodes(doc: Doc, hidden_bands: set[str]) -> tuple[list[str], list[charts.NetNode]]:
    anonymous = doc["settings"].get("people_display") == "anonymous"
    sector_ids = [c["id"] for c in circles(doc)]
    if any(not p.get("main_circle_id") for p in people(doc)):
        sector_ids.append(None)
    sectors = [circle_label(doc, cid) for cid in sector_ids]
    nodes = []
    for number, person in enumerate(people(doc), start=1):
        distance = person.get("distance")
        if distance is None or band_of(distance) in hidden_bands:
            continue
        sector = sector_ids.index(person.get("main_circle_id") or None)
        label = str(number) if anonymous else person.get("initials") or "?"
        nodes.append(charts.NetNode(label, f"Person {number}" if anonymous else person["name"], sector,
                                    distance, person.get("status") or "contact_2026"))
    return sectors, nodes


def network_figure(doc: Doc) -> Markup:
    if not people(doc):
        return h("p", {"class_": "empty-state"}, t("kap3.netz.leer"))
    hidden = set(doc["settings"].get("network_hidden_bands") or [])
    sectors, nodes = network_nodes(doc, hidden)
    return h("figure", {"class_": "chart network"}, charts.network_svg(sectors, nodes))


def network_stats(doc: Doc) -> Markup:
    stats = statistics(doc)
    if not stats["total"]:
        return Markup("")
    band_rows = [h("tr", None, h("th", {"scope": "row"}, f"{short} ({name})"), h("td", None, stats["by_band"][key]))
                 for key, short, name, _ in BANDS]
    circle_rows = [h("tr", None, h("th", {"scope": "row"}, label), h("td", None, count))
                   for label, count in stats["by_circle"].items()]
    anonymous = doc["settings"].get("people_display") == "anonymous"
    missing = [p["name"] if not anonymous else "…" for p in stats["without_distance"]]
    return join(
        h("table", {"class_": "stats"}, h("caption", None, "Menschen je Distanz"), h("tbody", None, join(band_rows))),
        h("table", {"class_": "stats"}, h("caption", None, "Menschen je Kreis"), h("tbody", None, join(circle_rows))),
        h("p", None, f"Insgesamt {stats['total']} Menschen · innerer Kreis {stats['inner']} · neu 2026 {stats['new']}"),
        h("p", {"class_": "help"}, t("kap3.netz.ohne_distanz", namen=", ".join(missing))) if missing else None,
        h("p", None, t("kap3.netz.klein")) if stats["total"] < 10 else None,
    )


@register_step("menschen", "netzwerk")
def step_netzwerk(ctx: Context) -> Markup:
    stats = statistics(ctx.doc)
    hidden = set(ctx.doc["settings"].get("network_hidden_bands") or [])
    band_filter = h("div", {"class_": "band-filter"}, h("p", {"class_": "list-label"}, t("kap3.netz.filter")),
                    h("ul", {"class_": "chips"}, join(
                        h("li", None, h("button", {"type": "button", "class_": "chip", "data-action": "band_toggle",
                                                   "data-arg": key, "aria-pressed": "false" if key in hidden else "true"},
                                        ("✓ " if key not in hidden else ""), f"{short} ({stats['by_band'][key]})"))
                        for key, short, _, _ in BANDS)))
    return join(
        forms.checkbox("settings.people_anonymous", t("kap3.netz.anonym"),
                       ctx.doc["settings"].get("people_display") == "anonymous"),
        band_filter if stats["total"] else None,
        region("network", network_figure(ctx.doc), network_stats(ctx.doc)),
    )


# --- 3.6 Reflexion ------------------------------------------------------------------------

def _reflection(doc: Doc) -> dict:
    return year_data(doc).setdefault("people_reflection", {"noticed": None, "closer_to": [], "more_distance": [],
                                                            "more_distance_text": None})


def _people_toggle(doc: Doc, key: str, action_name: str) -> Markup:
    selected = set(_reflection(doc).get(key) or [])
    # Verstorbene nicht für „näherkommen“/„Abstand“ anbieten – außer sie sind schon gewählt (Psychologie R2).
    offered = [p for p in people(doc) if p.get("status") != DECEASED[0] or p["id"] in selected]
    return h("ul", {"class_": "chips"}, join(
        h("li", None, h("button", {"type": "button", "class_": "chip", "data-action": action_name, "data-arg": p["id"],
                                   "aria-pressed": "true" if p["id"] in selected else "false"},
                        ("✓ " if p["id"] in selected else "+ "), p["name"])) for p in offered))


@register_step("menschen", "reflexion")
def step_reflexion(ctx: Context) -> Markup:
    data = _reflection(ctx.doc)
    return join(
        forms.textarea("reflect.noticed", t("kap3.reflexion.auffaellt"), data.get("noticed"), rows=3),
        h("h2", None, t("kap3.reflexion.naeher")), _people_toggle(ctx.doc, "closer_to", "reflect_closer"),
        h("h2", None, t("kap3.reflexion.abstand")), h("p", {"class_": "help"}, t("kap3.reflexion.abstand_hilfe")),
        _people_toggle(ctx.doc, "more_distance", "reflect_distance"),
        forms.textarea("reflect.more_distance_text", t("kap3.reflexion.abstand_text"),
                       data.get("more_distance_text"), rows=2),
    )


# --- Ereignisse --------------------------------------------------------------------------

@field("people")
def on_people_draft(ctx: Context, name: str, value: object, arg: str | None) -> None:
    _drafts(ctx.doc)[f"person/{arg}"] = str(value)[:60]


@field("circles")
def on_circle_draft(ctx: Context, name: str, value: object, arg: str | None) -> None:
    _drafts(ctx.doc)["circle"] = str(value)[:60]


@field("circle")
def on_circle_label(ctx: Context, name: str, value: object, arg: str | None) -> None:
    rename_circle(ctx.doc, arg or "", value)


@field("person")
def on_person(ctx: Context, name: str, value: object, arg: str | None) -> None:
    person_id = (arg or "").split("/")[0]  # Status-Felder tragen zusätzlich die Kreis-ID
    if name == "status":
        set_status(ctx.doc, person_id, value)
    elif name == "name":
        rename_person(ctx.doc, person_id, value)
    elif name == "distance":
        person = find_person(ctx.doc, person_id)
        try:
            person["distance"] = parse_distance(value)
            _distance_errors(ctx.doc).pop(person_id, None)
        except ModelError:
            _distance_errors(ctx.doc)[person_id] = True
    else:
        raise ModelError("Unbekanntes Feld.")


@field("reflect")
def on_reflect(ctx: Context, name: str, value: object, arg: str | None) -> None:
    if name not in ("noticed", "more_distance_text"):
        raise ModelError("Unbekanntes Feld.")
    _reflection(ctx.doc)[name] = clean_text(value, 1000)


@action("person_add")
def on_person_add(ctx: Context, arg: str | None) -> None:
    key = f"person/{arg}"
    inner = arg == "inner"
    if add_person(ctx.doc, _drafts(ctx.doc).get(key), circle_id=None if inner else arg, inner=inner):
        _drafts(ctx.doc)[key] = ""


@action("circle_add")
def on_circle_add(ctx: Context, arg: str | None) -> None:
    if add_circle(ctx.doc, _drafts(ctx.doc).get("circle")):
        _drafts(ctx.doc)["circle"] = ""


@action("circle_delete")
def on_circle_delete(ctx: Context, arg: str | None) -> None:
    delete_circle(ctx.doc, arg or "")


@action("assign")
def on_assign(ctx: Context, arg: str | None) -> None:
    person_id, _, circle_id = (arg or "").partition("/")
    assign(ctx.doc, person_id, circle_id)


@action("unassign")
def on_unassign(ctx: Context, arg: str | None) -> None:
    person_id, _, circle_id = (arg or "").partition("/")
    unassign(ctx.doc, person_id, circle_id)


@action("inner_remove")
def on_inner_remove(ctx: Context, arg: str | None) -> None:
    remove_from_inner(ctx.doc, arg or "")


@action("band_toggle")
def on_band_toggle(ctx: Context, arg: str | None) -> None:
    if arg not in {key for key, *_ in BANDS}:
        raise ModelError("Unbekanntes Band.")
    hidden = set(ctx.doc["settings"].get("network_hidden_bands") or [])
    hidden ^= {arg}
    ctx.doc["settings"]["network_hidden_bands"] = sorted(hidden)


def _toggle_reflection(doc: Doc, key: str, person_id: str) -> None:
    find_person(doc, person_id)
    selected = _reflection(doc).setdefault(key, [])
    if person_id in selected:
        selected.remove(person_id)
    else:
        selected.append(person_id)


@action("reflect_closer")
def on_reflect_closer(ctx: Context, arg: str | None) -> None:
    _toggle_reflection(ctx.doc, "closer_to", arg or "")


@action("reflect_distance")
def on_reflect_distance(ctx: Context, arg: str | None) -> None:
    _toggle_reflection(ctx.doc, "more_distance", arg or "")
