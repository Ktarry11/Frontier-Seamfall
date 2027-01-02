"""One thing in every chapter that you'd tell somebody about, and the faces people pull."""
import glob
import pathlib
import re

from seamfall import art, lowbridge, moods, save
from seamfall.lowbridge import PLACES, chapter1, chapter3, chapter4
from seamfall.party import hireling, tamed
from seamfall.world import OnTheRadio
from test_menus import app  # noqa: F401
from test_wanted import later, seekers


def test_the_radio_knows_everybody_youve_got(app):
    st = app.story = lowbridge.Story(seekers(9, 3), 1)
    wolf = tamed(5, "Wolf", 8)
    wolf.name = "Biscuit"
    st.party, st.rest = [*seekers(9, 3), hireling(77, 8)], [wolf]
    done = []
    scene = app.scene = OnTheRadio(app, chapter1.RADIO, chapter1.RADIO_END, lambda: done.append(1))
    assert [n for n, _ in scene.names] == ["Joss" if p.id == "joss" else p.name for p in st.party + st.rest] and "Biscuit" in dict(scene.names)
    assert any("five of you" in w for k, w in scene.steps if k == "say")
    for _ in range(900):
        scene.update(.05)
        scene.draw()
        if scene.steps[scene.at][0] != "name":
            scene.on()
        if done:
            break
    assert done


def test_the_sea_comes_back_and_so_do_they():
    st = later()
    assert lowbridge.picture(st, "sea") == "livesea" and "daniel" in st.people("saltstair") and "hester" not in st.people("saltstair")
    assert all(k in PLACES for k in lowbridge.WET) and "tide again" in lowbridge.about(st, "saltstair")
    st.done.discard("thaw")
    assert "no tide" in lowbridge.about(st, "saltstair")
    assert lowbridge.picture(st, "sea") == "stonesea" and "daniel" not in st.people("saltstair")
    assert any("My tea" in words for who, words in chapter3.THAW_WON if who == "daniel")


def test_he_crosses_people_out_while_you_fight():
    from seamfall import ai
    st = later()
    st.party = seekers(25)
    st.talked |= {"chapter 4", "chose rusk go", "chose fed"}
    b = lowbridge.stocked(PLACES["hill4"].fight, "hill4", st.party, 1, True, story=st).build(None, st.party)
    everybody = list(b.book)
    assert everybody[-1] == "Nell" and len(everybody) == len(set(everybody)) >= 5
    assert not set(everybody) & {p.name for p in st.party + st.away}, "Your own people don't forget you"
    while not b.result and b.turns < 300:
        if b.next_turn().up:
            ai.take_turn(b)
    assert len(b.crossed) == min(len(everybody), b.turns // 4) and b.crossed + b.book == everybody


def test_only_reading_them_out_brings_them_back(app):
    for key in ("forget", "ashes", "aloud"):
        st = app.story = later()
        st.talked |= {"chapter 4", "forgot Nell", "forgot Abel", "chose rusk go"}
        assert any("They don't know who I am." == words for _, words, *_ in chapter4.goodbye(st))
        chapter4.decide(st, key)
        assert bool(chapter4.forgotten(st)) == (key != "aloud")
        app.keep()
        assert chapter4.forgotten(save.load()) == chapter4.forgotten(st)
        app.log()
        app.scene.turn(True)
        app.scene.draw()


def test_the_lines_with_a_face_are_really_in_the_game():
    said = {(who, words.replace('\\"', '"')) for f in glob.glob(str(pathlib.Path(moods.__file__).parent / "*.py")) for who, words in re.findall(r'\("([a-z0-9]+)", "((?:[^"\\]|\\.)+)"', open(f).read())}
    for (who, start), face in moods.SAID.items():
        assert face in moods.MOODS
        assert any(w == who and words.startswith(start) for w, words in said), (who, start)
    for _, words in said:
        assert moods.mood("nell", words) in (None, *moods.MOODS)
    assert set(moods.FIVE) < set(moods.MOODS) == set(moods.NEAR) | {"shocked"}


def test_every_picked_face_still_has_its_line():
    import json
    said = set()
    for f in pathlib.Path(moods.__file__).parent.glob("*.py"):
        said |= {(who, moods.start(json.loads('"' + words.replace("\\'", "'") + '"'))) for who, words in re.findall(r'\("([a-z0-9]+)", "((?:[^"\\]|\\.)+)"', f.read_text(encoding="utf-8"))}
    picks = moods.picked()
    assert len(picks) > 1200 and set(picks.values()) <= set(moods.MOODS)
    assert not [k for k in picks if k not in said], "These lines were changed. Change them in faces.txt as well"
    assert moods.mood("joss", "You marked it with a stick.") == "laugh"


def test_all_the_main_people_have_all_nine():
    for who in "wanderer joss2 tarek tarek2 freja freja2 pasang salvador sophia jory isla".split():
        sizes = {art.portrait_size(f"moods/{who}_{m}") for m in moods.MOODS}
        assert len(sizes) == 1 and min(sizes.pop()) > 200, who
    assert art.face_for("tarek", "xyz") == "moods/tarek_serious" and art.face_for("wanderer", "xyz") == "wanderer" and art.face_for("nell", "xyz") == "nell"


def test_faces_are_used_when_theyre_there_and_missed_by_nobody_when_they_arent(app, monkeypatch):
    size = art.portrait_size
    monkeypatch.setattr(art, "portrait_size", lambda who: (300, 300) if who in ("moods/joss2_sad", "moods/nell_angry") else (0, 0) if who.startswith("moods") else size(who))
    assert art.face_for("joss2", "My brother. He was eleven.") == "moods/joss2_sad"
    assert art.face_for("joss2", "That's Robin. That's my brother.") == "moods/joss2_sad", "Crying would be better, but sad will do"
    assert art.face_for("nell", "How dare you!") == "moods/nell_angry"
    assert art.face_for("tarek", "How dare you!") == "tarek" and art.face_for("nell", "There's always soup.") == "nell"


def test_expression_sheets_get_cut_up_right(tmp_path, monkeypatch):
    import sys

    import numpy as np
    from PIL import Image
    monkeypatch.syspath_prepend(str(pathlib.Path(moods.__file__).parents[1] / "tools"))
    import slice_faces
    monkeypatch.setattr(slice_faces, "TO", tmp_path)
    here = pathlib.Path(moods.__file__).parents[1] / "assets" / "portraits"

    def sheet(rows, back, cell=400):
        """rows: who's in each cell."""
        out = Image.new("RGB", (len(rows[0]) * cell, len(rows) * cell), back)
        for r, row in enumerate(rows):
            for c, who in enumerate(row):
                im = Image.open(here / f"{who}.png").convert("RGBA")
                im.thumbnail((cell * .8, cell * .8))
                out.paste(im, (c * cell + (cell - im.width) // 2, (r + 1) * cell - im.height - 12), im)
        return out
    pink, cyan = (255, 0, 255), (0, 255, 255)
    slice_faces.cut(sheet([["wanderer"] * 3] * 3, pink), ["wanderer"])
    slice_faces.cut(sheet([["jory"] * 3 + ["isla"] * 3] * 3, pink), ["jory", "isla"])
    slice_faces.cut(sheet([[w] * 5 for w in ("graham", "gunnar", "bastian", "edric")], cyan), ["graham", "gunnar", "bastian", "edric"])
    slice_faces.cut(sheet([[w] * 6 for w in ("graham", "edric")], cyan), ["nell", "ruth"], new=True)
    for who, count in {"wanderer": 9, "jory": 9, "isla": 9, "graham": 5, "gunnar": 5, "bastian": 5, "edric": 5, "nell": 5, "ruth": 5}.items():
        cut = [Image.open(f).convert("RGBA") for f in tmp_path.glob(f"moods/{who}_*.png")]
        assert len(cut) == count, who
        assert len({im.size for im in cut}) == 1, "The head mustn't jump about"
        for im in cut:
            solid = (np.asarray(im)[..., 3] > 128).mean()
            assert .3 < solid < .95, (who, solid)
    assert (tmp_path / "nell.png").exists() and (tmp_path / "ruth.png").exists()
