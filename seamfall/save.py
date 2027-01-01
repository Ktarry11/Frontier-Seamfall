"""Remembers which fight you're on and what you saved. Kept in save.json next to the game."""
import json
import pathlib

from .party import new_party, pack, unpack
from .scenario import FIGHTS, SAVED

FILE = pathlib.Path(__file__).resolve().parents[1] / "save.json"


def load():
    """(which fight is next, what was saved, the party), or None if there's nothing to go back to."""
    try:
        d = json.loads(FILE.read_text())
        n, saved = d["fight"], d.get("saved")
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None
    if type(n) is not int or not 0 < n <= len(FIGHTS) or saved not in (None, *SAVED):
        return None
    rows = d.get("party")
    return n, saved, unpack(rows) if isinstance(rows, list) else new_party()


def store(n, saved, party):
    try:
        FILE.write_text(json.dumps({"fight": n, "saved": saved, "party": pack(party)}))
    except OSError:
        pass
