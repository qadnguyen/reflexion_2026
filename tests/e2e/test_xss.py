"""Security: Nutzereingaben mit HTML/Script landen nur als Text im DOM (App-Ansicht und Druckansicht).

Die Payload fordert /xss-* an, falls sie als HTML interpretiert würde. Das ist unabhängig von der CSP
nachweisbar: weder ein solcher Request noch ein <img>/<script> in #step/#report darf auftauchen.
"""

from __future__ import annotations

from test_app import TIMEOUT, assert_clean, create_and_enter, menu, wait_saved


def payload(tag: str) -> str:
    return f"<img src=/xss-{tag} onerror=__xss=1><script>__xss=2</script>"


def click_next(page) -> None:
    page.locator(".step-nav .primary").click()


def assert_inert(page, log, scope: str) -> None:
    assert page.evaluate("window.__xss === undefined")
    assert page.locator(f"{scope} img, {scope} script, {scope} iframe").count() == 0
    assert not any("/xss-" in url for url in log.requests), log.requests


def test_user_input_is_escaped_everywhere(page, base_url):
    page, log = page
    create_and_enter(page, base_url)
    # Kapitel 1: Name, Wohnort, Ort (Freitext)
    page.fill("#f-profile-name", payload("name"))
    page.fill("#f-profile-residence", payload("wohnort"))
    page.locator("#f-profile-residence").press("Tab")
    page.locator("#step .profile-card", has_text="xss-wohnort").wait_for(timeout=TIMEOUT)
    assert_inert(page, log, "#step")
    for _ in range(3):
        click_next(page)  # → Orte
    page.fill("#f-trip-draft", payload("ort"))
    page.keyboard.press("Enter")
    page.locator("#step .list-rows", has_text="xss-ort").wait_for(timeout=TIMEOUT)
    assert_inert(page, log, "#step")
    # Kapitel 3: Person
    page.locator("#chapter-nav button").nth(2).click()
    page.fill("#f-people-draft-inner", payload("person"))
    page.keyboard.press("Enter")
    page.locator("#step", has_text="xss-person").wait_for(timeout=TIMEOUT)
    assert_inert(page, log, "#step")
    # Kapitel 4: Motto und Ereignis
    page.locator("#chapter-nav button").nth(3).click()
    page.locator(".month-btn").nth(2).click()
    page.fill("#f-month-motto-03", "<img src=/xss-m onerror=__xss=1>")
    page.fill("#f-list-draft-events-03", payload("ereignis"))
    page.keyboard.press("Enter")
    row = page.locator("#step .list-rows input").first
    row.wait_for(timeout=TIMEOUT)
    assert row.input_value() == payload("ereignis")  # Wert unverändert, nur als Attribut escaped
    assert_inert(page, log, "#step")
    page.locator(".month-btn").nth(11).click()
    click_next(page)  # Jahresband mit Motto und Ereignis
    page.locator("svg.band").wait_for(timeout=TIMEOUT)
    assert_inert(page, log, "#step")
    wait_saved(page)
    # Druckansicht enthält alle Felder
    page.evaluate("window.print = () => {}")
    menu(page, "#menu-print")
    report = page.locator("#report")
    text = report.text_content()
    for tag in ("name", "wohnort", "ort", "person", "ereignis"):
        assert f"xss-{tag}" in text, tag  # als Text sichtbar, nicht als Element
    assert_inert(page, log, "#report")
    assert_clean(log, base_url)
