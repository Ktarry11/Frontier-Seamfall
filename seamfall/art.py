"""Loads the pictures. Outfits and directions fall back, so art can arrive a piece at a time.

assets/sprites/folk_m/<job>/<direction>.png   the men's outfit for a class, worn by anybody hired (folk_f for women)
raider_m and raider_f are the same outfits in red, for enemies
A colour after a colon dyes the blue parts, such as mage_m:green
assets/sprites/<who>/<direction>.png          a hero's look in every starter class
assets/sprites/<who>/tier2/<direction>.png    a hero in any intermediate class, and tier3 for the master ones. Same face.
assets/sprites/<who>/down.png                 always there"""
import pathlib

import pygame

from . import classes, settings
from .masters import ONLY
from .secrets import WEARS_LIKE

ROOT = pathlib.Path(__file__).resolve().parents[1] / "assets"
_cache = {}


def _load(path, size):
    key = (path, size)
    if key not in _cache:
        im = pygame.image.load(str(path)).convert_alpha()
        w, h = size
        k = min(w / im.get_width(), h / im.get_height())
        _cache[key] = pygame.transform.smoothscale(im, (max(1, round(im.get_width() * k)), max(1, round(im.get_height() * k))))
    return _cache[key]


def chunk(size):
    """How many screen pixels make one pixel of the art."""
    return 2 if size <= 120 else 3


def _punch(c):
    """Fewer colours, and stronger ones."""
    r, g, b = c[:3]
    mid = (r + g + b) / 3
    return tuple(max(0, min(255, round((mid + (v - mid) * 1.18) * 1.06 / 17) * 17)) for v in (r, g, b))


def pixels(im, n, line=True):
    """Turns a painting into pixel art: big square pixels, fewer colours, and a dark outline."""
    w, h = max(2, im.get_width() // n), max(2, im.get_height() // n)
    low = pygame.transform.smoothscale(im, (w, h))
    out = pygame.Surface((w + 2, h + 2), pygame.SRCALPHA)
    solid = {}
    for y in range(h):
        for x in range(w):
            c = low.get_at((x, y))
            if c.a > 105:
                solid[x, y] = _punch(c)
    for (x, y), c in solid.items():
        out.set_at((x + 1, y + 1), (*c, 255))
    if line:
        for x, y in solid:
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q not in solid:
                    out.set_at((q[0] + 1, q[1] + 1), (24, 18, 30, 255))
    return pygame.transform.scale(out, ((w + 2) * n, (h + 2) * n))


def forget():
    """Load everything again, after the look changes."""
    _cache.clear()


def sprite_path(who, job, facing):
    """Facing can be a pose too, like strike_left. It falls back to just standing that way."""
    who = who.split(":")[0]
    if "_" in facing:
        home = ROOT / "sprites" / who.replace("raider_", "folk_")
        for p in (home / job.lower() / f"{facing}.png", home / f"{facing}.png"):
            if p.exists():
                return p
        facing = facing.split("_")[1]
    home = ROOT / "sprites" / who.replace("raider_", "folk_")
    if who[:5] in ("folk_", "raide") and not (home / job.lower()).exists():
        job = WEARS_LIKE.get(job) or classes.name(*classes.needs(*classes.find(job))[0])
    spot = classes.find(job)                # heroes get better clothes for an intermediate class, and again for a master one
    for tier in range((spot[0] if spot else 1 if job in ONLY else 0) if who[:5] not in ("folk_", "raide") else 0, 0, -1):
        for p in (home / f"tier{tier + 1}" / f"{facing}.png", home / f"tier{tier + 1}" / "down.png"):
            if p.exists():
                return p
    for p in (home / job.lower() / f"{facing}.png", home / job.lower() / "down.png", home / f"{facing}.png"):
        if p.exists():
            return p
    return home / "down.png"


DYES = {"cream": (1.5, 1.38, 1.12), "green": (.48, .88, .46), "ochre": (1.35, .92, .42), "grey": (.78, .76, .8)}


def dye(im, name):
    """Turns blue cloth another colour, so one outfit does for a few different enemies."""
    if name == "red":
        return redden(im)
    out, k = im.copy(), DYES[name]
    for y in range(im.get_height()):
        for x in range(im.get_width()):
            r, g, b, a = im.get_at((x, y))
            if a and b > r + 6 and b >= g:
                out.set_at((x, y), (*(min(255, round(b * c)) for c in k), a))
    return out


def redden(im):
    """Turns blue cloth red, so you can tell the other side apart."""
    out = im.copy()
    for y in range(im.get_height()):
        for x in range(im.get_width()):
            r, g, b, a = im.get_at((x, y))
            if a and b > r + 6 and b >= g:
                out.set_at((x, y), (min(255, round(b * 1.1)), round(g * .55), round(r * .7), a))
            elif a:
                out.set_at((x, y), (r, round(g * .9), round(b * .86), a))
    return out


def sprite(who, job, facing, size):
    key = (who, job, facing, size)
    if key not in _cache:
        p = sprite_path(who, job, facing)
        im = _load(p, size)
        if who.startswith("raider_"):
            im = redden(im)
        elif ":" in who:
            im = dye(im, who.split(":")[1])
        if settings.now["pixels"]:
            im = pixels(im, 2)
        # one picture looks down and to the left, so turn it round for the other two ways
        _cache[key] = pygame.transform.flip(im, True, False) if p.stem == "down" and facing.split("_")[-1] in ("right", "up") else im
    return _cache[key]


def portrait_size(who):
    p = ROOT / "portraits" / f"{who}.png"
    if ("size", who) not in _cache:
        _cache["size", who] = pygame.image.load(str(p)).get_size() if p.exists() else (0, 0)
    return _cache["size", who]


OWN = ("wanderer", "joss2", "freja", "freja2")         # their normal portrait fits in with their faces


def face_for(who, words):
    """The portrait to use while somebody's saying something: one of their faces, or the normal one."""
    from . import moods
    there = lambda m: portrait_size(f"moods/{who}_{m}")[0] > 0
    m = moods.best(there, moods.mood("joss" if who in ("wanderer", "joss2") else who.rstrip("2"), words))
    if not m and who not in OWN and there("serious"):
        m = "serious"           # their old portrait's cut differently, and their head would change size
    return f"moods/{who}_{m}" if m else who


def portrait(who, size):
    if ("portrait", who, size) in _cache:
        return _cache["portrait", who, size]
    p = ROOT / "portraits" / f"{who}.png"
    im = _cache["portrait", who, size] = _load(p, size) if p.exists() else None
    return im


FRAMES = 6


def effect(name, i, size, flip=False):
    """One frame of a painted effect, or None if there isn't one yet."""
    key = ("effect", name, i, size, flip)
    if key not in _cache:
        p = ROOT / "effects" / f"{name}.png"
        if not p.exists():
            _cache[key] = None
        else:
            strip = pygame.image.load(str(p)).convert_alpha()
            w = strip.get_width() // FRAMES
            n = 2 if settings.now["pixels"] else 1
            im = pygame.transform.smoothscale(strip.subsurface((i * w, 0, w, strip.get_height())), (max(1, size // n), max(1, size // n)))
            _cache[key] = pygame.transform.flip(pygame.transform.scale(im, (size, size)), flip, False)
    return _cache[key]


def skill_icon(skill, size, lit=True):
    """A small picture of what a skill looks like, in a gold frame."""
    from . import effects
    look = effects.look(skill)
    name = effects.AURAS.get(skill.kind, "buff") if look == "cast" else effects.SAME.get(look, look)
    if skill.kind == "challenge" or skill.also == "challenged":
        name = "buff"
    key = ("skill", name, size, lit)
    if key not in _cache:
        im = pygame.Surface((96, 96))
        for y in range(96):
            k = y / 96
            pygame.draw.line(im, (round(34 - 18 * k), round(58 - 34 * k), round(120 - 62 * k)), (0, y), (96, y))
        pygame.draw.circle(im, (52, 84, 160), (48, 40), 34)
        p = ROOT / "effects" / f"{name}.png"
        if p.exists():
            strip = pygame.image.load(str(p)).convert_alpha()
            w = strip.get_width() // FRAMES
            shot = strip.subsurface((2 * w, 0, w, strip.get_height()))
            shot = pygame.transform.smoothscale(shot.subsurface(shot.get_bounding_rect(60)), (82, 82))
            im.blit(shot, (7, 7))
        else:
            pygame.draw.line(im, (20, 20, 30), (20, 70), (76, 26), 14)
            pygame.draw.line(im, (120, 120, 140), (20, 70), (76, 26), 3)
        for i, c in ((0, (52, 30, 12)), (2, (222, 168, 70)), (6, (255, 230, 150)), (8, (52, 30, 12))):
            pygame.draw.rect(im, c, (i, i, 96 - 2 * i, 96 - 2 * i), 4 if i == 2 else 2)
        im = pygame.transform.smoothscale(im, (size, size))
        if not lit:
            im = pygame.transform.grayscale(im)
            im.fill((110, 116, 140), special_flags=pygame.BLEND_RGB_MULT)
        _cache[key] = im
    return _cache[key]


def prop(name, size, grey=False):
    key = ("prop", name, size, grey)
    if key not in _cache:
        im = _load(ROOT / "props" / f"{name}.png", size)
        im = pixels(im, 2) if settings.now["pixels"] else im
        _cache[key] = pygame.transform.grayscale(im) if grey else im
    return _cache[key]


def ground(name, x, y, w, h, grey=False):
    """A piece of a 3 by 3 tile texture, so the ground doesn't repeat every square."""
    key = (name, x % 3, y % 3, w, h, grey)
    if key not in _cache:
        sheet = _load(ROOT / "tiles" / f"{name}.jpg", (w * 3, w * 3))
        out = pygame.Surface((w, h))
        for oy in range(0, h, w):
            out.blit(sheet, (0, oy), (x % 3 * w, (y % 3 * w + oy) % (w * 3), w, w))
        if settings.now["pixels"]:
            n = chunk(w)
            low = pygame.transform.smoothscale(out, (max(1, -(-w // n)), max(1, -(-h // n))))
            for py in range(low.get_height()):
                for px in range(low.get_width()):
                    low.set_at((px, py), _punch(low.get_at((px, py))))
            out = pygame.transform.scale(low, (low.get_width() * n, low.get_height() * n)).subsurface((0, 0, w, h)).copy()
        _cache[key] = pygame.transform.grayscale(out) if grey else out
    return _cache[key]


def _shoulders(im, box):
    """Where somebody's head is, when a spear or a wing goes up higher than they do: (how far across, the top of it)."""
    solid = lambda x, y: im.get_at((x, y)).a > 110
    low = sorted(x for y in range(box.y + box.h * 2 // 5, box.y + box.h * 4 // 5, 3) for x in range(box.x, box.right, 2) if solid(x, y))
    if not low:
        return None
    mid, band = low[len(low) // 2], max(3, box.h // 14)
    for y in range(box.y, box.y + box.h // 2):
        here = [x for x in range(max(box.x, mid - band * 2), min(box.right, mid + band * 2)) if solid(x, y)]
        if len(here) >= band:
            return sum(here) // len(here) - box.x, max(box.y, y - box.h // 30)
    return None


def face(u, size):
    """A portrait, or the head off the sprite for anyone who hasn't got one."""
    key = ("face", u.id, u.art, u.job if "_" in u.art else "", size)
    if key not in _cache:
        w, h = size
        im = portrait(u.portrait, (900, 900)) if u.portrait else None
        if im is None:
            im = pygame.image.load(str(sprite_path(u.art, u.job, "down"))).convert_alpha()
            box = im.get_bounding_rect()
            tall = round(box.h * .34)
            wide = min(box.w, round(tall * max(1, w / h)))
            crown = im.subsurface((box.x, box.y, box.w, max(4, box.h // 14))).get_bounding_rect()
            if sprite_path(u.art, u.job, "left").stem == "left":      # cut out with their feet in the middle
                crown.centerx = im.get_width() // 2 - box.x
            top = box.y
            if sprite_path(u.art, u.job, "left").stem != "left" and (home := _shoulders(im, box)):
                crown.centerx, top = home
                tall = min(tall, box.bottom - top)
            left = max(box.x, min(box.right - wide, box.x + crown.centerx - wide // 2))
            im = im.subsurface((left, top, wide, tall))
            if u.art.startswith("raider_"):
                im = redden(im)
            elif ":" in u.art:
                im = dye(im, u.art.split(":")[1])
        k = max(h / im.get_height(), min(w / im.get_width(), 1.4 * h / im.get_height()))
        im = pygame.transform.smoothscale(im, (round(im.get_width() * k), max(h, round(im.get_height() * k))))
        out = pygame.Surface(size, pygame.SRCALPHA)
        out.blit(im, ((w - im.get_width()) // 2, 0))
        _cache[key] = out
    return _cache[key]


def head(who, job, size):
    """The head off somebody's sprite, for a list."""
    from types import SimpleNamespace
    return face(SimpleNamespace(id=f"{who} {job}", art=who, job=job, portrait=""), size)


def frame(name, size, edge, cut):
    """Stretches a frame without stretching its corners."""
    key = ("frame", name, size, edge)
    if key not in _cache:
        src = pygame.image.load(str(ROOT / "ui" / f"{name}.png")).convert_alpha()
        sw, sh = src.get_size()
        w, h = size
        out = pygame.Surface(size, pygame.SRCALPHA)
        xs, ys = ((0, cut), (cut, sw - cut), (sw - cut, sw)), ((0, cut), (cut, sh - cut), (sh - cut, sh))
        xd, yd = ((0, edge), (edge, w - edge), (w - edge, w)), ((0, edge), (edge, h - edge), (h - edge, h))
        for (sy0, sy1), (dy0, dy1) in zip(ys, yd):
            for (sx0, sx1), (dx0, dx1) in zip(xs, xd):
                if dx1 > dx0 and dy1 > dy0:
                    out.blit(pygame.transform.smoothscale(src.subsurface((sx0, sy0, sx1 - sx0, sy1 - sy0)), (dx1 - dx0, dy1 - dy0)), (dx0, dy0))
        _cache[key] = out
    return _cache[key]


def piece(name, size, flip=(False, False)):
    key = ("piece", name, size, flip)
    if key not in _cache:
        _cache[key] = pygame.transform.flip(
            pygame.transform.smoothscale(pygame.image.load(str(ROOT / "ui" / f"{name}.png")).convert_alpha(), size), *flip)
    return _cache[key]


def font(size, bold):
    key = ("font", size, bold)
    if key not in _cache:
        _cache[key] = pygame.font.Font(str(ROOT / "fonts" / f"Lora-{'Bold' if bold else 'Regular'}.ttf"), size)
    return _cache[key]


CLOUDS = {"day": ((84, 134, 200), (176, 200, 220), (222, 228, 236)), "dusk": ((58, 50, 100), (196, 122, 108), (226, 168, 150)), "night": ((8, 12, 30), (26, 34, 66), (62, 74, 112))}


def clouds(when, size):
    """What's behind a map that's up in the sky: a lot of air, and then the tops of the clouds."""
    key = ("clouds", when, size)
    if key not in _cache:
        import random
        high, low, cloud = CLOUDS[when]
        (w, h), r = size, random.Random(5)
        n = 4                               # big square pixels, like everything else
        small = pygame.Surface((w // n, h // n))
        sw, sh = small.get_size()
        for y in range(sh):
            k = (y / sh) ** 1.3
            pygame.draw.line(small, tuple(round(a + (b - a) * k) for a, b in zip(high, low)), (0, y), (sw, y))
        if when == "night":
            for _ in range(150):
                c = r.randrange(70, 190)
                small.set_at((r.randrange(sw), r.randrange(sh * 2 // 3)), (c, c, min(255, c + 30)))
        for row in range(7):                # further away first
            y, puff = sh * (.5 + row * .085), 7 + row * 4
            shade = tuple(round((a + (b - a) * (.25 + row * .12)) * (.84 + .03 * row)) for a, b in zip(low, cloud))
            lit = tuple(min(255, round(c * 1.1 + 6)) for c in shade)
            x, puffs = -puff, []
            while x < sw + puff:
                big = r.uniform(.6, 1.35) * puff
                pygame.draw.circle(small, lit, (round(x), round(y + big * .5)), round(big))
                puffs.append((x, y, big))
                x += big * r.uniform(.8, 1.6)
            for x, y_, big in puffs:             # the light only catches the tops
                pygame.draw.circle(small, shade, (round(x + 1), round(y_ + big * .5 + 2)), round(big))
            pygame.draw.rect(small, shade, (0, round(y + puff * .9), sw, sh))
        _cache[key] = pygame.transform.scale(small, (w, h))
    return _cache[key]


def iso_top(name, x, y, tw, th, grey=False):
    """The top of a tile: the square texture turned an eighth and squashed."""
    key = ("top", name, x % 3, y % 3, tw, th, grey)
    if key not in _cache:
        s = tw + 2
        im = pygame.Surface((s, s), pygame.SRCALPHA)
        flat = ground(name, x, y, s, s, grey)
        if settings.now["pixels"]:          # one square pixel at a time, so they stay square
            n = chunk(tw)
            out = pygame.Surface((tw + 2, th + 2), pygame.SRCALPHA)
            for py in range(0, th + 2, n):
                for px in range(0, tw + 2, n):
                    a, b = (px + n / 2 - tw / 2 - 1) / (tw / 2), (py + n / 2 - th / 2 - 1) / (th / 2)
                    if abs(a) + abs(b) <= 1 + 2 * n / tw:
                        u, v = (a + b + 1) / 2, (b - a + 1) / 2
                        out.fill(flat.get_at((max(0, min(s - 1, int(u * s))), max(0, min(s - 1, int(v * s))))), (px, py, n, n))
            _cache[key] = out
            return out
        im.blit(flat, (0, 0))
        _cache[key] = pygame.transform.smoothscale(pygame.transform.rotate(im, -45), (tw + 2, th + 2))
    return _cache[key]


def iso_side(name, i, w, h, drop, left, grey=False):
    """A side of a block. Drop is how far its top edge slopes down across its width."""
    key = ("side", name, i % 3, w, h, drop, left, grey)
    if key not in _cache:
        flat = ground(name, i, 0, w, h, grey)
        out = pygame.Surface((w, h + drop), pygame.SRCALPHA)
        for cx in range(w):
            step = cx // chunk(w * 2) * chunk(w * 2) if settings.now["pixels"] else cx
            down = step * drop / w if left else drop - step * drop / w
            out.blit(flat, (cx, round(down)), (cx, 0, 1, h))
        dark = pygame.Surface(out.get_size(), pygame.SRCALPHA)
        dark.fill((225, 235, 255, 255) if name == "water" else (150, 156, 178, 255) if left else (92, 96, 122, 255))
        out.blit(dark, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        _cache[key] = out
    return _cache[key]


def class_figure(job, size, dim=0, look="m", locked=True):
    """Somebody dressed for a class, or a black outline if it's locked. Dim goes from 0 to 10."""
    key = ("figure", job, size, dim, look, locked)
    if key not in _cache:
        outline = ROOT / "classes" / f"{job.lower().replace(' ', '_')}.png"
        im = _load(outline if locked and outline.exists() else sprite_path(f"folk_{look}", job, "down"), size).copy()
        if settings.now["pixels"]:
            im = pixels(im, 2)
        k = 255 - dim * 17
        im.fill((k, k, min(255, k + 12), 255), special_flags=pygame.BLEND_RGBA_MULT)
        _cache[key] = im
    return _cache[key]


def world_map(name, size):
    key = ("map", name, size)
    if key not in _cache:
        _cache[key] = pygame.transform.smoothscale(pygame.image.load(str(ROOT / "maps" / f"{name}.jpg")).convert(), size)
        if settings.now["pixels"]:
            _cache[key] = pygame.transform.scale(pygame.transform.smoothscale(_cache[key], (size[0] // 2, size[1] // 2)), size)
    return _cache[key]
