"""Over the pass, and up to the house."""
import random

import pytest

from seamfall import ai, lowbridge, save
from seamfall.chapter1 import AFTER, CHOICES, THEN
from seamfall.lowbridge import PLACES, Story
from seamfall.party import HEROES, hireling, new_party
from seamfall.scenario import FACES, LOOKS_LIKE
from test_menus import app, press  # noqa: F401
from test_side import PLAIN, skip

DONE = {"ford", "town", "orchard", "pines", "quarry", "hill", "road"}


@pytest.mark.parametrize("place", ["pass", "mast", "house"])
def test_the_fights_are_hard_but_fair(place):
    wins = []
    for n in (3, 5):
        for seed in range(6):
            party = new_party(6) + [hireling(i, 6) for i in range(n - 3)]
            b = lowbridge.stocked(PLACES[place].fight, place, party, 1, True).build("radio", party)
            assert b.result is None and len({u.id for u in b.units}) == len(b.units)
            assert all({o.pos for o in b.units} <= set(b._paths(u, 999, through_units=True)[0]) for u in b.units)
            r = random.Random(seed)
            for u in b.units:
                u.ct += r.uniform(0, 60)
            while not b.result and b.turns < 400:
                if b.next_turn().up:
                    ai.take_turn(b)
            wins.append(b.result)
    print(place, wins)
    assert wins.count("won") >= 4, wins


@pytest.mark.parametrize("key", ["truth", "secret"])
def test_the_whole_chapter(app, key):
    st = app.story = Story(new_party(6), 1, "road", "radio", set(DONE), {"nell1", "ruth1", "abel1", *PLAIN})
    st.stir = lambda: None
    goals = {st.goal()}
    for place, who in (("pass", "pasang"), ("mast", None), ("house", "sophia")):
        assert st.open(place) and st.route(place), place
        st.at = place
        app.fight(place)
        for _ in range(60):
            app.scene.draw()
            if app.scene.mode != "talk":
                break
            app.scene.talk_on()
        assert app.scene.mode == "place"
        app.scene.begin()
        app.scene.go_on(None)
        if place != "house":
            skip(app)
            app.scene.draw()
            app.scene.close_news()
        else:
            skip(app)
            app.scene.draw()
            press(app, dict((k, w) for w, k in CHOICES)[key])
            skip(app)
            assert app.scene.title == "End of Chapter 1"
            app.scene.then()
        assert who is None or any(p.id == who for p in st.party + st.rest)
        goals.add(st.goal())
    assert len(goals) == 4
    back = save.load()
    assert f"chose {key}" in back.talked and {"pasang", "sophia"} <= {p.id for p in back.party + back.rest}
    for who in AFTER:
        app.town()
        app.scene.draw()
        app.scene.talk(who)
        assert app.scene.lines == list(AFTER[who][key])
        skip(app)


def test_everybody_who_talks_has_a_face():
    from seamfall import art
    from seamfall.hud import SPEAKERS
    lines = [*THEN["truth"], *THEN["secret"]]
    for p in PLACES.values():
        if p.fight and p.hidden or p.id in ("pass", "mast", "house"):
            b = p.fight.build("radio", new_party(6))
            here = {u.id for u in b.units}
            for who, *_ in [*p.fight.intro(None), *p.fight.won, *(x for _, some in p.fight.moments for x in some)]:
                known = who in here or who in LOOKS_LIKE or who in FACES or (art.ROOT / "portraits" / f"{who}.png").exists() or who in SPEAKERS
                assert known, (p.id, who)
    for who, _ in lines:
        assert who in LOOKS_LIKE or who in FACES or (art.ROOT / "portraits" / f"{who}.png").exists()


def test_heroes_who_join_keep_their_look_and_can_wait_at_camp():
    from seamfall import art
    p = HEROES["sophia"].person(7)
    for job in ("Mage", "Cleric", "Engineer"):
        p.become(job)
        assert "sophia/down" in str(art.sprite_path(p.art, p.job, "down"))
    st = Story(new_party(7) + [p])
    st.swap(p)
    assert p in st.rest
    st.swap(st.party[0])
    assert len(st.party) == 3, "The first three always come"
    assert not p.hired
