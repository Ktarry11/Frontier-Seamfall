"""Moves between the title, the menus and the fight."""
import pygame

from . import settings
from .diorama import Backdrop
from .hud import H, W
from .menus import Controls, Settings, Title, Wheel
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

    def fight(self):
        self.scene = Screen(self.s, leave=self.title)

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
