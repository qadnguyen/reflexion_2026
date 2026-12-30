# Auftrag Coding-1: Release 1 (MVP, Kapitel 1–6)

_Von: PMO · 2026-12-19 · verbindliche Feature-Quelle für Coding_

**Quellen:** `docs/releases/release-1.md` (Scope, MVP-Minimalform, DoD, Datenmodell), `docs/konzept_kapitel.md` (Felder, Texte, Berechnung, Kontrollwerte), Vorgaben aus `docs/auftraege/security-1.md` bzw. `docs/security.md`. Bei Widerspruch gilt release-1.md; Unklarheiten an den PMO.

**Rahmen:** Pyodide selbst gehostet + kleine JS-Brücke (kein PyScript), CSP ohne `'unsafe-eval'`, Grafiken als SVG aus Python (`app/py/reflexion/`, ohne Browser-Abhängigkeit, pytest), Nutzertexte nur per `textContent`/escaped, keine Fremd-Requests, Laptop zuerst. `content/questions.json` ist überholt – nicht verwenden.

## Reihenfolge (jeder Schritt lauffähig abschließen, Status in `docs/status/coding.md`)

| # | Schritt | Fertig, wenn |
|---|---|---|
| 0 | **Spike** (läuft): Pyodide gepinnt unter `app/vendor/`, sha256 dokumentiert, JS-Brücke, CSP-Test, Ladezeit messen | Python rendert ein SVG im Browser ohne CSP-Verstoß; Ergebnis an PMO + SEC. **Bei `'unsafe-eval'`-Bedarf: stoppen und melden.** |
| 1 | **Gerüst:** Startbildschirm, Kapitel-Leiste (6 Kapitel, alle aktiv, Status), Navigation, Footer mit Hilfsangeboten, `serve.py`, Playwright-Grundtest | Man kann zwischen allen 6 (noch leeren) Kapiteln springen |
| 2 | **Passphrase + Krypto + Speicher:** Festlegen/Entsperren/Neu anfangen, Autosave, „Alle Daten löschen“, Datenmodell mit `schema`-Version + Migrationsfunktion | Roundtrip-, Falsche-Passphrase- und Manipulations-Tests grün |
| 3 | **Export/Import:** Dialog „lesbar (JSON)“ / „verschlüsselt“ mit Hinweistext, Import mit Validierung | Export → Löschen → Import stellt alles wieder her |
| 4 | **Kap. 1 Teil A:** Steckbrief, Erwartungen (Typ-Chip), Lebenszeit-Grafik (Destatis b01/b02 als kleine JSON-Datei mit Quelle/Stand, Interpolation, Kontrollwerte als Tests) | Grafik nur auf Knopfdruck, Schalter „nur gelebte Zeit“, Text mit gerundeten Werten |
| 5 | **Kap. 2:** Chips (14, 8 vorausgewählt, eigene, min 3/max 12, Abwählen = `active:false`), Skala + Notiz, Lebensrad-SVG | Abwählen/Wiederwählen verliert keine Werte (Test) |
| 6 | **Kap. 4:** Einstieg, 12 Monatsbildschirme (Gesichter 2/4/5/7/9, eigene Stimmung, Regler, Motto, bis 5 Ereignisse mit optionalem Lebensbereich), Jahresband-SVG | Lücken statt 0; Orte mit Datum werden angezeigt, sobald Schritt 9 da ist |
| 7 | **Kap. 5:** Kacheln, Erwartet/Eingetreten/Ungeplant (3 HTML-Spalten), Dankbarkeit (Auswahl nach Herkunft + eigene, bis 5, „weil …“), Mosaik, Überraschung, Abschlusskarte | Funktioniert auch, wenn Kap. 1–4 leer sind |
| 8 | **Kap. 6:** Wünsche 2027 (bis 3), Anzeige auf Abschlusskarte | — |
| 9 | **Kap. 1 Teil B:** Ortsliste + Autovervollständigung, Orte mit optionalem Datum, Lieblingsort, Europa-Karte (SVG, Pins, Liste für Orte außerhalb) | **Erst nach Freigabe der Datenquellen durch SEC**; Freitext-Rückfall ohne Pin |
| 10 | **Kap. 3:** innerer Kreis, Kreise, Menschen je Kreis (Haupt-/Tag-Kreis, Status), Distanz als Zahlenfeld 0–10 je Person in einer Tabelle mit Tab-Folge nur über die Distanzfelder (Runde 6), radialer Netzwerk-SVG mit Distanzfilter, Anonym-Schalter, Statistik, 3 Reflexionsfragen | Plot mit 100 Testpersonen bleibt lesbar (Kürzel); Tab-Folge per Playwright getestet; ungültige Werte (<0, >10, Text) werden abgefangen |
| 11 | **PDF-Druckansicht** „Mein Jahr 2026“ (alle Grafiken + Texte, `print.css`) | In Chrome/Firefox als PDF brauchbar |
| 12 | **Deploy-Vorbereitung** mit SEC (Workflow, `.gitignore`), README | Workflow grün in einem Test-Repo bzw. lokal geprüft |

Hinweis: Texte, die in konzept_kapitel.md fehlen (Start, Passphrase, Kap. 6, Export-Hinweis), kommen aus `psychologie-1`; bis dahin Platzhalter mit `TODO-TEXT` markieren.

## Abgabe
Nach jedem Schritt: `docs/status/coding.md` aktualisieren (fertig/offen/Abweichungen). Nach Schritt 12: Meldung an PMO für die Reviews.
