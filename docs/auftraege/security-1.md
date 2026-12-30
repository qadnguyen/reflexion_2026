# Auftrag Security-1: Vorgaben, Doku, Datenquellen, Review Release 1

_Von: PMO · 2026-12-19 · Scope: `docs/releases/release-1.md` (MVP, Kapitel 1–6, Laptop zuerst)_

| # | Aufgabe | Ergebnis | Benötigt von Coding bis |
|---|---|---|---|
| 1 | Spike begleiten: Pyodide-Version/Hashes freigeben, CSP (ohne `'unsafe-eval'`) im Browser verifizieren, Clickjacking-Restrisiko bewerten | Freigabe in `docs/security.md` | Schritt 0 |
| 2 | Krypto- und Speichervorgaben final (Parameter, Mindestlänge Passphrase, localStorage vs. IndexedDB, Umschlag) | Abschnitt in `docs/security.md` | Schritt 2 |
| 3 | **Export-Dialog** (lesbar/verschlüsselt): Inhalt des Hinweises (verlässt die App, Downloads, Cloud-Sync, Namen Dritter aus Kap. 3) – Wortlaut mit UX/PSY abstimmen | Vorgabe | Schritt 3 |
| 4 | **Lizenzprüfung Destatis** Sterbetafel 2023/2025 (vermutlich dl-de/by-2-0), Pflicht-Quellenangabe | Freigabe + Quellentext | Schritt 4 |
| 5 | **Kartendaten + Ortsliste:** Natural Earth (Länder, Europa-Ausschnitt) und GeoNames-Auszug (Vorschlag in release-1.md) prüfen: Lizenz/Attribution, Größe (< 2 MB), Bezug nur zur Build-Zeit, kein Laufzeit-Abruf | Freigabe + Build-Vorgabe (Skript/Hashes) | Schritt 9 |
| 6 | Datenschutz Kap. 3 (Namen Dritter): Anonym-Schalter, Export-Hinweis, keine Namen in Logs/Titeln | Vorgabe | Schritt 10 |
| 7 | `docs/deployment.md` (GitHub-Account absichern, Repo, Pages via Actions, Schritt für Schritt für die Auftraggeberin), `.github/workflows/pages.yml`, `.gitignore`, `SECURITY.md` | Dateien | Schritt 12 |
| 8 | **Security-Review Release 1** (Checkliste: CSP, Netzwerk-Log, Krypto-Tests, Escaping, Export, Lizenzen, Workflow-Rechte, keine Daten/Secrets im Repo) | Review-Abschnitt R1 in `docs/security.md`, Freigabe ja/nein | vor Go-live |

Status bitte in `docs/status/security.md`. Blocker sofort an PMO.
