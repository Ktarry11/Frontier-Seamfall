"""The class wheel. Each ring sits between the two below it."""

from .masters import TEXT
from .secrets import ABOUT

STARTERS = (("Knight", "Tank. High Health and Defense."),
            ("Cleric", "Healer. Heals, shields and revives allies."),
            ("Wanderer", "Fast melee fighter. High Speed and Move."),
            ("Assassin", "Melee damage. Strongest from behind."),
            ("Mage", "Ranged magic damage and area spells."),
            ("Engineer", "Support. Builds cover, heals and throws bombs."),
            ("Monk", "Melee control. Stops enemies moving or attacking."),
            ("Ranger", "Ranged damage. Strongest from high ground."))
ADVANCED = (("Oathbearer", "Tank and support. Completes oaths to gain power."),
            ("Tidecaller", "Support. Pushes and pulls units with water."),
            ("Veildancer", "Melee damage. Leaves a trail that damages enemies."),
            ("Necromancer", "Magic damage. Stronger as units fall. Can bind undead monsters to your side."),
            ("Hourwright", "Magic support. Returns a tile to an earlier turn."),
            ("Juggernaut", "Melee damage. Breaks terrain and throws enemies."),
            ("Beastmaster", "Summoner. Fights alongside animals and can tame wild ones."),
            ("Skylancer", "Mobile damage. Jumps onto enemies from above."))
MASTERS = (("Legionnaire", "Tank. Stores damage taken and deals it back."),
           ("Oracle", "Support. Sees enemy turns early and changes one."),
           ("Tideweaver", "Area magic. Floods the map."),
           ("Falseface", "Copies fallen units."),
           ("Void Sage", "Magic control. Removes an enemy's turn."),
           ("Sky Corsair", "Mobile damage. Raises platforms."),
           ("Warsaint", "Melee damage. Charges through a line of enemies."),
           ("Thornwarden", "Support. Grows trees that block, heal and damage."))
RINGS = (("Starter", STARTERS), ("Advanced", ADVANCED), ("Master", MASTERS))


def unlock(ring):
    """The level both classes below it have to be."""
    return (1, 8, 15)[ring]


def needs(ring, i):
    """The two classes in the ring below that make this one."""
    if ring == 1:
        return [(0, i), (0, (i + 1) % 8)]
    if ring == 2:
        return [(1, (i + 7) % 8), (1, i)]
    return []


def leads(ring, i):
    if ring == 2:
        return []
    return [(ring + 1, j) for j in range(8) if (ring, i) in needs(ring + 1, j)]


def name(ring, i):
    return RINGS[ring][1][i][0]


def text(ring, i):
    return RINGS[ring][1][i][1]


def about(job):
    """What a class is like, whether or not it's on the wheel."""
    spot = find(job)
    return text(*spot) if spot else TEXT.get(job) or ABOUT[job]


def find(job):
    return next(((r, i) for r, (_, row) in enumerate(RINGS) for i, (n, _) in enumerate(row) if n == job), None)


def chain(ring, i):
    """A class and everything under it."""
    out = {(ring, i)}
    for n in needs(ring, i):
        out |= chain(*n)
    return out
