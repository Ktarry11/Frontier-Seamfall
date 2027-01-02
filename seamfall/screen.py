"""The map, and everything you click."""
import copy
import math
import random

import pygame

from . import ai, art, effects, light, settings
from .gear import ITEMS
from .hud import BLUE, DIM, GOLD, GUEST, GREEN, INK, PALE, RED, H, Hud, W
from .rules import COVER, DIRS, DRESSED, direction
from .terrain import GROUND
from .scenario import FIGHTS, beat, start_ambush
from .stage import Stage

ZOOMS = (1.0, 1.4)
SIZES = {}                                      # zoom -> how big a tile is, worked out once
TW, TH, HS = 76, 38, 30                         # a tile's width and depth, and one level of height
VIEW = pygame.Rect(340, 52, 840, 516)           # the part of the screen that the map has to itself
REWINDS = 10                                     # how many of your turns you can go back
DECO = {"tall": ("tuft", 58, 50), "flowers": ("bloom", 46, 34), "spores": ("toadstools", 34, 32)}       # small things on the ground
PROPS = {"pine": (72, 132), "aspen": (78, 124), "boulder": (72, 62), "stump": (58, 56), "crystals": (76, 70), "ruin": (104, 104), "logs": (80, 58),
         "tree": (104, 122), "rock": (70, 66), "crate": (70, 66), "ore": (78, 74), "barrels": (66, 66), "fire": (70, 76), "inn": (176, 170),
         "cottage": (160, 150), "hut": (136, 130), "barn": (170, 170), "mill": (176, 180), "store": (160, 170),
         "towerdown": (150, 100), "walter": (146, 173), "papermill": (165, 183), "tent": (165, 142), "lodge": (168, 159), "bridge": (165, 154), "bridgecut": (150, 174), "bus": (168, 144),
         "phonebox": (62, 97), "chapel": (165, 156), "skull": (128, 121), "stones": (150, 125), "crane": (150, 147), "ship": (172, 178), "airship": (190, 178), "statue": (86, 150), "hull": (190, 96)}
PROPS |= {k: {"chapel_white": (232, 218), "inn_white": (186, 180)}.get(k) or PROPS[k.split("_")[0]] for k in DRESSED if "_" in k}
PROPS |= {"house_sky": (190, 190), "chapel_sky": (190, 210), "spire": (230, 240), "weighhouse": (200, 220), "orrery": (130, 140), "pylon": (100, 170), "anchor": (72, 160), "fountain": (130, 140), "gatehouse": (180, 190),
          "skyship": (230, 190), "belltower": (100, 180), "heartstone": (170, 200), "goldtree": (128, 128), "bluetree": (116, 138), "lamp": (40, 96), "winch": (92, 92), "planter": (74, 66), "goldfern": (66, 62),
          "nest": (110, 84), "totem": (70, 120), "chair5": (150, 150)}
TINT = {"night": (160, 172, 220), "dusk": (236, 216, 222)}
SKY, BASE = 96, 2                               # room above the map for heads, and how thick the ground is


class Screen(Hud):
    spin = 0                                    # quarter turns of the camera

    def __init__(self, surface, quick=False, leave=None, fight=FIGHTS[0], saved=None, go_on=None, party=None):
        self.s = surface
        self.fight, self.saved, self.go_on, self.party = fight, saved, go_on, party
        self.leave = leave or self.quit          # where "Quit" goes
        self.plain = False                      # a picture, with no health bars
        self.quick = quick                      # tools use this to skip the waiting
        self.shades, self.words, self.marks = {}, {}, {}
        self.mouse = (0, 0)
        self.fast = self.held = self.flat = False
        self.t = 0.0
        self.zoom, self.area = 1.0, VIEW
        self.sky = self.make_sky()
        self.restart()

    def restart(self):
        self.b = self.fight.build(self.saved, self.party)
        self.stage, self.plain, self.zoom = None, False, 1.0      # whoever's acting, while there's a scene on
        self.history = []                       # how things stood at the start of your last few turns
        self.sync()
        self.shown_copper = self.b.copper
        self.skill, self.hover, self.in_beat = None, None, False
        self.heard, self.quiet_till = set(), 0     # what they've said between turns, and when they can talk again
        self.lines, self.line = self.fight.intro(self.saved), 0
        self.held_one = None                    # who you're placing
        self.bench = []                         # who isn't coming
        self.mode = "talk" if self.lines else "wait"
        if self.b.zone and not self.quick:
            self.bench = [u for u in self.b.side("squad") if u.yours][self.b.most:]
            if not self.lines:
                self.mode = "place"
        self.pause, self.menu, self.sheet = 0, None, None
        self.buttons, self.blocks = [], []
        self.last_told, self.group = None, None     # the class whose skills are open in the menu
        self.reach, self.aims, self.guess, self.told, self.point = {}, [], None, None, None
        self.cam, self.cam_to = [0.0, 0.0], [0.0, 0.0]
        self.burst = 0                          # steam in the air
        self.old, self.fade = None, 0           # the last view, while it fades into the next one
        self.look_at(self.b.units[0].pos, True)
        if not self.quick and (self.lines or self.fight.id == "boss"):
            self.mode = "talk"
            self.stage = Stage(self, "open")

    def sync(self):
        """Make what's on screen match the battle."""
        self.view = {u.id: [*map(float, u.pos), float(self.b.tile(u.pos).h)] for u in self.b.units}
        self.hp = {u.id: u.hp for u in self.b.units}
        self.gone, self.pops, self.play, self.grey = set(), [], None, set(self.b.grey)
        self.glows, self.boxes, self.opened = [], set(self.b.chests), {}
        self.act, self.shakes, self.fading = None, {}, {}
        self.dropping = []                      # pieces of the map on their way down: [how long, tile, kind, height, under]

    # ---- where things are
    @property
    def size(self):
        """Width and depth of a tile, and the height of a step. The flat map fits on the screen."""
        if self.flat:
            ts = min(50, (self.area.h - 10) // self.b.d, self.area.w // self.b.w)
            return ts, ts, 0
        if self.zoom not in SIZES:
            SIZES[self.zoom] = tuple(round(v * self.zoom) for v in (TW, TH, HS))
        return SIZES[self.zoom]

    @property
    def rot(self):
        """The flat map never turns."""
        return 0 if self.flat else self.spin

    def turned(self, x, y):
        """Where a tile is from this side of the map."""
        w, d = self.b.w - 1, self.b.d - 1
        return ((x, y), (d - y, x), (w - x, d - y), (y, w - x))[self.rot]

    def across(self, dx, dy):
        """A step on the screen, as a step on the real map."""
        return ((dx, dy), (dy, -dx), (-dx, -dy), (-dy, dx))[self.rot]

    def seen(self, way):
        """Which way somebody looks to be facing from here."""
        dx, dy = DIRS[way]
        q = ((dx, dy), (-dy, dx), (-dx, -dy), (dy, -dx))[self.rot]
        return next(k for k, v in DIRS.items() if v == q)

    def turn(self, by):
        """Walk the camera round to the next side."""
        if self.flat:
            self.flat = False
        else:
            self.change(spin=(self.spin + by) % 4)

    def closer(self):
        self.flat = False
        self.change(zoom=ZOOMS[(ZOOMS.index(self.zoom) + 1) % len(ZOOMS)])

    def change(self, **how):
        """A new view, still looking at the same place."""
        at = min(((x, y) for x in range(self.b.w) for y in range(self.b.d) if self.b.inside((x, y))),
                 key=lambda p: math.dist(self.middle(*p, self.b.tile(p).h), self.area.center))
        u = self.b.active
        if u and self.b.inside(u.pos):
            at = u.pos
        self.old, self.fade = self.s.copy(), .22
        for k, v in how.items():
            setattr(self, k, v)
        self.look_at(at, True)
        self.hover = self.pick(self.mouse)

    def spot(self, x, y, h):
        """Where the middle of a tile is, before the camera."""
        tw, th, hs = self.size
        x, y = self.turned(x, y)
        return (x - y) * tw / 2, (x + y + 1) * th / 2 - h * hs

    def middle(self, x, y, h):
        """Where the middle of a tile is on the screen."""
        if self.flat:
            ts = self.size[0]
            return (round(self.area.centerx + (x + .5 - self.b.w / 2) * ts), round(self.area.centery + (y + .5 - self.b.d / 2) * ts))
        wx, wy = self.spot(x, y, h)
        jolt = math.sin(self.t * 70) * 7 * self.stage.quake if self.stage and self.stage.quake else 0
        return round(self.area.centerx + wx - self.cam[0]), round(self.area.centery + wy - self.cam[1] + jolt)

    def point_cam(self, x, y):
        """Keep the map on the screen, and in the middle if all of it fits."""
        tw, th, hs = (round(v * self.zoom) for v in (TW, TH, HS))
        b = self.b
        high = min(sum(self.turned(x, y)) * th / 2 - b.tile((x, y)).h * hs for y in range(b.d) for x in range(b.w) if b.inside((x, y))) - SKY * self.zoom
        w, d = (b.d, b.w) if self.spin % 2 else (b.w, b.d)
        for i, (want, low, top, room) in enumerate(((x, -d * tw / 2, w * tw / 2, self.area.w),
                                                    (y, high, (b.w + b.d) * th / 2 + BASE * hs, self.area.h))):
            spare = (top - low - room) / 2
            mid = (top + low) / 2
            self.cam_to[i] = mid if spare <= 0 else max(mid - spare, min(mid + spare, want))

    def look_at(self, p, now=False):
        if not self.b.inside(p):
            return
        flat, self.flat = self.flat, False
        self.point_cam(*self.spot(*p, self.b.tile(p).h))
        self.flat = flat
        if now:
            self.cam = list(self.cam_to)

    def scroll(self, down, across=0):
        self.point_cam(self.cam_to[0] + across, self.cam_to[1] + down)

    def pick(self, m):
        if any(r.collidepoint(m) for r in self.blocks):
            return None
        tw, th, _ = self.size
        for x, y in sorted(((x, y) for x in range(self.b.w) for y in range(self.b.d) if self.b.inside((x, y))), key=lambda p: -sum(self.turned(*p))):
            cx, cy = self.middle(x, y, self.b.tile((x, y)).h)
            dx, dy = abs(m[0] - cx) / (tw / 2), abs(m[1] - cy) / (th / 2)
            if (max(dx, dy) if self.flat else dx + dy) <= 1:
                return x, y
        return None

    def looking_at(self):
        """Whoever the mouse is on, on the map or in the turn order."""
        o = self.point or (self.b.at(self.hover) if self.hover else None)
        return None if o and (o.side == "foe" and self.b.hidden or o in self.bench) else o

    # ---- input
    def handle(self, e):
        if e.type == pygame.MOUSEMOTION:
            self.mouse, self.hover = e.pos, self.pick(e.pos)
        elif e.type == pygame.MOUSEWHEEL:
            self.scroll(-e.y * 60)
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 3:
            if self.sheet:
                self.close_sheet()
            elif self.mode == "place":
                here = self.b.at(self.hover) if self.hover else None
                self.sit_out(here) if here in self.placed() and not self.held_one else self.hold(self.held_one)
            elif not self.menu:
                self.back()
        elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
            self.mouse, self.hover = e.pos, self.pick(e.pos)
            if self.mode == "talk" and not self.menu and not self.sheet:
                skip = next((act for r, act in self.buttons if r.collidepoint(e.pos)), None)
                return skip() if skip else self.hurry() or self.talk_on()
            for r, act in reversed(self.buttons):
                if r.collidepoint(e.pos):
                    return act()
            if self.hover and not self.menu and not self.sheet:
                self.click(self.hover)
        elif e.type == pygame.KEYDOWN:
            self.key(e.key)
        elif e.type == pygame.KEYUP and e.key == pygame.K_f:
            self.held = False

    def key(self, k):
        if self.sheet:
            self.sheet = None if k in (pygame.K_ESCAPE, pygame.K_c) else self.sheet
            return
        if self.menu:
            return self.close_menu() if k == pygame.K_ESCAPE else None
        if k == pygame.K_f:
            self.held = True
            return
        if self.mode == "talk":
            if k in (pygame.K_SPACE, pygame.K_RETURN):
                self.hurry() or self.talk_on()
            elif k == pygame.K_ESCAPE:
                self.open_menu()
            return
        if self.mode == "over":
            if k in (pygame.K_RETURN, pygame.K_SPACE) and self.beaten and self.go_on:
                return self.go_on(self.b.saved or self.saved)
            return self.restart() if k == pygame.K_r else self.rewind() if k == pygame.K_b else self.open_menu() if k == pygame.K_ESCAPE else None
        if k == pygame.K_c:
            return self.open_sheet(self.looking_at() or self.b.active)
        if k == pygame.K_t:
            return self.flip_view()
        if k == pygame.K_ESCAPE:
            return self.back() if self.mode in ("aim", "facing") or self.group else self.open_menu()
        if k in (pygame.K_q, pygame.K_r):
            return self.turn(-1 if k == pygame.K_q else 1)
        if k == pygame.K_z:
            return self.closer()
        if self.mode == "place" and k in (pygame.K_RETURN, pygame.K_SPACE):
            return self.begin()
        if self.mode == "facing":
            way = {pygame.K_DOWN: "down", pygame.K_s: "down", pygame.K_UP: "up", pygame.K_w: "up", pygame.K_LEFT: "left",
                   pygame.K_a: "left", pygame.K_RIGHT: "right", pygame.K_d: "right"}.get(k)
            if way:                         # the way it looks on the screen
                return self.finish(next(w for w in DIRS if self.seen(w) == way))
            if k in (pygame.K_SPACE, pygame.K_RETURN):
                return self.finish(self.b.active.facing)
        elif k in (pygame.K_UP, pygame.K_w):
            return self.scroll(-60)
        elif k in (pygame.K_DOWN, pygame.K_s):
            return self.scroll(60)
        if k in (pygame.K_LEFT, pygame.K_RIGHT) and self.mode != "facing":
            return self.scroll(0, 60 if k == pygame.K_RIGHT else -60)
        if self.mode in ("act", "aim"):
            rows = self.entries(self.b.active)
            if pygame.K_1 <= k <= pygame.K_9 and k - pygame.K_1 < len(rows):
                row = rows[k - pygame.K_1]
                self.open_group(row) if isinstance(row, str) else self.choose(row)
            elif k == pygame.K_u:
                self.undo()
            elif k == pygame.K_b:
                self.rewind()
            elif k in (pygame.K_e, pygame.K_SPACE):
                self.start_facing()

    @property
    def beaten(self):
        """Is this fight done, in the way that lets the story go on?"""
        return self.b.result == "ambush" or self.b.result == "won" and not self.fight.ambush

    def flip_view(self):
        self.flat = not self.flat

    def flip_fast(self):
        self.fast = not self.fast

    def open_menu(self):
        self.menu = "pause"

    def open_controls(self):
        self.menu = "controls"

    def close_menu(self):
        self.menu = "pause" if self.menu == "controls" else None

    def open_sheet(self, u):
        self.sheet = u

    def close_sheet(self):
        self.sheet = None

    def quit(self):
        pygame.event.post(pygame.event.Event(pygame.QUIT))

    @property
    def can_rewind(self):
        return self.mode in ("act", "aim", "facing", "over") and not self.b.ambush and not self.beaten and len(self.history) > (self.mode != "over" and not self.changed)

    @property
    def changed(self):
        """Have you done anything yet this turn?"""
        return self.b.moved or self.b.acted or self.b.walked

    def rewind(self):
        """Back to the start of this turn, or of your turn before it."""
        if not self.can_rewind:
            return
        if self.mode != "over" and not self.changed:
            self.history.pop()
        self.b = copy.deepcopy(self.history[-1])
        self.sync()
        self.shown_copper = self.b.copper
        self.mode, self.skill, self.group, self.pause = "act", None, None, 0
        self.look_at(self.b.active.pos)

    def start_facing(self):
        self.mode, self.skill = "facing", None
        self.look_at(self.b.active.pos)

    def back(self):
        if self.mode in ("aim", "facing"):
            self.mode, self.skill = "act", None
        else:
            self.group = None

    def chat(self):
        """Somebody might have something to say before the next turn."""
        turning = self.fight.turning(self.b)
        if turning is not None:
            self.quiet_till = self.b.turns + 3
            self.lines, self.line, self.mode, self.in_beat = turning, 0, "talk", True
            self.stage = None if self.quick else Stage(self, "aside")
            return True
        m = None if self.b.ambush or self.b.turns < self.quiet_till else self.fight.moment(self.b, self.heard)
        if m:
            self.heard.add(m[0])
            self.quiet_till = self.b.turns + 3
            self.lines, self.line, self.mode, self.in_beat = m[1], 0, "talk", True
            self.stage = None if self.quick or self.b.ambush else Stage(self, "aside")
        return bool(m)

    def skip(self):
        """Straight to the end of the scene."""
        self.stage.finish()
        self.line = len(self.lines)
        self.talk_on()

    def talk_on(self):
        if self.stage and self.stage.busy:          # the first click only hurries them up
            self.stage.finish()
            if self.lines:
                return
        self.line += 1
        if self.b.ambush and self.line < len(self.lines) and self.lines[self.line][0] == "radio":
            self.b.weather = "rain"             # here too
        if self.stage and self.line < len(self.lines):
            self.stage.say(self.line)
        if self.line >= len(self.lines):
            if self.stage:
                self.stage.close()
                self.look_at(self.b.units[0].pos, True)
            if self.in_beat and self.b.traitor and self.fight.turning(self.b) is not None:
                self.b.betray()                 # nobody changes colour until they've said why
                for u in self.b.units:
                    if u.id not in self.view or u.id == self.b.turned:
                        self.view[u.id], self.hp[u.id] = [*map(float, u.pos), float(self.b.tile(u.pos).h)], u.hp
                        self.gone.discard(u.id)
                        self.glows.append([0.0, u.id])
                self.look_at(next(u for u in self.b.units if u.id == self.b.turned).pos)
                self.in_beat, self.mode, self.pause = False, "wait", .8
            elif self.in_beat:
                self.in_beat, self.mode = False, "wait"
            elif self.b.zone and not self.b.turns and not self.quick:
                self.mode = "place"
            elif self.b.result == "won" and self.fight.ambush:
                start_ambush(self.b)
                self.sync()
                self.mode = "wait"
            else:
                self.mode = "over" if self.b.result else "wait"

    # ---- before the fight
    def placed(self):
        return [u for u in self.b.side("squad") if u.yours and u not in self.bench]

    def hold(self, u):
        """Pick somebody up, or put them down."""
        self.held_one = None if self.held_one is u else u

    def put(self, p):
        """Click a tile: pick up whoever's there, or put down whoever you're holding. Two people swap."""
        here = next((u for u in self.placed() if u.pos == p), None)
        u = self.held_one
        if u is None:
            self.held_one = here
        elif p in self.b.zone and here is not u:
            new = u in self.bench
            if new and here:                # they trade places, one sitting out
                self.bench[self.bench.index(u)] = here
                self.stand(u, p)
            elif new:
                if len(self.placed()) >= self.b.most:
                    return
                self.bench.remove(u)
                self.stand(u, p)
            else:
                if here:
                    self.stand(here, u.pos)
                self.stand(u, p)
            self.held_one = None
        elif here is u:
            self.held_one = None

    def stand(self, u, p):
        u.pos = p
        self.view[u.id] = [*map(float, p), float(self.b.tile(p).h)]

    def sit_out(self, u):
        if len(self.placed()) > 1 and u not in self.bench:
            self.bench.append(u)
            self.held_one = None

    def begin(self):
        surprise = self.b.hidden
        self.b.begin(self.placed())
        self.held_one, self.bench, self.mode = None, [], "wait"
        self.sync()
        if surprise:
            for u in self.b.side("foe"):
                self.pop(u, "Ambush!", RED)
            self.pause = .9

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
            self.look_at(b.active.pos)

    def click(self, p):
        b = self.b
        if self.mode == "place":
            return self.put(p)
        if self.mode == "aim" and p in b.targets(b.active, self.skill):
            b.use(self.skill, p)
            self.after()
        elif self.mode == "act" and not b.moved and p in b.reachable(b.active):
            b.move(p)
            self.mode = "wait"
        elif self.mode == "facing" and p != b.active.pos:
            self.finish(direction(b.active.pos, p))

    def after(self):
        self.mode, self.skill, self.group = "wait", None, None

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
        self.t += dt
        self.fade, self.burst = max(0, self.fade - dt), max(0, self.burst - dt)
        self.opened = {p: t + dt for p, t in self.opened.items() if t + dt < 1.6}
        if self.menu or self.sheet:
            return
        self.cam = [a + (b - a) * min(1, dt * (5 if self.stage else 9)) for a, b in zip(self.cam, self.cam_to)]
        dt *= 3 if self.fast or self.held else settings.now["speed"]
        self.glows = [[t + dt, who] for t, who in self.glows if t + dt < 1.4]
        self.shakes = {k: t + dt for k, t in self.shakes.items() if t + dt < .34}
        for k in list(self.fading):
            self.fading[k] += dt
            if self.fading[k] >= .5:
                del self.fading[k]
                self.gone.add(k)
        if self.act:
            self.act.t += dt
            if self.act.t >= self.act.ends:
                self.act = None
        self.pops = [(t - dt, *rest) for t, *rest in self.pops if t - dt > 0]
        self.dropping = [[t + dt, *rest] for t, *rest in self.dropping if t + dt < 2.4]
        if self.mode == "talk":
            if self.stage:
                self.stage.update(dt)
                if not self.stage.busy and not self.lines:      # nobody had anything to say
                    self.talk_on()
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
            self.lines = self.fight.won if self.b.result == "won" else self.fight.lost[self.b.result][1]
            self.line, self.mode = 0, "talk" if self.lines else "over"
            if self.lines and self.b.result == "won" and not self.quick:
                self.stage = Stage(self, "after")
        elif self.b.active is None and self.chat():
            pass
        elif self.b.active is None:
            u = self.b.next_turn()
            if u.up and u.yours and not self.b.ambush:
                events, self.b.events = self.b.events, []       # don't play these again after a rewind
                self.history = [*self.history[-(REWINDS):], copy.deepcopy(self.b)]
                self.b.events = events
        elif not self.b.active.yours:
            ai.take_turn(self.b)
        else:
            self.mode = "facing" if self.b.moved and self.b.acted else "act"
            self.look_at(self.b.active.pos)

    def pop(self, u, text, col, late=0.0):
        self.pops.append((1.3 + late, u.id, text, col, 1.3))

    def start(self, ev):
        kind, *a = ev
        if kind == "beat":
            lines = beat(*a)
            if lines:
                self.lines, self.line, self.mode, self.in_beat = lines, 0, "talk", True
            return
        if kind == "move":
            self.play = ["move", a[0], a[1], 0.0]
            self.look_at(a[1][-1])
        elif kind == "slide":
            self.play = ["slide", a[0], [a[1], a[2]], 0.0]
        elif kind == "place":
            self.view[a[0].id] = [*map(float, a[1]), float(self.b.tile(a[1]).h)]
        elif kind == "turn":
            self.look_at(a[0].pos)
            self.pause = .1 if a[0].yours else .45
        elif kind == "use":
            self.pop(a[0], a[1].name, GOLD)
            self.look_at(a[2] if a[2] != self.b.mast else a[0].pos)
            u, sk, p = a
            sweep = [o.pos for o in self.b.units if o.side != u.side and o.up and abs(o.pos[0] - u.pos[0]) + abs(o.pos[1] - u.pos[1]) == 1] if sk.kind == "sweep" else [o.pos for o in self.b.threaded(u)] if sk.kind == "snap" else []
            tiles = sweep or ([q for q in self.b.area(sk, p) if not self.b.tile(q).solid] if sk.area else [])
            self.act = effects.Act(sk, u, p, math.dist(u.pos, p), tiles)
            self.pause = self.act.lands
        elif kind == "hurt":
            u, amount, soaked, left, why = a
            self.hp[u.id] = left
            self.pop(u, f"-{amount}" if amount else "Blocked", RED if amount else BLUE)
            self.shakes[u.id] = 0.0
            if why:
                self.pop(u, why[0][0].upper() + why[0][1:], PALE, .25)
            self.pause = .6
        elif kind in ("heal", "rise"):
            self.hp[a[0].id] = a[-1]
            self.pop(a[0], f"+{a[1]}", GREEN)
            self.glows.append([0.0, a[0].id])
            self.pause = .5
        elif kind == "fell":
            far = {p: (p[0] * 7 + p[1] * 13) % 11 for p, *_ in a[0]}
            self.dropping += [[-.06 * far[p], p, k, h, under] for p, k, h, under in a[0]]
            if a[0]:
                self.look_at(a[0][len(a[0]) // 2][0])
            self.boxes &= set(self.b.chests)
            self.pause = 1.3
        elif kind == "crossed":
            self.struck, self.pause = self.t, 1.1
        elif kind == "note":
            self.pop(a[0], a[1], BLUE, .2)
            self.pause = .4
        elif kind == "join":
            u = a[0]
            self.view[u.id] = [*map(float, u.pos), float(self.b.tile(u.pos).h)]
            self.hp[u.id] = u.hp
            self.glows.append([0.0, u.id])
            self.pause = .6
        elif kind == "erupt":
            self.burst = 1.1
            self.look_at(a[0][0])
            self.pause = .5
        elif kind == "chest":
            self.boxes.add(a[0])
            self.look_at(a[0])
            self.pause = .5
        elif kind == "loot":
            u, p, gold, items = a
            self.boxes.discard(p)
            self.opened[p] = 0.0
            for i, words in enumerate([f"+{gold} gold"] * bool(gold) + [ITEMS[i].name for i in items]):
                self.pop(u, words, GOLD, .45 * i)
            self.pause = .7
        elif kind == "strip":
            self.shown_copper = a[1]
            self.pause = .5
        elif kind == "erased":
            self.gone.add(a[0].id)
            x, y, _ = self.view[a[0].id]
            self.grey.add((round(x), round(y)))
            self.pause = .8
        elif kind == "down":
            if a[0].side == "foe" or a[0].pal:
                self.fading[a[0].id] = 0.0
            self.pause = .5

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
    def think(self):
        """Work out once a frame what the map and the cards both need."""
        b, u = self.b, self.b.active
        mine = u and u.yours
        self.reach = b.reachable(u) if mine and self.mode == "act" and not b.moved else {}
        self.path = b.path_to(self.hover, self.reach[self.hover]) if self.hover in self.reach else []
        self.aims = b.targets(u, self.skill) if self.mode == "aim" else []
        self.guess, self.hits = None, []
        if self.mode == "aim" and self.skill.target == "tile" and self.hover in self.aims and self.skill.kind == "healarea":
            n, tiles = round(b.strength(u, self.skill)), b.area(self.skill, self.hover)
            self.hits = [(o, min(n, o.max_hp - o.hp), []) for o in b.units if o.side == u.side and o.up and o.pos in tiles]
        elif self.mode == "aim" and self.skill.target == "tile" and self.hover in self.aims and self.skill.area and self.skill.power:
            self.hits = [(o, *b.damage(u, self.skill, o)) for o in b.swept(u, self.skill, self.hover)]
        o = b.at(self.hover) if self.hover else None
        if self.mode == "aim" and o and self.hover in self.aims:
            if self.skill.target == "tile":
                pass
            elif self.skill.kind in ("heal", "cleanse"):
                n = min(o.max_hp - o.hp, round(b.strength(u, self.skill)))
                self.guess = (o, o.hp + n, n, [])
            elif self.skill.target == "foe":
                n, why = b.damage(u, self.skill, o)
                self.guess = (o, max(0, o.hp - max(0, n - o.ward)), n, why)

    def draw(self):
        self.s.blit(self.behind(), (0, 0))
        self.think()
        self.buttons, self.blocks = [], []
        point, self.point = self.point, None
        self.last_told = self.told
        self.draw_map(point)
        if self.b.sky in TINT:
            self.s.fill(TINT[self.b.sky], special_flags=pygame.BLEND_RGB_MULT)
        self.draw_weather()
        if self.old and self.fade > 0:
            self.old.set_alpha(round(255 * self.fade / .22))
            self.s.blit(self.old, self.area, self.area)
        if settings.now["light"]:
            light.finish(self.s, self.t)
        if self.mode == "place":
            self.draw_place()
        elif self.mode != "talk":
            self.draw_hud()
        else:
            full = self.stage and self.stage.full
            if self.stage:
                self.stage.draw_signs()
            if full:
                self.stage.draw_frame()
                self.button(pygame.Rect(W - 132, 6, 116, 34), self.skip, True, False, 14, "Skip Scene")
            else:
                self.draw_banner()
            if self.lines and not (full and self.stage.busy):
                self.draw_talk()
        if self.mode == "over":
            self.draw_over()
        if self.sheet:
            self.draw_sheet(self.sheet)
        if self.menu:
            self.draw_pause()

    def behind(self):
        """Stars, or what you'd see from up in the clouds."""
        return art.clouds(self.b.sky, (W, H)) if self.b.sky else self.sky

    def make_sky(self):
        """A dark blue sky with a few stars joined up, behind the map."""
        s, r = pygame.Surface((W, H)), random.Random(8)
        for y in range(H):
            k = y / H
            pygame.draw.line(s, (round(9 + 9 * k), round(14 + 16 * k), round(32 + 24 * k)), (0, y), (W, y))
        stars = [(r.randrange(W), r.randrange(H)) for _ in range(170)]
        for i, p in enumerate(stars):
            c = r.randrange(50, 130)
            pygame.draw.circle(s, (c, c, min(255, c + 30)), p, 1 if i % 9 else 2)
        for i in range(0, 40, 5):
            near = sorted(stars, key=lambda q: math.dist(q, stars[i]))[1:4]
            pygame.draw.aalines(s, (44, 58, 96), False, [stars[i], *near])
        return s

    def draw_weather(self):
        """Rain falls and wind blows across the map, behind the frames."""
        if not self.b.weather or self.flat:
            return
        if self.b.weather == "rain":
            self.shade(pygame.Rect(0, 0, W, H), (10, 20, 50), 70)
        if self.b.weather == "fog":
            for i in range(7):
                wide = 620 + i % 3 * 160
                x = (i * 263 + self.t * (16 + i * 5)) % (W + wide) - wide
                k = ("fog", wide)
                if k not in self.marks:
                    im = pygame.Surface((wide // 8, 20), pygame.SRCALPHA)
                    for n in range(9, 0, -1):
                        pygame.draw.ellipse(im, (196, 208, 226, 9 * (10 - n)), pygame.Rect(0, 0, wide // 8 * n // 9, 20 * n // 9).move(wide // 16 * (9 - n) // 9, 10 * (9 - n) // 9))
                    self.marks[k] = pygame.transform.smoothscale(im, (wide, 170))
                self.s.blit(self.marks[k], (x, 40 + i * 71))
            return
        r = random.Random(5)
        for _ in range(150 if self.b.weather == "rain" else 46):
            x, y, fast = r.uniform(0, W), r.uniform(0, H), r.uniform(.8, 1.3)
            if self.b.weather == "rain":
                y = (y + self.t * 900 * fast) % (H + 40) - 20
                x = (x - self.t * 130 * fast) % W
                pygame.draw.aaline(self.s, (120, 150, 196), (x, y), (x - 4, y + 20 * fast))
            else:
                x = (x + self.t * 620 * fast) % (W + 200) - 100
                y += math.sin(self.t * 2 + x / 90) * 10
                pygame.draw.aaline(self.s, (168, 176, 180), (x, y), (x + 52 * fast, y + 3))

    def diamond(self, cx, cy, grow=0):
        tw, th, _ = self.size
        if self.flat:
            r = tw / 2 + grow
            return [(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r), (cx - r, cy + r)]
        return [(cx, cy - th / 2 - grow / 2), (cx + tw / 2 + grow, cy), (cx, cy + th / 2 + grow / 2), (cx - tw / 2 - grow, cy)]

    def mark(self, cx, cy, col, alpha=80, edge=True):
        """Colour over a tile, with a brighter edge."""
        tw, th, _ = self.size
        k = (tw, th, col, alpha, edge)
        if k not in self.marks:
            im = pygame.Surface((tw + 2, th + 2), pygame.SRCALPHA)
            shape = self.diamond(tw / 2 + 1, th / 2 + 1, -3 if edge else 0)
            pygame.draw.polygon(im, (*col, alpha), shape)
            if edge:
                pygame.draw.polygon(im, (*col, min(255, alpha + 120)), shape, 2)
            self.marks[k] = im
        self.s.blit(self.marks[k], (cx - tw // 2 - 1, cy - th // 2 - 1))

    def danger(self, o):
        """Everywhere an enemy could hit on their next turn."""
        b, out = self.b, set()
        hits = [s for s in o.skills if s.target == "foe"]
        for frm in [o.pos, *b.reachable(o)]:
            for dx in range(-7, 8):
                for dy in range(abs(dx) - 7, 8 - abs(dx)):
                    p = (frm[0] + dx, frm[1] + dy)
                    if p not in out and b.inside(p) and not b.tile(p).solid and any(b.in_range(s, frm, p) for s in hits):
                        out.add(p)
        return out

    def draw_map(self, point):
        b, u, z = self.b, self.b.active, self.zoom
        within, threat = set(), set()
        spread, kind = set(), self.skill
        if self.mode == "aim" and kind.target == "tile" and self.hover in self.aims:
            spread = set(b.area(kind, self.hover))
        elif self.mode == "act" and self.last_told and self.last_told.target == "self" and self.last_told.area and u:
            kind = self.last_told
            spread = set(b.area(kind, u.pos))
        if self.mode == "aim":
            within = {(x, y) for x in range(b.w) for y in range(b.d)
                      if not b.tile((x, y)).solid and (x, y) != u.pos and b.in_range(self.skill, u.pos, (x, y))}
        o = self.looking_at() or point
        if self.mode in ("act", "place") and o and o.side == "foe" and o.up and not o.untouchable:
            key = (o.id, b.turns, b.moved, b.acted, u and u.pos)
            if getattr(self, "threat_key", None) != key:
                self.threat_key, self.threat = key, self.danger(o)
            threat = self.threat
        where, mine_home = {}, u and u.side == "squad" and u.home
        for o in b.units:
            if o.id not in self.gone and o not in self.bench and not (b.hidden and o.side == "foe") and not (self.stage and o.id in self.stage.hidden):
                x, y = self.turned(*self.view[o.id][:2])
                where.setdefault((math.ceil(x - .01), math.ceil(y - .01)), []).append(o)
        for piece in self.dropping:
            self.draw_dropping(*piece)
        lying = {at: (o, due, n) for o, at, due, n in b.bodies if self.hp[o.id] <= 0 and o.id not in self.fading}
        for p in sorted(((x, y) for x in range(b.w) for y in range(b.d) if b.inside((x, y))), key=lambda p: (sum(self.turned(*p)), self.turned(*p)[0])):
            cx, cy = self.middle(*p, b.tile(p).h)
            if not (-90 < cx < W + 90 and -60 < cy < H + 190 * z):      # off the screen
                continue
            self.draw_tile(*p)
            if p in b.cracked:
                self.draw_cracks(cx, cy, p)
            if p in threat:
                self.mark(cx, cy, RED, 70)
            elif p in self.reach:
                self.mark(cx, cy, BLUE, 90)
            if self.mode == "place" and p in b.zone:
                home = self.held_one and b.at_home(self.held_one, p)
                self.mark(cx, cy, GREEN if home else BLUE, 130 if self.held_one else 95)
            if p in within and self.skill.target != "tile":
                self.mark(cx, cy, GOLD, 50)
            if p in self.aims:
                if self.skill.target != "tile":
                    self.mark(cx, cy, GREEN if self.skill.target in ("ally", "down", "other") else RED, 130)
                else:
                    self.mark(cx, cy, (150, 230, 160) if self.skill.kind == "healarea" else GOLD, 50)
            if p in spread and not b.tile(p).solid:
                self.mark(cx, cy, GREEN if kind.kind == "healarea" else RED, 130)
            if p == self.hover:
                pygame.draw.polygon(self.s, PALE, self.diamond(cx, cy, -1), 2)
            if self.hover in self.reach and p in self.path and p != u.pos:
                pygame.draw.circle(self.s, INK, (cx, cy), 7)
                pygame.draw.circle(self.s, GOLD, (cx, cy), 5)
            if p in b.fire:
                self.draw_fire(cx, cy, p)
            if u and u.has("thread") and p in u.trail and len(u.trail) > 1:
                self.mark(cx, cy, (214, 130, 240), 60)
            if not self.flat:
                self.draw_thing(*p)
                self.draw_deco(cx, cy, p, b.tile(p).kind)
            if u and self.mode == "act" and mine_home and p in self.reach and b.at_home(u, p):
                self.mark(cx, cy, GREEN, 60)
            if p in lying:
                self.draw_body(cx, cy, *lying[p])
            if p in self.boxes or p in self.opened:
                self.draw_chest(cx, cy, self.opened.get(p))
            for o in sorted(where.get(self.turned(*p), []), key=lambda o: (o.up, sum(self.turned(*self.view[o.id][:2])))):
                self.draw_token(o) if self.flat else self.draw_unit(o, o is point)
            if b.tile(p).kind == "tall" and not self.flat:      # it comes up to their knees
                im = art.prop("tuft", (round(40 * z), round(24 * z)), p in self.grey)
                self.s.blit(im, (cx - im.get_width() // 2 - round(9 * z), cy + round(17 * z) - im.get_height()))
        if self.mode == "facing":
            self.draw_ways(u)
        for o in b.units:
            if o.id not in self.gone and o not in self.bench and not (b.hidden and o.side == "foe") and not o.untouchable and not self.plain and (o.up or self.hp[o.id] > 0):
                cx, cy = self.middle(*self.view[o.id])
                half = self.size[0] // 2
                r = (pygame.Rect(cx - half + 5, cy + half - 10, half * 2 - 10, 7) if self.flat
                     else pygame.Rect(cx - 23 * z, cy - (86 * o.size + 4) * z, 46 * z, 8 * z))
                self.bar(r, self.hp[o.id] / o.max_hp, GREEN if o.side == "squad" else RED, self.guess[1] / o.max_hp if self.guess and self.guess[0] is o else None)
                if o.ward:
                    pygame.draw.rect(self.s, BLUE, r.inflate(4, 4), 2)
        if self.mode == "place" and self.held_one not in self.bench:
            u = self.held_one
        if u and u.id not in self.gone:
            cx, cy = self.middle(*self.view[u.id])
            cy += round(-26 if self.flat else -(86 * u.size + 20) * z) + round(math.sin(self.t * 4) * 3)
            for grow, col in ((3, INK), (1, GOLD), (-2, BLUE if u.side == "squad" else RED)):
                pygame.draw.polygon(self.s, col, [(cx, cy - 9 - grow), (cx + 7 + grow, cy), (cx, cy + 9 + grow), (cx - 7 - grow, cy)])
        if self.act and not self.flat:
            a, p = self.act, self.act.target
            up = 38 * z
            home = self.middle(*self.view[a.unit.id])
            to = (self.chest(p) if b.inside(p) else home)
            a.draw(self.s, (home[0], home[1] - up), to, [self.chest(q) for q in a.tiles], z)
        for t, uid, words, col, life in self.pops:
            if t <= life:
                cx, cy = self.middle(*self.view[uid])
                small = col == PALE
                self.outlined(words, cx, cy - 84 - round((life - t) * 24) + (26 if small else 0), 15 if small else 26 if words[:1] in "+-" else 18, col)

    def draw_deco(self, cx, cy, p, kind):
        """Grass, flowers, mushrooms and steam."""
        z = self.zoom
        if kind in DECO:
            what, w, h = DECO[kind]
            im = art.prop(what, (round(w * z), round(h * z)), p in self.grey)
            side = (p[0] * 7 + p[1] * 13) % 5 - 2
            self.s.blit(im, (cx - im.get_width() // 2 + round(side * 5 * z), cy + round((6 if kind != "spores" else 2) * z) - im.get_height()))
        elif kind == "vent":
            up = sum(1 for o in self.b.units if o.up) or 1
            left = math.ceil((self.b.steam - self.b.turns) / up)
            hot = self.burst > 0
            im = art.prop("steam", (round((84 if hot else 30) * z), round((120 if hot else 40) * z))).copy()
            im.set_alpha(235 if hot else 120 + round(50 * math.sin(self.t * 3 + p[0])))
            self.s.blit(im, (cx - im.get_width() // 2, cy + round(8 * z) - im.get_height()))
            if not self.plain:
                self.outlined(str(max(1, left)), cx, cy - round(8 * z), 17, RED if left <= 1 else GOLD)

    def draw_body(self, cx, cy, o, due, n):
        """Somebody who fell, and how long until they're a chest."""
        z = self.zoom
        if self.flat:
            self.text("Body", cx, cy - 9, 12, DIM, True, True)
            return
        im = pygame.transform.rotate(art.sprite(o.art, o.job, "down", (round(110 * z * o.size), round(86 * z * o.size))), 90)
        im.set_alpha(150)
        self.s.blit(im, (cx - im.get_width() // 2, cy - im.get_height() // 2))
        self.outlined(str(max(1, math.ceil((due - self.b.turns) / n))), cx, cy - round(34 * z), 20, GOLD)

    def draw_chest(self, cx, cy, opened):
        """A chest, open or shut. Shut ones glint now and then so you can spot them."""
        z = .7 if self.flat else self.zoom
        im = art.prop("chest_open" if opened is not None else "chest", (round(50 * z), round(46 * z)))
        if opened is not None and opened > 1:
            im = im.copy()
            im.set_alpha(round(255 * max(0, 1 - (opened - 1) / .6)))
        if not self.flat:
            ring = pygame.Rect(0, 0, round(46 * z), round(22 * z))
            ring.center = cx, cy
            self.s.blit(self.shadow(ring.size), ring)
        self.s.blit(im, (cx - im.get_width() // 2, cy + round(10 * z) - im.get_height()))
        k = (self.t * .6 + cx * .01) % 1
        if opened is None and k < .3:
            r, x, y = 9 * z * math.sin(math.pi * k / .3), cx + 12 * z, cy - 20 * z
            for dx, dy in ((r, 0), (0, r)):
                pygame.draw.line(self.s, (255, 246, 190), (x - dx, y - dy), (x + dx, y + dy), 2)

    def chest(self, p):
        """About where somebody's middle is, standing on that tile."""
        x, y = self.middle(*p, self.b.tile(p).h)
        return x, y - 38 * self.zoom

    def sides(self, name, x, y, cx, cy, tall, grey, left=True, right=True):
        """The two sides of a block that you can see."""
        tw, th, _ = self.size
        if left and tall > 0:
            self.s.blit(art.iso_side(name, x, tw // 2, tall, th // 2, True, grey), (cx - tw // 2, cy))
        if right and tall > 0:
            self.s.blit(art.iso_side(name, y, tw // 2, tall, th // 2, False, grey), (cx, cy))

    def draw_tile(self, x, y):
        b = self.b
        t, grey = b.tile((x, y)), (x, y) in self.grey
        tw, th, hs = self.size
        cx, cy = self.middle(x, y, t.h)
        name = t.kind if t.kind in GROUND else "dirt" if t.kind == "mast" else t.under
        if self.flat:
            self.s.blit(art.ground(name, x, y, tw, tw, grey), (cx - tw // 2, cy - tw // 2))
        else:
            front = [(x + dx, y + dy) for dx, dy in (self.across(0, 1), self.across(1, 0))]
            below = [b.tile(q).h if b.inside(q) else -BASE for q in front]
            falls = [t.kind == "water" and b.inside(q) and b.tile(q).kind == "water" for q in front]
            self.sides("water" if falls[0] else "cliff", x, y, cx, cy, (t.h - below[0]) * hs, grey, True, False)
            self.sides("water" if falls[1] else "cliff", x, y, cx, cy, (t.h - below[1]) * hs, grey, False, True)
            self.s.blit(art.iso_top(name, x, y, tw, th, grey), (cx - tw // 2 - 1, cy - th // 2 - 1))
        if grey:
            self.mark(cx, cy, (16, 16, 20), 70, False)
        light = (255, 244, 214) if t.h > 1 else (0, 10, 40)
        self.mark(cx, cy, light, min(70, 16 * (t.h - 1)) if t.h > 1 else 34 * (1 - t.h), False)
        top, right, low, left = self.diamond(cx, cy)
        if self.flat:
            pygame.draw.polygon(self.s, (40, 48, 50), [top, right, low, left], 1)
        elif settings.now["grid"]:
            pygame.draw.aalines(self.s, (70, 78, 78), True, [top, right, low, left])
        for step, line in (((0, 1), (left, low)), ((1, 0), (right, low)), ((0, -1), (top, right)), ((-1, 0), (left, top))):
            dx, dy = self.across(*step)
            q = x + dx, y + dy
            drop = t.h - b.tile(q).h if b.inside(q) else 0
            if drop > 0:
                pygame.draw.line(self.s, (250, 238, 200) if drop == 1 else (255, 206, 96), *line, 1 if drop == 1 else 2)
        if self.flat:
            if t.solid:
                self.shade(pygame.Rect(cx - tw // 2 + 3, cy - tw // 2 + 3, tw - 6, tw - 6), (20, 18, 24), 150)
                self.text({"wall": "Wall", "mast": "Mast"}.get(t.kind, t.kind.capitalize()), cx, cy - 10, 13, GOLD if t.kind == "mast" else PALE, True, True)
            else:
                self.text(str(t.h), cx + tw // 2 - 7, cy - tw // 2 + 3, 13, PALE, True, False, True)

    def draw_cracks(self, cx, cy, p):
        """This is coming loose. Get off it."""
        tw, th, _ = self.size
        r = random.Random(p[0] * 57 + p[1])
        self.mark(cx, cy, (226, 84, 44), 40 + round(8 * (1 + math.sin(self.t * 5))) * 4, False)
        for _ in range(3):
            a = r.uniform(0, 6.3)
            pts = [(cx, cy)]
            for k in (.32, .66, .95):
                a += r.uniform(-.5, .5)
                pts.append((cx + math.cos(a) * tw * .46 * k, cy + math.sin(a) * (tw if self.flat else th) * .46 * k))
            pygame.draw.lines(self.s, (24, 18, 20), False, pts, 3)

    def draw_dropping(self, t, p, kind, h, under):
        if self.flat:
            return
        tw, th, hs = self.size
        cx, cy = self.middle(*p, h)
        cy += round(900 * self.zoom * max(0, t) ** 2)
        if cy > H + 200:
            return
        name = kind if kind in GROUND else under
        for left in (True, False):
            self.sides("cliff", *p, cx, cy, (h + BASE) * hs, False, left, not left)
        self.s.blit(art.iso_top(name, *p, tw, th, False), (cx - tw // 2 - 1, cy - th // 2 - 1))
        if kind in PROPS:
            w, tall = PROPS[kind]
            im = art.prop(kind, (round(w * self.zoom), round(tall * self.zoom)))
            self.s.blit(im, (cx - im.get_width() // 2, cy + round(13 * self.zoom) - im.get_height()))

    def draw_fire(self, cx, cy, p):
        self.mark(cx, cy, (232, 110, 40), 90)
        z, r = self.zoom, random.Random(p[0] * 31 + p[1])
        for _ in range(5):
            x, y = cx + r.uniform(-20, 20) * z, cy + r.uniform(-7, 9) * z
            tall = (11 + 7 * math.sin(self.t * 9 + r.uniform(0, 6))) * z
            for w, col in ((6 * z, (232, 104, 36)), (3 * z, (255, 214, 110))):
                pygame.draw.polygon(self.s, col, [(x - w, y), (x, y - tall * (1 if w > 4 * z else .6)), (x + w, y)])

    def draw_thing(self, x, y):
        t, z = self.b.tile((x, y)), self.zoom
        tw, th, hs = self.size
        cx, cy = self.middle(x, y, t.h)
        grey = (x, y) in self.grey
        if t.kind == "wall":
            up = round(hs * .95)
            self.sides("wall", x, y, cx, cy - up, up, grey)
            self.s.blit(art.iso_top("wall", x, y, tw, th, grey), (cx - tw // 2 - 1, cy - up - th // 2 - 1))
            self.mark(cx, cy - up, (255, 255, 240), 60, False)
            pygame.draw.aalines(self.s, (210, 210, 190), True, self.diamond(cx, cy - up))
        elif t.kind in COVER:
            w, h = PROPS[t.kind]
            im = art.prop(t.kind, (round(w * z), round(h * z)), grey)
            if h > 80 and any((mx - ox, my - oy) in ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (2, 2)) for mx, my in [self.turned(x, y)]
                              for ox, oy in [*(self.turned(*o.pos) for o in self.b.units if o.up), *(self.turned(*p) for p in self.boxes)]):
                im = im.copy()              # don't hide whoever's behind it
                im.set_alpha(105)
            self.s.blit(im, (cx - im.get_width() // 2, cy + round(13 * z) - im.get_height()))
        elif t.kind == "mast":
            left = self.shown_copper / (self.b.max_copper or 1) if self.b.max_copper else 1
            im = art.prop("tower" if left > 0 else "towerdown", (round(74 * z), round(168 * z)) if left > 0 else (round(150 * z), round(100 * z))).copy()
            k = round(120 + 135 * left)                     # it goes dull as they strip the copper off
            im.fill((k, min(255, k + 8), min(255, k + 20), 255), special_flags=pygame.BLEND_RGBA_MULT)
            self.s.blit(im, (cx - im.get_width() // 2, cy + round(14 * z) - im.get_height()))

    def arrow(self, cx, cy, way, size, col):
        """An arrow lying on the ground, along the grid."""
        tw, th, _ = self.size
        gx, gy = DIRS[self.seen(way)]
        on = (lambda a, b: (cx + a, cy + b)) if self.flat else (lambda a, b: (cx + (a - b) * .9, cy + (a + b) * .9 * th / tw))
        tip = [on(gx * size, gy * size), on(-gy * size - gx * size * .4, gx * size - gy * size * .4),
               on(gy * size - gx * size * .4, -gx * size - gy * size * .4)]
        pygame.draw.polygon(self.s, col, tip)
        pygame.draw.polygon(self.s, INK if col == GOLD else (255, 255, 255), tip, 2 if size > 11 else 1)

    def draw_ways(self, u):
        for way, (dx, dy) in DIRS.items():
            lit = way == (direction(u.pos, self.hover) if self.hover and self.hover != u.pos else u.facing)
            x, y, h = self.view[u.id]
            cx, cy = self.middle(x + dx * .9, y + dy * .9, h)
            self.arrow(cx, cy, way, 20 if lit else 13, GOLD)
            cx, cy = self.middle(x + dx * 1.45, y + dy * 1.45, h)
            self.outlined({"up": "Up", "down": "Down", "left": "Left", "right": "Right"}[self.seen(way)], cx, cy - 10, 14, GOLD if lit else PALE)

    def draw_token(self, u):
        """Somebody on the flat map."""
        ts = self.size[0]
        r = pygame.Rect(0, 0, ts - 8, ts - 8)
        r.center = self.middle(*self.view[u.id])
        self.face(u, r, not u.up)
        pygame.draw.rect(self.s, GOLD if u is self.b.active else BLUE if u.side == "squad" else RED, r, 3)
        dx, dy = DIRS[u.facing]
        self.arrow(r.centerx + dx * ts * .44, r.centery + dy * ts * .44, u.facing, 8, BLUE if u.side == "squad" else RED)

    def draw_unit(self, u, point=False):
        z = self.zoom
        x, y, h = self.view[u.id]
        cx, cy = self.middle(x, y, h)
        team = GUEST if u.guest else BLUE if u.side == "squad" else RED
        big = (round(110 * z * u.size), round(86 * z * u.size))
        if not u.up and self.hp[u.id] <= 0 and u.id not in self.fading:
            im = pygame.transform.rotate(art.sprite(u.art, u.job, "down", big), 90)
            im.set_alpha(190)
            self.s.blit(im, (cx - im.get_width() // 2, cy - im.get_height() // 2))
            return
        ring = pygame.Rect(0, 0, round(48 * z), round(25 * z))
        ring.center = cx, cy
        if point:
            ring.inflate_ip(8, 4)
        self.s.blit(self.shadow(ring.size), ring)
        if not self.plain:
            pygame.draw.ellipse(self.s, GOLD if u is self.b.active or point else team, ring, max(2, round(3 * z)))
        facing = self.stage.face.get(u.id, u.facing) if self.stage else u.facing
        if self.play and self.play[0] == "move" and self.play[1] is u:
            path, i = self.play[2], int(self.play[3])
            facing = direction(path[i], path[min(i + 1, len(path) - 1)], facing)
        look = self.seen(facing)
        pose, slide = look, (0, 0)
        if self.act and self.act.unit is u and self.b.inside(self.act.target):
            slide = self.act.lean((cx, cy), self.middle(*self.act.target, self.b.tile(self.act.target).h))
            if self.act.striking:
                pose = f"strike_{look}"
        if self.stage:
            slide = slide[0], slide[1] + self.stage.lift(u.id)
        dx, dy = DIRS[facing]
        tip = self.middle(x + dx * .43, y + dy * .43, h)
        if look in ("up", "left") and not self.plain:
            self.arrow(*tip, facing, 9 * z, team)
        im = art.sprite(u.art, u.job, pose, big)
        shake = self.shakes.get(u.id)
        if shake is not None:               # hit: a white flash and a wobble
            slide = slide[0] + math.sin(shake * 62) * 6 * (1 - shake / .34) * z, slide[1]
            if shake < .12:
                im = im.copy()
                im.fill((150, 150, 150), special_flags=pygame.BLEND_RGB_ADD)
        if u.id in self.fading:
            im = im.copy()
            im.set_alpha(round(255 * max(0, 1 - self.fading[u.id] / .5)))
        if "hidden" in u.status:
            im = im.copy()
            im.set_alpha(110)
        self.s.blit(im, (cx - im.get_width() // 2 + round(slide[0]), cy + round(7 * z) - im.get_height() + round(slide[1])))
        if look in ("down", "right") and not self.plain:
            self.arrow(*tip, facing, 9 * z, team)
        for t, who in self.glows:
            if who == u.id:
                self.draw_glow(cx, cy, t / 1.4)

    def draw_glow(self, cx, cy, t):
        """Healing light: a soft column and sparks going up."""
        z, fade = self.zoom, math.sin(math.pi * min(1, .15 + t * .85))
        w, h = round(92 * z), round(150 * z)
        im = pygame.Surface((w, h))
        for i in range(w // 2, 0, -2):
            k = (1 - i / (w / 2)) ** 1.6 * fade
            pygame.draw.rect(im, (round(70 * k), round(150 * k), round(84 * k)), (w // 2 - i, 0, i * 2, h - round(12 * z)))
        ramp = pygame.Surface((w, h))
        for y in range(h):
            k = round(255 * min(1, y / (h * .75)))
            pygame.draw.line(ramp, (k, k, k), (0, y), (w, y))
        im.blit(ramp, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
        self.s.blit(im, (cx - w // 2, cy + round(12 * z) - h), special_flags=pygame.BLEND_RGB_ADD)
        for n in range(2):
            k = (t + n * .5) % 1
            ring = pygame.Rect(0, 0, round((40 + 50 * k) * z), round((20 + 25 * k) * z))
            ring.center = cx, cy
            pygame.draw.ellipse(self.s, (190, 255, 180), ring, max(1, round(3 * z * (1 - k))))
        r = random.Random(7)
        for _ in range(26):
            a, far, off, big = r.uniform(0, 6.28), r.uniform(8, 40), r.random(), r.uniform(1.4, 3.6)
            k = (t * 1.1 + off) % 1
            x, y = cx + math.cos(a + k * 2) * far * z, cy + math.sin(a + k * 2) * far * .5 * z - k * 118 * z
            s, col = big * z * (1 - k * .6), (255, 244, 176) if off > .5 else (180, 255, 170)
            pygame.draw.polygon(self.s, col, [(x, y - s * 2), (x + s * .7, y), (x, y + s * 2), (x - s * .7, y)])
            pygame.draw.polygon(self.s, col, [(x - s * 2, y), (x, y - s * .7), (x + s * 2, y), (x, y + s * .7)])

    def shadow(self, size):
        k = ("shadow", size)
        if k not in self.marks:
            im = pygame.Surface(size, pygame.SRCALPHA)
            pygame.draw.ellipse(im, (6, 8, 12, 150), im.get_rect())
            self.marks[k] = im
        return self.marks[k]
