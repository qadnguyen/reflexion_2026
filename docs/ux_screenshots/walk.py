"""Durchklick mit Testdaten; Screenshots je Schritt. argv: width height scheme outdir"""
import sys, time, json, random
from pathlib import Path
from playwright.sync_api import sync_playwright
W,H,SCHEME,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],Path(sys.argv[4]); OUT.mkdir(parents=True,exist_ok=True)
URL="http://127.0.0.1:8765/"
random.seed(1)
log=[]
def add_items(pg, items, idx=0):
    for it in items:
        f=pg.locator("#step [data-field='list.draft']").nth(idx)
        if not f.count() or f.is_disabled(): log.append(f"list disabled before '{it}'"); return
        f.click(); f.fill(it); f.press("Enter"); pg.wait_for_timeout(150)
def shot(pg,name):
    pg.screenshot(path=str(OUT/f"{name}.png")); pg.screenshot(path=str(OUT/f"{name}_full.png"),full_page=True)
def nxt(pg):
    pg.locator("#step [data-action='next'], #step [data-action='finish_chapter']").first.click(); pg.wait_for_timeout(350)
def h1(pg): return pg.locator("#step h1").first.inner_text()
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={"width":W,"height":H},color_scheme=SCHEME,locale="de-DE"); pg=ctx.new_page()
    errs=[]; pg.on("console", lambda m: errs.append(f"{m.type}: {m.text}") if m.type in("error","warning") else None)
    pg.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
    foreign=set(); pg.on("request", lambda r: foreign.add(r.url) if not r.url.startswith(("http://127.0.0.1","data:","blob:")) else None)
    t0=time.time(); pg.goto(URL); shot(pg,"00_laden")
    pg.wait_for_selector("#start:not([hidden])"); log.append(f"Start sichtbar {time.time()-t0:.1f}s"); shot(pg,"01_start")
    pg.click("#start-button"); pg.wait_for_timeout(200); shot(pg,"02_passphrase")
    pg.fill("#create-pass","kurz"); pg.fill("#create-pass-repeat","kurz"); pg.click("#create-submit"); pg.wait_for_timeout(300); shot(pg,"03_passphrase_fehler")
    pg.fill("#create-pass","sonnenblume 2026"); pg.fill("#create-pass-repeat","sonnenblume 2026"); pg.click("#create-submit")
    pg.wait_for_selector("#app:not([hidden])"); pg.wait_for_timeout(500); log.append(f"Erste Frage {time.time()-t0:.1f}s; Fokus: {pg.evaluate('document.activeElement.tagName+\" \"+document.activeElement.textContent.slice(0,30)')}")
    shot(pg,"10_k1_ueber_dich_leer")
    pg.fill("[data-field='profile.name']","Lena"); pg.fill("[data-field='profile.birth_date']","1990-05-17")
    pg.locator("[data-field='profile.gender']").first.check(force=True)
    pg.fill("[data-field='profile.residence']","Leipzig"); pg.locator("[data-field='profile.home']").first.fill("Rostock")
    pg.wait_for_timeout(300); shot(pg,"11_k1_ueber_dich"); nxt(pg)
    add_items(pg,["Mehr Ruhe im Alltag","Neue Stelle finden","Umzug ohne Stress"]); pg.wait_for_timeout(200); shot(pg,"12_k1_erwartungen"); nxt(pg)
    shot(pg,"13_k1_lebenszeit_vor")
    btn=pg.locator("#step button", has_text="Lebenszeit anzeigen")
    if btn.count(): btn.first.click(); pg.wait_for_timeout(1500)
    else: log.append("kein Knopf 'Lebenszeit anzeigen'")
    shot(pg,"14_k1_lebenszeit"); nxt(pg)
    shot(pg,"15_k1_orte"); nxt(pg)
    shot(pg,"20_k2_auswahl"); pg.locator("#step [data-action='area_toggle']", has_text="Zuhause").click(); pg.wait_for_timeout(300); nxt(pg)
    shot(pg,"21_k2_lebensrad_leer")
    # Werte setzen: je Bereich eine Radio-Gruppe
    groups=pg.eval_on_selector_all("#step [data-field='wheel.score']","els=>[...new Set(els.map(e=>e.name))]")
    for i,g in enumerate(groups):
        if i==len(groups)-1: continue  # einen leer lassen
        v=str([7,5,9,8,6,4,7,8,3][i%9]); pg.locator(f"#step input[name='{g}'][value='{v}']").check(force=True); pg.wait_for_timeout(120)
    pg.wait_for_timeout(800); shot(pg,"22_k2_lebensrad"); nxt(pg)
    # Kap 3 überspringen
    for _ in range(6): nxt(pg)
    shot(pg,"40_k4_einstieg"); nxt(pg)
    shot(pg,"41_k4_januar_leer")
    mottos=["Ankommen","Durchhalten","Aufbruch","","Sonne tanken","Umzug","Meer","Neustart","Ernte","","Nebel","Lichter"]
    faces=[3,2,4,None,5,4,5,4,3,None,2,4]
    for m in range(12):
        if faces[m]:
            r=pg.locator("#step [data-field='month.face']").nth(faces[m]-1); r.check(force=True); pg.wait_for_timeout(150)
        if m==3: shot(pg,"42_k4_april_leer")
        mf=pg.locator("#step input[type=text]:not([data-field='list.draft']):not([data-field='list.item'])")
        if mottos[m] and mf.count(): mf.first.fill(mottos[m])
        if m in (0,4,6,9): add_items(pg,[f"Ereignis {i+1} im Monat {m+1} mit etwas längerem Text" for i in range(5 if m==6 else 2)])
        if m==6:
            pg.wait_for_timeout(200); shot(pg,"43_k4_juli_voll")
            sels=pg.locator("#step select"); 
            for i in range(sels.count()):
                try: sels.nth(i).select_option(index=1+i)
                except Exception as e: log.append(f"select {i}: {e}")
            pg.wait_for_timeout(300); shot(pg,"44_k4_juli_bereiche")
        nxt(pg)
    pg.wait_for_timeout(1000); shot(pg,"45_k4_jahresband"); nxt(pg)
    pg.wait_for_timeout(800); shot(pg,"50_k5_ueberblick"); nxt(pg)
    # Erwartungen Status
    radios=pg.locator("#step input[type=radio]"); log.append(f"5.2 radios: {radios.count()}")
    if radios.count()>=8:
        radios.nth(0).check(force=True); radios.nth(5).check(force=True)
    chips=pg.locator("#step [data-action='event_unplanned']")
    if chips.count(): chips.first.click(); pg.wait_for_timeout(200)
    pg.wait_for_timeout(300); shot(pg,"51_k5_erwartet"); nxt(pg)
    shot(pg,"52_k5_dank_leer")
    tg=pg.locator("#step [data-action='gratitude_toggle']")
    for i in [0,2]:
        if tg.count()>i: tg.nth(i).click(); pg.wait_for_timeout(200)
    tg=pg.locator("#step [data-action='gratitude_toggle']", has_text="Leipzig")
    add_items(pg,["Mein Rücken hält wieder"],idx=pg.locator("#step [data-field='list.draft']").count()-1)
    for i,t in enumerate(pg.locator("#step textarea, #step input[type=text]:not([data-field='list.draft'])").all()[:3]):
        try: t.fill("weil es mir Halt gegeben hat")
        except Exception: pass
    pg.wait_for_timeout(600); shot(pg,"53_k5_dank"); nxt(pg)
    pg.fill("#step textarea","Wie viel ich trotz allem geschafft habe."); pg.wait_for_timeout(300); shot(pg,"54_k5_ueberraschung"); nxt(pg)
    add_items(pg,["Mehr Zeit draußen","Weniger Bildschirm"]); shot(pg,"60_k6_wuensche"); nxt(pg)
    pg.wait_for_timeout(800); shot(pg,"61_k6_abschlusskarte")
    # Export-Dialog
    pg.click("#menu-export"); pg.wait_for_timeout(200); shot(pg,"70_export"); pg.keyboard.press("Escape")
    # Druck
    pg.emulate_media(media="print"); pg.wait_for_timeout(500); shot(pg,"80_druck_ohne_knopf")
    if SCHEME=="light" and W==1366: pg.pdf(path=str(OUT/"druck_ohne_knopf.pdf"),format="A4")
    pg.emulate_media(media="screen")
    pg.evaluate("window.print=()=>{}"); pg.click("#menu-print"); pg.wait_for_timeout(1500)
    pg.emulate_media(media="print"); pg.wait_for_timeout(500); pg.screenshot(path=str(OUT/"81_druck_full.png"),full_page=True)
    if SCHEME=="light" and W==1366: pg.pdf(path=str(OUT/"druck.pdf"),format="A4")
    pg.emulate_media(media="screen")
    # Tastatur: Tab-Reihenfolge auf erster Seite
    pg.locator("#chapter-nav button").first.click(); pg.wait_for_timeout(400)
    tabs=[]
    pg.evaluate("document.activeElement.blur()")
    for i in range(14):
        pg.keyboard.press("Tab"); tabs.append(pg.evaluate("(()=>{const e=document.activeElement;const s=getComputedStyle(e);return e.tagName+'|'+(e.getAttribute('data-field')||e.id||e.textContent.trim().slice(0,20))+'|outline:'+s.outlineStyle+' '+s.outlineWidth})()"))
    log.append("TAB: "+" ; ".join(tabs))
    shot(pg,"90_fokus")
    log.append("nav: "+pg.locator("#chapter-nav").inner_text().replace("\n"," / "))
    log.append(f"console: {errs[:10]}"); log.append(f"fremd: {sorted(foreign)}")
    b.close()
print("\n".join(log))
