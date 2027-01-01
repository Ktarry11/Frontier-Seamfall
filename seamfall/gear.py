"""Weapons, armor and accessories: what they do, who can use them, and what they cost."""
from dataclasses import dataclass, field

from .rules import Skill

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
SLOTS = ("weapon", "armor", "accessory")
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
        return self.slot == "accessory" or WEARS.get(job) == self.kind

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
        "sword": s("g_cleave", "Cleave", "sweep", "self", "Damages all adjacent enemies.", 1.0, cooldown=2),
        "dagger": s("g_steal", "Steal Gold", "steal", "foe", "Also steals gold.", .7, cooldown=2, look="stab"),
        "spear": s("g_skewer", "Skewer", "hit", "foe", "A long thrust.", 1.4, 1, 3, cooldown=2, look="stab"),
        "hammer": s("g_quake", "Ground Slam", "blast", "tile", "Damages all enemies in the area.", .9, 1, 1, cooldown=3, area=1, look="bomb"),
        "staff": s("g_warmth", "Warm Light", "chi", "self", "Heals you and adjacent allies.", .9, cooldown=2, magic=True),
        "rod": s("g_freeze", "Freeze", "pin", "foe", "The enemy can't move on its next turn.", .8, 1, 4, True, 2, magic=True, look="ice"),
        "bow": s("g_firearrow", "Fire Arrow", "blast", "tile", "Damages all enemies in the area.", .9, 2, 5, cooldown=3, area=1, look="fire"),
        "gun": s("g_scatter", "Scattershot", "blast", "tile", "Damages all enemies in the area.", 1.0, 1, 3, cooldown=3, area=1, look="sand"),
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


ITEMS = {i.id: i for i in _all()}


def name_of(kinds):
    """'bow or gun', for saying what a skill needs."""
    return " or ".join(WEAPONS[k][0].lower() for k in kinds)


# ---- small pictures, 16 by 16, drawn here so that nothing waits for art
TINTS = {"iron": ((214, 218, 226), (150, 156, 172), (92, 96, 114)), "steel": ((226, 240, 255), (150, 186, 226), (78, 104, 150)), "ash": ((236, 210, 164), (190, 150, 100), (122, 88, 58)),
         "yew": ((240, 176, 110), (182, 104, 58), (112, 56, 38)), "leather": ((214, 158, 104), (160, 104, 64), (100, 62, 42)), "studded": ((190, 150, 120), (122, 88, 74), (74, 52, 50)),
         "wool": ((236, 228, 210), (190, 178, 156), (130, 118, 104)), "silk": ((190, 206, 255), (116, 132, 220), (70, 74, 156)), "special": ((255, 236, 150), (240, 168, 60), (166, 86, 40)),
         "cloth": ((240, 214, 140), (206, 150, 76), (132, 82, 48))}
SHAPES = {          # lines and dots on the grid: (shade, x0, y0, x1, y1, width)
    "sword": ((1, 4, 12, 13, 3, 3), (0, 5, 11, 13, 3, 1), (2, 3, 8, 8, 13, 2), (2, 2, 14, 4, 12, 2)),
    "dagger": ((1, 6, 10, 12, 4, 3), (0, 7, 9, 12, 4, 1), (2, 4, 8, 8, 12, 2), (2, 3, 13, 5, 11, 2)),
    "spear": ((2, 2, 14, 10, 6, 1), (1, 10, 6, 14, 2, 3), (0, 11, 5, 14, 2, 1)),
    "hammer": ((2, 3, 14, 9, 7, 2), (1, 7, 3, 13, 9, 5), (0, 8, 3, 13, 8, 1)),
    "staff": ((1, 3, 14, 11, 5, 2), (0, 11, 4, 13, 4, 4), (2, 10, 7, 13, 7, 1)),
    "rod": ((1, 4, 13, 10, 7, 2), (0, 11, 4, 12, 4, 4), (2, 3, 14, 4, 13, 2)),
    "bow": ((1, 4, 2, 11, 5, 2), (1, 11, 5, 13, 12, 2), (0, 4, 2, 13, 12, 1), (2, 10, 5, 12, 7, 2)),
    "gun": ((1, 3, 6, 14, 6, 3), (0, 4, 5, 14, 5, 1), (2, 3, 8, 5, 13, 3), (2, 8, 8, 9, 10, 2)),
    "fists": ((1, 4, 5, 12, 5, 5), (1, 4, 9, 11, 9, 4), (0, 4, 4, 12, 4, 1), (2, 4, 13, 11, 13, 2)),
    "heavy": ((1, 4, 5, 12, 5, 4), (1, 5, 10, 11, 10, 6), (0, 6, 5, 6, 11, 1), (2, 8, 4, 8, 13, 1), (2, 5, 13, 11, 13, 1)),
    "light": ((1, 4, 5, 12, 5, 3), (1, 5, 10, 11, 10, 6), (2, 7, 4, 9, 6, 1), (0, 6, 6, 6, 12, 1), (2, 5, 10, 11, 10, 1)),
    "robe": ((1, 5, 4, 11, 4, 3), (1, 6, 8, 10, 8, 5), (1, 4, 12, 12, 12, 4), (0, 8, 3, 8, 14, 1), (2, 5, 8, 11, 8, 1)),
    "boots": ((1, 5, 3, 5, 10, 4), (1, 5, 12, 11, 12, 4), (0, 4, 3, 4, 11, 1), (2, 4, 14, 12, 14, 1)),
    "rope": ((1, 4, 5, 12, 5, 2), (1, 4, 9, 12, 9, 2), (1, 4, 5, 4, 12, 2), (1, 12, 4, 12, 12, 2), (0, 5, 7, 11, 7, 1), (2, 5, 12, 12, 12, 2)),
    "scarf": ((1, 3, 5, 13, 5, 4), (1, 9, 7, 9, 14, 3), (0, 4, 4, 12, 4, 1), (2, 8, 14, 11, 14, 1)),
    "ring": ((1, 5, 7, 11, 7, 1), (1, 4, 8, 4, 11, 2), (1, 12, 8, 12, 11, 2), (1, 5, 13, 11, 13, 2), (0, 7, 4, 9, 4, 3)),
    "charm": ((2, 4, 2, 8, 7, 1), (2, 12, 2, 8, 7, 1), (1, 8, 10, 8, 10, 6), (0, 7, 9, 7, 9, 2)),
    "belt": ((1, 2, 8, 14, 8, 4), (0, 7, 6, 10, 6, 1), (2, 7, 8, 10, 8, 2), (0, 7, 10, 10, 10, 1)),
    "bracelet": ((1, 4, 5, 12, 5, 2), (1, 3, 8, 3, 10, 2), (1, 13, 8, 13, 10, 2), (1, 4, 12, 12, 12, 2), (0, 7, 12, 9, 12, 3)),
    "veil": ((1, 4, 4, 12, 4, 3), (1, 5, 9, 11, 9, 6), (0, 5, 5, 5, 12, 1), (2, 8, 6, 8, 13, 1)),
}
_drawn = {}


def icon(item, size=48):
    """A picture of an item."""
    import pygame
    key = item.id, size
    if key not in _drawn:
        im = pygame.Surface((16, 16), pygame.SRCALPHA)
        shades = TINTS[item.tint]
        for dark in (True, False):
            for shade, x0, y0, x1, y1, w in SHAPES[item.kind]:
                steps = max(abs(x1 - x0), abs(y1 - y0), 1)
                for i in range(steps + 1):
                    x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
                    g = 1 if dark else 0
                    im.fill((20, 16, 26) if dark else shades[shade], (x - w // 2 - g, y - w // 2 - g, w + 2 * g, w + 2 * g))
        _drawn[key] = pygame.transform.scale(im, (size, size))
    return _drawn[key]
