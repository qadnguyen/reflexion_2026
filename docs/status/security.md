# Status – Data Security & IT Consultant Agent

**Stand:** 2026-12-21, Release-1-Review abgeschlossen (`docs/security_review_r1.md`): **Freigabe JA mit 3 Auflagen**. Auftrag `docs/auftraege/security-1.md`. Die Ziele laut `docs/ZIELE.md` sind abgestimmt.

## Erledigt
| # (Auftrag) | Ergebnis |
|---|---|
| 1 Spike | **Freigegeben.** Pyodide 314.0.8 selbst gehostet läuft unter der strikten CSP ohne `'unsafe-eval'` in Chromium. Getestet von Security und Coding unabhängig: 0 CSP-Verstöße, nur eigene Origin, PBKDF2 600k ≈ 0,2 s. Die Hashes der 5 Kerndateien hat Security aus dem npm-Tarball nachgerechnet, sie sind identisch mit `scripts/fetch_pyodide.py`. Clickjacking-Restrisiko bewertet (`security.md` §3.2) |
| 2 Krypto/Speicher | `security.md` §3.5/§3.6: localStorage hinter Abstraktion, AES-GCM-256, PBKDF2-SHA256 600k, Salt 16 B pro Dokument, IV 12 B pro Speichern, AAD, Passphrase ≥ 10 Zeichen |
| 3 Export-Dialog | Texte in `app/content/texte.json` geprüft. `export.hint` und `gate.create.hint` präzisiert (Cloud-Sync, Passwortmanager, „nirgends gespeichert“, Mindestlänge **{min} = 10**, passend zu `MIN_PASSPHRASE` in bridge.js) |
| 4 Destatis | **Freigegeben.** Laut xlsx: „Vervielfältigung und Verbreitung, auch auszugsweise, mit Quellenangabe gestattet“, © Destatis 2026. dl-de/by-2-0 gilt formal für GENESIS. Attributionstext in §4 |
| 5 Karte/Orte | **Freigegeben** und an Coding übermittelt. Natural Earth v5.1.2 (sha256-Pins), GeoNames cities15000 + alternateNamesV2 (de), Build nur lokal, gemessen ca. 92 KB Orte + ≤ 320 KB Umrisse (§5) |
| 6 Kap. 3 Namen Dritter | Vorgaben in §3.10 |
| 7 Dateien | `docs/security.md`, `docs/deployment.md`, `.github/workflows/pages.yml`, `.github/dependabot.yml`, `.gitignore`, `SECURITY.md` |

## Entscheidungen (mit Coding abgestimmt)
- `app/vendor/pyodide/` wird **committet**. Das CI prüft nur per `python3 scripts/fetch_pyodide.py --check`. Es gibt kein zweites Skript.
- Workflow:
  - pytest auf **Python 3.14** (wie Pyodide statt 3.12)
  - Actions auf Commit-SHA gepinnt: checkout v7.0.1, setup-python v7.1.0, configure-pages v6.0.0, upload-pages-artifact v5.0.1, deploy-pages v5.0.1
  - Deploy nur von `main`, nie aus PRs
  - Sicherheits-Checks: CSP-Parser, keine Fremd-URLs, keine Nutzerdaten. Lokal gegen den aktuellen Stand von `app/` grün, Negativtest schlägt erwartungsgemäß an
- Geodaten-Skript `scripts/build_geodata.py` schreibt Coding.

## Offen / Hinweise
- Der Branch ist jetzt `main` (Koordination). `deployment.md` §4 ist angepasst.
- Firefox und Safari sind noch nicht getestet (CSP, Pyodide, Download per blob-URL). Das gehört zum Review.
- DPF-Listung von GitHub nicht verifiziert (Hinweis in §6).
- `security.md` wurde zwischenzeitlich extern bearbeitet. Meine Abschnitte sind noch vorhanden.

## Review R1 (2026-12-21)
- Befunde I-1 (Import kaputter Dokumente bzw. halb geladener Start) und I-2 (`clearAll` löschte fremde Daten derselben Origin) sind **behoben** und durch Tests abgesichert. 120 Tests grün.
- Auflagen:
  - A1: Datenschutzhinweis umgesetzt (Coding). Offen ist nur der Kontaktweg (TODO-TEXT), den die Auftraggeberin festlegt
  - A2: GitHub-Account und Repo absichern (Auftraggeberin)
  - A3: Safari-Test vor Weitergabe an Apple-Nutzende
- Empfehlungen E1–E5 für R2, an Coding übermittelt.

## Nächste Schritte
1. Auflagen A1–A3 nachprüfen, wenn sie gemeldet werden.
2. Vor dem ersten Push: kurzer Blick auf `git status` (keine Daten oder Secrets).
