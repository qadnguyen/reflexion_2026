# Release 1 – MVP (alle Kapitel 1–6, einfachste tragfähige Form)

_Stand: 2026-12-19 (v2, nach Runde 4) · Status: **freigegeben durch die Auftraggeberin** · Verantwortlich: PMO-Agent_

## Ziel
So schnell wie möglich eine **testbare Version mit allen 6 Kapiteln**. Jede Funktion wird in der einfachsten tragfähigen Form gebaut, alles Weitere ist Ausbau (Release 2+). Das Zielgerät ist der **Laptop** (Desktop-Browser, ab ca. 1024 px). Grundlage: ZIELE.md Runde 4 und konzept_kapitel.md (Texte, Felder, Berechnung).

**Verbindlich:** Kapitel-Leiste mit allen 6 Kapiteln aktiv · Pflicht-Passphrase · nur lokal und verschlüsselt gespeichert · Pyodide selbst gehostet und gepinnt · CSP ohne `'unsafe-eval'` · keine Fremd-Requests · Nutzertexte nur per `textContent`/escaped · Grafiken als SVG aus Python.

## MVP-Minimalform je Bereich

| Bereich | MVP (so bauen) | Bewusst NICHT im MVP (→ Release 2+) |
|---|---|---|
| **Gerüst** | Startbildschirm (≤ 3 Sätze, 1 Knopf); Kapitel-Leiste (alle aktiv, Status offen/begonnen/fertig); Weiter/Zurück; Autosave je Änderung; Weitermachen an der letzten Stelle; Hilfsangebote im Footer | Mobile-Optimierung, Animationen |
| **Passphrase/Krypto** | Festlegen (2× eingeben, Mindestlänge laut SEC), Hinweis „vergessen = Daten weg“; Entsperren; „Neu anfangen“; AES-GCM-256 / PBKDF2-SHA256 ≥ 600k / Salt 16 B / IV 12 B je Speichern | Passphrase ändern |
| **Speicher** | Ein verschlüsseltes Dokument (Datenmodell unten), „Alle Daten löschen“ mit Bestätigung | IndexedDB-Fotos |
| **Export** | Dialog mit Wahl **„lesbar (JSON)“ / „verschlüsselt“**, kurzer Hinweis, dass die Datei die geschützte App verlässt (Downloads, Cloud-Sync); Import mit Schema-Prüfung; **PDF** = eine Druckansicht „Mein Jahr 2026“ mit allen Grafiken und Texten → Browser „Als PDF speichern“ | Markdown, Einzel-PDFs je Kapitel |
| **Kap. 1 Ich & Ort** | 1.1 Steckbrief-Felder; 1.2 bis 3 Erwartungen mit Typ-Chip; 1.3 Lebenszeit in Wochen auf Knopfdruck (Destatis 2023/2025, Schalter „nur gelebte Zeit“); 1.4 Orte 2026: **Auswahl aus mitgelieferter Ortsliste** (Autovervollständigung, Freitext als Rückfall ohne Pin), optional Datum (Monat oder Tag–Tag); Lieblingsort + 1 Zeile; **Karte: statische SVG mit Europa-Umriss** (Ländergrenzen), Pins für Wohnort/Heimat/Reisen/Lieblingsort; Orte außerhalb Europas als Liste unter der Karte | Weltkarte, Zoom/Pan, Reisestatistik, Klick auf Karte zum Setzen |
| **Kap. 2 Lebensbereiche** | 14 Chips (8 vorausgewählt), eigene ergänzbar, min. 3/max. 12, Abwählen = ausblenden; Skala 1–10 je Bereich + optionale Zeile „Was hat diesen Wert geprägt?“; Lebensrad-SVG | Wunschwert 2027 (Overlay) |
| **Kap. 3 Menschen** | 3.1 innerer Kreis (Namens-Chips, Enter); 3.2 Kreise (vorbefüllt aus Lebensbereichen, umbenennen/ergänzen/löschen); 3.3 Menschen je Kreis (erste Zuordnung = Hauptkreis, weitere = Tags), Status 3 Optionen + „verstorben“ hinter „weitere Optionen“; 3.4 Distanz als **Zahlenfeld 0–10 pro Person in einer Tabelle** (Runde 6): **Tab springt nur von Distanzfeld zu Distanzfeld** (andere Felder der Zeile nicht in der Tab-Folge), innerer Kreis vorbelegt mit 1, Bänder-Namen als Legende; 3.5 **radialer SVG-Plot** (Ich Mitte, Sektoren = Hauptkreise, Abstand = Distanzwert, Ringe = Bänder), Kürzel, Name als `<title>`-Tooltip, **Distanzfilter** (Bänder an/aus mit Anzahl), Schalter „Anonym“, Statistik Anzahl je Band/Kreis/neu; 3.6 drei Reflexionsfragen (Freitext; „näherkommen“/„mehr Abstand“ als Auswahl aus Personenliste) | Zoom, Drag & Drop, Kurzvariante, **mobile Distanz-Eingabe (Knöpfe/Scrollen)** |
| **Kap. 4 Monate** | Einstieg (Text ohne 2–3-Empfehlung, eingeklappter Hilfehinweis); 12 Monatsbildschirme: Orte mit Datum oben, Stimmung 5 Gesichter (2/4/5/7/9) + „eigene“ (Freitext) + Regler 1–10, Motto, **bis 5 Ereignisse**, je optional Lebensbereich als Auswahlfeld direkt am Ereignis (Variante A); 4.13 **Jahresband-SVG** (Kurve mit Lücken, Mottos, farbige Ereignis-Punkte mit Tooltip, Reise-Pins) | Sortier-Schritt (Variante B), Fotos, Idee A |
| **Kap. 5 Dankbarkeit** | 5.1 Kacheln (Miniaturen vorhandener Grafiken; Klick springt ins Kapitel; leere Kacheln entfallen); 5.2 Status je Erwartung (4 Optionen), Nachtragen möglich, „ungeplant“ per Mehrfachauswahl aus Ereignissen + eigene; Darstellung **3 Spalten als HTML-Listen** (ohne Verbindungslinien); 5.3 Auswahl gruppiert nach Herkunft + eigene, bis 5, je „weil …“; Mosaik als farbige Kachel-Grid; 5.4 Überraschung (Freitext) + Abschlusskarte (Mosaik + Zitat + Name/Jahr) | Kacheln vergrößern, Verbindungslinien, Idee B |
| **Kap. 6 Wünsche 2027** | Ein Bildschirm: „Was wünschst du dir für 2027?“ bis 3 Wünsche (Freitext); erscheint auf der Abschlusskarte und im PDF | Bereichszuordnung, Wunschwerte, Vorbelegung 2027 |
| **Deployment** | GitHub Pages via Actions (pytest → deploy `app/`), HTTPS, `.gitignore`, `SECURITY.md`, `docs/deployment.md` | Eigene Domain |

**Datenquellen (statisch, im Repo, mit Quelle/Lizenz; Freigabe SEC):** Destatis-Sterbetafel 2023/2025 (b01/b02) · Ländergrenzen Natural Earth (Public Domain, 1:50m oder 1:110m, auf Europa beschnitten, vereinfacht) · Ortsliste GeoNames (CC BY 4.0), Vorschlag: alle Orte DE/AT/CH ≥ 15.000 Einwohner + europäische Orte ≥ 100.000 + Hauptstädte der Welt; Budget gesamt < 2 MB.

## Definition of Done (für das gesamte Release)
- Alle Bildschirme aus der Tabelle sind umgesetzt, die Texte stammen aus konzept_kapitel.md bzw. psychologie-1.
- Alles ist optional; fehlende Werte erscheinen als Lücke, nicht als 0.
- Durchklick-Test mit Playwright (Start → Kap. 1–6 → Export/Import → PDF-Ansicht) ist grün in Chromium und Firefox; WebKit-Rauchtest.
- pytest für reine Python-Logik (Lebenszeit mit Kontrollwerten, Lebensrad, Jahresband, Netzwerk-Layout, Mosaik, Import-Validierung).
- Netzwerk-Log: nur eigene Origin. Keine CSP-Verstöße in der Konsole.
- Reviews bestanden (unten), Abnahme durch die Auftraggeberin am Laptop.

## Beteiligte und Aufträge
| Agent | Auftrag |
|---|---|
| Coding | `docs/auftraege/coding-1.md` (verbindliche Feature-Quelle) |
| Security & IT | `docs/auftraege/security-1.md` |
| UX | `docs/auftraege/ux-1.md` |
| Psychologie | `docs/auftraege/psychologie-1.md` |

## Risiken
| Risiko | Gegenmaßnahme |
|---|---|
| Umfang (6 Kapitel) verzögert den Test | Strikt Minimalform; Reihenfolge in coding-1.md; Kapitel einzeln mergen und lauffähig halten |
| Pyodide braucht `'unsafe-eval'` oder lädt zu langsam | Spike zuerst; bei Problem Entscheidung PMO + Auftraggeberin, bevor weitergebaut wird |
| Karten-/Ortsdaten: Lizenz, Größe | SEC prüft vor Einbau; Budget < 2 MB; Freitext-Rückfall |
| Namen Dritter (Kap. 3) in lesbarem Export | Hinweis im Export-Dialog; Anonym-Schalter für Plot/PDF |
| Netzwerkplot bei vielen Personen unlesbar | Kürzel, Distanzfilter; Grenze testen (z. B. 100 Personen) |
| Gesamtdauer > 75 Min | Laut Auftraggeberin zunächst egal; im Test messen |
| Safari/ITP löscht Daten nach 7 Tagen | Backup-Hinweis |

## Reviews vor Freigabe
| Review | Wer | Kern |
|---|---|---|
| Security | Security & IT | CSP, Fremd-Requests, Krypto, Escaping, Export-Dialog, Datenlizenzen, Workflow-Rechte, keine Daten im Repo |
| UX | UX | Start < 1 Min ohne Erklärung, Textmenge, Leiste, Passphrase-Dialog, Netzwerk-/Jahresband-Lesbarkeit, Druckansicht, Tastatur, Kontraste (Laptop) |
| Inhalt | Psychologie | alle sichtbaren Texte, Rahmungen, Hilfsangebote |
| Abnahme | Auftraggeberin | selbst durchklicken |

Blocker (kritisch/hoch) vor Go-live beheben, Rest → Backlog.

## Release 2+ (Ausbau, Reihenfolge offen)
Mobil-Unterstützung (inkl. mobile Distanz-Eingabe Kap. 3) · Weltkarte/Zoom · Netzwerk-Zoom · Sortier-Schritt Kap. 4 · Kurz-/Langvariante · Wunschwerte 2027 im Lebensrad und Kap. 6 vertieft · Ideen A/B/C · Passphrase ändern · Markdown-Export · Fotos · eigene Domain.

---

## Datenmodell – ENTWURF zur Abstimmung mit Coding (und Security)

> **Status: Entwurf, wird mit Coding im Spike final abgestimmt.** Coding prüft auf Umsetzbarkeit, Security auf Datensparsamkeit. Feldnamen sind englisch und in snake_case, Inhalte deutsch. Die Struktur ist so angelegt, dass Kap. 3–5 und Folgejahre **ohne Bruch** ergänzt werden können. Im MVP werden alle Teile befüllt, außer den als „später“ markierten Feldern (`null` lassen).

### Prinzipien
1. **Ein verschlüsseltes Dokument** pro Gerät bzw. Nutzer. Gespeichert wird nur der Umschlag. Klartext existiert nur im Speicher.
2. **Stabile IDs** (z. B. `crypto.randomUUID()`) für alle Listeneinträge (Bereiche, Erwartungen, Orte, Personen, Kreise, Ereignisse, Dankbarkeit). Querverweise laufen nur über IDs.
3. **Nichts geht verloren:** Abwählen bzw. Ausblenden setzt `active: false`, statt Daten zu löschen (Anforderung aus Kap. 2).
4. **Jahr generisch:** Jahresbezogene Daten liegen unter `years["2026"]`, Personenstammdaten (Profil) oben. Das ermöglicht Zeitkapsel und Jahresvergleich (Idee C) ohne Migration.
5. **Optional überall:** Fehlende Werte sind `null` oder fehlen ganz, nie 0 als Ersatz.
6. **Schema-Version** und Migrationsfunktion ab Tag 1.

### Speicher-Umschlag (verschlüsselt, so in localStorage bzw. IndexedDB und im Backup)
```json
{
  "format": "reflexion-2026",
  "v": 1,
  "kdf": "PBKDF2-SHA256",
  "iter": 600000,
  "salt": "<base64, 16 B>",
  "iv": "<base64, 12 B>",
  "ct": "<base64, AES-GCM-256 Ciphertext des Klartext-Dokuments>"
}
```

### Klartext-Dokument (nur im Speicher)
```jsonc
{
  "schema": 1,
  "created_at": "2026-12-20T10:00:00Z",
  "updated_at": "2026-12-20T10:42:00Z",

  "ui": {
    "current": {"chapter": "ich_ort", "step": "erwartungen"},
    "chapters": {"ich_ort": "begonnen", "lebensbereiche": "offen",
                 "menschen": "offen", "monate": "offen", "dankbarkeit": "offen",
                 "wuensche_2027": "offen"},
    "variant": null                         // später: "kurz" | "lang" (X1)
  },

  "settings": {
    "lifetime_show_remaining": true,        // Option "nur gelebte Zeit"
    "lifetime_table": "auto",               // "auto" | "female" | "male" | "mean"
    "pdf_include_birth_date": false,
    "people_display": "initials"            // Kap. 3: "initials" | "names" | "anonymous"
  },

  "profile": {                              // Kap. 1, jahresunabhängig
    "name": null,                           // optional
    "birth_date": "1990-05-17",             // ISO-Datum
    "gender": "female",                     // female | male | diverse | not_specified
    "residence_place_id": "p-…",            // Verweis auf places[]
    "home_place_ids": ["p-…"]               // Heimat, mehrere möglich
  },

  "places": [                               // Wohnort, Heimat, Reiseorte; aus mitgelieferter Ortsliste oder Freitext (dann ohne Koordinaten)
    {
      "id": "p-…",
      "label": "Leipzig",                   // Freitext
      "country_code": null,                 // "DE" (ISO 3166-1)
      "lat": null, "lon": null,             // aus der mitgelieferten Ortsliste
      "geo_ref": null                       // z. B. GeoNames-ID
    }
  ],

  "life_areas": [                           // Kap. 2, jahresunabhängige Definition
    {"id": "gesundheit", "label": "Gesundheit & Körper", "source": "preset",
     "active": true, "order": 1, "color": 0},
    {"id": "la-…", "label": "Chor", "source": "custom",
     "active": false, "order": 9, "color": 8}   // abgewählt, Daten bleiben
  ],

  "years": {
    "2026": {
      "expectations": [                     // Kap. 1; Status in Kap. 5
        {"id": "e-…", "text": "Mehr Ruhe", "kind": "hope", "outcome": null}
        // kind: null | "hope" | "fear" | "plan"  (Hoffnung / Befürchtung / Vorhaben)
        // outcome: null | "eingetreten" | "teilweise" | "nicht_eingetreten" | "anders"
      ],

      "life_wheel": {                       // Kap. 2
        "gesundheit": {"score": 7, "note": null, "target_next_year": null}   // note = „Was hat diesen Wert geprägt?“   // target_next_year: später
      },

      "lifetime": {                         // Opt-in-Status; Rechenwerte nicht speichern (abgeleitet)
        "shown": true,
        "life_table_source": "Destatis Sterbetafel 2023/2025"   // Stand, mit dem gerechnet wurde
      },

      "place_visits": [                     // Kap. 1: Orte mit Datum, Bezug zu places[]
        {"id": "v-…", "place_id": "p-…", "kind": "trip",       // residence | home | trip | favorite
         "date_from": "2026-07-03", "date_to": "2026-07-10", "note": null}
      ],

      "months": {                           // Kap. 4, Schlüssel "01" … "12"
        "03": {
          "mood": {"face": 4, "custom_label": null, "value": 7},  // face 1–5 | 6 = eigene; value 1–10
          "motto": "Neuanfang",
          "events": [
            {"id": "ev-…", "text": "Umzug", "life_area_id": "zuhause", "unplanned": false}
          ]
        }
      },

      "circles": [                          // Kap. 3
        {"id": "c-…", "label": "Uni-Freunde", "life_area_id": "familie_freunde", "order": 1}
      ],
      "people": [                           // Kap. 3 – Namen Dritter: besonders schützenswert
        {"id": "pe-…", "name": "Anna", "initials": "A",
         "main_circle_id": "c-…", "tag_circle_ids": ["c-…"],
         "inner_circle": true,
         "status": "contact_2026",          // contact_2026 | new_2026 | no_contact_2026 | deceased (nur auf Wunsch)
         "distance": 3}                     // Zahl 0–10 (Runde 6); Band wird abgeleitet: ≤2 | 2–4 | 4–6 | 6–8 | 8–10
      ],
      "people_reflection": {"noticed": null, "closer_to": [], "more_distance": [], "more_distance_text": null},  // Kap. 3

      "gratitude": [                        // Kap. 5; Herkunft = Kategorie
        {"id": "g-…", "source": {"type": "event", "id": "ev-…"},   // event | person | place | life_area | custom
         "text": null, "because": "…"}
      ],
      "favorite_place": {"place_id": null, "why": null},   // Kap. 1 Lieblingsort
      "unplanned_custom": [],               // Kap. 5.2: eigene „ungeplant“-Einträge
      "surprise": null,                     // Kap. 5, Freitext

      "wishes_next_year": [                 // (Kap. 6 „Was wünsche ich mir für 2027?“)
        {"id": "w-…", "text": "Mehr Zeit draußen", "life_area_id": null}  // life_area_id: später
      ]
      // 2027: wishes_next_year aus "2026" können als years["2027"].expectations vorbelegt werden (K6.3);
      // Wunschwerte je Bereich liegen in life_wheel[...].target_next_year (K6.2)
    }
  }
}
```

### Hinweise für Coding (zur Diskussion)
- **Abgeleitete Werte nicht speichern** (Lebenserwartung, Wochen, Statistiken). Sie werden aus Rohdaten und der mitgelieferten Tafel berechnet. So bleiben die Daten sparsam und Korrekturen an der Tafel wirken rückwirkend.
- **Python-Seite:** Die Daten werden als dict über die JS-Brücke übergeben. Die reine Logik (Lebenszeit, Lebensrad-SVG, Bericht) liegt ohne Browser-Abhängigkeit in `app/py/reflexion/` und wird mit pytest getestet.
- **Validierung beim Import:** `format`, `v` und `schema` prüfen, unbekannte Felder tolerieren, fehlende Felder mit Standardwerten füllen. Freitext-Längen begrenzen (z. B. 500 Zeichen, Motto 40).
- **Offene Punkte für die Abstimmung:** (a) `life_areas` jahresunabhängig oder pro Jahr? (Entwurf: Definition global, Bewertungen pro Jahr.) (b) Personen global statt pro Jahr (für einen Jahresvergleich)? (c) localStorage (Limit ca. 5 MB, für Fotos später zu klein) oder gleich IndexedDB? (d) Ist ein lesbares JSON-Backup das gleiche Dokument ohne Umschlag?
- **Alter Fragenkatalog** `content/questions.json` ist fachlich überholt und wird für Release 1 **nicht** verwendet. Texte und Vorschlagslisten liefert Psychologie neu (Format mit Coding abstimmen, z. B. `content/kapitel.json`).

- **Ergänzung MVP:** `export_choice` wird nicht gespeichert, sondern beim Export abgefragt (lesbar/verschlüsselt). `settings.people_display` gilt ab MVP (`initials` als Standard, `anonymous` per Schalter). Ereignisse tragen `life_area_id` direkt (Variante A).
