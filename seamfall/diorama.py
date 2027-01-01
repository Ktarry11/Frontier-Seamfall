"""Maps that aren't fights: the town, the campfire, and the picture behind the title."""
import math
import random

import pygame

from . import light, settings
from .life import Life
from .rules import Battle, Unit, direction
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
    """A map that isn't a fight. The view's kept, and the people in it get on with things."""
    dark = None                 # something to lay over the top

    def __init__(self, size, b, zoom, middle, off=(0, 0), night=0):
        super().__init__(pygame.Surface(size), quick=True)
        self.b, self.zoom, self.area, self.plain = b, zoom, pygame.Rect(0, 0, *size), True
        self.sync()
        self.shown_copper = b.copper
        x, y = self.spot(*middle, b.tile(middle).h)
        self.cam = [x + off[0], y + off[1]]
        self.night, self.lines = night, []
        self.stage = self.life = Life(self)
        self.clock, self.late = None, 0.0        # the clock last time, and how long since it was drawn
        self.render()

    def render(self):
        self.s.blit(self.sky, (0, 0))
        self.think()
        self.draw_map(None)
        if self.night:
            self.shade(self.area, (6, 10, 40), self.night)
        if settings.now["light"]:
            light.finish(self.s, self.t)
        if self.dark:
            self.s.blit(self.dark, (0, 0))

    def live(self, t, talk=None):
        """Time passes. Each screen has its own clock, so a big jump means it's a new one."""
        dt = t - self.clock if self.clock is not None and 0 <= t - self.clock < .5 else 0
        self.clock = t
        if talk:
            self.life.hear(*talk)
        self.life.update(dt, bool(talk))
        self.t += dt
        self.late += dt
        if self.late >= 1 / 30:                 # often enough for walking
            self.late = 0.0
            self.render()

    def show(self, s, t, talk=None):
        self.live(t, talk)
        s.blit(self.s, (0, 0))


class Backdrop(Still):
    """Behind the title. Only the lights move."""

    def __init__(self, size, part=0):
        who = (("hugo", (4, 6), "down"), ("wyatt", (5, 4), "down"), ("oliver", (6, 7), "right")) if part == 0 else (
            ("freja", (4, 6), "right"), ("joss", (5, 4), "down"), ("tarek", (6, 7), "right"))
        self.dark = dark = pygame.Surface(size, pygame.SRCALPHA)
        for px in range(size[0]):
            k = max(0, 1 - px / (size[0] * .62))
            pygame.draw.line(dark, (7, 11, 26, round(235 * min(1, k * 1.7))), (px, 0), (px, size[1]))
        super().__init__(size, battle(people(*who)), 1.3, (5, 5), (-250, -20 + (Battle_h(5, 5) - 4) * 39))
        r = random.Random(3)
        self.lights = [(r.randrange(size[0]), r.uniform(0, size[1]), r.uniform(8, 22), r.uniform(0, 6), r.choice((1, 1, 2, 3))) for _ in range(46)]

    def show(self, s, t, talk=None):
        super().show(s, t, talk)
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


# the two towns you can only ever find one of: Pressgate, all sheds and stores, and New Halifax, mostly tents
SNOWED = {"g": "n", "t": "P", "~": "i", "s": "i"}
GROUNDS = {"saltstair": {"g": "v", "t": "b", "P": "b", "~": "z", "s": "z"}, "coral": {"g": "z", "t": "X", "P": "X", "~": "z", "s": "z", "d": "v"}, "wrecks": {"g": "v", "t": "l", "P": "l", "~": "z", "s": "z", "d": "k"},
           "whitecity": {"g": "W", "t": "A", "P": "A", "d": "="}, "greenship": {"d": "k", "P": "t", "~": "z", "s": "z", "g": "w"}}
HIGH = {"saltstair": {"h": "Y", "S": "S", "c": "y"}, "coral": {"I": "h", "H": "h", "o": "x"}, "wrecks": {"I": "S", "H": "Y", "h": "T"}, "whitecity": {"h": "$", "c": "w", "o": "$"},
        "greenship": {"I": "Y", "H": "T", "h": "w", "S": "w", "c": "w"},
        "halfway": {}, "press": {"I": "S", "h": "M"}, "newhalifax": {"I": "T", "H": "T", "h": "T", "c": "w"}}


def halfway(size, who, place="halfway"):
    """The same kind of town, a long way further up, in the snow."""
    from .scenario import LOOKS_LIKE
    over = GROUNDS.get(place, SNOWED)
    ground = ["".join(over.get(k, k) for k in row) for row in ("tggggtgggggtgg", "gHggggIgggggPt", "gggggggggggggg", "ggggggdddggggg", "ghggdddgggHggg", "ggggdddddddddd", "ddddddddgggggg", "ggogdddgggcggt", "tggggddggggggg", "~~~~~ss~~~~~~~", "~~~~~ss~~~~~~~")]
    ground = ["".join(HIGH[place].get(k, k) for k in row) for row in ground]
    here = people(("joss", (6, 5), "right"), ("tarek", (5, 6), "right"), ("freja", (6, 7), "up"))
    for w, at in zip(who, ((7, 3), (8, 5), (9, 6), (8, 7), (4, 4), (10, 5))):
        u = unit(w, w.capitalize(), LOOKS_LIKE[w][1], "squad", at, 50, "left")
        u.art = LOOKS_LIKE[w][0]
        here.append(u)
    b = Battle(make_tiles(TOWN_HEIGHTS, ground), here[:3])
    b.units += here[3:]                 # a fight only has room for six
    return Still(size, b, 1.15, (6, 5), (150, 20), 40)


def evening(size):
    """The inn on Friday."""
    who = (("joss", (8, 4), "down"), ("nell", (7, 3), "down"), ("tarek", (6, 6), "right"), ("freja", (7, 5), "right"))
    return Still(size, Battle(make_tiles(TOWN_HEIGHTS, TOWN_GROUND), people(*who)), 1.5, (7, 4), (0, 40), 80)


FIRE_HEIGHTS = ["4433222233", "4333222223", "3332222222", "3221111122", "2211111112", "2211111111", "1111111111", "1111111111", "1111100001"]
FIRE_GROUND = ["tttgtttgtt", "ttggggtgtt", "tgggggggtg", "ggggggggtt", "tggdddgggg", "gggdfdggrg", "rggdddgggt", "gggggggogg", "tgggg~~~~g"]


class Campfire(Still):
    """The first three at the Pines, or whoever's in your squad now."""

    def __init__(self, size, squad=()):
        here = people(("hugo", (5, 4), "down"), ("wyatt", (3, 5), "right"), ("oliver", (4, 7), "right"))
        ground = FIRE_GROUND
        if squad:
            spots = ((3, 5), (5, 4), (6, 5), (4, 7), (6, 7), (2, 6))
            here = [p.unit(at, direction(at, (4, 5))) for p, at in zip(squad, spots)]
            ground = [row.replace("r", "o") for row in FIRE_GROUND]
        super().__init__(size, Battle(make_tiles(FIRE_HEIGHTS, ground), here), 1.9 if not squad else 1.7, (4, 5), (0, 90), 95)
        self.at = self.middle(4, 5, 1)

    def show(self, s, t, talk=None):
        super().show(s, t, talk)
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


def view(size, place):
    """Somewhere on the map, with whoever lives there and the three of them looking round."""
    from .lowbridge import FOLK, LANDMARK, PLACES, _try_map
    from .party import new_party
    from .scenario import LOOKS_LIKE
    if place in HIGH:
        return halfway(size, FOLK[place], place)
    camp = place in FOLK
    if camp:
        tiles = make_tiles(FIRE_HEIGHTS, [row.replace("t", "P") for row in ("tttgtttgtt", "tthggggttt", "tgggggghtg", "gg,ggg,gtt", "tggdddgg,t", "gggdfdlgrg", "rggdddgggt", "ggwgggcogg", "tggwg~~~~g")])
        spots = ((3, 6), (4, 7), (5, 7), (5, 4), (2, 4))
    else:
        for seed in range(99):
            tiles = _try_map(random.Random(seed), PLACES[place].look, 14, 12)
            spots = ((6, 6), (7, 7), (8, 6))
            if all(not tiles[y][x].solid and tiles[y][x].kind != "water" and tiles[y][x].h < 4 for x, y in spots):
                break
    if place == "house":
        for y in range(2, 6):
            for x in range(4, 9):
                tiles[y][x].h = tiles[6][6].h
                tiles[y][x].kind = "snow"
        tiles[4][6].kind, tiles[3][9].kind, tiles[5][4].kind = "walter", "mast", "logs"
    elif place in LANDMARK:             # the bridge only gets looked at once it's down
        tiles[4][6].under, tiles[4][6].kind = tiles[4][6].under if tiles[4][6].solid else tiles[4][6].kind, "bridgecut" if place == "bridge" else LANDMARK[place][0]
        for x, y in ((5, 5), (6, 5), (7, 5), (7, 4), (5, 4)):
            if tiles[y][x].solid:
                tiles[y][x].kind = tiles[y][x].under
    if place == "record":               # nothing between you and him, and a lamp on the table
        for y in range(2, 9):
            for x in range(5, 12):
                tiles[y][x].h, tiles[y][x].kind = tiles[6][6].h, "marble"
        tiles[4][6].under, tiles[4][6].kind, tiles[2][11].under, tiles[2][11].kind = "marble", "statue", "marble", "statue"
        tiles[3][10].under, tiles[3][10].kind = "marble", "fire"
    who = [p.unit(at, way) for p, at, way in zip(new_party(), spots, ("right", "up", "left"))]
    for w, at in zip(FOLK.get(place, ()), spots[3:]):
        u = unit(w, w.capitalize(), LOOKS_LIKE[w][1], "squad", at, 50, "down")
        u.art = LOOKS_LIKE[w][0]
        who.append(u)
    extra = {"record": "redactor", "house": "walter", "paper": "papermaker", "steps": "tom"}.get(place)
    at = next((p for p in ((7, 5), (8, 5), (5, 5), (6, 5), (8, 7)) if not tiles[p[1]][p[0]].solid and tiles[p[1]][p[0]].kind != "water"), None)
    if place == "record":
        at = (9, 4)
    if extra and at:
        who.append(unit(extra, extra.capitalize(), "", "squad", at, 50, "down"))
        who[-1].art = extra
    return Still(size, Battle(tiles, who), 1.35, spots[1], (0 if not camp else 130, 30))
