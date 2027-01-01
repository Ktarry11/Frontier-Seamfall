"""Cuts a sheet of effects on black, 6 across and 6 down, into assets/effects/<name>.png.

    python tools/slice_effects.py sheet.png slash stab blunt heavy flurry bite      one name for each row
Each row is one effect, left to right. Black turns see-through, and the brighter it is the more solid it gets."""
import pathlib
import sys

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1] / "assets" / "effects"
SIZE, N = 192, 6


def main():
    sheet, names = Image.open(sys.argv[1]).convert("RGB"), sys.argv[2:]
    if len(names) != N:
        raise SystemExit(f"A sheet has {N} rows but got {len(names)} names")
    ROOT.mkdir(exist_ok=True)
    sheet = sheet.resize((SIZE * N, SIZE * N), Image.Resampling.LANCZOS)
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
