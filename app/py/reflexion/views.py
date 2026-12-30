"""Rahmen der Oberfläche: Kapitel-Leiste, Schritt-Rahmen mit Weiter/Zurück.

Kapitel-Module registrieren ihre Schritte über ``register_step``.
Bereiche mit ``data-region`` werden nach einer Eingabe aktualisiert, ohne dass
das gerade bearbeitete Feld ersetzt wird – Eingabefelder gehören daher nie in eine Region.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Callable

from .chapters import CHAPTERS, Chapter, get_chapter
from .forms import button
from .markup import Markup, h, join
from .model import Doc
from .texts import t


@dataclass(frozen=True)
class Context:
    doc: Doc
    today: date


StepRenderer = Callable[[Context], Markup]
_STEPS: dict[tuple[str, str], StepRenderer] = {}


def register_step(chapter_id: str, step_id: str) -> Callable[[StepRenderer], StepRenderer]:
    def decorator(func: StepRenderer) -> StepRenderer:
        _STEPS[(chapter_id, step_id)] = func
        return func
    return decorator


def region(name: str, *children: object) -> Markup:
    return h("div", {"data-region": name}, *children)  # type: ignore[arg-type]


STATE_ICONS = {"offen": "○", "begonnen": "◐", "fertig": "✓"}


def help_details(text: str | None) -> Markup:
    """Hilfetext, eingeklappt (ohne ⓘ-Symbol, das an der Emoji-Schrift hängt – UX W8)."""
    if not text:
        return Markup("")
    return h("details", {"class_": "help"}, h("summary", None, "Hilfe"), h("p", None, text))


def chapter_nav(doc: Doc) -> Markup:
    states = doc["ui"]["chapters"]
    current = doc["ui"]["current"]["chapter"]
    items = []
    for chapter in CHAPTERS:
        state = states.get(chapter.id, "offen")
        items.append(h("li", {"class_": f"chapter state-{state}"},
                       h("button", {"type": "button", "data-action": "goto", "data-arg": chapter.id,
                                    "aria-current": "step" if chapter.id == current else None},
                         h("span", {"class_": "num"}, chapter.number),
                         h("span", {"class_": "title"}, chapter.title),
                         h("span", {"class_": "state-icon", "aria-hidden": "true"}, STATE_ICONS[state]),
                         h("span", {"class_": "sr-only"}, t(f"nav.state.{state}")))))
    return h("ol", None, join(items))


def _step_buttons(chapter: Chapter, index: int) -> Markup:
    back = button("← " + t("nav.back"), "back") if index > 0 or chapter.number > 1 else Markup("")
    is_last = index == len(chapter.steps) - 1
    if not is_last:
        forward = button(t("nav.next") + " →", "next", kind="primary")
    elif chapter.number < len(CHAPTERS):
        following = CHAPTERS[chapter.number]
        forward = button(t("nav.next_chapter", n=following.number, title=following.title) + " →",
                         "finish_chapter", kind="primary")
    else:
        forward = button(t("nav.finish_chapter"), "finish_chapter", kind="primary")
    return h("div", {"class_": "step-nav"}, back, forward)


def step_view(ctx: Context) -> Markup:
    current = ctx.doc["ui"]["current"]
    chapter = get_chapter(current["chapter"])
    index = chapter.step_index(current["step"])
    step = chapter.steps[index]
    renderer = _STEPS.get((chapter.id, step.id))
    body = renderer(ctx) if renderer else h("p", {"class_": "placeholder"}, t("placeholder.step"))
    return h("article", {"class_": "step", "data-chapter": chapter.id, "data-step": step.id},
             h("p", {"class_": "eyebrow"},
               f"Kapitel {chapter.number} · {chapter.title} · ",
               t("nav.step_of", n=index + 1, total=len(chapter.steps))),
             h("h1", {"tabindex": "-1", "class_": "step-title", "id": "step-title"}, step.title),
             body,
             _step_buttons(chapter, index))
