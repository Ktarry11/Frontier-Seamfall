"""Makes the map for Chapter 4: a country that's losing its colour, and the one village that hasn't. Needs numpy and Pillow.

    python tools/paint_grey.py"""
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from paint_map import H, ROOT, W, bump, curve, mix, noise

PROPS = ROOT / "assets" / "props"


def chart():
    yy, xx = np.mgrid[0:H, 0:W]
    rough, fine = noise(71, (5, 11, 23, 47, 95, 190), .55), noise(72, (60, 130, 260), .6)
    sharp = 1 - np.abs(noise(73, (7, 15, 31, 63, 127), .55) * 2 - 1)
    hills = bump(170, 110, 230, 130) * .9 + bump(1180, 120, 170, 120) * .5 + bump(1200, 620, 160, 130) * .45 + bump(430, 640, 120, 90) * .2
    h = .3 + rough * .26 + hills * (.1 + .9 * sharp ** 1.5)
    gy, gx = np.gradient(np.asarray(Image.fromarray((h * 220 + 20).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2)), float))
    light = np.clip(.9 - gx * .1 - gy * .1, .36, 1.4)
    ground = np.ones((H, W, 3)) * np.array((108, 132, 74), float)
    ground = mix(ground, (150, 148, 88), (rough - .5) * 4)
    ground = mix(ground, (74, 104, 62), (fine - .5) * 3)
    ground = mix(ground, (140, 130, 116), (h - .62) * 4)
    ground = mix(ground, (226, 232, 240), np.clip((330 - xx) / 160 + (260 - yy) / 160 + (rough - .5) * 2 - 1.1, 0, 1))
    river = np.minimum(np.abs(yy - (560 + 46 * np.sin(xx / 120) + 30 * (rough - .5) * 2)) / 11, np.abs(xx - (1010 + 60 * np.sin(yy / 70))) / 8 + (yy > 330) * 9)
    ground = mix(ground, (70, 116, 150), np.clip(1.4 - river, 0, 1) * ((xx < 860) | (river < 1.4)))
    a = ground * (light * (.92 + fine * .16))[..., None]
    im = Image.fromarray(a.clip(0, 255).astype("uint8"))
    r, things = random.Random(8), []
    prop = lambda n: Image.open(PROPS / f"{n}.png").convert("RGBA")
    for n, x, y, z in (("store_brick", 620, 350, 42), ("cottage", 668, 344, 34), ("cottage", 592, 384, 30), ("cottage", 700, 380, 30), ("inn", 650, 404, 38), ("papermill", 898, 216, 62), ("towerdown", 352, 280, 46), ("tree", 590, 540, 60),
                       ("walter", 196, 138, 56), ("tower", 960, 420, 58), ("ship", 160, 510, 66), ("cottage", 980, 556, 28), ("hut", 1046, 590, 24), ("cottage", 1076, 556, 26), ("hut", 956, 600, 24), ("barn", 520, 96, 52),
                       ("mill", 820, 606, 48), ("ruin", 300, 420, 30), ("stones", 1030, 318, 32), ("bus", 420, 420, 30), ("phonebox", 812, 484, 20), ("skull", 1120, 300, 30)):
        things.append((y, x, prop(n), z))
    for _ in range(620):
        x, y = r.randrange(20, W - 20), r.randrange(20, H - 20)
        if rough[y, x] > .5 and abs(x - 640) + abs(y - 372) > 130 and river[y, x] > 2:
            things.append((y, x, prop("pine" if x < 420 and y < 330 else r.choice(("tree", "aspen", "tree"))), r.uniform(22, 38)))
    for y, x, q, z in sorted(things, key=lambda t: t[0]):
        k = z / max(q.size)
        q = q.resize((max(1, round(q.width * k)), max(1, round(q.height * k))), Image.LANCZOS)
        ImageDraw.Draw(im, "RGBA").ellipse((x - z * .34, y - z * .1, x + z * .4, y + z * .12), fill=(40, 46, 60, 80))
        im.paste(q, (round(x - q.width / 2), round(y - q.height)), q)
    a = np.asarray(im, float)
    # the colour goes, except round Saffron, the last red tree, and two places that nobody's supposed to know about
    far = lambda x, y, w: np.hypot(xx - x, (yy - y) * 1.15) / w + (rough - .5) * .9
    keep = np.clip(1.5 - np.minimum.reduce([far(640, 372, 96), far(590, 530, 44), far(1130, 186, 34), far(606, 656, 32)]), 0, 1)
    keep = np.maximum(keep, np.clip((xx - 1150) / 130 + (rough - .5) * 1.2, 0, 1) * np.clip((520 - yy) / 130 + (rough - .5) * 1.5, 0, 1) * .8)         # and it's only just started, over towards Lowbridge
    grey = a @ np.array((.34, .48, .18))
    faded = grey[..., None] * np.array((.98, .99, 1.03)) * .84 + 4
    rich = np.clip((a - grey[..., None]) * 1.45 + grey[..., None], 0, 255) * np.array((1.1, 1.02, .9))
    a = faded * (1 - keep[..., None]) + rich * keep[..., None]
    edge = np.clip(1.1 - (((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .66)) ** 2) * .5, .35, 1)
    a = a * edge[..., None]
    to = ROOT / "assets" / "maps" / "greycountry.jpg"
    Image.fromarray(a.clip(0, 255).astype("uint8")).save(to, quality=88, optimize=True)
    print(to, to.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    chart()
