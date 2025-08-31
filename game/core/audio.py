import pygame
from pathlib import Path

def play_music(path: Path, loop=True, volume=1.0, fade_ms: int = 0):
    try:
        pygame.mixer.music.load(str(path))
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1 if loop else 0, fade_ms=fade_ms)  # <-- fade-in
    except Exception as e:
        print(f"[Áudio] Falha ao tocar '{path.name}':", e)

def stop_music():
    pygame.mixer.music.stop()

def play_sound(path: Path, volume=1.0):
    try:
        s = pygame.mixer.Sound(str(path))
        s.set_volume(volume)
        s.play()
    except Exception as e:
        print(f"[SFX] Falha ao tocar '{path.name}':", e)
