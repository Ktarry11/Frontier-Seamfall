"""Reactions, supports and movement, and the patterns that skills make."""
import pytest

from seamfall.lowbridge import foe
from seamfall.party import hireling, new_party
from seamfall.rules import Battle, Skill, Tile, pattern
from seamfall.skills import BY_ID, JOBS, PASSIVES


def flat(h=1):
    return [[Tile(h) for _ in range(9)] for _ in range(9)]


def fight(*extra, at=(4, 4), by=(4, 3)):
    u = new_party(5)[0].unit(at)
    u.extra, u.trait = extra, ""
    t = foe("cutter", 1, by)
    b = Battle(flat(), [u, t])
    b.active = t
    return b, u, t


def test_reactions():
    b, u, t = fight("guardup")
    b.use(t.skills[0], u.pos)
    assert u.ward == round(u.max_hp * .1)
    b, u, t = fight("last")
    u.hp = 2
    b.use(t.skills[0], u.pos)
    assert u.hp == 1
    b._hurt(u, 50)
    assert not u.up, "Only once"
    b, u, t = fight("kit")
    u.hp = u.max_hp // 2 + 2
    b.use(t.skills[0], u.pos)
    assert u.hp > u.max_hp // 2
    b, u, t = fight("fade")
    u.hp = u.max_hp // 2
    b.use(t.skills[0], u.pos)
    assert "hidden" in u.status
    b, u, t = fight("counter")
    b.use(t.skills[0], u.pos)
    assert t.hp < t.max_hp
    b, u, t = fight("sidestep")
    first = b.damage(t, t.skills[0], u)[0]
    b.use(t.skills[0], u.pos)
    assert b.damage(t, t.skills[0], u)[0] == pytest.approx(first * 2, abs=1)


def test_hitting_back_from_range():
    for extra, skill in (("return", BY_ID["pin"]), ("mirror", BY_ID["firebolt"])):
        b, u, t = fight(extra, by=(4, 1))
        t.skills, t.mag = (skill,), 20
        b.use(skill, u.pos)
        assert t.hp < t.max_hp


def test_movement():
    p = new_party(5)[0]
    for job in ("Wanderer", "Ranger", "Tidecaller", "Hourwright", "Skylancer"):
        p.classes[job] = [20, 0]
    plain = p.unit((0, 0))
    got = {}
    for i in ("move1", "climb2", "wade", "early", "fly"):
        p.take("movement", i)
        got[i] = p.unit((0, 0))
    assert got["move1"].move == plain.move + 1 and got["climb2"].climb == plain.climb + 2
    assert got["wade"].sure_footed and got["early"].ct == 50 and got["fly"].climb == 9
    b, u, t = fight("slip")
    t.pos = (4, 3)
    b.active = u
    u.move = 2
    assert (4, 2) in b.reachable(u)


def test_every_support_is_a_passive_that_some_class_has():
    traits = {j.trait for j in JOBS.values()}
    assert all(p.id in traits for p in PASSIVES.values() if p.slot == "support")


def test_patterns():
    size = lambda shape, n: len(pattern(Skill("x", "x", "blast", "tile", "", area=n, shape=shape)))
    assert [size(s, 2) for s in ("", "cross", "x", "square", "ring", "line", "cone", "wide", "road")] == [13, 9, 9, 25, 16, 2, 4, 5, 6]


def test_lines_point_where_you_aim_and_stop_at_rocks():
    u = hireling(3, 5).unit((4, 4))
    b = Battle(flat(), [u])
    b.active = u
    line = Skill("x", "Line", "blast", "tile", "", 1, area=4, shape="line")
    assert b.area(line, (4, 3)) == [(4, 3), (4, 2), (4, 1), (4, 0)]
    assert b.area(line, (5, 4)) == [(5, 4), (6, 4), (7, 4), (8, 4)]
    b.tile((4, 2)).kind = "rock"
    assert b.area(line, (4, 3)) == [(4, 3)]
    assert sorted(b.targets(u, line)) == [(3, 4), (4, 3), (4, 5), (5, 4)]


def test_area_heals_reach_everybody_in_the_pattern():
    party = new_party(8)
    for p in party:
        p.classes["Cleric"] = [20, 0]
    a, c, d = (p.unit(at) for p, at in zip(party, ((4, 4), (4, 5), (0, 0))))
    t = foe("cutter", 1, (5, 5))
    b = Battle(flat(), [a, c, d, t])
    for u in b.units:
        u.hp = 10
    b.active = a
    b.use(BY_ID["circle"], (4, 5))
    assert a.hp > 10 and c.hp > 10 and d.hp == 10 and t.hp == 10


def test_smoke_and_frost_do_more_than_hurt():
    for i, state in (("m_nova", "pinned"), ("a_smoke", "disarmed"), ("n_plague", "poison"), ("k_shout", "challenged")):
        b, u, t = fight()
        b.active, u.mag = u, 10
        b.use(BY_ID[i], u.pos if BY_ID[i].target == "self" else t.pos)
        assert state in t.status
