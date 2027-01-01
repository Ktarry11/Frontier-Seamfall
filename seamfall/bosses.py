"""Big ones. They turn up somewhere you've already cleared, once you're strong enough, and nobody gets to keep one."""
from dataclasses import dataclass

from .rules import Skill

S = Skill
AHEAD, ALL_NEAR = "Spreads out in front of you.", "Damages all adjacent enemies."


@dataclass(frozen=True)
class Boss:
    name: str
    place: str
    level: int                  # how strong the squad has to be before it shows up
    stats: dict
    skills: tuple
    friends: tuple              # who's with it
    reward: tuple               # gold, and what it leaves
    home: str = ""
    size: float = 1.7

    @property
    def art(self):
        return self.name.lower().replace(" ", "")


BOSSES = {b.name: b for b in (
    Boss("Broodmother", "pines", 8, dict(atk=1.0, mag=.8, dfn=10, res=10, speed=12, move=4, climb=5), (
        S("bb_bite", "Bite", "hit", "foe", "Basic attack.", 1.0, 1, 2, look="bite"),
        S("bb_web", "Web Storm", "blast", "tile", "Enemies in a 3x3 square can't move on their next turn.", .5, 1, 5, cooldown=3, area=1, shape="square", also="pinned", look="web"),
        S("bb_venom", "Venom Spray", "blast", "tile", "Poisons everyone it hits.", .6, cooldown=3, area=3, shape="cone", also="poison", look="poison"),
        S("bb_legs", "Eight Legs", "sweep", "self", ALL_NEAR, 1.2, cooldown=2)), ("Spider", "Spider", "Spider"), (400, ("dagger_s",)), "tall"),
    Boss("Crystal Golem", "cave", 10, dict(atk=1.1, mag=1.0, dfn=25, res=5, speed=8, move=3, climb=2), (
        S("bg_fist", "Crystal Fist", "hit", "foe", "Basic attack.", 1.0, look="blunt"),
        S("bg_quake", "Earthquake", "blast", "self", "Damages all enemies in the area.", .9, cooldown=3, area=3, look="bomb"),
        S("bg_shards", "Shards", "blast", "tile", "Damages all enemies in a cross.", 1.1, 1, 6, cooldown=2, magic=True, area=1, shape="cross", look="ice"),
        S("bg_throw", "Throw", "toss", "foe", "Throws the enemy behind you. Falling deals extra damage.", 1.0, cooldown=3, look="blunt")), ("Gargoyle", "Gargoyle"), (500, ("shield_s",)), "crystal"),
    Boss("Bone King", "graves", 12, dict(atk=1.0, mag=1.1, dfn=15, res=15, speed=11, move=4, climb=2), (
        S("bk_claw", "Claws", "hit", "foe", "Basic attack.", 1.0, look="slash"),
        S("bk_fear", "Kneel", "blast", "self", "Enemies within 2 tiles can't attack on their next turn.", .4, cooldown=5, magic=True, area=2, also="disarmed", look="dark"),
        S("bk_drain", "Take Life", "drain", "foe", "Heals you for half the damage.", 1.2, 1, 4, cooldown=2, magic=True, look="dark"),
        S("bk_line", "Grave Wave", "blast", "tile", "Damages all enemies in a line of 6.", 1.3, cooldown=3, magic=True, area=6, shape="line", look="dark")), ("Skeleton", "Skeleton", "Wraith"), (600, ("greatsword_s",)), "spores", 1.55),
    Boss("Sea Serpent", "ford", 15, dict(atk=1.1, mag=1.1, dfn=10, res=20, speed=13, move=5, climb=2), (
        S("bs_bite", "Bite", "hit", "foe", "Basic attack.", 1.0, 1, 2, look="bite"),
        S("bs_wave", "Tidal Wave", "blast", "tile", "Runs down everything ahead, 3 tiles wide and 5 long.", 1.1, cooldown=3, magic=True, area=5, shape="road", look="water"),
        S("bs_flood", "Flood", "flood", "tile", "Turns the area into water.", 0, 1, 4, cooldown=3, area=2, look="water"),
        S("bs_coil", "Coil", "pin", "foe", "The enemy can't move on its next turn.", 1.4, 1, 2, cooldown=3, look="blunt")), ("Bog Drake", "Bog Drake"), (800, ("halberd_s",)), "water"),
    Boss("Kraken", "chapel", 19, dict(atk=1.15, mag=1.1, dfn=15, res=15, speed=12, move=3, climb=2), (
        S("bq_arm", "Tentacle", "hit", "foe", "Basic attack.", 1.0, 1, 3, look="blunt"),
        S("bq_pull", "Drag In", "pull", "foe", "Pulls the enemy 2 tiles towards you.", .9, 2, 6, cooldown=1, look="water"),
        S("bq_all", "Every Arm", "blast", "self", "Damages all enemies within 2 tiles.", 1.2, cooldown=3, area=2, look="blunt"),
        S("bq_ink", "Ink Cloud", "blast", "tile", "Enemies in a 3x3 square can't attack on their next turn.", .6, 1, 5, cooldown=5, magic=True, area=1, shape="square", also="disarmed", look="dark")), ("Zombie", "Bog Drake", "Wraith"), (1000, ("tome_s",)), "water"),
    Boss("Ember Fiend", "quarry", 24, dict(atk=1.0, mag=1.0, dfn=10, res=10, speed=12, move=5, climb=9), (
        S("bf_claw", "Burning Claw", "hit", "foe", "Basic attack.", 1.0, look="slash"),
        S("bf_breath", "Hellfire", "blast", "tile", AHEAD, 1.1, cooldown=3, magic=True, area=4, shape="cone", look="fire"),
        S("bf_drop", "Crash Landing", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.5, 1, 6, cooldown=3, look="heavy"),
        S("bf_ring", "Ring of Fire", "blast", "self", "Damages all enemies in a ring 2 tiles away.", 1.5, cooldown=4, magic=True, area=2, shape="ring", look="fire")), ("Drake", "Drake"), (1500, ("greataxe_s", "rifle_s")), "gravel"),
)}


def turn_into(boss, size):
    """Makes the first enemy in a fight into one of them. It's as tough as the squad is big."""
    def change(u):
        level, n = u.level, boss.stats
        u.id, u.name, u.job, u.art, u.portrait, u.breed = boss.art, boss.name, "Boss", boss.art, "", ""
        u.hp = u.max_hp = round((40 + 6 * level) * (1.1 + .75 * size))
        u.atk, u.mag = round((13 + 1.0 * level) * n["atk"]), round((13 + 1.0 * level) * n["mag"])
        u.dfn, u.res, u.speed, u.move, u.climb = n["dfn"], n["res"], n["speed"], n["move"], n["climb"]
        u.trait, u.extra, u.skills, u.home, u.size, u.sure_footed = "heavy", (), boss.skills, boss.home, boss.size, True
    return change


