"""Takes the teaser pictures with the game's own map, people and frames.

    python tools/teaser.py [folder]"""
import os
import pathlib
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import pygame

from seamfall import art, hud, screen
from seamfall.hud import GOLD, GREEN, INK, PALE
from seamfall.rules import Battle, Tile, Unit
from seamfall.scenario import KINDS

HEIGHTS = ["777665556655", "777665556654", "676655555544", "666554434443", "655555333433", "444333333222",
           "443333312221", "333322212111", "322222111110", "222111101100", "211111000000"]
GROUND = ["tddggggsggtg", "dd*dgggsgggg", "gddggrg~gggg", "ggdgggg~ggcg", "tgddddg~gggt", "ggggddg~gggg",
          "gg##dds~sggg", "rggddgg~gggg", "gggddgg~ggrg", "tggddgs~sggt", "ggdddgg~gggg"]
W, H = 1920, 1080


def unit(id, name, job, side, pos, hp, facing, left=None):
    u = Unit(id, name, job, side, {"joss": "wanderer"}.get(id, id.rstrip("12")), pos, hp, 14, 4, 10, (), facing)
    u.hp = left or hp
    return u


class Shot(screen.Screen):
    """The game's own screen, bigger, with no menus on it."""

    def __init__(self, surface, units, middle, zoom=1.82):
        super().__init__(surface)
        self.b = Battle([[Tile(int(h), KINDS[k]) for h, k in zip(hs, ks)] for hs, ks in zip(HEIGHTS, GROUND)], units, 8)
        self.zoom, self.area = zoom, pygame.Rect(0, 0, W, H)
        self.sync()
        self.mode = "wait"
        x, y = self.spot(*middle, self.b.tile(middle).h)
        self.cam = [x, y]

    def make_sky(self):
        was = screen.W, screen.H
        screen.W, screen.H = W, H
        out = super().make_sky()
        screen.W, screen.H = was
        return out

    def title(self):
        # darker at the top, so the name reads
        for y in range(230):
            line = pygame.Surface((W, 1))
            line.set_alpha(round(190 * (1 - y / 230)))
            line.fill((6, 10, 24))
            self.s.blit(line, (0, y))
        for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3), (3, 4)):
            self.text("Frontier: Seamfall", 70 + dx, 38 + dy, 84, INK, True)
        self.text("Frontier: Seamfall", 70, 38, 84, GOLD, True)

    def say(self, who, name, words):
        r = pygame.Rect(150, 790, 1620, 250)
        self.frame(r, 30)
        for fx, x in ((False, r.x - 8), (True, r.right - 112)):
            self.s.blit(art.piece("corner", (120, 113), (fx, False)), (x, r.y - 8))
        im = art.portrait(who, (470, 470))
        self.s.blit(im, (r.x + 50, r.bottom - 20 - im.get_height()))
        self.text(name, r.x + 560, r.y + 36, 42, GOLD, True)
        self.wrap(words, r.x + 560, r.y + 98, 960, 36)


def cast(talking):
    foes = [unit("crossbow", "Crossbow", "", "foe", (9, 1), 32, "down"), unit("cutter1", "Cutter", "", "foe", (9, 4) if talking else (8, 5), 36, "left")]
    if talking:
        return [unit("freja", "Freja", "Cleric", "squad", (4, 6), 46, "right"), unit("joss", "Joss", "Wanderer", "squad", (5, 4), 52, "down"),
                unit("tarek", "Tarek", "Knight", "squad", (6, 7), 64, "right"), *foes]
    return [unit("freja", "Freja", "Cleric", "squad", (3, 7), 46, "right"), unit("joss", "Joss", "Wanderer", "squad", (5, 7), 52, "down", 34),
            unit("tarek", "Tarek", "Knight", "squad", (6, 5), 64, "right", 47), unit("breaker", "Breaker", "", "foe", (8, 6), 50, "left", 31), *foes]


def main(folder):
    pygame.init()
    s = pygame.display.set_mode((W, H))
    g = Shot(s, cast(True), (6, 7))
    s.blit(g.sky, (0, 0))
    g.think()
    g.draw_map(None)
    g.title()
    g.say("freja", "Freja", "Joss, get away from that ledge. I'm not fixing another broken leg today.")
    pygame.image.save(s, str(folder / "seamfall_freja_talking.png"))

    g = Shot(s, cast(False), (5, 6), 2.6)
    g.glows = [[.62, "joss"]]
    g.cam = [g.cam[0] - 230, g.cam[1] - 90]      # clear of the title
    g.b.active = g.b.units[0]
    s.blit(g.sky, (0, 0))
    g.think()
    g.draw_map(None)
    g.title()
    x, y = g.middle(*g.view["joss"])
    g.outlined("+22", x, y - 360, 84, GREEN)
    x, y = g.middle(*g.view["freja"])
    g.outlined("Heal", x, y - 360, 50, PALE)
    pygame.image.save(s, str(folder / "seamfall_freja_healing.png"))


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "shots")
    out.mkdir(exist_ok=True)
    main(out)
