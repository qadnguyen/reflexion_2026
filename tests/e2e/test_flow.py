"""Durchklick Kapitel 1–6 mit Eingaben, danach Druckansicht. Prüft CSP-Sauberkeit und Fremd-Requests."""

from __future__ import annotations

import re

from test_app import TIMEOUT, assert_clean, create_and_enter, menu, wait_saved


def click_next(page) -> None:
    page.locator(".step-nav .primary").click()


def test_full_flow_and_print_view(page, base_url, tmp_path):
    page, log = page
    create_and_enter(page, base_url)
    # Kapitel 1
    page.fill("#f-profile-name", "Lena")
    page.fill("#f-profile-birth_date", "1990-05-17")
    page.check("input[data-field='profile.gender'][value=female]")
    click_next(page)
    page.fill("#f-list-draft-expectations", "Mehr Ruhe")
    page.keyboard.press("Enter")
    assert page.evaluate("document.activeElement.id") == "f-list-draft-expectations"  # Fokus bleibt
    page.locator(".list-row select").select_option("fear")
    click_next(page)
    page.get_by_role("button", name="Lebenszeit anzeigen").click()
    page.locator("svg.lifetime").wait_for(timeout=TIMEOUT)
    page.check("#f-settings-lifetime_only_lived")
    page.locator("figure", has_text="Tage").wait_for(timeout=TIMEOUT)
    assert "Statistisch liegen" not in page.text_content("figure")
    page.locator("#chapter-nav button").nth(1).click()
    # Kapitel 2
    page.get_by_role("button", name="✓ Finanzen").click()
    click_next(page)
    page.locator("fieldset", has_text="Familie").locator("label.choice", has_text=re.compile("^8$")).click()
    page.locator("svg.wheel").wait_for(timeout=TIMEOUT)
    click_next(page)  # → Kapitel 3
    page.locator("#chapter-nav button").nth(3).click()
    # Kapitel 4
    page.locator(".month-btn").nth(2).click()
    page.locator(".faces .choice", has_text="gut").first.click()
    page.fill("#f-month-motto-03", "Aufbruch")
    page.fill("#f-list-draft-events-03", "Umzug")
    page.keyboard.press("Enter")
    page.locator(".month-btn").nth(11).click()
    click_next(page)
    page.locator("svg.band").wait_for(timeout=TIMEOUT)
    click_next(page)
    # Kapitel 5
    page.locator(".overview-tile").first.wait_for(timeout=TIMEOUT)
    click_next(page)
    page.locator("fieldset", has_text="Mehr Ruhe").locator("label", has_text="nicht eingetreten").click()
    page.get_by_role("button", name="+ Umzug").click()
    page.locator(".columns3 .relief").wait_for(timeout=TIMEOUT)
    click_next(page)
    page.get_by_role("button", name="+ Umzug").click()
    page.fill("input[id^='f-list-item-gratitude']", "es ein Neuanfang war")
    page.locator(".mosaic .tile").wait_for(timeout=TIMEOUT)
    click_next(page)
    page.fill("#f-year-surprise", "Wie viel <Kraft> ich hatte")
    click_next(page)
    # Kapitel 6
    page.fill("#f-list-draft-wishes", "Mehr draußen sein")
    page.keyboard.press("Enter")
    click_next(page)
    card = page.locator(".closing-card")
    card.wait_for(timeout=TIMEOUT)
    assert "Wie viel <Kraft> ich hatte" in card.text_content()
    assert "Mehr draußen sein" in card.text_content()
    wait_saved(page)
    # Druckansicht
    page.evaluate("window.print = () => {}")
    menu(page, "#menu-print")
    page.emulate_media(media="print")
    report = page.locator("#report")
    assert report.is_visible() and page.locator("#step").is_hidden()
    for expected in ("Mein Jahr 2026", "Lena", "Mehr Ruhe", "Aufbruch", "Umzug", "Mehr draußen sein"):
        assert expected in report.text_content(), expected
    page.pdf(path=str(tmp_path / "bericht.pdf")) if page.context.browser.browser_type.name == "chromium" else None
    assert_clean(log, base_url)
