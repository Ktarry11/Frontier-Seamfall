"""Makes the ground, the statue and the map for Chapter 3 out of art that's already here. Needs numpy and Pillow.

    python tools/paint_sea.py"""
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from paint_map import H, ROOT, W, bump, curve, mix, noise

TILES, PROPS = ROOT / "assets" / "tiles", ROOT / "assets" / "props"
load = lambda n: np.asarray(Image.open(TILES / f"{n}.jpg").convert("RGB").resize((384, 384), Image.LANCZOS), float)
keep = lambda a, n: Image.fromarray(a.clip(0, 255).astype("uint8")).save(TILES / f"{n}.jpg", quality=90)


def grounds():
    """Water that's turned to stone, pale city paving, and a ship's deck."""
    sea, rock = load("water").mean(2, keepdims=True), load("cliff").mean(2, keepdims=True)
    sea = (sea - sea.mean()) / sea.std()
    rock = (rock - rock.mean()) / rock.std()
    keep(np.array((104, 122, 128)) + sea * np.array((19, 20, 20)) + rock * 11, "seastone")
    pave = load("paving")
    grey = pave.mean(2, keepdims=True)
    keep(np.array((158, 154, 148)) + (grey * .8 + pave * .2 - grey.mean()) * .62, "marble")
    r, a = np.random.default_rng(3), np.zeros((384, 384, 3))
    for i in range(12):                     # twelve boards
        base = np.array((112, 88, 64)) * r.uniform(.84, 1.12)
        grain = np.repeat(r.normal(0, 1, (32, 24)), 16, 1)
        grain = np.asarray(Image.fromarray((grain * 40 + 128).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.4)), float) - 128
        a[i * 32:i * 32 + 32] = base + grain[..., None] * .5
        a[i * 32:i * 32 + 2] *= .42
        a[i * 32 + 2:i * 32 + 4] += 22
        x = int(r.integers(20, 360))
        a[i * 32:i * 32 + 32, x:x + 2] *= .5
        for dx in (-7, 7):
            a[i * 32 + 14:i * 32 + 18, max(0, x + dx):x + dx + 4] *= .4
    keep(a, "planks")


def statue():
    """A king, in stone. Somebody's taken the face off."""
    im = Image.open(ROOT / "assets" / "sprites" / "folk_m" / "oathbearer" / "down.png").convert("RGBA")
    im = im.crop(im.getbbox())
    a = np.asarray(im, float).copy()
    g = a[..., :3] @ np.array((.35, .45, .2))
    g = 70 + g * .72
    w, h = im.size
    yy, xx = np.mgrid[0:h, 0:w]
    stone = np.random.default_rng(2).normal(0, 7, (h, w))
    cols = np.arange(w)[a[:h // 6, :, 3].max(0) > 90]
    cx = cols.mean()
    face = ((xx - cx) / (w * .115)) ** 2 + ((yy - h * .125) / (h * .068)) ** 2 < 1
    g = np.where(face, 176 - (yy - h * .07) * .25, g)
    edge = np.abs(((xx - cx) / (w * .115)) ** 2 + ((yy - h * .125) / (h * .068)) ** 2 - 1) < .16
    g = np.where(edge, 104, g)
    for k in range(7):                      # chisel marks
        m = face & (np.abs((xx - cx) * .8 + (yy - h * .125) - (k - 3) * w * .045) < 1.6)
        g = np.where(m, 128, g)
    a[..., :3] = (g + stone)[..., None] * np.array((1.0, .985, .94))
    body = Image.fromarray(a.clip(0, 255).astype("uint8"))
    k = 210 / h
    body = body.resize((round(w * k), 210), Image.LANCZOS)
    out = Image.new("RGBA", (max(150, body.width + 20), 264))
    d = ImageDraw.Draw(out)
    c = out.width // 2
    d.polygon([(c - 58, 214), (c + 58, 214), (c + 58, 256), (c - 58, 256)], fill=(150, 146, 136), outline=(50, 48, 46))
    d.polygon([(c - 66, 200), (c + 66, 200), (c + 66, 216), (c - 66, 216)], fill=(190, 186, 174), outline=(50, 48, 46))
    d.rectangle((c - 34, 226, c + 34, 246), fill=(120, 116, 108))           # where the name was
    for i in range(9):
        d.line((c - 30 + i * 7, 228, c - 36 + i * 7 + 9, 244), fill=(92, 88, 82), width=2)
    out.alpha_composite(body, (c - body.width // 2, 2))
    out.save(PROPS / "statue.png")


# (x, y, how big) for what's still stone afterwards
FLATS = ((624, 456, 46), (720, 358, 34), (764, 578, 36), (748, 210, 34), (646, 158, 36), (418, 516, 34), (600, 646, 30), (226, 368, 40))


def chart(alive=False):
    """The Petrified Sea, or the same sea a week after it starts to move."""
    """The Petrified Sea: the ice on the left, the White City on the right, and stone waves between."""
    yy, xx = np.mgrid[0:H, 0:W]
    rough, fine = noise(44, (5, 11, 23, 47, 95, 190), .55), noise(49, (60, 130, 260), .6)
    sharp = 1 - np.abs(noise(51, (7, 15, 31, 63, 127), .55) * 2 - 1)
    west = 250 + 70 * np.sin(yy / 80 + 1) + 150 * (rough - .5) + np.clip(yy - 430, 0, None) * -.35
    east = 860 - 60 * np.sin(yy / 90) + 190 * (rough - .5) + np.clip(yy - 420, 0, None) * .55
    sea = np.minimum((xx - west) / 90, (east - xx) / 110)
    wet = sea > 0
    isle = bump(520, 560, 84, 52) + bump(604, 420, 52, 30) * .8 + bump(360, 150, 56, 38) * .9 + bump(476, 196, 40, 26) * .75 + bump(764, 540, 52, 34) * .8 + bump(650, 130, 60, 30) * .7
    land = (~wet) | (isle + (rough - .5) * .5 > .62)
    h = .34 + rough * .24 + (bump(60, 190, 170, 260) * .7 + bump(1160, 90, 190, 130) * .75 + bump(1200, 470, 150, 150) * .6) * (.1 + .95 * sharp ** 1.5) + isle * .2 * land
    # waves that stopped: long ridges, bent by the noise
    swell = np.sin((yy * .9 + xx * .34 + (rough - .5) * 190) / 9.5) * .5 + np.sin((yy + xx * .2 + (rough - .5) * 260) / 23) * .5
    h = np.where(land, h, .2 + swell * .055)
    gy, gx = np.gradient(np.asarray(Image.fromarray((h * 220 + 20).clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.1)), float))
    light = np.clip(.88 - gx * .1 - gy * .1, .34, 1.4)
    snow = np.clip((330 - xx) / 150 + (rough - .5) * 2, 0, 1)
    ground = np.ones((H, W, 3)) * np.array((170, 158, 130), float)
    ground = mix(ground, (128, 136, 92), (rough - .5) * 4 * (xx > 820))
    ground = mix(ground, (212, 204, 188), (h - .6) * 3.4)
    ground = mix(ground, (206, 216, 230), snow)
    stone = np.ones((H, W, 3)) * np.array((116, 136, 142), float)
    stone = mix(stone, (150, 166, 166), swell * .8)
    stone = mix(stone, (84, 104, 116), np.clip(sea - .9, 0, 1) * .6)
    cracks = (np.abs(noise(5, (9, 19, 39), .6) * 2 - 1) < .018) & (sea > .5)
    stone = mix(stone, (70, 190, 206), cracks.astype(float) * .85)        # and a few places where it's starting to move
    if alive:                       # only a few flats are still hard, round the places people live
        deep = np.clip(sea * 1.1 - .3 + (rough - .5) * .8, 0, 1)
        water = mix(np.ones((H, W, 3)) * np.array((64, 158, 172), float), (22, 74, 124), deep)
        foam = np.clip((np.sin((yy * .9 + xx * .34 + (rough - .5) * 190) / 6.2) - .93) * 12, 0, 1) * (fine > .45)
        water = mix(water, (232, 244, 244), foam * .8)
        bend = (noise(44, (30, 70, 140), .6) - .5) * 90
        flats = np.clip(1.25 - np.minimum.reduce([np.hypot(xx - x + bend, (yy - y + bend * .7) * 1.35) / r for x, y, r in FLATS]) + (fine - .5) * .7, 0, 1) ** .5
        stone = mix(water, (150, 160, 152), np.where(flats > .5, .8, flats * .6))
    a = np.where(land[..., None], ground, stone) * (light * (.92 + fine * .16))[..., None]
    im = Image.fromarray(a.clip(0, 255).astype("uint8"))
    shore = Image.fromarray((land * 255).astype("uint8")).filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(1))
    im.paste((232, 224, 200), mask=shore.point(lambda v: min(140, v)))
    r, things = random.Random(12), []
    prop = lambda n: Image.open(PROPS / f"{n}.png").convert("RGBA")
    for n, x, y, z in (("ship", 196, 300, 58), ("crane", 286, 318, 42), ("hut", 180, 340, 34), ("cottage", 262, 276, 36), ("skull", 640, 410, 52), ("ship", 706, 330, 40), ("ruin", 426, 548, 28),
                       ("inn", 960, 200, 52), ("chapel", 1020, 196, 58), ("store", 934, 232, 44), ("cottage", 1046, 232, 40), ("statue", 992, 250, 34), ("statue", 850, 316, 36), ("stones", 1168, 300, 44),
                       ("ruin", 1138, 150, 40), ("boulder", 1000, 430, 30), ("crystals", 560, 520, 30), ("crystals", 480, 560, 26), ("tower", 396, 138, 40)):
        things.append((y, x, prop(n), z))
    for _ in range(70):                     # coral that grew on for a while
        x, y = r.randrange(300, 840), r.randrange(110, 690)
        if isle[y, x] > .5:
            things.append((y, x, prop(r.choice(("crystals", "boulder"))), r.uniform(9, 17)))
    for y, x, q, z in sorted(things, key=lambda t: t[0]):
        k = z / max(q.size)
        q = q.resize((max(1, round(q.width * k)), max(1, round(q.height * k))), Image.LANCZOS)
        ImageDraw.Draw(im, "RGBA").ellipse((x - z * .34, y - z * .1, x + z * .4, y + z * .12), fill=(40, 46, 60, 80))
        im.paste(q, (round(x - q.width / 2), round(y - q.height)), q)
    a = np.asarray(im, float)
    a = a * .92 + np.array((186, 180, 160)) * .08
    edge = np.clip(1.1 - (((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .66)) ** 2) * .5, .35, 1)
    a = a * edge[..., None] * 1.06
    to = ROOT / "assets" / "maps" / ("livesea.jpg" if alive else "stonesea.jpg")
    Image.fromarray(a.clip(0, 255).astype("uint8")).save(to, quality=88, optimize=True)
    print(to, to.stat().st_size // 1024, "KB")


if __name__ == "__main__":
    import sys
    if "map" not in sys.argv:
        grounds()
        statue()
    chart()
    chart(True)
