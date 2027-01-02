"""What each kind of ground does, and who's at home on it. The numbers are used in rules.py."""

from .beasts import EVOLVE

# kind: (name, what it does)
GROUND = {
    "grass": ("Grass", ""), "dirt": ("Road", ""), "stone": ("Ford", ""),
    "water": ("Water", "Slows movement."),
    "tall": ("Tall Grass", "25% less ranged damage. Fire spreads through it."),
    "mud": ("Mud", "Slows movement."),
    "gravel": ("Loose Gravel", "You get pushed 1 tile further."),
    "crystal": ("Crystal Ground", "Your magic deals 20% more damage."),
    "flowers": ("Healing Flowers", "Heals 8% health at the start of your turn."),
    "spores": ("Poison Mushrooms", "Deals 8% health at the start of your turn."),
    "paving": ("Old Paving", ""),
    "snow": ("Snow", ""),
    "ice": ("Ice", "You get pushed 2 tiles further."),
    "seastone": ("Stone Sea", ""), "marble": ("White Paving", ""), "planks": ("Deck", ""), "star": ("Mosaic", ""), "royal": ("Blue Stone", ""),
    "skystone": ("White Stone", ""), "goldgrass": ("Gold Grass", ""), "cracked": ("Worn Paving", ""), "bluepave": ("Blue Paving", ""), "sunfloor": ("Cobbles", ""),
    "slate": ("Loose Slate", ""), "nestfloor": ("Woven Floor", ""), "liftstone": ("Lift Stone", "Your magic deals 20% more damage."),
    "vent": ("Steam Vent", "Erupts every 3 rounds. Hurts anyone on it or next to it."),
}
HOME = "Deal 15% more damage and take 15% less. The ground can't slow or poison you."
HOMES = {
    **dict.fromkeys(("Knight", "Oathbearer", "Minotaur", "Skeleton", "guard", "axeman", "spearman"), "paving"),
    **dict.fromkeys(("ringwarden", "sentinel", "bombardier"), "bluepave"), **dict.fromkeys(("lancer", "stormcaller", "ironhound", "colossus"), "skystone"), **dict.fromkeys(("talon", "diver", "veyrguard", "windbow", "thunderpriest"), "nestfloor"),
    **dict.fromkeys(("Cleric", "Monk", "Veildancer", "healer", "mender"), "flowers"),
    **dict.fromkeys(("Wanderer", "Assassin", "Ranger", "Beastmaster", "Wolf", "Bear", "cutthroat", "thrower", "goblin"), "tall"),
    **dict.fromkeys(("Mage", "Hourwright", "Gargoyle", "fire", "frost"), "crystal"),
    **dict.fromkeys(("Engineer", "Juggernaut", "Skylancer", "Hawk", "Spinewolf", "Scorpion", "Drake"), "gravel"),
    **dict.fromkeys(("Tidecaller", "lizard"), "water"),
    **dict.fromkeys(("Boar", "Bog Drake", "Ghoul", "Zombie", "brute"), "mud"),
    **dict.fromkeys(("Necromancer", "Spider", "Wraith", "hexer", "cultist"), "spores"),
}

HOMES |= {**dict.fromkeys(("Legionnaire", "Warsaint", "Lionheart", "Inquisitor"), "paving"), **dict.fromkeys(("Oracle", "Valkyrie"), "flowers"), "Tideweaver": "water", "Falseface": "spores",
          **dict.fromkeys(("Void Sage", "Truthspeaker"), "crystal"), **dict.fromkeys(("Sky Corsair", "Captain"), "gravel"), **dict.fromkeys(("Thornwarden", "Pathfinder", "Deadeye"), "tall"),
          "Highlander": "snow", "Dark Knight": "spores", "Warden": "paving", "Huntsman": "tall", "Marshal": "marble", "Collector": "marble", "Ferrywoman": "water", "Cartographer": "marble", "Corsair": "planks", "Ironclad": "paving", "Nightingale": "flowers", "Goalkeeper": "grass", "Weatherman": "grass", "Clerk": "marble", "Gambler": "paving", "Mimic": "spores", "Stray": "dirt"}
HOMES |= {"Ram": "gravel", "Snow Leopard": "snow", "Snapper": "mud", "Bramble": "tall", "Treant": "tall", "Toadstool": "spores", "Nightbloom": "flowers",
          "Young Red Dragon": "gravel", "Young White Dragon": "ice", "Young Black Dragon": "spores", "Young Gold Dragon": "crystal", "Young Royal Dragon": "paving"}
for _old, _new in EVOLVE.items():
    HOMES[_new] = HOMES[_old]


def name(kind):
    return GROUND.get(kind, ("Cover", ""))[0]
