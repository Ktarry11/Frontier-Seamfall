"""Five endings, picked by everything you've done."""
import random

from seamfall import choices, endings, paths
from seamfall.lowbridge import Story, chapter2, foe
from seamfall.party import new_party


def test_every_choice_counts_and_none_of_them_decides_it_alone():
    asks = {p: [k for _, k in rows] for p, (_, rows, _) in chapter2.ASKS.items()}
    small = [[p.key for p in picks] for table in (choices.BEFORE, choices.AFTERWARDS) for _, _, picks in table.values()]
    assert set(paths.LEANS) == endings.KNOWN | {k for some in [*asks.values(), *small] for k in some}, "A choice that doesn't lean anywhere isn't a real choice"
    assert paths.leading(set()) is None
    assert all(set(leans) <= set(paths.ENDINGS) for _, leans in paths.LEANS.values())
    ends = [[k for k, (c, _) in paths.LEANS.items() if c == n and k in endings.KNOWN] for n in range(1, 7)]
    r, found = random.Random(1), []
    for _ in range(600):
        found.append(paths.leading({f"chose {r.choice(some)}" for some in [*filter(None, ends), *asks.values(), *small]}))
    assert set(found) == set(paths.ENDINGS) and max(map(found.count, paths.ENDINGS)) < 300, {e: found.count(e) for e in paths.ENDINGS}


def test_there_are_a_lot_of_them_and_people_remember():
    picks = [p for p, _ in choices.ALL.values()]
    assert len(choices.BEFORE) + len(choices.AFTERWARDS) + len(chapter2.ASKS) + 3 >= 30
    assert sum(bool(p.fight or p.skip) for p in picks) >= 9
    assert all(not p.who or p.did.endswith(".") for p in picks)
    st = Story(new_party(5), 1)
    told = choices.outcome(st, "rusk jail")
    assert st.gold == 220 and "Rusk will remember that." in told and choices.remembered(st)[0][0] == "Rusk"
    st.gold = 50
    choices.outcome(st, "paid")
    assert st.gold == 0, "You can only give what you've got"


def test_about_three_in_four_are_men():
    hires = []
    for n in range(100):
        st = Story(new_party(3), 1, fights=n)
        assert [p.id for p in st.for_hire()] == [p.id for p in st.for_hire()]
        hires += st.for_hire()
    assert len({p.id for p in hires}) == 300 and .68 < sum(p.look == "m" for p in hires) / 300 < .82
    foes = [foe(k, n, (x, 0)).art for k in ("guard", "axeman", "Knight") for n in range(6) for x in range(14)]
    assert .7 < sum("_m" in a for a in foes) / len(foes) < .8
