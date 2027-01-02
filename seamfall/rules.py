"""The rules of a battle. Nothing in here knows about pygame."""
import heapq
import random
from dataclasses import dataclass, field, replace

from .bonds import BONUS, pair

MAX_SIDE = 6
DIRS = {"down": (0, 1), "left": (-1, 0), "right": (1, 0), "up": (0, -1)}
MOVE_COST = {"water": 2, "mud": 2}
HOUSES = ("inn", "cottage", "hut", "barn", "mill", "store")
LANDMARKS = ("towerdown", "walter", "papermill", "tent", "lodge", "bridge", "bridgecut", "bus", "phonebox", "chapel", "skull", "stones", "crane", "ship", "airship", "statue")
# the same buildings as they are in other towns, painted by tools/paint_towns.py
DRESSED = ("inn_snow", "cottage_snow", "hut_snow", "store_snow", "barn_snow", "mill_snow", "lodge_snow", "inn_white", "cottage_white", "store_white", "chapel_white", "hut_coral",
           "cottage_coral", "store_brick", "barn_brick", "cottage_brick", "cottage_salt", "hut_salt", "inn_salt", "hull",
           "cottage_sky", "inn_sky", "store_sky", "chapel_sky", "cottage_patch", "hut_patch", "inn_patch", "store_patch", "cottage_veyr", "hut_veyr", "inn_veyr", "store_veyr")
SKY_THINGS = ("house_sky", "spire", "weighhouse", "orrery", "pylon", "anchor", "fountain", "gatehouse", "skyship", "belltower", "heartstone", "goldtree", "bluetree", "lamp", "winch", "planter", "goldfern", "nest", "totem", "chair5")
COVER = ("pine", "aspen", "boulder", "stump", "crystals", "ruin", "logs", "wall", "rock", "crate", "tree", "ore", "barrels", "fire", *HOUSES, *LANDMARKS, *DRESSED, *SKY_THINGS)
# these are parts of max health, so they matter at every level
FALL = .18           # for each level fallen
TAME = .4            # how low a monster has to be before it will join you
ROT = 2              # rounds before somebody who fell turns into a chest
CRASH = .14          # shoved into something solid
RAISE_PCT = 0.4
TRIP_DELAY = 50
POISON = .12
FIRE = .16
AURA = .08
DROPPED = .4                    # the ground goes from under you, and you only just get off it
BLOOM = SPORES = .08             # healing flowers, and poison mushrooms
STEAM = .16                     # a vent going off
VENTS = 3                       # how many rounds between
AT_HOME = .15                   # more damage, and less of it taken, on your home ground
HIGHEST = 6
RAIN, WIND, FOG = "rain", "wind", "fog"
WEATHER = {RAIN: ("Rain", "Lightning deals 25% more damage. Fire lasts 1 round."), WIND: ("Strong Wind", "Shoves push 1 tile further."),
           FOG: ("Fog", "Skills that reach 3 tiles or more reach 1 tile less.")}
HARMFUL = ("pinned", "soaked", "challenged", "marked", "poison", "disarmed")


BLUNT = ("mace", "hammer")                     # these ignore half of Defense


@dataclass(frozen=True)
class Skill:
    id: str
    name: str
    kind: str                 # what it does: see use() below
    target: str               # foe, ally, other (not yourself), down, self, tile, mast
    text: str
    power: float = 0.0
    rmin: int = 1
    rmax: int = 1
    ranged: bool = False
    cooldown: int = 0
    magic: bool = False       # uses Magic and is held off by Resistance
    area: int = 0             # how far it spreads from the tile
    also: str = ""            # what else happens to everybody it hits: see ALSO
    shape: str = ""           # the pattern it makes: see area() below. Left empty, it's a diamond
    look: str = ""            # how it's drawn: see effects.py
    cost: float = 0           # how much of your own health it takes
    gives: bool = False       # adds all the damage you've stored
    needs: tuple = ()         # the kinds of weapon it works with, or nothing for any


@dataclass
class Tile:
    h: int
    kind: str = "grass"       # see terrain.py, grass, dirt, stone, water, mast, or anything in COVER

    under: str = "grass"      # the ground that something solid stands on

    @property
    def solid(self):
        return self.kind in ("mast", "void") or self.kind in COVER


@dataclass
class Unit:
    id: str
    name: str
    job: str
    side: str                 # squad or foe
    art: str
    pos: tuple
    hp: int
    atk: int
    move: int
    speed: int
    skills: tuple
    facing: str = "down"
    role: str = "fight"
    portrait: str = ""
    climb: int = 1
    max_hp: int = 0
    mag: int = 0
    dfn: int = 0               # percent off physical damage
    res: int = 0               # percent off magic damage
    trait: str = ""            # the passive that comes with their class
    level: int = 1
    ct: float = 0
    ward: int = 0
    status: dict = field(default_factory=dict)
    cooldowns: dict = field(default_factory=dict)
    crossed: set = field(default_factory=set)      # skills that the Redactor has taken away
    untouchable: bool = False
    sure_footed: bool = False                      # water costs nothing extra
    size: float = 1.0                              # how big to draw them
    weapon: str = ""                               # the kind they're holding. Enemies don't say, and can use anything
    trail: tuple = ()                              # the tiles they've walked this turn
    started: tuple = ()                            # where they were and their health when their last turn began
    extra: tuple = ()                              # passives they've picked up from other classes
    sets: tuple = ()                               # (class, ids of its skills), for the menu
    spent: set = field(default_factory=set)        # passives that only work once a fight
    home: str = ""                                 # the kind of ground they fight best on
    bond: dict = field(default_factory=dict)       # friend's id -> how close they are, 1 to 3
    guest: bool = False                            # on your side, but the computer moves them
    breed: str = ""                                # the kind of monster, if it goes by a name of its own
    pal: bool = False                              # called in for this fight only

    def __post_init__(self):
        self.max_hp = self.max_hp or self.hp

    @property
    def up(self):
        return self.hp > 0

    @property
    def yours(self):
        """Do you get to move them?"""
        return self.side == "squad" and not self.guest

    def has(self, passive):
        return passive == self.trait or passive in self.extra or passive in IMPLIES.get(self.trait, ())


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def direction(a, b, fallback="down"):
    dx, dy = b[0] - a[0], b[1] - a[1]
    if dx == dy == 0:
        return fallback
    if abs(dx) > abs(dy):
        return "right" if dx > 0 else "left"
    return "down" if dy > 0 else "up"


JOINS = {"tame": "Beast", "bind": "Undead"}       # which monsters each skill works on
SUMMONS = {}              # skill id -> something that makes the animal it calls


ALSO = {"pinned": "Can't move", "soaked": "Slowed", "poison": "Poisoned", "disarmed": "Can't attack", "challenged": "Challenged", "delayed": "Delayed"}
AIMED = ("line", "cone", "wide", "road")        # patterns that start next to you and point somewhere


def pattern(skill):
    """The shape of an area, as steps from the middle. Aimed ones are (to the side, ahead)."""
    n, r = skill.area, range(-skill.area, skill.area + 1)
    if skill.shape == "line":
        return [(0, i) for i in range(1, n + 1)]
    if skill.shape == "road":                   # a line, three tiles across
        return [(s, i) for i in range(1, n + 1) for s in (-1, 0, 1)]
    if skill.shape == "cone":
        return [(s, i) for i in range(1, n + 1) for s in range(1 - i, i)]
    if skill.shape == "wide":
        return [(s, 1) for s in r]
    return [(x, y) for x in r for y in r if {
        "": abs(x) + abs(y) <= n, "cross": not x or not y, "x": abs(x) == abs(y), "square": True, "ring": max(abs(x), abs(y)) == n}[skill.shape]]


IMPLIES = {"sky": ("fly", "drop"), "summit": ("heavy",), "deep": ("tide",)}         # passives that come with others


class Battle:
    def __init__(self, tiles, units, copper=0, leader=None, weather=None):
        """With a leader, the fight's won when they go down."""
        self.leader, self.weather = leader, weather
        self.tiles, self.units = tiles, units
        self.w, self.d = len(tiles[0]), len(tiles)
        self.copper = self.max_copper = copper
        self.mast = next(((x, y) for y, row in enumerate(tiles) for x, t in enumerate(row) if t.kind == "mast"), None)
        for side in ("squad", "foe"):
            if sum(not u.guest for u in self.side(side)) > MAX_SIDE:
                raise ValueError(f"No more than {MAX_SIDE} units a side")
        spots = [u.pos for u in units]
        if len(set(spots)) != len(spots) or any(self.tile(p).solid for p in spots):
            raise ValueError("Two units share a tile, or one starts inside something solid")
        self.events = []
        self.active = None
        self.moved = self.acted = self.walked = False
        self._undo = None
        self.turns = 0
        self.rallied = None
        self.ambush = False
        self.last_stand = ()        # what the last one standing can do instead
        self.saved = None
        self.grey = set()
        self.sky = ""               # what's behind the map, if it isn't stars
        self.crossings = 0
        self.gold = 0               # stolen during the fight
        self.tamed = []             # monsters that have joined you: (kind, level)
        self.fallen = 0             # how many have gone down, on either side
        self.vents = [(x, y) for y, row in enumerate(tiles) for x, t in enumerate(row) if t.kind == "vent"]
        self.steam = VENTS * len(units)     # the turn they go off next
        self.book, self.crossed = [], []        # people who are about to forget you, and the ones who have
        self.going = []             # ground that's coming loose, a piece at a time: [set of tiles, ...]. The first one is already cracked
        self.goes = 0               # the turn it falls
        self.late = []              # friends who turn up halfway through: (which turn, somebody)
        self.traitor = None         # (somebody who's about to change sides, somebody who turns up to warn you)
        self.turned = ""            # who did
        self.gave = False           # did they just give back what they'd stored?
        self.zone = []              # where you can place your squad
        self.closer = {}            # pair -> how much closer they got in this fight
        self.protect = ""           # a guest who has to stay up
        self.most = MAX_SIDE        # how many can come
        self.hidden = False         # an ambush: you can't see them until it starts
        self.tries = {}             # monster -> how many times you've tried to tame it
        self.chests = {}            # tile -> (gold, items)
        self.drops = {}             # enemy -> what they're carrying, if they leave anything
        self.bodies = []            # (who, tile, the turn they become a chest, how many turns are in a round)
        self.loot = []              # items found so far
        self.fire = {}              # tile -> the turn it goes out
        self.earned = {u.id: 0 for u in units if u.side == "squad"}

    # ---- looking things up
    def tile(self, p):
        return self.tiles[p[1]][p[0]]

    def inside(self, p):
        return 0 <= p[0] < self.w and 0 <= p[1] < self.d and self.tiles[p[1]][p[0]].kind != "void"

    def side(self, name):
        return [u for u in self.units if u.side == name]

    def at(self, p):
        return next((u for u in self.units if u.pos == p), None)

    def foes_of(self, u):
        return [o for o in self.units if o.side != u.side and o.up]

    @property
    def beaten(self):
        """Has the other side had enough?"""
        return not any(u.up for u in self.side("foe")) or any(u.id == self.leader and (not u.up or u.side == "squad") for u in self.units)

    def betray(self):
        """Somebody in the squad changes sides, right where they're standing, in whatever you gave them to wear."""
        (who, friend), self.traitor = self.traitor, None
        u = next((o for o in self.units if o.id == who.id), None)
        if not u:                   # they weren't in this fight, so they come up behind you
            u = self._turn_up(who)
        u.side, u.guest, u.max_hp = "foe", False, round(u.max_hp * 1.1)
        u.hp, u.ct, u.cooldowns = u.max_hp, 70, {}
        u.status.clear()
        self.leader = self.turned = u.id
        self.events.append(("note", u, "Changed sides"))
        if friend:
            self._turn_up(friend).ct = 60
            self.earned[friend.id] = 0

    def _turn_up(self, u):
        """Puts somebody down as close to the squad as they can get."""
        at = next(o for o in self.side("squad") if o.up).pos
        u.pos = min((p for p in ((x, y) for y in range(self.d) for x in range(self.w)) if self._free(p) and self.tile(p).kind not in ("water", "vent")), key=lambda p: (dist(p, at), p))
        self.units.append(u)
        return u

    @property
    def result(self):
        if self.beaten and not self.traitor:
            return "won"
        if any(u.id == self.protect and not u.up for u in self.units):
            return "guest down"
        if not any(u.up and not u.pal and not u.guest for u in self.side("squad")):
            return "ambush" if self.ambush else "squad down"
        if self.mast and self.max_copper and self.copper <= 0:
            return "mast down"
        return None

    # ---- turn order
    def _next(self, ct):
        ready = [u for u in self.units if u.up]
        ticks = min(max(0.0, (100 - ct[u.id]) / u.speed) for u in ready)
        for u in ready:
            ct[u.id] += ticks * u.speed
        return max(ready, key=lambda u: (round(ct[u.id], 6), u.speed, -self.units.index(u)))

    def order(self, n=8, cost=100):
        """Who goes next. Cost is what the turn in progress will use up."""
        ct = {u.id: u.ct for u in self.units}
        out = []
        if self.active and self.active.up:
            out.append(self.active)
            ct[self.active.id] -= cost
        while len(out) < n:
            u = self._next(ct)
            out.append(u)
            ct[u.id] -= 100
        return out

    def turn_cost(self, moved, acted):
        """Do less and you go again sooner."""
        cost = 100 if moved and acted else 80 if moved or acted else 60
        return cost * .85 if self.active and self.active.has("clock") else cost

    def next_turn(self):
        ct = {u.id: u.ct for u in self.units}
        u = self._next(ct)
        for o in self.units:
            o.ct = ct[o.id]
        self.active, self.moved, self.acted, self.walked, self._undo = u, False, False, False, None
        self.turns += 1
        if self.book and self.turns % 4 == 0:
            self.crossed.append(self.book.pop(0))
            self.events.append(("crossed", self.crossed[-1]))
        if self.going and self.turns >= self.goes:
            self._fall()
        for n, friend in [x for x in self.late if x[0] <= self.turns]:
            self.late.remove((n, friend))
            self._turn_up(friend).ct = 70
            self.earned[friend.id] = 0
            self.events.append(("note", friend, "Arrived"))
        for body in [x for x in self.bodies if x[2] <= self.turns]:
            self.bodies.remove(body)
            gold, items = self.chests.get(body[1], (0, ()))
            more, others = self.drops[body[0].id]
            self.chests[body[1]] = (gold + more, (*items, *others))
            self.events.append(("chest", body[1]))
        self._collect()
        if self.vents and self.turns >= self.steam:
            self.steam = self.turns + VENTS * max(2, sum(1 for o in self.units if o.up))
            self.events.append(("erupt", tuple(self.vents)))
            for o in [o for o in self.units if o.up and not o.untouchable and self.steamed(o.pos)]:
                self._hurt(o, round(o.max_hp * STEAM), ("steam",))
        u.status.pop("braced", None)
        u.trail, u.started = (u.pos,), (u.pos, u.hp)
        if u.has("oath"):
            u.status["oath"] = min(5, u.status.get("oath", 0) + 1)
        for k in list(u.cooldowns):
            u.cooldowns[k] -= 1
            if u.cooldowns[k] <= 0:
                del u.cooldowns[k]
        if self.ambush and u.side == "squad" and not self.saved and len([o for o in self.side("squad") if o.up]) == 1:
            u.skills, u.crossed, u.cooldowns = self.last_stand, set(), {}
        self.events.append(("turn", u))
        if self.ambush and u.skills is self.last_stand and not self.saved:
            self.events.append(("beat", "alone", u.id, ()))
        self._start_of_turn(u)
        if not u.up:
            self.active = None
            return u if self.result else self.next_turn()
        return u

    def steamed(self, p):
        """Is somebody on that tile too close to a vent?"""
        return any(dist(p, v) <= 1 for v in self.vents)

    def at_home(self, u, p=None):
        p = p or u.pos
        return bool(u.home) and self.inside(p) and self.tile(p).kind == u.home

    def begin(self, squad):
        """Everybody's in place. Whoever isn't in the squad stays behind."""
        self.units = [u for u in self.units if not u.yours or u in squad]
        self.earned = {u.id: 0 for u in self.side("squad") if u.yours}
        for u in self.units:
            foes = self.foes_of(u)
            if foes:
                u.facing = direction(u.pos, min(foes, key=lambda o: dist(o.pos, u.pos)).pos, u.facing)
        if self.hidden:             # they were ready for you
            self.hidden = False
            for u in self.side("foe"):
                u.ct += 40
        self._collect()
        self.events.clear()

    def _near(self, a, b, n):
        self.closer[pair(a.id, b.id)] = self.closer.get(pair(a.id, b.id), 0) + n

    def _collect(self):
        """Anybody in the squad who's standing on a chest opens it."""
        got = False
        for u in self.side("squad"):
            if u.up and u.pos in self.chests:
                gold, items = self.chests.pop(u.pos)
                gold *= 1 + u.has("treasure")
                self.gold += gold
                self.loot += items
                self.events.append(("loot", u, u.pos, gold, tuple(items)))
                got = True
        return got

    @property
    def cracked(self):
        """The tiles that'll be gone by the next round."""
        return self.going[0] if self.going else set()

    def _fall(self):
        """A piece of the map drops. Anybody still on it gets hurt, and scrambles for the nearest ground. There's always a whole round's warning."""
        gone = {p for p in self.going.pop(0) if self.inside(p)}
        self.goes = self.turns + max(4, sum(1 for o in self.units if o.up))
        self.events.append(("fell", tuple((p, self.tile(p).kind, self.tile(p).h, self.tile(p).under) for p in sorted(gone))))
        for p in gone:
            self.tile(p).kind, self.tile(p).h = "void", 0
            self.chests.pop(p, None)
            self.fire.pop(p, None)
        self.bodies = [x for x in self.bodies if x[1] not in gone]
        self.vents = [p for p in self.vents if p not in gone]
        for o in [o for o in self.units if o.pos in gone]:
            old = o.pos
            o.pos = min((p for p in ((x, y) for y in range(self.d) for x in range(self.w)) if self._free(p) and p not in self.cracked), key=lambda p: (dist(p, old), p))
            self.events.append(("move", o, [old, o.pos]))
            if o.up:
                self._hurt(o, round(o.max_hp * DROPPED), ("the fall",))
        for o in self.units:
            if o.started and not self.inside(o.started[0]):
                o.started = (o.pos, o.started[1])
            o.trail = tuple(p for p in o.trail if self.inside(p)) or (o.pos,)

    def _start_of_turn(self, u):
        """Poison, fire, and whatever lasted until now."""
        u.status.pop("stepped", None)
        u.status.pop("hidden", None)
        if u.has("mimic") and u.up:             # everything the nearest friend can do
            own = tuple(s for s in u.skills if s.id not in u.status.get("borrowed", ()))
            near = [o for o in self.units if o.side == u.side and o.up and o is not u and not o.has("mimic")]
            o = min(near, key=lambda o: dist(o.pos, u.pos), default=None)
            new = tuple(s for s in o.skills if s.id not in {x.id for x in own} and s.kind != "hit")[-8:] if o else ()
            u.skills, u.status["borrowed"] = own + new, tuple(s.id for s in new)
        for o in self.units:
            if o.status.get("guarded") == u.id:
                del o.status["guarded"]
        for p in [p for p, t in self.fire.items() if t <= self.turns]:
            del self.fire[p]
            if self.tile(p).kind == "tall":             # burned away
                self.tile(p).kind = "dirt"
        if not u.up:
            return
        kind = self.tile(u.pos).kind
        if kind == "flowers" and u.hp < u.max_hp:
            self._restore(u, round(u.max_hp * BLOOM))
        elif kind == "spores" and not self.at_home(u) and not u.untouchable:
            self._hurt(u, round(u.max_hp * SPORES), ("mushrooms",))
            if not u.up:
                return
        if u.has("deep") and kind == "water" and u.hp < u.max_hp:
            self._restore(u, round(u.max_hp * AURA))
        if u.has("aura"):
            for o in self.units:
                if o.side == u.side and o.up and o is not u and dist(o.pos, u.pos) == 1 and o.hp < o.max_hp:
                    self._restore(o, round(o.max_hp * AURA))
        if u.status.get("poison"):
            u.status["poison"] -= 1
            if not u.status["poison"]:
                del u.status["poison"]
            self._hurt(u, round(u.max_hp * POISON), ("poison",))
        if u.up and u.pos in self.fire:
            if u.has("ember"):
                self._restore(u, round(u.max_hp * FIRE))
            else:
                self._hurt(u, round(u.max_hp * FIRE), ("fire",))

    def _restore(self, t, n):
        got = min(t.max_hp - t.hp, n)
        t.hp += got
        self.events.append(("heal", t, got, t.hp))

    def end_turn(self, facing=None):
        u = self.active
        if facing:
            u.facing = facing
        self._collect()
        for o in self.units:
            if u.yours and o.yours and o.up and u.up and o is not u and dist(o.pos, u.pos) == 1 and not o.pal and not u.pal:
                self._near(u, o, 1)
        if u.has("steps") and (self.moved or self.walked) and u.up and u.hp < u.max_hp:
            self._restore(u, round(u.max_hp * .08))
        if self.gave:
            u.status.pop("stored", None)
        self.gave = False
        u.ct -= self.turn_cost(self.moved or self.walked, self.acted)
        for s in ("pinned", "soaked", "challenged", "marked", "blessed", "disarmed"):
            if s == "blessed" and self.rallied is u:
                continue
            u.status.pop(s, None)
        self.rallied = None
        self.active = None

    # ---- moving
    def _paths(self, u, budget, through_units=False):
        best, prev, heap = {u.pos: 0}, {}, [(0, u.pos)]
        gates = [] if through_units or u.has("slip") or u.untouchable else [o for o in self.units if o.up and o.side != u.side and o.has("gate")]
        while heap:
            c, p = heapq.heappop(heap)
            if c > best[p]:
                continue
            if gates and p != u.pos and any(dist(p, o.pos) == 1 for o in gates):
                continue                        # they can get this far, and no further
            for dx, dy in DIRS.values():
                q = (p[0] + dx, p[1] + dy)
                if not self.inside(q) or self.tile(q).solid:
                    continue
                rise = self.tile(q).h - self.tile(p).h
                if rise > u.climb or rise < -2 and not u.has("fly"):
                    continue
                o = self.at(q)
                if not through_units and not u.has("slip") and o and o.up and o.side != u.side:
                    continue
                n = c + (1 if u.sure_footed or self.tile(q).kind == u.home else MOVE_COST.get(self.tile(q).kind, 1))
                if n <= budget and n < best.get(q, 1e9):
                    best[q], prev[q] = n, p
                    heapq.heappush(heap, (n, q))
        return best, prev

    def walk_range(self, u):
        if "pinned" in u.status:
            return 0
        return max(1, u.move - 2) if "soaked" in u.status else u.move

    def reachable(self, u):
        best, prev = self._paths(u, self.walk_range(u))
        return {p: prev for p in best if p != u.pos and not self.at(p)}

    @staticmethod
    def path_to(p, prev):
        out = [p]
        while out[-1] in prev:
            out.append(prev[out[-1]])
        return out[::-1]

    def move(self, p):
        u = self.active
        reach = self.reachable(u)
        if self.moved or p not in reach:
            raise ValueError("Can't move there")
        path = self.path_to(p, reach[p])
        self._undo = None if self.acted else (u.pos, u.facing)
        u.pos, u.facing, self.moved = p, direction(path[-2], path[-1]), True
        u.trail = (*u.trail, *path)
        if u.untouchable:
            self.grey.update(path)
        self.events.append(("move", u, path))
        if self._collect():                 # you can't take it back with the gold in your hand
            self._undo = None

    def undo_move(self):
        if not self._undo or self.acted:
            return False
        u = self.active
        u.pos, u.facing = self._undo
        u.trail = (u.pos,)
        self.moved, self._undo = False, None
        self.events.append(("place", u, u.pos))
        return True

    # ---- skills
    def reach_of(self, skill, frm, to):
        bonus = min(2, max(0, self.tile(frm).h - self.tile(to).h)) if skill.ranged else 0
        return skill.rmax + bonus - (self.weather == FOG and skill.rmax >= 3)

    def clear_shot(self, a, b):
        """A straight line from chest to chest, stopped by ground that's higher."""
        ha, hb = self.tile(a).h + 1, self.tile(b).h + 1
        n = max(abs(a[0] - b[0]), abs(a[1] - b[1])) * 2
        for i in range(1, n):
            t = i / n
            p = (int(a[0] + (b[0] - a[0]) * t + .5), int(a[1] + (b[1] - a[1]) * t + .5))
            if p in (a, b) or self.tile(p).kind == "mast":
                continue
            if self.tile(p).h + (1 if self.tile(p).kind in COVER else 0) > ha + (hb - ha) * t + 1e-6:
                return False
        return True

    def in_range(self, skill, frm, to):
        d = dist(frm, to)
        if not skill.rmin <= d <= self.reach_of(skill, frm, to):
            return False
        if skill.ranged:
            return self.clear_shot(frm, to)
        return skill.rmax > 1 or abs(self.tile(frm).h - self.tile(to).h) <= 1

    def ready(self, u, skill):
        if skill.needs and u.weapon and u.weapon not in skill.needs:
            return False
        if "disarmed" in u.status and (skill.target in ("foe", "tile") or skill.kind == "sweep"):
            return False
        return skill.id not in u.cooldowns and skill.id not in u.crossed and u.hp > u.max_hp * skill.cost

    def _react(self, u, skill, t, amount, close=False):
        """What somebody does about being hit."""
        t.status["stepped"] = True
        if amount and u.has("grace"):
            hurt = [o for o in self.units if o.side == u.side and o.up and o.hp < o.max_hp and dist(o.pos, u.pos) <= 2]
            if hurt:
                self._restore(min(hurt, key=lambda o: o.hp / o.max_hp), max(1, round(amount * .3)))
        if amount and u.has("case"):
            who, n = u.status.get("case", ("", 0))
            u.status["case"] = t.id, n + 1 if who == t.id else 1
        if amount and skill.magic and u.has("void") and t.up:
            t.ct -= 10
        if amount and close and t.has("thorns") and dist(u.pos, t.pos) == 1:
            self._hurt(u, max(1, round(amount * .3)), ("thorns",))
        if not t.up:
            return
        if t.has("guardup"):
            t.ward = max(t.ward, round(t.max_hp * .1))
        if t.hp * 2 < t.max_hp:
            if t.has("kit") and "kit" not in t.spent:
                t.spent.add("kit")
                self._restore(t, round(t.max_hp * .25))
            if t.has("fade") and "fade" not in t.spent:
                t.spent.add("fade")
                t.status["hidden"] = True
                self.events.append(("note", t, "Hidden"))
        back = t.atk * .4 * (1 - u.dfn / 100) if close and t.has("counter") and dist(u.pos, t.pos) == 1 else 0
        if t.has("mirror") and skill.magic:
            back = max(back, amount * .4)
        if t.has("return") and 1 < dist(u.pos, t.pos) <= 6:
            back = max(back, t.atk * .4 * (1 - u.dfn / 100))
        if back and u.up:
            self._hurt(u, round(back), ("hit back",))

    def _also(self, u, skill, t):
        if skill.also and t.up and not t.untouchable:
            if skill.also == "delayed":
                t.ct -= TRIP_DELAY
            else:
                t.status[skill.also] = 3 if skill.also == "poison" else u.id if skill.also == "challenged" else True
            self.events.append(("note", t, ALSO[skill.also]))

    def chance(self, u, t):
        """How likely a monster is to join: better when it's weaker, lower level, or you've tried before."""
        c = .3 + .45 * (1 - t.hp / (t.max_hp * TAME)) + .03 * (u.level - t.level) + .1 * self.tries.get(t.id, 0)
        return max(.05, min(.95, c + (.15 if u.job in ("Beastmaster", "Necromancer") else 0)))

    def strength(self, u, skill):
        power = skill.power + (.25 * min(4, self.fallen) if skill.kind == "grave" else 0)
        return (u.mag if skill.magic else u.atk) * power + (u.status.get("stored", 0) if skill.gives else 0)

    def behind(self, t):
        dx, dy = DIRS[t.facing]
        return t.pos[0] - dx, t.pos[1] - dy

    def _free(self, p):
        return self.inside(p) and not self.tile(p).solid and not self.at(p)

    def area(self, skill, p, frm=None):
        """The tiles a skill spreads to. Lines, cones, sweeps and charges go out from whoever's using it, towards the tile."""
        if skill.shape not in AIMED:
            return [q for q in ((p[0] + dx, p[1] + dy) for dx, dy in pattern(skill)) if self.inside(q)]
        frm = frm or self.active.pos
        dx, dy = DIRS[direction(frm, p)]
        out, shut = [], set()
        for side, ahead in sorted(pattern(skill), key=lambda q: (q[1], abs(q[0]))):
            q = frm[0] + dx * ahead - dy * side, frm[1] + dy * ahead + dx * side
            if side in shut or not self.inside(q):
                continue
            if self.tile(q).solid:              # it can't go through a rock
                if skill.shape in ("line", "road"):
                    shut.add(side)
                continue
            out.append(q)
        return out

    def _tile_ok(self, skill, p):
        t = self.tile(p)
        if skill.kind == "build":
            return self._free(p) and t.kind != "water"
        if skill.kind == "summon":
            return self._free(p) and t.kind != "water" and len([o for o in self.side("squad") if o.up]) < MAX_SIDE
        if skill.kind == "sink":
            return not t.solid and t.kind != "water" and t.h > 0
        if skill.kind == "flood":
            return not t.solid
        if skill.kind == "lift":
            return not t.solid and t.kind != "water" and t.h < HIGHEST
        return not t.solid

    def targets(self, u, skill, frm=None):
        """Every tile that the skill can be used on from a tile."""
        frm = frm or u.pos
        if skill.target == "self":
            return [frm]
        if skill.target == "mast":
            return [self.mast] if self.mast and self.copper > 0 and dist(frm, self.mast) == 1 else []
        if skill.target == "tile":
            return [(x, y) for y in range(self.d) for x in range(self.w)
                    if self.tiles[y][x].kind != "void" and skill.rmin <= dist(frm, (x, y)) <= self.reach_of(skill, frm, (x, y)) and self._tile_ok(skill, (x, y))]
        out = []
        for o in self.units:
            if skill.target == "foe":
                ok = o.side != u.side and o.up and "hidden" not in o.status
                if ok and "challenged" in u.status and any(f.id == u.status["challenged"] for f in self.foes_of(u)):
                    ok = o.id == u.status["challenged"]
            elif skill.target in ("ally", "other"):
                ok = o.side == u.side and o.up and (o is not u or skill.target == "ally")
            else:
                ok = o.side == u.side and not o.up
            where = frm if o is u else o.pos
            if ok and (o is u and skill.target == "ally" or o is not u and self.in_range(skill, frm, where)):
                if skill.kind == "tame" and not (o.job == JOINS[skill.id] and not o.pal and o.hp <= o.max_hp * TAME):
                    continue
                if skill.kind == "behind" and not (self._free(self.behind(o)) or self.behind(o) == frm):
                    continue
                if skill.kind == "rope" and not any(self._free((frm[0] + dx, frm[1] + dy)) for dx, dy in DIRS.values()):
                    continue
                if skill.kind == "leap" and self._landing(frm, o) is None:
                    continue
                if skill.kind == "toss" and o.has("heavy"):
                    continue
                if skill.kind == "toss" and not self._free((2 * frm[0] - where[0], 2 * frm[1] - where[1])):
                    continue
                out.append(where)
        return out

    def _landing(self, frm, t):
        """The free tile next to somebody that a leap comes down on: the highest, then the nearest."""
        near = [(t.pos[0] + dx, t.pos[1] + dy) for dx, dy in DIRS.values()]
        near = [q for q in near if q == frm or self._free(q)]
        return max(near, key=lambda q: (self.tile(q).h, -dist(q, frm)), default=None)

    def threaded(self, u, frm=None, trail=None):
        """Enemies on or next to the path that somebody walked this turn."""
        walked = set(trail or u.trail) | {frm or u.pos}
        return [o for o in self.foes_of(u) if any(dist(o.pos, q) <= 1 for q in walked)]

    def side_hit(self, frm, target):
        fx, fy = DIRS[target.facing]
        vx, vy = frm[0] - target.pos[0], frm[1] - target.pos[1]
        dot, cross = vx * fx + vy * fy, abs(vx * fy - vy * fx)
        if dot < 0 and -dot > cross:
            return "back"
        return "front" if dot > 0 and dot >= cross else "side"

    def in_cover(self, frm, to):
        """A wall right in front of the target, on the shooter's side."""
        dx, dy = frm[0] - to[0], frm[1] - to[1]
        steps = [(1 if dx > 0 else -1, 0)] if abs(dx) > abs(dy) else [(0, 1 if dy > 0 else -1)]
        for sx, sy in steps:
            p = (to[0] + sx, to[1] + sy)
            if self.inside(p) and p != frm and self.tile(p).kind in COVER:
                return self.tile(frm).h - self.tile(to).h < 2
        return False

    def damage(self, u, skill, target, frm=None):
        frm = frm or u.pos
        if target.untouchable:
            return 0, ["no effect"]
        if skill.kind == "cross":
            return self.cross_damage(target), []
        if skill.kind == "behind":
            frm = self.behind(target)
        start = frm
        if skill.kind == "leap":
            frm = self._landing(frm, target) or frm
        amount, why = self.strength(u, skill), []
        if amount:
            side = self.side_hit(frm, target)
            if side == "front" and target.has("front"):
                amount *= .85
            if side != "front":
                if side == "back" and skill.kind == "backstab":
                    amount *= 2.0 / skill.power
                else:
                    amount *= 1.5 if side == "back" else 1.2
                if side == "back" and u.has("back"):
                    amount *= 1.25
                why.append("from behind" if side == "back" else "from the side")
            up = max(-2, min(2, self.tile(start).h - self.tile(target.pos).h))
            if up:
                amount *= 1 + ((.3 if u.has("drop") else .25 if u.has("high") else .15) if up > 0 else .15) * up
                why.append("high ground" if up > 0 else "uphill")
            if skill.ranged and self.in_cover(frm, target.pos) and not (skill.magic and u.has("pierce")):
                amount *= .6
                why.append("in cover")
            elif skill.ranged and self.tile(target.pos).kind == "tall" and not (skill.magic and u.has("pierce")):
                amount *= .75
                why.append("tall grass")
            if skill.magic and self.tile(frm).kind in ("crystal", "liftstone"):
                amount *= 1.2
                why.append("crystal ground")
            if self.at_home(u, frm):
                amount *= 1 + AT_HOME
                why.append("home ground")
            if skill.kind == "finish" and target.hp * 2 < target.max_hp:
                amount *= 2
                why.append("under half health")
            if skill.kind == "lightning" and self.tile(target.pos).kind == "water":
                amount *= 1.5
                why.append("in water")
            if skill.kind == "lightning" and self.weather == RAIN:
                amount *= 1.25
                why.append("rain")
            if u.status.get("oath"):
                amount *= 1 + .08 * u.status["oath"]
                why.append("oath")
            if u.has("tide") and "water" in (self.tile(frm).kind, self.tile(target.pos).kind):
                amount *= 1.3
                why.append("tide")
            if u.has("pack"):
                near = sum(1 for o in self.units if o.side == u.side and o.up and o is not u and dist(o.pos, target.pos) == 1)
                if near:
                    amount *= 1 + .1 * min(3, near)
                    why.append("pack")
            if u.has("web") and ("pinned" in target.status or "soaked" in target.status):
                amount *= 1.3
                why.append("trapped")
            if u.bond or u.has("friend"):
                best = max((u.bond.get(o.id, 0) for o in self.units if o.up and o.side == u.side and o is not u and dist(o.pos, frm) == 1), default=0)
                if u.has("friend") and any(o.up and o.side == u.side and o is not u and dist(o.pos, frm) == 1 for o in self.units):
                    best = max(1, best) * 2
                if best:
                    amount *= 1 + BONUS * best
                    why.append("bond")
            if u.id == self.turned and target.bond.get(u.id):
                amount *= 1 - .1 * target.bond[u.id]
                why.append("holding back")
            if u.has("momentum") and len(u.trail) > 1:
                amount *= 1 + .08 * min(5, len(u.trail) - 1)
                why.append("momentum")
            if u.has("still") and u is self.active and not (self.moved or self.walked) and frm == u.pos:
                amount *= 1.3
                why.append("steady")
            if u.has("burden") and u.hp < u.max_hp:
                amount *= 1 + .5 * (1 - u.hp / u.max_hp)
                why.append("burden")
            if u.has("storm") and self.weather:
                amount *= 1.3
                why.append("storm")
            if u.has("luck"):
                amount *= (.7, 1.0, 1.6)[self.turns % 3]
                why.append(("bad luck", "even", "good luck")[self.turns % 3])
            if u.has("crowd"):
                near = sum(1 for o in self.units if o.up and o.side != u.side and dist(o.pos, frm) <= 2)
                amount *= 1 + .1 * min(4, near)
            if u.has("alone") and not any(o.up and o.side == u.side and o is not u and dist(o.pos, frm) <= 2 for o in self.units):
                amount *= 1.25
                why.append("alone")
            if u.has("fresh") and target.hp >= target.max_hp:
                amount *= 1.35
                why.append("fresh")
            if u.has("scale") and skill.area:
                amount *= 1.2
                why.append("scale")
            if u.has("listen") and any(s in target.status for s in HARMFUL):
                amount *= 1.3
                why.append("in trouble")
            if u.has("case") and u.status.get("case", ("", 0))[0] == target.id:
                amount *= 1 + .1 * min(5, u.status["case"][1])
                why.append("same enemy")
            if any(o.up and o.side == u.side and o is not u and o.has("coach") and dist(o.pos, frm) == 1 for o in self.units):
                amount *= 1.15
                why.append("coached")
            if "blessed" in u.status:
                amount *= 1.25
                why.append("blessed")
            if "focused" in u.status and skill.magic:
                amount *= 1.6
                why.append("focused")
        if "marked" in target.status and amount:
            amount *= 1.25
            why.append("marked")
        extra = 0
        if skill.kind == "shove":
            extra, note = self.shove_result(frm, target)[1:3]
            if note:
                why.append(note)
        if skill.kind == "toss":
            land = (2 * frm[0] - target.pos[0], 2 * frm[1] - target.pos[1])
            drop = self.tile(target.pos).h - self.tile(land).h if self.inside(land) else 0
            if drop > 0:
                extra = round(target.max_hp * FALL * drop)
                why.append("off a ledge")
        amount = round(amount * (1 - (target.res if skill.magic else target.dfn / 2 if u.weapon in BLUNT and target.dfn > 0 else target.dfn) / 100) + extra)
        if amount and self.at_home(target):
            amount = round(amount * (1 - AT_HOME))
            why.append("their home ground")
        if target.has("sidestep") and "stepped" not in target.status:
            amount = round(amount * .5)
            why.append("sidestep")
        if "guarded" in target.status:
            amount = round(amount * .7)
            why.append("protected")
        near = [o for o in self.units if o.up and o.side == target.side and dist(o.pos, target.pos) <= 1]
        if any(o.has("foresight") for o in near):
            amount = round(amount * .85)
            why.append("foreseen")
        if any(o.has("bulwark") and o is not target for o in near):
            amount = round(amount * .8)
            why.append("covered")
        if skill.rmax > 1 and dist(frm, target.pos) > 1 and (target.has("keeper") or any(o.up and o.side == target.side and o.has("keeper") and dist(o.pos, target.pos) == 1 for o in self.units)):
            amount *= .5
        if target.has("rank") and any(o.up and o.side == target.side and o is not target and dist(o.pos, target.pos) == 1 for o in self.units):
            amount *= .75
        if target.has("summit") and self.tile(frm).h < self.tile(target.pos).h:
            amount = round(amount * .75)
            why.append("from below")
        if "braced" in target.status:
            amount = round(amount * .5)
            why.append("braced")
        return amount, why

    def shove_result(self, frm, target):
        """(where they land, extra damage, what happened, who they hit)"""
        if target.has("heavy"):
            return target.pos, 0, "", None
        dx, dy = DIRS[direction(frm, target.pos)]
        p = target.pos
        for _ in range(2 + (self.weather == WIND) + (self.tile(p).kind == "gravel") + 2 * (self.tile(p).kind == "ice")):
            q = (p[0] + dx, p[1] + dy)
            if not self.inside(q):
                return p, 0, "", None
            drop = self.tile(p).h - self.tile(q).h
            if self.tile(q).solid or drop < 0:
                return p, round(target.max_hp * CRASH), "into something solid", None
            hit = self.at(q)
            if hit and hit is not target:
                return p, round(target.max_hp * CRASH), f"into {hit.name}", hit if hit.up else None
            p = q
            if drop:
                return p, round(target.max_hp * FALL * drop), "off a ledge", None
            if self.tile(p).kind == "water":
                return p, 0, "into the stream", None
        return p, 0, "", None

    def cross_damage(self, target):
        """The first hit nearly kills. By the third one, nothing survives him."""
        amount = target.max_hp * (.6 if self.crossings < 2 else 2)
        return round(amount * (.5 if "braced" in target.status else 1))

    def _cross_out(self, target):
        """Everybody loses a skill, and whoever he's looking at gets hurt."""
        hugo = next((o for o in self.units if o.id == target.status.get("saver") and o.up and o is not target), None)
        if hugo:                        # he gets there first
            mate, target = target, hugo
            del mate.status["saver"]
            self.events.append(("slide", hugo, hugo.pos, mate.pos))
        for o in self.side("squad"):
            left = [s for s in o.skills if s.id not in o.crossed]
            if o.up and len(left) > 1 and not self.saved:
                o.crossed.add(left[-1].id)
                self.events.append(("note", o, f"Lost {left[-1].name}"))
        self._hurt(target, target.max_hp * 2 if hugo else self.cross_damage(target))
        self.crossings += 1
        if target.up and self.crossings == 1:
            self.events.append(("beat", "lost", target.id, ()))
        if not target.up:
            up = tuple(o.id for o in self.side("squad") if o.up)
            self.events.append(("beat", "save" if hugo else "down", target.id, (mate.id,) if hugo else up))
            self.grey.add(target.pos)
            target.pos = (-9, -9)
            self.events.append(("erased", target))

    def start_ambush(self, redactor, last_stand, last_skills=None):
        """He walks in on a squad that's just won. They get their breath back first."""
        self.units = [u for u in self.units if u.side == "squad"]
        for u in self.units:
            u.hp, u.ct, u.ward = u.max_hp, 0, 0
            if (last_skills or {}).get(u.id):
                u.skills = (last_skills[u.id], *u.skills)
            u.status.clear()
            u.cooldowns.clear()
        spots = [(x, redactor.pos[1]) for x in sorted(range(self.w), key=lambda x: abs(x - redactor.pos[0]))]
        redactor.pos = next(p for p in spots if not self.at(p) and not self.tile(p).solid)
        self.units.append(redactor)
        self.grey = {redactor.pos}
        self.ambush, self.last_stand, self.active = True, last_stand, None
        self.chests, self.bodies, self.drops = {}, [], {}
        self.events.clear()

    def swept(self, u, skill, frm=None, origin=None):
        """Everybody that a swing all around would hit."""
        frm = frm or u.pos
        if skill.area:
            tiles = self.area(skill, frm, origin or u.pos)
            return [o for o in self.foes_of(u) if o.pos in tiles]
        return [o for o in self.foes_of(u) if self.in_range(skill, frm, o.pos)]

    def _hurt(self, target, amount, why=()):
        soaked_up = min(target.ward, amount)
        target.ward -= soaked_up
        if target.has("last") and "last" not in target.spent and amount - soaked_up >= target.hp > 1:
            target.spent.add("last")
            amount = soaked_up + target.hp - 1
            self.events.append(("note", target, "Hung on"))
        target.hp = max(0, target.hp - (amount - soaked_up))
        self.events.append(("hurt", target, amount - soaked_up, soaked_up, target.hp, tuple(why)))
        if target.up and target.has("store"):
            target.status["stored"] = min(target.max_hp, target.status.get("stored", 0) + round(amount * .5))
        if not target.up:
            for o in self.units:
                if o.has("mask") and o.up and o is not target and o.status.get("masks", 0) < 3:
                    new = next((s for s in target.skills[::-1] if s.cooldown and s.id not in {x.id for x in o.skills} and s.kind not in ("strip", "summon", "tame", "cross") and s.target != "mast"), None)
                    if new:
                        o.skills = (*o.skills, replace(new, needs=()))
                        o.status["masks"] = o.status.get("masks", 0) + 1
                        self.events.append(("note", o, f"Learned {new.name}"))
            target.status.clear()
            target.ward = 0
            target.ct = 0
            self.fallen += 1
            self.events.append(("down", target))
            for o in self.units:
                if o.side == target.side:
                    o.status.pop("oath", None)
                if o.has("soul") and o.up and o.hp < o.max_hp:
                    self._restore(o, round(o.max_hp * .2))
            if self.active and self.active.side != target.side and self.active.id in self.earned:
                self.earned[self.active.id] += 20
            if target.side == "foe" and target.id in self.drops:
                n = sum(1 for o in self.units if o.up)
                self.bodies.append((target, target.pos, self.turns + ROT * n, n))
            if target.side == "foe" or target.pal:
                target.pos = (-9, -9)

    def use(self, skill, p):
        u = self.active
        before = {o.id: (o, o.pos, o.hp, o.hp + o.ward) for o in self.units if o.up} if u.has("song") else None
        self._use(skill, p)
        if before:
            self._sing(u, before)

    def _sing(self, u, before):
        """Hurting heals whoever's next to it, and healing hurts whoever's next to that."""
        heal, hurt = {}, {}
        for o, was, hp, both in before.values():
            at = o.pos if o.up else was         # whoever falls leaves the map
            for n in self.units:
                if not n.up or dist(n.pos, at) != 1:
                    continue
                if o.side != u.side and n.side == u.side and o.hp + o.ward < both:
                    heal[n.id] = heal.get(n.id, 0) + (both - o.hp - o.ward) * .35
                elif o.side == u.side and n.side != u.side and not n.untouchable and o.hp > hp:
                    hurt[n.id] = hurt.get(n.id, 0) + (o.hp - hp) * .4
        for n in list(self.units):
            if n.up and n.hp < n.max_hp and heal.get(n.id):
                self._restore(n, max(1, round(heal[n.id])))
            if n.up and hurt.get(n.id):
                self._hurt(n, max(1, round(hurt[n.id])), ("song",))

    def _use(self, skill, p):
        u = self.active
        if self.acted or not self.ready(u, skill) or p not in self.targets(u, skill):
            raise ValueError("Can't use that there")
        self.acted = True
        self._undo = None
        if skill.cost:
            n = round(u.max_hp * skill.cost)
            u.hp -= n
            self.events.append(("hurt", u, n, 0, u.hp, ()))
        self.gave = skill.gives
        if u.id in self.earned:
            self.earned[u.id] += 10
        if skill.cooldown:
            u.cooldowns[skill.id] = skill.cooldown + 1
        if p != u.pos:
            u.facing = direction(u.pos, p, u.facing)
        t = self.at(p)
        if t and t is not u and t.yours and u.yours and skill.target in ("ally", "other", "down") and not t.pal and not u.pal:
            self._near(u, t, 2)
        self.events.append(("use", u, skill, p))
        if t and t.untouchable and t is not u and skill.kind != "light":
            self.events.append(("note", t, "No effect"))
            return
        if skill.kind == "strip":
            self.copper -= 1
            self.events.append(("strip", u, self.copper))
        elif skill.kind == "sweep":
            for o in self.swept(u, skill):
                n, why = self.damage(u, skill, o)
                self._hurt(o, n, why)
                self._also(u, skill, o)
                self._react(u, skill, o, n)
        elif skill.kind == "snap":
            for o in self.threaded(u):
                self._hurt(o, *self.damage(u, skill, o))
        elif skill.kind == "flood":
            for q in self.area(skill, p):
                if not self.tile(q).solid:
                    self.tile(q).kind = "water"
                    self.fire.pop(q, None)
        elif skill.kind == "sink":
            self.tile(p).h -= 1
            if t:
                self.events.append(("place", t, t.pos))
                if t.side != u.side:
                    self._hurt(t, *self.damage(u, skill, t))
        elif skill.kind == "summon":
            pal = SUMMONS[skill.id](u.level)
            pal.id, pal.pos, pal.side, pal.pal, pal.facing = f"pal{self.turns}", p, u.side, True, u.facing
            self.units.append(pal)
            self.events.append(("join", pal))
        elif skill.kind in ("haste", "hasteall"):
            for o in ([t] if skill.kind == "haste" else [o for o in self.units if o.side == u.side and o.up and o is not u]):
                o.ct += 50
                self.events.append(("note", o, "Hastened"))
        elif skill.kind == "rewind":
            if t.started:
                at, hp = t.started
                if at != t.pos and self._free(at):
                    t.pos = at
                    self.events.append(("place", t, at))
                for s in HARMFUL:
                    t.status.pop(s, None)
                self._restore(t, max(0, hp - t.hp) + round(self.strength(u, skill)))
        elif skill.kind == "tame":
            if random.Random(f"{t.id} {t.hp} {self.turns}").random() >= self.chance(u, t):
                self.tries[t.id] = self.tries.get(t.id, 0) + 1
                self.events.append(("note", t, "Broke free"))
                return
            self.tamed.append((t.breed or t.name, t.level))
            t.side, t.pal = u.side, True
            t.status.clear()
            self.events.append(("join", t))
            self.events.append(("note", t, "Joined you"))
        elif skill.kind == "reoath":
            u.status["oath"] = 5
            self.events.append(("note", u, "Oath renewed"))
        elif skill.kind == "cross":
            self._cross_out(t)
        elif skill.kind == "throw":
            self.saved = skill.id
            u.crossed = {s.id for s in u.skills}
            self.events.append(("note", u, "Saved"))
            self.events.append(("beat", "thrown", u.id, ()))
        elif skill.kind == "save":
            t.status["saver"] = u.id
            self.events.append(("note", t, "Hugo has you"))
        elif skill.kind == "rope":
            near = [(u.pos[0] + dx, u.pos[1] + dy) for dx, dy in DIRS.values()]
            to = next(q for q in near if self._free(q))
            self.events.append(("slide", t, t.pos, to))
            t.pos, t.status["hidden"] = to, True
            self.events.append(("beat", "rope", u.id, (t.id,)))
        elif skill.kind == "light":
            t.ct -= 100
            self.events.append(("note", t, "Blinded"))
            self.events.append(("beat", "light", u.id, ()))
        elif skill.kind == "weather":
            self.weather = skill.also
            self.events.append(("note", u, {RAIN: "Rain", WIND: "Strong Wind", FOG: "Fog"}[skill.also]))
        elif skill.kind == "brace":
            u.status["braced"] = True
            self.events.append(("note", u, "Braced"))
        elif skill.kind == "heal":
            self._restore(t, round(self.strength(u, skill)))
        elif skill.kind == "healarea":
            tiles = self.area(skill, p)
            for o in self.units:
                if o.side == u.side and o.up and o.pos in tiles:
                    self._restore(o, round(self.strength(u, skill)))
        elif skill.kind == "cleanse":
            for s in HARMFUL:
                t.status.pop(s, None)
            self._restore(t, round(self.strength(u, skill)))
        elif skill.kind == "wind":
            self._restore(u, round(u.max_hp * .3))
        elif skill.kind == "chi":
            for o in self.units:
                if o.side == u.side and o.up and dist(o.pos, u.pos) <= 1:
                    self._restore(o, round(self.strength(u, skill)))
        elif skill.kind in ("bless", "vanish", "focus"):
            s, words = {"bless": ("blessed", "Blessed"), "vanish": ("hidden", "Hidden"), "focus": ("focused", "Focused")}[skill.kind]
            t.status[s] = True
            self.events.append(("note", t, words))
        elif skill.kind in ("rally", "aegis"):
            for o in self.units:
                if o.side == u.side and o.up and dist(o.pos, u.pos) <= 2:
                    if skill.kind == "rally":
                        self.rallied = u
                        o.status["blessed"] = True
                        self.events.append(("note", o, "Blessed"))
                    else:
                        o.ward = max(o.ward, round(self.strength(u, skill)))
                        self.events.append(("note", o, f"Shield {o.ward}"))
        elif skill.kind == "guard":
            for o in self.units:
                if o.side == u.side and o.up and dist(o.pos, u.pos) == 1:
                    o.status["guarded"] = u.id
                    self.events.append(("note", o, "Protected"))
        elif skill.kind == "swap":
            u.pos, t.pos = t.pos, u.pos
            self.events += [("place", u, u.pos), ("place", t, t.pos)]
        elif skill.kind == "fire":
            until = self.turns + (1 if self.weather == RAIN else 2) * sum(1 for o in self.units if o.up)
            lit = {q for q in self.area(skill, p) if not self.tile(q).solid and self.tile(q).kind != "water"}
            if any(self.tile(q).kind == "tall" for q in lit):       # dry grass carries it
                lit |= {(x, y) for y in range(self.d) for x in range(self.w) if self.tile((x, y)).kind == "tall"
                        and any(dist((x, y), q) == 1 and self.tile(q).kind == "tall" for q in lit)}
            for q in lit:
                self.fire[q] = until
        elif skill.kind == "build":
            self.tile(p).kind = "crate"
        elif skill.kind == "lift":
            self.tile(p).h += 1
            if t:
                self.events.append(("place", t, t.pos))
        elif skill.kind == "blast":
            for o in self.swept(u, skill, p):
                if skill.power:
                    n, why = self.damage(u, skill, o)
                    self._hurt(o, n, why)
                    self._react(u, skill, o, n)
                self._also(u, skill, o)
            if skill.id == "bomb":
                for q in self.area(skill, p):
                    if self.tile(q).kind in ("crate", "rock"):
                        self.tile(q).kind = "dirt"
            if skill.magic:
                u.status.pop("focused", None)
        elif skill.kind == "ward":
            t.ward = max(t.ward, round(self.strength(u, skill)))
            self.events.append(("note", t, f"Shield {t.ward}"))
        elif skill.kind == "raise":
            t.hp = t.max_hp if skill.id == "miracle" else round(t.max_hp * RAISE_PCT)
            t.ct = 0
            self.events.append(("rise", t, t.hp))
        elif skill.kind == "challenge":
            t.status["challenged"] = u.id
            self.events.append(("note", t, "Challenged"))
        else:
            amount, why = self.damage(u, skill, t)
            close = dist(u.pos, t.pos) == 1 and skill.rmax == 1
            if skill.magic:
                u.status.pop("focused", None)
            if skill.kind == "behind":
                to = self.behind(t)
                if to != u.pos:
                    u.pos = to
                    self.events.append(("place", u, to))
                u.facing = direction(u.pos, t.pos)
            if skill.kind == "leap":
                to = self._landing(u.pos, t)
                if to != u.pos:
                    self.events.append(("slide", u, u.pos, to))
                    u.pos = to
                u.facing = direction(u.pos, t.pos)
            if skill.kind == "pull":
                dx, dy = DIRS[direction(t.pos, u.pos)]
                to = t.pos
                for _ in range(2):
                    q = (to[0] + dx, to[1] + dy)
                    if t.has("heavy") or not self._free(q) or self.tile(q).h > self.tile(to).h + 1:
                        break
                    to = q
                if to != t.pos:
                    self.events.append(("slide", t, t.pos, to))
                    t.pos = to
            if skill.kind == "stop":
                t.ct -= 100
            if skill.kind == "toss":
                to = (2 * u.pos[0] - t.pos[0], 2 * u.pos[1] - t.pos[1])
                self.events.append(("slide", t, t.pos, to))
                t.pos = to
                u.facing = direction(u.pos, to)
            landing = self.shove_result(u.pos, t) if skill.kind == "shove" else None
            if landing and landing[0] != t.pos:
                self.events.append(("slide", t, t.pos, landing[0]))
                t.pos = landing[0]
                if self.tile(t.pos).kind == "water":
                    t.status["soaked"] = True
            if skill.kind == "mark":
                t.status["marked"] = True
                self.events.append(("note", t, "Marked"))
            if skill.kind == "pin":
                t.status["pinned"] = True
            if skill.kind == "trip":
                t.ct -= TRIP_DELAY
            if skill.kind == "run":
                self.walked, self.moved = self.walked or self.moved, False
            if amount:
                self._hurt(t, amount, why)
            if skill.kind == "drain":
                self._restore(u, round(amount * .5))
            if skill.kind == "steal":
                self.gold += 20 + 5 * t.level
                self.events.append(("note", u, f"+{20 + 5 * t.level} gold"))
            if skill.kind == "stop" and t.up:
                self.events.append(("note", t, "Stopped"))
            if skill.kind == "trip" and t.up:
                self.events.append(("note", t, "Delayed"))
            if skill.kind == "pin" and t.up:
                self.events.append(("note", t, "Can't move"))
            for kind, state, words in (("poison", "poison", "Poisoned"), ("slow", "soaked", "Slowed"), ("disarm", "disarmed", "Can't attack")):
                if skill.kind == kind and t.up:
                    t.status[state] = 3 if kind == "poison" else True
                    self.events.append(("note", t, words))
            if amount:
                self._react(u, skill, t, amount, close)
            if landing and landing[3]:
                self._hurt(landing[3], round(landing[3].max_hp * CRASH))
