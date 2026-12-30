"""Lebenszeit in Wochen (Kapitel 1.3) – Berechnung nach docs/konzept_kapitel.md.

Fernere Lebenserwartung e(a) aus der Destatis-Sterbetafel 2023/2025, linear interpoliert;
ab 100 Jahren gilt e[100]. Verbleibende Tage = e(a) · 365,25, im Text auf 100 gerundet.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from datetime import date
from functools import lru_cache
from pathlib import Path

TABLE_FILE = Path(__file__).resolve().parent / "data" / "sterbetafel_2023_2025.json"
DAYS_PER_YEAR = 365.25
WEEKS_PER_ROW = 52
YEAR = 2026


@lru_cache(maxsize=1)
def life_table() -> dict:
    return json.loads(TABLE_FILE.read_text(encoding="utf-8"))


def table_values(table: str) -> list[float]:
    data = life_table()
    if table == "mean":
        return [(m + f) / 2 for m, f in zip(data["male"], data["female"])]
    return data[table]


def choose_table(gender: str | None, setting: str | None) -> str:
    """female/male aus dem Geschlecht; sonst die gewählte Tafel (Standard: Mittelwert)."""
    if gender in ("female", "male"):
        return gender
    return setting if setting in ("female", "male", "mean") else "mean"


def _birthday_in(year: int, birth: date) -> date:
    try:
        return birth.replace(year=year)
    except ValueError:  # 29. Februar in Nicht-Schaltjahren
        return date(year, 3, 1)


def exact_age(birth: date, today: date) -> float:
    """Alter in Jahren mit Nachkommastellen (Anteil des laufenden Lebensjahres)."""
    years = today.year - birth.year
    if today < _birthday_in(today.year, birth):
        years -= 1
    last = _birthday_in(birth.year + years, birth)
    following = _birthday_in(birth.year + years + 1, birth)
    return years + (today - last).days / (following - last).days


def remaining_years(age: float, table: str) -> float:
    values = table_values(table)
    if age >= len(values) - 1:
        return values[-1]
    x = math.floor(age)
    return values[x] + (age - x) * (values[x + 1] - values[x])


def round_to_hundred(value: float) -> int:
    return int(math.floor(value / 100 + 0.5) * 100)


@dataclass(frozen=True)
class Lifetime:
    lived_days: int
    remaining_days: float
    lived_weeks: int
    total_weeks: int
    year_weeks: tuple[int, int]  # [start, end) der Wochen des Kalenderjahres 2026
    table: str

    @property
    def remaining_days_rounded(self) -> int:
        return round_to_hundred(self.remaining_days)


def compute(birth: date, today: date, table: str) -> Lifetime:
    lived_days = (today - birth).days
    remaining_days = remaining_years(exact_age(birth, today), table) * DAYS_PER_YEAR
    lived_weeks = lived_days // 7
    total_weeks = max(lived_weeks + 1, math.ceil((lived_days + remaining_days) / 7))
    start = max(0, (date(YEAR, 1, 1) - birth).days // 7)
    end = max(start, (date(YEAR, 12, 31) - birth).days // 7 + 1)
    return Lifetime(lived_days, remaining_days, lived_weeks, total_weeks, (start, end), table)
