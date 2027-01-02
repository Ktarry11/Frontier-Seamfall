"""Makes the maps for Chapter 5: Caelora, a city in rings above the clouds, and the same city with one ring fewer. Needs numpy and Pillow.

    python tools/paint_sky.py"""
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from paint_map import H, ROOT, W, mix, noise

PROPS = ROOT / "assets" / "props"
# (x, y, how wide, how deep, what kind). The Ninth is the first one
NINTH = (360, 560, 128, 62, "poor")
ISLES = [(200, 520, 92, 36, "dock"), (570, 400, 118, 62, "city"), (780, 360, 190, 104, "city"), (890, 490, 120, 50, "garden"), (900, 232, 96, 46, "city"), (700, 244, 78, 36, "city"),
         (330, 264, 78, 36, "rock"), (212, 186, 104, 46, "rock"), (110, 118, 50, 22, "rock"), (980, 176, 70, 32, "garden"), (1112, 142, 96, 42, "garden"), (1196, 232, 48, 22, "rock"),
         (520, 648, 62, 22, "wreck"), (720, 612, 66, 25, "rock"), (1120, 560, 44, 18, "garden"), (440, 120, 36, 14, "rock"), (1224, 420, 40, 16, "rock"), (640, 120, 42, 16, "garden")]
LINKS = [((200, 520), (360, 560)), ((360, 560), (476, 500)), ((476, 500), (570, 400)), ((570, 400), (780, 360)), ((780, 360), (890, 490)), ((780, 360), (900, 232)), ((700, 244), (780, 360)), ((200, 520), (300, 440)), ((300, 440), (570, 400)),
         ((980, 176), (1112, 142)), ((890, 490), (720, 612))]
TOP = {"poor": ((178, 166, 140), (150, 150, 96)), "dock": ((176, 170, 158), (150, 146, 138)), "city": ((222, 214, 196), (212, 182, 104)), "garden": ((206, 168, 74), (132, 150, 76)), "rock": ((120, 120, 132), (92, 92, 108)), "wreck": ((116, 108, 104), (90, 84, 84))}


def below(landed):
    """What's under the city: cloud, or the ground coming up."""
    yy, xx = np.mgrid[0:H, 0:W]
    puffs, fine = noise(31, (4, 9, 19, 41, 83, 167), .58), noise(37, (40, 90, 190), .6)
    gy, gx = np.gradient(np.asarray(Image.fromarray((puffs * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(2)), float))
    light = np.clip(1 - gx * .05 - gy * .07, .72, 1.22)
    a = mix(np.ones((H, W, 3)) * np.array((92, 140, 194), float), (232, 232, 230), np.clip((puffs - .36) * 3.4, 0, 1))
    a = mix(a, (250, 222, 190), np.clip((puffs - .6) * 3, 0, .6) * np.clip(1.3 - yy / H, 0, 1))
    if landed:
        fields = np.ones((H, W, 3)) * np.array((118, 130, 84), float)
        fields = mix(fields, (150, 146, 104), (fine - .5) * 4)
        fields = mix(fields, (86, 108, 70), (puffs - .55) * 5)
        river = np.abs(yy - (670 - 120 * np.sin(xx / 260 + .6) + 60 * (puffs - .5)))
        fields = mix(fields, (78, 124, 156), np.clip(1.5 - river / 9, 0, 1))
        a = mix(fields, (226, 220, 206), np.clip((puffs - .66) * 4, 0, .8))           # dust
    return a * (light * (.96 + fine * .08))[..., None]


def isle(a, x, y, w, h, kind, seed, landed):
    """One island: its top, then the rock underneath hanging down into nothing."""
    yy, xx = np.mgrid[0:H, 0:W]
    rough, fine = noise(seed, (9, 21, 45, 95), .55), noise(seed + 1, (70, 150, 300), .6)
    edge = lambda dy, k: 1 - np.hypot((xx - x) / (w * k), (yy - y - dy) / (h * k)) + (rough - .5) * .5
    deep = 18 if landed else round(h * 1.3)
    shade = np.clip(1 - np.hypot((xx - x - 14) / (w * 1.15), (yy - y - deep - 40) / (h * .7)), 0, 1)
    a = mix(a, (60, 84, 124), shade * (.5 if landed else .34))
    for i in range(deep, 0, -2):            # narrower the further down it goes
        k = 1 - .62 * (i / deep) ** 1.25 if not landed else 1.03
        rock = edge(i, k) > 0
        c = np.array((134, 124, 130), float) * (1.02 - .5 * i / deep) * (.82 + .5 * (fine - .5))[..., None] * np.clip(1.12 - (xx - x) / (w * 2.6), .7, 1.3)[..., None]
        a = np.where(rock[..., None], c, a)
    one, two = TOP[kind]
    top = edge(0, 1)
    g = mix(np.ones((H, W, 3)) * np.array(one, float), two, (rough - .45) * 5) * (.9 + fine * .2)[..., None]
    if kind in ("city", "poor"):            # streets, going round
        ring = np.hypot((xx - x) / w, (yy - y) / h)
        g = mix(g, (246, 238, 218) if kind == "city" else (128, 118, 104), (np.abs((ring * 3.4) % 1 - .5) < .07).astype(float) * .8)
    a = np.where((top > 0)[..., None], g, a)
    return np.where(((top > 0) & (top < .05))[..., None], np.array((252, 246, 226), float), a)


def chart(name, ninth=True, landed=False):
    a = below(landed)
    everything = sorted(([NINTH] if ninth else []) + ISLES, key=lambda i: i[1])
    for n, (x, y, w, h, kind) in enumerate(everything):
        a = isle(a, x, y, w, h, kind, 300 + x, landed)
    im = Image.fromarray(a.clip(0, 255).astype("uint8"))
    d = ImageDraw.Draw(im)
    for p, q in LINKS:
        if not ninth and (360, 560) in (p, q):
            continue
        d.line((p, q), fill=(66, 60, 72), width=9)
        d.line((p, q), fill=(226, 216, 190), width=5)
    prop = lambda n: Image.open(PROPS / f"{n}.png").convert("RGBA")
    r, things = random.Random(3), []
    for n, x, y, z in (("spire", 902, 236, 104), ("weighhouse", 548, 388, 66), ("house_sky", 720, 340, 46), ("house_sky", 850, 356, 46), ("chapel_sky", 780, 322, 58), ("inn_sky", 742, 398, 40), ("store_sky", 820, 402, 40), ("fountain", 782, 372, 32),
                       ("house_sky", 690, 378, 40), ("orrery", 1112, 126, 50), ("weighhouse", 1086, 150, 50), ("cottage_sky", 1146, 156, 30), ("inn_veyr", 196, 180, 46), ("hut_veyr", 244, 196, 30), ("totem", 226, 168, 28), ("nest", 108, 116, 34), ("store_veyr", 168, 200, 30),
                       ("skyship", 120, 560, 58), ("pylon", 236, 512, 44), ("crate", 196, 530, 18), ("heartstone", 690, 612, 50), ("cottage_ruin", 0, 0, 0), ("house_sky", 700, 240, 36), ("cottage_sky", 672, 252, 28), ("gatehouse", 640, 432, 42), ("anchor", 1196, 228, 40),
                       ("chair5", 0, 0, 0), ("gatehouse", 836, 462, 36)):
        if z:
            things.append((y, x, prop(n), z))
    if ninth:
        for n, x, y, z in (("inn_patch", 346, 552, 42), ("cottage_patch", 304, 562, 30), ("cottage_patch", 400, 556, 30), ("hut_patch", 374, 590, 28), ("cottage_patch", 326, 590, 26), ("belltower", 424, 578, 50), ("winch", 446, 540, 22), ("hut_patch", 298, 536, 24)):
            things.append((y, x, prop(n), z))
    for x, y, w, h, kind in everything:
        for _ in range({"garden": 26, "city": 9, "poor": 3}.get(kind, 0) * w // 90):
            t, k = r.uniform(0, 6.28), r.uniform(.25, .88) ** .5
            things.append((y + np.sin(t) * h * k, x + np.cos(t) * w * k, prop(r.choice(("goldtree", "goldtree", "bluetree" if kind != "poor" else "goldtree"))), r.uniform(15, 25)))
    for y, x, q, z in sorted(things, key=lambda t: t[0]):
        k = z / max(q.size)
        q = q.resize((max(1, round(q.width * k)), max(1, round(q.height * k))), Image.LANCZOS)
        ImageDraw.Draw(im, "RGBA").ellipse((x - z * .32, y - z * .09, x + z * .36, y + z * .1), fill=(40, 40, 60, 80))
        im.paste(q, (round(x - q.width / 2), round(y - q.height)), q)
    if not ninth and not landed:            # where it was
        a = np.asarray(im, float)
        yy, xx = np.mgrid[0:H, 0:W]
        hole = np.clip(1.25 - np.hypot((xx - 360) / 150, (yy - 580) / 86), 0, 1) * (.6 + .4 * noise(77, (8, 19, 41), .6))
        im = Image.fromarray(mix(a, (92, 96, 120), hole * .75).clip(0, 255).astype("uint8"))
        d = ImageDraw.Draw(im)
        for p, q in (((200, 520), (262, 536)), ((476, 500), (440, 524))):      # two ends of a bridge
            d.line((p, q), fill=(66, 60, 72), width=8)
            d.line((p, q), fill=(196, 186, 164), width=4)
    a = np.asarray(im, float)
    yy, xx = np.mgrid[0:H, 0:W]
    a *= np.clip(1.08 - (((xx - W / 2) / (W * .66)) ** 2 + ((yy - H / 2) / (H * .7)) ** 2) * .4, .45, 1)[..., None]
    to = ROOT / "assets" / "maps" / f"{name}.jpg"
    Image.fromarray(a.clip(0, 255).astype("uint8")).save(to, quality=87, optimize=True)
    print(to, to.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    chart("sky")
    chart("sky2", ninth=False)
    chart("skyland", ninth=False, landed=True)
