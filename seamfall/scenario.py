"""The Copper Hill: the map, the people and what they say."""
from .rules import Battle, Skill, Tile, Unit

STRIKE = Skill("strike", "Strike", "hit", "foe", "Hit someone next to you.", 1.0)
SHOVE = Skill("shove", "Shove", "shove", "foe",
              "Push someone back two tiles. Ledges, walls and other people hurt.", .45)
CHALLENGE = Skill("challenge", "Challenge", "challenge", "foe",
                  "Make an enemy within 3 tiles go for you on their next turn.", 0, 1, 3, cooldown=2)
BRACE = Skill("brace", "Brace", "brace", "self", "Take half damage until your next turn.")

SHOOT = Skill("shoot", "Shoot", "hit", "foe", "Reaches 5 tiles, and further from high ground.", 1.0, 2, 5, True)
PIN = Skill("pin", "Pinning Shot", "pin", "foe",
            "A lighter shot. The target can't walk on their next turn.", .6, 2, 5, True, 2)
MARK = Skill("mark", "Call the Shot", "mark", "foe",
             "The target takes 25% more damage until their next turn ends.", 0, 1, 6, True, 2)
KNIFE = Skill("knife", "Knife", "hit", "foe", "For when they get too close.", .6)

STAFF = Skill("staff", "Staff", "hit", "foe", "Hit someone next to you.", .8)
MEND = Skill("mend", "Mend", "heal", "ally", "Heal yourself or an ally within 3 tiles.", 1.7, 1, 3, cooldown=1)
WARD = Skill("ward", "Ward", "ward", "ally", "A shield that soaks up damage until it breaks.", 1.2, 1, 3, cooldown=2)
RAISE = Skill("raise", "Raise", "raise", "down", "Get a fallen ally next to you back on their feet.", cooldown=3)

BOLT = Skill("bolt", "Bolt", "hit", "foe", "Reaches 4 tiles.", 1.0, 2, 4, True)
KICK = Skill("kick", "Kick", "hit", "foe", "A desperate boot.", .5)
STRIP = Skill("strip", "Strip the mast", "strip", "mast", "Tears copper off the mast.")

HEIGHTS = [
    "222233333111",
    "122333333111",
    "112333333111",
    "112223322110",
    "111222222110",
    "011111111110",
    "000110011000",
    "000000000000",
    "000000000000",
    "000000000000",
]
GROUND = [
    "tggddddddggt",
    "gggddd*ddggg",
    "ggggddddgggg",
    "rggggddggggt",
    "gggggddgggcg",
    "gg###dd##ggg",
    "gggggddggggg",
    "tggggddggrgg",
    "~~~~~ss~~~~~",
    "rggggddggggt",
]
KINDS = {"g": "grass", "d": "dirt", "s": "stone", "~": "water", "#": "wall", "*": "mast",
         "t": "tree", "r": "rock", "c": "crate"}
COPPER = 8


def squad():
    return [
        Unit("hugo", "Hugo", "Knight", "squad", "hugo", (5, 9), 62, 17, 4, 10,
             (STRIKE, SHOVE, CHALLENGE, BRACE), "up", portrait="hugo"),
        Unit("wyatt", "Wyatt", "Ranger", "squad", "wyatt", (7, 9), 44, 16, 4, 12,
             (SHOOT, PIN, MARK, KNIFE), "up", portrait="wyatt"),
        Unit("oliver", "Oliver", "Cleric", "squad", "oliver", (4, 9), 46, 13, 4, 11,
             (STAFF, MEND, WARD, RAISE), "up", portrait="oliver"),
    ]


def scavengers():
    return [
        Unit("breaker", "Breaker", "Scavenger", "foe", "breaker", (6, 2), 50, 17, 3, 8,
             (STRIKE, SHOVE, STRIP), "up", "strip"),
        Unit("cutter1", "Cutter", "Scavenger", "foe", "cutter", (7, 1), 36, 13, 4, 10,
             (STRIKE, STRIP), "left", "strip"),
        Unit("cutter2", "Lookout", "Scavenger", "foe", "cutter", (6, 6), 36, 13, 4, 11,
             (STRIKE, STRIP), "down"),
        Unit("crossbow", "Crossbow", "Scavenger", "foe", "crossbow", (5, 4), 32, 13, 3, 9,
             (BOLT, KICK, STRIP), "down"),
    ]


def copper_hill():
    tiles = [[Tile(int(h), KINDS[k]) for h, k in zip(hs, ks)] for hs, ks in zip(HEIGHTS, GROUND)]
    return Battle(tiles, squad() + scavengers(), COPPER)


INTRO = [
    ("wyatt", "There's four of them, and two are already up at the mast pulling the copper out."),
    ("oliver", "If that relay comes down, we lose the broadcast, and I don't know how we'd find it again."),
    ("hugo", "Then we get up that hill before they finish. Stay close to me, and don't stand near a ledge."),
]
ENDINGS = {
    "won": ("The mast is still standing",
            [("wyatt", "It's still talking. Light rain in Halifax tomorrow, and a high of six."),
             ("hugo", "Good. Now let's find out who's saying it.")]),
    "mast down": ("The mast came down",
                  [("oliver", "It's gone quiet. I can't hear anything on any of the channels.")]),
    "squad down": ("Nobody's left standing",
                   [("wyatt", "I should've stayed off the low ground.")]),
}
