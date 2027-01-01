"""The Copper Hill: the map, the people and what they say."""
from .rules import Battle, Skill, Tile, Unit

STRIKE = Skill("strike", "Strike", "hit", "foe", "Hits an enemy next to you.", 1.0)
SHOVE = Skill("shove", "Shove", "shove", "foe",
              "Hits lightly and pushes an enemy back 2 tiles. Falls and crashes do extra damage.", .45)
CHALLENGE = Skill("challenge", "Challenge", "challenge", "foe",
                  "An enemy within 3 tiles can only attack you on its next turn.", 0, 1, 3, cooldown=2)
BRACE = Skill("brace", "Brace", "brace", "self", "You take 50% less damage until your next turn.")

SHOOT = Skill("shoot", "Shoot", "hit", "foe", "Hits an enemy 2 to 5 tiles away. High ground adds range.", 1.0, 2, 5, True)
PIN = Skill("pin", "Pinning Shot", "pin", "foe",
            "Does 60% damage. The enemy can't move on its next turn.", .6, 2, 5, True, 2)
MARK = Skill("mark", "Mark Target", "mark", "foe",
             "The enemy takes 25% more damage until its next turn ends.", 0, 1, 6, True, 2)
KNIFE = Skill("knife", "Knife", "hit", "foe", "Does 60% damage to an enemy next to you.", .6)

STAFF = Skill("staff", "Staff", "hit", "foe", "Does 80% damage to an enemy next to you.", .8)
MEND = Skill("mend", "Heal", "heal", "ally", "Restores {n} health to you or an ally within 3 tiles.", 1.7, 1, 3, cooldown=1)
WARD = Skill("ward", "Shield", "ward", "ally", "Blocks the next {n} damage to you or an ally within 3 tiles.", 1.2, 1, 3, cooldown=2)
RAISE = Skill("raise", "Revive", "raise", "down", "Brings back a fallen ally next to you with 40% health.", cooldown=3)

BOLT = Skill("bolt", "Shoot", "hit", "foe", "Hits an enemy 2 to 4 tiles away.", 1.0, 2, 4, True)
KICK = Skill("kick", "Kick", "hit", "foe", "Does 50% damage to an enemy next to you.", .5)
CROSS_OUT = Skill("cross", "Cross Out", "cross", "foe", "Removes a skill from everyone and damages one of them.", 0, 1, 4)
LAST_STAND = (
    Skill("radio", "Throw the Radio", "throw", "self", "Saves the radio. Whoever finds it can hear the broadcast."),
    Skill("map", "Throw Wyatt's Map", "throw", "self", "Saves the map. It shows where the relays are."),
    Skill("journal", "Throw Oliver's Journal", "throw", "self", "Saves the journal. Oliver wrote down what happened."),
)
STRIP = Skill("strip", "Strip Copper", "strip", "mast", "Takes 1 copper off the mast.")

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


NAME = "The Copper Hill"
GOAL = "Clear the hill before they strip the mast"
INTRO = [
    ("wyatt", "There's four of them, and two are already up at the mast pulling the copper out."),
    ("oliver", "If that relay comes down, we lose the broadcast, and I don't know how we'd find it again."),
    ("hugo", "Then we get up that hill before they finish. Stay close to me, and don't stand near a ledge."),
]
ENDINGS = {
    "mast down": ("The mast came down",
                  [("oliver", "It's gone quiet. I can't hear anything on any of the channels.")]),
    "squad down": ("Nobody's left standing",
                   [("wyatt", "I should've stayed off the low ground.")]),
}

# The squad wins the hill, and then he turns up.
AMBUSH = [
    ("wyatt", "It's still talking. Light rain in Halifax tomorrow, and a high of six."),
    ("hugo", "Good. Sit down for a minute, both of you. You've earned it."),
    ("radio", "And for the Copper Hill tonight, clear skies and no wind. Hugo, Wyatt and Oliver won't see the morning."),
    ("oliver", "It's never said our names before."),
    ("hugo", "There's somebody coming up the road. Get up, both of you."),
    ("redactor", "You should have let them take the copper."),
]
SAVED = {"radio": "the radio", "map": "Wyatt's map", "journal": "Oliver's journal"}


def redactor():
    return Unit("redactor", "The Redactor", "Unknown", "foe", "redactor", (6, 9), 999, 0, 5, 13,
                (CROSS_OUT,), "up", "redactor", portrait="redactor", climb=3, untouchable=True)


def start_ambush(b):
    b.start_ambush(redactor(), LAST_STAND)


def last_words(b):
    return f"Somebody will find {SAVED[b.saved]} in the grass below the hill." if b.saved else ""
