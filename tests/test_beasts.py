"""Monsters: taming them, keeping them, and fighting with them."""
import random

import pygame
import pytest

from seamfall import ai, art, save
from seamfall.beasts import BEASTS, UNDEAD
from seamfall.gear import ITEMS
from seamfall.lowbridge import PLACES, Story, foe, wild_fight
from seamfall.party import MOST_RESERVE, hireling, new_party, tamed
from seamfall.rules import Battle, Tile
from seamfall.skills import BY_ID, facts
from test_menus import app, press  # noqa: F401


def flat(h=1):
    return [[Tile(h) for _ in range(9)] for _ in range(9)]


def tamer(at=(4, 4)):
    p = new_party(5)[0]
    p.gear["accessory"] = "whistle"
    return p.unit(at)


def test_every_monster_has_its_pictures_and_words_that_fit():
    pygame.init()
    for kind, j in BEASTS.items():
        p = tamed(1, kind, 20)
        assert [s.id for s in p.skills()] == [s.id for _, s in j.skills]
        for way in ("up", "down", "left", "right"):
            assert art.sprite_path(p.art, kind, way) == art.ROOT / "sprites" / p.art / f"{way}.png"
        assert (art.ROOT / "portraits" / f"{p.art}.png").exists()
        for _, sk in j.skills:
            assert art.font(13, False).size(sk.text)[0] <= 394, sk.name
            assert facts(sk, p.unit((0, 0)))


def test_every_item_has_a_picture():
    pygame.init()
    pygame.display.set_mode((10, 10))
    from seamfall import gear
    for i in ITEMS.values():
        assert gear.icon(i).get_bounding_rect().w > 20


def test_taming_needs_a_whistle_and_a_hurt_beast():
    u, wolf, ghoul = tamer(), foe("wolf", 1, (4, 3)), foe("Ghoul", 1, (4, 5))
    b = Battle(flat(), [u, wolf, ghoul])
    b.active, tame = u, BY_ID.get("tame") or next(s for s in u.skills if s.id == "tame")
    ghoul.hp = 1
    assert b.targets(u, tame) == []
    wolf.hp = int(wolf.max_hp * .4)
    assert b.targets(u, tame) == [wolf.pos], "Undead don't listen to a whistle"
    b.tries[wolf.id] = 9
    b.turns = next(n for n in range(99) if random.Random(f"{wolf.id} {wolf.hp} {n}").random() < .9)
    b.use(tame, wolf.pos)
    assert wolf.side == "squad" and b.tamed == [("Wolf", wolf.level)] and b.result is None
    b._hurt(ghoul, 99)
    assert b.result == "won"


def test_necromancers_and_beastmasters_do_it_without_a_whistle():
    for job, kind in (("Necromancer", "Wraith"), ("Beastmaster", "Bear")):
        p = hireling(3, 10)
        p.classes[job] = [10, 0]
        p.become(job)
        u, t = p.unit((4, 4)), foe(kind, 1, (4, 3))
        t.hp = 1
        b = Battle(flat(), [u, t])
        b.active = u
        b.turns = next(n for n in range(99) if random.Random(f"{t.id} 1 {n}").random() < .5)
        b.use(u.skills[-1], t.pos)
        assert b.tamed[0][0] == kind and b.result == "won"


def test_a_tamed_monster_joins_is_saved_and_can_be_let_go(app):
    st = app.story = Story(new_party(4), 1, "pines", None, {"ford", "town", "pines", "hill"})
    b = wild_fight("pines", 3).build(None, st.party)
    b.tamed = [("Spider", 4)] * 5
    said = st.spoils("pines", b, False)
    assert len(st.party) == 6 and len(st.rest) == 2 and "camp" in said[-1]
    assert len({p.name for p in st.party + st.rest}) == 8
    st.put("scarf")
    st.wear(st.party[3], "scarf")
    app.keep()
    back = save.load()
    assert [(p.id, p.name, p.job, p.level, p.gear) for p in back.party + back.rest] == [(p.id, p.name, p.job, p.level, p.gear) for p in st.party + st.rest]
    app.camp()
    app.scene.pick_person(3)
    for page in ("Skills", "Gear", "Squad"):
        press(app, page)
        app.scene.draw()
    tarek = st.party[0]
    app.scene.swap(tarek)
    assert tarek in st.party, "People with a story stay"
    spider = st.party[3]
    app.scene.swap(spider)
    assert spider in st.rest
    app.scene.dismiss(spider)
    assert spider not in st.rest and st.bag["scarf"] == 1
    st.rest += [tamed(900 + i, "Wolf", 1) for i in range(MOST_RESERVE)]
    st.party += [tamed(800, "Bear", 1)]
    assert not st.room


def test_monsters_keep_their_class_and_learn_by_themselves():
    p = tamed(5, "Drake", 1)
    assert not p.can("Knight") and len(p.skills()) == 2
    p.gain(300)
    assert p.level == 4 and "d_tail" in [s.id for s in p.skills()]
    assert not ITEMS["whistle"].fits("Drake") and not ITEMS["sword1"].fits("Drake") and ITEMS["boots"].fits("Drake")


def test_what_makes_some_of_them_different():
    g = flat()
    g[4][4].h, g[4][5].h = 1, 6
    hawk, drake, spider = tamed(1, "Hawk", 5).unit((4, 4)), tamed(2, "Drake", 5).unit((0, 0)), tamed(3, "Spider", 5).unit((0, 8))
    t = foe("bandit", 1, (0, 7))
    b = Battle(g, [hawk, drake, spider, t])
    assert (5, 4) in b.reachable(hawk)
    hawk.pos = (5, 4)
    assert (4, 4) in b.reachable(hawk)
    drake.hp = 10
    b.fire[(0, 0)] = 99
    b._start_of_turn(drake)
    assert drake.hp > 10
    loose = b.damage(spider, spider.skills[0], t)[0]
    t.status["pinned"] = True
    assert b.damage(spider, spider.skills[0], t)[0] == pytest.approx(loose * 1.3, abs=1)


@pytest.mark.parametrize("kind", list(BEASTS))
def test_the_computer_can_play_every_monster(kind):
    for seed in range(3):
        r = random.Random(seed)
        team = [tamed(i, kind, 16).unit((2 + 2 * i, 8)) for i in range(3)]
        for i, u in enumerate(team):
            u.id = f"me{i}"
        foes = [foe(k, i, (2 + 2 * i, 1)) for i, k in enumerate((kind, "crossbow", r.choice(list(BEASTS))))]
        for f in foes:
            f.hp = f.max_hp = 120
        b = Battle(flat(), team + foes)
        while not b.result and b.turns < 300:
            if b.next_turn().up:
                ai.take_turn(b)
        assert b.result, kind


def test_monsters_turn_up_from_chapter_1_and_get_rarer_ones_later():
    kinds = lambda level: {u.name for p in PLACES if PLACES[p].foes for s in range(14) for u in wild_fight(p, s).build(None, new_party(level)).side("foe")}
    assert not {u.name for s in range(30) for u in wild_fight("pines", s).build(None, None).side("foe")} & {"Bear", "Spider"}
    early, late = kinds(2), kinds(12)
    wild = {k for p in PLACES.values() for k, _ in p.wild}
    from seamfall.beasts import EVOLVE
    assert "Drake" not in early and {k for k in wild if "Royal" not in k} <= late and not set(EVOLVE.values()) & late
    assert set(BEASTS) == wild | set(EVOLVE.values()) | {"Wolf", "Boar"} - {"wolf"}, "You can find all of them"
    assert len(set(EVOLVE.values()) & kinds(34)) > 15


def test_painted_effects_are_used_when_they_are_there(app, tmp_path, monkeypatch):
    from seamfall import effects
    (tmp_path / "effects").mkdir()
    strip = pygame.Surface((360, 60), pygame.SRCALPHA)
    strip.fill((255, 200, 40, 255))
    for name in ("slash", "heal"):
        pygame.image.save(strip, str(tmp_path / "effects" / f"{name}.png"))
    monkeypatch.setattr(art, "ROOT", tmp_path)
    art.forget()
    u = tamer()
    for sk in (BY_ID["slash"], BY_ID["mend"]):
        act = effects.Act(sk, u, (4, 3), 1, [])
        act.t = act.lands + .05
        s = pygame.Surface((300, 300))
        act.draw(s, (100, 150), (200, 150), [], 1)
        assert s.get_at((200, 140))[0] > 230
    art.forget()


def test_random_groups_have_a_mix_of_jobs():
    from seamfall.lowbridge import BACK, FRONT, HELP, LOCAL
    jobs, groups = set(), 0
    for p in ("ford", "pines", "quarry", "hill", "road"):
        for s in range(40):
            gang = wild_fight(p, s).build(None, new_party(6) + [hireling(i, 6) for i in range(3)]).side("foe")
            jobs |= {u.job for u in gang}
            help_ = [u for u in gang if u.job in ("Healer", "Support", "Cleric")]
            groups += bool(help_)
            assert len(help_) <= 4 and any(u.job not in ("Healer", "Support", "Cleric") for u in gang)
    assert {"Tank", "Melee", "Ranged", "Caster", "Healer", "Support", "Beast", "Undead"} <= jobs and groups > 60
    for k in {*FRONT, *BACK, *HELP, *(k for ks in LOCAL.values() for k in ks)}:
        for at in ((1, 1), (2, 1)):
            u = foe(k, 0, at)
            assert art.sprite_path(u.art, u.job, "down").exists()
            for s in u.skills:
                assert art.font(13, False).size(s.text)[0] <= 394


def test_you_can_name_yourself_and_your_monsters(app):
    from seamfall import names
    app.new_game()
    app.scene.name = "Tarek"
    app.scene.done()
    assert type(app.scene).__name__ == "NameIt", "That one's taken"
    app.scene.name = ""
    for c in "Kyle":
        app.handle(pygame.event.Event(pygame.KEYDOWN, key=0, unicode=c))
    app.scene.draw()
    app.handle(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, unicode="\r"))
    assert names.you == "Kyle" and names.fill("Tell Joss hello.") == "Tell Kyle hello."
    st = app.story = Story(new_party(4), 1, "pines", None, {"ford", "town", "pines", "hill"})
    assert st.party[2].name == "Kyle"
    app.wild("pines")
    app.scene.b.tamed = [("Spider", 4)]
    app.scene.go_on(None)
    app.scene.name = "Gerald"
    app.scene.done()
    assert type(app.scene).__name__ == "WorldMap" and save.load().party[3].name == "Gerald" and save.load().party[2].name == "Kyle"
    app.camp()
    app.scene.pick_person(3)
    press(app, "Rename")
    app.scene.name = "Geraldine"
    app.scene.done()
    assert type(app.scene).__name__ == "Camp" and save.load().party[3].name == "Geraldine"
    app.scene.pick_person(0)
    app.scene.rename()
    assert type(app.scene).__name__ == "Camp", "Tarek keeps his name"
    names.call("Joss")


def test_skeletons_use_a_sword_and_shield_and_bears_are_strong_without():
    p, bear = tamed(1, "Skeleton", 9), tamed(2, "Bear", 9)
    st = Story(new_party(9) + [p, bear])
    for i in ("sword2", "shield2", "heavy2", "staff1"):
        st.put(i, 2)
        st.wear(p, i)
        st.wear(bear, i)
    assert set(p.gear) == {"weapon", "shield", "armor"} and not bear.gear
    assert bear.stats()["atk"] >= BEASTS["Bear"].atk + 8 + 3


def test_some_monsters_grow_up_and_keep_their_name(app):
    from seamfall.beasts import BEASTS, EVOLVE, evolves_at
    from seamfall.party import pack, unpack
    steps = lambda k: 1 + steps(EVOLVE[k]) if k in EVOLVE else 0
    assert {steps(k) for k in BEASTS if k not in EVOLVE.values()} == {0, 1, 2}, "Some never do, some do once, some do twice"
    assert steps("Snow Leopard") == 0 and steps("Wolf") == 1 and steps("Young Red Dragon") == 2
    st = app.story = Story(new_party(5), 1, "town", None, {"ford", "town"})
    for n, (old, new) in enumerate(EVOLVE.items()):
        at = evolves_at(old)
        p = tamed(n, old, at - 1)
        p.evolve()
        assert p.job == old, "Too young"
        p.level, p.classes[old][0] = at, min(20, at)
        name, before = p.name, p.stats()
        p.evolve()
        assert (p.name, p.job) == (name, new) and p.stats()["hp"] > before["hp"]
        assert BEASTS[new].skills[-1][1] in p.skills(), new
        back = unpack(pack([p]), list)[0]
        assert (back.job, back.art, back.name) == (new, p.art, name)
    st.join(tamed(99, "Wolf", 12))
    app.camp()
    app.scene.who = 3
    press(app, "Evolve")
    for _ in range(40):
        app.scene.update(.1)
        app.scene.draw()
    app.scene.then()
    app.scene.draw()
    assert app.scene.person.job == "Frost Wolf"
