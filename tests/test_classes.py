"""What makes each of the intermediate classes different."""
import random

import pytest

from seamfall import ai
from seamfall.lowbridge import foe
from seamfall.party import hireling
from seamfall.rules import Battle, Tile
from seamfall.skills import BY_ID, JOBS, STARTERS

NEXT = [j for j in JOBS if j not in STARTERS]


def flat(h=1, kind="grass"):
    return [[Tile(h, kind) for _ in range(9)] for _ in range(9)]


def somebody(job, *skills, at=(4, 4)):
    p = hireling(3, 10)
    p.classes[job] = [20, 0]
    p.job = job
    u = p.unit(at)
    u.skills = tuple(BY_ID[i] for i in skills) or tuple(s for _, s in JOBS[job].skills)[:6]
    return u


def fight(u, *foes, tiles=None):
    b = Battle(tiles or flat(), [u, *foes])
    for f in foes:
        f.hp = f.max_hp = 500
    b.active = u
    return b


def use(b, i, p):
    b.acted = False
    b.active.cooldowns.clear()
    b.use(BY_ID[i], p)


def test_oathbearers_hit_harder_until_somebody_falls():
    u, t = somebody("Oathbearer"), foe("cutter", 1, (4, 3))
    b = fight(u, t)
    plain = b.damage(u, BY_ID["o_vow"], t)[0]
    for _ in range(9):
        u.ct = 200
        b.next_turn()
        b.active = None
    assert u.status["oath"] == 5 and b.damage(u, BY_ID["o_vow"], t)[0] == pytest.approx(plain * 1.4, abs=1)
    b.units.append(pal := somebody("Mage", at=(0, 0)))
    b._hurt(pal, 9999)
    assert "oath" not in u.status


def test_tidecallers_make_water_and_hit_harder_in_it():
    u, t = somebody("Tidecaller"), foe("cutter", 1, (4, 2))
    b = fight(u, t)
    dry = b.damage(u, BY_ID["t_bolt"], t)[0]
    use(b, "t_flood", (4, 2))
    assert b.tile((4, 2)).kind == "water" and b.damage(u, BY_ID["t_bolt"], t)[0] == pytest.approx(dry * 1.3, abs=1)
    t.pos = (4, 1)
    use(b, "t_pull", (4, 1))
    assert t.pos == (4, 3)


def test_veildancers_cut_everybody_along_the_way():
    u = somebody("Veildancer", at=(1, 4))
    near, far = foe("cutter", 1, (3, 3)), foe("cutter", 2, (3, 0))
    b = fight(u, near, far)
    b.move((5, 4))
    use(b, "v_snap", u.pos)
    assert near.hp < 500 and far.hp == 500


def test_necromancers_feed_on_the_fallen():
    u, t, d = somebody("Necromancer"), foe("cutter", 1, (4, 2)), foe("cutter", 2, (0, 0))
    b = fight(u, t, d)
    u.hp = 10
    first = b.damage(u, BY_ID["n_grave"], t)[0]
    b._hurt(d, 9999)
    assert u.hp == 10 + round(u.max_hp * .2) and b.damage(u, BY_ID["n_grave"], t)[0] > first
    was = u.hp
    use(b, "n_drain", t.pos)
    assert u.hp > was


def test_hourwrights_undo_and_stop():
    u, pal, t = somebody("Hourwright"), somebody("Knight", at=(4, 5)), foe("cutter", 1, (4, 3))
    pal.id = "pal"
    b = fight(u, pal, t)
    assert b.turn_cost(True, True) == 85
    pal.started = ((3, 5), pal.hp)
    pal.hp, pal.status["poison"] = 5, 3
    use(b, "h_rewind", pal.pos)
    assert pal.pos == (3, 5) and pal.hp == pal.max_hp and "poison" not in pal.status
    was = t.ct
    use(b, "h_stop", t.pos)
    assert t.ct == was - 100


def test_juggernauts_do_not_move_but_the_ground_does():
    u, t = somebody("Juggernaut"), foe("breaker", 1, (4, 3))
    b = fight(u, t)
    b.active = t
    use(b, "shove", u.pos)
    assert u.pos == (4, 4)
    b.active = u
    use(b, "j_sink", t.pos)
    assert b.tile((4, 3)).h == 0 and t.hp < 500


def test_beastmasters_call_animals_that_fight_for_you():
    u, t = somebody("Beastmaster"), foe("cutter", 1, (4, 2))
    b = fight(u, t)
    alone = b.damage(u, BY_ID["b_claw"], t)[0]
    use(b, "b_wolf", (4, 3))
    wolf = b.units[-1]
    assert wolf.side == "squad" and wolf.pal and b.damage(u, BY_ID["b_claw"], t, (3, 2))[0] > alone
    u.hp = 0
    assert b.result == "squad down", "Animals can't win it on their own"


def test_skylancers_come_down_from_above():
    g = flat()
    g[4][4].h = 4
    u, t = somebody("Skylancer"), foe("cutter", 1, (4, 1))
    b = fight(u, t, tiles=g)
    high = b.damage(u, BY_ID["s_dive"], t)[0]
    g[4][4].h = 1
    assert high == pytest.approx(b.damage(u, BY_ID["s_dive"], t)[0] * 1.6, abs=2)
    use(b, "s_dive", t.pos)
    assert abs(u.pos[0] - t.pos[0]) + abs(u.pos[1] - t.pos[1]) == 1


@pytest.mark.parametrize("job", list(JOBS))
def test_the_computer_can_play_every_class_to_the_end(job):
    for seed in range(4):
        r = random.Random(seed)
        ids = [s.id for _, s in JOBS[job].skills]
        team = [somebody(job, *r.sample(ids, min(6, len(ids))), at=(2 + 2 * i, 8)) for i in range(3)]
        for i, u in enumerate(team):
            u.id = f"me{i}"
        foes = [foe(k, i, (2 + 2 * i, 1)) for i, k in enumerate(("breaker", "crossbow", "bandit"))]
        for f in foes:
            f.hp = f.max_hp = 140
            f.atk += 8
        g = flat()
        for _ in range(8):
            g[r.randrange(2, 7)][r.randrange(9)].h = r.randrange(3)
        b = Battle(g, team + foes)
        while not b.result and b.turns < 300:
            if b.next_turn().up:
                ai.take_turn(b)
        assert b.result, job
