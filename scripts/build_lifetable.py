#!/usr/bin/env python3
"""Extrahiert die fernere Lebenserwartung ex (Alter 0–100, m/w) aus der Destatis-Sterbetafel 2023/2025.

    python3 scripts/build_lifetable.py              # lädt die xlsx von destatis.de
    python3 scripts/build_lifetable.py tafel.xlsx   # vorhandene Datei verwenden

Ausgabe: app/py/reflexion/data/sterbetafel_2023_2025.json (wird committet, kein Laufzeit-Abruf).
Nur Standardbibliothek (xlsx = ZIP mit XML).
"""

from __future__ import annotations

import hashlib
import io
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from datetime import date
from pathlib import Path

URL = ("https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Sterbefaelle-Lebenserwartung/"
       "Publikationen/Downloads-Sterbefaelle/statistischer-bericht-sterbetafeln-5126207257005.xlsx"
       "?__blob=publicationFile")
SHEETS = {"male": "12613-b01", "female": "12613-b02"}
TARGET = Path(__file__).resolve().parent.parent / "app" / "py" / "reflexion" / "data" / "sterbetafel_2023_2025.json"
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
REL_NS = "{http://schemas.openxmlformats.org/package/2006/relationships}"
SOURCE = ("Statistisches Bundesamt (Destatis), Statistischer Bericht – Sterbetafeln 2023/2025, "
          "Tabellen 12613-b01/b02, © Statistisches Bundesamt (Destatis), 2026. Vervielfältigung und "
          "Verbreitung, auch auszugsweise, mit Quellenangabe gestattet. Eigene Berechnung (lineare Interpolation).")


def _shared_strings(book: zipfile.ZipFile) -> list[str]:
    root = ET.fromstring(book.read("xl/sharedStrings.xml"))
    return ["".join(si.itertext()) for si in root.findall("m:si", NS)]


def _sheet_paths(book: zipfile.ZipFile) -> dict[str, str]:
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(book.read("xl/_rels/workbook.xml.rels"))
            .iter(f"{REL_NS}Relationship")}
    sheets = ET.fromstring(book.read("xl/workbook.xml")).find("m:sheets", NS)
    return {s.get("name"): "xl/" + rels[s.get(f"{{{NS['r']}}}id")].lstrip("/").removeprefix("xl/")
            for s in sheets}


def _rows(book: zipfile.ZipFile, path: str, strings: list[str]) -> list[dict[str, str]]:
    rows = []
    for row in ET.fromstring(book.read(path)).iter(f"{{{NS['m']}}}row"):
        cells = {}
        for cell in row.findall("m:c", NS):
            value = cell.find("m:v", NS)
            if value is None:
                continue
            text = strings[int(value.text)] if cell.get("t") == "s" else value.text
            cells["".join(ch for ch in cell.get("r") if ch.isalpha())] = text
        rows.append(cells)
    return rows


def extract(book: zipfile.ZipFile) -> dict[str, list[float]]:
    strings = _shared_strings(book)
    paths = _sheet_paths(book)
    result = {}
    for sex, sheet in SHEETS.items():
        rows = _rows(book, paths[sheet], strings)
        header = next(r for r in rows if r.get("A", "").startswith("Vollendetes Alter"))
        ex_col = next(col for col, text in header.items() if text.endswith("- ex"))
        values = {int(r["A"]): round(float(r[ex_col]), 4) for r in rows if r.get("A", "").isdigit()}
        if sorted(values) != list(range(101)):
            raise ValueError(f"{sheet}: Altersjahre 0–100 unvollständig")
        result[sex] = [values[age] for age in range(101)]
    return result


def main(argv: list[str]) -> int:
    raw = Path(argv[0]).read_bytes() if argv else urllib.request.urlopen(URL, timeout=60).read()  # noqa: S310
    data = extract(zipfile.ZipFile(io.BytesIO(raw)))
    payload = {
        "quelle": SOURCE,
        "tafel": "2023/2025",
        "tabellen": SHEETS,
        "abgerufen": date.today().isoformat(),
        "xlsx_sha256": hashlib.sha256(raw).hexdigest(),
        "einheit": "fernere Lebenserwartung ex in Jahren, Index = vollendetes Alter 0–100",
        **data,
    }
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{TARGET.name}: m e0={data['male'][0]}, w e0={data['female'][0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
