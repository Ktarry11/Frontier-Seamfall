"""Every skill and class in the game.

The screen writes range, potency, damage and cooldown from the numbers here, so text only says what else a skill does."""
from dataclasses import dataclass

from .rules import Skill

# ---- Knight
STRIKE = Skill("strike", "Strike", "hit", "foe", "Basic attack.", 1.0)
SHOVE = Skill("shove", "Shove", "shove", "foe",
              "Pushes the enemy back 2 tiles. Falls and crashes add damage.", .45)
CHALLENGE = Skill("challenge", "Challenge", "challenge", "foe",
                  "The enemy can only attack you on its next turn.", 0, 1, 3, cooldown=2)
BRACE = Skill("brace", "Brace", "brace", "self", "Take 50% less damage until your next turn.")
HEAVY = Skill("heavy", "Heavy Blow", "hit", "foe", "A strong attack.", 1.5, cooldown=2)
GUARD = Skill("guard", "Protect", "guard", "self", "Adjacent allies take 30% less damage until your next turn.", cooldown=1)
# ---- Cleric
STAFF = Skill("staff", "Staff", "hit", "foe", "Basic attack.", .8)
MEND = Skill("mend", "Heal", "heal", "ally", "Heals one ally or yourself.", 1.7, 1, 3, cooldown=1, magic=True)
WARD = Skill("ward", "Shield", "ward", "ally", "Absorbs damage for one ally or yourself.", 1.2, 1, 3, cooldown=2, magic=True)
RAISE = Skill("raise", "Revive", "raise", "down", "Revives a fallen ally with 40% health.", cooldown=3)
CLEANSE = Skill("cleanse", "Cleanse", "cleanse", "ally", "Heals and removes all harmful effects.", .8, 1, 3, cooldown=1, magic=True)
BLESS = Skill("bless", "Blessing", "bless", "other", "An ally deals 25% more damage on their next turn.", 0, 1, 3, cooldown=1)
# ---- Wanderer
SLASH = Skill("slash", "Slash", "hit", "foe", "Basic attack.", 1.0)
THROW = Skill("throw_knife", "Throw Knife", "hit", "foe", "Ranged attack.", .7, 2, 3, True)
TRIP = Skill("trip", "Trip", "trip", "foe", "Delays the enemy's next turn.", .5, cooldown=2)
RUN = Skill("run", "Hit and Run", "run", "foe", "You can move again after attacking.", .8, cooldown=2)
WIND = Skill("wind", "Second Wind", "wind", "self", "Restores 30% of your max health.", cooldown=4)
SWAP = Skill("swap", "Swap Places", "swap", "other", "Swaps places with an ally.", 0, 1, 4, cooldown=2)
# ---- Assassin
STAB = Skill("stab", "Stab", "hit", "foe", "Basic attack.", 1.0)
BACKSTAB = Skill("backstab", "Backstab", "backstab", "foe", "Potency 200 from behind.", .8, cooldown=1)
POISON = Skill("poison", "Poison Blade", "poison", "foe", "Poisons for 6 damage a turn for 3 turns.", .6, cooldown=2)
VANISH = Skill("vanish", "Hide", "vanish", "self", "Enemies can't target you until your next turn.", cooldown=3)
BEHIND = Skill("behind", "Step Behind", "behind", "foe", "Teleports you behind the enemy, then attacks.", .7, 1, 4, cooldown=3)
FINISH = Skill("finish", "Finisher", "finish", "foe", "Potency 180 if the enemy is below 50% health.", .9, cooldown=2)
# ---- Mage
FIREBOLT = Skill("firebolt", "Fire Bolt", "hit", "foe", "Basic ranged attack.", 1.0, 1, 4, True, magic=True)
BURN = Skill("burn", "Burning Ground", "fire", "tile", "Burns for 2 rounds. Deals 8 damage at the start of a turn.", 0, 1, 4, cooldown=2, area=1)
FROST = Skill("frost", "Frost", "slow", "foe", "Reduces the enemy's Move by 2 on its next turn.", .7, 1, 4, True, 1, magic=True)
LIGHTNING = Skill("lightning", "Lightning", "lightning", "foe", "Potency 180 if the enemy is in water.", 1.2, 1, 5, cooldown=2, magic=True)
BLAST = Skill("blast", "Fire Blast", "blast", "tile", "Damages all enemies in the area.", .8, 1, 4, cooldown=2, magic=True, area=1)
FOCUS = Skill("focus", "Focus", "focus", "self", "Your next damage spell deals 60% more.", cooldown=1)
# ---- Engineer
WRENCH = Skill("wrench", "Wrench", "hit", "foe", "Basic attack.", 1.0)
BUILD = Skill("build", "Build Cover", "build", "tile", "Places a crate that blocks movement and gives cover.", 0, 1, 2, cooldown=1)
BOLTGUN = Skill("boltgun", "Bolt Gun", "hit", "foe", "Ranged attack.", .8, 2, 4, True)
PATCH = Skill("patch", "Patch Up", "heal", "ally", "Heals one ally or yourself.", 1.6, 1, 1, cooldown=1, magic=True)
BOMB = Skill("bomb", "Bomb", "blast", "tile", "Damages all enemies in the area. Destroys crates and rocks.", .9, 2, 3, cooldown=3, area=1)
LIFT = Skill("lift", "Raise Ground", "lift", "tile", "Raises a tile and anyone on it by 1 height.", 0, 0, 3, cooldown=2)
# ---- Monk
PUNCH = Skill("punch", "Punch", "hit", "foe", "Basic attack.", 1.0)
LEGLOCK = Skill("leglock", "Leg Lock", "pin", "foe", "The enemy can't move on its next turn.", .5, cooldown=1)
ARMLOCK = Skill("armlock", "Arm Lock", "disarm", "foe", "The enemy can't attack on its next turn.", .5, cooldown=3)
TOSS = Skill("toss", "Throw", "toss", "foe", "Throws the enemy behind you. Falling deals extra damage.", .6, cooldown=2)
CHI = Skill("chi", "Group Heal", "chi", "self", "Heals you and adjacent allies.", 1.2, cooldown=2, magic=True)
FLURRY = Skill("flurry", "Flurry", "hit", "foe", "A strong attack.", 1.6, cooldown=3)
# ---- Ranger
SHOOT = Skill("shoot", "Shoot", "hit", "foe", "Basic ranged attack. High ground adds range.", 1.0, 2, 5, True)
KNIFE = Skill("knife", "Knife", "hit", "foe", "Close-range attack.", .6)
PIN = Skill("pin", "Pinning Shot", "pin", "foe", "The enemy can't move on its next turn.", .6, 2, 5, True, 2)
MARK = Skill("mark", "Mark Target", "mark", "foe", "The enemy takes 25% more damage until the end of its next turn.", 0, 1, 6, True, 2)
LONGSHOT = Skill("longshot", "Long Shot", "hit", "foe", "A strong long-range attack.", 1.3, 4, 8, True, 2)
VOLLEY = Skill("volley", "Volley", "blast", "tile", "Damages all enemies in the area.", .7, 2, 5, cooldown=3, area=1)
# ---- Enemies
BOLT = Skill("bolt", "Shoot", "hit", "foe", "Basic ranged attack.", 1.0, 2, 4, True)
KICK = Skill("kick", "Kick", "hit", "foe", "Close-range attack.", .5)
STRIP = Skill("strip", "Strip Copper", "strip", "mast", "Steals 1 copper from the mast.")
SWING = Skill("swing", "Wide Swing", "sweep", "self", "Damages all adjacent enemies.", .8, cooldown=2)
BITE = Skill("bite", "Bite", "hit", "foe", "Basic attack.", 1.0)
DRAG = Skill("drag", "Leg Bite", "pin", "foe", "The enemy can't move on its next turn.", .6, cooldown=3)
GORE = Skill("gore", "Gore", "hit", "foe", "Basic attack.", 1.0)
CHARGE = Skill("charge", "Charge", "shove", "foe", "Pushes the enemy back 2 tiles. Falls and crashes add damage.", .7, cooldown=2)
SNIPE = Skill("snipe", "Long Shot", "hit", "foe", "Long-range attack.", 1.0, 3, 6, True)
CROSS_OUT = Skill("cross", "Cross Out", "cross", "foe", "Removes one skill from everyone and damages one target.", 0, 1, 4)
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


def _row(*skills):
    return tuple(zip((1, 1, 2, 3, 4, 5), skills))


JOBS = {j.name: j for j in (
    Job("Knight", 56, 16, 6, 15, 5, 9, 4, 1, "front", "Take 15% less damage from the front.",
        _row(STRIKE, SHOVE, BRACE, CHALLENGE, HEAVY, GUARD)),
    Job("Cleric", 44, 13, 13, 5, 15, 11, 4, 1, "aura", "Heals adjacent allies for 4 at the start of your turn.",
        _row(STAFF, MEND, WARD, RAISE, CLEANSE, BLESS), (3, 0, 1)),
    Job("Wanderer", 47, 17, 6, 5, 5, 13, 5, 2, "sure", "Water doesn't slow your movement.",
        _row(SLASH, THROW, TRIP, RUN, WIND, SWAP)),
    Job("Assassin", 42, 18, 6, 0, 5, 14, 4, 2, "back", "Deal 25% more damage from behind.",
        _row(STAB, BACKSTAB, POISON, VANISH, BEHIND, FINISH)),
    Job("Mage", 38, 9, 17, 0, 15, 10, 4, 1, "pierce", "Your spells ignore cover.",
        _row(FIREBOLT, BURN, FROST, LIGHTNING, BLAST, FOCUS), (2, 0, 1)),
    Job("Engineer", 48, 15, 11, 10, 5, 9, 4, 1, "ready", "Start each fight with a 12 health shield.",
        _row(WRENCH, BUILD, BOLTGUN, PATCH, BOMB, LIFT), (3, 1, 1)),
    Job("Monk", 51, 16, 11, 5, 10, 12, 4, 2, "counter", "Counterattack adjacent enemies for 40% damage.",
        _row(PUNCH, LEGLOCK, ARMLOCK, TOSS, CHI, FLURRY), (3, 1, 1)),
    Job("Ranger", 42, 16, 6, 5, 5, 12, 4, 1, "high", "Each level of high ground adds 25% damage, not 15%.",
        _row(SHOOT, KNIFE, PIN, MARK, LONGSHOT, VOLLEY)),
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
        out.append(f"Heal {n}" if sk.kind in ("heal", "cleanse", "chi") else f"Shield {n}" if sk.kind == "ward" else f"{'Magic damage' if sk.magic else 'Damage'} {n}")
    if sk.cooldown:
        out.append(f"Cooldown {sk.cooldown}")
    return out
