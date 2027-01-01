"""Turns blue cloth the same red as Joss's cloak. For art that came back in the wrong colour.

    python tools/redden.py in.png out.png [left top right bottom]      only inside that box, if there is one"""
import sys

import numpy as np
from PIL import Image


def redden(im, box=None):
    a = np.asarray(im.convert("RGB"), float) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    top, low = a.max(2), a.min(2)
    sat = np.where(top > 0, (top - low) / np.maximum(top, 1e-6), 0)
    k = np.clip((sat - .24) / .14, 0, 1) * np.clip((b - np.maximum(r, g)) / .05, 0, 1) * (r < b * .86)        # blue, not grey and not magenta
    if box:
        keep = np.zeros_like(k)
        keep[box[1]:box[3], box[0]:box[2]] = 1
        k = k * keep
    light = np.clip(top * 1.12, 0, 1)
    s = np.clip(sat * .62 + .42, 0, .86)
    red = np.stack([light, light * (1 - s) * 1.02, light * (1 - s) * .9], -1)
    return Image.fromarray(((a * (1 - k[..., None]) + red * k[..., None]) * 255).clip(0, 255).astype("uint8"))


if __name__ == "__main__":
    redden(Image.open(sys.argv[1]), tuple(map(int, sys.argv[3:7])) or None).save(sys.argv[2])
