"""Every skill and class in the game. Text says what a skill does and how much. {n} is filled in."""
from dataclasses import dataclass

from .rules import Skill

# ---- Knight
STRIKE = Skill("strike", "Strike", "hit", "foe", "Hits an enemy next to you.", 1.0)
SHOVE = Skill("shove", "Shove", "shove", "foe",
              "Hits lightly and pushes an enemy back 2 tiles. Falls and crashes do extra damage.", .45)
CHALLENGE = Skill("challenge", "Challenge", "challenge", "foe",
                  "An enemy within 3 tiles can only attack you on its next turn.", 0, 1, 3, cooldown=2)
BRACE = Skill("brace", "Brace", "brace", "self", "You take 50% less damage until your next turn.")
HEAVY = Skill("heavy", "Heavy Blow", "hit", "foe", "Does 150% damage to an enemy next to you.", 1.5, cooldown=2)
GUARD = Skill("guard", "Protect", "guard", "self", "Allies next to you take 30% less damage until your next turn.", cooldown=1)
# ---- Cleric
STAFF = Skill("staff", "Staff", "hit", "foe", "Does 80% damage to an enemy next to you.", .8)
MEND = Skill("mend", "Heal", "heal", "ally", "Restores {n} health to you or an ally within 3 tiles.", 1.7, 1, 3, cooldown=1, magic=True)
WARD = Skill("ward", "Shield", "ward", "ally", "Blocks the next {n} damage to you or an ally within 3 tiles.", 1.2, 1, 3, cooldown=2, magic=True)
RAISE = Skill("raise", "Revive", "raise", "down", "Brings back a fallen ally next to you with 40% health.", cooldown=3)
CLEANSE = Skill("cleanse", "Cleanse", "cleanse", "ally", "Restores {n} health and removes poison and other harmful effects. Range 3.", .8, 1, 3, cooldown=1, magic=True)
BLESS = Skill("bless", "Blessing", "bless", "other", "An ally within 3 tiles does 25% more damage on their next turn.", 0, 1, 3, cooldown=1)
# ---- Wanderer
SLASH = Skill("slash", "Slash", "hit", "foe", "Hits an enemy next to you.", 1.0)
THROW = Skill("throw_knife", "Throw Knife", "hit", "foe", "Does 70% damage to an enemy 2 or 3 tiles away.", .7, 2, 3, True)
TRIP = Skill("trip", "Trip", "trip", "foe", "Does 50% damage. The enemy's next turn comes later.", .5, cooldown=2)
RUN = Skill("run", "Hit and Run", "run", "foe", "Does 80% damage. You can move again afterwards.", .8, cooldown=2)
WIND = Skill("wind", "Second Wind", "wind", "self", "Restores 30% of your health.", cooldown=4)
SWAP = Skill("swap", "Swap Places", "swap", "other", "You and an ally within 4 tiles trade places.", 0, 1, 4, cooldown=2)
# ---- Assassin
STAB = Skill("stab", "Stab", "hit", "foe", "Hits an enemy next to you.", 1.0)
BACKSTAB = Skill("backstab", "Backstab", "backstab", "foe", "Does 80% damage, or 200% from behind.", .8, cooldown=1)
POISON = Skill("poison", "Poison Blade", "poison", "foe", "Does 60% damage, then 6 damage at the start of its next 3 turns.", .6, cooldown=2)
VANISH = Skill("vanish", "Hide", "vanish", "self", "Enemies can't target you until your next turn.", cooldown=3)
BEHIND = Skill("behind", "Step Behind", "behind", "foe", "Moves you behind an enemy within 4 tiles and does 70% damage.", .7, 1, 4, cooldown=3)
FINISH = Skill("finish", "Finish Off", "finish", "foe", "Does 90% damage, or 180% if the enemy is under half health.", .9, cooldown=2)
# ---- Mage
FIREBOLT = Skill("firebolt", "Fire Bolt", "hit", "foe", "Hits an enemy up to 4 tiles away with magic.", 1.0, 1, 4, True, magic=True)
BURN = Skill("burn", "Burning Ground", "fire", "tile", "Sets a tile and the 4 around it on fire for 2 rounds. Starting a turn in fire does 8 damage.", 0, 1, 4, cooldown=2, area=1)
FROST = Skill("frost", "Frost", "slow", "foe", "Does 70% magic damage. The enemy moves 2 tiles less on its next turn. Range 4.", .7, 1, 4, True, 1, magic=True)
LIGHTNING = Skill("lightning", "Lightning", "lightning", "foe", "Does 120% magic damage, or 180% to anyone standing in water. Range 5.", 1.2, 1, 5, cooldown=2, magic=True)
BLAST = Skill("blast", "Fire Blast", "blast", "tile", "Does 80% magic damage to enemies on a tile and the 4 around it. Range 4.", .8, 1, 4, cooldown=2, magic=True, area=1)
FOCUS = Skill("focus", "Focus", "focus", "self", "Your next damage spell does 60% more.", cooldown=1)
# ---- Engineer
WRENCH = Skill("wrench", "Wrench", "hit", "foe", "Hits an enemy next to you.", 1.0)
BUILD = Skill("build", "Build Cover", "build", "tile", "Puts a crate on an empty tile within 2. It blocks the way and gives cover.", 0, 1, 2, cooldown=1)
BOLTGUN = Skill("boltgun", "Bolt Gun", "hit", "foe", "Does 80% damage to an enemy 2 to 4 tiles away.", .8, 2, 4, True)
PATCH = Skill("patch", "Patch Up", "heal", "ally", "Restores {n} health to you or an ally next to you.", 1.6, 1, 1, cooldown=1, magic=True)
BOMB = Skill("bomb", "Bomb", "blast", "tile", "Does 90% damage to enemies on a tile and the 4 around it. Destroys crates and rocks. Range 3.", .9, 2, 3, cooldown=3, area=1)
LIFT = Skill("lift", "Raise Ground", "lift", "tile", "Raises a tile within 3 by 1 level, along with anyone on it.", 0, 0, 3, cooldown=2)
# ---- Monk
PUNCH = Skill("punch", "Punch", "hit", "foe", "Hits an enemy next to you.", 1.0)
LEGLOCK = Skill("leglock", "Leg Lock", "pin", "foe", "Does 50% damage. The enemy can't move on its next turn.", .5, cooldown=1)
ARMLOCK = Skill("armlock", "Arm Lock", "disarm", "foe", "Does 50% damage. The enemy can't attack on its next turn.", .5, cooldown=3)
TOSS = Skill("toss", "Throw", "toss", "foe", "Does 60% damage and throws an enemy to the tile behind you. Falls do extra damage.", .6, cooldown=2)
CHI = Skill("chi", "Calm", "chi", "self", "Restores {n} health to you and allies next to you.", 1.2, cooldown=2, magic=True)
FLURRY = Skill("flurry", "Flurry", "hit", "foe", "Does 160% damage to an enemy next to you.", 1.6, cooldown=3)
# ---- Ranger
SHOOT = Skill("shoot", "Shoot", "hit", "foe", "Hits an enemy 2 to 5 tiles away. High ground adds range.", 1.0, 2, 5, True)
KNIFE = Skill("knife", "Knife", "hit", "foe", "Does 60% damage to an enemy next to you.", .6)
PIN = Skill("pin", "Pinning Shot", "pin", "foe", "Does 60% damage. The enemy can't move on its next turn.", .6, 2, 5, True, 2)
MARK = Skill("mark", "Mark Target", "mark", "foe", "The enemy takes 25% more damage until its next turn ends.", 0, 1, 6, True, 2)
LONGSHOT = Skill("longshot", "Long Shot", "hit", "foe", "Does 130% damage to an enemy 4 to 8 tiles away.", 1.3, 4, 8, True, 2)
VOLLEY = Skill("volley", "Volley", "blast", "tile", "Does 70% damage to enemies on a tile and the 4 around it. Range 5.", .7, 2, 5, cooldown=3, area=1)
# ---- Enemies
BOLT = Skill("bolt", "Shoot", "hit", "foe", "Hits an enemy 2 to 4 tiles away.", 1.0, 2, 4, True)
KICK = Skill("kick", "Kick", "hit", "foe", "Does 50% damage to an enemy next to you.", .5)
STRIP = Skill("strip", "Strip Copper", "strip", "mast", "Takes 1 copper off the mast.")
SWING = Skill("swing", "Wide Swing", "sweep", "self", "Does 80% damage to everyone next to him.", .8, cooldown=2)
CROSS_OUT = Skill("cross", "Cross Out", "cross", "foe", "Removes a skill from everyone and damages one of them.", 0, 1, 4)
LAST_STAND = (
    Skill("radio", "Throw the Radio", "throw", "self", "Saves the radio. Whoever finds it can hear the broadcast."),
    Skill("map", "Throw Wyatt's Map", "throw", "self", "Saves the map. It shows where the relays are."),
    Skill("journal", "Throw Oliver's Journal", "throw", "self", "Saves the journal. Oliver wrote down what happened."),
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
    Job("Knight", 56, 16, 6, 15, 5, 9, 4, 1, "front", "Takes 15% less damage from the front.",
        _row(STRIKE, SHOVE, BRACE, CHALLENGE, HEAVY, GUARD)),
    Job("Cleric", 44, 13, 13, 5, 15, 11, 4, 1, "aura", "Allies next to you restore 4 health when your turn starts.",
        _row(STAFF, MEND, WARD, RAISE, CLEANSE, BLESS), (3, 0, 1)),
    Job("Wanderer", 47, 17, 6, 5, 5, 13, 5, 2, "sure", "Water doesn't slow you down.",
        _row(SLASH, THROW, TRIP, RUN, WIND, SWAP)),
    Job("Assassin", 42, 18, 6, 0, 5, 14, 4, 2, "back", "Hits from behind do 25% more damage.",
        _row(STAB, BACKSTAB, POISON, VANISH, BEHIND, FINISH)),
    Job("Mage", 38, 9, 17, 0, 15, 10, 4, 1, "pierce", "Cover doesn't protect anyone from your spells.",
        _row(FIREBOLT, BURN, FROST, LIGHTNING, BLAST, FOCUS), (2, 0, 1)),
    Job("Engineer", 48, 15, 11, 10, 5, 9, 4, 1, "ready", "Starts every fight with a 12 health shield.",
        _row(WRENCH, BUILD, BOLTGUN, PATCH, BOMB, LIFT), (3, 1, 1)),
    Job("Monk", 51, 16, 11, 5, 10, 12, 4, 2, "counter", "Hits back for 40% damage when an enemy next to you attacks.",
        _row(PUNCH, LEGLOCK, ARMLOCK, TOSS, CHI, FLURRY), (3, 1, 1)),
    Job("Ranger", 42, 16, 6, 5, 5, 12, 4, 1, "high", "High ground adds 25% damage a level, up from 15%.",
        _row(SHOOT, KNIFE, PIN, MARK, LONGSHOT, VOLLEY)),
)}
BY_ID = {s.id: s for j in JOBS.values() for _, s in j.skills}
