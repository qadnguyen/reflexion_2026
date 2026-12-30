# UX-Review Release 1

_UX-Agent · Runde 2 (Endprüfung) · Stand 2026-12-21_

# Runde 2 – Endprüfung

**Freigabe UX: JA**, unter einer Bedingung. Im Footer unter „Datenschutz“ steht noch **„Kontakt: TODO-TEXT [Name/Kontaktweg eintragen]“**. Das muss die Auftraggeberin vor dem Go-live füllen; es ist inhaltlich und keine Coding-Aufgabe. Einen UX-Blocker für Coding gibt es nicht.

## Wie geprüft
- `serve.py 8765`. Durchklick mit `docs/ux_screenshots/walk2.py` in Chromium mit 1366×768 und 1920×1080, jeweils hell und dunkel, sowie in **Firefox** mit 1366 hell.
- Testdaten: 6 Orte (davon 1 außerhalb Europas, 1 unbekannt), 29 Personen in 3 Kreisen + innerer Kreis, Monate, Dankbarkeit, Wünsche, danach Export → Reload/Entsperren → Löschen → Import.
- Zusätzlich lief **Kap. 3 mit 100 Personen** (`k3_100.py`) mit echtem Tippen: Tab-Durchlauf durch 100 Distanzfelder, Plot, Filter, Anonym-Schalter.
- Screenshots: `docs/ux_screenshots/r2_*`, `r2_k3_100/`. PDF (Strg+P): `r2_1366_light/druck_strg_p.pdf`.
- Ergebnis in allen Läufen: keine Seitenfehler, keine CSP-Verstöße, keine fremden Requests. In Firefox gibt es nur die Pyodide-Warnung „WebAssembly try deprecated“; sie ist harmlos.
- Zeit bis zur ersten Frage: 5–10 s (Chromium), 8 s (Firefox).

## R1-Befunde überprüft
| # | Status |
|---|---|
| B1 Strg+P | ✓ `beforeprint` füllt den Bericht, das PDF hat 10 Seiten. |
| W1 Lebensrad | ✓ zweispaltig, Rad rechts mitlaufend. Rest: Die Skala bricht in 8+2 Knöpfe um, die Beschriftung am Rad ist < 12 px (→ R2-Liste). |
| W2 Lebenszeit | ✓ Text links, Grafik rechts. |
| W3 Ereignisse 5.2/5.3 | ✓ nach Monat gruppiert, Chips fließend. |
| W4 Kacheln 5.1 | ✓ Lebenszeit-Kachel kurz, Jahresband über volle Breite. |
| W5 Menü | ✓ ein Menü, „Alle Daten löschen“ zuletzt hinter einer Trennlinie. |
| W6 Leiste | ✓ einzeilig. |
| W7 Jahresband | ✓ Ereignisliste als `<details>`, Reise-Pins, größere Punkte. |
| W8 Gesichter | ✓ SVG, auch ohne Emoji-Schrift überall sichtbar; ⓘ entfernt. |
| W9 Heimat | ✓ ein Feld + „+ weiteren Ort“. |

## Neu geprüft
- **Kap. 3 Eingabe:** Enter fügt hinzu, der Fokus bleibt im Feld, das Feld leert sich (Chromium und Firefox, mit echtem Tippen). Schnellauswahl aus dem inneren Kreis funktioniert. 97 Personen ließen sich ohne Duplikate anlegen.
- **Distanz:** Tab und Enter springen nur von Distanzfeld zu Distanzfeld, nach dem letzten Feld geht es zu „Weiter“. „1,5“ und „2,5“ mit Komma werden angenommen. „12“ zeigt ⚠ am Feld und oben mit Namen. Leere Felder bleiben „keine Angabe“ und erscheinen unter dem Plot als „Noch ohne Distanz: …“. 100 Felder dauern per Tab ca. 6 s reine Tippzeit.
- **Netzwerk:** Ringe und Sektoren sind beschriftet, „Ich“ steht in der Mitte, neu = Stern. Der Bandfilter zeigt die Anzahl, der Anonym-Schalter zeigt Nummern. Statistik-Tabellen stehen darunter. Bei 100 Personen werden die Kürzel ausgeblendet; die Punkte bleiben unterscheidbar.
- **Orte/Karte:** Die Autovervollständigung (datalist) funktioniert, „Wien (AT)“ und „Paris“ werden erkannt, „Kleinkleckersdorf“ erscheint als „ohne Kartenpunkt“. Monat je Ort lässt sich wählen, Pins für Wohnort/Heimat/Reise/Lieblingsort haben eine Legende, Tokio steht als „Außerhalb der Karte“. Die Orte mit Monat tauchen im Monatsrückblick und als Pins im Jahresband auf.
- **Entsperren nach Reload:** Es geht an der letzten Stelle weiter. Eine falsche Passphrase ergibt „⚠ Das hat nicht geklappt … deine Daten sind unverändert.“
- **Export/Import:** Der Dialog hat 2 Optionen (verschlüsselt ist voreingestellt) und einen Hinweis zu Downloads und Cloud. Dateinamen sind sprechend. Löschen erfolgt mit Bestätigungswort. Import → Bestätigung „ersetzt deine aktuellen Antworten“ → Daten wiederhergestellt.
- **Footer:** Hilfsangebote und Datenschutz sind eingeklappt, der Text ist knapp (129 Wörter) und verständlich. Offen ist nur der Kontakt (TODO-TEXT, siehe oben).

## Für Release 2 (keine Blocker)
1. **Netzwerk ≤ 40 Personen:** Kürzel um die Mitte überlappen („An“/„Be“/„bis 2“), und gleiche Kürzel sind mehrdeutig („Pa“ = Papa und Paul). Bei Kollision 3 Buchstaben oder eine Ziffer verwenden. Den innersten Ring etwas vom „Ich“ abrücken, die Ringbeschriftung neben statt auf die Achse setzen.
2. **Netzwerkplot bei 1366×768:** Über dem Plot sind ca. 100 px leer, die untere Hälfte liegt unter dem Falz. Den oberen Rand entfernen, Höhe `max-height: 75vh`.
3. **5.3 mit vielen Menschen:** Bei 30–100 Personen entsteht eine lange Chip-Wand. Zuerst innerer Kreis und Herzmenschen zeigen, „alle anzeigen“ als Link.
4. **Orte:** Liste und Karte zweispaltig wie beim Lebensrad. „genaues Datum“ als kleiner Link in der Zeile statt als eigene Zeile. Die Kartenlegende ist sehr groß (skaliert mit dem SVG); besser als HTML unter der Karte. Statt „Außerhalb der Karte: …, Kleinkleckersdorf“ zwei Angaben: „außerhalb Europas“ bzw. „ohne Kartenpunkt“.
5. **Lebensrad-Skala:** 10 Knöpfe in einer Reihe (Knöpfe ca. 2.4rem). Die Beschriftung am Rad ≥ 12 px (größere viewBox-Schrift).
6. **Kacheln 5.1:** In der Karten-Kachel die Quellenangabe weglassen (sie steht im Footer).
7. **Import-Bestätigung:** Knopf „Backup laden“ statt „Bestätigen“. Danach ein Satz, welche Passphrase ab jetzt gilt.
8. **Kap. 4 Ereigniszeile:** Das Textfeld ist schmaler als die Bereichsauswahl (N3 aus R1). `grid-template-columns: 1fr 13rem auto`.
9. **Distanz:** Der Bandname aktualisiert sich erst beim Verlassen des Feldes (`change`). Live bei `input` wäre direkter.
10. Offene Nice-to-haves aus R1: N4 „weil weil“, N6 Rückmeldung nach „Abschließen“ mit Backup-Hinweis, N7 ✓ bei übersprungenen Kapiteln, N8 Dark-Mode-Ton „gelebt“.
11. Testhinweis: Mit Playwright `fill()` (Wert ohne Tastenereignisse) + Enter bleibt in Kap. 3 in Chromium der Name im Feld stehen. Mit echtem Tippen tritt das nicht auf, ist also kein Nutzerproblem. Für automatisierte Tests `type()` verwenden oder den Entwurf beim Hinzufügen direkt aus dem Feldwert lesen.

## Nächster Schritt
Testplan (Teil C unten) mit 2–3 Personen nach Go-live bzw. auf der Testversion.

---

# Runde 1

_Runde 1: Browser-Review Kap. 1, 2, 4, 5, 6 + Druckansicht · Stand 2026-12-21_

**Freigabe R1: nein, noch nicht.** Es gibt einen Blocker (B1), der sich mit einer Zeile beheben lässt. Dazu kommen 9 wichtige Punkte. Kap. 3 und die Karte sind noch im Bau und folgen in Runde 2.

## Wie geprüft
- `python3 serve.py 8765`, Headless-Chromium aus `.venv`, kompletter Durchklick mit Testdaten. Skript: `docs/ux_screenshots/walk.py <breite> <höhe> <light|dark> <ordner>`.
- Testdaten: Name, Geburtsdatum, 3 Erwartungen, 9 Lebensbereiche (einer unbewertet), 12 Monate (2 ohne Stimmung, Juli mit 5 Ereignissen und Bereichen), Dankbarkeit (3), Überraschung, 2 Wünsche.
- Screenshots: `docs/ux_screenshots/r1_{1366,1920}_{light,dark}/` (Viewport + `_full`), PDF: `r1_1366_light/druck.pdf` (7 Seiten A4).
- Hinweis: Chromium unter Linux zeigt `ⓘ` und 2 der 5 Gesichter als leere Kästchen (Tofu), weil keine Emoji-Schrift installiert ist. Auf Mac/Windows erscheinen sie meist, siehe W8.

## Was gut ist
- **Start < 1 Min.:** 4 s bis zum Start, ca. 7 s bis zur ersten Frage (inkl. Passphrase). Starttext 3 Sätze, 1 Knopf.
- Keine Konsolenfehler, keine CSP-Verstöße und keine fremden Requests (in allen 4 Läufen).
- Kapitel-Leiste mit ○ ◐ ✓, „Schritt x von y“, „Weiter zu Kapitel n: …“ und Monatsleiste J–D mit Punkten für ausgefüllte Monate funktionieren wie im Leitfaden.
- Fokus springt auf das `h1`, der Fokusrahmen ist überall sichtbar (3 px) und die Tab-Reihenfolge ist logisch.
- Lebensrad einfarbig, Namen + Werte am Rand, unbewerteter Bereich gestrichelt. Jahresband mit **einer Zeile pro Lebensbereich** und Lücken in der Kurve (Apr, Okt). Mosaik mit Herkunft als Wort.
- Passphrase-Fehler direkt am Feld mit ⚠. Ladefehler von Python zeigt einen Hinweiskasten.
- Dark Mode ist durchgängig, alle Grafiken folgen dem Thema.
- Druckansicht (über den Knopf) vollständig und sauber: 7 Seiten, Navigation ausgeblendet.

---

## Blocker
| # | Befund | Änderungsvorschlag |
|---|---|---|
| **B1** | **Strg+P bzw. das Browser-Menü „Drucken“ ergibt eine leere Seite** (`druck_ohne_knopf.pdf`). Der Bericht wird nur über den Knopf „Drucken / PDF“ befüllt, und `#step` ist im Druck ausgeblendet. Viele drucken aber per Tastenkürzel. | In `bridge.js`: `window.addEventListener("beforeprint", () => { if (webapp) $("#report").innerHTML = webapp.report_html(); });`. `openPrint()` ruft dann nur noch `window.print()` auf. |

## Wichtig
| # | Befund | Änderungsvorschlag |
|---|---|---|
| W1 | **Lebensrad erst ganz unten** (nach 9 Fragen ca. 1.800 px). Man sieht das Rad beim Bewerten nicht wachsen. Bei 1920 px bleibt die halbe Breite leer. | Ab `min-width: 1100px` zweispaltig: Fragen links (42rem), Rad rechts `position: sticky; top: 1rem`. Darunter einspaltig mit dem Rad **oben**. „Was hat diesen Wert geprägt?“ kleiner als Textlink „+ Notiz“. |
| W2 | **Lebenszeit: Der Text mit den Zahlen steht erst nach ca. 1.000 px Grafik**, bei 1366×768 ist er nicht zu sehen. | Den Text (oder seinen ersten Satz mit den Zahlen) **über** die Grafik setzen, oder wie W1 zweispaltig (Grafik links, Text rechts sticky). |
| W3 | **Kap. 5.2/5.3: jedes Ereignis als eigene Zeile**, ohne Monat. Mit 12×5 Ereignissen wären das bis zu 60 Zeilen. | Nach Monat gruppieren (kleine Überschrift „Januar“) und Chips fließend in einer Reihe (`display:flex; flex-wrap:wrap`). Text auf ca. 40 Zeichen kürzen, voller Text als `title`. Monate ohne Ereignisse entfallen. |
| W4 | **5.1 Kacheln:** Die Lebenszeit-Kachel enthält den ganzen Text (ca. 1.000 px hoch). Die Jahresband-Miniatur ist unlesbar klein. | Lebenszeit-Kachel = Mini-Grafik + 1 Zeile („13.365 Tage gelebt“). Jahresband-Kachel über die volle Breite (`grid-column: 1 / -1`). |
| W5 | **Kopfzeile mit 5 gleichrangigen Knöpfen**, darunter dauerhaft das rote „Alle Daten löschen“. Das lenkt ab und lädt zum Fehlklick ein. | Ein Knopf „Menü“ (`<details>` oder `<button aria-expanded>`) mit: Backup speichern · Backup laden · Drucken/PDF · Sperren · *Trennlinie* · Alle Daten löschen. „Gespeichert“ bleibt sichtbar. |
| W6 | **Kapitel-Leiste bricht um** („6 / Wünsche / 2027“ über zwei Zeilen), die Abstände sind ungleich. | Je Eintrag `white-space: nowrap`, Liste mit `display:flex; justify-content:space-between`. Optional Kurztitel „Wünsche“. |
| W7 | **Jahresband: Ereignistexte nur per Maus-Tooltip** (nicht per Tastatur erreichbar). Mottos sind auf ca. 8 Zeichen gekürzt („Durchhal…“), die Schrift ist ca. 11 px. | Unter dem Band dieselbe Monatsliste wie im Druck als `<details>` „Alle Ereignisse anzeigen“. Mottos zweizeilig umbrechen statt kürzen. Schrift in Grafiken ≥ 12 px. Ereignispunkte ≥ 8 px. |
| W8 | **Gesichter und ⓘ hängen an der System-Emoji-Schrift** und sehen je nach Gerät, Druck und Dark Mode unterschiedlich aus (hier fehlen 2 von 5). Die Gesichter tragen aber die Bedeutung. | Gesichter als kleine Inline-SVG aus Python (Kreis + Mund, `currentColor`), einheitlich auch im Jahresband und Druck. Für ⓘ: nur „Hilfe“ mit ▸ (das gibt es durch `<summary>` schon). |
| W9 | **„Über dich“ zeigt immer 3 Heimat-Felder.** Der Bildschirm ist dadurch ca. 1.700 px lang, „Weiter“ liegt weit unter dem Falz. | 1 Heimat-Feld + Link „+ weiteren Ort“ (bis 3). Die Steckbrief-Karte kann neben den Feldern stehen (≥ 1100 px) oder entfallen, weil sie in 5.1 kommt. |

## Nice-to-have
| # | Befund | Vorschlag |
|---|---|---|
| N1 | Der programmatische Fokus auf dem `h1` zeigt einen Rahmen (Startseite), das wirkt wie ein Fehler. | `h1[tabindex="-1"]:focus { outline: none; }` |
| N2 | Kap. 6: Das `h1` und das Feld-Label sind identisch („Was wünschst du dir für 2027?“). | Label „Deine Wünsche“ oder `.sr-only`. |
| N3 | Kap. 4 Ereigniszeile: Das Textfeld ist schmaler als die Bereichsauswahl, der Text wird abgeschnitten. | `grid-template-columns: 1fr 13rem auto`. |
| N4 | Mosaik: „… weil weil …“, wenn jemand selbst „weil“ tippt. | Führendes „weil “ beim Anzeigen entfernen. |
| N5 | 5.2: Die 4. Statusoption bricht in eine 2. Zeile um. „Wie es kam“ zeigt „→ –“ bei fehlendem Status. | Segmente kompakter (Padding 0.5rem). Fehlenden Status weglassen statt „–“. |
| N6 | „Abschließen“ (Kap. 6) gibt keine sichtbare Rückmeldung. | Danach ein Satz „Fertig – alles ist gespeichert.“ + Knopf „Backup speichern“. Das ist der beste Moment für die Backup-Empfehlung. |
| N7 | Ein übersprungenes Kapitel (ohne Eingaben) bekommt in der Leiste ✓ „fertig“. | Ohne Eingaben bleibt ○. |
| N8 | Lebenszeit dunkel: Der „gelebt“-Block (#a8a8a8) ist sehr hell und dominant. | Im Dark Mode für `.lived` z. B. `#6f6f6f`. |
| N9 | Bei einem Python-Ladefehler steht neben der Fehlermeldung weiter der Knopf „Die App wird vorbereitet …“. | Bei Fehler: Spinner aus, Knopf „Seite neu laden“. |

## Noch nicht geprüft (Runde 2)
Kap. 3 (Distanz jetzt als **Zahlenfeld 0–10 mit Tab-Navigation**, Runde 6), Netzwerkplot mit 100 Personen, Karte/Orte, Entsperren nach Reload (der Lauf brach ab, weil Coding parallel am Python-Paket baute, `ImportError geo`), Export/Import-Dialog im Detail, Firefox.

---

## Testplan für 2–3 Testpersonen (unverändert)
- **Wer:** 1 Person, die das Projekt nicht kennt, 1 wenig technikaffine Person, optional 1 Person mit großem Netzwerk (≥ 30 Menschen).
- **Wie:** eigener Laptop, Link **ohne Erklärung**, lautes Denken per Videocall. Eingreifen erst nach 60 s Stillstand. Erfundene Inhalte sind erlaubt. Notiert werden nur Zeiten und Stolpersteine, nie Inhalte.
- **Messen:** Start bis zur ersten Antwort (s), Zeit je Kapitel, Stolpersteine (1 = gezögert, 2 = Umweg, 3 = nicht weitergekommen), Enter in Listen intuitiv?, Kap. 3 Anzahl Menschen + Zeit für die Distanz-Tabelle, Kap. 4 Zeit pro Monat und Bereich am Ereignis genutzt?, Grafik-Verständnis („Was siehst du hier?“), Abschlussfrage „Was würdest du weglassen?“.
- **Auswertung:** Schwere ≥ 2 bei mindestens 2 Personen gilt als wichtig, Schwere 3 als Blocker.
