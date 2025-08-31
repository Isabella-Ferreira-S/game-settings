import pygame
from game.core.scene import Scene
from game.core.loader import load_image
from game.core.audio import play_music, stop_music
from game.settings import WIDTH, HEIGHT, BG_DIR, SND_DIR, WHITE

HIGHLIGHT = (255, 215, 0)  # dourado

class MenuScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.bg = None
        self.options = ["Novo Jogo", "Sair"]
        self.selected = 0
        self.option_rects = []
        self.title = "GOLEM RUN"

        # fontes
        self.title_font = None
        self.opt_font = None

    def on_enter(self):
        self.bg = load_image(BG_DIR / "bg_menu.png", size=(WIDTH, HEIGHT), convert_alpha=False)

        # música do menu (outra de fallback se não existir)
        music = (SND_DIR / "menu.mp3")
        if not music.exists():
            music = (SND_DIR / "level1.mp3")
        play_music(music, loop=True, volume=0.7)

        pygame.mouse.set_visible(True)
        self.title_font = pygame.font.Font(None, 64)
        self.opt_font = pygame.font.Font(None, 40)

    def on_exit(self):
        stop_music()

    def _render_center(self, surface, font, text, center, color):
        txt_surf = font.render(text, True, color)
        rect = txt_surf.get_rect(center=center)
        surface.blit(txt_surf, rect)
        return rect

    def _activate_selected(self):
        opt = self.options[self.selected]
        if opt == "Novo Jogo":
            from game.levels.level1 import Level1
            self.next_scene = Level1(self.game)
        elif opt == "Sair":
            pygame.event.post(pygame.event.Event(pygame.QUIT))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                self.selected = (self.selected - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected = (self.selected + 1) % len(self.options)
            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self._activate_selected()

        elif event.type == pygame.MOUSEMOTION:
            mx, my = event.pos
            for i, r in enumerate(self.option_rects):
                if r.collidepoint(mx, my):
                    self.selected = i
                    break
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            for i, r in enumerate(self.option_rects):
                if r.collidepoint(mx, my):
                    self.selected = i
                    self._activate_selected()
                    break

    def update(self, dt):
        pass

    def draw(self, screen):
        screen.blit(self.bg, (0, 0))

        # Título
        self._render_center(screen, self.title_font, self.title, (WIDTH // 2, HEIGHT // 4), WHITE)
        self.option_rects = []
        start_y = HEIGHT // 2
        spacing = 50
        for i, option in enumerate(self.options):
            color = HIGHLIGHT if i == self.selected else WHITE
            rect = self._render_center(screen, self.opt_font, option, (WIDTH // 2, start_y + i * spacing), color)
            rect.inflate_ip(20, 10)
            self.option_rects.append(rect)
