"""Acting. People walk in, look round, talk to each other, and then things happen.

None of this touches the fight. It only moves the pictures, and everybody's back where the rules put them when it ends.
Each scene is a generator, so it reads from top to bottom like a script: walk, wait, look. Clicking skips to the end of it.

Every fight gets a sensible opening without being told. CUES is for anything better than that."""
import math
import random

import pygame

from .rules import DIRS, LANDMARKS, direction
from .shapes import edge

WALK = 5.2                      # tiles a second
CLOSE = 1.4                     # how far the camera leans in

# fight -> line -> what happens just before it's said. Line -1 is before anybody walks in.
#   "foes"                everybody else turns up          "leader"   only the one who matters
#   "there"               they're all standing there already
#   "look"                the squad looks round            "shake"    the ground moves
#   ("!", who)            a sign over somebody's head: ! ? ... or ;   who can also be "all" or "them"
#   ("go", who, to)       walks up to somebody, or "ahead", or "back"
#   ("away", who)         turns their back
CUES = {
    "buckets": {0: ["foes"], 3: [("go", "rusk", "ahead")], 5: [("?", "kieran")], 7: [("...", "kieran")], 10: [("go", "joss", "ahead")]},
    "dam": {0: ["leader"], 2: [("...", "tarek")], 5: [("...", "gunnar")], 6: ["foes"]},
    "ward": {0: ["foes"], 2: [("...", "freja")], 4: [("go", "marit", "ahead")], 6: [("go", "freja", "ahead")]},
    "friday": {4: ["foes"], 7: [("go", "joss", "ahead")], 10: [("...", "joss")], 12: [("?", "kieran")]},
    "press4": {0: ["leader", ("!", "percy")], 3: [("go", "tarek", "ahead")], 7: ["foes"]},
    "hunters": {0: ["foes"], 1: [("?", "joss")], 2: [("!", "isla")], 6: [("...", "freja")]},
    "orchard4": {0: ["look"], 5: ["shake", "foes"]},
    "ridge": {0: ["look"], 1: ["foes"], 6: [("!", "martin")], 7: [("...", "freja")]},
    "cadets": {0: ["foes"], 1: [("go", "joss", "ahead")], 4: [("...", "jory")]},
    "pines4": {0: ["leader"], 3: [("go", "joss", "ahead")], 7: [("...", "joss")], 8: ["foes"]},
    "hill4": {0: ["look"], 4: ["leader"], 5: [("!", "joss")], 7: [("go", "freja", "ahead")], 13: ["foes"]},
    "dock5": {0: ["leader"], 2: [("go", "tarek", "ahead")], 3: [("...", "vael")], 7: ["foes"], 8: [("...", "vael")]},
    "chain5": {0: ["leader"], 2: [("go", "irrik", "ahead")], 4: [("...", "joss")], 7: ["foes"]},
    "weigh5": {0: ["leader"], 3: [("go", "freja", "ahead")], 5: [("go", "tarek", "ahead")], 8: ["foes"]},
    "roost5": {0: ["leader"], 3: [("!", "tarek")], 8: ["foes", ("go", "joss", "ahead")]},
    "archive5": {0: ["leader"], 3: [("go", "tarek", "ahead")], 4: [("...", "quill")], 8: ["foes"]},
    "drop5": {0: ["shake"], 1: [("?", "joss")], 3: ["shake"], 5: ["foes"], 6: ["shake"], 9: [("go", "joss", "ahead")]},
    "gate5": {1: ["leader"], 2: [("go", "joss", "ahead")], 4: [("go", "freja", "ahead")], 7: ["foes"]},
    "eighth5": {0: ["leader"], 3: [("go", "tarek", "ahead")], 4: [("...", "henrik")], 8: ["foes"]},
    "under5": {0: ["look"], 1: [("go", "tarek", "ahead")], 2: [("!", "joss")], 8: ["shake", "leader"], 10: ["foes"]},
    "lancers5": {1: ["foes"], 4: [("go", "freja", "ahead")], 5: [("go", "drast", "ahead")]},
    "spire5": {0: ["leader"], 1: [("go", "joss", "ahead")], 4: [("go", "freja", "ahead")], 9: [("...", "theron")], 10: ["foes"]},
    "tenth5": {0: ["look"], 2: [("go", "tarek", "ahead")], 4: ["foes"]},
    "seller5": {0: ["leader"], 3: [("go", "tarek", "ahead")], 5: ["foes"]},
    "kitchen5": {0: [("!", "freja")], 2: [("go", "freja", "ahead")], 3: ["foes"]},
    "vault5": {0: ["look"], 2: ["shake", "foes"]},
    "nest5": {0: ["look"], 3: ["foes"]},
    "ford": {4: [("go", "oliver", "wyatt")], 7: ["look", ("?", "oliver")], 8: ["foes", ("go", "hugo", "ahead")], 10: [("...", "oliver")]},
    "orchard": {0: ["foes"], 2: [("go", "hugo", "ahead")]},
    "pines": {2: [("...", "wyatt")], 3: ["foes"]},
    "quarry": {0: ["look"], 2: [("...", "wyatt")], 4: [("go", "hugo", "ahead")]},
    "hill": {-1: ["there"], 3: [("go", "hugo", "ahead")]},
    "road": {0: ["look"], 2: [("?", "joss")]},          # the rest of this one changes with what was saved on the hill
    "mill": {0: [("!", "all")], 3: [("?", "freja")], 6: [("go", "joss", "ahead")]},
    "chapel": {1: [("!", "joss")], 5: ["look"], 6: ["shake", "foes"]},
    "hunt": {0: ["leader"], 5: [("...", "tarek")], 6: ["foes"]},
    "cave": {5: ["look"], 6: ["shake", "foes"]},
    "graves": {1: ["look"], 3: ["shake", "foes"]},
    "pass": {1: [("?", "joss")], 8: [("...", "all")], 9: [("go", "joss", "ahead")]},
    "mast": {2: [("...", "joss")], 8: [("go", "joss", "ahead")]},
    "house": {1: [("go", "sophia", "saoirse")], 8: [("...", "all")], 11: [("go", "tarek", "ahead")]},
    "steps": {1: [("?", "tarek")], 8: [("go", "pasang", "ahead")], 9: [("!", "joss")]},
    "white": {0: ["look"], 5: [("!", "pasang"), "look"], 7: ["foes"]},
    "paper": {1: [("go", "joss", "ahead")], 7: [("!", "all")], 9: [("?", "saoirse")], 11: [("!", "saoirse")], 13: [("go", "freja", "fiona")]},
    "tents": {7: [("...", "joss")], 9: [("go", "pasang", "back"), ("away", "pasang")], 12: [("go", "freja", "graham")]},
    "sheds": {3: [("go", "joss", "ahead")], 7: [("go", "freja", "anselm")]},
    "night": {1: [("!", "all")], 4: [("!", "freja"), ("go", "freja", "yusuf")], 6: [("...", "joss")]},
    "letters": {0: [("go", "pasang", "ahead")], 1: [("?", "joss")], 4: [(";", "pasang")], 8: ["look"]},
    "lake": {1: [("?", "joss")], 3: [("!", "them")], 5: [("go", "freja", "ahead")], 7: [("...", "tarek")]},
    "three": {0: ["foes"], 5: [("...", "joss")], 8: [("!", "them")], 9: [("go", "joss", "ahead")], 11: [("go", "freja", "joss")], 13: [("go", "pasang", "joss")]},
    "street": {0: ["look"], 3: ["look"], 5: [("go", "freja", "ahead")], 7: ["shake", "foes"]},
    "gate": {4: [(";", "pasang")], 6: [(";", "pasang")], 7: [("?", "all")], 9: [("...", "freja")]},
    "bridge": {1: [("?", "tarek")], 6: [("go", "joss", "ahead")], 8: [("go", "pasang", "joss")]},
    "sled": {0: ["look"], 4: ["foes"]},
    "spring": {0: ["look"], 1: ["leader"], 4: ["shake", "foes"]},
    "garden": {0: ["look"], 4: [("!", "karim"), ("go", "karim", "boss")]},
    "school": {0: ["look"], 3: ["look"], 4: ["shake", "foes"]},
    "rope": {0: ["look"], 2: [("!", "tarek"), "foes"]},
    "hollow": {0: ["look"], 2: ["leader"], 3: ["shake", "foes"]},
    "nest": {4: ["shake", "foes"]},
    "cellar": {0: ["look"], 2: ["look"], 3: ["shake", "foes"]},
    "boiler": {1: [("?", "joss")], 3: [("go", "tarek", "greta")], 4: ["shake", "foes"]},
    "signal": {0: [("...", "all")], 3: ["foes"]},
    "strongroom": {0: ["look"], 3: ["foes"]},
    "under": {0: ["look"], 1: [("?", "tarek")], 2: [("!", "all")], 4: [("go", "jory", "joss")], 8: ["shake", "foes"]},
    "quay": {0: ["foes"], 2: [("?", "joss")], 6: [("go", "tarek", "ahead")], 8: [("...", "all")], 9: [("go", "edric", "ahead"), ("go", "joss", "ahead")]},
    "toll": {0: ["look"], 1: ["leader"], 3: [("...", "hester")], 4: [("...", "all")], 5: [("go", "freja", "hester")], 6: [("away", "hester")], 8: ["foes"]},
    "beacon": {0: ["look"], 1: [("!", "joss")], 3: [("!", "isla")], 4: ["foes"], 7: [("go", "freja", "ahead")], 9: [("...", "all")]},
    "knots": {0: ["look"], 1: [("go", "joss", "ahead")], 2: [("...", "freja")], 4: ["leader"], 7: [("go", "freja", "lucan")], 8: [("...", "lucan")], 10: [("away", "lucan"), "foes"]},
    "whale": {1: ["look"], 2: ["foes"], 3: [("!", "freja")], 5: [("!", "all")], 6: [("go", "joss", "ahead")], 9: [("go", "kieran", "ahead")], 10: [("?", "freja")], 13: [("?", "joss")], 14: ["look"], 15: [("...", "all")], 16: [("away", "colin")]},
    "deck": {0: ["look"], 1: [("?", "joss")], 2: ["shake", "foes"], 3: [("go", "bastian", "ahead")], 7: [("...", "bastian")], 9: [("...", "all")]},
    "steps3": {0: ["look"], 2: ["foes"], 3: [("!", "joss")], 5: [("?", "freja")], 8: [("...", "corwin")]},
    "library": {0: ["look"], 1: [("!", "maren")], 2: [("go", "tarek", "maren")], 6: ["foes"], 8: [("go", "lucan", "ahead")], 9: [("...", "joss")]},
    "tombs": {0: ["look"], 1: [("?", "all")], 2: ["foes"], 3: [("go", "jory", "edric")], 9: [("...", "edric")], 11: [("...", "all")], 12: [("go", "jory", "back")]},
    "thaw": {0: [("?", "joss")], 1: [("!", "salvador")], 3: ["shake", "look"], 4: [("go", "hester", "ahead")], 6: [("...", "hester")], 7: ["shake", "foes"]},
    "record": {0: ["look"], 1: [("go", "maren", "ahead")], 2: ["foes"], 4: [("...", "joss")], 7: [("go", "bastian", "ahead")], 10: [("go", "tarek", "ahead")]},
    "boats": {0: ["look"], 2: [("!", "freja")], 4: [("...", "all"), "foes"]},
    "light": {0: ["look"], 4: ["shake", "foes"]},
    "quarry3": {0: ["look"], 3: [("!", "tarek")], 4: ["shake", "foes"]},
    "pearl": {0: ["look"], 3: ["shake", "foes"]},
    "hold": {0: ["look"], 4: [("?", "ruby"), "foes"], 5: [("!", "joss")]},
    "ducks": {0: ["look"], 1: [("!", "dev")], 2: [("...", "all")], 5: [("go", "dev", "ahead")], 6: ["foes"]},
    "reef": {0: ["look"], 2: ["leader"], 4: ["shake", "foes"]},
    "ribs": {0: ["look"], 3: [("!", "all")], 4: ["shake", "foes"]},
    "oldroom": {0: ["look"], 2: ["look"], 5: ["shake", "foes"]},
    "vault": {0: ["look"], 2: ["foes"], 3: [("!", "all")]},
    "crane": {0: [("go", "teo", "ahead")], 2: [("?", "joss")], 4: ["foes"]},
}


class Stage:
    """One scene on the map. Kinds: "open" before a fight, "after" it, and "aside" for a word in the middle."""

    def __init__(self, screen, kind):
        self.s, self.b, self.kind = screen, screen.b, kind
        self.r = random.Random(f"{screen.fight.id} {kind}")
        self.hidden, self.face, self.at = set(), {}, {}
        self.signs, self.hops, self.walking = [], {}, set()
        self.title = self.quake = self.dt = 0.0
        self.gen, self.last = None, None
        self.cues = CUES.get(screen.fight.id, {}) if kind == "open" else {}
        self.full = kind != "aside"                 # black bars, and everybody acting
        for u in self.b.units:
            self.at[u.id] = u.pos
        if self.full:
            screen.flat, screen.plain = False, True
            screen.zoom = CLOSE
        if kind == "open":
            self.run(self.opening())
        elif kind == "after":
            self.run(self.ending())
        else:
            self.say(0)

    # ---- running it
    @property
    def busy(self):
        return self.gen is not None

    def run(self, gen):
        self.gen = gen
        self.step(0)

    def step(self, dt):
        self.dt = dt
        try:
            next(self.gen)
        except StopIteration:
            self.gen = None

    def update(self, dt):
        self.signs = [[t + dt, *rest] for t, *rest in self.signs if t + dt < 1.5]
        self.hops = {k: t + dt for k, t in self.hops.items() if t + dt < .3}
        self.title, self.quake = max(0, self.title - dt), max(0, self.quake - dt)
        if self.gen:
            self.step(dt)

    def finish(self):
        """Skip to the end of whatever's happening."""
        for _ in range(3000):
            if not self.gen:
                break
            self.step(9)
        self.signs, self.title, self.quake = [], 0, 0

    def close(self):
        """Everybody back where the rules say they are."""
        s = self.s
        if self.full:
            s.old, s.fade = s.s.copy(), .22
            s.zoom, s.plain = 1.0, False
            for u in self.b.units:
                s.view[u.id] = [*map(float, u.pos), float(self.b.tile(u.pos).h)]
        s.stage = None

    # ---- the script's words
    def wait(self, secs):
        while secs > 0:
            yield
            secs -= self.dt

    def who(self, name):
        if name == "all":
            return [u for u in self.cast if u.side == "squad"]
        if name == "them":
            return [u for u in self.cast if u.side == "foe"]
        return [u for u in self.cast if u.id == name]

    @property
    def cast(self):
        return [u for u in self.b.units if u.id not in self.hidden and u.id not in self.s.gone and u not in self.s.bench and (u.up or self.s.hp.get(u.id, 0) > 0)]

    def sign(self, us, mark):
        self.signs += [[-.07 * i, u.id, mark] for i, u in enumerate(us)]

    def look_to(self, u, p):
        self.face[u.id] = direction(self.at[u.id], p, self.face.get(u.id, u.facing))

    def camera(self, p, fast=False):
        """Lean towards a tile, leaving room for the words underneath."""
        x, y = self.s.spot(*p, self.b.tile((round(p[0]), round(p[1]))).h)
        self.s.cam_to = [x, y + 20]
        if fast:
            self.s.cam = list(self.s.cam_to)

    def way(self, a, b):
        """The tiles from one place to another. People on the stage don't get in each other's way."""
        seen, todo = {a: None}, [a]
        while todo:
            p = todo.pop(0)
            if p == b:
                out = [p]
                while seen[out[-1]]:
                    out.append(seen[out[-1]])
                return out[::-1]
            for dx, dy in DIRS.values():
                q = p[0] + dx, p[1] + dy
                if q not in seen and self.b.inside(q) and not self.b.tile(q).solid and abs(self.b.tile(q).h - self.b.tile(p).h) <= 2:
                    seen[q] = p
                    todo.append(q)
        return [b]

    def walk(self, ways, apart=.22, follow=None):
        """Several people at once, one setting off after another. Each way is a list of tiles."""
        t, left = 0.0, dict(ways)
        for id, way in ways.items():
            self.place(id, way[0])
        late = {id: i * apart for i, id in enumerate(ways)}
        while left:
            for id, way in list(left.items()):
                at = (t - late[id]) * WALK
                if at < 0:
                    continue
                self.hidden.discard(id)
                if at >= len(way) - 1:
                    self.place(id, way[-1])
                    self.walking.discard(id)
                    del left[id]
                    continue
                i, f = int(at), at - int(at)
                (x0, y0), (x1, y1) = way[i], way[i + 1]
                h0, h1 = self.b.tile(way[i]).h, self.b.tile(way[i + 1]).h
                self.s.view[id] = [x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, h0 + (h1 - h0) * f]
                self.face[id] = direction(way[i], way[i + 1])
                self.walking.add(id)
                if id == follow:
                    x, y = self.s.spot(*self.s.view[id])
                    self.s.cam_to = [x, y + 20]
            yield
            t += self.dt

    def place(self, id, p):
        self.at[id] = p
        self.s.view[id] = [*map(float, p), float(self.b.tile(p).h)]

    def edge(self, home, far, back):
        """Somewhere at the side of the map to come in from: a good walk, but not a long one."""
        b, out = self.b, []
        for x, y in edge(b):
            if y >= b.d // 2 if back else y <= b.d // 2:
                way = self.way((x, y), home)
                if way[0] == (x, y):
                    out.append((abs(len(way) - far), self.r.random(), (x, y)))
        return min(out)[2] if out else home

    def gather(self, us, near):
        """Somewhere further in for everybody to stand, with room between them."""
        b = self.b
        taken = [self.at[u.id] for u in b.units if u not in us]
        mid = min(((x, y) for x in range(b.w) for y in range(b.d) if not b.tile((x, y)).solid and b.tile((x, y)).kind != "water"),
                  key=lambda q: (abs(q[0] - (near[0] + b.w / 2) / 2) + abs(q[1] - b.d * .66) + 9 * (self.way(near, q)[0] != near), q))
        spots, out = [], {}
        for x in range(b.w):
            for y in range(b.d):
                q = x, y
                if (x + y - sum(mid)) % 2 == 0 and not b.tile(q).solid and b.tile(q).kind != "water" and all(math.dist(q, p) > 2.5 for p in taken) and y > b.d // 2 - 1:
                    spots.append((math.dist(q, mid), q))
        for u in us:
            spot = next((s for s in sorted(spots) if self.way(near, s[1])[0] == near), None)
            if spot:
                spots.remove(spot)
            out[u.id] = spot[1] if spot else u.pos
        return out

    def look_round(self, us, times=2):
        for _ in range(times):
            for u in us:
                self.face[u.id] = self.r.choice([d for d in DIRS if d != self.face.get(u.id, u.facing)])
                yield from self.wait(.1)
            yield from self.wait(.3)

    def step_up(self, u, to):
        """Walks up to somebody, or a bit ahead of everybody, or a bit away from them."""
        here, taken = self.at[u.id], {self.at[o.id] for o in self.cast if o is not u}
        foes, mates = self.who("them") or self.b.side("foe"), [o for o in self.who("all") if o is not u]
        if to in ("ahead", "back"):
            p = min((self.at[o.id] for o in foes), key=lambda q: math.dist(q, here))
            want, most = (lambda q: math.dist(q, p) * (1 if to == "ahead" else -1)), 2
        else:
            them = self.who(to)
            if not them:
                return
            p = self.at[them[0].id]
            want, most = (lambda q: abs(math.dist(q, p) - 1)), 6
        ways = []
        for x in range(self.b.w):
            for y in range(self.b.d):
                q = x, y
                if q not in taken and not self.b.tile(q).solid and abs(x - here[0]) + abs(y - here[1]) <= most and self.b.tile(q).kind != "water":
                    way = self.way(here, q)
                    if way[0] == here and len(way) <= most + 2:
                        ways.append((want(q), len(way), q, way))
        if ways:
            yield from self.walk({u.id: min(ways)[3]}, follow=u.id)
        if to != "back" or mates:
            self.look_to(u, p if to != "back" else self.at[mates[0].id])

    def arrive(self, foes):
        """Somebody turns up on the other side, and everybody notices."""
        foes = [u for u in foes if u.id in self.hidden]
        if not foes:
            return
        ways = {u.id: self.way(self.edge(u.pos, 5, False), u.pos) for u in foes}
        first = foes[0]
        self.camera(first.pos)
        yield from self.wait(.25)
        yield from self.walk(ways, .16)
        us = self.who("all")
        for u in foes:
            self.look_to(u, self.at[us[0].id] if us else (u.pos[0], self.b.d))
        for u in us:
            self.look_to(u, first.pos)
        self.sign(us, "!")
        yield from self.wait(.55)

    # ---- the scenes
    def opening(self):
        """The name of the place, then the squad walks in and has a look at it."""
        b, s = self.b, self.s
        lines, them = s.lines, b.side("foe")
        ids = {u.id for u in b.units}
        foes = {u.id for u in them}
        says = [i for i, (w, *_) in enumerate(lines) if w in foes]
        boss = next((u for u in them if u.id == (lines[says[0]][0] if says else b.leader)), None)
        plan = {i: list(some) for i, some in self.cues.items() if i < max(1, len(lines))}
        told = {c if isinstance(c, str) else c[0] for some in plan.values() for c in some}
        if "there" not in told:
            self.hidden |= foes
            if boss and says and says[0] == 0 and "foes" not in self.cues.get(0, ()):
                self.hidden.discard(boss.id)            # they were here first
            elif boss and says and "leader" not in told:
                plan.setdefault(says[0], []).insert(0, "leader")
            if "foes" not in told and lines:
                plan.setdefault(len(lines) - 1, []).append("foes")
        self.plan = plan
        squad = [u for u in b.side("squad") if u not in s.bench]
        waits = [u for u in squad if u.guest and lines and lines[0][0] == u.id and u.id not in ("karim", "tom")]
        walkers = [u for u in squad if u not in waits]
        home = walkers[0].pos
        start = self.edge(home, 8, True)
        spots = self.gather(walkers, home)
        ways = {u.id: self.way(start, spots[u.id]) for u in sorted(walkers, key=lambda u: -len(self.way(start, spots[u.id])))}
        self.hidden |= set(ways)
        for u in waits:
            self.look_to(u, home)
        marks = [(x, y) for x in range(b.w) for y in range(b.d) if b.tile((x, y)).kind in (*LANDMARKS, "mast")]
        there = [u.pos for u in them if u.id not in self.hidden]
        self.camera((marks or there or [(b.w // 2, b.d // 3)])[0], True)
        self.title = 2.6
        yield from self.wait(1.3)
        yield from self.walk(ways, .24, follow=next(iter(ways)))
        yield from self.look_round(walkers, 1)
        if lines:
            yield from self.before(0)
        elif boss:                                  # something big, and nobody has anything clever to say
            self.quake = .9
            yield from self.wait(.5)
            yield from self.arrive([boss])
            self.sign([boss], "!")
            yield from self.arrive(them)
            yield from self.wait(.5)

    def ending(self):
        """It's over. Everybody who can gets up, and comes closer."""
        b, s = self.b, self.s
        says = {w for w, *_ in s.lines}
        for u in b.units:
            if u not in s.bench and (u.side == "squad" or u.id in says) and not u.pal:
                s.gone.discard(u.id)
                s.fading.pop(u.id, None)
                s.hp[u.id] = max(1, s.hp[u.id])
        talking = [u for u in self.cast if u.side == "foe" and u.id in says]
        self.hidden = {u.id for u in b.side("foe") if u not in talking}
        us = self.who("all")
        mid = talking[0] if talking else us[0]
        self.camera(self.at[mid.id])
        yield from self.wait(.4)
        taken, ways = {self.at[mid.id]}, {}
        for u in [x for x in us if x is not mid]:
            near = sorted(((x, y) for x in range(b.w) for y in range(b.d) if not b.tile((x, y)).solid and b.tile((x, y)).kind != "water" and (x, y) not in taken),
                          key=lambda q: (abs(math.dist(q, self.at[mid.id]) - 1.6), q))
            for q in near[:12]:
                way = self.way(self.at[u.id], q)
                if way[0] == self.at[u.id]:
                    ways[u.id] = way[-9:]               # nobody wants to watch a long walk
                    taken.add(q)
                    break
        yield from self.walk(ways, .1)
        for u in us:
            self.look_to(u, self.at[mid.id])
        yield from self.before(0)

    def before(self, i):
        """What happens just before a line, then everybody turns to whoever's saying it."""
        for cue in getattr(self, "plan", {}).get(i, ()):
            kind, *a = (cue,) if isinstance(cue, str) else cue
            if kind == "look":
                yield from self.look_round([u for u in self.who("all")], 2)
            elif kind == "shake":
                self.quake = .8
                yield from self.wait(.5)
            elif kind == "leader":
                lead = self.b.leader or next((u.id for u in self.b.side("foe")), None)
                yield from self.arrive([u for u in self.b.side("foe") if u.id == lead])
            elif kind == "foes":
                yield from self.arrive(self.b.side("foe"))
            elif kind == "go":
                for u in self.who(a[0]):
                    yield from self.step_up(u, a[1])
            elif kind == "away":
                for u in self.who(a[0]):
                    self.face[u.id] = {"up": "down", "down": "up", "left": "right", "right": "left"}[self.face.get(u.id, u.facing)]
            elif kind != "there":
                self.sign(self.who(a[0]), kind)
                yield from self.wait(.4)
        self.turn_to(i)

    def turn_to(self, i):
        """The camera finds whoever's talking. So does everybody else."""
        if i >= len(self.s.lines):
            return
        who, words, *_ = self.s.lines[i]
        u = next(iter(self.who(who)), None)
        if not u:
            return
        self.camera(self.at[u.id])
        if "!" in words or self.last != who:
            self.hops[u.id] = 0.0
        if self.full:
            other = next(iter(self.who(self.last)), None) if self.last != who else None
            other = other or next((o for o in self.cast if o.side != u.side), None) or next((o for o in self.cast if o is not u), None)
            if other:
                self.look_to(u, self.at[other.id])
            turned = {c[1] for c in getattr(self, "plan", {}).get(i, ()) if c[0] == "away"}
            for o in self.cast:
                if o is not u and o.id not in turned:
                    self.look_to(o, self.at[u.id])
        self.last = who

    def say(self, i):
        """On to the next line."""
        self.run(self.before(i))

    # ---- drawing
    def lift(self, id):
        """How far off the ground somebody is: a hop when they speak up, and a bob while they walk."""
        if id in self.hops:
            return -math.sin(math.pi * self.hops[id] / .3) * 9 * self.s.zoom
        return -abs(math.sin(self.s.t * 13)) * 3 * self.s.zoom if id in self.walking else 0

    def draw_signs(self):
        s = self.s
        for t, id, mark in self.signs:
            u = next(u for u in self.b.units if u.id == id)
            if t < 0 or id in self.hidden:
                continue
            x, y = s.middle(*s.view[id])
            big = min(1, t / .12) * (1 + .25 * max(0, 1 - t / .25))
            r = pygame.Rect(0, 0, round((40 if mark == "..." else 30) * big), round(32 * big))
            r.midbottom = x, y - round((86 * u.size + 6) * s.zoom)
            pygame.draw.polygon(s.s, (16, 20, 38), [(r.centerx - 8, r.bottom - 3), (r.centerx + 8, r.bottom - 3), (r.centerx, r.bottom + 11)])
            pygame.draw.rect(s.s, (16, 20, 38), r.inflate(4, 4), border_radius=10)
            pygame.draw.rect(s.s, (246, 244, 234), r, border_radius=9)
            pygame.draw.polygon(s.s, (246, 244, 234), [(r.centerx - 5, r.bottom - 2), (r.centerx + 5, r.bottom - 2), (r.centerx, r.bottom + 7)])
            if t < .1:
                continue
            if mark == "...":
                for k in range(3):
                    pygame.draw.circle(s.s, (50, 60, 96), (r.centerx - 10 + k * 10, r.centery), 3 if t > .15 + k * .2 else 1)
            elif mark == ";":                       # a drop of sweat
                c = r.centerx, r.centery + 3
                pygame.draw.circle(s.s, (72, 150, 226), c, 6)
                pygame.draw.polygon(s.s, (72, 150, 226), [(c[0] - 5, c[1] - 2), (c[0] + 5, c[1] - 2), (c[0], c[1] - 13)])
            else:
                s.text(mark, r.centerx, r.y + 1, 23, (204, 52, 44) if mark == "!" else (44, 96, 190), True, True)

    def draw_frame(self):
        """Black bars, and the name of the place when you walk in."""
        s, w, h = self.s, *self.s.s.get_size()
        pygame.draw.rect(s.s, (4, 5, 10), (0, 0, w, 46))
        pygame.draw.rect(s.s, (4, 5, 10), (0, h - 46, w, 46))
        if self.title > 0:
            a = min(1, self.title / .5, (2.6 - self.title) / .4)
            im = pygame.Surface((w, 120), pygame.SRCALPHA)
            old, s.s = s.s, im
            s.outlined(s.fight.name, w // 2, 18, 46, (246, 222, 160))
            s.s = old
            pygame.draw.line(im, (212, 172, 92), (w // 2 - 170, 92), (w // 2 + 170, 92), 2)
            im.set_alpha(round(255 * max(0, a)))
            s.s.blit(im, (0, 150))
