"""Chapter 5: a city that can't hold itself up, the man who does the sums, and a town that isn't there any more."""
import itertools
import random

import pytest

from seamfall import ai, art, endings, lowbridge, paths, save
from seamfall.lowbridge import EXPLORE, FOLK, PLACES, QUESTS, chapter4, chapter5, choices
from seamfall.party import HEROES
from seamfall.rules import Battle, Tile
from seamfall.scenario import LOOKS_LIKE, SPEAKERS
from test_menus import app, press  # noqa: F401
from test_rules import unit
from test_wanted import answer, later, seekers, win

SKY = [p.id for p in PLACES.values() if p.region == "sky"]


def up(*more):
    """Chapter 4's over, and there's a ship."""
    st = later("take", "truth", *more)
    chapter4.begin(st)
    chapter4.reunion(st)
    for who in ("salvador", "maren", "pasang"):
        st.comes(who)
    everybody = st.party + st.rest
    st.party = [p for who in ("joss", "tarek", "freja") for p in everybody if p.id == who]
    st.rest = [p for p in everybody if p not in st.party]
    st.done |= {"buckets", "dam", "ward", "friday", "saffron", "pines4", "hill4", *chapter4.LEADS[:4]}
    st.talked |= {"chose aloud", "part dam", "part ward", "part friday"}
    st.at = "hill4"
    return st


ROUTES = [
    ("roost5", {"stores over", "said nothing", "veyr asked", "stone given", "freja stays", "boys home", "held", "lund stands", "lake out", "henrik back", "chairs told"}, "hold", "irrik"),
    ("archive5", {"bags over", "said fix", "stone kept", "freja came", "letter taken", "went back", "lund hidden", "gate first", "henrik left", "chairs kept"}, "land", "vael"),
    ("archive5", {"landed", "said nothing", "freja asked", "keys taken", "held", "lund jailed", "henrik desk", "chairs council"}, "cut", "hale")]


@pytest.mark.parametrize("help_,keys,last,joins", ROUTES)
def test_the_whole_chapter(app, help_, keys, last, joins):
    st = app.story = up()
    st.stir = lambda: None
    who = lambda: {p.id for p in st.party + st.rest}
    app.map()
    assert app.scene.title == "Chapter 5"
    answer(app, keys)
    assert st.at == "skyship" and st.goal() == chapter5.WORDS["dock5"]
    win(app, "dock5", keys)
    app.town("ninth")
    answer(app, keys)
    assert st.open("ninth") and st.route("ninth") is not None
    win(app, "chain5", keys)
    win(app, "weigh5", keys)
    assert ("freja" in who()) == ("freja stays" not in keys)
    app.town("aurelion")
    answer(app, keys)
    assert "only time for one" in st.goal() and st.open("roost5") and st.open("archive5") and not st.open("drop5")
    win(app, help_, keys)
    other = "archive5" if help_ == "roost5" else "roost5"
    assert not st.open(other) and not st.open({"archive5": "memory", "roost5": "eyrie"}[other]) and st.open({"archive5": "memory", "roost5": "eyrie"}[help_])
    assert lowbridge.picture(st, "sky") == "sky"
    win(app, "drop5", keys)
    assert type(app.scene).__name__ == "WorldMap"
    assert "freja" in who(), "She came back across the bridge"
    assert lowbridge.picture(st, "sky") == "sky2" and not st.open("ninth") and not st.open("chain5"), "It's gone"
    assert st.route("dock5") and st.route("aurelion"), "You can still get about"
    assert "henrik" in who()
    win(app, "gate5", keys)
    assert "henrik" not in who(), "He's got a job"
    win(app, "eighth5", keys)
    assert ("henrik" in who()) == ("henrik back" in keys)
    for p in ("under5", "lancers5"):
        win(app, p, keys)
    win(app, "spire5", {last})
    assert f"chose {last}" in st.talked and joins in who() and type(app.scene).__name__ == "WorldMap"
    assert lowbridge.picture(st, "sky") == ("skyland" if last == "land" else "sky2") and last in endings.seen()
    assert "story so far" in st.goal()
    assert save.load().talked == st.talked


def test_every_choice_is_remembered_and_leans_somewhere():
    mine = [p for p, place in choices.ALL.values() if place in PLACES and PLACES[place].region == "sky"]
    assert len(mine) >= 24
    for p in mine:
        assert p.who and p.did.startswith("You ") or p.key == "veyr fought", p.key
        assert p.lean and p.key in paths.LEANS
    for key in chapter5.THEN:
        assert key in paths.LEANS and key in endings.KNOWN


def test_who_gets_off_depends_on_you():
    st, best = up(), 0
    st.talked.add("chapter 5")
    some = []
    for a, b, c, d, e, q in itertools.product(("said nothing", "said fix"), ("freja asked", "freja stays"), ("stone kept", "stone given"), ("held", "went back"), ("roost5", "archive5"), (0, 3)):
        st.talked = {"chapter 5", *(f"chose {k}" for k in (a, b, c, d, "boy kept" if e == "roost5" else "keys taken")), *(f"done {x}" for x in list(chapter5.QUESTS)[:q])}
        st.done = {e}
        some.append(chapter5.got_off(st))
    assert min(some) < 200 and max(some) == chapter5.AT_BEST < chapter5.EVERYBODY, (min(some), max(some))
    here = lambda: {n.split(",")[0]: ok for n, ok in chapter5.register(st)}
    st.talked = {"chose held", "done door5"}
    assert not here()["Luz"] and not here()["Nye"] and here()["Nadia"] and here()["Corin"]
    st.talked = {"chose went back"}
    assert here()["Luz"] and not here()["Nadia"] and not here()["Elias"] and not here()["Ansa"]


def test_the_people_you_lost_arent_in_the_city():
    st = up()
    st.talked |= {"chapter 5", "chose held"}
    st.done |= {"aurelion", "drop5"}
    assert "luz2" not in st.people("aurelion") and "ansa2" not in st.people("aurelion") and "tomas2" in st.people("aurelion") and "theron" not in st.people("aurelion")
    st.talked = st.talked - {"chose held"} | {"chose went back", "done door5"}
    assert {"luz2", "ansa2", "bashir2"} <= set(st.people("aurelion")) and len(st.people("aurelion")) <= 6


def test_quests_on_the_ninth_go_with_it():
    st = up()
    st.talked |= {"chapter 5", "tomas1", "ansa1", "bashir1"}
    st.done |= {"dock5", "ninth", "chain5", "weigh5", "aurelion"}
    assert all(st.quest(QUESTS[q]) == "new" for q in chapter5.QUESTS)
    st.talked |= {"took winch5", "took door5", "door5 bashir", "door5 tomas", "door5 nye"}
    assert st.quest(QUESTS["door5"]) == "won" and st.quest(QUESTS["winch5"]) == "open"
    st.talked.add("done door5")
    st.done |= {"roost5", "drop5"}
    assert st.quest(QUESTS["winch5"]) is None and st.quest(QUESTS["places5"]) is None and st.quest(QUESTS["door5"]) == "done"


def test_ground_falls_and_gives_you_a_round_first():
    a, c, f = unit("a", "squad", (1, 5)), unit("c", "squad", (1, 1)), unit("f", "foe", (3, 0))
    b = Battle([[Tile(1, "grass") for _ in range(5)] for _ in range(6)], [a, c, f])
    b.going, b.goes = [{(x, 5) for x in range(5)}, {(x, 4) for x in range(5)}], 4
    b.chests[2, 5] = (10, ())
    assert b.cracked == {(x, 5) for x in range(5)}
    while b.turns < 3:
        b.next_turn()
        b.end_turn()
    assert b.inside((0, 5)) and a.pos == (1, 5)
    hp = a.hp
    b.next_turn()
    assert not b.inside((0, 5)) and not b.chests and a.pos == (1, 3), "Off the edge, and not on to the next bit that's going"
    assert a.hp == hp - round(a.max_hp * .4) and c.hp == c.max_hp and b.cracked == {(x, 4) for x in range(5)}
    assert any(e[0] == "fell" and len(e[1]) == 5 for e in b.events)


def test_nobody_stands_on_cracks_if_they_can_help_it():
    st = up()
    st.talked |= {"chapter 5", "chose freja came"}
    st.done |= {"aurelion", "roost5"}
    st.party = seekers(30)
    fell = 0
    for seed in range(2):
        b = lowbridge.stocked(choices.fight_at(st, "drop5"), "drop5", st.party, 1, True, story=st).build(None, st.party)
        assert len(b.going) >= 3 and not any(u.pos in b.going[-1] for u in b.side("foe"))
        rows = sum(any(b.inside((x, y)) for x in range(b.w)) for y in range(b.d))
        random.seed(seed)
        while not b.result and b.turns < 200:
            u = b.next_turn()
            if u.up:
                ai.take_turn(b)
            fell += sum(1 for e in b.events if e[0] == "hurt" and "the fall" in e[5])
            b.events.clear()
        assert sum(any(b.inside((x, y)) for x in range(b.w)) for y in range(b.d)) < rows
        assert all(b.inside(u.pos) for u in b.units if u.up)
    assert fell <= 5


def test_freja_runs_in_from_the_other_side():
    st = up()
    st.talked |= {"chapter 5"}
    st.done |= {"aurelion", "roost5"}
    gear = dict(next(p for p in st.party if p.id == "freja").gear)
    choices.outcome(st, "freja stays")
    assert "freja" not in {p.id for p in st.party}
    b = lowbridge.stocked(choices.fight_at(st, "drop5"), "drop5", st.party, 1, True, story=st).build(None, st.party)
    while b.turns < 12 and not b.result:
        b.next_turn()
        b.end_turn()
    assert any(u.id == "freja" for u in b.units)
    chapter5.after_drop(st)
    assert next(p for p in st.party if p.id == "freja").gear == gear, "She'd only gone across the city"


@pytest.mark.parametrize("place", SKY)
def test_everywhere_in_the_sky_has_a_picture_and_words(app, place):
    st = app.story = up()
    st.talked |= {"chapter 5", "chose held", "done door5"}
    st.done |= {"dock5", "ninth"}
    app.view(place).show(app.s, 1)
    p = PLACES[place]
    assert p.text and (p.kind != "wild" or p.fight)
    if p.fight:
        b = lowbridge.stocked(choices.fight_at(st, place), place, st.party, 1, True, story=st).build(None, st.party)
        assert b.sky and len(b.side("foe")) >= 3
        assert any(u.art.split(":")[0] in {x.name for x in (art.ROOT / "sprites").iterdir()} for u in b.side("foe"))
    for who in FOLK.get(place, ()):
        assert who in LOOKS_LIKE or (art.ROOT / "portraits" / f"{who}.png").exists()
        assert art.sprite_path(*LOOKS_LIKE[who], "down").exists()


def test_everybody_who_talks_up_there_looks_like_somebody():
    talks = [v for v in vars(chapter5).values() if isinstance(v, list) and v and isinstance(v[0], tuple)]
    who = {line[0] for lines in talks for line in lines if isinstance(line[0], str)} | {line[0] for lines in chapter5.THEN.values() for line in lines}
    for w in who:
        assert w in HEROES or w in LOOKS_LIKE or w in ("joss", "tarek", "freja"), w
    assert SPEAKERS["lund"] == "William" and SPEAKERS["tomas"] == "Tomás"
    assert all(k.split()[0] in PLACES for k in EXPLORE)
