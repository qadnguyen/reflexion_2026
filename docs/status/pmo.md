# Status PMO-Agent (Product Owner)

_Stand: 2026-12-19 (2) · nach Runde 4 · wird bei jeder Änderung aktualisiert_

## Stand

| Lieferobjekt | Status |
|---|---|
| `docs/releases/release-1.md` | **v2 MVP: Kapitel 1–6 in Minimalform**, DoD, Risiken, Reviews, Datenmodell-Entwurf. Freigegeben (Runde 4). |
| `docs/auftraege/coding-1.md` | Erteilt: 13 Schritte, Spike und Gerüst zuerst. Ist die verbindliche Feature-Quelle für Coding. |
| `docs/auftraege/security-1.md` | Erteilt: Spike, Krypto, Export-Hinweis, Lizenzen Destatis/Natural Earth/GeoNames, Deployment, Review |
| `docs/auftraege/ux-1.md` | Erteilt: Leitfaden (`docs/ux_leitfaden.md`), Listen-Eingabe, Grafik-Lesbarkeit, Review, Testplan |
| `docs/auftraege/psychologie-1.md` | Erteilt: Start-, Passphrase- und Export-Text, Kap. 4 Einstieg neu, Kap. 6, Abschlusskarte, PDF-Text, Inhalts-Review |
| `docs/BACKLOG.md` | v2: Prioritäten auf MVP/Ausbau umgestellt |

Die Aufträge verteilt der Koordinator. Coding (Spike) und Security (Doku) laufen bereits.

## Entscheidungen
- **Runde 4 (Auftraggeberin):** alle Kapitel 1–6 in Release 1 als MVP in einfachster Form; Kap. 4 bis 5 Ereignisse ohne Standardempfehlung, die Zeit ist egal; Backup mit Wahl zwischen lesbar und verschlüsselt plus Hinweis; Laptop zuerst; alle Kapitel in der Leiste aktiv.
- Kap. 6 „Wünsche 2027“ ist ein eigenes Kapitel (Auftraggeberin).
- **MVP-Minimalformen (PMO):**
  - Karte: statische Europa-SVG (Natural Earth) mit Pins, Orte aus einer mitgelieferten GeoNames-Liste, Freitext als Rückfall, Orte außerhalb Europas als Liste
  - Netzwerk: radialer SVG mit Distanzfilter und Anonym-Schalter, ohne Zoom und ohne Feinregler
  - Kap. 4: Lebensbereich direkt am Ereignis (Variante A)
  - Kap. 5: drei HTML-Spalten ohne Verbindungslinien, Mosaik als Kachel-Grid
  - PDF: eine Druckansicht
- Reihenfolge Coding: Spike → Gerüst → Krypto/Speicher → Export → Kap. 1A → 2 → 4 → 5 → 6 → Kap. 1B (Karte, nach SEC-Freigabe) → 3 → PDF → Deploy.

- **Runde 6:** Kap. 3 Distanz als Zahlenfeld 0–10 je Person mit Tab-Folge nur über die Distanzfelder (Desktop). Mobile Variante als Story M2 im neuen Epic M (Mobil) im Backlog. release-1.md, coding-1.md und das Datenmodell (`distance` als Zahl) sind angepasst.

## Offene Punkte / Risiken
- Spike: Wird doch `'unsafe-eval'` gebraucht oder lädt es zu langsam? Dann entscheiden PMO und Auftraggeberin.
- Lizenzen und Größe der Daten (Destatis, Natural Earth, GeoNames) gibt SEC frei. Die Karte (Schritt 9) ist bis dahin blockiert.
- Der Umfang (6 Kapitel) gefährdet „schnell testbar“. Gegenmittel: strikte Minimalform und lauffähige Zwischenstände.
- Go-live braucht den GitHub-Account der Auftraggeberin.
- `ZIELE.md` gehört nicht dem PMO. Kap. 6 ist dort als eigenes Kapitel noch nachzutragen (Koordinator).

## Nächste Schritte
1. Fortschritt über die Status-Dateien verfolgen und Rückfragen von Coding beantworten.
2. Ergebnis des Spikes bewerten (Go/No-Go).
3. Nach Coding-Schritt 12 die Reviews auslösen (SEC, UX, PSY), danach die Abnahme durch die Auftraggeberin.
4. Release 2+ nach den Test-Erkenntnissen priorisieren (Mobil, Kurzvariante, Zoom, Wunschwerte 2027, Ideen A/B/C).
