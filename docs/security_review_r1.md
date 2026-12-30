# Security-Review Release 1

_Prüfer: Data Security & IT Consultant Agent · 2026-12-21 · Grundlage: Checkliste `docs/security.md` §7, Stand des Arbeitsverzeichnisses (nichts committet)_

## Ergebnis

**Freigabe: JA, mit 3 Auflagen** (siehe unten). Es gibt keine kritischen oder hohen Befunde.
Zwei mittlere Befunde habe ich direkt behoben und mit Tests abgesichert. Danach laufen **120 Tests grün** (`.venv/bin/python -m pytest -q`). Ein simulierter CI-Lauf ohne Playwright ergibt 110 grün und 1 übersprungen.

### Auflagen vor Go-live bzw. vor dem Weitergeben des Links
| # | Auflage | Wer |
|---|---|---|
| A1 | ✅ **umgesetzt 2026-12-21** (Footer `<details>`, `datenschutz.*`); offen nur: Kontaktweg (TODO-TEXT) durch Auftraggeberin. **Datenschutzhinweis** mit Hosting-Hinweis (GitHub Pages, IP-Logs) und Kontaktweg in die App aufnehmen, z. B. als `<details>` im Footer. Textvorschlag: `security.md` §6. Den Kontaktweg muss die Auftraggeberin festlegen | Coding + Auftraggeberin |
| A2 | **GitHub-Account und Repo absichern**, bevor der erste Push live geht: Passkey bzw. 2FA, Ruleset, Secret Scanning, Push Protection, Actions-Rechte (`deployment.md` §2 und §6) | Auftraggeberin |
| A3 | **Safari/WebKit** ist ungetestet. Wird der Link an Mac- oder iPhone-Nutzende gegeben, vorher einmal manuell testen: Konsole ohne CSP-Fehler, Entsperren, Export/Import | Coding/UX |

---

## Prüfpunkte

| Bereich | Befund | Bewertung |
|---|---|---|
| **CSP** | `index.html` enthält exakt die vereinbarte Policy: `default-src 'none'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self'; img-src 'self' blob:; font-src 'self'; connect-src 'self'; worker-src 'self'; manifest-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'`, dazu `referrer no-referrer`. Vor der CSP stehen nur `charset`/`viewport`, die nichts laden. Kein Inline-Skript, keine `on*`- oder `style`-Attribute (CI-Check grün). Die e2e-Tests laufen **ohne** `bypass_csp` und prüfen Konsolenfehler und Fremd-Requests (Chromium und Firefox) | ✅ |
| **Escaping (Python → innerHTML)** | `markup.h()` escaped alle Kinder und **alle Attributwerte** mit `html.escape(quote=True)`. `Markup` wird außerhalb von `markup.py` nur für leere Strings und in `texts.rich()` erzeugt, dort auf bereits escapten Text mit escapten Platzhaltern. Es gibt keine f-String-HTML-Konstruktion mit Nutzerdaten, kein `href`/`style`/`on*` aus Python. SVG-Texte (Jahresband, Karte, Netzwerk) und der Druckbericht laufen über dieselben Funktionen. `data-*`-Werte sind IDs und werden ebenfalls escaped. In JS sind die einzigen `innerHTML`-Senken Python-HTML (`#step`, `#chapter-nav`, `#report`, `template`), alles andere läuft über `textContent` | ✅ |
| **`tests/e2e/test_xss.py`** | Guter Test: Die Payload `<img src=/xss-…>` / `<script>` steht in Name, Wohnort, Ort, Person, Motto und Ereignis. Geprüft werden kein Request auf `/xss-*`, keine injizierten Elemente in `#step`/`#report`, die Werte bleiben als Text bzw. Attribut erhalten, und auch die Druckansicht ist abgedeckt. Lücke: Erwartungen, Lebensbereiche (eigener Bereich), Dankbarkeit und Wünsche fehlen. Wegen des zentralen Escapings ist das Risiko gering, die Felder sollten aber ergänzt werden (E3) | ✅ (Ergänzung empfohlen) |
| **Krypto** (`crypto.js`) | AES-GCM-256, PBKDF2-SHA256 mit 600.000 Iterationen. `iter` aus Umschlägen ist auf 600k–10M begrenzt (schützt vor Downgrade und Rechenzeit-Angriff). Salt 16 B pro Dokument, **neuer IV 12 B je `seal()`**, AAD `reflexion-2026/v1`, Key `extractable: false`. Die Passphrase wird nach dem Ableiten aus den Feldern gelöscht und nie gespeichert oder geloggt. Kein `console.log`, und `console.error` enthält keine Nutzerdaten. Falsche Passphrase oder manipuliertes `ct` → neutrale Meldung, Speicher unverändert (Tests vorhanden). Neu: ein Test prüft, dass der IV sich je Speichern ändert und das Salt gleich bleibt | ✅ |
| **Speicher** | localStorage enthält nur `reflexion-2026:doc` mit dem Umschlag. Der Test bestätigt, dass kein Klartextname darin steht. `persist()` wird angefragt | ✅ |
| **Löschen** | **Befund I-2 (mittel, behoben):** `clearAll()` löschte **alle** IndexedDB-Datenbanken, Caches und den sessionStorage der Origin. Unter `<user>.github.io` hätte das Daten **anderer Projekte** derselben Origin vernichtet. Jetzt wird nur gelöscht, was das Präfix `reflexion` trägt. Ein Test prüft, dass ein fremder localStorage-Schlüssel erhalten bleibt | ✅ nach Fix |
| **Export** | Verschlüsselt ist vorausgewählt. Lesbar nur mit Hinweis (Texte von Security geprüft). Die Dateinamen `reflexion-backup-2026-DATUM.json` und `reflexion-export-lesbar-DATUM.json` werden von `.gitignore` erfasst (`git check-ignore` geprüft, `.gitignore` bleibt unverändert) | ✅ |
| **Import** | Größenlimit 5 MB in JS und Python, JSON-Parse mit Fehlerbehandlung, Umschlag-Prüfung, `schema` muss passen, Strukturtypen werden geprüft. **Befund I-1 (mittel, behoben):** Strukturell kaputte Dokumente wurden angenommen (z. B. `places: [1]`, `months: "x"`, ungültiges Geburtsdatum, falscher Typ bei `distance`). `start()` setzte das Dokument **vor** dem Rendern. Ein Absturz hinterließ deshalb ein halb geladenes Dokument, das der nächste Autosave verschlüsselt gespeichert hätte. Danach wäre die App beim Entsperren nicht mehr gestartet. **Fix:** `validate_import()` rendert jetzt jeden Schritt und den Bericht probeweise und lehnt die Datei bei jedem Fehler ab. `start()` übernimmt das Dokument erst nach erfolgreichem Rendern. 2 neue Unit-Tests | ✅ nach Fix |
| **Frame-Schutz** | `window.top !== window.self` → `<html hidden>` und Abbruch. Per Code-Review geprüft, nicht dynamisch getestet. Restrisiko gering, weil ein fremder Frame keine Daten lesen kann | ✅ |
| **Namen Dritter** | `document.title` nutzt nur statische Schritt-Titel. Fehlermeldungen enthalten Feldnamen, keine Werte. Der Anonym-Schalter für den Netzwerkplot ist vorhanden | ✅ |
| **Pyodide** | `fetch_pyodide.py --check` ist grün (5 Dateien, sha256). Kein `loadPackage`/`micropip`. Requests gehen nur an die eigene Origin | ✅ |
| **Attributionen** | Destatis, Natural Earth und GeoNames stehen vollständig im Footer und als Bildunterschrift an Lebenszeit-Grafik und Karte, also auch im Druckbericht. Wortlaut wie in `security.md` §4 | ✅ |
| **Workflow/CI** | Actions sind auf SHA gepinnt, `permissions: contents: read`, Schreibrechte nur im Deploy-Job, kein Deploy aus PRs, `persist-credentials: false`. Sicherheits-Checks lokal grün. pytest läuft im CI **ohne** Browser-Tests (`importorskip`), deshalb werden CSP und XSS dort nicht geprüft (E4) | ✅ |
| **Repo-Stand** | Keine Secrets gefunden (Muster-Scan aller unversionierten Dateien). Keine Backups, keine `.env`. `.venv/` und `__pycache__/` sind ignoriert. `app/` ist ca. 14 MB groß, davon 13,5 MB Pyodide. `docs/ux_screenshots/` enthält **fiktive** Testdaten („Lena“, Leipzig, 17.05.1990), Stichprobe geprüft | ✅ |

---

## Empfehlungen (keine Auflagen, für Release 2)
| # | Empfehlung | Priorität |
|---|---|---|
| E1 | Freitext-Längen auch **beim Import** durchsetzen. `normalize()` sollte alle Strings rekursiv kürzen (z. B. 500 bzw. 80 Zeichen). Zurzeit werden 2 MB lange Namen übernommen. Das ist kein Sicherheitsproblem, aber unnötig | mittel |
| E2 | **Auto-Sperre** nach z. B. 15 Minuten Inaktivität: speichern, dann neu laden. Zurzeit gibt es nur „Sperren“ von Hand | mittel |
| E3 | `test_xss.py` um Erwartungen, eigene Lebensbereiche, Dankbarkeit, Wünsche und Kreise ergänzen. Außerdem einen Import-XSS-Test mit präpariertem lesbarem Backup | niedrig |
| E4 | Einen optionalen CI-Job mit Playwright und Chromium (`playwright install --with-deps chromium`) für die CSP- und XSS-e2e-Tests | niedrig |
| E5 | Den Frame-Schutz per e2e-Test prüfen (Seite im iframe → `html[hidden]`) | niedrig |

## Änderungen durch Security in diesem Review
- `app/py/reflexion/webapp.py`: `start()` übernimmt das Dokument erst nach erfolgreichem Rendern, `validate_import()` mit `_smoke_render()` (I-1).
- `app/js/storage.js`: `clearAll()` löscht nur eigene Einträge (I-2).
- `tests/test_webapp.py`: 2 Tests (I-1). `tests/e2e/test_app.py`: IV-Wechsel je Speichern und Erhalt fremder Schlüssel beim Löschen.
