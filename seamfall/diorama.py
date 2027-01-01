"""A map that isn't a fight: the picture behind the title, and the teasers."""
import math
import random

import pygame

from .rules import Battle, Tile, Unit
from .scenario import KINDS
from .screen import Screen

HEIGHTS = ["777665556655", "777665556654", "676655555544", "666554434443", "655555333433", "444333333222",
           "443333312221", "333322212111", "322222111110", "222111101100", "211111000000"]
GROUND = ["tddggggsggtg", "dd*dgggsgggg", "gddggrg~gggg", "ggdgggg~ggcg", "tgddddg~gggt", "ggggddg~gggg",
          "gg##dds~sggg", "rggddgg~gggg", "gggddgg~ggrg", "tggddgs~sggt", "ggdddgg~gggg"]


def unit(id, name, job, side, pos, hp, facing, left=None):
    u = Unit(id, name, job, side, {"joss": "wanderer"}.get(id, id.rstrip("12")), pos, hp, 14, 4, 10, (), facing)
    u.hp = left or hp
    return u


def battle(units):
    return Battle([[Tile(int(h), KINDS[k]) for h, k in zip(hs, ks)] for hs, ks in zip(HEIGHTS, GROUND)], units, 8)


class Backdrop(Screen):
    """Drawn once and kept, because it doesn't move. Only the lights do."""

    def __init__(self, size):
        super().__init__(pygame.Surface(size))
        self.b = battle([unit("freja", "Freja", "Cleric", "squad", (4, 6), 46, "right"),
                         unit("joss", "Joss", "Wanderer", "squad", (5, 4), 52, "down"),
                         unit("tarek", "Tarek", "Knight", "squad", (6, 7), 64, "right")])
        self.zoom, self.area, self.plain = 1.3, pygame.Rect(0, 0, *size), True
        self.sync()
        x, y = self.spot(5, 5, 4)
        self.cam = [x - 250, y - 20]
        self.s.blit(self.sky, (0, 0))
        self.think()
        self.draw_map(None)
        dark = pygame.Surface(size, pygame.SRCALPHA)
        for px in range(size[0]):
            k = max(0, 1 - px / (size[0] * .62))
            pygame.draw.line(dark, (7, 11, 26, round(235 * min(1, k * 1.7))), (px, 0), (px, size[1]))
        self.s.blit(dark, (0, 0))
        r = random.Random(3)
        self.lights = [(r.randrange(size[0]), r.uniform(0, size[1]), r.uniform(8, 22), r.uniform(0, 6), r.choice((1, 1, 2, 3))) for _ in range(46)]

    def show(self, s, t):
        s.blit(self.s, (0, 0))
        w, h = self.s.get_size()
        for x, y, speed, turn, big in self.lights:
            up = (y - t * speed) % h
            glow = .45 + .55 * math.sin(t * 1.3 + turn)
            if glow > 0:
                at = (round(x + math.sin(t * .5 + turn) * 14), round(up))
                pygame.draw.circle(s, (round(120 + 120 * glow), round(90 + 90 * glow), round(40 + 40 * glow)), at, big)
