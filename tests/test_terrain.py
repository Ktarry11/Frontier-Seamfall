"""The ground, the camera and the chests."""
import pygame
import pytest

from seamfall import lowbridge, shapes, terrain
from seamfall.lowbridge import PLACES, foe, wild_fight
from seamfall.party import EVERY, hireling, new_party, tamed
from seamfall.rules import FOG, HOUSES, Battle, Tile
from seamfall.screen import DECO, PROPS, Screen
from seamfall.skills import BY_ID
from test_menus import app, press  # noqa: F401


def flat(kind="grass"):
    return [[Tile(1, kind) for _ in range(9)] for _ in range(9)]


def mage(at=(4, 4)):
    p = hireling(3, 10)
    p.classes["Mage"] = [20, 0]
    p.become("Mage")
    return p.unit(at)


def put(b, kind, *spots):
    for x, y in spots:
        b.tile((x, y)).kind = kind


def test_every_class_and_monster_has_a_home():
    assert all(terrain.HOMES[j] in terrain.GROUND for j in EVERY)


def test_home_ground_hits_harder_and_takes_less():
    u, t = tamed(1, "Wolf", 9).unit((4, 4)), foe("cutter", 1, (4, 3))
    b = Battle(flat(), [u, t])
    plain, back = b.damage(u, u.skills[0], t)[0], b.damage(t, t.skills[0], u)[0]
    put(b, "tall", (4, 4))
    assert b.damage(u, u.skills[0], t)[0] == pytest.approx(plain * 1.15, abs=1)
    assert b.damage(t, t.skills[0], u)[0] == pytest.approx(back * .85, abs=1)


def test_crystal_helps_magic_and_tall_grass_hides_you():
    u, t = mage(), foe("cutter", 1, (4, 2))
    u.home = ""
    b = Battle(flat(), [u, t])
    plain = b.damage(u, BY_ID["firebolt"], t)[0]
    put(b, "crystal", u.pos)
    assert b.damage(u, BY_ID["firebolt"], t)[0] == pytest.approx(plain * 1.2, abs=1)
    u.trait = ""
    put(b, "tall", t.pos)
    assert b.damage(u, BY_ID["firebolt"], t)[0] == pytest.approx(plain * 1.2 * .75, abs=1)


def test_mud_flowers_mushrooms_and_gravel():
    u, t = new_party(5)[0].unit((4, 4)), foe("cutter", 1, (4, 3))
    b = Battle(flat("mud"), [u, t])
    slow = len(b.reachable(u))
    assert slow < len(Battle(flat(), [u, t]).reachable(u))
    u.hp = 10
    put(b, "flowers", u.pos)
    b._start_of_turn(u)
    assert u.hp == 10 + round(u.max_hp * .08)
    put(b, "spores", u.pos)
    b._start_of_turn(u)
    assert u.hp < 10 + round(u.max_hp * .08)
    was, u.home = u.hp, "spores"
    b._start_of_turn(u)
    assert u.hp == was
    b.tiles = flat()
    near = b.shove_result(u.pos, t)[0]
    put(b, "gravel", t.pos)
    assert abs(b.shove_result(u.pos, t)[0][1] - near[1]) == 1


def test_vents_go_off_every_three_rounds():
    g = flat()
    g[4][4].kind = "vent"
    near, far = foe("cutter", 1, (4, 5)), foe("cutter", 2, (0, 0))
    b = Battle(g, [near, far, new_party(5)[0].unit((8, 8))])
    bursts = 0
    for _ in range(18):
        b.next_turn()
        bursts += sum(e[0] == "erupt" for e in b.events)
        b.events.clear()
        b.end_turn()
    assert bursts == 2 and near.hp < near.max_hp and far.hp == far.max_hp


def test_fire_runs_through_tall_grass_and_burns_it_away():
    u = mage((4, 8))
    b = Battle(flat(), [u, foe("cutter", 1, (0, 0))])
    put(b, "tall", (4, 5), (4, 4), (4, 3), (4, 2))
    b.active = u
    b.use(BY_ID["burn"], (4, 5))
    assert (4, 3) in b.fire and (4, 2) not in b.fire
    b.turns = 99
    b._start_of_turn(u)
    assert b.tile((4, 5)).kind == "dirt" and not b.fire


def test_fog_shortens_long_skills():
    u, t = mage(), foe("cutter", 1, (4, 0))
    assert Battle(flat(), [u, t]).targets(u, BY_ID["firebolt"])
    assert not Battle(flat(), [u, t], weather=FOG).targets(u, BY_ID["firebolt"])


def test_every_kind_of_ground_and_thing_has_art():
    from seamfall import art
    from seamfall.rules import COVER
    for k in terrain.GROUND:
        assert (art.ROOT / "tiles" / f"{k}.jpg").exists(), k
    for k in [*COVER, *(d[0] for d in DECO.values()), "steam", "chest", "chest_open"]:
        assert k == "wall" or (art.ROOT / "props" / f"{k}.png").exists(), k
        assert k == "wall" or k in PROPS or k not in COVER
    assert HOUSES


def test_random_maps_are_bigger_and_use_the_new_ground():
    kinds = set()
    for p in PLACES.values():
        for s in range(10 if p.foes else 0):
            b = wild_fight(p.id, s).build(None, new_party(8))
            assert b.w * b.d >= 200 and (b.w, b.d) in shapes.SIZES.values()
            kinds |= {t.kind for row in b.tiles for t in row}
    assert set(terrain.GROUND) - {"planks", "star", "royal"} <= kinds


def test_the_camera_shows_every_tile_in_the_right_place_from_all_four_sides(app):
    f = wild_fight("quarry", 2)
    sc = Screen(app.s, fight=f, party=new_party(5))
    sc.mode = "act"
    for _ in range(4):
        sc.look_at((8, 7), True)
        for p in ((8, 7), (9, 6), (7, 8)):
            sc.blocks = []
            x, y = sc.middle(*p, sc.b.tile(p).h)
            top = sc.pick((x, y))
            assert top == p or sum(sc.turned(*top)) > sum(sc.turned(*p)), "Only something in front can be in the way"
        front = sc.across(0, 1)
        assert sc.turned(8 + front[0], 7 + front[1]) == (sc.turned(8, 7)[0], sc.turned(8, 7)[1] + 1)
        ways = {sc.seen(w) for w in ("up", "down", "left", "right")}
        assert len(ways) == 4
        sc.draw()
        sc.turn(1)
    assert sc.spin == 0
    sc.closer()
    sc.draw()
    sc.closer()
    assert sc.zoom == 1


def test_arrow_keys_face_the_way_you_see(app):
    sc = Screen(app.s, fight=wild_fight("road", 2), party=new_party(5))
    sc.b.active = u = sc.b.units[0]
    sc.turn(1)
    sc.start_facing()
    sc.key(pygame.K_LEFT)
    assert sc.seen(u.facing) == "left" and u.facing != "left"


def test_chests_open_when_you_stand_on_them():
    party = new_party(5)
    b = lowbridge.stocked(PLACES["quarry"].fight, "quarry", party, 1, True).build(None, party)
    again = lowbridge.stocked(PLACES["quarry"].fight, "quarry", party, 1, True).build(None, party)
    assert b.chests == again.chests and len(b.chests) == 2
    u, p = b.units[0], next(iter(b.chests))
    b.chests[p] = (50, ("ring",))
    b.active = u
    u.pos = next((p[0] + dx, p[1] + dy) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)) if b.inside((p[0] + dx, p[1] + dy)) and b._free((p[0] + dx, p[1] + dy)))
    u.climb = 9
    b.move(p)
    assert b.gold == 50 and b.loot == ["ring"] and p not in b.chests and not b.undo_move()


def test_the_fallen_become_chests_after_two_rounds():
    party = new_party(5)
    b = lowbridge.stocked(PLACES["quarry"].fight, "quarry", party, 1, True).build(None, party)
    f = b.side("foe")[1]
    at = f.pos
    b._hurt(f, 999)
    n = len([u for u in b.units if u.up])
    for i in range(2 * n):
        assert at not in b.chests
        b.next_turn()
        b.end_turn()
    assert at in b.chests and not b.bodies
    wild = lowbridge.stocked(wild_fight("road", 2), 2, party, 1, False).build(None, party)
    wild._hurt(wild.side("foe")[0], 9999)
    assert wild.chests and not wild.bodies, "Only in story fights"


def test_taming_is_a_chance_that_gets_better():
    u, t = tamed(1, "Wolf", 5).unit((4, 4)), foe("wolf", 1, (4, 3))
    b = Battle(flat(), [u, t])
    t.level = 5
    t.hp = int(t.max_hp * .4)
    low = b.chance(u, t)
    t.hp = 1
    high = b.chance(u, t)
    u.job = "Beastmaster"
    assert .25 < low < .4 < .7 < high < .8 and b.chance(u, t) == pytest.approx(high + .15)
    b.tries[t.id] = 9
    assert b.chance(u, t) == .95
