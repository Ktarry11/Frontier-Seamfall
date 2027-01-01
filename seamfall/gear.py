"""Weapons, armor and accessories: what they do, who can use them, and what they cost."""
from dataclasses import dataclass, field

from .beasts import BEASTS
from .rules import Skill
from .skills import TAME

# kind: (name, closest, furthest, shot, how a basic attack looks)
WEAPONS = {
    "sword": ("Sword", 1, 1, False, "slash"), "dagger": ("Dagger", 1, 1, False, "stab"), "spear": ("Spear", 1, 2, False, "stab"),
    "hammer": ("Hammer", 1, 1, False, "blunt"), "staff": ("Staff", 1, 1, False, "blunt"), "rod": ("Rod", 1, 1, False, "blunt"),
    "bow": ("Bow", 2, 5, True, "arrow"), "gun": ("Bolt Gun", 2, 4, True, "arrow"), "fists": ("Fist Wraps", 1, 1, False, "blunt"),
}
# the first one is what a class starts with
USES = {
    "Knight": ("sword", "hammer", "spear"), "Cleric": ("staff", "hammer"), "Wanderer": ("sword", "dagger", "spear"), "Assassin": ("dagger", "sword"),
    "Mage": ("rod", "staff"), "Engineer": ("hammer", "gun"), "Monk": ("fists", "staff"), "Ranger": ("bow", "gun", "dagger"),
    "Oathbearer": ("hammer", "sword"), "Tidecaller": ("staff", "rod"), "Veildancer": ("dagger", "sword"), "Necromancer": ("rod", "staff"),
    "Hourwright": ("rod", "gun"), "Juggernaut": ("hammer", "fists"), "Beastmaster": ("spear", "bow"), "Skylancer": ("spear", "sword"),
}
WEARS = {
    **dict.fromkeys(("Knight", "Oathbearer", "Juggernaut", "Skylancer"), "heavy"),
    **dict.fromkeys(("Wanderer", "Assassin", "Engineer", "Monk", "Ranger", "Veildancer", "Beastmaster"), "light"),
    **dict.fromkeys(("Cleric", "Mage", "Tidecaller", "Necromancer", "Hourwright"), "robe"),
}
USES.update(Skeleton=("sword",), Minotaur=("hammer",))      # monsters with hands
WEARS.update(Skeleton="heavy", Minotaur="light")
SHIELDS = ("Knight", "Cleric", "Oathbearer", "Skylancer", "Skeleton")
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
        "gun": s("g_scatter", "Scattershot", "blast", "tile", "Spreads out in front of you.", 1.1, cooldown=3, area=3, shape="cone", look="sand"),
        "fists": s("g_knock", "Knockback", "shove", "foe", "Pushes the enemy back 2 tiles. Falls and crashes add damage.", 1.0, cooldown=2, look="blunt"),
    }


TAUGHT = _skills()
METAL, WOOD = ("Iron", "Steel"), ("Ash", "Yew")
MADE = {"staff": WOOD, "rod": WOOD, "bow": WOOD, "fists": ("Leather", "Studded")}
SPECIAL = {"sword": ("Rusk's Cleaver", {"atk": 5}, False), "dagger": ("Pickpocket's Knife", {"atk": 4, "speed": 1}, True), "spear": ("Long Pike", {"atk": 5}, True),
           "hammer": ("Quarry Hammer", {"atk": 5}, False), "staff": ("Lantern Staff", {"mag": 5, "atk": 1}, True), "rod": ("Frost Rod", {"mag": 5}, True),
           "bow": ("Firewood Bow", {"atk": 4}, True), "gun": ("Scattergun", {"atk": 4}, True), "fists": ("Iron Knuckles", {"atk": 5}, True)}


def _all():
    for kind, (name, *_) in WEAPONS.items():
        main, other = ("mag", "atk") if kind in ("staff", "rod") else ("atk", None)
        for i, (made, up, price) in enumerate(zip(MADE.get(kind, METAL), (3, 7), (120, 420))):
            stats = {main: up, **({other: i + 1} if other else {})}
            yield Item(f"{kind}{i + 1}", f"{made} {name}", "weapon", kind, price, stats, part=i, tint=made.lower())
        name, stats, sold = SPECIAL[kind]
        yield Item(f"{kind}_s", name, "weapon", kind, 300, stats, TAUGHT[kind], 1, "special", sold)
    for kind, rows in {"heavy": (("Iron Armor", {"hp": 8, "dfn": 5}), ("Steel Armor", {"hp": 18, "dfn": 10})),
                       "light": (("Leather Armor", {"hp": 7, "dfn": 3}), ("Studded Armor", {"hp": 14, "dfn": 5, "speed": 1})),
                       "robe": (("Wool Robe", {"hp": 5, "mag": 1, "res": 5}), ("Silk Robe", {"hp": 10, "mag": 3, "res": 10}))}.items():
        for i, ((name, stats), price) in enumerate(zip(rows, (110, 400))):
            yield Item(f"{kind}{i + 1}", name, "armor", kind, price, stats, part=i, tint=name.split()[0].lower())
    for id, name, price, stats, part in (("boots", "Travel Boots", 350, {"move": 1}, 0), ("rope", "Climbing Rope", 180, {"climb": 1}, 0), ("scarf", "Warm Scarf", 120, {"hp": 10}, 0),
                                         ("ring", "Iron Ring", 160, {"atk": 2}, 0), ("charm", "Glass Charm", 160, {"mag": 2}, 0), ("belt", "Thick Belt", 260, {"dfn": 5}, 1),
                                         ("bracelet", "Silver Bracelet", 380, {"speed": 2}, 1), ("veil", "Blessed Veil", 260, {"res": 10}, 1)):
        yield Item(id, name, "accessory", id, price, stats, part=part, tint="cloth")
    for id, name, price, stats, skill, part, tint in (
            ("shield1", "Wooden Shield", 110, {"dfn": 4}, None, 0, "yew"), ("shield2", "Iron Shield", 300, {"dfn": 8, "res": 4}, None, 1, "iron"),
            ("shield_s", "Tower Shield", 420, {"dfn": 14, "speed": -1}, Skill("g_wall", "Shield Wall", "guard", "self", "Adjacent allies take 30% less damage until your next turn."), 1, "steel")):
        yield Item(id, name, "shield", "shield", price, stats, skill, part, tint)
    yield Item("whistle", "Hunter's Whistle", "accessory", "charm", 240, {"speed": 1}, TAME, 1, "gold")


ITEMS = {i.id: i for i in _all()}


def name_of(kinds):
    """'bow or gun', for saying what a skill needs."""
    *some, last = (WEAPONS[k][0].lower() for k in kinds)
    return f"{', '.join(some)} or {last}" if some else last


# ---- pictures. The second of everything is the first one in another colour.
TINTS = {"steel": ((150, 186, 255), 24), "yew": ((255, 150, 110), 0), "studded": ((150, 130, 140), 0), "gold": ((255, 196, 84), 0)}
_drawn = {}


def icon(item, size=52):
    """A picture of an item."""
    import pygame
    from .art import ROOT
    key = item.id, size
    if key not in _drawn:
        own = ROOT / "icons" / f"{item.id}.png"
        im = pygame.image.load(str(own if own.exists() else ROOT / "icons" / f"{item.kind}.png")).convert_alpha()
        if not own.exists() and item.tint in TINTS:
            times, plus = TINTS[item.tint]
            im = pygame.transform.grayscale(im) if item.tint == "gold" else im
            im.fill((*times, 255), special_flags=pygame.BLEND_RGBA_MULT)
            im.fill((plus, plus, plus, 0), special_flags=pygame.BLEND_RGBA_ADD)
        _drawn[key] = pygame.transform.smoothscale(im, (size, size))
    return _drawn[key]
