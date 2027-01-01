"""The people you keep between fights: their levels, classes and skills."""
import random
from dataclasses import dataclass, field, replace

from . import classes as wheel
from .gear import ITEMS, USES, WEAPONS
from .rules import Unit
from .skills import BASICS, BY_ID, JOBS, STARTERS

MOST_SKILLS = 6
NEXT = 100                      # experience for a level, for people and classes both
TOP = 99                        # the highest level a person can reach
CLASS_TOP = 20                  # and the highest in one class, where you learn its last skill
FOR_ACTING, FOR_DEFEAT, FOR_WINNING = 10, 20, 50


@dataclass
class Person:
    id: str
    name: str
    art: str
    job: str
    extra: dict                                     # what makes them a bit different from anyone else in their class
    level: int = 1
    xp: int = 0
    classes: dict = field(default_factory=dict)     # class -> [level, experience]
    picked: list = field(default_factory=list)      # ids of the skills they bring
    gear: dict = field(default_factory=dict)        # slot -> item id

    @property
    def look(self):
        """Which version of a class's outfit to show: m or f."""
        return "f" if self.id == "freja" or self.art == "folk_f" else "m"

    @property
    def hired(self):
        """Somebody with no story. They can be any class, and they can be let go."""
        return self.id.startswith("hire")

    def class_level(self, job=None):
        return self.classes.get(job or self.job, [1, 0])[0]

    def knows(self, skill_id):
        return any(s.id == skill_id and job in self.classes and self.class_level(job) >= need
                   for job, j in JOBS.items() for need, s in j.skills)

    def stats(self, job=None):
        j, up = JOBS[job or self.job], self.level - 1
        out = dict(hp=j.hp + j.grow[0] * up, atk=j.atk + j.grow[1] * up, mag=j.mag + j.grow[2] * up, dfn=j.dfn, res=j.res,
                   speed=j.speed, move=j.move, climb=j.climb)
        for k, v in self.extra.items():
            out[k] += v
        for i in self.gear.values():
            if ITEMS[i].fits(job or self.job):
                for k, v in ITEMS[i].stats.items():
                    out[k] += v
        return out

    def can(self, job):
        """Starters are open to everybody. The next ones need two classes at the right level."""
        if job not in JOBS:
            return False
        spot = wheel.find(job)
        return all(self.classes.get(wheel.name(*c), [0])[0] >= wheel.unlock(spot[0]) for c in wheel.needs(*spot))

    @property
    def weapon(self):
        """The kind of weapon they're holding. Everybody has an old one to fall back on."""
        i = self.gear.get("weapon")
        return ITEMS[i].kind if i and ITEMS[i].fits(self.job) else USES[self.job][0]

    def skills(self):
        """What they bring to a fight: the ones they picked, then whatever their gear teaches."""
        out = []
        for i in self.picked:
            sk = BY_ID[i]
            if i in BASICS:                 # a basic attack does whatever the weapon does
                _, near, far, shot, look = WEAPONS[self.weapon]
                sk = replace(sk, rmin=near, rmax=far, ranged=shot, look=look, needs=())
            out.append(sk)
        return tuple(out) + tuple(ITEMS[i].skill for i in self.gear.values() if ITEMS[i].skill and ITEMS[i].fits(self.job))

    def become(self, job):
        """Change class. That class's skills go first, and old ones fill what's left."""
        self.classes.setdefault(job, [1, 0])
        before, self.job = self.picked, job
        mine = [s.id for need, s in JOBS[job].skills if need <= self.class_level(job)]
        if any(i in BASICS for i in mine):          # one basic attack is enough
            before = [i for i in before if i not in BASICS]
        if job not in STARTERS:                     # these don't come with one, so keep it
            mine = [i for i in before if i in BASICS][:1] + mine
        self.picked = (mine + [i for i in before if i not in mine])[:MOST_SKILLS]

    def toggle(self, skill_id):
        """Bring a skill or leave it behind. You always keep at least one that can hurt somebody."""
        if skill_id in self.picked:
            rest = [i for i in self.picked if i != skill_id]
            if any(BY_ID[i].target in ("foe", "tile") and BY_ID[i].power for i in rest):
                self.picked = rest
                return True
        elif skill_id in BASICS and self.knows(skill_id):
            self.picked = [skill_id] + [i for i in self.picked if i not in BASICS][:MOST_SKILLS - 1]
            return True
        elif self.knows(skill_id) and len(self.picked) < MOST_SKILLS:
            self.picked.append(skill_id)
            return True
        return False

    def gain(self, amount):
        """Adds experience. Gives back what's new, in words."""
        news = []
        self.xp += amount
        while self.xp >= NEXT and self.level < TOP:
            self.xp -= NEXT
            self.level += 1
            news.append(f"Reached level {self.level}")
        c = self.classes[self.job]
        c[1] += amount
        while c[1] >= NEXT and c[0] < CLASS_TOP:
            c[1] -= NEXT
            c[0] += 1
            news.append(f"{self.job} level {c[0]}")
            for need, s in JOBS[self.job].skills:
                if need == c[0]:
                    news.append(f"Learned {s.name}")
                    if len(self.picked) < MOST_SKILLS:
                        self.picked.append(s.id)
        if self.level == TOP:
            self.xp = min(self.xp, NEXT - 1)
        if c[0] == CLASS_TOP:
            c[1] = min(c[1], NEXT - 1)
        return news

    def unit(self, pos, facing="up"):
        s, j = self.stats(), JOBS[self.job]
        return Unit(self.id, self.name, self.job, "squad", self.art, pos, s["hp"], s["atk"], s["move"], s["speed"],
                    self.skills(), facing, weapon=self.weapon, portrait=self.art, climb=s["climb"], mag=s["mag"], dfn=s["dfn"], res=s["res"],
                    trait=j.trait, sure_footed=j.trait == "sure", ward=round(s["hp"] * .25) if j.trait == "ready" else 0, level=self.level)


def first_party():
    """Hugo, Wyatt and Oliver. They start with two skills each and learn the rest."""
    party = [Person("hugo", "Hugo", "hugo", "Knight", {"hp": -3, "atk": 1, "speed": 1}), Person("wyatt", "Wyatt", "wyatt", "Ranger", {}),
             Person("oliver", "Oliver", "oliver", "Cleric", {})]
    for p in party:
        p.classes[p.job] = [1, 0]
        p.become(p.job)
    return party


def new_party(level=1):
    """Tarek, Freja and Joss. They start at the level that the first three had got to."""
    party = [Person("tarek", "Tarek", "tarek", "Knight", {"hp": 4}), Person("freja", "Freja", "freja", "Cleric", {"hp": 2}),
             Person("joss", "Joss", "wanderer", "Wanderer", {"hp": 2})]
    for p in party:
        p.level = level
        p.classes[p.job] = [max(3, min(5, level)), 0]
        p.become(p.job)
    return party


MEN = ("Bram", "Colm", "Garrick", "Ned", "Perrin", "Tobin", "Wick", "Alder", "Hob", "Lorcan")
WOMEN = ("Cora", "Tess", "Mabel", "Edda", "Hattie", "Orla", "Una", "Birdie", "Maud", "Sorrel")


def hireling(seed, level):
    """Somebody looking for work. The same seed is always the same person."""
    r = random.Random(seed)
    look = r.choice("mf")
    p = Person(f"hire{seed}", r.choice(MEN if look == "m" else WOMEN), f"folk_{look}", r.choice(STARTERS), {})
    p.level = max(1, level)
    p.classes[p.job] = [max(2, min(5, level)), 0]
    p.become(p.job)
    return p


def pack(party):
    return [dict(id=p.id, job=p.job, level=p.level, xp=p.xp, classes=p.classes, picked=p.picked, gear=p.gear) for p in party]


def unpack(rows, start=None):
    """Reads a saved party. Anything that doesn't make sense goes back to how it starts."""
    party = (start or new_party)()
    for d in rows:
        if isinstance(d, dict) and str(d.get("id", "")).startswith("hire") and str(d["id"])[4:].isdigit() and len(party) < 6:
            party.append(hireling(int(d["id"][4:]), 1))
    for p in party:
        try:
            d = next(r for r in rows if r["id"] == p.id)
            classes = {j: [max(1, min(CLASS_TOP, int(c[0]))), max(0, min(NEXT - 1, int(c[1])))] for j, c in d["classes"].items() if j in JOBS}
            if d["job"] not in classes:
                continue
            level, xp = max(1, min(TOP, int(d["level"]))), max(0, min(NEXT - 1, int(d["xp"])))
            picked = list(dict.fromkeys(d["picked"]))
        except (StopIteration, KeyError, TypeError, ValueError, AttributeError, IndexError):
            continue
        p.classes, p.job, p.level, p.xp = classes, d["job"], level, xp
        worn = d.get("gear") if isinstance(d.get("gear"), dict) else {}
        p.gear = {s: i for s, i in worn.items() if isinstance(i, str) and i in ITEMS and ITEMS[i].slot == s and ITEMS[i].fits(p.job)}
        p.picked = [i for i in picked if p.knows(i)][:MOST_SKILLS]
        if not any(BY_ID[i].power and BY_ID[i].target in ("foe", "tile") for i in p.picked):
            p.become(p.job)
    return party
