import json
import xml.etree.ElementTree as ET
from datetime import date

import pytest

from reflexion import webapp
from reflexion.kapitel5 import gratitude_sources, mosaic, three_columns, toggle_gratitude
from reflexion.kapitel6 import closing_card
from reflexion.model import ModelError, month_data, new_document, year_data
from reflexion.report import report_html

TODAY = date(2026, 12, 19)


def filled_doc():
    d = new_document()
    d["profile"]["name"] = "<Lena>"
    year_data(d)["expectations"] = [
        {"id": "e-1", "text": "Jobverlust", "kind": "fear", "outcome": "nicht_eingetreten"},
        {"id": "e-2", "text": "Mehr Ruhe", "kind": "hope", "outcome": None},
    ]
    month_data(d, "03")["events"].append({"id": "ev-1", "text": "Umzug & Neustart", "life_area_id": None,
                                          "unplanned": True})
    year_data(d)["surprise"] = "<script>alert(1)</script>"
    year_data(d)["wishes_next_year"] = [{"id": "w-1", "text": "Mehr draußen"}]
    return d


@pytest.mark.parametrize("builder", [lambda d: report_html(d, TODAY), closing_card, mosaic, three_columns])
def test_everything_works_with_empty_document(builder):
    html = builder(new_document())
    if html:
        ET.fromstring(f"<root>{html}</root>")


def test_three_columns_highlight_relief_and_unplanned():
    html = three_columns(filled_doc())
    assert 'class="relief"' in html
    assert "Umzug &amp; Neustart" in html


def test_gratitude_toggle_limit_and_sources():
    d = filled_doc()
    kinds = [k for k, _ in gratitude_sources(d)]
    assert kinds == ["event", "life_area"]  # Menschen/Orte leer → Gruppe entfällt
    toggle_gratitude(d, "event", "ev-1")
    assert year_data(d)["gratitude"][0]["source"] == {"type": "event", "id": "ev-1"}
    toggle_gratitude(d, "event", "ev-1")
    assert year_data(d)["gratitude"] == []
    for area in ("gesundheit", "familie", "arbeit", "finanzen", "freizeit"):
        toggle_gratitude(d, "life_area", area)
    with pytest.raises(ModelError):
        toggle_gratitude(d, "event", "ev-1")
    with pytest.raises(ModelError):
        toggle_gratitude(filled_doc(), "event", "unbekannt")


def test_mosaic_uses_current_label_and_origin_word():
    d = filled_doc()
    toggle_gratitude(d, "event", "ev-1")
    month_data(d, "03")["events"][0]["text"] = "Umzug nach Leipzig"
    html = mosaic(d)
    assert "Umzug nach Leipzig" in html and "Erlebnisse" in html and "o2" in html


def test_report_escapes_user_text_and_is_wellformed():
    html = report_html(filled_doc(), TODAY)
    ET.fromstring(html)
    assert "<script>" not in html and "&lt;script&gt;" in html
    assert "&lt;Lena&gt;" in html
    assert "Jobverlust" in html and "Mehr draußen" in html


def test_report_birth_date_only_if_enabled():
    d = filled_doc()
    d["profile"]["birth_date"] = "1990-05-17"
    assert "17.05.1990" not in report_html(d, TODAY)
    d["settings"]["pdf_include_birth_date"] = True
    assert "17.05.1990" in report_html(d, TODAY)


def test_all_steps_render_with_empty_and_filled_document():
    from reflexion.chapters import CHAPTERS
    for doc in (None, filled_doc()):
        webapp.start(json.dumps(doc) if doc else None, "2026-12-19")
        for chapter in CHAPTERS:
            for step in chapter.steps:
                webapp._current().goto(chapter.id, step.id)
                html = json.loads(json.dumps(webapp._current().render()))["main"]
                assert f'data-step="{step.id}"' in html
                assert "Dieser Schritt wird gerade gebaut" not in html
