"""Getting about: the world map, the town, people talking, and title cards."""
import pygame

from . import art, lowbridge
from .hud import BLUE, DIM, GOLD, GREEN, INK, PALE, RED, H, W
from .lowbridge import FOES, PLACES, TOWN
from .menus import Scene
from .rules import WEATHER

PACE = 4.2              # tiles a second on the world map


class WorldMap(Scene):
    def __init__(self, app, still, news=()):
        super().__init__(app)
        self.still, self.story, self.news = still, app.story, list(news)
        self.at = tuple(map(float, PLACES[self.story.at].pos))
        self.steps, self.stops, self.way = [], [], "down"

    # ---- walking
    def go(self, place):
        if self.steps:
            return
        if place == self.story.at:
            return self.arrive()
        route = self.story.route(place)
        if route:
            self.stops = route
            self.leg()

    def leg(self):
        self.steps = lowbridge.road(self.story.at, self.stops[0])

    def update(self, dt):
        super().update(dt)
        left = dt * PACE
        while self.steps and left > 0:
            (x, y), (tx, ty) = self.at, self.steps[0]
            dx, dy = tx - x, ty - y
            far = abs(dx) + abs(dy)
            self.way = "right" if dx > 0 else "left" if dx < 0 else "down" if dy > 0 else "up" if dy < 0 else self.way
            if far <= left:
                self.at, left = (float(tx), float(ty)), left - far
                self.steps.pop(0)
                if not self.steps:
                    self.reach()
            else:
                self.at, left = (x + (dx > 0) * left - (dx < 0) * left, y + (dy > 0) * left - (dy < 0) * left), 0

    def reach(self):
        st = self.story
        st.at = self.stops.pop(0)
        if st.at in st.trouble:
            self.stops = []
            self.app.keep()
            return self.app.wild(st.at)
        if self.stops:
            return self.leg()
        st.stir()
        self.app.keep()
        if PLACES[st.at].kind == "town":
            self.app.town()

    def arrive(self):
        """Do whatever there is to do here."""
        st, p = self.story, PLACES[self.story.at]
        if p.kind == "town":
            self.app.town()
        elif st.at in st.trouble or st.at in st.done:
            self.app.wild(st.at)
        else:
            self.app.fight(p.id)

    def key(self, k):
        if self.news:
            if k in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
                self.close_news()
        elif k == pygame.K_ESCAPE:
            self.app.title()
        elif k == pygame.K_c:
            self.app.camp()
        elif k in (pygame.K_RETURN, pygame.K_SPACE) and not self.steps:
            self.arrive()

    # ---- drawing
    def paint(self):
        self.still.show(self.s, self.t)
        st, over = self.story, None
        for p in PLACES.values():
            if not st.open(p.id):
                continue
            x, y = self.still.at(*p.pos)
            r = pygame.Rect(x - 46, y - 34, 92, 64)
            trouble, new = p.id in st.trouble, p.id not in st.done
            col = BLUE if p.kind == "town" else RED if trouble else GOLD if new else GREEN
            ring = pygame.Rect(0, 0, 62, 32)
            ring.center = x, y
            if r.collidepoint(self.mouse):
                over = p
                ring.inflate_ip(10, 6)
            pygame.draw.ellipse(self.s, INK, ring.inflate(4, 4), 5)
            pygame.draw.ellipse(self.s, col, ring, 3)
            if trouble and p.id != st.at:
                im = art.sprite(FOES[p.foes[0]][2], "", "down", (80, 62))
                self.s.blit(im, im.get_rect(midbottom=(x, y + 6)))
            if not self.steps:
                self.buttons.append((r, lambda p=p: self.go(p.id)))
        x, y = self.still.at(*self.at)
        who = st.party[0]
        im = art.sprite(who.art, who.job, self.way, (110, 84))
        pygame.draw.ellipse(self.s, (6, 8, 12), (x - 19, y - 9, 38, 20))
        self.s.blit(im, im.get_rect(midbottom=(x, y + 7)))
        for p in PLACES.values():           # names go over everything
            if st.open(p.id):
                x, y = self.still.at(*p.pos)
                new = p.id not in st.done and p.kind != "town"
                wide = art.font(15, True).size(p.name)[0] + 22
                tag = pygame.Rect(x - wide // 2, y + 20, wide, 25)
                self.shade(tag, INK, 170)
                pygame.draw.rect(self.s, GOLD if new else (92, 104, 142), tag, 1)
                self.text(p.name, x, tag.y + 2, 15, GOLD if new else PALE, True, True)
        self.top()
        self.card(over or PLACES[st.at])
        if self.news:
            self.results()

    def top(self):
        r = pygame.Rect(20, 16, 760, 44)
        self.frame(r, 12)
        w = self.text("Lowbridge Hills", r.x + 24, r.y + 10, 18, GOLD, True)
        self.text(self.story.goal(), r.x + 44 + w, r.y + 12, 16)
        self.button(pygame.Rect(W - 292, 18, 130, 40), self.app.camp, not self.steps, False, 16, "Camp")
        self.button(pygame.Rect(W - 152, 18, 130, 40), self.app.title, True, False, 16, "Title")

    def card(self, p):
        st, here = self.story, p.id == self.story.at
        r = pygame.Rect(20, H - 142, 470, 122)
        self.frame(r, 16, corners=True)
        self.text(p.name, r.x + 28, r.y + 16, 22, GOLD, True)
        done, trouble = p.id in st.done, p.id in st.trouble
        words = "Enemies are blocking the road." if trouble else p.text if p.kind == "town" or not done else "Cleared. You can still find fights here."
        self.wrap(words, r.x + 28, r.y + 48, 290 if here else 410, 15)
        if p.weather:
            self.text(f"Weather: {WEATHER[p.weather][0]}", r.x + 28, r.bottom - 32, 13, BLUE, True)
        if here and not self.steps:
            act = "Enter" if p.kind == "town" else "Random Fight" if done else "Fight"
            self.button(pygame.Rect(r.right - 152, r.y + 42, 130, 42), self.arrive, True, False, 15, act)


class Talk(Scene):
    """People talking, in front of a picture of where they are."""

    def __init__(self, app, still, lines, then):
        super().__init__(app)
        self.still, self.lines, self.then, self.line = still, lines, then, 0

    def handle(self, e):
        if e.type == pygame.MOUSEMOTION:
            self.mouse = e.pos
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 or e.type == pygame.KEYDOWN and e.key in (pygame.K_SPACE, pygame.K_RETURN):
            self.line += 1
            if self.line >= len(self.lines):
                self.then()

    def paint(self):
        self.still.show(self.s, self.t)
        self.draw_talk()


class Town(Scene):
    def __init__(self, app, still):
        super().__init__(app)
        self.still, self.story = still, app.story

    def key(self, k):
        if k == pygame.K_ESCAPE:
            self.app.map()
        else:
            super().key(k)

    def talk(self, who):
        st = self.story
        key = f"{who}{st.part}"
        first, again = TOWN[st.part][who]
        self.app.say(self.still, again if key in st.talked else first, self.app.town)
        st.talked.add(key)
        self.app.keep()

    def paint(self):
        self.still.show(self.s, self.t)
        st = self.story
        who = st.people()
        r = pygame.Rect(W - 372, 90, 340, 186 + 86 * len(who))
        self.frame(r, 20, corners=True)
        self.text("Lowbridge", r.centerx, r.y + 24, 30, GOLD, True, True)
        for i, w in enumerate(who):
            b = pygame.Rect(r.x + 26, r.y + 78 + i * 86, r.w - 52, 78)
            self.button(b, lambda w=w: self.talk(w))
            box = pygame.Rect(b.x + 9, b.y + 9, 60, 60)
            pygame.draw.rect(self.s, (30, 46, 90), box)
            face = {"joss": "wanderer"}.get(w, w)
            im = art.portrait(face, (82, 82) if face == "wanderer" else (130, 130))
            self.s.blit(im, box, pygame.Rect(max(0, im.get_width() - 60) // 2, 0, 60, 60))
            pygame.draw.rect(self.s, GOLD, box, 1)
            self.text(w.capitalize(), box.right + 16, b.y + 14, 20, PALE, True)
            new = f"{w}{st.part}" not in st.talked
            self.text("New" if new else "Talk", box.right + 16, b.y + 42, 15, GREEN if new else DIM, new)
        self.button(pygame.Rect(r.x + 26, r.bottom - 92, 138, 46), self.app.camp, True, False, 16, "Camp")
        self.button(pygame.Rect(r.right - 164, r.bottom - 92, 138, 46), self.app.map, True, False, 16, "World Map")


class Card(Scene):
    """Words on a black screen."""

    def __init__(self, app, title, more, then):
        super().__init__(app)
        self.title, self.more, self.then = title, more, then

    def handle(self, e):
        if self.t > .8 and (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 or e.type == pygame.KEYDOWN and e.key in (pygame.K_SPACE, pygame.K_RETURN)):
            self.then()

    def draw(self):
        self.s.fill((0, 0, 0))
        self.buttons, self.blocks = [], []
        k = min(1, max(0, (self.t - .5) / 1.6))
        col = lambda c: tuple(round(v * k / .1) // 10 for v in c)
        self.text(self.title, W // 2, 284, 64, col(GOLD), True, True)
        self.text(self.more, W // 2, 372, 26, col(PALE), False, True)
