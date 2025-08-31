# game/entities/obstacle.py
import pygame
from pathlib import Path
from game.settings import FLOOR_Y, OBST_TARGET_HEIGHT

def _scale_to_height(surf: pygame.Surface, target_h: int) -> pygame.Surface:
    w, h = surf.get_size()
    scale = target_h / float(h)
    new_size = (max(1, int(w * scale)), max(1, int(h * scale)))
    return pygame.transform.smoothscale(surf, new_size)

class Obstacle(pygame.sprite.Sprite):
    def __init__(self, img_path: Path, start_x: int):
        super().__init__()
        img = pygame.image.load(str(img_path)).convert_alpha()
        img = _scale_to_height(img, OBST_TARGET_HEIGHT)
        self.image = img
        self.rect = self.image.get_rect()
        # encosta no chão
        self.rect.bottomleft = (start_x, FLOOR_Y)
        self.speed = 0  # definido externamente a cada frame

    def update(self, dt: float):
        # movimento horizontal (esquerda)
        self.rect.x -= int(self.speed * dt)
        # se saiu totalmente da tela, mata
        if self.rect.right < 0:
            self.kill()
