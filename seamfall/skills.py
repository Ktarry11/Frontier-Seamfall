"""Every skill and class in the game.

The screen writes range, potency, damage and cooldown from the numbers here, so text only says what else a skill does."""
from dataclasses import dataclass

from .rules import Skill

# ---- Knight
STRIKE = Skill("strike", "Strike", "hit", "foe", "Basic attack.", 1.0)
SHOVE = Skill("shove", "Shove", "shove", "foe",
              "Pushes the enemy back 2 tiles. Falls and crashes add damage.", .45, look="blunt")
CHALLENGE = Skill("challenge", "Challenge", "challenge", "foe",
                  "The enemy can only attack you on its next turn.", 0, 1, 3, cooldown=2)
BRACE = Skill("brace", "Brace", "brace", "self", "Take 50% less damage until your next turn.")
HEAVY = Skill("heavy", "Heavy Blow", "hit", "foe", "A strong attack.", 1.5, cooldown=2, look="heavy")
GUARD = Skill("guard", "Protect", "guard", "self", "Adjacent allies take 30% less damage until your next turn.", cooldown=1)
WIDE = Skill("wide", "Wide Slash", "sweep", "self", "Damages all adjacent enemies.", .8, cooldown=2)
BASH = Skill("bash", "Shield Bash", "disarm", "foe", "The enemy can't attack on its next turn.", .7, cooldown=3, look="blunt")
CRY = Skill("cry", "Battle Cry", "rally", "self", "You and allies within 2 tiles deal 25% more damage next turn.", cooldown=4)
CHAMPION = Skill("champion", "Champion's Blow", "hit", "foe", "The strongest sword attack.", 2.2, cooldown=4, look="heavy")
# ---- Cleric
STAFF = Skill("staff", "Staff", "hit", "foe", "Basic attack.", .8, look="blunt")
MEND = Skill("mend", "Heal", "heal", "ally", "Heals one ally or yourself.", 1.7, 1, 3, cooldown=1, magic=True)
WARD = Skill("ward", "Shield", "ward", "ally", "Absorbs damage for one ally or yourself.", 1.2, 1, 3, cooldown=2, magic=True)
RAISE = Skill("raise", "Revive", "raise", "down", "Revives a fallen ally with 40% health.", cooldown=3)
CLEANSE = Skill("cleanse", "Cleanse", "cleanse", "ally", "Heals and removes all harmful effects.", .8, 1, 3, cooldown=1, magic=True)
BLESS = Skill("bless", "Blessing", "bless", "other", "An ally deals 25% more damage on their next turn.", 0, 1, 3, cooldown=1)
HOLY = Skill("holy", "Light Bolt", "hit", "foe", "Ranged magic attack.", .9, 1, 4, True, magic=True, look="light")
CIRCLE = Skill("circle", "Healing Circle", "chi", "self", "Heals you and adjacent allies.", 1.4, cooldown=3, magic=True)
AEGIS = Skill("aegis", "Sanctuary", "aegis", "self", "Shields you and allies within 2 tiles.", 1.0, cooldown=4, magic=True)
MIRACLE = Skill("miracle", "Miracle", "raise", "down", "Revives a fallen ally with full health.", 0, 1, 3, cooldown=6)
# ---- Wanderer
SLASH = Skill("slash", "Slash", "hit", "foe", "Basic attack.", 1.0)
THROW = Skill("throw_knife", "Throw Knife", "hit", "foe", "Ranged attack.", .7, 2, 3, True, look="knife")
TRIP = Skill("trip", "Trip", "trip", "foe", "Delays the enemy's next turn.", .5, cooldown=2)
RUN = Skill("run", "Hit and Run", "run", "foe", "You can move again after attacking.", .8, cooldown=2, look="slash")
WIND = Skill("wind", "Second Wind", "wind", "self", "Restores 30% of your max health.", cooldown=4)
SWAP = Skill("swap", "Swap Places", "swap", "other", "Swaps places with an ally.", 0, 1, 4, cooldown=2)
SAND = Skill("sand", "Sand Throw", "disarm", "foe", "The enemy can't attack on its next turn.", .3, 1, 2, cooldown=3, look="sand")
DASH = Skill("dash", "Dash Strike", "behind", "foe", "Teleports you behind the enemy, then attacks.", 1.0, 1, 5, cooldown=3, look="stab")
TWIN = Skill("twin", "Twin Slash", "hit", "foe", "A strong attack.", 1.7, cooldown=3)
WHIRL = Skill("whirl", "Whirlwind", "sweep", "self", "Damages all adjacent enemies.", 1.5, cooldown=4)
# ---- Assassin
STAB = Skill("stab", "Stab", "hit", "foe", "Basic attack.", 1.0, look="stab")
BACKSTAB = Skill("backstab", "Backstab", "backstab", "foe", "Potency 200 from behind.", .8, cooldown=1, look="stab")
POISON = Skill("poison", "Poison Blade", "poison", "foe", "Deals 12% of max health a turn for 3 turns.", .6, cooldown=2, look="poison")
VANISH = Skill("vanish", "Hide", "vanish", "self", "Enemies can't target you until your next turn.", cooldown=3)
BEHIND = Skill("behind", "Step Behind", "behind", "foe", "Teleports you behind the enemy, then attacks.", .7, 1, 4, cooldown=3, look="stab")
FINISH = Skill("finish", "Finisher", "finish", "foe", "Potency 180 if the enemy is below 50% health.", .9, cooldown=2, look="stab")
DAGGER = Skill("dagger", "Throw Dagger", "hit", "foe", "Ranged attack.", .8, 2, 4, True, look="knife")
CRIPPLE = Skill("cripple", "Cripple", "slow", "foe", "Reduces the enemy's Move by 2 on its next turn.", .9, cooldown=2)
VENOM = Skill("venom", "Deadly Poison", "poison", "foe", "Deals 12% of max health a turn for 3 turns.", 1.1, cooldown=4, look="poison")
ASSASSINATE = Skill("assassinate", "Assassinate", "finish", "foe", "Potency 280 if the enemy is below 50% health.", 1.4, cooldown=5, look="stab")
# ---- Mage
FIREBOLT = Skill("firebolt", "Fire Bolt", "hit", "foe", "Basic ranged attack.", 1.0, 1, 4, True, magic=True)
BURN = Skill("burn", "Burning Ground", "fire", "tile", "Burns for 2 rounds. Deals 16% of max health each turn.", 0, 1, 4, cooldown=2, area=1)
FROST = Skill("frost", "Frost", "slow", "foe", "Reduces the enemy's Move by 2 on its next turn.", .7, 1, 4, True, 1, magic=True, look="ice")
LIGHTNING = Skill("lightning", "Lightning", "lightning", "foe", "Potency 180 if the enemy is in water.", 1.2, 1, 5, cooldown=2, magic=True, look="bolt")
BLAST = Skill("blast", "Fire Blast", "blast", "tile", "Damages all enemies in the area.", .8, 1, 4, cooldown=2, magic=True, area=1)
FOCUS = Skill("focus", "Focus", "focus", "self", "Your next damage spell deals 60% more.", cooldown=1)
SPIKE = Skill("spike", "Ice Spike", "pin", "foe", "The enemy can't move on its next turn.", .9, 1, 4, True, 2, magic=True, look="ice")
BARRIER = Skill("barrier", "Magic Shield", "ward", "ally", "Absorbs damage for one ally or yourself.", 1.3, 1, 3, cooldown=3, magic=True)
STORM = Skill("storm", "Thunderstorm", "blast", "tile", "Damages all enemies in the area.", 1.0, 1, 5, cooldown=4, magic=True, area=2, look="bolt")
METEOR = Skill("meteor", "Meteor", "blast", "tile", "Damages all enemies in the area.", 2.0, 1, 6, cooldown=5, magic=True, area=1, look="meteor")
# ---- Engineer
WRENCH = Skill("wrench", "Wrench", "hit", "foe", "Basic attack.", 1.0, look="blunt")
BUILD = Skill("build", "Build Cover", "build", "tile", "Places a crate that blocks movement and gives cover.", 0, 1, 2, cooldown=1)
BOLTGUN = Skill("boltgun", "Bolt Gun", "hit", "foe", "Ranged attack.", .8, 2, 4, True, look="arrow")
PATCH = Skill("patch", "Patch Up", "heal", "ally", "Heals one ally or yourself.", 1.6, 1, 1, cooldown=1, magic=True)
BOMB = Skill("bomb", "Bomb", "blast", "tile", "Damages all enemies in the area. Destroys crates and rocks.", .9, 2, 3, cooldown=3, area=1, look="bomb")
LIFT = Skill("lift", "Raise Ground", "lift", "tile", "Raises a tile and anyone on it by 1 height.", 0, 0, 3, cooldown=2)
FIREBOMB = Skill("firebomb", "Fire Bomb", "fire", "tile", "Burns for 2 rounds. Deals 16% of max health each turn.", 0, 1, 3, cooldown=3, area=1, look="bomb")
KIT = Skill("kit", "Repair Kit", "heal", "ally", "Heals one ally or yourself.", 2.4, 1, 2, cooldown=2, magic=True)
NET = Skill("net", "Net", "pin", "foe", "The enemy can't move on its next turn.", .5, 2, 4, True, 2, look="sand")
CANNON = Skill("cannon", "Cannon", "blast", "tile", "Damages all enemies in the area.", 1.8, 2, 6, cooldown=5, area=1, look="bomb")
# ---- Monk
PUNCH = Skill("punch", "Punch", "hit", "foe", "Basic attack.", 1.0, look="blunt")
LEGLOCK = Skill("leglock", "Leg Lock", "pin", "foe", "The enemy can't move on its next turn.", .5, cooldown=1, look="blunt")
ARMLOCK = Skill("armlock", "Arm Lock", "disarm", "foe", "The enemy can't attack on its next turn.", .5, cooldown=3, look="blunt")
TOSS = Skill("toss", "Throw", "toss", "foe", "Throws the enemy behind you. Falling deals extra damage.", .6, cooldown=2, look="blunt")
CHI = Skill("chi", "Group Heal", "chi", "self", "Heals you and adjacent allies.", 1.2, cooldown=2, magic=True)
FLURRY = Skill("flurry", "Flurry", "hit", "foe", "A strong attack.", 1.6, cooldown=3, look="flurry")
PALM = Skill("palm", "Palm Strike", "shove", "foe", "Pushes the enemy back 2 tiles. Falls and crashes add damage.", .8, cooldown=2, look="blunt")
PRESSURE = Skill("pressure", "Pressure Point", "trip", "foe", "Delays the enemy's next turn.", .9, cooldown=2, look="blunt")
ROUND = Skill("round", "Roundhouse Kick", "sweep", "self", "Damages all adjacent enemies.", 1.1, cooldown=3)
HUNDRED = Skill("hundred", "Hundred Fists", "hit", "foe", "The strongest unarmed attack.", 2.3, cooldown=4, look="flurry")
# ---- Ranger
SHOOT = Skill("shoot", "Shoot", "hit", "foe", "Basic ranged attack. High ground adds range.", 1.0, 2, 5, True)
KNIFE = Skill("knife", "Knife", "hit", "foe", "Close-range attack.", .6, look="stab")
PIN = Skill("pin", "Pinning Shot", "pin", "foe", "The enemy can't move on its next turn.", .6, 2, 5, True, 2)
MARK = Skill("mark", "Mark Target", "mark", "foe", "The enemy takes 25% more damage until the end of its next turn.", 0, 1, 6, True, 2)
LONGSHOT = Skill("longshot", "Long Shot", "hit", "foe", "A strong long-range attack.", 1.3, 4, 8, True, 2)
VOLLEY = Skill("volley", "Volley", "blast", "tile", "Damages all enemies in the area.", .7, 2, 5, cooldown=3, area=1)
VENOMSHOT = Skill("venomshot", "Poison Arrow", "poison", "foe", "Deals 12% of max health a turn for 3 turns.", .7, 2, 5, True, 2)
LEGSHOT = Skill("legshot", "Leg Shot", "slow", "foe", "Reduces the enemy's Move by 2 on its next turn.", .9, 2, 5, True, 1)
PIERCE = Skill("pierce", "Piercing Shot", "hit", "foe", "A strong ranged attack.", 1.7, 2, 6, True, 3)
ARROWS = Skill("arrows", "Arrow Storm", "blast", "tile", "Damages all enemies in the area.", 1.3, 2, 6, cooldown=5, area=2)
# ---- Enemies
BOLT = Skill("bolt", "Shoot", "hit", "foe", "Basic ranged attack.", 1.0, 2, 4, True)
KICK = Skill("kick", "Kick", "hit", "foe", "Close-range attack.", .5, look="blunt")
STRIP = Skill("strip", "Strip Copper", "strip", "mast", "Steals 1 copper from the mast.", look="blunt")
SWING = Skill("swing", "Wide Swing", "sweep", "self", "Damages all adjacent enemies.", .8, cooldown=2)
BITE = Skill("bite", "Bite", "hit", "foe", "Basic attack.", 1.0, look="bite")
DRAG = Skill("drag", "Leg Bite", "pin", "foe", "The enemy can't move on its next turn.", .6, cooldown=3, look="bite")
GORE = Skill("gore", "Gore", "hit", "foe", "Basic attack.", 1.0, look="blunt")
CHARGE = Skill("charge", "Charge", "shove", "foe", "Pushes the enemy back 2 tiles. Falls and crashes add damage.", .7, cooldown=2, look="blunt")
SNIPE = Skill("snipe", "Long Shot", "hit", "foe", "Long-range attack.", 1.0, 3, 6, True)
CROSS_OUT = Skill("cross", "Cross Out", "cross", "foe", "Removes one skill from everyone and damages one target.", 0, 1, 4, look="ink")
# ---- What the three of them have left on the Copper Hill. He can't take these, and they work once.
LAST_SKILLS = {
    "hugo": Skill("save", "Save", "save", "other", "Hugo takes the next hit for an ally.", 0, 1, 5, cooldown=99),
    "wyatt": Skill("rope", "Rope", "rope", "other", "Pulls an ally to you. They can't be targeted until their next turn.", 0, 2, 7, cooldown=99),
    "oliver": Skill("light", "Bright Light", "light", "foe", "Blinds the enemy. It loses its next turn.", 0, 1, 5, cooldown=99),
}
LAST_STAND = (
    Skill("radio", "Throw the Radio", "throw", "self", "Saves the radio."),
    Skill("map", "Throw Wyatt's Map", "throw", "self", "Saves Wyatt's map."),
    Skill("journal", "Throw Oliver's Journal", "throw", "self", "Saves Oliver's journal."),
)


@dataclass(frozen=True)
class Job:
    name: str
    hp: int
    atk: int
    mag: int
    dfn: int
    res: int
    speed: int
    move: int
    climb: int
    trait: str
    trait_text: str
    skills: tuple               # (class level, skill)
    grow: tuple = (3, 1, 0)     # health, attack and magic for each level


LEARN = (1, 1, 2, 3, 4, 5, 8, 11, 15, 20)          # the class level for each of a class's ten skills


def _row(*skills):
    return tuple(zip(LEARN, skills, strict=True))


JOBS = {j.name: j for j in (
    Job("Knight", 56, 16, 6, 15, 5, 9, 4, 1, "front", "Take 15% less damage from the front.",
        _row(STRIKE, SHOVE, BRACE, CHALLENGE, HEAVY, GUARD, WIDE, BASH, CRY, CHAMPION)),
    Job("Cleric", 44, 13, 13, 5, 15, 11, 4, 1, "aura", "Heals adjacent allies for 8% health at the start of your turn.",
        _row(STAFF, MEND, WARD, RAISE, CLEANSE, BLESS, HOLY, CIRCLE, AEGIS, MIRACLE), (3, 0, 1)),
    Job("Wanderer", 47, 17, 6, 5, 5, 13, 5, 2, "sure", "Water doesn't slow your movement.",
        _row(SLASH, THROW, TRIP, RUN, WIND, SWAP, SAND, DASH, TWIN, WHIRL)),
    Job("Assassin", 42, 18, 6, 0, 5, 14, 4, 2, "back", "Deal 25% more damage from behind.",
        _row(STAB, BACKSTAB, POISON, VANISH, BEHIND, FINISH, DAGGER, CRIPPLE, VENOM, ASSASSINATE)),
    Job("Mage", 38, 9, 17, 0, 15, 10, 4, 1, "pierce", "Your spells ignore cover.",
        _row(FIREBOLT, BURN, FROST, LIGHTNING, BLAST, FOCUS, SPIKE, BARRIER, STORM, METEOR), (2, 0, 1)),
    Job("Engineer", 48, 15, 11, 10, 5, 9, 4, 1, "ready", "Start each fight with a shield worth 25% of your health.",
        _row(WRENCH, BUILD, BOLTGUN, PATCH, BOMB, LIFT, FIREBOMB, KIT, NET, CANNON), (3, 1, 1)),
    Job("Monk", 51, 16, 11, 5, 10, 12, 4, 2, "counter", "Counterattack adjacent enemies for 40% damage.",
        _row(PUNCH, LEGLOCK, ARMLOCK, TOSS, CHI, FLURRY, PALM, PRESSURE, ROUND, HUNDRED), (3, 1, 1)),
    Job("Ranger", 42, 16, 6, 5, 5, 12, 4, 1, "high", "Each level of high ground adds 25% damage, not 15%.",
        _row(SHOOT, KNIFE, PIN, MARK, LONGSHOT, VOLLEY, VENOMSHOT, LEGSHOT, PIERCE, ARROWS)),
)}
BY_ID = {s.id: s for j in JOBS.values() for _, s in j.skills}


def facts(sk, u):
    """Range, potency, damage and cooldown, for one person. Potency 100 is a normal attack."""
    out = ["Self" if sk.target == "self" else f"Range {sk.rmax}" if sk.rmin <= 1 else f"Range {sk.rmin}-{sk.rmax}"]
    if sk.area:
        out.append(f"Area {2 * sk.area * (sk.area + 1) + 1}")
    if sk.power:
        n = round((u.mag if sk.magic else u.atk) * sk.power)
        out.append(f"Potency {round(sk.power * 100)}")
        out.append(f"Heal {n}" if sk.kind in ("heal", "cleanse", "chi") else f"Shield {n}" if sk.kind in ("ward", "aegis") else f"{'Magic damage' if sk.magic else 'Damage'} {n}")
    if sk.cooldown:
        out.append(f"Cooldown {sk.cooldown}")
    return out
