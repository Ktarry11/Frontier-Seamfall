"""People walk in, look round, and talk. None of it may change the fight."""
import pygame
import pytest

from seamfall import bosses, lowbridge, stage
from seamfall.lowbridge import PLACES, Story
from seamfall.screen import Screen
from test_chapter2 import squad
from test_menus import app, press  # noqa: F401

FIGHTS = [p.id for p in PLACES.values() if p.fight]


def start(place, app, n=6):
    b = PLACES[place].fight.build(None, None)
    there = {b.leader} | {u.id for u in b.units if u.guest}          # nobody can be in two places
    party = [p for p in squad(n, 9) if p.id not in there]
    return Screen(app.s, fight=lowbridge.stocked(PLACES[place].fight, place, party, 1, True, story=Story(party, 1)), party=party)


def same(b):
    return [(u.id, u.pos, u.facing, u.hp, u.ct, u.side) for u in b.units], b.turns, b.result


@pytest.mark.parametrize("place", FIGHTS)
def test_every_opening_plays_and_leaves_the_fight_alone(app, place):
    sc = start(place, app)
    before, foes = same(sc.b), {u.id for u in sc.b.side("foe")}
    assert sc.stage and sc.mode == "talk"
    there = "there" in str(stage.CUES.get(place))
    assert there or len(foes & sc.stage.hidden) >= len(foes) - 1, "They're supposed to turn up later"
    for n in range(4000):
        sc.update(1 / 20)
        if n % 40 == 0:
            sc.draw()
        if not sc.stage:
            break
        if not sc.stage.busy:
            assert sc.line or not sc.stage.hidden & {u.id for u in sc.b.side("squad")}
            last = sc.line == len(sc.lines) - 1
            assert not last or not sc.stage.hidden, sc.stage.hidden
            speaker = next((u for u in sc.b.units if u.id == sc.lines[sc.line][0]), None)
            assert not speaker or speaker.id not in sc.stage.hidden, (sc.line, speaker.id)
            sc.talk_on()
    assert sc.mode == "place" and sc.stage is None and not sc.plain and sc.zoom == 1
    assert same(sc.b) == before and all(tuple(sc.view[u.id][:2]) == u.pos for u in sc.b.units)


def test_the_script_matches_the_lines():
    for place, cues in stage.CUES.items():
        b, lines = PLACES[place].fight.build("radio", None), PLACES[place].fight.intro("radio")
        assert all(-1 <= i < len(lines) for i in cues), place
        known = {u.id for u in b.units} | {w for w, *_ in lines} | {"all", "them", "ahead", "back"}
        for some in cues.values():
            for c in some:
                assert isinstance(c, str) and c in ("foes", "leader", "there", "look", "shake") or {*c[1:]} <= known, (place, c)
                assert isinstance(c, str) or c[0] in ("!", "?", "...", ";", "go", "away")


def test_a_click_hurries_them_and_a_button_skips_it_all(app):
    sc = start("gate", app)
    assert sc.stage.busy
    sc.talk_on()
    assert not sc.stage.busy and sc.line == 0
    sc.draw()
    act = sc.buttons[-1][1]
    act()
    assert sc.mode == "place" and sc.stage is None
    sc.restart()
    assert sc.stage.busy


def test_everybody_gets_up_afterwards(app):
    sc = start("lake", app)
    sc.skip()
    sc.begin()
    sc.b.units[1].hp, sc.b.turns = 0, 9
    for u in sc.b.side("foe"):
        u.hp = 0
    sc.sync()
    sc.update(.1)
    assert sc.b.result == "won" and sc.stage.kind == "after"
    sc.talk_on()
    sc.draw()
    seen = {u.id for u in sc.stage.cast}
    assert "tobias" in seen and sc.b.units[1].id in seen and not seen & {u.id for u in sc.b.side("foe")} - {"tobias"}
    while sc.mode == "talk":
        sc.talk_on()
    assert sc.mode == "over" and sc.b.units[1].hp == 0
    sc.draw()


def test_big_monsters_make_an_entrance(app):
    party = squad(6, 20)
    for boss in lowbridge.BOSSES.values():
        sc = Screen(app.s, fight=lowbridge.stocked(lowbridge.boss_fight(boss, party), boss.name, party, 1, True), party=party)
        assert sc.stage and not sc.lines
        for _ in range(900):
            sc.update(1 / 20)
            if sc.mode != "talk":
                break
        assert sc.mode == "place", boss.name


@pytest.mark.parametrize("saved", [None, "radio", "map", "journal"])
def test_the_lower_road_works_whatever_was_saved(app, saved):
    party = squad(3, 5)
    sc = Screen(app.s, fight=lowbridge.stocked(PLACES["road"].fight, "road", party, 1, True), saved=saved, party=party)
    while sc.mode == "talk":
        assert sc.line < len(sc.lines) - 1 or sc.stage.busy or not sc.stage.hidden
        sc.talk_on()
    assert sc.mode == "place"
