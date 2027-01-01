import json

import pygame
import pytest

from seamfall import save
from seamfall.party import new_party, pack, unpack
from seamfall.lowbridge import ALL as FIGHTS
from seamfall.lowbridge import FOES, PLACES, Story, wild_fight
from seamfall.masters import ONLY
from seamfall.skills import BY_ID, JOBS, STARTERS
from test_menus import app, press  # noqa: F401


@pytest.fixture
def camp(app):
    app.story = Story(new_party(), 1, "town", "radio", {"ford", "town", "hill"})
    app.camp()
    return app


def test_the_ring_has_every_class_and_locked_ones_cannot_be_picked(camp):
    first, seen = camp.scene.job, []
    for _ in range(25):                     # the wheel, and his own
        seen.append(camp.scene.job)
        camp.scene.draw()
        if not camp.scene.open:
            camp.scene.become()
        press(camp, ">")
    assert len(set(seen)) == 25 and camp.scene.job == first
    assert camp.story.party[0].job == "Knight"


def test_a_second_class_and_passives_can_be_chosen(camp):
    p = camp.story.party[0]
    p.classes.update(Mage=[7, 0], Monk=[6, 0], Cleric=[9, 0], Wanderer=[10, 0])
    press(camp, "Skills")
    press(camp, "Secondary slot")
    press(camp, "Second Mage")
    assert save.load().party[0].second == "Mage" and {"fire", "shove"} <= {s.kind for s in p.skills()}
    for slot, i in (("reaction", "counter"), ("support", "aura"), ("movement", "move1")):
        press(camp, f"{slot.capitalize()} slot")
        camp.scene.draw()
        camp.scene.take(slot, i)
    camp.scene.take("support", "tide")          # not learned, so that only clears it
    camp.scene.take("support", "aura")
    back = save.load().party[0]
    assert back.passives == {"reaction": "counter", "support": "aura", "movement": "move1"}
    u = back.unit((0, 0))
    assert u.has("counter") and u.has("aura") and u.has("front") and u.move == JOBS["Knight"].move + 1
    press(camp, "Primary slot")
    for _ in range(16):
        press(camp, ">")
        assert camp.scene.job in JOBS
    press(camp, "Classes")
    assert camp.scene.page == "ring"


def test_changing_class_is_kept(camp):
    p = camp.story.party[0]
    camp.scene.face_job("Mage")
    press(camp, "Change to Mage")
    assert p.job == "Mage"
    assert save.load().party[0].job == "Mage"


def test_the_old_class_comes_along_as_the_second_one():
    p = new_party()[0]
    known = {s.id for s in p.skills()}
    p.become("Mage")
    assert p.second == "Knight" and known - {"strike"} <= {s.id for s in p.skills()}
    p.become("Cleric")
    assert p.second == "Knight"
    p.become("Knight")
    assert p.second == "Cleric" and sum(s.name == "Attack" for s in p.skills()) == 1


from seamfall import choices  # noqa: E402
from seamfall.secrets import SECRET  # noqa: E402


def test_every_class_teaches_twelve_skills():
    for j in JOBS.values():
        if j.name in SECRET:             # they have their own test
            continue
        assert len(j.skills) == (10 if j.name in ONLY else 12) and len({s.id for _, s in j.skills}) == len(j.skills) and j.skills[-1][0] == 20


def test_a_party_survives_being_saved():
    party = new_party()
    party[1].become("Monk")
    party[1].gain(350)
    assert pack(unpack(json.loads(json.dumps(pack(party))))) == pack(party)


def test_every_class_can_fight():
    for job in JOBS:
        party = new_party()
        for p in party:
            p.classes[job] = [20, 0]
            p.become(job)
        for f in FIGHTS[1:]:
            b = f.build(None, party)
            assert all(u.skills for u in b.units)


def test_the_opening_fights_only_use_enemy_art():
    """The squad's own art and the class art stay off everyday enemies here. Named people can be opponents later on."""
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
            assert sum(art.font(12, True).size(w)[0] + 14 for w in line if not w.startswith("Potency")) <= 390, sk.name
            assert sum(art.font(13, True).size(w)[0] + 14 for w in line if not w.startswith("Potency")) <= 350, sk.name
            assert line[0].startswith(("Range", "Self", "Aimed"))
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
    app.scene.name = "Robin"
    app.scene.done()
    app.scene.then(1)
    said = []

    def skip():
        for _ in range(400):
            app.scene.draw()
            if type(app.scene).__name__ in ("Talk", "Card"):
                said.append(getattr(app.scene, "title", "talk"))
                app.scene.t = 9
                app.handle(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
            elif type(app.scene).__name__ == "Choose" and app.scene.title in {t for _, t, _ in (*choices.BEFORE.values(), *choices.AFTERWARDS.values())}:
                app.scene.then(app.scene.rows[0][1])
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
    assert st.part == 1 and st.saved == "journal" and [p.name for p in st.party] == ["Tarek", "Freja", "Robin"] and st.party[0].level > 1
    assert "abel" in st.people()


def test_only_words_that_do_not_give_it_away():
    """Nothing on screen calls the start a prologue."""
    import pathlib
    for f in (pathlib.Path(__file__).resolve().parents[1] / "seamfall").glob("*.py"):
        assert "prologue" not in f.read_text().lower(), f.name


def test_hired_people_fill_the_squad_fight_save_and_leave(app):
    from seamfall.lowbridge import ALL
    app.story = st = Story(new_party(3), 1, "town", None, {"ford", "town", "pines", "hill"})
    app.hire()
    while len(st.party) < 6:
        app.scene.draw()
        st.gold = 5000
        for p in st.for_hire():
            app.scene.take(p)
        st.fights += 1
    app.scene.take(st.for_hire()[0])
    assert len(st.party) == 6 and len({p.id for p in st.party}) == 6
    for f in [f for f in ALL if f.id not in ("hill", "ford")] + [wild_fight("pines", s) for s in range(8)]:
        b = f.build(None, st.party)
        assert len(b.side("squad")) == 6
    assert [(p.name, p.job, p.level) for p in save.load().party] == [(p.name, p.job, p.level) for p in st.party]
    app.camp()
    app.scene.pick_person(0)
    app.scene.dismiss()
    assert len(st.party) == 6, "Special characters stay"
    app.scene.pick_person(5)
    press(app, "Dismiss")
    assert len(st.party) == 5 and len(save.load().party) == 5


def test_every_class_has_an_outfit_for_men_and_women_all_four_ways():
    from seamfall import art
    for look in "mf":
        for job in [*STARTERS, "Oathbearer"]:
            for way in ("up", "down", "left", "right"):
                assert art.sprite_path(f"folk_{look}", job, way) == art.ROOT / "sprites" / f"folk_{look}" / job.lower() / f"{way}.png"


def test_hired_people_change_outfit_and_special_ones_do_not():
    from seamfall import art
    from seamfall.party import hireling
    p, tarek = hireling(7, 2), new_party()[0]
    look = p.art
    for job in STARTERS:
        p.become(job)
        tarek.become(job)
        assert p.art == look and job.lower() in str(art.sprite_path(p.art, p.job, "down"))
        assert "tarek/down" in str(art.sprite_path(tarek.art, tarek.job, "down"))


def test_bandits_with_classes_turn_up_from_chapter_1():
    first = {u.art for s in range(30) for u in wild_fight("road", s).build(None, None).side("foe")}
    later = {u.art for s in range(30) for u in wild_fight("road", s).build(None, new_party()).side("foe")}
    assert not any("raider" in a for a in first) and {"raider_m", "raider_f"} <= later


def test_intermediate_classes_open_at_level_8_in_both(camp):
    p = camp.story.party[0]
    assert not p.can("Oathbearer")
    p.classes.update(Knight=[8, 0], Cleric=[7, 0])
    assert not p.can("Oathbearer")
    p.classes["Cleric"] = [8, 0]
    camp.scene.face_job("Oathbearer")
    press(camp, "Change to Oathbearer")
    assert p.job == "Oathbearer" and save.load().party[0].job == "Oathbearer"
    assert sum(s.name == "Attack" for s in p.skills()) == 1


def test_gear_changes_stats_range_and_skills(camp):
    st, p = camp.story, camp.story.party[0]
    before = p.stats()["atk"]
    for i in ("sword1", "spear_s", "robe1", "boots"):
        st.put(i)
    st.wear(p, "sword1")
    assert p.stats()["atk"] == before + 3
    st.wear(p, "spear_s")                       # the sword goes back in the bag
    assert st.bag["sword1"] == 1 and "spear_s" not in st.bag
    u = p.unit((0, 0))
    attack = next(s for s in u.skills if s.id == "strike")
    assert attack.rmax == 2 and any(s.name == "Skewer" for s in u.skills)
    st.wear(p, "robe1")
    assert "armor" not in p.gear, "Knights don't wear robes"
    p.become("Mage")
    st.tidy(p)
    assert "weapon" not in p.gear and st.bag["spear_s"] == 1 and not any(s.name == "Skewer" for s in p.skills())


def test_some_skills_need_the_right_weapon():
    from seamfall.gear import ITEMS
    from seamfall.rules import Battle, Tile
    p = new_party()[0]
    p.classes["Ranger"] = [5, 0]
    b = Battle([[Tile(1) for _ in range(5)] for _ in range(5)], [p.unit((0, 0))])
    u = b.units[0]
    u.skills = BY_ID["strike"], BY_ID["volley"]
    assert b.ready(u, u.skills[0]) and not b.ready(u, u.skills[1])
    u.weapon = "bow"
    assert b.ready(u, u.skills[1])
    assert all(i.fits(j) is not None for i in ITEMS.values() for j in JOBS)


def test_the_shop_takes_gold_and_gives_half_back(camp):
    from seamfall.gear import ITEMS
    st = camp.story
    st.gold = 130
    camp.shop()
    camp.scene.draw()
    camp.scene.buy(ITEMS["sword1"])
    camp.scene.buy(ITEMS["sword1"])
    assert st.gold == 10 and st.bag == {"sword1": 1}
    press(camp, "Sell")
    camp.scene.sell(ITEMS["sword1"])
    assert st.gold == 70 and not st.bag and save.load().gold == 70
    for tab in camp.scene.TABS:
        camp.scene.turn(tab)
        camp.scene.draw()


def test_what_the_first_three_wore_turns_up_on_the_lower_road(camp):
    from seamfall.party import first_party
    st = Story(first_party(), 0, "hill", None, {"ford", "town", "pines"})
    st.put("sword1")
    st.wear(st.party[0], "sword1")
    st.move_on()
    b = PLACES["road"].fight.build(None, st.party)
    st.spoils("road", b, True)
    assert st.bag == {"sword_s": 1, "sword1": 1} and not st.packs
