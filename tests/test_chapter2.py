"""Over the Ice Steps, and as far as the bridge. Different every time, depending on what you did."""
import random

import pytest

from seamfall import ai, endings, lowbridge, save
from seamfall.gear import ITEMS, TWO, WEAPONS
from seamfall.lowbridge import PLACES, Story, chapter2
from seamfall.party import HEROES, hireling, new_party
from seamfall.skills import JOBS
from test_menus import app, press  # noqa: F401
from test_side import PLAIN, skip

DONE = {"ford", "town", "orchard", "pines", "quarry", "hill", "road", "pass", "mast", "house"}


def squad(n=6, level=8):
    return (new_party(level) + [HEROES["pasang"].person(level), HEROES["saoirse"].person(level), hireling(5, level)])[:n]


def play(fight, party, seed):
    b, r = fight.build("radio", party), random.Random(seed)
    for u in b.units:
        u.ct += r.uniform(0, 60)
    while not b.result and b.turns < 500:
        if fight.turning(b) is not None:
            b.betray()
        if b.next_turn().up:
            ai.take_turn(b)
    return b


@pytest.mark.parametrize("place", ["steps", "paper", "tents", "bridge"])
def test_the_fights_are_hard_but_fair(place):
    wins = []
    for n in (4, 6):
        for seed in range(6):
            party = squad(n)
            st = Story(party, 1)
            fight = lowbridge.stocked(PLACES[place].fight, place, party, 1, True, story=st)
            b = play(fight, party, seed)
            wins.append(b.result)
            assert place != "bridge" or b.turned == "pasang" or b.result == "squad down"
    print(place, wins)
    assert wins.count("won") >= 4, wins


def test_he_turns_where_he_stands_in_what_you_gave_him():
    party = squad()
    party[3].gear["weapon"] = "greataxe2"
    st = Story(party, 1, bonds={"joss|pasang": 30})
    fight = lowbridge.stocked(PLACES["bridge"].fight, "bridge", party, 1, True, story=st)
    b = fight.build("radio", party)
    him, joss = (next(u for u in b.units if u.id == i) for i in ("pasang", "joss"))
    assert joss.bond == {"pasang": 2} and him.side == "squad" and fight.turning(b) is None
    for u in b.side("foe"):
        u.hp = 0
    assert b.result is None, "It isn't over"
    joss.hp = 0
    said = {who for who, _ in fight.turning(b)}
    assert "joss" not in said and "henrik" not in said and {"pasang", "sophia"} <= said
    at = him.pos
    b.betray()
    assert him.side == "foe" and him.pos == at and him.weapon == "greataxe" and b.leader == "pasang"
    assert next(u for u in b.units if u.id == "sophia").side == "squad"
    hit = him.skills[0]
    with_bond = b.damage(him, hit, joss, )[0]
    joss.bond = {}
    assert with_bond < b.damage(him, hit, joss)[0], "He holds back"
    him.hp = 0
    assert b.result == "won"


def test_leaving_him_at_camp_changes_nothing():
    party = squad()
    him = party.pop(3)
    fight = lowbridge.stocked(PLACES["bridge"].fight, "bridge", party, 1, True, story=Story(party, 1, rest=[him]))
    b = fight.build("radio", party)
    for u in b.side("foe"):
        u.hp = 0
    b.betray()
    assert [u.id for u in b.side("foe") if u.up] == ["pasang"] and b.result is None


@pytest.mark.parametrize("walter,key", [("truth", "let go"), ("secret", "after"), ("secret", "ask")])
def test_the_whole_chapter(app, walter, key):
    st = app.story = Story(new_party(8), 1, "house", "radio", set(DONE), {"nell1", "ruth1", "abel1", f"chose {walter}", *PLAIN}, bonds={"joss|pasang": 30 if key == "ask" else 12})
    st.stir = lambda: None
    st.comes("pasang")
    st.comes("sophia")
    app.map()
    assert app.scene.title == "Chapter 2"
    app.scene.then()
    skip(app)
    here = lambda: {p.id for p in st.party + st.rest}
    assert "sophia" not in here() and "saoirse" in here() and [p.id for p in st.away] == ["sophia"]
    way = chapter2.road(st)
    assert len([p for p in way if PLACES[p].fight]) == 10
    assert not st.open("tents" if walter == "truth" else "paper")
    for place in way:
        app.scene.draw()
        assert st.open(place) and st.route(place), place
        st.at = place
        if PLACES[place].kind == "town":
            app.town(place)
            skip(app)
            app.scene.draw()
            continue
        app.fight(place)
        while app.scene.mode == "talk":
            app.scene.draw()
            app.scene.talk_on()
        app.scene.begin()
        if place == "bridge":                   # let it happen on the screen
            b = app.scene.b
            for u in b.side("foe"):
                u.hp = 0
            b.active, b.events = None, []
            app.scene.update(.1)
            assert app.scene.mode == "talk" and app.scene.lines[0][0] == "sophia"
            while app.scene.mode == "talk":
                app.scene.draw()
                app.scene.talk_on()
            assert b.turned == "pasang"
            app.scene.draw()
        app.scene.go_on(None)
        if place != "bridge":
            skip(app)
            if place in chapter2.ASKS:
                app.scene.draw()
                app.scene.then(chapter2.ASKS[place][1][0][1])
                skip(app)
            app.scene.draw()
            app.scene.close_news()
    skip(app)
    app.scene.draw()
    words = {k: w for w, k in (*chapter2.CHOICES, chapter2.ASK)}
    assert (words["ask"] in [w for w, _ in app.scene.rows]) == (key == "ask")
    press(app, words[key])
    skip(app)
    assert app.scene.title == "End of Chapter 2"
    app.scene.then()
    assert endings.seen() == {key}
    for back in (st, save.load()):
        who = {p.id for p in back.party + back.rest}
        assert "pasang" not in who and "sophia" in who
        assert ("isla" in who) == (key != "after") and ("graham" in who) == (walter == "secret") and ("fiona" in who) == (walter == "truth")
        assert [p.id for p in back.away] == ["pasang"] and back.bond("joss", "pasang")
    assert ("pasangs_rope" in st.bag) == (key == "ask")
    app.camp()
    app.scene.turn_page("bonds")
    app.scene.draw()
    app.town()
    app.scene.talk("nell")
    assert app.scene.lines == list(chapter2.NELL["ask" if key == "ask" else ""])
    app.title()
    press(app, "Endings")
    app.scene.draw()


def test_what_you_gave_somebody_comes_back_when_they_leave():
    st = Story(squad(), 1)
    st.put("sword2")
    st.party[3].gear["accessory"] = "boots"
    assert st.leave("pasang") == ["Pasang left the squad."] and st.bag["boots"] == 1
    st.party[0].level = 30
    assert st.comes("pasang") and not st.away and st.party[-1].level > 8


def test_two_hands_or_a_shield():
    st = Story(new_party(5), 1)
    p = st.party[0]
    for i in ("sword1", "shield1", "greatsword1"):
        st.put(i)
    st.wear(p, "sword1")
    st.wear(p, "shield1")
    st.wear(p, "greatsword1")
    assert p.gear == {"weapon": "greatsword1"} and st.bag == {"sword1": 1, "shield1": 1}
    st.wear(p, "shield1")
    assert p.gear == {"shield": "shield1"}


def test_every_weapon_has_somebody_to_use_it_and_a_picture():
    import pygame
    from seamfall import gear
    pygame.display.set_mode((64, 64))
    for kind in WEAPONS:
        some = [i for i in ITEMS.values() if i.kind == kind]
        assert len(some) >= 4 and any(i.skill for i in some) and any(kind in gear.USES[j] for j in JOBS), kind
        assert all(gear.icon(i) for i in some)
    assert set(TWO) < set(WEAPONS)
    for job in JOBS:                            # everybody gets a real choice
        assert len(gear.USES[job]) >= 2
