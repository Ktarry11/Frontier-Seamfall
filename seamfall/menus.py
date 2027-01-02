"""The title, the class wheel, the settings and the controls."""
import math

import pygame

from . import art, classes, save, settings
from .skills import JOBS
from .hud import BLUE, DIM, GOLD, GREEN, INK, PALE, H, Hud, W

CONTROLS = (("Move", "Click a blue tile"), ("Use a skill", "Click it, or 1 to 6"), ("Go back", "Right-click or Esc"),
            ("Undo your move", "U"), ("Go back a turn", "B, up to 10 times"), ("End your turn", "E or Space"), ("Pick a direction", "Arrow keys or click"),
            ("See an enemy's reach", "Put the mouse on them"), ("Character sheet", "C"), ("Flat map", "T"),
            ("Speed up", "Hold F"), ("Turn the camera", "Q and R"), ("Zoom", "Z"), ("Look around", "Mouse wheel or arrow keys"))


class Scene(Hud):
    """Anything that fills the screen and isn't the fight."""

    def __init__(self, app):
        self.app, self.s = app, app.s
        self.shades, self.words, self.marks = {}, {}, {}
        self.buttons, self.blocks = [], []
        self.mouse, self.t = app.window.where(pygame.mouse.get_pos()) if getattr(app, "window", None) else pygame.mouse.get_pos(), 0.0
        self.picked = -1            # which button the keyboard is on
        self.found = []             # gold and items from it
        self.news = []              # what everybody got out of the last fight

    def handle(self, e):
        if e.type == pygame.MOUSEMOTION:
            self.mouse, self.picked = e.pos, -1
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            self.mouse = e.pos
            for r, act in reversed(self.buttons):
                if r.collidepoint(e.pos):
                    return act()
        elif e.type == pygame.KEYDOWN:
            self.key(e.key)

    def key(self, k):
        if k == pygame.K_ESCAPE:
            self.app.title()
        elif k in (pygame.K_UP, pygame.K_DOWN) and self.buttons:
            self.picked = (self.picked + (1 if k == pygame.K_DOWN else -1)) % len(self.buttons) if self.picked >= 0 else 0
            self.mouse = self.buttons[self.picked][0].center
        elif k in (pygame.K_RETURN, pygame.K_SPACE) and 0 <= self.picked < len(self.buttons):
            self.buttons[self.picked][1]()

    def update(self, dt):
        self.t += dt

    def draw(self):
        self.app.backdrop.show(self.s, self.t)
        self.buttons, self.blocks = [], []
        self.paint()

    def close_news(self):
        self.news, self.found = [], []

    def results(self):
        """What everyone got out of the last fight."""
        self.shade(pygame.Rect(0, 0, W, 720), (4, 6, 14), 170)
        self.buttons = []
        most = max((len(lines) for _, _, lines in self.news), default=0)
        rows = -(-len(self.news) // 3)
        h = (190 + (most * 28 + 62) * rows - 62 if rows else 150) + 26 * len(self.found)
        r = pygame.Rect(W // 2 - 400, 340 - h // 2, 800, h)
        self.frame(r, 22, corners=True)
        self.text("Results" if rows else "You found something", W // 2, r.y + 24, 27, GOLD, True, True)
        for i, (name, amount, lines) in enumerate(self.news):
            x, top = r.x + 40 + i % 3 * 245, r.y + 76 + i // 3 * (most * 28 + 62)
            self.text(name, x, top, 21, PALE, True)
            self.text(f"+{amount} XP", x, top + 28, 15, BLUE)
            for j, words in enumerate(lines):
                self.text(words, x, top + 54 + j * 26, 16, GREEN if words.startswith("Learned") else PALE, words.startswith("Learned"))
        for i, words in enumerate(self.found):
            self.text(words, W // 2, r.bottom - 66 - 26 * (len(self.found) - i), 16, GOLD, True, True)
        self.button(pygame.Rect(W // 2 - 90, r.bottom - 58, 180, 42), self.close_news, True, False, 17, "Close")

    def heading(self, words):
        self.shade(pygame.Rect(0, 0, W, H), (6, 10, 24), 150)
        self.text(words, 48, 26, 36, GOLD, True)
        self.button(pygame.Rect(W - 180, 26, 140, 42), self.app.title, True, False, 17, "Back")


class Title(Scene):
    def paint(self):
        for dx, dy in ((-2, 0), (2, 0), (0, -2), (0, 2), (3, 4)):
            self.text("Frontier", 70 + dx, 108 + dy, 46, INK, True)
            self.text("Seamfall", 66 + dx, 152 + dy, 92, INK, True)
        self.text("Frontier", 70, 108, 46, PALE, True)
        self.text("Seamfall", 66, 152, 92, GOLD, True)
        pygame.draw.line(self.s, GOLD, (72, 276), (440, 276), 2)
        for x in (72, 440):
            pygame.draw.polygon(self.s, GOLD, [(x - 6, 276), (x, 270), (x + 6, 276), (x, 282)])
        at = save.load()
        rows = [("Continue", self.app.resume)] if at else []
        for i, (words, act) in enumerate((*rows, ("New Game", self.app.new_game), ("Classes", self.app.wheel), ("Endings", self.app.endings), ("Settings", self.app.options),
                                          ("Controls", self.app.controls), ("Quit", self.app.quit))):
            self.button(pygame.Rect(72, 294 + i * 54, 280, 47), act, True, False, 21, words)
        self.text("Early version", 74, H - 44, 15, DIM)

    def key(self, k):
        if k != pygame.K_ESCAPE:
            super().key(k)


class Endings(Scene):
    """Every way a chapter can end, and which ones you've seen."""

    def paint(self):
        from . import endings
        self.heading("Endings")
        r, seen = pygame.Rect(W // 2 - 480, 110, 960, 520), endings.seen()
        self.frame(r, 22, corners=True)
        for i, (name, title, some) in enumerate(endings.CHAPTERS):
            y = r.y + 26 + i * 79
            self.text(name, r.x + 44, y + 8, 21, GOLD if some else DIM, True)
            self.text(title or "Not made yet", r.x + 44, y + 38, 15, PALE if title else DIM)
            for j, (key, words) in enumerate(some):
                b, got = pygame.Rect(r.x + 250 + j * 224, y, 212, 70), key in seen
                self.shade(b, (90, 140, 255) if got else (255, 255, 255), 46 if got else 12)
                pygame.draw.rect(self.s, GOLD if got else (84, 96, 136), b, 1)
                self.text(words if got else "?", b.centerx, b.y + 24, 16 if got else 22, PALE if got else DIM, got, True)


class Controls(Scene):
    def paint(self):
        self.heading("Controls")
        draw_controls(self, pygame.Rect(W // 2 - 340, 110, 680, 520))


def draw_controls(h, r):
    h.frame(r, 22, corners=True)
    for i, (what, how) in enumerate(CONTROLS):
        y = r.y + 36 + i * ((r.h - 70) // len(CONTROLS))
        h.text(what, r.x + 50, y, 18, PALE, True)
        h.text(how, r.right - 50, y, 18, GOLD, False, False, True)


class Settings(Scene):
    def paint(self):
        self.heading("Settings")
        r = pygame.Rect(W // 2 - 340, 96, 680, 560)
        self.frame(r, 22, corners=True)
        now = settings.now
        rows = (("Battle speed", "How fast people move and hit", f"{now['speed']}x", self.speed),
                ("Difficulty", settings.HARD[now["hard"]][1], settings.HARD[now["hard"]][0], self.harder),
                ("Text speed", "How fast people's words appear", settings.TEXT[now["text"]], self.text_speed),
                ("Grid lines", "Lines between the tiles", "On" if now["grid"] else "Off", lambda: self.flip("grid")),
                ("Pixel art", "Turn off for smooth, painted art", "On" if now["pixels"] else "Off", lambda: self.look("pixels")),
                ("Lighting", "Glow, soft edges and light in the air", "On" if now["light"] else "Off", lambda: self.look("light")),
                ("Full screen", "F11 does this too", "On" if now["fullscreen"] else "Off", self.app.flip_full))
        for i, (what, more, value, act) in enumerate(rows):
            y = r.y + 34 + i * 72
            self.text(what, r.x + 50, y, 21, PALE, True)
            self.text(more, r.x + 50, y + 30, 15, DIM)
            self.button(pygame.Rect(r.right - 200, y + 2, 150, 46), act, True, False, 19, value)

    def speed(self):
        settings.now["speed"] = settings.SPEEDS[(settings.SPEEDS.index(settings.now["speed"]) + 1) % len(settings.SPEEDS)]
        settings.save()

    def harder(self):
        """From the next fight on."""
        settings.now["hard"] = (settings.now["hard"] + 1) % len(settings.HARD)
        settings.save()

    def text_speed(self):
        settings.now["text"] = (settings.now["text"] + 1) % len(settings.TEXT)
        settings.save()

    def look(self, k):
        """Draw everything again in the new look."""
        self.flip(k)
        art.forget()
        self.app.pictures.clear()

    def flip(self, k):
        settings.now[k] = not settings.now[k]
        settings.save()


class Wheel(Scene):
    """All 24 classes. Point at one to see what it needs."""
    MIDDLE, RADII, WIDE = (440, 396), ((150, 120), (262, 202), (362, 288)), (98, 112, 118)

    def __init__(self, app):
        super().__init__(app)
        self.chosen = (0, 0)
        self.over = None

    def where(self, ring, i):
        a = math.radians(i * 45 + (22.5 if ring == 1 else 0) - 90)
        rx, ry = self.RADII[ring]
        return round(self.MIDDLE[0] + rx * math.cos(a)), round(self.MIDDLE[1] + ry * math.sin(a))

    def key(self, k):
        ring, i = self.chosen
        if k in (pygame.K_LEFT, pygame.K_RIGHT):
            self.chosen = ring, (i + (1 if k == pygame.K_RIGHT else -1)) % 8
        elif k in (pygame.K_UP, pygame.K_DOWN):
            self.chosen = max(0, min(2, ring + (1 if k == pygame.K_UP else -1))), i
        else:
            super().key(k)

    def pick(self, c):
        self.chosen = c

    def paint(self):
        self.shade(pygame.Rect(0, 0, W, H), (6, 10, 24), 190)
        self.heading("Classes")
        look = self.over or self.chosen
        lit = classes.chain(*look)
        up = set(classes.leads(*look))
        for ring in (1, 2):
            for i in range(8):
                for n in classes.needs(ring, i):
                    on = (ring, i) in lit and n in lit
                    after = (ring, i) in up and n == look
                    pygame.draw.line(self.s, GOLD if on else GREEN if after else (62, 78, 120), self.where(*n), self.where(ring, i), 4 if on else 3 if after else 1)
        self.over = None
        for ring, (_, row) in enumerate(classes.RINGS):
            for i, (name, _) in enumerate(row):
                r = pygame.Rect(0, 0, self.WIDE[ring], 36)
                r.center = self.where(ring, i)
                c = (ring, i)
                if self.button(r, lambda c=c: self.pick(c), True, c == look, 14, name):
                    self.over = c
                if c not in lit and c not in up:
                    self.shade(r.inflate(-4, -4), INK, 95)
                elif c == look or c in lit:
                    pygame.draw.rect(self.s, GOLD, r.inflate(4, 4), 2)
        self.details(look, pygame.Rect(886, 110, 366, 570))

    def details(self, c, r):
        self.frame(r, 22, corners=True)
        x, wide = r.x + 34, r.w - 68
        self.text(classes.name(*c), x, r.y + 34, 32, GOLD, True)
        job = JOBS.get(classes.name(*c))
        self.text(classes.RINGS[c[0]][0] + " class" + ("" if c[0] == 0 else ", locked" if not job else ""), x, r.y + 76, 17, BLUE)
        job = JOBS.get(classes.name(*c))
        if not job:
            im = art.class_figure(classes.name(*c), (230, 230))
            self.s.blit(im, im.get_rect(midbottom=(r.centerx, r.y + 346)))
            self.text("Requires", x, r.y + 366, 18, GOLD, True)
            for i, o in enumerate(classes.needs(*c)):
                self.text(f"{classes.name(*o)} level {classes.unlock(c[0])}", x, r.y + 396 + i * 28, 18, PALE, True)
            self.text("Not in the game yet", x, r.bottom - 60, 15, DIM)
            return
        y = self.wrap(classes.text(*c), x, r.y + 118, wide, 18) + 18
        if job:
            self.text("Skills", x, y, 18, GOLD, True)
            step = 23 if c[0] == 0 else 20
            for i, (need, sk) in enumerate(job.skills):
                self.text(sk.name, x + 4, y + 28 + i * step, 16, PALE)
                self.text(f"Level {need}", r.right - 34, y + 29 + i * step, 14, DIM, False, False, True)
            y += 28 + step * len(job.skills) + 12
        if c[0]:
            self.text("Requires", x, y, 18, GOLD, True)
            for i, o in enumerate(classes.needs(*c)):
                self.text(f"{classes.name(*o)} level {classes.unlock(c[0])}", x + 4, y + 28 + i * 24, 16, PALE, True)
            y += 84
        if c[0] == 2:
            return
        self.text("Unlocks", x, y, 18, GOLD, True)
        for i, o in enumerate(classes.leads(*c)):
            other = next(classes.name(*n) for n in classes.needs(*o) if n != c)
            w = self.text(classes.name(*o), x + 4, y + 30 + i * 26, 16, PALE, True)
            self.text(f"with {other} {classes.unlock(o[0])}", x + w + 14, y + 31 + i * 26, 14, DIM)
