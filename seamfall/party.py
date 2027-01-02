"""The people you keep between fights: their levels, classes and skills."""
import random
from dataclasses import dataclass, field, replace

from . import classes as wheel
from . import names
from .beasts import BEASTS, EVOLVE, evolves_at, NAMES, SIZES, art_of
from .gear import ITEMS, USES, CAST, WEAPONS
from .rules import Unit
from .terrain import HOMES
from . import masters, secrets
from .skills import BASICS, JOBS, KNOWN, PASSIVES, STARTERS

EVERY = {**JOBS, **BEASTS}
BASIC = JOBS["Knight"].skills[0][1]
MOST_RESERVE = 18               # how many can wait at camp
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
    second: str = ""                                # the other class whose skills they bring
    passives: dict = field(default_factory=dict)    # slot -> passive id
    gear: dict = field(default_factory=dict)        # slot -> item id

    @property
    def look(self):
        """Which version of a class's outfit to show: m or f."""
        return "f" if self.id == "freja" or self.art == "folk_f" or self.id in HEROES and HEROES[self.id].woman else "m"

    @property
    def hired(self):
        """Somebody with no story. They can be any class, and they can be let go."""
        return self.id.startswith(("hire", "beast"))

    @property
    def beast(self):
        """A monster. It keeps the class it was born with."""
        return self.job in BEASTS

    @property
    def next_form(self):
        """What a monster can turn into, if there's anything."""
        return EVOLVE.get(self.job)

    def evolve(self):
        """Bigger, stronger, and one more skill. It's still the same animal, with the same name."""
        if self.next_form and self.level >= evolves_at(self.job):
            old, self.job = self.job, self.next_form
            self.classes = {self.job: self.classes[old]}
            self.art = art_of(self.job)

    def class_level(self, job=None):
        return self.classes.get(job or self.job, [1, 0])[0]

    def knows(self, skill_id):
        return any(s.id == skill_id and job in self.classes and self.class_level(job) >= need
                   for job, j in EVERY.items() for need, s in j.skills)

    def stats(self, job=None):
        j, up = EVERY[job or self.job], self.level - 1
        out = dict(hp=j.hp + j.grow[0] * up, atk=j.atk + j.grow[1] * up, mag=j.mag + j.grow[2] * up, dfn=j.dfn, res=j.res,
                   speed=j.speed, move=j.move, climb=j.climb)
        for k, v in self.extra.items():
            out[k] += v
        if self.beast:                          # most of them can't wear anything, so they're stronger to begin with
            bare = self.job not in USES
            out["hp"] = round(out["hp"] * (1.18 if bare else 1.08))
            out["atk"], out["mag"] = (round(out[k] * (1.16 if bare else 1.04)) for k in ("atk", "mag"))
            out["dfn"] += 5 if bare else 0
        if j.trait == "bare":                   # the less you've got, the better
            k = 1 + .18 * sum(slot not in self.gear for slot in ("weapon", "armor", "accessory"))
            out |= {s: round(out[s] * k) for s in ("hp", "atk", "mag")}
        for i in self.gear.values():
            if ITEMS[i].fits(job or self.job):
                for k, v in ITEMS[i].stats.items():
                    out[k] += v
        return out

    @property
    def own(self):
        """The class that only they can be, if they've got one."""
        return masters.HEROES.get(self.id, ("",))[0]

    def can(self, job):
        """Starters are open to everybody. The next ones need two classes at the right level."""
        if job not in JOBS or self.beast:
            return False
        if job in masters.LATER:
            return masters.LATER[job] == self.id and (LATE["on"] or job in self.classes)
        if job in masters.ONLY:
            return masters.ONLY[job] == self.id and (self.level >= masters.OPENS or job in self.classes)
        if job in secrets.SECRET:
            return job in KNOWN_SECRETS or job in self.classes
        spot = wheel.find(job)
        return all(self.classes.get(wheel.name(*c), [0])[0] >= wheel.unlock(spot[0]) for c in wheel.needs(*spot))

    @property
    def weapon(self):
        """The kind of weapon they're holding. Everybody has an old one to fall back on."""
        if self.beast and not ("weapon" in self.gear and self.job in USES):
            return ""
        i = self.gear.get("weapon")
        return ITEMS[i].kind if i and ITEMS[i].fits(self.job) else USES[self.job][0]

    def learned(self, job):
        """Every skill they know from one class."""
        return [s for need, s in EVERY[job].skills if job in self.classes and need <= self.class_level(job)]

    def skills(self):
        """What they bring to a fight: an attack, everything from their class, everything from their second one, then gear."""
        mine = self.learned(self.job)
        out = [] if self.beast else [self.attack()]
        out += [s for s in mine if s.id not in BASICS]
        if self.second:
            out += [s for s in self.learned(self.second) if s.id not in BASICS]
        out += [ITEMS[i].skill for i in self.gear.values() if ITEMS[i].skill and ITEMS[i].fits(self.job)]
        if self.job in KNOWN and KNOWN[self.job] not in out:
            out.append(KNOWN[self.job])
        return tuple(out)

    def attack(self):
        """A basic attack does whatever the weapon does."""
        own = next((s for _, s in EVERY[self.job].skills if s.id in BASICS), BASIC)
        _, near, far, shot, look = WEAPONS[self.weapon]
        return replace(own, rmin=near, rmax=far, ranged=shot, look=look, needs=(), magic=self.weapon in CAST)

    def sets(self):
        """(class, ids) for the two groups of skills in the menu."""
        return tuple((j, tuple(s.id for s in self.learned(j) if s.id not in BASICS)) for j in (self.job, self.second) if j and not self.beast)

    def has_passive(self, i):
        p = PASSIVES[i]
        return p.job in self.classes and self.class_level(p.job) >= p.level

    def take(self, slot, i):
        """Put a passive on, or take it off if it's on already."""
        if i and self.has_passive(i) and PASSIVES[i].slot == slot and self.passives.get(slot) != i:
            self.passives[slot] = i
        else:
            self.passives.pop(slot, None)

    def study(self, job):
        """Choose the second class."""
        if not self.beast and job in self.classes and job != self.job:
            self.second = "" if self.second == job else job

    def become(self, job):
        """Change class. The old one turns into the second one, unless they've already chosen it."""
        self.classes.setdefault(job, [1, 0])
        before, self.job = self.job, job
        if before != job and before in self.classes and (not self.second or self.second == job):
            self.second = before
        if self.second == job or self.beast:
            self.second = ""

    def gain(self, amount):
        """Adds experience. Gives back what's new, in words."""
        news = []
        self.xp += amount
        while self.xp >= NEXT and self.level < TOP:
            self.xp -= NEXT
            self.level += 1
            news.append(f"Reached level {self.level}")
            if self.own and self.level == masters.OPENS:
                news.append(f"New class, only for {self.name}: {self.own}")
        c = self.classes[self.job]
        c[1] += amount
        while c[1] >= NEXT and c[0] < CLASS_TOP:
            c[1] -= NEXT
            c[0] += 1
            news.append(f"{self.job} level {c[0]}")
            for need, s in EVERY[self.job].skills:
                if need == c[0]:
                    news.append(f"Learned {s.name}")
            for p in PASSIVES.values():
                if (p.job, p.level) == (self.job, c[0]):
                    news.append(f"Learned {p.name} ({p.slot})")
                    self.passives.setdefault(p.slot, p.id)
        if self.level == TOP:
            self.xp = min(self.xp, NEXT - 1)
        if c[0] == CLASS_TOP:
            c[1] = min(c[1], NEXT - 1)
        return news

    def unit(self, pos, facing="up"):
        s, j = self.stats(), EVERY[self.job]
        extra = tuple(i for i in self.passives.values() if i != j.trait)
        both = (j.trait, *extra)
        return Unit(self.id, self.name, self.job, "squad", self.art, pos, s["hp"], s["atk"], s["move"] + ("move1" in extra), s["speed"],
                    self.skills(), facing, weapon=self.weapon, portrait=self.art, climb=9 if {"fly", "sky"} & set(both) else s["climb"] + 2 * ("climb2" in extra), extra=extra, sets=self.sets(), ct=50 if "early" in extra else 0, mag=s["mag"], dfn=s["dfn"], res=s["res"],
                    trait=j.trait, sure_footed=bool({"sure", "fly", "wade", "sky", "deep"} & set(both)), size=SIZES.get(self.job, 1.0), home=HOMES.get(self.job, ""), ward=round(s["hp"] * .25) if "ready" in both else 0, level=self.level)


@dataclass(frozen=True)
class Hero:
    """Somebody with a name, a story and a look of their own, who joins later on."""
    name: str
    job: str
    extra: dict = field(default_factory=dict)
    woman: bool = False

    def person(self, level):
        id = next(i for i, h in HEROES.items() if h is self)
        p = Person(id, self.name, id, self.job, dict(self.extra))
        p.level = level
        p.classes[p.job] = [max(3, min(12, level)), 0]
        if self.job not in STARTERS:            # they came up through the two before it
            for c in wheel.needs(*wheel.find(self.job)):
                p.classes[wheel.name(*c)] = [8, 0]
            p.second = wheel.name(*wheel.needs(*wheel.find(self.job))[0])
        return p


HEROES = {
    "pasang": Hero("Pasang", "Juggernaut", {"hp": 2, "climb": 1}), "sophia": Hero("Sophia", "Mage", {"mag": 2}, True),
    "isla": Hero("Isla", "Ranger", {"atk": 1, "climb": 1}, True), "fiona": Hero("Fiona", "Oathbearer", {"dfn": 3}, True),
    "henrik": Hero("Henrik", "Hourwright", {"res": 5}), "graham": Hero("Graham", "Necromancer", {"hp": 2}),
    "gunnar": Hero("Gunnar", "Oathbearer", {"hp": 4}), "saoirse": Hero("Saoirse", "Skylancer", {"atk": 1}, True),
    # born in this world, like Joss
    "edric": Hero("Edric", "Knight", {"atk": 2}), "jory": Hero("Jory", "Ranger", {"move": 1}), "bastian": Hero("Bastian", "Oathbearer", {"hp": 5}),
    "lucan": Hero("Lucan", "Assassin", {"speed": 1}), "hester": Hero("Hester", "Tidecaller", {"res": 3}, True), "maren": Hero("Maren", "Mage", {"mag": 2}, True),
    "salvador": Hero("Salvador", "Wanderer", {"atk": 1, "hp": 3}),
    # from up in the sky
    "vael": Hero("Vael", "Knight", {"dfn": 3, "hp": 3}), "irrik": Hero("Irrik", "Skylancer", {"speed": 1, "climb": 3}), "hale": Hero("Hale", "Knight", {"atk": 2}),
    # not much of a hero. He'd say so himself
    "kieran": Hero("Kieran", "Assassin", {"hp": 4}),
}
CORE = ("tarek", "freja", "joss", "hugo", "wyatt", "oliver")      # these always come along


def first_party():
    """Hugo, Wyatt and Oliver. They start with two skills each and learn the rest."""
    party = [Person("hugo", "Hugo", "hugo", "Knight", {"hp": -3, "atk": 1, "speed": 1}), Person("wyatt", "Wyatt", "wyatt", "Ranger", {}),
             Person("oliver", "Oliver", "oliver", "Cleric", {})]
    for p in party:
        p.classes[p.job] = [1, 0]
        p.become(p.job)
    return party


# how the three of them look, before and after the six months they spent running
LOOKS = {"joss": ("wanderer", "joss2"), "tarek": ("tarek", "tarek2"), "freja": ("freja", "freja2")}


LATE = {"on": False}            # has it been six months yet?
KNOWN_SECRETS = set()           # Story.dress() fills this in
FACES = {who: two[0] for who, two in LOOKS.items()}


def dress(late, people=()):
    """Changes what they wear and their portraits, everywhere at once."""
    LATE["on"] = bool(late)
    FACES.update({who: two[late] for who, two in LOOKS.items()})
    for p in people:
        if p.id in LOOKS:
            p.art = FACES[p.id]


def new_party(level=1):
    """Tarek, Freja and Joss. They start at the level that the first three had got to."""
    party = [Person("tarek", "Tarek", FACES["tarek"], "Knight", {"hp": 4}), Person("freja", "Freja", FACES["freja"], "Cleric", {"hp": 2}),
             Person("joss", names.you, FACES["joss"], "Wanderer", {"hp": 2})]
    for p in party:
        p.level = level
        p.classes[p.job] = [max(3, min(5, level)), 0]
        p.become(p.job)
    return party


MEN = ("Bram", "Colm", "Garrick", "Ned", "Perrin", "Tobin", "Wick", "Alder", "Hob", "Lorcan")
WOMEN = ("Cora", "Tess", "Mabel", "Edda", "Hattie", "Orla", "Una", "Birdie", "Mavis", "Sorrel")


OWN_ART = {"Dev": "dev"}         # people who can be any class, but look like themselves


def hireling(seed, level):
    """Somebody looking for work. The same seed is always the same person."""
    r = random.Random(seed)
    look = r.choice("mf")
    p = Person(f"hire{seed}", r.choice(MEN if look == "m" else WOMEN), f"folk_{look}", r.choice(STARTERS), {})
    p.level = max(1, level)
    p.classes[p.job] = [max(2, min(5, level)), 0]
    p.become(p.job)
    return p


def tamed(seed, kind, level):
    """A monster that's joined you."""
    p = Person(f"beast{seed}", random.Random(seed).choice(NAMES), art_of(kind), kind, {})
    p.level = max(1, level)
    p.classes[kind] = [min(CLASS_TOP, p.level), 0]
    p.become(kind)
    return p


def pack(party):
    return [dict(id=p.id, name=p.name, job=p.job, level=p.level, xp=p.xp, classes=p.classes, second=p.second, passives=p.passives, gear=p.gear) for p in party]


def unpack(rows, start=None, most=6):
    """Reads a saved party. Anything that doesn't make sense goes back to how it starts."""
    party = (start or new_party)()
    for d in rows:
        who = str(d.get("id", "")) if isinstance(d, dict) else ""
        if len(party) < most and who not in [p.id for p in party]:
            if who.startswith("hire") and who[4:].isdigit():
                party.append(hireling(int(who[4:]), 1))
            elif who in HEROES:
                party.append(HEROES[who].person(1))
            elif who in LOOKS:
                party.append(next(p for p in new_party() if p.id == who))
            elif who.startswith("beast") and who[5:].isdigit() and d.get("job") in BEASTS:
                party.append(tamed(int(who[5:]), d["job"], 1))
    for p in party:
        try:
            d = next(r for r in rows if r["id"] == p.id)
            classes = {j: [max(1, min(CLASS_TOP, int(c[0]))), max(0, min(NEXT - 1, int(c[1])))] for j, c in d["classes"].items() if (j == p.job if p.beast else j in JOBS)}
            if d["job"] not in classes:
                continue
            level, xp = max(1, min(TOP, int(d["level"]))), max(0, min(NEXT - 1, int(d["xp"])))
        except (StopIteration, KeyError, TypeError, ValueError, AttributeError, IndexError):
            continue
        if p.hired and names.good(d.get("name")):
            p.name = d["name"]
            p.art = OWN_ART.get(p.name, p.art)
        p.classes, p.job, p.level, p.xp = classes, d["job"], level, xp
        worn = d.get("gear") if isinstance(d.get("gear"), dict) else {}
        p.gear = {s: i for s, i in worn.items() if isinstance(i, str) and i in ITEMS and ITEMS[i].slot == s and ITEMS[i].fits(p.job)}
        p.second = d["second"] if d.get("second") in classes and d["second"] != p.job and not p.beast else ""
        worn = d.get("passives") if isinstance(d.get("passives"), dict) else {}
        p.passives = {k: i for k, i in worn.items() if isinstance(i, str) and i in PASSIVES and PASSIVES[i].slot == k and p.has_passive(i)}
    return party
