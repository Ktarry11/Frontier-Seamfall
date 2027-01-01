"""Quests, guests, and places that aren't on the main road."""
import random

import pytest

from seamfall import ai, lowbridge, names, save, side
from seamfall.lowbridge import EXPLORE, PLACES, QUESTS, ROADS, Story
from seamfall.party import hireling, new_party
from test_menus import app, press  # noqa: F401

ALL = {"ford", "town", "orchard", "pines", "quarry", "hill"}


@pytest.fixture
def story(app):
    app.story = Story(new_party(5), 1, "town", None, set(ALL), {"nell1", "ruth1", "abel1", "orchard"})
    app.story.stir = lambda: None
    return app.story


AFTER = {title for _, title, _ in lowbridge.choices.AFTERWARDS.values()}
PLAIN = {f"chose {picks[0].key}" for _, _, picks in lowbridge.choices.BEFORE.values()}         # the way it goes if you just walk in


def skip(app):
    for _ in range(300):
        app.scene.draw()
        if type(app.scene).__name__ == "Choose" and app.scene.title in AFTER:          # the first answer will do
            app.scene.then(app.scene.rows[0][1])
            continue
        if type(app.scene).__name__ == "OnTheRadio":
            app.scene.then()
            continue
        if type(app.scene).__name__ != "Talk":
            return
        app.scene.line = len(app.scene.lines)
        app.scene.then()


def test_every_quest_makes_sense():
    for q in QUESTS.values():
        assert q.place in PLACES or q.steps
        assert all(n in QUESTS for n in q.after)
        assert all(i in lowbridge.ITEMS for i in q.reward[1])
    for p, (_, _, items, finds) in EXPLORE.items():
        assert p.split()[0] in PLACES and all(i in lowbridge.ITEMS for i in items) and (finds is None or PLACES[finds].hidden)
    found = {q.place for q in QUESTS.values()} | {e[3] for e in EXPLORE.values()}
    for p in PLACES.values():
        assert not p.hidden or p.id in found, f"Nothing leads to {p.id}"
        assert any(p.id in r for r in ROADS)


@pytest.mark.parametrize("place", ["mill", "chapel", "hunt", "cave", "graves"])
def test_quest_fights_can_be_won_with_any_size_of_squad(place):
    wins = 0
    for n in (3, 6):
        for seed in range(4):
            party = new_party(6) + [hireling(i, 6) for i in range(n - 3)]
            b = lowbridge.stocked(PLACES[place].fight, place, party, 1, True).build(None, party)
            assert all(u.yours or u.guest for u in b.side("squad")) and b.result is None
            r = random.Random(seed)
            for u in b.units:
                u.ct += r.uniform(0, 60)
            while not b.result and b.turns < 400:
                if b.next_turn().up:
                    ai.take_turn(b)
            wins += b.result == "won"
    assert wins >= 4, place


def test_guests_move_by_themselves_and_losing_them_loses_the_fight(app, story):
    story.talked.add("found mill")
    app.fight("mill")
    sc = app.scene
    while sc.mode == "talk":
        sc.talk_on()
    wren = next(u for u in sc.b.units if u.guest)
    assert wren not in sc.placed() and sc.b.protect == "wren"
    sc.draw()
    sc.begin()
    moved = False
    for _ in range(4000):
        sc.update(.05)
        if sc.mode == "act":
            assert sc.b.active is not wren
            sc.finish("up")
        if sc.mode == "talk":
            sc.talk_on()
        moved = moved or len(wren.trail) > 1 or "wren" in str(sc.b.active and sc.b.active.id)
        if moved:
            break
    assert moved
    sc.b._hurt(wren, 9999)
    assert sc.b.result == "guest down" and sc.fight.lost["guest down"][0] == "Wren was defeated"


def test_a_quest_from_asking_to_thanks(app, story):
    gold = story.gold
    app.town()
    assert story.business("nell")[1] == "new"
    app.scene.talk("nell")
    skip(app)
    assert story.quest(QUESTS["mill"]) == "open" and story.open("mill")
    app.log()
    app.scene.draw()
    app.fight("mill")
    app.scene.go_on(None)
    skip(app)
    assert story.quest(QUESTS["mill"]) == "won" and any(p.name == "Wren" for p in story.party)
    app.town()
    app.scene.talk("nell")
    skip(app)
    assert story.quest(QUESTS["mill"]) == "done" and story.gold > gold + 150
    back = save.load()
    assert back.quest(QUESTS["mill"]) == "done" and any(p.name == "Wren" and p.art == "folk_f" and p.job == "Ranger" for p in back.party)


def test_exploring_finds_places_once(app, story):
    story.at = "pines"
    app.map()
    press(app, "Explore")
    skip(app)
    assert app.scene.found and "The Hunters' Camp" in app.scene.found[-1]
    app.scene.draw()
    app.scene.close_news()
    assert story.open("camp") and not story.can_explore("pines") and story.route("camp") == ["camp"]
    app.town("camp")
    app.scene.draw()
    app.scene.talk("bryn")
    skip(app)
    app.scene.talk("bryn")
    skip(app)
    assert story.quest(QUESTS["hunt"]) == "open" and story.open("hunt")


def test_delivering_buns(app, story):
    app.town()
    app.scene.talk("ruth")
    skip(app)
    for who, where in (("abel", "town"), ("bryn", "camp")):
        app.town(where)
        app.scene.draw()
        app.scene.talk(who)
        skip(app)
    assert story.quest(QUESTS["buns"]) == "won"
    app.town()
    app.scene.talk("ruth")
    skip(app)
    assert story.bag.get("boots") == 1 and story.business("ruth")[0].id == "chapel"


def test_old_marrow_can_be_tamed(story):
    party = new_party(8)
    b = PLACES["hunt"].fight.build(None, party)
    m = next(u for u in b.units if u.id == "boss")
    assert m.name == "Old Marrow" and b.leader == "boss" and m.size > 1.3
    u = b.units[0]
    b.active, b.tries["boss"], m.hp = u, 9, 1
    tame = lowbridge.ITEMS["whistle"].skill
    u.skills, u.pos = (tame,), next((m.pos[0] + dx, m.pos[1] + dy) for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1)) if b.inside((m.pos[0] + dx, m.pos[1] + dy)) and b._free((m.pos[0] + dx, m.pos[1] + dy)))
    b.turns = next(n for n in range(99) if random.Random(f"boss 1 {n}").random() < .9)
    b.use(tame, m.pos)
    assert b.tamed[0][0] == "Bear" and b.result == "won"


def test_nobody_says_the_default_name_when_you_have_your_own():
    names.call("Kyle")
    try:
        for q in QUESTS.values():
            assert "Joss" not in names.fill(" ".join(w[1] for w in (*q.ask, *q.thanks)))
    finally:
        names.call("Joss")
    assert side.JOINS
