import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
import pygame
import pytest

from seamfall import classes, save, settings
from seamfall.hud import H, W


@pytest.fixture
def app(tmp_path, monkeypatch):
    monkeypatch.setattr(settings, "FILE", tmp_path / "settings.json")
    monkeypatch.setattr(save, "FILE", tmp_path / "save.json")
    settings.now.update(settings.DEFAULTS, text=0)          # nobody's here to read
    pygame.init()
    from seamfall.app import App
    yield App(pygame.display.set_mode((W, H)))
    settings.now.update(settings.DEFAULTS)


def press(app, words):
    """Clicks the button that has these words on it."""
    seen = {}
    scene, real = app.scene, type(app.scene).button
    def button(r, act, *a, **k):
        seen[a[3] if len(a) > 3 else k.get("words")] = r
        return real(scene, r, act, *a, **k)
    scene.button = button
    scene.draw()
    del scene.button
    app.handle(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=seen[words].center))


def test_every_menu_opens_and_comes_back(app):
    for words, kind in (("Classes", "Wheel"), ("Settings", "Settings"), ("Controls", "Controls")):
        press(app, words)
        assert type(app.scene).__name__ == kind
        press(app, "Back")
        assert type(app.scene).__name__ == "Title"


def test_a_fight_can_be_started_paused_and_left(app):
    press(app, "New Game")
    press(app, "Done")
    press(app, "Normal")
    app.handle(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE))
    press(app, "Controls")
    press(app, "Back")
    press(app, "Leave the Fight")
    assert type(app.scene).__name__ == "Title"


def test_settings_are_kept(app):
    press(app, "Settings")
    press(app, "1x")
    for k in ("grid", "pixels", "light"):
        app.scene.look(k)
        app.scene.draw()
    settings.now.update(settings.DEFAULTS)
    settings.load()
    assert settings.now["speed"] == 2 and not any(settings.now[k] for k in ("grid", "pixels", "light"))


def test_a_broken_settings_file_is_ignored(app):
    for bad in ("nonsense", "[1]", '{"speed": 99, "grid": "yes"}'):
        settings.FILE.write_text(bad)
        settings.now.update(settings.DEFAULTS)
        settings.load()
        assert settings.now == settings.DEFAULTS


def test_the_wheel_has_no_dead_ends():
    names = [n for _, row in classes.RINGS for n, _ in row]
    assert len(names) == len(set(names)) == 24
    assert all(len(classes.leads(r, i)) == 2 for r in (0, 1) for i in range(8))
    assert all(len(classes.chain(2, i)) == 6 for i in range(8))


def test_the_sheet_opens_for_everyone(app):
    press(app, "New Game")
    press(app, "Done")
    press(app, "Normal")
    g = app.scene
    for u in g.b.units:
        g.open_sheet(u)
        g.draw()
        g.key(pygame.K_c)
        assert g.sheet is None
