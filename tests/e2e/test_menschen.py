"""Kapitel 3: Eingabe per Tastatur, Distanz-Tabelle mit Tab/Enter (Runde 6), Netzwerkplot."""

from __future__ import annotations

from test_app import TIMEOUT, assert_clean, create_and_enter


def test_people_distance_tab_order_and_network(page, base_url):
    page, log = page
    create_and_enter(page, base_url)
    page.locator("#chapter-nav button").nth(2).click()
    for name in ("Anna", "Ben"):
        page.fill("#f-people-draft-inner", name)
        page.keyboard.press("Enter")
    page.locator(".step-nav .primary").click()  # Kreise
    page.locator(".step-nav .primary").click()  # Menschen je Kreis
    first_circle = page.locator(".circle-block").first
    first_circle.locator("input[data-field='people.draft']").fill("Carla Dorn")
    page.keyboard.press("Enter")
    first_circle.get_by_role("button", name="+ Anna").click()
    page.locator(".step-nav .primary").click()  # Distanz
    inputs = page.locator("table.distance input")
    assert inputs.count() == 3
    inputs.nth(0).fill("2,5")
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement.dataset.field") == "person.distance"
    page.keyboard.type("elf")
    page.keyboard.press("Enter")  # Enter = nächste Person
    page.locator("#step .field-error").wait_for(timeout=TIMEOUT)
    assert page.evaluate("document.activeElement.id") == inputs.nth(2).get_attribute("id")
    page.keyboard.type("7")
    page.keyboard.press("Tab")
    inputs.nth(1).fill("4")
    inputs.nth(1).press("Tab")
    page.locator("#step .field-error").wait_for(state="detached", timeout=TIMEOUT)
    page.locator(".step-nav .primary").click()  # Netzwerk
    svg = page.locator("svg.network")
    svg.wait_for(timeout=TIMEOUT)
    assert svg.locator("g.person").count() == 3
    page.check("#f-settings-people_anonymous")
    page.locator("svg.network text.label", has_text="1").first.wait_for(timeout=TIMEOUT)
    assert "Anna" not in page.locator("svg.network").inner_html()
    assert_clean(log, base_url)
