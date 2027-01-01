"""Cuts a sheet of item pictures, 6 across and 6 down, into assets/icons/<name>.png.

    python tools/slice_icons.py sheet.png sword dagger ...      a name for each, left to right"""
import pathlib
import sys

import numpy as np
from PIL import Image
from scipy import ndimage
from slice_sheet import key

ROOT = pathlib.Path(__file__).resolve().parents[1] / "assets" / "icons"
SIZE = 96


def main():
    sheet, names = key(Image.open(sys.argv[1])), sys.argv[2:]
    if len(names) != 36:
        raise SystemExit(f"A sheet has 36 pictures but got {len(names)} names")
    ROOT.mkdir(exist_ok=True)
    w, h = sheet.width / 6, sheet.height / 6
    # pictures don't keep to the grid, so each one gets every piece whose middle is in its square
    a = np.asarray(sheet).copy()
    marks, n = ndimage.label(a[..., 3] > 60)
    mids = ndimage.center_of_mass(marks > 0, marks, range(1, n + 1))
    home = np.array([-1, *(int(y // h) * 6 + int(x // w) for y, x in mids)])[marks]
    for i, name in enumerate(names):
        one = a.copy()
        one[home != i] = 0
        c = Image.fromarray(one)
        c = c.crop(c.getbbox())
        c.thumbnail((SIZE, SIZE), Image.Resampling.LANCZOS)
        out = Image.new("RGBA", (SIZE, SIZE))
        out.paste(c, ((SIZE - c.width) // 2, (SIZE - c.height) // 2))
        out.quantize(256, Image.Quantize.FASTOCTREE).save(ROOT / f"{name}.png", optimize=True)


if __name__ == "__main__":
    main()
