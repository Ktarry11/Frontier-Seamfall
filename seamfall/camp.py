"""Between fights: change class on the ring, and pick which skills to bring."""
import math

import pygame

from . import art, bonds, classes, gear, secrets
from .beasts import evolves_at
from .masters import LATER, ONLY, OPENS
from .hud import BLUE, DIM, GOLD, GREEN, INK, PALE, RED, H, W
from .menus import Scene
from .world import NameIt
from .party import CLASS_TOP as FULL
from .party import CORE, EVERY, KNOWN_SECRETS, MOST_RESERVE, NEXT
from .rules import MAX_SIDE
from .skills import BASICS, JOBS, PASSIVES, needs_words
from . import terrain

WHEEL = [n for _, row in classes.RINGS for n, _ in row]          # all 24, starters first
STATS = (("hp", "Health", ""), ("atk", "Attack", ""), ("mag", "Magic", ""), ("dfn", "Defense", "%"), ("res", "Resistance", "%"),
         ("speed", "Speed", ""), ("move", "Move", ""), ("climb", "Climb", ""))
MIDDLE, WIDE, DEEP = (660, 372), 500, 124                       # the ring on the floor


class Camp(Scene):
    def __init__(self, app, party, news=()):
        super().__init__(app)
        self.party = party
        self.news = list(news)
        self.who, self.page = 0, "ring"
        self.part = "skills"                                    # the skills page: a class's skills, or second, reaction, support, movement
        self.slot, self.look, self.top = "weapon", None, 0      # the gear page: which slot, what's under the mouse, how far down
        self.turn = self.to = float(self.all.index(party[0].job))
        self.floor = app.picture("floor", self.make_floor)

    @staticmethod
    def make_floor():
        """Blue stone with gold between, a gold ring for the classes to stand on, and a star in the middle."""
        s = pygame.Surface((W, H))
        tw, th = 124, 62
        for row in range(-1, H * 2 // th + 2):
            for col in range(-1, W // tw + 2):
                s.blit(art.iso_top("royal", col, row, tw, th), (col * tw + (row % 2) * tw // 2 - tw // 2, row * th // 2 - th // 2))
        dark = pygame.Surface((W, H))
        for i in range(40, 0, -1):
            k = i / 40
            c = round(205 - 150 * k)
            pygame.draw.ellipse(dark, (c, c, min(255, c + 24)), pygame.Rect(0, 0, 2100 * k, 1260 * k).move(640 - 1050 * k, 372 - 630 * k))
        s.blit(dark, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        cx, cy = MIDDLE
        star = pygame.transform.smoothscale(pygame.image.load(str(art.ROOT / "tiles" / "star.jpg")).convert(), (360, 360))
        star = pygame.transform.smoothscale(star.subsurface((64, 64, 232, 232)), (440, 172)).convert_alpha()
        mask = pygame.Surface(star.get_size(), pygame.SRCALPHA)
        pygame.draw.ellipse(mask, (255, 255, 255, 255), mask.get_rect())
        star.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        star.fill((205, 205, 225, 255), special_flags=pygame.BLEND_RGBA_MULT)
        s.blit(star, star.get_rect(center=(cx, cy - 22)))
        for w, d, thick in ((440, 172, 5), (462, 184, 2), (WIDE * 2 - 96, DEEP * 2 - 44, 2), (WIDE * 2 + 108, DEEP * 2 + 62, 2), (WIDE * 2 + 128, DEEP * 2 + 74, 5)):
            r = pygame.Rect(0, 0, w, d)
            r.center = cx, cy - 22 if w < 500 else cy
            pygame.draw.ellipse(s, (70, 42, 14), r.move(0, 3), thick)
            pygame.draw.ellipse(s, (226, 172, 74), r, thick)
            pygame.draw.ellipse(s, (255, 232, 160), r.move(0, -1), 1)
        for i in range(24):                     # studs round the edge
            a = i * math.pi / 12 + math.pi / 24
            x, y = cx + math.sin(a) * (WIDE + 59), cy + math.cos(a) * (DEEP + 34)
            pygame.draw.polygon(s, (70, 42, 14), [(x - 9, y + 2), (x, y - 4), (x + 9, y + 2), (x, y + 8)])
            pygame.draw.polygon(s, (255, 214, 112), [(x - 8, y), (x, y - 5), (x + 8, y), (x, y + 5)])
        return s

    @property
    def person(self):
        return self.party[self.who]

    @property
    def all(self):
        """Everybody's 24, and one more for anybody with a class of their own."""
        return WHEEL + ([self.person.own] if self.person.own else []) + [c for c in LATER if LATER[c] == self.person.id and self.person.can(c)] + [c for c in secrets.SECRET if c in KNOWN_SECRETS]

    @property
    def job(self):
        """The class at the front of the ring."""
        return self.all[round(self.to) % len(self.all)]

    @property
    def open(self):
        """Can this person be the class at the front?"""
        return self.person.can(self.job)

    def update(self, dt):
        super().update(dt)
        self.turn += (self.to - self.turn) * min(1, dt * 9)

    def spin(self, by):
        """On the skills page, only go round the classes that are in the game."""
        self.part = "skills"
        self.to += by
        while self.page == "skills" and self.job not in JOBS:
            self.to += by

    def face_job(self, job):
        """Turn the short way round."""
        gap = (self.all.index(job) - self.to) % len(self.all)
        self.to += gap if gap <= len(self.all) / 2 else gap - len(self.all)

    def pick_person(self, i):
        near = self.job
        self.who = i % len(self.party)
        self.to = self.turn = float(self.all.index(near) if near in self.all else 0)
        if not self.person.beast:
            self.face_job(self.person.job)
        elif self.page == "ring":
            self.page = "skills"
        if self.person.beast:
            self.slot = "accessory"

    def swap(self, p):
        """Between the squad and camp."""
        self.app.story.swap(p)
        self.who = min(self.who, len(self.party) - 1)
        self.app.keep()

    def become(self):
        if self.open and self.job != self.person.job:
            self.person.become(self.job)
            self.app.story.tidy(self.person)
            self.app.keep()

    def study(self, job):
        self.person.study(job)
        self.app.keep()

    def take(self, slot, i):
        self.person.take(slot, i)
        self.app.keep()

    def pick_part(self, part, job=None):
        self.part = part
        if job:
            self.face_job(job)

    def rename(self):
        """Anybody without a story of their own."""
        p, camp = self.person, self

        def go(name):
            p.name = name
            self.app.scene = camp
            self.app.keep()
        if p.hired:
            self.app.scene = NameIt(self.app, f"Name your {p.job}", "Up to 12 letters.", p.name, go, lambda size: art.face(p.unit((0, 0)), size))

    def dismiss(self, p=None):
        """Let somebody go. Only people you hired and monsters you tamed."""
        p, st = p or self.person, self.app.story
        if p.hired:
            for slot in list(p.gear):
                st.strip(p, slot)
            (self.party if p in self.party else st.rest).remove(p)
            self.who = 0
            self.app.keep()

    def turn_page(self, page=None):
        self.page = page or ("ring" if self.page == "skills" else "skills")
        if self.person.beast:
            self.page = "skills" if self.page == "ring" else self.page
        elif self.job not in JOBS:
            self.face_job(self.person.job)

    def wear(self, item):
        self.app.story.wear(self.person, item)
        self.app.keep()

    def strip(self, slot):
        self.app.story.strip(self.person, slot)
        self.app.keep()

    def handle(self, e):
        if e.type == pygame.MOUSEWHEEL and not self.news:
            self.spin(-e.y)
        else:
            super().handle(e)

    def key(self, k):
        if self.news:
            if k in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
                self.close_news()
        elif k in (pygame.K_LEFT, pygame.K_a):
            self.spin(-1)
        elif k in (pygame.K_RIGHT, pygame.K_d):
            self.spin(1)
        elif k == pygame.K_TAB:
            self.pick_person(self.who + 1)
        elif k == pygame.K_s:
            self.turn_page()
        elif k == pygame.K_q:
            self.turn_page("ring" if self.page == "squad" else "squad")
        elif k == pygame.K_g:
            self.turn_page("ring" if self.page == "gear" else "gear")
        elif k in (pygame.K_RETURN, pygame.K_SPACE):
            self.become()
        elif k == pygame.K_ESCAPE:
            self.turn_page("ring") if self.page not in ("ring", "skills" if self.person.beast else "") else self.app.map()

    # ---- drawing
    def paint(self):
        self.s.blit(self.floor, (0, 0))
        if self.page == "bonds":
            self.friends(pygame.Rect(88, 148, 1168, 556))
        elif self.page == "squad":
            self.squad(pygame.Rect(88, 148, 1168, 556))
        elif self.person.beast and self.page != "gear":
            self.beast(pygame.Rect(88, 148, 1168, 556))
        elif self.page == "ring":
            self.ring()
            self.plate(pygame.Rect(190, 548, 900, 158))
        elif self.page == "gear":
            self.worn(pygame.Rect(88, 148, 456, 556))
            self.bag(pygame.Rect(560, 148, 696, 556))
        else:
            self.equipped(pygame.Rect(88, 148, 528, 556))
            (self.learned if self.part == "skills" else self.choices)(pygame.Rect(632, 148, 624, 556))
        self.header()
        if self.news:
            self.results()

    def header(self):
        """Who you're looking at, and their stats as the class at the front."""
        p, r = self.person, pygame.Rect(0, 0, W, 134)
        self.shade(r, (8, 12, 26), 225)
        pygame.draw.line(self.s, GOLD, r.bottomleft, r.bottomright, 2)
        box = pygame.Rect(20, 14, 106, 106)
        pygame.draw.rect(self.s, (30, 46, 90), box)
        self.s.blit(art.face(p.unit((0, 0)), box.size), box)
        pygame.draw.rect(self.s, GOLD, box, 2)
        x = box.right + 18
        self.text(p.name, x, 10, 27, PALE, True)
        self.text(f"Level {p.level}", x + 240, 18, 17, PALE, True, False, True)
        self.bar(pygame.Rect(x, 46, 240, 10), p.xp / NEXT, BLUE)
        self.text(p.job, x, 60, 17, GOLD, True)
        self.text(f"Level {p.class_level()}", x + 240, 60, 17, GOLD, True, False, True)
        self.bar(pygame.Rect(x, 85, 240, 10), p.classes[p.job][1] / NEXT, GOLD)
        self.text("Tamed" if p.beast else "Hired" if p.hired else "", x, 104, 14, DIM)
        if p.hired:
            self.button(pygame.Rect(x + 52, 102, 92, 26), self.rename, True, False, 13, "Rename")
            self.button(pygame.Rect(x + 148, 102, 92, 26), self.dismiss, True, False, 13, "Dismiss")
        for i, o in enumerate(self.party):          # everybody, down the side
            b = pygame.Rect(12, 148 + i * 66, 58, 58)
            pygame.draw.rect(self.s, (30, 46, 90), b)
            self.s.blit(art.face(o.unit((0, 0)), b.size), b)
            pygame.draw.rect(self.s, GOLD if i == self.who else (84, 98, 138), b, 3 if i == self.who else 1)
            self.buttons.append((b, lambda i=i: self.pick_person(i)))
        now = p.stats()
        then = p.stats(self.job) if self.open and self.page == "ring" else now
        if self.page == "gear" and self.look:       # what would change if they put it on
            was, p.gear = p.gear, {**p.gear, self.look.slot: self.look.id}
            then, p.gear = p.stats(), was
        for i, (k, words, unit) in enumerate(STATS):
            sx, sy = 430 + i // 4 * 250, 16 + i % 4 * 27
            self.text(words, sx, sy, 16, DIM)
            self.text(f"{then[k]}{unit}", sx + 160, sy, 16, PALE, True, False, True)
            gap = then[k] - now[k]
            if gap:
                self.text(f"{gap:+}", sx + 204, sy, 15, GREEN if gap > 0 else RED, True, False, True)
        for i, (page, words) in enumerate((("ring", "Classes"), ("skills", "Skills"), ("gear", "Gear"), ("squad", "Squad"), ("bonds", "Bonds"))):
            self.button(pygame.Rect(W - 378 + i * 73, 14, 70, 42), lambda page=page: self.turn_page(page), page != "ring" or not p.beast, self.page == page, 13, words)
        self.button(pygame.Rect(W - 378, 62, 176, 42), self.app.map, True, False, 16, "World Map")
        self.text(f"{self.app.story.gold} gold", W - 22, 74, 17, GOLD, True, False, True)

    def star(self, x, y, r=9):
        pts = [(x + math.sin(i * math.pi / 5) * (r if i % 2 == 0 else r * .44), y - math.cos(i * math.pi / 5) * (r if i % 2 == 0 else r * .44)) for i in range(10)]
        pygame.draw.polygon(self.s, INK, [(px + (px - x) * .3, py + (py - y) * .3) for px, py in pts])
        pygame.draw.polygon(self.s, (246, 184, 66), pts)

    def ring(self):
        """Everybody stands in a circle, with your person in the middle. Whoever's at the front is the class you're looking at."""
        (cx, cy), n, p = MIDDLE, len(self.all), self.person
        spots = []
        for i, job in enumerate(self.all):
            a = (i - self.turn) * 2 * math.pi / n
            spots.append((cy + math.cos(a) * DEEP, math.cos(a), i, job, cx + math.sin(a) * WIDE))
        spots.append((cy - 22, 0, -1, None, cx))
        names = []
        for y, front, i, job, x in sorted(spots, key=lambda s: s[0]):
            if job is None:
                im = art.sprite(p.art, p.job, "down", (150, 118))
                pygame.draw.ellipse(self.s, GOLD, (cx - 38, y - 19, 76, 38), 2)
                pygame.draw.ellipse(self.s, (6, 8, 14), (cx - 24, y - 11, 48, 23))
                self.s.blit(im, im.get_rect(midbottom=(cx, round(y) + 8)))
                continue
            k = (front + 1) / 2
            h = round(84 + 56 * k)
            free = p.can(job)
            if ONLY.get(job) == p.id:
                im = art.sprite(p.art, job, "down", (h, h)).copy()
                c = 255 - round((1 - k) * 85) if free else 0
                im.fill((c, c, c, 255), special_flags=pygame.BLEND_RGBA_MULT)
            else:
                im = art.class_figure(job, (h, h), round((1 - k) * (5 if free else 2)), p.look, not free)
            r = im.get_rect(midbottom=(round(x), round(y) + 8))
            if job == self.job:
                pygame.draw.ellipse(self.s, GOLD, (x - 46, y - 20, 92, 44), 3)
            pygame.draw.ellipse(self.s, (6, 8, 14), (r.centerx - h // 5, r.bottom - 14, h // 5 * 2, 18))
            self.s.blit(im, r)
            if job in p.classes and p.class_level(job) >= FULL:
                self.star(r.centerx, r.y - 12)
            if job == p.job and job != self.job:
                self.text("Current", r.centerx, r.y - (38 if p.class_level(job) >= FULL else 20), 13, GREEN, True, True)
            if k > .78 and free and job != self.job:
                names.append((job, r.centerx, r.bottom + 2, p.class_level(job) if job in p.classes else 1))
            self.buttons.append((r.inflate(-r.w // 3, 0), lambda job=job: self.face_job(job)))
        for job, x, y, level in names:
            self.outlined(job, x, y, 14, PALE)
            self.outlined(f"Level {level}", x, y + 17, 12, GOLD)

    def plate(self, r):
        """The class at the front: its name, what it does, and what it needs."""
        p, job = self.person, JOBS.get(self.job)
        self.frame(r, 18, corners=True)
        self.button(pygame.Rect(r.x - 66, r.centery - 26, 52, 52), lambda: self.spin(-1), True, False, 20, "<")
        self.button(pygame.Rect(r.right + 14, r.centery - 26, 52, 52), lambda: self.spin(1), True, False, 20, ">")
        x = r.x + 34
        w = self.text(self.job, x, r.y + 18, 29, GOLD, True)
        if not self.open:
            self.text("Locked", x + w + 16, r.y + 29, 16, DIM)
            self.text("Requires", x, r.y + 66, 16, GOLD, True)
            if self.job == p.own:
                self.text(f"{p.name} level {OPENS}", x, r.y + 90, 17, PALE, True)
                self.text(f"{p.level} / {OPENS}", x + 250, r.y + 90, 17, DIM, True, False, True)
                self.text(f"Nobody but {p.name} can be this.", x + 300, r.y + 66, 16, PALE)
                self.wrap(classes.about(self.job), x + 300, r.y + 92, 500, 15, DIM)
                return
            spot = classes.find(self.job)
            top = classes.unlock(spot[0])
            for i, c in enumerate(classes.needs(*spot)):
                name = classes.name(*c)
                have = p.class_level(name) if name in p.classes else 0
                self.text(f"{name} level {top}", x, r.y + 90 + i * 25, 17, PALE, True)
                self.text(f"{have} / {top}", x + 250, r.y + 90 + i * 25, 17, GREEN if have >= top else DIM, True, False, True)
            if job:
                self.text(classes.text(*spot), x + 300, r.y + 66, 16, PALE)
                self.wrap(f"Passive: {job.trait_text}", x + 300, r.y + 92, 500, 15, DIM)
            else:
                self.text("Not in the game yet", r.right - 34, r.y + 30, 15, DIM, False, False, True)
            return
        known, same = self.job in p.classes, self.job == p.job
        w += self.text(f"Level {p.class_level(self.job) if known else 1}", x + w + 16, r.y + 28, 17, PALE, True)
        self.text(f"Home ground: {terrain.name(terrain.HOMES[self.job])}", x + w + 40, r.y + 29, 16, GREEN)
        self.text(classes.about(self.job), x, r.y + 60, 16)
        w = self.text("Passive", x, r.y + 86, 15, GOLD, True)
        self.text(job.trait_text, x + w + 10, r.y + 86, 15)
        has = sum(p.knows(sk.id) for _, sk in job.skills)
        w = self.text("Skills", x, r.y + 112, 15, GOLD, True)
        w += self.text(f"{has} of {len(job.skills)}", x + w + 10, r.y + 112, 15, PALE, True)
        new = next(((need, sk) for need, sk in job.skills if not p.knows(sk.id)), None)
        if new:
            self.text(f"Next: {new[1].name} at level {new[0]}" if new[0] > 1 else f"Starts with {job.skills[0][1].name} and {job.skills[1][1].name}", x + w + 32, r.y + 112, 15, DIM)
        self.button(pygame.Rect(r.right - 236, r.y + 24, 202, 46), self.become, not same, False, 16, "Current class" if same else f"Change to {self.job}")

    def row(self, sk, unit, x, y, wide, knows=True):
        """One skill: its name, its numbers, and what it does."""
        self.s.blit(art.skill_icon(sk, 52, knows), (x - 4, y + 6))
        x, wide = x + 62, wide - 62
        self.text(sk.name, x, y, 17, PALE if knows else (122, 132, 162), True)
        self.pattern(sk, x + wide - 84, y + 4)
        self.facts(sk, unit, x, y + 24, 13, BLUE if knows else (86, 104, 148))
        self.wrap(sk.text, x, y + 43, wide, 14, DIM if knows else (104, 114, 144))

    def equipped(self, r):
        """Two sets of skills and three passives, like a loadout."""
        p = self.person
        self.frame(r, 18, corners=True)
        self.text("Abilities", r.x + 30, r.y + 20, 21, GOLD, True)
        known = lambda job: f"{len(p.learned(job))} of {len(JOBS[job].skills)} skills"
        rows = [("Primary", p.job, known(p.job) + ". You bring all of them.", "skills", p.job),
                ("Secondary", p.second or "None", known(p.second) + ". You bring all of them." if p.second else "Bring the skills of one more class.", "second", None)]
        for slot in ("reaction", "support", "movement"):
            i = PASSIVES.get(p.passives.get(slot))
            rows.append((slot.capitalize(), i.name if i else "None", i.text if i else f"Choose a {slot} passive.", slot, None))
        for i, (title, name, text, part, job) in enumerate(rows):
            b = pygame.Rect(r.x + 22, r.y + 60 + i * 86, r.w - 44, 78)
            self.button(b, lambda part=part, job=job: self.pick_part(part, job), True, self.part == part, words=f"{title} slot", size=1)
            self.text(title, b.x + 20, b.y + 8, 13, DIM)
            self.text(name, b.x + 20, b.y + 24, 19, PALE if name != "None" else (104, 116, 150), True)
            self.text(text, b.x + 20, b.y + 50, 13, BLUE)
        self.wrap(f"{p.job}'s own passive is always on: {JOBS[p.job].trait_text}", r.x + 30, r.bottom - 52, r.w - 60, 12, DIM)

    def choices(self, r):
        """Everything that could go in the slot you clicked."""
        p = self.person
        self.frame(r, 18, corners=True)
        if self.part == "second":
            self.text("Secondary Class", r.centerx, r.y + 18, 21, GOLD, True, True)
            jobs = [j for j in JOBS if j in p.classes and j != p.job]
            if not jobs:
                self.text("Level another class first, and its skills can come with you.", r.centerx, r.y + 200, 15, DIM, False, True)
            for i, j in enumerate(jobs):
                b = pygame.Rect(r.x + 22 + i % 2 * 292, r.y + 62 + i // 2 * 58, 284, 52)
                on = p.second == j
                self.button(b, lambda j=j: self.study(j), True, on, words=f"Second {j}", size=1)
                self.text(j, b.x + 16, b.y + 7, 17, PALE, True)
                self.text(f"Level {p.class_level(j)}   {len(p.learned(j))} skills", b.x + 16, b.y + 29, 13, GOLD)
                self.text("Equipped" if on else "Equip", b.right - 14, b.y + 17, 13, GOLD if on else GREEN, False, False, True)
            return
        self.text(self.part.capitalize(), r.centerx, r.y + 18, 21, GOLD, True, True)
        some = [x for x in PASSIVES.values() if x.slot == self.part]
        tall = min(54, 480 // len(some))
        for i, x in enumerate(some):
            b = pygame.Rect(r.x + 22, r.y + 56 + i * tall, r.w - 44, tall - 4)
            has, on, own = p.has_passive(x.id), p.passives.get(self.part) == x.id, JOBS[p.job].trait == x.id
            self.shade(b, (255, 255, 255), (26 if b.collidepoint(self.mouse) else 12) if has else 4)
            if has:
                self.buttons.append((b, lambda x=x: self.take(self.part, x.id)))
            if on:
                pygame.draw.rect(self.s, GOLD, (b.x, b.y, 4, b.h))
            low = tall < 40
            w = self.text(x.name, b.x + 14, b.y + (4 if low else 3), 14 if low else 16, PALE if has else (122, 132, 162), True)
            self.text(x.text, b.x + (22 + w if low else 14), b.y + (5 if low else 26), 11 if low else 13, DIM if has else (104, 114, 144))
            note = "Always on" if own else "Equipped" if on else "Equip" if has else f"{x.job} level {x.level}"
            self.text(note, b.right - 12, b.y + (5 if low else 15), 12, GOLD if on else GREEN if has else DIM, False, False, True)

    def learned(self, r):
        """Every skill of one class."""
        p, job = self.person, JOBS[self.job]
        self.frame(r, 18, corners=True)
        self.button(pygame.Rect(r.x + 24, r.y + 14, 38, 36), lambda: self.spin(-1), True, False, 16, "<")
        self.button(pygame.Rect(r.right - 62, r.y + 14, 38, 36), lambda: self.spin(1), True, False, 16, ">")
        level = f"Level {p.class_level(self.job)}" if self.job in p.classes else "Not learned"
        self.text(f"{self.job} Skills", r.centerx, r.y + 12, 21, GOLD, True, True)
        self.text(level, r.centerx, r.y + 38, 13, DIM, False, True)
        unit, then = p.unit((0, 0)), p.stats(self.job)
        unit.atk, unit.mag = then["atk"], then["mag"]       # the numbers they'd have as this class
        for i, (need, sk) in enumerate(job.skills):
            b = pygame.Rect(r.x + 22, r.y + 58 + i * 40, r.w - 44, 38)
            knows = p.knows(sk.id)
            on = knows and self.job in (p.job, p.second)
            if knows:
                self.shade(b, (255, 255, 255), 12)
            if on:
                pygame.draw.rect(self.s, GOLD, (b.x, b.y, 4, b.h))
            self.s.blit(art.skill_icon(sk, 32, knows), (b.x + 8, b.y + 3))
            b = pygame.Rect(b.x + 34, b.y, b.w - 34, b.h)
            w = self.text(sk.name, b.x + 14, b.y, 15, PALE if knows else (122, 132, 162), True)
            self.facts(sk, unit, b.x + 14 + max(w + 16, 136), b.y + 3, 12, BLUE if knows else (86, 104, 148), room=b.w - 240)
            w = self.text(sk.text, b.x + 14, b.y + 19, 13, DIM if knows else (104, 114, 144))
            if sk.needs and sk.id not in BASICS:
                self.text(needs_words(sk), b.x + 20 + w, b.y + 19, 13, GOLD if knows else (126, 112, 84))
            self.pattern(sk, b.right - 74, b.y + 4, 4)
            note = "Equipped" if on else "Learned" if knows else f"Level {need}"
            self.text(note, b.right - 12, b.y + 11, 12, GOLD if on else GREEN if knows else DIM, False, False, True)

    # ---- monsters
    def beast(self, r):
        """A monster's one page: what it is, and everything it learns."""
        p, job = self.person, EVERY[self.person.job]
        self.frame(r, 18, corners=True)
        box = pygame.Rect(r.x + 24, r.y + 24, 380, r.h - 48)
        self.shade(box, (6, 10, 24), 120)
        im = art.sprite(p.art, p.job, "left", (340, 300))
        pygame.draw.ellipse(self.s, (4, 6, 12), (box.centerx - 110, box.y + 318, 220, 46))
        self.s.blit(im, im.get_rect(midbottom=(box.centerx, box.y + 346)))
        self.text(p.name, box.centerx, box.y + 372, 27, PALE, True, True)
        self.text(p.job, box.centerx, box.y + 406, 17, GOLD, True, True)
        self.text(f"Home ground: {terrain.name(terrain.HOMES[p.job])}", box.centerx, box.y + 430, 15, GREEN, False, True)
        w = self.text("Passive", box.x + 20, box.y + 456, 15, GOLD, True)
        self.wrap(job.trait_text, box.x + 30 + w, box.y + 456, box.w - 50 - w, 15)
        if p.next_form and p.level >= evolves_at(p.job):
            self.button(pygame.Rect(box.x + 110, box.y + 14, 160, 42), lambda: self.app.evolve(p), True, True, 17, "Evolve")
        elif p.next_form:
            self.text(f"Evolves at level {evolves_at(p.job)}", box.centerx, box.y + 18, 15, BLUE, True, True)
        x = box.right + 30
        self.text("Skills", x, r.y + 22, 21, GOLD, True)
        self.text("Monsters use every skill they've learned.", r.right - 30, r.y + 28, 14, DIM, False, False, True)
        unit = p.unit((0, 0))
        for i, (need, sk) in enumerate(job.skills):
            step = min(79, (r.h - 72) // len(job.skills))
            b = pygame.Rect(x - 6, r.y + 60 + i * step, r.right - x - 20, step - 6)
            knows = p.knows(sk.id)
            self.shade(b, (255, 255, 255), 14 if knows else 5)
            self.row(sk, unit, b.x + 14, b.y + 4, b.w - 20, knows)
            self.text("Learned" if knows else f"Level {need}", b.right - 14, b.y + 6, 14, GREEN if knows else DIM, False, False, True)

    # ---- who likes who
    def friends(self, r):
        """Every pair who've got to know each other, closest first."""
        st = self.app.story
        self.frame(r, 18, corners=True)
        self.text("Bonds", r.x + 30, r.y + 18, 22, GOLD, True)
        self.text("End turns next to each other, or help each other, to get closer. Close friends deal 5% more damage side by side for each heart.", r.x + 120, r.y + 25, 13, DIM)
        who = {p.id: p for p in st.party + st.rest + st.away}
        gone = {p.id for p in st.away}
        rows = [(n, k) for k, n in st.bonds.items() if all(i in who for i in k.split("|"))]
        rows.sort(key=lambda x: (st.talk_left(x[1]) is None, -x[0], x[1]))
        if not rows:
            self.text("Nobody knows anybody very well yet.", r.centerx, r.y + 250, 18, DIM, False, True)
        for i, (n, k) in enumerate(rows[:12]):
            b = pygame.Rect(r.x + 24 + i % 2 * 564, r.y + 62 + i // 2 * 78, 552, 70)
            self.shade(b, (255, 255, 255), 14)
            pals = [who[x] for x in k.split("|")]
            for j, p in enumerate(pals):
                box = pygame.Rect(b.x + 8 + j * 62, b.y + 7, 56, 56)
                pygame.draw.rect(self.s, (30, 46, 90), box)
                self.s.blit(art.face(p.unit((0, 0)), box.size), box)
                pygame.draw.rect(self.s, GOLD, box, 1)
            x, have = b.x + 146, st.bond(*k.split("|"))
            self.text(f"{pals[0].name} and {pals[1].name}", x, b.y + 8, 17, PALE, True)
            for j in range(3):
                self.heart(x + 10 + j * 24, b.y + 48, j < have)
            if have < 3:
                low = bonds.STEPS[have - 1] if have else 0
                if have < bonds.level(n):
                    self.text("Joss is holding something back", x + 84, b.y + 40, 13, DIM)
                else:
                    self.bar(pygame.Rect(x + 84, b.y + 44, 130, 8), (n - low) / (bonds.STEPS[have] - low), (236, 110, 130))
            else:
                self.text(bonds.HEARTS[3], x + 84, b.y + 38, 14, (236, 110, 130), True)
            left = st.talk_left(k)
            if gone & set(k.split("|")):
                self.text("Gone", b.right - 56, b.y + 25, 15, DIM, False, True)
            elif left is not None:
                self.button(pygame.Rect(b.right - 100, b.y + 16, 88, 38), lambda k=k, left=left: self.app.bond_talk(k, left), True, True, 15, "Talk")

    def heart(self, x, y, full):
        col = (236, 84, 112) if full else (58, 66, 100)
        for grow, c in ((2, INK), (0, col)):
            pygame.draw.circle(self.s, c, (x - 4, y - 3), 5 + grow)
            pygame.draw.circle(self.s, c, (x + 4, y - 3), 5 + grow)
            pygame.draw.polygon(self.s, c, [(x - 9 - grow, y - 1), (x + 9 + grow, y - 1), (x, y + 9 + grow)])

    # ---- who comes along
    def squad(self, r):
        st = self.app.story
        self.frame(r, 18, corners=True)
        for side, x, wide, who, most, words in ((0, r.x + 24, 372, st.party, MAX_SIDE, "Squad"), (1, r.x + 424, r.w - 448, st.rest, MOST_RESERVE, "Waiting at camp")):
            w = self.text(words, x + 6, r.y + 18, 21, GOLD, True)
            self.text(f"{len(who)} of {most}", x + w + 22, r.y + 24, 15, DIM)
            cols = 1 + 2 * side
            cw = (wide - 10 * (cols - 1)) // cols
            for i in range(most):
                b = pygame.Rect(x + i % cols * (cw + 10), r.y + 56 + i // cols * 76, cw, 70)
                if i >= len(who):
                    pygame.draw.rect(self.s, (58, 72, 112), b, 1)
                    continue
                p = who[i]
                self.shade(b, (255, 255, 255), 14)
                box = pygame.Rect(b.x + 7, b.y + 7, 56, 56)
                pygame.draw.rect(self.s, (30, 46, 90), box)
                self.s.blit(art.face(p.unit((0, 0)), box.size), box)
                pygame.draw.rect(self.s, GOLD, box, 1)
                if side:                # three to a row, so everything's a bit smaller
                    self.text(p.name, box.right + 8, b.y + 9, 15 if len(p.name) < 9 else 12, PALE, True)
                    self.text(p.job, box.right + 8, b.y + 31, 12 if len(p.job) < 13 else 10, GOLD)
                    self.text(f"Level {p.level}", box.right + 8, b.y + 48, 12, GOLD)
                else:
                    self.text(p.name, box.right + 12, b.y + 8, 18, PALE, True)
                    self.text(f"{p.job}   Level {p.level}", box.right + 12, b.y + 36, 14, GOLD)
                wide = 62 if side else 84
                if p.id not in CORE:
                    ok = len(st.party) < MAX_SIDE if side else len(st.rest) < MOST_RESERVE
                    self.button(pygame.Rect(b.right - wide - 8, b.y + 7, wide, 27), lambda p=p: self.swap(p), ok, False, 12, "Bring" if side else "Leave")
                    if p.hired:
                        self.button(pygame.Rect(b.right - wide - 8, b.y + 37, wide, 27), lambda p=p: self.dismiss(p), True, False, 12, "Dismiss")
        self.text("Everybody waiting at camp gets 25 XP after each fight you win.", r.x + 30, r.bottom - 34, 14, DIM)

    # ---- the gear page
    def worn(self, r):
        """What they've got on. Click a slot to see what else fits it."""
        p = self.person
        self.frame(r, 18, corners=True)
        self.text("Gear", r.x + 30, r.y + 20, 21, GOLD, True)
        for i, slot in enumerate(gear.SLOTS):
            b = pygame.Rect(r.x + 22, r.y + 56 + i * 94, r.w - 44, 88)
            item = gear.ITEMS[p.gear[slot]] if slot in p.gear else None
            if not any(i.slot == slot and i.fits(p.job) for i in gear.ITEMS.values()):
                continue
            self.button(b, lambda slot=slot: self.pick_slot(slot), True, slot == self.slot)
            self.text(slot.capitalize(), b.x + 84, b.y + 10, 13, DIM)
            if item:
                self.item(item, b.x + 16, b.y + 20, b.w - 30)
                self.button(pygame.Rect(b.right - 92, b.y + 8, 80, 26), lambda slot=slot: self.strip(slot), True, False, 13, "Remove")
            else:
                empty = f"Old {gear.WEAPONS[p.weapon][0]}" if slot == "weapon" else "Nothing"
                self.text(empty, b.x + 84, b.y + 30, 18, PALE if slot == "weapon" else (92, 104, 138), True)
                if slot == "weapon":
                    _, near, far, *_ = gear.WEAPONS[p.weapon]
                    self.text(f"Range {far}" if near == 1 else f"Range {near}-{far}", b.x + 84, b.y + 56, 14, BLUE, True)
        y = r.y + 440
        if p.beast:
            self.text("This one has hands, so it can use these." if p.job in gear.USES else "Most monsters only wear accessories.", r.x + 30, y, 15)
            return
        self.text(f"{p.job} can use", r.x + 30, y, 16, GOLD, True)
        low = self.wrap(", ".join(gear.WEAPONS[k][0] for k in gear.USES[p.job]), r.x + 30, y + 24, r.w - 60, 14)
        self.text({"heavy": "Heavy armor", "light": "Light armor", "robe": "Robes"}[gear.WEARS[p.job]], r.x + 30, low + 2, 14)
        self.text("New class, new gear: anything that doesn't fit goes back in your bag.", r.x + 30, low + 24, 12, DIM)

    def pick_slot(self, slot):
        self.slot, self.top = slot, 0

    def item(self, item, x, y, wide):
        """A picture, a name, what it does, and the skill it teaches."""
        self.s.blit(gear.icon(item), (x, y))
        self.text(item.name, x + 68, y + 2, 18, PALE, True)
        self.text(item.text, x + 68, y + 27, 14, BLUE, True)
        if item.skill:
            self.text(f"Teaches {item.skill.name}: {item.skill.text}", x + 68, y + 48, 13, GOLD)

    def bag(self, r):
        """Everything spare that fits this slot."""
        p, st = self.person, self.app.story
        self.frame(r, 18, corners=True)
        self.text(f"Your bag: {self.slot}", r.x + 30, r.y + 20, 21, GOLD, True)
        fits = [gear.ITEMS[i] for i in st.bag if gear.ITEMS[i].slot == self.slot and gear.ITEMS[i].fits(p.job)]
        self.look = None
        if not fits:
            self.text("Nothing here fits. Try the shop in Lowbridge.", r.centerx, r.y + 180, 17, DIM, False, True)
        for i, item in enumerate(fits[self.top:self.top + 5]):
            b = pygame.Rect(r.x + 22, r.y + 62 + i * 88, r.w - 44, 80)
            over = b.collidepoint(self.mouse)
            self.shade(b, (255, 255, 255), 30 if over else 12)
            if over:
                self.look = item
            self.item(item, b.x + 14, b.y + 6, b.w - 130)
            self.text(f"x{st.bag[item.id]}", b.right - 116, b.y + 12, 15, DIM, False, False, True)
            self.button(pygame.Rect(b.right - 104, b.y + 8, 92, 34), lambda i=item.id: self.wear(i), True, False, 15, "Equip")
        if len(fits) > 5:
            self.button(pygame.Rect(r.right - 234, r.bottom - 52, 100, 36), lambda: self.turn_bag(-5), self.top > 0, False, 14, "Previous")
            self.button(pygame.Rect(r.right - 126, r.bottom - 52, 100, 36), lambda: self.turn_bag(5), self.top + 5 < len(fits), False, 14, "Next")

    def turn_bag(self, by):
        self.top = max(0, self.top + by)
