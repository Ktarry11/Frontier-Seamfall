"""Classes that aren't on the wheel. Nothing in the game says that they exist until you've found one.

They don't come from other classes and they don't turn into anything. Anybody can learn them, once somebody's found out how.
And the super bosses, which don't get easier because you're weak."""
from dataclasses import dataclass

from .masters import (AREA, ARMS, BRACED, CROSS, EXES, LATE, LOSES, MARK, MEND, PUSH, RALLY, SAFE, SHIELD, SHIELDS, SLOWED, SOON, SQUARE, STRONG, STUCK, UP, _row, line)
from .rules import FOG, RAIN, WIND, Skill

LEARN = (1, 1, 2, 4, 6, 9, 12, 16)
# name: (health, attack, magic, defense, resistance, speed, move, climb), trait, what it does, skills, growth
SECRET = {
    "Goalkeeper": ((64, 18, 8, 15, 10, 12, 5, 3), "keeper", "Ranged attacks deal half damage to you and adjacent allies.", _row(
        LEARN,
        ("gk_line", "Stay on Your Line", "brace", "self", BRACED, dict(cooldown=1)),
        ("gk_punch", "Punch Clear", "shove", "foe", PUSH, 1.2, dict(cooldown=1, look="blunt")),
        ("gk_dive", "Full Stretch", "swap", "other", "Swaps places with an ally.", 0, 1, 7, dict(cooldown=1)),
        ("gk_kick", "Goal Kick", "blast", "tile", CROSS, 1.3, 2, 8, dict(cooldown=2, area=1, shape="cross", look="bomb")),
        ("gk_shout", "Mark Up!", "rally", "self", RALLY, dict(cooldown=3)),
        ("gk_throw", "Quick Throw", "haste", "other", SOON, 0, 1, 7, dict(cooldown=1)),
        ("gk_save", "Fingertips", "ward", "ally", SHIELD, 3.0, 1, 5, dict(cooldown=3)),
        ("gk_pen", "Last Minute, and a Penalty", "hit", "foe", STRONG, 3.0, 1, 4, dict(cooldown=5, look="heavy"))), (4, 1, 0)),
    "Weatherman": ((50, 10, 19, 5, 15, 12, 4, 1), "storm", "Deal 30% more damage in any weather.", _row(
        LEARN,
        ("wm_rain", "Rain by Lunchtime", "weather", "self", "Makes it rain. Lightning deals 25% more damage.", 0, dict(cooldown=2, also=RAIN, look="water")),
        ("wm_bolt", "Chance of Lightning", "lightning", "foe", "Potency 195 if the enemy is in water.", 1.3, 1, 5, dict(cooldown=1, magic=True, look="bolt")),
        ("wm_wind", "Breezy Later On", "weather", "self", "Makes it windy. Shoves push 1 tile further.", 0, dict(cooldown=2, also=WIND, look="sand")),
        ("wm_gust", "Strong Gusts", "shove", "foe", PUSH, 1.4, 1, 5, dict(cooldown=2, magic=True, look="sand")),
        ("wm_fog", "Fog Overnight", "weather", "self", "Brings the fog in. Long-range skills reach 1 tile less.", 0, dict(cooldown=2, also=FOG, look="dark")),
        ("wm_hail", "Hail", "blast", "tile", SQUARE, 1.6, 1, 6, dict(cooldown=3, magic=True, area=1, shape="square", look="ice")),
        ("wm_sun", "Sunny Until Four", "healarea", "tile", "Heals everybody within 3 tiles of you.", 1.8, 0, 0, dict(cooldown=4, magic=True, area=3)),
        ("wm_end", "Severe Weather Warning", "blast", "tile", AREA, 2.5, 1, 6, dict(cooldown=6, magic=True, area=2, look="meteor"))), (3, 0, 1)),
    "Clerk": ((48, 15, 18, 5, 20, 13, 4, 2), "listen", "Deal 30% more damage to enemies with any harmful effect.", _row(
        LEARN,
        ("ck_cross", "Cross Out", "hit", "foe", "Ranged magic attack.", 1.2, 1, 4, True, dict(magic=True, look="ink")),
        ("ck_file", "File It Away", "slow", "foe", SLOWED, .9, 1, 6, dict(cooldown=1, magic=True, look="ink")),
        ("ck_wait", "Please Wait Here", "pin", "foe", STUCK, 1.0, 1, 5, dict(cooldown=2, magic=True, look="ink")),
        ("ck_late", "Wrong Form", "trip", "foe", LATE, 1.3, 1, 5, dict(cooldown=2, magic=True, look="ink")),
        ("ck_arms", "Redacted", "blast", "tile", "Enemies in a 3x3 square can't attack on their next turn.", .6, 1, 5, dict(cooldown=5, magic=True, area=1, shape="square", also="disarmed", look="ink")),
        ("ck_undo", "It Never Happened", "rewind", "ally", "Undoes everything done to an ally since their last turn.", 1.4, 1, 6, dict(cooldown=3, magic=True)),
        ("ck_stop", "Black Ink", "stop", "foe", LOSES, 1.2, 1, 5, dict(cooldown=5, magic=True, look="ink")),
        ("ck_end", "The Thick Line", "blast", "tile", line(7), 2.5, dict(cooldown=5, magic=True, area=7, shape="line", look="ink"))), (3, 0, 1)),
    "Gambler": ((56, 19, 14, 5, 5, 14, 5, 2), "luck", "Your damage changes every turn of the fight: 70%, then 100%, then 160%.", _row(
        LEARN,
        ("gm_card", "Cut the Deck", "hit", "foe", "Ranged attack.", 1.1, 1, 5, True, dict(look="knife")),
        ("gm_bluff", "Bluff", "challenge", "foe", "The enemy can only attack you on its next turn.", .6, 1, 5, dict(cooldown=1, look="charm")),
        ("gm_dice", "Roll Again", "haste", "other", SOON, 0, 1, 5, dict(cooldown=1)),
        ("gm_mark", "Read Them", "mark", "foe", MARK, 0, 1, 7, dict(cooldown=1)),
        ("gm_all", "Scatter the Table", "blast", "self", EXES, 1.6, dict(cooldown=3, area=2, shape="x", look="flurry")),
        ("gm_debt", "Somebody Else's Money", "drain", "foe", "Heals you for half the damage.", 1.7, 1, 3, dict(cooldown=3, look="dark")),
        ("gm_fold", "Fold", "vanish", "self", "Enemies can't target you until your next turn.", dict(cooldown=3)),
        ("gm_in", "All In", "hit", "foe", "Spends your own health.", 3.4, 1, 4, dict(cooldown=5, cost=.25, look="heavy"))), (3, 1, 1)),
    "Mimic": ((54, 17, 17, 10, 10, 12, 4, 2), "mimic", "On your turn, you can use every skill of the ally nearest to you.", _row(
        LEARN,
        ("mi_same", "Same Again", "hit", "foe", STRONG, 1.3, dict(cooldown=1, look="slash")),
        ("mi_face", "Borrowed Face", "swap", "other", "Swaps places with an ally.", 0, 1, 6, dict(cooldown=1)),
        ("mi_echo", "Echo", "hit", "foe", "Ranged magic attack.", 1.3, 1, 5, True, dict(cooldown=1, magic=True, look="light")),
        ("mi_ward", "Like You Mean It", "ward", "ally", SHIELD, 2.0, 1, 4, dict(cooldown=2)),
        ("mi_step", "Your Shadow", "behind", "foe", "Teleports you behind the enemy, then attacks.", 1.5, 1, 5, dict(cooldown=3, look="stab")),
        ("mi_mend", "As Good as New", "heal", "ally", MEND, 1.8, 1, 4, dict(cooldown=2, magic=True)),
        ("mi_two", "Seeing Double", "blast", "self", "Damages all enemies around you, corners too.", 1.9, dict(cooldown=3, area=1, shape="square", look="flurry")),
        ("mi_up", "Get Up, Like I Did", "raise", "down", UP, 0, 1, 4, dict(cooldown=3))), (3, 1, 1)),
    "Stray": ((60, 20, 14, 10, 10, 13, 5, 3), "bare", "Each empty gear slot gives you 18% more Health, Attack and Magic.", _row(
        LEARN,
        ("sy_bite", "Nothing to Lose", "hit", "foe", "A quick attack.", 1.2, dict(look="blunt")),
        ("sy_run", "Scavenge", "run", "foe", "You can move again after attacking.", 1.1, dict(cooldown=1, look="slash")),
        ("sy_take", "I'll Have That", "disarm", "foe", ARMS, 1.2, 1, 2, dict(cooldown=3, look="blunt")),
        ("sy_dirt", "Handful of Dirt", "blast", "tile", "Enemies in front of you have 2 less Move on their next turn.", 1.2, dict(cooldown=2, area=2, shape="cone", also="soaked", look="sand")),
        ("sy_rest", "Slept in Worse", "wind", "self", "Restores 30% of your max health.", dict(cooldown=3)),
        ("sy_pack", "Everybody Eats", "aegis", "self", SHIELDS, 1.6, dict(cooldown=4)),
        ("sy_guard", "Not Without Them", "guard", "self", SAFE, dict(cooldown=1)),
        ("sy_end", "With My Bare Hands", "hit", "foe", STRONG, 3.0, dict(cooldown=5, look="heavy"))), (4, 1, 1)),
}
ABOUT = {
    "Goalkeeper": "Stops what's meant for somebody else, then throws it back.", "Weatherman": "Magic damage. Says what the weather's going to do, and it does it.",
    "Clerk": "Slows, stops and silences people, politely.", "Gambler": "Damage that depends on when you use it.",
    "Mimic": "Whatever the person next to you can do, you can do.", "Stray": "Stronger with nothing at all.",
}
WEARS_LIKE = {"Goalkeeper": "Monk", "Weatherman": "Hourwright", "Clerk": "Necromancer", "Gambler": "Engineer", "Mimic": "Falseface", "Stray": "Wanderer"}        # which recruit's outfit they use
# where you learn each one. Exploring does it, except for the last
TAUGHT = {"hill": "Goalkeeper", "house": "Weatherman", "record": "Clerk", "cellar": "Gambler", "ribs": "Mimic"}


@dataclass(frozen=True)
class Super:
    """It's this strong whether you are or not."""
    name: str
    place: str
    level: int
    when: str                   # what has to have happened first
    who: tuple                  # (name, art, class or "", health, damage, size) for everybody on that side
    lines: tuple
    won: tuple
    reward: tuple
    shape: str = "round"
    look: str = ""
    weather: str = None


SUPERS = {s.name: s for s in (
    Super("The Last Winter", "hollow", 45, "chapter 3", (("The Last Winter", "ancientwhitedragon", "", 11.0, 1.7, 1.9), ("Frost Wolf", "frostwolf", "", 2.2, 1.25, 1.0), ("Frost Wolf", "frostwolf", "", 2.2, 1.25, 1.0)), (
        ("freja", "It's bigger than the one we fought. Much bigger."),
        ("joss", "That one wasn't asleep. It was guarding this one."),
        ("tarek", "It's opened its eyes. Everybody behind me."),
    ), (("joss", "I think it's gone back to sleep."), ("freja", "Nobody wake it up. Nobody even sneeze.")), (4000, ("winter",)), "round", "cave"),
    Super("What the Sea Was Hiding", "reef", 60, "done thaw", (("What the Sea Was Hiding", "kraken", "", 11.0, 1.65, 2.1), ("Sea Serpent", "seaserpent", "", 3.2, 1.3, 1.35), ("Sea Serpent", "seaserpent", "", 3.2, 1.3, 1.35)), (
        ("joss", "The water's gone dark. All of it, at once."),
        ("salvador", "I've been at sea for thirty-four years, and I have never believed in this. Not once."),
        ("tarek", "Do you believe in it now?"),
        ("salvador", "I'm considering it."),
    ), (("salvador", "Nobody will believe me."), ("joss", "I will."), ("salvador", "You don't count. You were here.")), (7000, ("anchor",)), "ring", "thaw", WIND),
    Super("Five Kings", "vault", 80, "done record", (("The Red King", "ancientreddragon", "", 1.9, .98, 1.5), ("The White King", "ancientwhitedragon", "", 1.9, .98, 1.5), ("The Black King", "ancientblackdragon", "", 1.9, .98, 1.5),
                                                     ("The Gold King", "ancientgolddragon", "", 1.9, .98, 1.5), ("The Royal King", "ancientroyaldragon", "", 2.2, 1.0, 1.6)), (
        ("tarek", "I thought that the kings were all people."),
        ("joss", "Nobody ever said that they were. Nobody could remember."),
        ("freja", "There are five of them. They're all looking at us."),
    ), (("joss", "Should we put their names back?"), ("freja", "I don't think that they ever needed them.")), (12000, ("fivecrown",)), "star", "city"),
    Super("The Three on the Hill", "hill", 99, "done record", (("Hugo", "hugo", "Goalkeeper", 2.5, 1.12, 1.0), ("Wyatt", "wyatt", "Deadeye", 2.0, 1.12, 1.0), ("Oliver", "oliver", "Oracle", 2.0, 1.1, 1.0)), (
        ("joss", "It's just the hill. It's just the hill, and it's raining, and there are three people up there."),
        ("hugo", "You're late! We've been waiting since Thursday!"),
        ("tarek", "Joss. That isn't them."),
        ("wyatt", "It might be. Who's going to check?"),
        ("oliver", "We can't stay long. We thought you might like to see what we'd have been like. If we'd had the time."),
        ("joss", "I've thought about that a lot."),
        ("hugo", "Good! Then don't hold back! I certainly won't!"),
    ), (
        ("hugo", "He saved it! Did you see that? He saved it!"),
        ("oliver", "You've got very good, Joss. I'm going to write that down."),
        ("joss", "Don't go yet."),
        ("wyatt", "It's nearly Friday, mate. Get them in. I still owe you one."),
        ("joss", "You don't owe me anything."),
        ("wyatt", "I know. That's what makes it a good drink."),
        ("freja", "They've gone. There's nobody here."),
        ("joss", "There's a glass on the stone. It's full."),
    ), (20000, ("friday",)), "round", "hills", RAIN),
)}


def learned(talked):
    """Every secret class that's been found."""
    return [c for c in SECRET if f"secret {c}" in talked]


def super_at(st, place):
    """The super boss waiting somewhere, if there is one yet."""
    for s in SUPERS.values():
        if s.place == place and st.part and place in st.done and f"beat {s.name}" not in st.talked and (s.when[5:] in st.done if s.when.startswith("done ") else s.when in st.talked):
            return s
    return None


def super_fight(s, party):
    from . import lowbridge as low
    from .party import EVERY
    from .terrain import HOMES
    made = low.wild_fight(s.place, sum(map(ord, s.name)), ("guard",) * max(4, len(party), len(s.who)), None, None, s.look or None, s.weather, s.shape)

    def build(saved=None, squad=None):
        b = made.build(saved, squad)
        foes = b.side("foe")
        for u in foes[len(s.who):]:
            b.units.remove(u)
        big = len([p for p in (squad or party)])
        for i, (u, (name, art, job, hp, hit, size)) in enumerate(zip(foes, s.who)):
            j = EVERY[job] if job else None
            base = j.hp + 3.2 * s.level if j else 46 + 3.6 * s.level
            u.id, u.name, u.art, u.portrait, u.level, u.size = f"super{i}", name, art, art if job else "", s.level, size
            u.hp = u.max_hp = round(base * hp * (.6 + .14 * big))
            u.atk = round(((j.atk if j else 19) + s.level * 1.02) * hit)
            u.mag = round(((j.mag if j else 17) + s.level * 1.02) * hit)
            if j:
                u.id = art
                u.job, u.trait, u.skills, u.dfn, u.res, u.speed, u.move, u.climb, u.home = job, j.trait, tuple(x for _, x in j.skills), j.dfn, j.res, j.speed + 2, j.move, j.climb, HOMES[job]
            else:
                u.job, u.trait, u.home, u.sure_footed = "Boss", "heavy", "", True
                u.skills = low.BOSSES[name].skills if name in low.BOSSES else ROAR.get(art, ROAR[""])
                u.dfn, u.res, u.speed, u.move, u.climb = 18, 18, 13, 5, 4
            if s.place == "hill" or i == 0 and not s.name.startswith("Five"):
                u.extra = (*u.extra, "heavy")
        b.leader = None if len({w[0] for w in s.who}) > 1 and s.name.startswith(("The Three", "Five")) else "super0"
        return b
    return low.Fight("super", s.name, "Defeat all enemies" if s.name.startswith(("The Three", "Five")) else f"Defeat {s.name}", build, lambda saved: list(s.lines), s.won, low.LOST, f"You defeated {s.name}", False, ())


S = Skill
ROAR = {
    "": (S("su_claw", "Claws", "hit", "foe", "Basic attack.", 1.0, 1, 2, look="slash"), S("su_sweep", "Tail", "blast", "self", "Damages all enemies around you, corners too.", 1.1, cooldown=2, area=1, shape="square", look="blunt")),
    "kraken": (S("sk_arm", "Arm Like a Tree", "hit", "foe", "Basic attack.", 1.1, 1, 4, look="blunt"), S("sk_all", "Every Arm", "blast", "self", "Damages all enemies within 3 tiles.", 1.2, cooldown=3, area=3, look="blunt"),
               S("sk_pull", "Drag Under", "pull", "foe", "Pulls the enemy 2 tiles towards you.", 1.1, 2, 7, cooldown=1, look="water"), S("sk_flood", "The Tide Comes In", "flood", "tile", "Turns a large area into water.", 0, 1, 6, cooldown=3, area=2, look="water"),
               S("sk_ink", "Ink Cloud", "blast", "tile", "Enemies in a 3x3 square can't attack on their next turn.", .8, 1, 6, cooldown=5, magic=True, area=1, shape="square", also="disarmed", look="dark")),
    "frostwolf": (S("sw_bite", "Bite", "hit", "foe", "Basic attack.", 1.0, look="bite"), S("sw_breath", "Ice Breath", "blast", "tile", "Spreads out in front of you.", 1.1, cooldown=3, area=3, shape="cone", look="ice")),
}
for _art, _look, _name, _shape in (("ancientreddragon", "fire", "Fire", "cone"), ("ancientwhitedragon", "ice", "Winter", "cone"), ("ancientblackdragon", "dark", "Nothing", "square"), ("ancientgolddragon", "light", "Noon", "cross"), ("ancientroyaldragon", "bolt", "Thunder", "x")):
    ROAR[_art] = (*ROAR[""], S(f"sd_{_look}", f"{_name} Breath", "blast", "tile", "Damages all enemies in the area.", 1.25, 1, 5 if _shape != "cone" else 1, cooldown=2, magic=True, area=4 if _shape == "cone" else 1 if _shape == "square" else 2, shape=_shape, look=_look),
                  S(f"sd_{_look}2", f"All of the {_name}", "blast", "tile", "Runs down everything ahead, 3 tiles wide and 6 long.", 1.6, cooldown=5, magic=True, area=6, shape="road", look=_look))
