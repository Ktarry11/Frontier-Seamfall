"""Frontier: Seamfall. Run this file to play."""
import pygame

from seamfall.screen import H, W, Screen


def main():
    pygame.init()
    pygame.display.set_caption("Frontier: Seamfall")
    window = pygame.display.set_mode((W, H), pygame.SCALED | pygame.RESIZABLE)
    game, clock = Screen(window), pygame.time.Clock()
    while True:
        dt = min(.05, clock.tick(60) / 1000)
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                return
            game.handle(e)
        game.update(dt)
        game.draw()
        pygame.display.flip()


if __name__ == "__main__":
    main()
