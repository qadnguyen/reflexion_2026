# UX-Leitfaden Release 1 (für Coding, sofort anwendbar)

_UX-Agent · Stand 2026-12-19 · Grundlage: ZIELE.md, release-1.md, konzept_kapitel.md · Leitlinie: **erstmal simpel**_

Bei Widerspruch gilt release-1.md. Alles hier ist bewusst minimal. Wenn etwas aufwendig wird: weglassen und melden.

## 1. Layout (Laptop zuerst, ab 1024 px)
- **Eine Spalte**, Inhalt `max-width: 42rem` (Lesebreite), zentriert. Grafiken dürfen breiter sein: `max-width: 60rem`.
- Von oben nach unten: **Kopf** (Titel klein links, rechts „Sichern“ und „⋯ Menü“), **Kapitel-Leiste**, **Bildschirm**, **Weiter/Zurück**, **Footer** (Hilfsangebote, Datenschutz-Satz).
- **Ein Schritt pro Bildschirm**, genau **eine Kernfrage als `<h1>`**. Hilfetext steht darunter in `<details><summary>ⓘ Hilfe</summary>…</details>` und ist eingeklappt.
- Ohne Scrollen bei 1366×768 sichtbar: Frage und erstes Eingabefeld. Weiter/Zurück dürfen bei langen Schritten darunter liegen. Sie stehen dann **immer am Ende des Inhalts**, nicht fixiert (sticky erst, wenn der Test es verlangt).
- Abstände über eine Skala: `--s1: .25rem … --s6: 3rem`. Keine Einzelwerte.

## 2. Kapitel-Leiste
- `<nav aria-label="Kapitel">` mit `<ol>` und 6 Einträgen: **Nummer + Kurztitel** („1 Ich & Ort“, „2 Lebensbereiche“, „3 Menschen“, „4 Monate“, „5 Dankbarkeit“, „6 Wünsche 2027“). Alle sind klickbar.
- Status als **Symbol + Text** (nie nur Farbe): offen `○`, begonnen `◐`, fertig `✓`. Den Status gibt es zusätzlich als Text für Screenreader (`<span class="sr-only">begonnen</span>`).
- Das aktuelle Kapitel bekommt `aria-current="step"`, ist fett und hat eine Unterstreichung von 3 px in der Akzentfarbe.
- Darunter eine kleine Zeile mit dem Fortschritt **im Kapitel**: „Schritt 2 von 4 · Erwartungen an 2026“. Kap. 4 zeigt stattdessen eine Monatsleiste J F M A M J J A S O N D (klickbar, ausgefüllte Monate mit Punkt).
- „Fertig“ heißt: Der letzte Schritt des Kapitels wurde mit „Weiter“ verlassen. Es gibt keine Pflichtfelder.

## 3. Weiter/Zurück
- Unten: links `← Zurück` (sekundär), rechts `Weiter →` (primär). Beim letzten Schritt eines Kapitels heißt der Knopf **„Weiter zu Kapitel 3: Menschen →“**.
- „Weiter“ ist **nie deaktiviert** (alles ist optional). Kein „Überspringen“-Knopf nötig: Weiter ist zugleich Überspringen.
- Tastatur: `Enter` in einem einzeiligen Feld löst **nicht** Weiter aus (Enter ist für Chips reserviert, siehe 5). `Alt+→`/`Alt+←` als optionale Abkürzung.
- Beim Wechsel des Bildschirms: nach oben scrollen und Fokus auf `<h1>` setzen (`tabindex="-1"`). Den `document.title` aktualisieren („Erwartungen – Reflexion 2026“).
- Autosave leise: Neben „Sichern“ steht kurz „Gespeichert ✓“ (`aria-live="polite"`), sonst nichts. **Keine Toasts.**

## 4. Formulare
- Label **über** dem Feld, immer sichtbar (kein Placeholder als Label). Placeholder nur für Beispiele („z. B. Aufbruch“).
- Optional ist die Regel, deshalb gibt es **keine** „(optional)“-Markierung. Einmal im Starttext genügt: „Alles ist freiwillig.“
- Auswahl mit ≤ 6 Optionen: **Segment-Knöpfe** (Radio-Gruppe, `role="radiogroup"`), keine Dropdowns. Dropdown erst ab 7 Optionen (z. B. Lebensbereich am Ereignis).
- Skala 1–10: `<input type="range">` mit sichtbarem Wert daneben („7 von 10“) und Endbeschriftungen. Ohne Wert gilt: Der Regler zeigt „—“ und ist grau, bis man ihn berührt. So wird Leer nicht zu 5.
- Gesichter (Kap. 4): 5 Knöpfe plus „eigene“ als Radio-Gruppe; jeder Knopf mit **Emoji + Wort darunter** („gut“). Erneutes Klicken hebt die Auswahl auf.
- Datum: natives `<input type="date">`. Für Orte gibt es zusätzlich `<input type="month">` („nur Monat“).
- Lange Freitexte: `<textarea rows="3">`, wächst mit. Bei Längenlimits den Zähler erst ab 80 % zeigen.
- Kleine Touch-/Klickziele: mindestens **32 px** hoch (Laptop), Knöpfe 40 px.

## 5. Einheitliche Listen-/Chip-Eingabe (Orte, Menschen, Ereignisse, Erwartungen, Wünsche)
**Ein Baustein für alle Listen**, damit man es nur einmal lernt:
- Eingabefeld + Knopf „Hinzufügen“. **Enter fügt hinzu**, das Feld leert sich, der Fokus bleibt im Feld. Leere Eingabe wird ignoriert. Komma trennt **nicht** (Namen wie „Müller, Anna“).
- Einträge erscheinen **sofort darunter** als Chip `[Anna ✕]` in Eingabereihenfolge. Das `✕` ist ein echter `<button aria-label="Anna entfernen">`.
- `Backspace` im leeren Feld markiert zuerst den letzten Chip, ein zweites `Backspace` entfernt ihn. Rückgängig: kurze Zeile „Anna entfernt · Rückgängig“ (5 s). Das ist der einzige erlaubte Hinweis dieser Art.
- Klick auf den Chip-Text = umbenennen (inline). Doppelte Namen sind erlaubt, bekommen aber einen dezenten Hinweis („gibt es schon – trotzdem hinzufügen?“) nur bei Menschen.
- Limit (z. B. bis 5 Ereignisse, 3 Erwartungen): Zähler „2 von 5“. Beim Erreichen wird das Feld deaktiviert mit dem Text „Maximal 5 – entferne einen, um zu tauschen.“
- **Einträge mit Zusatzfeldern** (Erwartung + Typ, Ereignis + Bereich, Ort + Datum, Dankbarkeit + „weil …“): statt Chip eine **Zeile** `Text · [Zusatz] · ✕`. Der Zusatz ist eine kompakte Auswahl und standardmäßig leer („+ Typ“, „+ Bereich“, „+ Datum“).
- Vorschläge (Lebensbereiche, innerer Kreis als Schnellauswahl, Ortsliste): als Chips **über** dem Feld mit `+`. Klick übernimmt den Eintrag. Für Autovervollständigung: ARIA-Combobox-Muster, Pfeiltasten + Enter, maximal 8 Treffer. Freitext ist immer erlaubt (Zeile „„Xyz“ ohne Kartenpunkt übernehmen“).
- Auswahl-Chips (an/aus, z. B. Lebensbereiche): `<button aria-pressed>` mit `✓` im aktiven Zustand, nicht nur farbig.

## 6. Typografie
- `font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;` keine Webfonts.
- Grundgröße **17 px** (`1.0625rem`), Zeilenhöhe 1.55. `h1` 1.6rem, 600. Hilfetext 0.95rem in Sekundärfarbe. Nicht kleiner als 0.85rem (auch nicht in Grafiken: Achsen ≥ 12 px).
- Zahlen in Tabellen/Statistiken: `font-variant-numeric: tabular-nums`.
- Deutsche Anführungszeichen „…“ und Gedankenstrich – verwenden, `hyphens: auto` mit `lang="de"`.

## 7. Farben, Kontrast, Dark Mode
CSS-Variablen in `:root`, Dark Mode über `@media (prefers-color-scheme: dark)` plus `:root[data-theme=dark|light]` für einen Umschalter im Menü (optional). **Keine Inline-Styles** (CSP `style-src 'self'`): Farben in SVG über CSS-Klassen (`.s1 … .s5`, `.lived`, `.y2026`).

| Rolle | Hell | Dunkel | Kontrast |
|---|---|---|---|
| Seite `--bg` | `#fbfaf7` | `#161616` | – |
| Fläche (Karten, Grafik) `--surface` | `#ffffff` | `#242424` | – |
| Text `--text` | `#1f1f1f` | `#e8e8e8` | 15.8 / 14.8 |
| Sekundärtext `--muted` | `#5c5c5c` | `#a8a8a8` | 6.4 / 7.6 |
| Akzent (Primärknopf, Links, Fokus) `--accent` | `#1b64be` (Text weiß) | `#84b9f3` (Text `#0b0b0b`) | 5.6 / 8.8 |
| Linie/Rahmen `--line` | `#d9d6cf` | `#3a3a3a` | dekorativ |
| Fehler `--error` | `#b3261e` | `#ff8a80` | 6.3 / 7.9 |

Fehler und Status immer **mit Symbol + Text**, nie nur rot.

### Grafik-Palette (farbenblind-sicher, mit dataviz-Validator geprüft)
Kategorien in **fester Reihenfolge**, nie zyklisch neu vergeben; die Farbe gehört zur Entität, nicht zum Rang.

| Slot | Hell | Dunkel |
|---|---|---|
| 1 blau | `#257de0` | `#338ced` |
| 2 orange | `#f47230` | `#e76624` |
| 3 aqua | `#00b894` | `#00a888` |
| 4 gelb | `#f2a600` | `#d28e05` |
| 5 magenta | `#ee7fac` | `#e24d8b` |
| 6 grün | `#008a17` | `#0aac23` |
| 7 violett | `#6a4ce2` | `#9887ef` |
| 8 rot | `#ec4647` | `#eb6263` |

Slots 1–5 bestehen alle Prüfungen (CVD ΔE ≥ 11, hell und dunkel). Hell liegen Slots 2–5 unter 3:1 zur Fläche: Deshalb **immer Beschriftung oder Legende** zusätzlich. Neutral/„ohne Zuordnung“: `#8a8a8a` / `#6b6b6b`.

**Je Grafik (so einfach wie möglich):**
- **Lebenszeit:** gelebt = gefüllt `--muted`; **2026 = Slot 2 (orange)**; verbleibend = nur Rahmen `--line`. Kästchen ≥ 6 px bei 1366 px Breite, 1 px Abstand. Legende mit 3 Mustern darüber. Beschriftung links alle 5 Jahre.
- **Lebensrad:** **eine Farbe** (Slot 1) für alle Segmente, der Wert steckt im Radius. Bereichsname außen am Rand + Wert („Arbeit 6“). Nicht bewertete Bereiche: gestrichelter Umriss, Name grau, kein Segment. Bis 12 Segmente; Schrift ≥ 12 px, Grafik ≥ 480 px.
- **Jahresband:** Ereignisse nicht in 12 Farben. Stattdessen **eine Zeile pro Lebensbereich** (nur Bereiche mit Ereignissen, plus Zeile „ohne Bereich“). Die Position zeigt den Bereich, die Farbe ist nur Zusatz (Slots in Bereichsreihenfolge, ab 9 neutral). Stimmungskurve 2 px Slot 1, Punkte 8 px, Lücke bei fehlendem Wert (keine Linie durch). Mottos als Text unter der Spalte, auf 14 Zeichen gekürzt + Tooltip.
- **Netzwerk:** Ringe = 5 Bänder (dünne graue Kreise, beschriftet „bis 2 … 8–10“); Sektoren = Kreise mit Name am Rand und dünner Trennlinie. Punkte **einfarbig `--text`**, Kürzel daneben. Status über **Form**: neu = Stern, kein Kontakt = hohler Kreis, in Erinnerung = gestrichelt. Ab 40 Personen Kürzel nur beim Hover/Fokus. Unter dem Plot eine **Tabelle** mit den Zahlen je Band und Kreis (dient auch als Textalternative).
- **Mosaik:** 5 Herkünfte = Slots 1–5 (Menschen, Erlebnisse, Orte, Lebensbereiche, Eigenes). Jede Kachel trägt **die Herkunft als kleines Wort** und den Text in `--text` auf heller Tönung (nicht Text auf Vollfarbe).
- **Karte:** Land `--surface`, Grenzen `--line`, Wohnort = Haus-Symbol, Heimat = Raute, Reise = Kreis (Slot 1), Lieblingsort = Herz (Slot 8). Legende unter der Karte, Ortsnamen im Tooltip und in der Liste darunter.
- Alle SVGs: `role="img"`, `<title>` + kurze `<desc>` („Lebensrad mit 8 Bereichen, höchster Wert Familie 9“). Druck: schwarz-weiß lesbar dank Form/Position; in `print.css` Hintergrund weiß, keine Schatten.

## 8. Fokus und Tastatur
- Sichtbarer Fokus überall: `:focus-visible { outline: 3px solid var(--accent); outline-offset: 2px; }`. `outline: none` ist verboten.
- Alles ist per Tab erreichbar, in Lesereihenfolge. Es gibt keine `div`-Knöpfe, nur `<button>`.
- Ganz oben ein Skip-Link „Zur Frage springen“.
- Dialoge mit `<dialog>` und `showModal()` (Fokusfalle und Esc gibt es dann gratis). Der Fokus kehrt danach zum Auslöser zurück.
- Interaktive Grafikpunkte (Netzwerk, Jahresband) sind fokussierbar **oder** stehen in der Tabelle/Liste darunter. Für den MVP reicht die Liste.

## 9. Ladeanzeige (Pyodide, Schlüsselableitung)
- Der Startbildschirm ist **reines HTML/JS** und sofort sichtbar. Pyodide lädt im Hintergrund, während man den Starttext liest bzw. die Passphrase eingibt.
- Wenn Python noch nicht bereit ist: im Knopf ein Spinner + „Wird vorbereitet …“, darunter nach 3 s „Beim ersten Mal dauert es etwas länger (ca. 10 MB).“ Echter Fortschritt, wenn verfügbar (`<progress>`).
- PBKDF2 (600k) dauert spürbar: Der Knopf „Entsperren“ zeigt „Entsperre …“ und ist währenddessen gesperrt.
- Grafiken: Platz vorab reservieren (feste Höhe), damit nichts springt.

## 10. Leerzustände
- Grafik ohne Daten: keine leere Achse. Stattdessen ein Kasten in `--muted`: „Hier erscheint dein Lebensrad, sobald du Bereiche bewertet hast.“ + Link „Zu Lebensbereiche →“.
- Kap. 5 funktioniert ohne Daten: Leere Kacheln entfallen. Ist **alles** leer, steht dort ein Satz: „Du hast noch nichts gesammelt – du kannst trotzdem hier weitermachen.“
- Kap. 4: Ein Monat ohne Eingaben ist kein Fehler; in der Monatsleiste bleibt er einfach ohne Punkt.

## 11. Fehlermeldungen
- Direkt **am Feld**, mit `aria-describedby`, Symbol ⚠ + kurzer Satz, was zu tun ist. Beispiel: „⚠ Die beiden Passphrasen sind nicht gleich.“
- Falsche Passphrase: „⚠ Das hat nicht gepasst. Versuch es noch einmal.“ (Kein Hinweis, ob Daten existieren, über das hinaus, was der Bildschirm ohnehin zeigt.)
- Technische Fehler (Python lädt nicht, Speicher voll): ein Kasten oben mit Klartext + einer Handlung („Seite neu laden“ / „Backup exportieren“). Keine Stacktraces im UI (nur Konsole).
- Validierung erst **beim Verlassen des Feldes** oder beim Absenden, nicht während des Tippens.

## 12. Mikrotexte (knapp, Du-Form)
- Knöpfe = Verb: „Loslegen“, „Hinzufügen“, „Lebenszeit anzeigen“, „Exportieren“. Kein „OK“/„Absenden“.
- Maximal **1 Satz** Einleitung pro Bildschirm (Übergangssätze aus dem Konzept zählen dazu). Alles andere in die ⓘ-Hilfe.
- Keine Ausrufezeichen, keine Superlative, kein „Super!“ nach Eingaben.

## 13. Dialog-Vorschläge (kurz; Wortlaut final mit PSY/SEC)
**Start** (≤ 3 Sätze, 1 Knopf):
> **Dein Jahr 2026 – in Ruhe zurückschauen.**
> In sechs kurzen Kapiteln schaust du auf dein Jahr, die Menschen darin und das, wofür du dankbar bist. Alles ist freiwillig, du kannst jederzeit pausieren. Deine Antworten bleiben verschlüsselt auf diesem Gerät.
> [ Loslegen ]

**Passphrase festlegen** (Dialog, ein Bildschirm):
> **Lege eine Passphrase fest**
> Damit werden deine Antworten auf diesem Gerät verschlüsselt.
> Feld „Passphrase“ (mit 👁 Anzeigen) · Feld „Noch einmal“ · Hinweis zur Mindestlänge laut SEC als Text unter dem Feld (z. B. „mindestens 10 Zeichen – ein kurzer Satz ist ideal“)
> ⚠ **Ohne Passphrase kommst du nicht mehr an deine Daten – niemand kann sie zurückholen.** Schreib sie dir auf und mach ab und zu ein Backup (Menü → Exportieren).
> [ ] Verstanden (Checkbox, Pflicht) · [ Weiter ]

**Entsperren**: „Willkommen zurück. Gib deine Passphrase ein.“ [Entsperren] · klein darunter: „Passphrase vergessen? → Neu anfangen (löscht alle Daten auf diesem Gerät)“ mit Bestätigungsdialog, in dem man „löschen“ eintippen muss.

**Export** (Dialog mit 2 Radio-Karten, Standard = verschlüsselt):
> **Backup speichern**
> ( ) **Verschlüsselt** – nur mit deiner Passphrase lesbar. Empfohlen.
> ( ) **Lesbar (JSON)** – jeder, der die Datei hat, kann sie lesen, auch die Namen anderer Menschen.
> Die Datei landet in deinem Download-Ordner und verlässt damit diese geschützte Seite (z. B. durch Cloud-Sync).
> [ Abbrechen ] [ Backup speichern ]

Menü „⋯“ (im Kopf): Backup speichern · Backup laden · Mein Jahr drucken (PDF) · Hell/Dunkel · Alle Daten löschen. „Alle Daten löschen“ steht zuletzt, rot, mit Bestätigungsdialog.

## 14. Druckansicht
`print.css`: Kopf, Leiste, Knöpfe, Footer-Links ausblenden; schwarz auf weiß; jede Grafik `break-inside: avoid`; Kapitelüberschriften `break-before: page` (außer dem ersten); Grafiken max. 100 % Breite; Lebenszeit-Grafik auf eine Seite skalieren. Seite A4 hoch, Ränder 15 mm.

## 15. Nachtrag Runde 6 / Review R1 (2026-12-21)
- **Kap. 3 Distanz (ersetzt die Knopfreihe aus A1):** eine Tabelle, eine Zeile pro Person: Name · Kreis · **Distanz** · Status. Distanzfeld `<input type="text" inputmode="decimal">` (nicht `type=number`, damit „2,5“ mit Komma geht), Breite ca. 5rem.
  - Neben dem Feld **live der Bandname** („Nah“). Über der Tabelle eine Zeile als Legende: „0–2 Herzmenschen · 2–4 Nah · 4–6 Verbunden · 6–8 Lose · 8–10 Fern“.
  - Tab und Enter springen zum nächsten Distanzfeld. Leer bedeutet keine Angabe, also kein Punkt im Plot. Ungültige Werte: ⚠ am Feld („Bitte eine Zahl von 0 bis 10“), nichts wird überschrieben. Der innere Kreis ist mit 1 vorbelegt.
- **Gesichter und Symbole** als Inline-SVG, nicht als Emoji (Review W8).
- **Kopfzeile:** ein Menü statt 5 Knöpfe; „Alle Daten löschen“ zuletzt im Menü (Review W5).
- **Drucken** auch per Strg+P: Bericht bei `beforeprint` befüllen (Review B1).
- **Ab 1100 px zweispaltig** für Eingabe + Grafik (Lebensrad, Lebenszeit): Grafik rechts sticky (Review W1/W2).
