import pygame
from pygame import Surface
from pathlib import Path

def load_image(path: Path, size=None, convert_alpha=True) -> Surface:
    img = pygame.image.load(str(path))
    if convert_alpha:
        img = img.convert_alpha()
    else:
        img = img.convert()
    if size:
        img = pygame.transform.scale(img, size)
    return img

def draw_text(screen, text, size, center, color=(255,255,255)):
    font = pygame.font.Font(None, size)
    surf = font.render(text, True, color)
    rect = surf.get_rect(center=center)
    screen.blit(surf, rect)
