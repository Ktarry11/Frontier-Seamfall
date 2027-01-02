"""The window. The game draws on `page`, which never changes, and this puts it on the screen.

Going in and out of full screen used to throw the window away and make another, and some Windows graphics drivers won't
allow that. Now the same window just changes size. If even that won't work there are two more ways to do it, and the
last one doesn't use the graphics card at all."""
import pygame

NAME = "Frontier: Seamfall"


class Window:
    def __init__(self, size, full=False):
        self.size, self.full, self.plain = size, False, False
        self.open(False)
        self.page = pygame.Surface(size).convert()
        if full:
            self.set_full(True)

    def open(self, full):
        """Makes a window from nothing, with the graphics card if it'll have us."""
        kind = pygame.FULLSCREEN if full else pygame.RESIZABLE
        for again in (False, True):
            try:
                if again:
                    self.restart()
                pygame.display.set_mode(self.size, pygame.SCALED | kind)
                self.full, self.plain = full, False
                return
            except pygame.error:
                continue
        self.restart()
        big = pygame.display.get_desktop_sizes()[0]
        pygame.display.set_mode(big if full else self.size, pygame.NOFRAME if full else pygame.RESIZABLE)
        self.full, self.plain = full, True

    def restart(self):
        pygame.display.quit()
        pygame.display.init()
        pygame.display.set_caption(NAME)

    def set_full(self, full):
        if full == self.full:
            return
        if not self.plain:
            try:
                pygame.display.toggle_fullscreen()
                if (pygame.display.get_window_size() == pygame.display.get_desktop_sizes()[0]) == full:
                    self.full = full
                    return
            except pygame.error:
                pass
        self.open(full)

    def fit(self):
        """Where the picture goes in a window of any shape."""
        w, h = pygame.display.get_surface().get_size()
        k = min(w / self.size[0], h / self.size[1])
        r = pygame.Rect(0, 0, max(1, round(self.size[0] * k)), max(1, round(self.size[1] * k)))
        r.center = w // 2, h // 2
        return r

    def where(self, pos):
        """A spot on the window, as a spot on the page."""
        if not self.plain:
            return tuple(pos)
        r = self.fit()
        return tuple(max(0, min(n - 1, int((p - a) * n / b))) for p, a, b, n in zip(pos, r.topleft, r.size, self.size))

    def event(self, e):
        if self.plain and hasattr(e, "pos"):
            return pygame.event.Event(e.type, {**e.dict, "pos": self.where(e.pos)})
        return e

    def show(self):
        out = pygame.display.get_surface()
        if not self.plain:
            out.blit(self.page, (0, 0))
        else:
            r = self.fit()
            out.fill((0, 0, 0))
            out.blit(self.page if r.size == self.size else pygame.transform.smoothscale(self.page, r.size), r)
        pygame.display.flip()
