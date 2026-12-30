import json
import xml.etree.ElementTree as ET

import pytest

from reflexion import charts, webapp
from reflexion.kapitel3 import network_nodes
from reflexion.model import ModelError, new_document
from reflexion.people import (add_circle, add_person, assign, band_of, circles, delete_circle, ensure_circles,
                              initials, parse_distance, people, statistics, unassign)


def test_circles_prefilled_from_people_areas_once():
    d = new_document()
    ensure_circles(d)
    assert [c["label"] for c in circles(d)] == ["Familie", "Freundschaften", "Arbeit, Ausbildung & Studium"]
    circles(d).clear()
    ensure_circles(d)
    assert circles(d) == []  # gelöscht bleibt gelöscht


def test_main_circle_and_tags():
    d = new_document()
    a, b = add_circle(d, "Uni"), add_circle(d, "Chor")
    anna = add_person(d, "Anna Berg", circle_id=a["id"])
    assign(d, anna["id"], b["id"])
    assert anna["main_circle_id"] == a["id"] and anna["tag_circle_ids"] == [b["id"]]
    unassign(d, anna["id"], a["id"])
    assert anna["main_circle_id"] == b["id"] and anna["tag_circle_ids"] == []
    unassign(d, anna["id"], b["id"])
    assert people(d) == []  # ohne Kreis und nicht im inneren Kreis → entfernt


def test_inner_circle_person_survives_circle_deletion():
    d = new_document()
    circle = add_circle(d, "Uni")
    mia = add_person(d, "Mia", inner=True)
    assign(d, mia["id"], circle["id"])
    assert mia["distance"] == 1.0
    delete_circle(d, circle["id"])
    assert people(d)[0]["main_circle_id"] is None


@pytest.mark.parametrize("value,expected", [("2,5", 2.5), ("0", 0.0), ("10", 10.0), (" 7.25 ", 7.2), ("", None)])
def test_parse_distance(value, expected):
    assert parse_distance(value) == expected


@pytest.mark.parametrize("value", ["11", "-1", "nah", "nan", "inf"])
def test_parse_distance_rejects(value):
    with pytest.raises(ModelError):
        parse_distance(value)


@pytest.mark.parametrize("distance,band", [(0, "0-2"), (2, "0-2"), (2.1, "2-4"), (6, "4-6"), (10, "8-10"), (None, None)])
def test_band_of(distance, band):
    assert band_of(distance) == band


def test_initials():
    assert initials("Anna Berg") == "AB" and initials("mia") == "Mi" and initials("Jean-Luc Picard") == "JP"


def test_distance_field_with_friendly_error():
    webapp.start(None, "2026-12-19")
    webapp.field("people.draft", "Anna", "inner")
    webapp.action("person_add", "inner")
    pid = json.loads(webapp.document_json())["years"]["2026"]["people"][0]["id"]
    webapp.action("goto", "menschen")
    webapp._current().goto("menschen", "distanz")
    main = json.loads(webapp.field("person.distance", "zwölf", pid))["main"]
    assert "Bitte eine Zahl zwischen 0 und 10" in main and 'aria-invalid="true"' in main
    main = json.loads(webapp.field("person.distance", "3,5", pid))["main"]
    assert "aria-invalid" not in main
    assert json.loads(webapp.document_json())["years"]["2026"]["people"][0]["distance"] == 3.5


def test_network_with_100_people_is_readable_and_escaped():
    d = new_document()
    ensure_circles(d)
    ids = [c["id"] for c in circles(d)]
    for i in range(100):
        person = add_person(d, f"<P{i}> Name", circle_id=ids[i % 3] if i % 10 else None)
        person["distance"] = (i % 11) * 1.0 if i % 7 else None
        person["status"] = ("contact_2026", "new_2026", "no_contact_2026", "deceased")[i % 4]
    sectors, nodes = network_nodes(d, set())
    assert sectors[-1] == "ohne Kreis"
    svg = charts.network_svg(sectors, nodes)
    root = ET.fromstring(svg)
    assert "many" in root.get("class") and "<P1>" not in svg
    stats = statistics(d)
    assert stats["total"] == 100 and sum(stats["by_band"].values()) == 100 - len(stats["without_distance"])


def test_network_anonymous_and_band_filter():
    d = new_document()
    person = add_person(d, "Anna Berg", inner=True)
    d["settings"]["people_display"] = "anonymous"
    _, nodes = network_nodes(d, set())
    assert nodes[0].label == "1" and "Anna" not in nodes[0].title
    _, nodes = network_nodes(d, {band_of(person["distance"])})
    assert nodes == []


def test_reflection_hides_deceased_unless_selected():
    from reflexion.kapitel3 import _people_toggle
    from reflexion.model import new_document
    from reflexion.people import add_person, set_status
    d = new_document()
    anna = add_person(d, "Anna")
    opa = add_person(d, "Opa Karl")
    set_status(d, opa["id"], "deceased")
    html = str(_people_toggle(d, "closer_to", "reflect_closer"))
    assert "Anna" in html and "Opa Karl" not in html
    from reflexion.kapitel3 import _reflection
    _reflection(d)["closer_to"] = [opa["id"]]
    assert "Opa Karl" in str(_people_toggle(d, "closer_to", "reflect_closer"))
