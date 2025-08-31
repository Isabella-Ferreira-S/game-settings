from pathlib import Path

# Tela
WIDTH  = 800
HEIGHT = 480
FPS = 60

CAPTION = "GOLEM RUN"

# Cores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 215, 0)
RED = (220, 20, 60)
GREEN = (50, 205, 50)
BLUE = (30, 144, 255)
BROWN = (139, 69, 19)


# Caminhos base
BASE_DIR = Path(__file__).resolve().parents[1]
ASSETS   = BASE_DIR / "assets"
SND_DIR  = BASE_DIR / "sounds"
BG_DIR       = ASSETS / "backgrounds"
PLAYER_DIR   = ASSETS / "player"
OBST_DIR     = ASSETS / "obstacles"

# Altura do “chão”
FLOOR_Y = HEIGHT - 150

# Animação
GRAVITY = 1800
JUMP_VELOCITY = -700 # negativo = pra cima
RUN_FPS = 8 # quadros por segundo da animação de corrida
BG_SPEED = 220 # velocidade do fundo no level 1

# Tamanho desejado do herói
PLAYER_TARGET_HEIGHT = 90
PLAYER_X = 80

# Obstáculos
OBST_TARGET_HEIGHT = 48 # altura dos obstáculos
OBST_BASE_SPEED    = 320 # velocidade inicial
OBST_ACCEL         = 18 # aceleração por segundo - vai ficando mais rápido
OBST_SPAWN_MIN     = 0.9 # intervalo mínimo entre spawns
OBST_SPAWN_MAX     = 1.8 # intervalo máximo entre spawns

# Pontuação
SCORE_RATE = 100 # pontos por segundo sobrevivido

# Progressão de fases
LEVEL2_SCORE_THRESHOLD = 2000 # quando o score atingir isso, vai pro Level 2
LEVEL3_SCORE_THRESHOLD = 4000 # quando o score atingir isso, vai pro Level 3

# Dificuldade (multiplicadores por fase)
LEVEL1_SPEED_MULT   = 1.00
LEVEL1_SPAWN_FACTOR = 1.00

LEVEL2_SPEED_MULT   = 1.25 # mais rápido
LEVEL2_SPAWN_FACTOR = 0.85

LEVEL3_SPEED_MULT   = 1.50 # bem mais rápido
LEVEL3_SPAWN_FACTOR = 0.60

# Transições entre níveis
TRANSITION_FADE_MS   = 700 # duração
TRANSITION_FREEZE_S  = 0.35 # pausa curta antes de carregar a próxima cena