"""Classes that aren't on the wheel, and bosses that don't get easier."""
import pytest

from seamfall import ai, lowbridge as low, secrets
from seamfall.party import HEROES, KNOWN_SECRETS, new_party
from seamfall.rules import RAIN
from seamfall.skills import JOBS
from test_menus import app  # noqa: F401


@pytest.fixture(autouse=True)
def forget():
    yield
    KNOWN_SECRETS.clear()


def team(level, job=None):
    people = new_party(level) + [HEROES["graham"].person(level)]
    if job:
        people[0].classes[job], people[0].job, people[0].second = [20, 0], job, ""
    return people


def test_nobody_can_be_one_until_its_been_found():
    st = low.Story(team(10), part=3)
    st.dress()
    assert not any(st.party[0].can(c) for c in secrets.SECRET)
    for place, c in secrets.TAUGHT.items():
        assert place in low.PLACES and f"Secret class: {c}" in st.explore(place)
        assert st.party[0].can(c)
    assert not st.party[0].can("Stray") and len(KNOWN_SECRETS) == 5


@pytest.mark.parametrize("job", secrets.SECRET)
def test_every_secret_class_can_fight_and_stands_alone(job):
    from seamfall import classes
    from seamfall.gear import USES, WEARS
    assert classes.find(job) is None and classes.about(job) and job in USES and job in WEARS
    assert len(JOBS[job].skills) == 8 and len({s.id for _, s in JOBS[job].skills}) == 8
    people = team(20, job)
    for seed in range(3):
        b = low.wild_fight("pines", seed, ("guard", "thrower", "healer", "guard")).build(None, people)
        while not b.result and b.turns < 300:
            if b.next_turn().up:
                ai.take_turn(b)
        assert b.result


def fight(job):
    b = low.wild_fight("pines", 1, ("thrower", "guard", "guard", "guard")).build(None, team(20, job))
    us, them = b.side("squad"), b.side("foe")
    return b, us[0], us[1], next(u for u in them if u.skills[0].rmax > 1)


def test_what_makes_each_one_different():
    b, me, pal, archer = fight("Weatherman")
    spell = next(s for s in me.skills if s.id == "wm_bolt")
    b.weather = None
    dry = b.damage(me, spell, archer, me.pos)[0]
    b.active = me
    b.weather = None
    b.use(next(s for s in me.skills if s.id == "wm_rain"), me.pos)
    assert b.weather == RAIN and b.damage(me, spell, archer, me.pos)[0] > dry * 1.25

    b, me, pal, archer = fight("Gambler")
    hits = []
    for t in range(3):
        b.turns = t
        hits.append(b.damage(me, me.skills[0], archer, me.pos)[0])
    assert hits[0] < hits[1] < hits[2] and hits[2] > hits[0] * 2

    b, me, pal, archer = fight("Mimic")
    b._start_of_turn(me)
    once = len(me.skills)
    assert once > len(JOBS["Mimic"].skills) - 1 and me.status["borrowed"]
    b._start_of_turn(me)
    assert len(me.skills) == once, "It doesn't pile up"

    bare, dressed = team(20, "Stray")[0], team(20, "Stray")[0]
    bare.gear = {}
    assert bare.stats()["atk"] > dressed.stats()["atk"] - 12


def test_goalkeepers_stop_arrows():
    b, me, pal, archer = fight("Goalkeeper")
    shot = next(s for s in archer.skills if s.rmax > 1)
    me.pos, pal.pos = (4, 4), (5, 4)
    far = (5, 8) if shot.rmin <= 4 <= shot.rmax else (5, 7)
    close = b.damage(archer, shot, pal, far)[0]
    me.pos = (0, 0)
    assert b.damage(archer, shot, pal, far)[0] >= close * 1.7


def test_winning_with_nothing_on_teaches_you_something(app):
    app.story = low.Story(team(12), part=2)

    for dressed in (True, False):
        for p in app.story.party:
            p.gear = {"weapon": "sword1"} if dressed else {}
        app.story.talked.discard("secret Stray")
        app.fight("mill")
        while app.scene.mode == "talk":
            app.scene.talk_on()
        app.story.done.discard("mill")
        app.won({})
        assert ("secret Stray" in app.story.talked) is not dressed


@pytest.mark.parametrize("name", secrets.SUPERS)
def test_super_bosses_stay_as_strong_as_they_are(name):
    s = secrets.SUPERS[name]
    weak = secrets.super_fight(s, team(5)).build(None, team(5))
    assert all(u.level == s.level for u in weak.side("foe")) and len(weak.side("foe")) == len(s.who)
    while not weak.result and weak.turns < 300:
        if weak.next_turn().up:
            ai.take_turn(weak)
    assert weak.result not in (None, "won")


def test_they_only_turn_up_when_its_time():
    st = low.Story(team(50), part=3)
    for s in secrets.SUPERS.values():
        st.done.add(s.place)
        before = secrets.super_at(st, s.place)
        assert before is not s
    st.talked.add("chapter 3")
    st.done |= {"thaw", "record"}
    assert all(secrets.super_at(st, s.place) is s for s in secrets.SUPERS.values())
    st.talked |= {f"beat {n}" for n in secrets.SUPERS}
    assert not any(secrets.super_at(st, s.place) for s in secrets.SUPERS.values())
    assert sorted(s.level for s in secrets.SUPERS.values()) == [45, 60, 80, 99]
