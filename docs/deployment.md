# Deployment – Reflexion 2026 online stellen (Schritt für Schritt)

_Autor: Data Security & IT Consultant Agent · Stand: 2026-12-19 · Zielgruppe: Auftraggeberin_

> **Wichtig:** Die Agenten pushen nichts und legen kein Repo an. Alle Schritte hier führst **du** aus.
> Befehle in grauen Kästen tippst du im **WSL-Terminal** (Ubuntu) im Projektordner, wenn nichts anderes dasteht.

---

## 1. Brauchst du GitHub? – Ja (so ist es entschieden)

- **GitHub Pages ist kostenlos.** Im **Free-Plan** geht Pages nur mit einem **öffentlichen Repository**. Private Repos mit Pages gibt es erst ab GitHub Pro, Team oder Enterprise.
- **Öffentlich heißt:** Jeder kann den **Code** sehen. **Deine Antworten nicht**, denn die liegen nie im Repo, sondern nur verschlüsselt in deinem Browser. Darum darfst du **niemals** Backups (`*.reflexion.json`) oder PDFs in den Projektordner legen und committen. Die `.gitignore` fängt die üblichen Dateinamen ab.
- Deine Seite heißt danach: **`https://<dein-github-name>.github.io/reflexion_2026/`**

Kurzer Vergleich der Alternativen (falls du später wechseln willst):

| Anbieter | Kosten | Sitz / Datenschutz | Eigene HTTP-Header (z. B. `frame-ancestors`) | Bemerkung |
|---|---|---|---|---|
| **GitHub Pages** (gewählt) | kostenlos (öffentliches Repo) | GitHub Inc., USA (Microsoft) | ❌ nein | Einfach, Deployment per Actions, sehr verbreitet |
| Codeberg Pages | kostenlos (Spenden) | Codeberg e.V., Berlin (gemeinnützig, EU) | ❌ nein (nach meinem Kenntnisstand) | Datenschutzfreundlichste Option. Der Pages-Dienst gilt als weniger ausgereift, bitte vor einem Wechsel aktuelle Doku prüfen |
| Cloudflare Pages | kostenlos | Cloudflare Inc., USA | ✅ über `_headers`-Datei | Echte CSP-Header möglich. Cloudflare sieht als Reverse-Proxy allen Verkehr |
| Netlify | kostenloser Tarif mit Limits | Netlify Inc., USA | ✅ über `_headers` / `netlify.toml` | wie Cloudflare |

Bei allen Anbietern sieht der Hoster nur, **dass** jemand die Seite abruft (IP-Adresse), nie die Antworten.

---

## 2. GitHub-Account absichern (einmalig, ca. 15 Min) – **das ist der wichtigste Sicherheitsschritt**

Wer deinen GitHub-Account übernimmt, kann veränderten Code auf deine Seite stellen. Darum:

1. **Zwei-Faktor-Anmeldung:** github.com → Profilbild → **Settings → Password and authentication**
   - **Passkey hinzufügen** („Add a passkey“, z. B. Windows Hello, Handy). Das ist am besten, weil es nicht phishbar ist.
   - Zusätzlich **2FA mit Authenticator-App (TOTP)** einrichten und die **Recovery Codes** ausdrucken bzw. im Passwortmanager speichern.
2. **E-Mail-Adresse privat halten:** **Settings → Emails** → ✅ „Keep my email addresses private“ und ✅ „Block command line pushes that expose my email“. Notiere die angezeigte `…@users.noreply.github.com`-Adresse, du brauchst sie in Schritt 4.
3. **Sitzungen und Apps prüfen:** **Settings → Sessions** (fremde Sitzungen beenden) sowie **Applications → Authorized OAuth Apps** (Unbekanntes entfernen).
4. **Keine Secrets im Repo.** Die App braucht keine Passwörter oder Tokens. Falls doch einmal eines auftaucht: nicht committen, Repo-Settings → Secrets verwenden.

Repo-Einstellungen folgen in Schritt 6, sobald das Repo existiert.

---

## 3. Bist du schon mit GitHub verknüpft? (kurz prüfen)

Ergebnis der Prüfung am 2026-12-19 in WSL: **kein** SSH-Key, **kein** `gh`, **kein** `git user.name/email`, und `ssh -T git@github.com` meldet „Permission denied“.
Wahrscheinlich bist du **nur in VS Code** (Windows) bei GitHub angemeldet. Das reicht für **Weg A**. Für das Terminal brauchst du **Weg B**.

Selbst prüfen:
```bash
git config --global user.name; git config --global user.email   # leer = noch nicht eingerichtet
ls ~/.ssh/id_ed25519.pub 2>/dev/null || echo "kein SSH-Key"
command -v gh || echo "gh nicht installiert"
```

---

## 4. Git einrichten (für beide Wege nötig, einmalig)

```bash
git config --global user.name "Dein Name oder Kürzel"
git config --global user.email "12345678+deinname@users.noreply.github.com"   # aus Schritt 2.2
git config --global init.defaultBranch main
cd ~/personal/data_projects/reflexion_2026
git branch --show-current        # muss "main" anzeigen (ist bereits eingestellt; der Workflow deployt nur von main)
```

**Vor dem ersten Commit prüfen**, dass nur Code drin ist:
```bash
git status                                   # .venv/, Backups, .env dürfen NICHT auftauchen
python3 scripts/fetch_pyodide.py --check     # Pyodide-Dateien vollständig und unverändert?
```

---

## 5a. Weg A – mit VS Code (am einfachsten)

1. VS Code öffnen. Unten links muss **„WSL: Ubuntu“** stehen, sonst **F1 → „WSL: Connect to WSL“** und dann den Ordner `~/personal/data_projects/reflexion_2026` öffnen.
2. Links **Source Control** (Verzweigungs-Symbol) → alle Dateien prüfen → Nachricht „Erste Version“ → **Commit**.
3. **„Publish Branch“** bzw. **„Publish to GitHub“** klicken → **„Publish to GitHub public repository“** wählen (Name `reflexion_2026`).
   Bei der Nachfrage im Browser bei GitHub anmelden und VS Code erlauben.
4. VS Code übernimmt die Anmeldung für `git push` über HTTPS. Das funktioniert aber **nur innerhalb von VS Code**, nicht im normalen WSL-Terminal.

## 5b. Weg B – im WSL-Terminal (SSH-Key oder `gh`)

**Variante B1: SSH-Key (ed25519)**
```bash
ssh-keygen -t ed25519 -C "wsl-laptop-reflexion"     # Enter für Standardpfad, dann eine Passphrase für den Key setzen
cat ~/.ssh/id_ed25519.pub                            # Diese EINE Zeile kopieren (nur .pub!)
```
github.com → **Settings → SSH and GPG keys → New SSH key** → Titel „WSL Laptop“, Typ *Authentication Key*, Zeile einfügen.
```bash
ssh -T git@github.com
# Beim ersten Mal Fingerprint vergleichen: SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU (ED25519, laut api.github.com/meta)
# Erwartet: "Hi <name>! You've successfully authenticated…"
```
Dann im Browser unter github.com → **New repository** das Repo anlegen: Name `reflexion_2026`, **Public**, **ohne** README, .gitignore und Lizenz.
```bash
git add -A && git commit -m "Erste Version"
git remote add origin git@github.com:<dein-github-name>/reflexion_2026.git
git push -u origin main
```

**Variante B2: GitHub CLI `gh`** (offizielle Paketquelle, Ubuntu/WSL)
```bash
(type -p wget >/dev/null || (sudo apt update && sudo apt install wget -y)) \
 && sudo mkdir -p -m 755 /etc/apt/keyrings \
 && out=$(mktemp) && wget -nv -O"$out" https://cli.github.com/packages/githubcli-archive-keyring.gpg \
 && cat "$out" | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null \
 && sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg \
 && echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" \
    | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null \
 && sudo apt update && sudo apt install gh -y

gh auth login            # GitHub.com → SSH (nutzt/erzeugt ed25519-Key) → Login with a web browser
git add -A && git commit -m "Erste Version"
gh repo create reflexion_2026 --public --source=. --remote=origin --push
```

---

## 6. Repo absichern (Settings im Repo, einmalig)

| Wo (Repo → Settings) | Was einstellen |
|---|---|
| **Rules → Rulesets → New branch ruleset** | Name „main schützen“, Enforcement *Active*, Target *Default branch*. ✅ **Restrict deletions**, ✅ **Block force pushes**. (Optional „Require a pull request“, für eine Einzelperson aber meist umständlich.) |
| **Advanced Security** (früher „Code security“) | ✅ **Dependabot alerts**, ✅ **Dependabot security updates**, ✅ **Secret scanning** und ✅ **Push protection** (für öffentliche Repos kostenlos), ✅ **Private vulnerability reporting** |
| **Actions → General** | *Actions permissions*: „Allow … actions created by GitHub“ (wir nutzen nur `actions/*`). *Workflow permissions*: **Read repository contents** und ❌ „Allow GitHub Actions to create and approve pull requests“ |
| **Environments → github-pages** | Deployment branches: nur **main** (wird beim ersten Deploy angelegt, danach prüfen) |

Dependabot-Updates für die Actions sind über `.github/dependabot.yml` schon vorbereitet.

---

## 7. GitHub Pages aktivieren

1. Repo → **Settings → Pages** → *Build and deployment* → **Source: „GitHub Actions“**. (Nicht „Deploy from a branch“.)
2. Der Workflow `.github/workflows/pages.yml` läuft bei jedem Push auf `main`:
   **test** (pytest, Pyodide-Hash-Prüfung, Sicherheits-Checks) → **deploy** (veröffentlicht **nur** den Ordner `app/`).
   Fortschritt unter dem Reiter **Actions**. Ist der erste Lauf vor dem Aktivieren schon fehlgeschlagen, starte ihn neu: *Actions → Workflow → „Run workflow“*.
3. Nach 1–2 Minuten ist die Seite unter **`https://<dein-github-name>.github.io/reflexion_2026/`** erreichbar. Die URL steht auch unter Settings → Pages.
4. **„Enforce HTTPS“** ist bei `*.github.io` automatisch aktiv. Kurz in Settings → Pages kontrollieren.
5. **Kontrolle:** Seite öffnen → F12 → *Console* darf **keine** roten CSP-Meldungen zeigen, *Network* zeigt nur Anfragen an `<name>.github.io`.

Updates später: Änderungen committen und pushen (VS Code: Commit + „Sync“). Den Rest erledigt der Workflow.

---

## 8. Eigene Domain (optional, später)

1. Domain beim Anbieter kaufen. DNS: Subdomain per **CNAME** auf `<name>.github.io`, Apex-Domain per **A/AAAA** auf die GitHub-Pages-IPs (aktuelle Werte in der GitHub-Doku „Managing a custom domain“).
2. **Zuerst** die Domain im **Account** verifizieren (Profil → Settings → Pages → *Add a domain*). Das schützt vor Domain-Übernahme.
3. Repo → Settings → Pages → *Custom domain* eintragen → nach erfolgreicher Prüfung ✅ **Enforce HTTPS**.
4. Vorteil: eine **eigene Origin**, damit ist der Browser-Speicher von anderen `*.github.io`-Projekten getrennt (siehe `security.md` §3.5).
   **Achtung:** Beim Domainwechsel „sieht“ der Browser eine neue Seite, und die gespeicherten Daten der alten Adresse erscheinen dort nicht. Vorher **Backup exportieren** und danach importieren.

---

## 9. Wenn etwas hakt

| Problem | Lösung |
|---|---|
| `Permission denied (publickey)` | Schritt 5b wiederholen, `ssh -T git@github.com` prüfen. Oder Weg A über VS Code |
| `Author identity unknown` | Schritt 4 (`user.name` / `user.email`) |
| Push wird wegen der E-Mail abgelehnt | Die noreply-Adresse aus Schritt 2.2 als `user.email` setzen und den letzten Commit mit `git commit --amend --reset-author --no-edit` neu schreiben |
| Workflow rot bei „Pyodide-Dateien prüfen“ | `python3 scripts/fetch_pyodide.py` lokal ausführen, Dateien committen |
| Workflow rot bei „Sicherheits-Checks“ | Die Log-Zeile zeigt die Datei. Externe URL oder `unsafe-…` entfernen (Coding-Agent) |
| Seite 404 | Settings → Pages: Source = GitHub Actions? Lief der Deploy-Job grün? Endet die URL auf `/reflexion_2026/`? |
