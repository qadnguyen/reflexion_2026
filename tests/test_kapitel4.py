import json
import xml.etree.ElementTree as ET

import pytest

from reflexion import charts, webapp
from reflexion.kapitel4 import year_band_data
from reflexion.model import ModelError, month_data, new_document, set_month_field


def test_face_sets_default_value_only_if_untouched():
    d = new_document()
    set_month_field(d, "03", "face", "4")
    assert month_data(d, "03")["mood"]["value"] == 7
    set_month_field(d, "03", "face", "1")
    assert month_data(d, "03")["mood"]["value"] == 2  # Standardwert folgt dem Gesicht
    set_month_field(d, "03", "value", "3")
    set_month_field(d, "03", "face", "5")
    assert month_data(d, "03")["mood"]["value"] == 3  # eigener Wert bleibt
    set_month_field(d, "04", "face", "6")
    assert month_data(d, "04")["mood"]["value"] is None  # eigene Stimmung: keine Vorbelegung


def test_month_validation():
    d = new_document()
    with pytest.raises(ModelError):
        set_month_field(d, "13", "motto", "x")
    set_month_field(d, "01", "value", "11")
    assert month_data(d, "01")["mood"]["value"] is None
    set_month_field(d, "01", "motto", "x" * 100)
    assert len(month_data(d, "01")["motto"]) == 40


def test_events_limit_and_area():
    webapp.start(None, "2026-12-19")
    for i in range(7):
        webapp.field("list.draft", f"E{i}", "events/05")
        webapp.action("list_add", "events/05")
    events = json.loads(webapp.document_json())["years"]["2026"]["months"]["05"]["events"]
    assert len(events) == 5


def test_year_band_gaps_not_zero():
    d = new_document()
    set_month_field(d, "01", "value", "5")
    set_month_field(d, "02", "value", "6")
    set_month_field(d, "04", "value", "8")  # März fehlt → Lücke
    band = year_band_data(d)
    assert band.moods[2] == (None, None)
    svg = charts.year_band_svg(band)
    paths = [p for p in ET.fromstring(svg).iter("{http://www.w3.org/2000/svg}path")]
    assert len([p for p in paths if p.get("class") == "mood-line"]) == 1  # nur Jan–Feb verbunden


def test_year_band_escapes_and_is_wellformed():
    d = new_document()
    set_month_field(d, "06", "face", "6")
    set_month_field(d, "06", "custom_label", "<b>wild</b>")
    set_month_field(d, "06", "motto", "<script>")
    month_data(d, "06")["events"].append({"id": "ev-1", "text": "A & B", "life_area_id": "familie"})
    month_data(d, "07")["events"].append({"id": "ev-2", "text": "ohne", "life_area_id": None})
    svg = charts.year_band_svg(year_band_data(d))
    ET.fromstring(svg)
    assert "<script>" not in svg and "<b>" not in svg
    assert "ohne Bereich" in svg and "Familie" in svg


def test_empty_band_shows_empty_state():
    webapp.start(None, "2026-12-19")
    webapp.action("goto", "monate")
    main = json.loads(webapp.action("goto_month", "12"))
    main = json.loads(webapp.action("next"))["main"]
    assert "empty-state" in main and "<svg" not in main
