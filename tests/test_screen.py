import pygame

from seamfall.hud import H, W
from seamfall.lowbridge import ALL as FIGHTS
from seamfall.screen import Screen
from tools.screenshots import run


def test_every_fight_can_be_played_with_the_mouse_and_keys():
    assert run(shots=False) in ("ambush", "squad down", "mast down")
    assert run(shots=False, which=1, saved="radio") in ("won", "squad down")


def squad_turn(g):
    """Skips the talking and waits for somebody in the squad."""
    for _ in range(4000):
        if g.mode == "talk":
            g.handle(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_SPACE))
        elif g.mode == "act":
            return
        g.update(.05)
    raise AssertionError("Nobody got a turn")


def test_going_back_undoes_what_you_did():
    pygame.init()
    g = Screen(pygame.display.set_mode((W, H)), fight=FIGHTS[1], saved="radio")
    squad_turn(g)
    u, was = g.b.active, g.b.active.pos
    assert not g.can_rewind
    g.b.move(next(p for p in g.b.reachable(u) if p != was))
    assert g.can_rewind
    g.rewind()
    assert g.b.active.pos == was and not g.changed
    first = g.b.active.id
    g.b.end_turn(g.b.active.facing)
    g.mode = "wait"
    squad_turn(g)
    g.rewind()
    assert g.b.active.id == first and g.b.active.pos == was
