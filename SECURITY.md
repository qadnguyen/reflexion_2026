# Sicherheitsrichtlinie

## Grundprinzip
Reflexion 2026 ist eine rein statische Webseite. Alle Antworten bleiben **verschlüsselt im Browser des eigenen Geräts**
(AES-GCM-256, Schlüssel per PBKDF2-SHA256 mit 600.000 Iterationen aus deiner Passphrase).
Es gibt keinen Server, keine Konten, kein Tracking, keine Cookies und keine Anfragen an fremde Server.
Python läuft lokal im Browser über ein selbst gehostetes, gepinntes und sha256-geprüftes Pyodide.

Details: [docs/security.md](docs/security.md)

## Unterstützte Version
Unterstützt wird nur die aktuell auf GitHub Pages veröffentlichte Version (Branch `main`).

## Sicherheitslücke melden
Bitte **kein öffentliches Issue** anlegen. Nutze stattdessen
**GitHub → Reiter „Security“ → „Report a vulnerability“** (Private Vulnerability Reporting).
Schicke **keine echten Reflexionsdaten** mit, auch keine Backups. Ein konstruiertes Beispiel genügt.

Wir melden uns nach bestem Bemühen. Es handelt sich um ein privates Projekt ohne garantierte Reaktionszeit.

## Bekannte Grenzen
- Eine vergessene Passphrase lässt sich nicht wiederherstellen. Die Daten sind dann verloren.
- Wer dein entsperrtes Gerät oder deinen Browser kontrolliert (Schadsoftware, bösartige Browser-Erweiterung),
  kann mitlesen. Dagegen hilft keine Web-App.
- GitHub Pages erlaubt keine eigenen HTTP-Header. Die Content-Security-Policy wird deshalb per `<meta>` gesetzt,
  und `frame-ancestors` (Schutz gegen Einbetten) ist darüber nicht möglich.
