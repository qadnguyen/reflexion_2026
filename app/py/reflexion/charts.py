"""SVG-Grafiken als Strings (selbst gezeichnet, keine Bibliotheken).

Regeln: role="img" + <title>/<desc>, Farben nur über CSS-Klassen (CSP: keine style-Attribute),
alle Texte escaped (über ``markup.h``), Beschriftung direkt an der Grafik.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence

from . import icons
from .lifetime import WEEKS_PER_ROW, Lifetime
from .markup import Markup, h, join


def _num(value: float) -> str:
    return f"{value:.1f}".rstrip("0").rstrip(".")


def svg(width: float, height: float, title: str, desc: str, *children: object,
        css_class: str = "") -> Markup:
    return h("svg", {"xmlns": "http://www.w3.org/2000/svg", "viewBox": f"0 0 {_num(width)} {_num(height)}",
                     "role": "img", "aria-label": title, "class_": css_class or None},
             h("title", None, title), h("desc", None, desc), *children)  # type: ignore[arg-type]


def text(x: float, y: float, content: object, *, anchor: str = "start", css_class: str | None = None,
         size: float | None = None) -> Markup:
    return h("text", {"x": _num(x), "y": _num(y), "text-anchor": anchor, "class_": css_class,
                      "font-size": _num(size) if size else None}, content)  # type: ignore[arg-type]


# --- Lebenszeit -------------------------------------------------------------

CELL = 9
GAP = 2
LEFT = 44
TOP = 34


def _cells_path(weeks: range) -> str:
    """Ein Pfad mit allen Kästchen einer Kategorie (statt tausender <rect>)."""
    parts = []
    for week in weeks:
        row, col = divmod(week, WEEKS_PER_ROW)
        x = LEFT + col * (CELL + GAP)
        y = TOP + row * (CELL + GAP)
        parts.append(f"M{x} {y}h{CELL}v{CELL}h-{CELL}z")
    return "".join(parts)


def lifetime_svg(life: Lifetime, *, show_remaining: bool) -> Markup:
    """Wochenraster: 52 Kästchen pro Zeile = 1 Lebensjahr; 2026 hervorgehoben."""
    total = life.total_weeks if show_remaining else life.lived_weeks + 1
    rows = math.ceil(total / WEEKS_PER_ROW)
    width = LEFT + WEEKS_PER_ROW * (CELL + GAP) + 8
    height = TOP + rows * (CELL + GAP) + 8
    start, end = life.year_weeks
    lived = [w for w in range(min(life.lived_weeks, total)) if not start <= w < end]
    in_2026 = [w for w in range(start, min(end, total))]
    remaining = range(max(life.lived_weeks, end) if show_remaining else total, total)
    labels = [text(LEFT - 6, TOP + row * (CELL + GAP) + CELL, row if row else "1", anchor="end",
                   css_class="muted", size=11)
              for row in range(rows) if row == 0 or row % 5 == 0]
    legend = join(
        h("rect", {"x": LEFT, "y": 8, "width": CELL, "height": CELL, "class_": "lived"}),
        text(LEFT + 14, 17, "gelebt", size=12),
        h("rect", {"x": LEFT + 80, "y": 8, "width": CELL, "height": CELL, "class_": "s2"}),
        text(LEFT + 94, 17, "2026", size=12),
        join(h("rect", {"x": LEFT + 150, "y": 8.5, "width": CELL - 1, "height": CELL - 1,
                        "class_": "remaining"}),
             text(LEFT + 164, 17, "statistisch verbleibend", size=12)) if show_remaining else None,
    )
    desc = (f"Wochenraster mit {WEEKS_PER_ROW} Wochen pro Zeile. {life.lived_weeks} Wochen gelebt"
            + (f", etwa {total - life.lived_weeks} Wochen statistisch verbleibend." if show_remaining else ".")
            + " Die Wochen des Jahres 2026 sind hervorgehoben.")
    return svg(width, height, "Deine Lebenszeit in Wochen", desc, legend,
               h("path", {"class_": "lived", "d": _cells_path(lived)}),
               h("path", {"class_": "s2", "d": _cells_path(in_2026)}),
               h("path", {"class_": "remaining", "d": _cells_path(remaining)}),
               join(labels), css_class="lifetime")


# --- Lebensrad ----------------------------------------------------------------

def _polar(cx: float, cy: float, r: float, angle: float) -> tuple[float, float]:
    return cx + r * math.sin(angle), cy - r * math.cos(angle)


def _wedge(cx: float, cy: float, r: float, a0: float, a1: float) -> str:
    x0, y0 = _polar(cx, cy, r, a0)
    x1, y1 = _polar(cx, cy, r, a1)
    large = 1 if a1 - a0 > math.pi else 0
    return f"M{_num(cx)} {_num(cy)}L{_num(x0)} {_num(y0)}A{_num(r)} {_num(r)} 0 {large} 1 {_num(x1)} {_num(y1)}Z"


def _short(label: str, limit: int = 22) -> str:
    return label if len(label) <= limit else label[: limit - 1] + "…"


def _two_lines(label: str, width: int) -> list[str]:
    """Bis zu zwei Zeilen à `width` Zeichen, an Wortgrenzen umbrochen; Rest mit …"""
    words, lines, current = label.split(), [], ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) <= width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    lines.append(current)
    if len(lines) > 2:
        lines = [lines[0], " ".join(lines[1:])]
    return [_short(line, width + 1) for line in lines]


def life_wheel_svg(areas: Sequence[tuple[str, int | None]], max_value: int = 10) -> Markup:
    """Ein Segment je Bereich, Radius = Wert. Unbewertete Bereiche: gestrichelter Umriss, Name grau."""
    width, height, radius = 760, 520, 200
    cx, cy = width / 2, height / 2
    step = 2 * math.pi / len(areas)
    rings = [h("circle", {"cx": cx, "cy": cy, "r": _num(radius * v / max_value), "class_": "grid"})
             for v in (2, 4, 6, 8, 10)]
    parts = []
    for index, (label, value) in enumerate(areas):
        a0, a1 = index * step, (index + 1) * step
        if value is None:
            parts.append(h("path", {"d": _wedge(cx, cy, radius, a0, a1), "class_": "unrated"}))
        else:
            parts.append(h("path", {"d": _wedge(cx, cy, radius * value / max_value, a0, a1),
                                    "class_": "s1 segment"}, h("title", None, f"{label}: {value}")))
        mid = (a0 + a1) / 2
        lx, ly = _polar(cx, cy, radius + 18, mid)
        anchor = "middle" if abs(math.sin(mid)) < 0.3 else ("start" if math.sin(mid) > 0 else "end")
        caption = f"{_short(label)} {value}" if value is not None else _short(label)
        parts.append(text(lx, ly + 5, caption, anchor=anchor, size=14,
                          css_class=None if value is not None else "muted"))
    rated = [(label, value) for label, value in areas if value is not None]
    if rated:
        top = max(rated, key=lambda item: item[1])
        desc = (f"Lebensrad mit {len(areas)} Bereichen, {len(rated)} bewertet. "
                f"Höchster Wert: {top[0]} {top[1]}. " +
                "; ".join(f"{label} {value}" for label, value in rated))
    else:
        desc = f"Lebensrad mit {len(areas)} Bereichen, noch keiner bewertet."
    spokes = [h("line", {"x1": cx, "y1": cy, "x2": _num(_polar(cx, cy, radius, i * step)[0]),
                         "y2": _num(_polar(cx, cy, radius, i * step)[1]), "class_": "grid"})
              for i in range(len(areas))]
    return svg(width, height, "Lebensrad 2026", desc, join(rings), join(spokes), join(parts),
               css_class="wheel")


# --- Jahresband ---------------------------------------------------------------

@dataclass(frozen=True)
class BandEvent:
    month: int           # 1–12
    text: str
    area: str | None     # Bereichsname oder None („ohne Bereich“)
    slot: int            # Farbslot 1–8, 0 = neutral


@dataclass(frozen=True)
class YearBand:
    moods: Sequence[tuple[int | None, str | None]]   # je Monat (Wert 1–10, Beschriftung)
    mottos: Sequence[str | None]
    events: Sequence[BandEvent]
    pins: Sequence[Sequence[str]]                    # Orte je Monat
    faces: Sequence[int | None] = ()                 # Gesicht 1–5 je Monat (Symbol statt Emoji)

    def is_empty(self) -> bool:
        return (not any(v is not None or lbl for v, lbl in self.moods) and not any(self.mottos)
                and not any(self.faces)
                and not self.events and not any(self.pins))


MONTH_SHORT = ("Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez")


def _mood_segments(points: list[tuple[float, float] | None]) -> list[str]:
    """Liniensegmente nur zwischen benachbarten vorhandenen Werten (Lücke statt Interpolation)."""
    segments, current = [], []
    for point in points + [None]:
        if point is None:
            if len(current) > 1:
                segments.append("M" + "L".join(f"{_num(x)} {_num(y)}" for x, y in current))
            current = []
        else:
            current.append(point)
    return segments


def year_band_svg(band: YearBand) -> Markup:
    left, col, top = 150, 70, 30
    curve_h = 150
    width = left + 12 * col + 10
    xs = [left + col * i + col / 2 for i in range(12)]
    y_of = lambda v: top + curve_h - (v - 1) / 9 * curve_h  # noqa: E731
    parts: list[Markup] = [text(xs[i], 18, MONTH_SHORT[i], anchor="middle", size=15) for i in range(12)]
    for v in (1, 5, 10):
        parts.append(h("line", {"x1": left, "x2": width - 10, "y1": _num(y_of(v)), "y2": _num(y_of(v)),
                                "class_": "grid"}))
        parts.append(text(left - 8, y_of(v) + 4, v, anchor="end", css_class="muted", size=14))
    parts.append(text(8, top + curve_h / 2, "Stimmung", size=15))
    points = [(xs[i], y_of(v)) if v is not None else None for i, (v, _) in enumerate(band.moods)]
    for segment in _mood_segments(points):
        parts.append(h("path", {"d": segment, "class_": "mood-line"}))
    faces = list(band.faces) + [None] * (12 - len(band.faces))
    for i, (value, label) in enumerate(band.moods):
        if value is not None:
            parts.append(h("circle", {"cx": _num(xs[i]), "cy": _num(y_of(value)), "r": 6, "class_": "s1 mark"},
                           h("title", None, f"{MONTH_SHORT[i]}: {value}" + (f" ({label})" if label else ""))))
        y = y_of(value) - 16 if value is not None else top + curve_h / 2
        if faces[i]:
            parts.append(h("g", {"class_": "face", "transform": f"translate({_num(xs[i] - 10)} {_num(y - 12)}) "
                                                                 "scale(.84)"}, icons.face_shapes(faces[i])))
        elif label:
            parts.append(text(xs[i], y, _short(label, 12), anchor="middle", size=13))
    y = top + curve_h + 36
    parts.append(text(8, y, "Motto", size=15))
    for i, motto in enumerate(band.mottos):
        if motto:
            lines = _two_lines(motto, 9)
            parts.append(h("text", {"x": _num(xs[i]), "y": _num(y), "text-anchor": "middle", "font-size": 13},
                           join(h("tspan", {"x": _num(xs[i]), "dy": 0 if k == 0 else 15}, line)
                                for k, line in enumerate(lines)),
                           h("title", None, motto)))
    y += 15
    rows = sorted({(e.slot if e.area else 99, e.area) for e in band.events}, key=lambda r: r[0])
    y += 14
    for slot_order, area in rows:
        y += 26
        parts.append(text(8, y + 4, _short(area or "ohne Bereich", 18), size=13,
                          css_class=None if area else "muted"))
        parts.append(h("line", {"x1": left, "x2": width - 10, "y1": y, "y2": y, "class_": "grid"}))
        for month in range(1, 13):
            month_events = [e for e in band.events if e.month == month and e.area == area]
            for k, event in enumerate(month_events):
                cx = xs[month - 1] - (len(month_events) - 1) * 6 + k * 12
                slot = event.slot if 0 < event.slot <= 8 else 0
                parts.append(h("circle", {"cx": _num(cx), "cy": y, "r": 6, "class_": f"s{slot} mark"},
                               h("title", None, f"{MONTH_SHORT[month - 1]}: {event.text}")))
    if any(band.pins):
        y += 30
        parts.append(text(8, y + 4, "Orte", size=15))
        for i, places in enumerate(band.pins):
            if places:
                parts.append(h("path", {"d": f"M{_num(xs[i])} {y + 6}l-5 -9a6 6 0 1 1 10 0z", "class_": "pin"},
                               h("title", None, ", ".join(places))))
    height = y + 20
    filled = sum(1 for v, _ in band.moods if v is not None)
    desc = (f"Jahresband 2026: Stimmungskurve mit {filled} von 12 Monaten, "
            f"{sum(1 for m in band.mottos if m)} Mottos, {len(band.events)} Ereignisse.")
    return svg(width, height, "Dein Jahresband 2026", desc, join(parts), css_class="band")


# --- Netzwerk -------------------------------------------------------------------

@dataclass(frozen=True)
class NetNode:
    label: str        # Kürzel oder Nummer
    title: str        # Tooltip (voller Name oder Nummer)
    sector: int       # Index in sectors
    distance: float   # 0–10
    status: str       # contact_2026 | new_2026 | no_contact_2026 | deceased


RING_LABELS = ((2, "bis 2"), (4, "2–4"), (6, "4–6"), (8, "6–8"), (10, "8–10"))
MANY_NODES = 40


def _star(cx: float, cy: float, r: float) -> str:
    points = []
    for i in range(10):
        radius = r if i % 2 == 0 else r * 0.45
        angle = math.pi * i / 5
        points.append(f"{_num(cx + radius * math.sin(angle))} {_num(cy - radius * math.cos(angle))}")
    return "M" + "L".join(points) + "Z"


def _node_mark(x: float, y: float, status: str) -> Markup:
    if status == "new_2026":
        return h("path", {"d": _star(x, y, 8), "class_": "node"})
    css = {"no_contact_2026": "node hollow", "deceased": "node memory"}.get(status, "node")
    return h("circle", {"cx": _num(x), "cy": _num(y), "r": 5.5, "class_": css})


def network_svg(sectors: Sequence[str], nodes: Sequence[NetNode]) -> Markup:
    """Radialer Plot: Ich in der Mitte, Sektoren = Hauptkreise, Abstand = gefühlte Distanz."""
    size, inner, outer = 700, 30, 270
    cx = cy = size / 2
    radius_of = lambda d: inner + d / 10 * (outer - inner)  # noqa: E731
    count = max(len(sectors), 1)
    span = 2 * math.pi / count
    parts: list[Markup] = []
    for value, label in RING_LABELS:
        parts.append(h("circle", {"cx": cx, "cy": cy, "r": _num(radius_of(value)), "class_": "grid"}))
        parts.append(text(cx + 4, cy - radius_of(value) + 14, label, css_class="muted", size=11))
    for index, name in enumerate(sectors):
        if count > 1:
            x, y = _polar(cx, cy, outer, index * span)
            parts.append(h("line", {"x1": cx, "y1": cy, "x2": _num(x), "y2": _num(y), "class_": "grid"}))
        mid = (index + 0.5) * span
        lx, ly = _polar(cx, cy, outer + 24, mid)
        anchor = "middle" if abs(math.sin(mid)) < 0.3 else ("start" if math.sin(mid) > 0 else "end")
        parts.append(text(lx, ly + 5, _short(name, 20), anchor=anchor, size=13))
    for index in range(len(sectors)):
        members = sorted((n for n in nodes if n.sector == index), key=lambda n: n.distance)
        for k, node in enumerate(members):
            angle = index * span + span * (k + 1) / (len(members) + 1)
            x, y = _polar(cx, cy, radius_of(node.distance), angle)
            parts.append(h("g", {"class_": "person", "tabindex": "0"},
                           h("title", None, node.title), _node_mark(x, y, node.status),
                           text(x + 9, y + 4, node.label, size=12, css_class="label")))
    parts.append(h("circle", {"cx": cx, "cy": cy, "r": 16, "class_": "me"}))
    parts.append(text(cx, cy + 4, "Ich", anchor="middle", size=12, css_class="me-label"))
    desc = (f"Netzwerk mit {len(nodes)} Menschen in {len(sectors)} Kreisen. Abstand zur Mitte = gefühlte Distanz "
            "von 0 (nah) bis 10 (fern). Stern = neu 2026, hohler Kreis = kein Kontakt 2026, "
            "gestrichelt = in Erinnerung.")
    return svg(size, size, "Dein Netzwerk 2026", desc, join(parts),
               css_class="network many" if len(nodes) >= MANY_NODES else "network")


# --- Europa-Karte ---------------------------------------------------------------

@dataclass(frozen=True)
class MapPin:
    x: float
    y: float
    kind: str    # residence | home | trip | favorite
    title: str


PIN_LEGEND = (("residence", "Wohnort"), ("home", "Heimat"), ("trip", "Reise"), ("favorite", "Lieblingsort"))


def _pin_shape(x: float, y: float, kind: str) -> Markup:
    if kind == "residence":  # Haus
        d = f"M{_num(x - 6)} {_num(y + 5)}v-6l6 -6l6 6v6z"
        return h("path", {"d": d, "class_": "pin-home"})
    if kind == "home":  # Raute
        d = f"M{_num(x)} {_num(y - 7)}l6 7l-6 7l-6 -7z"
        return h("path", {"d": d, "class_": "pin-origin"})
    if kind == "favorite":  # Herz
        d = (f"M{_num(x)} {_num(y + 6)}l-6 -6a3.5 3.5 0 0 1 6 -4.5a3.5 3.5 0 0 1 6 4.5z")
        return h("path", {"d": d, "class_": "s8 pin-fav"})
    return h("circle", {"cx": _num(x), "cy": _num(y), "r": 5, "class_": "s1 pin-trip"})


def europe_map_svg(countries: Sequence[dict], width: float, height: float, pins: Sequence[MapPin]) -> Markup:
    order = {kind: i for i, (kind, _) in enumerate(PIN_LEGEND)}
    shapes = [h("path", {"d": c["d"], "class_": "land"}, h("title", None, c["name"])) for c in countries]
    marks = [h("g", {"class_": "pin", "tabindex": "0"}, h("title", None, pin.title), _pin_shape(pin.x, pin.y, pin.kind))
             for pin in sorted(pins, key=lambda p: order.get(p.kind, 9))]
    legend_y = height + 22
    legend = [join(_pin_shape(16 + i * 130, legend_y, kind), text(30 + i * 130, legend_y + 5, label, size=14))
              for i, (kind, label) in enumerate(PIN_LEGEND)]
    desc = f"Europakarte mit {len(pins)} markierten Orten: " + "; ".join(p.title for p in pins)
    return svg(width, height + 40, "Deine Orte 2026", desc, h("rect", {"width": _num(width), "height": _num(height),
                                                                         "class_": "sea"}),
               join(shapes), join(marks), join(legend), css_class="map")
