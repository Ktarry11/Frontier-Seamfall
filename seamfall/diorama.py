"""Maps that aren't fights: the world map, the town, the campfire, and the picture behind the title."""
import math
import random

import pygame

from . import lowbridge
from .rules import Battle, Unit
from .scenario import make_tiles
from .screen import Screen

HEIGHTS = ["777665556655", "777665556654", "676655555544", "666554434443", "655555333433", "444333333222",
           "443333312221", "333322212111", "322222111110", "222111101100", "211111000000"]
GROUND = ["tddggggsggtg", "dd*dgggsgggg", "gddggrg~gggg", "ggdgggg~ggcg", "tgddddg~gggt", "ggggddg~gggg",
          "gg##dds~sggg", "rggddgg~gggg", "gggddgg~ggrg", "tggddgs~sggt", "ggdddgg~gggg"]
ART = {"joss": "wanderer"}


def unit(id, name, job, side, pos, hp, facing, left=None):
    u = Unit(id, name, job, side, ART.get(id, id.rstrip("12")), pos, hp, 14, 4, 10, (), facing)
    u.hp = left or hp
    return u


def battle(units):
    return Battle(make_tiles(HEIGHTS, GROUND), units, 8)


def people(*rows):
    return [unit(who, who.capitalize(), "", "squad", at, 50, way) for who, at, way in rows]


class Still(Screen):
    """A map drawn once and kept."""

    def __init__(self, size, b, zoom, middle, off=(0, 0), night=0):
        super().__init__(pygame.Surface(size))
        self.b, self.zoom, self.area, self.plain = b, zoom, pygame.Rect(0, 0, *size), True
        self.sync()
        self.shown_copper = b.copper
        x, y = self.spot(*middle, b.tile(middle).h)
        self.cam = [x + off[0], y + off[1]]
        self.s.blit(self.sky, (0, 0))
        self.think()
        self.draw_map(None)
        if night:
            self.shade(self.area, (6, 10, 40), night)

    def show(self, s, t):
        s.blit(self.s, (0, 0))


class Backdrop(Still):
    """Behind the title. Only the lights move."""

    def __init__(self, size, part=0):
        who = (("hugo", (4, 6), "down"), ("wyatt", (5, 4), "down"), ("oliver", (6, 7), "right")) if part == 0 else (
            ("freja", (4, 6), "right"), ("joss", (5, 4), "down"), ("tarek", (6, 7), "right"))
        super().__init__(size, battle(people(*who)), 1.3, (5, 5), (-250, -20 + (Battle_h(5, 5) - 4) * 39))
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


def Battle_h(x, y):
    return int(HEIGHTS[y][x])


TOWN_HEIGHTS = ["22222222222222", "22222222222222", "22222222222222", "11111111111111", "11111111111111", "11111111111111",
                "11111111111111", "11111111111111", "11111111111111", "00000000000000", "00000000000000"]
TOWN_GROUND = ["tggggtgggggtgg", "gggHggggIggggt", "gggggggggggggg", "ggggggdddggggg", "gShggdddgggHgg", "gggddddddddddd",
               "ddddddddgggggg", "ggogdddggggggt", "tggggddgggcggg", "~~~~~ss~~~~~~~", "~~~~~ss~~~~~~~"]


def town(size, part):
    who = (("hugo", (5, 6), "right"), ("wyatt", (7, 6), "left"), ("oliver", (6, 5), "down"), ("nell", (8, 4), "down"), ("ruth", (3, 5), "right"), ("joss", (9, 5), "left"))
    if part:
        who = (("joss", (6, 5), "down"), ("tarek", (7, 6), "left"), ("freja", (5, 6), "right"), ("nell", (8, 4), "down"), ("ruth", (3, 5), "right"), ("abel", (9, 5), "left"))
    return Still(size, Battle(make_tiles(TOWN_HEIGHTS, TOWN_GROUND), people(*who)), 1.15, (6, 5), (150, 20), 0 if not part else 60)


def evening(size):
    """The inn on Friday."""
    who = (("joss", (8, 4), "down"), ("nell", (7, 3), "down"), ("tarek", (6, 6), "right"), ("freja", (7, 5), "right"))
    return Still(size, Battle(make_tiles(TOWN_HEIGHTS, TOWN_GROUND), people(*who)), 1.5, (7, 4), (0, 40), 80)


FIRE_HEIGHTS = ["4433222233", "4333222223", "3332222222", "3221111122", "2211111112", "2211111111", "1111111111", "1111111111", "1111100001"]
FIRE_GROUND = ["tttgtttgtt", "ttggggtgtt", "tgggggggtg", "ggggggggtt", "tggdddgggg", "gggdfdggrg", "rggdddgggt", "gggggggogg", "tgggg~~~~g"]


class Campfire(Still):
    def __init__(self, size):
        super().__init__(size, Battle(make_tiles(FIRE_HEIGHTS, FIRE_GROUND), people(("hugo", (5, 4), "down"), ("wyatt", (3, 5), "right"), ("oliver", (4, 7), "right"))),
                         1.9, (4, 5), (0, 90), 95)
        self.at = self.middle(4, 5, 1)

    def show(self, s, t):
        s.blit(self.s, (0, 0))
        x, y = self.at
        big = 420 + round(12 * math.sin(t * 7) + 8 * math.sin(t * 11))
        key = ("glow", big // 4)
        if key not in self.marks:
            im = pygame.Surface((big * 2, big))
            for k in range(20, 0, -1):
                c = (1 - k / 21) ** 2
                pygame.draw.ellipse(im, (round(190 * c), round(104 * c), round(34 * c)), pygame.Rect(0, 0, big * 2 * k // 20, big * k // 20).move(big - big * k // 20, big // 2 - big * k // 40))
            self.marks[key] = im
        im = self.marks[key]
        s.blit(im, (x - im.get_width() // 2, y - im.get_height() // 2), special_flags=pygame.BLEND_RGB_ADD)


# ---- the world map
WORLD = [
    "223444333222333455",
    "234555433222334555",
    "345666533223334433",
    "335565322223334433",
    "333444322222333333",
    "223333222222222333",
    "222222222222222222",
    "112221111111111111",
    "000000000000000000",
    "111111111111111111",
    "111111111111111111",
    "111111111111111111",
    "111111111111111111",
    "111111111111111111",
]
WORLD_GROUND = [
    "rgggtgggttgtgrrdrr",
    "ggggggggtgttgrdddr",
    "ggg*ggggttggtddddO",
    "gggggggtggttggdddc",
    "tggggggttgtgtgrddr",
    "gggggggtgggttggggg",
    "gggggtgggtggtggggt",
    "rggggggggggggggggg",
    "~~~~~~~~~~~~~~~~~~",
    "gggggggggggggtgtgt",
    "gggoggggHgIggggggB",
    "tgggggggggggggtgtg",
    "ggggtgghggSggggggg",
    "ggtgggggggggtgggtg",
]


class World(Still):
    """Lowbridge and the hills round it, small enough to see all at once."""

    def __init__(self, size):
        ground = [list(row) for row in WORLD_GROUND]
        for a, b in lowbridge.ROADS:
            for x, y in (lowbridge.PLACES[a].pos, *lowbridge.road(a, b)):
                ground[y][x] = "s" if ground[y][x] == "~" else "d"
        for p in lowbridge.PLACES.values():
            ground[p.pos[1]][p.pos[0]] = "s" if ground[p.pos[1]][p.pos[0]] == "~" else "d"
        super().__init__(size, Battle(make_tiles(WORLD, ["".join(r) for r in ground]), [], 9), .8, (8, 6), (-6, -46))

    def at(self, x, y):
        """Where part of the way between two tiles is on the screen."""
        x0, y0 = int(x), int(y)
        x1, y1 = min(self.b.w - 1, math.ceil(x)), min(self.b.d - 1, math.ceil(y))
        k = max(x - x0, y - y0)
        h = self.b.tile((x0, y0)).h * (1 - k) + self.b.tile((x1, y1)).h * k
        return self.middle(x, y, h)
