"""The modern half of the look: glow, soft edges top and bottom, and light in the air."""
import math
import random

import pygame

_kept = {}


def _ramp(size):
    """How much blur there is: none across the middle, more towards the top and bottom."""
    w, h = size
    im = pygame.Surface(size, pygame.SRCALPHA)
    for y in range(h):
        far = max(0, abs(y - h * .47) / (h * .5) - .5) / .5
        pygame.draw.line(im, (255, 255, 255, round(255 * min(1, far * 1.25))), (0, y), (w, y))
    return im


def _vignette(size):
    w, h = size
    small = pygame.Surface((80, 45))
    for y in range(45):
        for x in range(80):
            k = 1 - .5 * max(0, math.hypot((x - 40) / 46, (y - 22) / 27) - .45)
            c = max(0, min(255, round(255 * k)))
            small.set_at((x, y), (c, c, min(255, c + 8)))
    return pygame.transform.smoothscale(small, (w, h))


def finish(s, t, glow=True):
    """Goes over the map, and under the frames and words."""
    size = s.get_size()
    if size not in _kept:
        r = random.Random(12)
        _kept[size] = (_ramp(size), _vignette(size),
                       [(r.uniform(0, size[0]), r.uniform(0, size[1]), r.uniform(6, 18), r.uniform(0, 6.3), r.choice((1, 1, 2))) for _ in range(38)])
    ramp, dark, motes = _kept[size]
    small = pygame.transform.smoothscale(s, (size[0] // 4, size[1] // 4))
    # soft focus, top and bottom
    w, h = size
    for y, tall in ((0, h * 24 // 100 // 4 * 4), (h * 70 // 100 // 4 * 4, h - h * 70 // 100 // 4 * 4)):
        soft = pygame.transform.smoothscale(small.subsurface((0, y // 4, w // 4, tall // 4)), (w, tall)).convert_alpha()
        soft.blit(ramp, (0, 0), (0, y, w, tall), special_flags=pygame.BLEND_RGBA_MULT)
        s.blit(soft, (0, y))
    if glow:                # whatever's brightest spills over
        tiny = pygame.transform.smoothscale(small, (size[0] // 16, size[1] // 16))
        tiny.fill((112, 112, 112), special_flags=pygame.BLEND_RGB_SUB)
        tiny.fill((210, 190, 150), special_flags=pygame.BLEND_RGB_MULT)
        s.blit(pygame.transform.smoothscale(tiny, size), (0, 0), special_flags=pygame.BLEND_RGB_ADD)
    for x, y, speed, turn, big in motes:
        k = .5 + .5 * math.sin(t * 1.1 + turn)
        c = round(150 * k)
        at = round(x + math.sin(t * .4 + turn) * 22), round((y - t * speed) % size[1])
        pygame.draw.circle(s, (c, round(c * .9), round(c * .6)), at, big) if k > .35 else None
    s.blit(dark, (0, 0), special_flags=pygame.BLEND_RGB_MULT)
