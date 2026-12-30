import json
import xml.etree.ElementTree as ET

import pytest

from reflexion import charts, webapp
from reflexion.lists import LISTS, add_item
from reflexion.model import (ModelError, active_areas, add_custom_area, new_document, set_wheel_value,
                             toggle_area, wheel_score)


def start():
    return json.loads(webapp.start(None, "2026-12-19"))


def doc():
    return json.loads(webapp.document_json())


# --- Listen-Baustein / Erwartungen ---------------------------------------------

def test_expectations_list_add_edit_remove_and_limit():
    start()
    webapp.action("goto", "ich_ort")
    for text in ("Mehr Ruhe", "  ", "Neue Stelle", "Umzug", "Zu viel"):
        webapp.field("list.draft", text, "expectations")
        webapp.action("list_add", "expectations")
    items = doc()["years"]["2026"]["expectations"]
    assert [i["text"] for i in items] == ["Mehr Ruhe", "Neue Stelle", "Umzug"]
    first = items[0]["id"]
    webapp.field("list.item", "fear", f"expectations/{first}/kind")
    webapp.field("list.item", "erfunden", f"expectations/{items[1]['id']}/kind")
    webapp.action("list_remove", f"expectations/{items[2]['id']}")
    items = doc()["years"]["2026"]["expectations"]
    assert [(i["text"], i["kind"]) for i in items] == [("Mehr Ruhe", "fear"), ("Neue Stelle", None)]


def test_list_rejects_unknown_list_and_field():
    start()
    assert json.loads(webapp.action("list_add", "geheim"))["error"]
    assert json.loads(webapp.field("list.item", "x", "expectations/e-404/text"))["error"]


def test_add_item_trims_and_limits_text():
    d = new_document()
    item = add_item(d, LISTS["expectations"], None, "x" * 999)
    assert len(item["text"]) == LISTS["expectations"].text_limit


# --- Lebensbereiche ---------------------------------------------------------------

def test_deselect_keeps_values():
    d = new_document()
    set_wheel_value(d, "familie", "score", "8")
    set_wheel_value(d, "familie", "note", "Viel zusammen gekocht")
    toggle_area(d, "familie")
    assert "familie" not in [a["id"] for a in active_areas(d)]
    toggle_area(d, "familie")
    assert wheel_score(d, "familie") == 8
    assert d["years"]["2026"]["life_wheel"]["familie"]["note"] == "Viel zusammen gekocht"


def test_area_limits():
    d = new_document()
    for area in active_areas(d)[:5]:
        toggle_area(d, area["id"])
    assert len(active_areas(d)) == 3
    with pytest.raises(ModelError):
        toggle_area(d, active_areas(d)[0]["id"])
    for label in ("A", "B", "C", "D", "E", "F", "G", "H", "I", "J"):
        add_custom_area(d, label)
    assert len(active_areas(d)) == 12
    assert add_custom_area(d, "Zu viel")["active"] is False
    with pytest.raises(ModelError):
        toggle_area(d, "liebe")


def test_custom_area_duplicate_reactivates():
    d = new_document()
    area = add_custom_area(d, "liebe & partnerschaft")
    assert area["id"] == "liebe" and area["active"]


@pytest.mark.parametrize("value,expected", [("7", 7), (10, 10), ("0", None), ("11", None), ("x", None)])
def test_wheel_score_validation(value, expected):
    d = new_document()
    set_wheel_value(d, "gesundheit", "score", value)
    assert wheel_score(d, "gesundheit") == expected


def test_life_wheel_svg_with_12_long_labels_and_gaps():
    areas = [(f"Bereich <{i}> mit sehr langem eigenem Namen", i if i % 3 else None) for i in range(1, 13)]
    svg = charts.life_wheel_svg(areas)
    root = ET.fromstring(svg)
    assert root.get("role") == "img"
    assert "<1>" not in svg and "&lt;1&gt;" in svg
    assert svg.count('class="unrated"') == 4
    assert "style=" not in svg
