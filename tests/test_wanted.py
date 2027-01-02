"""Chapter 4: three people who can't find each other, one Friday, and six places with time for four."""
import itertools

import pytest

from seamfall import art, endings, lowbridge, paths, save
from seamfall.lowbridge import EXPLORE, FOLK, PLACES, QUESTS, TOWN, chapter3, chapter4, choices
from seamfall.party import FACES, hireling, tamed
from seamfall.scenario import LOOKS_LIKE
from test_menus import app, press  # noqa: F401
from test_sea import sea
from test_side import skip

GREY = [p.id for p in PLACES.values() if p.region == "grey"]
NEW = [*GREY, "friday", "pines4", "hill4"]


def later(end="take", walter="truth", *more):
    """Chapter 3's over, and the posters are up."""
    st = sea("let go", "chose villagers", "chose hand", *more, walter=walter)
    for who in ("isla", "salvador", "maren", "henrik"):
        st.comes(who)
    st.rest += [hireling(77, 15), tamed(5, "Wolf", 15)]
    st.done |= set(chapter3.road(st))
    st.talked |= {f"chose {end}", "gone nell"}
    st.talked -= {f"chose {k.key}" for p in ("dam", "cadets", "pines4") for k in choices.BEFORE[p][2]}
    st.at = "record"
    return st


def answer(app, keys):
    """Clicks through talk, cards and choices until there's something to do. keys are the answers you want, where they're offered."""
    for _ in range(400):
        app.scene.draw()
        kind = type(app.scene).__name__
        if kind in ("OnTheRadio", "TheNinth"):
            app.scene.then()
        elif kind == "Talk":
            app.scene.line = len(app.scene.lines)
            app.scene.then()
        elif kind == "Card":
            app.scene.t = 9
            app.scene.then()
        elif kind == "Choose":
            rows = [k for _, k in app.scene.rows]
            app.scene.then(next((k for k in rows if k in keys), rows[0]))
        else:
            return


def win(app, place, keys=()):
    st = app.story
    assert st.open(place) and st.route(place) is not None, place
    st.at = place
    app.fight(place)
    answer(app, keys)
    if type(app.scene).__name__ != "Screen":        # there wasn't a fight after all
        return
    for _ in range(80):
        app.scene.draw()
        if app.scene.mode != "talk":
            break
        app.scene.talk_on()
    app.scene.begin()
    app.scene.go_on(None)
    answer(app, keys)


@pytest.mark.parametrize("end,walter,leads,keys,last", [
    ("take", "truth", ("press4", "ridge", "cadets", "watch4"), {"press burned", "gunnar asked", "ship given", "left path"}, "aloud"),
    ("hide", "secret", ("hunters", "orchard4", "watch4", "press4"), {"press kept", "isla out", "apple dyed", "right path", "maud joss"}, "ashes"),
    ("give", "truth", ("ridge", "hunters", "orchard4", "cadets"), {"isla in", "ship kept", "boy left", "kieran hid"}, "forget")])
def test_the_whole_chapter(app, end, walter, leads, keys, last):
    st = app.story = later(end, walter)
    st.stir = lambda: None
    here = lambda: [p.id for p in st.party]
    app.map()
    assert app.scene.title == "Chapter 4"
    answer(app, keys)
    assert here() == ["joss", "kieran"] and not st.rest and st.goal() == chapter4.WORDS["buckets"]
    assert not any(st.open(p) for p in ("town", "record", "halfway", "saffron", "dam")), "There's no going home"
    assert FACES["joss"] == "joss2" and next(p for p in st.party if p.id == "joss").art == "joss2"
    for place, who in (("buckets", ["tarek", "henrik"]), ("dam", ["freja", "graham" if walter == "truth" else "fiona"]), ("ward", ["joss", "kieran"])):
        win(app, place, keys)
        assert here() == who
        back = save.load()
        assert [p.id for p in back.party] == who and back.at == st.at
        assert {"joss", "tarek", "freja"} <= {p.id for p in back.party + back.away}
    win(app, "friday", keys)
    assert here()[:3] == ["joss", "tarek", "freja"] and {"henrik", "kieran"} <= set(here())
    assert any(p.id == "hire77" for p in st.party + st.rest) and any(p.beast for p in st.party + st.rest)
    assert st.open("town") and st.open("record") and st.route("road") is not None
    st.at = "saffron"
    app.town("saffron")
    answer(app, keys)
    for n, place in enumerate(leads):
        assert str(4 - n) in st.goal() and not st.open("pines4")
        win(app, place, keys)
    left = set(chapter4.LEADS) - set(leads)
    assert not any(st.open(p) for p in left) and st.open("pines4"), "There's only time for four"
    win(app, "pines4", keys)
    st.at = "hill4"
    assert (last == "aloud") <= ("ridge" in leads)
    win(app, "hill4", {last})
    asked = {p: [f"chose {k.key}" in st.talked for k in table[p][2]] for table in (choices.BEFORE, choices.AFTERWARDS) for p in table if PLACES[p].id in NEW and p in st.done}
    assert all(sum(x) == 1 for x in asked.values()) and len(asked) >= 7, "Everything gets decided once"
    assert all(f"chose {k}" in st.talked for k in keys)
    assert f"chose {last}" in st.talked and last in endings.seen() and paths.leading(st.talked)
    who = {p.id for p in st.party + st.rest}
    assert {"salvador", "maren", {"forget": "gunnar", "ashes": "jory", "aloud": "pasang"}[last]} <= who
    assert ("sophia" in who) == ("ridge" in leads)
    assert ({"take": "bastian", "hide": "lucan", "give": "hester"}[end] in who) == ("watch4" in leads)
    assert save.load().talked == st.talked


def test_you_cant_read_it_out_if_nobody_kept_the_radio_on():
    st = later()
    assert "aloud" not in dict((k, w) for w, k in chapter4.choices(st))
    st.done.add("ridge")
    assert "aloud" in dict((k, w) for w, k in chapter4.choices(st))


def test_friends_turn_up_in_the_middle_of_it():
    from test_chapter2 import play
    st = later("take", "secret")
    chapter4.begin(st)
    st.switch("freja", "fiona")
    st.switch("joss", "kieran")
    st.talked.add("part friday")
    b = play(lowbridge.stocked(PLACES["friday"].fight, "friday", st.party, 1, True, story=st), st.party, 1)
    assert len(b.side("squad")) >= 4 and not b.late or b.turns < 5
    b = lowbridge.stocked(PLACES["friday"].fight, "friday", st.party, 1, True, story=st).build(None, st.party)
    assert [u.id for _, u in b.late] == ["tarek", "henrik", "freja", "fiona"]


def test_everything_in_the_grey_can_be_found():
    for press_, boy in itertools.product(("press burned", "press kept"), ("boy taken", "boy left")):
        st = later()
        chapter4.begin(st)
        st.done |= {"buckets", "dam", "ward", "friday", *chapter4.LEADS, "pines4", "hill4"}
        st.talked |= {"part dam", "part ward", "part friday", f"chose {press_}", f"chose {boy}"}
        for _ in range(6):
            for p in NEW + ["town"]:
                if st.open(p):
                    st.done.add(p)
                    st.talked |= {f"{w}1" for w in (st.people(p) if p in FOLK or p == "town" else ())}
                    if p != "town" and st.can_explore(p):
                        st.explore(p)
            for q in QUESTS.values():
                if st.quest(q) == "new":
                    st.talked |= {f"took {q.id}", *q.steps} | ({f"found {q.place}"} if q.place else set())
                if st.quest(q) == "won":
                    st.finish(q)
        left = {p for p in NEW if not st.open(p)}
        assert left == ({"attic", "night4"} if press_ == "press burned" else {"barges", "lock4"}), left
        assert all(st.route(p) is not None for p in NEW if st.open(p))
        assert ("william" in st.people("town")) == (boy == "boy taken")


def test_everybody_has_a_face_and_nobody_says_too_much(app):
    said = {}

    def hear(lines):
        for who, words, *_ in lines:
            said.setdefault(who, []).append(words)
    for p in NEW:
        f = PLACES[p].fight
        for g in [f] + (list(chapter4.WATCH.values()) if p == "watch4" else []) if f else []:
            hear((*g.intro("radio"), *g.won, *(x for m in g.moments for x in m[1])))
        for table in (choices.BEFORE, choices.AFTERWARDS):
            if p in table:
                lines, _, picks = table[p]
                st = later()
                hear(lines(st) if callable(lines) else lines)
                for k in picks:
                    hear(k.then)
        if p in EXPLORE:
            hear(EXPLORE[p][0])
        for two in FOLK.get(p, {}).values():
            hear(x for lines in two for x in lines)
    for two in TOWN[4].values():
        hear(x for lines in two for x in lines)
    for part in chapter4.PARTS:
        hear(part.lines)
    for some in (chapter4.START, chapter4.SAFFRON, chapter4.GOODBYE, chapter4.SHIP, chapter4.LAST, chapter4.FIRE_FOUR, *chapter4.THEN.values(), *chapter4.WITH.values(), *chapter4.SHIPS.values(), *chapter4.THEN_PRESS.values(), *chapter4.PAL_SAYS.values()):
        hear(some)
    for who, words in said.items():
        assert who in ("boss", "PAL", "radio") or who in LOOKS_LIKE or art.portrait(FACES.get(who, who), (60, 60)), who
        assert not any("wish" in w.lower().replace(".", "").split() and "wish you" not in w.lower() and "I wish" not in w and "I don't wish" not in w or "primordial" in w.lower() for w in words), who


def test_what_you_did_a_long_time_ago_still_matters():
    """Nearly every fight here is different because of something from the first three chapters."""
    from test_chapter2 import squad
    for place, key in (("buckets", "rusk go"), ("dam", "gunnar stay"), ("ward", "gate hold"), ("watch4", "nameless"), ("cadets", "carried"), ("hill4", "rope back"), ("pines4", "mill share")):
        party = squad(6, 20)
        size = []
        for more in (set(), {f"chose {key}"}):
            st = lowbridge.Story(party, 1, talked={"chapter 4", "chose take", *more})
            size.append(sum(u.max_hp for u in lowbridge.stocked(choices.fight_at(st, place), place, party, 1, True, story=st).build(None, party).side("foe")))
        assert size[1] < size[0], place


def seekers(level, n=6):
    """A squad that's been through three chapters, in Royal gear."""
    from seamfall.gear import ITEMS, TWO
    from seamfall.party import HEROES, new_party
    party = (new_party(level) + [HEROES[i].person(level) for i in ("henrik", "graham", "kieran")])[:n]
    for p in party:
        p.classes[p.job] = [14, 0]
        for i in ITEMS.values():
            if i.part == 3 and i.id[-1].isdigit() and i.fits(p.job) and i.slot not in p.gear and not (i.slot == "shield" and p.weapon in TWO):
                p.gear[i.slot] = i.id
    return party


@pytest.mark.parametrize("place", [p for p in NEW if PLACES[p].fight])
def test_the_new_fights_are_hard_but_fair(place):
    from test_chapter2 import play
    won = 0
    for seed in range(4):
        st = lowbridge.Story(seekers(25), 1, talked={"chapter 4", "chose take"})
        alone = {"buckets": ("joss", "kieran"), "dam": ("tarek", "henrik"), "ward": ("freja", "graham"), "friday": ("joss", "kieran")}.get(place)
        if alone:
            st.switch(*alone)
        chapter4.learned(st)
        won += play(lowbridge.stocked(choices.fight_at(st, place), place, st.party, 1, True, story=st), st.party, seed).result == "won"
    assert won >= 1, place


def test_joss_cant_trust_them_until_hes_told_them(app):
    from seamfall import bonds
    st = later()
    st.done -= {"gate"}
    st.talked -= {"chose family told", "chose family kept"}
    for w in ("tarek", "freja"):
        st.bonds[bonds.pair("joss", w)] = 999
    assert st.bond("joss", "tarek") == st.bond("freja", "joss") == 1 and st.talk_left(bonds.pair("joss", "tarek")) == 0
    st.bonds[bonds.pair("tarek", "freja")] = 999
    assert st.bond("tarek", "freja") == 3, "That's only Joss"
    st.done.add("gate")
    st.talked.add("chose family kept")
    assert st.bond("joss", "tarek") == 1
    app.story = st
    app.camp()
    app.scene.turn_page("bonds")
    app.scene.draw()
    st.done.add("friday")
    assert st.bond("joss", "tarek") == 3, "He's told Kieran by then, and it gets easier"
    st.done.discard("friday")
    st.talked ^= {"chose family kept", "chose family told"}
    assert st.bond("joss", "tarek") == 3


def test_his_brother_is_in_the_book():
    st = later()
    st.talked -= {"chose family told", "chose family kept"}
    plain = chapter4.goodbye(st)
    assert any("kite" in words for _, words, *_ in plain)
    st.talked |= {"chose family kept", "chose rafe spared"}
    assert ("freja", "Joss? You've gone white. What is it?") in chapter4.goodbye(st) and any("You've met" in w for _, w, *_ in chapter4.goodbye(st))
    told = choices.outcome(st, "rafe told")
    assert st.bag["button"] and told


def test_tarek_and_freja_come_back_as_somebody_else(app):
    from seamfall.party import LATE
    st = app.story = later()
    tarek, freja = (next(p for p in st.party if p.id == i) for i in ("tarek", "freja"))
    assert not LATE["on"] and not tarek.can("Ironclad") and not freja.can("Nightingale"), "Not before Chapter 4"
    tarek.gear = {"weapon": "sword4", "shield": "shield3", "armor": "heavy4"}
    was = {p.id: p.job for p in (tarek, freja)}
    chapter4.begin(st)
    assert not [p for p in st.party if p.job in ("Ironclad", "Nightingale")]
    for place, p, job in (("dam", tarek, "Ironclad"), ("ward", freja, "Nightingale")):
        told = chapter4.turn_to(st, next(x for x in chapter4.PARTS if x.at == place))
        assert told == [f"New class, only for {p.name}: {job}"] and p.job == job and p.second == was[p.id]
        assert {"weapon", "armor"} <= set(p.gear) and p.class_level() >= 9 and len(p.skills()) > 8
        assert not chapter4.learned(st), "It only happens once"
    assert tarek.gear["shield"] == "shield3" and st.bag["sword4"] and not freja.can("Ironclad") and not tarek.can("Nightingale")
    app.pictures.clear()
    app.camp()
    app.scene.draw()
    assert "Nightingale" in app.scene.all and "Ironclad" not in app.scene.all
    app.keep()
    assert next(p for p in save.load().party if p.id == "freja").job == "Nightingale"
