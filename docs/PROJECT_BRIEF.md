# Reflexion 2026 – Projekt-Briefing (gemeinsame Grundlage für alle Agenten)

## Ziel
Eine interaktive Webseite für die persönliche **Jahresabschluss- und Dankbarkeitsreflexion 2026**.
Nutzende beantworten geführte Fragen/Fragebögen und erhalten Dashboards & Grafiken als Auswertung.
Sprache der Oberfläche: **Deutsch** (Du-Form, warm, nicht kitschig).

## Harte Anforderungen
1. **Online abrufbar** – Hosting als statische Seite über **GitHub Pages** (Deployment via GitHub Actions).
2. **Daten bleiben auf dem Gerät** – keine Server-Speicherung, kein Tracking, keine Analytics, keine Cookies.
   Speicherung im Browser (localStorage/IndexedDB), optional **mit Passphrase verschlüsselt** (WebCrypto AES-GCM, Schlüssel per PBKDF2/≥ 600k Iterationen).
3. **Export** – PDF (druckoptimierte Berichtsseite → „Als PDF speichern“), zusätzlich JSON-Export/-Import (Backup, Gerätewechsel) und Markdown-Export. „Alle Daten löschen“-Knopf.
4. **Python wo möglich** – Python läuft **im Browser via PyScript/Pyodide**. Damit ist Python das „Backend“ (Auswertung, Diagramme, Berichtserzeugung), ohne dass Daten das Gerät verlassen.
5. Interaktiv: Fragen, Fragebögen (Skalen, Auswahl, Freitext, Listen), Dashboards, Grafiken.

## Architektur-Entscheidung
```
reflexion_2026/
├── app/                      # wird 1:1 auf GitHub Pages veröffentlicht
│   ├── index.html            # Einstieg, Navigation, CSP-Meta-Tag
│   ├── css/                  # eigenes CSS inkl. print.css
│   ├── js/                   # nur dünne Brücke: storage/crypto (WebCrypto), falls nötig
│   ├── py/reflexion/         # Python-Paket (reine Logik, ohne Browser-Abhängigkeit)
│   │   ├── questions.py      # Laden/Validieren des Fragenkatalogs
│   │   ├── analytics.py      # Kennzahlen, Aggregationen
│   │   ├── charts.py         # Diagramme als SVG-Strings (keine externen Libs)
│   │   └── report.py         # Bericht (HTML für Druck/PDF, Markdown)
│   ├── py/main.py            # PyScript-Glue: DOM, Events, Storage-Aufrufe
│   ├── pyscript.toml         # PyScript-Konfiguration (Dateien mappen)
│   └── content/questions.json
├── content/questions.json    # Quelle (Psychologie-Agent) → wird nach app/content kopiert
├── tests/                    # pytest für app/py/reflexion (läuft lokal mit CPython)
├── docs/                     # Methoden, Security, UX-Review, Deployment
├── serve.py                  # lokaler Dev-Server (nur 127.0.0.1)
└── .github/workflows/pages.yml
```
- Diagramme werden **in Python als SVG** erzeugt (kein Plotly/matplotlib nötig → schnell, offline, barrierearm, druckbar).
- PyScript/Pyodide in **fest gepinnter Version**; keine weiteren Drittanbieter-Skripte, keine Webfonts von CDNs.
- Strikte **Content-Security-Policy** per `<meta>`; kein `innerHTML` mit Nutzereingaben ohne Escaping.

## Datenformat Fragenkatalog (`content/questions.json`)
```json
{
  "version": 1,
  "year": 2026,
  "life_areas": [{"id": "gesundheit", "label": "Gesundheit & Körper"}],
  "modules": [
    {
      "id": "rueckblick",
      "title": "Rückblick",
      "intro": "Kurze Einleitung …",
      "method": "Kurzbeschreibung der Methode + Quelle",
      "estimated_minutes": 10,
      "questions": [
        {
          "id": "rueckblick_highlights",
          "type": "list | text | longtext | scale | choice | multichoice",
          "prompt": "Frage",
          "help": "optionale Hilfestellung",
          "optional": true,
          "max_items": 3,
          "scale": {"min": 1, "max": 10, "min_label": "…", "max_label": "…"},
          "options": [{"id": "x", "label": "…"}],
          "life_area": "gesundheit",
          "dashboard": "optional: Kennung, wie die Antwort ausgewertet wird (z. B. life_wheel, gratitude_count, mood)"
        }
      ]
    }
  ]
}
```

## Datenformat Antworten (lokal gespeichert)
```json
{"schema": 1, "year": 2026, "updated_at": "ISO-8601",
 "answers": {"<question_id>": "<str | int | list[str]>"}}
```

## Agenten-Rollen
| Agent | Liefert |
|---|---|
| Psychologie | `docs/methoden.md`, `content/questions.json` |
| Coding | `app/`, `tests/`, `serve.py`, Workflow |
| UX | `docs/ux_review.md` (Bewertung + priorisierte Verbesserungen) |
| Security & IT | `docs/security.md`, `docs/deployment.md` (GitHub-Setup Schritt für Schritt) |
