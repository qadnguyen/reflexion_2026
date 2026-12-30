"""Kapitel 1 Teil B: Orte mit Autovervollständigung, Monat, Europa-Karte; Bericht auch per Strg+P (beforeprint)."""

from __future__ import annotations

from test_app import TIMEOUT, assert_clean, create_and_enter, wait_saved


def click_next(page) -> None:
    page.locator(".step-nav .primary").click()


def test_places_map_and_month_hint(page, base_url):
    page, log = page
    create_and_enter(page, base_url)
    page.fill("#f-profile-residence", "Leipzig")
    page.locator("#f-profile-residence").press("Tab")
    page.locator("#step .profile-card", has_text="Leipzig").wait_for(timeout=TIMEOUT)
    assert page.locator("#place-options option").count() > 1000  # Ortsliste aus GeoNames geladen
    for _ in range(3):
        click_next(page)  # → Orte
    for place in ("Lissabon", "Omas Garten"):
        page.fill("#f-trip-draft", place)
        page.keyboard.press("Enter")
    rows = page.locator("#step .trip-row")
    rows.nth(1).wait_for(timeout=TIMEOUT)
    assert page.evaluate("document.activeElement.id") == "f-trip-draft"
    rows.first.locator("select").select_option("07")
    figure = page.locator("#step figure.map")
    figure.wait_for(timeout=TIMEOUT)
    assert figure.locator("svg .pin-trip, svg [class*='pin']").count() >= 2  # Wohnort + Reise
    assert "Omas Garten" in figure.text_content()  # ohne Pin: Liste unter der Karte
    # Monatsrückblick Juli zeigt den Ort als Erinnerungshilfe
    page.locator("#chapter-nav button").nth(3).click()
    page.locator(".month-btn").nth(6).click()
    page.locator("#step .memory-hint", has_text="Lissabon").wait_for(timeout=TIMEOUT)
    wait_saved(page)
    # Strg+P / Browser-Menü: beforeprint füllt den Bericht (UX B1)
    page.evaluate("window.dispatchEvent(new Event('beforeprint'))")
    page.emulate_media(media="print")
    report = page.locator("#report")
    assert report.is_visible()
    assert "Lissabon" in report.text_content() and report.locator("svg").count() >= 1
    assert_clean(log, base_url)
