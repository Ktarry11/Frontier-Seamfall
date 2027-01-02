"""Which of the five endings you're heading for. Every choice leans towards some of them, and the later ones count for more.

The game never shows the score, and none of the five is the best one. It's worked out from the choices you've made,
so it works for games that were started before this was here. The endings themselves are in docs/design.md."""
ENDINGS = ("truth", "quiet", "line", "stay", "road")
WEIGHT = {0: 1, 1: 2, 2: 2, 3: 3, 4: 3, 5: 4, 6: 4}                # what a choice in each chapter is worth
# choice -> (chapter, what it leans towards, and how strongly)
LEANS = {
    "truth": (1, {"truth": 2, "road": 1}), "secret": (1, {"quiet": 2, "line": 1}),
    "burn": (2, {"quiet": 1, "stay": 1}), "warn": (2, {"truth": 1, "line": 1}), "safe": (2, {"quiet": 1, "line": 1}), "know": (2, {"truth": 1, "road": 1}),
    "let go": (2, {"road": 2, "quiet": 1}), "after": (2, {"truth": 2, "stay": 1}), "ask": (2, {"line": 2, "stay": 1}),
    "villagers": (3, {"truth": 1, "stay": 1}), "wakeful": (3, {"road": 1, "quiet": 1}), "hand": (3, {"quiet": 1, "stay": 1}), "bring": (3, {"line": 1, "road": 1}),
    "take": (3, {"stay": 2, "road": 1}), "hide": (3, {"quiet": 2, "line": 1}), "give": (3, {"truth": 2, "line": 1}),
    "press burned": (4, {"quiet": 1, "stay": 1}), "press kept": (4, {"truth": 1, "line": 1}),
    "forget": (4, {"quiet": 2, "line": 1}), "ashes": (4, {"road": 2, "stay": 1}), "aloud": (4, {"truth": 2, "stay": 1}),
    "hold": (5, {"stay": 2, "truth": 1}), "land": (5, {"road": 2, "truth": 1}), "cut": (5, {"line": 2, "quiet": 1}),
}


def score(talked):
    """Points for each ending, from every choice so far."""
    out, last = dict.fromkeys(ENDINGS, 0), {}
    for key, (chapter, leans) in LEANS.items():
        if f"chose {key}" in talked:
            for e, n in leans.items():
                out[e] += n * WEIGHT[chapter]
                last[e] = max(last.get(e, 0), chapter)
    return out, last


def leading(talked):
    """The ending you'd get now. If two are level, it's the one you leaned towards most recently."""
    points, last = score(talked)
    return max(ENDINGS, key=lambda e: (points[e], last.get(e, 0))) if any(points.values()) else None
