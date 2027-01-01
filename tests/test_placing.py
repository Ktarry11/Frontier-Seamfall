"""Where the squad starts."""
import pytest

from seamfall import lowbridge, save
from seamfall.lowbridge import PLACES, Story, wild_fight
from seamfall.party import hireling, new_party, tamed
from test_menus import app, press  # noqa: F401


def party(n):
    return new_party(6) + [hireling(i, 6) for i in range(n - 3)]


@pytest.fixture
def placing(app):
    def go(place="road", seed=3, n=6, ambush=False):
        app.story = Story(party(n), 1, place, None, {"ford", "town", "hill", "pines", "quarry", "road"})
        app.story.trouble[place] = seed
        app.wild(place, ambush)
        return app.scene
    return go


def test_zones_come_in_different_sizes_and_always_fit():
    sizes, limits, gaps = set(), set(), 0
    for p in PLACES.values():
        for s in range(14 if p.foes else 0):
            squad = party(6)
            for ambush in (False, True):
                b = lowbridge.stocked(wild_fight(p.id, s), s, squad, 1, False, ambush).build(None, squad)
                sizes.add(len(b.zone))
                limits.add(b.most)
                spots = [u.pos for u in b.side("squad")]
                assert len(set(spots)) == 6 and set(spots) <= set(b.zone) and len(b.zone) >= 7
                assert not any(b.tile(q).solid or b.tile(q).kind == "water" for q in b.zone)
                assert not set(b.zone) & {u.pos for u in b.side("foe")} and not set(b.zone) & set(b.chests)
                gaps += max(abs(a[0] - c[0]) + abs(a[1] - c[1]) for a in b.zone for c in b.zone) > 9
    assert len(sizes) >= 5 and limits == {4, 5, 6} and gaps > 30


def test_people_can_be_moved_swapped_and_left_out(placing):
    sc = placing()
    assert sc.mode == "place"
    sc.draw()
    a, c = sc.placed()[:2]
    free = next(p for p in sc.b.zone if not sc.b.at(p))
    was = c.pos
    sc.hold(a)
    sc.put(free)
    assert a.pos == free and sc.held_one is None
    sc.put(a.pos)
    sc.put(was)
    assert a.pos == was and c.pos == free
    sc.hold(a)
    sc.put(next(p for p in ((x, y) for x in range(16) for y in range(14)) if p not in sc.b.zone))
    assert a.pos == was, "Only in the zone"
    sc.sit_out(c)
    sc.draw()
    n = len(sc.placed())
    press_start(sc)
    assert c not in sc.b.units and len(sc.b.side("squad")) == n and c.id not in sc.b.earned


def press_start(sc):
    sc.begin()
    for _ in range(40):
        sc.update(.05)
        sc.draw()


def test_an_ambush_hides_them_until_it_starts(placing):
    sc = placing(seed=4, ambush=True)
    assert sc.b.hidden
    foe = sc.b.side("foe")[0]
    sc.hover = foe.pos
    assert sc.looking_at() is None
    sc.draw()
    press_start(sc)
    assert not sc.b.hidden and sc.b.turns


def test_the_ones_who_stay_behind_still_learn_a_little(app, placing):
    sc = placing()
    c = sc.placed()[-1]
    sc.sit_out(c)
    sc.begin()
    p = next(p for p in app.story.party if p.id == c.id)
    before = p.level * 100 + p.xp
    app.scene.go_on(None)
    assert p.level * 100 + p.xp == before + 25


def test_story_fights_let_you_place_too(app):
    app.new_game()
    app.scene.done()
    app.scene.then(1)
    while app.scene.mode == "talk":
        app.scene.talk_on()
    assert app.scene.mode == "place" and len(app.scene.b.zone) > 5
    app.scene.draw()
    app.scene.begin()
    assert app.scene.mode == "wait" and len(app.scene.b.side("squad")) == 3
    assert save and tamed
