"""Five endings, picked by everything you've done."""
import itertools

from seamfall import endings, paths
from seamfall.lowbridge import Story, chapter2, foe
from seamfall.party import new_party


def test_every_choice_counts_and_none_of_them_decides_it_alone():
    along = [[k for _, k in rows] for _, rows, _ in chapter2.ASKS.values()]          # choices that don't end a chapter
    assert set(paths.LEANS) == endings.KNOWN | {k for a in along for k in a}, "A choice that doesn't lean anywhere isn't a real choice"
    assert paths.leading(set()) is None
    assert all(set(leans) <= set(paths.ENDINGS) and len(leans) > 1 for _, leans in paths.LEANS.values())
    chapters = [[f"chose {k}" for k, (c, _) in paths.LEANS.items() if c == n and k in endings.KNOWN] for n in (1, 2, 3)] + [[f"chose {k}" for k in a] for a in along]
    found = {paths.leading(set(way)) for way in itertools.product(*chapters)}
    assert len(found) >= 4, found
    assert {e for _, leans in paths.LEANS.values() for e in leans} == set(paths.ENDINGS)


def test_about_three_in_four_are_men():
    hires = []
    for n in range(100):
        st = Story(new_party(3), 1, fights=n)
        assert [p.id for p in st.for_hire()] == [p.id for p in st.for_hire()]
        hires += st.for_hire()
    assert len({p.id for p in hires}) == 300 and .68 < sum(p.look == "m" for p in hires) / 300 < .82
    foes = [foe(k, n, (x, 0)).art for k in ("guard", "axeman", "Knight") for n in range(6) for x in range(14)]
    assert .7 < sum("_m" in a for a in foes) / len(foes) < .8
