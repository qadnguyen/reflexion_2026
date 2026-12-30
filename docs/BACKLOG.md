# Product Backlog – Reflexion 2026

_Stand: 2026-12-19 (v2, nach Runde 4) · Pflege: PMO-Agent · Grundlage: docs/ZIELE.md (Vorrang), Status-Dateien der Agenten. docs/konzept_kapitel.md (Psychologie, Kap. 1–5, eingearbeitet in v1.1)._

**Leitlinie der Auftraggeberin:** „Bitte halte die Web-App erstmal simpel.“ Einfacher Start, wenig Text, sofort loslegen, Kapitel-Leiste oben.


> **Update Runde 4 (2026-12-19, verbindlich):** Die Auftraggeberin will **alle Kapitel 1–6 in Release 1 (MVP)**, jeweils in der einfachsten tragfähigen Form; Laptop zuerst. Welche Story-Teile im MVP stecken, legt **`docs/releases/release-1.md` (Tabelle „MVP-Minimalform“)** fest. Die P-Stufen unten sind dadurch überholt: **P1 = alles, was in der MVP-Tabelle steht; alles andere = Ausbau (Release 2+).** Weitere Änderungen: Kap. 4 ohne „2–3 empfohlen“ (bis 5, Zeit egal); Backup mit Wahl lesbar/verschlüsselt + Hinweis; Kapitel-Leiste mit allen Kapiteln aktiv; Mobil → Release 2+. Aufträge: `docs/auftraege/*-1.md`.

## Legende

- **Prio (ab Runde 4):** MVP = Release 1 (Minimalform laut release-1.md) · Ausbau = Release 2+ · Idee = noch nicht entschieden
- **Abh.:** `SEC` = Security & IT · `PSY` = Psychologie · `UX` = UX · `AG` = Entscheidung der Auftraggeberin · `DATA` = externe Datenquelle
- Status: offen, solange nicht anders vermerkt. Coding-Aufträge vergibt nur der PMO, und erst nach Freigabe durch die Auftraggeberin.
- Format der Stories: „Als Nutzende möchte ich …, damit …“, dazu knappe Akzeptanzkriterien (AK).

## Übersicht

| Epic | Inhalt | Prio |
|---|---|---|
| Q1 | App-Gerüst und Kapitel-Leiste | P1 |
| Q2 | Pflicht-Verschlüsselung | P1 |
| Q3 | Lokale Speicherung und „Alle Daten löschen“ | P1 |
| Q4 | Export/Import (JSON, PDF) | MVP (Wahl lesbar/verschlüsselt, eine Druckansicht), Ausbau (Markdown) |
| Q5 | Hinweis auf Hilfsangebote | P1 |
| Q6 | Deployment GitHub Pages, CSP, Pyodide selbst gehostet | P1 |
| K1 | Kapitel 1: Ich & Ort (inkl. Erwartungen 2026) | MVP inkl. Orte-Liste und Europa-Karte; Ausbau: Weltkarte/Zoom |
| K2 | Kapitel 2: Lebensbereiche und Lebensrad | P1 |
| K4 | Kapitel 4: Monatsrückblick und Jahresband | P2 |
| K5 | Kapitel 5: Dankbarkeit | P2 |
| K6 | Kapitel 6: Wünsche für 2027 (Schlusspunkt) | MVP (Grundform), Ausbau (Verknüpfungen) |
| K3 | Kapitel 3: Menschen und Netzwerk | MVP (ohne Zoom/Feinregler), Ausbau |
| M | Mobil-Unterstützung (inkl. mobile Distanz-Eingabe Kap. 3) | Ausbau |
| X | Varianten, Fotos, Ideen A/B/C, Ausblick 2027 | Ausbau / Idee |

~~Begründung der Reihenfolge (v1, überholt durch Runde 4):~~ Kap. 6 (Wünsche 2027, Wunsch der Auftraggeberin vom 2026-12-19) gehört inhaltlich vor den Jahreswechsel und kommt deshalb mit Kap. 4/5 in Release 2. Kap. 3 ist laut Auftraggeberin „nicht das Herzstück“ und technisch am aufwendigsten (Netzwerkplot). Kap. 4 und 5 sind der Kern einer Jahresabschluss- und Dankbarkeitsreflexion und sollen deshalb **vor Jahresende** nutzbar sein. Kap. 5 funktioniert auch ohne Kap. 3; Menschen werden dort nachträglich auswählbar.

---

## Querschnitt

### Q1 – App-Gerüst und Kapitel-Leiste (P1)

**Q1.1** Als Nutzende möchte ich ohne lange Erklärung sofort loslegen, damit die Reflexion leicht beginnt.
- AK: Der Startbildschirm hat höchstens ca. 3 kurze Sätze und einen Hauptknopf. Nach Passphrase-Eingabe landet man direkt in Kapitel 1.
- AK: Die Start-Interaktion ist möglich, bevor Pyodide fertig geladen ist (Laden im Hintergrund mit dezentem Fortschritt).
- Abh.: UX (Textmenge), PSY (Begrüßungstext)

**Q1.2** Als Nutzende möchte ich oben eine Kapitel-Leiste sehen, damit ich weiß, wo ich stehe, und in andere Kapitel springen kann.
- AK: Alle 6 Kapitel (inkl. Schlusspunkt „2027“) sind sichtbar, das aktuelle ist hervorgehoben, Status je Kapitel ist erkennbar (offen/begonnen/fertig).
- AK: Springen ist jederzeit möglich, ohne dass Eingaben verloren gehen.
- AK: Alle Kapitel aktiv (Runde 4).
- AK: Mit Tastatur bedienbar; Laptop zuerst, Handy in Release 2+.
- Abh.: UX, AG

**Q1.3** Als Nutzende möchte ich jederzeit aufhören und später weitermachen, damit ich die 45–75 Min nicht am Stück brauche.
- AK: Automatisches Speichern nach jeder Änderung (verschlüsselt). Beim nächsten Öffnen und nach Passphrase-Eingabe geht es an der letzten Stelle weiter.

### Q2 – Pflicht-Verschlüsselung (P1)

**Q2.1** Als Nutzende möchte ich vor dem Start eine Passphrase festlegen, damit meine Antworten auf dem Gerät geschützt sind.
- AK: Ohne Passphrase geht es nicht weiter. Die Passphrase wird zweimal eingegeben und hat eine Mindestlänge (Wert `SEC`).
- AK: Deutlicher, kurzer Hinweis: „Passphrase vergessen = Daten weg.“ Dazu die Empfehlung, Backups zu exportieren.
- AK: AES-GCM-256, PBKDF2-SHA256 mit ≥ 600.000 Iterationen, zufälliges Salt (16 B), neuer IV (12 B) je Speichervorgang. Der Schlüssel ist ein nicht extrahierbarer CryptoKey und liegt nur im Speicher. Die Passphrase wird nie gespeichert.
- AK: Der Speicher-Umschlag ist versioniert (`format, v, kdf, iter, salt, iv, ct`).
- Abh.: SEC (Parameter, Review), UX (Wortlaut, Ablauf)

**Q2.2** Als Nutzende möchte ich beim Wiederkommen nur meine Passphrase eingeben, damit ich schnell weitermache.
- AK: Bei falscher Passphrase erscheint eine klare Meldung ohne Datenverlust. Unbegrenzte Versuche sind erlaubt (lokal, kein Server).
- AK: Es gibt den Weg „Neu anfangen (alte Daten löschen)“ mit Bestätigung.

**Q2.3** (P3) Als Nutzende möchte ich meine Passphrase ändern können. AK: Neu verschlüsseln mit neuem Salt. Abh.: SEC

### Q3 – Lokale Speicherung (P1)

**Q3.1** Als Nutzende möchte ich, dass meine Daten nur auf meinem Gerät bleiben, damit niemand sonst sie sieht.
- AK: Keine Netzwerkanfragen außer zu eigenen statischen Dateien (geprüft per Browser-Test mit Netzwerk-Log). Kein Tracking, keine Cookies, keine Analytics.
- AK: Gespeichert wird in localStorage oder IndexedDB (Wahl: Coding, Review: SEC), nur verschlüsselt.
- Abh.: SEC

**Q3.2** Als Nutzende möchte ich alle Daten mit einem Knopf löschen, damit ich die Kontrolle behalte.
- AK: Zweistufige Bestätigung. Danach ist kein Rest der Daten mehr im Browser-Speicher.

**Q3.3** Als Nutzende möchte ich meine Lebensbereichs-Auswahl später ändern, ohne dass Infos verloren gehen (ZIELE Kap. 2).
- AK: Datenmodell mit stabilen IDs; Abwählen = deaktivieren, nicht löschen (siehe Datenmodell in releases/release-1.md).

### Q4 – Export / Import (P1 Grundumfang)

**Q4.1** Als Nutzende möchte ich ein Backup exportieren und wieder importieren, damit ich bei Gerätewechsel oder Browser-Bereinigung nichts verliere.
- AK: Export als Datei, Import stellt den vollständigen Stand wieder her, und das Schema wird beim Import geprüft (Version, Pflichtfelder).
- AK (Runde 4): Export-Dialog mit Wahl „lesbar (JSON)“ / „verschlüsselt“ und kurzem Hinweis, dass die Datei die geschützte App verlässt (Downloads, Cloud-Sync).
- Abh.: AG, SEC

**Q4.2** Als Nutzende möchte ich meine Ergebnisse als PDF speichern, damit ich sie aufheben oder ausdrucken kann.
- AK: Eine druckoptimierte Übersichtsseite (Steckbrief, Erwartungen, Lebenszeit-Grafik falls aktiviert, Lebensrad) wird über „Drucken → Als PDF speichern“ erzeugt, ohne PDF-Bibliothek.
- AK: Freitexte sind escaped, die Grafiken sind SVG.
- Abh.: UX (Layout)

**Q4.3** (P3) Markdown-Export. **Q4.4** (P2) Die PDF-Übersicht wächst je Kapitel mit (Jahresband, Dankbarkeits-Mosaik).

### Q5 – Hinweis auf Hilfsangebote (P1)

**Q5.1** Als Nutzende möchte ich jederzeit einen Hinweis auf Hilfsangebote finden, damit ich weiß, wohin ich mich wenden kann, wenn Schweres hochkommt.
- AK: Dauerhaft im Footer bzw. in der Hilfe: TelefonSeelsorge 0800 111 0 111 / 0800 111 0 222 / 116 123 (DE), AT 142, CH 143, Notruf 112. Wortlaut von `PSY`.
- AK: Der Hinweis ist unaufdringlich und hat keine externen Links, die Daten übertragen (reine Telefonnummern, `tel:`-Links ok).
- (P2) Kontextueller Hinweis, z. B. bei sehr niedriger Monatsstimmung in Kap. 4. Abh.: PSY

### Q6 – Deployment, Runtime, CSP (P1)

**Q6.1** Als Auftraggeberin möchte ich die App über einen Link teilen, damit andere sie nutzen können.
- AK: GitHub Pages via GitHub Actions (öffentliches Repo, keine Nutzerdaten im Repo, `.gitignore`), HTTPS erzwungen.
- AK: Schritt-für-Schritt-Anleitung in `docs/deployment.md` (Account-Absicherung, Repo, Pages). Hinweis: `gh` ist in der WSL noch nicht installiert.
- Abh.: SEC (federführend), AG (GitHub-Account, ggf. Domain)

**Q6.2** Als Nutzende möchte ich, dass keine fremden Server Code nachladen, damit meine Daten sicher sind.
- AK: Pyodide ist selbst gehostet unter `app/vendor/`, die Version ist gepinnt (Kandidat 314.0.8, Freigabe `SEC`), die sha256-Prüfsummen sind dokumentiert und werden im Build geprüft.
- AK: Nur Pyodide plus eine kleine JS-Brücke, kein PyScript.
- AK: Strenge CSP per `<meta>` ohne `'unsafe-eval'` (Ziel: `script-src 'self' 'wasm-unsafe-eval'`, `connect-src 'self'`, `default-src 'none'` …), im Browser verifiziert. Nutzertexte nur per `textContent` bzw. escaped.
- AK: Das Clickjacking-Restrisiko (kein `frame-ancestors` per Meta) ist dokumentiert oder per Frame-Buster gemildert.
- Abh.: SEC (CSP-Test, Review), Coding

**Q6.3** Als Nutzende am Handy möchte ich, dass die App trotz Pyodide (~14 MB) brauchbar startet.
- AK: Der erste Bildschirm erscheint sofort. Pyodide lädt im Hintergrund und wird danach vom Browser gecacht. Die Ladezeit wird im Release-Test gemessen.
- Abh.: UX, SEC (Caching ohne Service-Worker-Risiken)

---

## K1 – Kapitel 1: Ich & Ort

**K1.1 Demografie (P1)** – Als Nutzende möchte ich ein paar Eckdaten zu mir eingeben, damit die Auswertungen auf mich passen.
- AK: Felder laut konzept_kapitel.md 1.1: Rufname (optional), **genaues Geburtsdatum**, Geschlecht (weiblich/männlich/divers/keine Angabe), bei divers/k. A. Tafelwahl (Standard: Mittelwert), Wohnort (Freitext), Heimat (optional, mehrere möglich, Freitext). Alles außer Geburtsdatum ist optional, und das Geburtsdatum ist nur für die Lebenszeit-Grafik nötig.
- AK: Bewusst nicht erfragt werden Einkommen, Religion, Gesundheit, Orientierung, Bildung und Staatsangehörigkeit.
- AK: Kleine Visualisierung als „Steckbrief“-Karte (Vorschlag PSY/UX).
- Abh.: PSY (Feldliste final), UX

**K1.2 Erwartungen 2026 (P1)** – Als Nutzende möchte ich festhalten, was ich mir von 2026 erwartet habe, damit ich es in Kapitel 5 mit dem Eingetretenen vergleichen kann.
- AK: Kommt direkt nach der Demografie. Bis zu 3 Erwartungen als kurzer Freitext, je optional mit Chip *Hoffnung / Befürchtung / Vorhaben*. Rahmung „so gut du dich erinnerst“ (Rückschaufehler). Wortlaut: konzept_kapitel.md 1.2.
- AK: Die Erwartungen werden mit stabiler ID gespeichert. Das Feld für den späteren Status (Kap. 5) ist im Datenmodell vorgesehen.
- Abh.: PSY (Wortlaut)

**K1.3 Lebenszeit-Grafik (P1)** – Als Nutzende möchte ich auf Knopfdruck meine Lebenszeit in Wochen sehen, damit mir bewusst wird, wie wertvoll die Zeit ist.
- AK: Nur auf Knopfdruck (Opt-in). Das Raster hat 52 Wochen pro Zeile und ein Jahr pro Zeile, mit Randbeschriftung (z. B. alle 5/10 Jahre). Gelebte und voraussichtlich verbleibende Wochen sind unterschiedlich eingefärbt, und die Zeile 2026 ist hervorgehoben.
- AK: Darunter der Text: „Das ist deine Lebenszeit. Du hast schon x Wochen (≈ y Tage) gelebt, noch etwa z liegen voraussichtlich vor dir.“ Zahlen gerundet, vorsichtige Rahmung (PSY).
- AK: Option „nur gelebte Zeit zeigen“. Bei divers/keine Angabe: Wahl der Tafel, Standard ist der Mittelwert.
- AK: Die Lebenserwartung kommt aus der **Destatis-Sterbetafel 2023/2025 nach Altersjahren** (Blätter 12613-b01/b02, fernere Lebenserwartung, lineare Interpolation; Berechnung und Kontrollwerte in konzept_kapitel.md), als statische Datei mit Quelle und Stand eingebunden, kein Laufzeit-Abruf. Quellenangabe in der App. Info-Text (ⓘ): Periodensterbetafel, Durchschnittswert für Deutschland. Verbleibende Tage auf 100 gerundet.
- AK: Die Grafik wird in Python als SVG erzeugt, ist barrierearm (Textalternative mit den Zahlen) und druckbar.
- Abh.: **DATA** (xlsx liegt vor, von Psychologie geprüft), **SEC: Lizenz prüfen** (vermutlich Datenlizenz Deutschland – Namensnennung 2.0), PSY (Rahmung), UX (Lesbarkeit am Handy bei ca. 80 × 52 Kästchen)

**K1.4 Orte-Liste mit Datum (MVP)** – Als Nutzende möchte ich meine Reisen und Orte 2026 auflisten (optional mit Datum), damit sie mir im Monatsrückblick als Erinnerungsanker dienen.
- AK: Freitext-Ort, optional Datum (Monat, Tag oder Zeitraum). Dazu „Lieblingsort 2026 – und warum?“ (Auswahl aus den Orten plus eine Zeile). Bewertungsfrei, ohne Vergleichsdruck.
- Abh.: PSY

**K1.5 Karte (MVP: statische Europa-SVG + Ortsliste; Ausbau: Weltkarte, Zoom)** – Als Nutzende möchte ich Wohnort, Heimat und Reiseziele auf einer Karte sehen, damit ich mein Jahr räumlich erlebe.
- AK: **Keine fremden Kachel-Server.** Die Karte ist eine selbst gehostete, vereinfachte Welt- bzw. Europakarte als SVG (z. B. Natural Earth, Public Domain), gerendert in Python.
- AK: Die Geokodierung läuft offline: mitgelieferte Ortsliste (z. B. GeoNames „cities15000“, CC BY 4.0, Quellenangabe nötig; ggf. auf DE/EU/Hauptstädte reduziert), mit Autovervollständigung. Rückfall: Land wählen oder auf die Karte klicken.
- AK: Die Dateigröße der Geodaten wird budgetiert (Ziel < 2–3 MB, gzip).
- Abh.: **SEC** (Datenquelle, Lizenzen, kein Nachladen von Drittservern, Größe), **DATA**, UX (Ortssuche simpel), PSY (Statistik nicht wertend)

---

## K2 – Kapitel 2: Lebensbereiche (MVP)

**K2.1** Als Nutzende möchte ich meine aktuellen Lebensbereiche aus Vorschlägen anklicken und eigene ergänzen, damit das Lebensrad zu meinem Leben passt.
- AK: 14 Vorschläge als Chips (Liste in konzept_kapitel.md 2.1), davon 8 vorausgewählt (bewusst **nicht** „Liebe & Partnerschaft“), eigene Bereiche ergänzbar. Empfehlung 6–10, Minimum 3, Maximum 12.
- AK: Hinweis: „Du kannst die Auswahl später ändern, ohne dass etwas verloren geht.“ Abwählen deaktiviert den Bereich nur, und vorhandene Werte bleiben erhalten.
- Abh.: PSY (Vorschlagsliste, Zahl), UX

**K2.2** Als Nutzende möchte ich jeden Bereich für 2026 von 1–10 einschätzen, damit ich im Lebensrad sehe, wo ich stehe.
- AK: Ein Regler oder eine Auswahl je Bereich (1 = „gar nicht zufrieden“, 10 = „rundum zufrieden“), optional. Je Bereich optional einklappbar „Was hat diesen Wert geprägt?“ (eine Zeile). Nicht bewertete Bereiche bleiben im Rad leer und werden nicht als 0 gezeichnet.
- AK: Das Lebensrad ist ein SVG aus Python mit einem Segment je aktivem Bereich, einer farbenblind-tauglichen Palette (Okabe-Ito, geprüft) und einer Textalternative.
- Abh.: PSY (Skala, Beschriftung, Hinweis „Coaching-Werkzeug, nicht validiert“ ggf. in der Hilfe)

**K2.3 (P3)** Wunschwert 2027 je Bereich als Overlay im Rad. Abh.: AG (Ausblick 2027 noch offen), PSY

---

## K4 – Kapitel 4: Monatsrückblick (MVP)

**K4.1** Als Nutzende möchte ich Monat für Monat auf einem eigenen Bildschirm durchgehen, damit ich mein Jahr vollständig statt nur vom Ende her erinnere.
- AK: Einstiegsbildschirm ohne „2–3 empfohlen“ (Runde 4: Zeit egal) und einmal sanft eingeklappt der Hilfsangebote-Hinweis. Danach 12 Bildschirme, alle Felder optional, Monat überspringbar, „Dezember (bis heute)“. Oben stehen als Erinnerungsanker die Orte mit Datum aus K1.4.

**K4.2 Stimmung** – AK: 5 Gesichter (Vorbelegung 2/4/5/7/9) plus Option 6 „eigene Stimmung“ (Freitext, ohne Vorbelegung). Der Zahlenwert 1–10 ist darunter einstellbar. Fehlende Monate werden als Lücke gezeigt und nicht interpoliert.

**K4.3 Motto** – AK: 1–3 Wörter.

**K4.4 Besondere Ereignisse** – AK: bis zu 5 (keine Standardempfehlung, Runde 4). Lebensbereich-Zuordnung im MVP: Variante A (direkt am Ereignis); Variante B (Sortier-Schritt) als Ausbau testen.

**K4.5 Jahresband** – Als Nutzende möchte ich am Ende mein Jahr auf einen Blick sehen. AK: 12 Spalten mit Stimmungskurve, Mottos, Ereignis-Punkten in der Farbe ihres Lebensbereichs und Reise-Pins. Druckbar.

Abh.: PSY (Gesichter/Werte, Zeitschätzung, Texte), UX (12 Bildschirme schnell durchklickbar), Q5 (kontextueller Hilfehinweis)

---

## K5 – Kapitel 5: Dankbarkeit (MVP)

**K5.1 „Dein Jahr auf einen Blick“** – AK: Kacheln aus den vorhandenen Kapiteln (Steckbrief, Lebensrad, Jahresband; Karte und Netzwerk, sobald vorhanden). Danach ein Übergangssatz.

**K5.2 Erwartet → Eingetreten | Ungeplant** – Als Nutzende möchte ich meine Erwartungen aus Kapitel 1 mit dem Eingetretenen vergleichen. AK: Status je Erwartung (eingetreten / teilweise / nicht eingetreten / ganz anders gekommen). Ereignisse aus dem Jahresband lassen sich per Klick als „ungeplant“ markieren. Darstellung in 2–3 Spalten.

**K5.3 Dankbarkeit** – Als Nutzende möchte ich aus dem Gesammelten auswählen, wofür ich dankbar bin, damit es konkret wird. AK: Auswahl aus Ereignissen, Orten und Lebensbereichen (Menschen aus Kap. 3, sobald vorhanden) plus eigene Einträge, bis zu 5, je optional „Ich bin dankbar, weil …“. Daraus entsteht ein Dankbarkeits-Mosaik.

**K5.4 Überraschung und Abschlusskarte** – AK: Freitext „Was überrascht dich, wenn du auf 2026 schaust?“, danach eine Abschlusskarte (Mosaik und Zitat), druckbar.

Abh.: PSY (Übergänge, Wortlaut), UX (Visualisierung statt Fragenkette), K1.2, K4

---

## K6 – Kapitel 6: Wünsche für 2027 (Schlusspunkt nach Kap. 5)

_Neu auf Wunsch der Auftraggeberin (2026-12-19): „Ich hätte am Ende gerne ein: Was wünsche ich mir für 2027?“_

**Entschieden (Auftraggeberin, 2026-12-19): eigenes Kapitel 6** (deckt sich mit dem PMO-Vorschlag). Gründe: (1) Es ist ein klarer Blickwechsel (zurück → nach vorn) und verdient einen eigenen Moment. Kap. 5 endet mit der Abschlusskarte, das ist ein runder Schluss für den Rückblick. (2) In der Kapitel-Leiste ist es direkt anspringbar, auch für Leute, die nur kurz etwas für 2027 notieren wollen. (3) Es ist technisch getrennt erweiterbar (Wunschwerte im Lebensrad, Vorbelegung der Erwartungen im nächsten Jahr). Damit es simpel bleibt, besteht es aus einem Bildschirm.

**K6.1 (MVP)** Als Nutzende möchte ich am Ende festhalten, was ich mir für 2027 wünsche, damit ich mit einer Ausrichtung ins neue Jahr gehe.
- AK: Ein Bildschirm, Frage „Was wünschst du dir für 2027?“, bis zu 3 Wünsche als kurzer Freitext, optional (Zahl und Wortlaut: PSY).
- AK: Die Wünsche erscheinen auf der Abschlusskarte bzw. in der PDF als eigener Block „Meine Wünsche für 2027“.
- AK: Gespeichert mit stabiler ID, sodass sie 2027 als „Erwartungen“ in Kap. 1 vorbelegt werden können (siehe Datenmodell).
- Abh.: **PSY** (fachliche Ausgestaltung kommt später: z. B. Verknüpfung mit Lebensrad-Wunschwert 2027, Erwartungen-Logik für nächstes Jahr, ggf. WOOP), UX

**K6.2 (P3)** Als Nutzende möchte ich einen Wunsch optional einem Lebensbereich zuordnen bzw. je Bereich einen Wunschwert 2027 im Lebensrad setzen (verbindet mit K2.3). Abh.: PSY, AG

**K6.3 (P4)** Als Nutzende möchte ich 2027 beim erneuten Durchlauf meine Wünsche von 2026 als Erwartungen wiederfinden (verbindet mit Idee C Zeitkapsel). Abh.: PSY, AG

---

## K3 – Kapitel 3: Menschen (MVP in Minimalform, siehe release-1.md)

Arbeitsstand laut ZIELE Runde 2: innerer Kreis → Kreise → Menschen je Kreis → Distanz → Plot.

**K3.1** Als Nutzende möchte ich die Menschen nennen, mit denen ich gern Zeit verbringe bzw. die ich als Erstes anrufen würde. AK: schnelle Listeneingabe.

**K3.2** Als Nutzende möchte ich eigene Kreise anlegen (Lebensbereiche als Vorschlag) und Menschen zuordnen. AK: ein Hauptkreis je Person, weitere Kreise als Tags. Status je Person: Kontakt 2026 / neu 2026 / kein Kontakt 2026; „verstorben – in Erinnerung“ **nur auf Wunsch**.

**K3.3 (MVP, Runde 6)** Als Nutzende möchte ich je Person schnell eine Distanz festlegen, damit ich auch viele Menschen zügig einordne.
- AK: Tabelle mit einem Zahlenfeld 0–10 pro Person; **Tab springt nur zum Distanzfeld der nächsten Person**; Bänder (bis 2, 2–4, 4–6, 6–8, 8–10) als Legende; ungültige Eingaben werden abgefangen. Desktop zuerst.

**K3.3m (Ausbau, Epic M)** Mobile Distanz-Eingabe Kap. 3 (Knöpfe/Scrollen) – siehe M2.

**K3.4** Als Nutzende möchte ich einen radialen Netzwerkplot sehen (Ich in der Mitte, Sektoren = Kreise, Abstand = Distanz), mit Distanzfilter, Zoom und beschreibender Statistik ohne Normwerte. AK: Standardmäßig werden Kürzel gezeigt, mit einem Schalter „Anonym anzeigen“. Danach folgen die Fragen „Was fällt dir auf? / Wem möchtest du 2027 näherkommen? / Wo wünschst du dir mehr Abstand?“ (Danken kommt in Kap. 5).

Abh.: PSY, UX (Eingabe vieler Personen, Größe variiert), SEC (Namen Dritter = besonders schützenswert; Anonym-Schalter, Export-Hinweis), offene Frage: Überlappung von Kreisen

---

## M – Mobil-Unterstützung (Ausbau, Release 2+)

Release 1 ist für den Laptop gebaut (Runde 4). Mobil kommt als eigenes Epic.

**M1** Als Nutzende möchte ich die App am Handy bedienen können, damit ich auch unterwegs reflektieren kann.
- AK: Layout ab 360 px, Kapitel-Leiste kompakt/scrollbar, Grafiken lesbar (Lebenszeit, Netzwerk, Jahresband, Karte), Pyodide-Ladezeit am Handy gemessen und akzeptabel.
- Abh.: UX, SEC (Caching), Coding

**M2** Mobile Distanz-Eingabe Kap. 3 (Knöpfe/Scrollen): Als Nutzende am Handy möchte ich die Distanz je Person per Knöpfen (Bänder) oder Scroll-/Wisch-Auswahl setzen, damit ich ohne Tastatur und Tab schnell vorankomme (Runde 6).
- AK: Pro Person 5 Band-Knöpfe oder Scroll-Auswahl, große Touch-Ziele, nächste Person rückt automatisch nach; speichert denselben Zahlenwert wie die Desktop-Eingabe.
- Abh.: UX, PSY (Band-Namen)

---

## X – Weitere Punkte (aus ZIELE „Backlog für PMO“ und offenen Themen)

| ID | Story / Idee | Prio | Abh. |
|---|---|---|---|
| X1 | **Kurz- und Langvariante** (~15 Min Kurzpfad, erweiterbar): Als Nutzende möchte ich mit einer kurzen Variante starten und später vertiefen, damit ich auch mit wenig Zeit etwas mitnehme. AK: Pro Kapitel sind Pflichtkern und Vertiefung markiert, und am Start wird eine Variante gewählt. **Vorrang: Kurzvariante Kap. 3** (nur innerer Kreis und Hauptkreise), weil die geschätzte Gesamtdauer (55–80 Min ohne Kap. 6) am oberen Rand des Ziels von 45–75 Min liegt. | P3 (Kap. 3 kurz: mit K3) | PSY, UX, AG |
| X2 | **Fotos** zu Monaten/Ereignissen (ganz hinten). Fotos lokal verschlüsselt, Größenlimit, keine EXIF-Daten im Export. | P4 | SEC (Speicherplatz, EXIF/GPS), UX |
| X3 | **Idee A:** 2026-Zeile im Lebenszeit-Raster nach Monatsstimmung einfärben. Klein, sobald K1.3 und K4 vorhanden sind. | P3 (nicht entschieden) | AG, PSY |
| X4 | **Idee B:** Netzwerk → Dankbarkeit / Dankesbrief (Klick „danken“ befüllt K5.3 vor). Light-Variante ist mit K5.3 bereits vorgesehen. | P3 (nicht entschieden) | AG, PSY |
| X5 | **Idee C:** Zeitkapsel / Jahresvergleich 2027 (Daten generisch nach Jahr halten → bereits im Datenmodell berücksichtigt). | P4 (nicht entschieden) | AG, PSY |
| X6 | **Loslassen** und Vertiefung Ausblick 2027 (über K6 hinaus, z. B. WOOP), Steinbruch: content/questions.json v1. | P3 (noch zu diskutieren) | AG, PSY |
| X7 | Modul „Schweres würdigen“ (optional). | offen | AG, PSY |
| X8 | Passphrase ändern (Q2.3), Markdown-Export (Q4.3). | P3 | SEC |
| X9 | Eigene Domain. | P4 | AG, SEC |

## Offene Abhängigkeiten (Sammelliste)

| Thema | Wer | Blockiert |
|---|---|---|
| Pyodide-Version und Hashes, CSP ohne `'unsafe-eval'` im Browser verifiziert | SEC + Coding | Release 1 |
| `docs/security.md`, `docs/deployment.md`, Workflow, `.gitignore`, `SECURITY.md` | SEC | Release 1 (Go-live) |
| Destatis-Sterbetafel 2023/2025: xlsx liegt vor (PSY). Offen: Extraktion als kleine statische Datei (Coding) und **Lizenzprüfung** dl-de/by-2-0 (SEC) | Coding, SEC | K1.3 |
| Zeitbudget: Schätzung PSY ≈ 55–80 Min für Kap. 1–5 (ohne Kap. 6) → echte Zeiten im ersten Test mit 2–3 Personen messen | UX, PSY | Instruktionstexte, X1 |
| Texte für Kap. 1–5 liegen in konzept_kapitel.md vor. Offen: Starttext, Passphrase-Hinweis (mit UX/SEC), Kap. 6 | PSY | Release 1 (Starttext), R2 (Kap. 6) |
| Kartengrundlage (Natural Earth, Europa) und Ortsliste (GeoNames-Auszug): Lizenz, Größe | SEC + Coding | K1.5 (jetzt MVP, security-1 #5) |
| ~~Backup-Export verschlüsselt oder lesbar~~ → entschieden: Wahl im Dialog (Runde 4) | – | – |
| ~~Mindestbrowser / Handy~~ → entschieden: Laptop zuerst (Runde 4) | – | – |
| Fachliche Ausgestaltung „Wünsche 2027“ (Verknüpfung Lebensrad-Wunschwert, Erwartungen-Logik nächstes Jahr) | PSY | K6.1-Wortlaut (R2), K6.2/K6.3 |
| GitHub-Account bzw. Repo der Auftraggeberin | AG + SEC | Go-live |
