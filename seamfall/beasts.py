"""Monsters: their stats, their passives and their skills. They fight on either side.

A tamed one keeps its own class for good. It learns six skills as it levels, and it only wears accessories."""
from dataclasses import replace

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
    Job("Ram", 62, 19, 4, 15, 5, 10, 4, 5, "ready", "Start each fight with a shield worth 25% of your health.", _six(
        ("r_butt", "Headbutt", "hit", "foe", "Basic attack.", 1.0, dict(look="blunt")),
        ("r_ram", "Ram", "shove", "foe", FALLS, 1.0, dict(cooldown=2, look="blunt")),
        ("r_wool", "Thick Wool", "brace", "self", BRACED, dict(cooldown=1)),
        ("r_hop", "Mountain Jump", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.3, 1, 4, dict(cooldown=3, look="heavy")),
        ("r_stamp", "Stamp", "blast", "self", AROUND, 1.2, dict(cooldown=3, area=1, shape="square", look="bomb")),
        ("r_over", "Over the Edge", "shove", "foe", FALLS, 2.3, dict(cooldown=5, look="heavy"))), (4, 1, 0)),
    Job("Snow Leopard", 52, 21, 5, 0, 10, 15, 5, 5, "sidestep", "The first hit you take each round does half damage.", _six(
        ("l_claw", "Claw", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        ("l_pounce", "Pounce", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.1, 1, 5, dict(cooldown=2, look="bite")),
        ("l_hide", "Hide in Snow", "vanish", "self", "Enemies can't target you until your next turn.", dict(cooldown=3)),
        ("l_back", "From Behind", "backstab", "foe", "Potency 300 from behind.", 1.2, dict(cooldown=2, look="bite")),
        ("l_hit", "Hit and Run", "run", "foe", "You can move again after attacking.", 1.3, dict(cooldown=3, look="bite")),
        ("l_neck", "Killing Bite", "finish", "foe", "Potency 340 if the enemy is below 50% health.", 1.7, dict(cooldown=5, look="bite"))), (3, 1, 0)),
    Job("Snapper", 60, 21, 5, 5, 5, 9, 2, 1, "counter", "Counterattack adjacent enemies for 40% damage.", _six(
        ("h_snap", "Snap", "hit", "foe", "Basic attack.", 1.0, 1, 2, dict(look="bite")),
        ("h_reel", "Vine Pull", "pull", "foe", "Pulls the enemy 2 tiles towards you.", .8, 2, 4, dict(cooldown=1, look="web")),
        ("h_spit", "Sap Spit", "poison", "foe", VENOM, .7, 1, 4, True, dict(cooldown=3, look="poison")),
        ("h_hold", "Clamp", "pin", "foe", STUCK, 1.2, dict(cooldown=2, look="bite")),
        ("h_chew", "Chew", "drain", "foe", "Heals you for half the damage.", 1.6, dict(cooldown=3, look="bite")),
        ("h_gulp", "Swallow", "finish", "foe", "Potency 400 if the enemy is below 50% health.", 2.0, dict(cooldown=5, look="bite"))), (4, 1, 0)),
    Job("Bramble", 58, 17, 8, 10, 0, 8, 2, 1, "web", "Deal 30% more damage to enemies who are slowed or can't move.", _six(
        ("n2_lash", "Lash", "hit", "foe", "Basic attack.", 1.0, 1, 2, dict(look="slash")),
        ("n2_root", "Entangle", "blast", "tile", "Enemies in the area can't move on their next turn.", .5, 1, 4, dict(cooldown=3, area=1, also="pinned", look="web")),
        ("n2_ring", "Thorn Ring", "blast", "self", AROUND, 1.2, dict(cooldown=2, area=1, shape="square", look="slash")),
        ("n2_wall", "Thorn Wall", "guard", "self", "Adjacent allies take 30% less damage until your next turn.", dict(cooldown=1)),
        ("n2_line", "Creeper", "blast", "tile", "Damages all enemies in a line of 5.", 1.4, dict(cooldown=3, area=5, shape="line", look="stab")),
        ("n2_bloom", "Thorn Storm", "blast", "self", IN_AREA, 1.8, dict(cooldown=5, area=3, look="slash"))), (4, 1, 1)),
    Job("Toadstool", 66, 12, 15, 0, 15, 7, 2, 1, "aura", "Heals adjacent allies for 8% health at the start of your turn.", _six(
        ("t_puff", "Puff", "hit", "foe", "Basic magic attack.", 1.0, 1, 3, True, dict(magic=True, look="poison")),
        ("t_cloud", "Spore Cloud", "blast", "tile", "Poisons all enemies in the area.", .5, 1, 4, dict(cooldown=3, magic=True, area=1, also="poison", look="poison")),
        ("t_mend", "Good Spores", "healarea", "tile", "Heals allies in a cross.", .8, 0, 3, dict(cooldown=2, magic=True, area=1, shape="cross", look="heal")),
        ("t_sleep", "Sleepy Spores", "disarm", "foe", NO_ARMS, .5, 1, 4, dict(cooldown=3, magic=True, look="sand")),
        ("t_grow", "Regrow", "wind", "self", CALM, dict(cooldown=4)),
        ("t_burst", "Spore Burst", "blast", "self", "Poisons everyone it hits.", 1.3, dict(cooldown=5, magic=True, area=2, also="poison", look="poison"))), (4, 0, 1)),
    Job("Nightbloom", 46, 9, 18, 0, 20, 10, 3, 1, "aura", "Heals adjacent allies for 8% health at the start of your turn.", _six(
        ("j2_ray", "Glow", "hit", "foe", "Basic magic attack.", 1.0, 1, 4, True, dict(magic=True, look="light")),
        ("j2_heal", "Nectar", "heal", "ally", "Heals one ally.", 1.1, 1, 4, dict(cooldown=1, magic=True, look="heal")),
        ("j2_clean", "Sweet Scent", "cleanse", "ally", "Also removes harmful effects.", .7, 1, 4, dict(cooldown=2, magic=True, look="heal")),
        ("j2_petal", "Petal Storm", "blast", "tile", "Damages all enemies in an X.", 1.1, 1, 4, dict(cooldown=3, magic=True, area=1, shape="x", look="light")),
        ("j2_field", "Full Bloom", "healarea", "tile", "Heals allies in a 3x3 square.", 1.2, 0, 3, dict(cooldown=4, magic=True, area=1, shape="square", look="heal")),
        ("j2_sun", "Burst of Light", "blast", "tile", "Damages all enemies in a cross.", 1.9, 1, 5, dict(cooldown=5, magic=True, area=2, shape="cross", look="light"))), (3, 0, 1)),
    Job("Treant", 84, 20, 6, 15, 0, 6, 3, 1, "heavy", "You can't be pushed, pulled or thrown.", _six(
        ("t2_slam", "Slam", "hit", "foe", "Basic attack.", 1.0, dict(look="blunt")),
        ("t2_root", "Root Grab", "pin", "foe", STUCK, .8, 1, 3, dict(cooldown=2, look="web")),
        ("t2_toss", "Throw", "toss", "foe", "Throws the enemy behind you. Falling deals extra damage.", 1.2, dict(cooldown=3, look="blunt")),
        ("t2_shade", "Shade", "guard", "self", "Adjacent allies take 30% less damage until your next turn.", dict(cooldown=1)),
        ("t2_sap", "Deep Roots", "wind", "self", CALM, dict(cooldown=4)),
        ("t2_fall", "Falling Branch", "blast", "tile", "Damages all enemies in a 3x3 square.", 1.8, 1, 2, dict(cooldown=5, area=1, shape="square", look="bomb"))), (6, 1, 0)),
)}


# ---- dragons. Five colours, and each one grows up twice.
def _dragon(colour, look, also="", said=""):
    k = colour[:2].lower()
    return Job(f"Young {colour} Dragon", 62, 20, 17, 10, 15, 11, 5, 9, "fly", FLIES, _six(
        (f"{k}_bite", "Bite", "hit", "foe", "Basic attack.", 1.0, dict(look="bite")),
        (f"{k}_breath", "Dragon Breath", "blast", "tile", AHEAD, 1.1, dict(cooldown=2, magic=True, area=3, shape="cone", look=look)),
        (f"{k}_wing", "Wing Blast", "shove", "foe", FALLS, 1.0, 1, 2, dict(cooldown=2, look="sand")),
        (f"{k}_tail", "Tail Swing", "sweep", "self", ALL_NEAR, 1.2, dict(cooldown=2)),
        (f"{k}_dive", "Dive", "leap", "foe", "Jumps next to the enemy, then attacks.", 1.5, 1, 5, dict(cooldown=3, look="heavy")),
        (f"{k}_storm", "Breath Storm", "blast", "tile", said or "Damages all enemies in a 3x3 square.", 1.5 if also else 1.9, 1, 5, dict(cooldown=5, magic=True, area=1, shape="square", also=also, look=look))), (4, 1, 1))


DRAGONS = {"Red": "fire", "White": "ice", "Black": "dark", "Gold": "light", "Royal": "bolt"}
BEASTS.update({j.name: j for j in (
    _dragon("Red", "fire"), _dragon("White", "ice", "soaked", "Enemies in a 3x3 square have 2 less Move on their next turn."),
    _dragon("Black", "dark", "disarmed", "Enemies in a 3x3 square can't attack on their next turn."), _dragon("Gold", "light"), _dragon("Royal", "bolt"))})
# ---- what they can turn into, and the one skill they learn for it
# Some of them never change, most do once, and dragons do it twice.
EVOLVE_AT = {f"Young {c} Dragon": 15 for c in DRAGONS} | {f"{c} Dragon": 30 for c in DRAGONS}


def evolves_at(kind):
    return EVOLVE_AT.get(kind, 12)


_GROWN = {
    "Wolf": ("Frost Wolf", Skill("v_wolf", "Ice Breath", "blast", "tile", AHEAD, 1.4, cooldown=3, area=3, shape="cone", look="ice")),
    "Bear": ("Stoneback Bear", Skill("v_bear", "Avalanche", "blast", "tile", "Runs down everything ahead, 3 tiles wide and 4 long.", 1.6, cooldown=4, area=4, shape="road", look="bomb")),
    "Boar": ("Iron Boar", Skill("v_boar", "Iron Charge", "blast", "tile", "Damages all enemies in a line of 5.", 1.8, cooldown=3, area=5, shape="line", look="heavy")),
    "Hawk": ("Storm Eagle", Skill("v_hawk", "Thunder Dive", "blast", "tile", "Damages all enemies in a cross.", 1.6, 1, 6, cooldown=4, area=1, shape="cross", look="bolt")),
    "Spinewolf": ("Grave Howler", Skill("v_spine", "Death Howl", "blast", "self", "Enemies within 2 tiles can't attack on their next turn.", .5, cooldown=5, area=2, also="disarmed", look="dark")),
    "Spider": ("Widow Queen", Skill("v_spider", "Web Storm", "blast", "tile", "Enemies in a 3x3 square can't move on their next turn.", .8, 1, 4, cooldown=4, area=1, shape="square", also="pinned", look="web")),
    "Scorpion": ("Glass Scorpion", Skill("v_scorpion", "Glass Rain", "blast", "tile", IN_AREA, 1.3, 1, 5, cooldown=4, area=2, look="ice")),
    "Drake": ("Fire Drake", Skill("v_drake", "Ring of Fire", "blast", "self", "Damages all enemies in a ring 2 tiles away.", 1.9, cooldown=4, area=2, shape="ring", look="fire")),
    "Bog Drake": ("Mire Drake", Skill("v_bog", "Mud Slide", "blast", "tile", "Enemies ahead have 2 less Move on their next turn.", 1.3, cooldown=4, area=4, shape="cone", also="soaked", look="water")),
    "Minotaur": ("Bull Warlord", Skill("v_bull", "Great Sweep", "sweep", "self", ALL_NEAR, 2.0, cooldown=3, look="heavy")),
    "Gargoyle": ("Cathedral Gargoyle", Skill("v_gargoyle", "Toll", "blast", "self", "Damages all enemies in a ring 2 tiles away.", 1.8, cooldown=4, area=2, shape="ring", look="bomb")),
    "Skeleton": ("Bone Knight", Skill("v_bone", "Hold the Line", "guard", "self", "Adjacent allies take 30% less damage until your next turn.", cooldown=1)),
    "Zombie": ("Grave Hulk", Skill("v_zombie", "Gravestone", "blast", "tile", "Damages all enemies in a cross.", 1.9, 1, 2, cooldown=4, area=1, shape="cross", look="bomb")),
    "Ghoul": ("Pale Stalker", Skill("v_ghoul", "Long Arms", "pull", "foe", "Pulls the enemy 2 tiles towards you.", 1.6, 2, 5, cooldown=3, look="bite")),
    "Wraith": ("Wraith Lord", Skill("v_wraith", "Lantern Light", "blast", "tile", AHEAD, 1.5, cooldown=4, magic=True, area=4, shape="cone", look="ice")),
    "Ram": ("Mountain Ram", Skill("v_ram", "Landslide", "blast", "tile", "Runs down everything ahead, 3 tiles wide and 4 long.", 1.6, cooldown=4, area=4, shape="road", look="bomb")),
    "Treant": ("Crystal Treant", Skill("v_treant", "Crystal Spikes", "blast", "self", "Damages all enemies in an X around you.", 1.7, cooldown=3, area=2, shape="x", look="ice")),
}
for _c, _look in DRAGONS.items():
    _GROWN[f"Young {_c} Dragon"] = f"{_c} Dragon", Skill(f"v_{_c.lower()}1", "Fly Past", "blast", "tile", "Runs down everything ahead, 3 tiles wide and 4 long.", 1.6, cooldown=4, area=4, shape="road", look="heavy")
for _c, _look in DRAGONS.items():
    _GROWN[f"{_c} Dragon"] = f"Ancient {_c} Dragon", Skill(f"v_{_c.lower()}2", "Ancient Breath", "blast", "tile", AHEAD, 2.3, cooldown=5, magic=True, area=5, shape="cone", look=_look)
EVOLVE = {k: new for k, (new, _) in _GROWN.items()}
FROM = {new: k for k, new in EVOLVE.items()}


def _grown(j, name, skill):
    return replace(j, name=name, hp=round(j.hp * 1.22), atk=round(j.atk * 1.18), mag=round(j.mag * 1.18), dfn=j.dfn + 5, res=j.res + 5, speed=j.speed + 1, skills=(*j.skills, (min(20, evolves_at(j.name)), skill)))


for _k, (_new, _sk) in _GROWN.items():
    BEASTS[_new] = _grown(BEASTS[_k], _new, _sk)
UNDEAD = ("Skeleton", "Zombie", "Ghoul", "Wraith", "Bone Knight", "Grave Hulk", "Pale Stalker", "Wraith Lord")
SIZES = {"Wolf": .74, "Boar": .76, "Bear": 1.0, "Hawk": .84, "Spinewolf": .95, "Spider": .84, "Scorpion": .92, "Drake": 1.1, "Bog Drake": 1.1, "Ghoul": .94, "Minotaur": 1.14, "Gargoyle": 1.16, "Skeleton": 1.0, "Zombie": 1.0, "Wraith": 1.0, "Ram": .88, "Snow Leopard": .78, "Snapper": .95, "Bramble": .92, "Toadstool": .85, "Nightbloom": 1.0, "Treant": 1.2}
SIZES.update({f"Young {c} Dragon": .86 for c in DRAGONS})
for _k, _new in EVOLVE.items():
    SIZES[_new] = SIZES[_k] * (1.3 if "Dragon" in _new else 1.18)
NAMES = ("Ash", "Bramble", "Thistle", "Copper", "Moss", "Pepper", "Biscuit", "Acorn", "Nettle", "Rusty", "Clover", "Soot", "Pudding", "Burr", "Turnip",
         "Duchess", "Gravy", "Button", "Crumb", "Mister Teeth")
BY_ID.update({s.id: s for j in BEASTS.values() for _, s in j.skills})


def art_of(kind):
    return kind.lower().replace(" ", "")


def family(kind):
    """What its label says in a fight, and so who can talk it round."""
    return "Undead" if kind in UNDEAD else "Beast"
