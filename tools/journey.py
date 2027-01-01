"""Plays from the start to the Lower Road with the computer on both sides, levelling up on the way.

    python tools/journey.py [times]"""
import collections
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from seamfall import ai
from seamfall.lowbridge import PLACES, Story
from seamfall.party import FOR_WINNING, first_party


def play(build, party, r, saved=None):
    b = build(saved, party)
    for u in b.units:
        u.ct += r.uniform(0, 60)
    while not b.result and b.turns < 400:
        if b.next_turn().up:
            ai.take_turn(b)
    return b


def journey(seed, way):
    r, st, tries = random.Random(seed), Story(first_party()), {}
    for place in way:
        for n in range(1, 30):
            b = play(PLACES[place].fight.build, st.party, r, "map")
            if b.result == "won":
                break
        tries[place] = (n, round(sum(p.level for p in st.party) / 3, 1))
        for p in st.party:
            p.gain(b.earned.get(p.id, 0) + FOR_WINNING)
        st.win(place)
        if place == "hill":
            st.move_on()
    return tries


if __name__ == "__main__":
    times = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for way in (("ford", "pines", "hill", "road"), ("ford", "orchard", "pines", "quarry", "hill", "road")):
        runs = [journey(s, way) for s in range(times)]
        for p in way:
            print(f"{PLACES[p].name:16} won first time {sum(t[p][0] == 1 for t in runs) * 100 // times}%, level {sum(t[p][1] for t in runs) / times:.1f}")
        print()
