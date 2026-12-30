# Status Psychologie-Agent

_Stand: 2026-12-21 (7a) – **Freigabe Inhalte Release 1: JA (ohne Auflage).** K3-1 und K3-2 von Coding umgesetzt und im Code geprüft._

## Stand

| Lieferobjekt | Status |
|---|---|
| `content/questions.json` | **Entwurf v1 fertig**: gültiges JSON und geprüft (ids eindeutig, snake_case/ASCII, alle `life_area`-Referenzen existieren, jede Frage hat `help`) |
| `docs/methoden.md` | **noch nicht begonnen** (Inhalte sind konzipiert, siehe unten) |

Der Katalog wurde per Skript erzeugt (`/tmp/claude-1000/s/375067320671/scratchpad/gen.py`, nur temporär). Ab jetzt gilt die JSON-Datei selbst als Quelle.

### Katalog v1 im Überblick (50 Fragen, ca. 65 Min., alle optional)

| # | Modul (id) | Fragen | Min. | dashboard-Kennungen |
|---|---|---|---|---|
| 1 | Ankommen (`ankommen`) | 3 | 3 | `checkin_mood`, `year_tone` |
| 2 | Zurückblicken (`rueckblick`) | 15 | 12 | `highlights`, `peak_moment`, `mood_timeline` (mood_2026_01 … _12), `challenges` |
| 3 | Lebensrad (`lebensrad`) | 10 | 8 | `life_wheel` (9 Bereiche), `focus_areas_2027` |
| 4 | Würdigen & Danken (`dankbarkeit`) | 6 | 12 | `gratitude` (3 Listen), `gratitude_categories`, `gratitude_letter` |
| 5 | Lernen & Wachsen (`lernen`) | 4 | 8 | `proud`, `insight` |
| 6 | Loslassen (`loslassen`) | 2 | 5 | `let_go` |
| 7 | Ausrichten 2027 (`ausrichten`) | 6 | 12 | `values`, `best_possible_self`, `woop` (4 Fragen: wish/outcome/obstacle/plan) |
| 8 | Mein Jahr in einem Wort (`abschluss`) | 4 | 5 | `year_word`, `year_sentence`, `word_2027`, `closing_mood` |

Lebensbereiche (9): gesundheit, innere_balance, liebe_naehe, familie_freunde, arbeit, finanzen, wachstum, freizeit, zuhause.

## Fachliche Entscheidungen

- **Modulbogen:** ankommen → zurückblicken → würdigen/danken → lernen → loslassen → ausrichten 2027 → Abschluss. Das Lebensrad steht als Bestandsaufnahme zwischen Rückblick und Dankbarkeit.
- **Methoden:** Savoring (Bryant & Veroff 2007), Monatsstimmungskurve gegen Peak-End-Verzerrung (Kahneman et al. 1993), Wheel of Life (Coaching-Werkzeug, nicht validiert), Gratitude Journaling (Emmons & McCullough 2003), Dankbarkeitsbrief (Seligman et al. 2005; Toepfer et al. 2012), Mental Subtraction (Koo et al. 2008), Self-Compassion (Neff 2003), Werteklärung (ACT, Hayes et al.), Best Possible Self (King 2001), WOOP/MCII (Oettingen 2014; Gollwitzer 1999).
- **Bewusst gering gehalten:** nur 3 Dankbarkeitslisten mit je max. 5 Einträgen. Hintergrund: Dankbarkeitsübungen wirken besser, wenn sie seltener und konkret statt pflichtmäßig gemacht werden (Lyubomirsky et al. 2005).
- **Ehrliche Evidenz:** Effekte von Positive-Psychologie-Interventionen sind klein, nach Korrektur für kleine Stichproben noch kleiner (White et al. 2019; Davis et al. 2016). Das kommt so in methoden.md, ohne Heilsversprechen.
- **Psychologische Sicherheit:** alle Fragen optional; Frage „Was war schwer?“ ausdrücklich freiwillig und ohne Pflicht zur Länge; `year_tone` mit Option „möchte ich nicht einordnen“; Dankbarkeit ausdrücklich als „neben allem anderen“ formuliert; Lebensbereich „Liebe & Nähe“ mit Hinweis zum Überspringen.
- **Begleitende Befindlichkeitsmessung:** `checkin_mood` am Anfang und `closing_mood` am Ende, damit sich vergleichen lässt, was die Reflexion bewirkt hat.
- **Kein `life_wheel_2027` pro Bereich:** stattdessen eine Mehrfachauswahl `focus_areas_2027` (max. 3), damit der Katalog unter 50 Fragen bleibt.

## Hinweise an Coding/UX (vorläufig, verbindlich, sobald methoden.md steht)

- Das Feld `max_items` gilt auch für `multichoice` (`lebensrad_fokus_2027`, `werte_2027`: höchstens 3).
- Die Optionen von `focus_areas_2027` heißen genauso wie die `life_areas`-ids (für Overlay/Markierung im Radar).
- Bei `mood_timeline` ergibt sich der Monat aus dem id-Suffix `mood_2026_MM`. Fehlende Monate werden als Lücke gezeigt, **nicht interpoliert**.
- Wenn `ankommen_jahr_ton = eher_schwer` gewählt ist, sollte ein sanfter Hinweistext mit Hilfsangeboten erscheinen. Er sollte auch immer im Footer bzw. in der Hilfe stehen. Texte dafür: TelefonSeelsorge 0800 111 0 111 / 0800 111 0 222 / 116 123 (DE, kostenlos, rund um die Uhr), AT 142, CH 143, Notruf 112. Der genaue Wortlaut kommt in methoden.md.
- `challenges`, `gratitude_letter`, `best_possible_self` und `insight` nicht als Diagramm zeigen, sondern nur im Bericht als Text. Der Dankesbrief braucht eine eigene Option „Kopieren/Drucken“.
- Pro Modul einen Speicherpunkt mit der Möglichkeit „Später weitermachen“ vorsehen.

## Offene Fragen an die Auftraggeberin

1. **Zielgruppe:** Nur für dich selbst oder auch für andere (Freundinnen, Familie, öffentlich)? Davon hängen Tonalität, Beispiele und die Schärfe der Sicherheitshinweise ab.
2. **Dauer und Tiefe:** Passen ca. 65 Minuten in einem Durchgang? Oder lieber eine **Kurzversion** (ca. 20 Min.) plus Vertiefung?
3. **Schwierige Themen:** Gab es 2026 Trauer, Krankheit oder Verlust, die mitgedacht werden sollen? Wünschst du ein eigenes, optionales Modul „Schweres würdigen“ (z. B. angelehnt an expressives Schreiben nach Pennebaker) oder lieber bewusst wenig davon?
4. **Lebensbereiche:** Passen die 9 Bereiche? Fehlt etwas (z. B. Sinn/Spiritualität, Kinder, Kreativität, Ehrenamt)?
5. **2027-Teil:** Reicht ein WOOP-Vorsatz, oder sollen es mehrere sein? Soll es pro Lebensbereich einen Zielwert für 2027 geben (`life_wheel_2027`, dann +9 Fragen)?
6. **Wiederverwendung:** Soll das Tool auch 2027 und später funktionieren? Dann sollten Jahr und Monate generisch gehalten werden.
7. **Dankbarkeitsbrief:** Soll das Tool beim Versenden unterstützen (Druck/Kopie) oder bleibt er rein privat?

## Nächste Schritte (nach der Abstimmung)

1. Katalog an die abgestimmten Ziele anpassen (Umfang, Module, Lebensbereiche, ggf. Kurzversion).
2. `docs/methoden.md` schreiben: Methoden mit Wirkprinzip, Evidenz und Grenzen, Umsetzung und Dauer; Abschnitt „Psychologische Sicherheit“ inkl. Hinweistext für die App; Abschnitt „Empfehlungen an Coding & UX“.
3. Neu validieren (JSON gültig, ids eindeutig, `life_area`-Referenzen vorhanden) und diese Datei aktualisieren.

---

## Update 2026-12-19 (2): Sparring zur Vision v1

**Kontext:** Die Kapitelstruktur der Auftraggeberin (Kap. 1 Ich & Ort, Kap. 2 Lebensbereiche, Kap. 3 Menschen) hat Vorrang. Katalog v1 ist nur noch Entwurf bzw. Steinbruch für spätere Kapitel. Grundsatz: simpel, wenig Text.

### Recherche Lebenserwartung (verifiziert)
- Quelle: Allgemeine Sterbetafel Deutschland 2022/24 (Destatis). Gefunden in Tabelle 2.1 des Statistischen Berichts „Sterbetafeln 2022/24“ (Ausgabe Sachsen-Anhalt): https://www.statistischebibliothek.de/mir/servlets/MCRFileNodeServlet/STHeft_derivate_00005001/6A201_2022-24-A.pdf
- Fernere Lebenserwartung in Jahren:

  | Alter | Männer | Frauen |
  |---|---|---|
  | 0 | 78,47 | 83,19 |
  | 30 | 49,19 | 53,71 |
  | 45 | 34,83 | 39,10 |
  | 60 | 21,58 | 25,19 |
  | 65 | 17,71 | 20,91 |

- Neuer: Destatis-PM Nr. 236 vom 07.07.2026 (Sterbetafel 2023/2025; Einzeljahr 2025 bei Geburt: F 83,6, M 79,1). Für die Umsetzung die vollständige Tafel nach Einzelaltern nutzen (GENESIS 12621-0001 bzw. xlsx „Statistischer Bericht Sterbetafeln“). Der Gastzugang über die API hat bei mir nicht funktioniert, die Datei muss manuell geladen und mit Stand eingebunden werden.
- Hinweis: Periodensterbetafel = Momentaufnahme ohne künftige Verbesserungen, also eher vorsichtige Schätzung.

### Empfehlungen (zur Freigabe bei der Auftraggeberin)
- **Demografie minimal:** Rufname (optional), Geburtsmonat + -jahr, Geschlecht (weiblich/männlich/divers/keine Angabe; bei divers/k. A. Wahl der Tabelle, Standard = Mittelwert), Wohnort, Heimat (optional, mehrere möglich). Bewusst nicht erfragt: Einkommen, Religion, Gesundheit, Orientierung, Bildung, Staatsangehörigkeit.
- **Lebenszeit-Grafik:** Opt-in per Klick, mit vorsichtiger Rahmung, gerundeten Zahlen und der Option, nur die gelebte Zeit zu zeigen. Die Zeile 2026 hervorheben.
- **Karte:** Ortsbindung, Orte als Erinnerungsanker. Zusatzfrage „Lieblingsort 2026“. Reise-Statistik nicht wertend darstellen.
- **Lebensbereiche:** 12–14 Vorschläge, empfohlen 6–10 auswählen (max. 12). Lebensrad fragt Zufriedenheit 2026 von 1–10, Wunschwert 2027 kommt später als Overlay.
- **Menschen:** Schritte 2 und 3 zusammenlegen (erst Kreise anlegen, dann Menschen je Kreis). Ein Hauptkreis je Person, weitere Kreise als Tags. Status je Person: Kontakt 2026 / neu 2026 / kein Kontakt 2026 / verstorben – in Erinnerung. Im Plot standardmäßig Kürzel. Benannte Distanzskala. Nach dem Plot: „Was fällt dir auf?“, „Wem möchtest du näherkommen?“, „Wem möchtest du danken?“ (Brücke zur Dankbarkeit).
- **Eigene Ideen:** 2026-Zeile im Lebenszeit-Raster mit Monatsstimmung einfärben; Klick „danken“ im Netzwerk befüllt die Dankbarkeitsliste vor; Zeitkapsel/Jahresvergleich 2027.

### Offene Rückfragen (an die Auftraggeberin gestellt)
1. Nur Geburtsmonat und -jahr statt des genauen Datums?
2. Lebenszeit-Grafik als Opt-in, Tage (365 pro Zeile) oder Wochen?
3. Verstorbene Menschen im Netzwerk mit eigenem Status?
4. Wie viele Personen etwa? Das bestimmt Eingabe-UX und Zeitbudget von Kap. 3.
5. Sollen Rückblick, Dankbarkeit, Loslassen und 2027 aus Katalog v1 als Kapitel 4 ff. folgen?

### Nächste Schritte
Auf die Rückmeldung warten, dann den Katalog auf die Kapitelstruktur umbauen (Schema ggf. mit dem PMO und Coding erweitern: Personen, Kreise, Orte) und `docs/methoden.md` schreiben.

---

## Update 2026-12-19 (3): Kapitel 4 und 5 (Vorschlag an die Auftraggeberin)

Grundlage: „Entscheidungen Runde 2“ in docs/ZIELE.md (Geburtsdatum genau, Lebenszeit in Wochen auf Knopfdruck, Orte optional mit Datum, „verstorben“ nur auf Wunsch, Kap. 3 kein Herzstück).

### Kap. 4 Rückblick monatsweise
- **Ein Screen pro Monat, höchstens 3 Felder, alle optional:**
  1. Stimmung: 5 Stufen mit Gesichtern
  2. Motto: 1–3 Wörter
  3. Besondere Ereignisse: bis zu 3 Stichpunkte, optional mit Lebensbereich-Chip aus Kap. 2
- **Erinnerungsanker oben:** Orte mit Datum aus Kap. 1, die in den Monat fallen. Für den Dezember gilt „bis heute“.
- **Gesamtbild, Empfehlung „Jahresband“:** 12 Spalten; oben die Stimmungskurve (fehlende Monate als Lücke), darunter die Mottos, Ereignisse als Punkte in der Farbe ihres Lebensbereichs, Reise-Pins aus Kap. 1. Gut druckbar.
- **Alternative „Jahresuhr“** (radial, 12 Segmente): passt optisch zu Lebensrad und Netzwerk, ist aber schwerer lesbar. Eher für später.

### Kap. 5 Dankbarkeit (Dramaturgie)
1. **„Dein Jahr auf einen Blick“:** Steckbrief, Karte, Lebensrad, Netzwerk-Miniatur, Jahresband, jeweils als Kachel. Danach ein Übergangssatz.
2. **Erwartet vs. eingetreten:**
   - Bis zu 3 Erwartungen, je mit Status: eingetreten / teilweise / nicht eingetreten / ganz anders gekommen.
   - Zusätzlich: Ereignisse aus Kap. 4 per Klick als „ungeplant“ markieren.
   - Visualisierung: zwei bzw. drei Spalten (Erwartet → Eingetreten | Ungeplant).
   - Hinweis auf den Rückschaufehler (Fischhoff 1975) im Ton: „so gut du dich erinnerst“.
3. **Dankbarkeit:**
   - Auswahl per Klick aus dem Gesammelten (Ereignisse, Menschen, Orte, Bereiche), dazu freie Einträge.
   - Bis zu 5 Einträge, je optional „weil …“ (Konkretheit verstärkt die Wirkung).
   - Die Kategorie ergibt sich automatisch aus der Herkunft. Darstellung als Mosaik.
4. **Überraschung:** „Was überrascht dich, wenn du auf 2026 schaust?“ (Freitext). Am Ende eine Abschlusskarte mit Mosaik und Zitat (Peak-End).

### Offene Rückfragen (Runde 3)
1. Stimmung mit 5 Gesichtern statt Skala 1–10?
2. Ereignisse optional mit Lebensbereich-Chip versehen?
3. Dankbarkeit auch aus den Menschen in Kap. 3 auswählbar (Idee B light)?

---

## Update 2026-12-19 (4): Fachkonzept Kap. 1–5 fertig

- **Neu:** `docs/konzept_kapitel.md`. Enthält je Kapitel Bildschirme, Fragetexte und Hilfetexte, Antworttypen, Visualisierung und Leitplanken. Dazu Hilfsangebote-Text, Lebenszeit-Text, Lebensbereich-Liste (8 vorausgewählt, „Liebe & Partnerschaft“ bewusst nicht), Distanzskala, Zeitschätzung und Destatis-Auftrag.
- **Umgesetzte Abweichungen aus Runde 3:**
  - Stimmung: 5 Gesichter plus „eigene Stimmung“, mit Regler 1–10. Defaults 2/4/5/7/9, symmetrisch um 5,5.
  - Ereignisse: bis zu 5, empfohlen 2–3.
  - Erwartungen 2026 werden in Kap. 1 (Bildschirm 1.2) erfasst, mit Typ-Chip Hoffnung/Befürchtung/Vorhaben.
  - Menschen aus Kap. 3 sind in der Dankbarkeit auswählbar.
  - Lebensbereich-Zuordnung: Variante A (inline) und B (Sortier-Schritt) zum Testen, Tendenz B.
- **Destatis:** Sterbetafel 2023/2025 heruntergeladen und geprüft (Blätter 12613-b01/b02, ex 0–100). Kontrollwerte stehen im Konzept. Die Werte 2022/24 aus Update (2) sind damit überholt.
- **Zeitschätzung (nicht gemessen):**
  - Kap. 4: ca. 20 Min. bei 2–3 Ereignissen/Monat, ca. 35 Min. bei 5.
  - Summe Kap. 1–5 im Standardpfad: ca. 55–80 Min. Ausblick 2027 fehlt noch, Zeitbudget beim PMO beachten.
- **content/questions.json:** unverändert (Entwurf v1, überholt). Das Datenformat legen PMO und Coding fest.

### Nächste Schritte
- Ausblick 2027 / Loslassen mit der Auftraggeberin konzipieren (Bausteine liegen bereit: WOOP, Best Possible Self, Werte, Wunschwert im Lebensrad).
- `docs/methoden.md` auf die neue Struktur hin schreiben.
- Nach dem ersten Test Zeitschätzungen und Instruktionstexte anpassen.

---

## Update 2026-12-19 (5): Auftrag psychologie-1

| # | Text | Status |
|---|---|---|
| 1 | Starttext + Knopf | ✅ `start.title`, `start.text` (Knopf: `gate.create.button` von Coding) |
| 2 | Passphrase-Hinweis | ✅ `gate.create.hint`, `gate.create.title`, `gate.reset.confirm`, neu `gate.unlock.forgot`. Mindestlänge über `{min}` (Wert von SEC) |
| 3 | Kap.-4-Einstieg ohne „2–3“ | ✅ `kap4.einstieg.*`, Zähler `kap4.ereignisse.*` |
| 4 | Kap. 6 | ✅ `kap6.*`, bis zu 3 Wünsche bestätigt |
| 5 | Abschlusskarte | ✅ `karte.*`. Reihenfolge Mosaik → Überraschung → Wünsche; Karte jetzt am Ende von Kap. 6 |
| 6 | Export-Hinweis | ✅ Entwurf `export.hint`, `export.readable`, neu `export.reminder`. **SEC-Bestätigung ausstehend** |
| 7 | PDF-Kopf | ✅ `pdf.*` |
| 8 | Inhalts-Review aller sichtbaren Texte | ⏳ vor Go-live. Freigabe wird hier eingetragen |

- **Abstimmung mit Coding:** Format und Ort laut Coding (af07343cc2928141d) sind `app/content/texte.json`, flach, nur `**fett**`/`\n\n`. Ich habe nur Werte überschrieben und **27 neue Schlüssel ergänzt**; keine Schlüssel umbenannt. Coding ist informiert.
- **konzept_kapitel.md:** Abschnitt „Texte Release 1“ mit den fachlichen Entscheidungen ergänzt.
- **UX:** Die Wortlaute von Start, Passphrase und Export sind laut ux-1 #4 mit UX/SEC zu kürzen. Kürzungen bitte direkt in texte.json; ich prüfe sie im Inhalts-Review.

### Nachtrag (5a): Abgleich mit UX-Leitfaden §13 und Konzept-Fix
- **konzept_kapitel.md:** „2–3“-Empfehlung in 4.0, im Ereignis-Feld und in der Zeitschätzung entfernt bzw. als entfallen markiert. Zeitschätzung nur noch intern.
- **texte.json an UX angepasst (kürzer):** `start.title` (UX-Titel), `gate.create.hint` (gekürzt), `gate.unlock.forgot`, `export.readable` und `export.hint` (UX-Wortlaut, nur leicht angepasst).
- **Bewusste Abweichungen von UX §13:**
  1. Start: **nicht** „sechs kurze Kapitel“. Bei ca. 55–80 Min. wäre „kurz“ irreführend. Mein Text bleibt (drei Sätze, gleiche Inhalte).
  2. „Verstanden“-Checkbox, Pflicht-Tippen von „löschen“ und Menüpfad-Angaben sind UI-Elemente (UX/Coding). Fachlich einverstanden, Texte dafür liefert Coding bzw. UX.
  3. Export: Der UX-Text erwähnt die „Namen anderer Menschen“ nur bei „lesbar“. Das reicht fachlich, weil eine verschlüsselte Datei sie nicht preisgibt.

---

## Update 2026-12-19 (6): Inhalts-Review Runde 1 (Punkt 8, Teil 1)

**Geprüft:** alle Werte in `app/content/texte.json` und stichprobenartig die fest im Code stehenden Texte (`kapitel1.py`, `model.py`, `kapitel5.py`).

**Ergebnis:** Freigabe für die geprüften Texte, **unter Vorbehalt** (Kap. 3 und Orte/Karte stehen noch aus). Keine Blocker.

**Direkt in texte.json geändert (nur Werte):**
- `start.text`: das doppelte „in Ruhe“ (steht schon im Titel) gestrichen
- `gate.create.button`: typografischer Apostroph
- `kap1.lebenszeit.info`: Beispiel (30 J. → ca. 84, 60 J. → ca. 85), Mittelwert-Regel bei divers/k. A. und „eher vorsichtig“ ergänzt
- `kap2.auswahl.min`: freundlicher und mit Begründung formuliert
- `kap4.einstieg.help_text`: „anonym“ und Nummern fett ergänzt, passend zu `help.text`
- `kap4.stimmung.eigene`: „eigene Stimmung“
- `kap4.motto.frage`: „Welches Motto passt zum {monat}?“ (grammatisch glatter)
- `kap5.ueberblick.leer`: wärmer, ohne Leistungsdruck
- `kap5.ungeplant.hilfe`: Mehrdeutigkeit „Tipp“ beseitigt (Laptop: „Wähle … aus“)
- `kap5.dank.hilfe`: Beispiel „Mama“ ersetzt durch „Lena“. Familienbeispiele können nach Verlust oder Konflikt schmerzen.
- `pdf.fusszeile`: Zeitform korrigiert, jetzt „lokal auf deinem Gerät, ohne Server“

**Geprüft und ok (Leitplanken eingehalten):**
- Lebenszeit-Rahmung: Opt-in, gerundet, „kein Schicksal“, „nur gelebte Zeit“.
- Hilfsangebote: Footer, `help.text` und Kap.-4-Einstieg.
- Freiwilligkeit wird überall betont.
- Status-Begriffe in Kap. 5 neutral, Befürchtung „nicht eingetreten“ wird als Erleichterung hervorgehoben.
- Gesichter-Defaults 2/4/5/7/9.
- Lebensbereich-Presets („Liebe & Partnerschaft“ nicht vorausgewählt).

**Hinweise an Coding (nicht blockierend):**
- Einige sichtbare Texte stehen noch fest im Python-Code: Steckbrief-Felder (`kapitel1.py`), Erwartungs-Typen, Gesichter-Labels, Status-Labels (`kapitel5.py`), Kachel-Titel, „Hinzufügen“. Inhaltlich sind sie korrekt (entsprechen dem Konzept). Für eine einzige Textquelle sollten sie später nach texte.json, das ist ein Backlog-Kandidat.
- `kap1.lebenszeit.text`: `{rest_tage}` muss auf 100 gerundet sein (`remaining_days_rounded`). Laut Code ist das gegeben.

**Noch offen:** Review Kap. 3 (Menschen) und Kap. 1.4 Orte/Karte, sobald gebaut. Danach endgültige Freigabe hier eintragen.

---

## Update 2026-12-21 (7): Inhalts-Review Runde 2 (Kap. 3 Menschen, Orte/Karte) und Gesamtfreigabe

**Geprüft:**
- die Schlüssel `kap3.*`, `kap1.orte.*`, `kap1.lieblingsort.*`, `kap1.karte.*` und `pdf.*`
- im Code: `kapitel3.py`, `people.py`, Netzwerk in `charts.py`, `report.py`
- Die App habe ich nicht live im Browser geöffnet, die Prüfung lief über Code und Texte.

**Leitplanken geprüft:**
- **Distanz-Bänder:** Die Bänder bis 2 / 2–4 / 4–6 / 6–8 / 8–10 mit den Namen Herzmenschen / nah / verbunden / lose / fern entsprechen dem Konzept. Laut Runde 6 gibt es Zahlenfelder statt Knöpfen, der Bandname wird live angezeigt: fachlich ok.
- **Status:** „in Erinnerung“ erscheint nur hinter „weitere Optionen“ per Checkbox, also nur auf Wunsch. Im Plot wird es sanft gestrichelt dargestellt, ohne Kreuz-Symbol: ok.
- **Anonym-Schalter:** Er zeigt im Plot und im PDF-Netzwerk Nummern statt Kürzeln: ok. Namen in den Dankbarkeits-Einträgen bleiben stehen; `pdf.hinweis_anonym` sagt das jetzt ehrlich.
- **Reflexionsfragen:** Reihenfolge „Was fällt dir auf?“ → näherkommen → Abstand, wie im Konzept: ok.
- **Statistik:** rein beschreibend, ohne Normwerte. Der Hinweis für Netzwerke unter 10 Personen passt: ok.

**texte.json geändert:**
- `kap3.distanz.hilfe` gekürzt
- `kap3.distanz.baender` mit Ankern ergänzt (nachts um 3, situativ, kaum Kontakt)
- `kap3.status.verstorben_anbieten` erklärt jetzt behutsam, wofür die Option ist
- `kap3.reflexion.abstand_hilfe` wärmer formuliert
- `kap1.orte.hilfe` gekürzt
- `pdf.hinweis_anonym` präzisiert

**Logik-Befunde an Coding** (gesendet an af07343cc2928141d):
- **K3-1 (Mittel, Auflage vor Go-live):** Personen mit dem Status „in Erinnerung“ dürfen bei „Wem möchtest du 2027 näherkommen?“ und „mehr Abstand“ nicht angeboten werden, außer sie sind dort schon ausgewählt.
- **K3-2 (Niedrig):** Rollentext „auch hier“ in „weiterer Kreis“ ändern.
- **K3-3 (Niedrig, Backlog):** Restliche fest verdrahtete Labels nach texte.json verschieben.

**Gesamtfreigabe Inhalte Release 1:** **JA, mit Auflage K3-1.** Sobald Coding K3-1 umgesetzt hat, gilt die Freigabe ohne Einschränkung; eine erneute Prüfung durch Psychologie ist nicht nötig.

### Nachtrag (7a): Auflage erfüllt
- **K3-1:** `kapitel3.py` filtert verstorbene Personen in „näherkommen“ und „mehr Abstand“ heraus. Bereits gewählte bleiben stehen. Dafür gibt es einen Unit-Test in `tests/test_kapitel3.py`. Im Code geprüft.
- **K3-2:** Der Rollentext lautet jetzt „weiterer Kreis“. Geprüft.
- **K3-3** (feste Texte im Code) und die Anonymisierung der Namen in den Dankbarkeits-Einträgen sind bei Coding als Backlog für Release 2 vermerkt.
- **Freigabe Inhalte Release 1: JA, ohne Auflage.**
