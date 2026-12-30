"""Registrierung von Aktionen (Knöpfe) und Feld-Handlern (Eingaben) durch die Kapitel-Module.

Nur registrierte Namen werden von ``webapp`` angenommen (Whitelist).
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Callable

if TYPE_CHECKING:
    from .views import Context

# Rückgabe True = Navigation (JS scrollt nach oben und fokussiert die Überschrift)
ActionHandler = Callable[["Context", "str | None"], "bool | None"]
FieldHandler = Callable[["Context", str, object, "str | None"], None]

ACTIONS: dict[str, ActionHandler] = {}
FIELDS: dict[str, FieldHandler] = {}


def action(name: str) -> Callable[[ActionHandler], ActionHandler]:
    def decorator(func: ActionHandler) -> ActionHandler:
        ACTIONS[name] = func
        return func
    return decorator


def field(prefix: str) -> Callable[[FieldHandler], FieldHandler]:
    def decorator(func: FieldHandler) -> FieldHandler:
        FIELDS[prefix] = func
        return func
    return decorator


def arg_index(arg: str | None) -> int:
    """Listen-Index aus ``data-arg``; ungültig → -1."""
    try:
        return int(arg) if arg is not None else -1
    except ValueError:
        return -1
