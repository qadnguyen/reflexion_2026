"""UX-Review Runde 2: Durchklick inkl. Kap. 3 (30 Personen), Karte, Strg+P, Export/Import, Entsperren.
    .venv/bin/python docs/ux_screenshots/walk2.py <breite> <höhe> <light|dark> <ordner> [chromium|firefox]
Vorher: python3 serve.py 8765"""
import sys, time, json
from pathlib import Path
from playwright.sync_api import sync_playwright
W,H,SCHEME,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],Path(sys.argv[4]); OUT.mkdir(parents=True,exist_ok=True)
ENGINE=sys.argv[5] if len(sys.argv)>5 else "chromium"
FULL = W==1366 and SCHEME=="light"   # Zusatzprüfungen nur einmal
URL="http://127.0.0.1:8765/"; PASS="sonnenblume 2026"
log=[]
def L(*a): log.append(" ".join(str(x) for x in a))
def shot(pg,name,full=True):
    pg.screenshot(path=str(OUT/f"{name}.png"))
    if full: pg.screenshot(path=str(OUT/f"{name}_full.png"),full_page=True)
def nxt(pg):
    pg.locator("#step [data-action='next'], #step [data-action='finish_chapter']").first.click(); pg.wait_for_timeout(350)
def add_items(pg, items, sel="#step [data-field='list.draft']", idx=0):
    for it in items:
        f=pg.locator(sel).nth(idx)
        if f.is_disabled(): L("disabled vor",it); return
        f.click(); f.fill(it); f.press("Enter"); pg.wait_for_timeout(200)
def active(pg): return pg.evaluate("(()=>{const e=document.activeElement;return (e.getAttribute('data-field')||e.tagName)+'|'+(e.getAttribute('data-arg')||'')})()")
with sync_playwright() as p:
    bt = p.firefox if ENGINE=="firefox" else p.chromium
    b=bt.launch(); ctx=b.new_context(viewport={"width":W,"height":H},color_scheme=SCHEME,locale="de-DE",accept_downloads=True); pg=ctx.new_page()
    errs=[]; pg.on("console", lambda m: errs.append(f"{m.type}: {m.text[:200]}") if m.type in("error","warning") else None)
    pg.on("pageerror", lambda e: errs.append(f"pageerror: {str(e)[:300]}"))
    foreign=set(); pg.on("request", lambda r: foreign.add(r.url) if not r.url.startswith(("http://127.0.0.1","data:","blob:")) else None)
    t0=time.time(); pg.goto(URL); pg.wait_for_selector("#start:not([hidden])"); L("Start",f"{time.time()-t0:.1f}s")
    pg.click("#start-button"); pg.fill("#create-pass",PASS); pg.fill("#create-pass-repeat",PASS); pg.click("#create-submit")
    pg.wait_for_selector("#app:not([hidden])", timeout=90000); L("Erste Frage",f"{time.time()-t0:.1f}s")
    # --- Kap 1
    pg.fill("[data-field='profile.name']","Lena"); pg.fill("[data-field='profile.birth_date']","1990-05-17")
    pg.locator("[data-field='profile.gender']").first.check(force=True)
    pg.fill("[data-field='profile.residence']","Leipzig"); pg.locator("[data-field='profile.residence']").press("Tab")
    pg.locator("[data-field='profile.home']").first.fill("Rostock"); pg.locator("[data-field='profile.home']").first.press("Tab")
    pg.wait_for_timeout(400); shot(pg,"11_k1_ueber_dich"); nxt(pg)
    add_items(pg,["Mehr Ruhe im Alltag","Neue Stelle finden","Umzug ohne Stress"]); nxt(pg)
    b2=pg.locator("#step button", has_text="Lebenszeit anzeigen")
    if b2.count(): b2.first.click(); pg.wait_for_timeout(1200)
    shot(pg,"14_k1_lebenszeit"); nxt(pg)
    shot(pg,"15_k1_orte_leer")
    for o in ["Paris","Wien (AT)","Kopenhagen","Tokio","Kleinkleckersdorf","Lissabon"]:
        f=pg.locator("#f-trip-draft"); f.click(); f.fill(o); f.press("Enter"); pg.wait_for_timeout(300)
    L("Fokus nach Ort-Enter:",active(pg))
    ms=pg.locator("#step [data-field='visit.month']")
    for i,m in enumerate(["03","05","07","08"]):
        if ms.count()>i: ms.nth(i).select_option(m); pg.wait_for_timeout(200)
    fav=pg.locator("#step [data-field='favorite.place_id']")
    if fav.count(): fav.select_option(index=3); pg.wait_for_timeout(300)
    pg.fill("#step [data-field='favorite.why']","Licht und Meer"); pg.locator("#step [data-field='favorite.why']").press("Tab"); pg.wait_for_timeout(600)
    shot(pg,"16_k1_orte_karte"); nxt(pg)
    # --- Kap 2
    nxt(pg)
    groups=pg.eval_on_selector_all("#step [data-field='wheel.score']","els=>[...new Set(els.map(e=>e.name))]")
    for i,g in enumerate(groups[:-1]):
        pg.locator(f"#step input[name='{g}'][value='{[7,5,9,8,6,4,7,8][i%8]}']").check(force=True); pg.wait_for_timeout(120)
    pg.wait_for_timeout(500); shot(pg,"22_k2_lebensrad"); nxt(pg)
    # --- Kap 3
    shot(pg,"30_k3_innerer_leer",False)
    inner=["Anna","Ben","Mama","Papa","Chris"]
    add_items(pg,inner,"#step [data-field='people.draft']"); L("Fokus nach Name-Enter:",active(pg))
    shot(pg,"31_k3_innerer"); nxt(pg)
    shot(pg,"32_k3_kreise"); nxt(pg)
    blocks=pg.locator("#step .circle-block"); nb=blocks.count(); L("Kreise:",nb)
    names=["Jonas","Lea","Tim","Mia","Paul","Emma","Noah","Lina","Finn","Ella","Luca","Ida","Ole","Mara","Jan","Nora","Tom","Pia","Max","Zoe","Ali","Eva","Kai","Liv","Rob"]
    k=0
    for bi in range(nb):
        blk=pg.locator("#step .circle-block").nth(bi)
        if bi==0:  # Schnellauswahl innerer Kreis
            q=blk.locator("[data-action='assign']")
            for _ in range(min(2,q.count())): pg.locator("#step .circle-block").nth(bi).locator("[data-action='assign']").first.click(); pg.wait_for_timeout(250)
        for _ in range(8 if bi<5 else 0):
            if k>=len(names): break
            f=pg.locator("#step .circle-block").nth(bi).locator("[data-field='people.draft']"); f.click(); f.fill(names[k]); f.press("Enter"); pg.wait_for_timeout(250); k+=1
    L("Entwurfsfelder nach Enter:", pg.eval_on_selector_all("#step [data-field='people.draft']","els=>els.map(e=>e.value)"))
    nxt(pg); pg.locator("#step [data-action='back']").first.click(); pg.wait_for_timeout(400)
    L("Entwurfsfelder nach Zurück:", pg.eval_on_selector_all("#step [data-field='people.draft']","els=>els.map(e=>e.value)"))
    sel=pg.locator("#step [data-field='person.status']")
    if sel.count()>3: sel.nth(3).select_option(index=1); pg.wait_for_timeout(300)
    shot(pg,"33_k3_menschen"); nxt(pg)
    shot(pg,"34_k3_distanz_leer")
    d=pg.locator("#step [data-field='person.distance']"); n=d.count(); L("Distanzfelder:",n)
    vals=["1","1,5","2","3","8", "12","4","5,5","6","7","9","3","2,5","4","6","7","8","5","","3","2","6","7","4","5","9","10","1","3","6"]
    d.nth(0).click(); seq=[]
    for i in range(n):
        v=vals[i%len(vals)]
        pg.keyboard.press("Control+A"); pg.keyboard.type(v)
        pg.keyboard.press("Tab" if i%2==0 else "Enter"); pg.wait_for_timeout(150)
        seq.append(active(pg).split("|")[0])
    L("Fokus-Folge nach Tab/Enter:", ",".join(sorted(set(seq))), "| letzte 3:", seq[-3:])
    pg.wait_for_timeout(500); shot(pg,"35_k3_distanz")
    L("Fehlermeldungen Distanz:", pg.locator("#step .field-error:visible, #step [role=alert]:visible").all_inner_texts()[:3])
    nxt(pg); pg.wait_for_timeout(800); shot(pg,"36_k3_netzwerk")
    bt_=pg.locator("#step [data-action='band_toggle']"); L("Bandfilter:",bt_.all_inner_texts())
    if bt_.count()>3: bt_.nth(3).click(); pg.wait_for_timeout(500); shot(pg,"37_k3_netzwerk_filter",False); pg.locator("#step [data-action='band_toggle']").nth(3).click(); pg.wait_for_timeout(300)
    an=pg.locator("#step input[type=checkbox], #step [role=switch]")
    if an.count(): an.first.check(force=True); pg.wait_for_timeout(500); shot(pg,"38_k3_netzwerk_anonym",False); an=pg.locator("#step input[type=checkbox]"); an.first.uncheck(force=True); pg.wait_for_timeout(300)
    else: L("kein Anonym-Schalter gefunden")
    nxt(pg); shot(pg,"39_k3_reflexion"); nxt(pg)
    # --- Kap 4 knapp
    nxt(pg)
    for m in range(12):
        if m in (0,2,6):
            pg.locator("#step [data-field='month.face']").nth([3,4,5][[0,2,6].index(m)]-1).check(force=True); pg.wait_for_timeout(150)
            add_items(pg,[f"Ereignis {m+1}a",f"Ereignis {m+1}b"])
        if m==2: shot(pg,"41_k4_maerz_orte",False)
        nxt(pg)
    pg.wait_for_timeout(600); shot(pg,"45_k4_jahresband"); nxt(pg)
    pg.wait_for_timeout(600); shot(pg,"50_k5_ueberblick"); nxt(pg); shot(pg,"51_k5_erwartet"); nxt(pg)
    tg=pg.locator("#step [data-action='gratitude_toggle']")
    for i in [0,6,12]:
        if tg.count()>i: pg.locator("#step [data-action='gratitude_toggle']").nth(i).click(); pg.wait_for_timeout(200)
    shot(pg,"53_k5_dank"); nxt(pg)
    pg.fill("#step textarea","Wie viel ich trotz allem geschafft habe."); nxt(pg)
    add_items(pg,["Mehr Zeit draußen"]); nxt(pg); pg.wait_for_timeout(500); shot(pg,"61_k6_abschluss")
    ab=pg.locator("#step [data-action='finish_chapter']")
    if ab.count(): ab.first.click(); pg.wait_for_timeout(500); shot(pg,"62_k6_nach_abschliessen",False)
    # --- Menü
    pg.click("#app-menu summary"); pg.wait_for_timeout(200); shot(pg,"70_menue",False); pg.keyboard.press("Escape")
    if FULL or ENGINE=="firefox":
        # Strg+P: nur Media print + PDF ohne Knopf
        if ENGINE=="chromium":
            pg.evaluate("window.dispatchEvent(new Event('beforeprint'))")
            pg.pdf(path=str(OUT/"druck_strg_p.pdf"),format="A4")
            raw=(OUT/"druck_strg_p.pdf").read_bytes(); L("PDF Seiten (Strg+P):", raw.count(b"/Type /Page\n")+raw.count(b"/Type /Page\r")+raw.count(b"/Type /Page>>"), "Bytes", len(raw))
        pg.emulate_media(media="print"); pg.wait_for_timeout(400); pg.screenshot(path=str(OUT/"81_druck_full.png"),full_page=True); pg.emulate_media(media="screen")
        # Export lesbar + verschlüsselt
        for kind in ["readable","encrypted"]:
            pg.click("#app-menu summary"); pg.click("#menu-export"); pg.wait_for_timeout(200)
            if kind=="readable": shot(pg,"71_export_dialog",False)
            pg.check(f"input[name='export-kind'][value='{kind}']")
            with pg.expect_download() as dl: pg.click("#export-form button[type=submit]")
            path=OUT/f"export_{kind}.json"; dl.value.save_as(str(path)); L("Export",kind,dl.value.suggested_filename,path.stat().st_size,"B")
        # Entsperren nach Reload
        pg.reload(); pg.wait_for_selector("#unlock:not([hidden])"); shot(pg,"05_entsperren",False)
        pg.fill("#unlock-pass","falsch falsch"); pg.click("#unlock-submit"); pg.wait_for_timeout(2500); shot(pg,"06_entsperren_falsch",False)
        L("Fehler falsch:",pg.locator("#unlock-error").inner_text())
        pg.fill("#unlock-pass",PASS); pg.press("#unlock-pass","Enter"); pg.wait_for_selector("#app:not([hidden])")
        L("Nach Entsperren bei:",pg.locator("#step h1").first.inner_text())
        # Löschen + Import
        pg.click("#app-menu summary"); pg.click("#menu-delete"); pg.wait_for_timeout(300); shot(pg,"07_loeschen_dialog",False)
        pg.fill("#confirm-word","löschen"); pg.click("#confirm-dialog button[value=ok]"); pg.wait_for_timeout(3000)
        L("Nach Löschen sichtbar:", [s for s in ["#start","#create","#unlock","#app"] if pg.locator(f"{s}:not([hidden])").count()])
        if pg.locator("#start:not([hidden])").count(): pg.click("#start-button")
        pg.fill("#create-pass","neue passphrase 1"); pg.fill("#create-pass-repeat","neue passphrase 1"); pg.click("#create-submit"); pg.wait_for_selector("#app:not([hidden])")
        pg.click("#app-menu summary"); pg.click("#menu-import"); pg.wait_for_timeout(200)
        pg.set_input_files("#import-file", str(OUT/"export_encrypted.json")); pg.fill("#import-pass",PASS); shot(pg,"72_import_dialog",False)
        pg.click("#import-submit"); pg.wait_for_timeout(1500)
        if pg.locator("#confirm-dialog[open]").count():
            L("Import-Bestätigung:", pg.locator("#confirm-message").inner_text().replace("\n"," "), "| Wort nötig:", pg.locator("#confirm-word").is_visible())
            shot(pg,"72b_import_bestaetigung",False)
            if pg.locator("#confirm-word").is_visible(): pg.fill("#confirm-word","löschen")
            pg.click("#confirm-dialog button[value=ok]")
        pg.wait_for_timeout(4000)
        L("Import-Fehler:", pg.locator("#import-error").inner_text() if pg.locator("#import-error:not([hidden])").count() else "-")
        pg.locator("#chapter-nav button").first.click(); pg.wait_for_timeout(500)
        L("Nach Import Name:", pg.input_value("[data-field='profile.name']") if pg.locator("[data-field='profile.name']").count() else "?")
        shot(pg,"73_nach_import",False)
    L("console:",errs[:8]); L("fremd:",sorted(foreign))
    b.close()
print("\n".join(log))
