"""Ortsliste (GeoNames, CC BY 4.0) und Europa-Umrisse (Natural Earth, gemeinfrei) – nur lokale Dateien."""

from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

GEO_DIR = Path(__file__).resolve().parents[2] / "content" / "geo"
PREFERRED_COUNTRIES = ("DE", "AT", "CH")


@dataclass(frozen=True)
class GeoPlace:
    geo_ref: str
    name: str
    cc: str
    lat: float
    lon: float
    kind: str  # city | country

    @property
    def option(self) -> str:
        """Eindeutige Beschriftung für die Auswahlliste, z. B. „Leipzig (DE)“ oder „Frankreich (Land)“."""
        return f"{self.name} (Land)" if self.kind == "country" else f"{self.name} ({self.cc})"


@lru_cache(maxsize=1)
def places() -> tuple[GeoPlace, ...]:
    data = json.loads((GEO_DIR / "places.json").read_text(encoding="utf-8"))
    return tuple(GeoPlace(*row) for row in data["rows"])


@lru_cache(maxsize=1)
def _by_option() -> dict[str, GeoPlace]:
    return {p.option.casefold(): p for p in places()}


@lru_cache(maxsize=1)
def _by_name() -> dict[str, list[GeoPlace]]:
    index: dict[str, list[GeoPlace]] = {}
    for place in places():
        index.setdefault(place.name.casefold(), []).append(place)
    return index


def resolve(label: str | None) -> GeoPlace | None:
    """Exakte Auswahl („Name (CC)“) oder eindeutiger Name; bei Gleichnamigen gewinnen Länder, dann DE/AT/CH."""
    if not label:
        return None
    key = label.strip().casefold()
    if key in _by_option():
        return _by_option()[key]
    candidates = _by_name().get(key, [])
    if not candidates:
        return None
    return sorted(candidates, key=lambda p: (p.kind != "country", p.cc not in PREFERRED_COUNTRIES))[0]


def option_labels() -> list[str]:
    return [p.option for p in places()]


@lru_cache(maxsize=1)
def europe_map() -> dict:
    return json.loads((GEO_DIR / "europe.json").read_text(encoding="utf-8"))


def project(lat: float, lon: float) -> tuple[float, float] | None:
    """Kartenkoordinaten (wie im Build-Skript); außerhalb des Ausschnitts → None."""
    data = europe_map()
    lon_min, lat_min, lon_max, lat_max = data["bbox"]
    if not (lon_min <= lon <= lon_max and lat_min <= lat <= lat_max):
        return None
    return (lon - lon_min) * data["cos_lat"] * data["scale"], (lat_max - lat) * data["scale"]
