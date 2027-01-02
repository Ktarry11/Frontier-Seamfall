"""Every ending you've ever seen, in any game. Kept next to the save, so starting again doesn't lose it."""
import json

from . import save

CHAPTERS = (
    ("Chapter 1", "The Weatherman", (("truth", "Everybody knows"), ("secret", "Walter's secret"))),
    ("Chapter 2", "Black Ink", (("let go", "Let him go"), ("after", "Isla goes after him"), ("ask", "Not yet"))),
    ("Chapter 3", "Stone and Salt", (("take", "Out of the city"), ("hide", "One more month"), ("give", "Theirs to read"))), ("Chapter 4", "Wanted", (("forget", "They voted for it"), ("ashes", "It burns blue"), ("aloud", "Everybody's name"))), ("Chapter 5", "The Weight of It", (("hold", "An hour each"), ("land", "A longer table"), ("cut", "Every door shut"))), ("Chapter 6", "", ()),
)
KNOWN = {k for _, _, some in CHAPTERS for k, _ in some}


def _file():
    return save.FILE.with_name("endings.json")


def seen():
    try:
        return KNOWN & set(json.loads(_file().read_text()))
    except (OSError, ValueError, TypeError):
        return set()


def mark(key):
    try:
        _file().write_text(json.dumps(sorted(seen() | {key})))
    except OSError:
        pass
