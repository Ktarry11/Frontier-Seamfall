"""What the player has picked. Kept in settings.json next to the game."""
import json
import pathlib

FILE = pathlib.Path(__file__).resolve().parents[1] / "settings.json"
SPEEDS = (1, 2, 3)
TEXT = ("Instant", "Normal", "Fast")         # how quickly people's words appear
HARD = (("Easy", "For the story", .78, .82, 1), ("Normal", "A fair fight", 1, 1, 1), ("Hard", "For people who like to plan. 25% more gold", 1.2, 1.12, 1.25),
        ("Unbound", "You'll lose a lot. 50% more gold", 1.4, 1.25, 1.5))        # name, what it says, enemy health, enemy damage, gold
DEFAULTS = {"speed": 1, "grid": True, "fullscreen": False, "pixels": True, "light": True, "text": 1, "hard": 1}
now = dict(DEFAULTS)


def load():
    try:
        saved = json.loads(FILE.read_text())
        now.update({k: saved[k] for k in DEFAULTS if type(saved.get(k)) is type(DEFAULTS[k])})
    except (OSError, ValueError, AttributeError):
        pass
    if now["speed"] not in SPEEDS:
        now["speed"] = 1
    if now["text"] not in range(len(TEXT)):
        now["text"] = 1
    if now["hard"] not in range(len(HARD)):
        now["hard"] = 1


def save():
    try:
        FILE.write_text(json.dumps(now))
    except OSError:
        pass            # a folder you can't write to shouldn't stop the game
