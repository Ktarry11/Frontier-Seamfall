"""Chapter 3: a third map, a ship, a town you can only find one of, and three ways for it to end."""
import itertools

import pytest

from seamfall import art, endings, lowbridge, paths, save
from seamfall.lowbridge import AFLOAT, EXPLORE, FOLK, GOODS, PLACES, QUESTS, ROADS, Story, chapter2, chapter3
from seamfall.party import HEROES, new_party
from seamfall.scenario import LOOKS_LIKE
from test_chapter2 import DONE, play, squad
from test_highroad import far
from test_menus import app, press  # noqa: F401
from test_side import skip

SEA = [p.id for p in PLACES.values() if p.region == "sea"]
MAIN = {"toll", "beacon", "knots", *(p for p in chapter3.ROAD if isinstance(p, str))}


def sea(key="let go", *more, walter="truth"):
    """Over the bridge and under the ice, with whoever you'd have by then."""
    st = far(walter, f"chose {key}", "chapter 3", *more)
    st.done.add("bridge")
    st.at = "bridge"
    st.leave("pasang")
    st.leave("saoirse")
    st.away = [HEROES["pasang"].person(8)]
    return st


@pytest.mark.parametrize("place", [p for p in SEA if PLACES[p].fight])
def test_the_new_fights_are_hard_but_fair(place):
    won = 0
    for level, seed in itertools.product((16, 22), range(4)):
        party = squad(6, level)
        won += play(lowbridge.stocked(PLACES[place].fight, place, party, 1, True, story=Story(party, 1)), party, seed).result == "won"
    assert won >= (3 if place in MAIN else 2), place


@pytest.mark.parametrize("key,across,whale,lucan,end", [("let go", "toll", "villagers", "bring", "take"), ("after", "beacon", "wakeful", "hand", "hide"), ("ask", "knots", "villagers", "hand", "give")])
def test_the_whole_chapter(app, key, across, whale, lucan, end):
    st = app.story = sea(key)
    st.talked.discard("chapter 3")
    st.comes("saoirse")
    here = lambda: {p.id for p in st.party + st.rest}
    app.map()
    assert app.scene.title == "Chapter 3"
    app.scene.then()
    skip(app)
    assert "saoirse" not in here()
    way = chapter3.road(st)
    assert len([p for p in way if PLACES[p].fight]) == 10 and across in way
    assert not any(st.open(p) for p in {"toll", "beacon", "knots"} - {across})
    picks = {"whale": whale, "library": lucan}
    for place in way:
        assert st.open(place) and st.route(place) is not None, place
        assert st.goal() == chapter3.WORDS[place]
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
        app.scene.go_on(None)
        skip(app)
        if place in picks:
            app.scene.draw()
            app.scene.then(picks[place])
            skip(app)
        if place == "under":
            assert "jory" in here()
        if place == "quay":
            assert "salvador" in here()
        app.scene.draw()
    assert key != "after" or "isla" in here()
    assert "jory" not in here() and {"salvador", "maren"} <= here()
    press(app, dict((k, w) for w, k in chapter3.CHOICES)[end])
    skip(app)
    app.scene.draw()
    assert app.scene.title == "End of Chapter 3"
    app.scene.then()
    app.scene.draw()
    assert {"take": "bastian", "hide": "lucan", "give": "hester"}[end] in here()
    assert end in endings.seen() and paths.leading(st.talked)
    back = save.load()
    assert back.talked == st.talked and back.open("record")
    town, never = ("coral", "wrecks") if whale == "villagers" else ("wrecks", "coral")
    assert st.open(town) and not st.open(never) and st.route(town) and not st.route(never)
    app.town(town)
    app.scene.draw()
    shop = {i.id for i in st.stock(town)}
    assert set(GOODS[town]) <= shop and not set(GOODS[never]) & shop and "sword4" in shop


def test_everything_on_the_sea_can_be_found():
    for key, whale, lucan in itertools.product(("let go", "after", "ask"), ("villagers", "wakeful"), ("hand", "bring")):
        st = sea(key, f"chose {whale}", f"chose {lucan}")
        for _ in range(7):
            for p in SEA:
                if st.open(p):
                    st.done.add(p)
                    st.talked |= {f"{w}1" for w in (st.people(p) if p in FOLK else ())}
                    if st.can_explore(p):
                        st.explore(p)
            for q in QUESTS.values():
                if st.quest(q) == "new":
                    st.talked |= {f"took {q.id}", *q.steps}
                    if q.place:
                        st.talked.add(f"found {q.place}")
                if st.quest(q) == "won":
                    st.finish(q)
        left = {p for p in SEA if not st.open(p)}
        want = {"toll", "beacon", "knots"} - {chapter3.across(st)} | ({"wrecks", "hold"} if whale == "villagers" else {"coral", "pearl"}) | {"vault" if lucan == "bring" else "oldroom"}
        assert left == want, left ^ want
        assert all(st.route(p) is not None for p in SEA if st.open(p))


def test_everybody_has_a_face_and_nobody_says_too_much():
    said = {}
    for p in SEA:
        f = PLACES[p].fight
        for who, words, *_ in (*f.intro("radio"), *f.won, *(x for m in f.moments for x in m[1])) if f else ():
            said.setdefault(who, []).append(words)
    for p in ("saltstair", "coral", "wrecks", "whitecity", "greenship"):
        for two in FOLK[p].values():
            for who, words in (x for lines in two for x in lines):
                said.setdefault(who, []).append(words)
    for lines in (chapter3.START, chapter3.GOODBYE, chapter3.LAST, *chapter3.THEN.values(), *chapter3.WHALE_THEN.values(), *chapter3.LIBRARY_THEN.values()):
        for who, words in lines:
            said.setdefault(who, []).append(words)
    for who, words in said.items():
        assert who == "boss" or who in LOOKS_LIKE or art.portrait({"joss": "wanderer"}.get(who, who), (60, 60)), who
        assert not any("wish" in w.lower().split() or "primordial" in w.lower() for w in words), who


def test_who_comes_down_to_the_tombs():
    for key, who in (("bring", "lucan"), ("hand", "corwin")):
        st = sea("ask", f"chose {key}")
        b = lowbridge.stocked(PLACES["tombs"].fight, "tombs", st.party, 1, True, story=st).build(None, st.party)
        u = next(u for u in b.units if u.id == who)
        assert u.guest and u.side == "squad"


def test_you_sail_and_then_you_walk(app):
    st = app.story = sea()
    st.done |= {"under", "saltstair", "quay", "toll", "whale"}
    st.at = "quay"
    app.map()
    sc = app.scene
    assert sc.region == "sea"
    sc.go("toll")
    sc.draw()
    assert {"quay", "toll"} <= AFLOAT
    st.at, sc.steps = "under", []
    app.map()
    sc = app.scene
    sc.go("bridge")
    for _ in range(600):
        sc.update(.05)
        if not sc.steps:
            break
    assert st.at == "bridge" and sc.region == "high"


def test_a_ship_has_a_way_back_up():
    import random
    for seed in range(30):
        tiles = lowbridge._try_map(random.Random(seed), "deck", 16, 14)
        low = [(x, y) for y in range(14) for x in range(16) if tiles[y][x].h < 2]
        assert low and any(tiles[y][x].h == 1 and tiles[y + 1][x].h == 2 and tiles[y - 1][x].h == 2 for x, y in low)


def test_a_girl_starts_a_book(app):
    st = app.story = sea("let go", "tilda1", "took book", "after ines", "after pell", "after corwin", "ines1", "pell1", "corwin1")
    st.done |= set(chapter3.road(st))
    for who, town in (("ines", "saltstair"), ("pell", "saltstair"), ("corwin", "whitecity")):
        app.town(town)
        app.scene.draw()
        app.scene.talk(who)
        skip(app)
    assert st.quest(QUESTS["book"]) == "won"


def test_the_man_in_the_red_hat():
    """One thread, three chapters: his wife, his hat, and the boy who met him."""
    st = sea("ask", "chose villagers", "maud1")
    st.done |= set(chapter3.road(st))
    q = QUESTS["redhat"]
    assert "maud" in st.people() and st.quest(q) == "new"
    st.talked.add("took redhat")
    for place in ("white", "whale"):
        assert st.quest(q) == "open" and st.can_explore(place)
        st.explore(place)
    assert st.quest(q) == "won" and st.business("maud") == (q, "won")


def test_he_says_back_what_you_did():
    plain = len(chapter3.GOODBYE)
    st = sea("ask", "chose warn", "chose wakeful", "chose bring")
    lines = chapter3.goodbye(st)
    assert len(lines) > plain + 8 and lines[-1] == chapter3.GOODBYE[-1]
    other = chapter3.goodbye(sea("let go", "chose burn", "chose villagers", "chose hand", walter="secret"))
    assert len({w for _, w in lines} & {w for _, w in other}) == plain
    for key, left in (("take", "let go"), ("hide", "after"), ("give", "ask")):
        end = chapter3.after(sea(left), key)
        assert end[-1][0] == "joss" and "Friday" in " ".join(w for _, w in end)


def test_a_game_from_before_this_was_here(app):
    st = Story(new_party(12), 1, "bridge", "radio", set(DONE) | {"bridge"} | set(chapter2.road(Story(new_party(1), 1, done={"house"}, talked={"chose truth"}))), {"chose truth", "chapter 2", "chose let go"})
    save.store(st)
    app.resume()
    assert app.scene.title == "Chapter 3"


def test_what_is_found_is_real():
    from seamfall.gear import ITEMS
    for p in SEA:
        assert all(i in ITEMS for i in PLACES[p].reward[1])
    for k, (lines, gold, items, finds) in EXPLORE.items():
        assert all(i in ITEMS for i in items) and (finds is None or finds in PLACES), k
    assert all(i in ITEMS for q in QUESTS.values() for i in q.reward[1])
    assert all(a in PLACES and b in PLACES for a, b in ROADS)
