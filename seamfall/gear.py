"""Weapons, armor and accessories: what they do, who can use them, and what they cost."""
from dataclasses import dataclass, field

from .beasts import BEASTS
from .rules import BLUNT, Skill
from .skills import TAME

# kind: (name, closest, furthest, shot, how a basic attack looks)
WEAPONS = {
    "sword": ("Sword", 1, 1, False, "slash"), "dagger": ("Dagger", 1, 1, False, "stab"), "axe": ("Axe", 1, 1, False, "slash"), "mace": ("Mace", 1, 1, False, "blunt"),
    "spear": ("Spear", 1, 2, False, "stab"), "fists": ("Fist Wraps", 1, 1, False, "blunt"),
    "greatsword": ("Greatsword", 1, 1, False, "heavy"), "greataxe": ("Greataxe", 1, 1, False, "heavy"), "hammer": ("Great Hammer", 1, 1, False, "blunt"), "halberd": ("Halberd", 1, 2, False, "slash"),
    "staff": ("Staff", 1, 1, False, "blunt"), "rod": ("Wand", 1, 3, True, "spark"), "tome": ("Tome", 1, 2, True, "spark"),
    "bow": ("Bow", 2, 5, True, "arrow"), "gun": ("Pistol", 2, 4, True, "arrow"), "rifle": ("Rifle", 3, 6, True, "arrow"),
}
TWO = ("greatsword", "greataxe", "hammer", "halberd", "bow", "rifle")          # both hands, so no shield
CAST = ("rod", "tome")                                                          # a basic attack uses Magic
# the first one is what a class starts with
USES = {
    "Knight": ("sword", "axe", "mace", "spear", "greatsword", "greataxe", "hammer", "halberd"), "Cleric": ("staff", "mace", "tome", "hammer"),
    "Wanderer": ("sword", "axe", "dagger", "spear"), "Assassin": ("dagger", "sword"), "Mage": ("rod", "staff", "tome"), "Engineer": ("hammer", "mace", "gun", "rifle"),
    "Monk": ("fists", "staff"), "Ranger": ("bow", "gun", "rifle", "dagger"), "Oathbearer": ("mace", "sword", "axe", "hammer", "greatsword"), "Tidecaller": ("staff", "rod", "tome"),
    "Veildancer": ("dagger", "sword"), "Necromancer": ("rod", "staff", "tome"), "Hourwright": ("rod", "gun", "tome"), "Juggernaut": ("hammer", "greataxe", "mace", "fists"),
    "Beastmaster": ("spear", "axe", "halberd", "bow"), "Skylancer": ("spear", "halberd", "sword"),
}
WEARS = {
    **dict.fromkeys(("Knight", "Oathbearer", "Juggernaut", "Skylancer"), "heavy"),
    **dict.fromkeys(("Wanderer", "Assassin", "Engineer", "Monk", "Ranger", "Veildancer", "Beastmaster"), "light"),
    **dict.fromkeys(("Cleric", "Mage", "Tidecaller", "Necromancer", "Hourwright"), "robe"),
}
USES.update({
    "Legionnaire": ("sword", "mace", "axe", "spear"), "Oracle": ("staff", "tome", "rod"), "Tideweaver": ("staff", "rod", "tome"), "Falseface": ("dagger", "sword", "axe"), "Void Sage": ("staff", "tome", "rod"),
    "Sky Corsair": ("sword", "gun", "dagger", "rifle"), "Warsaint": ("greatsword", "greataxe", "hammer", "sword"), "Thornwarden": ("halberd", "spear", "staff"),
    "Lionheart": ("mace", "sword", "axe", "spear"), "Valkyrie": ("sword", "spear", "greatsword", "staff"), "Pathfinder": ("sword", "dagger", "axe", "gun", "bow", "spear"),
    "Highlander": ("hammer", "greataxe", "mace", "axe"), "Truthspeaker": ("staff", "tome", "rod"), "Captain": ("spear", "halberd", "sword"), "Deadeye": ("rifle", "bow", "gun"),
    "Inquisitor": ("mace", "hammer", "axe", "sword"), "Dark Knight": ("greatsword", "halberd", "greataxe", "sword", "staff"),
})
WEARS.update(dict.fromkeys(("Legionnaire", "Warsaint", "Lionheart", "Valkyrie", "Highlander", "Captain", "Inquisitor", "Dark Knight"), "heavy"))
WEARS.update(dict.fromkeys(("Falseface", "Sky Corsair", "Thornwarden", "Pathfinder", "Deadeye"), "light"), **dict.fromkeys(("Oracle", "Tideweaver", "Void Sage", "Truthspeaker"), "robe"))
USES.update({"Corsair": ("sword", "gun", "dagger", "axe"), "Huntsman": ("bow", "rifle", "dagger"), "Cartographer": ("tome", "rod", "staff"), "Warden": ("sword", "axe", "mace", "greatsword"),
             "Marshal": ("hammer", "mace", "sword", "halberd"), "Collector": ("dagger", "sword", "fists"), "Ferrywoman": ("staff", "tome", "spear")})
WEARS.update({"Corsair": "light", "Huntsman": "light", "Cartographer": "robe", "Warden": "heavy", "Marshal": "heavy", "Collector": "light", "Ferrywoman": "robe"})
USES.update({"Ironclad": ("mace", "hammer", "axe", "greataxe"), "Nightingale": ("staff", "tome", "rod")})
WEARS.update({"Ironclad": "heavy", "Nightingale": "robe"})
USES.update({"Goalkeeper": ("fists", "mace", "hammer"), "Weatherman": ("rod", "staff", "tome"), "Clerk": ("tome", "rod", "dagger"), "Gambler": ("gun", "dagger", "sword"),
             "Mimic": ("sword", "dagger", "staff", "spear"), "Stray": ("fists", "dagger", "axe")})
WEARS.update({"Goalkeeper": "light", "Weatherman": "robe", "Clerk": "robe", "Gambler": "light", "Mimic": "light", "Stray": "light"})
USES.update(dict.fromkeys(("Skeleton", "Bone Knight"), ("sword", "axe", "mace")), **dict.fromkeys(("Minotaur", "Bull Warlord"), ("greataxe", "hammer")))      # monsters with hands
WEARS.update({"Skeleton": "heavy", "Bone Knight": "heavy", "Minotaur": "light", "Bull Warlord": "light"})
SHIELDS = ("Knight", "Cleric", "Oathbearer", "Skylancer", "Skeleton", "Bone Knight", "Legionnaire", "Lionheart", "Ironclad", "Valkyrie", "Captain", "Inquisitor", "Corsair", "Warden", "Marshal")
SLOTS = ("weapon", "shield", "armor", "accessory")
WORDS = {"hp": "Health", "atk": "Attack", "mag": "Magic", "dfn": "Defense", "res": "Resistance", "speed": "Speed", "move": "Move", "climb": "Climb"}


@dataclass(frozen=True)
class Item:
    id: str
    name: str
    slot: str
    kind: str                       # the kind of weapon, or heavy, light and robe for armor
    price: int
    stats: dict = field(default_factory=dict)
    skill: Skill = None             # taught to whoever's holding it
    part: int = 0                   # 0 from the start, 1 from Chapter 1
    tint: str = "iron"              # what it's made of, for the picture
    sold: bool = True

    def fits(self, job):
        if self.slot == "weapon":
            return self.kind in USES.get(job, ())
        if self.slot == "shield":
            return job in SHIELDS
        return self.slot == "accessory" and not (self.skill and job in BEASTS) or WEARS.get(job) == self.kind

    @property
    def text(self):
        """What it does, in words."""
        out = [f"{WORDS[k]} {v:+}{'%' if k in ('dfn', 'res') else ''}" for k, v in self.stats.items()]
        if self.slot == "weapon":
            _, near, far, *_ = WEAPONS[self.kind]
            out.append(f"Range {far}" if near == 1 else f"Range {near}-{far}")
            if self.kind in BLUNT:
                out.append("Ignores half of Defense")
            if self.kind in TWO:
                out.append("Two-handed")
        return "   ".join(out)


def _skills():
    s = Skill
    return {
        "sword": s("g_cleave", "Cleave", "blast", "tile", "Damages the 3 tiles in front of you.", 1.1, cooldown=2, area=1, shape="wide", look="slash"),
        "dagger": s("g_steal", "Steal Gold", "steal", "foe", "Also steals gold.", .7, cooldown=2, look="stab"),
        "spear": s("g_skewer", "Skewer", "blast", "tile", "Damages all enemies in a line of 3.", 1.3, cooldown=2, area=3, shape="line", look="stab"),
        "hammer": s("g_quake", "Ground Slam", "blast", "tile", "Damages all enemies in the area.", .9, 1, 1, cooldown=3, area=1, look="bomb"),
        "staff": s("g_warmth", "Warm Light", "chi", "self", "Heals you and adjacent allies.", .9, cooldown=2, magic=True),
        "rod": s("g_freeze", "Freeze", "pin", "foe", "The enemy can't move on its next turn.", .8, 1, 4, True, 2, magic=True, look="ice"),
        "bow": s("g_firearrow", "Fire Arrow", "blast", "tile", "Damages all enemies in the area.", .9, 2, 5, cooldown=3, area=1, look="fire"),
        "axe": s("g_chop", "Chop Down", "finish", "foe", "Potency 200 if the enemy is below 50% health.", 1.0, cooldown=2, look="heavy"),
        "mace": s("g_ring", "Ring the Bell", "disarm", "foe", "The enemy can't attack on its next turn.", .8, cooldown=3, look="blunt"),
        "greatsword": s("g_arc", "Great Arc", "sweep", "self", "Damages all adjacent enemies.", 1.1, cooldown=3, look="slash"),
        "greataxe": s("g_timber", "Timber", "blast", "tile", "Damages all enemies in a line of 2.", 1.5, cooldown=4, area=2, shape="line", look="heavy"),
        "halberd": s("g_reap", "Reap", "blast", "tile", "Spreads out in front of you.", 1.0, cooldown=3, area=2, shape="cone", look="slash"),
        "tome": s("g_page", "Burning Page", "blast", "tile", "Damages all enemies in a cross.", .9, 1, 4, cooldown=3, magic=True, area=1, shape="cross", look="fire"),
        "rifle": s("g_aim", "Careful Aim", "hit", "foe", "A strong long-range attack.", 1.6, 4, 9, True, 3, look="arrow"),
        "gun": s("g_scatter", "Scattershot", "blast", "tile", "Spreads out in front of you.", 1.1, cooldown=3, area=3, shape="cone", look="sand"),
        "fists": s("g_knock", "Knockback", "shove", "foe", "Pushes the enemy back 2 tiles. Falls and crashes add damage.", 1.0, cooldown=2, look="blunt"),
    }


TAUGHT = _skills()
METAL, WOOD = ("Iron", "Steel", "Silver", "Royal", "Scarlet", "Skyforged"), ("Ash", "Yew", "Oak", "Royal", "Scarlet", "Goldwood")
MADE = {"staff": WOOD, "rod": WOOD, "bow": WOOD, "fists": ("Leather", "Studded", "Plated", "Royal", "Scarlet", "Skyforged"), "tome": ("Worn", "Bound", "Gilded", "Royal", "Scarlet", "Star")}
SPECIAL = {"sword": ("Rusk's Cleaver", {"atk": 5}, False), "dagger": ("Pickpocket's Knife", {"atk": 4, "speed": 1}, True), "spear": ("Long Pike", {"atk": 5}, True),
           "hammer": ("Quarry Hammer", {"atk": 5}, False), "staff": ("Lantern Staff", {"mag": 5, "atk": 1}, True), "rod": ("Frost Rod", {"mag": 5}, True),
           "axe": ("Mooring Axe", {"atk": 6, "dfn": -2}, True), "mace": ("Bell Mace", {"atk": 4, "res": 5}, True), "greatsword": ("Old Warsword", {"atk": 8, "speed": -1}, True),
           "greataxe": ("Timber Axe", {"atk": 10, "speed": -2}, True), "halberd": ("Watchman's Halberd", {"atk": 7, "speed": -1}, True), "tome": ("Drowned Songbook", {"mag": 4, "res": 5}, True),
           "rifle": ("Steam Rifle", {"atk": 6, "speed": -1}, True), "bow": ("Firewood Bow", {"atk": 4}, True), "gun": ("Scattergun", {"atk": 4}, True), "fists": ("Iron Knuckles", {"atk": 5}, True)}


def _all():
    for kind, (name, *_) in WEAPONS.items():
        main, other = ("mag", "atk") if kind in ("staff", "rod", "tome") else ("atk", None)
        more = {"axe": (1, {"dfn": -2}), "mace": (0, {"res": 3}), "greatsword": (3, {"speed": -1}), "greataxe": (5, {"speed": -2}), "hammer": (3, {"speed": -1}), "halberd": (2, {"speed": -1}),
                "tome": (-1, {"res": 4}), "rifle": (2, {"speed": -1})}.get(kind, (0, {}))           # what makes each kind different
        for i, (made, up, price) in enumerate(zip(MADE.get(kind, METAL), (3, 7, 12, 18, 25, 33), (120, 420, 980, 2100, 3900, 6400))):
            stats = {main: up + more[0], **({other: i + 1} if other else {}), **more[1]}
            yield Item(f"{kind}{i + 1}", f"{made} {name}", "weapon", kind, price, stats, part=i, tint=made.lower())
        name, stats, sold = SPECIAL[kind]
        yield Item(f"{kind}_s", name, "weapon", kind, 300, stats, TAUGHT[kind], 1, "special", sold)
    for kind, rows in {"heavy": (("Iron Armor", {"hp": 8, "dfn": 5}), ("Steel Armor", {"hp": 18, "dfn": 10}), ("Silver Armor", {"hp": 32, "dfn": 14}), ("Royal Armor", {"hp": 50, "dfn": 18}), ("Scarlet Armor", {"hp": 72, "dfn": 22}), ("Skyforged Armor", {"hp": 96, "dfn": 26})),
                       "light": (("Leather Armor", {"hp": 7, "dfn": 3}), ("Studded Armor", {"hp": 14, "dfn": 5, "speed": 1}), ("Scaled Armor", {"hp": 24, "dfn": 8, "speed": 2}), ("Royal Leathers", {"hp": 38, "dfn": 11, "speed": 3}), ("Scarlet Leathers", {"hp": 56, "dfn": 14, "speed": 4}), ("Skyforged Leathers", {"hp": 76, "dfn": 17, "speed": 5})),
                       "robe": (("Wool Robe", {"hp": 5, "mag": 1, "res": 5}), ("Silk Robe", {"hp": 10, "mag": 3, "res": 10}), ("Starlit Robe", {"hp": 18, "mag": 6, "res": 14}), ("Royal Robe", {"hp": 30, "mag": 10, "res": 18}), ("Scarlet Robe", {"hp": 44, "mag": 14, "res": 22}), ("Skyforged Robe", {"hp": 60, "mag": 19, "res": 27}))}.items():
        for i, ((name, stats), price) in enumerate(zip(rows, (110, 400, 950, 2000, 3700, 6000))):
            yield Item(f"{kind}{i + 1}", name, "armor", kind, price, stats, part=i, tint=name.split()[0].lower())
    for id, name, price, stats, part in (("boots", "Travel Boots", 350, {"move": 1}, 0), ("rope", "Climbing Rope", 180, {"climb": 1}, 0), ("scarf", "Warm Scarf", 120, {"hp": 10}, 0),
                                         ("ring", "Iron Ring", 160, {"atk": 2}, 0), ("charm", "Glass Charm", 160, {"mag": 2}, 0), ("belt", "Thick Belt", 260, {"dfn": 5}, 1),
                                         ("bracelet", "Silver Bracelet", 380, {"speed": 2}, 1), ("veil", "Blessed Veil", 260, {"res": 10}, 1)):
        yield Item(id, name, "accessory", id, price, stats, part=part, tint="cloth")
    for id, name, price, stats, skill, part, tint in (
            ("shield1", "Wooden Shield", 110, {"dfn": 4}, None, 0, "yew"), ("shield2", "Iron Shield", 300, {"dfn": 8, "res": 4}, None, 1, "iron"),
            ("shield3", "Royal Shield", 1400, {"dfn": 14, "res": 9}, None, 3, "royal"),
            ("shield5", "Scarlet Shield", 2800, {"dfn": 19, "res": 13}, None, 4, "scarlet"), ("shield6", "Skyforged Shield", 4600, {"dfn": 24, "res": 18}, None, 5, "skyforged"),
            ("shield_s", "Tower Shield", 420, {"dfn": 14, "speed": -1}, Skill("g_wall", "Shield Wall", "guard", "self", "Adjacent allies take 30% less damage until your next turn."), 1, "steel")):
        yield Item(id, name, "shield", "shield", price, stats, skill, part, tint)
    yield Item("pasangs_rope", "Pasang's Rope", "accessory", "rope", 400, {"move": 1, "climb": 2, "hp": 10}, part=1, tint="gold", sold=False)
    # only sold in one town each, and you only ever find one of the two
    for id, name, slot, kind, price, stats, taught, tint in (
            ("tome_p", "Anselm's Blank Book", "weapon", "tome", 720, {"mag": 10, "atk": 2, "res": 6}, "tome", "scaled"), ("hammer_p", "Boiler Hammer", "weapon", "hammer", 720, {"atk": 14, "speed": -1}, "hammer", "gold"),
            ("light_p", "Printer's Apron", "armor", "light", 640, {"hp": 20, "dfn": 7, "res": 8}, None, "oak"), ("ink", "Bottle of Blue Ink", "accessory", "charm", 480, {"mag": 4, "speed": 1}, None, "starlit"),
            ("mace_n", "Mayor's Gavel", "weapon", "mace", 720, {"atk": 10, "res": 10}, "mace", "oak"), ("spear_n", "Tent Pole", "weapon", "spear", 720, {"atk": 11, "hp": 10}, "spear", "yew"),
            ("robe_n", "Patchwork Robe", "armor", "robe", 640, {"hp": 24, "mag": 3, "res": 10}, None, "yew"), ("tulip", "Pressed Tulip", "accessory", "veil", 480, {"hp": 16, "speed": 1, "res": 5}, None, "yew"),
            ("spear_c", "Coral Spear", "weapon", "spear", 1600, {"atk": 16, "hp": 14}, "spear", "oak"), ("staff_c", "Driftwood Staff", "weapon", "staff", 1600, {"mag": 16, "atk": 2, "hp": 14}, "staff", "yew"),
            ("light_c", "Sharkskin Coat", "armor", "light", 1500, {"hp": 34, "dfn": 12, "speed": 2}, None, "scaled"), ("pearl", "Black Pearl", "accessory", "charm", 1100, {"mag": 5, "hp": 14}, None, "steel"),
            ("rifle_w", "Whaling Gun", "weapon", "rifle", 1600, {"atk": 20, "speed": -1}, "rifle", "gold"), ("axe_w", "Fire Axe", "weapon", "axe", 1600, {"atk": 19, "dfn": -2}, "axe", "yew"),
            ("heavy_w", "Ship's Plate", "armor", "heavy", 1500, {"hp": 46, "dfn": 16}, None, "gold"), ("watch", "Captain's Watch", "accessory", "bracelet", 1100, {"speed": 3, "hp": 10}, None, "gold"),
            ("dagger_k", "Clerk's Knife", "weapon", "dagger", 1500, {"atk": 16, "speed": 2}, "dagger", "starlit"), ("crown", "Crown With No Name", "accessory", "ring", 1500, {"atk": 4, "mag": 4, "hp": 12}, None, "gold"),
            ("winter", "The Last Winter", "weapon", "greatsword", 4000, {"atk": 30, "res": 10}, "greatsword", "starlit"), ("anchor", "Ship's Anchor", "weapon", "hammer", 5000, {"atk": 36, "hp": 30, "speed": -2}, "hammer", "gold"),
            ("fivecrown", "Crown of Five Kings", "accessory", "ring", 7000, {"atk": 10, "mag": 10, "hp": 40, "res": 10}, None, "royal"), ("friday", "Friday's Drink", "accessory", "charm", 9999, {"atk": 8, "mag": 8, "speed": 4, "move": 1, "hp": 40}, None, "gold"),
            ("dam_mace", "Lock Keeper's Hammer", "weapon", "mace", 2600, {"atk": 21, "hp": 20, "res": 3}, "mace", "steel"), ("lamp", "Night Lamp", "weapon", "staff", 2600, {"mag": 21, "atk": 3, "hp": 14, "res": 8}, "staff", "gold"),
            ("redcoat", "The Last Red", "accessory", "scarf", 2400, {"hp": 30, "res": 20, "speed": 2}, None, "scarlet"), ("biscuit", "Dog Whistle", "accessory", "charm", 1600, {"speed": 3, "atk": 5}, None, "oak"),
            ("hat", "One of Maud's Hats", "accessory", "veil", 1500, {"hp": 44, "res": 8}, None, "scarlet"), ("spade", "Tenth Spade", "weapon", "halberd", 3600, {"atk": 30, "hp": 20}, "halberd", "oak"),
            ("hook_b", "Lock Keeper's Hook", "weapon", "spear", 3200, {"atk": 23, "hp": 24}, "spear", "gold"), ("bow_b", "Eel Bow", "weapon", "bow", 3200, {"atk": 24, "speed": 2}, "bow", "scaled"),
            ("light_b", "Tarred Coat", "armor", "light", 3000, {"hp": 52, "dfn": 18, "speed": 2}, None, "steel"), ("eel", "Jar of Eels", "accessory", "belt", 1900, {"hp": 30, "dfn": 8}, None, "scaled"),
            ("sword_a", "Cooper's Long Knife", "weapon", "sword", 3200, {"atk": 23, "speed": 3}, "sword", "starlit"), ("tome_a", "Book of Everybody", "weapon", "tome", 3200, {"mag": 23, "res": 14, "hp": 14}, "tome", "scarlet"),
            ("robe_a", "Coat of Posters", "armor", "robe", 3000, {"hp": 40, "mag": 12, "res": 30}, None, "gold"), ("paste", "Pot of Paste", "accessory", "ring", 1900, {"atk": 5, "mag": 5, "speed": 2}, None, "oak"),
            ("sword_h", "Bell Ringer's Knife", "weapon", "dagger", 5200, {"atk": 31, "speed": 4}, "dagger", "gold"), ("staff_h", "Lamp of the Long Dock", "weapon", "staff", 5200, {"mag": 33, "atk": 4, "hp": 30}, "staff", "starlit"),
            ("robe_h", "Concert Robe", "armor", "robe", 5000, {"hp": 66, "mag": 18, "res": 36}, None, "royal"), ("weight", "A One Pound Weight", "accessory", "belt", 3400, {"dfn": 12, "hp": 40}, None, "gold"),
            ("spear_v", "Talon Spear", "weapon", "spear", 5200, {"atk": 31, "speed": 2, "hp": 20}, "spear", "scarlet"), ("bow_v", "Storm Bow", "weapon", "bow", 5200, {"atk": 32, "speed": 3}, "bow", "starlit"),
            ("light_v", "Feather Coat", "armor", "light", 5000, {"hp": 84, "dfn": 18, "speed": 5}, None, "scarlet"), ("feather", "Tikka's First Feather", "accessory", "charm", 3400, {"speed": 4, "climb": 1, "hp": 20}, None, "scarlet"),
            ("tome_m", "Book of Long Memory", "weapon", "tome", 5200, {"mag": 34, "res": 18, "hp": 30}, "tome", "oak"), ("mace_m", "Doorwarden's Mace", "weapon", "mace", 5200, {"atk": 33, "res": 12}, "mace", "steel"),
            ("heavy_m", "Warden's Plate", "armor", "heavy", 5000, {"hp": 104, "dfn": 27, "res": 10}, None, "skyforged"), ("letter", "A Copy of the Letter", "accessory", "veil", 3400, {"res": 22, "mag": 5, "hp": 20}, None, "oak"),
            ("bellrope", "Luz's Bell Rope", "accessory", "rope", 6000, {"hp": 60, "speed": 4, "dfn": 6}, None, "gold"), ("dish", "Bashir's Dish", "accessory", "belt", 6000, {"hp": 90, "res": 10}, None, "gold"), ("drawing", "Anna's Drawing", "accessory", "charm", 6000, {"mag": 8, "atk": 8, "hp": 30}, None, "cloth"),
            ("button", "Blue Button", "accessory", "charm", 2200, {"hp": 30, "speed": 3, "res": 8}, None, "starlit"),
            ("dev_rope", "Dev's Half of the Rope", "accessory", "rope", 900, {"climb": 2, "speed": 1, "hp": 14}, None, "starlit"), ("quill", "Maren's Spare Pen", "accessory", "charm", 900, {"mag": 4, "speed": 1, "res": 6}, None, "gold")):
        yield Item(id, name, slot, kind, price, stats, TAUGHT.get(taught), 1, tint, False)
    yield Item("whistle", "Hunter's Whistle", "accessory", "charm", 240, {"speed": 1}, TAME, 1, "gold")


ITEMS = {i.id: i for i in _all()}


def name_of(kinds):
    """'bow or gun', for saying what a skill needs."""
    *some, last = (WEAPONS[k][0].lower() for k in kinds)
    return f"{', '.join(some)} or {last}" if some else last


# ---- pictures. The second of everything is the first one in another colour.
TINTS = {"steel": ((150, 186, 255), 24), "yew": ((255, 150, 110), 0), "studded": ((150, 130, 140), 0), "gold": ((255, 196, 84), 0), "silver": ((214, 232, 255), 52), "oak": ((214, 160, 92), 0), "plated": ((190, 200, 220), 20), "gilded": ((255, 214, 130), 18),
         "scaled": ((140, 190, 170), 10), "starlit": ((150, 160, 255), 20), "royal": ((196, 160, 255), 34), "scarlet": ((255, 92, 78), 14),
         "skyforged": ((150, 214, 255), 44), "goldwood": ((255, 210, 120), 24), "star": ((150, 190, 255), 40)}
_drawn = {}


def icon(item, size=52):
    """A picture of an item."""
    import pygame
    from .art import ROOT
    key = item.id, size
    if key not in _drawn:
        own = ROOT / "icons" / f"{item.id}.png"
        kind = ROOT / "icons" / f"{item.kind}.png"
        plain = own if own.exists() else kind if kind.exists() else ROOT / "icons" / f"{item.kind}2.png"      # armor has no plain one
        im = pygame.image.load(str(plain)).convert_alpha()
        if not own.exists() and item.tint in TINTS:
            times, plus = TINTS[item.tint]
            im = pygame.transform.grayscale(im) if item.tint == "gold" else im
            im.fill((*times, 255), special_flags=pygame.BLEND_RGBA_MULT)
            im.fill((plus, plus, plus, 0), special_flags=pygame.BLEND_RGBA_ADD)
        _drawn[key] = pygame.transform.smoothscale(im, (size, size))
    return _drawn[key]
