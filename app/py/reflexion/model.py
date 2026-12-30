"""Datenmodell (Klartext-Dokument, nur im Speicher) – Schema-Version, Migration, Normalisierung.

Struktur siehe docs/releases/release-1.md („Datenmodell“). Grundsätze:
fehlende Werte sind ``None`` bzw. fehlen, nie 0; Abwählen setzt ``active: False``;
jahresbezogene Daten liegen unter ``years["2026"]``.
"""

from __future__ import annotations

import copy
import secrets
from datetime import date, datetime, timezone
from typing import Any

from . import geo
from .chapters import CHAPTER_IDS, CHAPTER_STATES, get_chapter

SCHEMA = 1
YEAR = "2026"
GENDERS = ("female", "male", "diverse", "not_specified")
LIFE_TABLES = ("auto", "female", "male", "mean")
MAX_TEXT = 500
MAX_SHORT = 80

Doc = dict[str, Any]

# Vorschlagsliste Kapitel 2 (docs/konzept_kapitel.md 2.1): (id, Label, vorausgewählt)
LIFE_AREA_PRESETS: tuple[tuple[str, str, bool], ...] = (
    ("gesundheit", "Gesundheit & Körper", True),
    ("innere_balance", "Innere Balance", True),
    ("familie", "Familie", True),
    ("freundschaften", "Freundschaften", True),
    ("arbeit", "Arbeit, Ausbildung & Studium", True),
    ("finanzen", "Finanzen", True),
    ("freizeit", "Freizeit & Hobbys", True),
    ("wachstum", "Lernen & Wachstum", True),
    ("liebe", "Liebe & Partnerschaft", False),
    ("zuhause", "Zuhause & Wohnen", False),
    ("sinn", "Sinn & Spiritualität", False),
    ("gemeinschaft", "Engagement & Gemeinschaft", False),
    ("kinder", "Kinder & Elternsein", False),
    ("kreativitaet", "Kreativität", False),
)


class ModelError(ValueError):
    """Dokument ist ungültig oder hat eine unbekannte Schema-Version."""


def new_id(prefix: str) -> str:
    return f"{prefix}-{secrets.token_hex(6)}"


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def clean_text(value: object, limit: int = MAX_TEXT) -> str | None:
    """Trimmt Text, begrenzt die Länge; leer → None."""
    if not isinstance(value, str):
        return None
    text = value.strip()[:limit]
    return text or None


def _preset_areas() -> list[dict[str, Any]]:
    return [
        {"id": area_id, "label": label, "source": "preset", "active": active,
         "order": order, "color": order - 1}
        for order, (area_id, label, active) in enumerate(LIFE_AREA_PRESETS, start=1)
    ]


def empty_year() -> dict[str, Any]:
    return {"expectations": [], "life_wheel": {}, "lifetime": {"shown": False}}


def new_document(timestamp: str | None = None) -> Doc:
    stamp = timestamp or now_iso()
    return {
        "schema": SCHEMA,
        "created_at": stamp,
        "updated_at": stamp,
        "ui": {
            "current": {"chapter": CHAPTER_IDS[0], "step": get_chapter(CHAPTER_IDS[0]).steps[0].id},
            "chapters": {cid: "offen" for cid in CHAPTER_IDS},
        },
        "settings": {"lifetime_show_remaining": True, "lifetime_table": "auto",
                     "pdf_include_birth_date": False, "people_display": "initials",
                     "people_show_deceased": False, "network_hidden_bands": []},
        "profile": {"name": None, "birth_date": None, "gender": None,
                    "residence_place_id": None, "home_place_ids": []},
        "places": [],
        "life_areas": _preset_areas(),
        "years": {YEAR: empty_year()},
    }


def migrate(doc: Doc) -> Doc:
    """Bringt ein Dokument auf die aktuelle Schema-Version (Migrationspfad ab Tag 1)."""
    version = doc.get("schema")
    if version == SCHEMA:
        return doc
    raise ModelError(f"Unbekannte Schema-Version: {version!r}")


def _merge_defaults(target: dict[str, Any], defaults: dict[str, Any]) -> None:
    for key, value in defaults.items():
        if key not in target or (isinstance(value, dict) and not isinstance(target[key], dict)):
            target[key] = copy.deepcopy(value)
        elif isinstance(value, dict):
            _merge_defaults(target[key], value)


def _normalize_ui(ui: dict[str, Any]) -> None:
    states = ui["chapters"]
    for cid in CHAPTER_IDS:
        if states.get(cid) not in CHAPTER_STATES:
            states[cid] = "offen"
    current = ui["current"]
    chapter = get_chapter(str(current.get("chapter")))
    current["chapter"] = chapter.id
    current["step"] = chapter.steps[chapter.step_index(str(current.get("step")))].id


def normalize(raw: object) -> Doc:
    """Prüft und vervollständigt ein Dokument (z. B. nach Import). Unbekannte Felder bleiben."""
    if not isinstance(raw, dict):
        raise ModelError("Das Dokument ist kein JSON-Objekt.")
    doc = migrate(copy.deepcopy(raw))
    _merge_defaults(doc, new_document(doc.get("created_at") if isinstance(doc.get("created_at"), str) else None))
    for key in ("places", "life_areas"):
        if not isinstance(doc[key], list):
            raise ModelError(f"Feld {key!r} muss eine Liste sein.")
    if not isinstance(doc["years"], dict):
        raise ModelError("Feld 'years' muss ein Objekt sein.")
    _merge_defaults(doc["years"].setdefault(YEAR, {}), empty_year())
    _normalize_ui(doc["ui"])
    return doc


def year_data(doc: Doc) -> dict[str, Any]:
    return doc["years"][YEAR]


def touch(doc: Doc, chapter_id: str) -> None:
    """Markiert eine Änderung: Zeitstempel und Kapitelstatus (offen → begonnen)."""
    doc["updated_at"] = now_iso()
    if doc["ui"]["chapters"].get(chapter_id) == "offen":
        doc["ui"]["chapters"][chapter_id] = "begonnen"


# --- Orte -----------------------------------------------------------------

def place_label(doc: Doc, place_id: str | None) -> str | None:
    for place in doc["places"]:
        if place.get("id") == place_id:
            return place.get("label")
    return None


def _geo_fields(label: str) -> dict[str, Any]:
    """Ort aus der mitgelieferten Liste zuordnen (mit Kartenpunkt); sonst Freitext ohne Pin."""
    match = geo.resolve(label)
    if match is None:
        return {"label": label, "country_code": None, "lat": None, "lon": None, "geo_ref": None}
    return {"label": match.name, "country_code": match.cc, "lat": match.lat, "lon": match.lon,
            "geo_ref": match.geo_ref}


def _upsert_place(doc: Doc, place_id: str | None, label: str | None) -> str | None:
    """Setzt einen Ort (oder legt ihn an). Leeres Label → Verweis entfällt."""
    if label is None:
        return None
    for place in doc["places"]:
        if place.get("id") == place_id:
            place.update(_geo_fields(label))
            return place_id
    new_place = {"id": new_id("p"), **_geo_fields(label)}
    doc["places"].append(new_place)
    return new_place["id"]


# --- Feld-Setter (Whitelist für Eingaben aus der Oberfläche) -------------

def parse_birth_date(value: object, today: date) -> str | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        parsed = date.fromisoformat(value)
    except ValueError:
        return None
    if parsed.year < 1900 or parsed > today:
        return None
    return parsed.isoformat()


def set_profile_field(doc: Doc, field: str, value: object, index: int, today: date) -> None:
    profile = doc["profile"]
    if field == "name":
        profile["name"] = clean_text(value, MAX_SHORT)
    elif field == "birth_date":
        profile["birth_date"] = parse_birth_date(value, today)
    elif field == "gender":
        profile["gender"] = value if value in GENDERS else None
    elif field == "residence":
        profile["residence_place_id"] = _upsert_place(
            doc, profile.get("residence_place_id"), clean_text(value, MAX_SHORT))
    elif field == "home":
        _set_home(doc, index, clean_text(value, MAX_SHORT))
    else:
        raise ModelError(f"Unbekanntes Feld: profile.{field}")


HOME_SLOTS = 3


def _set_home(doc: Doc, index: int, label: str | None) -> None:
    if not 0 <= index < HOME_SLOTS:
        raise ModelError("Ungültiger Heimat-Eintrag.")
    ids: list[str | None] = list(doc["profile"].get("home_place_ids") or [])
    ids += [None] * (HOME_SLOTS - len(ids))
    ids[index] = _upsert_place(doc, ids[index], label)
    doc["profile"]["home_place_ids"] = ids[:HOME_SLOTS]


def home_labels(doc: Doc) -> list[str]:
    ids = list(doc["profile"].get("home_place_ids") or [])
    ids += [None] * (HOME_SLOTS - len(ids))
    return [place_label(doc, pid) or "" for pid in ids[:HOME_SLOTS]]


def set_setting(doc: Doc, field: str, value: object) -> None:
    settings = doc["settings"]
    if field == "lifetime_table":
        settings["lifetime_table"] = value if value in LIFE_TABLES else "auto"
    elif field in ("lifetime_show_remaining", "pdf_include_birth_date"):
        settings[field] = bool(value)
    elif field == "lifetime_only_lived":
        settings["lifetime_show_remaining"] = not bool(value)
    elif field == "people_show_deceased":
        settings["people_show_deceased"] = bool(value)
    elif field == "people_anonymous":
        settings["people_display"] = "anonymous" if value else "initials"
    else:
        raise ModelError(f"Unbekannte Einstellung: {field}")


# --- Lebensbereiche (Kapitel 2) -------------------------------------------

MIN_ACTIVE_AREAS = 3
MAX_ACTIVE_AREAS = 12
MAX_AREA_LABEL = 40


def active_areas(doc: Doc) -> list[dict[str, Any]]:
    return sorted((a for a in doc["life_areas"] if a.get("active")), key=lambda a: a.get("order", 0))


def find_area(doc: Doc, area_id: str | None) -> dict[str, Any] | None:
    return next((a for a in doc["life_areas"] if a.get("id") == area_id), None)


def toggle_area(doc: Doc, area_id: str) -> None:
    """An/aus; Abwählen blendet nur aus (Werte bleiben). Grenzen 3–12 werden eingehalten."""
    area = find_area(doc, area_id)
    if area is None:
        raise ModelError("Unbekannter Lebensbereich.")
    count = len(active_areas(doc))
    if area.get("active") and count <= MIN_ACTIVE_AREAS:
        raise ModelError("Mindestens 3 Bereiche bleiben ausgewählt.")
    if not area.get("active") and count >= MAX_ACTIVE_AREAS:
        raise ModelError("Höchstens 12 Bereiche.")
    area["active"] = not area.get("active")


def add_custom_area(doc: Doc, label: object) -> dict[str, Any] | None:
    text = clean_text(label, MAX_AREA_LABEL)
    if text is None:
        return None
    existing = next((a for a in doc["life_areas"] if a["label"].casefold() == text.casefold()), None)
    if existing:
        if not existing.get("active") and len(active_areas(doc)) < MAX_ACTIVE_AREAS:
            existing["active"] = True
        return existing
    area = {"id": new_id("la"), "label": text, "source": "custom",
            "active": len(active_areas(doc)) < MAX_ACTIVE_AREAS,
            "order": max((a.get("order", 0) for a in doc["life_areas"]), default=0) + 1,
            "color": len(doc["life_areas"])}
    doc["life_areas"].append(area)
    return area


def set_wheel_value(doc: Doc, area_id: str, field: str, value: object) -> None:
    if find_area(doc, area_id) is None:
        raise ModelError("Unbekannter Lebensbereich.")
    entry = year_data(doc)["life_wheel"].setdefault(area_id, {"score": None, "note": None,
                                                              "target_next_year": None})
    if field == "score":
        try:
            score = int(str(value))
        except ValueError:
            score = None
        entry["score"] = score if score is not None and 1 <= score <= 10 else None
    elif field == "note":
        entry["note"] = clean_text(value)
    else:
        raise ModelError(f"Unbekanntes Feld: {field}")


def wheel_score(doc: Doc, area_id: str) -> int | None:
    return year_data(doc)["life_wheel"].get(area_id, {}).get("score")


# --- Monate (Kapitel 4) ----------------------------------------------------------

MONTH_KEYS = tuple(f"{n:02d}" for n in range(1, 13))
CUSTOM_FACE = 6
# Gesicht → (Emoji, Label, Standardwert auf 1–10) laut docs/konzept_kapitel.md
FACES: dict[int, tuple[str, str, int]] = {
    1: ("😞", "sehr schwer", 2), 2: ("🙁", "eher schwer", 4), 3: ("😐", "durchwachsen", 5),
    4: ("🙂", "gut", 7), 5: ("😄", "sehr gut", 9),
}
MAX_MOTTO = 40


def month_data(doc: Doc, month: str) -> dict[str, Any]:
    if month not in MONTH_KEYS:
        raise ModelError("Unbekannter Monat.")
    months = year_data(doc).setdefault("months", {})
    entry = months.setdefault(month, {})
    entry.setdefault("mood", {"face": None, "custom_label": None, "value": None})
    entry.setdefault("motto", None)
    entry.setdefault("events", [])
    return entry


def _parse_int(value: object, low: int, high: int) -> int | None:
    try:
        number = int(str(value))
    except ValueError:
        return None
    return number if low <= number <= high else None


def set_month_field(doc: Doc, month: str, field: str, value: object) -> None:
    entry = month_data(doc, month)
    mood = entry["mood"]
    if field == "face":
        old_default = FACES.get(mood.get("face") or 0, (None, None, None))[2]
        face = _parse_int(value, 1, CUSTOM_FACE)
        mood["face"] = face
        if face in FACES and mood.get("value") in (None, old_default):
            mood["value"] = FACES[face][2]
    elif field == "custom_label":
        mood["custom_label"] = clean_text(value, MAX_MOTTO)
    elif field == "value":
        mood["value"] = _parse_int(value, 1, 10)
    elif field == "motto":
        entry["motto"] = clean_text(value, MAX_MOTTO)
    else:
        raise ModelError(f"Unbekanntes Feld: {field}")


def month_is_filled(doc: Doc, month: str) -> bool:
    entry = year_data(doc).get("months", {}).get(month)
    if not entry:
        return False
    mood = entry.get("mood") or {}
    return bool(mood.get("face") or mood.get("value") or entry.get("motto") or entry.get("events"))


def mood_label(mood: dict[str, Any]) -> str | None:
    """Beschriftung in Worten: eigenes Wort oder Name des Gesichts (keine Emoji, UX W8)."""
    face = mood.get("face")
    if face == CUSTOM_FACE:
        return mood.get("custom_label")
    return FACES[face][1] if face in FACES else None


def mood_face(mood: dict[str, Any]) -> int | None:
    """Gesicht 1–5 (für das Symbol im Jahresband) oder None."""
    face = mood.get("face")
    return face if face in FACES else None


# --- Orte mit Datum (Kapitel 1.4) -----------------------------------------------

def visits(doc: Doc) -> list[dict[str, Any]]:
    return year_data(doc).setdefault("place_visits", [])


def find_visit(doc: Doc, visit_id: str) -> dict[str, Any]:
    for visit in visits(doc):
        if visit.get("id") == visit_id:
            return visit
    raise ModelError("Ort nicht gefunden.")


def add_trip(doc: Doc, label: object) -> dict[str, Any] | None:
    place_id = _upsert_place(doc, None, clean_text(label, MAX_SHORT))
    if place_id is None:
        return None
    visit = {"id": new_id("v"), "place_id": place_id, "kind": "trip", "date_from": None, "date_to": None,
             "note": None}
    visits(doc).append(visit)
    return visit


def _place_in_use(doc: Doc, place_id: str) -> bool:
    profile = doc["profile"]
    favorite = year_data(doc).get("favorite_place") or {}
    return (place_id == profile.get("residence_place_id") or place_id in (profile.get("home_place_ids") or [])
            or any(v.get("place_id") == place_id for v in visits(doc)) or favorite.get("place_id") == place_id)


def remove_trip(doc: Doc, visit_id: str) -> None:
    visit = find_visit(doc, visit_id)
    visits(doc).remove(visit)
    if not _place_in_use(doc, visit["place_id"]):
        doc["places"] = [p for p in doc["places"] if p.get("id") != visit["place_id"]]


def _parse_date(value: object) -> str | None:
    try:
        return date.fromisoformat(str(value)).isoformat()
    except ValueError:
        return None


def set_visit_field(doc: Doc, visit_id: str, field: str, value: object) -> None:
    visit = find_visit(doc, visit_id)
    if field == "month":
        month = str(value) if str(value) in MONTH_KEYS else None
        visit["date_from"] = visit["date_to"] = f"{YEAR}-{month}" if month else None
    elif field in ("date_from", "date_to"):
        visit[field] = _parse_date(value)
        start, end = visit.get("date_from"), visit.get("date_to")
        # Bis-Datum folgt dem Von-Datum, wenn es fehlt, nur ein Monat ist oder davor liegt.
        if field == "date_from" and start and (not end or len(end) != len(start) or end < start):
            visit["date_to"] = start
    else:
        raise ModelError(f"Unbekanntes Feld: {field}")


def set_favorite(doc: Doc, field: str, value: object) -> None:
    favorite = year_data(doc).setdefault("favorite_place", {"place_id": None, "why": None})
    if field == "place_id":
        favorite["place_id"] = value if any(p.get("id") == value for p in doc["places"]) else None
    elif field == "why":
        favorite["why"] = clean_text(value)
    else:
        raise ModelError(f"Unbekanntes Feld: {field}")
