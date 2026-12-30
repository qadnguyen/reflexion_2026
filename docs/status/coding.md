# Status Coding-Agent

_Stand: 2026-12-21 · Auftrag: docs/auftraege/coding-1.md · wird bei jedem Meilenstein aktualisiert · nichts committet/gepusht_

## Fortschritt (coding-1.md)

| # | Schritt | Status |
|---|---|---|
| 0 | Spike Pyodide + CSP | **fertig** – CSP ohne `'unsafe-eval'` hält (Chromium), Ladezeit lokal ca. 2 s |
| 1 | Gerüst (Start, Kapitel-Leiste, Navigation, Footer, serve.py, Playwright) | **fertig** |
| 2 | Passphrase, Krypto, Speicher, Löschen, Datenmodell | **fertig** |
| 3 | Export/Import | **fertig**; Dateinamen `reflexion-backup-2026-DATUM.json` / `reflexion-export-lesbar-DATUM.json` passen zu den .gitignore-Mustern |
| 4 | Kap. 1 Teil A (Steckbrief, Erwartungen, Lebenszeit) | **fertig** |
| 5 | Kap. 2 Lebensbereiche + Lebensrad | **fertig** |
| 6 | Kap. 4 Monate + Jahresband | **fertig** (Orte-Hinweis im Monat aktiv) |
| 7 | Kap. 5 Dankbarkeit | **fertig** |
| 8 | Kap. 6 Wünsche + Abschlusskarte | **fertig** |
| 9 | Kap. 1 Teil B Orte/Karte | **fertig**: `scripts/build_geodata.py` → `app/content/geo/` (2317 Orte, 232 KB); Datalist, Monat oder genaues Datum, Lieblingsort, Europakarte mit Pins, Liste für Orte außerhalb, Quellen im Footer und am Bild |
| 10 | Kap. 3 Menschen | **fertig** (Runde 6): Distanz-Tabelle mit einem Feld pro Person (`inputmode=decimal`, „2,5“), Tab/Enter springt zum nächsten Distanzfeld, Bandname live, ⚠ bei ungültigem Wert (nichts überschrieben), leer = keine Angabe; radialer Netzwerkplot mit Band-Filter und Anonym-Schalter |
| 11 | Druckansicht | **fertig**: Bericht mit allen Kapiteln inkl. Karte und Netzwerk; auch per Strg+P/Browser-Menü (`beforeprint`) |
| 12 | Deploy-Vorbereitung, README | **fertig**: README.md; CI-Checks aus `pages.yml` lokal grün (Sicherheits-Greps, `fetch_pyodide.py --check`, pytest ohne Playwright) |

**Tests:** `.venv/bin/python -m pytest -q` → **120 grün** (110 Unit, 10 Browser in Chromium); die 10 Browser-Tests auch in **Firefox** grün.
- Neu dabei sind `tests/e2e/test_xss.py` (HTML/Script-Payload in Name, Wohnort, Ort, Person, Motto, Ereignis; App und Bericht) und `tests/e2e/test_karte.py` (Orte, Karte, Monatshinweis, `beforeprint`).
- **Nicht getestet:** WebKit/Safari (hier fehlen Systembibliotheken, `sudo playwright install-deps`), echte Mobilgeräte, Screenreader.

## UX-Review R1 – umgesetzt (2026-12-21)
- **B1** Strg+P druckt den Bericht (`beforeprint`).
- **W1/W2** Ab 1100 px zweispaltig: Lebensrad rechts mitlaufend, Lebenszeit-Text links vor der Grafik. Schmaler steht die Grafik oben bzw. der Text zuerst. Die Notiz ist ein kleiner Link „+ …“.
- **W3** Ereignis-Chips in 5.2/5.3 nach Monat gruppiert, `flex-wrap`, Text gekürzt auf 40 Zeichen, voller Text im `title`.
- **W4** Die Übersichtskachel Lebenszeit zeigt nur eine Mini-Grafik und „N Tage gelebt“; das Jahresband geht über die volle Breite.
- **W5** Kopfzeile: ein „Menü“ (`<details>`); „Alle Daten löschen“ steht zuletzt hinter einer Trennlinie. Escape schließt das Menü.
- **W6** Kapitel-Leiste: `nowrap` je Eintrag, flex + space-between.
- **W7** Jahresband: Ereignisliste als `<details>` unter dem Band, Mottos zweizeilig, Schrift ≥ 13 (viewBox), Punkte r = 6.
- **W8** Gesichter als Inline-SVG (`icons.py`, currentColor) im Monat und im Band. „ⓘ“ ist entfernt; Texte nennen die Stimmung in Worten.
- **W9** Heimat: zunächst ein Feld, weitere über „+ weiteren Ort“ (max. 3).

## Architektur (umgesetzt)
- **Pyodide 314.0.8** (Python 3.14.2) liegt selbst gehostet unter `app/vendor/pyodide/`: 5 Kerndateien, ca. 13,5 MB, kommen laut Security-Entscheidung ins Repo.
  - `scripts/fetch_pyodide.py` lädt das GitHub-Release-Archiv, prüft dessen sha256 und die sha256 der 5 Dateien und entpackt nur diese.
  - `--check` prüft nur (wird im CI verwendet).
- **JS-Brücke** (`app/js/`):
  - `bridge.js`: Bildschirme, Pyodide laden, Ereignis-Delegation, Speichern, Export/Import, Löschen, Frame-Buster.
  - `crypto.js`: AES-GCM-256, PBKDF2-SHA256 mit 600k Iterationen, Salt 16 B pro Dokument, IV 12 B pro Speichern, AAD `reflexion-2026/v1`, nicht extrahierbarer Schlüssel.
  - `storage.js`: localStorage nur mit dem Umschlag; `clearAll` leert auch IndexedDB und Caches; `persist()`.
- **Python** (`app/py/reflexion/`) rendert alle Inhalte als HTML-Strings mit automatischem Escaping (`markup.h`).
  - JS setzt sie per `innerHTML` ein.
  - Eingaben mit `data-field`, Knöpfe mit `data-action`. Nur registrierte Handler werden angenommen (Whitelist).
  - Nach Eingaben tauscht JS nur `[data-region]`-Blöcke aus, damit der Fokus im Feld bleibt.
- Python-Dateien kommen über `app/py/manifest.json` ins Pyodide-Dateisystem. Das Manifest erzeugt `scripts/build_manifest.py`; ein Test prüft, dass es aktuell ist.
- **CSP:** `default-src 'none'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self'; img-src 'self' blob:; font-src 'self'; connect-src 'self'; worker-src 'self'; manifest-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'`, dazu `referrer no-referrer`.
- **Texte:** `app/content/texte.json` (flach Schlüssel → Text, `{platzhalter}`, `**fett**`). Python und JS lesen dieselbe Datei. Fehlende Texte sind mit `TODO-TEXT` markiert.

## Entscheidungen zum Datenmodell (Entwurf aus release-1.md übernommen)
- (a) `life_areas` sind global definiert, die Bewertungen liegen pro Jahr.
- (b) Personen und Kreise liegen wie im Entwurf unter `years["2026"]`.
- (c) Speicher ist localStorage; ein Umschlag reicht ohne Fotos.
- (d) Das lesbare Backup ist das Klartext-Dokument selbst. Der verschlüsselte Export ist derselbe Umschlag wie im Speicher.
- Heimat: bis zu 3 Felder (`home_place_ids`).
- JS übergibt `undefined` statt `null` an Python, weil `null` in Pyodide 314 zu `JsNull` wird statt zu `None`.

## Psychologie-Review R2 (Kap. 3/Orte) – umgesetzt
- Verstorbene erscheinen in „näherkommen 2027“/„mehr Abstand“ nicht mehr (außer bereits gewählt); in Kap. 5 bleiben sie wählbar. Test: `test_reflection_hides_deceased_unless_selected`.
- Rollentext „auch hier“ → „weiterer Kreis“.

## Security-Review R1 – Freigabe mit Auflagen
- Security hat in meinem Code nachgebessert (nicht zurückdrehen): `webapp.start/validate_import` rendern probeweise (kaputte Backups werden abgelehnt); `storage.clearAll` löscht nur Einträge mit Präfix „reflexion“.
- **A1 erledigt:** Datenschutzhinweis (Text aus security.md §6) als `<details>` im Footer, Texte `datenschutz.*` in texte.json; Kontaktweg ist `TODO-TEXT` (Auftraggeberin).
- A3 offen: Safari manuell testen.
- Empfehlungen R2 (offen): E1 Freitext-Längen rekursiv in `normalize()`, E2 Auto-Sperre nach 15 Min, E3 XSS-Test erweitern (Erwartungen, eigene Bereiche, Dankbarkeit, Wünsche, Kreise, Import), E4 optionaler Playwright-CI-Job, E5 e2e-Test Frame-Schutz.

## Offene Punkte
- Backlog (Psychologie R2): Restliche feste Texte nach texte.json (Tabellenköpfe Distanz, Statistik-Überschriften, „Hinzufügen“, „keine Angabe“, Netzwerk-Beschreibung in charts.py).
- Release 2: Namen in Dankbarkeits-Einträgen beim Anonym-Schalter mit anonymisieren (pdf.hinweis_anonym benennt das derzeit ehrlich).
- UX-Leitfaden: Checkbox „Verstanden“ und Anzeigen-Knopf am Passphrase-Feld sind noch offen. UX-Review Runde 2 (Kap. 3, Karte) steht aus.
- Die Lebensrad-Beschriftungen sind in der kleinen Übersichtskachel sehr klein (die Kachel verlinkt auf Kap. 2).
- WebKit/Safari ungetestet.

## Offene Fragen
- keine blockierenden

## Nächste Schritte
Schritt 4 (Erwartungen, Destatis-JSON, Lebenszeit-SVG) → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12.
