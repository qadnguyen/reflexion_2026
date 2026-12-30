import json
import xml.etree.ElementTree as ET

from reflexion import geo, webapp
from reflexion.kapitel1 import map_figure, map_pins
from reflexion.kapitel4 import visits_in_month
from reflexion.model import (add_trip, new_document, remove_trip, set_favorite, set_profile_field,
                             set_visit_field, visits)
from datetime import date


def test_geo_resolve_prefers_exact_option_then_dach_and_countries():
    assert geo.resolve("Leipzig (DE)").name == "Leipzig"
    assert geo.resolve("münchen").cc == "DE"
    assert geo.resolve("Frankreich").kind == "country"
    assert geo.resolve("Atlantis") is None
    assert len(geo.option_labels()) == len(set(geo.option_labels()))  # eindeutig für die Auswahlliste


def test_geodata_budget_and_sources():
    sizes = sum(p.stat().st_size for p in geo.GEO_DIR.glob("*.json"))
    assert sizes < 2 * 1024 * 1024
    sources = json.loads((geo.GEO_DIR / "QUELLEN.json").read_text(encoding="utf-8"))
    assert "CC BY 4.0" in sources["geonames_lizenz"]


def test_trip_with_month_feeds_month_review_and_map():
    d = new_document()
    visit = add_trip(d, "Lissabon (PT)")
    set_visit_field(d, visit["id"], "month", "07")
    free = add_trip(d, "Omas Garten")
    assert visits_in_month(d, "07") == ["Lissabon"]
    pins, outside = map_pins(d)
    assert [p.kind for p in pins] == ["trip"] and outside == ["Omas Garten"]  # Freitext: Liste unter der Karte
    place = next(p for p in d["places"] if p["id"] == free["place_id"])
    assert place["lat"] is None  # Freitext ohne Pin
    set_visit_field(d, visit["id"], "date_from", "2026-03-02")
    assert visit["date_to"] == "2026-03-02" and visits_in_month(d, "03") == ["Lissabon"]


def test_outside_map_and_favorite_and_remove():
    d = new_document()
    set_profile_field(d, "residence", "Leipzig", -1, date(2026, 12, 19))
    tokyo = add_trip(d, "Tokio (JP)")
    set_favorite(d, "place_id", tokyo["place_id"])
    pins, outside = map_pins(d)
    assert [p.kind for p in pins] == ["residence"] and outside == ["Tokio"]
    remove_trip(d, tokyo["id"])
    assert any(p["id"] == tokyo["place_id"] for p in d["places"])  # Lieblingsort hält den Ort
    assert visits(d) == []


def test_map_svg_wellformed_and_escaped():
    d = new_document()
    add_trip(d, "<b>Berlin</b>")
    set_profile_field(d, "home", "Wien", 0, date(2026, 12, 19))
    html = map_figure(d)
    start, end = html.index("<svg"), html.index("</svg>") + 6
    ET.fromstring(html[start:end])
    assert "<b>" not in html


def test_orte_step_renders_with_datalist():
    webapp.start(None, "2026-12-19")
    webapp._current().goto("ich_ort", "orte")
    webapp.field("trip.draft", "Rom (IT)")
    main = json.loads(webapp.action("trip_add"))["main"]
    assert 'list="place-options"' in main and "<datalist" in main and "Rom" in main
