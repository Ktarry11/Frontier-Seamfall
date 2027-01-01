"""Cuts a sheet of expressions into assets/portraits/moods/<who>_<mood>.png.

    python tools/slice_faces.py sheet.png joss              nine faces of one person, 3 by 3
    python tools/slice_faces.py sheet.png jory isla         two people side by side, 6 by 3
    python tools/slice_faces.py sheet.png lucan maren dev   three or four people, one to a row, 5 across
    python tools/slice_faces.py --new sheet.png nell ruth abel walter maud       6 across, and the first one's their main portrait
Use the name of the portrait they've already got (Joss starts out as "wanderer"). All nine are cut with the same box, so the head stays put when the face changes."""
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
        return key(im)
    far = np.abs(a - back).max(-1)
    # the background goes, and so do bits of it that show through somebody's hair
    out, _ = ndimage.label(far < 90)
    edge = ndimage.binary_dilation(np.isin(out, np.concatenate([out[0], out[-1], out[:, 0], out[:, -1], out[far < 12]])) & (out > 0), iterations=2)
    alpha = np.where(edge, np.clip((far - 40) / 90, 0, 1), 1)
    return Image.fromarray(np.dstack([a, alpha * 255]).astype("uint8"), "RGBA")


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
            cell = a.copy()
            cell[~np.isin(bits, mine)] = 0
            faces.append(Image.fromarray(cell).crop((round(col * w), round(row * h), round((col + 1) * w), round((row + 1) * h))))
        boxes = [f.getchannel("A").point(lambda v: 255 if v > 90 else 0).getbbox() for f in faces]
        if None in boxes:
            raise SystemExit(f"{name}: nothing in cell {boxes.index(None) + 1}")
        # everybody's chest is cut off at the bottom, so line them up there
        left, top = min(b[0] for b in boxes), max(b[3] - b[1] for b in boxes)
        right = max(b[2] for b in boxes)
        for mood, f, b in zip(moods, faces, boxes):
            f = f.crop((left, b[3] - top, right, b[3]))
            k = min(1, 360 / f.height, 400 / f.width)
            f = f.resize((round(f.width * k), round(f.height * k)), Image.LANCZOS)
            f.quantize(192, method=Image.Quantize.FASTOCTREE).save(TO / "moods" / f"{name}_{mood}.png" if mood else TO / f"{name}.png", optimize=True)
        print(name, "done,", sum(p.stat().st_size for p in (TO / "moods").glob(f"{name}_*.png")) // 1024, "KB")


if __name__ == "__main__":
    new = "--new" in sys.argv
    sheet, *who = [a for a in sys.argv[1:] if a != "--new"]
    cut(Image.open(sheet), who, new)
