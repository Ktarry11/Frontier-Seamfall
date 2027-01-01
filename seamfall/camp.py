"""Between fights: change class on the ring, and pick which skills to bring."""
import math

import pygame

from . import art, classes
from .hud import BLUE, DIM, GOLD, GREEN, INK, PALE, RED, W
from .menus import Scene
from .party import MOST_SKILLS, NEXT
from .skills import BY_ID, JOBS

TIERS = [[n for n, _ in row] for _, row in classes.RINGS]
STATS = (("hp", "Health", ""), ("atk", "Attack", ""), ("mag", "Magic", ""), ("dfn", "Defense", "%"), ("res", "Resistance", "%"),
         ("speed", "Speed", ""), ("move", "Move", ""), ("climb", "Climb", ""))


class Camp(Scene):
    def __init__(self, app, party, news=()):
        super().__init__(app)
        self.party, self.news = party, list(news)
        self.who = 0
        self.tier = 0
        self.turn = self.to = float(self.row.index(party[0].job))
        self.over = None

    @property
    def person(self):
        return self.party[self.who]

    @property
    def row(self):
        return TIERS[self.tier]

    @property
    def open(self):
        """Can you play the class at the front? Only the starters are built so far."""
        return self.job in JOBS

    def show_tier(self, tier):
        self.tier = tier % len(TIERS)

    @property
    def job(self):
        """The class at the front of the ring."""
        return self.row[round(self.to) % len(self.row)]

    def update(self, dt):
        super().update(dt)
        self.turn += (self.to - self.turn) * min(1, dt * 9)

    def spin(self, by):
        self.to += by

    def face_job(self, job):
        """Turn the short way round."""
        gap = (self.row.index(job) - self.to) % len(self.row)
        self.to += gap if gap <= len(self.row) / 2 else gap - len(self.row)

    def pick_person(self, i):
        self.who = i % len(self.party)
        self.show_tier(0)
        self.face_job(self.person.job)

    def become(self):
        if self.open and self.job != self.person.job:
            self.person.become(self.job)
            self.app.keep()

    def toggle(self, skill_id):
        if self.person.toggle(skill_id):
            self.app.keep()

    def close_news(self):
        self.news = []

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
        elif k in (pygame.K_UP, pygame.K_DOWN):
            self.show_tier(self.tier + (1 if k == pygame.K_UP else -1))
        elif k == pygame.K_TAB:
            self.pick_person(self.who + 1)
        elif k in (pygame.K_RETURN, pygame.K_SPACE):
            self.become()
        elif k == pygame.K_ESCAPE:
            self.app.title()

    def paint(self):
        self.shade(pygame.Rect(0, 0, W, 720), (6, 10, 24), 205)
        self.text("Camp", 40, 18, 34, GOLD, True)
        self.button(pygame.Rect(W - 164, 18, 132, 40), self.app.title, True, False, 16, "Title")
        self.button(pygame.Rect(W - 352, 18, 176, 40), self.app.next_fight, True, False, 16, self.app.next_words)
        for i, p in enumerate(self.party):
            self.card(p, pygame.Rect(30, 78 + i * 104, 262, 96), i)
        for i, (words, _) in enumerate(classes.RINGS):
            self.button(pygame.Rect(345 + i * 137, 18, 130, 40), lambda i=i: self.show_tier(i), True, i == self.tier, 16, words)
        self.ring()
        self.stats(pygame.Rect(30, 398, 262, 300))
        self.skills(pygame.Rect(806, 78, 446, 620))
        if self.news:
            self.results()

    def card(self, p, r, i):
        self.button(r, lambda: self.pick_person(i), True, i == self.who)
        box = pygame.Rect(r.x + 10, r.y + 10, 76, 76)
        pygame.draw.rect(self.s, (30, 46, 90), box)
        self.s.blit(art.face(p.unit((0, 0)), box.size), box)
        pygame.draw.rect(self.s, GOLD, box, 1)
        self.text(p.name, box.right + 14, r.y + 10, 21, PALE, True)
        self.text(f"Level {p.level}", r.right - 18, r.y + 15, 15, DIM, False, False, True)
        self.text(f"{p.job} {p.class_level()}", box.right + 14, r.y + 38, 16, GOLD)
        self.bar(pygame.Rect(box.right + 14, r.y + 66, r.right - 18 - box.right - 14, 10), p.xp / NEXT, BLUE)

    def ring(self):
        """The classes stand in a circle. Whoever's at the front is the one you're looking at."""
        cx, cy, n = 548, 360, len(self.row)
        floor = pygame.Rect(0, 0, 456, 168)
        floor.center = cx, cy
        for grow, col in ((26, (26, 38, 72)), (0, (16, 24, 48))):
            pygame.draw.ellipse(self.s, col, floor.inflate(grow, grow * .4))
        pygame.draw.ellipse(self.s, GOLD, floor.inflate(26, 10), 2)
        pygame.draw.ellipse(self.s, (92, 80, 52), floor.inflate(-150, -56), 1)
        spots = []
        for i, job in enumerate(self.row):
            a = (i - self.turn) * 2 * math.pi / n
            spots.append((math.cos(a), i, job, cx + math.sin(a) * 204, cy + math.cos(a) * 72))
        for front, i, job, x, y in sorted(spots):
            k = (front + 1) / 2
            h = round(108 + 92 * k)
            im = art.class_figure(job, (h, h), round((1 - k) * (8 if self.open else 3)))
            r = im.get_rect(midbottom=(round(x), round(y) + 8))
            pygame.draw.ellipse(self.s, (6, 8, 14), (r.centerx - h // 5, r.bottom - 12, h // 5 * 2, 16))
            self.s.blit(im, r)
            if job == self.person.job and job != self.job:
                self.text("Current", r.centerx, r.y - 20, 14, GREEN, True, True)
            self.buttons.append((r.inflate(-r.w // 3, 0), lambda job=job: self.face_job(job)))
        self.button(pygame.Rect(312, 340, 44, 44), lambda: self.spin(-1), True, False, 18, "<")
        self.button(pygame.Rect(740, 340, 44, 44), lambda: self.spin(1), True, False, 18, ">")
        p = self.person
        self.text(self.job, cx, 88, 34, GOLD, True, True)
        if not self.open:
            self.text("Locked", cx, 132, 16, DIM, False, True)
            self.text("Requires", cx, 492, 18, GOLD, True, True)
            for i, n in enumerate(classes.needs(*classes.find(self.job))):
                name = classes.name(*n)
                have = p.class_level(name) if name in p.classes else 0
                self.text(f"{name} level {classes.UNLOCK}", 420, 526 + i * 30, 18, PALE, True)
                self.text(f"{have} / {classes.UNLOCK}", 676, 526 + i * 30, 18, GREEN if have >= classes.UNLOCK else DIM, True, False, True)
            self.text("Not in the game yet", cx, 654, 15, DIM, False, True)
            return
        job, known, same = JOBS[self.job], self.job in p.classes, self.job == p.job
        self.text(f"Level {p.class_level(self.job)}" if known else "Level 1", cx, 132, 16, PALE if known else DIM, False, True)
        self.wrap(classes.text(*classes.find(self.job)), 394, 486, 320, 16)
        self.text("Passive", 394, 540, 15, GOLD, True)
        self.wrap(job.trait_text, 394, 560, 320, 15)
        self.button(pygame.Rect(cx - 130, 638, 260, 50), self.become, not same, False, 18, "Current class" if same else f"Change to {self.job}")

    def stats(self, r):
        """Theirs now, and what they'd be in the class at the front."""
        self.frame(r, 16)
        now = self.person.stats()
        then = self.person.stats(self.job) if self.open else now
        self.text("Stats", r.x + 24, r.y + 16, 18, GOLD, True)
        for i, (k, words, unit) in enumerate(STATS):
            y = r.y + 46 + i * 29
            self.text(words, r.x + 24, y, 16, DIM)
            gap = then[k] - now[k]
            self.text(f"{then[k]}{unit}", r.right - 66, y, 16, PALE, True, False, True)
            if gap:
                self.text(f"{gap:+}", r.right - 22, y, 15, GREEN if gap > 0 else RED, True, False, True)

    def skills(self, r):
        p, job = self.person, JOBS.get(self.job)
        self.frame(r, 18, corners=True)
        x, wide = r.x + 28, r.w - 56
        self.text("Equipped Skills", x, r.y + 20, 18, GOLD, True)
        self.text(f"{len(p.picked)} of {MOST_SKILLS}", r.right - 28, r.y + 22, 15, DIM, False, False, True)
        for i in range(MOST_SKILLS):
            b = pygame.Rect(x + i % 2 * (wide // 2 + 3), r.y + 48 + i // 2 * 38, wide // 2 - 3, 34)
            if i < len(p.picked):
                self.button(b, lambda s=p.picked[i]: self.toggle(s), True, False, 14, BY_ID[p.picked[i]].name)
            else:
                pygame.draw.rect(self.s, (12, 18, 36), b.inflate(-4, -4))
                pygame.draw.rect(self.s, (58, 72, 112), b.inflate(-4, -4), 1)
                self.text("Empty", b.centerx, b.y + 7, 14, (92, 104, 138), False, True)
        y = r.y + 176
        pygame.draw.line(self.s, (70, 88, 136), (x, y - 6), (r.right - 28, y - 6))
        self.text(f"{self.job} Skills", x, y, 18, GOLD, True)
        if not job:
            self.text("Locked", x, y + 34, 16, DIM)
            return
        y += 30
        for need, sk in job.skills:
            row = pygame.Rect(x - 8, y, wide + 16, 64)
            knows, on = p.knows(sk.id), sk.id in p.picked
            if knows and row.collidepoint(self.mouse):
                self.shade(row, (255, 255, 255), 18)
            if on:
                pygame.draw.rect(self.s, GOLD, (row.x, row.y + 4, 3, row.h - 10))
            self.text(sk.name, x + 4, y + 2, 16, PALE if knows else (112, 122, 152), True)
            note = "Equipped" if on else "Equip" if knows and len(p.picked) < MOST_SKILLS else "Learned" if knows else "" if need <= p.class_level(self.job) or need == 1 else f"Requires level {need}"
            self.text(note, r.right - 28, y + 3, 14, GOLD if on else GREEN if note == "Equip" else DIM, False, False, True)
            unit = p.unit((0, 0))
            then = p.stats(self.job)            # the numbers they'd have as this class
            unit.atk, unit.mag = then["atk"], then["mag"]
            self.facts(sk, unit, x + 4, y + 24, 13, BLUE if knows else (80, 98, 140))
            self.wrap(sk.text, x + 4, y + 42, wide + 4, 13, DIM if knows else (92, 102, 132))
            if knows:
                self.buttons.append((row, lambda s=sk.id: self.toggle(s)))
            y += 67

    def results(self):
        """What everyone got out of the last fight."""
        self.shade(pygame.Rect(0, 0, W, 720), (4, 6, 14), 170)
        self.buttons = []
        most = max(len(lines) for _, _, lines in self.news)
        h = 190 + most * 28
        r = pygame.Rect(W // 2 - 400, 340 - h // 2, 800, h)
        self.frame(r, 22, corners=True)
        self.text("Results", W // 2, r.y + 24, 27, GOLD, True, True)
        for i, (name, amount, lines) in enumerate(self.news):
            x = r.x + 40 + i * 245
            self.text(name, x, r.y + 76, 21, PALE, True)
            self.text(f"+{amount} XP", x, r.y + 104, 15, BLUE)
            for j, words in enumerate(lines):
                self.text(words, x, r.y + 130 + j * 26, 16, GREEN if words.startswith("Learned") else PALE, words.startswith("Learned"))
        self.button(pygame.Rect(W // 2 - 90, r.bottom - 58, 180, 42), self.close_news, True, False, 17, "Close")
