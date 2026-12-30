# Reflexion 2026

Eine geführte Jahresreflexion im Browser: Ich & Ort, Lebensbereiche, Menschen, Monate, Dankbarkeit und Wünsche für 2027.
Am Ende steht ein druckbarer Bericht (PDF über den Druckdialog des Browsers).

- **Lokal und verschlüsselt:** Alle Antworten bleiben im Browser des eigenen Geräts. Sie werden mit AES-GCM-256 verschlüsselt; der Schlüssel entsteht per PBKDF2 aus deiner Passphrase.
- **Kein Server, kein Tracking, keine Fremd-Requests.** Die Passphrase lässt sich nicht wiederherstellen; Backups exportierst du selbst.
- **Technik:** statische Seite. Die Logik ist Python und läuft im Browser über selbst gehostetes [Pyodide](https://pyodide.org) 314.0.8. Dazu kommt eine kleine JS-Brücke für Krypto, Speicher und Ereignisse. PyScript wird nicht verwendet.
- **Strikte CSP** ohne `'unsafe-eval'` und ohne `'unsafe-inline'`; nur `'self'` und `'wasm-unsafe-eval'`.

## Starten

```bash
python3 serve.py          # http://127.0.0.1:8000/
python3 serve.py 8080     # anderer Port
```

`serve.py` lauscht nur auf 127.0.0.1, setzt die richtigen MIME-Typen (`.wasm`, `.mjs`) und schaltet das Caching ab. Direkt per `file://` geöffnet läuft die App nicht, weil Browser dort keine Module und kein WebAssembly laden.

## Tests

```bash
python3 -m venv .venv && .venv/bin/pip install pytest playwright
.venv/bin/python -m playwright install chromium firefox

.venv/bin/python -m pytest -q                                  # Unit- und Browser-Tests
.venv/bin/python -m pytest -q --ignore=tests/e2e               # nur Python-Logik (wie im CI)
REFLEXION_BROWSER=firefox .venv/bin/python -m pytest -q tests/e2e
```

Ohne Playwright werden die Browser-Tests übersprungen.

Die Browser-Tests prüfen:
- Verschlüsselung, falsche Passphrase und manipulierte Daten;
- Export/Import, Löschen;
- den Durchklick aller Kapitel samt Druckansicht;
- Orte/Karte und Tastaturbedienung der Distanz-Tabelle;
- Escaping von HTML/Script in Nutzereingaben;
- dass weder CSP-Verstöße noch Fremd-Requests auftreten.

## Skripte (nur lokal, Ergebnisse liegen im Repo)

| Skript | Zweck |
|---|---|
| `scripts/fetch_pyodide.py` | Lädt das Pyodide-Release und prüft die sha256 von Archiv und Dateien; `--check` prüft nur (CI). |
| `scripts/build_manifest.py` | Erzeugt `app/py/manifest.json` (Liste der Python- und Inhaltsdateien für den Browser). **Nach jeder neuen Datei ausführen**; ein Test prüft das. |
| `scripts/build_lifetable.py` | Destatis-Sterbetafel 2023/2025 (xlsx) → `app/py/reflexion/data/sterbetafel_2023_2025.json`. |
| `scripts/build_geodata.py` | Natural Earth 50m + GeoNames → `app/content/geo/` (Europakarte, Ortsliste, Quellen). Rohdaten bleiben außerhalb des Repos. |

## Aufbau

```
app/                  # wird so auf GitHub Pages veröffentlicht
  index.html          # Bildschirme, Dialoge, CSP
  css/                # app.css, print.css
  js/                 # bridge.js (Brücke), crypto.js (WebCrypto), storage.js (localStorage)
  py/reflexion/       # Python: Modell, Kapitel 1–6, Grafiken (SVG), Bericht
  content/texte.json  # alle UI-Texte an einer Stelle
  content/geo/        # Karten- und Ortsdaten
  vendor/pyodide/     # Pyodide 314.0.8 (MPL-2.0, sha256-geprüft)
scripts/              # Build-Skripte (siehe oben)
tests/                # pytest; tests/e2e = Playwright
docs/                 # Konzept, Methoden, Sicherheit, Deployment, Status
```

Wie es zusammenspielt:
- Python rendert jeden Schritt als HTML-String mit automatischem Escaping.
- Die JS-Brücke setzt das HTML ein und leitet `data-action`/`data-field`-Ereignisse an registrierte Python-Handler weiter.
- Gespeichert wird nur der verschlüsselte Umschlag.

## Quellen und Lizenzen

- Lebenserwartung: Statistisches Bundesamt (Destatis), Sterbetafel 2023/2025, Tabellen 12613-b01/b02.
- Kartengrundlage: Natural Earth (gemeinfrei).
- Ortsdaten: GeoNames, CC BY 4.0.
- Pyodide: MPL-2.0 (siehe `app/vendor/pyodide/NOTICE.txt`).

Mehr in `docs/` (Sicherheit: `docs/security.md` und `SECURITY.md`, Veröffentlichung: `docs/deployment.md`).
