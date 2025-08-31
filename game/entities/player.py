# game/entities/player.py
import pygame
from pathlib import Path
from game.settings import (
    FLOOR_Y, GRAVITY, JUMP_VELOCITY, RUN_FPS, SND_DIR,
    PLAYER_TARGET_HEIGHT, PLAYER_X
)

def _scale_to_height(surf: pygame.Surface, target_h: int) -> pygame.Surface:
    w, h = surf.get_size()
    scale = target_h / float(h)
    new_size = (max(1, int(w * scale)), max(1, int(h * scale)))
    return pygame.transform.smoothscale(surf, new_size)

class Player(pygame.sprite.Sprite):
    def __init__(self, sprites_dir: Path):
        super().__init__()
        self.sprites_dir = sprites_dir

        self.run_frames = [
            _scale_to_height(pygame.image.load(str(sprites_dir / "run1.png")).convert_alpha(), PLAYER_TARGET_HEIGHT),
            _scale_to_height(pygame.image.load(str(sprites_dir / "run2.png")).convert_alpha(), PLAYER_TARGET_HEIGHT),
            _scale_to_height(pygame.image.load(str(sprites_dir / "run3.png")).convert_alpha(), PLAYER_TARGET_HEIGHT),
        ]
        self.jump_img = _scale_to_height(
            pygame.image.load(str(sprites_dir / "jump.png")).convert_alpha(),
            PLAYER_TARGET_HEIGHT
        )
        self.dead_img = _scale_to_height(
            pygame.image.load(str(sprites_dir / "dead.png")).convert_alpha(),
            PLAYER_TARGET_HEIGHT
        )

        self.state = "run"  # run | jump | dead
        self.frame = 0
        self.frame_timer = 0.0
        self.image = self.run_frames[0]
        self.rect = self.image.get_rect()
        self.rect.bottomleft = (PLAYER_X, FLOOR_Y)

        self.vy = 0.0

        self.jump_sfx = (SND_DIR / "jump.wav")
        self.lost_sfx = (SND_DIR / "lost.wav")

    def handle_input(self, event):
        if self.state != "dead" and event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_UP):
                self._jump()

    def _jump(self):
        if self.state == "run":  # só pula se estiver no chão
            self.state = "jump"
            self.vy = JUMP_VELOCITY
            if self.jump_sfx.exists():
                try:
                    s = pygame.mixer.Sound(str(self.jump_sfx))
                    s.set_volume(0.7)
                    s.play()
                except Exception:
                    pass

    def update(self, dt: float):
        if self.state == "run":
            # animação de corrida
            self.frame_timer += dt
            if self.frame_timer >= 1.0 / RUN_FPS:
                self.frame_timer = 0.0
                self.frame = (self.frame + 1) % len(self.run_frames)
            self.image = self.run_frames[self.frame]

        elif self.state == "jump":
            # física do pulo
            self.vy += GRAVITY * dt
            self.rect.y += int(self.vy * dt)
            if self.rect.bottom >= FLOOR_Y:
                self.rect.bottom = FLOOR_Y
                self.vy = 0
                self.state = "run"
            self.image = self.jump_img

        elif self.state == "dead":
            self.image = self.dead_img

    def kill_player(self):
        self.state = "dead"
        if self.lost_sfx.exists():
            try:
                s = pygame.mixer.Sound(str(self.lost_sfx))
                s.set_volume(0.8)
                s.play()
            except Exception:
                pass
