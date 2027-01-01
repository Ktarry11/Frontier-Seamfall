"""Friends."""
from seamfall import bonds, lowbridge, save
from seamfall.lowbridge import PLACES, Story, foe
from seamfall.party import HEROES, new_party
from seamfall.rules import Battle, Tile
from test_menus import app, press  # noqa: F401
from test_side import skip


def test_standing_together_brings_people_closer_and_helps_in_fights(app):
    st = app.story = Story(new_party(5), 1, "town", None, {"ford", "town", "hill"})
    a, c, _ = (p.unit(at) for p, at in zip(st.party, ((4, 4), (4, 5), (0, 0))))
    t = foe("cutter", 1, (4, 3))
    b = Battle([[Tile(1) for _ in range(9)] for _ in range(9)], [a, c, t])
    b.active = a
    b.end_turn()
    assert b.closer == {"freja|tarek": 1}
    alone = b.damage(a, a.skills[0], t)[0]
    a.bond = {"freja": 3}
    assert b.damage(a, a.skills[0], t)[0] > alone
    b.closer = {"freja|tarek": 50}
    st.bonds = {"freja|tarek": 4}
    assert st.closer(b) == ["Freja and Tarek are now friendly"] and st.bond("tarek", "freja") == 1, "No more than 8 a fight"
    app.keep()
    assert save.load().bonds == {"freja|tarek": 12}
    f = lowbridge.stocked(PLACES["quarry"].fight, 1, st.party, 1, True, story=st).build(None, st.party)
    assert f.side("squad")[0].bond == {"freja": 1}


def test_camp_talks_open_one_at_a_time(app):
    st = app.story = Story(new_party(5) + [HEROES["sophia"].person(5)], 1, "town", None, {"ford", "town", "hill"}, bonds={"freja|tarek": 30, "joss|sophia": 11})
    app.camp()
    press(app, "Bonds")
    for n in range(2):
        press(app, "Talk")
        skip(app)
        assert f"bond freja|tarek {n}" in st.talked or "bond joss|sophia 0" in st.talked
    press(app, "Talk")
    skip(app)
    app.scene.draw()
    assert st.talk_left("freja|tarek") is None and st.talk_left("joss|sophia") is None
    assert save.load().talked >= {"bond freja|tarek 0", "bond freja|tarek 1", "bond joss|sophia 0"}


def test_every_talk_is_between_the_two_of_them():
    for k, some in bonds.TALKS.items():
        for lines in some:
            assert {who for who, _ in lines} == set(k.split("|"))
