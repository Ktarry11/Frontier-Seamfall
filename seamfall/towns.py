"""Every town, laid out by hand. Each one has its own shape, its own ground and its own buildings.

A town is rows of ground, and a height for each row (or for each tile). '.' is nothing at all.
Small letters are in scenario.KINDS, and each town can have buildings of its own."""
import math

from .rules import Battle, Tile
from .scenario import KINDS
from .shapes import there


def _round(n, paint, edge=0):
    """A town that isn't square. paint(how far from the middle, angle, x, y) gives a letter."""
    c = (n - 1) / 2
    return ["".join(paint(math.hypot(x - c, y - c), math.degrees(math.atan2(y - c, x - c)) % 360, x, y) if there("round", x, y, n, n) else "." for x in range(n)) for y in range(n)]


def _ring(spots, letter, far, c):
    """Things standing in a circle: the tiles they're on."""
    return {(round(c + far * math.cos(math.radians(a))), round(c + far * math.sin(math.radians(a)))): letter for a in spots}


LOW = ["..tttggggggtttt...",
       ".tggHggtgggggIggt.",
       "tggggggggggggggggt",
       "ggggggggddgggggggg",
       "gSggggdddddgggHggt",
       "gggggdddddddgggggg",
       "ggcggggdkkdggggogg",
       "~~~~~~~~kk~~~~~~~~",
       "~~~~~~~~kk~~~~~~~~",
       "mwgggggdddggggggmm",
       "gghgggggddggtggggt",
       ".ggggtggddgggMggg.",
       "..wwggggddgggggg..",
       "....tgggddggt....."]
HALF = ["....PnnnnnP....",
        "...PnnnInnnP...",
        "..nnnnnnnnnnn..",
        "..nhnnndddnnn..",
        ".nnnnnndddnnHn.",
        ".nnnnnndddnnnn.",
        "nnnnndddnnnnnnn",
        "nnHnndddnnnnhnn",
        "nnnnndddfnnnnnn",
        "nnnndddddnnnnnn",
        "nPnndddddnnnSnn",
        ".nnnnddddnnnnn.",
        ".nnhnndddnnonn.",
        "..nnnnndddnnn..",
        "...nnnndddnPn..",
        "....Pnnnddn...."]
PRESS = ["..nnSnnnnSnnnnnnnnnnn.",
         ".nnnnnnnnnnnnnnGnnnnn.",
         "nnnnnnnnnnnnnnnnnnnnnn",
         "dddddddddddddddddddddd",
         "dddddddddddddddddddddd",
         "nnnlnnnnnlnnnnnnlnnnnn",
         "nnnnnBnnnnnnHnnnnnnHnn",
         ".nlnnnnnonnnnnnonnnnn.",
         "iiiiiiiiikkiiiiiiiiiii",
         "..iiiiiiikkiiiiiiiii.."]
STAIR = ["...bvvvvvvvvvvvb...",
         "..vvIvvvv==vvvHvv..",
         ".vvvvvvvv==vvvvvvv.",
         ".vvhvvvvv==vvvvvhv.",
         "vvvvvvvvv==vvvvvvvv",
         "vHvvvvvvv==vvvSvvvv",
         "vvvvvvvvv==vvvvvvvv",
         "bvvvvhvvv==vvvvhvvb",
         ".vvvvvvvv==vvvvvvv.",
         ".kkkkkkkkkkkkkkkkk.",
         ".kkokkkkkkkkkkkykk.",
         "zzzzzzzzzzzzzzzzzzz",
         "zzzYzzzzzzzzzzYzzzz",
         "zzzzzzzzzzzzzzzzzzz",
         "..zzzzzzhzzzzzzzz.."]
WRECK = ["..zzzzzzzzzzzzzzzz..",
         ".zkkkkkkkzzkkkkkkkz.",
         ".zkkUkkkkzzkkkUkkkz.",
         "zzkkkkkkkkkkkkkkkkzz",
         "zzkkkkkkkkkkkkkkkkzz",
         "zzkkkTkkkzzkkkkTkkzz",
         "zzzzkkzzzzzzzkkzzzzz",
         "zkkkkkkkkkkkkkkkkkkz",
         "zkkSkkkkkkkkkkkkkokz",
         "zkkkkkkkkfkkkkkkkkkz",
         "zzzkkzzzzzzzzkkkzzzz",
         "zzkkkkkkzzzkkkkkkkz.",
         ".zkkUkkkzzzkkkTkkkz.",
         ".zkkkkkk...kkkkkkk..",
         "..kkkkk......kkkkk.."]
WHITE = ["....WWWWWWWWWWWWW....",
         "..WWHWWWWWWWWWWWHWW..",
         "..WWWWWWWWQWWWWWWWW..",
         ".WWWWWWWWWWWWWWWWWWW.",
         "WWWWWW$WW999WW$WWWWWW",
         "W~~~WWWWW999WWWWW~~~W",
         "W~~~WWWWW888WWWWW~~~W",
         "W~~~WIWWW888WWWSW~~~W",
         "W~~~WWWWW888WWWWW~~~W",
         "W~~~W$WWW999WWW$W~~~W",
         "WWWWWWWWW999WWWWWWWWW",
         "WAWWWWWWW999WWWWWWWAW",
         ".WWWHWWWW999WWWWHWWW.",
         "..WWWWWWW999WWWWWWW..",
         "....$WWWW999WWWW$....",
         "......WWW999WWW......"]
GREEN = ["........k........",
         ".......kkk.......",
         "......kwwwk......",
         ".....kwtwwwk.....",
         "....kwwwwwwwk....",
         "....kwwwwwTwk....",
         "....k,,kkk,,k....",
         "....k,,kkk,,k....",
         "....kwwkkkwwk....",
         "....kwtkkkwwk....",
         "....k,,kkk,,k....",
         "....k,,kkk,ok....",
         "....kwwkkkwwk....",
         "....kkkkkkkkk....",
         ".....kkkYkkk.....",
         ".....kkkkkkk.....",
         "......kkkkk......"]


def _newhalifax():
    """Tents in a ring, round one big fire."""
    n, c = 17, 8
    at = _ring((20, 65, 110, 155, 200, 245, 290, 335), "T", 6, c) | {(c, c): "f", (c - 2, c - 2): "l", (c + 2, c + 1): "l", (c + 1, c - 3): "c"}
    return _round(n, lambda far, a, x, y: at.get((x, y), "d" if 1.2 < far < 3.6 or abs(x - c) < 1 and y > c else "P" if far > 8 and (x * 7 + y) % 3 == 0 else "n"))


def _coral():
    """A ring of reef with the well in the middle."""
    n, c = 19, 9
    at = _ring((200, 248, 292, 340, 20), "h", 6, c) | _ring((160,), "H", 6, c) | _ring((222, 270, 318, 2, 178), "X", 8, c) | {(c + 3, c + 3): "o", (c - 3, c + 2): "c"}
    return _round(n, lambda far, a, x, y: at.get((x, y), "~" if far < 1.9 else "v" if far < 4.2 else "x" if (x * 5 + y * 3) % 11 == 0 else "w" if (x * 3 + y * 7) % 13 == 0 else "z"))


CORAL = _coral()
def _saffron():
    """Streets that go round and round, with a dye pit in the middle and flowers wherever there's room."""
    n, c = 21, 10
    at = _ring((30, 75, 120, 165, 210, 255, 300, 345), "H", 5, c) | _ring((52, 142, 232, 322), "h", 8, c) | {(c - 3, c - 1): "o", (c + 2, c + 3): "c", (c + 8, c): "A", (c - 8, c - 2): "A", (c, c - 7): "S"}
    return _round(n, lambda far, a, x, y: at.get((x, y), "~" if far < 1.3 else "=" if far < 3.7 or 5.9 < far < 7.1 or abs(x - c) < 1 and y > c else "w"))


# one long street in the grey, with one yard
BARGES = ["ggggAgggggggAggggggg",
          "ggHgggghgggggghgggAg",
          "dddddddddddddddddddd",
          "dddddddddddddddddddd",
          "~~~kk~~~~~kk~~~~kk~~",
          "~kkUkk~~kkkUkk~kkUk~",
          "~kkkkk~~kkkkkk~kkkk~",
          "~~~~~~~~~kk~~~~~~~~~",
          "ddddddddddkkdddddddd",
          "ggSgggggdddgggggcgog",
          "gggghgggdddgggggHggg",
          ".gggggAggdddggggggg."]
ATTIC = ["...kkkkkkkkkkkkk...",
         "..kkkkkkkkkkkkkkk..",
         ".kkTkkkTkkkTkkkTkk.",
         ".kkkkkkkkkkkkkkkkk.",
         "kkokkkkkkkkkkkkkckk",
         "kkkkkkkkkfkkkkkkkkk",
         "kkckkkkkkkkkkkkkokk",
         ".kkkkkkkkkkkkkkkkk.",
         ".kkTkkkTkkkTkkkTkk.",
         "..kkkkkkkkkkkkkkk..",
         "...kkkokkkkkkckk..."]
SAFFRON = _saffron()


def _ninth():
    """Patched houses in a ring round one kitchen, with the bell on the edge."""
    n, c = 19, 9
    at = _ring((20, 62, 118, 160, 200, 242, 298, 340), "H", 6, c) | _ring((40, 140, 220, 320), "h", 8, c) | {(c, c - 3): "I", (c, c): "f", (c + 8, c): "L", (c - 2, c + 1): "o", (c + 2, c - 1): "c", (c - 8, c + 1): "U"}
    return _round(n, lambda far, a, x, y: at.get((x, y), "5" if far < 3.4 else "3" if 4.8 < far < 6.9 or abs(x - c) < 1 and y > c else "2" if (x * 5 + y * 3) % 7 < 3 else "3"))


def _aurelion():
    """The middle of everything: a fountain, four avenues, and a hedge that you can't see over."""
    n, c = 23, 11
    at = _ring((45, 135, 225, 315), "T", 7, c) | _ring((20, 70, 110, 160, 200, 250, 290, 340), "H", 9, c) | _ring((0, 90, 180, 270), "j", 5, c) | _ring((30, 60, 120, 150, 210, 240, 300, 330), "q", 5, c) | {(c, c): "Q", (c, c - 8): "G", (c - 4, c - 7): "I", (c + 4, c - 7): "S"}
    return _round(n, lambda far, a, x, y: at.get((x, y), "4" if 1.2 < far < 2.9 else "1" if far < 4.4 or abs(x - c) < 2 or abs(y - c) < 2 else "5" if far < 8.1 else "a" if (x * 3 + y * 5) % 9 == 0 else "2"))


NINTH, AURELION = _ninth(), _aurelion()
EYRIE = ["......666666......",
         "....666I6666V.....",
         "...66666666666....",
         "..6h66677766h66...",
         "..666677777666N...",
         ".6666777f7776666..",
         ".66H667777766S666.",
         "666666777776666666",
         "66N666667766666h66",
         "666666666666666666",
         ".66h6667766666666.",
         "..666667766H6666..",
         "...6666776666V....",
         ".....6677666......",
         ".......77.........",
         ".......77........."]
MEMORY = ["..1111111111111111..",
          ".1c1c1c1111c1c1c1c1.",
          "11111111GG1111111111".replace("GG", "1G"),
          "1c1c1c11111111c1c1c1",
          "11111111144111111111",
          "1j11111444444111111j",
          "11c1c1144444411c1c11",
          "1111111448844111111o",
          "1c1c111448844111c1c1",
          "11111114444441111111",
          "1j11111144441111111j",
          ".1c1c1111441111c1c1.",
          "..11111115511111111.",
          "...111111551111111..",
          "........5555........"]
# name: (ground, a height for each row, where the squad stands, how close the camera is, and the buildings that are only here)
TOWNS = {
    "town": (LOW, "33322221100111111100"[:14], (8, 5), 1.0, {}),
    "halfway": (HALF, "7766554433221100", (6, 8), 1.0, {"I": "inn_snow", "H": "cottage_snow", "h": "hut_snow", "S": "store_snow"}),
    "press": (PRESS, "3221111100", (10, 4), .95, {"S": "store_brick", "G": "papermill", "B": "barn_brick", "H": "cottage_brick"}),
    "newhalifax": (_newhalifax(), "1" * 17, (8, 10), 1.1, {}),
    "saltstair": (STAIR, "776655443220000", (9, 9), .95, {"I": "inn_salt", "H": "cottage_salt", "h": "hut_salt"}),
    "coral": (CORAL, [[1 if k == "~" else 1 if math.hypot(x - 9, y - 9) < 4.4 else 2 if math.hypot(x - 9, y - 9) < 7.3 else 3 for x, k in enumerate(row)] for y, row in enumerate(CORAL)], (8, 12), 1.05,
              {"h": "hut_coral", "H": "cottage_coral"}),
    "wrecks": (WRECK, [[3 if k in "kUTSof" and y < 6 else 2 if k in "kUTSof" else 0 for k in row] for y, row in enumerate(WRECK)], (9, 7), .95, {"U": "hull"}),
    "whitecity": (WHITE, [[max(0, h - 1) if k == "~" else h for k in row] for h, row in zip((5, 5, 4, 4, 3, 2, 2, 2, 2, 2, 2, 1, 1, 1, 0, 0), WHITE)], (10, 9), .9,
                  {"H": "cottage_white", "I": "inn_white", "S": "store_white", "Q": "chapel_white"}),
    "saffron": (SAFFRON, [[0 if k == "~" else 1 if math.hypot(x - 10, y - 10) < 4.5 else 2 if math.hypot(x - 10, y - 10) < 7.5 else 3 for x, k in enumerate(row)] for y, row in enumerate(SAFFRON)], (10, 13), .95,
                {"S": "store_brick", "H": "cottage", "h": "cottage_salt"}),
    "barges": (BARGES, "332200000111", (9, 8), .95, {"U": "hull"}),
    "attic": (ATTIC, [[2 if y < 4 and abs(x - 9) < 7 else 1 for x in range(19)] for y in range(11)], (9, 7), 1.1, {}),
    "ninth": (NINTH, [[1 if math.hypot(x - 9, y - 9) < 4.6 else 2 if math.hypot(x - 9, y - 9) < 7.4 else 1 for x in range(19)] for y in range(19)], (9, 12), 1.0,
              {"H": "cottage_patch", "h": "hut_patch", "I": "inn_patch", "L": "belltower", "U": "winch"}),
    "aurelion": (AURELION, [[max(0, 4 - round(max(0, math.hypot(x - 11, y - 11) - 2) / 2.6)) if y < 12 else max(0, 3 - round(max(0, math.hypot(x - 11, y - 11) - 2) / 2.9)) for x in range(23)] for y in range(23)], (11, 14), .85,
                 {"T": "goldtree", "H": "house_sky", "Q": "fountain", "G": "chapel_sky", "I": "inn_sky", "S": "store_sky"}),
    "eyrie": (EYRIE, "6555443322221100", (8, 8), 1.0, {"I": "inn_veyr", "H": "cottage_veyr", "h": "hut_veyr", "S": "store_veyr"}),
    "memory": (MEMORY, "333222111111100", (9, 11), .95, {"G": "orrery"}),
    "greenship": (GREEN, "43322222222222334"[:17], (8, 9), 1.15, {}),
}


def tiles(place):
    ground, high, _, _, own = TOWNS[place]
    plain = max("gnvzWkd12356", key="".join(ground).count)
    out = []
    for row, hs in zip(ground, high):
        hs = [hs] * len(row) if isinstance(hs, str) else hs
        out.append([Tile(0, "void") if k == "." else Tile(int(h), own.get(k) or KINDS[k], KINDS[plain]) for k, h in zip(row, hs)])
    assert len({len(r) for r in out}) == 1, place
    return out


def standing(b, middle, n):
    """Spots for three of you, and then for everybody who lives there, all within a few steps."""
    free = lambda p: b.inside(p) and not b.tile(p).solid and b.tile(p).kind != "water"
    seen, todo = {middle: 0}, [middle]
    for p in todo:
        for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1)):
            q = p[0] + dx, p[1] + dy
            if q not in seen and free(q) and abs(b.tile(q).h - b.tile(p).h) <= 1:
                seen[q] = seen[p] + 1
                todo.append(q)
    mine = [middle]
    for want in ((-1, 1), (0, 2)):
        mine.append(min((p for p in seen if p not in mine), key=lambda p: (abs(p[0] - middle[0] - want[0]) + abs(p[1] - middle[1] - want[1]), p)))
    out = []
    for p in sorted(seen, key=lambda p: (abs(seen[p] - 3.2) - .12 * (p[0] - p[1]), p)):
        if len(out) < n and all(math.dist(p, q) >= 1.9 for q in mine + out):
            out.append(p)
    return mine, out


def build(place, people):
    """The town with nobody in it yet, and where everybody goes."""
    people[0].pos = TOWNS[place][2]
    from .lowbridge import above
    b = Battle(tiles(place), people[:1])
    b.sky = above(place)
    return b, *standing(b, TOWNS[place][2], 9)
