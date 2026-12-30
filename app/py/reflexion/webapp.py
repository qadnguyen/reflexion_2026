"""Schnittstelle zur JS-Brücke. Alle Ein- und Ausgaben sind JSON-Strings.

Antwort-Format (``Response``):
``{"main": html, "nav": html, "regions_only": bool, "navigated": bool, "save": bool, "error": str|null}``
- ``main``: neuer Inhalt des Hauptbereichs; bei ``regions_only`` tauscht JS nur
  die ``[data-region]``-Blöcke aus (Fokus im Eingabefeld bleibt erhalten).
- ``navigated``: Schrittwechsel → JS scrollt nach oben und fokussiert die Überschrift.
- ``save``: Dokument hat sich geändert → JS speichert (verschlüsselt, entprellt).
"""

from __future__ import annotations

import copy
import json
from datetime import date
from typing import Any, Callable

from . import kapitel1, kapitel2, kapitel3, kapitel4, kapitel5, kapitel6, lists, report  # noqa: F401  (registrieren Schritte, Felder, Aktionen)
from .chapters import CHAPTERS, get_chapter
from .model import Doc, ModelError, new_document, normalize, touch
from .registry import ACTIONS, FIELDS
from .views import Context, chapter_nav, step_view

MAX_IMPORT_BYTES = 5 * 1024 * 1024


class App:
    def __init__(self, doc: Doc, today: date) -> None:
        self.doc = doc
        self.today = today

    @property
    def ctx(self) -> Context:
        return Context(self.doc, self.today)

    def render(self, *, regions_only: bool = False, save: bool = False, navigated: bool = False,
               error: str | None = None) -> dict[str, Any]:
        return {"main": str(step_view(self.ctx)), "nav": str(chapter_nav(self.doc)),
                "regions_only": regions_only, "navigated": navigated, "save": save, "error": error}

    # --- Navigation ------------------------------------------------------
    def goto(self, chapter_id: str, step_id: str | None = None) -> None:
        chapter = get_chapter(chapter_id)
        step = chapter.steps[chapter.step_index(step_id or "")] if step_id else chapter.steps[0]
        self.doc["ui"]["current"] = {"chapter": chapter.id, "step": step.id}

    def move(self, delta: int) -> None:
        current = self.doc["ui"]["current"]
        chapter = get_chapter(current["chapter"])
        index = chapter.step_index(current["step"]) + delta
        if 0 <= index < len(chapter.steps):
            self.goto(chapter.id, chapter.steps[index].id)
        elif index < 0 and chapter.number > 1:
            previous = CHAPTERS[chapter.number - 2]
            self.goto(previous.id, previous.steps[-1].id)

    def finish_chapter(self) -> None:
        chapter = get_chapter(self.doc["ui"]["current"]["chapter"])
        self.doc["ui"]["chapters"][chapter.id] = "fertig"
        if chapter.number < len(CHAPTERS):
            self.goto(CHAPTERS[chapter.number].id)

    # --- Ereignisse --------------------------------------------------------
    def action(self, name: str, arg: str | None) -> dict[str, Any]:
        builtin: dict[str, Callable[[], None]] = {
            "goto": lambda: self.goto(arg or ""),
            "next": lambda: self.move(1),
            "back": lambda: self.move(-1),
            "finish_chapter": self.finish_chapter,
        }
        if name in builtin:
            builtin[name]()
            return self.render(save=True, navigated=True)
        handler = ACTIONS.get(name)
        if handler is None:
            return self.render(error=f"Unbekannte Aktion: {name}")
        try:
            navigated = bool(handler(self.ctx, arg))
        except ModelError as exc:
            return self.render(error=str(exc))
        touch(self.doc, self.doc["ui"]["current"]["chapter"])
        return self.render(save=True, navigated=navigated)

    def field(self, name: str, value: object, arg: str | None) -> dict[str, Any]:
        prefix, _, rest = name.partition(".")
        handler = FIELDS.get(prefix)
        if handler is None:
            return self.render(regions_only=True, error=f"Unbekanntes Feld: {name}")
        try:
            handler(self.ctx, rest, value, arg)
        except ModelError as exc:
            return self.render(regions_only=True, error=str(exc))
        touch(self.doc, self.doc["ui"]["current"]["chapter"])
        return self.render(regions_only=True, save=True)


def parse_document(text: str | None) -> Doc:
    """Klartext-Dokument aus JSON (leer → neues Dokument). Für Start und Import."""
    if not text:
        return new_document()
    if len(text.encode("utf-8")) > MAX_IMPORT_BYTES:
        raise ModelError("Die Datei ist zu groß.")
    try:
        raw = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ModelError("Die Datei ist kein gültiges JSON.") from exc
    return normalize(raw)


# --- Modulweite Funktionen für die JS-Brücke --------------------------------
_app: App | None = None


def _current() -> App:
    if _app is None:
        raise RuntimeError("App ist nicht gestartet.")
    return _app


def start(doc_json: str | None, today_iso: str) -> str:
    global _app
    app = App(parse_document(doc_json), date.fromisoformat(today_iso))
    response = json.dumps(app.render(navigated=True))
    _app = app  # erst nach erfolgreichem Rendern übernehmen (kein halb geladenes Dokument)
    return response


def action(name: str, arg: str | None = None) -> str:
    return json.dumps(_current().action(name, arg))


def field(name: str, value: object, arg: str | None = None) -> str:
    return json.dumps(_current().field(name, value, arg))


def report_html() -> str:
    app = _current()
    return str(report.report_html(app.doc, app.today))


def document_json() -> str:
    return json.dumps(_current().doc, ensure_ascii=False)


def validate_import(text: str) -> str:
    """Prüft ein lesbares Backup; Antwort ``{"ok": bool, "document"|"error": ...}``."""
    try:
        doc = parse_document(text)
    except ModelError as exc:
        return json.dumps({"ok": False, "error": str(exc)})
    try:
        _smoke_render(doc, date.today())
    except Exception:  # noqa: BLE001 – jede Ausnahme heißt: Datei passt nicht zum Schema
        return json.dumps({"ok": False, "error": "Die Datei enthält ungültige oder beschädigte Daten."})
    return json.dumps({"ok": True, "document": json.dumps(doc, ensure_ascii=False)})


def _smoke_render(doc: Doc, today: date) -> None:
    """Rendert jeden Schritt und den Bericht einmal probeweise (Security-Review R1, Befund I-1).

    Verhindert, dass ein manipuliertes oder beschädigtes Backup übernommen und gespeichert wird
    und die App danach beim Entsperren nicht mehr startet.
    """
    app = App(copy.deepcopy(doc), today)
    for chapter in CHAPTERS:
        for step in chapter.steps:
            app.goto(chapter.id, step.id)
            app.render()
    report.report_html(app.doc, today)
