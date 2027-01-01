import json

import pygame
import pytest

from seamfall import save
from seamfall.party import MOST_SKILLS, new_party, pack, unpack
from seamfall.lowbridge import ALL as FIGHTS
from seamfall.lowbridge import FOES, PLACES, Story, wild_fight
from seamfall.skills import JOBS
from test_menus import app, press  # noqa: F401


@pytest.fixture
def camp(app):
    app.story = Story(new_party(), 1, "town", "radio", {"ford", "town", "hill"})
    app.camp()
    return app


def test_the_ring_spins_all_the_way_round(camp):
    first = camp.scene.job
    seen = []
    for _ in JOBS:
        seen.append(camp.scene.job)
        press(camp, ">")
    assert sorted(seen) == sorted(JOBS) and camp.scene.job == first


def test_locked_classes_say_what_they_need_and_cannot_be_picked(camp):
    for tier in ("Advanced", "Master"):
        press(camp, tier)
        for _ in range(8):
            camp.scene.draw()
            camp.scene.become()
            press(camp, ">")
    assert camp.story.party[0].job == "Knight"


def test_changing_class_is_kept(camp):
    p = camp.story.party[0]
    camp.scene.face_job("Mage")
    press(camp, "Change to Mage")
    assert p.job == "Mage"
    assert save.load().party[0].job == "Mage"


def test_skills_stay_with_you_and_there_is_a_limit():
    p = new_party()[0]
    known = list(p.picked)
    p.become("Mage")
    assert all(p.knows(s) for s in known)
    for job in JOBS.values():
        p.classes[job.name] = [5, 0]
    for job in JOBS.values():
        for _, sk in job.skills:
            if sk.id not in p.picked:
                p.toggle(sk.id)
    assert len(p.picked) == MOST_SKILLS


def test_a_party_survives_being_saved():
    party = new_party()
    party[1].become("Monk")
    party[1].gain(350)
    assert pack(unpack(json.loads(json.dumps(pack(party))))) == pack(party)


def test_every_class_can_fight():
    for job in JOBS:
        party = new_party()
        for p in party:
            p.become(job)
        for f in FIGHTS[1:]:
            b = f.build(None, party)
            assert all(u.skills for u in b.units)


def test_nobody_from_the_squad_or_the_class_ring_is_ever_an_enemy():
    """Frontier's recruits are never enemies. Their art is in assets/classes and on the squad."""
    ours = {"hugo", "wyatt", "oliver", "tarek", "freja", "wanderer"}
    for f in FIGHTS:
        for u in f.build(None, new_party()).units:
            if u.side == "foe":
                assert u.art not in ours and u.art.lower() not in {j.lower() for j in JOBS}


def test_skill_text_fits_and_has_numbers():
    pygame.init()
    from seamfall import art
    from seamfall.skills import facts
    for job in JOBS.values():
        p = new_party()[0]
        p.become(job.name)
        for _, sk in job.skills:
            line = facts(sk, p.unit((0, 0)))
            assert art.font(13, False).size(sk.text)[0] <= 394, sk.name
            assert sum(art.font(13, True).size(w)[0] + 14 for w in line) <= 404, sk.name
            assert line[0].startswith(("Range", "Self"))
            assert not sk.power or any(w.startswith("Potency") for w in line)


def test_every_random_fight_can_be_walked_and_has_no_recruits():
    ours = {"hugo", "wyatt", "oliver", "tarek", "freja", "wanderer"}
    assert not ours & {row[2] for row in FOES.values()}
    for p in PLACES.values():
        for seed in range(12 if p.foes else 0):
            b = wild_fight(p.id, seed).build(None, new_party())
            again = wild_fight(p.id, seed).build(None, new_party())
            assert [u.pos for u in b.units] == [u.pos for u in again.units]


def test_the_story_from_the_start_to_chapter_1(app):
    """Clicks through the whole thing, winning each fight by decree."""
    app.new_game()
    said = []

    def skip():
        for _ in range(400):
            app.scene.draw()
            if type(app.scene).__name__ in ("Talk", "Card"):
                said.append(getattr(app.scene, "title", "talk"))
                app.scene.t = 9
                app.handle(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
            elif getattr(app.scene, "news", None):
                app.scene.close_news()
            else:
                return

    def walk(to):
        app.scene.go(to)
        for _ in range(3000):
            if type(app.scene).__name__ != "WorldMap" or not app.scene.steps:
                break
            app.scene.update(.05)
        skip()

    def win(place):
        assert app.place == place
        app.story.trouble.clear()
        app.scene.go_on("journal" if place == "hill" else None)
        skip()

    win("ford")
    assert app.story.route("pines") is None
    walk("town")
    app.scene.talk("joss")
    skip()
    app.scene.talk("nell")
    skip()
    app.map()
    for place in ("orchard", "pines", "quarry", "hill"):
        app.story.stir = lambda: None
        walk(place)
        app.scene.arrive()
        win(place)
    assert said[-1] == "Chapter 1" and "Chapter 1" not in said[:-1]
    st = save.load()
    assert st.part == 1 and st.saved == "journal" and [p.name for p in st.party] == ["Tarek", "Freja", "Joss"] and st.party[0].level > 1
    assert "abel" in st.people()


def test_only_words_that_do_not_give_it_away():
    """Nothing on screen calls the start a prologue."""
    import pathlib
    for f in (pathlib.Path(__file__).resolve().parents[1] / "seamfall").glob("*.py"):
        assert "prologue" not in f.read_text().lower(), f.name
