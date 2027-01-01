import json

import pygame
import pytest

from seamfall import save
from seamfall.party import MOST_SKILLS, new_party, pack, unpack
from seamfall.scenario import FIGHTS
from seamfall.skills import JOBS
from test_menus import app, press  # noqa: F401


@pytest.fixture
def camp(app):
    app.n, app.saved, app.party = 1, "radio", new_party()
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
    assert camp.party[0].job == "Knight"


def test_changing_class_is_kept(camp):
    p = camp.party[0]
    camp.scene.face_job("Mage")
    press(camp, "Change to Mage")
    assert p.job == "Mage"
    assert save.load()[2][0].job == "Mage"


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
