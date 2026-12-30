#!/usr/bin/env python3
"""Pyodide (gepinnte Version) herunterladen, prüfen und nach app/vendor/pyodide/ entpacken.

Ablauf:
1. Das offizielle Release-Archiv ``pyodide-core-<VERSION>.tar.bz2`` wird von GitHub geladen.
2. Seine sha256 wird gegen ``ARCHIVE_SHA256`` geprüft (Wert aus dem GitHub-Release).
3. Nur die Kerndateien aus ``FILES`` werden entpackt und einzeln gegen ihre sha256 geprüft.

Aufrufe:
    python3 scripts/fetch_pyodide.py            # herunterladen + prüfen + entpacken
    python3 scripts/fetch_pyodide.py --check    # nur vorhandene Dateien prüfen (z. B. im CI)

Versionswechsel: VERSION, ARCHIVE_SHA256 und FILES anpassen (Hashes mit
``--print-hashes`` aus einem frisch geprüften Archiv erzeugen).
Nur Standardbibliothek, damit das Skript ohne Abhängigkeiten im Workflow läuft.
"""

from __future__ import annotations

import argparse
import hashlib
import io
import sys
import tarfile
import urllib.request
from pathlib import Path

VERSION = "314.0.8"
ARCHIVE_URL = (
    f"https://github.com/pyodide/pyodide/releases/download/{VERSION}/pyodide-core-{VERSION}.tar.bz2"
)
ARCHIVE_SHA256 = "ff3e5f9d9bc8e98ff30b99515535fc24d375994f47a978c61975d653e162ca37"

# Nur diese Dateien braucht die App (Laden über pyodide.mjs, keine Zusatzpakete).
FILES: dict[str, str] = {
    "pyodide.mjs": "1bb8cc14f9405aaa7cd4e00c12edd0a8539de9cc026618d6ee5a9663f367dc70",
    "pyodide.asm.mjs": "22514b8be6980e28a02c8b1d6387ce8dfe666fc4edf8d547cff5dce29ff4d972",
    "pyodide.asm.wasm": "e14d49ceca9b4a0e274ea918f3a898de2d3880b6e5573a6cfe1a2267ecc70329",
    "python_stdlib.zip": "2bd3394a145bfbbe5bbc9d9d6ab9136abbb986c6fef6c142b3a2962227aa5c28",
    "pyodide-lock.json": "5dc2fc119108bc148c7457dc86e7675b5c87e1cafd420b9c34c1eaef7b36c010",
}

ROOT = Path(__file__).resolve().parent.parent
TARGET = ROOT / "app" / "vendor" / "pyodide"
NOTICE = f"""Pyodide {VERSION} (Kerndateien), unverändert.
Quelle: {ARCHIVE_URL}
Archiv-sha256: {ARCHIVE_SHA256}
Lizenz: Mozilla Public License 2.0 – Quelltext: https://github.com/pyodide/pyodide/tree/{VERSION}
Enthält CPython (PSF License) u. a.; Details siehe Pyodide-Repository.
Erzeugt von scripts/fetch_pyodide.py – nicht von Hand ändern.
"""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def download(url: str) -> bytes:
    with urllib.request.urlopen(url, timeout=120) as response:  # noqa: S310 (feste https-URL)
        return response.read()


def extract_core(archive: bytes) -> dict[str, bytes]:
    """Liest die benötigten Dateien aus dem Archiv (ohne auf die Platte zu entpacken)."""
    result: dict[str, bytes] = {}
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:bz2") as tar:
        for name in FILES:
            member = tar.getmember(f"pyodide/{name}")
            handle = tar.extractfile(member)
            if handle is None:
                raise RuntimeError(f"{name} ist im Archiv keine reguläre Datei")
            result[name] = handle.read()
    return result


def verify_files(files: dict[str, bytes]) -> list[str]:
    """Liefert eine Liste von Fehlermeldungen (leer = alles in Ordnung)."""
    errors = []
    for name, expected in FILES.items():
        actual = sha256(files[name]) if name in files else None
        if actual is None:
            errors.append(f"fehlt: {name}")
        elif actual != expected:
            errors.append(f"sha256 falsch: {name} ({actual})")
    return errors


def read_target() -> dict[str, bytes]:
    return {name: (TARGET / name).read_bytes() for name in FILES if (TARGET / name).is_file()}


def fetch(print_hashes: bool) -> int:
    archive = download(ARCHIVE_URL)
    if sha256(archive) != ARCHIVE_SHA256:
        print(f"FEHLER: Archiv-sha256 stimmt nicht ({sha256(archive)})", file=sys.stderr)
        return 1
    files = extract_core(archive)
    if print_hashes:
        for name, data in files.items():
            print(f'    "{name}": "{sha256(data)}",')
        return 0
    errors = verify_files(files)
    if errors:
        print("FEHLER:\n  " + "\n  ".join(errors), file=sys.stderr)
        return 1
    TARGET.mkdir(parents=True, exist_ok=True)
    for name, data in files.items():
        (TARGET / name).write_bytes(data)
    (TARGET / "NOTICE.txt").write_text(NOTICE, encoding="utf-8")
    print(f"Pyodide {VERSION} geprüft und nach {TARGET.relative_to(ROOT)} geschrieben.")
    return 0


def check() -> int:
    errors = verify_files(read_target())
    if errors:
        print("FEHLER:\n  " + "\n  ".join(errors), file=sys.stderr)
        return 1
    print(f"Pyodide {VERSION}: alle {len(FILES)} Dateien geprüft (sha256 ok).")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="nur vorhandene Dateien prüfen")
    mode.add_argument("--print-hashes", action="store_true", help="Datei-Hashes für FILES ausgeben")
    args = parser.parse_args(argv)
    return check() if args.check else fetch(args.print_hashes)


if __name__ == "__main__":
    sys.exit(main())
