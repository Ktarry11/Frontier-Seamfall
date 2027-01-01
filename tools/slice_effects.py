"""Cuts a sheet of effects on black, 6 across and 6 down, into assets/effects/<name>.png.

    python tools/slice_effects.py sheet.png slash stab blunt heavy flurry bite      one name for each row
Each row is one effect, left to right. Rows can drift off the grid, so it cuts where it's darkest. Black turns see-through, and the brighter it is the more solid it gets."""
import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from seamfall.effects import GROUND

ROOT = pathlib.Path(__file__).resolve().parents[1] / "assets" / "effects"
SIZE, N = 192, 6


def main():
    sheet, names = Image.open(sys.argv[1]).convert("RGB"), sys.argv[2:]
    if len(names) != N:
        raise SystemExit(f"A sheet has {N} rows but got {len(names)} names")
    ROOT.mkdir(exist_ok=True)
    wide = round(sheet.width / N)
    bright = np.asarray(sheet).max(2).astype(float).clip(24) - 24
    lit = np.nonzero(bright.sum(1) > 200)[0]
    top, tall = lit[0], (lit[-1] - lit[0]) / N
    cuts = [0]
    for i in range(1, N):
        y = round(top + i * tall)
        near = range(y - 32, y + 33)
        cuts.append(min(near, key=lambda q: bright[q - 2:q + 3].sum() + abs(q - y)))
    cuts.append(min(sheet.height, lit[-1] + 12))
    out = Image.new("RGB", (wide * N, wide * N))
    for i, name in enumerate(names):
        band = sheet.crop((0, cuts[i], sheet.width, cuts[i + 1])).resize((wide * N, cuts[i + 1] - cuts[i]))
        rows = np.nonzero(bright[cuts[i]:cuts[i + 1]].max(1) > 60)[0]
        up, low = rows[0], rows[-1] + 1
        y = wide - 8 - low if name in GROUND else (wide - up - low) // 2        # feet at the bottom, or all in the middle
        cell = Image.new("RGB", (wide * N, wide))
        cell.paste(band, (0, y))
        out.paste(cell, (0, i * wide))
    sheet = out.resize((SIZE * N, SIZE * N), Image.Resampling.LANCZOS)
    a = np.asarray(sheet).astype(float)
    solid = np.clip((a.max(2) - 14) / 200, 0, 1)
    rgb = np.clip(a / np.maximum(solid, .05)[..., None], 0, 255)
    # fade out near the edge of each frame, so nothing ends in a straight line
    edge = np.minimum(np.arange(SIZE), np.arange(SIZE)[::-1])
    soft = np.clip(np.minimum.outer(edge, edge) / 8, 0, 1)
    solid *= np.tile(soft, (N, N))
    im = Image.fromarray(np.dstack([rgb, solid * 255]).astype("uint8"), "RGBA")
    for i, name in enumerate(names):
        im.crop((0, i * SIZE, SIZE * N, (i + 1) * SIZE)).quantize(256, Image.Quantize.FASTOCTREE).save(ROOT / f"{name}.png", optimize=True)


if __name__ == "__main__":
    main()
