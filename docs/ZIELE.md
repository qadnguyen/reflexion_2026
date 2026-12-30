# Abgestimmte Projektziele (Entwurf – in Abstimmung mit der Auftraggeberin)

Stand: 2026-12-19. Diese Datei ist die verbindliche Zielvorgabe für alle Agenten und hat Vorrang vor docs/PROJECT_BRIEF.md.

## Entschieden
| Thema | Entscheidung |
|---|---|
| Zielgruppe | Auftraggeberin + Menschen, denen sie den Link gibt. Daten bleiben jeweils auf dem eigenen Gerät. |
| Umfang | Mittel: 45–75 Min, Module einzeln abschließbar |
| Schwerpunkte | Dashboards & Grafiken, Ausrichtung 2027, Rückblick 2026, Dankbarkeit (alle vier) |
| Hosting | GitHub Pages (öffentliches Repo, Antworten nie im Repo) |
| Python-Laufzeit | Pyodide **selbst gehostet**, Version gepinnt, sha256-geprüft |
| Python-Ansatz | **Pyodide + kleine JS-Brücke** (kein PyScript); Auswertung, Grafiken, Bericht in Python; strenge CSP ohne 'unsafe-eval' |
| Verschlüsselung | **Pflicht**: Passphrase vor dem Start; deutlicher Hinweis „Passphrase vergessen = Daten weg“; Export-Backups empfehlen |

## Vision v1 der Auftraggeberin (2026-12-19) – noch in Diskussion mit Psychologie-Agent
Grundsatz: **erstmal simpel halten.** Einfacher Start, wenig Text, Gefühl „direkt loslegen“.
Oben eine **Kapitel-Leiste** (wo stehe ich, Sprung in andere Kapitel möglich).

**Kapitel 1 – Ich & Ort**
- Demografie (z. B. Alter, Geschlecht, Wohnort) – Vorschlag + Visualisierung gewünscht.
- **Lebenszeit-Grafik:** aus Alter + Geschlecht durchschnittliche Lebenserwartung ermitteln; je Zeile 365 Kästchen/Punkte = 1 Jahr, Jahre untereinander, Randbeschriftung (1 Jahr, 2 Jahre …). Gelebte Zeit vs. voraussichtlich verbleibende Zeit eingefärbt. Text darunter: „Das ist deine Lebenszeit. Du hast schon x Tage gelebt, noch x Tage liegen voraussichtlich vor dir.“
- **Karte:** Wohnort + Heimat markieren; Frage „Wohin bist du dieses Jahr überall gereist?“ → Städte/Länder ebenfalls auf der Karte.

**Kapitel 2 – Lebensbereiche**
- „Welche Lebensbereiche gibt es bei dir aktuell?“ – orientiert am Lebensrad, Vorschläge zum Anklicken, eigene ergänzbar; ca. 6–12 Bereiche (sinnvolle Zahl prüfen), jeder ein Stück im Lebensrad.
- Hinweis: Auswahl ist später anpassbar, ohne dass Infos verloren gehen.

**Kapitel 3 – Menschen** (wird umfassender)
1. „Menschen, mit denen du gern Zeit verbringst / die du als Erstes anrufen würdest.“
2. Je Lebensbereich: alle Menschen, die dich dieses Jahr umgeben haben; ggf. Kategorie „Vergangenheit/Zukunft, kein Kontakt dieses Jahr“.
3. Freundeskreise: Lebensbereiche als Vorschlag, aber selbst benennen und Personen zuordnen. (Überlappungen: später klären.)
4. Distanz je Person (Skala wie im Referenzbild: bis 2, 2–4, 4–6, 6–8, 8–10) → dynamischer **radialer Netzwerkplot**: Ich in der Mitte, Sektoren = Kreise, Abstand zur Mitte = Distanz, Distanzfilter, Zoom, Statistiken (Referenzbild: „Fabians soziales Netzwerk“).

### Entscheidungen Runde 2 (Antwort auf Psychologie-Rückfragen)
- **Genaues Geburtsdatum** (für tagesgenaues Einfärben).
- Lebenszeit-Grafik **auf Knopfdruck**, Darstellung in **Wochen** (52 pro Zeile).
- Karte: jede Reise / jeder Ort ist ok, kein Vergleichsdruck-Hinweis nötig. **Optional Datum je Ort**.
- Status „verstorben“: **nur auf Wunsch** (nicht standardmäßig angeboten).
- Netzwerkgröße: unbekannt, variiert je Person.
- Kapitel 3 Menschen ist **nicht** das Herzstück. Ablauf-Vorschläge des Psychologie-Agenten (innerer Kreis → Kreise → Menschen → Distanz → Plot; Status je Person; Hauptkreis + Tags; Kürzel/Anonym-Schalter; nur beschreibende Statistik) gelten als Arbeitsstand.

**Kapitel 4 – Rückblick (monatsweise):** Monate Schritt für Schritt durchgehen (z. B. besondere Ereignisse, Motto je Monat), am Ende Gesamtbild des Jahres. Konkrete Ausgestaltung + Visualisierung: Vorschlag Psychologie-Agent.

**Kapitel 5 – Dankbarkeit:** Erst alles bisher Gesammelte zusammenfassen/visualisieren, dann fragen: Was habe ich mir von 2026 erwartet? Was ist eingetreten? Wofür bin ich dankbar? Was überrascht mich, wenn ich auf 2026 schaue? — mit Übergängen und Visualisierung statt Fragen hintereinander. Vorschlag Psychologie-Agent.

Danach (noch zu diskutieren): Ausblick 2027, Loslassen etc.

### Entscheidungen Runde 3 (Kapitel 4 & 5 freigegeben)
**Kapitel 4 – Monatsrückblick**, pro Monat ein Bildschirm:
- **Stimmung:** 5 Gesichter **plus Option 6 „eigene Stimmung“** (Freitext). Jede Stimmung hat zusätzlich einen **Zahlenwert** (Skala 1–10, darunter einstellbar), damit eine Jahres-Stimmungskurve geplottet werden kann. (Ein Wert pro Monat reicht für den Verlauf; Gesichter/eigene Stimmung als Beschriftung an den Punkten – ausprobieren.)
- **Motto:** 1–3 Wörter.
- **Besondere Ereignisse:** bis zu 5, empfohlen 2–3. Nutzer-Instruktion mit Zeitschätzung (z. B. „2–3 Stichpunkte/Monat ≈ 15 Min, 5 ≈ 30 Min“ – Werte vom Psychologie-Agenten schätzen lassen).
- Ereignisse optional einem **Lebensbereich** zuordnen – Stelle im Ablauf ausprobieren.
- Oben Erinnerungshilfe: Orte mit Datum aus Kapitel 1.
- Abschluss: **Jahresband** (12 Spalten: Stimmungskurve, Mottos, Ereignis-Punkte nach Lebensbereich, Reise-Pins).

**Erwartungen 2026** werden **früh abgefragt – direkt nach der Demografie (Kapitel 1)** – und in Kapitel 5 wieder aufgegriffen.

**Kapitel 5 – Dankbarkeit**, 4 Schritte: (1) „Dein Jahr auf einen Blick“ (Kacheln aus Kap. 1–4); (2) Erwartet → Eingetreten | Ungeplant (Erwartungen aus Kap. 1 aufgegriffen; Ungeplantes per Klick aus Jahresband); (3) Dankbarkeit: aus Gesammeltem auswählen (Ereignisse, **Menschen aus Kap. 3**, Orte, Lebensbereiche) + Eigenes, je „Ich bin dankbar, weil …“ → Dankbarkeits-Mosaik; (4) „Was überrascht dich, wenn du auf 2026 schaust?“ → Abschlusskarte.

**Kapitel 6 – „Was wünsche ich mir für 2027?“** (Ergänzung der Auftraggeberin, 2026-12-19): eigenes Kapitel nach Kapitel 5. Ausgestaltung folgt (Psychologie-Agent).

### Entscheidungen Runde 4 (Release-Planung, 2026-12-19)
- **Alles (Kapitel 1–6) in EINEM Release 1 als MVP – so schnell wie möglich zum Testen.** Jede Funktion in der einfachsten tragfähigen Form; Ausbau später.
- Kapitel 4: **keine Standard-Empfehlung** „2–3 Ereignisse“ aus Zeitgründen; Zeit ist erstmal egal. Bis zu 5 Ereignisse pro Monat.
- Backup-Datei: Auftraggeberin tendiert zu **lesbar**. Umsetzung: Export-Dialog mit Wahl „lesbar (JSON)“ / „verschlüsselt“, mit kurzem Hinweis, dass die Datei die geschützte App verlässt (Downloads-Ordner, Cloud-Sync).
- Zielgerät Release 1: **Laptop** (Desktop-Browser). Mobil später.
- Kapitel-Leiste: alle Kapitel aktiv (da alles im Release).

### Entscheidungen Runde 5
- **Abschlusskarte am Ende von Kapitel 6** (Mosaik → Überraschung → Wünsche 2027 → Abschlusskarte). Kapitel 6: bis zu 3 Wünsche.

### Entscheidungen Runde 6
- **Kapitel 3 Distanz-Eingabe: keine Knöpfe**, sondern pro Person ein **Zahlenfeld** (Distanz 0–10) in einer Tabelle; mit **Tab** springt man direkt zum Zahlenfeld der nächsten Person (Tab-Reihenfolge: nur die Distanzfelder untereinander; sonstige Felder der Zeile nicht dazwischen). Desktop zuerst; mobile Variante (Knöpfe/Scrollen) → Backlog.

### Entscheidungen Runde 7 (Release 1 fertig, 2026-12-21)
- Kontaktweg im Datenschutzhinweis: **erstmal keiner** (Zeile entfernt). **Vor Go-live erneut entscheiden** (Security-Auflage A1).
- Nächster Schritt: **Auftraggeberin testet lokal** (`python3 serve.py` → http://127.0.0.1:8000/), danach Feedback → PMO priorisiert Release 2. Noch kein Push.

## Backlog (für PMO)
- Kurze (~15 Min) und lange Variante der Übungen bzw. kurz starten, erweiterbar.
- Fotos zu Monaten/Ereignissen (ganz hinten).
- Ideen Psychologie-Agent A (2026-Zeile nach Stimmung einfärben), B (Netzwerk → Dankbarkeit/Dankesbrief), C (Zeitkapsel/Jahresvergleich) – noch nicht entschieden.

## Rollen & Arbeitsweise (neu)
- **Product Owner/PMO-Agent** (neu): stimmt mit der Auftraggeberin ab, welches Feature als Nächstes kommt; einzige Quelle für Coding-Aufträge.
- **Psychologie-Agent:** kommt proaktiv mit Ideen zur Auftraggeberin; Freigegebenes geht von ihr an den PMO.
- **Security-Agent:** begleitet die Implementierung (Reviews, Vorgaben).
- **UX-Agent:** achtet darauf, dass es simpel und gut nutzbar bleibt.
- **Coding-Agent:** setzt um, was vom PMO kommt.

## Noch offen
- Inhaltliche Wünsche der Auftraggeberin
- Fragen des Psychologie-Agenten: Umgang mit belastenden Themen / Modul „Schweres würdigen“, Lebensbereiche, life_wheel_2027, Nutzung in Folgejahren, Dankesbrief privat oder versendbar
- Fragen des Coding-Agenten: Browser-Mindestanforderung, Export verschlüsselt
- Eigene Domain
