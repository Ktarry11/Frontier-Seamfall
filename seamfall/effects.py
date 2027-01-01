"""Attack animations: how somebody moves when they use a skill, and what flies through the air.

Skill.look picks one. Left empty, it goes by the kind of skill:
slash, stab, blunt, heavy, flurry, bite       up close
arrow, knife, sand, poison                    thrown or shot
fire, ice, water, light, bolt, meteor, bomb   magic and explosions
dark, web, charm                              curses, spiders, and making friends with monsters
ink                                           the Redactor
cast                                          anything on yourself or a friend

If there's a painted strip called assets/effects/<name>.png it's used for the hit. Without one, it's drawn here.
Casting has more than one: see AURAS."""
import math
import random

import pygame

from . import art

CLOSE = ("slash", "stab", "blunt", "heavy", "flurry", "bite", "ink")
FLIES = ("water", "web", "charm", "dark", "arrow", "knife", "sand", "poison", "fire", "ice", "light", "bomb")
COLOURS = {"fire": ((255, 236, 150), (255, 140, 40), (190, 50, 30)), "ice": ((240, 252, 255), (120, 210, 255), (50, 110, 200)),
           "light": ((255, 255, 236), (255, 226, 130), (210, 150, 50)), "bolt": ((255, 255, 255), (170, 210, 255), (90, 110, 240)),
           "poison": ((220, 255, 170), (120, 210, 70), (50, 110, 40)), "sand": ((240, 220, 170), (200, 168, 110), (130, 100, 60)),
           "dark": ((226, 190, 255), (140, 80, 210), (50, 24, 90)),
           "water": ((236, 252, 255), (90, 180, 240), (30, 90, 190)), "web": ((255, 255, 255), (222, 224, 232), (150, 154, 170)),
           "charm": ((255, 250, 200), (255, 170, 190), (220, 90, 130)),
           "ink": ((90, 90, 110), (20, 20, 30), (0, 0, 0)), "bomb": ((255, 236, 150), (255, 140, 40), (110, 90, 80)),
           "meteor": ((255, 246, 190), (255, 120, 40), (160, 30, 30))}
AURAS = {**dict.fromkeys(("heal", "healarea", "cleanse", "chi", "wind"), "heal"), **dict.fromkeys(("ward", "aegis", "brace", "guard", "save"), "shield"),
         **dict.fromkeys(("bless", "rally", "focus", "reoath"), "buff"), **dict.fromkeys(("haste", "hasteall", "rewind"), "time"),
         "raise": "revive", "summon": "summon"}
GROUND = ("water", "bomb", "meteor", "sand", "heal", "shield", "buff", "revive", "summon", "bolt", "heavy", "fire")       # these stand on the floor
SAME = {"arrow": "stab", "knife": "stab"}       # the hit looks like something else's
STEEL = ((255, 255, 255), (200, 220, 245), (110, 140, 190))


def look(skill):
    if skill.look:
        return skill.look
    if skill.target in ("self", "ally", "other", "down") and skill.kind not in ("sweep", "snap", "blast") or skill.kind == "healarea" or skill.kind == "summon":
        return "cast"
    if skill.kind in ("sweep", "snap"):
        return "slash"
    if skill.magic or skill.kind == "fire":
        return "fire"
    return "arrow" if skill.ranged or skill.rmin > 1 else "slash" if skill.target == "foe" else "cast"


def timing(name, far):
    """(when it lands, when it's over) in seconds."""
    if name in CLOSE:
        return {"heavy": (.5, .85), "flurry": (.3, .8)}.get(name, (.3, .58))
    if name in FLIES:
        lands = .26 + .045 * far
        return lands, lands + .34
    return {"bolt": (.34, .68), "meteor": (.62, 1.05)}.get(name, (.3, .6))


def ease(k):
    k = max(0, min(1, k))
    return k * k * (3 - 2 * k)


class Act:
    """One skill being used. Places are on the screen, worked out as it's drawn."""

    def __init__(self, skill, unit, target, far, tiles):
        self.skill, self.unit, self.target, self.tiles = skill, unit, target, tiles
        self.name, self.t = look(skill), 0.0
        self.lands, self.ends = timing(self.name, far)
        self.strip = AURAS.get(skill.kind, "buff") if self.name == "cast" else SAME.get(self.name, self.name)
        if not art.effect(self.strip, 0, 8):
            self.strip = None
        else:
            self.ends += .24
        if skill.shape in ("line", "cone", "road", "ring", "x", "cross") and self.name != "cast":
            self.ends += .05 * len(tiles) ** .6 * 2

    @property
    def striking(self):
        """Time for the attack pose, if they've got one."""
        return self.name != "cast" and self.lands * .45 < self.t < self.lands + .16

    def lean(self, a, b):
        """How far to shift whoever's attacking: back a little, then forward hard, then home."""
        dx, dy = b[0] - a[0], b[1] - a[1]
        far = math.hypot(dx, dy) or 1
        t, hit = self.t, self.lands
        if self.name in CLOSE:
            out = -7 * ease(t / (hit * .5)) if t < hit * .5 else -7 + 33 * ease((t - hit * .5) / (hit * .5)) if t < hit else 26 * (1 - ease((t - hit) / (self.ends - hit)))
            hop = 9 * math.sin(math.pi * min(1, t / self.ends)) if self.name == "heavy" else 0
        elif self.name == "cast":
            return 0, -3 * math.sin(math.pi * min(1, t / self.ends))
        else:
            out = -6 * math.sin(math.pi * min(1, t / (hit * .7))) if t < hit * .7 else 0
            hop = 0
        return dx / far * out, dy / far * out - hop

    def draw(self, s, a, b, spots, z):
        """a is the attacker's chest and b is the target's. Spots are the middles of the tiles it covers."""
        c, t, r = COLOURS.get(self.name, STEEL), self.t, random.Random(5)
        if self.name == "cast" and self.strip:
            self.painted(s, self.strip, b, self.t / self.ends, 38 * z, z * (1.9 if self.skill.kind in ("chi", "aegis", "rally", "hasteall", "healarea") else 1.25))
            return
        if self.name == "cast":
            self.rings(s, (a[0], a[1] + 30 * z), COLOURS["light"] if self.skill.magic or self.skill.kind in ("raise", "bless", "rally") else STEEL, z)
            return
        if self.name in FLIES and t < self.lands:
            k = max(0, (t - .16) / (self.lands - .16))
            if k > 0:
                arc = 46 * z if self.name in ("bomb", "sand") else 16 * z if self.name in ("arrow", "knife") else 0
                at = lambda k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k - math.sin(math.pi * k) * arc)
                self.missile(s, at(k), at(max(0, k - .12)), c, z)
            return
        if self.name == "meteor" and t < self.lands:
            k = ease(t / self.lands)
            x, y = b[0] + 190 * (1 - k) * z, b[1] - 420 * (1 - k) * z
            for i in range(7, -1, -1):
                pygame.draw.circle(s, c[min(2, i // 3)], (x + i * 9 * z, y - i * 20 * z), (20 - i * 2) * z)
            return
        if t < self.lands * (.7 if self.name in CLOSE else 1):
            return
        k = (t - self.lands) / (self.ends - self.lands)
        if self.strip:
            if self.skill.shape in ("line", "cone", "wide", "road", "ring", "x", "cross") and len(spots) > 1:
                self.roll(s, a, spots, z)
                return
            marks = spots if self.skill.kind in ("sweep", "snap") or self.name == "bolt" and spots else [b]
            if len(marks) > 6:              # a storm, not a wall
                marks = marks[::2]
            for p in marks:
                turn = math.degrees(math.atan2(a[1] - p[1], p[0] - a[0])) if self.strip == "stab" else 0
                self.painted(s, self.strip, p, k, 38 * z, z * (1.1 if len(marks) > 1 else 1.1 + .8 * self.skill.area), not turn and b[0] < a[0], turn)
            return
        if self.name in ("slash", "heavy", "ink", "bite", "flurry", "stab", "blunt"):
            marks = spots if self.skill.kind in ("sweep", "snap") else [b]
            for n, p in enumerate(marks):
                self.cut(s, p, a, c, max(0, k + .3) / 1.3, z, n)
        elif self.name == "bolt":
            for n, p in enumerate(spots or [b]):
                if k < .7:
                    x, pts = p[0], [(p[0], p[1] + 30 * z)]
                    for i in range(1, 9):
                        x += r.uniform(-16, 16) * z
                        pts.append((x, p[1] + (30 - i * 44) * z))
                    for w, col in ((9, c[2]), (5, c[1]), (2, c[0])):
                        pygame.draw.lines(s, col, False, pts, max(1, round(w * z * (1 - k))))
        for p in spots or [b]:
            if self.name not in CLOSE:
                self.burst(s, p, c, k, z, big=self.name in ("bomb", "meteor", "fire"))

    def roll(self, s, a, spots, z):
        """One burst on each tile, nearest first, so it runs along the ground."""
        if len(spots) > 10:
            spots = [p for i, p in enumerate(spots) if i % 3 != 1]
        order = sorted(spots, key=lambda p: math.dist(a, p))
        gap = (self.ends - self.lands - .5) / max(1, len(order) - 1)
        for i, p in sorted(enumerate(order), key=lambda q: q[1][1]):
            k = (self.t - self.lands - i * max(0, gap)) / .5
            if 0 <= k < 1:
                turn = math.degrees(math.atan2(a[1] - p[1], p[0] - a[0])) if self.strip == "stab" else 0
                self.painted(s, self.strip, p, k, 38 * z, z * 1.05, False, turn)

    @staticmethod
    def painted(s, name, p, k, foot, big, flip=False, turn=0):
        """One frame of a painted strip, standing on the floor or round somebody's middle."""
        im = art.effect(name, max(0, min(art.FRAMES - 1, int(k * art.FRAMES))), round(118 * big), flip)
        if turn:
            im = pygame.transform.rotate(im, turn)
        r = im.get_rect(center=(round(p[0]), round(p[1])))
        if name in GROUND:
            r.bottom = round(p[1] + foot + 14 * big)
        s.blit(im, r)

    def missile(self, s, p, was, c, z):
        if self.name in ("arrow", "knife"):
            pygame.draw.line(s, (40, 28, 20), was, p, max(3, round(5 * z)))
            pygame.draw.line(s, (226, 206, 160) if self.name == "arrow" else (230, 240, 255), was, p, max(1, round(2 * z)))
            return
        for i in range(5, -1, -1):
            k = i / 6
            at = p[0] + (was[0] - p[0]) * k * 1.6, p[1] + (was[1] - p[1]) * k * 1.6
            pygame.draw.circle(s, c[min(2, i // 2)], at, max(1, (9 - i) * z))

    def cut(self, s, p, a, c, k, z, n):
        """A bright arc where the blade goes, or a hard knock."""
        k = max(0, min(1, k))
        if self.name == "blunt":
            for i in range(8):
                g = i * math.pi / 4 + .3
                d0, d1 = (6 + 20 * k) * z, (14 + 30 * k) * z
                pygame.draw.line(s, c[0] if i % 2 else (255, 214, 110), (p[0] + math.cos(g) * d0, p[1] + math.sin(g) * d0),
                                 (p[0] + math.cos(g) * d1, p[1] + math.sin(g) * d1), max(1, round(5 * z * (1 - k))))
            return
        if self.name == "stab":
            g = math.atan2(p[1] - a[1], p[0] - a[0])
            far = 34 * z
            tip = p[0] + math.cos(g) * far * (k - .2), p[1] + math.sin(g) * far * (k - .2)
            pygame.draw.line(s, c[1], (p[0] - math.cos(g) * far, p[1] - math.sin(g) * far), tip, max(1, round(7 * z * (1 - k))))
            pygame.draw.line(s, c[0], (p[0] - math.cos(g) * far, p[1] - math.sin(g) * far), tip, max(1, round(3 * z * (1 - k))))
            return
        cuts = {"heavy": 1, "flurry": 4, "bite": 2, "ink": 1}.get(self.name, 1)
        for i in range(cuts):
            j = max(0, min(1, k * 1.5 - i * .14)) if cuts > 1 else k
            if not 0 < j < 1:
                continue
            size = (44 if self.name in ("heavy", "ink") else 32) * z
            turn = -1 if (p[0] < a[0]) != bool((i + n) % 2) else 1
            pts, back = [], []
            for q in range(13):
                g = -1.9 + 2.9 * ease(j * 1.3) * q / 12
                thick = math.sin(math.pi * q / 12) * (15 if self.name == "heavy" else 9) * z * (1 - j * .8)
                pts.append((p[0] + turn * math.cos(g) * size, p[1] + math.sin(g) * size * .8))
                back.append((p[0] + turn * math.cos(g) * (size - thick), p[1] + math.sin(g) * (size - thick) * .8))
            pygame.draw.polygon(s, c[1], pts + back[::-1])
            pygame.draw.lines(s, c[0], False, pts, max(1, round(2 * z)))

    def burst(self, s, p, c, k, z, big):
        r = random.Random(round(p[0]) * 7 + 3)
        if k < .5:
            pygame.draw.circle(s, c[0], p, (22 if big else 13) * z * (1 - k * 1.6))
        ring = pygame.Rect(0, 0, (40 + 80 * k) * z, (20 + 40 * k) * z)
        ring.center = p[0], p[1] + 24 * z
        pygame.draw.ellipse(s, c[1], ring, max(1, round(4 * z * (1 - k))))
        for _ in range(16 if big else 10):
            g, far = r.uniform(0, 6.28), r.uniform(18, 54 if big else 38) * ease(k * 1.3) * z
            size = max(1, r.uniform(2, 6) * (1 - k) * z)
            x, y = p[0] + math.cos(g) * far, p[1] + math.sin(g) * far * .7 - 16 * k * z
            pygame.draw.rect(s, r.choice(c), (x - size, y - size, size * 2, size * 2))

    def rings(self, s, p, c, z):
        k = self.t / self.ends
        for n in range(3):
            j = k * 1.3 - n * .14
            if 0 < j < 1:
                ring = pygame.Rect(0, 0, (30 + 56 * j) * z, (15 + 28 * j) * z)
                ring.center = p[0], p[1] - 52 * j * z
                pygame.draw.ellipse(s, c[1], ring, max(1, round(3 * z * (1 - j))))
