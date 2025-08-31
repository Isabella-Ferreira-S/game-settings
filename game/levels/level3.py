# game/levels/level3.py
import random
import pygame
from game.core.scene import Scene
from game.core.loader import load_image, draw_text
from game.core.audio import play_music, stop_music
from game.settings import (
    WIDTH, HEIGHT, BG_DIR, SND_DIR, WHITE,
    BG_SPEED, PLAYER_DIR, OBST_DIR,
    OBST_BASE_SPEED, OBST_ACCEL, OBST_SPAWN_MIN, OBST_SPAWN_MAX, SCORE_RATE,
    LEVEL3_SPEED_MULT, LEVEL3_SPAWN_FACTOR
)
from game.entities.player import Player
from game.entities.obstacle import Obstacle

class Level3(Scene):
    def __init__(self, game, carry_score=0):
        super().__init__(game)
        self.bg = None
        self.bg_x1 = 0
        self.bg_x2 = 0

        self.player = None
        self.all_sprites = None
        self.obstacles = None

        self.spawn_timer = 0.0
        self.spawn_next = 1.0
        self.time_elapsed = 0.0
        self.score = carry_score # continua do level anterior
        self.game_over = False
        self.fade_alpha = 0

    def on_enter(self):
        self.bg = load_image(BG_DIR / "bg_level3.png", size=(WIDTH, HEIGHT), convert_alpha=False)
        self.bg_x1 = 0
        self.bg_x2 = self.bg.get_width()

        music = (SND_DIR / "level3.wav") if (SND_DIR / "level3.wav").exists() else (
                 (SND_DIR / "level3.mp3") if (SND_DIR / "level3.mp3").exists() else (SND_DIR / "level1.mp3"))
        play_music(music, loop=True, volume=0.7)

        # troque o herói no Level 3
        self.player = Player(PLAYER_DIR / "hero3")

        self.all_sprites = pygame.sprite.Group(self.player)
        self.obstacles   = pygame.sprite.Group()

        self.spawn_next   = random.uniform(OBST_SPAWN_MIN, OBST_SPAWN_MAX) * LEVEL3_SPAWN_FACTOR
        self.spawn_timer  = 0.0
        self.time_elapsed = 0.0
        self.game_over    = False
        self.fade_alpha   = 0

    def on_exit(self):
        stop_music()

    def current_speed(self):
        return (OBST_BASE_SPEED * LEVEL3_SPEED_MULT) + (OBST_ACCEL * LEVEL3_SPEED_MULT) * self.time_elapsed

    def try_spawn(self):
        if self.game_over:
            return
        if self.spawn_timer >= self.spawn_next:
            folder = OBST_DIR / "obstacle3"
            candidates = [p for p in folder.glob("*.png")] or list(folder.glob("*.*"))
            if candidates:
                img_path = random.choice(candidates)
                start_x = WIDTH + random.randint(30, 120)
                obs = Obstacle(img_path, start_x)
                self.obstacles.add(obs)
                self.all_sprites.add(obs)
            self.spawn_timer = 0.0
            self.spawn_next  = random.uniform(OBST_SPAWN_MIN, OBST_SPAWN_MAX) * LEVEL3_SPAWN_FACTOR

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from game.scenes.menu import MenuScene
            self.next_scene = MenuScene(self.game)
        else:
            if not self.game_over:
                self.player.handle_input(event)
            else:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    from game.scenes.menu import MenuScene
                    self.next_scene = MenuScene(self.game)

    def update(self, dt):
        dx = int(BG_SPEED * dt)
        self.bg_x1 -= dx
        self.bg_x2 -= dx
        w = self.bg.get_width()
        if self.bg_x1 <= -w: self.bg_x1 = self.bg_x2 + w
        if self.bg_x2 <= -w: self.bg_x2 = self.bg_x1 + w

        if self.game_over:
            self.fade_alpha = min(255, self.fade_alpha + int(220 * dt))
            return

        self.time_elapsed += dt
        self.score += int(SCORE_RATE * dt)

        self.spawn_timer += dt
        self.try_spawn()

        self.player.update(dt)
        cur_speed = self.current_speed()
        for obs in list(self.obstacles):
            obs.speed = cur_speed
        self.obstacles.update(dt)

        hit = pygame.sprite.spritecollide(self.player, self.obstacles, False, pygame.sprite.collide_rect)
        if hit:
            self.player.kill_player()
            self.game_over = True
            return

    def draw(self, screen):
        screen.blit(self.bg, (self.bg_x1, 0))
        screen.blit(self.bg, (self.bg_x2, 0))
        self.all_sprites.draw(screen)
        draw_text(screen, f"LEVEL 3  |  SCORE: {self.score}", 26, (WIDTH//2, 50), WHITE)

        if self.game_over:
            overlay = pygame.Surface((screen.get_width(), screen.get_height()))
            overlay.set_alpha(min(160, self.fade_alpha))
            overlay.fill((0,0,0))
            screen.blit(overlay, (0,0))
            draw_text(screen, "GAME OVER", 56, (screen.get_width()//2, screen.get_height()//2 - 20), WHITE)
            draw_text(screen, "ENTER: Voltar ao Menu", 28, (screen.get_width()//2, screen.get_height()//2 + 30), WHITE)
