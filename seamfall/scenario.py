"""The Copper Hill: the map, the people and what they say."""
from dataclasses import dataclass, field

from .party import first_party, new_party
from .rules import Battle, Tile, Unit
from .skills import *  # noqa: F403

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
         "t": "tree", "r": "rock", "c": "crate", "B": "barn", "I": "inn", "H": "cottage", "h": "hut", "M": "mill", "S": "store",
         "O": "ore", "o": "barrels", "f": "fire"}
COPPER = 9


def squad(party=None):
    """Whoever you've brought, or the first three as they'd be by then."""
    if not party:
        party = first_party()
        for p in party:
            p.classes[p.job] = [3, 0]
            p.become(p.job)
    return [p.unit(at) for p, at in zip(party, ((5, 9), (7, 9), (4, 9)))]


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


def make_tiles(heights, ground):
    return [[Tile(int(h), KINDS[k]) for h, k in zip(hs, ks)] for hs, ks in zip(heights, ground)]


def copper_hill(saved=None, party=None):
    return Battle(make_tiles(HEIGHTS, GROUND), squad(party) + match(scavengers(), party or first_party()), COPPER)


INTRO = [
    ("wyatt", "There's four of them, and two are already up at the mast pulling the copper out."),
    ("oliver", "If that relay comes down, we lose the broadcast, and I don't know how we'd find it again."),
    ("wyatt", "I told Joss Friday, and it's Thursday. We've got loads of time."),
    ("hugo", "Then we get up that hill before they finish. Stay close to me, and don't stand near a ledge."),
]
ENDINGS = {
    "mast down": ("The copper was stolen",
                  [("oliver", "It's gone quiet. I can't hear anything on any of the channels.")]),
    "squad down": ("Your squad was defeated",
                   [("wyatt", "I should've stayed off the low ground.")]),
}

# The squad wins the hill, and then he turns up.
AMBUSH = [
    ("wyatt", "It's still talking. Light rain in Halifax tomorrow, and a high of six."),
    ("hugo", "Good. Sit down for a minute, both of you. You've earned it."),
    ("oliver", "Give me a minute. I want to write down the view. Dad would love it up here."),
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


# ---- the second fight
ROAD_HEIGHTS = [
    "444433332221",
    "444333332221",
    "443333222211",
    "332222222111",
    "221111111111",
    "000000000000",
    "111111111122",
    "111111112222",
    "111222112233",
    "112222111233",
]
ROAD_GROUND = [
    "tggggdddgggt",
    "ggcggddgggrg",
    "gggggdd#gggg",
    "gg##gddgggtg",
    "rggggdggggcg",
    "~~~~~ss~~~~~",
    "ggggggdggggr",
    "tgggggddggcg",
    "gggtggddgggg",
    "rggggdddggtg",
]


def road_gang():
    return [
        Unit("foreman", "Rusk", "Foreman", "foe", "breaker", (5, 1), 70, 15, 3, 8, (STRIKE, SWING), "down", dfn=5),
        Unit("crossbow", "Crossbow", "Scavenger", "foe", "crossbow", (8, 1), 30, 11, 3, 9, (BOLT, KICK), "down"),
        Unit("cutter1", "Cutter", "Scavenger", "foe", "cutter", (4, 4), 30, 11, 4, 10, (STRIKE,), "down"),
        Unit("cutter2", "Cutter", "Scavenger", "foe", "cutter", (10, 6), 30, 11, 4, 10, (STRIKE,), "left"),
        Unit("thug", "Thug", "Scavenger", "foe", "cutter", (6, 3), 42, 13, 3, 8, (STRIKE, SHOVE), "down"),
    ]


def lower_road(saved=None, party=None):
    """What got thrown off the hill helps whoever finds it."""
    party = party or new_party()
    squad = [p.unit(at) for p, at in zip(party, ((6, 7), (7, 9), (5, 8)))]
    for u in squad:
        if saved == "radio":
            u.ct = 100
        elif saved == "journal":
            u.dfn += 15
    gang = [u for u in road_gang() if saved != "map" or u.id != "cutter2"]
    return Battle(make_tiles(ROAD_HEIGHTS, ROAD_GROUND), squad + match(gang, party), leader="foreman")


def match(foes, party):
    """Enemies keep up with the squad's average level."""
    up = round(sum(p.level for p in party) / len(party)) - 1
    for u in foes:
        u.level += up
        u.hp += round(2.5 * up)
        u.max_hp = u.hp
        u.atk += round(.6 * up)
    return foes


FOUND = {
    "radio": [("joss", "That's their radio. It's still on."),
              ("radio", "On the lower road this morning, expect company.", "Your squad goes first this fight."),],
    "map": [("joss", "It's Wyatt's map. There's a short cut on it I didn't know about. There's the duck. And there's Friday, with a circle round it.",
             "One less enemy this fight."),],
    "journal": [("joss", "It's Oliver's journal. He wrote down how these scavengers fight. The last line says, 'Dad, you'd love it up here.'",
                 "Your squad gets 15% more Defense this fight."),],
    None: [("joss", "Somebody's been fighting here. The grass is all torn up.")],
}


def road_intro(saved):
    return [
        ("freja", "There were three packs by the mast and nobody with them. I don't like that."),
        ("tarek", "There wasn't any blood either. People don't leave their packs behind."),
        *FOUND[saved],
        ("foreman", "That's ours. Everything on this hill is ours. Put it down and walk away."),
        ("joss", "No, I don't think I will."),
        ("freja", "He's the one giving orders. If he goes down, the rest will run."),
    ]


ROAD_WON = [
    ("joss", "They're running. Is everybody all right?"),
    ("freja", "You're bleeding. Sit down."),
    ("tarek", "I looked through the packs. There's a name in each one. Hugo, Wyatt and Oliver."),
    ("joss", "That's them. He owes me a drink."),
    ("freja", "I'm so sorry, Joss."),
    ("tarek", "What were they looking for?"),
    ("joss", "The voice that reads out the weather. They thought it might be a way home."),
    ("freja", "Then we find the voice, and we find out what happened to them."),
]


@dataclass(frozen=True)
class Fight:
    id: str
    name: str
    goal: str
    build: object
    intro: object                       # takes what was saved, gives the lines
    won: tuple                          # what's said afterwards
    lost: dict                          # result -> (title, lines)
    after: str = ""                     # the title once it's over
    ambush: bool = False


FIGHTS = (
    Fight("hill", "The Copper Hill", "Defeat all enemies before they steal the copper", copper_hill, lambda saved: INTRO, tuple(AMBUSH), ENDINGS,
          "Hugo, Wyatt and Oliver are dead", True),
    Fight("road", "The Lower Road", "Defeat Rusk", lower_road, road_intro, tuple(ROAD_WON),
          {"squad down": ("Your squad was defeated", [("foreman", "Take what they've got and get moving.")])}, "You won the Lower Road"),
)
SPEAKERS = {"redactor": "???", "radio": "The radio", "foreman": "Rusk"}
FACES = {"joss": "wanderer"}
