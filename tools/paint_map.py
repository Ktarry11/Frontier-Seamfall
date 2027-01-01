"""Paints the world map. Only needed when the land changes. Needs numpy and Pillow.

    python tools/paint_map.py          Lowbridge Hills
    python tools/paint_map.py high     the High Country"""
import pathlib
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[1]
W, H = 1280, 720
RIVER = [(470, 60), (455, 150), (300, 300), (300, 380), (250, 470), (262, 560), (330, 630), (400, 668), (420, 700)]


def noise(seed, steps, fall=.5):
    r, out, size = np.random.default_rng(seed), np.zeros((H, W)), 1.0
    for n in steps:
        g = Image.fromarray((r.random((max(2, round(n * H / W) + 1), n + 1)) * 255).astype("uint8")).resize((W, H), Image.BICUBIC)
        out += np.asarray(g, float) / 255 * size
        size *= fall
    return (out - out.min()) / (out.max() - out.min())


def curve(pts, n=160):
    """A smooth line through every point."""
    out, p = [], [pts[0], *pts, pts[-1]]
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for i in range(n):
            t = i / n
            out.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return out + [pts[-1]]


def bump(x, y, rx, ry):
    yy, xx = np.mgrid[0:H, 0:W]
    return np.exp(-(((xx - x) / rx) ** 2 + ((yy - y) / ry) ** 2))


def mix(a, b, k):
    return a + (np.array(b, float) - a) * np.clip(k, 0, 1)[..., None]


def main():
    yy, xx = np.mgrid[0:H, 0:W]
    rough, fine = noise(4, (5, 11, 23, 47, 95, 190), .55), noise(9, (60, 130, 260), .6)
    sharp = 1 - np.abs(noise(21, (7, 15, 31, 63, 127), .55) * 2 - 1)
    hills = (bump(700, 20, 620, 150) * .95 + bump(390, 150, 130, 90) * .55 + bump(850, 250, 190, 120) * .5 + bump(60, 90, 220, 170) * .6)
    h = .34 + rough * .22 + hills * (.1 + .95 * sharp ** 1.5)
    coast = 1010 + 120 * np.sin(yy / 95) + 190 * (rough - .5) - .00095 * np.clip(yy - 250, 0, None) ** 2
    south = 690 - 190 * np.clip((xx - 640) / 640, 0, 1) + 90 * (rough - .5)
    sea = np.maximum((xx - coast) / 120, (yy - south) / 70)
    h -= np.clip(sea + .35, 0, 1) * .5
    water = sea > 0
    gy, gx = np.gradient(np.asarray(Image.fromarray((h * 255).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.1)), float))
    light = np.clip(.8 - gx * .1 - gy * .1, .3, 1.45)
    land = np.ones((H, W, 3)) * np.array((128, 128, 66), float)
    land = mix(land, (96, 112, 54), (rough - .45) * 4)
    land = mix(land, (170, 138, 78), (h - .52) * 5)
    land = mix(land, (140, 104, 68), (h - .68) * 5)
    land = mix(land, (196, 186, 170), (h - .86) * 5)
    land = mix(land, (240, 240, 244), (h - 1.0) * 9)
    land = mix(land, (176, 148, 96), (1 - np.abs(sea + .05) * 9))          # beaches
    land *= (light * (.9 + fine * .2))[..., None]
    deep = np.ones((H, W, 3)) * np.array((58, 128, 150), float)
    deep = mix(deep, (18, 52, 88), sea * 1.1) * (.94 + fine * .12)[..., None]
    out = np.where(water[..., None], deep, land)
    im = Image.fromarray(out.clip(0, 255).astype("uint8"))
    shore = Image.fromarray((water * 255).astype("uint8")).filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1))
    im.paste((226, 214, 176), mask=shore.point(lambda v: min(150, v)))
    # the river
    for wide, col, soft in ((13, (92, 84, 50), 3), (8, (52, 108, 132), 1), (4, (96, 160, 178), 1)):
        m = Image.new("L", (W, H))
        pts = curve(RIVER)
        d = ImageDraw.Draw(m)
        for i, (x, y) in enumerate(pts):
            r = wide * (.35 + .65 * i / len(pts)) / 2
            d.ellipse((x - r, y - r, x + r, y + r), fill=230)
        im.paste(col, mask=m.filter(ImageFilter.GaussianBlur(soft)))
    # woods and houses, back to front
    r, things = random.Random(6), []
    prop = lambda n: Image.open(ROOT / "assets" / "props" / f"{n}.png").convert("RGBA")

    def tree():
        """A small pine or a round tree, lit from the left."""
        t, k = Image.new("RGBA", (64, 80)), r.uniform(.8, 1.15)
        d, g = ImageDraw.Draw(t), lambda c: tuple(round(v * k) for v in c)
        d.rectangle((29, 62, 35, 78), fill=(74, 54, 36))
        if r.random() < .6:
            for y, w in ((4, 15), (20, 21), (38, 27)):
                d.polygon([(32, y), (32 - w, y + 30), (32 + w, y + 30)], fill=g((34, 58, 34)))
                d.polygon([(32, y), (32 - w, y + 30), (28, y + 30)], fill=g((62, 92, 46)))
        else:
            d.ellipse((6, 10, 58, 66), fill=g((42, 66, 34)))
            d.ellipse((8, 10, 44, 46), fill=g((80, 110, 50)))
        return t

    grove = bump(600, 300, 120, 62) * 1.3 + bump(700, 170, 170, 50) * .6 + bump(120, 560, 150, 70) * .7 + bump(860, 480, 110, 60) * .6 + bump(660, 575, 90, 40) * .5
    river = curve(RIVER, 8)
    clear = [(560, 330), (400, 480), (640, 560), (840, 300), (380, 190), (180, 250), (170, 440)]
    for _ in range(5200):
        x, y = r.randrange(8, W - 8), r.randrange(80, H - 8)
        if water[y, x] or h[y, x] > .78 or r.random() > grove[y, x] or any((x - a) ** 2 + ((y - b) * 1.4) ** 2 < 34 ** 2 for a, b in clear) \
                or any((x - a) ** 2 + (y - b) ** 2 < 15 ** 2 for a, b in river):
            continue
        things.append((y, x, tree(), r.uniform(15, 23)))
    for n, x, y, s in (("inn", 438, 466, 52), ("cottage", 360, 462, 46), ("hut", 352, 500, 40), ("store", 446, 510, 48), ("barn", 688, 556, 48), ("ore", 886, 312, 28), ("rock", 800, 290, 26),
                       ("rock", 872, 282, 30), ("barrels", 204, 452, 18), ("mill", 262, 446, 48)):
        things.append((y, x, prop(n), s))
    for y, x, p, s in sorted(things, key=lambda t: t[0]):
        k = s / max(p.size)
        p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
        ImageDraw.Draw(im, "RGBA").ellipse((x - s * .34, y - s * .1, x + s * .4, y + s * .12), fill=(20, 24, 16, 90))
        im.paste(p, (round(x - p.width / 2), round(y - p.height)), p)
    # the mast
    d = ImageDraw.Draw(im)
    x, y = 404, 168
    for a in (-9, 0, 9):
        d.line((x + a, y, x, y - 46), fill=(214, 128, 66), width=2)
    for k in range(1, 5):
        t = k / 5
        d.line((x - 9 * (1 - t), y - 46 * t, x + 9 * (1 - t), y - 46 * t), fill=(168, 98, 54), width=1)
    d.ellipse((x - 3, y - 51, x + 3, y - 45), fill=(250, 90, 66))
    # old paper, and dark at the edges
    a = np.asarray(im, float)
    a = a * .9 + np.array((196, 170, 120)) * .1
    edge = np.clip(1.12 - (((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .66)) ** 2) * .55, .35, 1)
    a = a * edge[..., None]
    to = ROOT / "assets" / "maps" / "lowbridge.jpg"
    to.parent.mkdir(exist_ok=True)
    Image.fromarray(a.clip(0, 255).astype("uint8")).save(to, quality=88, optimize=True)
    print(to, to.stat().st_size // 1024, "KB")


GORGE = [(1190, -60), (1170, 60), (1120, 200), (1215, 330), (1160, 470), (1230, 600), (1200, 720)]


def high():
    """The High Country: snow, a frozen lake, and a gorge down the east side."""
    yy, xx = np.mgrid[0:H, 0:W]
    rough, fine = noise(14, (5, 11, 23, 47, 95, 190), .55), noise(19, (60, 130, 260), .6)
    sharp = 1 - np.abs(noise(31, (7, 15, 31, 63, 127), .55) * 2 - 1)
    peaks = bump(160, 130, 260, 170) + bump(620, 120, 330, 110) * .9 + bump(900, 620, 300, 130) * .7 + bump(60, 600, 200, 200) * .6
    h = .34 + rough * .24 + peaks * (.08 + .95 * sharp ** 1.5)
    gorge = np.full((H, W), 9999.0)
    for x, y in curve(GORGE, 40):
        gorge = np.minimum(gorge, np.hypot(xx - x + (sharp - .5) * 46, (yy - y) + (rough - .5) * 60))
    deep = np.clip(1 - gorge / (26 + 14 * rough), 0, 1)
    h -= deep * .9
    lake = ((xx - 960) / 118) ** 2 + ((yy - 398) / 56) ** 2 + (rough - .5) * 3.4 + (fine - .5) * .8
    ice = lake < 1
    h[ice] = .42
    gy, gx = np.gradient(np.asarray(Image.fromarray((h * 200 + 40).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.1)), float))
    light = np.clip(.86 - gx * .1 - gy * .1, .34, 1.35)
    land = np.ones((H, W, 3)) * np.array((206, 216, 230), float)
    land = mix(land, (176, 192, 214), (rough - .45) * 3)
    land = mix(land, (150, 152, 134), (.5 - rough) * 5 - .6)
    land = mix(land, (128, 126, 134), (h - .74) * 4)
    land = mix(land, (246, 248, 252), (h - .98) * 8)
    land = mix(land, (52, 62, 96), deep * 1.6)
    land = mix(land, (20, 28, 54), (deep - .5) * 2.4)
    land *= (light * (.92 + fine * .16))[..., None]
    frozen = np.ones((H, W, 3)) * np.array((142, 190, 220), float) * (.9 + fine * .24)[..., None]
    frozen = mix(frozen, (222, 238, 248), (np.abs(noise(5, (9, 19, 39), .6) * 2 - 1) < .03).astype(float) * .8)
    im = Image.fromarray(np.where(ice[..., None], frozen, land).clip(0, 255).astype("uint8"))
    r, things = random.Random(8), []
    prop = lambda n: Image.open(ROOT / "assets" / "props" / f"{n}.png").convert("RGBA")

    def tree():
        t, k = Image.new("RGBA", (64, 80)), r.uniform(.8, 1.15)
        d, g = ImageDraw.Draw(t), lambda c: tuple(min(255, round(v * k)) for v in c)
        d.rectangle((29, 62, 35, 78), fill=(74, 54, 46))
        for y, w in ((4, 15), (20, 21), (38, 27)):
            d.polygon([(32, y), (32 - w, y + 30), (32 + w, y + 30)], fill=g((40, 62, 62)))
            d.polygon([(32, y), (32 - w, y + 30), (26, y + 24)], fill=g((206, 220, 232)))
        return t
    grove = bump(470, 560, 150, 60) + bump(700, 480, 120, 50) + bump(220, 360, 120, 60) * .9 + bump(830, 250, 140, 50) * .8 + bump(420, 250, 110, 40) * .6
    clear = [(620, 590), (470, 520), (330, 420), (480, 330), (640, 384), (800, 452), (960, 380), (1066, 262), (930, 176), (1092, 130), (190, 486), (214, 268), (650, 236), (400, 626), (742, 590), (832, 330)]
    for _ in range(4200):
        x, y = r.randrange(8, W - 8), r.randrange(80, H - 8)
        if ice[y, x] or deep[y, x] > .05 or h[y, x] > .85 or r.random() > grove[y, x] or any((x - a) ** 2 + ((y - b) * 1.4) ** 2 < 32 ** 2 for a, b in clear):
            continue
        things.append((y, x, tree(), r.uniform(15, 23)))
    for n, x, y, z in (("cottage", 288, 404, 46), ("inn", 372, 398, 54), ("hut", 300, 440, 38), ("lodge", 668, 580, 44), ("papermill", 528, 322, 52), ("bridge", 1140, 128, 54)):
        things.append((y, x, prop(n), z))
    for y, x, q, z in sorted(things, key=lambda t: t[0]):
        k = z / max(q.size)
        q = q.resize((round(q.width * k), round(q.height * k)), Image.LANCZOS)
        ImageDraw.Draw(im, "RGBA").ellipse((x - z * .34, y - z * .1, x + z * .4, y + z * .12), fill=(40, 50, 80, 80))
        im.paste(q, (round(x - q.width / 2), round(y - q.height)), q)
    a = np.asarray(im, float)
    a = a * .92 + np.array((170, 180, 200)) * .08
    edge = np.clip(1.1 - (((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .66)) ** 2) * .5, .35, 1)
    a = a * edge[..., None] * np.array((.86, .9, .97))
    to = ROOT / "assets" / "maps" / "highcountry.jpg"
    Image.fromarray(a.clip(0, 255).astype("uint8")).save(to, quality=88, optimize=True)
    print(to, to.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    import sys
    high() if "high" in sys.argv else main()
