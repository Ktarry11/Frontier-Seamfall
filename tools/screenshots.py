"""Plays the real screen with real clicks, no window needed, and saves pictures of it.

    python tools/screenshots.py [folder]"""
import os
import pathlib
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import pygame

from seamfall import ai
from seamfall.lowbridge import ALL as FIGHTS
from seamfall.screen import Screen
from seamfall.hud import H, W


def run(folder=None, shots=True, which=0, saved=None, party=None):
    pygame.init()
    s = pygame.display.set_mode((W, H))
    g = Screen(s, fight=FIGHTS[which], saved=saved, party=party)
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
        g.look_at(p, True)
        g.draw()
        at = g.middle(*p, g.b.tile(p).h)
        g.handle(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=at))

    def point(p):
        g.look_at(p, True)
        g.draw()
        at = g.middle(*p, g.b.tile(p).h)
        g.handle(pygame.event.Event(pygame.MOUSEMOTION, pos=at, rel=(0, 0), buttons=(0, 0, 0)))
        g.draw()

    def key(k):
        g.handle(pygame.event.Event(pygame.KEYDOWN, key=k))

    tick()
    snap("talk")
    if folder and shots:
        from seamfall.app import App
        app = App(s)
        from seamfall.lowbridge import Story
        from seamfall.party import first_party
        app.story = Story(first_party(), 0, "town", None, {"ford", "town", "pines"}, {"nell0", "joss0"}, {"ford": 3})
        for name, go in (("title", app.title), ("map", app.map), ("town", app.town), ("camp", app.camp), ("classes", app.wheel), ("settings", app.options), ("controls", app.controls)):
            go()
            if name == "classes":
                app.scene.chosen = (2, 2)
            app.scene.draw()
            pygame.image.save(s, str(pathlib.Path(folder) / f"0_{name}.png"))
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
            if "danger" not in seen and not b.ambush:
                point(next(o for o in b.foes_of(u)).pos)
                snap("danger")
                key(pygame.K_t)
                snap("flat_map")
                click(u.pos)
                key(pygame.K_t)
                key(pygame.K_ESCAPE)
                snap("paused")
                key(pygame.K_ESCAPE)
                key(pygame.K_c)
                snap("sheet")
                key(pygame.K_c)
            if frm != u.pos:
                point(frm)
                snap("walk")
                click(frm)
                assert b.moved, f"clicking {frm} didn't move {u.name}"
                tick(60)
                assert g.mode in ("act", "facing")
            if skill:
                key(pygame.K_1 + u.skills.index(skill))
                if skill.target != "self":
                    target = u.pos if p == frm else p
                    point(target)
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
