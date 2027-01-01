"""Everything you see and click."""
import pygame

from . import ai, art
from .rules import COVER, DIRS, direction
from .scenario import AMBUSH, ENDINGS, INTRO, copper_hill, last_words, start_ambush

W, H = 1280, 720
TS, HS = 54, 26                     # tile size, and how far up one level of height is
OX, OY = 50, 146
PANEL = pygame.Rect(752, 0, W - 752, H)
NAVY, EDGE, GOLD, PALE, DIM = (13, 20, 38), (30, 44, 78), (214, 176, 92), (236, 232, 218), (158, 164, 184)
RED, GREEN, BLUE = (214, 84, 72), (112, 192, 112), (96, 156, 232)


class Screen:
    def __init__(self, surface, quick=False):
        self.s = surface
        self.quick = quick          # tools use this to skip the waiting
        self.fonts, self.shades, self.words = {}, {}, {}
        self.restart()

    def restart(self):
        self.b = copper_hill()
        self.view = {u.id: [*map(float, u.pos), float(self.b.tile(u.pos).h)] for u in self.b.units}
        self.hp = {u.id: u.hp for u in self.b.units}
        self.shown_copper = self.b.copper
        self.gone = set()
        self.grey = set()
        self.pops, self.play = [], None
        self.mode, self.skill, self.hover = "talk", None, None
        self.lines, self.line = INTRO, 0
        self.pause = 0
        self.buttons = []

    # ---- small helpers
    def font(self, size, bold=False):
        k = (size, bold)
        if k not in self.fonts:
            self.fonts[k] = pygame.font.SysFont("georgia,dejavuserif,timesnewroman,liberationserif", size, bold)
        return self.fonts[k]

    def text(self, t, x, y, size=16, col=PALE, bold=False, mid=False):
        k = (t, size, col, bold)
        if k not in self.words:
            if len(self.words) > 600:
                self.words.clear()
            self.words[k] = self.font(size, bold).render(t, True, col)
        im = self.words[k]
        self.s.blit(im, (x - im.get_width() // 2 if mid else x, y))
        return im.get_width()

    def wrap(self, t, x, y, width, size=15, col=PALE):
        f, line = self.font(size), ""
        for word in t.split():
            if f.size(line + word)[0] > width:
                self.text(line, x, y, size, col)
                y += f.get_linesize()
                line = ""
            line += word + " "
        self.text(line, x, y, size, col)
        return y + f.get_linesize()

    def frame(self, r, fill=NAVY):
        pygame.draw.rect(self.s, fill, r)
        pygame.draw.rect(self.s, GOLD, r, 1)
        pygame.draw.rect(self.s, EDGE, r.inflate(-6, -6), 1)

    def bar(self, r, part, col):
        pygame.draw.rect(self.s, (8, 10, 18), r)
        pygame.draw.rect(self.s, col, (r.x + 1, r.y + 1, round((r.w - 2) * max(0, min(1, part))), r.h - 2))

    def top(self, x, y, h):
        return round(OX + x * TS), round(OY + y * TS - h * HS)

    def pick(self, m):
        for y in reversed(range(self.b.d)):
            for x in range(self.b.w):
                if pygame.Rect(*self.top(x, y, self.b.tile((x, y)).h), TS, TS).collidepoint(m):
                    return x, y
        return None

    # ---- input
    def handle(self, e):
        if e.type == pygame.MOUSEMOTION:
            self.hover = self.pick(e.pos)
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 3:
            self.back()
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            self.hover = self.pick(e.pos)
            if self.mode == "talk":
                return self.talk_on()
            for r, act in self.buttons:
                if r.collidepoint(e.pos):
                    return act()
            if self.hover:
                self.click(self.hover)
        elif e.type == pygame.KEYDOWN:
            self.key(e.key)

    def key(self, k):
        if self.mode == "talk":
            if k in (pygame.K_SPACE, pygame.K_RETURN):
                self.talk_on()
            return
        if k == pygame.K_r and self.mode == "over":
            return self.restart()
        if k == pygame.K_ESCAPE:
            return self.back()
        if self.mode == "facing":
            way = {pygame.K_DOWN: "down", pygame.K_s: "down", pygame.K_UP: "up", pygame.K_w: "up", pygame.K_LEFT: "left",
                   pygame.K_a: "left", pygame.K_RIGHT: "right", pygame.K_d: "right"}.get(k)
            if way:
                return self.finish(way)
            if k in (pygame.K_SPACE, pygame.K_RETURN):
                return self.finish(self.b.active.facing)
        if self.mode in ("act", "aim"):
            if pygame.K_1 <= k <= pygame.K_9 and k - pygame.K_1 < len(self.b.active.skills):
                self.choose(self.b.active.skills[k - pygame.K_1])
            elif k == pygame.K_u:
                self.undo()
            elif k == pygame.K_SPACE:
                self.mode, self.skill = "facing", None

    def back(self):
        if self.mode in ("aim", "facing"):
            self.mode, self.skill = "act", None

    def talk_on(self):
        self.line += 1
        if self.line >= len(self.lines):
            if self.b.result == "won":
                self.ambush()
            else:
                self.mode = "over" if self.b.result else "wait"

    def ambush(self):
        start_ambush(self.b)
        self.view = {u.id: [*map(float, u.pos), float(self.b.tile(u.pos).h)] for u in self.b.units}
        self.hp = {u.id: u.hp for u in self.b.units}
        self.gone, self.pops, self.grey = set(), [], set(self.b.grey)
        self.mode = "wait"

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

    def pop(self, u, text, col, late=0.0):
        self.pops.append((1.3 + late, u.id, text, col, 1.3))

    def start(self, ev):
        kind, *a = ev
        if kind == "move":
            self.play = ["move", a[0], a[1], 0.0]
        elif kind == "slide":
            self.play = ["slide", a[0], [a[1], a[2]], 0.0]
        elif kind == "place":
            self.view[a[0].id] = [*map(float, a[1]), float(self.b.tile(a[1]).h)]
        elif kind == "turn":
            self.pause = .45 if a[0].side == "foe" else .1
        elif kind == "use":
            self.pop(a[0], a[1].name, GOLD)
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
    def draw(self):
        self.s.fill((20, 26, 36))
        self.buttons = []
        self.draw_map()
        self.draw_order()
        self.draw_panel()
        if self.mode == "talk":
            self.draw_talk()
        elif self.mode == "over":
            self.draw_over()

    def shade(self, r, col, alpha):
        k = (r.size, col, alpha)
        if k not in self.shades:
            im = pygame.Surface(r.size)
            im.fill(col)
            im.set_alpha(alpha)
            self.shades[k] = im
        self.s.blit(self.shades[k], r)

    def draw_map(self):
        b, u = self.b, self.b.active
        mine = u and u.side == "squad"
        reach = b.reachable(u) if mine and self.mode == "act" and not b.moved else {}
        aims = b.targets(u, self.skill) if self.mode == "aim" else []
        within = set()
        if self.mode == "aim" and self.skill.target != "self":
            within = {(x, y) for x in range(b.w) for y in range(b.d)
                      if not b.tile((x, y)).solid and (x, y) != u.pos and b.in_range(self.skill, u.pos, (x, y))}
        for y in range(b.d):
            for x in range(b.w):
                t = b.tile((x, y))
                r = pygame.Rect(*self.top(x, y, t.h), TS, TS)
                south = b.tile((x, y + 1)).h if y + 1 < b.d else -1
                if t.h > south:
                    face = pygame.Rect(r.x, r.bottom, TS, (t.h - south) * HS)
                    self.s.blit(art.ground("cliff", x, y, *face.size, (x, y) in self.grey), face)
                    self.shade(face, (0, 0, 20), 95)
                name = t.kind if t.kind in ("grass", "dirt", "stone", "water") else "dirt" if t.kind == "mast" else "grass"
                self.s.blit(art.ground(name, x, y, TS, TS, (x, y) in self.grey), r)
                if (x, y) in self.grey:
                    self.shade(r, (16, 16, 20), 70)
                self.shade(r, *(((255, 244, 214), 22 * (t.h - 1)) if t.h > 1 else ((0, 10, 40), 34 * (1 - t.h))))
                for (dx, dy), line in (((0, -1), ((r.x, r.y), (r.right - 1, r.y))), ((-1, 0), ((r.x, r.y), (r.x, r.bottom - 1))),
                                       ((1, 0), ((r.right - 1, r.y), (r.right - 1, r.bottom - 1))), ((0, 1), ((r.x, r.bottom - 1), (r.right - 1, r.bottom - 1)))):
                    q = (x + dx, y + dy)
                    drop = t.h - b.tile(q).h if b.inside(q) else 0
                    if drop > 0:
                        pygame.draw.line(self.s, (250, 238, 200) if drop == 1 else (255, 206, 96), *line, 1 if drop == 1 else 3)
                pygame.draw.rect(self.s, (28, 34, 34), r, 1) if self.mode in ("act", "aim", "facing") and mine else None
                p = (x, y)
                if p in reach:
                    self.shade(r.inflate(-4, -4), BLUE, 95)
                if p in within:
                    self.shade(r.inflate(-4, -4), GOLD, 55)
                if p in aims:
                    self.shade(r.inflate(-4, -4), GREEN if self.skill.target in ("ally", "down") else RED, 130)
                if p == self.hover:
                    pygame.draw.rect(self.s, PALE, r, 2)
            for x in range(b.w):
                self.draw_thing(x, y)
            for o in sorted((o for o in b.units if o.id not in self.gone and round(self.view[o.id][1]) == y), key=lambda o: o.up):
                self.draw_unit(o)
        for o in b.units:
            if o.id not in self.gone and not o.untouchable and (o.up or self.hp[o.id] > 0):
                x, y, h = self.view[o.id]
                px, py = self.top(x, y, h)
                r = pygame.Rect(px + TS // 2 - 21, py + TS - 90, 42, 7)
                self.bar(r, self.hp[o.id] / o.max_hp, GREEN if o.side == "squad" else RED)
                if o.ward:
                    pygame.draw.rect(self.s, BLUE, r.inflate(4, 4), 2)
        for t, uid, text, col, life in self.pops:
            if t <= life:
                x, y, h = self.view[uid]
                px, py = self.top(x, y, h)
                late = 22 if col == PALE else 0
                self.text(text, px + TS // 2 + 1, py - 52 - round((life - t) * 22) + late + 1, 18, (0, 0, 0), True, True)
                self.text(text, px + TS // 2, py - 52 - round((life - t) * 22) + late, 18, col, True, True)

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

    def draw_unit(self, u):
        x, y, h = self.view[u.id]
        px, py = self.top(x, y, h)
        cx, foot = px + TS // 2, py + TS - 9
        team = BLUE if u.side == "squad" else RED
        if not u.up and self.hp[u.id] <= 0:
            im = pygame.transform.rotate(art.sprite(u.art, u.job, "down", (TS + 8, 76)), 90)
            im.set_alpha(190)
            self.s.blit(im, (cx - im.get_width() // 2, foot - im.get_height() + 6))
            return
        ring = pygame.Rect(cx - 21, foot - 9, 42, 18)
        pygame.draw.ellipse(self.s, (12, 14, 18), ring)
        pygame.draw.ellipse(self.s, GOLD if u is self.b.active else team, ring, 3)
        facing = u.facing
        if self.play and self.play[0] == "move" and self.play[1] is u:
            path, i = self.play[2], int(self.play[3])
            facing = direction(path[i], path[min(i + 1, len(path) - 1)], facing)
        im = art.sprite(u.art, u.job, facing, (TS + 14, 72))
        self.s.blit(im, (cx - im.get_width() // 2, foot - im.get_height() + 4))
        dx, dy = DIRS[facing]
        ax, ay = cx + dx * 25, foot + dy * 13
        tip = [(ax + dx * 8, ay + dy * 7), (ax - dy * 7, ay + dx * 6), (ax + dy * 7, ay - dx * 6)]
        pygame.draw.polygon(self.s, team, tip)
        pygame.draw.polygon(self.s, (255, 255, 255), tip, 1)

    def draw_order(self):
        self.frame(pygame.Rect(0, 0, 752, 50))
        self.text("Next", 14, 15, 15, DIM)
        for i, u in enumerate(self.b.order(9)):
            r = pygame.Rect(62 + i * 52, 5, 46, 40)
            pygame.draw.rect(self.s, (34, 48, 84) if u.side == "squad" else (84, 34, 34), r)
            pygame.draw.rect(self.s, GOLD if i == 0 and u is self.b.active else (70, 78, 100), r, 2)
            im = art.portrait(u.portrait, (40, 36)) if u.portrait else art.sprite(u.art, u.job, "down", (40, 36))
            self.s.blit(im, (r.centerx - im.get_width() // 2, r.bottom - 2 - im.get_height()))
        if self.b.ambush:
            for i, u in enumerate(self.b.side("squad")):
                r = pygame.Rect(590 + i * 52, 5, 46, 40)
                gone = u.id in self.gone
                pygame.draw.rect(self.s, (226, 222, 210) if gone else (34, 48, 84), r)
                if gone:
                    pygame.draw.rect(self.s, (8, 8, 12), (r.x + 5, r.centery - 5, r.w - 10, 10))
                else:
                    im = art.portrait(u.portrait, (40, 36))
                    self.s.blit(im, (r.centerx - im.get_width() // 2, r.bottom - 2 - im.get_height()))
                pygame.draw.rect(self.s, GOLD, r, 1)
            return
        self.text("Mast", 548, 15, 15, DIM)
        n = self.b.max_copper
        for i in range(n):
            pygame.draw.rect(self.s, (206, 126, 66) if i < self.shown_copper else (44, 42, 46), (590 + i * 16, 14, 12, 22))

    def button(self, r, act, on=True, lit=False):
        pygame.draw.rect(self.s, (44, 62, 108) if lit else (24, 34, 62) if on else (18, 22, 34), r)
        hot = on and r.collidepoint(pygame.mouse.get_pos())
        pygame.draw.rect(self.s, GOLD if hot or lit else EDGE, r, 1)
        if on:
            self.buttons.append((r, act))

    def draw_panel(self):
        b, u = self.b, self.b.active
        self.frame(PANEL)
        x0, wide = PANEL.x + 22, PANEL.w - 44
        if not u or u.side != "squad":
            self.text(("He's moving" if b.ambush else "The scavengers are moving") if u else "", x0, 24, 20, DIM)
            self.draw_look(x0, 80, wide)
            return
        self.draw_person(u, x0, 18)
        y = 196
        yours = self.mode in ("act", "aim")
        for i, sk in enumerate(u.skills):
            r = pygame.Rect(x0, y, wide, 50)
            ready = b.ready(u, sk)
            use = yours and not b.acted and ready
            self.button(r, lambda sk=sk: self.choose(sk), use, sk is self.skill)
            self.text(f"{i + 1}", r.x + 10, r.y + 14, 17, GOLD if use else DIM)
            self.text(sk.name, r.x + 34, r.y + 5, 17, PALE if use else DIM, True)
            self.text(sk.text, r.x + 34, r.y + 28, 13, DIM)
            if sk.id in u.crossed and not b.saved:
                pygame.draw.rect(self.s, (226, 222, 210), (r.x + 30, r.y + 6, r.w - 42, 19))
                pygame.draw.rect(self.s, (8, 8, 12), (r.x + 32, r.y + 8, r.w - 46, 15))
                pygame.draw.rect(self.s, (8, 8, 12), (r.x + 32, r.y + 28, r.w - 46, 18))
            elif sk.id in u.cooldowns:
                n = u.cooldowns[sk.id]
                self.text(f"{n} turn{'s' if n > 1 else ''}", r.right - 62, r.y + 7, 14, GOLD)
            y += 55
        half = (wide - 10) // 2
        can_undo = yours and b.moved and not b.acted
        self.button(pygame.Rect(x0, y + 4, half, 36), self.undo, can_undo)
        self.text("U   Take back the move", x0 + 12, y + 12, 15, PALE if can_undo else DIM)
        r = pygame.Rect(x0 + half + 10, y + 4, half, 36)
        self.button(r, lambda: setattr(self, "mode", "facing"), yours, self.mode == "facing")
        self.text("Space   End the turn", r.x + 12, y + 12, 15, PALE if yours else DIM)
        tip = {"act": "Click a blue tile to walk there, or pick a skill." if not b.moved else "Pick a skill, or end the turn.",
               "aim": "Click a target. Right-click to go back.",
               "facing": "Which way should they face? Arrow keys, or click a tile."}.get(self.mode, "")
        if b.ambush and self.mode == "act" and u.skills is b.last_stand and not b.saved:
            tip = "You won't get out of this. Pick what does."
        self.text(tip, x0, y + 50, 15, GOLD)
        self.draw_look(x0, y + 82, wide)

    def draw_person(self, u, x, y):
        box = pygame.Rect(x, y, 150, 160)
        pygame.draw.rect(self.s, (28, 38, 66), box)
        im = art.portrait(u.portrait, (146, 156))
        if im:
            self.s.blit(im, (box.centerx - im.get_width() // 2, box.bottom - 2 - im.get_height()))
        pygame.draw.rect(self.s, GOLD, box, 1)
        tx = x + 168
        self.text(u.name, tx, y, 27, PALE, True)
        self.text(u.job, tx, y + 34, 17, GOLD)
        self.bar(pygame.Rect(tx, y + 64, 200, 14), self.hp[u.id] / u.max_hp, GREEN)
        self.text(f"{self.hp[u.id]} of {u.max_hp} health", tx, y + 82, 15)
        self.text(f"Attack {u.atk}    Moves {self.b.walk_range(u)}", tx, y + 104, 15, DIM)
        self.text(self.state(u), tx, y + 126, 15, BLUE)

    def state(self, u):
        out = [n for k, n in (("braced", "Braced"), ("marked", "Marked"), ("pinned", "Pinned"), ("soaked", "Soaked"),
                              ("challenged", "Challenged")) if k in u.status]
        return ", ".join(out + ([f"Ward {u.ward}"] if u.ward else []))

    def draw_look(self, x, y, wide):
        """Whatever the mouse is over, with what a hit would do."""
        b, p = self.b, self.hover
        if not p or not b.inside(p):
            return
        o, t = b.at(p), b.tile(p)
        if self.mode == "aim" and o and p in b.targets(b.active, self.skill):
            sk = self.skill
            if sk.target == "foe" and sk.kind not in ("challenge", "mark"):
                n, why = b.damage(b.active, sk, o)
                left = max(0, o.hp - max(0, n - o.ward))
                w = self.text(f"{n} damage", x, y, 22, RED, True)
                self.text(f"   {o.name}: {o.hp} to {left}" + (", down" if not left else ""), x + w, y + 4, 17)
                why = ", ".join(why)
                self.text(why[:1].upper() + why[1:], x, y + 32, 15, GOLD)
                return
            if sk.kind == "heal":
                self.text(f"Heals {min(o.max_hp - o.hp, round(b.active.atk * sk.power))}", x, y, 22, GREEN, True)
                return
        if o:
            self.text(f"{o.name}, {o.job}", x, y, 18, BLUE if o.side == "squad" else RED, True)
            if o.untouchable:
                self.text("You can't find anything to aim at.", x, y + 26, 15)
                return
            self.text(f"{o.hp} of {o.max_hp} health, attack {o.atk}, moves {b.walk_range(o)}", x, y + 26, 15)
            self.text(self.state(o), x, y + 48, 15, GOLD)
        else:
            name = {"grass": "Grass", "dirt": "Old road", "stone": "Ford", "water": "Stream: slow going", "mast": "The relay mast"}.get(
                t.kind, "Cover: shots from the far side do 40% less")
            self.text(f"{name}", x, y, 17)
            self.text(f"Height {t.h}", x, y + 25, 15, DIM)

    def draw_talk(self):
        self.shade(pygame.Rect(0, 0, W, H), (4, 6, 14), 120)
        who, words = self.lines[min(self.line, len(self.lines) - 1)]
        r = pygame.Rect(130, 500, W - 260, 176)
        im = art.portrait(who, (300, 330))
        if im:
            self.s.blit(im, (r.x + 30, r.bottom - 4 - im.get_height()))
        words_x = r.x + 356
        self.frame(pygame.Rect(words_x - 22, r.y, r.right - words_x + 22, r.h))
        self.text({"redactor": "???", "radio": "The radio"}.get(who, who.capitalize()), words_x, r.y + 16, 22, GOLD, True)
        self.wrap(words, words_x, r.y + 52, r.right - words_x - 24, 20)
        self.text("Click to go on", r.right - 118, r.bottom - 28, 14, DIM)

    def draw_over(self):
        self.shade(pygame.Rect(0, 0, W, H), (4, 6, 14), 150)
        r = pygame.Rect(W // 2 - 260, 270, 520, 160)
        self.frame(r)
        title = "There's nobody left on the hill" if self.b.result == "ambush" else ENDINGS[self.b.result][0]
        self.text(title, W // 2, r.y + 24, 28, GOLD, True, True)
        if self.b.result == "ambush":
            self.text(last_words(self.b), W // 2, r.y + 62, 16, PALE, False, True)
        again = pygame.Rect(W // 2 - 110, r.y + 92, 220, 40)
        self.buttons = []
        self.button(again, self.restart)
        self.text("R   Play it again", W // 2, again.y + 9, 17, PALE, False, True)
