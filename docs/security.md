# Sicherheits- und Datenschutzkonzept – Reflexion 2026

_Autor: Data Security & IT Consultant Agent · Stand: 2026-12-19 · verbindliche Grundlage: `docs/ZIELE.md`_

> **Kurzfassung:** Die App ist eine statische Seite auf GitHub Pages. Python läuft im Browser über ein **selbst gehostetes Pyodide** mit einer kleinen JS-Brücke.
> Alle Antworten liegen **nur verschlüsselt** im Browser des eigenen Geräts. Es gibt keinen Server, kein Tracking und keine Fremd-Anfragen.
> Für die Datensicherheit am wichtigsten sind (1) eine **starke Passphrase**, (2) ein **gut gesicherter GitHub-Account**, weil darüber der Code ausgeliefert wird, und (3) ein **sorgsamer Umgang mit Export-Dateien**.

---

## 1. Schutzziele und Bedrohungsmodell

**Schützenswert:** Reflexionstexte, Geburtsdatum, Wohnort und Heimat, Reiseorte, Namen Dritter (Kap. 3), Stimmungen.
**Schutzziele:** Vertraulichkeit vor allem anderen, danach Integrität und Verfügbarkeit. Verfügbarkeit bedeutet hier: keine Datenverluste durch Bedienfehler, und Backups sind möglich.

| # | Bedrohung | Was kann passieren | Gegenmaßnahme | Restrisiko |
|---|---|---|---|---|
| B1 | **Geteiltes Gerät / Browserprofil** | Andere öffnen die Seite und lesen mit | Pflicht-Verschlüsselung. Der Schlüssel liegt nur im Arbeitsspeicher, nach einem Reload ist die Passphrase nötig. Ein „Sperren“-Knopf, optional Auto-Sperre bei Inaktivität | Gering, solange die Seite nicht entsperrt offen bleibt |
| B2 | **Browser-Erweiterungen** | Erweiterungen mit Zugriff auf „alle Websites“ lesen das DOM, also den Klartext im entsperrten Zustand | Nicht technisch lösbar. Empfehlung: ein eigenes Browserprofil ohne Erweiterungen oder ein privates Fenster (dann aber Backup nötig, siehe B7) | **Mittel**, wird dokumentiert |
| B3 | **XSS** (eingeschleustes Skript, z. B. über einen Freitext oder eine präparierte Import-Datei) | Das Skript liest die entschlüsselten Daten oder sendet sie weg | Strikte CSP (§3.1), kein Inline-JS, Escaping aller Nutzertexte (§3.4), Import-Validierung, `connect-src 'self'` | Gering |
| B4 | **Kompromittiertes CDN** | Manipuliertes Pyodide liest Daten mit | **Kein CDN.** Pyodide liegt gepinnt und sha256-geprüft im Repo, die CSP erlaubt nur `'self'` | Sehr gering |
| B5 | **Supply Chain** (Pyodide-Release, GitHub Actions, pip) | Schadcode im Build oder in der Laufzeit | Pyodide-Version gepinnt mit Archiv- und Datei-Hash (`scripts/fetch_pyodide.py --check` im CI). Actions auf Commit-SHA gepinnt, Dependabot aktiv. Kein npm, keine Python-Pakete im Browser (nur die Stdlib) | Gering |
| B6 | **GitHub-Account-Übernahme** | Angreifende pushen veränderten Code. Beim nächsten Besuch läuft er mit voller Berechtigung und kann nach der Entsperrung Daten abgreifen. Das ist der **größte Hebel** dieser Architektur | Passkey bzw. 2FA, Branch Protection, kein Personal Access Token ohne Ablaufdatum, Benachrichtigungen bei neuen Anmeldungen (siehe `deployment.md` §2) | Mittel → mit 2FA gering |
| B7 | **Verlust des Geräts / Datenverlust** | Diebstahl: Angreifende haben nur Chiffrat. Defekt, Browser-Reset oder Safari-ITP (löscht Website-Daten nach 7 Tagen ohne Nutzung): **die Daten sind weg** | Starke Passphrase und Geräte-Verschlüsselung (BitLocker/FileVault). `navigator.storage.persist()` anfragen. Regelmäßig an einen Backup-Export erinnern | Datenverlust ohne Backup: real, wird kommuniziert |
| B8 | **Cloud-Sync des Browsers / OS-Backups** | Chrome/Firefox-Sync überträgt **kein** localStorage, wohl aber den Verlauf. Die URL enthält keine Daten, also unkritisch. Export-Dateien im Downloads-Ordner können per OneDrive/iCloud in die Cloud wandern | Gespeichert wird nur Chiffrat. Lesbarer Export nur mit Warnhinweis, verschlüsselter Export empfohlen | Lesbarer Export = bewusstes Risiko der Nutzerin |
| B9 | **Clickjacking** (Seite in fremdem iframe) | Nutzende werden zu Klicks verleitet, z. B. „Alle Daten löschen“ oder „Export“ | `frame-ancestors` geht per meta nicht (§3.2). Deshalb JS-Frame-Schutz und Bestätigungsdialoge für destruktive Aktionen | Gering |
| B10 | **Schwache Passphrase + kopierter Speicher** | Offline-Raten der Passphrase aus dem Chiffrat | PBKDF2 mit 600k Iterationen bremst das Raten. Empfehlung: Passphrase aus 4–5 zufälligen Wörtern, Mindestlänge 10 Zeichen, Stärke-Hinweis | Hängt an der Passphrase |

**Außerhalb des Schutzbereichs:** Schadsoftware auf dem Gerät, Keylogger, kompromittiertes Betriebssystem. Dagegen hilft keine Web-App.

---

## 2. Bewertung der Architektur

| Variante | Wo liegen die Daten? | Wer kann theoretisch mitlesen? | Bewertung |
|---|---|---|---|
| **Statisch + Pyodide im Browser (gewählt)** | Nur auf dem Gerät, verschlüsselt | Niemand außer dem Gerät selbst. GitHub sieht nur IP und Abruf der Dateien | ✅ **Empfohlen** |
| Streamlit Community Cloud | Antworten laufen über den Streamlit-Server (Snowflake, USA) | Betreiber, Logs, Fehlerberichte | ❌ Daten verlassen das Gerät; App standardmäßig öffentlich, Schlafmodus |
| Eigener FastAPI-Server | Auf einem eigenen Server, der Klartext verarbeitet | Hoster, Admin, jeder erfolgreiche Angreifer des Servers | ❌ Großer Betriebsaufwand (Patches, TLS, Backups, AV-Vertrag) |
| Hugging Face Spaces | Server von Hugging Face (USA) | Betreiber, Logs; Spaces im Free-Tier öffentlich | ❌ wie Streamlit |

**Warum ein Server-Backend den Datenschutz hier verschlechtert:** Sobald Antworten an einen Server gehen, entsteht dort eine **zweite Kopie der intimsten Daten**. Server-Logs, Fehlerberichte, Backups und Admins kommen als Mitlesende hinzu, und ein Einbruch beim Hoster trifft alle Nutzenden auf einmal. Juristisch würde die Auftraggeberin damit zur **Verantwortlichen nach DSGVO** für fremde, teils sensible Daten (Art. 9 möglich: Gesundheit, Stimmungen). Dann wären Verarbeitungsverzeichnis, AV-Vertrag und TOMs nötig.
Die lokale Architektur vermeidet all das, und Python bleibt trotzdem die Auswertungs-Engine. Der Preis: ca. 13,5 MB beim ersten Laden (danach Browser-Cache), keine geräteübergreifende Synchronisation (dafür gibt es Export/Import).

**Spike-Ergebnis (2026-12-19, Coding und Security unabhängig):** Pyodide 314.0.8, selbst gehostet, läuft in Chromium unter der CSP aus §3.1 **ohne `'unsafe-eval'`**. Es gab keine CSP-Verstöße, und alle Requests gingen an die eigene Origin. PBKDF2 mit 600k Iterationen dauerte auf dem Laptop ca. 0,2 s.
Firefox und Safari sind **noch nicht** geprüft (Teil des Security-Reviews). PyScript wurde verworfen, weil sein Code `Function(...)` nutzt (eigene Analyse von `@pyscript/core` 0.7.31) und deshalb `'unsafe-eval'` erzwingen würde.

---

## 3. Verbindliche Vorgaben für den Code

### 3.1 Content-Security-Policy (exakt, als erstes Element im `<head>` jeder HTML-Seite)
```html
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; worker-src 'self'; manifest-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'">
<meta name="referrer" content="no-referrer">
```
| Direktive | Warum |
|---|---|
| `default-src 'none'` | Alles verboten, was nicht ausdrücklich erlaubt ist |
| `script-src 'self' 'wasm-unsafe-eval'` | Nur eigene JS-Dateien. `'wasm-unsafe-eval'` erlaubt **nur** das Kompilieren von WebAssembly (Pyodide), **kein** JS-`eval`/`new Function`. **Verboten:** `'unsafe-eval'`, `'unsafe-inline'`, fremde Hosts |
| `style-src 'self'` | Nur eigene CSS-Dateien. **Kein** `<style>`-Block, **keine** `style="…"`-Attribute (auch nicht in SVG-Strings). Stattdessen CSS-Klassen oder SVG-Präsentationsattribute (`fill="…"`, `stroke="…"`). Setzen von `element.style.x = …` per JS ist erlaubt |
| `img-src 'self' data: blob:` | `data:`/`blob:` nur, falls SVG-Export als Bild oder PNG-Erzeugung nötig wird, **sonst aus der Liste streichen** |
| `connect-src 'self'` | `fetch` nur zur eigenen Origin (Pyodide-Dateien, JSON-Inhalte). Verhindert das Abfließen von Daten an fremde Server (auch bei XSS) |
| `worker-src 'self'` | Nur falls Pyodide später in einen Web Worker wandert (eigene Datei, **kein** `blob:`) |
| `font-src 'self'` | Nur eigene Schriftdateien, keine Google Fonts |
| `base-uri 'none'`, `form-action 'none'`, `object-src 'none'` | Härtung gegen Base-Tag-Injection, Formular-Exfiltration und Plugins |

Hinweise:
- Der Druck- und PDF-Weg über `window.print()` braucht nichts Zusätzliches.
- Downloads (Export) laufen über `URL.createObjectURL(blob)` + `<a download>`. Navigation und Download fallen nicht unter `img-src`, das funktioniert also. Im Review wird es in allen drei Browsern geprüft.
- `pyodide.loadPackage()` und `micropip` sind **nicht** zu verwenden, es gibt nur die Stdlib. Pyodide wird mit `indexURL` auf `./vendor/pyodide/` geladen.

### 3.2 Was GitHub Pages nicht kann
GitHub Pages erlaubt **keine eigenen HTTP-Header**. Deshalb:
- **CSP nur per `<meta>`**. Das genügt für alle Direktiven oben. **Nicht** per meta funktionieren `frame-ancestors`, `report-uri`/`report-to` und `sandbox`.
- **Kein `frame-ancestors` / `X-Frame-Options`**, die Seite kann also in fremde iframes eingebettet werden. Ausgleich:
  1. **Frame-Schutz:** `html { display: none }` als Standard in der CSS. JS zeigt die Seite nur, wenn `window.top === window.self`. Sonst erscheint ein Link „In eigenem Fenster öffnen“ (`target="_blank" rel="noopener"`).
  2. Destruktive Aktionen (Löschen, Import überschreibt) nur mit Bestätigungsdialog.
  Das Restrisiko ist gering, denn ein fremder Frame kann die verschlüsselten Daten nicht lesen.
- Kein `Permissions-Policy`-, `COOP`- oder `COEP`-Header. Deshalb kein `SharedArrayBuffer`: Pyodide im Hauptthread oder einfacher Worker ohne `SharedArrayBuffer`.
- HSTS: GitHub Pages erzwingt HTTPS auf `*.github.io`. Das Häkchen „Enforce HTTPS“ muss gesetzt sein, siehe `deployment.md`.
- **Wenn später echte Header nötig werden:** Cloudflare Pages oder Netlify erlauben eine `_headers`-Datei (dann auch `frame-ancestors 'none'`). Beide sind US-Anbieter. Die Entscheidung liegt bei der Auftraggeberin.

### 3.3 Keine externen Ressourcen
Keine Webfonts von CDNs (Systemschriften oder selbst gehostete Fonts mit Lizenz), keine Analytics, keine eingebetteten Karten-Kacheln (siehe §5), keine Social-Buttons, kein Favicon-Dienst. Der CI-Workflow prüft das per grep (`.github/workflows/pages.yml`).

### 3.4 Escaping von Nutzereingaben
- **JS:** Nutzertexte nur über `textContent`, `value` und `setAttribute` (nicht für `on*`/`href`/`src`) einsetzen. **Kein `innerHTML`, `insertAdjacentHTML` oder `outerHTML` mit Nutzertext.**
- **Python → HTML/SVG:** Jeder Nutzertext läuft durch `html.escape(text, quote=True)`. SVG wird **nur** im eigenen Python-Code erzeugt. Erst der fertige, escapte String darf per `innerHTML` in einen Container. Dafür gibt es eine zentrale Funktion, die das Review prüft.
- **Markdown-Export:** Nutzertext wird als Text ausgegeben. Wird Markdown später als HTML gerendert, muss vorher escaped werden.
- **Links aus Nutzereingaben** gibt es nicht. Falls doch nötig, nur `https:` zulassen.
- **Import (Backup):** Maximal 5 MB, `JSON.parse` in try/catch, Prüfung von `format`/`v`/`schema` und der Typen, Längenlimits (Freitext 500, Motto 40), unbekannte Felder verwerfen, keine Prototype-Pollution (`__proto__`-Schlüssel ignorieren). Die Daten gelten danach **weiter als unvertrauenswürdig** und werden genauso escaped.

### 3.5 Speicherort: localStorage (R1) hinter einer Abstraktion
| | localStorage | IndexedDB |
|---|---|---|
| Einfachheit | synchron, sehr einfach | asynchron, mehr Code |
| Größe | ca. 5 MB pro Origin (Text, Base64 +33 %) | viel mehr, auch Binärdaten |
| Sicherheit | gleich: same-origin, für XSS genauso lesbar → nur Chiffrat speichern | gleich |

**Entscheidung:** Für Release 1–3 **localStorage** mit genau einem Schlüssel (`reflexion2026.v1`) für den Umschlag. Der Zugriff läuft über ein kleines Modul `storage.js` (`load()`, `save(envelope)`, `wipe()`), damit später für Fotos auf IndexedDB umgestellt werden kann.
Zusätzlich beim ersten Speichern `navigator.storage.persist()` anfragen. Gespeichert wird **niemals Klartext**, auch kein Klartext-„Entwurf“ und kein Cache von Python-Ergebnissen.

**Achtung:** Alle Projekte unter `https://<user>.github.io/` teilen sich **dieselbe Origin** und damit denselben localStorage. Eine andere eigene Pages-Seite mit XSS-Lücke könnte also das Chiffrat lesen (nicht den Klartext). Deshalb gilt: Schlüsselnamen mit Präfix versehen und keine fremden Skripte auf anderen eigenen Pages-Projekten. Eine eigene (Sub-)Domain würde das sauber trennen (später).

### 3.6 Verschlüsselung (WebCrypto, Pflicht)
| Parameter | Vorgabe |
|---|---|
| Algorithmus | **AES-GCM, 256 Bit** (`crypto.subtle`) |
| KDF | **PBKDF2-HMAC-SHA256, 600.000 Iterationen** (Empfehlung des OWASP Password Storage Cheat Sheet), `iter` wird im Umschlag gespeichert, damit es später erhöht werden kann |
| Salt | 16 Byte aus `crypto.getRandomValues`. Wird beim Festlegen der Passphrase erzeugt, bleibt pro Dokument gleich, bei Passphrase-Wechsel neu |
| IV | 12 Byte, **bei jedem Speichern neu** zufällig. Ein IV darf mit demselben Schlüssel nie wiederverwendet werden |
| AAD | `"reflexion-2026|v1"` als `additionalData`, bindet das Chiffrat an Format und Version |
| Schlüssel | `extractable: false`, nur im JS-Speicher. Beim Sperren oder Reload wird er verworfen |
| Passphrase | **Wird nie gespeichert** (nicht in Storage, nicht im Python-Kontext, nicht in Logs). Das Eingabefeld wird nach dem Ableiten geleert. Beim Festlegen `autocomplete="new-password"`: Passwortmanager dürfen sie speichern, das ist ausdrücklich erlaubt und hilft gegen Vergessen |
| Passphrase-Regeln | Mindestens 10 Zeichen, Vorschlag „4–5 zufällige Wörter“, zweimal eingeben, keine Komplexitätsregeln |
| Falsche Passphrase | GCM-Entschlüsselung schlägt fehl → neutrale Meldung „Passphrase passt nicht“. Keine Sperre nötig (lokal), aber kurze Verzögerung ok |
| Umschlag | `{"format":"reflexion-2026","v":1,"kdf":"PBKDF2-SHA256","iter":600000,"salt":"…","iv":"…","ct":"…"}` (Base64) |

Pflichttext vor dem Start (Vorschlag):
> **Deine Passphrase schützt deine Antworten.** Sie wird nirgends gespeichert – auch nicht von uns. **Vergisst du sie, sind deine Daten unwiederbringlich verloren.** Notiere sie dir an einem sicheren Ort oder speichere sie in deinem Passwortmanager, und mach ab und zu ein Backup.

### 3.7 Export (Backup)
- **Verschlüsselt (Standard, vorausgewählt):** derselbe Umschlag wie im Speicher, Dateiname `reflexion-2026-backup-JJJJ-MM-TT.reflexion.json`. Zum Import braucht man dieselbe Passphrase.
- **Lesbar (JSON):** nur nach bewusster Auswahl, mit Hinweis:
  > Diese Datei ist **nicht verschlüsselt**. Jede Person und jedes Programm mit Zugriff auf deinen Downloads-Ordner oder deinen Cloud-Speicher kann sie lesen. Bewahre sie sicher auf und lösche sie, wenn du sie nicht mehr brauchst.
- **Wortlaut Export-Dialog (Vorschlag, mit UX/PSY abstimmen):**
  > **Backup speichern** – Die Datei verlässt den geschützten Bereich der App und landet z. B. in deinem Downloads-Ordner, der evtl. automatisch in eine Cloud (OneDrive, iCloud, Google Drive) synchronisiert wird.
  > ◉ **Verschlüsselt (empfohlen)** – nur mit deiner Passphrase lesbar.
  > ○ **Lesbar (JSON)** – jede Person mit Zugriff auf die Datei kann alles lesen, auch die Namen anderer Menschen, die du eingetragen hast.
- Das PDF über die Druckansicht ist ebenfalls lesbar. Das Geburtsdatum ist im PDF standardmäßig **aus** (`pdf_include_birth_date: false`).
- Regelmäßige Erinnerung (z. B. nach jedem abgeschlossenen Kapitel): „Backup speichern?“

### 3.8 Löschen
Der Knopf **„Alle Daten löschen“** fragt mit Bestätigung (Wort „LÖSCHEN“ eintippen oder zweistufiger Dialog) und dann:
1. entfernt alle App-Schlüssel (`reflexion2026.*`) aus localStorage (nicht `localStorage.clear()`, siehe gemeinsame Origin §3.5),
2. löscht eventuelle IndexedDB-Datenbanken und Cache-Storage-Einträge der App,
3. verwirft Schlüssel und Klartext im Speicher (Python-Objekte freigeben) und lädt die Seite neu.

Hinweis an die Nutzerin: Ein Browser kann physisches Überschreiben auf SSDs nicht garantieren. Weil aber **nur Chiffrat** gespeichert war, sind eventuelle Reste ohne Passphrase unlesbar (sogenanntes Crypto-Erase). Exportierte Dateien und PDFs muss man selbst löschen.
Vollständig: Browser → Einstellungen → Websitedaten für `<user>.github.io` löschen.

### 3.9 Pyodide-Updates
Pyodide liegt unter `app/vendor/pyodide/` (5 Kerndateien, ca. 13,5 MB, MPL-2.0, Hinweis in `NOTICE.txt`) und wird **committet**.
Update-Ablauf: `VERSION` und die Hashes in `scripts/fetch_pyodide.py` anpassen (Hashes aus dem GitHub-Release gegenprüfen), Skript laufen lassen, Tests und Browser-Test ausführen, dann committen. Das CI prüft die Hashes bei jedem Push (`--check`).
Die Hashes der Version 314.0.8 wurden von Security unabhängig aus dem npm-Paket `pyodide@314.0.8` nachgerechnet und sind identisch mit denen aus dem GitHub-Release-Archiv.

---

### 3.10 Namen Dritter (Kap. 3 Menschen)
- Namen anderer Menschen sind personenbezogene Daten Dritter. Sie werden nur verschlüsselt gespeichert und nie in `document.title`, URL/Hash, `console.*`, Dateinamen oder Fehlermeldungen verwendet.
- Ein **Anzeige-Schalter** (`settings.people_display`: `initials` als Standard, `names`, `anonymous`) gilt für Bildschirm, Netzwerkplot, PDF und Markdown. Im PDF und Export sind standardmäßig nur Initialen zu sehen.
- Der Export-Hinweis nennt ausdrücklich die Namen Dritter (§3.7). Hilfetext: „Du kannst auch Kürzel oder Spitznamen verwenden.“
- Statistiken über Personen bleiben beschreibend (Anzahl je Kreis bzw. Distanz) und enthalten keine Bewertung einzelner Personen.

## 4. Datenquellen und Lizenzen (Attribution in der App: Footer bzw. „Über“-Seite)

| Quelle | Lizenz (geprüft 2026-12-19) | Attributionstext |
|---|---|---|
| **Destatis – Statistischer Bericht Sterbetafeln 2023/2025** (Art.-Nr. 5126207257005, erschienen 07.07.2026) | In der xlsx-Datei selbst: „© Statistisches Bundesamt (Destatis), 2026 – Vervielfältigung und Verbreitung, auch auszugsweise, mit Quellenangabe gestattet.“ Die **Datenlizenz Deutschland – Namensnennung 2.0** gilt laut Destatis-Impressum ausdrücklich für GENESIS-Online (Tabelle 12621-0002). Beides erlaubt die Nutzung mit Quellenangabe | „Lebenserwartung: Statistisches Bundesamt (Destatis), Statistischer Bericht – Sterbetafeln 2023/2025, Tabellen 12613-b01/b02, © Statistisches Bundesamt (Destatis), 2026. Vervielfältigung und Verbreitung, auch auszugsweise, mit Quellenangabe gestattet. Eigene Berechnung (lineare Interpolation).“ |
| **Pyodide 314.0.8** | MPL-2.0 (enthält CPython, PSF-Lizenz) | „Python im Browser: Pyodide (MPL-2.0), pyodide.org“ |
| **Natural Earth** v5.1.2 (R1, Karte Europa) | Public Domain | „Kartengrundlage: Natural Earth (naturalearthdata.com), gemeinfrei.“ (Nennung freiwillig, aber fair) |
| **GeoNames** (R1, Ortsliste) | **CC BY 4.0** (laut `readme.txt` des Downloads) | „Ortsdaten: GeoNames (geonames.org), Lizenz CC BY 4.0 (creativecommons.org/licenses/by/4.0), gefiltert und gekürzt.“ |

Die Lizenztexte bzw. Links liegen als `app/content/LIZENZEN.md` oder auf einer Über-Seite. Die abgeleitete Destatis-Datei bekommt Quelle, Stand und Lizenzhinweis im Dateikopf.

---

## 5. Karte und Ortsliste ohne fremde Server (Release 1: statische Europa-SVG) – **freigegeben 2026-12-19**

**Warum keine Online-Karte:** Kacheln (OpenStreetMap, Google, Mapbox) und Geokodierung per Nominatim würden Wohnort und Reiseziele zusammen mit der IP an Dritte senden. Die CSP verbietet das ohnehin. **Zur Laufzeit gibt es nur `fetch` auf eigene Dateien.**

**Build-Vorgabe** (genau ein Skript `scripts/build_geodata.py`, Zuständigkeit Coding. Es läuft lokal zur Build-Zeit, nicht im CI. Rohdownloads werden nicht committet):

| Teil | Quelle | Pin | Verarbeitung | Größe (gemessen bzw. geschätzt) |
|---|---|---|---|---|
| Ländergrenzen Europa | Natural Earth `ne_50m_admin_0_countries.geojson`, Tag **v5.1.2** von `nvkelso/natural-earth-vector` (Public Domain) | sha256 `3e458fc036ad0a66411f2c1e6cac49c5d7bfb81cb1123bc513b22511a2b7fdeb` | `CONTINENT = Europe` + TUR/CYP, auf BBox lon −25…45 / lat 34…72 beschneiden, Koordinaten auf 2 Nachkommastellen, nur `ISO_A2_EH` und `NAME_DE` | ungeschnitten 0,32 MB, beschnitten weniger |
| (Fallback, gröber) | `ne_110m_admin_0_countries.geojson` v5.1.2 | sha256 `6866c877d39cba9c357620878839b336d569f8c662d3cfab4cb1dbe2d39c977f` | wie oben | ca. 32 KB |
| Ortsliste | GeoNames `cities15000.zip` + `countryInfo.txt` (CC BY 4.0) | Kein fester Pin möglich, GeoNames aktualisiert täglich. Abrufdatum und sha256 der Rohdatei kommen in `app/content/geo/QUELLEN.json`, das Ergebnis wird committet und im Diff reviewt | DE/AT/CH alle (≥ 15.000 Einw.), übriges Europa ≥ 100.000, Hauptstädte der Welt (`PPLC`). Felder `[geonameid, name_de, cc, lat, lon]`, 2 Nachkommastellen | 2.359 Orte, ca. 92 KB (Test 2026-12-19) |
| Deutsche Ortsnamen | GeoNames `alternateNamesV2.zip` (205 MB, nur Build-Zeit) | wie oben | `isolanguage = de`, `isPreferredName` bevorzugt, sonst `name` (das ist oft englisch: „Munich“, „Vienna“, „Rome“) | – |

Gesamtbudget < 2 MB, erwartet < 0,5 MB. Ein Ort, der nicht in der Liste steht, wird als **Freitext ohne Pin** übernommen.
Gespeichert werden nur `geo_ref` (GeoNames-ID) und die Koordinate, im verschlüsselten Dokument. Ortsnamen und Labels in der SVG werden escaped (§3.4).
**Später (R3+):** Weltkarte (`ne_110m`), Zoom per `viewBox`, Klick zum Setzen eines Pins, bei Bedarf `cities5000` oder `DE.zip`.

## 6. DSGVO-Einordnung (Einschätzung, keine Rechtsberatung)

- **Antworten:** Sie werden ausschließlich lokal im Browser der Nutzenden verarbeitet. Die Auftraggeberin erhält sie nie und ist dafür **nicht Verantwortliche**. Es gibt keine Cookies und keinen Zugriff auf Endgeräte-Informationen über das technisch Notwendige hinaus: Der Speicher dient einer vom Nutzer gewünschten Funktion (§ 25 Abs. 2 Nr. 2 TDDDG), kein Consent-Banner nötig.
- **Hosting:** Beim Aufruf verarbeitet **GitHub** (GitHub Inc., USA, Microsoft) technisch notwendig die **IP-Adresse** und Abrufdaten. GitHub gibt an, für GitHub Pages Besucher-IP-Adressen zu Sicherheitszwecken zu protokollieren. Ob GitHub unter dem EU-U.S. Data Privacy Framework gelistet ist, bitte vor Veröffentlichung auf dataprivacyframework.gov prüfen. Ich habe es nicht verifiziert.
- **Impressum (§ 5 DDG):** Pflicht bei **geschäftsmäßigen**, in der Regel entgeltlichen Telemedien. Eine rein private Seite, deren Link nur an Bekannte geht, fällt nach verbreiteter Einschätzung eher nicht darunter. Wird sie öffentlich beworben oder beruflich genutzt (z. B. als Coaching-Angebot), ist ein Impressum nötig. Im Zweifel ein Impressum mit ladungsfähiger Anschrift oder eine Kontaktmöglichkeit über einen Impressums-Service angeben.
- **Datenschutzhinweis (Textvorschlag, als eigene Seite „Datenschutz“ verlinkt):**

  > **Datenschutz**
  > Diese Seite ist ein privates, nicht-kommerzielles Projekt. **Deine Antworten verlassen dein Gerät nicht.** Sie werden ausschließlich verschlüsselt im Speicher deines Browsers abgelegt (AES-GCM, Schlüssel aus deiner Passphrase) und von niemandem außer dir gelesen. Es gibt keine Konten, keine Cookies, kein Tracking und keine Analyse-Dienste; die Seite lädt keine Inhalte von Drittanbietern.
  > **Hosting:** Die Seite wird über GitHub Pages bereitgestellt (GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA). Beim Aufruf verarbeitet GitHub technisch notwendige Verbindungsdaten wie deine IP-Adresse, um die Seite auszuliefern und die Sicherheit zu gewährleisten; dies kann eine Übermittlung in die USA bedeuten. Details: GitHub Privacy Statement (docs.github.com/site-policy/privacy-policies/github-general-privacy-statement).
  > **Löschen:** Über „Alle Daten löschen“ entfernst du deine Daten aus dem Browser. Exportierte Dateien und PDFs liegen in deiner Verantwortung.
  > **Kontakt:** [Name/Kontaktweg eintragen]

---

## 7. Checkliste „Security Review“ (Release-Freigabe)

**CSP und Auslieferung**
- [ ] CSP-meta exakt wie §3.1 in **jeder** HTML-Datei, als erstes `<head>`-Element. Kein `'unsafe-eval'` / `'unsafe-inline'`, keine fremden Hosts
- [ ] Browser-Konsole in Chrome, Firefox und Safari: **0 CSP-Verstöße** über alle Kapitel, Export, Import, Druck
- [ ] Netzwerk-Log: **nur Requests an die eigene Origin** (Playwright-Test und manuell)
- [ ] `<meta name="referrer" content="no-referrer">` vorhanden
- [ ] Frame-Schutz (§3.2) aktiv: Die Seite im iframe zeigt nur den Hinweis
- [ ] Keine Inline-Skripte, keine `on*`-Attribute, keine `style="…"`-Attribute (auch nicht in erzeugten SVGs)
- [ ] `python3 scripts/fetch_pyodide.py --check` grün. Kein `loadPackage`/`micropip`
- [ ] Workflow: Actions auf SHA gepinnt, `permissions` minimal, Deploy nur von `main`, kein Deploy aus PRs

**Daten und Krypto**
- [ ] Im localStorage steht nach jeder Aktion **nur** der Umschlag (DevTools prüfen: kein Klartext, kein Name, kein Datum)
- [ ] AES-GCM-256, PBKDF2-SHA256 ≥ 600.000, Salt 16 B, **neuer IV pro Speichern** (Test: zweimal speichern → unterschiedliche `iv`/`ct`), AAD gesetzt
- [ ] Key `extractable: false`. Passphrase nirgends gespeichert oder geloggt (Suche im Code nach `console.log`)
- [ ] Falsche Passphrase → saubere Fehlermeldung, kein Datenverlust
- [ ] Unit-Tests: Roundtrip, falsche Passphrase, manipuliertes `ct` → Fehler

**Eingaben und Ausgaben**
- [ ] Karten- und Ortsdaten < 2 MB, `QUELLEN.json` vorhanden, keine Laufzeit-Anfrage an fremde Server; Namen Dritter nicht in Titel, Logs oder Dateinamen
- [ ] Alle Nutzertexte per `textContent` bzw. `html.escape`. Test mit Payload `<img src=x onerror=alert(1)>` und `"><svg onload=alert(1)>` in jedem Freitextfeld, im Import und im PDF bzw. der Druckansicht
- [ ] Import: Größenlimit, Schema-Prüfung, Längenlimits, `__proto__` ignoriert, kaputte Datei → Fehlermeldung ohne Datenverlust
- [ ] Export verschlüsselt ist Standard. Lesbar nur mit Warnhinweis. Geburtsdatum im PDF standardmäßig aus

**Löschen und Hinweise**
- [ ] „Alle Daten löschen“ entfernt nachweislich alle `reflexion2026.*`-Schlüssel, IndexedDB und Caches. Danach Startbildschirm
- [ ] Passphrase-Warnung („vergessen = Daten weg“) und Backup-Erinnerung sichtbar
- [ ] Datenschutzhinweis und Quellen (Destatis, Pyodide, Natural Earth, GeoNames) verlinkt

**Repo**
- [ ] Keine Nutzerdaten, Backups, `.env` oder Schlüssel im Repo (`git log -p` stichprobenartig, `.gitignore`)
- [ ] GitHub: 2FA bzw. Passkey, Branch Protection, Secret Scanning, Push Protection, Dependabot und Private Vulnerability Reporting aktiv (`deployment.md` §2)
