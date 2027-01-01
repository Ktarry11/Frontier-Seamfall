"""The map, and everything you click."""
import math
import random

import pygame

from . import ai, art
from .hud import BLUE, GOLD, GREEN, INK, PALE, RED, H, Hud, W
from .rules import COVER, DIRS, direction
from .scenario import AMBUSH, ENDINGS, INTRO, copper_hill, start_ambush

TS, HS = 62, 28                                 # tile size, and how far up one level of height is
VIEW = pygame.Rect(340, 52, 840, 516)           # the part of the screen that the map has to itself
SKY = 54                                        # room above the top row for heads and the mast


class Screen(Hud):
    def __init__(self, surface, quick=False):
        self.s = surface
        self.quick = quick                      # tools use this to skip the waiting
        self.shades, self.words, self.marks = {}, {}, {}
        self.mouse = (0, 0)
        self.fast = self.held = self.flat = False
        self.t = 0.0
        self.sky = self.make_sky()
        self.restart()

    def restart(self):
        self.b = copper_hill()
        self.sync()
        self.shown_copper = self.b.copper
        self.mode, self.skill, self.hover = "talk", None, None
        self.lines, self.line = INTRO, 0
        self.pause, self.menu = 0, False
        self.buttons, self.blocks = [], []
        self.reach, self.aims, self.guess, self.told, self.point = {}, [], None, None, None
        self.cam = self.cam_to = 0.0
        self.look_at(self.b.units[0].pos, True)

    def sync(self):
        """Make what's on screen match the battle."""
        self.view = {u.id: [*map(float, u.pos), float(self.b.tile(u.pos).h)] for u in self.b.units}
        self.hp = {u.id: u.hp for u in self.b.units}
        self.gone, self.pops, self.play, self.grey = set(), [], None, set(self.b.grey)

    # ---- where things are
    @property
    def size(self):
        """Tile size and height step. The flat map fits all of it on the screen."""
        if self.flat:
            return min(50, (VIEW.h - 10) // self.b.d, VIEW.w // self.b.w), 0
        return TS, HS

    def top(self, x, y, h):
        ts, hs = self.size
        left = VIEW.centerx - self.b.w * ts // 2
        if self.flat:
            return round(left + x * ts), round(VIEW.centery - self.b.d * ts / 2 + y * ts)
        return round(left + x * ts), round(VIEW.y + SKY + self.b_high * hs + y * ts - h * hs - self.cam)

    @property
    def b_high(self):
        """How far above the first row the map sticks up."""
        return max(0, *(t.h - y * TS // HS for y, row in enumerate(self.b.tiles) for t in row))

    def look_at(self, p, now=False):
        if not self.b.inside(p):
            return
        down = SKY + self.b_high * HS + p[1] * TS - self.b.tile(p).h * HS + TS / 2
        most = SKY + self.b_high * HS + self.b.d * TS + HS - VIEW.h
        self.cam_to = max(0, min(most, down - VIEW.h / 2))
        if now:
            self.cam = self.cam_to

    def scroll(self, by):
        most = SKY + self.b_high * HS + self.b.d * TS + HS - VIEW.h
        self.cam_to = max(0, min(most, self.cam_to + by))

    def pick(self, m):
        if any(r.collidepoint(m) for r in self.blocks):
            return None
        ts = self.size[0]
        for y in reversed(range(self.b.d)):
            for x in range(self.b.w):
                if pygame.Rect(*self.top(x, y, self.b.tile((x, y)).h), ts, ts).collidepoint(m):
                    return x, y
        return None

    def looking_at(self):
        """Whoever the mouse is on, on the map or in the turn order."""
        return self.point or (self.b.at(self.hover) if self.hover else None)

    # ---- input
    def handle(self, e):
        if e.type == pygame.MOUSEMOTION:
            self.mouse, self.hover = e.pos, self.pick(e.pos)
        elif e.type == pygame.MOUSEWHEEL:
            self.scroll(-e.y * 60)
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 3:
            self.back()
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            self.mouse, self.hover = e.pos, self.pick(e.pos)
            if self.mode == "talk" and not self.menu:
                return self.talk_on()
            for r, act in reversed(self.buttons):
                if r.collidepoint(e.pos):
                    return act()
            if self.hover and not self.menu:
                self.click(self.hover)
        elif e.type == pygame.KEYDOWN:
            self.key(e.key)
        elif e.type == pygame.KEYUP and e.key == pygame.K_f:
            self.held = False

    def key(self, k):
        if self.menu:
            return self.close_menu() if k == pygame.K_ESCAPE else None
        if k == pygame.K_f:
            self.held = True
            return
        if self.mode == "talk":
            if k in (pygame.K_SPACE, pygame.K_RETURN):
                self.talk_on()
            elif k == pygame.K_ESCAPE:
                self.open_menu()
            return
        if k == pygame.K_r and self.mode == "over":
            return self.restart()
        if k == pygame.K_t:
            return self.flip_view()
        if k == pygame.K_ESCAPE:
            return self.back() if self.mode in ("aim", "facing") else self.open_menu()
        if self.mode == "facing":
            way = {pygame.K_DOWN: "down", pygame.K_s: "down", pygame.K_UP: "up", pygame.K_w: "up", pygame.K_LEFT: "left",
                   pygame.K_a: "left", pygame.K_RIGHT: "right", pygame.K_d: "right"}.get(k)
            if way:
                return self.finish(way)
            if k in (pygame.K_SPACE, pygame.K_RETURN):
                return self.finish(self.b.active.facing)
        elif k in (pygame.K_UP, pygame.K_w):
            return self.scroll(-TS)
        elif k in (pygame.K_DOWN, pygame.K_s):
            return self.scroll(TS)
        if self.mode in ("act", "aim"):
            if pygame.K_1 <= k <= pygame.K_9 and k - pygame.K_1 < len(self.b.active.skills):
                self.choose(self.b.active.skills[k - pygame.K_1])
            elif k == pygame.K_u:
                self.undo()
            elif k in (pygame.K_e, pygame.K_SPACE):
                self.start_facing()

    def flip_view(self):
        self.flat = not self.flat

    def flip_fast(self):
        self.fast = not self.fast

    def open_menu(self):
        self.menu = True

    def close_menu(self):
        self.menu = False

    def quit(self):
        pygame.event.post(pygame.event.Event(pygame.QUIT))

    def start_facing(self):
        self.mode, self.skill = "facing", None
        self.look_at(self.b.active.pos)

    def back(self):
        if self.mode in ("aim", "facing"):
            self.mode, self.skill = "act", None

    def talk_on(self):
        self.line += 1
        if self.line >= len(self.lines):
            if self.b.result == "won":
                start_ambush(self.b)
                self.sync()
                self.mode = "wait"
            else:
                self.mode = "over" if self.b.result else "wait"

    def choose(self, skill):
        b = self.b
        if self.mode not in ("act", "aim") or b.acted or not b.ready(b.active, skill):
            return
        if skill.target == "self":
            b.use(skill, b.active.pos)
            self.after()
        elif self.skill is skill:
            self.back()
        else:
            self.mode, self.skill = "aim", skill
            self.look_at(b.active.pos)

    def click(self, p):
        b = self.b
        if self.mode == "aim" and p in b.targets(b.active, self.skill):
            b.use(self.skill, p)
            self.after()
        elif self.mode == "act" and not b.moved and p in b.reachable(b.active):
            b.move(p)
            self.mode = "wait"
        elif self.mode == "facing" and p != b.active.pos:
            self.finish(direction(b.active.pos, p))

    def after(self):
        self.mode, self.skill = "wait", None

    def undo(self):
        if self.b.undo_move():
            self.after()

    def finish(self, way):
        self.b.end_turn(way)
        self.after()

    # ---- time passing
    def update(self, dt):
        if self.quick:
            dt = 10
        self.t += dt
        if self.menu:
            return
        self.cam += (self.cam_to - self.cam) * min(1, dt * 9)
        dt *= 3 if self.fast or self.held else 1
        self.pops = [(t - dt, *rest) for t, *rest in self.pops if t - dt > 0]
        if self.mode == "talk":
            return
        if self.play:
            self.step(dt)
            return
        if self.pause > 0:
            self.pause -= dt
            return
        if self.b.events:
            self.start(self.b.events.pop(0))
            return
        if self.mode != "wait":
            return
        if self.b.result:
            if self.b.result == "ambush":
                self.mode = "over"
                return
            self.lines = AMBUSH if self.b.result == "won" else ENDINGS[self.b.result][1]
            self.line, self.mode = 0, "talk"
        elif self.b.active is None:
            self.b.next_turn()
        elif self.b.active.side == "foe":
            ai.take_turn(self.b)
        else:
            self.mode = "facing" if self.b.moved and self.b.acted else "act"
            self.look_at(self.b.active.pos)

    def pop(self, u, text, col, late=0.0):
        self.pops.append((1.3 + late, u.id, text, col, 1.3))

    def start(self, ev):
        kind, *a = ev
        if kind == "move":
            self.play = ["move", a[0], a[1], 0.0]
            self.look_at(a[1][-1])
        elif kind == "slide":
            self.play = ["slide", a[0], [a[1], a[2]], 0.0]
        elif kind == "place":
            self.view[a[0].id] = [*map(float, a[1]), float(self.b.tile(a[1]).h)]
        elif kind == "turn":
            self.look_at(a[0].pos)
            self.pause = .45 if a[0].side == "foe" else .1
        elif kind == "use":
            self.pop(a[0], a[1].name, GOLD)
            self.look_at(a[2] if a[2] != self.b.mast else a[0].pos)
            self.pause = .55
        elif kind == "hurt":
            u, amount, soaked, left, why = a
            self.hp[u.id] = left
            self.pop(u, f"-{amount}" if amount else "Warded", RED if amount else BLUE)
            if why:
                self.pop(u, why[0][0].upper() + why[0][1:], PALE, .25)
            self.pause = .6
        elif kind in ("heal", "rise"):
            self.hp[a[0].id] = a[-1]
            self.pop(a[0], f"+{a[1]}", GREEN)
            self.pause = .5
        elif kind == "note":
            self.pop(a[0], a[1], BLUE, .2)
            self.pause = .4
        elif kind == "strip":
            self.shown_copper = a[1]
            self.pause = .5
        elif kind == "erased":
            self.gone.add(a[0].id)
            x, y, _ = self.view[a[0].id]
            self.grey.add((round(x), round(y)))
            self.pause = .8
        elif kind == "down":
            if a[0].side == "foe":
                self.gone.add(a[0].id)
            self.pause = .35

    def step(self, dt):
        kind, u, path, t = self.play
        t += dt * (6.5 if kind == "move" else 9)
        if t >= len(path) - 1:
            p = path[-1]
            self.view[u.id] = [*map(float, p), float(self.b.tile(p).h)]
            self.play = None
            return
        i, f = int(t), t - int(t)
        (x0, y0), (x1, y1) = path[i], path[i + 1]
        h0, h1 = self.b.tile(path[i]).h, self.b.tile(path[i + 1]).h
        self.view[u.id] = [x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, h0 + (h1 - h0) * f]
        if u.untouchable:
            self.grey.update((path[i], path[i + 1]))
        self.play = [kind, u, path, t]

    # ---- drawing
    def think(self):
        """Work out once a frame what the map and the cards both need."""
        b, u = self.b, self.b.active
        mine = u and u.side == "squad"
        self.reach = b.reachable(u) if mine and self.mode == "act" and not b.moved else {}
        self.aims = b.targets(u, self.skill) if self.mode == "aim" else []
        self.guess = None
        o = b.at(self.hover) if self.hover else None
        if self.mode == "aim" and o and self.hover in self.aims:
            if self.skill.kind == "heal":
                n = min(o.max_hp - o.hp, round(u.atk * self.skill.power))
                self.guess = (o, o.hp + n, n, [])
            elif self.skill.target == "foe":
                n, why = b.damage(u, self.skill, o)
                self.guess = (o, max(0, o.hp - max(0, n - o.ward)), n, why)

    def draw(self):
        self.s.blit(self.sky, (0, 0))
        self.think()
        self.buttons, self.blocks = [], []
        point, self.point = self.point, None
        self.draw_map(point)
        if self.mode != "talk":
            self.draw_hud()
        else:
            self.draw_banner()
            self.draw_talk()
        if self.mode == "over":
            self.draw_over()
        if self.menu:
            self.draw_pause()

    def make_sky(self):
        """A dark blue sky with a few stars joined up, behind the map."""
        s, r = pygame.Surface((W, H)), random.Random(8)
        for y in range(H):
            k = y / H
            pygame.draw.line(s, (round(9 + 9 * k), round(14 + 16 * k), round(32 + 24 * k)), (0, y), (W, y))
        stars = [(r.randrange(W), r.randrange(H)) for _ in range(170)]
        for i, p in enumerate(stars):
            c = r.randrange(50, 130)
            pygame.draw.circle(s, (c, c, min(255, c + 30)), p, 1 if i % 9 else 2)
        for i in range(0, 40, 5):
            near = sorted(stars, key=lambda q: math.dist(q, stars[i]))[1:4]
            pygame.draw.aalines(s, (44, 58, 96), False, [stars[i], *near])
        return s

    def mark(self, r, col, alpha=80):
        """A coloured tile with a brighter edge."""
        k = (r.size, col, alpha)
        if k not in self.marks:
            im = pygame.Surface(r.size, pygame.SRCALPHA)
            box = im.get_rect().inflate(-4, -4)
            pygame.draw.rect(im, (*col, alpha), box)
            pygame.draw.rect(im, (*col, min(255, alpha + 110)), box, 2)
            self.marks[k] = im
        self.s.blit(self.marks[k], r)

    def danger(self, o):
        """Everywhere an enemy could hit on their next turn."""
        b, out = self.b, set()
        hits = [s for s in o.skills if s.target == "foe"]
        for frm in [o.pos, *b.reachable(o)]:
            for dx in range(-7, 8):
                for dy in range(abs(dx) - 7, 8 - abs(dx)):
                    p = (frm[0] + dx, frm[1] + dy)
                    if p not in out and b.inside(p) and not b.tile(p).solid and any(b.in_range(s, frm, p) for s in hits):
                        out.add(p)
        return out

    def draw_map(self, point):
        b, u, (ts, hs) = self.b, self.b.active, self.size
        within, threat = set(), set()
        if self.mode == "aim":
            within = {(x, y) for x in range(b.w) for y in range(b.d)
                      if not b.tile((x, y)).solid and (x, y) != u.pos and b.in_range(self.skill, u.pos, (x, y))}
        o = self.looking_at() or point
        if self.mode == "act" and o and o.side == "foe" and o.up and not o.untouchable:
            key = (o.id, b.turns, b.moved, b.acted, u.pos)
            if getattr(self, "threat_key", None) != key:
                self.threat_key, self.threat = key, self.danger(o)
            threat = self.threat
        for y in range(b.d):
            for x in range(b.w):
                self.draw_tile(x, y, ts, hs)
                p, r = (x, y), pygame.Rect(*self.top(x, y, b.tile((x, y)).h), ts, ts)
                if p in threat:
                    self.mark(r, RED, 60)
                elif p in self.reach:
                    self.mark(r, BLUE, 74)
                if p in within:
                    self.mark(r, GOLD, 34)
                if p in self.aims:
                    self.mark(r, GREEN if self.skill.target in ("ally", "down") else RED, 110)
                if p == self.hover:
                    pygame.draw.rect(self.s, PALE, r, 2)
            for x in range(b.w):
                if not self.flat:
                    self.draw_thing(x, y)
            for o in sorted((o for o in b.units if o.id not in self.gone and round(self.view[o.id][1]) == y), key=lambda o: o.up):
                self.draw_token(o) if self.flat else self.draw_unit(o, o is point)
        if self.hover in self.reach:
            path = b.path_to(self.hover, self.reach[self.hover])
            for p in path[1:]:
                x, y = self.top(*p, b.tile(p).h)
                pygame.draw.circle(self.s, INK, (x + ts // 2, y + ts // 2), 7)
                pygame.draw.circle(self.s, GOLD, (x + ts // 2, y + ts // 2), 5)
        if self.mode == "facing":
            self.draw_ways(u)
        for o in b.units:
            if o.id not in self.gone and not o.untouchable and (o.up or self.hp[o.id] > 0):
                x, y, h = self.view[o.id]
                px, py = self.top(x, y, h)
                r = pygame.Rect(px + 5, py + ts - 10, ts - 10, 7) if self.flat else pygame.Rect(px + ts // 2 - 23, py + ts - 96, 46, 8)
                self.bar(r, self.hp[o.id] / o.max_hp, GREEN if o.side == "squad" else RED, self.guess[1] / o.max_hp if self.guess and self.guess[0] is o else None)
                if o.ward:
                    pygame.draw.rect(self.s, BLUE, r.inflate(4, 4), 2)
        if u and u.id not in self.gone:
            x, y, h = self.view[u.id]
            px, py = self.top(x, y, h)
            cx, cy = px + ts // 2, py + (2 if self.flat else ts - 112) + round(math.sin(self.t * 4) * 3)
            for grow, col in ((3, INK), (1, GOLD), (-2, BLUE if u.side == "squad" else RED)):
                pygame.draw.polygon(self.s, col, [(cx, cy - 9 - grow), (cx + 7 + grow, cy), (cx, cy + 9 + grow), (cx - 7 - grow, cy)])
        for t, uid, words, col, life in self.pops:
            if t <= life:
                x, y, h = self.view[uid]
                px, py = self.top(x, y, h)
                small = col == PALE
                self.outlined(words, px + ts // 2, py - 54 - round((life - t) * 24) + (26 if small else 0), 15 if small else 26 if words[:1] in "+-" else 18, col)

    def draw_tile(self, x, y, ts, hs):
        b = self.b
        t, grey = b.tile((x, y)), (x, y) in self.grey
        r = pygame.Rect(*self.top(x, y, t.h), ts, ts)
        south = b.tile((x, y + 1)).h if y + 1 < b.d else -2
        if hs and t.h > south:
            face = pygame.Rect(r.x, r.bottom, ts, (t.h - south) * hs)
            self.s.blit(art.ground("cliff", x, y, *face.size, grey), face)
            self.shade(face, (0, 0, 20), 95)
        name = t.kind if t.kind in ("grass", "dirt", "stone", "water") else "dirt" if t.kind == "mast" else "grass"
        self.s.blit(art.ground(name, x, y, ts, ts, grey), r)
        if grey:
            self.shade(r, (16, 16, 20), 70)
        self.shade(r, *(((255, 244, 214), 22 * (t.h - 1)) if t.h > 1 else ((0, 10, 40), 34 * (1 - t.h))))
        k = ("grid", ts)
        if k not in self.marks:
            im = pygame.Surface((ts, ts), pygame.SRCALPHA)
            pygame.draw.rect(im, (10, 14, 20, 90), im.get_rect(), 1)
            self.marks[k] = im
        self.s.blit(self.marks[k], r)
        for (dx, dy), line in (((0, -1), (r.topleft, (r.right - 1, r.y))), ((-1, 0), (r.topleft, (r.x, r.bottom - 1))),
                               ((1, 0), ((r.right - 1, r.y), (r.right - 1, r.bottom - 1))), ((0, 1), ((r.x, r.bottom - 1), (r.right - 1, r.bottom - 1)))):
            q = (x + dx, y + dy)
            drop = t.h - b.tile(q).h if b.inside(q) else 0
            if drop > 0:
                pygame.draw.line(self.s, (250, 238, 200) if drop == 1 else (255, 206, 96), *line, 1 if drop == 1 else 3)
        if self.flat:
            if t.solid:
                self.shade(r.inflate(-6, -6), (20, 18, 24), 150)
                self.text({"wall": "Wall", "mast": "Mast"}.get(t.kind, t.kind.capitalize()), r.centerx, r.y + 15, 13, GOLD if t.kind == "mast" else PALE, True, True)
            else:
                self.text(str(t.h), r.right - 7, r.y + 3, 13, PALE, True, False, True)

    def draw_thing(self, x, y):
        t = self.b.tile((x, y))
        px, py = self.top(x, y, t.h)
        if t.kind == "wall":
            self.s.blit(art.ground("wall", x, y, TS, 22), (px, py + 8))
            self.shade(pygame.Rect(px, py + 8, TS, 22), (255, 255, 240), 50)
            self.s.blit(art.ground("wall", x, y + 1, TS, 28), (px, py + 30))
        elif t.kind in COVER:
            im = art.prop(t.kind, (TS + 26, TS + 42) if t.kind == "tree" else (TS, TS))
            self.s.blit(im, (px + TS // 2 - im.get_width() // 2, py + TS - 4 - im.get_height()))
        elif t.kind == "mast":
            left = self.shown_copper / self.b.max_copper
            col = (206, 126, 66) if left > .34 else (150, 100, 76)
            cx, foot, tip = px + TS // 2, py + TS - 8, py - 50
            pygame.draw.ellipse(self.s, (60, 60, 66), (cx - 24, foot - 8, 48, 14))
            for sx in (-1, 1):
                pygame.draw.line(self.s, col, (cx + 18 * sx, foot), (cx + 3 * sx, tip), 3)
            for i in range(6):
                a, c = i / 6, (i + 1) / 6
                wa, wc = 18 - 15 * a, 18 - 15 * c
                ya, yc = foot + (tip - foot) * a, foot + (tip - foot) * c
                if i / 6 <= left:
                    pygame.draw.line(self.s, col, (cx - wa, ya), (cx + wc, yc), 2)
                    pygame.draw.line(self.s, col, (cx + wa, ya), (cx - wc, yc), 2)
            pygame.draw.line(self.s, (90, 92, 104), (cx, tip), (cx, tip - 12), 2)
            pygame.draw.circle(self.s, (240, 80, 60), (cx, tip - 13), 3)

    def arrow(self, cx, cy, way, size, col):
        dx, dy = DIRS[way]
        tip = [(cx + dx * size, cy + dy * size), (cx - dy * size - dx * size * .3, cy + dx * size - dy * size * .3),
               (cx + dy * size - dx * size * .3, cy - dx * size - dy * size * .3)]
        pygame.draw.polygon(self.s, col, tip)
        pygame.draw.polygon(self.s, INK if col == GOLD else (255, 255, 255), tip, 2 if size > 9 else 1)

    def draw_ways(self, u):
        x, y, h = self.view[u.id]
        px, py = self.top(x, y, h)
        ts = self.size[0]
        for way, (dx, dy) in DIRS.items():
            lit = way == (direction(u.pos, self.hover) if self.hover and self.hover != u.pos else u.facing)
            self.arrow(px + ts // 2 + dx * ts * .85, py + ts // 2 + dy * ts * .85, way, 17 if lit else 12, GOLD)

    def draw_token(self, u):
        """Somebody on the flat map."""
        x, y, h = self.view[u.id]
        ts = self.size[0]
        r = pygame.Rect(*self.top(x, y, h), ts, ts).inflate(-8, -8)
        self.face(u, r, not u.up)
        pygame.draw.rect(self.s, GOLD if u is self.b.active else BLUE if u.side == "squad" else RED, r, 3)
        dx, dy = DIRS[u.facing]
        self.arrow(r.centerx + dx * ts * .44, r.centery + dy * ts * .44, u.facing, 8, BLUE if u.side == "squad" else RED)

    def draw_unit(self, u, point=False):
        x, y, h = self.view[u.id]
        px, py = self.top(x, y, h)
        cx, foot = px + TS // 2, py + TS - 10
        team = BLUE if u.side == "squad" else RED
        if not u.up and self.hp[u.id] <= 0:
            im = pygame.transform.rotate(art.sprite(u.art, u.job, "down", (TS + 8, 82)), 90)
            im.set_alpha(190)
            self.s.blit(im, (cx - im.get_width() // 2, foot - im.get_height() + 6))
            return
        ring = pygame.Rect(cx - 23, foot - 10, 46, 20)
        pygame.draw.ellipse(self.s, (12, 14, 18), ring)
        pygame.draw.ellipse(self.s, GOLD if u is self.b.active or point else team, ring.inflate(8, 4) if point else ring, 3)
        facing = u.facing
        if self.play and self.play[0] == "move" and self.play[1] is u:
            path, i = self.play[2], int(self.play[3])
            facing = direction(path[i], path[min(i + 1, len(path) - 1)], facing)
        im = art.sprite(u.art, u.job, facing, (TS + 16, 80))
        self.s.blit(im, (cx - im.get_width() // 2, foot - im.get_height() + 4))
        dx, dy = DIRS[facing]
        self.arrow(cx + dx * 29, foot + dy * 14, facing, 7, team)
