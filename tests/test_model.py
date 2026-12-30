from datetime import date

import pytest

from reflexion.chapters import CHAPTER_IDS, CHAPTERS
from reflexion.model import (ModelError, home_labels, new_document, normalize, parse_birth_date,
                             place_label, set_profile_field, set_setting)

TODAY = date(2026, 12, 19)


def test_new_document_structure():
    doc = new_document("2026-12-19T10:00:00Z")
    assert doc["schema"] == 1
    assert set(doc["ui"]["chapters"]) == set(CHAPTER_IDS)
    assert len(doc["life_areas"]) == 14
    assert sum(a["active"] for a in doc["life_areas"]) == 8
    assert doc["years"]["2026"]["expectations"] == []


def test_normalize_fills_defaults_and_keeps_unknown_fields():
    doc = normalize({"schema": 1, "extra": {"x": 1}, "ui": {"current": {"chapter": "monate", "step": "zz"}}})
    assert doc["extra"] == {"x": 1}
    assert doc["ui"]["current"] == {"chapter": "monate", "step": "einstieg"}
    assert doc["profile"]["birth_date"] is None


@pytest.mark.parametrize("raw", [[], {"schema": 99}, {"schema": 1, "places": {}}])
def test_normalize_rejects_invalid(raw):
    with pytest.raises(ModelError):
        normalize(raw)


def test_six_chapters_in_order():
    assert [c.number for c in CHAPTERS] == [1, 2, 3, 4, 5, 6]
    assert CHAPTERS[-1].steps[-1].id == "abschlusskarte"


@pytest.mark.parametrize("value,expected", [
    ("1990-05-17", "1990-05-17"), ("2026-12-19", "2026-12-19"), ("2026-12-20", None),
    ("1899-12-31", None), ("kein datum", None), ("", None), (None, None),
])
def test_parse_birth_date(value, expected):
    assert parse_birth_date(value, TODAY) == expected


def test_profile_fields_and_places():
    doc = new_document()
    set_profile_field(doc, "name", "  Lena  ", -1, TODAY)
    set_profile_field(doc, "residence", "Leipzig", -1, TODAY)
    set_profile_field(doc, "residence", "Halle", -1, TODAY)
    set_profile_field(doc, "home", "Rostock", 1, TODAY)
    set_profile_field(doc, "gender", "unbekannt", -1, TODAY)
    assert doc["profile"]["name"] == "Lena"
    assert place_label(doc, doc["profile"]["residence_place_id"]) == "Halle"
    assert len(doc["places"]) == 2  # Wohnort umbenannt, nicht doppelt angelegt
    assert home_labels(doc) == ["", "Rostock", ""]
    assert doc["profile"]["gender"] is None
    set_profile_field(doc, "name", "x" * 500, -1, TODAY)
    assert len(doc["profile"]["name"]) == 80


def test_unknown_fields_are_rejected():
    doc = new_document()
    with pytest.raises(ModelError):
        set_profile_field(doc, "password", "x", -1, TODAY)
    with pytest.raises(ModelError):
        set_profile_field(doc, "home", "x", 7, TODAY)
    with pytest.raises(ModelError):
        set_setting(doc, "unbekannt", True)
