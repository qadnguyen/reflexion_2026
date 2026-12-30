"""Durchklick-Tests im echten Browser: CSP, Fremd-Requests, Passphrase, Speicher, Navigation."""

from __future__ import annotations

import json
import re

PASSPHRASE = "korrekt pferd batterie heftklammer"

TIMEOUT = 60_000


def create_and_enter(page, base_url: str) -> None:
    page.goto(base_url)
    page.get_by_role("button", name="Loslegen").click()
    page.fill("#create-pass", PASSPHRASE)
    page.fill("#create-pass-repeat", PASSPHRASE)
    page.click("#create-submit")
    page.locator("#chapter-nav li").first.wait_for(timeout=TIMEOUT)


def menu(page, item: str) -> None:
    """Eintrag im Kopfzeilen-Menü wählen."""
    page.click("#app-menu summary")
    page.click(item)


def stored_envelope(page) -> dict:
    return json.loads(page.evaluate("localStorage.getItem('reflexion-2026:doc')"))


def wait_saved(page) -> None:
    page.locator("#save-status", has_text="Gespeichert").wait_for(timeout=TIMEOUT)


def assert_clean(log, base_url: str) -> None:
    foreign = [url for url in log.requests if not url.startswith(base_url) and not url.startswith("blob:")]
    assert foreign == [], f"Fremd-Requests: {foreign}"
    assert log.errors == [], f"Konsolenfehler/CSP-Verstöße: {log.errors}"


def test_start_create_and_navigate(page, base_url):
    page, log = page
    create_and_enter(page, base_url)
    chapters = page.locator("#chapter-nav li")
    assert chapters.count() == 6
    for index in range(6):
        chapters.nth(index).get_by_role("button").click()
        assert page.locator("#chapter-nav [aria-current=step]").count() == 1
        assert page.locator("#step h1").is_visible()
    assert_clean(log, base_url)


def test_autosave_encrypted_and_unlock(page, base_url):
    page, log = page
    create_and_enter(page, base_url)
    page.fill("#f-profile-name", "Lena <script>alert(1)</script>")
    wait_saved(page)
    envelope = stored_envelope(page)
    assert set(envelope) >= {"format", "v", "kdf", "iter", "salt", "iv", "ct"}
    assert envelope["iter"] >= 600_000
    raw = page.evaluate("localStorage.getItem('reflexion-2026:doc')")
    assert "Lena" not in raw
    # Steckbrief zeigt den Namen als Text, nicht als HTML
    assert page.locator(".profile-card h2").text_content() == "Lena <script>alert(1)</script> 2026"
    page.get_by_role("button", name=re.compile("Weiter")).click()
    wait_saved(page)
    second = stored_envelope(page)  # Security-Review R1: neuer IV je Speichern, Salt bleibt
    assert second["iv"] != envelope["iv"] and second["salt"] == envelope["salt"]

    page.reload()
    before = page.evaluate("localStorage.getItem('reflexion-2026:doc')")
    page.fill("#unlock-pass", "falsche passphrase")
    page.click("#unlock-submit")
    page.locator("#unlock-error").wait_for(timeout=TIMEOUT)
    assert page.evaluate("localStorage.getItem('reflexion-2026:doc')") == before  # kein Datenverlust

    page.fill("#unlock-pass", PASSPHRASE)
    page.click("#unlock-submit")
    page.locator("#step h1").wait_for(timeout=TIMEOUT)
    assert page.locator("#step article").get_attribute("data-step") == "erwartungen"  # weitermachen
    page.locator("#chapter-nav button").first.click()
    assert page.input_value("#f-profile-name") == "Lena <script>alert(1)</script>"
    assert_clean(log, base_url)


def test_tampered_ciphertext_is_rejected(page, base_url):
    page, log = page
    create_and_enter(page, base_url)
    wait_saved(page)
    envelope = stored_envelope(page)
    ct = envelope["ct"]
    envelope["ct"] = ("A" if ct[0] != "A" else "B") + ct[1:]
    page.evaluate("e => localStorage.setItem('reflexion-2026:doc', e)", json.dumps(envelope))
    page.reload()
    page.fill("#unlock-pass", PASSPHRASE)
    page.click("#unlock-submit")
    page.locator("#unlock-error").wait_for(timeout=TIMEOUT)
    assert page.locator("#app").is_hidden()


def test_delete_all_data(page, base_url):
    page, log = page
    create_and_enter(page, base_url)
    wait_saved(page)
    page.evaluate("localStorage.setItem('andere-seite:daten', 'x')")  # fremde Seite derselben Origin
    menu(page, "#menu-delete")
    page.fill("#confirm-word", "löschen")
    page.get_by_role("button", name="Bestätigen").click()
    page.get_by_role("button", name="Loslegen").wait_for(timeout=TIMEOUT)
    keys = page.evaluate("Object.keys(localStorage)")
    assert [k for k in keys if k.startswith("reflexion-2026:")] == []
    assert "andere-seite:daten" in keys  # nur eigene Daten löschen (Security-Review R1, I-2)


def _export(page, kind: str, tmp_path) -> str:
    menu(page, "#menu-export")
    page.check(f"input[name=export-kind][value={kind}]")
    with page.expect_download() as info:
        page.get_by_role("button", name=re.compile("herunterladen|speichern", re.I)).last.click()
    target = tmp_path / f"{kind}.json"
    info.value.save_as(target)
    return str(target)


def _wipe(page) -> None:
    menu(page, "#menu-delete")
    page.fill("#confirm-word", "löschen")
    page.get_by_role("button", name="Bestätigen").click()
    page.get_by_role("button", name="Loslegen").wait_for(timeout=TIMEOUT)


def _import(page, path: str, passphrase: str = "") -> None:
    menu(page, "#menu-import")
    page.set_input_files("#import-file", path)
    page.fill("#import-pass", passphrase)
    page.click("#import-submit")
    page.get_by_role("button", name="Bestätigen").click()
    wait_saved(page)


def test_export_delete_import_roundtrip(page, base_url, tmp_path):
    page, log = page
    create_and_enter(page, base_url)
    page.fill("#f-profile-name", "Mira")
    wait_saved(page)
    encrypted = _export(page, "encrypted", tmp_path)
    readable = _export(page, "readable", tmp_path)
    assert "Mira" not in open(encrypted, encoding="utf-8").read()
    assert json.load(open(readable, encoding="utf-8"))["profile"]["name"] == "Mira"

    for path, passphrase in ((encrypted, PASSPHRASE), (readable, "")):
        _wipe(page)
        create_and_enter(page, base_url)
        assert page.input_value("#f-profile-name") == ""
        _import(page, path, passphrase)
        page.locator("#chapter-nav button").first.click()
        assert page.input_value("#f-profile-name") == "Mira"
    assert_clean(log, base_url)


def test_import_rejects_invalid_file(page, base_url, tmp_path):
    page, log = page
    create_and_enter(page, base_url)
    bad = tmp_path / "bad.json"
    bad.write_text('{"schema": 99}', encoding="utf-8")
    menu(page, "#menu-import")
    page.set_input_files("#import-file", str(bad))
    page.click("#import-submit")
    page.locator("#import-error").wait_for(timeout=TIMEOUT)
    assert "Schema" in page.text_content("#import-error")
