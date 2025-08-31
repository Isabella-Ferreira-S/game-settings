import sys
import pygame
from game.settings import WIDTH, HEIGHT, FPS, CAPTION
from game.core.scene import SceneManager
from game.scenes.menu import MenuScene

def main():
    pygame.init()
    pygame.mixer.init()

    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(CAPTION)
    clock = pygame.time.Clock()

    manager = SceneManager(MenuScene(game=None))
    #injetar 'game' depois da criação
    manager.current.game = {"screen": screen, "clock": clock}

    running = True
    while running:
        running = manager.process(screen, clock)
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
