"""How the other side thinks. The sim uses it to play the squad too."""
from .rules import DIRS, direction, dist


def _danger(b, u, p):
    """A rough count of who could come and hit you on that tile."""
    return sum(1 for f in b.foes_of(u) if dist(f.pos, p) <= f.move + 1)


def _score(b, u, skill, p, frm):
    if skill.kind == "throw":
        return 50
    if skill.kind in ("save", "rope"):
        t = b.at(p)
        return (30 if t.hp < t.max_hp * .6 else 0) if "saver" not in t.status and "hidden" not in t.status else 0
    if skill.kind == "light":
        return 20 if any(o.side == u.side and o.hp < o.max_hp * .6 for o in b.units if o.up) else 0
    if skill.kind == "snap":
        _, prev = b._paths(u, b.walk_range(u))
        hits = [(o, b.damage(u, skill, o, frm)[0]) for o in b.threaded(u, frm, b.path_to(frm, prev))]
        return sum(min(n, o.hp + o.ward) + (18 if n >= o.hp + o.ward else 0) for o, n in hits)
    if skill.kind == "summon":
        return 16
    if skill.kind == "tame":
        return 40 * b.chance(u, b.at(p))
    if skill.kind in ("haste", "hasteall"):
        return 6
    if skill.kind == "rewind":
        t = u if p == frm else b.at(p)
        return min(t.max_hp - t.hp, max(0, t.started[1] - t.hp) + b.strength(u, skill)) * .8 if t.started else 0
    if skill.kind == "reoath":
        return 12 if u.status.get("oath", 0) < 2 else 0
    if skill.kind in ("build", "lift", "swap", "focus", "flood", "sink"):
        return 0                    # needs a person with a plan
    if skill.kind in ("wind", "chi"):
        n = u.max_hp * .3 if skill.kind == "wind" else b.strength(u, skill)
        who = [o for o in b.units if o.side == u.side and o.up and (o is u or skill.kind == "chi" and dist(o.pos, frm) == 1)]
        return sum(min(o.max_hp - o.hp, n) * .7 for o in who)
    if skill.kind == "fire":
        return 7 * sum(1 for o in b.foes_of(u) if o.pos in b.area(skill, p, frm) and o.pos not in b.fire)
    if skill.kind == "blast":
        hits = [(o, b.damage(u, skill, o, frm)[0]) for o in b.swept(u, skill, p, frm)]
        return (4 * len(hits) if skill.also else 0) + sum(min(n, o.hp + o.ward) + (18 if n >= o.hp + o.ward else 0) for o, n in hits)
    if skill.kind == "healarea":
        tiles, n = b.area(skill, p, frm), b.strength(u, skill)
        return sum(min(o.max_hp - o.hp, n) * (1.2 if o.hp < o.max_hp * .4 else .7) for o in b.units if o.side == u.side and o.up and (frm if o is u else o.pos) in tiles)
    if skill.kind in ("guard", "vanish"):
        return 2 * sum(1 for f in b.foes_of(u) if dist(f.pos, frm) <= 3) if skill.kind == "vanish" and u.hp * 2 < u.max_hp else 1
    if skill.kind == "bless":
        return 4
    if skill.kind in ("rally", "aegis"):
        who = sum(1 for o in b.units if o.side == u.side and o.up and dist(o.pos, frm) <= 2 and not (o.ward if skill.kind == "aegis" else "blessed" in o.status))
        return 2.6 * who if any(dist(f.pos, frm) <= 4 for f in b.foes_of(u)) else 0
    t = None if skill.target == "mast" else u if p == frm else b.at(p)
    if skill.kind == "strip":
        close = min((dist(f.pos, u.pos) for f in b.foes_of(u)), default=99)
        return (17 if u.role == "strip" else 6) + (5 if close > 3 else 0) + (10 if b.copper <= 2 else 0)
    if skill.kind in ("heal", "cleanse"):
        return min(t.max_hp - t.hp, b.strength(u, skill)) * (1.3 if t.hp < t.max_hp * .4 else .7)
    if skill.kind == "ward":
        near = sum(1 for f in b.foes_of(u) if dist(f.pos, t.pos) <= 4)
        return 0 if t.ward else 3 * near
    if skill.kind == "raise":
        return 40
    if skill.kind == "weather":
        return 6 if b.weather != skill.also and not (b.weather and b.turns % 4) else 0
    if skill.kind == "brace":
        return 2.5 * sum(1 for f in b.foes_of(u) if dist(f.pos, frm) <= 3)
    if skill.kind == "challenge":
        return 9 if t.role == "strip" and b.mast and dist(t.pos, b.mast) == 1 else 4
    if skill.kind == "sweep":
        hits = [(o, b.damage(u, skill, o, frm)[0]) for o in b.swept(u, skill, frm)]
        return sum(min(n, o.hp + o.ward) + (18 if n >= o.hp + o.ward else 0) for o, n in hits)
    amount, _ = b.damage(u, skill, t, frm)
    s = min(amount, t.hp + t.ward) + (18 if amount >= t.hp + t.ward else 0) + 8 * (1 - t.hp / t.max_hp)
    if skill.kind == "mark":
        s += 7 if "marked" not in t.status else -5
    if skill.kind in ("pin", "trip", "poison", "slow", "disarm", "stop", "drain"):
        s += 4
    if skill.kind == "run":
        s += 2
    if t.id == b.leader:
        s += 5
    if skill.kind == "shove":
        land, _, _, hit = b.shove_result(frm, t)
        s += 5 if hit and hit.side != u.side else -8 if hit else 0
        if t.role == "strip" and b.mast and dist(t.pos, b.mast) == 1 and dist(land, b.mast) > 1:
            s += 6
    if t.role == "strip" and b.mast and dist(t.pos, b.mast) == 1:
        s += 6
    return s


def _approach(b, u, reach):
    """Nobody in reach, so head for whatever this unit cares about."""
    if "challenged" in u.status:
        goals = [f.pos for f in b.foes_of(u) if f.id == u.status["challenged"]]
    elif u.role == "strip" and b.mast and b.copper > 0:
        goals = [b.mast]
    else:
        goals = []
    goals = goals or [f.pos for f in b.foes_of(u)]
    best, prev = b._paths(u, 999, through_units=True)
    ends = [(c, p) for p, c in best.items() if any(dist(p, g) == 1 for g in goals)]
    if not ends:
        return u.pos
    for p in reversed(b.path_to(min(ends)[1], prev)):
        if (p in reach or p == u.pos) and p not in b.cracked:
            return p
    safe = [p for p in reach if p not in b.cracked]
    return min(safe, key=lambda p: (dist(p, u.pos), p)) if u.pos in b.cracked and safe else u.pos


def plan(b, u):
    """(tile to stand on, skill or None, target tile, way to face)"""
    reach = b.reachable(u)
    keeps_away = any(s.ranged and s.target == "foe" for s in u.skills)
    best = (3.0, None)
    for frm in [u.pos, *reach]:
        base = b.tile(frm).h * 1.5 - (3 if b.tile(frm).kind == "water" else 0) - (8 if frm in b.fire else 0)
        kind = b.tile(frm).kind
        base += 5 * b.at_home(u, frm) + (2 if kind == "tall" else 0) + (3 if kind == "crystal" and u.mag > u.atk else 0)
        base -= 40 if frm in b.cracked else 0
        base += 6 * (1 - u.hp / u.max_hp) if kind == "flowers" else -6 if kind == "spores" and not b.at_home(u, frm) else 0
        if b.vents and b.steam - b.turns <= sum(1 for o in b.units if o.up) and b.steamed(frm):
            base -= 9
        base -= (3.0 if keeps_away or u.guest else .8) * _danger(b, u, frm) + .05 * dist(frm, u.pos)
        for skill in u.skills:
            if not b.ready(u, skill):
                continue
            for p in b.targets(u, skill, frm):
                raw = _score(b, u, skill, p, frm)
                if raw > 0 and raw + base > best[0]:
                    best = (raw + base, (frm, skill, p))
    if best[1]:
        frm, skill, p = best[1]
    else:
        frm, skill, p = _approach(b, u, reach), None, None
    foes = [f.pos for f in b.foes_of(u)]
    facing = direction(frm, min(foes, key=lambda q: dist(q, frm)), u.facing) if foes else u.facing
    return frm, skill, p, facing


def redactor_turn(b):
    """He's in no hurry. He finishes whoever's hurt, and lets the last one have their moment."""
    u, cross = b.active, b.active.skills[0]
    left = [f for f in b.foes_of(u) if "hidden" not in f.status]
    if not left:
        return b.end_turn()
    t = min(left, key=lambda f: (f.hp / f.max_hp, f.id != "oliver", dist(f.pos, u.pos)))
    reach = b.reachable(u)
    spots = [p for p in [u.pos, *reach] if b.in_range(cross, p, t.pos)]
    if spots:
        to = min(spots, key=lambda p: (abs(dist(p, t.pos) - 2), dist(p, u.pos)))
    else:
        to = min([u.pos, *reach], key=lambda p: (dist(p, t.pos), p))
    if to != u.pos:
        b.move(to)
    if b.in_range(cross, u.pos, t.pos) and (len(b.foes_of(u)) > 1 or b.saved):
        b.use(cross, t.pos)
    b.end_turn(direction(u.pos, t.pos, u.facing))


def take_turn(b):
    u = b.active
    if u is None:
        return
    if u.role == "redactor":
        return redactor_turn(b)
    frm, skill, p, facing = plan(b, u)
    if frm != u.pos:
        b.move(frm)
    if skill:
        b.use(skill, frm if skill.target == "self" else p)
        foes = [f.pos for f in b.foes_of(u)]
        if foes:
            facing = direction(u.pos, min(foes, key=lambda q: dist(q, u.pos)), u.facing)
        if skill.kind == "run" and not b.moved and not b.result:
            # hit, then get out of the way
            safe = min([u.pos, *b.reachable(u)], key=lambda p: (_danger(b, u, p), -b.tile(p).h, dist(p, u.pos)))
            if safe != u.pos:
                b.move(safe)
                facing = direction(u.pos, min(foes, key=lambda q: dist(q, u.pos)), u.facing) if foes else u.facing
    b.end_turn(facing)
