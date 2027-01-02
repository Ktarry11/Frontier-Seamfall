"""Getting about: the world map, the town, people talking, and title cards."""
import math
import random
import re

import pygame

from . import art, gear, lowbridge, names
from .hud import BLUE, DIM, GOLD, GREEN, INK, PALE, RED, H, W
from .lowbridge import PLACES, TOWN
from .menus import Scene
from .party import EVERY, FACES
from .rules import MAX_SIDE, WEATHER
from .scenario import LOOKS_LIKE, SPEAKERS

PACE = 190              # how far you walk in a second on the world map


class WorldMap(Scene):
    def __init__(self, app, news=()):
        super().__init__(app)
        self.story, self.news = app.story, list(news)
        self.at = tuple(map(float, PLACES[self.story.at].pos))
        self.steps, self.stops, self.way = [], [], "down"
        self.region = PLACES[self.story.at].region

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
            if self.steps[0] is None:               # onto the next map
                self.region = PLACES[self.stops[0]].region
                self.at, self.steps = lowbridge.EXITS[self.region, PLACES[self.story.at].region][0], self.steps[1:]
            (x, y), (tx, ty) = self.at, self.steps[0]
            far = math.dist(self.at, self.steps[0])
            if abs(tx - x) > .3:
                self.way = "right" if tx > x else "down"
            if far <= left:
                self.at, left = (float(tx), float(ty)), left - far
                self.steps.pop(0)
                if not self.steps:
                    self.reach()
            else:
                self.at, left = (x + (tx - x) * left / far, y + (ty - y) * left / far), 0

    def reach(self):
        st = self.story
        st.at = self.stops.pop(0)
        if st.at in st.trouble:
            self.stops = []
            self.app.keep()
            return self.app.wild(st.at, True)
        if self.stops:
            return self.leg()
        st.stir()
        self.app.keep()
        if PLACES[st.at].kind != "wild":
            self.app.town(st.at)

    def arrive(self):
        """Do whatever there is to do here."""
        st, p = self.story, PLACES[self.story.at]
        if p.kind != "wild":
            self.app.town(p.id)
        elif st.at in st.trouble or st.at in st.done:
            self.app.wild(st.at)
        else:
            self.app.fight(p.id)

    def key(self, k):
        if self.news or self.found:
            if k in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
                self.close_news()
        elif k == pygame.K_ESCAPE:
            self.app.title()
        elif k == pygame.K_c:
            self.app.camp()
        elif k in (pygame.K_RETURN, pygame.K_SPACE) and not self.steps:
            self.arrive()

    # ---- drawing
    def flag(self, x, y, col, lit=False):
        """A flag on a pole, waving a little."""
        up = 42 if lit else 38
        pygame.draw.ellipse(self.s, (16, 18, 14), (x - 9, y - 4, 20, 9))
        pygame.draw.line(self.s, INK, (x, y), (x, y - up), 5)
        pygame.draw.line(self.s, (226, 214, 180), (x, y), (x, y - up), 2)
        wave = [math.sin(self.t * 4 + i * .9 + x) * 2 * i / 3 for i in range(5)]
        top = [(x + 1 + i * 6, y - up + 1 + w) for i, w in enumerate(wave)]
        low = [(x + 1 + i * 6, y - up + 18 + w) for i, w in enumerate(wave)]
        shape = top + low[::-1]
        pygame.draw.polygon(self.s, col, shape)
        pygame.draw.polygon(self.s, INK, shape, 2)
        pygame.draw.aalines(self.s, tuple(min(255, c + 70) for c in col), False, [(px, py + 2) for px, py in top])

    def badge(self, x, y):
        """A town: a small house on a round badge."""
        y -= 14
        pygame.draw.circle(self.s, INK, (x, y), 21)
        pygame.draw.circle(self.s, (38, 62, 120), (x, y), 19)
        pygame.draw.circle(self.s, GOLD, (x, y), 19, 2)
        pygame.draw.polygon(self.s, (240, 232, 210), [(x - 12, y), (x, y - 11), (x + 12, y)])
        pygame.draw.rect(self.s, (240, 232, 210), (x - 8, y, 16, 10))
        pygame.draw.rect(self.s, (38, 62, 120), (x - 2, y + 3, 5, 7))

    def paint(self):
        picture = lowbridge.picture(self.story, self.region)
        self.s.blit(art.world_map(picture, (W, H)), (0, 0))
        st, over = self.story, None
        here = lambda p: PLACES[p].region == self.region and st.open(p)
        for a, b in lowbridge.ROADS:                # beads along every road you can use
            if st.open(a) and st.open(b) and self.region in (PLACES[a].region, PLACES[b].region):
                if not here(a):
                    a, b = b, a
                run, last = 0, PLACES[a].pos
                for p in lowbridge.road(a, b):
                    if p is None:
                        break
                    run += math.dist(p, last)
                    last = p
                    if run >= 19 and min(math.dist(p, PLACES[a].pos), math.dist(p, PLACES[b].pos)) > 16:
                        run = 0
                        at = round(p[0]), round(p[1])
                        pygame.draw.circle(self.s, (28, 24, 20), at, 6)
                        pygame.draw.circle(self.s, (206, 204, 196), at, 4)
                        pygame.draw.circle(self.s, (255, 255, 250), (at[0] - 1, at[1] - 1), 2)
        for p in sorted(PLACES.values(), key=lambda p: p.pos[1]):
            if not here(p.id):
                continue
            x, y = p.pos
            r = pygame.Rect(x - 40, y - 46, 80, 84)
            trouble, new = p.id in st.trouble, p.id not in st.done
            if r.collidepoint(self.mouse):
                over = p
            if p.kind != "wild":
                self.badge(x, y)
            else:
                self.flag(x, y, (214, 62, 52) if trouble else (236, 176, 52) if new else (52, 92, 206), over is p)
            if not self.steps:
                self.buttons.append((r, lambda p=p: self.go(p.id)))
        x, y = round(self.at[0]), round(self.at[1])
        who = st.party[0]
        hop = abs(math.sin(self.t * 11)) * 3 if self.steps else 0
        sailing = self.steps and {st.at, self.stops[0]} <= lowbridge.AFLOAT
        im = art.prop("ship", (74, 76)) if sailing else art.sprite(who.art, who.job, self.way, (84, 66))
        if sailing:                         # it rocks, and it points the way it's going
            im = pygame.transform.rotate(pygame.transform.flip(im, True, False) if self.way == "right" else im, 3 * math.sin(self.t * 5))
            hop = 0
        side = 0 if self.steps else -20
        pygame.draw.ellipse(self.s, (10, 12, 10), (x + side - 14, y - 6, 28, 13))
        self.s.blit(im, im.get_rect(midbottom=(x + side, y + 4 - hop)))
        wanted = {q.place for q in lowbridge.QUESTS.values() if st.quest(q) == "open"}
        for a, b in lowbridge.ROADS:            # the way to the other map
            if st.open(a) and st.open(b) and self.region in (PLACES[a].region, PLACES[b].region) and PLACES[a].region != PLACES[b].region:
                there = b if here(a) else a
                (x, y), (ax, ay) = lowbridge.EXITS[self.region, PLACES[there].region]
                words = f"To {lowbridge.region_name(st, PLACES[there].region)}".replace("To The", "To the")
                r = pygame.Rect(x - 90, y - 24, 180, 48)
                hop = abs(math.sin(self.t * 3)) * 3
                arrow = lambda grow: [(x + ax * (16 + hop + grow), y + ay * (16 + hop + grow)), *((x + ax * (hop - grow) + ay * k * (15 + grow * 1.3), y + ay * (hop - grow) + ax * k * (15 + grow * 1.3)) for k in (-1, 1))]
                pygame.draw.polygon(self.s, INK, arrow(3))
                pygame.draw.polygon(self.s, GOLD, arrow(0))
                self.outlined(words, min(W - 100, max(100, x)), y - 22 if ay > 0 else y + 4 if ay else y + 20, 15, GOLD if r.collidepoint(self.mouse) else PALE)
                if not self.steps:
                    self.buttons.append((r, lambda there=there: self.go(there)))
        for p in [p for p in PLACES.values() if here(p.id)]:           # names go over everything
            if st.open(p.id) and st.boss(p.id):
                self.outlined("Boss", p.pos[0] + 34, p.pos[1] - 52, 15, RED)
            if st.open(p.id) and (p.id in wanted or st.can_explore(p.id)):
                hop = abs(math.sin(self.t * 3)) * 5
                self.outlined("!" if p.id in wanted else "?", p.pos[0] - 16, p.pos[1] - 50 - hop, 26, GOLD if p.id in wanted else BLUE)
            if st.open(p.id):
                new = p.id not in st.done and p.kind == "wild"
                self.outlined(p.name, p.pos[0], p.pos[1] + 9, 15, GOLD if new else PALE)
        self.top()
        self.card(over or PLACES[st.at])
        if self.news or self.found:
            self.results()

    def top(self):
        r = pygame.Rect(20, 16, 760, 44)
        self.frame(r, 12)
        w = self.text(lowbridge.region_name(self.story, self.region), r.x + 24, r.y + 10, 18, GOLD, True)
        self.text(names.fill(self.story.goal()), r.x + 44 + w, r.y + 12, 16)
        if self.story.part:
            self.button(pygame.Rect(W - 432, 18, 130, 40), self.app.log, True, False, 16, "Quests")
        self.button(pygame.Rect(W - 292, 18, 130, 40), self.app.camp, not self.steps, False, 16, "Camp")
        self.button(pygame.Rect(W - 152, 18, 130, 40), self.app.title, True, False, 16, "Title")

    def card(self, p):
        st, here = self.story, p.id == self.story.at
        r = pygame.Rect(W - 490 if self.region == "sky" else 20, H - 142, 470, 122)
        self.frame(r, 16, corners=True)
        self.text(p.name, r.x + 28, r.y + 16, 22, GOLD, True)
        done, trouble = p.id in st.done, p.id in st.trouble
        words = "Enemies are blocking the road." if trouble else lowbridge.about(self.story, p.id) if p.kind != "wild" or not done else "Cleared. You can still find fights here."
        self.wrap(words, r.x + 28, r.y + 48, 290 if here else 410, 15)
        x = r.x + 28
        if p.weather:
            x += self.text(f"Weather: {WEATHER[p.weather][0]}", x, r.bottom - 32, 13, BLUE, True) + 16
        wild, big = st.wild(p.id), st.boss(p.id)
        if big:
            self.text(f"Boss: {big.name}", x, r.bottom - 32, 13, RED, True)
        elif done and wild:
            room = (r.right - 166 if here and not self.steps and st.can_explore(p.id) else r.right - 20) - x
            n = next((n for n in range(len(wild), 0, -1) if art.font(13, True).size(f"Monsters: {', '.join(wild[:n])} +9")[0] < room), 1)
            self.text(f"Monsters: {', '.join(wild[:n])}" + (f" +{len(wild) - n}" if n < len(wild) else ""), x, r.bottom - 32, 13, GOLD, True)
        if here and not self.steps:
            act = "Enter" if p.kind != "wild" else "Random Fight" if done else "Fight"
            look, big = st.can_explore(p.id), st.boss(p.id)
            if big and not trouble:
                self.button(pygame.Rect(r.right - 152, r.y - 50, 152, 44), lambda: self.app.boss(p.id), True, True, 15, "Fight the Boss")
            self.button(pygame.Rect(r.right - 152, r.y + (16 if look else 42), 130, 40), self.arrive, True, False, 15, act)
            if look:
                self.button(pygame.Rect(r.right - 152, r.y + 62, 130, 40), lambda: self.app.explore(p.id), True, True, 15, "Explore")


class Talk(Scene):
    """People talking, in front of a picture of where they are."""

    def __init__(self, app, still, lines, then):
        super().__init__(app)
        self.still, self.lines, self.then, self.line = still, lines, then, 0

    def handle(self, e):
        if e.type == pygame.MOUSEMOTION:
            self.mouse = e.pos
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 or e.type == pygame.KEYDOWN and e.key in (pygame.K_SPACE, pygame.K_RETURN):
            if self.hurry():
                return
            self.line += 1
            if self.line >= len(self.lines):
                self.then()

    def paint(self):
        who, words, *_ = self.lines[min(self.line, len(self.lines) - 1)]
        self.still.show(self.s, self.t, ((self.line_key(), words), who, words))
        self.draw_talk()


def im_big(face):
    """Newer portraits have more of the person in them, so they're drawn smaller to match."""
    return art.portrait_size(face)[1] > 300


class Town(Scene):
    def __init__(self, app, still, place="town"):
        super().__init__(app)
        self.still, self.story, self.place, self.told = still, app.story, place, []

    def key(self, k):
        if k == pygame.K_ESCAPE:
            self.app.map()
        else:
            super().key(k)

    def back(self, told=()):
        self.app.town(self.place)
        self.app.scene.told = list(told)

    def talk(self, who):
        st = self.story
        key = f"{who}{st.part if self.place != 'town' else st.era}"
        job = st.business(who) if key in st.talked or self.place != "town" else None
        if self.place != "town" and key not in st.talked:
            job = None
        gone = next((k for k in lowbridge.chapter2.THEN if f"chose {k}" in st.talked), None)
        if who == "nell" and gone and "gone nell" not in st.talked:
            st.talked |= {"gone nell", "after nell"}
            self.app.keep()
            return self.app.say(self.still, list(lowbridge.chapter2.NELL["ask" if gone == "ask" else ""]), self.back)
        end = next((w for w in ("truth", "secret") if f"chose {w}" in st.talked), None)
        if end and who in lowbridge.chapter1.AFTER and f"after {who}" not in st.talked:
            st.talked.add(f"after {who}")
            self.app.keep()
            return self.app.say(self.still, list(lowbridge.chapter1.AFTER[who][end]), self.back)
        hand = st.hand(who)
        if hand:
            st.talked |= {f"{hand} {who}", key}
            self.app.keep()
            return self.app.say(self.still, list(lowbridge.side.GIVE[hand][who]), self.back)
        if job:
            q, stage = job
            if stage == "won":
                return self.app.say(self.still, list(q.thanks), lambda: self.paid(q))
            return self.app.say(self.still, list(q.ask), lambda: self.take(q))
        if self.place != "town":
            first, again = lowbridge.FOLK[self.place][who]
            self.app.say(self.still, list(again if key in st.talked else first), self.back)
            st.talked.add(key)
            self.app.keep()
            return
        key = f"{who}{st.era}"
        first, again = TOWN[st.era][who]
        self.app.say(self.still, again if key in st.talked else first, self.app.town)
        st.talked.add(key)
        self.app.keep()

    def take(self, q):
        """A new quest. It might put somewhere on your map."""
        self.story.talked |= {f"took {q.id}"} | ({f"found {q.place}"} if q.place else set())
        self.app.keep()
        self.back([f"New quest: {q.name}"])

    def paid(self, q):
        told = self.story.finish(q)
        self.app.keep()
        self.back([f"Finished: {q.name}", *told])

    def paint(self):
        self.still.show(self.s, self.t)
        st = self.story
        who, home = st.people(self.place), self.place in lowbridge.TOWNS
        step = 86 if len(who) < 5 else 72                # a full house sits closer together
        r = pygame.Rect(W - 372, 90 if len(who) < 4 else 50 if len(who) < 5 else 24, 340, (238 if home else 184) + step * len(who))
        self.frame(r, 20, corners=True)
        self.text(PLACES[self.place].name, r.centerx, r.y + (24 if home else 30), 30 if home else 23, GOLD, True, True)
        for i, words in enumerate(self.told):
            self.outlined(words, 420, 60 + i * 34, 24, GOLD)
        for i, w in enumerate(who):
            b = pygame.Rect(r.x + 26, r.y + 78 + i * step, r.w - 52, step - 8)
            self.button(b, lambda w=w: self.talk(w))
            box = pygame.Rect(b.x + 9, b.y + (step - 68) // 2, 60, 60)
            pygame.draw.rect(self.s, (30, 46, 90), box)
            face = FACES.get(w, w)
            im = art.portrait(face, (82, 82) if im_big(face) else (130, 130))
            if im:
                self.s.blit(im, box, pygame.Rect(max(0, im.get_width() - 60) // 2, 0, 60, 60))
            else:
                self.s.blit(art.head(*LOOKS_LIKE[w], box.size), box)
            pygame.draw.rect(self.s, GOLD, box, 1)
            self.text(names.you if w == "joss" else SPEAKERS.get(w) or w.capitalize(), box.right + 16, b.y + (14 if step > 80 else 8), 20, PALE, True)
            new = f"{w}{st.part if self.place != 'town' else st.era}" not in st.talked or w in lowbridge.chapter1.AFTER and "house" in st.done and f"after {w}" not in st.talked
            job = None if new else st.business(w)
            hand = st.hand(w)
            word, col = ("New", GREEN) if new else ("Quest" if job[1] == "new" else "Quest done", GOLD) if job else (lowbridge.side.HANDS[hand], GOLD) if hand else ("Talk", DIM)
            self.text(word, box.right + 16, b.y + (42 if step > 80 else 36), 15, col, word != "Talk")
        if home:
            self.button(pygame.Rect(r.x + 26, r.bottom - 144, 138 if st.part else r.w - 52, 46), self.app.shop, True, False, 16, "Shop")
        if st.part and home:
            self.button(pygame.Rect(r.right - 164, r.bottom - 144, 138, 46), self.app.hire, True, False, 16, "Hire")
        self.button(pygame.Rect(r.x + 26, r.bottom - 92, 138, 46), self.app.camp, True, False, 16, "Camp")
        self.button(pygame.Rect(r.right - 164, r.bottom - 92, 138, 46), self.app.map, True, False, 16, "World Map")


class Hire(Scene):
    """People with no story of their own, looking for work."""

    def __init__(self, app, still):
        super().__init__(app)
        self.still, self.story = still, app.story

    def key(self, k):
        if k == pygame.K_ESCAPE:
            self.app.town(self.app.where)
        else:
            super().key(k)

    @staticmethod
    def cost(p):
        return 60 + 40 * p.level

    def take(self, p):
        if self.story.room and self.story.gold >= self.cost(p):
            self.story.gold -= self.cost(p)
            self.story.join(p)
            self.app.keep()

    def paint(self):
        self.still.show(self.s, self.t)
        party = self.story.party
        r = pygame.Rect(W - 592, 60, 560, 600)
        self.frame(r, 20, corners=True)
        self.text("Hire", r.x + 34, r.y + 22, 30, GOLD, True)
        self.text(f"{self.story.gold} gold", r.centerx, r.y + 32, 18, GOLD, True, True)
        self.text(f"Squad {len(party)} of {MAX_SIDE}", r.right - 34, r.y + 34, 17, PALE, False, False, True)
        full, room = len(party) >= MAX_SIDE, self.story.room
        here = self.story.for_hire()
        for i, p in enumerate(here):
            b = pygame.Rect(r.x + 26, r.y + 82 + i * 108, r.w - 52, 100)
            self.shade(b, (255, 255, 255), 14)
            box = pygame.Rect(b.x + 10, b.y + 10, 80, 80)
            pygame.draw.rect(self.s, (30, 46, 90), box)
            self.s.blit(art.face(p.unit((0, 0)), box.size), box)
            pygame.draw.rect(self.s, GOLD, box, 1)
            self.text(p.name, box.right + 16, b.y + 8, 20, PALE, True)
            self.text(f"{p.job}   Level {p.level}", box.right + 16, b.y + 37, 16, GOLD)
            s = p.stats()
            self.text(f"Health {s['hp']}   Attack {s['atk']}   Magic {s['mag']}   Speed {s['speed']}", box.right + 16, b.y + 64, 14, DIM)
            self.button(pygame.Rect(b.right - 104, b.y + 14, 92, 38), lambda p=p: self.take(p), room and self.story.gold >= self.cost(p), False, 15, "Hire")
            self.text(f"{self.cost(p)} gold", b.right - 58, b.y + 62, 15, GOLD if self.story.gold >= self.cost(p) else RED, True, True)
        if not here:
            self.text("Nobody's looking for work. Come back after a fight.", r.centerx, r.y + 200, 17, DIM, False, True)
        self.text("Your squad and your camp are both full." if not room else "Your squad is full, so they'll wait at camp." if full else "New people turn up after each fight.", r.x + 34, r.bottom - 54, 15, DIM)
        self.button(pygame.Rect(r.right - 150, r.bottom - 66, 120, 44), lambda: self.app.town(self.app.where), True, False, 16, "Back")


class Shop(Scene):
    """Weapons, armor and accessories. Everything says who can use it."""
    TABS = ("weapon", "shield", "armor", "accessory", "sell")
    WORDS = {"weapon": "Weapons", "shield": "Shields", "armor": "Armor", "accessory": "Accessories", "sell": "Sell"}

    def __init__(self, app, still):
        super().__init__(app)
        self.still, self.story, self.tab, self.at = still, app.story, "weapon", 0

    def key(self, k):
        if k == pygame.K_ESCAPE:
            self.app.town(self.app.where)
        else:
            super().key(k)

    def turn(self, tab):
        self.tab, self.at = tab, 0

    def page(self, by):
        self.at = max(0, self.at + by)

    def buy(self, item):
        cost = lowbridge.choices.price(self.story, item, self.app.where)
        if self.story.gold >= cost:
            self.story.gold -= cost
            self.story.put(item.id)
            self.app.keep()

    def sell(self, item):
        if self.story.bag.get(item.id):
            self.story.put(item.id, -1)
            self.story.gold += item.price // 2
            self.app.keep()

    def paint(self):
        self.still.show(self.s, self.t)
        self.shade(pygame.Rect(0, 0, W, H), (6, 10, 24), 120)
        st, r = self.story, pygame.Rect(170, 30, 940, 660)
        self.frame(r, 22, corners=True)
        self.text("Shop", r.x + 40, r.y + 24, 32, GOLD, True)
        self.text(f"{st.gold} gold", r.right - 44, r.y + 34, 21, GOLD, True, False, True)
        for i, tab in enumerate(self.TABS):
            self.button(pygame.Rect(r.x + 150 + i * 116, r.y + 26, 112, 42), lambda tab=tab: self.turn(tab), True, tab == self.tab, 14, self.WORDS[tab])
        selling = self.tab == "sell"
        rows = [gear.ITEMS[i] for i in st.bag] if selling else [i for i in st.stock(self.app.where) if i.slot == self.tab]
        if not rows:
            self.text("You have nothing spare to sell." if selling else "Nothing today.", r.centerx, r.y + 260, 18, DIM, False, True)
        for i, item in enumerate(rows[self.at:self.at + 6]):
            b = pygame.Rect(r.x + 30, r.y + 88 + i * 82, r.w - 60, 76)
            self.shade(b, (255, 255, 255), 30 if b.collidepoint(self.mouse) else 12)
            self.s.blit(gear.icon(item), (b.x + 14, b.y + 12))
            w = self.text(item.name, b.x + 80, b.y + 6, 19, PALE, True)
            self.text(item.text, b.x + 96 + w, b.y + 11, 14, BLUE, True)
            who = ", ".join(p.name for p in st.party if item.fits(p.job))
            self.text(f"Fits {who}" if who else "Nobody in your squad can use this", b.x + 80, b.y + 32, 14, GREEN if who else DIM)
            if item.skill:
                self.text(f"Teaches {item.skill.name}: {item.skill.text}", b.x + 80, b.y + 52, 14, GOLD)
            own = st.bag.get(item.id, 0)
            if own:
                self.text(f"You have {own}", b.right - 236, b.y + 28, 14, DIM, False, False, True)
            price = item.price // 2 if selling else lowbridge.choices.price(st, item, self.app.where)
            ok = selling or st.gold >= price
            self.text(f"{price} gold", b.right - 124, b.y + 27, 17, GOLD if ok else RED, True, False, True)
            self.button(pygame.Rect(b.right - 110, b.y + 18, 98, 40), lambda item=item: (self.sell if selling else self.buy)(item), ok, False, 16, "Sell" if selling else "Buy")
        if len(rows) > 6:
            self.button(pygame.Rect(r.x + 40, r.bottom - 62, 120, 42), lambda: self.page(-6), self.at > 0, False, 15, "Previous")
            self.button(pygame.Rect(r.x + 170, r.bottom - 62, 120, 42), lambda: self.page(6), self.at + 6 < len(rows), False, 15, "Next")
        self.button(pygame.Rect(r.right - 164, r.bottom - 62, 124, 42), lambda: self.app.town(self.app.where), True, False, 16, "Back")


class Choose(Scene):
    """Something only you can decide."""

    def __init__(self, app, still, title, rows, then):
        super().__init__(app)
        self.still, self.title, self.rows, self.then = still, title, rows, then

    def key(self, k):
        if k != pygame.K_ESCAPE:
            super().key(k)

    def paint(self):
        self.still.show(self.s, self.t)
        self.shade(pygame.Rect(0, 0, W, H), (4, 6, 14), 120)
        r = pygame.Rect(W // 2 - 320, 230, 640, 120 + 74 * len(self.rows))
        self.frame(r, 22, corners=True)
        self.text(self.title, W // 2, r.y + 30, 25, GOLD, True, True)
        for i, (words, key) in enumerate(self.rows):
            self.button(pygame.Rect(W // 2 - 210, r.y + 92 + i * 74, 420, 60), lambda key=key: self.then(key), True, False, 20, words)


class Log(Scene):
    """Every quest you've been given, and everybody who remembers you."""
    at, people = 0, False

    def turn(self, people):
        self.at, self.people = 0, people

    def folk(self, r):
        """Who remembers you, what for, and whether they're glad."""
        rows = lowbridge.choices.remembered(self.app.story)[::-1]
        if not rows:
            self.text("Nobody yet. They will.", r.centerx, r.y + 260, 18, DIM, False, True)
        for i, (who, good, did) in enumerate(rows[self.at * 6:self.at * 6 + 6]):
            b = pygame.Rect(r.x + 34, r.y + 96 + i * 76, r.w - 68, 68)
            self.shade(b, (110, 220, 140) if good else (240, 90, 80), 20)
            pygame.draw.rect(self.s, GREEN if good else RED, (b.x, b.y, 4, b.h))
            lost = f"forgot {who}" in self.app.story.talked
            w = self.text(who, b.x + 20, b.y + 9, 19, DIM if lost else PALE, True)
            self.text("They don't know who you are any more." if lost else did, b.x + 20, b.y + 38, 15, DIM)
            if lost:
                pygame.draw.line(self.s, (8, 8, 12), (b.x + 14, b.y + 23), (b.x + 28 + w, b.y + 20), 8)
        return len(rows), 6

    def page(self, by):
        self.at = max(0, self.at + by)

    def key(self, k):
        if k == pygame.K_ESCAPE:
            self.app.map()
        else:
            super().key(k)

    def paint(self):
        st = self.app.story
        self.s.blit(art.world_map(lowbridge.picture(st, PLACES[st.at].region), (W, H)), (0, 0))
        self.shade(pygame.Rect(0, 0, W, H), (6, 10, 24), 150)
        r = pygame.Rect(210, 30, 860, 660)
        self.frame(r, 22, corners=True)
        self.text("People" if self.people else "Quests", r.x + 44, r.y + 26, 32, GOLD, True)
        for i, words in enumerate(("Quests", "People")):
            self.button(pygame.Rect(r.right - 300 + i * 132, r.y + 26, 124, 40), lambda i=i: self.turn(bool(i)), True, self.people == bool(i), 16, words)
        if self.people:
            many, each = self.folk(r)
            return self.pages(r, many, each)
        rows = [(q, st.quest(q)) for q in lowbridge.QUESTS.values() if st.quest(q) in ("open", "won", "done")]
        rows.sort(key=lambda x: ("won", "open", "done").index(x[1]))
        if not rows:
            self.text("Nobody's asked you for anything yet. Talk to people.", r.centerx, r.y + 260, 18, DIM, False, True)
        for i, (q, stage) in enumerate(rows[self.at * 5:self.at * 5 + 5]):
            b = pygame.Rect(r.x + 34, r.y + 92 + i * 88, r.w - 68, 80)
            self.shade(b, (255, 255, 255), 6 if stage == "done" else 16)
            self.text(q.name, b.x + 20, b.y + 10, 20, DIM if stage == "done" else PALE, True)
            who = names.fill(SPEAKERS.get(q.giver) or q.giver.capitalize())
            words = "Done" if stage == "done" else f"Go back to {who}." if stage == "won" else names.fill(q.goal)
            self.wrap(words, b.x + 20, b.y + 42, b.w - 170, 15, DIM if stage == "done" else BLUE)
            self.text({"won": "Finished", "open": "To do", "done": "Done"}[stage], b.right - 20, b.y + 28, 16, {"won": GREEN, "open": GOLD, "done": DIM}[stage], True, False, True)
        left = sum(st.open(p) and st.can_explore(p) for p in PLACES)
        if left:
            self.text(f"Places you haven't explored yet: {left}", r.x + 44, r.y + 70, 14, GREEN)
        self.pages(r, len(rows), 5)

    def pages(self, r, many, each):
        if many > each:
            self.button(pygame.Rect(r.x + 40, r.bottom - 66, 124, 44), lambda: self.page(-1), self.at > 0, False, 16, "Previous")
            self.button(pygame.Rect(r.x + 176, r.bottom - 66, 124, 44), lambda: self.page(1), (self.at + 1) * each < many, False, 16, "Next")
        self.button(pygame.Rect(r.right - 164, r.bottom - 66, 124, 44), self.app.map, True, False, 16, "Back")


class NameIt(Scene):
    """Type a name."""

    def __init__(self, app, title, more, now, then, face):
        super().__init__(app)
        self.title, self.more, self.name, self.then, self.face_of = title, more, now, then, face

    def key(self, k):
        pass

    def handle(self, e):
        if e.type == pygame.KEYDOWN:
            if e.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.done()
            elif e.key == pygame.K_BACKSPACE:
                self.name = self.name[:-1]
            elif len(self.name) < names.LONGEST and getattr(e, "unicode", "") and (e.unicode.isalpha() or e.unicode in " -'"):
                self.name += e.unicode
        else:
            super().handle(e)

    @property
    def problem(self):
        name = self.name.strip()
        return "" if names.good(name) else "Somebody already has that name." if name in names.TAKEN else "Type a name."

    def done(self):
        if not self.problem:
            self.then(self.name.strip())

    def paint(self):
        self.shade(pygame.Rect(0, 0, W, H), (4, 6, 14), 150)
        r = pygame.Rect(W // 2 - 330, 170, 660, 360)
        self.frame(r, 22, corners=True)
        self.text(self.title, W // 2, r.y + 28, 30, GOLD, True, True)
        box = pygame.Rect(r.x + 50, r.y + 96, 180, 180)
        pygame.draw.rect(self.s, (30, 46, 90), box)
        self.s.blit(self.face_of(box.size), box)
        pygame.draw.rect(self.s, GOLD, box, 3)
        line = pygame.Rect(r.x + 262, r.y + 120, 346, 58)
        pygame.draw.rect(self.s, (10, 16, 36), line)
        pygame.draw.rect(self.s, GOLD, line, 2)
        w = self.text(self.name, line.x + 16, line.y + 10, 28, PALE, True)
        if self.t % 1 < .55:
            pygame.draw.rect(self.s, GOLD, (line.x + 20 + w, line.y + 12, 3, 34))
        self.wrap(self.problem or self.more, line.x, line.bottom + 14, line.w, 15, RED if self.problem else DIM)
        self.button(pygame.Rect(line.x, r.bottom - 84, 200, 48), self.done, not self.problem, True, 18, "Done")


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
        for i, words in enumerate(re.split(r"(?<=\.) (?=[A-Z])", self.more)):          # a sentence to a line
            self.text(words, W // 2, 372 + i * 38, 26, col(PALE), False, True)


class OnTheRadio(Scene):
    """The voice that isn't Walter's. First it talks in the dark, and then you see the page that he's reading from."""
    PAPER, BLACK = (233, 226, 206), (20, 18, 22)

    def __init__(self, app, before, after, then):
        super().__init__(app)
        st = app.story
        people = st.party + st.rest
        self.names = [(p.name if p.id != "joss" else names.you, p.job if p.hired else "") for p in people][:16]
        fill = lambda w: w.format(you=names.you, many={n: w for n, w in enumerate("none one two three four five six seven eight nine ten eleven twelve".split())}.get(len(people), str(len(people))))
        self.steps = [("say", fill(w)) for w in before] + [("name", i) for i in range(len(self.names))] + [("cross", "")] + [("say", w) for w in after]
        self.then, self.at, self.since = then, 0, 0.0

    def update(self, dt):
        super().update(dt)
        self.since += dt
        if self.steps[self.at][0] == "name" and self.since > .55:               # the names keep coming, whether you like it or not
            self.on()

    def on(self):
        self.at, self.since = self.at + 1, 0.0
        if self.at >= len(self.steps):
            self.at = len(self.steps) - 1
            self.then()

    def handle(self, e):
        if (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 or e.type == pygame.KEYDOWN and e.key in (pygame.K_SPACE, pygame.K_RETURN)) and self.since > .35:
            kind, words = self.steps[self.at]
            if kind == "say" and self.since * 26 < len(words):
                self.since = len(words) / 26            # the first click finishes the line
            elif kind != "cross" or self.since > 1.6:
                self.on()

    def draw(self):
        self.buttons, self.blocks = [], []
        kind, words = self.steps[self.at]
        if kind == "say":
            self.s.fill((6, 7, 10))
            rng = random.Random(int(self.t * 14))
            for _ in range(70):                         # static
                y = rng.randrange(H)
                pygame.draw.line(self.s, (rng.randrange(12, 26),) * 3, (rng.randrange(W), y), (rng.randrange(W), y))
            glow = 60 + round(24 * math.sin(self.t * 5))
            pygame.draw.circle(self.s, (glow * 2, glow, 20), (W // 2, 250), 7)
            self.text(words[:round(self.since * 26)], W // 2, 350, 30, (226, 220, 204), False, True)
            return
        self.s.fill(self.PAPER)
        for y in range(90, H, 62):
            pygame.draw.line(self.s, (214, 205, 182), (150, y), (W - 150, y))
        shown = words if kind == "name" else len(self.names) - 1
        two = len(self.names) > 8
        for i, (name, job) in enumerate(self.names[:shown + 1]):
            x, y = (210 + i // 8 * 450 if two else 420), 102 + i % 8 * 62
            w = self.text(name, x, y, 36, self.BLACK, True)
            if job:
                self.text(job, x + w + 16, y + 15, 18, (120, 108, 96))
            if kind == "cross":                         # one long stroke each, top to bottom
                k = min(1, max(0, self.since * 9 - i) / 2)
                if k:
                    pygame.draw.line(self.s, self.BLACK, (x - 12, y + 26), (x - 12 + (w + 24) * k, y + 22), 9)
        if kind == "cross" and self.since > 1.6:
            self.text("Click to continue", W - 180, H - 46, 15, (130, 118, 104))


class TheNinth(Scene):
    """Nye's register. Everybody's in it, and then some of them aren't."""
    INK_ = (34, 30, 40)

    def __init__(self, app, names_, alive, then):
        super().__init__(app)
        self.rows, self.alive, self.then, self.lost = names_, alive, then, lowbridge.chapter5.EVERYBODY - alive

    def handle(self, e):
        if (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 or e.type == pygame.KEYDOWN and e.key in (pygame.K_SPACE, pygame.K_RETURN)):
            if self.t > 9.5:
                self.then()
            elif self.t > 1:
                self.t = 9.6                # straight to the number

    def draw(self):
        self.buttons, self.blocks = [], []
        self.s.blit(art.clouds("night", (W, H)), (0, 0))
        self.shade(pygame.Rect(0, 0, W, H), (6, 8, 18), 120)
        r = pygame.Rect(W // 2 - 330, 60, 660, 470)
        pygame.draw.rect(self.s, (226, 220, 204), r)
        pygame.draw.rect(self.s, (120, 106, 84), r, 3)
        self.text("The Ninth Ring", r.x + 40, r.y + 24, 30, self.INK_, True)
        for i, (words, here) in enumerate(self.rows):
            y = r.y + 82 + i * 41
            pygame.draw.line(self.s, (200, 190, 168), (r.x + 36, y + 32), (r.right - 36, y + 32))
            gone = 0 if here else min(1, max(0, (self.t - 2.4 - i * .55) / 1.1))       # they fade, the way that ink does
            col = tuple(round(a + (b - a) * gone * .86) for a, b in zip(self.INK_, (226, 220, 204)))
            self.text(words, r.x + 44, y, 24, col)
        if self.t > 7.6:
            self.text(f"{lowbridge.chapter5.EVERYBODY} people lived there. {self.alive} got off.", W // 2, 566, 28, PALE, True, True)
        if self.t > 9.5:
            self.text(f"{self.lost} didn't.", W // 2, 610, 28, GOLD, True, True)
            self.text("Click to continue", W - 180, H - 40, 15, DIM)


class Evolving(Scene):
    """A monster grows up: what it was goes white, and then there's what it is now."""

    def __init__(self, app, p, old, then):
        super().__init__(app)
        self.p, self.old, self.then = p, old, then

    def handle(self, e):
        if self.t > 2.6 and (e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 or e.type == pygame.KEYDOWN and e.key in (pygame.K_SPACE, pygame.K_RETURN)):
            self.then()

    def paint(self):
        self.s.fill((6, 10, 24))
        k, at = self.t, (W // 2, 500)
        glow = max(0, 1 - abs(k - 1.5) / 1.1)
        for i in range(5, 0, -1):
            pygame.draw.circle(self.s, tuple(round(c * (.25 + glow) * (6 - i) / 9) for c in (120, 170, 255)), (at[0], 350), round(70 + i * 46 * (.5 + glow)))
        new = k > 1.5
        im = art.sprite(self.p.art if new else self.old, self.p.job, "left", (420, 340) if new else (340, 270)).copy()
        white = min(255, round(255 * glow * 1.15))
        im.fill((white, white, white, 0), special_flags=pygame.BLEND_RGBA_ADD)
        self.s.blit(im, im.get_rect(midbottom=at))
        if k > 2.2:
            self.text(f"{self.p.name} is now a {self.p.job}", W // 2, 540, 36, GOLD, True, True)
            self.text(f"Learned {EVERY[self.p.job].skills[-1][1].name}", W // 2, 594, 19, BLUE, True, True)
