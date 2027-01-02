"""Going in and out of full screen. It used to crash on Windows."""
import pygame
import pytest

from seamfall import save, settings
from seamfall.app import App
from seamfall.window import Window


@pytest.fixture
def driver(monkeypatch, tmp_path):
    """A pretend screen where things can go wrong."""
    monkeypatch.setattr(save, "FILE", tmp_path / "save.json")
    monkeypatch.setattr(settings, "FILE", tmp_path / "settings.json")
    monkeypatch.setitem(settings.now, "fullscreen", False)
    pygame.init()
    real, bad, size = pygame.display.set_mode, set(), [(1280, 720)]

    def set_mode(want, flags=0, *_):
        if flags & pygame.SCALED and ("card" in bad or "again" in bad and set_mode.made):
            raise pygame.error("failed to create renderer")
        set_mode.made += 1
        size[0] = (1920, 1080) if flags & (pygame.FULLSCREEN | pygame.NOFRAME) else want
        return real(want)
    set_mode.made = 0

    def toggle():
        if "toggle" in bad:
            raise pygame.error("no")
        size[0] = (1280, 720) if size[0] == (1920, 1080) else (1920, 1080)
        return 0
    restart = pygame.display.quit

    def quit():
        restart()
        set_mode.made = 0
    monkeypatch.setattr(pygame.display, "quit", quit)
    monkeypatch.setattr(pygame.display, "set_mode", set_mode)
    monkeypatch.setattr(pygame.display, "toggle_fullscreen", toggle)
    monkeypatch.setattr(pygame.display, "get_window_size", lambda: size[0])
    monkeypatch.setattr(pygame.display, "get_desktop_sizes", lambda: [(1920, 1080)])
    yield bad
    pygame.display.quit()
    pygame.display.init()


@pytest.mark.parametrize("wrong", [(), ("again",), ("toggle",), ("toggle", "again"), ("toggle", "card")])
@pytest.mark.parametrize("start", [False, True])
def test_full_screen_and_back_never_crashes(driver, wrong, start):
    settings.now["fullscreen"] = start
    driver.update(wrong)
    a = App()
    page = a.s
    for n in range(5):
        a.handle(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_F11, unicode="", mod=0))
        assert a.window.full == settings.now["fullscreen"] == (start ^ (n % 2 == 0))
        assert a.s is a.scene.s is a.window.page is page, "Nobody's left drawing on a dead window"
        a.scene.update(.02)
        a.scene.draw()
        a.show()


def test_clicks_land_right_without_the_graphics_card(driver):
    driver.add("card")
    w = Window((1280, 720), True)
    assert w.plain and w.full
    click = lambda pos: w.event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=1))
    assert click((960, 540)).pos == (640, 360) and click((960, 540)).button == 1
    assert click((0, 0)).pos == (0, 0) and click((1919, 1079)).pos == (1279, 719)
