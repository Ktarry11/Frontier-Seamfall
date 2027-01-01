"""What people do at camp and in town when there's no fight: look about, stretch their legs, and turn to whoever's talking."""
import math
import random

from .rules import DIRS, direction

STROLL = 2.1                    # tiles a second. Nobody's in a hurry
FAR = 2                         # how far anybody goes from where they were


class Life:
    """Stands in for a Stage on a map that isn't a fight, so it has the same few things the drawing asks for."""
    full, quake = False, 0

    def __init__(self, still):
        self.s, self.b = still, still.b
        self.r = random.Random(len(self.b.units) * 7 + self.b.w)
        self.home = {u.id: u.pos for u in self.b.units}
        self.at, self.face = dict(self.home), {u.id: u.facing for u in self.b.units}
        self.rest = {u.id: self.r.uniform(.5, 4) for u in self.b.units}
        self.ways, self.hops, self.hidden = {}, {}, set()       # ways: who -> [tiles, how far along, how fast]
        self.line, self.last = None, None

    # ---- getting about
    def tree(self, a):
        """Every tile you can walk to from here, and the one before it."""
        seen, todo = {a: None}, [a]
        for p in todo:
            for dx, dy in DIRS.values():
                q = p[0] + dx, p[1] + dy
                if q not in seen and self.b.inside(q) and not self.b.tile(q).solid and self.b.tile(q).kind != "water" and abs(self.b.tile(q).h - self.b.tile(p).h) <= 1:
                    seen[q] = p
                    todo.append(q)
        return seen

    def walk(self, id, to, pace=STROLL, late=0):
        seen, way = self.tree(self.at[id]), [to]
        if to not in seen:
            return
        while seen[way[-1]]:
            way.append(seen[way[-1]])
        self.ways[id], self.at[id] = [way[::-1], -late * pace, pace], to       # the tile's theirs from now on

    def enter(self):
        """The squad walks in from the edge, the first time they see a place."""
        ids = [i for i in ("joss", "tarek", "freja", "hugo", "wyatt", "oliver") if i in self.home]
        if not ids:
            return
        seen = self.tree(self.home[ids[0]])

        def far(p):
            n = 0
            while seen[p]:
                p, n = seen[p], n + 1
            return n
        edge = [p for p in seen if p[0] in (0, self.b.w - 1) or p[1] in (0, self.b.d - 1)]
        if not edge:
            return
        start = min(edge, key=lambda p: (abs(far(p) - 7), p))
        for n, i in enumerate(ids):
            self.at[i] = start
            self.s.view[i] = [*map(float, start), float(self.b.tile(start).h)]
            self.hidden.add(i)
            self.walk(i, self.home[i], 4.4, n * .3)
            if i not in self.ways:          # there's no way in, so they're already here
                self.at[i] = self.home[i]
                self.s.view[i] = [*map(float, self.home[i]), float(self.b.tile(self.home[i]).h)]
                self.hidden.discard(i)

    def idle(self, id):
        """Something to do: mostly a look round, sometimes a few steps, and then back again."""
        here, home = self.at[id], self.home[id]
        if self.r.random() < .6:
            near = [p for i, p in self.at.items() if i != id and math.dist(p, here) < 4]
            if near and self.r.random() < .5:           # at somebody
                self.face[id] = direction(here, self.r.choice(near), self.face[id])
            else:
                self.face[id] = self.r.choice([d for d in DIRS if d != self.face[id]])
            self.rest[id] = self.r.uniform(1.2, 3.8)
            return
        taken = {*self.at.values(), *self.home.values()}          # nobody takes your spot while you're up
        spots = [home] if here != home else [p for p in self.tree(home) if p not in taken and abs(p[0] - home[0]) + abs(p[1] - home[1]) <= FAR]
        if spots:
            self.walk(id, self.r.choice(sorted(spots)))
        self.rest[id] = self.r.uniform(2, 6)

    def hear(self, line, who, words):
        """Somebody's talking. They hop, and everybody who's standing still looks at them."""
        if line == self.line:
            return
        self.line = line
        if who not in self.at:
            return
        if who != self.last or "!" in words:
            self.hops[who] = 0.0
        to = self.last if self.last in self.at and self.last != who else min((i for i in self.at if i != who), key=lambda i: (math.dist(self.at[i], self.at[who]), i), default=who)
        self.face[who] = direction(self.at[who], self.at[to], self.face[who])
        for i in self.at:
            if i != who and i not in self.ways:
                self.face[i] = direction(self.at[i], self.at[who], self.face[i])
        self.last = who

    def update(self, dt, talking):
        if not talking:
            self.line = self.last = None
        self.hops = {k: t + dt for k, t in self.hops.items() if t + dt < .3}
        for id, w in list(self.ways.items()):
            way, t, pace = w
            w[1] = t = t + dt * pace
            if t < 0:
                continue
            self.hidden.discard(id)
            i = int(t)
            if i >= len(way) - 1:
                self.s.view[id] = [*map(float, way[-1]), float(self.b.tile(way[-1]).h)]
                del self.ways[id]
                if talking and self.last in self.at and self.last != id:
                    self.face[id] = direction(way[-1], self.at[self.last], self.face[id])
                continue
            (x0, y0), (x1, y1), f = way[i], way[i + 1], t - i
            h0, h1 = self.b.tile(way[i]).h, self.b.tile(way[i + 1]).h
            self.s.view[id] = [x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, h0 + (h1 - h0) * f]
            self.face[id] = direction(way[i], way[i + 1])
        if talking:
            return                          # it's rude to wander off
        for id in self.rest:
            if id not in self.ways:
                self.rest[id] -= dt
                if self.rest[id] <= 0:
                    self.idle(id)

    def lift(self, id):
        if id in self.hops:
            return -math.sin(math.pi * self.hops[id] / .3) * 9 * self.s.zoom
        return -abs(math.sin(self.s.t * 9)) * 2.5 * self.s.zoom if id in self.ways and self.ways[id][1] >= 0 else 0
