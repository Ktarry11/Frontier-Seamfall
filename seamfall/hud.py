"""The frames, cards and menus that sit on top of the map."""
import bisect
import math

import pygame

from . import art, classes, names, settings
from .rules import WEATHER
from .scenario import FACES, LOOKS_LIKE, SPEAKERS, last_words
from .party import EVERY
from . import terrain
from .skills import PASSIVES, facts, needs_words

W, H = 1280, 720
NAVY, EDGE, GOLD, PALE, DIM = (13, 20, 38), (40, 56, 98), (226, 186, 98), (240, 236, 222), (164, 172, 196)
RED, GREEN, BLUE, INK = (226, 92, 78), (120, 204, 120), (104, 166, 242), (8, 8, 12)
PAPER = (226, 222, 210)

LINE = pygame.Rect(12, 40, 96, 520)             # turn order
MENU = pygame.Rect(120, 306, 212, 256)          # what you can do
CARD_L = pygame.Rect(12, 572, 440, 138)         # whoever's turn it is
CARD_R = pygame.Rect(828, 572, 440, 138)        # whoever you're looking at
MIDDLE = pygame.Rect(460, 590, 360, 120)        # what'll happen
BANNER = pygame.Rect(428, 8, 744, 40)
GUEST = (96, 222, 196)
STATES = (("braced", "Braced", BLUE), ("marked", "Marked", GOLD), ("pinned", "Can't move", RED), ("soaked", "Slowed", BLUE),
          ("challenged", "Challenged", RED), ("poison", "Poisoned", GREEN), ("disarmed", "Can't attack", RED), ("blessed", "Blessed", GOLD),
          ("focused", "Focused", BLUE), ("guarded", "Protected", BLUE), ("hidden", "Hidden", DIM),
          ("saver", "Hugo has you", GOLD), ("oath", "Oath", GOLD))

WHY = {"from behind": "Back attack", "from the side": "Side attack", "uphill": "Low ground", "in cover": "Target in cover",
       "under half health": "Target below 50% health", "in water": "Target in water", "marked": "Target marked", "alone": "Fighting alone", "song": "Nightingale", "storm": "Weather bonus", "good luck": "Good luck", "bad luck": "Bad luck", "even": "Even luck", "fresh": "Target at full health", "scale": "Area bonus", "rain": "Rain", "oath": "Oath bonus", "tide": "Water bonus", "steam": "Steam vent", "the fall": "Fell", "tall grass": "Target in tall grass", "crystal ground": "Crystal ground", "sidestep": "Sidestep", "home ground": "Home ground", "their home ground": "Target on home ground", "bond": "Bond bonus", "momentum": "Momentum", "steady": "Steady", "burden": "Burden", "in trouble": "Target in trouble", "same enemy": "Same enemy", "coached": "Coached", "foreseen": "Foreseen", "covered": "Covered", "from below": "From below", "thorns": "Thorns", "holding back": "Holding back", "pack": "Pack bonus", "trapped": "Trapped bonus"}


class Hud:
    # ---- drawing tools
    def text(self, t, x, y, size=16, col=PALE, bold=False, mid=False, right=False):
        k = (t, size, col, bold)
        if k not in self.words:
            if len(self.words) > 600:
                self.words.clear()
            self.words[k] = art.font(size, bold).render(t, True, col)
        im = self.words[k]
        self.s.blit(im, (x - im.get_width() // 2 if mid else x - im.get_width() if right else x, y))
        return im.get_width()

    def outlined(self, t, x, y, size, col):
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (1, 1), (-1, -1)):
            self.text(t, x + dx, y + dy, size, INK, True, True)
        self.text(t, x, y, size, col, True, True)

    def wrap(self, t, x, y, width, size=15, col=PALE, letters=None):
        """Words over several lines. With "letters", only that many show, but they're already where they'll end up."""
        f, lines = art.font(size, False), [""]
        for word in t.split():
            if f.size(lines[-1] + word)[0] > width:
                lines.append("")
            lines[-1] += word + " "
        for line in lines:
            if letters is None or letters >= len(line):
                self.text(line, x, y, size, col)
            elif letters > 0:
                old = self.s.get_clip()
                self.s.set_clip(pygame.Rect(x, y - 4, f.size(line[:letters])[0], f.get_linesize() + 8).clip(old))
                self.text(line, x, y, size, col)
                self.s.set_clip(old)
            letters = None if letters is None else letters - len(line)
            y += f.get_linesize()
        return y

    # ---- words that type themselves
    typing = None                       # [which line, when it started, when each letter shows]

    def line_key(self):
        return id(self.lines), self.line

    def typed(self, words):
        """How many letters to show by now. It stops for breath at commas, and for longer at the end of a sentence."""
        if not settings.now["text"]:
            return len(words)
        if not self.typing or self.typing[0] != self.line_key():
            at, when = 0.0, []
            for a, b in zip(words, words[1:] + " "):
                when.append(at)
                at += 1 / 46 + (.24 if a in ".!?" and b == " " else .1 if a in ",;:" and b == " " else 0)
            self.typing = [self.line_key(), self.t, when]
        past = (self.t - self.typing[1]) * (2.2 if settings.now["text"] == 2 else 1)
        return bisect.bisect_right(self.typing[2], past)

    def hurry(self):
        """Show the rest of the line at once. Gives back whether there was any more to show."""
        if not settings.now["text"] or not self.typing or self.typing[0] != self.line_key() or not self.typing[2]:
            return False
        pace = 2.2 if settings.now["text"] == 2 else 1
        if (self.t - self.typing[1]) * pace >= self.typing[2][-1]:
            return False
        self.typing[1] = self.t - self.typing[2][-1] - 1
        return True

    def shade(self, r, col, alpha):
        k = (r.size, col, alpha)
        if k not in self.shades:
            im = pygame.Surface(r.size)
            im.fill(col)
            im.set_alpha(alpha)
            self.shades[k] = im
        self.s.blit(self.shades[k], r)

    def frame(self, r, edge=14, corners=False, solid=True):
        """Frontier's gold frame. Anything under it can't be clicked through."""
        self.s.blit(art.frame("button", r.size, edge, 30), r)
        if corners:
            w, h = 62, 58
            for fx, fy, x, y in ((0, 0, r.x - 5, r.y - 5), (1, 0, r.right - w + 5, r.y - 5)):
                self.s.blit(art.piece("corner", (w, h), (bool(fx), bool(fy))), (x, y))
        if solid:
            self.blocks.append(pygame.Rect(r))

    def bar(self, r, part, col, after=None):
        """Health. With after, the bit that's about to go (or come back) blinks."""
        pygame.draw.rect(self.s, INK, r)
        inner = r.inflate(-4, -4)
        fill = lambda p: pygame.Rect(inner.x, inner.y, round(inner.w * max(0, min(1, p))), inner.h)
        pygame.draw.rect(self.s, col, fill(part))
        if after is not None:
            a, b = fill(min(part, after)), fill(max(part, after))
            bit = pygame.Rect(a.right, inner.y, b.right - a.right, inner.h)
            hot = (255, 236, 200) if after < part else (200, 255, 200)
            pygame.draw.rect(self.s, hot if self.t % .7 < .42 else tuple(c // 2 for c in col), bit)
        pygame.draw.line(self.s, (255, 255, 255), inner.topleft, (fill(part).right - 1, inner.y)) if part > .02 else None
        pygame.draw.rect(self.s, (120, 94, 48), r, 1)

    def button(self, r, act, on=True, lit=False, size=16, words="", key="", icon=None):
        hot = on and r.collidepoint(self.mouse)
        self.frame(r, 10)
        if lit or hot:
            self.shade(r.inflate(-10, -10), (120, 160, 240) if lit else (255, 255, 255), 70 if lit else 26)
        if not on:
            self.shade(r.inflate(-4, -4), INK, 130)
        y = r.centery - art.font(size, True).get_height() // 2
        if key:
            self.text(key, r.x + 14, y, size, GOLD if on else DIM, True)
            if icon:
                self.s.blit(icon, (r.x + 32, r.centery - icon.get_height() // 2))
            self.text(words, r.x + (66 if icon else 34), y, size, PALE if on else DIM, True)
        else:
            self.text(words, r.centerx, y, size, PALE if on else DIM, True, True)
        if on:
            self.buttons.append((r, act))
        return hot

    def face(self, u, r, blank=False):
        pygame.draw.rect(self.s, PAPER if blank else (30, 46, 90) if u.side == "squad" else (92, 34, 32), r)
        if blank:
            pygame.draw.rect(self.s, INK, (r.x + 4, r.centery - 5, r.w - 8, 10))
        else:
            self.s.blit(art.face(u, r.size), r)

    # ---- the pieces
    def draw_hud(self):
        self.draw_banner()
        self.draw_line()
        u = self.b.active
        if u:
            self.draw_card(u, CARD_L)
        if u and u.yours:
            self.draw_menu(u)
        other = self.looking_at()
        if other and other is not u:
            self.draw_card(other, CARD_R, right=True)
        self.draw_middle()
        self.draw_corner()
        if self.b.crossed or self.b.book:
            self.draw_book()

    def draw_place(self):
        """Before the fight: who's coming, and where they stand."""
        b = self.b
        self.draw_banner()
        self.draw_corner()
        here = self.placed()
        r = pygame.Rect(10, 14, 316, 96 + 66 * len(self.placed() + self.bench))
        self.frame(r, 16, corners=True)
        self.text("Place Your Squad", r.x + 24, r.y + 16, 20, GOLD, True)
        self.text(f"{len(here)} of {min(b.most, len(b.side('squad')))}", r.right - 24, r.y + 20, 16, PALE, True, False, True)
        self.text("Click somebody, then a tile. Right-click to leave them out.", r.x + 24, r.y + 46, 10, DIM)
        for i, u in enumerate([u for u in b.side("squad") if u.yours]):
            row = pygame.Rect(r.x + 16, r.y + 68 + i * 66, r.w - 32, 60)
            out = u in self.bench
            self.button(row, lambda u=u: self.hold(u), True, u is self.held_one, words=f"Place {u.name}", size=1)
            box = pygame.Rect(row.x + 8, row.y + 6, 48, 48)
            self.face(u, box)
            self.text(u.name, box.right + 10, row.y + 7, 17, DIM if out else PALE, True)
            self.text(u.job, box.right + 10, row.y + 31, 13, GOLD)
            self.text("Sitting out" if out else f"Height {b.tile(u.pos).h}", row.right - 14, row.y + 8, 12, RED if out else DIM, False, False, True)
            self.text(terrain.name(u.home) if u.home else "", row.right - 14, row.y + 32, 11, GREEN if u.home and not out and b.at_home(u) else DIM, False, False, True)
        m = MIDDLE
        self.frame(m, 14)
        if b.hidden:
            self.text("Ambush!", m.centerx, m.y + 10, 22, RED, True, True)
            self.text("You can't see where the enemies are.", m.centerx, m.y + 40, 14, PALE, False, True)
        elif self.hover:
            t = b.tile(self.hover)
            name, what = terrain.GROUND.get(t.kind, ("Cover", "40% less ranged damage behind it."))
            self.text(f"{name}   Height {t.h}", m.centerx, m.y + 12, 16, GOLD, True, True)
            self.text(what, m.centerx, m.y + 38, 12, PALE, False, True)
        else:
            self.text("Put the mouse on an enemy to see its reach.", m.centerx, m.y + 24, 14, PALE, False, True)
        self.button(pygame.Rect(m.centerx - 100, m.bottom - 54, 200, 42), self.begin, True, True, 17, "Start Battle")
        other = self.looking_at()
        if other:
            self.draw_card(other, CARD_R, right=True)

    def draw_corner(self):
        """Buttons for the view and the menu."""
        for i, (words, act, lit) in enumerate((("Map  T", self.flip_view, self.flat), ("Fast  F", self.flip_fast, self.fast or self.held), ("Back  B", self.rewind, False),
                                               ("Menu", self.open_menu, False))):
            self.button(pygame.Rect(1184, 8 + i * 36, 86, 32), act, act != self.rewind or self.can_rewind, lit, 13, words)
        for x, by, words in ((1184, -1, "< Q"), (1229, 1, "R >")):
            self.button(pygame.Rect(x, 152, 41, 32), lambda by=by: self.turn(by), True, False, 13, words)
        self.button(pygame.Rect(1184, 188, 86, 32), self.closer, True, self.zoom > 1, 13, "Zoom  Z")

    def draw_banner(self):
        b = self.b
        self.frame(BANNER, 12)
        if b.ambush:
            self.text("The Copper Hill, tonight", BANNER.x + 22, 17, 17, GOLD, True)
            for i, u in enumerate(b.side("squad")):
                r = pygame.Rect(BANNER.right - 158 + i * 48, 11, 42, 34)
                self.face(u, r, u.id in self.gone)
                pygame.draw.rect(self.s, GOLD, r, 1)
            return
        w = self.text(self.fight.name, BANNER.x + 22, 17, 17, GOLD, True)
        self.text(self.fight.betrayal[3] if self.b.turned else self.fight.goal, BANNER.x + 38 + w, 19, 15)
        if b.weather:
            name, what = WEATHER[b.weather]
            r = pygame.Rect(BANNER.x, BANNER.bottom + 2, 34 + art.font(13, True).size(name + what)[0], 26)
            self.frame(r, 8)
            n = self.text(name, r.x + 12, r.y + 5, 13, BLUE, True)
            self.text(what, r.x + 20 + n, r.y + 5, 13)
        for i in range(b.max_copper):
            r = pygame.Rect(BANNER.right - 24 - (b.max_copper - i) * 18, 18, 14, 20)
            pygame.draw.rect(self.s, INK, r)
            pygame.draw.rect(self.s, (222, 138, 72) if i < self.shown_copper else (50, 48, 56), r.inflate(-4, -4))

    def draw_line(self):
        """Who goes next, top to bottom. It moves as you think about what to do."""
        b, u = self.b, self.b.active
        self.text("Turn order", LINE.centerx, 14, 14, GOLD, True, True)
        mine = u and u.yours and self.mode in ("act", "aim", "facing")
        moved = b.moved or b.walked or (self.mode == "act" and self.hover in self.reach)
        acted = b.acted or self.mode == "aim"
        y, seen = LINE.y, 0
        for i, o in enumerate(b.order(9, b.turn_cost(moved, acted) if mine else 100)):
            r = pygame.Rect(LINE.x, y, LINE.w, 68 if i == 0 else 52)
            y = r.bottom + 4
            self.blocks.append(r)
            self.face(o, r)
            again = mine and o is u and i and not seen
            seen += bool(again)
            hot = r.collidepoint(self.mouse)
            if hot:
                self.point = o
                self.buttons.append((r, lambda o=o: self.look_at(o.pos)))
            edge = GOLD if i == 0 and o is u or again else BLUE if o.side == "squad" else RED
            pygame.draw.rect(self.s, INK, r, 4)
            pygame.draw.rect(self.s, edge, r, 3 if i == 0 or again or hot or o is self.looking_at() else 1)
            pygame.draw.rect(self.s, edge, (r.x, r.y, 5, r.h))
            if again:
                tag = pygame.Rect(r.x + 5, r.bottom - 17, r.w - 8, 15)
                self.shade(tag, INK, 190)
                self.text("Next turn", tag.centerx, tag.y - 1, 12, GOLD, True, True)

    def draw_card(self, u, r, right=False):
        b = self.b
        self.frame(r, 16, corners=True)
        self.buttons.append((pygame.Rect(r), lambda: self.open_sheet(u)))
        box = pygame.Rect(r.right - 132 if right else r.x + 12, r.y - 2, 122, 116)
        self.face(u, pygame.Rect(box.x + 10, box.y + 9, 96, 98))
        self.s.blit(art.piece("portrait_frame", (box.w, box.h)), box)
        x, wide = (r.x + 30 if right else box.right + 14), r.w - 132 - 62
        team = BLUE if u.side == "squad" else RED
        w = self.text(u.name, x, r.y + 14, 23, PALE, True)
        self.text(u.job, x + w + 10, r.y + 23, 15, GOLD)
        if u.untouchable:
            self.text("Immune to damage", x, r.y + 54, 15, DIM)
            return
        after = None
        if self.guess and self.guess[0] is u:
            after = self.guess[1] / u.max_hp
        self.bar(pygame.Rect(x, r.y + 49, wide, 18), self.hp[u.id] / u.max_hp, GREEN if u.side == "squad" else RED, after)
        self.text(f"{self.hp[u.id]} / {u.max_hp}", x, r.y + 69, 16, PALE, True)
        stats = f"Attack {u.atk}   Move {b.walk_range(u)}" + (f"   Height {b.tile(u.pos).h}" if b.inside(u.pos) else "")
        self.text(stats, x + wide, r.y + 71, 13, DIM, False, False, True)
        cx = x
        chips = [(f"Oath +{8 * u.status[k]}%" if k == "oath" else n, c) for k, n, c in STATES if k in u.status] + ([(f"Shield {u.ward}", BLUE)] if u.ward else []) + ([("Home ground", GREEN)] if b.at_home(u) else []) + ([(f"Stored {u.status['stored']}", GOLD)] if u.status.get("stored") else [])
        for n, c in chips:
            chip = pygame.Rect(cx, r.y + 96, art.font(13, True).size(n)[0] + 14, 20)
            pygame.draw.rect(self.s, INK, chip)
            pygame.draw.rect(self.s, c, chip, 1)
            self.text(n, chip.x + 7, chip.y + 1, 13, c, True)
            cx = chip.right + 6
        if not chips and u is b.active:
            self.text("Enemy turn" if u.side == "foe" else "Guest" if u.guest else "Your turn", x, r.y + 96, 14, team)

    def entries(self, u):
        """What's in the menu. With a lot of skills, each class gets its own list. A string is one of those lists."""
        ids = {i for _, some in u.sets for i in some}
        if len(u.skills) <= 8 or not ids & {s.id for s in u.skills}:
            return list(u.skills)
        if self.group:
            some = next((some for job, some in u.sets if job == self.group), ())
            return [s for s in u.skills if s.id in some]
        loose = [s for s in u.skills if s.id not in ids]
        return [*loose[:1], *(job for job, some in u.sets if some), *loose[1:]]

    def open_group(self, job):
        self.group = None if self.group == job else job
        if self.mode == "aim":
            self.back()

    def draw_menu(self, u):
        b, yours = self.b, self.mode in ("act", "aim")
        self.told = None
        rows = self.entries(u)
        y = MENU.bottom - 39 * (len(rows) + (1 if self.group else 2))
        for i, sk in enumerate(rows):
            r = pygame.Rect(MENU.x, y, MENU.w, 36)
            y += 39
            key = str(i + 1) if i < 9 else ""
            if isinstance(sk, str):
                n = sum(1 for s in u.skills if any(job == sk and s.id in some for job, some in u.sets))
                self.button(r, lambda sk=sk: self.open_group(sk), yours and not b.acted, False, 15, sk, key)
                self.text(f"{n} >", r.right - 16, r.y + 8, 15, GOLD, True, False, True)
                continue
            gone = sk.id in u.crossed and not b.saved
            use = yours and not b.acted and b.ready(u, sk)
            if gone:
                self.frame(r, 10)
                pygame.draw.rect(self.s, PAPER, (r.x + 10, r.y + 8, r.w - 20, 20))
                pygame.draw.rect(self.s, INK, (r.x + 12, r.y + 10, r.w - 24, 16))
                continue
            if self.button(r, lambda sk=sk: self.choose(sk), use, sk is self.skill, 15, sk.name, key or " ", art.skill_icon(sk, 28, use)) or r.collidepoint(self.mouse):
                self.told = sk
            if sk.id in u.cooldowns:
                self.text(f"{u.cooldowns[sk.id]}", r.right - 16, r.y + 7, 16, GOLD, True, False, True)
            elif self.group:
                self.pattern(sk, r.right - 12, r.y + 7, 4)
        if self.group:
            self.button(pygame.Rect(MENU.x, y, MENU.w, 36), lambda: self.open_group(self.group), yours, False, 15, "Back")
            return
        self.button(pygame.Rect(MENU.x, y, MENU.w, 36), self.undo, yours and b.moved and not b.acted, False, 15, "Undo Move", "U")
        self.button(pygame.Rect(MENU.x, y + 39, MENU.w, 36), self.start_facing, yours, self.mode == "facing", 15, "End Turn", "E")

    def facts(self, sk, u, x, y, size=13, col=BLUE, room=0):
        """Range 1, Potency 100, Damage 16, Cooldown 2. Where it's tight, the damage is enough without the potency."""
        words = facts(sk, u)
        if room and sum(art.font(size, True).size(w)[0] + 14 for w in words) > room:
            words = [w for w in words if not w.startswith("Potency")]
        for words in words:
            x += self.text(words, x, y, size, col, True) + 14

    def pattern(self, sk, right, y, size=5):
        """A small picture of the tiles a skill covers: red to attack, green to heal. Aimed ones point up, from you."""
        if not sk.area:
            return
        from .rules import AIMED, pattern
        aimed = sk.shape in AIMED
        cells = [(a, -b) for a, b in pattern(sk)] if aimed else pattern(sk)
        col = (110, 220, 130) if sk.kind == "healarea" else (110, 180, 240) if sk.kind == "flood" else (236, 92, 78)
        every = [*cells, (0, 0)]
        wide, top, low = max(abs(a) for a, _ in every), min(b for _, b in every), max(b for _, b in every)
        size = min(size, 30 // (low - top + 1))
        x0, y0 = right - (wide * 2 + 1) * size, y
        for a, b in every:
            hit = (a, b) in cells
            box = pygame.Rect(x0 + (a + wide) * size, y0 + (b - top) * size, size - 1, size - 1)
            pygame.draw.rect(self.s, col if hit else PALE, box)
        if not aimed and sk.target == "self":
            pygame.draw.rect(self.s, PALE, (x0 + wide * size, y0 - top * size, size - 1, size - 1))

    def draw_middle(self):
        """What the skill does, what the hit will do, or what's under the mouse."""
        b, u, r = self.b, self.b.active, MIDDLE
        self.frame(r, 14)
        x, wide = r.x + 20, r.w - 40
        o = b.at(self.hover) if self.hover else None
        sk = self.skill
        if self.mode == "aim" and sk.target == "tile" and self.hover in self.aims and sk.power:
            self.text(sk.name, r.centerx, r.y + 9, 15, GOLD, True, True)
            if sk.kind == "healarea":
                for i, (o, n, _) in enumerate(self.hits[:3]):
                    w = self.text(f"+{n}", x, r.y + 32 + i * 25, 20, GREEN, True)
                    self.text(f"{o.name}, {o.hp} to {o.hp + n}", x + w + 12, r.y + 35 + i * 25, 16)
                if not self.hits:
                    self.text("No allies there", r.centerx, r.y + 50, 16, DIM, False, True)
                return
            for i, (o, n, _) in enumerate(self.hits[:3]):
                left = max(0, o.hp - max(0, n - o.ward))
                w = self.text(f"{n}", x, r.y + 32 + i * 25, 20, RED, True)
                self.text(f"{o.name}, {o.hp} to {left}" + ("" if left else ", defeated"), x + w + 12, r.y + 35 + i * 25, 16)
            if not self.hits:
                self.text("No targets", r.centerx, r.y + 50, 16, DIM, False, True)
            return
        if self.mode == "aim" and o and self.hover in self.aims and sk.target != "tile":
            self.text(sk.name, r.centerx, r.y + 9, 15, GOLD, True, True)
            if sk.kind == "tame":
                self.text(f"{round(b.chance(u, o) * 100)}% chance", r.centerx, r.y + 34, 22, GREEN, True, True)
                self.text("The weaker it is, the better your chance.", r.centerx, r.y + 64, 14, PALE, False, True)
                self.text("It stays with you if you win.", r.centerx, r.y + 84, 14, PALE, False, True)
            elif sk.kind in ("heal", "cleanse") or sk.target == "foe" and sk.kind not in ("challenge", "mark"):
                n, why = (self.guess[2], self.guess[3]) if self.guess else (0, [])
                self.outlined(f"{n}", r.x + 72, r.y + 38, 38, RED if sk.target == "foe" else GREEN)
                self.text("damage" if sk.target == "foe" else "healing", r.x + 72, r.y + 84, 13, DIM, False, True)
                left = self.guess[1] if self.guess else o.hp
                self.text(f"{o.hp} to {left}" if left else f"{o.hp} to 0, defeated", x + 118, r.y + 34, 18, PALE, True)
                for i, w in enumerate(why[:3]):
                    self.text(WHY.get(w, w[0].upper() + w[1:]), x + 118, r.y + 58 + i * 17, 14, GOLD)
            else:
                self.facts(sk, u, x, r.y + 34, room=wide + 14)
                self.wrap(sk.text, x, r.y + 56, wide, 15)
            return
        if self.mode == "aim" or self.told:
            sk = self.told or sk
            self.text(sk.name, x, r.y + 9, 17, GOLD, True)
            self.pattern(sk, r.right - 18, r.y + 12, 6)
            self.facts(sk, u, x, r.y + 33, room=wide + 14)
            self.wrap(sk.text, x, r.y + 51, wide, 14)
            n = u.cooldowns.get(sk.id, 0)
            if sk.needs and u.weapon and u.weapon not in sk.needs:
                self.text(needs_words(sk), x, r.bottom - 27, 13, RED, True)
                return
            self.text(f"Ready in {n} turn{'s' if n > 1 else ''}" if n else "Choose a target. Right-click to cancel." if self.mode == "aim" else "",
                      x, r.bottom - 27, 12, DIM)
            return
        tip = ""
        if u and u.guest:
            tip = f"{u.name}'s turn. Guests move by themselves."
        elif u and u.side == "squad":
            tip = {"act": "Move or use a skill" if not b.moved and not b.acted else "Use a skill or end turn" if not b.acted
                   else "Move or end turn", "facing": "Choose a direction to face"}.get(self.mode, "")
            if b.ambush and u.skills is b.last_stand and not b.saved:
                tip = "You can't win. Save one thing."
        elif u:
            tip = "Enemy turn"
        self.text(tip, r.centerx, r.y + 14, 16, GOLD, True, True)
        if self.hover:
            t = b.tile(self.hover)
            name, what = terrain.GROUND.get(t.kind, ("Relay mast", "") if t.kind == "mast" else ("Cover", "40% less ranged damage behind it."))
            if t.kind == "vent" and b.vents:
                n = max(1, math.ceil((b.steam - b.turns) / max(1, sum(1 for o in b.units if o.up))))
                what = f"Erupts in {n} round{'s' if n > 1 else ''}. Hurts anyone on it or next to it."
            if u and u.side == "squad" and t.kind == u.home:
                what = f"{u.name}'s home ground: 15% more damage, 15% less taken."
            name = f"{name}   Height {t.h}"
            if self.hover in b.cracked:
                what = "Cracked. It falls before the next round is over. Anyone on it loses 40% health."
            body = next((x for x in b.bodies if x[1] == self.hover), None)
            if self.hover in b.chests:
                name = "Chest. Move here to open it."
            elif body:
                n = max(1, math.ceil((body[2] - b.turns) / body[3]))
                name = f"Turns into a chest in {n} turn{'s' if n > 1 else ''}"
            self.text(name, r.centerx, r.y + 48, 15, PALE, False, True)
            self.wrap(what, r.x + 24, r.y + 70, r.w - 40, 14, GREEN if u and t.kind == u.home else DIM)

    def draw_book(self):
        """The page he's working his way down, while you're busy."""
        b, now = self.b, self.t - getattr(self, "struck", -9)
        names_ = [*b.crossed, *b.book]
        first = max(0, min(len(b.crossed) - 3, len(names_) - 7))
        rows = names_[first:first + 7]
        r = pygame.Rect(W - 246, 226, 226, 46 + 27 * len(rows))
        page = pygame.Surface(r.size, pygame.SRCALPHA)
        page.fill((233, 226, 206, 236))
        self.s.blit(page, r)
        pygame.draw.rect(self.s, (120, 104, 80), r, 2)
        self.text("People who know you", r.x + 14, r.y + 10, 15, (110, 96, 78), True)
        for i, who in enumerate(rows, first):
            y, done = r.y + 38 + (i - first) * 27, i < len(b.crossed)
            size = next((z for z in (17, 15, 13, 11) if art.font(z, False).size(who)[0] < r.w - 30), 11)
            w = self.text(who, r.x + 14, y, size, (130, 120, 108) if done else (20, 18, 22))
            if done:
                k = min(1, now / .5) if i == len(b.crossed) - 1 else 1
                pygame.draw.line(self.s, (20, 18, 22), (r.x + 9, y + 12), (r.x + 9 + (w + 10) * k, y + 10), 5)

    def draw_talk(self):
        self.shade(pygame.Rect(0, 0, W, H), (4, 6, 14), 30 if getattr(self, "stage", None) and self.stage.full else 120)
        who, words, *more = self.lines[min(self.line, len(self.lines) - 1)]
        r = pygame.Rect(170, 520, W - 340, 172)
        self.frame(r, 18, corners=True)
        im = art.portrait(art.face_for(FACES.get(who, who), words), (320, 330))
        x = r.x + 44
        if im is None and who in LOOKS_LIKE:
            im = art.sprite(*LOOKS_LIKE[who], "down", (310, 300))
        if im is None and (u := next((u for u in (self.b.units if getattr(self, "b", None) else ()) if u.id == who), None)):
            im = art.sprite(u.art, u.job, "down", (310, 300))
        words = names.fill(words)
        letters = self.typed(words)
        done = letters >= len(words)
        if im:
            bob = 0 if done else round(abs(math.sin(self.t * 11)) * 3)      # they move a bit while they talk
            self.s.set_clip(pygame.Rect(0, 0, W, r.bottom - 12))
            self.s.blit(im, (r.x + 24, r.bottom - 12 - im.get_height() + bob))
            self.s.set_clip(None)
            x = r.x + 360
        name = next((u.name for u in (self.b.units if getattr(self, "b", None) else ()) if u.id == who), who.capitalize())
        self.text(SPEAKERS.get(who, names.you if who == "joss" else name), x, r.y + 22, 23, GOLD, True)
        wide = r.right - x - 40
        size = next((z for z in (20, 18, 16) if art.font(z, False).size(words)[0] < wide * (3 if z == 20 else 3.6)), 16)
        y = self.wrap(words, x, r.y + 56, wide, size, letters=letters)
        if not done:
            return
        if more:
            self.text(more[0], x, y + 4, 17, BLUE, True)
        self.text("Click to continue", r.right - 54, r.bottom - 34, 13, DIM, False, False, True)
        ax, ay = r.right - 38, r.bottom - 30 + round(abs(math.sin(self.t * 4)) * 4)
        pygame.draw.polygon(self.s, GOLD, [(ax - 6, ay), (ax + 6, ay), (ax, ay + 7)])

    def window(self, h, title, more=""):
        """A window in the middle with only its own buttons."""
        self.shade(pygame.Rect(0, 0, W, H), (4, 6, 14), 160)
        r = pygame.Rect(W // 2 - 270, H // 2 - h // 2, 540, h)
        self.buttons = []
        self.frame(r, 22, corners=True)
        self.text(title, W // 2, r.y + 30, 28, GOLD, True, True)
        self.text(more, W // 2, r.y + 74, 16, PALE, False, True)
        return r

    def draw_over(self):
        f, won = self.fight, self.beaten
        title, more = (f.after, last_words(self.b)) if won else (f.lost[self.b.result][0], "")
        r = self.window(304 if won and self.go_on or self.can_rewind else 250, title, more)
        rows = [("Continue", lambda: self.go_on(self.b.saved or self.saved))] if won and self.go_on else []
        if self.can_rewind:
            rows.append(("Go Back a Turn  (B)", self.rewind))
        rows += [("Play Again  (R)", self.restart), ("Leave", self.leave)]
        for i, (words, act) in enumerate(rows):
            self.button(pygame.Rect(W // 2 - 115, r.y + 116 + i * 54, 230, 44), act, True, False, 17, words)

    def draw_pause(self):
        if self.menu == "controls":
            from .menus import draw_controls
            self.shade(pygame.Rect(0, 0, W, H), (4, 6, 14), 170)
            self.buttons = []
            draw_controls(self, pygame.Rect(W // 2 - 340, 70, 680, 510))
            self.button(pygame.Rect(W // 2 - 115, 604, 230, 46), self.close_menu, True, False, 17, "Back")
            return
        r = self.window(340, "Paused")
        for i, (words, act) in enumerate((("Back to the Fight", self.close_menu), ("Controls", self.open_controls),
                                          ("Start Over", self.restart), ("Leave the Fight", self.leave))):
            self.button(pygame.Rect(W // 2 - 115, r.y + 92 + i * 54, 230, 44), act, True, False, 17, words)

    def draw_sheet(self, u):
        """Everything about one person."""
        self.shade(pygame.Rect(0, 0, W, H), (4, 6, 14), 170)
        self.buttons = []
        r = pygame.Rect(150, 70, 980, 580)
        self.frame(r, 24, corners=True)
        box = pygame.Rect(r.x + 36, r.y + 40, 280, 264)
        self.face(u, pygame.Rect(box.x + 24, box.y + 27, 218, 210))
        self.s.blit(art.piece("portrait_frame", box.size), box)
        team = BLUE if u.side == "squad" else RED
        x = box.x + 10
        self.text(u.name, box.centerx, box.bottom + 8, 30, PALE, True, True)
        self.text(u.job, box.centerx, box.bottom + 46, 18, GOLD, False, True)
        if not u.untouchable:
            self.bar(pygame.Rect(x, box.bottom + 82, 260, 18), self.hp[u.id] / u.max_hp, GREEN if u.side == "squad" else RED)
            rows = (("Level", u.level), ("Attack", u.atk), ("Magic", u.mag), ("Defense", f"{u.dfn}%"), ("Resistance", f"{u.res}%"), ("Speed", u.speed), ("Move", u.move))
            for i, (what, n) in enumerate(rows):
                y = box.bottom + 100 + i * 20
                self.text(what, x, y, 15, DIM)
                self.text(str(n), x + 260, y, 15, PALE, True, False, True)
        sx, wide = r.x + 370, r.w - 410
        self.text("Skills", sx, r.y + 36, 22, GOLD, True)
        y = r.y + 76
        job = EVERY.get(u.job) or EVERY.get(u.name)
        if u.trait and job:
            w = self.text("Passive", sx, y, 17, BLUE, True)
            y = self.wrap(job.trait_text, sx + w + 12, y + 1, wide - w - 12, 15) + 10
        if u.home:
            w = self.text("Home ground", sx, y, 17, GREEN, True)
            y = self.wrap(f"{terrain.name(u.home)}. {terrain.HOME}", sx + w + 12, y + 1, wide - w - 12, 15) + 10
        for i in u.extra:
            w = self.text(PASSIVES[i].name, sx, y, 16, BLUE, True)
            y = self.wrap(PASSIVES[i].text, sx + w + 12, y + 1, wide - w - 12, 14, DIM) + 6
        if len(u.skills) > 7:
            cols = 2 if len(u.skills) <= 16 else 3
            for i, sk in enumerate(u.skills):
                cx, cy = sx + i % cols * (wide // cols + 6), y + i // cols * 34
                self.text(sk.name, cx, cy, 15, PALE, True)
                words = [w for w in facts(sk, u) if cols == 2 or not w.startswith(("Potency", "Cooldown"))]
                self.text("   ".join(w for w in words if not w.startswith("Potency")), cx, cy + 17, 11, BLUE, True)
            self.button(pygame.Rect(r.right - 176, r.bottom - 60, 140, 42), self.close_sheet, True, False, 17, "Close")
            return
        for sk in u.skills:
            if sk.id in u.crossed and not self.b.saved:
                pygame.draw.rect(self.s, PAPER, (sx, y, wide, 24))
                pygame.draw.rect(self.s, INK, (sx + 3, y + 3, wide - 6, 18))
                pygame.draw.rect(self.s, INK, (sx, y + 30, wide * 3 // 4, 14))
                y += 62
                continue
            self.text(sk.name, sx, y, 18, PALE, True)
            self.facts(sk, u, sx + 170, y + 4)
            y = self.wrap(sk.text, sx, y + 23, wide, 14, DIM) + 7
        spot = classes.find(u.job)
        ups = classes.leads(*spot) if spot else []
        if ups and y < r.bottom - 170:
            y = max(y + 6, r.bottom - 176)
            pygame.draw.line(self.s, (70, 88, 136), (sx, y), (sx + wide, y))
            self.text("Unlocks", sx, y + 12, 18, GOLD, True)
            for i, o in enumerate(ups):
                other = next(classes.name(*n) for n in classes.needs(*o) if n != spot)
                w = self.text(classes.name(*o), sx, y + 42 + i * 27, 17, PALE, True)
                self.text(f"with {other} level {classes.unlock(o[0])}", sx + w + 10, y + 43 + i * 27, 16, DIM)
        self.button(pygame.Rect(r.right - 176, r.bottom - 66, 140, 42), self.close_sheet, True, False, 17, "Close")
