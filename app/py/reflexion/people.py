"""Kapitel 3 – Datenlogik für Menschen und Kreise (ohne Darstellung).

Jede Person existiert einmal. Die erste Kreis-Zuordnung ist der Hauptkreis (Sektor im Plot),
weitere Zuordnungen sind Tags. Distanz: Zahl 0–10 (Runde 6), Bänder werden daraus abgeleitet.
"""

from __future__ import annotations

from typing import Any

from .model import Doc, ModelError, active_areas, clean_text, new_id, year_data

BANDS: tuple[tuple[str, str, str, float], ...] = (  # (Schlüssel, Kurzlabel, Name, Obergrenze)
    ("0-2", "bis 2", "Herzmenschen", 2), ("2-4", "2–4", "nah", 4), ("4-6", "4–6", "verbunden", 6),
    ("6-8", "6–8", "lose", 8), ("8-10", "8–10", "fern", 10),
)
STATUSES = (("contact_2026", "Kontakt 2026"), ("new_2026", "neu 2026"), ("no_contact_2026", "kein Kontakt 2026"))
DECEASED = ("deceased", "in Erinnerung")
PEOPLE_AREAS = ("familie", "freundschaften", "arbeit", "gemeinschaft", "kinder", "liebe")
INNER_DEFAULT_DISTANCE = 1.0
MAX_NAME = 60

Person = dict[str, Any]


def people(doc: Doc) -> list[Person]:
    return year_data(doc).setdefault("people", [])


def circles(doc: Doc) -> list[dict[str, Any]]:
    return year_data(doc).setdefault("circles", [])


def find_person(doc: Doc, person_id: str | None) -> Person:
    for person in people(doc):
        if person.get("id") == person_id:
            return person
    raise ModelError("Person nicht gefunden.")


def find_circle(doc: Doc, circle_id: str | None) -> dict[str, Any]:
    for circle in circles(doc):
        if circle.get("id") == circle_id:
            return circle
    raise ModelError("Kreis nicht gefunden.")


def initials(name: str) -> str:
    words = [w for w in name.replace("-", " ").split() if w]
    if not words:
        return "?"
    if len(words) == 1:
        return words[0][:2].capitalize()
    return (words[0][0] + words[-1][0]).upper()


def ensure_circles(doc: Doc) -> None:
    """Beim ersten Besuch: Kreise aus den Lebensbereichen vorbefüllen, in denen Menschen vorkommen."""
    ui = doc["ui"]
    if ui.get("circles_initialized"):
        return
    ui["circles_initialized"] = True
    if circles(doc):
        return
    for area in active_areas(doc):
        if area["id"] in PEOPLE_AREAS:
            add_circle(doc, area["label"], area["id"])


def add_circle(doc: Doc, label: object, life_area_id: str | None = None) -> dict[str, Any] | None:
    text = clean_text(label, MAX_NAME)
    if text is None:
        return None
    circle = {"id": new_id("c"), "label": text, "life_area_id": life_area_id,
              "order": len(circles(doc)) + 1}
    circles(doc).append(circle)
    return circle


def rename_circle(doc: Doc, circle_id: str, label: object) -> None:
    text = clean_text(label, MAX_NAME)
    if text:
        find_circle(doc, circle_id)["label"] = text


def delete_circle(doc: Doc, circle_id: str) -> None:
    circle = find_circle(doc, circle_id)
    for person in list(people(doc)):
        if person.get("main_circle_id") == circle_id or circle_id in person.get("tag_circle_ids", []):
            unassign(doc, person["id"], circle_id)
    circles(doc).remove(circle)


def add_person(doc: Doc, name: object, *, circle_id: str | None = None, inner: bool = False) -> Person | None:
    text = clean_text(name, MAX_NAME)
    if text is None:
        return None
    if circle_id is not None:
        find_circle(doc, circle_id)
    person = {"id": new_id("pe"), "name": text, "initials": initials(text), "main_circle_id": circle_id,
              "tag_circle_ids": [], "inner_circle": inner, "status": "contact_2026",
              "distance": INNER_DEFAULT_DISTANCE if inner else None}
    people(doc).append(person)
    return person


def rename_person(doc: Doc, person_id: str, name: object) -> None:
    text = clean_text(name, MAX_NAME)
    if text:
        person = find_person(doc, person_id)
        person["name"], person["initials"] = text, initials(text)


def person_circle_ids(person: Person) -> list[str]:
    main = [person["main_circle_id"]] if person.get("main_circle_id") else []
    return main + [c for c in person.get("tag_circle_ids", []) if c not in main]


def assign(doc: Doc, person_id: str, circle_id: str) -> None:
    person = find_person(doc, person_id)
    find_circle(doc, circle_id)
    if not person.get("main_circle_id"):
        person["main_circle_id"] = circle_id
    elif circle_id not in person_circle_ids(person):
        person.setdefault("tag_circle_ids", []).append(circle_id)


def _drop_if_orphan(doc: Doc, person: Person) -> None:
    if not person_circle_ids(person) and not person.get("inner_circle"):
        people(doc).remove(person)


def unassign(doc: Doc, person_id: str, circle_id: str) -> None:
    person = find_person(doc, person_id)
    tags = [c for c in person.get("tag_circle_ids", []) if c != circle_id]
    if person.get("main_circle_id") == circle_id:
        person["main_circle_id"] = tags.pop(0) if tags else None
    person["tag_circle_ids"] = tags
    _drop_if_orphan(doc, person)


def remove_from_inner(doc: Doc, person_id: str) -> None:
    person = find_person(doc, person_id)
    person["inner_circle"] = False
    _drop_if_orphan(doc, person)


def set_status(doc: Doc, person_id: str, value: object) -> None:
    allowed = {key for key, _ in STATUSES} | {DECEASED[0]}
    find_person(doc, person_id)["status"] = value if value in allowed else "contact_2026"


def parse_distance(value: object) -> float | None:
    """'' → None; '2,5' → 2.5; außerhalb 0–10 oder keine Zahl → ModelError."""
    text = str(value if value is not None else "").strip().replace(",", ".")
    if not text:
        return None
    try:
        number = float(text)
    except ValueError as exc:
        raise ModelError("keine Zahl") from exc
    if not 0 <= number <= 10 or number != number:
        raise ModelError("außerhalb 0–10")
    return round(number, 1)


def band_of(distance: float | None) -> str | None:
    if distance is None:
        return None
    for key, _, _, upper in BANDS:
        if distance <= upper:
            return key
    return BANDS[-1][0]


def circle_label(doc: Doc, circle_id: str | None) -> str:
    if not circle_id:
        return "ohne Kreis"
    try:
        return find_circle(doc, circle_id)["label"]
    except ModelError:
        return "ohne Kreis"


def statistics(doc: Doc) -> dict[str, Any]:
    """Nur beschreibende Zahlen (keine Normwerte)."""
    everyone = people(doc)
    by_band = {key: 0 for key, *_ in BANDS}
    for person in everyone:
        band = band_of(person.get("distance"))
        if band:
            by_band[band] += 1
    by_circle: dict[str, int] = {}
    for person in everyone:
        label = circle_label(doc, person.get("main_circle_id"))
        by_circle[label] = by_circle.get(label, 0) + 1
    return {"total": len(everyone), "inner": sum(1 for p in everyone if p.get("inner_circle")),
            "new": sum(1 for p in everyone if p.get("status") == "new_2026"),
            "by_band": by_band, "by_circle": by_circle,
            "without_distance": [p for p in everyone if p.get("distance") is None]}


