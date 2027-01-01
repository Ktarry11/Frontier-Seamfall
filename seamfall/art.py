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
        _cache[key] = _load(sprite_path(who, job, facing), size)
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
        sheet = _load(ROOT / "tiles" / f"{name}.png", (w * 3, w * 3))
        out = pygame.Surface((w, h))
        for oy in range(0, h, w):
            out.blit(sheet, (0, oy), (x % 3 * w, (y % 3 * w + oy) % (w * 3), w, w))
        _cache[key] = pygame.transform.grayscale(out) if grey else out
    return _cache[key]
