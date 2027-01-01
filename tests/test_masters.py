"""The third ring, and the classes that only one person can be."""
import pytest

from seamfall import classes, masters
from seamfall.lowbridge import foe
from seamfall.party import HEROES, hireling, new_party, pack, unpack
from seamfall.rules import Battle
from seamfall.skills import BY_ID, JOBS
from test_classes import fight, flat, somebody, use
from test_menus import app, press  # noqa: F401


def test_the_wheel_is_finished():
    assert all(n in JOBS for _, row in classes.RINGS for n, _ in row)
    p = hireling(3, 20)
    a, b = (classes.name(*n) for n in classes.needs(*classes.find("Warsaint")))
    p.classes.update({a: [15, 0], b: [14, 0]})
    assert not p.can("Warsaint")
    p.classes[b] = [15, 0]
    assert p.can("Warsaint")


def test_nobody_else_can_be_a_heros_own_class(app):
    assert set(masters.ONLY) == set(masters.UNIQUE) and len(masters.UNIQUE) == 18
    squad = new_party(10) + [HEROES[i].person(10) for i in ("pasang", "sophia", "saoirse", "isla", "fiona", "graham", "salvador", "jory", "maren", "edric", "bastian", "lucan", "hester")]
    for p in squad:
        assert p.own and p.can(p.own) and [j for j in masters.ONLY if p.can(j)] == [p.own]
        p.become(p.own)
        assert p.skills() and unpack(pack([p]), lambda: [HEROES[p.id].person(1)] if p.id in HEROES else new_party())[0 if p.id in HEROES else [q.id for q in new_party()].index(p.id)].job == p.own
    low = new_party(9)[0]
    assert not low.can("Lionheart")
    assert "New class, only for Tarek: Lionheart" in low.gain(100)
    assert not any(hireling(1, 50).can(j) for j in masters.ONLY)
    from seamfall.lowbridge import Story
    st = app.story = Story(new_party(12), 1, "town", None, {"ford", "town"})
    app.camp()
    app.scene.face_job("Lionheart")
    for _ in range(40):
        app.scene.update(.1)
    app.scene.draw()
    press(app, "Change to Lionheart")
    assert st.party[0].job == "Lionheart"
    for i in range(3):                      # and nothing breaks when you look at somebody else
        app.scene.pick_person(i)
        for page in ("ring", "skills", "gear"):
            app.scene.turn_page(page)
            app.scene.draw()


def test_legionnaires_give_it_all_back():
    u, t = somebody("Legionnaire"), foe("cutter", 1, (4, 3))
    b = fight(u, t)
    plain = b.damage(u, BY_ID["lg_give"], t)[0]
    b._hurt(u, 40)
    assert u.status["stored"] == 20 and b.damage(u, BY_ID["lg_give"], t)[0] >= plain + 18
    use(b, "lg_give", t.pos)
    b.end_turn()
    assert "stored" not in u.status


def test_falsefaces_learn_from_the_fallen():
    u, t = somebody("Falseface"), foe("guard", 1, (4, 3))
    b = fight(u, t)
    had = len(u.skills)
    b._hurt(t, 9999)
    assert len(u.skills) == had + 1


@pytest.mark.parametrize("job,skill,change", [
    ("Warsaint", "ws_cut", lambda b, u, t: setattr(u, "trail", ((1, 4), (2, 4), (3, 4), (4, 4)))),
    ("Dark Knight", "dk_cut", lambda b, u, t: setattr(u, "hp", u.max_hp // 2)),
    ("Truthspeaker", "ts_word", lambda b, u, t: t.status.update(pinned=True)),
    ("Inquisitor", "iq_hit", lambda b, u, t: u.status.update(case=(t.id, 3))),
])
def test_what_makes_them_hit_harder(job, skill, change):
    u, t = somebody(job), foe("cutter", 1, (4, 3))
    b = fight(u, t)
    plain = b.damage(u, BY_ID[skill], t)[0]
    change(b, u, t)
    assert b.damage(u, BY_ID[skill], t)[0] > plain * 1.15


def test_deadeyes_stand_still():
    u, t = somebody("Deadeye"), foe("cutter", 1, (4, 0))
    b = fight(u, t)
    still = b.damage(u, BY_ID["de_shot"], t)[0]
    b.moved = True
    assert still > b.damage(u, BY_ID["de_shot"], t)[0]


def test_friends_who_keep_you_safe():
    pal, t = somebody("Mage", at=(4, 5)), foe("cutter", 1, (4, 4))
    t.atk = 60
    for job in ("Lionheart", "Oracle"):
        u = somebody(job, at=(3, 5))
        u.id = "other"
        b = Battle(flat(), [pal, u, t])
        near = b.damage(t, t.skills[0], pal)[0]
        u.pos = (0, 0)
        assert near < b.damage(t, t.skills[0], pal)[0], job


def test_the_rest_of_them():
    # a Valkyrie heals whoever needs it
    u, t, pal = somebody("Valkyrie"), foe("cutter", 1, (4, 3)), somebody("Mage", at=(5, 4))
    pal.id, pal.hp = "pal", 5
    b = Battle(flat(), [u, pal, t])
    t.hp = t.max_hp = 500
    b.active = u
    use(b, "vk_cut", t.pos)
    assert pal.hp > 5
    # a Void Sage slows the next turn down
    u, t = somebody("Void Sage"), foe("cutter", 1, (4, 2))
    b = fight(u, t)
    was = t.ct
    use(b, "vs_bolt", t.pos)
    assert t.ct == was - 10
    # thorns
    u, t = somebody("Thornwarden"), foe("cutter", 1, (4, 3))
    b = fight(u, t)
    b.active = t
    b.use(t.skills[0], u.pos)
    assert t.hp < 500
    # Dark Knights can't spend what they haven't got
    u, t = somebody("Dark Knight"), foe("cutter", 1, (4, 3))
    b = fight(u, t)
    was = u.hp
    use(b, "dk_cut", t.pos)
    assert u.hp < was
    u.hp = 1
    assert not b.ready(u, BY_ID["dk_cut"])
    # Highlanders don't move
    assert somebody("Highlander").has("heavy") and somebody("Sky Corsair").climb == 9


def test_nothing_gets_past_an_ironclad():
    wall, runner = somebody("Ironclad", at=(4, 4)), foe("cutter", 1, (4, 2))
    b = Battle(flat(9, 9), [wall, runner])
    runner.move = 8
    b.active = runner
    reach = b.reachable(runner)
    assert (4, 3) in reach and (3, 4) in reach and (4, 5) not in reach or len(b.path_to((4, 5), reach[(4, 5)])) > 6
    for p, prev in reach.items():
        assert not any(abs(x - 4) + abs(y - 4) == 1 for x, y in b.path_to(p, prev)[1:-1]), "Everybody stops next to him"
    wall.hp = 0
    assert (4, 5) in b.reachable(runner)


def test_nightingales_heal_by_hurting_and_hurt_by_healing():
    u, pal, t = somebody("Nightingale", at=(1, 4)), somebody("Mage", at=(4, 4)), foe("cutter", 1, (5, 4))
    b = Battle(flat(9, 9), [u, pal, t])
    b.active, pal.hp = u, 5
    t.hp = t.max_hp = 500
    b.use(next(s for s in u.skills if s.id == "ng_bolt"), t.pos)
    assert t.hp < t.max_hp and pal.hp > 5
    b.acted, hp, pal.hp = False, t.hp, 5
    b.use(next(s for s in u.skills if s.id == "ng_mend"), pal.pos)
    assert pal.hp > 5 and t.hp < hp
    b.acted, t.hp, pal.hp = False, 1, 5
    b.use(next(s for s in u.skills if s.id == "ng_bolt"), t.pos)
    assert not t.up and pal.hp > 5, "The last hit counts as well"
