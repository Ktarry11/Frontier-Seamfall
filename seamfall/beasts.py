"""Monsters: their stats, their passives and their skills. They fight on either side.

A tamed one keeps its own class for good. It learns six skills as it levels, and it only wears accessories."""
from .rules import Skill
from .skills import BITE, BY_ID, CHARGE, DRAG, GORE, Job

LEARN = (1, 1, 4, 8, 12, 16)


def _six(*skills):
    return tuple(zip(LEARN, (s if isinstance(s, Skill) else Skill(*s[:-1], **s[-1]) for s in skills), strict=True))


FALLS = "Pushes the enemy back 2 tiles. Falls and crashes add damage."
STUCK, NO_ARMS = "The enemy can't move on its next turn.", "The enemy can't attack on its next turn."
VENOM, LIMP = "Deals 12% of max health a turn for 3 turns.", "Reduces the enemy's Move by 2 on its next turn."
ALL_NEAR, IN_AREA = "Damages all adjacent enemies.", "Damages all enemies in the area."
AHEAD, AROUND = "Spreads out in front of you.", "Damages all enemies around you, corners too."
BRACED, FLIES = "Take 50% less damage until your next turn.", "Flies over any height. Water doesn't slow it."
CALM = "Restores 30% of your max health."

BEASTS = {j.name: j for j in (
    Job("Wolf", 50, 19, 5, 0, 5, 14, 5, 2, "pack", "Deal 10% more damage for each ally next to your target, up to 30%.", _six(
        BITE, DRAG,
        ("w_leap", "Lunge", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.3, 1, 4, dict(cooldown=2, look="bite")),
        ("w_howl", "Howl", "rally", "self", "You and allies within 2 tiles deal 25% more damage next turn.", dict(cooldown=4)),
        ("w_throat", "Throat Bite", "finish", "foe", "Potency 260 if the enemy is below 50% health.", 1.3, dict(cooldown=3, look="bite")),
        ("w_fury", "Savage", "hit", "foe", "The strongest bite.", 2.4, dict(cooldown=5, look="bite"))), (4, 1, 0)),
    Job("Boar", 64, 18, 4, 10, 0, 9, 4, 1, "ready", "Start each fight with a shield worth 25% of your health.", _six(
        GORE, CHARGE,
        ("p_hide", "Thick Hide", "brace", "self", BRACED, dict(cooldown=1)),
        ("p_trample", "Trample", "sweep", "self", ALL_NEAR, 1.1, dict(cooldown=2, look="blunt")),
        ("p_root", "Dig", "sink", "tile", "Lowers a tile by 1 height and damages an enemy on it.", 1.0, 1, 1, dict(cooldown=1, look="sand")),
        ("p_rampage", "Rampage", "shove", "foe", FALLS, 2.2, dict(cooldown=5, look="heavy"))), (5, 1, 0)),
    Job("Bear", 72, 21, 4, 10, 5, 8, 4, 1, "heavy", "You can't be pushed, pulled or thrown.", _six(
        ("u_swipe", "Swipe", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("u_maul", "Maul", "hit", "foe", "A strong attack.", 1.5, dict(cooldown=2, look="heavy")),
        ("u_hug", "Bear Hug", "pin", "foe", STUCK, 1.1, dict(cooldown=2, look="blunt")),
        ("u_roar", "Roar", "challenge", "foe", "The enemy can only attack you on its next turn.", 0, 1, 4, dict(cooldown=2)),
        ("u_rest", "Hibernate", "wind", "self", CALM, dict(cooldown=4)),
        ("u_pound", "Ground Pound", "blast", "self", AROUND, 2.0, dict(cooldown=5, area=1, shape="square", look="bomb"))), (5, 1, 0)),
    Job("Hawk", 42, 18, 8, 0, 10, 15, 6, 9, "fly", FLIES, _six(
        ("k_claw", "Talons", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("k_dive", "Dive", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.1, 1, 5, dict(cooldown=2, look="heavy")),
        ("k_spot", "Spot", "mark", "foe", "The enemy takes 25% more damage until the end of its next turn.", 0, 1, 7, dict(cooldown=2)),
        ("k_gust", "Gust", "shove", "foe", FALLS, .9, 1, 3, dict(cooldown=2, look="sand")),
        ("k_screech", "Screech", "disarm", "foe", NO_ARMS, .5, 1, 3, dict(cooldown=3, look="sand")),
        ("k_sky", "Sky Strike", "leap", "foe", "Jumps next to the enemy, then attacks.", 2.3, 1, 7, dict(cooldown=5, look="heavy"))), (3, 1, 0)),
    Job("Spinewolf", 56, 20, 5, 10, 5, 13, 5, 2, "counter", "Counterattack adjacent enemies for 40% damage.", _six(
        ("e_bite", "Bite", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("e_spines", "Spine Shot", "hit", "foe", "Ranged attack.", .9, 2, 4, True, dict(cooldown=1, look="arrow")),
        ("e_spin", "Spine Spin", "sweep", "self", ALL_NEAR, 1.2, dict(cooldown=2)),
        ("e_bristle", "Bristle", "brace", "self", BRACED, dict(cooldown=1)),
        ("e_rend", "Rend", "slow", "foe", LIMP, 1.6, dict(cooldown=3, look="bite")),
        ("e_burst", "Spine Burst", "blast", "self", "Damages all enemies in an X around you.", 2.0, dict(cooldown=5, area=3, shape="x", look="sand"))), (4, 1, 0)),
    Job("Spider", 46, 17, 8, 5, 5, 11, 4, 4, "web", "Deal 30% more damage to enemies who are slowed or can't move.", _six(
        ("i_bite", "Bite", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("i_web", "Web Shot", "pin", "foe", STUCK, .4, 2, 4, True, dict(cooldown=2, look="web")),
        ("i_venom", "Venom Bite", "poison", "foe", VENOM, .8, dict(cooldown=3, look="poison")),
        ("i_reel", "Reel In", "pull", "foe", "Pulls the enemy 2 tiles towards you.", .9, 2, 4, dict(cooldown=2, look="web")),
        ("i_drop", "Drop Down", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.5, 1, 4, dict(cooldown=3, look="bite")),
        ("i_feast", "Feast", "drain", "foe", "Heals you for half the damage.", 2.0, dict(cooldown=5, look="bite"))), (3, 1, 0)),
    Job("Scorpion", 60, 18, 4, 20, 0, 8, 4, 2, "front", "Take 15% less damage from the front.", _six(
        ("c_claw", "Claw", "hit", "foe", "Basic attack.", 1.0, dict(look="slash")),
        ("c_sting", "Sting", "poison", "foe", VENOM, .7, 1, 2, dict(cooldown=3, look="poison")),
        ("c_grab", "Grab", "pin", "foe", STUCK, 1.0, dict(cooldown=2, look="blunt")),
        ("c_dust", "Kick Up Sand", "disarm", "foe", NO_ARMS, .4, 1, 2, dict(cooldown=3, look="sand")),
        ("c_shell", "Shell", "brace", "self", BRACED, dict(cooldown=1)),
        ("c_death", "Death Sting", "finish", "foe", "Potency 320 if the enemy is below 50% health.", 1.6, 1, 2, dict(cooldown=5, look="stab"))), (4, 1, 0)),
    Job("Drake", 66, 20, 14, 10, 10, 9, 4, 2, "ember", "Fire heals you instead of hurting you.", _six(
        ("d_bite", "Bite", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("d_breath", "Fire Breath", "blast", "tile", AHEAD, 1.0, dict(cooldown=2, area=3, shape="cone", look="fire")),
        ("d_tail", "Tail Swing", "sweep", "self", ALL_NEAR, 1.1, dict(cooldown=2)),
        ("d_scorch", "Scorch", "fire", "tile", "Burns for 2 rounds. Deals 16% of max health each turn.", 0, 1, 3, dict(cooldown=3, area=1)),
        ("d_rend", "Rend", "hit", "foe", "A strong attack.", 1.8, dict(cooldown=3, look="heavy")),
        ("d_inferno", "Inferno", "blast", "tile", AHEAD, 2.0, dict(cooldown=5, area=4, shape="cone", look="fire"))), (4, 1, 1)),
    Job("Bog Drake", 68, 18, 14, 10, 10, 9, 4, 2, "tide", "Deal 30% more damage when you or the enemy is in water.", _six(
        ("g_bite", "Bite", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("g_spit", "Acid Spit", "poison", "foe", VENOM, .6, 1, 4, True, dict(cooldown=3, look="poison")),
        ("g_flood", "Flood", "flood", "tile", "Turns the area into water.", 0, 1, 3, dict(cooldown=2, area=1, look="water")),
        ("g_tail", "Tail Swing", "sweep", "self", ALL_NEAR, 1.2, dict(cooldown=2)),
        ("g_drag", "Drag Under", "pull", "foe", "Pulls the enemy 2 tiles towards you.", 1.3, 1, 3, dict(cooldown=3, look="water")),
        ("g_surge", "Surge", "blast", "tile", "Runs down everything ahead, 3 tiles wide and 4 long.", 1.9, dict(cooldown=5, area=4, shape="road", look="water"))), (5, 1, 1)),
    Job("Minotaur", 74, 22, 4, 5, 0, 9, 4, 1, "oath", "Deal 8% more damage for each turn that nobody in your squad falls, up to 40%.", _six(
        ("m_chop", "Chop", "hit", "foe", "Basic attack.", 1.0, dict(look="slash")),
        ("m_horns", "Horn Charge", "shove", "foe", FALLS, 1.0, dict(cooldown=2, look="blunt")),
        ("m_wide", "Wide Chop", "blast", "tile", "Damages the 3 tiles in front of you.", 1.2, dict(cooldown=2, area=1, shape="wide", look="slash")),
        ("m_bellow", "Bellow", "rally", "self", "You and allies within 2 tiles deal 25% more damage next turn.", dict(cooldown=4)),
        ("m_throw", "Throw", "toss", "foe", "Throws the enemy behind you. Falling deals extra damage.", 1.4, dict(cooldown=3, look="blunt")),
        ("m_split", "Skull Splitter", "hit", "foe", "The strongest axe attack.", 2.5, dict(cooldown=5, look="heavy"))), (5, 1, 0)),
    Job("Gargoyle", 58, 19, 12, 20, 5, 10, 5, 9, "fly", FLIES, _six(
        ("y_claw", "Claw", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("y_drop", "Drop", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.2, 1, 4, dict(cooldown=2, look="heavy")),
        ("y_stone", "Turn to Stone", "brace", "self", BRACED, dict(cooldown=1)),
        ("y_wings", "Wing Blast", "shove", "foe", FALLS, 1.0, 1, 2, dict(cooldown=2, look="sand")),
        ("y_dark", "Dark Bolt", "hit", "foe", "Ranged magic attack.", 1.4, 1, 5, True, dict(cooldown=2, magic=True, look="dark")),
        ("y_crash", "Crash Down", "blast", "tile", "Damages all enemies in a cross.", 1.8, 1, 4, dict(cooldown=5, area=2, shape="cross", look="bomb"))), (4, 1, 1)),
    Job("Skeleton", 48, 19, 4, 5, 10, 11, 4, 1, "counter", "Counterattack adjacent enemies for 40% damage.", _six(
        ("q_cut", "Rusty Sword", "hit", "foe", "Basic attack.", 1.0, dict(look="slash")),
        ("q_bone", "Throw Bone", "hit", "foe", "Ranged attack.", .8, 2, 4, True, dict(cooldown=1, look="knife")),
        ("q_trip", "Trip", "trip", "foe", "Delays the enemy's next turn.", .7, dict(cooldown=2, look="blunt")),
        ("q_guard", "Bone Guard", "guard", "self", "Adjacent allies take 30% less damage until your next turn.", dict(cooldown=1)),
        ("q_twin", "Double Cut", "hit", "foe", "A strong attack.", 1.7, dict(cooldown=3, look="flurry")),
        ("q_grave", "Grave Strike", "grave", "foe", "Adds 25 potency for everyone who has fallen, up to 4.", 1.9, dict(cooldown=5, look="heavy"))), (4, 1, 0)),
    Job("Zombie", 78, 18, 4, 5, 0, 7, 3, 1, "soul", "Heal 20% of your health whenever anyone falls.", _six(
        ("a_grab", "Scratch", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("a_hold", "Grab", "pin", "foe", STUCK, .8, dict(cooldown=2, look="blunt")),
        ("a_bite", "Infected Bite", "poison", "foe", VENOM, .9, dict(cooldown=3, look="poison")),
        ("a_moan", "Moan", "challenge", "foe", "The enemy can only attack you on its next turn.", 0, 1, 3, dict(cooldown=2)),
        ("a_eat", "Eat", "drain", "foe", "Heals you for half the damage.", 1.5, dict(cooldown=3, look="bite")),
        ("a_maul", "Maul", "hit", "foe", "A strong attack.", 2.3, dict(cooldown=5, look="heavy"))), (6, 1, 0)),
    Job("Ghoul", 58, 20, 4, 0, 0, 12, 4, 2, "soul", "Heal 20% of your health whenever anyone falls.", _six(
        ("z_claw", "Claw", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("z_lunge", "Lunge", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.0, 1, 3, dict(cooldown=2, look="bite")),
        ("z_feed", "Feed", "drain", "foe", "Heals you for half the damage.", 1.1, dict(cooldown=2, look="bite")),
        ("z_rot", "Rotten Claw", "poison", "foe", VENOM, 1.0, dict(cooldown=3, look="poison")),
        ("z_frenzy", "Frenzy", "run", "foe", "You can move again after attacking.", 1.4, dict(cooldown=3, look="flurry")),
        ("z_feast", "Feeding Time", "drain", "foe", "Heals you for half the damage.", 2.2, dict(cooldown=5, look="flurry"))), (4, 1, 0)),
    Job("Wraith", 44, 10, 18, 35, 0, 11, 5, 9, "fly", FLIES, _six(
        ("x_touch", "Cold Touch", "hit", "foe", "Basic magic attack.", 1.0, 1, 2, dict(magic=True, look="ice")),
        ("x_chill", "Chill", "slow", "foe", LIMP, .8, 1, 4, dict(cooldown=1, magic=True, look="ice")),
        ("x_fade", "Fade", "vanish", "self", "Enemies can't target you until your next turn.", dict(cooldown=3)),
        ("x_drain", "Life Drain", "drain", "foe", "Heals you for half the damage.", 1.2, 1, 3, dict(cooldown=2, magic=True, look="dark")),
        ("x_scare", "Fear", "disarm", "foe", NO_ARMS, .6, 1, 4, dict(cooldown=3, magic=True, look="dark")),
        ("x_wail", "Wail", "blast", "self", "Damages all enemies in a ring 2 tiles away.", 1.9, dict(cooldown=5, magic=True, area=2, shape="ring", look="dark"))), (3, 0, 1)),
)}
UNDEAD = ("Skeleton", "Zombie", "Ghoul", "Wraith")
SIZES = {"Wolf": .74, "Boar": .76, "Bear": 1.0, "Hawk": .84, "Spinewolf": .95, "Spider": .84, "Scorpion": .92, "Drake": 1.1, "Bog Drake": 1.1, "Ghoul": .94, "Minotaur": 1.14, "Gargoyle": 1.16, "Skeleton": 1.0, "Zombie": 1.0, "Wraith": 1.0}
NAMES = ("Ash", "Bramble", "Thistle", "Copper", "Moss", "Pepper", "Biscuit", "Acorn", "Nettle", "Rusty", "Clover", "Soot", "Pudding", "Burr", "Turnip",
         "Duchess", "Gravy", "Button", "Crumb", "Mister Teeth")
BY_ID.update({s.id: s for j in BEASTS.values() for _, s in j.skills})


def art_of(kind):
    return kind.lower().replace(" ", "")


def family(kind):
    """What its label says in a fight, and so who can talk it round."""
    return "Undead" if kind in UNDEAD else "Beast"
