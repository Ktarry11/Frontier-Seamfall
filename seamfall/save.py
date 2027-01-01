"""Remembers how far you've got. Kept in save.json next to the game."""
import json
import pathlib

from . import names
from .gear import ITEMS, TWO
from .lowbridge import PLACES, Story
from .party import MOST_RESERVE, first_party, new_party, pack, unpack
from .scenario import SAVED

FILE = pathlib.Path(__file__).resolve().parents[1] / "save.json"


def load():
    """Where you are in the story, or None if there's nothing to go back to."""
    try:
        d = json.loads(FILE.read_text())
        part, at, saved = d["part"], d["at"], d.get("saved")
        done = {p for p in d["done"] if p in PLACES}
        talked = {t for t in d["talked"] if isinstance(t, str)}
        trouble = {p: int(n) for p, n in d["trouble"].items() if p in done and PLACES[p].foes}
        names.call(d.get("you", names.DEFAULT))
        party = unpack(d["party"] if isinstance(d["party"], list) else [], first_party if part == 0 else list if "chapter 4" in talked else new_party)
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None
    if part not in (0, 1) or at not in PLACES or saved not in (None, *SAVED) or not done:
        return None
    if done & {"paper", "tents"}:           # from before there was anything in between
        done |= {"white", "halfway"}
    if "bridge" in done:
        done |= {"sheds" if "paper" in done else "night", "letters", "lake", "three", "street", "gate"}
    fights = d.get("fights", 0)
    st = Story(party, part, at, saved, done, talked, fights if type(fights) is int and fights >= 0 else 0, trouble=trouble)
    gold, bag, packs = d.get("gold", 100), d.get("bag"), d.get("packs")
    st.gold = gold if type(gold) is int and gold >= 0 else 100
    st.bag = {i: n for i, n in bag.items() if i in ITEMS and type(n) is int and 0 < n < 1000} if isinstance(bag, dict) else {}
    st.rest = unpack(d["rest"], list, MOST_RESERVE) if isinstance(d.get("rest"), list) else []
    st.away = [p for p in unpack(d["away"], list, 99) if p.id not in {o.id for o in st.party + st.rest}] if isinstance(d.get("away"), list) else []
    if part:                                # nobody who matters ever goes missing
        have = {o.id for o in st.party + st.rest + st.away}
        st.party += [p for p in new_party() if p.id not in have]
    if not st.party:
        return None
    for row in [r for k in ("party", "rest") for r in (d.get(k) or []) if isinstance(r, dict) and isinstance(r.get("gear"), dict)]:
        p = next((p for p in st.party + st.rest if p.id == row.get("id")), None)
        for i in row["gear"].values():          # from before something changed hands: it goes back in the bag
            if p and isinstance(i, str) and i in ITEMS and i not in p.gear.values():
                st.put(i)
    for p in st.party + st.rest:
        if p.weapon in TWO:
            st.strip(p, "shield")
    st.bonds = {k: n for k, n in d["bonds"].items() if isinstance(k, str) and k.count("|") == 1 and type(n) is int and n > 0} if isinstance(d.get("bonds"), dict) else {}
    st.packs = [i for i in packs if isinstance(i, str) and i in ITEMS] if isinstance(packs, list) else []
    if not st.open(at):
        st.at = "town" if "town" in done else "ford"
    return st


def store(st):
    try:
        FILE.write_text(json.dumps(dict(you=names.you, part=st.part, at=st.at, saved=st.saved, done=sorted(st.done), talked=sorted(st.talked),
                                        trouble=st.trouble, fights=st.fights, gold=st.gold, bag=st.bag, packs=st.packs, away=pack(st.away), bonds=st.bonds, party=pack(st.party), rest=pack(st.rest))))
    except OSError:
        pass
