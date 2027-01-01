"""The big ones."""
import random

import pytest

from seamfall import ai, art, lowbridge
from seamfall.bosses import BOSSES
from seamfall.lowbridge import PLACES, Story
from seamfall.party import hireling, new_party
from seamfall.skills import TAME
from test_menus import app, press  # noqa: F401


@pytest.mark.parametrize("name", BOSSES)
def test_bosses_are_hard_but_fair(name):
    boss, wins = BOSSES[name], []
    for n in (4, 6):
        for seed in range(5):
            party = new_party(boss.level + 1) + [hireling(i, boss.level + 1) for i in range(n - 3)]
            for p in party:
                p.classes[p.job][0] = min(20, boss.level)
            b, r = lowbridge.stocked(lowbridge.boss_fight(boss, party), name, party, 1, True).build(None, party), random.Random(seed)
            big = next(u for u in b.units if u.id == boss.art)
            assert big.name == name and len(b.side("foe")) == len(boss.friends) + 1 and len({u.id for u in b.units}) == len(b.units)
            big.hp = 1
            assert big not in [next((u for u in b.units if u.pos == p), None) for p in b.targets(b.side("squad")[0], TAME)], "Nobody keeps one"
            big.hp = big.max_hp
            for u in b.units:
                u.ct += r.uniform(0, 60)
            while not b.result and b.turns < 500:
                if b.next_turn().up:
                    ai.take_turn(b)
            wins.append(b.result)
    print(name, wins.count("won"))
    assert 3 <= wins.count("won"), wins
    assert all((art.ROOT / "sprites" / boss.art / f"{d}.png").exists() for d in ("down", "left", "right", "up"))


def test_a_boss_turns_up_when_you_are_ready_and_only_once(app):
    st = app.story = Story(new_party(5), 1, "pines", None, {"ford", "town", "pines"})
    assert not st.boss("pines")
    for p in st.party:
        p.level = 9
    assert st.boss("pines").name == "Broodmother" and not st.boss("ford")
    app.map()
    app.scene.draw()
    press(app, "Fight the Boss")
    assert app.scene.fight.goal == "Defeat the Broodmother"
    app.scene.begin()
    app.scene.draw()
    gold = st.gold
    app.scene.go_on(None)
    app.scene.draw()
    assert "beat Broodmother" in st.talked and not st.boss("pines") and st.gold > gold and "dagger_s" in st.bag
    assert all(b.place in PLACES for b in BOSSES.values())
