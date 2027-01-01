"""The class wheel. Each ring sits between the two below it."""

STARTERS = (("Knight", "Blocks the way and shoves enemies."),
            ("Cleric", "Heals allies and revives the fallen."),
            ("Wanderer", "Walks over rough ground without slowing down."),
            ("Assassin", "Does a lot of damage from behind."),
            ("Mage", "Sets tiles on fire."),
            ("Engineer", "Builds cover and machines."),
            ("Monk", "Stops enemies from moving or attacking."),
            ("Ranger", "Shoots from far away, and further from high ground."))
ADVANCED = (("Oathbearer", "Makes a promise each fight and gets stronger by keeping it."),
            ("Tidecaller", "Uses water to push and pull people."),
            ("Veildancer", "Leaves a thread behind when moving, then snaps it on enemies."),
            ("Necromancer", "Uses the last skill of anyone who has fallen."),
            ("Hourwright", "Marks a tile, then turns it back to how it was."),
            ("Juggernaut", "Breaks the ground and throws people."),
            ("Beastmaster", "Fights with animals and herds enemies around."),
            ("Skylancer", "Climbs anything and drops on enemies from above."))
MASTERS = (("Legionnaire", "Stores the damage they take, then hits back with it."),
           ("Oracle", "Sees enemy turns before they happen and changes one."),
           ("Tideweaver", "Floods the map, with skills for high and low water."),
           ("Falseface", "Takes the face of someone who has fallen."),
           ("Void Sage", "Removes an enemy's turn."),
           ("Sky Corsair", "Raises platforms and rides the wind."),
           ("Warsaint", "Charges through everything in a line."),
           ("Thornwarden", "Grows trees that block, heal and hurt."))
RINGS = (("Starter", STARTERS), ("Advanced", ADVANCED), ("Master", MASTERS))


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


def find(job):
    return next(((r, i) for r, (_, row) in enumerate(RINGS) for i, (n, _) in enumerate(row) if n == job), None)


def chain(ring, i):
    """A class and everything under it."""
    out = {(ring, i)}
    for n in needs(ring, i):
        out |= chain(*n)
    return out
