"""Words that type themselves, and people who don't stand still when there's no fight."""
import pygame
import pytest

from seamfall import diorama, lowbridge, settings
from seamfall.world import Talk
from test_chapter2 import squad
from test_highroad import far
from test_menus import app, press  # noqa: F401
from test_stage import start

SIZE = (1280, 720)
CLICK = pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=(640, 200))


def places():
    camps = [p for p in lowbridge.FOLK if p not in diorama.HIGH]
    return [lambda p=p: diorama.view(SIZE, p) for p in ("camp", "house", "steps", "bridge", *camps)] + [
        lambda: diorama.town(SIZE, 0), lambda: diorama.town(SIZE, 1), lambda: diorama.evening(SIZE), lambda: diorama.Campfire(SIZE), lambda: diorama.Campfire(SIZE, squad(6)), lambda: diorama.Backdrop(SIZE, 0), lambda: diorama.Backdrop(SIZE, 1),
        *[lambda p=p: diorama.halfway(SIZE, list(lowbridge.FOLK[p]), p) for p in diorama.HIGH]]


@pytest.mark.parametrize("make", places())
def test_people_move_about_but_never_far_or_through_things(app, make):
    still = make()
    life, moved, turned = still.life, set(), set()
    assert life.at and not life.hidden, "Everybody's there from the start"
    still.render = lambda: None
    was = dict(life.face)
    for i in range(1800):
        still.live(i / 20)
        standing = [p for id, p in life.at.items()]
        assert len(set(standing)) == len(standing), "Two people on one tile"
        for id, (x, y) in life.at.items():
            hx, hy = life.home[id]
            assert abs(x - hx) + abs(y - hy) <= 2
            assert (x, y) == (hx, hy) or not still.b.tile((x, y)).solid
            moved |= {id} if (x, y) != (hx, hy) else set()
            turned |= {id} if life.face[id] != was[id] else set()
    assert turned == set(life.at)
    assert moved, "Nobody went anywhere"


def test_they_stop_and_look_at_whoever_is_talking(app):
    still = diorama.town(SIZE, 1)
    still.render = lambda: None
    for i in range(400):
        still.live(i / 20)
    for i in range(400, 600):
        still.live(i / 20, (("a", 0), "nell", "Hello!"))
    at = dict(still.life.at)
    assert not still.life.ways and still.life.last == "nell"
    for i in range(600, 900):
        still.live(i / 20, (("a", 0), "nell", "Hello!"))
    assert still.life.at == at, "It's rude to wander off"
    from seamfall.rules import direction
    assert all(still.life.face[i] == direction(at[i], at["nell"]) for i in at if i != "nell")


def test_the_squad_walks_into_a_new_town(app):
    app.story = far()
    app.town("press")
    life = app.scene.still.life
    assert {"joss", "tarek", "freja"} <= set(life.ways) and "joss" in life.hidden
    for _ in range(200):
        app.scene.update(1 / 20)
        app.scene.draw()
    assert not life.ways and not life.hidden and all(life.at[i] == life.home[i] for i in ("joss", "tarek", "freja"))


def test_words_type_themselves_and_a_click_finishes_them(app):
    settings.now["text"] = 1
    went = []
    still = diorama.town(SIZE, 1)
    app.scene = sc = Talk(app, still, [("joss", "Well, this is it. It's a long way up."), ("tarek", "Yes.")], lambda: went.append(1))
    sc.draw()
    first = sc.typed("Well, this is it. It's a long way up.")
    assert first <= 1
    counts = []
    for _ in range(60):
        sc.update(1 / 30)
        sc.draw()
        counts.append(sc.typed("Well, this is it. It's a long way up."))
    assert counts == sorted(counts) and counts[-1] == 37 and 0 < counts[8] < 37
    assert any(a == b for a, b in zip(counts[:30], counts[2:32])), "It stops for breath"
    sc.handle(CLICK)
    assert sc.line == 1
    sc.draw()
    sc.handle(CLICK)
    assert sc.line == 1 and not went, "The first click only finishes the line"
    sc.draw()
    sc.handle(CLICK)
    assert went


def test_it_works_the_same_in_a_fight(app):
    settings.now["text"] = 1
    sc = start("gate", app)
    sc.handle(CLICK)                        # hurries them in
    sc.draw()
    assert sc.line == 0 and not sc.stage.busy
    sc.handle(CLICK)
    assert sc.line == 0, "This one finishes the words"
    sc.draw()
    sc.handle(CLICK)
    assert sc.line == 1


def test_text_speed_is_a_setting(app):
    settings.now["text"] = 1
    app.options()
    press(app, "Normal")
    assert settings.now["text"] == 2
    press(app, "Fast")
    assert settings.now["text"] == 0
    settings.now["text"] = 9
    settings.save()
    settings.load()
    assert settings.now["text"] == 1


def test_your_own_squad_is_round_the_fire(app):
    st = app.story = far()
    for lines in (lowbridge.chapter2.FIRE, *lowbridge.chapter2.FIRES.values()):
        here = app.fire(lines).life.at
        everybody = {p.id for p in st.party + st.rest}
        assert {w for w, *_ in lines} & everybody <= set(here) <= everybody
