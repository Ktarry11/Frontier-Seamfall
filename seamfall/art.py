"""Loads the pictures. Outfits and directions fall back, so art can arrive a piece at a time.

assets/sprites/<who>/<job>/<direction>.png    an outfit, once there is one
assets/sprites/<who>/<direction>.png          their everyday look
assets/sprites/<who>/down.png                 always there"""
import pathlib

import pygame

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


def sprite_path(who, job, facing):
    home = ROOT / "sprites" / who
    for p in (home / job.lower() / f"{facing}.png", home / job.lower() / "down.png", home / f"{facing}.png"):
        if p.exists():
            return p
    return home / "down.png"


def sprite(who, job, facing, size):
    key = (who, job, facing, size)
    if key not in _cache:
        p = sprite_path(who, job, facing)
        im = _load(p, size)
        # one picture looks down and to the left, so turn it round for the other two ways
        _cache[key] = pygame.transform.flip(im, True, False) if p.stem == "down" and facing in ("right", "up") else im
    return _cache[key]


def portrait(who, size):
    if ("portrait", who, size) in _cache:
        return _cache["portrait", who, size]
    p = ROOT / "portraits" / f"{who}.png"
    im = _cache["portrait", who, size] = _load(p, size) if p.exists() else None
    return im


def prop(name, size):
    return _load(ROOT / "props" / f"{name}.png", size)


def ground(name, x, y, w, h, grey=False):
    """A piece of a 3 by 3 tile texture, so the ground doesn't repeat every square."""
    key = (name, x % 3, y % 3, w, h, grey)
    if key not in _cache:
        sheet = _load(ROOT / "tiles" / f"{name}.jpg", (w * 3, w * 3))
        out = pygame.Surface((w, h))
        for oy in range(0, h, w):
            out.blit(sheet, (0, oy), (x % 3 * w, (y % 3 * w + oy) % (w * 3), w, w))
        _cache[key] = pygame.transform.grayscale(out) if grey else out
    return _cache[key]


def face(u, size):
    """A portrait, or the head off the sprite for anyone who hasn't got one."""
    key = ("face", u.id, u.art, size)
    if key not in _cache:
        w, h = size
        im = portrait(u.portrait, (900, 900)) if u.portrait else None
        if im is None:
            im = pygame.image.load(str(sprite_path(u.art, u.job, "down"))).convert_alpha()
            box = im.get_bounding_rect()
            tall = round(box.h * .34)
            wide = min(box.w, round(tall * max(1, w / h)))
            crown = im.subsurface((box.x, box.y, box.w, max(4, box.h // 14))).get_bounding_rect()
            left = max(box.x, min(box.right - wide, box.x + crown.centerx - wide // 2))
            im = im.subsurface((left, box.y, wide, tall))
        k = max(h / im.get_height(), min(w / im.get_width(), 1.4 * h / im.get_height()))
        im = pygame.transform.smoothscale(im, (round(im.get_width() * k), max(h, round(im.get_height() * k))))
        out = pygame.Surface(size, pygame.SRCALPHA)
        out.blit(im, ((w - im.get_width()) // 2, 0))
        _cache[key] = out
    return _cache[key]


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


def iso_top(name, x, y, tw, th, grey=False):
    """The top of a tile: the square texture turned an eighth and squashed."""
    key = ("top", name, x % 3, y % 3, tw, th, grey)
    if key not in _cache:
        s = tw + 2
        im = pygame.Surface((s, s), pygame.SRCALPHA)
        im.blit(ground(name, x, y, s, s, grey), (0, 0))
        _cache[key] = pygame.transform.smoothscale(pygame.transform.rotate(im, -45), (tw + 2, th + 2))
    return _cache[key]


def iso_side(name, i, w, h, drop, left, grey=False):
    """A side of a block. Drop is how far its top edge slopes down across its width."""
    key = ("side", name, i % 3, w, h, drop, left, grey)
    if key not in _cache:
        flat = ground(name, i, 0, w, h, grey)
        out = pygame.Surface((w, h + drop), pygame.SRCALPHA)
        for cx in range(w):
            down = cx * drop / w if left else drop - cx * drop / w
            out.blit(flat, (cx, round(down)), (cx, 0, 1, h))
        dark = pygame.Surface(out.get_size(), pygame.SRCALPHA)
        dark.fill((225, 235, 255, 255) if name == "water" else (150, 156, 178, 255) if left else (92, 96, 122, 255))
        out.blit(dark, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        _cache[key] = out
    return _cache[key]


def class_figure(job, size, dim=0):
    """Somebody dressed for a class. Dim goes from 0 to 10."""
    key = ("figure", job, size, dim)
    if key not in _cache:
        im = _load(ROOT / "classes" / f"{job.lower().replace(' ', '_')}.png", size).copy()
        k = 255 - dim * 17
        im.fill((k, k, min(255, k + 12), 255), special_flags=pygame.BLEND_RGBA_MULT)
        _cache[key] = im
    return _cache[key]
