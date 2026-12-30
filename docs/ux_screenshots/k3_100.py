"""Kap. 3 mit 100 Personen + realistisches Tippen (Entwurfsfeld-Prüfung) + Footer. argv: ordner [chromium|firefox]"""
import sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright
OUT=Path(sys.argv[1]); OUT.mkdir(parents=True,exist_ok=True); ENGINE=sys.argv[2] if len(sys.argv)>2 else "chromium"
with sync_playwright() as p:
    b=(p.firefox if ENGINE=="firefox" else p.chromium).launch(); pg=b.new_page(viewport={"width":1366,"height":768})
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)[:200]))
    pg.goto("http://127.0.0.1:8765/"); pg.wait_for_selector("#start:not([hidden])"); pg.click("#start-button")
    pg.fill("#create-pass","sonnenblume 2026"); pg.fill("#create-pass-repeat","sonnenblume 2026"); pg.click("#create-submit"); pg.wait_for_selector("#app:not([hidden])")
    pg.screenshot(path=str(OUT/"footer_full.png"), full_page=True)
    print("Footer:", pg.locator("footer").inner_text().replace("\n"," | ")[:600])
    pg.locator("#chapter-nav button").nth(2).click(); pg.wait_for_timeout(500)
    # innerer Kreis realistisch tippen
    f=pg.locator("#step [data-field='people.draft']")
    for n in ["Anna","Ben","Mama"]:
        f.click(); pg.keyboard.type(n, delay=40); pg.keyboard.press("Enter"); pg.wait_for_timeout(300)
    print("Inner-Feld nach Tippen:", repr(pg.locator("#step [data-field='people.draft']").input_value()))
    pg.locator("#step [data-action='next']").click(); pg.wait_for_timeout(300); pg.locator("#step [data-action='next']").click(); pg.wait_for_timeout(400)
    blocks=pg.locator("#step .circle-block").count(); k=0; t0=time.time()
    for bi in range(blocks):
        for j in range(33 if bi<blocks-1 else 100):
            if k>=97: break
            fld=pg.locator("#step .circle-block").nth(bi).locator("[data-field='people.draft']")
            fld.click(); pg.keyboard.type(f"Person{k:03d}", delay=10); pg.keyboard.press("Enter"); pg.wait_for_timeout(120); k+=1
            if k==2: print("Kreis-Feld nach 2× Tippen+Enter:", repr(pg.locator("#step .circle-block").nth(bi).locator("[data-field='people.draft']").input_value()))
    print("Personen angelegt:", k, f"in {time.time()-t0:.0f}s")
    names=pg.eval_on_selector_all("#step .person-row .name","els=>els.map(e=>e.textContent)")
    print("Zeilen:", len(names), "Duplikate:", len(names)-len(set(names)))
    pg.screenshot(path=str(OUT/"k3_100_menschen.png"))
    pg.locator("#step [data-action='next']").click(); pg.wait_for_timeout(600)
    d=pg.locator("#step [data-field='person.distance']"); n=d.count(); d.nth(0).click(); t0=time.time()
    for i in range(n):
        pg.keyboard.press("Control+A"); pg.keyboard.type(str((i*37)%101/10).replace(".",",")); pg.keyboard.press("Tab")
    pg.wait_for_timeout(800); print("Distanzfelder:", n, f"Tab-Durchlauf {time.time()-t0:.1f}s")
    pg.screenshot(path=str(OUT/"k3_100_distanz.png"))
    pg.locator("#step [data-action='next']").click(); pg.wait_for_timeout(1500)
    pg.screenshot(path=str(OUT/"k3_100_netzwerk.png")); pg.screenshot(path=str(OUT/"k3_100_netzwerk_full.png"), full_page=True)
    svg=pg.locator("#step svg").first; svg.screenshot(path=str(OUT/"k3_100_plot.png"))
    print("Filter:", pg.locator("#step [data-action='band_toggle']").all_inner_texts())
    pg.locator("#step input[type=checkbox]").first.check(force=True); pg.wait_for_timeout(800); pg.locator("#step svg").first.screenshot(path=str(OUT/"k3_100_plot_anonym.png"))
    print("pageerrors:", errs)
    b.close()
