"""Frontier: Seamfall. Run this file to play."""
import pygame

from seamfall.app import App


def main():
    pygame.init()
    pygame.display.set_caption("Frontier: Seamfall")
    app, clock = App(), pygame.time.Clock()
    while not app.done:
        dt = min(.05, clock.tick(60) / 1000)
        for e in pygame.event.get():
            app.handle(e)
        app.scene.update(dt)
        app.scene.draw()
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()
