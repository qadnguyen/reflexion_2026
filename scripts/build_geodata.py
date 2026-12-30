#!/usr/bin/env python3
"""Baut die statischen Geodaten für Kapitel 1.4 (Orte & Karte). Läuft nur lokal zur Build-Zeit.

Quellen (freigegeben durch Security, siehe docs/security.md):
- Natural Earth v5.1.2, ne_50m_admin_0_countries.geojson (gemeinfrei), sha256 gepinnt.
- GeoNames cities15000.zip, countryInfo.txt, alternateNamesV2.zip (CC BY 4.0). GeoNames ändert sich
  täglich; deshalb werden Abrufdatum und sha256 der Rohdateien in QUELLEN.json festgehalten.

    python3 scripts/build_geodata.py ROHDATEN_ORDNER

Erwartet im Ordner: ne_50m_admin_0_countries.geojson, cities15000.zip, countryInfo.txt, alternateNamesV2.zip
(fehlt eine Datei, wird sie heruntergeladen). Rohdaten nicht committen.
Ausgabe: app/content/geo/europe.json, places.json, QUELLEN.json
"""

from __future__ import annotations

import hashlib
import io
import json
import math
import sys
import urllib.request
import zipfile
from datetime import date
from pathlib import Path

NE_URL = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/"
          "ne_50m_admin_0_countries.geojson")
NE_SHA256 = "3e458fc036ad0a66411f2c1e6cac49c5d7bfb81cb1123bc513b22511a2b7fdeb"
GEONAMES = "https://download.geonames.org/export/dump/"
RAW_FILES = {
    "ne_50m_admin_0_countries.geojson": NE_URL,
    "cities15000.zip": GEONAMES + "cities15000.zip",
    "countryInfo.txt": GEONAMES + "countryInfo.txt",
    "alternateNamesV2.zip": GEONAMES + "alternateNamesV2.zip",
}
OUT = Path(__file__).resolve().parent.parent / "app" / "content" / "geo"

# Karte: Ausschnitt Europa und einfache flächentreue-nahe Projektion (Plattkarte mit cos(50°))
BBOX = (-25.0, 34.0, 45.0, 72.0)  # lon_min, lat_min, lon_max, lat_max
SCALE = 12.0
COS_LAT = math.cos(math.radians(50))
EXTRA_EUROPE = {"TR", "CY"}
DACH = {"DE", "AT", "CH"}
MIN_POP_EUROPE = 100_000


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_raw(folder: Path) -> dict[str, bytes]:
    raw = {}
    for name, url in RAW_FILES.items():
        path = folder / name
        if not path.exists():
            print(f"lade {url} …")
            path.write_bytes(urllib.request.urlopen(url, timeout=600).read())  # noqa: S310
        raw[name] = path.read_bytes()
    if sha256(raw["ne_50m_admin_0_countries.geojson"]) != NE_SHA256:
        raise SystemExit("FEHLER: sha256 der Natural-Earth-Datei stimmt nicht.")
    return raw


# --- Karte ---------------------------------------------------------------------

def project(lon: float, lat: float) -> tuple[float, float]:
    return (lon - BBOX[0]) * COS_LAT * SCALE, (BBOX[3] - lat) * SCALE


def _clip_edge(points, inside, intersect):
    result = []
    for i, current in enumerate(points):
        previous = points[i - 1]
        if inside(current):
            if not inside(previous):
                result.append(intersect(previous, current))
            result.append(current)
        elif inside(previous):
            result.append(intersect(previous, current))
    return result


def clip_ring(ring: list[list[float]]) -> list[tuple[float, float]]:
    """Sutherland-Hodgman: Ring auf das BBOX-Rechteck beschneiden."""
    lon_min, lat_min, lon_max, lat_max = BBOX
    points = [tuple(p[:2]) for p in ring]

    def cut_x(x):
        return lambda a, b: (x, a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))

    def cut_y(y):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]), y)

    for inside, intersect in ((lambda p: p[0] >= lon_min, cut_x(lon_min)), (lambda p: p[0] <= lon_max, cut_x(lon_max)),
                              (lambda p: p[1] >= lat_min, cut_y(lat_min)), (lambda p: p[1] <= lat_max, cut_y(lat_max))):
        if not points:
            break
        points = _clip_edge(points, inside, intersect)
    return points


def ring_path(ring: list[list[float]]) -> str:
    points, last = [], None
    for lon, lat in clip_ring(ring):
        x, y = project(lon, lat)
        point = (round(x, 1), round(y, 1))
        if last is None or abs(point[0] - last[0]) + abs(point[1] - last[1]) >= 1.0:  # vereinfachen
            points.append(point)
            last = point
    if len(points) < 3:
        return ""
    return "M" + "L".join(f"{x:g} {y:g}" for x, y in points) + "Z"


def build_map(geojson: dict) -> dict:
    countries = []
    for feature in geojson["features"]:
        props = feature["properties"]
        cc = props.get("ISO_A2_EH") or props.get("ISO_A2")
        if props.get("CONTINENT") != "Europe" and cc not in EXTRA_EUROPE:
            continue
        geometry = feature["geometry"]
        polygons = geometry["coordinates"] if geometry["type"] == "MultiPolygon" else [geometry["coordinates"]]
        d = "".join(ring_path(polygon[0]) for polygon in polygons)
        if d:
            countries.append({"cc": cc, "name": props.get("NAME_DE") or props.get("NAME"), "d": d})
    width, height = project(BBOX[2], BBOX[1])
    return {"bbox": BBOX, "scale": SCALE, "cos_lat": round(COS_LAT, 6),
            "width": round(width, 1), "height": round(height, 1), "countries": countries}


def country_places(geojson: dict) -> list[list]:
    """Länder als auswählbare Orte (z. B. „Frankreich (Land)“), Punkt = Beschriftungsposition."""
    rows = []
    for feature in geojson["features"]:
        props = feature["properties"]
        cc = props.get("ISO_A2_EH") or props.get("ISO_A2")
        name = props.get("NAME_DE") or props.get("NAME")
        if cc and cc != "-99" and name:
            rows.append([f"ne:{cc}", name, cc, round(props["LABEL_Y"], 2), round(props["LABEL_X"], 2), "country"])
    return rows


# --- Ortsliste -------------------------------------------------------------------

def european_countries(country_info: str) -> set[str]:
    codes = set()
    for line in country_info.splitlines():
        if line and not line.startswith("#"):
            cols = line.split("\t")
            if cols[8] == "EU":
                codes.add(cols[0])
    return codes


def select_cities(cities_zip: bytes, europe: set[str]) -> dict[str, list]:
    with zipfile.ZipFile(io.BytesIO(cities_zip)) as archive:
        text = archive.read("cities15000.txt").decode("utf-8")
    selected = {}
    for line in text.splitlines():
        cols = line.split("\t")
        geo_id, name, cc, code, population = cols[0], cols[1], cols[8], cols[7], int(cols[14] or 0)
        if code == "PPLX":  # Stadtteile auslassen
            continue
        if cc in DACH or (cc in europe and population >= MIN_POP_EUROPE) or code == "PPLC":
            selected[geo_id] = [f"gn:{geo_id}", name, cc, round(float(cols[4]), 2), round(float(cols[5]), 2),
                                "city", population]
    return selected


def dedupe(rows: list[list]) -> list[list]:
    """Gleichnamige Orte im selben Land: nur den größten behalten (eindeutige Auswahl „Name (CC)“)."""
    best: dict[tuple[str, str], list] = {}
    for row in rows:
        key = (row[1].casefold(), row[2])
        if key not in best or row[6] > best[key][6]:
            best[key] = row
    return [row[:6] for row in best.values()]


def german_names(alternate_zip: bytes, wanted: set[str]) -> dict[str, str]:
    """Deutsche Namen (isPreferredName bevorzugt) für die ausgewählten geonameids."""
    names: dict[str, tuple[int, str]] = {}
    with zipfile.ZipFile(io.BytesIO(alternate_zip)) as archive, archive.open("alternateNamesV2.txt") as handle:
        for raw_line in io.TextIOWrapper(handle, encoding="utf-8"):
            cols = raw_line.rstrip("\n").split("\t")
            if len(cols) < 8 or cols[2] != "de" or cols[1] not in wanted:
                continue
            if cols[7] == "1" or cols[6] == "1":  # historisch oder umgangssprachlich
                continue
            rank = 2 if cols[4] == "1" else (1 if cols[5] != "1" else 0)
            if cols[1] not in names or rank > names[cols[1]][0]:
                names[cols[1]] = (rank, cols[3])
    return {geo_id: name for geo_id, (_, name) in names.items()}


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    raw = load_raw(Path(argv[0]))
    geojson = json.loads(raw["ne_50m_admin_0_countries.geojson"])
    europe = european_countries(raw["countryInfo.txt"].decode("utf-8")) | EXTRA_EUROPE
    cities = select_cities(raw["cities15000.zip"], europe)
    for geo_id, name in german_names(raw["alternateNamesV2.zip"], set(cities)).items():
        cities[geo_id][1] = name
    places = sorted(country_places(geojson) + dedupe(list(cities.values())), key=lambda r: (r[1].casefold(), r[2]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "europe.json").write_text(json.dumps(build_map(geojson), ensure_ascii=False, separators=(",", ":")),
                                     encoding="utf-8")
    (OUT / "places.json").write_text(json.dumps({"columns": ["id", "name", "cc", "lat", "lon", "kind"],
                                                 "rows": places}, ensure_ascii=False, separators=(",", ":")),
                                     encoding="utf-8")
    sources = {
        "abgerufen": date.today().isoformat(),
        "natural_earth": {"datei": RAW_FILES["ne_50m_admin_0_countries.geojson"], "sha256": NE_SHA256,
                          "lizenz": "gemeinfrei (Public Domain)",
                          "hinweis": "Kartengrundlage: Natural Earth (naturalearthdata.com), gemeinfrei. "
                                     "Grenzverläufe ohne Gewähr."},
        "geonames": {name: {"url": RAW_FILES[name], "sha256": sha256(raw[name])}
                     for name in ("cities15000.zip", "countryInfo.txt", "alternateNamesV2.zip")},
        "geonames_lizenz": "Ortsdaten: GeoNames (geonames.org), Lizenz CC BY 4.0 "
                           "(creativecommons.org/licenses/by/4.0), gefiltert und gekürzt.",
        "filter": "ohne Stadtteile (PPLX); DE/AT/CH alle Orte ≥ 15.000 Einw.; Europa ≥ 100.000 Einw.; Hauptstädte weltweit; Länder (Natural Earth)",
    }
    (OUT / "QUELLEN.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sizes = {p.name: p.stat().st_size for p in OUT.glob("*.json")}
    print(f"{len(places)} Orte; Dateigrößen: {sizes}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
