"""The Copper Hill: the map, the people and what they say."""
from dataclasses import dataclass, field

from .gear import ITEMS
from .party import FACES, first_party, new_party  # noqa: F401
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
         ",": "tall", "m": "mud", "v": "gravel", "x": "crystal", "w": "flowers", "p": "spores", "=": "paving", "!": "vent",
         "n": "snow", "i": "ice", "P": "pine", "A": "aspen", "b": "boulder", "u": "stump", "X": "crystals", "R": "ruin", "l": "logs",
         "T": "tent", "O": "ore", "o": "barrels", "f": "fire",
         "z": "seastone", "W": "marble", "k": "planks", "$": "statue", "Y": "ship", "y": "crane", "8": "star", "9": "royal", "G": "papermill",
         # up in the sky
         "1": "skystone", "2": "goldgrass", "3": "cracked", "4": "bluepave", "5": "sunfloor", "6": "slate", "7": "nestfloor", "0": "liftstone",
         "a": "goldtree", "e": "bluetree", "j": "lamp", "q": "planter", "F": "goldfern", "N": "nest", "V": "totem", "J": "pylon", "E": "anchor"}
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
    all_of_it = "".join(ground)
    under = "dirt" if all_of_it.count("d") > all_of_it.count("g") else "grass"
    return [[Tile(int(h), KINDS[k], under) for h, k in zip(hs, ks)] for hs, ks in zip(heights, ground)]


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
    b.start_ambush(redactor(), LAST_STAND, LAST_SKILLS)


# What they say while it's happening.
RAIN_AT_LAST = ("radio", "And in Halifax, it's started to rain. Goodnight, everybody.")
FIRST_DOWN = {
    "hugo": [("hugo", "It's nothing! I'm fine! Stay in your positions!"),
             ("wyatt", "Hugo! Get up! Get up, man!"),
             ("oliver", "Hugo, look at me. Follow my finger. Hugo!"),
             ("hugo", "Tell Ruth four buns isn't enough. I'll need six.")],
    "wyatt": [("wyatt", "Okay. Ow. That's worse than falling off a mountain, and I've done that."),
              ("oliver", "Don't talk. Let me see. Oh, Wyatt."),
              ("wyatt", "You're doing the face. Is it bad?"),
              ("hugo", "Get up! You have a drink on Friday!"),
              ("wyatt", "Yeah. Tell Joss I'm running late.")],
    "oliver": [("oliver", "Sorry. I'm so sorry. I think I need to sit down."),
               ("hugo", "Stop saying sorry and get up! Oliver! Get up!"),
               ("wyatt", "Hey. Hey, look at me. Tell me what you can see. Describe it for me, like you do."),
               ("oliver", "It's lovely, Dad. You can see the whole valley. There's a man down there with an apple tree.")],
}
SECOND_DOWN = {
    ("hugo", "wyatt"): [("hugo", "Run, you idiot!"), ("wyatt", "Not a chance."), ("hugo", "No. I know. You're a good lad, Wyatt.")],
    ("hugo", "oliver"): [("hugo", "Oliver. Am I still very tall?"), ("oliver", "You're the tallest. I'll put it on the last page."), ("hugo", "Good. That's correct.")],
    ("wyatt", "hugo"): [("wyatt", "Hey, Hugo. The soup was terrible."), ("hugo", "I know! Stay awake, and I'll make you some more!"), ("wyatt", "Oh, no.")],
    ("wyatt", "oliver"): [("wyatt", "Write something nice about me."), ("oliver", "I already have. It's four pages."), ("wyatt", "How many did Hugo get?"), ("oliver", "Three."), ("wyatt", "Ha!")],
    ("oliver", "hugo"): [("oliver", "Hugo, my dad. He hasn't heard the end of it."), ("hugo", "I'll read it to him. I'll read it so loud, he'll hear it from here!"), ("oliver", "He'd like you.")],
    ("oliver", "wyatt"): [("oliver", "Your eyes are fine, by the way. I checked. I always check."), ("wyatt", "No. No, no. Stay here. Don't leave me up here by myself."), ("oliver", "Sorry.")],
}
SAVE_MADE = {
    "wyatt": [("hugo", "MINE!"), ("wyatt", "Hugo!"), ("hugo", "Did you see? I went the right way. I got my hands to it."), ("wyatt", "You saved it. You hear me? You saved it."), ("hugo", "Yes. Yes, yes, yes.")],
    "oliver": [("hugo", "MINE!"), ("oliver", "Hugo, no!"), ("hugo", "Did I get it? I didn't see. Did I get there?"), ("oliver", "You got there. It was brilliant. You saved it, Hugo."), ("hugo", "Write that down.")],
}
ALONE = {
    "hugo": [("hugo", "Okay. Last minute, and it's only me."), ("hugo", "Come on, then! I've waited eight years for this!")],
    "wyatt": [("wyatt", "You could have said hello first. That's all I'm saying."), ("wyatt", "I'm not getting out of this. But somebody's going to know we were here.")],
    "oliver": [("oliver", "I'm sorry, but no. You can't just cross people out."), ("oliver", "Somebody's going to know about them. I'll make sure of it.")],
}
THROWN = {
    "hugo": [("hugo", "Ha! Look how far that went! I always had a good throw!")],
    "wyatt": [("wyatt", "Catch, Joss.")],
    "oliver": [("oliver", "There. You missed one.")],
}
LAST_DOWN = {
    "hugo": [("hugo", "Elin, did you see? I didn't move. I stayed on my line."), RAIN_AT_LAST],
    "wyatt": [("wyatt", "Hey, Dev. Budge up. You won't believe the day I've had."), RAIN_AT_LAST],
    "oliver": [("oliver", "It's gone dark, Dad. I'll tell you the rest in the morning."), RAIN_AT_LAST],
}


def beat(kind, who, others):
    """The lines for a moment in the ambush. Others is who's still up, or who it happened to."""
    if kind == "lost":
        return [("oliver", "I had a prayer for this. I had it a second ago, and it's gone."), ("wyatt", "He's taking things out of our heads!"),
                ("hugo", "Then we use what's left! Stay close, and nobody goes down alone!")]
    if kind == "down":
        return LAST_DOWN.get(who, []) if not others else SECOND_DOWN.get((who, others[0]), []) if len(others) == 1 else FIRST_DOWN.get(who, [])
    if kind == "save":
        return SAVE_MADE.get(others[0], [])
    if kind == "rope":
        return [("wyatt", "I've got you! I'm not letting go of anybody else, you hear me?")]
    if kind == "light":
        return [("oliver", "I've shone lights in people's eyes for eleven years. Hold still, please!")]
    return {"alone": ALONE, "thrown": THROWN}[kind].get(who, [])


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
    tiles = make_tiles(ROAD_HEIGHTS, ROAD_GROUND)
    gang = match([u for u in road_gang() if saved != "map" or u.id != "cutter2"], party)
    squad = line_up(tiles, party, ((6, 7), (7, 9), (5, 8)), gang)
    for u in squad:
        if saved == "radio":
            u.ct = 100
        elif saved == "journal":
            u.dfn += 15
    return Battle(tiles, squad + gang, leader="foreman")


def line_up(tiles, party, spots, others):
    """The first three stand where the fight wants them. Anybody else finds a free tile close by."""
    full, out = {u.pos for u in others} | set(spots), []
    for i, p in enumerate(party):
        at = spots[i] if i < len(spots) else min(
            ((x, y) for y, row in enumerate(tiles) for x, t in enumerate(row) if not t.solid and t.kind != "water" and (x, y) not in full),
            key=lambda q: (min(abs(q[0] - a) + abs(q[1] - b) + 2 * abs(tiles[q[1]][q[0]].h - tiles[b][a].h) for a, b in spots), -q[1], q[0]))
        full.add(at)
        out.append(p.unit(at))
    return out


KEEP_UP = (2.9, .85, .3)           # from level 5 on: health and attack for each level, and the most they get for what you're wearing


def match(foes, party):
    """Enemies keep up with you, so nobody ever gets walked over. They go by your four strongest, and get tougher against a bigger squad.

    Their level shows as one to three below yours, except for whoever's leading them. Early on, they're level with you."""
    more = max(0, len(party) - 3)
    best = sorted((p.level for p in party), reverse=True)[:4]
    level = round(sum(best) / len(best))
    early, late = min(level - 1, 4), max(0, level - 5)
    hp, atk, most = KEEP_UP
    worn = sum(min(2400, sum(ITEMS[i].price for i in p.gear.values())) for p in party) / len(party) / 2400
    best = sum(min(8000, max(0, sum(ITEMS[i].price for i in p.gear.values()) - 2400)) for p in party) / len(party) / 8000
    extra = 1 + (most * worn + .2 * best) * min(1, late / 4)          # the better your gear is, the better theirs is
    for i, u in enumerate(foes):
        below = 0 if i == 0 or level <= 5 else 1 + (i * 2 + level) % 3
        u.level += level - 1 - below
        u.hp = round((u.hp + round(2.5 * early) + hp * late) * extra * (1 + .2 * more))
        u.max_hp = u.hp
        u.atk = round((u.atk + round(.6 * early) + atk * late) * extra * (1 + .08 * more))
        if u.mag:
            u.mag = round((u.mag + round(.6 * early) + atk * late) * extra * (1 + .08 * more))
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
    moments: tuple = ()                 # people talking between turns: (what sets it off, lines)
    betrayal: tuple = ()                # (how many enemies are down, the latest turn, lines, the goal afterwards)

    def turning(self, b):
        """Is it time for somebody to change sides? Gives back what's said, leaving out anybody who's down."""
        if not b.traitor or not (b.beaten or b.turns >= self.betrayal[1] or sum(not u.up for u in b.side("foe")) >= self.betrayal[0]):
            return None
        down = {u.id for u in b.units if not u.up and u.id != b.traitor[0].id}
        return [x for x in self.betrayal[2] if x[0] not in down]

    def moment(self, b, seen):
        """The next thing somebody has to say, if it's time for it. Each one happens once.

        ("turn", 5)            it's turn 5 or later
        ("foes down", 1)       that many enemies are down
        ("hurt", "foreman", .5)  they're on half health or less, and still up
        ("turned", .5)         the same, for somebody who changed sides
        ("with", "yusuf", 2)   they're in this fight, and it's turn 2 or later
        ("copper", 5)          that much copper or less is left"""
        who = {u.id: u for u in b.units}
        for i, ((what, *n), lines) in enumerate(self.moments):
            if i in seen or any(w in who and not who[w].up for w, *_ in lines):
                continue
            if what == "turn" and b.turns >= n[0] or what == "copper" and b.copper <= n[0] \
                    or what == "with" and n[0] in who and b.turns >= n[1] \
                    or what == "foes down" and sum(not u.up for u in b.side("foe")) >= n[0] \
                    or what == "turned" and b.turned and who[b.turned].hp <= who[b.turned].max_hp * n[0] \
                    or what == "hurt" and n[0] in who and who[n[0]].hp <= who[n[0]].max_hp * n[1]:
                return i, lines
        return None


HILL_MOMENTS = (
    (("turn", 5), [("wyatt", "I can see the whole valley from here. I can see Nell's chimney."), ("hugo", "Look at the enemy, Wyatt!"),
                   ("wyatt", "I can do both.")]),
    (("foes down", 2), [("hugo", "Yes, yes, yes! Two left! Keep going!"), ("oliver", "He's enjoying himself."), ("wyatt", "He's having the best day of his life.")]),
    (("copper", 5), [("radio", "And in Hali... some cloud by... gentle wind from the..."), ("oliver", "We're losing it! They've got nearly half the copper!"),
                     ("hugo", "Get them off that mast! Now!")]),
)
ROAD_MOMENTS = (
    (("turn", 6), [("freja", "Tarek, you're bleeding."), ("tarek", "It's a scratch."), ("freja", "You said that about your leg.")]),
    (("hurt", "foreman", .7), [("foreman", "You'd get yourself killed over three bags?"), ("joss", "They're not your bags."),
                               ("foreman", "They don't need them now, do they?")]),
    (("hurt", "foreman", .4), [("foreman", "I didn't touch them! They were gone when we got here. There was a man walking off down the road."),
                               ("joss", "What man?"), ("foreman", "He had a book. That's all I saw. The grass was grey where he'd been walking.")]),
)
FIGHTS = (
    Fight("hill", "The Copper Hill", "Defeat all enemies before they steal the copper", copper_hill, lambda saved: INTRO, tuple(AMBUSH), ENDINGS,
          "Hugo, Wyatt and Oliver are dead", True, HILL_MOMENTS),
    Fight("road", "The Lower Road", "Defeat Rusk", lower_road, road_intro, tuple(ROAD_WON),
          {"squad down": ("Your squad was defeated", [("foreman", "Take what they've got and get moving.")])}, "You won the Lower Road", False, ROAD_MOMENTS),
)
SPEAKERS = {"redactor": "???", "radio": "The radio", "foreman": "Rusk"}
LOOKS_LIKE = {}          # people without a portrait: who -> (art, class). side.py fills this in
