import pygame

class Scene:
    """Interface comum para todas as cenas."""
    def __init__(self, game):
        self.game = game  # acesso ao 'app' (screen, clock, etc.)
        self.next_scene = None

    def on_enter(self):   pass  # chamado ao entrar na cena
    def on_exit(self):    pass  # chamado ao sair da cena
    def handle_event(self, event): pass
    def update(self, dt): pass
    def draw(self, screen): pass


class SceneManager:
    def __init__(self, initial_scene):
        self.current = initial_scene
        self.current.on_enter()

    def process(self, screen, clock):
        dt = clock.get_time() / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False  # sinaliza para fechar o jogo
            self.current.handle_event(event)

        self.current.update(dt)
        self.current.draw(screen)
        pygame.display.flip()

        # troca de cena se solicitado
        if self.current.next_scene:
            self.current.on_exit()
            self.current = self.current.next_scene
            self.current.on_enter()

        return True
