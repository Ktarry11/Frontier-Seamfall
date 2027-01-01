"""Everybody with a name has a face and a look of their own, in every kind of class."""
import pytest

from seamfall import art
from seamfall.party import HEROES

LOCAL = ("edric", "jory", "bastian", "lucan", "hester", "maren")


@pytest.mark.parametrize("who", LOCAL)
def test_local_heroes_are_ready_to_join(who):
    p = HEROES[who].person(9)
    u = p.unit((0, 0))
    assert u.portrait == who and (art.ROOT / "portraits" / f"{who}.png").exists() and p.skills()
    for job, home in (("Knight", who), ("Oathbearer", "tier2"), ("Legionnaire", "tier3")):
        for way in ("down", "left", "right", "up"):
            at = art.sprite_path(who, job, way)
            assert at.exists() and at.stem == way and at.parent.name == home
