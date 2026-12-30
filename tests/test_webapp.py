import json

from reflexion import webapp


def start(doc=None):
    return json.loads(webapp.start(json.dumps(doc) if doc else None, "2026-12-19"))


def test_start_renders_nav_and_first_step():
    response = start()
    assert response["nav"].count("<li") == 6
    assert 'data-step="ueber_dich"' in response["main"]
    assert response["save"] is False


def test_navigation_across_chapters():
    start()
    response = json.loads(webapp.action("goto", "menschen"))
    assert 'data-chapter="menschen"' in response["main"]
    response = json.loads(webapp.action("back"))
    assert 'data-chapter="lebensbereiche"' in response["main"]
    assert 'data-step="lebensrad"' in response["main"]
    response = json.loads(webapp.action("finish_chapter"))
    assert 'data-chapter="menschen"' in response["main"]
    assert json.loads(webapp.document_json())["ui"]["chapters"]["lebensbereiche"] == "fertig"


def test_field_input_escapes_and_marks_chapter_started():
    start()
    response = json.loads(webapp.field("profile.name", "<img src=x onerror=alert(1)>"))
    assert response["save"] and response["regions_only"]
    assert "<img" not in response["main"]
    assert "&lt;img" in response["main"]
    assert json.loads(webapp.document_json())["ui"]["chapters"]["ich_ort"] == "begonnen"


def test_unknown_field_and_action_are_ignored():
    start()
    assert json.loads(webapp.field("evil.x", "1"))["error"]
    assert json.loads(webapp.action("evil"))["error"]
    assert json.loads(webapp.field("profile.unknown", "1"))["save"] is False


def test_resume_at_saved_position():
    start()
    webapp.action("goto", "dankbarkeit")
    saved = json.loads(webapp.document_json())
    assert 'data-chapter="dankbarkeit"' in start(saved)["main"]


def test_validate_import():
    start()
    ok = json.loads(webapp.validate_import(webapp.document_json()))
    assert ok["ok"]
    for bad in ("kein json", "[]", '{"schema": 2}', " " * (webapp.MAX_IMPORT_BYTES + 1)):
        result = json.loads(webapp.validate_import(bad))
        assert not result["ok"] and result["error"]


def test_import_rejects_structurally_broken_documents():
    """Security-Review R1, I-1: kaputte Backups werden abgelehnt statt übernommen."""
    start()
    doc = json.loads(webapp.document_json())
    for mutate in (
        lambda d: d.__setitem__("places", [1, "x"]),
        lambda d: d["profile"].__setitem__("birth_date", "9999-99-99"),
        lambda d: d["years"]["2026"].__setitem__("months", "x"),
    ):
        broken = json.loads(json.dumps(doc))
        mutate(broken)
        result = json.loads(webapp.validate_import(json.dumps(broken)))
        assert result["ok"] is False
    assert json.loads(webapp.validate_import(json.dumps(doc)))["ok"] is True


def test_start_keeps_previous_document_on_render_error():
    start()
    webapp.field("profile.name", "Vorher", None)
    broken = json.loads(webapp.document_json())
    broken["places"] = [1]
    try:
        webapp.start(json.dumps(broken), "2026-12-19")
    except Exception:  # noqa: BLE001
        pass
    assert json.loads(webapp.document_json())["profile"]["name"] == "Vorher"
