"""Every skill and class in the game.

The screen writes range, potency, damage and cooldown from the numbers here, so text only says what else a skill does."""
from dataclasses import dataclass

from . import masters, secrets
from .rules import AIMED, Skill

# what a skill can be used with
SWORDS = ("sword", "axe", "mace", "spear", "greatsword", "greataxe", "hammer", "halberd")
BLADES, SHOTS = ("sword", "dagger", "axe"), ("bow", "gun", "rifle")
# ---- Knight
STRIKE = Skill("strike", "Attack", "hit", "foe", "Attacks with your weapon.", 1.0)
SHOVE = Skill("shove", "Shove", "shove", "foe",
              "Pushes the enemy back 2 tiles. Falls and crashes add damage.", .45, look="blunt")
CHALLENGE = Skill("challenge", "Challenge", "challenge", "foe",
                  "The enemy can only attack you on its next turn.", 0, 1, 3, cooldown=2)
BRACE = Skill("brace", "Brace", "brace", "self", "Take 50% less damage until your next turn.")
HEAVY = Skill("heavy", "Heavy Blow", "hit", "foe", "A strong attack.", 1.5, cooldown=2, look="heavy", needs=SWORDS)
GUARD = Skill("guard", "Protect", "guard", "self", "Adjacent allies take 30% less damage until your next turn.", cooldown=1)
WIDE = Skill("wide", "Wide Slash", "blast", "tile", "Damages the 3 tiles in front of you.", .9, cooldown=2, area=1, shape="wide", look="slash", needs=BLADES)
BASH = Skill("bash", "Shield Bash", "disarm", "foe", "The enemy can't attack on its next turn.", .7, cooldown=3, look="blunt", needs=SWORDS)
CRY = Skill("cry", "Battle Cry", "rally", "self", "You and allies within 2 tiles deal 25% more damage next turn.", cooldown=4)
CHAMPION = Skill("champion", "Champion's Blow", "hit", "foe", "The strongest sword attack.", 2.2, cooldown=4, look="heavy", needs=SWORDS)
# ---- Cleric
STAFF = Skill("staff", "Attack", "hit", "foe", "Attacks with your weapon.", .8, look="blunt")
MEND = Skill("mend", "Heal", "heal", "ally", "Heals one ally or yourself.", 1.7, 1, 3, cooldown=1, magic=True)
WARD = Skill("ward", "Shield", "ward", "ally", "Absorbs damage for one ally or yourself.", 1.2, 1, 3, cooldown=2, magic=True)
RAISE = Skill("raise", "Revive", "raise", "down", "Revives a fallen ally with 40% health.", cooldown=3)
CLEANSE = Skill("cleanse", "Cleanse", "cleanse", "ally", "Heals and removes all harmful effects.", .8, 1, 3, cooldown=1, magic=True)
BLESS = Skill("bless", "Blessing", "bless", "other", "An ally deals 25% more damage on their next turn.", 0, 1, 3, cooldown=1)
HOLY = Skill("holy", "Light Bolt", "hit", "foe", "Ranged magic attack.", .9, 1, 4, True, magic=True, look="light")
CIRCLE = Skill("circle", "Healing Circle", "healarea", "tile", "Heals allies in a 3x3 square.", 1.4, 0, 3, cooldown=3, magic=True, area=1, shape="square")
AEGIS = Skill("aegis", "Sanctuary", "aegis", "self", "Shields you and allies within 2 tiles.", 1.0, cooldown=4, magic=True)
MIRACLE = Skill("miracle", "Miracle", "raise", "down", "Revives a fallen ally with full health.", 0, 1, 3, cooldown=6)
# ---- Wanderer
SLASH = Skill("slash", "Attack", "hit", "foe", "Attacks with your weapon.", 1.0)
THROW = Skill("throw_knife", "Throw Knife", "hit", "foe", "Ranged attack.", .7, 2, 3, True, look="knife")
TRIP = Skill("trip", "Trip", "trip", "foe", "Delays the enemy's next turn.", .5, cooldown=2)
RUN = Skill("run", "Hit and Run", "run", "foe", "You can move again after attacking.", .8, cooldown=2, look="slash")
WIND = Skill("wind", "Second Wind", "wind", "self", "Restores 30% of your max health.", cooldown=4)
SWAP = Skill("swap", "Swap Places", "swap", "other", "Swaps places with an ally.", 0, 1, 4, cooldown=2)
SAND = Skill("sand", "Sand Throw", "disarm", "foe", "The enemy can't attack on its next turn.", .3, 1, 2, cooldown=3, look="sand")
DASH = Skill("dash", "Dash Strike", "behind", "foe", "Teleports you behind the enemy, then attacks.", 1.0, 1, 5, cooldown=3, look="stab")
TWIN = Skill("twin", "Twin Slash", "hit", "foe", "A strong attack.", 1.7, cooldown=3, needs=BLADES)
WHIRL = Skill("whirl", "Whirlwind", "sweep", "self", "Damages all adjacent enemies.", 1.5, cooldown=4, needs=BLADES)
# ---- Assassin
STAB = Skill("stab", "Attack", "hit", "foe", "Attacks with your weapon.", 1.0, look="stab")
BACKSTAB = Skill("backstab", "Backstab", "backstab", "foe", "Potency 200 from behind.", .8, cooldown=1, look="stab", needs=BLADES)
POISON = Skill("poison", "Poison Blade", "poison", "foe", "Deals 12% of max health a turn for 3 turns.", .6, cooldown=2, look="poison", needs=BLADES)
VANISH = Skill("vanish", "Hide", "vanish", "self", "Enemies can't target you until your next turn.", cooldown=3)
BEHIND = Skill("behind", "Step Behind", "behind", "foe", "Teleports you behind the enemy, then attacks.", .7, 1, 4, cooldown=3, look="stab", needs=BLADES)
FINISH = Skill("finish", "Finisher", "finish", "foe", "Potency 180 if the enemy is below 50% health.", .9, cooldown=2, look="stab", needs=BLADES)
DAGGER = Skill("dagger", "Throw Dagger", "hit", "foe", "Ranged attack.", .8, 2, 4, True, look="knife")
CRIPPLE = Skill("cripple", "Cripple", "slow", "foe", "Reduces the enemy's Move by 2 on its next turn.", .9, cooldown=2, needs=BLADES)
VENOM = Skill("venom", "Deadly Poison", "poison", "foe", "Deals 12% of max health a turn for 3 turns.", 1.1, cooldown=4, look="poison", needs=BLADES)
ASSASSINATE = Skill("assassinate", "Assassinate", "finish", "foe", "Potency 280 if the enemy is below 50% health.", 1.4, cooldown=5, look="stab", needs=BLADES)
# ---- Mage
FIREBOLT = Skill("firebolt", "Fire Bolt", "hit", "foe", "Basic ranged attack.", 1.0, 1, 4, True, magic=True)
BURN = Skill("burn", "Burning Ground", "fire", "tile", "Burns for 2 rounds. Deals 16% of max health each turn.", 0, 1, 4, cooldown=2, area=1)
FROST = Skill("frost", "Frost", "slow", "foe", "Reduces the enemy's Move by 2 on its next turn.", .7, 1, 4, True, 1, magic=True, look="ice")
LIGHTNING = Skill("lightning", "Lightning", "lightning", "foe", "Potency 180 if the enemy is in water.", 1.2, 1, 5, cooldown=2, magic=True, look="bolt")
BLAST = Skill("blast", "Fire Blast", "blast", "tile", "Damages all enemies in the area.", .8, 1, 4, cooldown=2, magic=True, area=1)
FOCUS = Skill("focus", "Focus", "focus", "self", "Your next damage spell deals 60% more.", cooldown=1)
SPIKE = Skill("spike", "Ice Spikes", "blast", "tile", "Damages all enemies in a line of 4.", 1.2, cooldown=2, magic=True, area=4, shape="line", look="ice")
BARRIER = Skill("barrier", "Magic Shield", "ward", "ally", "Absorbs damage for one ally or yourself.", 1.3, 1, 3, cooldown=3, magic=True)
STORM = Skill("storm", "Thunderstorm", "blast", "tile", "Damages all enemies in an X.", 1.2, 1, 5, cooldown=4, magic=True, area=2, shape="x", look="bolt")
METEOR = Skill("meteor", "Meteor", "blast", "tile", "Damages all enemies in a 3x3 square.", 1.9, 1, 6, cooldown=5, magic=True, area=1, shape="square", look="meteor")
# ---- Engineer
WRENCH = Skill("wrench", "Attack", "hit", "foe", "Attacks with your weapon.", 1.0, look="blunt")
BUILD = Skill("build", "Build Cover", "build", "tile", "Places a crate that blocks movement and gives cover.", 0, 1, 2, cooldown=1)
BOLTGUN = Skill("boltgun", "Bolt Gun", "hit", "foe", "Ranged attack.", .8, 2, 4, True, look="arrow")
PATCH = Skill("patch", "Patch Up", "heal", "ally", "Heals one ally or yourself.", 1.6, 1, 1, cooldown=1, magic=True)
BOMB = Skill("bomb", "Bomb", "blast", "tile", "Damages all enemies in the area. Destroys crates and rocks.", .9, 2, 3, cooldown=3, area=1, look="bomb")
LIFT = Skill("lift", "Raise Ground", "lift", "tile", "Raises a tile and anyone on it by 1 height.", 0, 0, 3, cooldown=2)
FIREBOMB = Skill("firebomb", "Fire Bomb", "fire", "tile", "Burns for 2 rounds. Deals 16% of max health each turn.", 0, 1, 3, cooldown=3, area=1, look="bomb")
KIT = Skill("kit", "Repair Kit", "heal", "ally", "Heals one ally or yourself.", 2.4, 1, 2, cooldown=2, magic=True)
NET = Skill("net", "Net", "pin", "foe", "The enemy can't move on its next turn.", .5, 2, 4, True, 2, look="sand")
CANNON = Skill("cannon", "Cannon", "blast", "tile", "Damages all enemies in a line of 6.", 1.9, cooldown=5, area=6, shape="line", look="bomb")
# ---- Monk
PUNCH = Skill("punch", "Attack", "hit", "foe", "Attacks with your weapon.", 1.0, look="blunt")
LEGLOCK = Skill("leglock", "Leg Lock", "pin", "foe", "The enemy can't move on its next turn.", .5, cooldown=1, look="blunt")
ARMLOCK = Skill("armlock", "Arm Lock", "disarm", "foe", "The enemy can't attack on its next turn.", .5, cooldown=3, look="blunt")
TOSS = Skill("toss", "Throw", "toss", "foe", "Throws the enemy behind you. Falling deals extra damage.", .6, cooldown=2, look="blunt")
CHI = Skill("chi", "Group Heal", "chi", "self", "Heals you and adjacent allies.", 1.2, cooldown=2, magic=True)
FLURRY = Skill("flurry", "Flurry", "hit", "foe", "A strong attack.", 1.6, cooldown=3, look="flurry", needs=("fists",))
PALM = Skill("palm", "Palm Strike", "shove", "foe", "Pushes the enemy back 2 tiles. Falls and crashes add damage.", .8, cooldown=2, look="blunt")
PRESSURE = Skill("pressure", "Pressure Point", "trip", "foe", "Delays the enemy's next turn.", .9, cooldown=2, look="blunt")
ROUND = Skill("round", "Roundhouse Kick", "sweep", "self", "Damages all adjacent enemies.", 1.1, cooldown=3)
HUNDRED = Skill("hundred", "Hundred Fists", "hit", "foe", "The strongest unarmed attack.", 2.3, cooldown=4, look="flurry", needs=("fists",))
# ---- Ranger
SHOOT = Skill("shoot", "Attack", "hit", "foe", "Attacks with your weapon.", 1.0, 2, 5, True, needs=SHOTS)
KNIFE = Skill("knife", "Knife", "hit", "foe", "Close-range attack.", .6, look="stab")
PIN = Skill("pin", "Pinning Shot", "pin", "foe", "The enemy can't move on its next turn.", .6, 2, 5, True, 2, needs=SHOTS)
MARK = Skill("mark", "Mark Target", "mark", "foe", "The enemy takes 25% more damage until the end of its next turn.", 0, 1, 6, True, 2)
LONGSHOT = Skill("longshot", "Long Shot", "hit", "foe", "A strong long-range attack.", 1.3, 4, 8, True, 2, needs=SHOTS)
VOLLEY = Skill("volley", "Volley", "blast", "tile", "Damages all enemies in the area.", .7, 2, 5, cooldown=3, area=1, needs=SHOTS)
VENOMSHOT = Skill("venomshot", "Poison Arrow", "poison", "foe", "Deals 12% of max health a turn for 3 turns.", .7, 2, 5, True, 2, needs=SHOTS)
LEGSHOT = Skill("legshot", "Leg Shot", "slow", "foe", "Reduces the enemy's Move by 2 on its next turn.", .9, 2, 5, True, 1, needs=SHOTS)
PIERCE = Skill("pierce", "Piercing Shot", "blast", "tile", "Damages all enemies in a line of 6.", 1.4, cooldown=3, area=6, shape="line", look="arrow", needs=SHOTS)
ARROWS = Skill("arrows", "Arrow Storm", "blast", "tile", "Damages all enemies in the area.", 1.3, 2, 6, cooldown=5, area=2, needs=SHOTS)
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


LEARN = (1, 1, 2, 3, 4, 5, 7, 9, 11, 13, 16, 20)   # the class level for each of a class's twelve skills
# two more for each starter: one in the middle and one later on
MORE = {
    "Knight": (Skill("k_wave", "Shockwave", "blast", "tile", "Damages all enemies in a line of 3.", 1.3, cooldown=3, area=3, shape="line", look="heavy", needs=SWORDS),
               Skill("k_shout", "Taunt All", "blast", "self", "Enemies within 2 tiles can only attack you on their next turn.", 0, cooldown=4, area=2, also="challenged", look="blunt")),
    "Cleric": (Skill("c_ray", "Holy Ray", "blast", "tile", "Damages all enemies in a line of 5.", 1.2, cooldown=2, magic=True, area=5, shape="line", look="light"),
               Skill("c_mass", "Mass Heal", "healarea", "tile", "Heals allies in a big cross.", 1.3, 0, 4, cooldown=4, magic=True, area=2, shape="cross")),
    "Wanderer": (Skill("w_fan", "Knife Fan", "blast", "tile", "Spreads out in front of you.", .9, cooldown=3, area=2, shape="cone", look="knife"),
                 Skill("w_wind", "Tailwind", "haste", "other", "An ally's next turn comes sooner.", 0, 1, 3, cooldown=3)),
    "Assassin": (Skill("a_star", "Shadow Star", "blast", "self", "Damages all enemies in an X around you.", 1.1, cooldown=3, area=2, shape="x", look="slash", needs=BLADES),
                 Skill("a_smoke", "Smoke Bomb", "blast", "tile", "Enemies in a 3x3 square can't attack on their next turn.", .3, 1, 3, cooldown=5, area=1, shape="square", also="disarmed", look="sand")),
    "Mage": (Skill("m_nova", "Frost Nova", "blast", "self", "Enemies around you can't move on their next turn.", .9, cooldown=3, magic=True, area=1, shape="square", also="pinned", look="ice"),
             Skill("m_wall", "Wall of Fire", "fire", "tile", "Burns a line of 5 for 2 rounds. Deals 16% of max health.", 0, cooldown=3, area=5, shape="line")),
    "Engineer": (Skill("e_grid", "Shock Grid", "blast", "tile", "Damages and slows enemies in a cross.", .9, 1, 4, cooldown=3, magic=True, area=2, shape="cross", also="soaked", look="bolt"),
                 Skill("e_mist", "Medicine Bomb", "healarea", "tile", "Heals allies in a 3x3 square.", 1.5, 0, 4, cooldown=3, magic=True, area=1, shape="square")),
    "Monk": (Skill("mo_wave", "Chi Wave", "blast", "tile", "Damages all enemies in a line of 4.", 1.5, cooldown=2, magic=True, area=4, shape="line", look="light"),
             Skill("mo_calm", "Meditate", "wind", "self", "Restores 30% of your max health.", cooldown=4)),
    "Ranger": (Skill("r_fan", "Arrow Fan", "blast", "tile", "Spreads out in front of you.", .9, cooldown=3, area=3, shape="cone", look="arrow", needs=SHOTS),
               Skill("r_hide", "Camouflage", "vanish", "self", "Enemies can't target you until your next turn.", cooldown=4)),
}


def _row(*skills):
    mid, late = next(MORES)
    return tuple(zip(LEARN, (*skills[:6], mid, *skills[6:8], late, *skills[8:]), strict=True))


MORES = iter(MORE.values())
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
BASICS = ("strike", "slash", "stab", "staff", "wrench", "punch", "shoot")       # these go by the weapon you're holding
STARTERS = tuple(JOBS)


# ---- The intermediate classes. Twelve skills each, and a mechanic of their own.
LEARN_2 = (1, 1, 2, 3, 5, 7, 9, 11, 13, 15, 17, 20)
FOES_NEAR = "Damages the 3 tiles in front of you."
MORE_2 = iter((
    # Oathbearer
    (("o_wide", "Oath Sweep", "blast", "tile", FOES_NEAR, 1.2, dict(cooldown=2, area=1, shape="wide", look="slash")),
     ("o_care", "Vow of Care", "healarea", "tile", "Heals allies in a 3x3 square.", 1.4, 0, 3, dict(cooldown=3, magic=True, area=1, shape="square")),
     ("o_call", "Call to Arms", "rally", "self", "You and allies within 2 tiles deal 25% more damage next turn.", dict(cooldown=4)),
     ("o_pillar", "Path of Light", "blast", "tile", "Damages all enemies in a line of 6.", 1.8, dict(cooldown=4, magic=True, area=6, shape="line", look="light"))),
    # Tidecaller
    (("t_shell", "Water Shield", "ward", "ally", "Absorbs damage for one ally or yourself.", 1.5, 1, 4, dict(cooldown=2, magic=True)),
     ("t_ring", "Whirlpool", "blast", "tile", "Damages and slows enemies in a ring. The middle is safe.", 1.1, 0, 4, dict(cooldown=3, magic=True, area=1, shape="ring", also="soaked", look="water")),
     ("t_river", "River of Life", "healarea", "tile", "Heals allies in a line of 5.", 1.6, dict(cooldown=3, magic=True, area=5, shape="line")),
     ("t_mist", "Heavy Mist", "blast", "tile", "Enemies in the area can't attack on their next turn.", .3, 1, 4, dict(cooldown=5, magic=True, area=1, also="disarmed", look="water"))),
    # Veildancer
    (("v_fan", "Ribbon Fan", "blast", "tile", "Spreads out in front of you.", 1.1, dict(cooldown=2, area=2, shape="cone", look="slash")),
     ("v_trip", "Tangle", "trip", "foe", "Delays the enemy's next turn.", 1.0, 1, 3, dict(cooldown=2, look="slash")),
     ("v_star", "Starstep", "blast", "self", "Damages all enemies in an X around you.", 1.5, dict(cooldown=3, area=2, shape="x", look="flurry")),
     ("v_encore", "Encore", "haste", "other", "An ally's next turn comes sooner.", 0, 1, 4, dict(cooldown=3))),
    # Necromancer
    (("n_spikes", "Bone Spikes", "blast", "tile", "Damages all enemies in a line of 4.", 1.1, dict(cooldown=2, magic=True, area=4, shape="line", look="dark")),
     ("n_shroud", "Shroud", "ward", "ally", "Absorbs damage for one ally or yourself.", 1.4, 1, 3, dict(cooldown=3, magic=True)),
     ("n_field", "Grave Field", "blast", "tile", "Damages and slows enemies in a cross.", 1.2, 1, 4, dict(cooldown=3, magic=True, area=2, shape="cross", also="soaked", look="dark")),
     ("n_plague", "Plague", "blast", "tile", "Poisons enemies in a 3x3 square for 3 turns.", .8, 1, 4, dict(cooldown=5, magic=True, area=1, shape="square", also="poison", look="poison"))),
    # Hourwright
    (("h_echo", "Echo", "hit", "foe", "Ranged magic attack.", 1.4, 1, 4, True, dict(cooldown=1, magic=True, look="light")),
     ("h_mend", "Mend Time", "healarea", "tile", "Heals allies in a cross.", 1.3, 0, 4, dict(cooldown=3, magic=True, area=1, shape="cross")),
     ("h_field", "Slow Field", "blast", "tile", "Delays everybody in a 3x3 square.", .7, 1, 4, dict(cooldown=4, magic=True, area=1, shape="square", also="delayed", look="light")),
     ("h_blink", "Skip Ahead", "behind", "foe", "Teleports you behind the enemy, then attacks.", 1.7, 1, 5, dict(cooldown=3, magic=True, look="light"))),
    # Juggernaut
    (("j_wide", "Hammer Sweep", "blast", "tile", FOES_NEAR, 1.2, dict(cooldown=2, area=1, shape="wide", look="heavy")),
     ("j_grab", "Get Over Here", "pull", "foe", "Pulls the enemy 2 tiles towards you.", .8, 2, 4, dict(cooldown=2, look="blunt")),
     ("j_split", "Ground Splitter", "blast", "tile", "Damages all enemies in a line of 5.", 1.5, dict(cooldown=3, area=5, shape="line", look="bomb")),
     ("j_rest", "Catch Your Breath", "wind", "self", "Restores 30% of your max health.", dict(cooldown=4))),
    # Beastmaster
    (("b_whip", "Whip", "blast", "tile", "Damages all enemies in a line of 2.", 1.1, dict(area=2, shape="line", look="slash")),
     ("b_hawk", "Call Hawk", "summon", "tile", "A hawk fights for you until the battle ends.", 0, 1, 3, dict(cooldown=7)),
     ("b_lick", "Lick Wounds", "chi", "self", "Heals you and adjacent allies.", 1.2, dict(cooldown=3)),
     ("b_bear", "Call Bear", "summon", "tile", "A bear fights for you until the battle ends.", 0, 1, 2, dict(cooldown=9))),
    # Skylancer
    (("s_wide", "Crescent", "blast", "tile", FOES_NEAR, 1.2, dict(cooldown=2, area=1, shape="wide", look="slash")),
     ("s_wind", "Tailwind", "haste", "other", "An ally's next turn comes sooner.", 0, 1, 4, dict(cooldown=3)),
     ("s_cross", "Sky Cross", "blast", "self", "Damages all enemies in a cross around you.", 1.4, dict(cooldown=3, area=2, shape="cross", look="heavy")),
     ("s_rain", "Spear Rain", "blast", "tile", "Damages all enemies in a 3x3 square.", 1.6, 2, 6, dict(cooldown=4, area=1, shape="square", look="stab"))),
))


def _two(*skills):
    a, b, c, d = next(MORE_2)
    every = (*skills[:2], a, *skills[2:4], b, *skills[4:6], c, skills[6], d, skills[7])
    return tuple(zip(LEARN_2, (Skill(*a, **k) for *a, k in every), strict=True))


JOBS.update({j.name: j for j in (
    Job("Oathbearer", 60, 17, 12, 15, 10, 9, 4, 1, "oath", "Deal 8% more damage for each turn that nobody in your squad falls, up to 40%.", _two(
        ("o_vow", "Vow Strike", "hit", "foe", "A strong attack.", 1.3, dict(cooldown=1, look="heavy")),
        ("o_shield", "Oath Shield", "ward", "ally", "Absorbs damage for one ally or yourself.", 1.6, 1, 3, dict(cooldown=2, magic=True)),
        ("o_stand", "Stand Together", "guard", "self", "Adjacent allies take 30% less damage until your next turn.", dict(cooldown=1)),
        ("o_judge", "Judgement", "blast", "tile", "Damages all enemies in a cross.", 1.3, 1, 3, dict(cooldown=3, magic=True, look="light", area=2, shape="cross")),
        ("o_mercy", "Mercy", "raise", "down", "Revives a fallen ally with 40% health.", 0, 1, 2, dict(cooldown=3)),
        ("o_renew", "Renew Oath", "reoath", "self", "Raises your oath bonus to 40%.", dict(cooldown=5)),
        ("o_ground", "Holy Ground", "aegis", "self", "Shields you and allies within 2 tiles.", 1.4, dict(cooldown=4, magic=True)),
        ("o_last", "Final Promise", "hit", "foe", "The strongest attack of this class.", 2.6, dict(cooldown=5, look="heavy"))), (4, 1, 1)),
    Job("Tidecaller", 46, 11, 17, 5, 15, 11, 4, 1, "tide", "Deal 30% more damage when you or the enemy is in water.", _two(
        ("t_bolt", "Water Bolt", "hit", "foe", "Ranged magic attack.", 1.0, 1, 4, True, dict(magic=True, look="water")),
        ("t_flood", "Flood", "flood", "tile", "Turns the area into water.", 0, 1, 4, dict(cooldown=2, area=1, look="water")),
        ("t_pull", "Undertow", "pull", "foe", "Pulls the enemy 2 tiles towards you.", .7, 2, 5, dict(cooldown=1, magic=True, look="water")),
        ("t_rain", "Healing Rain", "healarea", "tile", "Heals allies in a cross.", 1.3, 0, 4, dict(cooldown=2, magic=True, area=1, shape="cross")),
        ("t_wave", "Wave", "shove", "foe", "Pushes the enemy back 2 tiles. Falls and crashes add damage.", 1.0, 1, 3, dict(cooldown=2, magic=True, look="water")),
        ("t_drown", "Drown", "lightning", "foe", "Potency 210 if the enemy is in water.", 1.4, 1, 4, dict(cooldown=3, magic=True, look="water")),
        ("t_deep", "Deep Water", "flood", "tile", "Turns a large area into water.", 0, 1, 5, dict(cooldown=4, area=2, look="water")),
        ("t_tidal", "Tidal Wave", "blast", "tile", "A wave that spreads out in front of you.", 1.8, dict(cooldown=5, magic=True, area=4, shape="cone", look="water"))), (3, 0, 1)),
    Job("Veildancer", 47, 18, 11, 5, 10, 14, 5, 2, "thread", "Leaves a thread along the path you walk each turn. Snap Thread uses it.", _two(
        ("v_cut", "Ribbon Cut", "hit", "foe", "A quick attack.", 1.1, dict(look="slash")),
        ("v_snap", "Snap Thread", "snap", "self", "Damages every enemy next to the path you walked this turn.", 1.0, dict(cooldown=2, look="slash")),
        ("v_waltz", "Waltz", "run", "foe", "You can move again after attacking.", 1.0, dict(cooldown=2, look="slash")),
        ("v_veil", "Veil", "vanish", "self", "Enemies can't target you until your next turn.", dict(cooldown=3)),
        ("v_step", "Partner's Step", "swap", "other", "Swaps places with an ally.", 0, 1, 5, dict(cooldown=1)),
        ("v_blind", "Blinding Veil", "disarm", "foe", "The enemy can't attack on its next turn.", .7, 1, 2, dict(cooldown=3, look="sand")),
        ("v_cross", "Crossed Threads", "snap", "self", "Damages every enemy next to the path you walked this turn.", 1.8, dict(cooldown=4, look="flurry")),
        ("v_final", "Last Dance", "sweep", "self", "Damages all adjacent enemies.", 2.2, dict(cooldown=5, look="flurry"))), (3, 1, 1)),
    Job("Necromancer", 42, 10, 18, 0, 15, 10, 4, 1, "soul", "Heal 20% of your health whenever anyone falls.", _two(
        ("n_bolt", "Dark Bolt", "hit", "foe", "Ranged magic attack.", 1.0, 1, 4, True, dict(magic=True, look="dark")),
        ("n_drain", "Life Drain", "drain", "foe", "Heals you for half the damage.", .9, 1, 3, dict(cooldown=2, magic=True, look="dark")),
        ("n_wither", "Wither", "slow", "foe", "Reduces the enemy's Move by 2 on its next turn.", .9, 1, 4, dict(cooldown=1, magic=True, look="dark")),
        ("n_grave", "Grave Bolt", "grave", "foe", "Adds 25 potency for everyone who has fallen, up to 4.", 1.1, 1, 4, dict(cooldown=2, magic=True, look="dark")),
        ("n_fear", "Fear", "disarm", "foe", "The enemy can't attack on its next turn.", .5, 1, 4, dict(cooldown=3, magic=True, look="dark")),
        ("n_raise", "Raise the Fallen", "raise", "down", "Revives a fallen ally with 40% health.", 0, 1, 4, dict(cooldown=3)),
        ("n_rot", "Rot", "poison", "foe", "Deals 12% of max health a turn for 3 turns.", 1.2, 1, 4, dict(cooldown=3, magic=True, look="poison")),
        ("n_knell", "Death Knell", "finish", "foe", "Potency 320 if the enemy is below 50% health.", 1.6, 1, 4, dict(cooldown=5, magic=True, look="dark"))), (2, 0, 1)),
    Job("Hourwright", 44, 12, 16, 5, 10, 12, 4, 1, "clock", "Your next turn always comes 15% sooner.", _two(
        ("h_tick", "Lost Second", "trip", "foe", "Delays the enemy's next turn.", .9, 1, 4, dict(cooldown=1, magic=True, look="light")),
        ("h_haste", "Haste", "haste", "other", "An ally's next turn comes sooner.", 0, 1, 4, dict(cooldown=1)),
        ("h_rewind", "Rewind", "rewind", "ally", "Undoes everything done to an ally since their last turn.", .8, 1, 5, dict(cooldown=3, magic=True)),
        ("h_slow", "Slow Time", "slow", "foe", "Reduces the enemy's Move by 2 on its next turn.", 1.1, 1, 4, dict(cooldown=1, magic=True, look="light")),
        ("h_stop", "Stop", "stop", "foe", "The enemy loses its next turn.", .4, 1, 3, dict(cooldown=5, magic=True, look="light")),
        ("h_hand", "Hour Hand", "blast", "tile", "Damages all enemies in a line of 5.", 1.5, dict(cooldown=3, magic=True, area=5, shape="line", look="light")),
        ("h_all", "Hurry Up", "hasteall", "self", "Every ally's next turn comes sooner.", dict(cooldown=5)),
        ("h_end", "Midnight", "blast", "tile", "Damages all enemies in a wide ring. The middle is safe.", 2.1, 0, 5, dict(cooldown=6, magic=True, area=2, shape="ring", look="light"))), (3, 0, 1)),
    Job("Juggernaut", 66, 18, 6, 15, 5, 8, 4, 1, "heavy", "You can't be pushed, pulled or thrown.", _two(
        ("j_crush", "Crush", "hit", "foe", "A strong attack.", 1.3, dict(cooldown=1, look="heavy")),
        ("j_slam", "Body Slam", "sweep", "self", "Damages all adjacent enemies.", 1.0, dict(cooldown=2, look="blunt")),
        ("j_hurl", "Hurl", "toss", "foe", "Throws the enemy behind you. Falling deals extra damage.", 1.1, dict(cooldown=2, look="blunt")),
        ("j_sink", "Break Ground", "sink", "tile", "Lowers a tile by 1 height and damages an enemy on it.", .9, 1, 2, dict(cooldown=1, look="bomb")),
        ("j_rock", "Boulder", "blast", "tile", "Damages all enemies in the area.", 1.1, 2, 4, dict(cooldown=3, area=1, look="bomb")),
        ("j_skin", "Iron Skin", "brace", "self", "Take 50% less damage until your next turn.", dict(cooldown=1)),
        ("j_ram", "Ram", "shove", "foe", "Pushes the enemy back 2 tiles. Falls and crashes add damage.", 1.7, dict(cooldown=3, look="heavy")),
        ("j_quake", "Earthquake", "blast", "self", "Damages all enemies within 2 tiles in every direction.", 1.9, dict(cooldown=5, area=2, shape="square", look="bomb"))), (4, 1, 0)),
    Job("Beastmaster", 52, 17, 8, 5, 5, 12, 5, 2, "pack", "Deal 10% more damage for each ally next to your target, up to 30%.", _two(
        ("b_claw", "Claw", "hit", "foe", "A quick attack.", 1.1, dict(look="bite")),
        ("b_wolf", "Call Wolf", "summon", "tile", "A wolf fights for you until the battle ends.", 0, 1, 2, dict(cooldown=7)),
        ("b_trap", "Hamstring", "pin", "foe", "The enemy can't move on its next turn.", .8, dict(cooldown=2, look="bite")),
        ("b_mark", "Hunt", "mark", "foe", "The enemy takes 25% more damage until the end of its next turn.", 0, 1, 6, dict(cooldown=2)),
        ("b_roar", "Roar", "rally", "self", "You and allies within 2 tiles deal 25% more damage next turn.", dict(cooldown=4)),
        ("b_boar", "Call Boar", "summon", "tile", "A boar fights for you until the battle ends.", 0, 1, 2, dict(cooldown=7)),
        ("b_pounce", "Pounce", "behind", "foe", "Teleports you behind the enemy, then attacks.", 1.5, 1, 4, dict(cooldown=3, look="bite")),
        ("b_stampede", "Stampede", "blast", "tile", "Runs down everything ahead, 3 tiles wide and 4 long.", 1.9, dict(cooldown=5, area=4, shape="road", look="sand"))), (3, 1, 0)),
    Job("Skylancer", 52, 18, 6, 10, 5, 12, 4, 4, "drop", "Each level of high ground adds 30% damage, not 15%.", _two(
        ("s_thrust", "Long Thrust", "blast", "tile", "Damages all enemies in a line of 2.", 1.1, dict(area=2, shape="line", look="stab")),
        ("s_leap", "Leap", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.2, 1, 4, dict(cooldown=2, look="heavy")),
        ("s_pin", "Impale", "pin", "foe", "The enemy can't move on its next turn.", .9, 1, 2, dict(cooldown=2, look="stab")),
        ("s_rise", "Raise Ground", "lift", "tile", "Raises a tile and anyone on it by 1 height.", 0, 0, 2, dict(cooldown=1)),
        ("s_guard", "Spear Wall", "guard", "self", "Adjacent allies take 30% less damage until your next turn.", dict(cooldown=1)),
        ("s_dive", "Dive", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.8, 1, 6, dict(cooldown=3, look="heavy")),
        ("s_gust", "Downdraft", "shove", "foe", "Pushes the enemy back 2 tiles. Falls and crashes add damage.", 1.3, 1, 2, dict(cooldown=2, look="blunt")),
        ("s_star", "Falling Star", "leap", "foe", "Jumps next to the enemy, then attacks.", 2.7, 1, 7, dict(cooldown=5, look="heavy"))), (3, 1, 0)),
)})
# ---- the master classes, and the ones only one person can be
JOBS.update({n: Job(n, *stats, trait, text, skills, grow) for n, (stats, trait, text, skills, grow) in {**masters.MASTERS, **masters.UNIQUE, **secrets.SECRET}.items()})
BY_ID = {s.id: s for j in JOBS.values() for _, s in j.skills}
# ---- Passives you can take to any class. Reactions happen when you're hit.
@dataclass(frozen=True)
class Passive:
    id: str
    name: str
    slot: str
    job: str
    level: int
    text: str


SLOTS = ("reaction", "support", "movement")
_NAMES = {"Knight": "Front Guard", "Cleric": "Healing Aura", "Wanderer": "Sure Feet", "Assassin": "Backstabber", "Mage": "Piercing Magic", "Engineer": "Prepared", "Ranger": "Eagle Eye",
          "Oathbearer": "Oathkeeper", "Tidecaller": "Tide's Favor", "Veildancer": "Thread", "Necromancer": "Soul Feast", "Hourwright": "Quick Clock", "Juggernaut": "Immovable",
          "Beastmaster": "Pack Tactics", "Skylancer": "Death From Above"}
PASSIVES = {p.id: p for p in (
    Passive("guardup", "Guard Up", "reaction", "Knight", 6, "After you're hit, gain a shield worth 10% of your health."),
    Passive("last", "Hang On", "reaction", "Cleric", 9, "Once a fight, survive a hit with 1 health."),
    Passive("sidestep", "Sidestep", "reaction", "Wanderer", 6, "The first hit you take each round does half damage."),
    Passive("fade", "Fade", "reaction", "Assassin", 9, "Once a fight, hide when you drop below 50% health."),
    Passive("mirror", "Spell Mirror", "reaction", "Mage", 6, "Magic that hits you deals 40% of its damage back."),
    Passive("kit", "Emergency Kit", "reaction", "Engineer", 6, "Once a fight, heal 25% when you drop below 50% health."),
    Passive("counter", "Counter", "reaction", "Monk", 6, "Counterattack adjacent enemies for 40% damage."),
    Passive("return", "Return Fire", "reaction", "Ranger", 9, "Hit back for 40% damage when you're attacked from range."),
    Passive("move1", "Move +1", "movement", "Wanderer", 10, "Move 1 tile further."),
    Passive("climb2", "Climb +2", "movement", "Ranger", 5, "Climb 2 levels higher."),
    Passive("steps", "Healing Steps", "movement", "Monk", 10, "Heal 8% health when you move on your turn."),
    Passive("treasure", "Treasure Hunter", "movement", "Assassin", 5, "Chests give you double gold."),
    Passive("wade", "Wade", "movement", "Tidecaller", 4, "Water and mud don't slow you."),
    Passive("slip", "Slip Past", "movement", "Veildancer", 6, "Walk through enemies."),
    Passive("early", "Early Start", "movement", "Hourwright", 6, "Your first turn in a fight comes sooner."),
    Passive("fly", "Flight", "movement", "Skylancer", 14, "Fly over any height. Water and mud don't slow you."),
    *(Passive(JOBS[j].trait, n, "support", j, 8, JOBS[j].trait_text) for j, n in _NAMES.items()),
)}
# ---- How monsters join you. A whistle teaches the first one, and two classes know theirs from the start.
TAME = Skill("tame", "Tame", "tame", "foe", "A beast below 40% health might join you.", 0, 1, 3, look="charm")
BIND = Skill("bind", "Bind Undead", "tame", "foe", "An undead below 40% health might join you.", 0, 1, 3, look="charm")
KNOWN = {"Beastmaster": TAME, "Necromancer": BIND}


def needs_words(sk):
    """The weapon a skill needs, if it needs one."""
    from .gear import name_of
    return "" if not sk.needs else "Needs a melee weapon." if sk.needs == SWORDS else f"Needs a {name_of(sk.needs)}."


def facts(sk, u):
    """Range, potency, damage and cooldown, for one person. Potency 100 is a normal attack."""
    out = ["Self" if sk.target == "self" else "Aimed" if sk.shape in AIMED else f"Range {sk.rmax}" if sk.rmin <= 1 else f"Range {sk.rmin}-{sk.rmax}"]
    if sk.area:
        n = sk.area
        out.append({"line": f"Line {n}", "road": f"Line 3x{n}", "cone": f"Cone {n}", "wide": f"Wide {2 * n + 1}", "cross": f"Cross {4 * n + 1}", "x": f"X {4 * n + 1}",
                    "square": f"Square {2 * n + 1}x{2 * n + 1}", "ring": f"Ring {8 * n}"}.get(sk.shape, f"Area {2 * n * (n + 1) + 1}"))
    if sk.power:
        n = round((u.mag if sk.magic else u.atk) * sk.power)
        out.append(f"Potency {round(sk.power * 100)}")
        out.append(f"Heal {n}" if sk.kind in ("heal", "healarea", "cleanse", "chi", "rewind") else f"Shield {n}" if sk.kind in ("ward", "aegis") else f"{'Magic damage' if sk.magic else 'Damage'} {n}")
    if sk.cost:
        out.append(f"HP -{round(u.max_hp * sk.cost)}")
    if sk.cooldown:
        out.append(f"Cooldown {sk.cooldown}")
    return out
