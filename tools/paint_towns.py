"""Makes each town's own buildings out of the ones that are already here. Needs numpy, Pillow and scipy.

    python tools/paint_towns.py"""
import pathlib

import numpy as np
from PIL import Image
from scipy import ndimage

PROPS = pathlib.Path(__file__).resolve().parents[1] / "assets" / "props"
load = lambda n: np.asarray(Image.open(PROPS / f"{n}.png").convert("RGBA"), float).copy()
save = lambda a, n: Image.fromarray(a.clip(0, 255).astype("uint8")).save(PROPS / f"{n}.png", optimize=True)


def snow(a, seed=1, deep=.06):
    """Snow on anything that faces up."""
    r, h, w = np.random.default_rng(seed), *a.shape[:2]
    solid = a[..., 3] > 120
    light = a[..., :3].mean(2)
    thick = ndimage.gaussian_filter1d(r.normal(0, 1, w), 5) * 3 + h * deep
    top = np.zeros((h, w))
    for x in range(w):
        ys = np.flatnonzero(solid[:, x])
        if len(ys):
            edges = [ys[0]] + [y for y in ys[1:] if light[y, x] - light[max(0, y - 4), x] > 46 and y < ys[0] + h * .55]
            for n, y in enumerate(edges[:4]):
                t = max(3, thick[x] * (1 if n == 0 else .45))
                top[y:int(y + t), x] = 1
    top = ndimage.gaussian_filter(top, 1.1) * solid
    white = np.stack([np.full((h, w), v, float) for v in (226, 236, 248)], -1) - (ndimage.gaussian_filter(r.normal(0, 1, (h, w)), 2) * 40)[..., None]
    k = np.clip(top * 1.25, 0, .94)[..., None]
    a[..., :3] = a[..., :3] * (1 - k) + white * k
    return a


def tint(a, col, keep=.35, lift=1.0, only=None):
    """Another colour, with the light and shade left alone. only picks out some of it, such as the roof."""
    g = (a[..., :3] @ np.array((.32, .5, .18)))[..., None]
    new = (g * np.array(col, float) / 128 * lift) * (1 - keep) + a[..., :3] * keep
    k = 1.0 if only is None else ndimage.gaussian_filter(only(a).astype(float), .8)[..., None]
    a[..., :3] = a[..., :3] * (1 - k) + new * k
    return a


def warm(a):
    """Thatch and planks: yellow, brown or green more than grey."""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    return (np.maximum(r, g) - b > 26)


def hull():
    """A ship that's never going anywhere: no masts and no sails."""
    a = load("ship")
    h = a.shape[0]
    a[:int(h * .72), :, 3] = 0
    lab, n = ndimage.label(a[..., 3] > 60)
    big = np.argmax(ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))) + 1
    a[..., 3] *= lab == big
    im = Image.fromarray(a.clip(0, 255).astype("uint8"))
    return np.asarray(tint(np.asarray(im.crop(im.getbbox()), float).copy(), (150, 126, 104), .45))


if __name__ == "__main__":
    for i, n in enumerate(("inn", "cottage", "hut", "store", "barn", "mill", "lodge")):
        save(snow(load(n), i), f"{n}_snow")
    for n in ("inn", "cottage", "store", "chapel"):          # the White City: pale stone, slate roofs
        save(tint(tint(load(n), (196, 190, 178), .12, 1.24), (150, 168, 196), .1, .95, lambda a: a[..., :3].mean(2) < 92), f"{n}_white")
    for n in ("hut", "cottage"):                             # Coralhome: pink and green weed on the roofs
        save(tint(load(n), (214, 128, 120), .25, 1.05, warm), f"{n}_coral")
    for n in ("store", "barn", "cottage"):                   # Pressgate: brick and soot
        save(snow(tint(load(n), (164, 92, 72), .3, .92), 9, .045), f"{n}_brick")
    for n in ("cottage", "hut", "inn"):                      # Saltstair: tarred wood, blue shutters
        save(tint(load(n), (104, 132, 156), .32, 1.0), f"{n}_salt")
    save(hull(), "hull")
