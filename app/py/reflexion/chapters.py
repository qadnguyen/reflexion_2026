"""Kapitel und Schritte der Reflexion (Reihenfolge = Ablauf in der App)."""

from __future__ import annotations

from dataclasses import dataclass

MONTH_NAMES = (
    "Januar", "Februar", "März", "April", "Mai", "Juni",
    "Juli", "August", "September", "Oktober", "November", "Dezember",
)


@dataclass(frozen=True)
class Step:
    id: str
    title: str


@dataclass(frozen=True)
class Chapter:
    id: str
    number: int
    title: str
    steps: tuple[Step, ...]

    def step_index(self, step_id: str) -> int:
        """Index des Schritts; unbekannte Schritte landen am Anfang."""
        for index, step in enumerate(self.steps):
            if step.id == step_id:
                return index
        return 0


CHAPTERS: tuple[Chapter, ...] = (
    Chapter("ich_ort", 1, "Ich & Ort", (
        Step("ueber_dich", "Über dich"),
        Step("erwartungen", "Erwartungen an 2026"),
        Step("lebenszeit", "Lebenszeit"),
        Step("orte", "Orte 2026"),
    )),
    Chapter("lebensbereiche", 2, "Lebensbereiche", (
        Step("auswahl", "Deine Lebensbereiche"),
        Step("lebensrad", "Lebensrad"),
    )),
    Chapter("menschen", 3, "Menschen", (
        Step("innerer_kreis", "Innerer Kreis"),
        Step("kreise", "Deine Kreise"),
        Step("menschen", "Menschen je Kreis"),
        Step("distanz", "Gefühlte Distanz"),
        Step("netzwerk", "Dein Netzwerk"),
        Step("reflexion", "Was fällt dir auf?"),
    )),
    Chapter("monate", 4, "Monate", (
        Step("einstieg", "Dein Jahr, Monat für Monat"),
        *(Step(f"{n:02d}", name) for n, name in enumerate(MONTH_NAMES, start=1)),
        Step("jahresband", "Dein Jahresband"),
    )),
    Chapter("dankbarkeit", 5, "Dankbarkeit", (
        Step("ueberblick", "Dein Jahr auf einen Blick"),
        Step("erwartet", "Erwartet und eingetreten"),
        Step("dank", "Wofür bist du dankbar?"),
        Step("ueberraschung", "Was überrascht dich?"),
    )),
    Chapter("wuensche_2027", 6, "Wünsche 2027", (
        Step("wuensche", "Was wünschst du dir für 2027?"),
        Step("abschlusskarte", "Deine Abschlusskarte"),
    )),
)

CHAPTER_IDS: tuple[str, ...] = tuple(c.id for c in CHAPTERS)
CHAPTER_STATES = ("offen", "begonnen", "fertig")


def get_chapter(chapter_id: str) -> Chapter:
    for chapter in CHAPTERS:
        if chapter.id == chapter_id:
            return chapter
    return CHAPTERS[0]
