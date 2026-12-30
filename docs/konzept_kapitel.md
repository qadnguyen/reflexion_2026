# Fachkonzept Kapitel 1–5 (Reflexion 2026)

_Autor: Psychologie-Agent · Stand: 2026-12-19 · Grundlage: docs/ZIELE.md inkl. „Entscheidungen Runde 2 und 3“_

Vorlage für PMO, Coding und UX. Hier steht, **was** gefragt und gezeigt wird und **warum**. Das Datenformat legen PMO und Coding fest. Fragetexte sind Vorschläge zum direkten Übernehmen. Ausblick 2027 und Loslassen sind noch nicht enthalten, sie werden noch mit der Auftraggeberin diskutiert.

---

## 0. Globale Leitplanken (gelten für alle Kapitel)

- **Alles ist optional.** Jede Frage lässt sich überspringen. Fehlende Werte werden in Grafiken als Lücke gezeigt, nie als 0 und nie interpoliert.
- **Wenig Text:** pro Bildschirm eine Kernfrage, Hilfetext nur einklappbar (ⓘ).
- **Speicherpunkte:** Jeder Bildschirm speichert sofort. Über die Kapitel-Leiste kann man jederzeit springen und später weitermachen.
- **Ton:** Du-Form, warm, sachlich. Keine Superlative, keine Pflicht zur Positivität. Schweres darf stehen bleiben.
- **Keine Bewertung durch die App:** Statistiken bleiben beschreibend, ohne Normwerte oder Vergleiche mit anderen.
- **Hilfsangebote-Hinweis:** dauerhaft im Footer bzw. Hilfe-Menü. Zusätzlich einmal sanft am Anfang von Kapitel 4 (Rückblick), weil dort Schweres hochkommen kann.

  > **Wenn es dir gerade nicht gut geht:** Du musst hier nichts durcharbeiten – Pausen sind jederzeit okay. Wenn dich etwas stark belastet, sprich mit jemandem. Die **TelefonSeelsorge** ist rund um die Uhr kostenlos und anonym erreichbar: **0800 111 0 111**, **0800 111 0 222** oder **116 123**, auch per Chat auf telefonseelsorge.de. Österreich: **142**, Schweiz: **143**. Im Notfall: **112**.

---

## Kapitel 1 – Ich & Ort

**Ziel:** In 1–2 Minuten loslegen, Anker setzen (Zeit, Orte), Erwartungen festhalten, bevor der Rückblick sie überschreibt.

### Bildschirm 1.1 – Über dich

| Feld | Typ | Fragetext | Hilfetext |
|---|---|---|---|
| Rufname | Text, optional | Wie sollen wir dich nennen? | Wird nur für Überschriften genutzt, z. B. „Lenas Jahr 2026“. |
| Geburtsdatum | Datum | Wann bist du geboren? | Brauchen wir für deine Lebenszeit-Grafik. Bleibt wie alles nur auf deinem Gerät. |
| Geschlecht | Auswahl: weiblich / männlich / divers / keine Angabe | Welches Geschlecht hast du? | Wird nur für die statistische Lebenserwartung verwendet. |
| Tabelle (nur bei divers / keine Angabe) | Auswahl: Frauen / Männer / Mittelwert (**Default Mittelwert**) | Welche Statistik sollen wir für deine Lebenszeit verwenden? | Die amtliche Sterbetafel gibt es nur für Frauen und Männer. Der Mittelwert liegt dazwischen. |
| Wohnort | Ort | Wo wohnst du? | Stadt oder Ort reicht. |
| Heimat | Orte (mehrere), optional | Wo ist deine Heimat? | Wo du herkommst oder wo du dich verwurzelt fühlst – gern auch mehrere Orte. |

**Bewusst nicht erfragt:** Einkommen, Religion, Gesundheit, sexuelle Orientierung, Bildung und Staatsangehörigkeit. Das ist für keine Grafik nötig und senkt die Schwelle für Menschen, denen der Link weitergegeben wird.

### Bildschirm 1.2 – Erwartungen an 2026 (früh, bevor der Rückblick sie überschreibt)

- **Frage:** „Was hattest du dir Anfang 2026 von diesem Jahr erwartet?“
- **Typ:** Liste, bis zu 3 Einträge, je optional mit einem Chip: *Hoffnung / Befürchtung / Vorhaben*.
- **Hilfetext:** „So gut du dich erinnerst – ein paar Stichworte reichen. Auch Befürchtungen zählen. In Kapitel 5 schauen wir, was daraus geworden ist.“
- **Leitplanke:** Erwartungen im Nachhinein zu erinnern, unterliegt dem Rückschaufehler (Fischhoff, 1975). Deshalb fragen wir sie **vor** dem Rückblick und ausdrücklich mit „so gut du dich erinnerst“. Befürchtungen, die nicht eingetreten sind, werden in Kapitel 5 oft zu einer Quelle von Erleichterung und Dankbarkeit.

### Bildschirm 1.3 – Lebenszeit (auf Knopfdruck, in Wochen)

- **Vor dem Knopf:** „Möchtest du sehen, wie deine Lebenszeit in Wochen aussieht? Die Grafik zeigt gelebte und statistisch verbleibende Zeit – das kann berühren.“
- **Knopf:** „Lebenszeit anzeigen“. Daneben ein Schalter „Nur gelebte Zeit zeigen“.
- **Grafik:** 52 Kästchen pro Zeile = 1 Lebensjahr, Zeilen untereinander. Randbeschriftung alle 5 Jahre (5, 10, 15 …), dazu die erste Zeile.
  - **Gelebte Wochen:** gefüllt.
  - **Wochen des Kalenderjahres 2026:** in Akzentfarbe hervorgehoben. Sie liegen meist über zwei Zeilen verteilt.
  - **Statistisch verbleibende Wochen:** hell bzw. nur umrandet.
  - Die letzte Zeile darf angebrochen sein.
- **Text darunter** (Werte eingesetzt; gelebte Tage exakt, verbleibende auf 100 gerundet, damit es nicht wie eine Prognose wirkt):

  > Das ist deine Lebenszeit – jedes Kästchen eine Woche. **{gelebte_tage} Tage** hast du schon gelebt, jeder davon ein Teil deiner Geschichte. Statistisch liegen noch **rund {rest_tage} Tage** vor dir. Das ist ein Durchschnittswert aus der amtlichen Sterbetafel, kein Schicksal – er sagt nichts über dich persönlich. Hervorgehoben ist 2026: das Jahr, auf das du gerade schaust.
  >
  > <small>Quelle: Statistisches Bundesamt (Destatis), Sterbetafel 2023/2025.</small>

- **Leitplanken:**
  - Ein Gedanke an die Endlichkeit kann Dankbarkeit und Klarheit stärken (Frias et al., 2011). Wer Zeit als begrenzt erlebt, wendet sich eher bedeutsamen Beziehungen zu (Carstensen et al., 1999).
  - Die Grafik kann aber auch belasten, z. B. bei Trauer oder Krankheit. Deshalb ist sie Opt-in, die Restzeit lässt sich ausblenden, und die Zahlen sind gerundet.
- **Berechnung:** siehe Abschnitt „Destatis-Daten“ unten.

### Bildschirm 1.4 – Orte & Karte

| Feld | Typ | Fragetext | Hilfetext |
|---|---|---|---|
| Reisen/Orte 2026 | Liste von Orten (Stadt oder Land), je **optional Datum** (Monat, Tag oder Zeitraum) | Wo warst du 2026 überall? | Reisen, Ausflüge, Besuche – jeder Ort zählt. Mit Datum erscheint der Ort später im Monatsrückblick als Erinnerungshilfe. |
| Lieblingsort 2026 | Auswahl aus den Orten oder neu, plus eine Zeile Text | Was war dein Lieblingsort 2026 – und warum? | Ein Ort, an dem du dich besonders wohl, lebendig oder zu Hause gefühlt hast. |

- **Karte:** Wohnort, Heimat (eigenes Symbol), Reiseorte (Pins) und Lieblingsort (Herz).
  - Keine Kacheln von fremden Servern; die technische Lösung kommt vom Security-Agenten.
  - Laut Auftraggeberin kein Vergleichsdruck-Hinweis nötig.
- **Psychologischer Nutzen:** Ortsbindung ist ein eigener Baustein von Identität und Wohlbefinden (Scannell & Gifford, 2010). Orte sind starke Erinnerungsanker für Kapitel 4.

### Visualisierung Kapitel 1

**Steckbrief-Karte** „Ich 2026“ (Name, Alter, Wohnort), dazu die Lebenszeit-Grafik (wenn aktiviert) und die Karte.

---

## Kapitel 2 – Lebensbereiche

### Bildschirm 2.1 – Auswahl

- **Frage:** „Welche Lebensbereiche gibt es bei dir gerade?“
- **Typ:** Chips zum An- und Abwählen, eigene Bereiche ergänzbar. **Empfohlen 6–10 Bereiche, mindestens 3, höchstens 12.** Ab etwa 12 Segmenten wird das Rad unlesbar und die einzelnen Bereiche verlieren an Gewicht.
- **Hinweis unter der Auswahl:** „Du kannst die Auswahl jederzeit ändern – deine Antworten bleiben erhalten.“ Für die Technik heißt das: Abwählen blendet nur aus, nichts wird gelöscht.

**Vorschlagsliste** (★ = vorausgewählt, damit man sofort loslegen kann):

| id (Vorschlag) | Label | Begründung |
|---|---|---|
| gesundheit ★ | Gesundheit & Körper | Klassischer Lebensrad-Bereich |
| innere_balance ★ | Innere Balance | Psyche und Gefühle getrennt vom Körper |
| familie ★ | Familie | Wird in Kapitel 3 zu einem Kreis |
| freundschaften ★ | Freundschaften | Getrennt von der Familie, wird in Kapitel 3 zu einem Kreis |
| arbeit ★ | Arbeit, Ausbildung & Studium | Auch Care-Arbeit und Ehrenamt können hier rein |
| finanzen ★ | Finanzen | Gefühlte Sicherheit, nicht der Kontostand |
| freizeit ★ | Freizeit & Hobbys | Erholung und Spaß |
| wachstum ★ | Lernen & Wachstum | Persönliche Entwicklung |
| liebe | Liebe & Partnerschaft | **Bewusst nicht vorausgewählt:** Nach einer Trennung oder für Singles wirkt eine Vorauswahl schnell wie ein Stich. |
| zuhause | Zuhause & Wohnen | Wohnung und Umfeld |
| sinn | Sinn & Spiritualität | Für viele zentral, für andere irrelevant, daher optional |
| gemeinschaft | Engagement & Gemeinschaft | Verein, Nachbarschaft, Ehrenamt; wird in Kapitel 3 oft zu einem Kreis |
| kinder | Kinder & Elternsein | Nur für einen Teil der Nutzenden relevant |
| kreativitaet | Kreativität | Musik, Schreiben, Gestalten |

### Bildschirm 2.2 – Lebensrad

- **Frage je Bereich:** „Wie zufrieden warst du 2026 mit {Bereich}?“
- **Typ:** Skala 1–10. Die Enden heißen 1 = „gar nicht zufrieden“ und 10 = „rundum zufrieden“.
- **Optional je Bereich:** eine einklappbare Zeile „Was hat diesen Wert geprägt?“
- **Hilfetext:** „Bauchgefühl reicht. Ein Rad muss nicht überall 10 sein – es geht ums Hinschauen, nicht ums Bewerten.“
- **Visualisierung:** Lebensrad mit einem Segment je Bereich (Radius = Wert). Später lässt sich ein Wunschwert 2027 als zweite Linie ergänzen (Kapitel Ausblick, noch offen).
- **Evidenz, ehrlich:** Das Wheel of Life ist ein verbreitetes Coaching-Werkzeug, aber kein validierter Test. Es ist ein Anker zur Selbstreflexion.

---

## Kapitel 3 – Menschen

**Rolle laut Auftraggeberin:** kein Herzstück. Kurz- und Langvariante stehen im Backlog. Die Netzwerkgröße ist unbekannt, deshalb muss die Eingabe schnell gehen (Chips, Enter-Taste, keine Pflichtfelder).

### Bildschirm 3.1 – Innerer Kreis

- **Frage:** „Wen würdest du als Erstes anrufen – wenn es dir richtig gut oder richtig schlecht geht?“
- **Typ:** Namens-Chips, empfohlen 3–8.
- **Hilfetext:** „Vornamen, Spitznamen oder Kürzel reichen völlig.“

### Bildschirm 3.2 – Deine Kreise

- **Frage:** „Welche Kreise von Menschen gibt es in deinem Leben?“
- **Typ:** Chips. Vorbefüllt sind die Lebensbereiche aus Kapitel 2, in denen Menschen vorkommen (Familie, Freundschaften, Arbeit, Gemeinschaft …). Kreise lassen sich umbenennen, ergänzen und löschen.
- **Hilfetext:** „Zum Beispiel: Schulfreunde, Studium, Chor, Nachbarschaft, Sportverein.“

### Bildschirm 3.3 – Menschen je Kreis

- **Frage pro Kreis:** „Wer gehört zu {Kreis}? Denk an die Menschen, die dich 2026 umgeben haben.“
- **Typ:** Namens-Chips. Personen aus dem inneren Kreis werden als Schnellauswahl angeboten.
- **Überlappungen:** Die erste Zuordnung ist der **Hauptkreis** und bestimmt den Sektor im Plot. Weitere Zuordnungen werden als Tags gespeichert. Jede Person existiert nur einmal.
- **Status je Person** (Default: *Kontakt 2026*): *Kontakt 2026 / neu 2026 / kein Kontakt 2026*.
  - Der Status **„verstorben – in Erinnerung“ erscheint nur auf Wunsch**: hinter „weitere Optionen“, nicht standardmäßig sichtbar (Entscheidung Runde 2).
- **Hilfetext:** „Du kannst später jederzeit Menschen ergänzen oder verschieben.“

### Bildschirm 3.4 – Gefühlte Distanz

- **Frage:** „Wie nah fühlst du dich {Name} gerade?“
- **Typ:** 5 Schnellknöpfe (die Bänder), optional feiner per Schieberegler von 0 bis 10. Personen aus dem inneren Kreis sind mit „bis 2“ vorbelegt, das lässt sich ändern.
- **Hilfetext:** „Bauchgefühl, keine Bewertung der Person. Nähe kann sich auch ändern – das ist normal.“

| Band | Name | Beschreibung im Hilfetext |
|---|---|---|
| bis 2 | Herzmenschen | Würdest du nachts um 3 anrufen. |
| 2–4 | Nah | Vertraut, regelmäßiger Kontakt. |
| 4–6 | Verbunden | Gern gesehen, gute Bekannte. |
| 6–8 | Lose | Kontakt eher situativ – Arbeit, Verein, Nachbarschaft. |
| 8–10 | Fern | Kaum Kontakt, eher Erinnerung. |

### Bildschirm 3.5 – Netzwerkplot

- **Aufbau:** „Ich“ in der Mitte, die Sektoren sind die Kreise, der Abstand zur Mitte ist die Distanz. Dazu kommen Distanzfilter (Bänder mit Anzahl), Zoom und Reset.
- **Darstellung der Personen:** Standardmäßig als **Kürzel**, der volle Name erscheint beim Antippen.
- **Status im Plot:**
  - *neu 2026*: kleiner Stern
  - *kein Kontakt*: hohler Punkt
  - *in Erinnerung*: sanfte Umrandung, z. B. gestrichelt (ohne Kreuz-Symbol)
- **Schalter „Anonym anzeigen“** für Screenshots und PDF, z. B. Nummern statt Kürzel.
- **Statistiken, nur beschreibend:** Anzahl je Band, je Kreis und „neu 2026“, Größe des inneren Kreises. **Keine** Normwerte wie „Durchschnitt: 150“.
- **Text unter kleinen Netzwerken (unter 10 Personen):** „Wie viele Menschen es sind, sagt wenig – wie verbunden du dich fühlst, zählt mehr.“

### Bildschirm 3.6 – Reflexion (alle optional)

1. „Was fällt dir auf, wenn du dein Netzwerk so siehst?“ (Freitext; kommt bewusst zuerst, nicht lenkend)
2. „Wem möchtest du 2027 näherkommen?“ (Personen im Plot antippen)
3. „Gibt es Beziehungen, bei denen du dir mehr Abstand wünschst?“ (Personen antippen oder Freitext)
   - Hilfetext: „Auch das ist eine gesunde Frage.“

„Wem möchtest du danken?“ kommt nicht hier, sondern in Kapitel 5, wo Menschen aus Kapitel 3 zur Auswahl stehen.

---

## Kapitel 4 – Rückblick, Monat für Monat

### Bildschirm 4.0 – Einstieg

> _(Entscheidung Runde 4: keine Empfehlung „2–3“, keine Zeitangabe. Verbindlicher Wortlaut: `kap4.einstieg.text` in app/content/texte.json.)_
>
> Jetzt gehst du dein Jahr Monat für Monat durch. Pro Monat: eine Stimmung, ein Motto und bis zu fünf Ereignisse – so viel oder so wenig, wie du magst. Tipp: Öffne deinen Kalender oder deine Fotos daneben. Du kannst Monate überspringen und jederzeit pausieren.

Darunter steht einmal sanft der Hilfsangebote-Hinweis (siehe Abschnitt 0, eingeklappt: „Wenn Schweres hochkommt …“).

### Bildschirme 4.1–4.12 – Ein Bildschirm pro Monat

**Erinnerungshilfe oben:** „Im {Monat} warst du in: {Orte mit Datum aus Kapitel 1}“, nur wenn vorhanden. Beim Dezember steht im Titel „Dezember (bis heute)“.

**Feld 1 – Stimmung**

- **Frage:** „Wie war der {Monat} für dich?“
- **Typ:** 5 Gesichter plus 6. Option „eigene Stimmung“ (Freitext, 1–3 Wörter, z. B. „aufgewühlt“, „verliebt“, „erschöpft, aber stolz“).
- **Zahlenwert:** Darunter ein Regler 1–10. Er wird mit dem Gesicht vorbelegt und ist frei anpassbar. Bei „eigene Stimmung“ gibt es keine Vorbelegung: Ohne gesetzten Wert erscheint im Band nur die Beschriftung, die Kurve hat dort eine Lücke.

| Gesicht | Label | Default auf 1–10 |
|---|---|---|
| 1 | sehr schwer | **2** |
| 2 | eher schwer | **4** |
| 3 | durchwachsen | **5** |
| 4 | gut | **7** |
| 5 | sehr gut | **9** |

Begründung: Die Werte liegen symmetrisch um die Skalenmitte 5,5 (2↔9, 4↔7). Die Enden 1 und 10 bleiben für Ausnahmemonate frei, die man per Regler feinjustiert. Die Monatsbewertung im Rückblick ist ohnehin grob, weil sich Stimmungen in der Erinnerung abschwächen (Walker et al., 2003). Gesichter sind deshalb schneller und kaum ungenauer als eine 10er-Skala.

**Feld 2 – Motto**

- **Frage:** „Welches Motto hätte der {Monat}?“
- **Typ:** Text, 1–3 Wörter.
- **Hilfetext:** „Eine Überschrift für den Monat – z. B. ‚Aufbruch‘, ‚Durchhalten‘, ‚Sonne tanken‘.“

**Feld 3 – Besondere Ereignisse**

- **Frage:** „Woran erinnerst du dich im {Monat} besonders?“
- **Typ:** Liste, **bis zu 5** (keine Empfehlung, Runde 4). Der Zähler zeigt „{n} von 5“.
- **Hilfetext:** „Schönes und Schweres, Großes und Kleines – Stichworte genügen.“

**Lebensbereich-Zuordnung (Stelle ausprobieren):**

- **Variante A – direkt beim Ereignis:** optionaler Chip direkt am Eintrag, z. B. „+ Bereich“. Vorteil: Der Kontext ist frisch. Nachteil: Das unterbricht den Erinnerungsfluss.
- **Variante B – Sortier-Schritt nach Dezember:** ein Bildschirm „Ordne deine Ereignisse zu“ mit allen Ereignissen als Karten und den Bereichen als Ablagen. Vorteil: Der Erinnerungsfluss bleibt ungestört, die Zuordnung geht im Stapel schnell (ca. 2–4 Min.), und das Jahr erscheint als Ganzes, bevor das Jahresband kommt.
- **Meine Tendenz:** Variante B, mit A als Fallback. Am besten im Test mit 2–3 Personen vergleichen.

### Bildschirm 4.13 – Jahresband (Gesamtbild)

- **Layout:** 12 Spalten (Jan–Dez), alles in einer Grafik, druckbar.
  - **Oben – Stimmungskurve:** Punkte mit Linie, Lücken bei fehlenden Werten. Am Punkt steht das Gesicht bzw. das Wort der eigenen Stimmung. Ausprobieren, ob das bei kleiner Breite lesbar bleibt, sonst erst bei Hover/Tap zeigen.
  - **Darunter – Mottos** je Spalte.
  - **Darunter – Ereignis-Punkte,** eingefärbt nach Lebensbereich. Ohne Zuordnung neutral grau. Ein Tap zeigt den Text.
  - **Reise-Pins** aus Kapitel 1 im passenden Monat.
- **Unter der Grafik:** keine Pflichtfrage. Nur ein Satz: „Das war dein 2026, Monat für Monat.“ Danach geht es weiter zu Kapitel 5.

---

## Kapitel 5 – Dankbarkeit

**Dramaturgie:** Erst das ganze Jahr sehen, dann Erwartungen abgleichen, dann danken, dann staunen. Jeder Schritt bekommt einen kurzen Übergangssatz statt einer Fragenkette.

### Schritt 5.1 – „Dein Jahr auf einen Blick“

- **Aufbau:** Kacheln, die sich jeweils antippen lassen und dann groß werden:
  - Steckbrief
  - Karte
  - Lebensrad
  - Netzwerk (Miniatur + Zahl der Herzmenschen)
  - Jahresband
  - optional: Lebenszeit mit hervorgehobener 2026er-Zeile, wenn sie aktiviert wurde
- Kacheln ohne Daten entfallen kommentarlos.
- **Übergang:** „Nimm dir einen Moment. Das alles war dein 2026.“

### Schritt 5.2 – Erwartet → Eingetreten | Ungeplant

- **Übergang:** „Am Anfang hast du notiert, was du von 2026 erwartet hattest. Wie ist es gekommen?“
- **Je Erwartung aus Kapitel 1:** „Ist das eingetreten?“ mit den Optionen *eingetreten / teilweise / nicht eingetreten / ganz anders gekommen*.
  - Gab es in Kapitel 1 keine Erwartungen, kann man sie hier nachtragen, mit dem Hinweis „so gut du dich erinnerst“.
- **Danach:** „Was kam ganz ungeplant – Schönes oder Schweres?“ Mehrfachauswahl aus den Ereignissen des Jahresbands per Antippen, eigene Einträge möglich.
- **Visualisierung:** drei Spalten.
  - **Erwartet:** Karten mit dem Typ-Chip *Hoffnung / Befürchtung / Vorhaben*.
  - **→ Eingetreten:** Verbindung in der Statusfarbe.
  - **Ungeplant:** eigene Spalte.
  - Eine Befürchtung mit dem Status „nicht eingetreten“ wird dezent hervorgehoben.
- **Leitplanke:** Neutrale Statusbegriffe, kein „gescheitert“. „Ganz anders gekommen“ ist bewusst wertfrei.

### Schritt 5.3 – Dankbarkeit

- **Übergang:** „Manches kam wie gedacht, manches ganz anders. Wofür bist du dankbar?“
- **Typ:** Auswahl aus dem Gesammelten, gruppiert nach Herkunft, plus eigene Einträge:
  - **Menschen** (Kapitel 3)
  - **Erlebnisse** (Ereignisse aus Kapitel 4)
  - **Orte** (Kapitel 1)
  - **Lebensbereiche** (Kapitel 2)
  - **Eigenes**, z. B. kleine Dinge oder etwas an dir selbst
- **Umfang:** bis zu 5 Einträge, empfohlen 3–5.
- **Je Eintrag:** „Ich bin dankbar, weil …“ (eine Zeile, optional).
  - Hilfetext: „Je konkreter, desto besser – nicht ‚meine Familie‘, sondern ‚Mama, weil sie im März jeden Tag angerufen hat‘.“
- **Visualisierung – Dankbarkeits-Mosaik:** Kacheln, eingefärbt nach Herkunft. Die Kategorie ergibt sich automatisch, es gibt keine zusätzliche Frage.
- **Evidenz:**
  - Dankbarkeitsübungen zeigen kleine, aber konsistente positive Effekte (Emmons & McCullough, 2003; Seligman et al., 2005; Davis et al., 2016).
  - Konkretheit und Freiwilligkeit statt Pflicht und Menge sind sinnvoll (Lyubomirsky, Sheldon & Schkade, 2005).
  - Die Effekte sind nach Korrektur für kleine Stichproben kleiner als früher berichtet (White et al., 2019). Daher machen wir keine Heilsversprechen im UI.

### Schritt 5.4 – Überraschung und Abschlusskarte

- **Frage:** „Was überrascht dich, wenn du auf dein Jahr 2026 schaust?“
- **Typ:** Freitext.
- **Hilfetext:** „Über dich, über andere, über das Jahr. Ein Satz reicht.“
- **Abschlusskarte:** Dankbarkeits-Mosaik plus der Überraschungs-Satz als Zitat plus Rufname/Jahr. Druck- und PDF-fähig.
  - Das Kapitel endet bewusst ruhig und warm, denn der Abschluss prägt die Erinnerung an das Ganze (Peak-End-Effekt, Kahneman et al., 1993).

---

## Zeitschätzung (Schätzung, nicht gemessen)

**Annahmen:**
- Eintippen eines Stichpunkts von 4–8 Wörtern: ca. 15–25 Sekunden, auf dem Handy eher am oberen Ende.
- Hinzu kommt die Zeit zum **Erinnern**. Das dauert im Rückblick oft länger als das Tippen, besonders bei weit zurückliegenden Monaten: ca. 10–30 Sekunden pro Ereignis.
- Klick-Antworten wie Gesicht, Chip oder Regler: ca. 3–5 Sekunden.

### Kapitel 4 (intern zur Planung; nicht mehr im Nutzertext)

| Ereignisse pro Monat | Pro Monat | 12 Monate + Jahresband | (ehemals) Text in der Instruktion |
|---|---|---|---|
| 2–3 | ca. 1,5–2 Min. (Stimmung 10 s, Motto 30 s, Ereignisse 2–3 × 30–45 s) | **ca. 18–25 Min.** | „ca. 20 Min.“ |
| bis 5 | ca. 2,5–3,5 Min. (5 × 30–45 s, die letzten Ereignisse brauchen meist länger zum Erinnern) | **ca. 30–40 Min.** | „eher 35 Min.“ |

Der Sortier-Schritt (Variante B) kommt mit ca. 2–4 Min. dazu.

### Je Kapitel (grob)

| Kapitel | Schätzung | Haupttreiber |
|---|---|---|
| 1 Ich & Ort | 8–15 Min. | Erwartungen ca. 3 Min., Orte ca. 30–60 s pro Ort mit Datum |
| 2 Lebensbereiche | 4–6 Min. | 8 Bereiche à ca. 15–20 s plus Auswahl |
| 3 Menschen | 10–15 Min. bei ca. 30 Personen; 20–30 Min. bei 100 und mehr | ca. 10–15 s pro Person (Name, Kreis, Distanz) |
| 4 Rückblick | 20–25 Min. (2–3 Ereignisse) bzw. 35–40 Min. (bis 5) | Erinnern |
| 5 Dankbarkeit | 12–18 Min. | Dankbarkeit mit „weil …“, Überraschung |
| **Summe** | **ca. 55–80 Min.** (Standardpfad), deutlich mehr mit 5 Ereignissen und großem Netzwerk | |

**Konsequenz für den PMO:**
- Schon ohne Ausblick 2027 liegt der Standardpfad am oberen Rand des Zielrahmens von 45–75 Minuten.
- ~~Empfehlung „2–3 Ereignisse“ als Standard~~ – entfallen (Runde 4: Zeit zunächst egal, bis zu 5). Die Zeitschätzung bleibt intern zur Planung, im Nutzertext steht sie nicht. Für Kapitel 3 eine Kurzvariante mit nur innerem Kreis und Hauptkreisen einplanen (Backlog).
- Die realen Zeiten im ersten Test mit 2–3 Personen messen und die Instruktionstexte danach anpassen.

---

## Destatis-Daten für die Lebenszeit-Grafik (Auftrag an Coding)

**Datei – „Statistischer Bericht – Sterbetafeln – 2023/2025“ (xlsx):**
- Herausgeber: Statistisches Bundesamt
- EVAS 12621, Artikelnummer 5126207257005
- Download: https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Sterbefaelle-Lebenserwartung/Publikationen/Downloads-Sterbefaelle/statistischer-bericht-sterbetafeln-5126207257005.xlsx?__blob=publicationFile
- Übersichtsseite: https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Sterbefaelle-Lebenserwartung/Publikationen/_publikationen-innen-statistischer-bericht-sterbetafeln.html
- Am 2026-12-19 vom Psychologie-Agenten heruntergeladen und geprüft.

**Zu verwendende Tabellenblätter** (Periodensterbetafel Deutschland nach **Altersjahren**):
- `12613-b01` – männlich
- `12613-b02` – weiblich
- Spalten: „Vollendetes Alter in Jahren – x“ (0 bis 100) und „Durchschnittliche Lebenserwartung in Jahren – ex“ (= **fernere** Lebenserwartung im Alter x).
- Nicht die Tabellen nach Altersgruppen (b03/b04) und nicht West/Ost (b05 ff.) verwenden.

**Alternative Quelle:** GENESIS-Online, Tabelle **12621-0002** („Durchschnittliche Lebenserwartung (Periodensterbetafel): Deutschland, Jahre, Geschlecht, Vollendetes Alter“). Der API-Gastzugang hat beim Test nicht funktioniert, deshalb ist die xlsx-Datei der einfachere Weg.

**Einbindung:**
- Spalten x und ex für m/w einmalig als kleine statische Datei extrahieren (z. B. JSON/CSV, 101 Zeilen × 2 Werte).
- Die Datei kommt ins Repo, mit `quelle`, `tafel: "2023/2025"` und `abgerufen: "2026-12-19"`.
- Kein Laufzeit-Abruf.
- Quellenangabe in der App ist Pflicht. Lizenz bitte prüfen: Destatis nutzt in der Regel die Datenlizenz Deutschland – Namensnennung 2.0.

**Geprüfte Kontrollwerte** (ex in Jahren, Tafel 2023/2025; gut für Unit-Tests):

| Alter x | Männer | Frauen | Mittelwert (divers/k. A.) |
|---|---|---|---|
| 0 | 78,82 | 83,43 | 81,13 |
| 30 | 49,55 | 53,96 | 51,76 |
| 45 | 35,17 | 39,33 | 37,25 |
| 60 | 21,87 | 25,40 | 23,64 |
| 65 | 17,97 | 21,10 | 19,54 |
| 80 | 8,20 | 9,73 | 8,97 |
| 100 | 1,76 | 2,01 | 1,89 |

**Berechnung:**
1. Exaktes Alter *a* (in Jahren mit Nachkommastellen) aus dem Geburtsdatum und dem heutigen Datum.
2. Lineare Interpolation: `e(a) = e[x] + (a − x) · (e[x+1] − e[x])` mit `x = floor(a)`. Ab 100 Jahren gilt e[100].
3. Divers/keine Angabe: Mittelwert aus m und w bzw. die gewählte Tabelle.
4. Verbleibende Tage = `e(a) · 365,25`, im Text auf 100 gerundet. Gelebte Tage = exakte Differenz der Daten.
5. Wochen fürs Raster: gelebte Tage / 7 und verbleibende Tage / 7.
   - Zeilen à 52 Wochen ab dem Geburtstag. Dabei entsteht eine kleine Drift von ca. 1,25 Tagen pro Jahr. Das ist für die Grafik vertretbar; für den Tooltip „Woche n deines Lebens“ einfach fortlaufend zählen.

**Einordnung für den Info-Text** (ⓘ an der Grafik):
- Die Lebenserwartung **bei Geburt** ist ein Durchschnitt über alle Menschen, auch über die, die jung sterben.
- Die **fernere** Lebenserwartung gilt für Menschen, die ein Alter schon erreicht haben. Deshalb steigt das erwartete Gesamtalter mit dem Alter: Eine 30-jährige Frau kommt auf ca. 84 Jahre, eine 60-jährige auf ca. 85.
- Periodensterbetafeln enthalten keine Annahmen über künftige Verbesserungen. Sie sind also eher eine vorsichtige Schätzung.

---

## Quellen (Auswahl, nur gesicherte Angaben)

- Carstensen, L. L., Isaacowitz, D. M., & Charles, S. T. (1999). Taking time seriously: A theory of socioemotional selectivity. *American Psychologist, 54*(3), 165–181.
- Davis, D. E., et al. (2016). Thankful for the little things: A meta-analysis of gratitude interventions. *Journal of Counseling Psychology, 63*(1), 20–31.
- Emmons, R. A., & McCullough, M. E. (2003). Counting blessings versus burdens. *Journal of Personality and Social Psychology, 84*(2), 377–389.
- Fischhoff, B. (1975). Hindsight ≠ foresight: The effect of outcome knowledge on judgment under uncertainty. *Journal of Experimental Psychology: Human Perception and Performance, 1*(3), 288–299.
- Frias, A., Watkins, P. C., Webber, A. C., & Froh, J. J. (2011). Death and gratitude: Death reflection enhances gratitude. *The Journal of Positive Psychology, 6*(2), 154–162.
- Kahneman, D., Fredrickson, B. L., Schreiber, C. A., & Redelmeier, D. A. (1993). When more pain is preferred to less: Adding a better end. *Psychological Science, 4*(6), 401–405.
- Lyubomirsky, S., Sheldon, K. M., & Schkade, D. (2005). Pursuing happiness: The architecture of sustainable change. *Review of General Psychology, 9*(2), 111–131.
- Scannell, L., & Gifford, R. (2010). Defining place attachment: A tripartite organizing framework. *Journal of Environmental Psychology, 30*(1), 1–10.
- Seligman, M. E. P., Steen, T. A., Park, N., & Peterson, C. (2005). Positive psychology progress: Empirical validation of interventions. *American Psychologist, 60*(5), 410–421.
- Walker, W. R., Skowronski, J. J., & Thompson, C. P. (2003). Life is pleasant – and memory helps to keep it that way! *Review of General Psychology, 7*(2), 203–210.
- White, C. A., Uttl, B., & Holder, M. D. (2019). Meta-analyses of positive psychology interventions: The effects are much smaller than previously reported. *PLoS ONE, 14*(5), e0216588.
- Statistisches Bundesamt (Destatis) (2026). Statistischer Bericht – Sterbetafeln – 2023/2025 (Artikelnummer 5126207257005).

---

## Texte Release 1 (Auftrag psychologie-1)

**Einzige Quelle der Wortlaute ist `app/content/texte.json`**, so mit Coding abgestimmt: ein flaches Objekt Schlüssel → Text, nur `**fett**` und `\n\n` erlaubt. Hier stehen nur die fachlichen Entscheidungen dazu.

### Ab Release 1 gilt
- **Start:** drei Sätze (zurückschauen, verschlüsselt lokal, alles freiwillig/pausierbar) plus ein Knopf. Schlüssel: `start.*`, `gate.create.*`.
- **Passphrase:** „**Passphrase vergessen = Daten weg.**“ ist fett gesetzt, dazu Backup-Empfehlung und Merktipp (Satz aus mehreren Wörtern). „Neu anfangen“ und „Passphrase vergessen?“ (`gate.unlock.forgot`) verweisen auf Backup bzw. Neustart.
- **Export** (`export.hint`, `export.readable`): Die Datei verlässt den geschützten Bereich (Downloads, Cloud-Sync) und enthält die Namen aus Kapitel 3. „Lesbar“ wird ehrlich beschrieben, „verschlüsselt“ als empfohlen markiert. Den Inhalt muss SEC noch bestätigen.
- **Kapitel 4, Einstieg:** **keine** Empfehlung „2–3“ mehr (Runde 4). Der Text sagt „bis zu fünf – so viel oder so wenig, wie du magst“. Der Zähler zeigt `{n} von 5`, bei 5 kommt ein sanfter Hinweis zum Ersetzen. Der Hilfehinweis ist eingeklappt (`kap4.einstieg.help_*`).
  - **Abweichung:** Damit ist die Zeitangabe aus dem Abschnitt „Zeitschätzung“ nicht mehr Teil des Nutzertexts.
- **Kapitel 6:** eine Frage, **bis zu 3 Wünsche** (bestätigt).
  - **Begründung:** Wenige Wünsche halten den Fokus, mehr verwässert.
  - Der Hilfetext regt an, Wünsche positiv als „erfüllt“ zu formulieren (Annäherungs- statt Vermeidungsziel).
  - Übergang aus Kapitel 5: „Zum Schluss ein Blick nach vorn.“
  - Abschluss-Satz: Dank plus „Alles Gute für 2027!“
- **Abschlusskarte – Ortswechsel und Reihenfolge:** Die Karte erscheint jetzt **am Ende von Kapitel 6**, nicht mehr in 5.4, weil sie die Wünsche enthält. Reihenfolge:
  1. Titel und Name
  2. **Dankbarkeits-Mosaik** (würdigen)
  3. **Überraschung** als Zitat (staunen)
  4. **Wünsche 2027** (nach vorn)
  5. Schlusszeile „Danke, 2026. Willkommen, 2027.“

  Der Bogen endet bewusst hoffnungsvoll (Peak-End).
- **PDF:** Titel „Mein Jahr 2026“, Untertitel `{name} · erstellt am {datum}`, ein Intro-Satz, eine Fußzeile. Neben dem Druckknopf ein Hinweis, dass das PDF Namen aus Kapitel 3 enthält und der Schalter „Anonym“ hilft.
- **Hilfsangebote:** `help.footer` (Kurzform für den Footer) und `help.text` (Langform).
