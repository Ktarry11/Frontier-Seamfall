"""The hill country round Lowbridge: its places, its fights and everyone who lives there."""
import random
from dataclasses import dataclass, replace

from .party import CORE, EVERY, HEROES, KNOWN_SECRETS, MOST_RESERVE, dress, first_party, hireling, new_party, tamed
from . import bonds, secrets, settings, shapes
from .bosses import BOSSES, turn_into
from .beasts import BEASTS, EVOLVE, evolves_at, NAMES, SIZES, art_of, family
from .gear import ITEMS, TWO
from .rules import FOG, MAX_SIDE, RAIN, SUMMONS, WIND, Battle, Skill, Tile, Unit
from .terrain import HOMES
from .scenario import FIGHTS as HILL_AND_ROAD
from .scenario import KINDS, Fight, line_up, make_tiles, match
from .skills import (BASH, BRACE, BY_ID, CHALLENGE, CRY, JOBS, MEND, STAFF, STARTERS, BITE, BOLT, CHARGE, DRAG, GORE, KICK, POISON, RUN, SHOVE, SNIPE, STRIKE, SWING, TRIP)

THROWN = Skill("thrown", "Throw Knife", "hit", "foe", "Basic ranged attack.", 1.0, 2, 4, True, look="knife")
ICE = Skill("icebolt", "Ice Bolt", "hit", "foe", "Basic ranged attack.", 1.0, 1, 4, True, magic=True, look="ice")
# ---- who you fight. Never one of Frontier's recruits.
#            name         job          art        hp atk move speed climb skills
FOES = {
    "cutter": ("Cutter", "Scavenger", "cutter", 30, 11, 4, 10, 1, (STRIKE,)),
    "crossbow": ("Crossbow", "Scavenger", "crossbow", 28, 11, 3, 9, 1, (BOLT, KICK)),
    "breaker": ("Breaker", "Scavenger", "breaker", 46, 14, 3, 8, 1, (STRIKE, SHOVE)),
    "bandit": ("Bandit", "Bandit", "bandit", 32, 12, 4, 11, 1, (STRIKE, TRIP)),
    "looter": ("Looter", "Bandit", "looter", 27, 12, 5, 13, 2, (STRIKE, RUN)),
    "lookout": ("Lookout", "Bandit", "lookout", 26, 12, 3, 9, 1, (SNIPE, KICK)),
    # everyday enemies, one for each job. {} is m or f, and the word after the colon dyes their clothes.
    "guard": ("Guard", "Tank", "soldier_{}:red", 40, 11, 3, 8, 1, (STRIKE, BRACE, CHALLENGE, BASH), dict(dfn=20)),
    "axeman": ("Raider", "Melee", "axe_{}", 34, 13, 4, 10, 1, (STRIKE, BY_ID["heavy"], BY_ID["wide"], CRY)),
    "spearman": ("Spearman", "Melee", "spear_{}", 32, 11, 4, 10, 1, (BY_ID["s_thrust"], BY_ID["s_pin"], SHOVE, BY_ID["s_gust"])),
    "cutthroat": ("Cutthroat", "Melee", "thief_{}:grey", 26, 12, 5, 13, 2, (BY_ID["stab"], BY_ID["backstab"], BY_ID["poison"], BY_ID["vanish"])),
    "thrower": ("Knife Thrower", "Ranged", "thief_{}:ochre", 25, 11, 4, 12, 2, (THROWN, BY_ID["sand"], BY_ID["cripple"], BY_ID["volley"])),
    "fire": ("Fire Mage", "Caster", "mage_{}:red", 23, 7, 3, 9, 1, (BY_ID["firebolt"], BY_ID["burn"], BY_ID["blast"], BY_ID["focus"]), dict(mag=11, res=15)),
    "frost": ("Frost Mage", "Caster", "mage_{}", 24, 7, 3, 9, 1, (BY_ID["frost"], ICE, BY_ID["spike"], BY_ID["barrier"]), dict(mag=11, res=15)),
    "hexer": ("Hexer", "Caster", "mage_{}:green", 24, 7, 3, 10, 1, (BY_ID["n_bolt"], BY_ID["n_rot"], BY_ID["n_wither"], BY_ID["n_fear"]), dict(mag=10, res=15)),
    "healer": ("Healer", "Healer", "mage_{}:cream", 26, 9, 4, 10, 1, (STAFF, MEND, BY_ID["cleanse"], BY_ID["circle"]), dict(mag=9, res=10)),
    "cultist": ("Cultist", "Support", "cultist", 28, 9, 4, 10, 1, (BY_ID["n_bolt"], BY_ID["bless"], BY_ID["aegis"], BY_ID["n_drain"]), dict(mag=9, res=10)),
    "goblin": ("Goblin", "Melee", "goblin", 24, 11, 5, 14, 3, (BY_ID["slash"], RUN, BY_ID["sand"], TRIP)),
    "lizard": ("Lizardkin", "Melee", "lizard", 32, 12, 4, 11, 2, (BY_ID["s_thrust"], BY_ID["s_leap"], BY_ID["cripple"], BY_ID["s_pin"]), dict(sure_footed=True)),
    "brute": ("Brute", "Tank", "brute", 50, 14, 3, 7, 1, (STRIKE, SHOVE, SWING, BY_ID["j_crush"]), dict(dfn=5, size=1.08)),
    # up in the sky: the city's own, and the Veyr
    "ringwarden": ("Ring Warden", "Tank", "ringwarden", 42, 11, 3, 8, 1, (STRIKE, BRACE, CHALLENGE, BASH), dict(dfn=22, res=6)),
    "sentinel": ("Sentinel", "Melee", "sentinel", 33, 12, 4, 10, 1, (BY_ID["s_thrust"], BY_ID["s_pin"], SHOVE, BY_ID["s_gust"])),
    "lancer": ("Sky Lancer", "Melee", "lancer", 31, 13, 5, 12, 3, (BY_ID["s_thrust"], BY_ID["s_leap"], BY_ID["wide"], CRY)),
    "bombardier": ("Bombardier", "Ranged", "bombardier", 30, 13, 3, 8, 1, (BOLT, KICK, BY_ID["volley"])),
    "stormcaller": ("Storm Caller", "Caster", "stormcaller", 25, 7, 3, 10, 1, (BY_ID["firebolt"], BY_ID["blast"], BY_ID["barrier"], BY_ID["focus"]), dict(mag=12, res=18)),
    "mender": ("Mender", "Healer", "mender", 27, 9, 4, 10, 1, (STAFF, MEND, BY_ID["cleanse"], BY_ID["circle"]), dict(mag=10, res=12)),
    "ironhound": ("Iron Hound", "Construct", "ironhound", 34, 12, 5, 13, 2, (BITE, DRAG), dict(dfn=12)),
    "colossus": ("Colossus", "Construct", "colossus", 60, 15, 3, 6, 1, (STRIKE, SHOVE, SWING, BY_ID["j_crush"]), dict(dfn=14, size=1.15)),
    "drone": ("Watcher", "Construct", "drone", 24, 11, 5, 13, 9, (BOLT, BY_ID["cripple"]), dict(sure_footed=True, size=.85)),
    "talon": ("Talon", "Melee", "talon", 32, 13, 5, 12, 9, (BY_ID["s_thrust"], BY_ID["s_pin"], BY_ID["s_leap"]), dict(sure_footed=True)),
    "diver": ("Diver", "Melee", "diver", 28, 14, 6, 14, 9, (BY_ID["stab"], RUN, BY_ID["backstab"]), dict(sure_footed=True)),
    "veyrguard": ("Old Talon", "Tank", "veyrguard", 44, 12, 4, 9, 9, (STRIKE, BRACE, CHALLENGE, BY_ID["heavy"]), dict(dfn=16, sure_footed=True)),
    "windbow": ("Wind Archer", "Ranged", "windbow", 27, 12, 5, 11, 9, (SNIPE, BY_ID["volley"], BY_ID["cripple"]), dict(sure_footed=True)),
    "thunderpriest": ("Thunder Priest", "Caster", "thunderpriest", 26, 7, 4, 10, 9, (BY_ID["firebolt"], BY_ID["n_drain"], BY_ID["bless"], MEND), dict(mag=11, res=14, sure_footed=True)),
    "harpy": ("Cloud Harpy", "Wild", "harpy", 26, 12, 6, 14, 9, (BITE, RUN), dict(sure_footed=True)),
    "stormhawk": ("Storm Hawk", "Wild", "stormhawk", 30, 13, 6, 13, 9, (BITE, BOLT), dict(sure_footed=True)),
    "skate": ("Cloud Ray", "Wild", "skate", 34, 11, 5, 9, 9, (BITE, BY_ID["cripple"]), dict(sure_footed=True)),
    "wolf": ("Wolf", "Beast", "wolf", 27, 11, 5, 13, 2, (BITE, DRAG)),
    "boar": ("Boar", "Beast", "boar", 40, 12, 4, 8, 1, (GORE, CHARGE)),
}


def raider(job, n, pos, facing="down"):
    """Somebody with a class of their own, on the other side."""
    j = JOBS[job]
    return Unit(f"{job.lower()}{n}", f"Bandit {job}", job, "foe", f"raider_{'mmfm'[(n + pos[0]) % 4]}", pos, round(j.hp * .7), round(j.atk * .78), j.move, j.speed,
                tuple(s for _, s in j.skills[:3]), facing, climb=j.climb, mag=round(j.mag * .78), dfn=j.dfn // 2, res=j.res // 2, home=HOMES.get(job, ""))


def monster(kind, n, pos, facing="down"):
    """A wild one. They're a bit weaker until they're yours."""
    j = BEASTS[kind]
    return Unit(f"{art_of(kind)}{n}", kind, family(kind), "foe", art_of(kind), pos, round(j.hp * .7), round(j.atk * .78), j.move, j.speed, tuple(s for _, s in j.skills[:2]),
                facing, climb=j.climb, mag=round(j.mag * .78), dfn=j.dfn // 2, res=j.res // 2, trait=j.trait, home=HOMES.get(kind, ""), sure_footed=j.trait == "fly", size=SIZES[kind], portrait=art_of(kind))


def foe(kind, n, pos, facing="down", **change):
    if kind in JOBS:
        return raider(kind, n, pos, facing)
    if kind in BEASTS:
        return monster(kind, n, pos, facing)
    name, job, art, hp, atk, move, speed, climb, skills, *more = FOES[kind]
    art = art.replace("{}", "mmfm"[(n + pos[0]) % 4])
    change = {**(more[0] if more else {}), **change}
    u = Unit(f"{kind}{n}", name, job, "foe", art, pos, hp, atk, move, speed, skills, facing, climb=climb, home=HOMES.get(name) or HOMES.get(kind, ""), size=SIZES.get(name, 1.0), portrait=art if job == "Beast" else "")
    for k, v in change.items():
        setattr(u, k, v)
    u.max_hp = u.hp
    return u


def _pal(kind):
    def make(level):
        u = foe(kind, 0, (0, 0))
        u.level, u.hp, u.atk = level, u.hp + 5 + 3 * (level - 1), u.atk + 1 + level - 1
        u.max_hp = u.hp
        return u
    return make


SUMMONS.update(b_wolf=_pal("wolf"), b_boar=_pal("boar"), b_hawk=_pal("Hawk"), b_bear=_pal("Bear"))


def _build(heights, ground, spots, foes, weather=None, leader=None):
    def build(saved=None, party=None):
        party = party or first_party()
        tiles = make_tiles(heights, ground)
        gang = match([foe(k, i, at, **c) for i, (k, at, c) in enumerate(foes)], party)
        return Battle(tiles, line_up(tiles, party, spots, gang) + gang,
                      leader=leader, weather=weather)
    return build


LOST = {"squad down": ("Your squad was defeated", [])}

FORD = _build(
    ["222211111111", "222111111111", "221111111111", "111111111111", "000000000000",
     "000000000000", "111111111111", "111111112221", "111111122221", "111111122221"],
    ["tgggggddgggt", "ggrgggddgggg", "gggggddogggg", "ggggddgggrgg", "~~~~ss~~~~~~",
     "~~~~ss~~~~~~", "gggggddggggg", "rggggddgggtg", "gggggddggggg", "tgggddggggrg"],
    ((5, 8), (8, 8), (4, 9)),
    (("cutter", (6, 2), dict(hp=24, atk=9)), ("cutter", (4, 3), dict(hp=24, atk=9)), ("crossbow", (8, 2), dict(hp=22, atk=9))))
ORCHARD = _build(
    ["222222222222", "222222222222", "222222222222", "111111111111", "111111111111",
     "111111111111", "111111111111", "111100001111", "111100001111", "111111111111"],
    ["gggBgggggggg", "gggggggggggg", "gtggtggtggtg", "gggggggggggg", "gtggtggtggtg",
     "gggggggggggg", "ggrggggggtgg", "gggg~~~~gggg", "gggg~~~~gggg", "cggggggggggt"],
    ((3, 8), (8, 8), (2, 9)),
    (("boar", (5, 1), {}), ("boar", (8, 3), {}), ("boar", (2, 3), {}), ("boar", (9, 4), {})))
PINES = _build(
    ["433332222333", "433322222233", "333322222233", "322221112222", "222211111222",
     "221111111122", "111111111112", "111100011111", "111100011111", "111111111111"],
    ["ttgtgggttgtt", "tggggtggggtt", "gggtgggggtgg", "tgggggdggggt", "ggtgggdgtggg",
     "gggggddggggt", "tggtgdgggtgg", "gggg~~~ggggg", "tggg~~~ggtgg", "ggggggggggrg"],
    ((5, 9), (8, 8), (4, 9)),
    (("wolf", (4, 2), {}), ("wolf", (7, 2), {}), ("wolf", (1, 4), {}), ("wolf", (9, 4), {})), RAIN)
QUARRY = _build(
    ["555444333322", "554443333222", "544333322222", "433332222111", "333222221111",
     "222222111111", "222111111000", "211111100000", "111111100000", "111111110000"],
    ["rddddddrdddd", "ddddddddddrd", "dddrddddOddd", "ddddddddddcd", "dddrdddddddd",
     "rddddddOdddd", "ddcdddddddrd", "dddddddddddd", "ddddrddddddg", "gdddddddddgg"],
    ((5, 8), (3, 9), (6, 9)),
    (("breaker", (6, 3), dict(name="Corrin", job="Gang Leader", hp=52, skills=(STRIKE, SWING, SHOVE))), ("lookout", (1, 2), {}),
     ("bandit", (4, 5), {}), ("looter", (9, 4), {})), WIND, "breaker0")

# ---- random groups: somebody in front, somebody further back, and now and then somebody helping
FRONT = ("cutter", "bandit", "breaker", "looter", "guard", "axeman", "spearman", "cutthroat")
BACK = ("crossbow", "lookout", "thrower", "fire", "frost", "hexer")
HELP = ("healer", "healer", "cultist")
LOCAL = {"ford": ("lizard",), "pines": ("goblin",), "quarry": ("brute", "goblin"), "road": ("brute", "lizard")}       # people only seen there
CLASSES = {"front": ("Knight", "Wanderer", "Assassin", "Monk"), "back": ("Mage", "Engineer", "Ranger"), "help": ("Cleric",)}
CLASSES_2 = {"front": ("Oathbearer", "Veildancer", "Juggernaut", "Beastmaster", "Skylancer"), "back": ("Tidecaller", "Necromancer", "Hourwright"), "help": ("Cleric",)}

# who turns up somewhere that isn't anything like home: look or region -> front, back and help
ABROAD = {"sky": {"front": ("ringwarden", "sentinel", "lancer", "ironhound"), "back": ("bombardier", "stormcaller", "drone"), "help": ("mender",)},
          "veyr": {"front": ("talon", "diver", "veyrguard"), "back": ("windbow", "thunderpriest"), "help": ("thunderpriest",)}}
CLASSES_3 = {"front": ("Legionnaire", "Falseface", "Sky Corsair", "Warsaint", "Thornwarden"), "back": ("Tideweaver", "Void Sage"), "help": ("Oracle",)}


def group(r, p, n, part, level):
    """Who turns up. Gives back (who, front, back or help) for each."""
    away = ABROAD.get(p.look) or ABROAD.get(p.region)
    beasts = [k for k in p.foes if k in ("wolf", "boar")] + ([k for k, at in p.wild if at <= level] if part else [])
    out = []
    for i in range(n):
        row = ("front", "back", "front", "help", "back", "front")[i]
        if row == "help" and r.random() < .35:
            row = "front"
        if p.look == "orchard" and not part or beasts and row == "front" and r.random() < (.55 if part else .7):
            kind = r.choice(beasts)
            old = {"wolf": "Wolf", "boar": "Boar"}.get(kind, kind)
            while old in EVOLVE and level >= evolves_at(old) + 2 and r.random() < .4:
                kind = old = EVOLVE[old]
            out.append((kind, "front"))
        elif away:
            out.append((r.choice(away[row]), row))
        elif part and r.random() < .3:
            out.append((r.choice((CLASSES_3 if level >= 18 and r.random() < .5 else CLASSES_2 if level >= 9 and r.random() < .6 else CLASSES)[row]), row))
        else:
            out.append((r.choice({"front": FRONT + LOCAL.get(p.id, ()) * 3, "back": BACK, "help": HELP}[row]), row))
    return out


# ---- what they say
FORD_TALK = [
    ("radio", "And in Halifax today, sunshine until four o'clock, then a little cloud. A nice day for the park."),
    ("wyatt", "Sunshine until four. Good for them."),
    ("oliver", "Eight years since we woke up in this world, and that's still the only thing that's ever reached us from Earth. Somebody reading the weather."),
    ("hugo", "And it's today's weather. So Earth is still there, and something is connected to it."),
    ("oliver", "Have either of you ever been to Halifax?"),
    ("hugo", "No."),
    ("wyatt", "Me neither. I've listened to that guy every day, and I've never seen the place. I worry about their gardens."),
    ("oliver", "Sorry, is somebody shouting?"),
    ("hugo", "There, across the river! They're robbing that man's cart. Wyatt, take the high ground. Oliver, stay behind me. Come on!"),
    ("wyatt", "He does know we're not a football team?"),
    ("oliver", "I don't think he does, no."),
]
FORD_WON = (
    ("abel", "You didn't have to do that. Three against three, for a cart of apples. What do I owe you?"),
    ("hugo", "Nothing!"),
    ("wyatt", "He means lunch."),
    ("hugo", "Yes, yes. Lunch is also good."),
    ("oliver", "Sorry, can I ask you something? You're squinting. Can you see my hand?"),
    ("abel", "I can see there's a hand."),
    ("oliver", "You need glasses. I used to make them, back on Earth. Give me a few days."),
    ("abel", "You're Earth people? I've only met two before. What are glasses?"),
    ("oliver", "Oh, you're going to love them."),
    ("abel", "Go to the inn at Lowbridge. Tell Nell I sent you, and she'll feed you until you can't stand up."),
    ("wyatt", "I love this man."),
)
ORCHARD_TALK = [
    ("abel", "There's four of them. They come for the fallen apples, and they've started on the fences."),
    ("wyatt", "Those are some big pigs."),
    ("hugo", "I've had bigger strikers run at me. Everybody stay on your feet!"),
]
ORCHARD_WON = (
    ("abel", "That's the best night's sleep I'll have had in a month. Thank you, all of you."),
    ("oliver", "I finished these, by the way. Put them on. They go over your ears."),
    ("abel", "There's leaves."),
    ("oliver", "There are, yes."),
    ("abel", "On the trees. I can see every one. I planted those trees with my wife, and I've not seen a leaf on them in six years."),
    ("oliver", "Come and find me in a month and I'll check them again. You might need them stronger."),
    ("wyatt", "Hugo, are you crying?"),
    ("hugo", "It's the wind."),
    ("wyatt", "There isn't any wind."),
)
PINES_TALK = [
    ("wyatt", "Left path, like Joss said. The right one goes into the bog."),
    ("oliver", "The radio says it's dry in Halifax."),
    ("wyatt", "Well, I'm happy for them, Oliver. I'm soaked."),
    ("hugo", "Quiet, both of you. There's something in the trees, and there's more than one."),
]
CAMPFIRE = [
    ("wyatt", "What's in the soup?"),
    ("hugo", "An onion."),
    ("wyatt", "And?"),
    ("hugo", "It's a big onion."),
    ("wyatt", "Oliver, what do you write in that thing every night? Is it about the soup?"),
    ("oliver", "It's for my dad. He went blind when I was fifteen, so I used to describe things for him. I've never really stopped."),
    ("oliver", "I've got eight years of it now. Tonight he gets the pines, and the rain, and you two arguing about an onion."),
    ("wyatt", "Why'd you start it? You could've just remembered it all."),
    ("oliver", "I didn't think that this was real, at the beginning. I thought I was ill, and I'd made you all up. I took a man's bread off him, on the second day. He was old, and I just took it. It didn't seem to matter."),
    ("hugo", "You? You say sorry to trees."),
    ("oliver", "His granddaughter was behind the door. She didn't cry, or shout at me. She only looked. And I thought, I couldn't have made that up."),
    ("oliver", "So I went back, and I asked them their names, and I wrote them down. I write down everybody's. Then I can't forget that they're people."),
    ("hugo", "Am I in it?"),
    ("oliver", "You're on page one. I said you were very tall and you shout."),
    ("hugo", "Good. That's correct."),
    ("wyatt", "What did you put for Joss?"),
    ("oliver", "'Joss, from Lowbridge. Somebody from Earth did something to him, and he still told us the way. He laughed at the duck.'"),
    ("wyatt", "I'm definitely getting him that drink."),
    ("wyatt", "So what's the first thing you do, if we get home?"),
    ("oliver", "I read it to him. All of it. He'll fall asleep by page ten, and I'll keep going anyway. What about you?"),
    ("wyatt", "I'm going to Halifax. I want to stand in that park and shake that guy's hand."),
    ("oliver", "Not home first?"),
    ("wyatt", "I used to climb with a guy called Dev. Twenty years, on the same rope. When I got here, the rope was cut, and he wasn't on it."),
    ("wyatt", "So, Halifax. What about you, Hugo?"),
    ("hugo", "I was in goal when it happened. Last minute, and a penalty. I went the right way, and I had my fingers on the ball."),
    ("hugo", "My sister Elin was watching behind the goal. She's a better player than me. She shouted, 'Stay on your line!'"),
    ("hugo", "Then I was here. Eight years, and I don't know if I saved it."),
    ("oliver", "Oh, Hugo."),
    ("wyatt", "You saved it."),
    ("hugo", "You don't know that."),
    ("wyatt", "I watched you jump in front of four wolves today. You saved it."),
    ("hugo", "Have some more soup."),
]
QUARRY_TALK = [
    ("wyatt", "Would you look at that wall. Dev would've been halfway up it by now."),
    ("oliver", "What was he like?"),
    ("wyatt", "Loud. He talked the whole way up, every time. I'd give anything to tell him to shut up again."),
    ("breaker0", "This quarry's taken. Leave your packs and go back the way you came."),
    ("hugo", "We're having a nice conversation! You will wait!"),
]
QUARRY_WON = (
    ("oliver", "There's a purse on this one. That's a lot of money for stealing copper."),
    ("wyatt", "There's a note too. Somebody pays them for every mast they pull down. No name on it."),
    ("hugo", "Who pays to stop a weather report?"),
    ("oliver", "Half of the note's been crossed out. In very black ink."),
    ("wyatt", "I'm going to need ten minutes. I want to climb that wall."),
    ("hugo", "Why?"),
    ("wyatt", "Nobody's done it, so I get to name it. I'm putting it on the map. Dev's Wall."),
)

# ---- what they say between turns
FORD_MOMENTS = (
    (("turn", 4), [("hugo", "Wyatt! Talk to me! Where are they?"), ("wyatt", "Behind the barrels. You could also just look."),
                   ("hugo", "Good communication! Yes!")]),
    (("foes down", 1), [("oliver", "Sorry!"), ("wyatt", "Did you just say sorry to him?"), ("oliver", "He looked so surprised.")]),
)
ORCHARD_MOMENTS = (
    (("turn", 5), [("abel", "Mind the trees!"), ("hugo", "We are minding the trees!"), ("abel", "You're standing on a small one!"), ("hugo", "Sorry!")]),
    (("foes down", 2), [("wyatt", "That one's stopped to eat an apple. In the middle of a fight."), ("oliver", "Good for him, honestly.")]),
)
PINES_MOMENTS = (
    (("turn", 5), [("oliver", "They're going round us. They want whoever's on their own."), ("hugo", "Then nobody's on their own! Everybody to me!")]),
    (("foes down", 2), [("wyatt", "I had a dog once. Smaller than this. Nicer."), ("oliver", "What was it called?"), ("wyatt", "Belay. He never listened either.")]),
)
QUARRY_MOMENTS = (
    (("turn", 5), [("breaker0", "Do you know what he pays for one mast? You could go home and never work again."),
                   ("hugo", "We can't go home. That's the whole problem.")]),
    (("hurt", "breaker0", .5), [("breaker0", "It's a radio! He said nobody would care!"), ("oliver", "Who said? Who's paying you?"),
                                ("breaker0", "I never saw his face. He wrote my name down in a book, and he asked me how to spell it.")]),
)

# ---- Lowbridge. (who, the first talk, what they say after that)
ARRIVE = [
    ("nell", "Abel's been in. He says you three eat free tonight, so sit down before I give it to somebody else."),
    ("wyatt", "I love this town."),
    ("nell", "You've been here one minute."),
    ("wyatt", "It's been a great minute."),
    ("nell", "Is it true that on Earth the soup comes in a metal tin?"),
    ("hugo", "Yes. It's not as good as it sounds."),
]
TOWN = {
    0: {
        "nell": ([
            ("nell", "You want work? Abel's got boars in his orchard. He's too proud to ask you himself."),
            ("hugo", "We'll go. How much is the soup?"),
            ("nell", "I told you, it's free."),
            ("hugo", "No, I mean how much is in it. I'd like to learn."),
            ("nell", "Oh, love. Come round the back and I'll show you."),
        ], [("nell", "I'll keep three bowls warm. I don't care how late you are.")]),
        "ruth": ([
            ("ruth", "You're Hugo. Nell says you've asked every baker between here and the coast for cinnamon buns."),
            ("hugo", "My mother made them. Nobody here knows what I mean."),
            ("ruth", "I came over from Earth the same day you did, love. I'm from Leeds. Try this one."),
            ("hugo", "It's wrong."),
            ("ruth", "Oh."),
            ("hugo", "It's very, very good. Can I have four?"),
            ("ruth", "Tell me what's missing, and I'll get it right by the time you're back."),
            ("hugo", "More butter. And the little sugar on top, like snow."),
        ], [("ruth", "More butter, and sugar on top like snow. I've got it written down.")]),
        "joss": ([
            ("joss", "You're the three with the radio. That seat's taken."),
            ("oliver", "Sorry. Who by?"),
            ("joss", "Nobody. I just don't sit with people from Earth."),
            ("hugo", "That's fair! We're very loud!"),
            ("wyatt", "Did somebody do something?"),
            ("joss", "Yes."),
            ("oliver", "Then I'm sorry. You don't have to tell us."),
            ("joss", "What's a Halifax? I can hear that thing through the wall."),
            ("wyatt", "It's a city on Earth. We've never been. We hear its weather every day, and we don't know how."),
            ("joss", "So if you find where it's coming from, you might find the way back. For all of you."),
            ("hugo", "Yes! It gets stronger when we go north. So there's a mast, and after that there's another one."),
            ("joss", "Then I'll tell you where it is. It's on the Copper Hill, past the pines. Take the left path. The right one goes into a bog."),
            ("wyatt", "Left path. Hang on, I'm putting it on my map."),
            ("joss", "Is that a duck?"),
            ("wyatt", "That's the bog."),
            ("joss", "Why's it a duck?"),
            ("oliver", "You're smiling. He's smiling, Wyatt."),
            ("joss", "And if you get to the end of it, and there's no way home?"),
            ("wyatt", "Then I'd still like to say hi to the guy. He's been good company."),
            ("wyatt", "Listen, I owe you a drink for this, and I'm out of money."),
            ("joss", "I don't drink with people from Earth."),
            ("wyatt", "Sure. Friday, then?"),
            ("joss", "One drink. On Friday. I'll be right here."),
            ("wyatt", "Friday. I'll put it on the map."),
        ], [("joss", "Left path through the pines. And it's one drink.")]),
    },
    1: {
        "nell": ([
            ("nell", "I've still got their bowls out. I know. I'll put them away tomorrow."),
            ("joss", "Leave them, Nell. Nobody minds."),
        ], [("nell", "Eat something before you go. All three of you.")]),
        "ruth": ([
            ("ruth", "Joss! Tell Hugo I got it right. More butter, and the sugar on top like snow."),
            ("joss", "Ruth."),
            ("ruth", "I made him a dozen. What is it? What's wrong?"),
        ], [("ruth", "Take the buns. Please. I can't look at them.")]),
        "abel": ([
            ("abel", "Oliver said to come back in a month, so he could check my glasses."),
            ("freja", "I could have a look at them for you."),
            ("abel", "That's kind. They're fine, though. They're perfect. I can see everything."),
        ], [("abel", "I can see every leaf on those trees.")]),
        "maud": ([
            ("maud", "You're going north? Would you look out for somebody? He's called Edwin. He's tall, and he's got a red hat. I knitted it, so it's a bit big."),
            ("joss", "When did he go?"),
            ("maud", "In October, to sell the wool. It's three weeks there and back. He's always been slow. He stops and talks to everybody."),
            ("tarek", "We'll look."),
            ("maud", "He'll be so embarrassed that I asked you."),
        ], [("maud", "It's a very bright red. You'd see it from a long way off.")]),
    },
}
FRIDAY = [
    ("nell", "It's Friday, love. It's nearly closing time."),
    ("joss", "They said Friday."),
    ("nell", "I kept their supper warm."),
    ("joss", "I told them which way to go, Nell. I'm going up there to look."),
    ("tarek", "Not on your own. I'm Tarek, and this is Freja. We heard you from over there."),
    ("joss", "You're from Earth."),
    ("freja", "Yes. Is that a problem?"),
    ("nell", "Joss, love. They're offering."),
    ("joss", "You two walk in front, then."),
    ("tarek", "I usually do."),
    ("freja", "He can take a hit and I can patch you up. We'll go at first light."),
]


# ---- places
@dataclass(frozen=True)
class Place:
    id: str
    name: str
    pos: tuple                  # on the world map
    text: str
    kind: str = "wild"
    fight: Fight = None
    foes: tuple = ()            # who turns up in random fights
    weather: str = None         # what the weather's like there, some of the time
    look: str = "hills"
    hidden: bool = False        # somewhere you have to find
    reward: tuple = (0, ())     # gold and items, the first time
    wild: tuple = ()            # monsters from Chapter 1 on: (kind, your level when they turn up)
    region: str = "low"         # which map it's on


FIGHTS = (
    Fight("ford", "The Ford", "Defeat all enemies", FORD, lambda saved: FORD_TALK, FORD_WON, LOST, "You won the Ford", False, FORD_MOMENTS),
    Fight("orchard", "Abel's Orchard", "Defeat all enemies", ORCHARD, lambda saved: ORCHARD_TALK, ORCHARD_WON, LOST, "You won Abel's Orchard", False, ORCHARD_MOMENTS),
    Fight("pines", "The Pines", "Defeat all enemies", PINES, lambda saved: PINES_TALK, (), LOST, "You won the Pines", False, PINES_MOMENTS),
    Fight("quarry", "The Old Quarry", "Defeat Corrin", QUARRY, lambda saved: QUARRY_TALK, QUARRY_WON, LOST, "You won the Old Quarry", False, QUARRY_MOMENTS),
)
ALL = HILL_AND_ROAD + FIGHTS
_F = {f.id: f for f in ALL}
GANG, GANG2 = ("cutter", "crossbow", "breaker", "cutter"), ("bandit", "looter", "lookout", "bandit")
PLACES = {p.id: p for p in (
    Place("ford", "The Ford", (170, 440), "A shallow crossing on the Lowbridge road.", fight=_F["ford"], foes=GANG, weather=RAIN, look="river", wild=(("Spider", 1), ("Zombie", 4), ("Snapper", 5), ("Bog Drake", 7))),
    Place("town", "Lowbridge", (400, 486), "An inn, a bakery and a few houses.", "town"),
    Place("orchard", "Abel's Orchard", (640, 566), "Boars are breaking Abel's fences. Optional.", fight=_F["orchard"], foes=("boar", "wolf", "boar"), look="orchard", wild=(("Hawk", 1), ("Snapper", 3), ("Spider", 4), ("Nightbloom", 5), ("Bear", 6), ("Young Gold Dragon", 12))),
    Place("pines", "The Pines", (560, 340), "The path to the Copper Hill goes through here.", fight=_F["pines"], foes=("wolf", "wolf", "bandit", "looter"), weather=RAIN, look="pines", wild=(("Bear", 1), ("Spider", 1), ("Bramble", 2), ("Toadstool", 3), ("Spinewolf", 5), ("Ghoul", 7), ("Treant", 8))),
    Place("quarry", "The Old Quarry", (842, 308), "Bandits are camping here. Optional.", fight=_F["quarry"], foes=GANG2, weather=WIND, look="quarry", wild=(("Scorpion", 1), ("Hawk", 3), ("Gargoyle", 6), ("Drake", 8), ("Young Red Dragon", 12))),
    Place("hill", "The Copper Hill", (380, 196), "The radio mast is at the top.", fight=_F["hill"], foes=GANG, weather=FOG, look="hills", wild=(("Hawk", 1), ("Skeleton", 1), ("Ghoul", 4), ("Wraith", 6))),
    Place("road", "The Lower Road", (176, 262), "The way down from the Copper Hill.", fight=_F["road"], foes=GANG + GANG2, weather=FOG, look="road", wild=(("Scorpion", 2), ("Skeleton", 3), ("Minotaur", 5), ("Drake", 10), ("Young Royal Dragon", 14))),
)}
ROADS = {                       # where the road bends on the way
    ("ford", "town"): ((270, 474),),
    ("town", "orchard"): ((520, 556),),
    ("town", "pines"): ((492, 430),),
    ("pines", "hill"): ((500, 250),),
    ("pines", "quarry"): ((700, 350),),
    ("hill", "road"): ((262, 204),),
}

# each map: (name, picture)
def picture(st, region):
    """The sea's only made of stone until it isn't, and the city gets smaller."""
    if region == "sky":
        return chapter5.map_now(st)
    return "livesea" if region == "sea" and "thaw" in st.done else REGIONS[region][1]


WET = {"saltstair": "A harbour with a tide again. The boats won't keep still.", "toll": "There used to be a rope across here. It floated off.", "knots": "Somebody tied a rope from rock to rock. It's under the water now.",
       "whale": "It swam here once. Now it's got a front door, and a wet step.", "boats": "Thirty boats on ropes, with the tide under them. Something's nesting in them.", "pearl": "It was a reef, then it was a hole. Now it's a reef again.", "reef": "You can see down through the water. There are lights."}


def about(st, place):
    """What the map says about somewhere, which changes once the sea's back."""
    p = PLACES[place]
    if p.region == "sky":
        return chapter5.about(st, p)
    return WET.get(place, p.text) if picture(st, p.region) == "livesea" else p.text


def region_name(st, region):
    return "The Saltstair Sea" if picture(st, region) == "livesea" else REGIONS[region][0]


REGIONS = {"low": ("Lowbridge Hills", "lowbridge"), "high": ("The High Country", "highcountry"), "sea": ("The Petrified Sea", "stonesea"), "grey": ("The Colourless Country", "greycountry"), "sky": ("Caelora", "sky")}
# from one map to the next: where the road leaves it, and which way that is
EXITS = {("low", "high"): ((652, 96), (0, -1)), ("high", "low"): ((640, 676), (0, 1)), ("high", "sea"): ((1206, 96), (1, 0)), ("sea", "high"): ((66, 130), (-1, 0)),
         ("low", "grey"): ((66, 300), (-1, 0)), ("grey", "low"): ((1214, 330), (1, 0)),
         ("low", "sky"): ((240, 74), (0, -1)), ("sky", "low"): ((112, 690), (0, 1))}
AFLOAT = set()                      # places you sail between
TOWNS = ("town", "halfway", "press", "newhalifax", "saltstair", "coral", "wrecks", "whitecity", "saffron", "barges", "attic", "ninth", "aurelion", "eyrie", "memory")         # with a shop, and people to hire
GOODS = {}                          # town -> things nobody else sells
AFTER = {}                          # place -> what changes the first time you win there
CHANGES = {}                        # fight -> what earlier choices do to it


def road(a, b):
    """Points along the road from one place to the next, a few pixels apart."""
    back = (a, b) not in ROADS
    first, last = (b, a) if back else (a, b)
    pts = [PLACES[first].pos, *ROADS[first, last], PLACES[last].pos]
    if PLACES[a].region != PLACES[b].region:            # off one map and onto the other. The gap is where the map changes
        go, come = (EXITS[r][0] for r in ((PLACES[a].region, PLACES[b].region), (PLACES[b].region, PLACES[a].region)))
        line = lambda p, q: [(p[0] + (q[0] - p[0]) * i / 20, p[1] + (q[1] - p[1]) * i / 20) for i in range(1, 21)]
        return [*line(PLACES[a].pos, go), None, *line(come, PLACES[b].pos)]
    pts, out = [pts[0], *pts, pts[-1]], []
    for p, q, r, s in zip(pts, pts[1:], pts[2:], pts[3:]):
        for i in range(1, 41):
            t = i / 40
            out.append(tuple(.5 * (2 * q[k] + (r[k] - p[k]) * t + (2 * p[k] - 5 * q[k] + 4 * r[k] - s[k]) * t * t
                                   + (3 * q[k] - p[k] - 3 * r[k] + s[k]) * t ** 3) for k in (0, 1)))
    return [*out[::-1][1:], PLACES[b].pos] if back else out


def next_to(place):
    return [b if a == place else a for a, b in ROADS if place in (a, b)]


# ---- random fights
LOOKS = {               # ground, height, chance of each solid thing, patches of other ground, what the path's made of
    "river": ("g", 2, {"A": .05, "b": .03, "u": .01}, ("m", "m", ",", ",", "w"), "d"),
    "orchard": ("g", 1, {"t": .08, "A": .05, "c": .01}, ("w", "w", ",", ",", "m"), "d"),
    "pines": ("g", 3, {"P": .12, "t": .03, "u": .02, "l": .02}, (",", ",", "p", "p", "m", "w"), "d"),
    "quarry": ("d", 5, {"b": .05, "r": .03, "O": .02, "X": .02}, ("v", "v", "v", "x", "x", "!", "!"), "d"),
    "hills": ("g", 5, {"b": .05, "A": .04, "r": .02}, ("v", "v", ",", "=", "p", "w"), "d"),
    "marsh": ("g", 2, {"A": .03, "u": .05, "R": .012}, ("m", "m", "~", "~", "p", "p", ","), "d"),
    "cave": ("d", 5, {"X": .06, "b": .05, "O": .012}, ("x", "x", "x", "v", "v", "!", "!", "!"), "d"),
    "graves": ("g", 2, {"R": .02, "b": .02, "u": .04}, ("p", "p", "p", "=", "=", "m", ","), "="),
    "snow": ("n", 5, {"P": .07, "b": .05, "u": .01}, ("i", "i", "i", "v", "x"), "d"),
    "lake": ("n", 2, {"b": .025, "P": .03, "u": .01}, ("i",) * 11, "i"),
    "street": ("n", 2, {"R": .02, "P": .03, "c": .01}, ("=", "=", "=", "=", "i", "v"), "="),
    "spring": ("n", 3, {"b": .05, "P": .05}, ("!", "!", "!", "w", "w", "m", "m"), "d"),
    "garden": ("g", 3, {"t": .05, "A": .05, "X": .02}, ("w", "w", "w", "p", ",", ",", "m"), "d"),
    "road": ("g", 3, {"R": .015, "b": .03, "P": .04, "t": .02}, ("=", "=", ",", "p", "m", "x"), "="),
    "grey": ("g", 4, {"t": .05, "b": .03, "u": .02, "R": .008}, (",", ",", "p", "w", "v"), "d"),
    "yard": ("g", 1, {"H": .007, "h": .006, "o": .03, "c": .025, "t": .025}, ("=", "=", "d", "d", "w"), "="),
    "moor": ("g", 3, {"b": .05, "u": .03, "R": .012}, ("m", "m", "~", ",", ",", "v", "w"), "d"),
    "village": ("g", 2, {"A": .03, "c": .025, "o": .015, "l": .01}, ("=", "=", "d", "w"), "="),
    "dye": ("g", 3, {"A": .07, "t": .04, "o": .015}, ("w",) * 7 + (",",), "d"),
    "sea": ("z", 4, {"b": .04, "X": .015, "c": .008}, ("x", "v", "v", "~"), "z"),
    "shore": ("v", 3, {"b": .04, "c": .02, "o": .012}, ("z", "z", "d", "="), "d"),
    "whale": ("z", 4, {"b": .06, "X": .03}, ("v", "v", "p", "x", "x", "!"), "v"),
    "coral": ("z", 6, {"X": .06, "b": .04}, ("x", "x", "x", "w", "~"), "v"),
    "thaw": ("z", 3, {"b": .03, "c": .015}, ("~",) * 9, "z"),
    "city": ("W", 3, {"$": .02, "R": .02, "A": .02}, ("=", "=", "w", "w", ","), "="),
    "library": ("W", 2, {"c": .035, "o": .01, "$": .015}, ("=", "=", "x"), "="),
    "tombs": ("=", 4, {"$": .02, "b": .03, "R": .025}, ("W", "W", "p", "x"), "W"),
    "skyring": ("3", 2, {"J": .012, "o": .03, "c": .03, "j": .015}, ("1", "2", "2", "v"), "5"),
    "skycity": ("1", 3, {"$": .012, "j": .022, "q": .025, "a": .02}, ("4", "4", "5", "2", "w"), "5"),
    "skygarden": ("2", 3, {"a": .055, "F": .04, "e": .015, "q": .01}, ("w", "w", "w", ",", "~"), "5"),
    "skyrock": ("6", 5, {"b": .045, "X": .04, "J": .008}, ("0", "0", "0", "x", "v"), "3"),
    "veyr": ("6", 6, {"b": .05, "N": .012, "V": .012}, ("7", "7", "7", "v"), "7"),
    "skydeep": ("4", 4, {"E": .02, "X": .035, "J": .01}, ("0", "0", "0", "3"), "3"),
    "skylib": ("4", 2, {"c": .035, "j": .025, "o": .01}, ("1", "1", "1", "x"), "5"),
}

# one big thing to fight around: always the same one in some places, and now and then something from Earth, or older
LANDMARK = {"house": ("walter",), "steps": ("lodge",), "paper": ("papermill",), "tents": ("tent",), "bridge": ("bridge",), "chapel": ("chapel",), "sheds": ("papermill", "barn"), "night": ("tent",),
            "letters": ("store",), "street": ("bus", "phonebox"), "gate": ("lodge",), "school": ("cottage",), "busstop": ("bus",), "sled": ("crate",)}
FOUND = {"hills": ("phonebox", "skull", "stones"), "road": ("bus", "phonebox"), "river": ("bus", "stones"), "orchard": ("phonebox",), "pines": ("stones", "skull", "bus"), "snow": ("skull", "towerdown", "bus"),
         "marsh": ("stones", "skull"), "cave": ("skull",), "graves": ("stones",), "quarry": ("skull", "towerdown"),
         "sea": ("ship", "skull", "bus", "phonebox"), "shore": ("ship", "crane"), "coral": ("ship", "skull"), "city": ("statue", "chapel"), "tombs": ("stones", "statue"), "thaw": ("ship",)}


SKIES = {}                          # place -> day, dusk or night, if it matters


def above(place):
    """What's behind the map. Down on the ground it's always been stars."""
    return SKIES.get(place, "day") if place in PLACES and PLACES[place].region == "sky" else ""


def put_landmark(tiles, place, look, seed, taken):
    """Somewhere near the middle with room to walk all the way round it."""
    r = random.Random(f"landmark {place} {seed}")
    some = LANDMARK.get(place) or ((r.choice(FOUND[look]),) if look in FOUND and r.random() < .4 else ())
    w, d = len(tiles[0]), len(tiles)

    def clear(x, y):
        near = [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
        return all(q not in taken and not tiles[q[1]][q[0]].solid for q in near) and tiles[y][x].kind not in ("water", "vent")
    for kind in some:
        spots = [(abs(x - w / 2) + abs(y - d * .4) + r.random() * 3, x, y) for y in range(1, d - 1) for x in range(1, w - 1) if clear(x, y)]
        if spots:
            _, x, y = min(spots)
            tiles[y][x].under, tiles[y][x].kind = tiles[y][x].kind, kind


def _decks(r, w, d):
    """Two ships side by side, with boards across the gap. Fall in and there's one place to climb out."""
    gap, out = d // 2 - 1, []
    ways = (r.randrange(2, 5), r.randrange(w - 6, w - 3))
    for y in range(d):
        row = []
        for x in range(w):
            h, kind = 2, "planks"
            if y == gap:
                h, kind = (2, "planks") if any(x in (a, a + 1) for a in ways) else (1 if x in (w // 2, w // 2 - 1) else 0, "seastone")
            elif x >= w - 3 and y < gap or x < 3 and y > gap:
                h = 4 if x in (0, w - 1) else 3 if x in (1, w - 2) else 2          # up to where the captain stands
            elif y not in (gap - 1, gap + 1) and r.random() < .07:
                kind = r.choice(("barrels", "crate", "crate", "logs"))
            row.append(Tile(h, kind, "planks"))
        out.append(row)
    return out


STILL_BRIGHT = set()                # places in the Colourless Country that have kept theirs


def faded(tiles):
    """Every tile that's lost its colour. It hangs on for longest round flowers and crystals."""
    keep = {(x + dx, y + dy) for y, row in enumerate(tiles) for x, t in enumerate(row) if t.kind in ("flowers", "crystal", "crystals") for dx in (-1, 0, 1) for dy in (-1, 0, 1) if abs(dx) + abs(dy) < 2}
    return {(x, y) for y, row in enumerate(tiles) for x in range(len(row)) if (x, y) not in keep}


def _try_map(r, look, w, d):
    """Hills, a flat-topped rise with steps up to it, a path through the middle, and patches of other ground."""
    if look == "deck":
        return _decks(r, w, d)
    ground, top, things, patches, way = LOOKS[look]
    bumps = [(r.uniform(0, w - 1), r.uniform(0, d * .6), r.uniform(.4, 1), r.uniform(2.5, 5)) for _ in range(4)]
    px, py, pw, pd = r.randrange(0, w - 5), r.randrange(0, d // 2), r.randrange(4, 7), r.randrange(3, 5)
    lift = r.choice((1, 2)) if top > 1 else 0
    river = r.randrange(d // 2 - 1, d // 2 + 2) if look == "river" else None
    path, kinds, heights = r.randrange(w // 4, w * 3 // 4), {}, {}
    for y in range(d):
        for x in range(w):
            h = top * (1 - y / (d - 1)) * .5 + sum(top * k * .7 * max(0, 1 - ((x - bx) ** 2 + (y - by) ** 2) ** .5 / wide) for bx, by, k, wide in bumps)
            h += lift * (px <= x < px + pw and py <= y < py + pd)
            kind, roll = ground, r.random()
            for k, chance in things.items():
                if roll < chance:
                    kind = k
                    break
                roll -= chance
            on_path = x in (path, path + 1)
            if on_path:
                kind = way
            if river is not None:
                h = max(1, h)
                if abs(y - river - round(1.2 * ((x / w) - .5))) <= (0 if x % 7 == 3 else 1):
                    kind, h = "s" if on_path or x % 9 == 4 else "~", 0
            kinds[x, y], heights[x, y] = kind, h
        path = max(1, min(w - 3, path + r.choice((-1, 0, 0, 1))))
    for k in patches:
        cx, cy, wide = r.uniform(0, w), r.uniform(1, d - 2), r.uniform(1.3, 2.4) if k != "!" else .6
        for (x, y), now in kinds.items():
            if now == ground and ((x - cx) ** 2 + (y - cy) ** 2) ** .5 <= wide + r.uniform(-.4, .3):
                kinds[x, y] = k
                if k == "~":
                    heights[x, y] = 0
    return [[Tile(max(0, min(6, round(heights[x, y]))), KINDS[kinds[x, y]], KINDS[ground]) for x in range(w)] for y in range(d)]


# story fight -> (its shape, and which version of the map). Checked by playing each one a dozen times
SHAPED = {"beacon": ("islands", 101), "boats": ("long", None), "boiler": ("ring", 202), "bridge": ("span", 202), "cave": ("ring", 505), "cellar": ("cross", None), "chapel": ("islands", 101), "crane": ("neck", None),
         "ducks": ("ragged", 101), "garden": ("star", 101), "gate": ("neck", 101), "graves": ("cross", 101), "hold": ("deep", None), "hollow": ("round", 101), "house": ("ell", None), "hunt": ("ragged", 202), "knots":
         ("islands", None), "lake": ("round", None), "letters": ("cross", 101), "library": ("ring", 101), "light": ("star", None), "mast": ("round", 202), "mill": ("bay", 202), "nest": ("star", None), "night": ("round",
         None), "oldroom": ("ell", None), "paper": ("bay", 101), "pass": ("neck", None), "pearl": ("star", 202), "quarry3": ("bay", None), "quay": ("bay", None), "record": ("round", 202), "reef": ("ring", None), "ribs":
         ("long", 303), "rope": ("deep", None), "school": ("ell", None), "sheds": ("long", None), "signal": ("slant", 101), "sled": ("slant", 101), "spring": ("ring", 202), "steps": ("deep", 101), "steps3": ("ell", 11), "street": ("long", None), "strongroom": ("deep", 202), "tents": ("ragged", 101), "thaw": ("islands", 101), "three": ("neck", 404), "toll": ("slant", None), "tombs": ("cross", None), "under": ("deep",
         None), "vault": ("cross", 202), "whale": ("ell", 3), "white": ("long", 101)}


def wild_fight(place, seed, gang=None, guest=None, boss=None, look=None, weather=None, shape=None):
    """A fight on a map that nobody has drawn. The same seed always gives the same one.

    Quests choose who's there: gang is a list of kinds, guest makes somebody for your side, and boss changes the first enemy."""
    def build(saved=None, party=None):
        p = PLACES[place]
        party = party or first_party()
        kind, again = (SHAPED.get(place, ("block", None)) if gang and not shape else (shape or random.Random(f"shape {place} {seed}").choice(shapes.OFTEN), None))
        if party[0].id == "hugo" or (look or p.look) == "deck":
            kind = "block"
        r = random.Random(seed if again is None else again)
        sky = weather or (p.weather if p.weather and r.random() < .6 else None)
        part, level = party[0].id != "hugo", sum(p.level for p in party) / len(party)
        who = [(k, "front" if i % 3 != 1 else "back") for i, k in enumerate(gang if boss or shape else gang[:max(4, len(party))])] if gang else group(r, p, min(6, r.choice((0, 0, 1)) + max(3, len(party))), part, level)
        tries = 0
        while True:
            tries += 1
            if tries > 60:                  # it won't all join up, so go back to something simple
                kind = "block"
            w, d = shapes.SIZES[kind] if part else (14, 12)
            tiles = _try_map(r, look or p.look, w, d)
            if kind != "block":
                shapes.cut(tiles, kind, r)
            free = lambda rows: [(x, y) for y in rows for x in range(w) if not tiles[y][x].solid and tiles[y][x].kind != "water"]
            low = free((d - 2, d - 1))
            for y in range(d - 3, d // 2, -1):      # some shapes don't have much of a bottom row
                if kind == "block" or len(low) >= 10:
                    break
                low += free((y,))
            if not low:
                continue
            start = r.choice(low)
            mine = sorted(low, key=lambda q: abs(q[0] - start[0]) + abs(q[1] - start[1]))[:len(party) + bool(guest)]
            high = free(range(1, d // 2 - 1) if kind == "block" else range(max(0, d - 15), max(3, min(d - 7, d // 2 + 1))))
            if w > 20:
                high = [q for q in high if abs(q[0] - start[0]) < 10]
            if len(high) < len(who) or len(mine) < len(party) + bool(guest):
                continue
            spots = sorted(r.sample(high, len(who)), key=lambda q: -q[1])      # fighters stand nearest to you
            who.sort(key=lambda k: ("front", "back", "help").index(k[1]))
            squad = [one.unit(at) for one, at in zip(party, mine)]
            foes = match([foe(k, i, at) for i, ((k, _), at) in enumerate(zip(who, spots))], sorted(party, key=lambda p: -p.level)[:4])
            for u in foes:                      # they learn skills as they level up, like you
                j = EVERY.get(u.job) or BEASTS.get(u.breed or u.name)
                if j:
                    u.skills = tuple(s for need, s in j.skills if need <= max(2, min(20, u.level)))[-6:]
                elif u.mag or u.job in ("Tank", "Melee", "Ranged"):
                    u.skills = u.skills[:2 + (u.level >= 4) + (u.level >= 8)]
            if boss:
                boss(foes[0])
            if guest:
                squad.append(guest(round(level), mine[-1]))
            if part:
                put_landmark(tiles, place, look or p.look, seed, {u.pos for u in squad + foes})
            b = Battle(tiles, squad + foes, weather=sky)
            b.sky = above(place)
            if place in PLACES and PLACES[place].region == "grey" and place not in STILL_BRIGHT:
                b.grey = faded(tiles)
            # everybody has to be able to walk to everybody, both ways
            if all({o.pos for o in b.units} <= set(b._paths(u, 999, through_units=True)[0]) for u in b.units):
                return b

    return Fight("wild", PLACES[place].name if place in PLACES else place, "Defeat all enemies", build, lambda saved: [], (), LOST, "You won")


def boss_fight(boss, party):
    """It wins or you do. Whoever came along with it doesn't matter."""
    made = wild_fight(boss.place, sum(map(ord, boss.name)), (boss.friends[0], *boss.friends), None, turn_into(boss, len(party)), shape=("round", "star", "cross")[sum(map(ord, boss.name)) % 3])

    def build(saved=None, squad=None):
        b = made.build(saved, squad)
        b.leader = boss.art
        return b
    return replace(made, id="boss", name=boss.name, goal=f"Defeat the {boss.name}", build=build, after=f"You defeated the {boss.name}")


# ---- chests
def _find(r, party, part, level, rich):
    """What's in one chest: gold, or something somebody in the squad can use."""
    if r.random() < (.45 if rich else .7):
        return (r.randrange(40, 70) + 14 * level if rich else r.randrange(10, 24) + 5 * level), ()
    best = 1000 if part and level >= 5 and rich else 200
    return 0, (r.choice([i.id for i in ITEMS.values() if i.sold and i.part <= part and i.price <= best and any(i.fits(p.job) for p in party)]),)


def _spread(b, start, n, taken, apart):
    """A patch of free tiles around one, without getting too close to anybody on the other side."""
    out, todo, seen = [], [start], {start}
    while todo and len(out) < n:
        p = todo.pop(0)
        if p not in taken and not b.tile(p).solid and b.tile(p).kind not in ("water", "vent") and all(abs(p[0] - u.pos[0]) + abs(p[1] - u.pos[1]) >= apart for u in b.side("foe")):
            out.append(p)
        for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1)):
            q = p[0] + dx, p[1] + dy
            if b.inside(q) and q not in seen and abs(b.tile(q).h - b.tile(p).h) <= 2 and not b.tile(q).solid:
                seen.add(q)
                todo.append(q)
    return out


QUESTS, FOLK, EXPLORE, WON = {}, {}, {}, {}         # side.py and highside.py fill these in
WHEN = {}                                           # who -> whether they're around


def place_zone(b, r, wild, ambush):
    """Where the squad can start. Sometimes that's one patch, sometimes two or three, and some are better than others."""
    squad = [u for u in b.side("squad") if u.yours]
    home = squad[0].pos
    n = len(squad) + r.randrange(3, 8)
    if not wild:
        zone = []
        for u in squad:             # around where the story puts them
            zone += _spread(b, u.pos, 4, zone, 4)
        b.zone = list(dict.fromkeys([u.pos for u in squad] + zone))
        return
    apart = 3 if ambush else 6
    can = b._paths(squad[0], 999, through_units=True)[0]
    shape = r.choice(("one", "line", "two", "two", "three", "high"))
    low = [p for p in can if p[1] >= b.d - 4]
    if shape == "one":
        seeds = [home]
    elif shape == "line":           # all along the back
        seeds = [(x, b.d - 1) for x in range(1, b.w, 3)]
    elif shape == "high":           # the best ground on your side, and the worst
        low = low or sorted(can, key=lambda p: -p[1])[:12]
        seeds = [max(low, key=lambda p: (b.tile(p).h, p)), min(low, key=lambda p: (b.tile(p).h, p))]
    else:                           # split up, with somebody out on the flank
        low = low or sorted(can, key=lambda p: -p[1])[:12]
        flank = [p for p in can if b.d // 2 - 1 <= p[1] < b.d - 2 and (p[0] < 4 or p[0] >= b.w - 4)] or low
        seeds = [home, r.choice(sorted(flank))] + ([r.choice(sorted(low))] if shape == "three" else [])
    seeds = [min(can, key=lambda p: (abs(p[0] - x) + abs(p[1] - y), p)) for x, y in seeds]
    zone = []
    for at in seeds:
        zone += _spread(b, at, max(2, round(n / len(seeds))), zone, apart)
    for more in (0, 2, 4, 6):       # always enough room for everybody
        if len(zone) >= len(squad) + 1:
            break
        zone += _spread(b, home, len(squad) + 2 + more, zone, max(1, apart - more))
    b.zone = zone
    if len(squad) > 3:
        b.most = min(MAX_SIDE, r.choice((6, 6, 6, 5, 5, 4)))
    keep = [u for u in b.units if u.side == "foe"]
    front = lambda p: min(abs(p[0] - f.pos[0]) + abs(p[1] - f.pos[1]) for f in keep)
    for u, at in zip(sorted(squad, key=lambda u: -u.hp - u.dfn), sorted(zone, key=front)):
        u.pos = at                  # the toughest ones in front, until you say otherwise


def toughen(b):
    """Easy, Normal, Hard or Unbound. It's only ever the enemies that change."""
    _, _, hp, hit, _ = settings.HARD[settings.now["hard"]]
    for u in [*b.side("foe"), *(t for t in b.traitor[:1] if t)] if b.traitor else b.side("foe"):
        u.hp = u.max_hp = max(1, round(u.max_hp * hp))
        u.atk, u.mag = round(u.atk * hit), round(u.mag * hit)


def stocked(fight, seed, party, part, drops, ambush=False, story=None):
    """The same fight with chests to find and a zone to start in. In story fights, whoever falls leaves a chest too."""
    def build(saved=None, squad=None):
        b, r = fight.build(saved, squad), random.Random(f"chests {seed}")
        level = round(sum(p.level for p in party) / len(party))
        far = b._paths(b.side("squad")[0], 999, through_units=True)[0]
        spots = sorted((p for p in far if not b.at(p) and b.tile(p).kind != "water"), key=lambda p: (-far[p], p))
        spots = spots[:max(6, len(spots) * 2 // 5)]
        for _ in range(2 if drops else r.choice((1, 1, 2))):        # a good walk away, and not side by side
            spots = [p for p in spots if all(abs(p[0] - x) + abs(p[1] - y) > 4 for x, y in b.chests)]
            if spots:
                b.chests[r.choice(spots)] = _find(r, party, part, level, True)
        if story and fight.id in CHANGES:
            CHANGES[fight.id](b, story)
        if story and b.traitor:             # as they are now, and whoever left earlier on
            b.traitor = tuple(next((p.unit((0, 0)) for p in story.party + story.rest + story.away if u and p.id == u.id), u) for u in b.traitor)
        if story:
            toughen(b)
        place_zone(b, r, not drops, ambush)
        b.chests = {p: loot for p, loot in b.chests.items() if p not in b.zone}
        b.hidden = ambush
        for u in b.side("squad") if story else ():
            u.bond = {o: story.bond(u.id, o) for o in [*(o.id for o in b.side("squad")), *(t.id for t in b.traitor or () if t)] if o != u.id and story.bond(u.id, o)}
        if drops:
            b.drops = {u.id: _find(r, party, part, level, False) for u in b.side("foe")}
        return b

    return replace(fight, build=build)


@dataclass
class Story:
    """Where you are in all of this."""
    party: list
    part: int = 0
    at: str = "ford"
    saved: str = None
    done: set = None
    talked: set = None
    fights: int = 0             # how many you've won
    gold: int = 100
    bag: dict = None            # item -> how many spare
    packs: list = None          # what Hugo, Wyatt and Oliver were wearing
    rest: list = None           # everybody waiting at camp
    away: list = None           # people who've left, for now
    bonds: dict = None          # pair -> points
    trouble: dict = None        # place -> which random fight is waiting there

    def __post_init__(self):
        self.done, self.talked, self.trouble = self.done or set(), self.talked or set(), self.trouble or {}
        self.bag, self.packs, self.rest = self.bag or {}, self.packs or [], self.rest or []
        self.away = self.away or []
        self.bonds = self.bonds or {}

    def dress(self):
        """Everybody looks the way they should by this part of the story."""
        dress("chapter 4" in self.talked, [*self.party, *self.rest, *self.away])
        KNOWN_SECRETS.clear()
        KNOWN_SECRETS.update(secrets.learned(self.talked))

    @property
    def era(self):
        """What people in Lowbridge talk about: before, after, or six months later."""
        return 4 if "chapter 4" in self.talked else self.part

    def switch(self, *ids):
        """Play as somebody else for a while. Everybody keeps what they're wearing."""
        level = max((p.level for p in self.party), default=1)
        everybody = self.party + self.rest + self.away
        self.party = [next((p for p in everybody if p.id == id), None) or HEROES[id].person(level) for id in ids]
        for p in self.party:
            p.level = max(p.level, level)
        self.rest, self.away = [], [p for p in everybody if p not in self.party]
        self.dress()

    def open(self, place):
        if chapter4.shut(self, place) or chapter5.shut(self, place):
            return False
        if place in self.done or place == "ford":
            return True
        if PLACES[place].hidden:
            return self.part == 1 and f"found {place}" in self.talked
        return {**dict.fromkeys(PLACES, False), "town": "ford" in self.done, "orchard": "nell0" in self.talked, "pines": "joss0" in self.talked,
                "quarry": "pines" in self.done, "hill": "pines" in self.done, "road": self.part == 1,
                **chapter2.opens(self), **chapter3.opens(self), **chapter4.opens(self), **chapter5.opens(self),
                "pass": self.part == 1 and "road" in self.done, "mast": "pass" in self.done, "house": "mast" in self.done}[place]

    def route(self, to):
        """The places you go through to get there, or None."""
        seen, todo = {self.at: None}, [self.at]
        while todo:
            a = todo.pop(0)
            if a == to:
                out = []
                while a != self.at:
                    out.append(a)
                    a = seen[a]
                return out[::-1]
            if a != self.at and PLACES[a].kind == "wild" and a not in self.done:
                continue                    # you can't walk past a fight
            for b in next_to(a):
                if b not in seen and self.open(b):
                    seen[b] = a
                    todo.append(b)
        return None

    def stir(self, r=random):
        """After a walk, somebody might turn up somewhere that was quiet."""
        quiet = [p for p in self.done if PLACES[p].foes and self.open(p) and p != self.at and p not in self.trouble]
        if quiet and len(self.trouble) < 2 and r.random() < .35:
            self.trouble[r.choice(sorted(quiet))] = r.randrange(10 ** 6)

    def for_hire(self):
        """Three people looking for work. Different ones each time you've fought."""
        level = round(sum(p.level for p in self.party) / len(self.party))
        have = {p.id for p in self.party + self.rest}
        out = []
        for n in range(self.fights * 3, self.fights * 3 + 3):
            look = "m" if random.Random(f"look {n}").random() < .75 else "f"            # about three in four are men
            some = (hireling(10000 + n * 30 + k, level) for k in range(30))
            out.append(next(p for p in some if p.look == look))
        return [p for p in out if p.id not in have]

    # ---- friends
    def bond(self, a, b):
        n = bonds.level(self.bonds.get(bonds.pair(a, b), 0))
        return min(n, 1) if self.wary() and {a, b} in ({"joss", "tarek"}, {"joss", "freja"}) else n

    def wary(self):
        """Joss can like them, but he can't trust anybody from Earth until he's told them why he doesn't."""
        return "gate" not in self.done or "chose family kept" in self.talked and "friday" not in self.done

    def closer(self, b):
        """Adds what happened in a fight. Gives back what to say about it."""
        out, who = [], {p.id: p.name for p in self.party}
        for k, n in b.closer.items():
            one, two = k.split("|")
            if one in who and two in who:
                before = self.bond(one, two)
                self.bonds[k] = self.bonds.get(k, 0) + min(n, 8)
                if self.bond(one, two) > before:
                    out.append(f"{who[one]} and {who[two]} are now {bonds.HEARTS[self.bond(one, two)].lower()}")
        return out

    def talk_left(self, k):
        """Which camp talk a pair have ready, or None."""
        n = sum(f"bond {k} {i}" in self.talked for i in range(3))
        return n if n < len(bonds.TALKS.get(k, ())) and n < self.bond(*k.split("|")) else None

    # ---- quests and exploring. All of it is kept in "talked", as words like "took mill" and "found camp".
    def quest(self, q):
        """new, open, won, done, or None if nobody would ask you yet."""
        if f"done {q.id}" in self.talked:
            return "done"
        if chapter5.too_late(self, q):
            return None
        if f"took {q.id}" in self.talked:
            return "won" if q.place in self.done and not q.steps or q.steps and all(s in self.talked for s in q.steps) else "open"
        ready = self.part == 1 and f"{q.giver}1" in self.talked and all(f"done {n}" in self.talked for n in q.after)
        return "new" if ready else None

    def hand(self, who):
        """The quest that has something in your bag for them, if there is one."""
        return next((q for q, to in side.GIVE.items() if who in to and self.quest(QUESTS[q]) == "open" and f"{q} {who}" not in self.talked), None)

    def business(self, who):
        """(quest, what stage) if somebody has a job for you, or thanks to give."""
        mine = [(q, self.quest(q)) for q in QUESTS.values() if q.giver == who]
        return next(((q, s) for want in ("won", "new") for q, s in mine if s == want), None)

    def finish(self, q):
        """The thanks, and the pay. Gives back what to say about it."""
        self.talked.add(f"done {q.id}")
        gold, items = q.reward
        self.gold += gold
        for i in items:
            self.put(i)
        return ([f"Gold +{gold}"] if gold else []) + ([f"Found {', '.join(ITEMS[i].name for i in items)}"] if items else [])

    def can_explore(self, place):
        return self.part == 1 and place in self.done and bool(self.look(place)) and f"explored {place}" not in self.talked

    def look(self, place):
        """What there is to find. Something you chose earlier might have changed it: "three warn" comes before "three"."""
        return next((e for k, e in EXPLORE.items() if k.startswith(place + " ") and f"chose {k.split()[1]}" in self.talked), EXPLORE.get(place))

    def explore(self, place):
        """Have a proper look round. There's one thing to find in each place."""
        _, gold, items, finds = self.look(place)
        self.talked.add(f"explored {place}")
        new = secrets.TAUGHT.get(place)
        if new:
            self.talked.add(f"secret {new}")
            self.dress()
        self.gold += gold
        for i in items:
            self.put(i)
        if finds:
            self.talked.add(f"found {finds}")
        return ([f"Gold +{gold}"] if gold else []) + ([f"Found {', '.join(ITEMS[i].name for i in items)}"] if items else []) + (
            [f"Found a new place: {PLACES[finds].name}"] if finds else []) + ([f"Secret class: {new}"] if new else [])

    def people(self, place="town"):
        if place != "town":
            return [w for w in FOLK[place] if w not in WHEN or WHEN[w](self)]
        who = [w for w in TOWN[self.era] if (self.era < 4 or w not in WHEN or WHEN[w](self)) and ( w != "abel" or "orchard" in self.talked)]
        return who

    def goal(self):
        if self.part:
            for place, words in (("road", "Find out what happened on the Copper Hill"), ("pass", "Follow the signal north, over the Snow Gate"), ("mast", "Find the next mast"),
                                 ("house", "Go to the house at the end of the signal"), *chapter2.goals(self), *chapter3.goals(self), *chapter4.goals(self), *chapter5.goals(self)):
                if place not in self.done:
                    return words
            return "That's the story so far. There are still quests and hidden places."
        if "ford" not in self.done:
            return "Win the fight at the Ford"
        if "town" not in self.done:
            return "Go to Lowbridge"
        if "joss0" not in self.talked:
            return "Talk to Joss in Lowbridge"
        return "Go through the Pines" if "pines" not in self.done else "Climb the Copper Hill"

    def boss(self, place):
        """Something big that's moved in, once the squad's strong enough for it."""
        big = secrets.super_at(self, place)
        if big:
            return big
        level = sum(p.level for p in self.party) / len(self.party)
        return next((b for b in BOSSES.values() if b.place == place and self.part and place in self.done and level >= b.level and f"beat {b.name}" not in self.talked), None)

    def beat(self, b):
        """It only happens once. Gives back what to say about it."""
        self.talked.add(f"beat {b.name}")
        gold, items = b.reward
        self.gold += gold
        for i in items:
            self.put(i)
        return [f"Gold +{gold}", f"Found {', '.join(ITEMS[i].name for i in items)}"]

    def wild(self, place):
        """The monsters that turn up somewhere, once it's Chapter 1."""
        p, level = PLACES[place], sum(p.level for p in self.party) / len(self.party)
        known = [FOES[k][0] for k in dict.fromkeys(p.foes) if k in FOES and FOES[k][1] == "Beast"]
        return known + [k for k, at in p.wild if at <= level] if self.part else []

    @property
    def room(self):
        """Space for one more, in the squad or at camp."""
        return len(self.party) < MAX_SIDE or len(self.rest) < MOST_RESERVE

    def join(self, p):
        """Somebody new. They wait at camp if the squad's full. Gives back what to say about it."""
        full, used = len(self.party) >= MAX_SIDE, {o.name for o in self.party + self.rest}
        if p.beast and p.name in used:          # no two with the same name
            p.name = next((n for n in NAMES if n not in used), p.name)
        (self.rest if full else self.party).append(p)
        return f"{p.name} the {p.job} " + ("is waiting at camp." if full else "joined your squad.")

    def leave(self, id):
        """Somebody goes their own way. What you gave them goes back in your bag, and they're still who they were."""
        p = next((p for p in self.party + self.rest if p.id == id), None)
        if not p:
            return []
        (self.party if p in self.party else self.rest).remove(p)
        for slot in list(p.gear):
            self.strip(p, slot)
        self.away.append(p)
        return [f"{p.name} left the squad."]

    def comes(self, id):
        """Somebody joins, or comes back as good as the rest of you."""
        level = round(sum(p.level for p in self.party) / len(self.party))
        p = next((p for p in self.away if p.id == id), None)
        if any(o.id == id for o in self.party + self.rest):        # there's always room for somebody with a story
            return []
        if p:
            self.away.remove(p)
            p.level = max(p.level, level)
            self.join(p)
            return [f"{p.name} came back." if p in self.party else f"{p.name} came back, and is waiting at camp."]
        return [self.join(HEROES[id].person(level))]

    def swap(self, p):
        """Between the squad and camp. People with a story always stay in the squad."""
        if p in self.rest and len(self.party) < MAX_SIDE:
            self.rest.remove(p)
            self.party.append(p)
        elif p in self.party and p.id not in CORE and len(self.rest) < MOST_RESERVE:
            self.party.remove(p)
            self.rest.append(p)

    def put(self, item, n=1):
        self.bag[item] = self.bag.get(item, 0) + n
        if self.bag[item] <= 0:
            del self.bag[item]

    def wear(self, p, item):
        """Put something on, and the old one goes back in the bag."""
        if self.bag.get(item) and ITEMS[item].fits(p.job):
            self.strip(p, ITEMS[item].slot)
            if ITEMS[item].kind in TWO:                 # both hands are full now
                self.strip(p, "shield")
            elif item and ITEMS[item].slot == "shield" and p.weapon in TWO:
                self.strip(p, "weapon")
            self.put(item, -1)
            p.gear[ITEMS[item].slot] = item

    def strip(self, p, slot):
        if slot in p.gear:
            self.put(p.gear.pop(slot))

    def tidy(self, p):
        """After a change of class, anything that doesn't fit goes back in the bag."""
        for slot, item in list(p.gear.items()):
            if not ITEMS[item].fits(p.job):
                self.strip(p, slot)

    def stock(self, place="town"):
        """What's in the shop. Some towns have things that nobody else sells."""
        return [ITEMS[i] for i in GOODS.get(place, ())] + [i for i in ITEMS.values() if i.sold and i.part <= self.part + ("halfway" in self.done) + ("whitecity" in self.done) + ("friday" in self.done) + ("aurelion" in self.done)]

    def spoils(self, place, b, first):
        """Gold for the fight, and anything worth keeping. Gives back what to say about it."""
        gold = round((sum(18 + 4 * u.level for u in b.side("foe")) + b.gold) * settings.HARD[settings.now["hard"]][4])
        found = [{"quarry": "hammer_s", "road": "sword_s"}[place]] if first and place in ("quarry", "road") else []
        if first:
            gold, found = gold + PLACES[place].reward[0], found + list(PLACES[place].reward[1])
        found += b.loot
        out = [f"Gold +{gold}"] + ([f"Found {', '.join(ITEMS[i].name for i in found)}"] if found else [])
        if first and place == "road" and self.packs:
            out.append("You also keep what Hugo, Wyatt and Oliver were carrying.")
            found, self.packs = found + self.packs, []
        self.gold += gold
        for i in found:
            self.put(i)
        out += self.closer(b)
        for n, (kind, level) in enumerate(b.tamed):
            if self.room:
                out.append(self.join(tamed(self.fights * 10 + n, kind, level)))
            else:
                out.append(f"There was no room for the {kind} at camp.")
        return out

    def win(self, place):
        self.fights += 1
        self.trouble.pop(place, None)
        self.done.add(place)
        if place == "orchard" and not self.part:
            self.talked.add("orchard")              # Abel has his glasses

    def move_on(self):
        """The Copper Hill is over. Somebody else picks it up from here."""
        level = round(sum(p.level for p in self.party) / len(self.party))
        self.packs = [i for p in self.party for i in p.gear.values()]
        self.party, self.part, self.at = new_party(level), 1, "town"
        self.done |= {"ford", "town", "orchard", "pines", "quarry", "hill"}
        self.trouble.clear()


from . import side, chapter1, highroad, highside, chapter2, chapter3, seaside, choices, chapter4, greyside, chapter5, skyside  # noqa: E402, F401      they add the quests, the side places and the rest of the chapter
CHAPTERS = (chapter2, chapter3, chapter4, chapter5)
choices.settle()
