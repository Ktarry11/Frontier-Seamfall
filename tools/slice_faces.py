"""Cuts a sheet of expressions into assets/portraits/moods/<who>_<mood>.png.

    python tools/slice_faces.py sheet.png joss              nine faces of one person, 3 by 3
    python tools/slice_faces.py sheet.png jory isla         two people side by side, 6 by 3
    python tools/slice_faces.py sheet.png lucan maren dev   three or four people, one to a row, 5 across
    python tools/slice_faces.py --new sheet.png nell ruth abel walter maud       6 across, and the first one's their main portrait
Use the name of the portrait they've already got (Joss starts out as "wanderer"). They're lined up by their clothes, so nobody jumps about when the face changes."""
import pathlib
import sys

import numpy as np
from PIL import Image
from scipy import ndimage
from slice_sheet import key

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
TO = ROOT / "assets" / "portraits"


def clear(im):
    """Takes the background out, whatever flat color it is."""
    a = np.asarray(im.convert("RGB")).astype(float)
    back = np.median(np.concatenate([a[:6].reshape(-1, 3), a[-6:].reshape(-1, 3)]), 0)
    if back[0] > 200 and back[2] > 200 and back[1] < 60:
        b = np.asarray(key(im)).astype(float).copy()
        # pink that's soaked into the hair
        pink = np.minimum(b[..., 0], b[..., 2]) - b[..., 1]
        pink = np.where(pink > 8, pink, 0)
        b[..., 0] -= pink * .9
        b[..., 2] -= pink * .9
        return Image.fromarray(b.astype("uint8"), "RGBA")
    far = np.abs(a - back).max(-1)
    # the background goes, and so do bits of it that show through somebody's hair
    out, _ = ndimage.label(far < 90)
    edge = ndimage.binary_dilation(np.isin(out, np.concatenate([out[0], out[-1], out[:, 0], out[:, -1], out[far < 12]])) & (out > 0), iterations=2)
    alpha = np.where(edge, np.clip((far - 40) / 90, 0, 1), 1)
    return Image.fromarray(np.dstack([a, alpha * 255]).astype("uint8"), "RGBA")


def together(faces):
    """Lines them all up with the first one, because the cells on a painted sheet are never quite even. Chests are cut off at the
    bottom, so that's level already, and sliding them sideways until the clothes match does the rest."""
    wide, top = max(f.width for f in faces) * 2, max(f.height for f in faces)
    out = []
    for f in faces:
        page = Image.new("RGBA", (wide, top))
        page.paste(f, ((wide - f.width) // 2, top - f.height))
        if out:
            # only the clothes: heads are allowed to move
            one, two = (np.asarray(p).astype(float)[int(top * .72):] for p in (out[0], page))
            one, two = (np.dstack([p[..., :3] * p[..., 3:] / 255, p[..., 3]]) for p in (one, two))
            reach = wide // 10
            far = min(range(-reach, reach + 1), key=lambda d: np.abs(one - np.roll(two, d, 1)).mean())
            page = Image.fromarray(np.roll(np.asarray(page), far, 1))
        out.append(page)
    boxes = [p.getchannel("A").point(lambda v: 255 if v > 90 else 0).getbbox() for p in out]
    box = min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), top
    return [p.crop(box) for p in out]


def cut(sheet, who, new=False):
    from seamfall.moods import FIVE, MOODS
    im = clear(sheet)
    a = np.asarray(im).copy()
    flat = new or len(who) > 2
    moods = ([""] if new else []) + list(FIVE if flat else MOODS)
    cols, rows = (len(moods), len(who)) if flat else (3 * len(who), 3)
    w, h = im.width / cols, im.height / rows
    bits, many = ndimage.label(a[..., 3] > 60, np.ones((3, 3)))
    sizes = ndimage.sum(np.ones(bits.shape), bits, range(1, many + 1))
    mids = ndimage.center_of_mass(np.ones(bits.shape), bits, range(1, many + 1))
    (TO / "moods").mkdir(exist_ok=True)
    for n, name in enumerate(who):
        faces = []
        for i in range(len(moods)):
            col, row = (i, n) if flat else (n * 3 + i % 3, i // 3)
            mine = [k + 1 for k, (y, x) in enumerate(mids) if int(x // w) == col and int(y // h) == row and sizes[k] > w * h / 4000]
            if not mine:
                raise SystemExit(f"{name}: nothing in cell {i + 1}")
            on = np.isin(bits, mine)
            ys, xs = np.nonzero(on)
            cell = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy()
            cell[~on[ys.min():ys.max() + 1, xs.min():xs.max() + 1]] = 0
            # the cut across the chest is ragged by a row or two
            full = (cell[..., 3] > 200).sum(1)
            while len(cell) > 20 and full[len(cell) - 1] < .9 * full[len(cell) - 12]:
                cell = cell[:-1]
            faces.append(Image.fromarray(cell[:-2]))
        faces = together(faces)
        for mood, f in zip(moods, faces):
            k = min(1, 360 / f.height, 400 / f.width)
            f = f.resize((round(f.width * k), round(f.height * k)), Image.LANCZOS)
            f.quantize(192, method=Image.Quantize.FASTOCTREE).save(TO / "moods" / f"{name}_{mood}.png" if mood else TO / f"{name}.png", optimize=True)
        print(name, "done,", sum(p.stat().st_size for p in (TO / "moods").glob(f"{name}_*.png")) // 1024, "KB")


if __name__ == "__main__":
    new = "--new" in sys.argv
    sheet, *who = [a for a in sys.argv[1:] if a != "--new"]
    cut(Image.open(sheet), who, new)
