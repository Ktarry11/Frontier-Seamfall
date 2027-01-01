"""Plays each fight many times with the computer on both sides.

    python tools/sim.py [fights]
The rules have no dice, so each fight starts with slightly different health and turn order."""
import collections
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from seamfall import ai
from seamfall.lowbridge import ALL
from seamfall.scenario import SAVED


def fight(seed, careless=False, which=0, saved=None):
    r = random.Random(seed)
    b = ALL[which].build(saved)
    for u in b.units:
        u.ct += r.uniform(0, 60)
        u.hp = u.max_hp = round(u.max_hp * r.uniform(.95, 1.05))
    while not b.result and b.turns < 400:
        u = b.next_turn()
        if careless and u.side == "squad":
            u.skills = u.skills[:1]
        ai.take_turn(b)
    return b


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    for which, f in enumerate(ALL):
        for saved in (None, *SAVED) if f.id == "road" else (None,):
            for name, careless in (("every skill", False), ("basic attack", True)):
                done = [fight(s, careless, which, saved) for s in range(n)]
                wins = [b for b in done if b.result == "won"]
                print(f"{f.name}, {saved or 'nothing'} saved, {name}:", dict(collections.Counter(b.result for b in done)),
                      f"{sum(b.turns for b in wins) / max(1, len(wins)):.0f} turns, "
                      f"{sum(sum(u.up for u in b.side('squad')) for b in wins) / max(1, len(wins)):.1f} of 3 standing")
