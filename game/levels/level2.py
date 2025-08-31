# game/levels/level2.py
import random, pygame
from game.core.scene import Scene
from game.core.loader import load_image, draw_text
from game.core.audio import play_music, stop_music
from game.settings import (
    WIDTH, HEIGHT, BG_DIR, SND_DIR, WHITE, BG_SPEED, PLAYER_DIR, OBST_DIR,
    OBST_BASE_SPEED, OBST_ACCEL, OBST_SPAWN_MIN, OBST_SPAWN_MAX, SCORE_RATE,
    LEVEL3_SCORE_THRESHOLD, LEVEL2_SPEED_MULT, LEVEL2_SPAWN_FACTOR,
    TRANSITION_FADE_MS, TRANSITION_FREEZE_S
)
from game.entities.player import Player
from game.entities.obstacle import Obstacle

class Level2(Scene):
    def __init__(self, game, carry_score=0):
        super().__init__(game)
        self.bg = None; self.bg_x1 = 0; self.bg_x2 = 0
        self.player = None
        self.all_sprites = None; self.obstacles = None
        self.spawn_timer = 0.0; self.spawn_next = 1.0
        self.time_elapsed = 0.0; self.score = carry_score
        self.game_over = False; self.fade_alpha = 0

        self.transitioning = False
        self.tr_timer = 0.0
        self._next_cls = None
        self._next_kwargs = {}

    def on_enter(self):
        self.bg = load_image(BG_DIR / "bg_level2.png", size=(WIDTH, HEIGHT), convert_alpha=False)
        self.bg_x1 = 0; self.bg_x2 = self.bg.get_width()
        music = (SND_DIR / "level2.wav") if (SND_DIR / "level2.wav").exists() else (
                 (SND_DIR / "level2.mp3") if (SND_DIR / "level2.mp3").exists() else (SND_DIR / "level1.mp3"))
        play_music(music, loop=True, volume=0.65, fade_ms=TRANSITION_FADE_MS)  # fade-in

        self.player = Player(PLAYER_DIR / "hero2")
        self.all_sprites = pygame.sprite.Group(self.player)
        self.obstacles   = pygame.sprite.Group()

        self.spawn_next   = random.uniform(OBST_SPAWN_MIN, OBST_SPAWN_MAX) * LEVEL2_SPAWN_FACTOR
        self.spawn_timer  = 0.0; self.time_elapsed = 0.0
        self.game_over    = False; self.fade_alpha   = 0

    def on_exit(self):
        stop_music()

    def current_speed(self):
        return (OBST_BASE_SPEED * LEVEL2_SPEED_MULT) + (OBST_ACCEL * LEVEL2_SPEED_MULT) * self.time_elapsed

    def try_spawn(self):
        if self.game_over or self.transitioning: return
        if self.spawn_timer >= self.spawn_next:
            folder = OBST_DIR / "obstacle2"
            candidates = [p for p in folder.glob("*.png")] or list(folder.glob("*.*"))
            if candidates:
                img_path = random.choice(candidates)
                start_x = WIDTH + random.randint(30, 120)
                obs = Obstacle(img_path, start_x)
                self.obstacles.add(obs); self.all_sprites.add(obs)
            self.spawn_timer = 0.0
            self.spawn_next  = random.uniform(OBST_SPAWN_MIN, OBST_SPAWN_MAX) * LEVEL2_SPAWN_FACTOR

    def start_transition(self, next_cls, **kwargs):
        if self.transitioning or self.game_over: return
        self.transitioning = True
        self.tr_timer = 0.0
        self._next_cls = next_cls
        self._next_kwargs = kwargs
        pygame.mixer.music.fadeout(TRANSITION_FADE_MS)

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from game.scenes.menu import MenuScene
            self.next_scene = MenuScene(self.game)
        else:
            if not (self.game_over or self.transitioning):
                self.player.handle_input(event)
            elif self.game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                from game.scenes.menu import MenuScene
                self.next_scene = MenuScene(self.game)

    def update(self, dt):
        dx = int(BG_SPEED * dt)
        self.bg_x1 -= dx; self.bg_x2 -= dx
        w = self.bg.get_width()
        if self.bg_x1 <= -w: self.bg_x1 = self.bg_x2 + w
        if self.bg_x2 <= -w: self.bg_x2 = self.bg_x1 + w

        if self.transitioning:
            self.tr_timer += dt
            fade_s = TRANSITION_FADE_MS / 1000.0
            slow_factor = max(0.15, 1.0 - (self.tr_timer / fade_s))
            cur_speed = self.current_speed() * slow_factor
            for obs in list(self.obstacles): obs.speed = cur_speed
            self.obstacles.update(dt)
            if self.tr_timer >= (fade_s + TRANSITION_FREEZE_S):
                from game.levels.level3 import Level3
                self.next_scene = self._next_cls(self.game, **self._next_kwargs)
            return

        if self.game_over:
            self.fade_alpha = min(255, self.fade_alpha + int(220 * dt))
            return

        self.time_elapsed += dt
        self.score += int(SCORE_RATE * dt)

        self.spawn_timer += dt
        self.try_spawn()

        self.player.update(dt)
        cur_speed = self.current_speed()
        for obs in list(self.obstacles): obs.speed = cur_speed
        self.obstacles.update(dt)

        hit = pygame.sprite.spritecollide(self.player, self.obstacles, False, pygame.sprite.collide_rect)
        if hit:
            self.player.kill_player(); self.game_over = True; return

        if self.score >= LEVEL3_SCORE_THRESHOLD:
            from game.levels.level3 import Level3
            self.start_transition(Level3, carry_score=self.score)

    def draw(self, screen):
        screen.blit(self.bg, (self.bg_x1, 0)); screen.blit(self.bg, (self.bg_x2, 0))
        self.all_sprites.draw(screen)
        draw_text(screen, f"LEVEL 2  |  SCORE: {self.score}", 26, (WIDTH//2, 50), WHITE)

        if self.transitioning:
            overlay = pygame.Surface((WIDTH, HEIGHT))
            alpha = int(255 * min(1.0, self.tr_timer / (TRANSITION_FADE_MS / 1000.0)))
            overlay.set_alpha(alpha); overlay.fill((0,0,0))
            screen.blit(overlay, (0,0))

        if self.game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT)); overlay.set_alpha(min(160, self.fade_alpha)); overlay.fill((0,0,0))
            screen.blit(overlay, (0,0))
            draw_text(screen, "GAME OVER", 56, (WIDTH//2, HEIGHT//2 - 20), WHITE)
            draw_text(screen, "ENTER: Voltar ao Menu", 28, (WIDTH//2, HEIGHT//2 + 30), WHITE)
