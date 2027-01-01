import pytest
from seamfall import ai
from seamfall.rules import Battle, Tile, Unit
from seamfall.scenario import (BRACE, CHALLENGE, MEND, PIN, RAISE, SHOOT, SHOVE, STRIKE, STRIP, WARD, copper_hill)


def flat(w=7, d=7):
    return [[Tile(1) for _ in range(w)] for _ in range(d)]


def unit(id, side, pos, facing="down", **k):
    a = dict(hp=50, atk=10, mag=10, move=3, speed=10, skills=(STRIKE, SHOVE, SHOOT, PIN, CHALLENGE, BRACE, MEND, WARD, RAISE, STRIP))
    return Unit(id, id, "Test", side, "hugo", pos, facing=facing, **{**a, **k})


def duel(tiles=None, a=(2, 3), t=(3, 3), facing="left", extra=()):
    b = Battle(tiles or flat(), [unit("a", "squad", a, speed=20), unit("t", "foe", t, facing), *extra], 5)
    b.next_turn()
    return b, b.units[0], b.units[1]


def test_six_a_side_is_the_limit():
    six = [unit(f"s{i}", "squad", (i, 0)) for i in range(6)]
    Battle(flat(), six, 1)
    with pytest.raises(ValueError):
        Battle(flat(), six + [unit("s6", "squad", (6, 0))], 1)


@pytest.mark.parametrize("facing,amount", [("left", 10), ("up", 12), ("down", 12), ("right", 15)])
def test_facing(facing, amount):
    b, a, t = duel(facing=facing)
    assert b.damage(a, STRIKE, t)[0] == amount


def test_height_helps_and_hurts():
    g = flat(); g[3][2].h = 2
    b, a, t = duel(g)
    assert b.damage(a, STRIKE, t)[0] == 12
    assert b.damage(t, STRIKE, a)[0] < 10 * 1.5


def test_two_levels_is_too_far_for_a_sword_and_too_high_to_climb():
    g = flat(); g[3][3].h = 3
    b, a, t = duel(g)
    assert b.targets(a, STRIKE) == []
    assert (3, 2) in b.reachable(a) and (3, 3) not in b.reachable(a)


def test_shove_off_a_ledge():
    g = flat()
    for y in range(7):
        g[y][2].h = g[y][3].h = 3
    b, a, t = duel(g)
    want = b.damage(a, SHOVE, t)[0]
    b.use(SHOVE, t.pos)
    assert t.pos == (4, 3) and t.hp == 50 - want and want > 18


def test_shove_into_someone_hurts_both():
    b, a, t = duel(extra=(unit("o", "foe", (4, 3)),))
    b.use(SHOVE, t.pos)
    assert t.pos == (3, 3) and b.units[2].hp == 43


def test_shove_into_water_slows():
    g = flat(); g[3][4].kind = "water"
    b, a, t = duel(g)
    b.use(SHOVE, t.pos)
    assert "soaked" in t.status and b.walk_range(t) == 1


def test_cover_and_blocked_shots():
    g = flat(); g[3][3].kind = "wall"
    b, a, t = duel(g, a=(1, 3), t=(4, 3))
    assert "in cover" in b.damage(a, SHOOT, t)[1]
    g[3][3].kind = "grass"; g[3][2].h = 4
    assert b.targets(a, SHOOT) == []


def test_pin_and_challenge_last_one_turn():
    b, a, t = duel(a=(1, 3), t=(4, 3))
    b.use(PIN, t.pos); b.end_turn()
    b.active = t
    assert b.reachable(t) == {}
    b.end_turn()
    assert "pinned" not in t.status


def test_challenge_limits_targets():
    b, a, t = duel(extra=(unit("ally", "squad", (3, 4)),))
    b.use(CHALLENGE, t.pos)
    assert b.targets(t, STRIKE) == [a.pos]


def test_brace_ends_on_your_next_turn():
    b, a, t = duel()
    b.use(BRACE, a.pos)
    assert b.damage(t, STRIKE, a)[0] <= 8
    b.end_turn()
    while b.next_turn() is not a:
        b.end_turn()
    assert "braced" not in a.status


def test_ward_then_down_then_raise():
    b, a, t = duel(extra=(unit("o", "squad", (2, 4), hp=5),))
    o = b.units[2]
    b.use(WARD, o.pos)
    b._hurt(o, 12)
    assert o.hp == 5 and o.ward == 0
    b._hurt(o, 9)
    assert not o.up and o.pos == (2, 4)
    b.acted = False
    b.use(RAISE, o.pos)
    assert o.hp == 2


def test_undo_only_before_acting():
    b, a, t = duel()
    b.move((2, 2))
    assert b.undo_move() and a.pos == (2, 3)
    b.move((2, 4)); b.use(BRACE, a.pos)
    assert not b.undo_move()


def test_losing_the_mast():
    b = copper_hill()
    b.copper = 1
    b.active = next(u for u in b.units if u.id == "cutter1")
    b.use(STRIP, b.mast)
    assert b.result == "mast down"


def test_turn_order_forecast_is_what_happens():
    b = copper_hill()
    for _ in range(10):
        b.next_turn()
        want = b.order(2)[1]
        b.moved = b.acted = True
        b.end_turn()
        peek = b.next_turn()
        assert peek is want
        b.moved = b.acted = True
        b.end_turn()


def test_hill_can_be_climbed_from_the_start():
    b = copper_hill()
    best, _ = b._paths(b.units[0], 999, through_units=True)
    assert all((x, y) in best for y in range(b.d) for x in range(b.w) if not b.tile((x, y)).solid)


def test_whole_fights_finish_and_stay_legal():
    from tools.sim import fight
    for s in range(25):
        b = fight(s)
        assert b.result
        live = [u.pos for u in b.units if u.up]
        assert len(set(live)) == len(live)
        assert all(b.inside(p) and not b.tile(p).solid for p in live)


def ambush(**k):
    from seamfall.scenario import start_ambush
    b = copper_hill()
    for u in b.side("foe"):
        u.hp = 0
    b.units[2].hp = 0
    assert b.result == "won"
    start_ambush(b)
    return b


def test_the_ambush_starts_with_everybody_up_and_nobody_sharing_a_tile():
    b = ambush()
    assert b.result is None and len(b.side("squad")) == 3 and all(u.hp == u.max_hp for u in b.units)
    assert len({u.pos for u in b.units}) == 4


def test_nothing_touches_the_redactor():
    b = ambush()
    wyatt, him = b.units[1], b.units[3]
    him.pos, b.active = (wyatt.pos[0], wyatt.pos[1] - 3), wyatt
    for s in [s for s in wyatt.skills if s.rmax > 1 and s.target == "foe"]:
        b.acted = False
        b.use(s, him.pos)
    assert him.hp == 999 and not him.status


def test_the_ambush_always_ends_with_one_thing_saved():
    b, seen = ambush(), []
    while not b.result and b.turns < 60:
        u = b.next_turn()
        if u.side == "squad" and u.skills is b.last_stand and not b.saved:
            seen.append(len([o for o in b.side("squad") if o.up]))
        ai.take_turn(b)
    assert b.result == "ambush" and b.saved in ("radio", "map", "journal") and seen == [1]
    assert b.turns < 25


def test_he_waits_until_the_last_one_has_thrown_something():
    b = ambush()
    last, him = b.units[0], b.units[3]
    for o in b.units[1:3]:
        o.hp, o.pos = 0, (-9, -9)
    for _ in range(12):
        if b.next_turn() is him:
            ai.take_turn(b)
        else:
            b.end_turn()
    assert last.hp == last.max_hp
