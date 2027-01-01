"""What shape the ground is. Every battlefield starts as a block, and then pieces of it aren't there."""
import math

# shape -> (width, depth)
SIZES = {"block": (16, 14), "round": (17, 17), "long": (24, 10), "deep": (11, 20), "ell": (18, 17), "ring": (18, 18), "cross": (19, 18), "neck": (16, 19), "slant": (19, 18),
         "islands": (20, 17), "bay": (19, 16), "ragged": (18, 16), "span": (17, 21), "star": (19, 18)}
OFTEN = ("block", "round", "long", "deep", "ell", "ring", "cross", "neck", "slant", "islands", "bay", "ragged", "ragged", "star")       # for random fights


def there(shape, x, y, w, d, wobble=0):
    """Whether there's any ground here. Wobble makes the edge less neat: it's between -1 and 1 and different for each tile."""
    cx, cy = (w - 1) / 2, (d - 1) / 2
    dx, dy = x - cx, y - cy
    far = math.hypot(dx / (cx + .6), dy / (cy + .6))
    if shape == "round":
        return far <= 1 + wobble * .05
    if shape == "long":                     # a road with soft edges
        return abs(dy + 1.2 * math.sin(x / 3.6)) <= cy - .7 + wobble * .6
    if shape == "deep":
        return abs(dx + 1.1 * math.sin(y / 3.1)) <= cx - .6 + wobble * .6
    if shape == "ell":
        return x < w * .5 or y > d * .48
    if shape == "ring":                     # with a hole in the middle
        return far <= 1.02 + wobble * .04 and math.hypot(dx, dy) > 2.7
    if shape == "cross":
        return abs(dx) <= w * .2 or abs(dy) <= d * .2
    if shape == "neck":                     # wide at both ends and narrow in between
        return abs(dx) <= 2.4 + (cx - 2.4) * min(1, (abs(dy) / cy) ** 1.3 * 1.25)
    if shape == "slant":                    # corner to corner
        return abs(dx / w + dy / d) <= .36 + wobble * .02
    if shape == "islands":                  # three of them, joined up
        spots = ((.24, .3, .3), (.74, .34, .29), (.5, .78, .33))
        return any(math.hypot((x - w * a) / w, (y - d * b) / d) <= r * .92 + wobble * .02 for a, b, r in spots) or abs(dx) < w * .3 and abs(y - d * .5) <= 1
    if shape == "bay":                      # something's taken a bite out of it
        return not (abs(dx) < w * .2 and y < d * .48)
    if shape == "ragged":
        return min(x, y, w - 1 - x, d - 1 - y) + wobble * 1.3 > .15
    if shape == "span":                     # a bridge between two cliffs
        return abs(dy) > d * .24 or abs(dx) <= 2.6
    if shape == "star":
        return far <= .66 + .36 * abs(math.cos(2 * math.atan2(dy, dx))) ** 1.5 + wobble * .03
    return True


def cut(tiles, shape, r):
    """Takes away whatever isn't part of the shape."""
    d, w = len(tiles), len(tiles[0])
    for y in range(d):
        for x in range(w):
            if not there(shape, x, y, w, d, r.uniform(-1, 1)):
                tiles[y][x].kind, tiles[y][x].h = "void", 0
    return tiles


def edge(b):
    """Every tile you can stand on that's next to nothing."""
    return [(x, y) for y in range(b.d) for x in range(b.w) if b.inside((x, y)) and not b.tile((x, y)).solid and b.tile((x, y)).kind != "water"
            and any(not b.inside((x + dx, y + dy)) for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1)))]
