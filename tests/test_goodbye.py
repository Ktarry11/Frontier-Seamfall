"""The end of the Copper Hill."""
import itertools
import random

import pytest

from seamfall import ai
from seamfall.lowbridge import PLACES
from seamfall.party import first_party
from seamfall.scenario import beat, start_ambush

THREE = ("hugo", "wyatt", "oliver")


def hill():
    b = PLACES["hill"].fight.build(None, first_party())
    for u in b.side("foe"):
        u.hp = 0
    start_ambush(b)
    return b


def test_every_order_has_its_own_goodbye():
    for a, b, c in itertools.permutations(THREE):
        said = [beat("down", a, (b, c)), beat("down", b, (c,)), beat("alone", c, ()), beat("thrown", c, ()), beat("down", c, ())]
        assert all(said)
        assert {w for w, _ in said[0]} >= {a, b} and {w for w, _ in said[1]} == {b, c}
    for mate in ("wyatt", "oliver"):
        assert {w for w, _ in beat("save", "hugo", (mate,))} == {"hugo", mate}


@pytest.mark.parametrize("seed", range(40))
def test_they_always_lose_and_nobody_goes_quietly(seed):
    b, r = hill(), random.Random(seed)
    for u in b.units:
        u.ct = r.uniform(0, 40)
    beats = []
    while not b.result:
        assert b.turns < 120, "It has to end"
        b.next_turn()
        if b.active:
            ai.take_turn(b)
        beats += [e[1:] for e in b.events if e[0] == "beat"]
        b.events.clear()
    assert b.result == "ambush" and b.saved
    assert sum(1 for k, *_ in beats if k in ("down", "save")) == 3
    assert all(beat(*one) for one in beats)


def test_hugo_makes_the_save():
    b = hill()
    hugo, wyatt, oliver, him = b.units
    wyatt.status["saver"] = "hugo"
    b.active, b.acted = him, False
    him.pos = (wyatt.pos[0], wyatt.pos[1] - 1)
    b.use(him.skills[0], wyatt.pos)
    assert not hugo.up and wyatt.hp == wyatt.max_hp and oliver.up
    assert any(e[:2] == ("beat", "save") for e in b.events)


def test_light_and_rope_work_on_him():
    b = hill()
    hugo, wyatt, oliver, him = b.units
    b.active, was = oliver, him.ct
    him.pos = (oliver.pos[0], oliver.pos[1] - 2)
    b.use(oliver.skills[0], him.pos)
    assert him.ct == was - 100
    b.active, b.acted = wyatt, False
    b.use(wyatt.skills[0], oliver.pos)
    assert "hidden" in oliver.status and abs(oliver.pos[0] - wyatt.pos[0]) + abs(oliver.pos[1] - wyatt.pos[1]) == 1


def test_people_talk_between_turns_and_only_once():
    from seamfall.lowbridge import ALL
    for f in ALL:
        b, seen, told = f.build(), set(), 0
        assert f.moments
        for u in b.side("foe"):
            u.hp = max(1, u.max_hp // 4)
        b.turns, b.copper = 50, 1
        while m := f.moment(b, seen):
            seen.add(m[0])
            told += 1
        assert told <= len(f.moments)
        for u in b.side("squad"):           # nobody talks once they're down
            u.hp = 0
        m = f.moment(b, set())
        assert not m or not {w for w, *_ in m[1]} & {u.id for u in b.side("squad")}
