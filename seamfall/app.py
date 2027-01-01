"""Moves between the title, the menus and the fight."""
import pygame

from . import save, settings
from .camp import Camp
from .diorama import Backdrop
from .hud import H, W
from .menus import Controls, Settings, Title, Wheel
from .party import FOR_WINNING, new_party
from .scenario import FIGHTS
from .screen import Screen


class App:
    def __init__(self, surface=None):
        settings.load()
        self.s = surface or self.open_window()
        self.backdrop = Backdrop((W, H))
        self.done = False
        self.title()

    def open_window(self):
        full = pygame.FULLSCREEN if settings.now["fullscreen"] else pygame.RESIZABLE
        return pygame.display.set_mode((W, H), pygame.SCALED | full)

    def title(self):
        self.scene = Title(self)

    def wheel(self):
        self.scene = Wheel(self)

    def options(self):
        self.scene = Settings(self)

    def controls(self):
        self.scene = Controls(self)

    # ---- the game itself
    def new_game(self):
        self.n, self.saved, self.party = 0, None, new_party()
        self.fight()

    def resume(self):
        at = save.load()
        if at:
            self.n, self.saved, self.party = at
            self.camp()

    def keep(self):
        save.store(self.n, self.saved, self.party)

    def camp(self, news=()):
        self.scene = Camp(self, self.party, news)

    @property
    def next_words(self):
        return "Next Fight" if self.n < len(FIGHTS) else "Fight Again"

    def next_fight(self):
        self.fight()

    def fight(self):
        """The next one, or the last one again once there's nothing new."""
        at = min(self.n, len(FIGHTS) - 1)
        self.scene = Screen(self.s, leave=self.camp if at else self.title, fight=FIGHTS[at], saved=self.saved, party=self.party, go_on=self.won)

    def won(self, saved):
        b = self.scene.b
        self.saved = saved
        news = []
        for p in self.party:
            if p.id in b.earned:
                amount = b.earned[p.id] + FOR_WINNING
                news.append((p.name, amount, p.gain(amount)))
        self.n = min(self.n + 1, len(FIGHTS))
        self.keep()
        self.camp(news)

    def quit(self):
        self.done = True

    def flip_full(self):
        settings.now["fullscreen"] = not settings.now["fullscreen"]
        settings.save()
        self.s = self.scene.s = self.open_window()

    def handle(self, e):
        if e.type == pygame.QUIT:
            self.done = True
        elif e.type == pygame.KEYDOWN and e.key == pygame.K_F11:
            self.flip_full()
        else:
            self.scene.handle(e)
