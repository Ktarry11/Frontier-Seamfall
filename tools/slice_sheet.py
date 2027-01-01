"""Cuts a four-way sprite sheet into assets/sprites/<who>/<direction>.png.

    python tools/slice_sheet.py sheet.png hugo wyatt ...      one name for each row
Columns are front, side, side, back. Side views are checked by eye, so say which way each
one looks with --sides, such as --sides RL,RL,RR. Two of the same and one gets mirrored."""
import argparse
import pathlib

import numpy as np
from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parents[1] / "assets" / "sprites"


def key(im):
    """Magenta to see-through, with the pink taken out of the edges."""
    a = np.asarray(im.convert("RGB")).astype(float)
    m = np.minimum(a[..., 0], a[..., 2]) - a[..., 1]
    alpha = np.clip(1 - (m - 30) / 90, 0, 1)
    spill = np.where(m > 12, m, 0) * .9
    a[..., 0] -= spill
    a[..., 2] -= spill
    return Image.fromarray(np.dstack([np.clip(a, 0, 255), alpha * 255]).astype("uint8"), "RGBA")


def feet(im):
    """The middle of whatever's touching the ground."""
    a = np.asarray(im.getchannel("A")) > 90
    down = a[-max(4, a.shape[0] // 8):].sum(0).cumsum()
    return int(np.searchsorted(down, down[-1] / 2))         # boots count for more than the end of a staff


def main():
    p = argparse.ArgumentParser()
    p.add_argument("sheet")
    p.add_argument("who", nargs="+")
    p.add_argument("--sides", default="")
    o = p.parse_args()
    sheet = key(Image.open(o.sheet))
    w = sheet.width / 4
    # heads and boots don't keep to the grid, so find the empty rows between people
    solid = (np.asarray(sheet.getchannel("A")) > 90).any(1)
    rows, start = [], None
    for i, v in enumerate([*solid, False]):
        if v and start is None:
            start = i
        elif not v and start is not None:
            if i - start > 40:
                rows.append((start, i))
            start = None
    if len(rows) != len(o.who):
        raise SystemExit(f"Found {len(rows)} rows of people but got {len(o.who)} names")
    sides = o.sides.split(",") if o.sides else ["LR"] * len(o.who)
    for row, (who, looks) in enumerate(zip(o.who, sides)):
        cells = []
        for col in range(4):
            c = sheet.crop((round(col * w), rows[row][0], round((col + 1) * w), rows[row][1]))
            cells.append(c.crop(c.getchannel("A").point(lambda v: 255 if v > 90 else 0).getbbox()))
        front, one, two, back = cells
        ways = {"down": front, "up": back}
        for c, look in ((one, looks[0]), (two, looks[1])):
            ways.setdefault("left" if look == "L" else "right", c)
        if "left" not in ways:
            ways["left"] = ImageOps.mirror(ways["right"])
        if "right" not in ways:
            ways["right"] = ImageOps.mirror(ways["left"])
        # one canvas for all four, standing on the same spot, so nobody hops when they turn
        tall = max(c.height for c in ways.values())
        half = max(max(feet(c), c.width - feet(c)) for c in ways.values()) + 2
        (ROOT / who).mkdir(parents=True, exist_ok=True)
        for way, c in ways.items():
            out = Image.new("RGBA", (half * 2, tall))
            out.paste(c, (half - feet(c), tall - c.height))
            out.quantize(256, Image.Quantize.FASTOCTREE).save(ROOT / who / f"{way}.png", optimize=True)
        print(who, (half * 2, tall), {k: c.size for k, c in ways.items()})


if __name__ == "__main__":
    main()
