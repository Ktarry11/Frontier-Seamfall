"""Plays the real screen with real clicks, no window needed, and saves pictures of it.

    python tools/screenshots.py [folder]"""
import os
import pathlib
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import pygame

from seamfall import ai
from seamfall.screen import H, TS, W, Screen


def run(folder=None, shots=True):
    pygame.init()
    s = pygame.display.set_mode((W, H))
    g = Screen(s)
    seen = set()

    def tick(n=1, dt=.05):
        for _ in range(n):
            g.update(dt)
            g.draw()

    def snap(name):
        if shots and folder and name not in seen:
            seen.add(name)
            g.draw()
            pygame.image.save(s, str(pathlib.Path(folder) / f"{len(seen)}_{name}.png"))

    def click(p):
        x, y = g.top(*p, g.b.tile(p).h)
        # the front edge of a tile is never hidden by the one behind it
        g.handle(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=(x + TS // 2, y + TS // 2)))

    def key(k):
        g.handle(pygame.event.Event(pygame.KEYDOWN, key=k))

    tick()
    snap("talk")
    while g.mode == "talk":
        key(pygame.K_SPACE)
    for _ in range(6000):
        tick()
        if g.mode == "act":
            b, u = g.b, g.b.active
            if b.acted:
                key(pygame.K_SPACE)
                continue
            snap("last_stand" if u.skills is b.last_stand else f"ambush_{b.crossings}" if b.ambush else "move")
            frm, skill, p, facing = ai.plan(b, u)
            if frm != u.pos:
                click(frm)
                assert b.moved, f"clicking {frm} didn't move {u.name}"
                tick(60)
                assert g.mode == "act"
            if skill:
                key(pygame.K_1 + u.skills.index(skill))
                if skill.target != "self":
                    target = u.pos if p == frm else p
                    g.hover = target
                    tick()
                    if skill.target == "foe":
                        snap("aim_" + skill.id)
                    click(target)
                assert b.acted, f"{skill.name} on {p} did nothing"
                tick(14)
                snap("hit_" + skill.id)
        elif g.mode == "facing":
            snap("facing")
            key({"up": pygame.K_UP, "down": pygame.K_DOWN, "left": pygame.K_LEFT, "right": pygame.K_RIGHT}[g.b.active.facing])
        if g.mode == "act" and g.b.active is u:
            key(pygame.K_SPACE)
        elif g.mode == "talk":
            snap("ambush_talk_" + str(g.line) if g.b.result == "won" else "end_talk")
            key(pygame.K_SPACE)
        elif g.mode == "over":
            snap("over")
            result = g.b.result
            key(pygame.K_r)
            assert g.mode == "talk" and g.b.turns == 0
            return result
    raise AssertionError("The fight never ended")


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "shots"
    os.makedirs(out, exist_ok=True)
    print(run(out))
