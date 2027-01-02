"""The High Country: two maps, two towns you can only find one of, and choices that somebody remembers."""
import random

import pytest

from seamfall import lowbridge, paths, save, settings
from seamfall.lowbridge import EXITS, EXPLORE, GOODS, PLACES, QUESTS, REGIONS, ROADS, Story, chapter2
from seamfall.party import new_party
from test_chapter2 import DONE, play, squad
from test_menus import app, press  # noqa: F401
from test_side import PLAIN, skip

NEW = [p.id for p in PLACES.values() if p.region == "high" and p.fight and p.id not in ("steps", "paper", "tents", "bridge")]


def far(walter="truth", *more):
    """Everything on the main road done."""
    st = Story(squad(5), 1, "gate", None, set(DONE), {"nell1", "ruth1", "abel1", "chapter 2", f"chose {walter}", *PLAIN, *more})
    st.stir = lambda: None
    st.done |= set(chapter2.road(st)) - {"bridge"}
    return st


@pytest.mark.parametrize("place", NEW)
def test_the_new_fights_are_hard_but_fair(place):
    won = 0
    for n in (4, 6):
        for seed in range(4):
            party = squad(n, 9)
            won += play(lowbridge.stocked(PLACES[place].fight, place, party, 1, True, story=Story(party, 1)), party, seed).result == "won"
    assert won >= 3, place


def test_every_road_stays_on_the_map_and_comes_out_the_other_side():
    for a, b in ROADS:
        for x, y in ((a, b), (b, a)):
            way = lowbridge.road(x, y)
            assert way[-1] == PLACES[y].pos
            assert way.count(None) == (PLACES[a].region != PLACES[b].region)
    spots = [(p.region, p.pos) for p in PLACES.values()]
    assert all(REGIONS[r] and 40 < x < 1240 and 60 < y < 690 and not ((x > 780 if r == "sky" else x < 500) and y > 570) for r, (x, y) in spots)            # and not under the panel


def test_walking_from_one_map_to_the_other(app):
    st = app.story = far()
    st.at = "steps"
    app.map()
    sc = app.scene
    sc.draw()
    assert sc.region == "high" and EXITS["high", "low"]
    sc.go("pass")
    for _ in range(600):
        sc.update(.05)
        sc.draw()
        if not sc.steps:
            break
    assert st.at == "pass" and sc.region == "low"


@pytest.mark.parametrize("walter,mine,other,fight", [("truth", "press", "newhalifax", "sheds"), ("secret", "newhalifax", "press", "night")])
def test_you_only_ever_find_one_of_the_two_towns(app, walter, mine, other, fight):
    st = app.story = far(walter)
    assert st.open(mine) and not st.open(other) and st.route(mine) and not st.route(other)
    app.town(mine)
    assert app.scene.lines == list(chapter2.ARRIVE[mine])
    skip(app)
    app.scene.draw()
    app.shop()
    app.scene.draw()
    shop = {i.id for i in st.stock(mine)}
    assert set(GOODS[mine]) <= shop and not set(GOODS[other]) & shop and not set(GOODS[mine]) & {i.id for i in st.stock("town")}
    press(app, "Back")
    assert app.scene.place == mine
    st.done -= {fight, mine}
    assert not st.open(mine)
    assert all(q.giver not in st.people(mine) for q in QUESTS.values() if q.giver in lowbridge.FOLK[other])


@pytest.mark.parametrize("key,finds,never", [("warn", "yellow", "strongroom"), ("burn", "strongroom", "yellow")])
def test_what_you_did_with_the_letters_changes_what_is_out_there(app, key, finds, never):
    st = app.story = far("truth", f"chose {key}")
    st.at = "three"
    app.map()
    press(app, "Explore")
    skip(app)
    assert st.open(finds) and not st.open(never) and st.route(finds)
    count = {k: [len(lowbridge.stocked(PLACES[p].fight, p, st.party, 1, True, story=s).build(None, st.party).side("foe")) for s in (Story(st.party, 1), st)] for k, p in (("burn", "lake"), ("warn", "gate"))}
    for k, (before, after) in count.items():
        assert after == before - (k == key), k


def test_what_you_told_tobias(app):
    for key in ("safe", "know"):
        st = app.story = far()
        app.decide("lake", [], [])
        app.scene.draw()
        app.scene.then(key)
        skip(app)
        here = [p.name for p in st.party + st.rest]
        assert ("Tobias" in here) == (key == "know") and ("tobias" in st.people("halfway")) == (key == "safe") and "ivy" in st.people("halfway")
        assert bool(st.bag.get("shield_s")) == (key == "safe")
        app.town("halfway")
        app.scene.draw()
        assert save.load().talked == st.talked


def test_letters_and_buses(app):
    st = app.story = far("truth", "lucia1", "done sled", "took post", "stan1", "found busstop")
    for who in ("nell", "abel"):
        app.town()
        st.talked |= {f"after {who}"}
        app.scene.draw()
        app.scene.talk(who)
        skip(app)
    assert st.quest(QUESTS["post"]) == "won"
    st.talked.add("took seven")
    st.at = "street"
    app.explore("street")
    skip(app)
    assert st.quest(QUESTS["seven"]) == "won"
    app.town("busstop")
    app.scene.draw()
    app.scene.talk("stan")
    skip(app)
    assert st.quest(QUESTS["seven"]) == "done"


def test_everything_can_be_found():
    for walter in ("truth", "secret"):
        for key in ("burn", "warn"):
            st = far(walter, f"chose {key}")
            for _ in range(6):
                for p in list(PLACES):
                    if st.open(p) and PLACES[p].region == "high":
                        st.done.add(p)
                        st.talked |= {f"{w}1" for w in (st.people(p) if p in lowbridge.FOLK else ())}
                        if st.can_explore(p):
                            st.explore(p)
                for q in QUESTS.values():
                    if st.quest(q) == "new":
                        st.talked.add(f"took {q.id}")
                        if q.place:
                            st.talked.add(f"found {q.place}")
                        st.talked |= set(q.steps)
                    if st.quest(q) == "won":
                        st.finish(q)
            left = {p for p in PLACES if PLACES[p].region == "high" and not st.open(p)}
            want = {"paper", "sheds", "press", "boiler"} if walter == "secret" else {"tents", "night", "newhalifax", "signal"}
            assert left == want | {"strongroom" if key == "warn" else "yellow"}, left
            assert all(st.route(p) is not None for p in PLACES if st.open(p)), [p for p in PLACES if st.open(p) and st.route(p) is None]


def test_an_old_game_still_opens(app):
    st = Story(squad(5), 1, "paper", None, set(DONE) | {"steps", "paper"}, {"chose truth", "chapter 2"})
    save.store(st)
    back = save.load()
    assert back.open("sheds") and back.route("sheds")
    st.done.add("bridge")
    save.store(st)
    assert all(p in save.load().done for p in chapter2.road(st))


def test_the_new_choices_lean_somewhere():
    for title, rows, then in chapter2.ASKS.values():
        for words, key in rows:
            assert key in paths.LEANS and key in then


def test_the_quest_log_has_pages(app):
    st = app.story = far("truth", *[f"took {q}" for q in QUESTS])
    app.log()
    app.scene.draw()
    press(app, "Next")
    app.scene.draw()
    assert app.scene.at == 1
    press(app, "Previous")
    press(app, "Back")
    assert st.at == "gate"


def test_everybody_who_talks_has_a_face():
    from seamfall import art
    from seamfall.scenario import LOOKS_LIKE
    said = {who for p in PLACES.values() if p.fight and p.region == "high" for who, *_ in (*p.fight.intro("radio"), *p.fight.won, *(x for m in p.fight.moments for x in m[1]))}
    said |= {who for folk in lowbridge.FOLK.values() for two in folk.values() for lines in two for who, *_ in lines} | {w for q in QUESTS.values() for w, *_ in (*q.ask, *q.thanks)}
    for who in said - {"boss"}:
        assert who in LOOKS_LIKE or art.portrait({"joss": "wanderer"}.get(who, who), (60, 60)), who


@pytest.mark.parametrize("walter,who", [("truth", "anselm"), ("secret", "yusuf")])
def test_somebody_you_beat_comes_along_to_the_letter_house(app, walter, who):
    st = far(walter)
    fight = lowbridge.stocked(PLACES["letters"].fight, "letters", st.party, 1, True, story=st)
    b = fight.build(None, st.party)
    u = next(u for u in b.units if u.id == who)
    assert u.guest and u.side == "squad" and sum(v.id == who for v in b.units) == 1 and len({v.pos for v in b.units}) == len(b.units)
    b.turns = 2
    assert fight.moment(b, set())[1][0][0] == who
    assert not any(v.id in ("anselm", "yusuf") and v.id != who for v in b.units)


def test_joss_asks_about_earth_round_the_fire():
    for place, lines in chapter2.FIRES.items():
        assert place in PLACES and {w for w, *_ in lines} <= {"joss", "tarek", "freja", "pasang", "salvador", "jory"}


def test_enemies_keep_up_but_a_few_levels_below():
    from seamfall.scenario import match, scavengers
    for level in (1, 3, 5):
        assert {u.level for u in match(scavengers(), squad(4, level))} <= {level}, "Nothing's different early on"
    last = 0
    for level in (9, 20, 50, 99):
        foes = match(scavengers(), squad(6, level))
        assert foes[0].level == level and all(1 <= level - u.level <= 3 for u in foes[1:])
        assert foes[1].hp > last
        last = foes[1].hp
    party = squad(6, 30)
    party[5].level = party[4].level = 1                 # bringing somebody new doesn't make it easy
    assert match(scavengers(), party)[0].level == 30


def test_difficulty_only_changes_the_enemies(app):
    st, was = far(), []
    fight = lowbridge.stocked(PLACES["gate"].fight, "gate", st.party, 1, True, story=st)
    for hard in range(4):
        settings.now["hard"] = hard
        b = fight.build(None, st.party)
        was.append((sum(u.hp for u in b.side("foe")), sum(u.atk for u in b.side("foe")), sum(u.hp for u in b.side("squad")), len(b.units)))
    assert [w[0] for w in was] == sorted({w[0] for w in was}) and [w[1] for w in was] == sorted({w[1] for w in was})
    assert len({w[2:] for w in was}) == 1
    app.options()
    press(app, "Unbound")
    assert settings.now["hard"] == 0
    settings.now["hard"] = 7
    settings.save()
    settings.load()
    assert settings.now["hard"] == 1
