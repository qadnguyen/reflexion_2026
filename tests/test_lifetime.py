import xml.etree.ElementTree as ET
from datetime import date

import pytest

from reflexion import charts, lifetime

# Kontrollwerte aus docs/konzept_kapitel.md (ex in Jahren, Tafel 2023/2025)
CONTROL = [
    (0, 78.82, 83.43, 81.13), (30, 49.55, 53.96, 51.76), (45, 35.17, 39.33, 37.25),
    (60, 21.87, 25.40, 23.64), (65, 17.97, 21.10, 19.54), (80, 8.20, 9.73, 8.97), (100, 1.76, 2.01, 1.89),
]


@pytest.mark.parametrize("age,male,female,mean", CONTROL)
def test_control_values(age, male, female, mean):
    assert lifetime.remaining_years(age, "male") == pytest.approx(male, abs=0.006)
    assert lifetime.remaining_years(age, "female") == pytest.approx(female, abs=0.006)
    assert lifetime.remaining_years(age, "mean") == pytest.approx(mean, abs=0.011)


def test_linear_interpolation_between_ages():
    e30, e31 = lifetime.table_values("female")[30:32]
    assert lifetime.remaining_years(30.25, "female") == pytest.approx(e30 + 0.25 * (e31 - e30))


def test_beyond_table_uses_last_value():
    assert lifetime.remaining_years(107.3, "male") == lifetime.table_values("male")[100]


@pytest.mark.parametrize("gender,setting,expected", [
    ("female", "male", "female"), ("male", "mean", "male"), ("diverse", "female", "female"),
    ("not_specified", "auto", "mean"), (None, None, "mean"),
])
def test_choose_table(gender, setting, expected):
    assert lifetime.choose_table(gender, setting) == expected


def test_exact_age_and_birthday_today():
    assert lifetime.exact_age(date(1990, 12, 19), date(2026, 12, 19)) == 36
    assert lifetime.exact_age(date(1990, 6, 19), date(2026, 12, 19)) == pytest.approx(36.5, abs=0.01)
    assert lifetime.exact_age(date(2000, 2, 29), date(2026, 2, 28)) < 26


def test_compute_rounding_and_weeks():
    life = lifetime.compute(date(1996, 12, 19), date(2026, 12, 19), "female")
    assert life.lived_days == (date(2026, 12, 19) - date(1996, 12, 19)).days
    assert life.remaining_days_rounded % 100 == 0
    assert life.remaining_days_rounded == lifetime.round_to_hundred(53.9578 * 365.25)
    assert life.total_weeks > life.lived_weeks
    start, end = life.year_weeks
    assert end - start in (52, 53, 54)


def test_born_in_2026_and_very_old():
    baby = lifetime.compute(date(2026, 12, 1), date(2026, 12, 19), "mean")
    assert baby.year_weeks[0] == 0 and baby.lived_weeks == 2
    old = lifetime.compute(date(1920, 1, 1), date(2026, 12, 19), "male")
    assert old.remaining_days == pytest.approx(lifetime.table_values("male")[100] * 365.25)


@pytest.mark.parametrize("show_remaining", [True, False])
def test_lifetime_svg_is_wellformed_and_accessible(show_remaining):
    life = lifetime.compute(date(1990, 5, 17), date(2026, 12, 19), "female")
    svg = charts.lifetime_svg(life, show_remaining=show_remaining)
    root = ET.fromstring(svg)
    ns = "{http://www.w3.org/2000/svg}"
    assert root.get("role") == "img" and root.get("aria-label")
    assert root.find(f"{ns}title") is not None and root.find(f"{ns}desc") is not None
    assert "style=" not in svg
    assert ("statistisch verbleibend" in svg) is show_remaining
