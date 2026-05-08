# Configuración del Juego - Optimizado para R36S

# Resolución: adaptada a pantallas pequeñas de dispositivos portátiles
SCREEN_WIDTH = 320
SCREEN_HEIGHT = 240
FPS = 30  # Bajo FPS para conservar batería y rendimiento

# Colores
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_RED = (200, 0, 0)
COLOR_GREEN = (0, 150, 0)
COLOR_DARK_GRAY = (40, 40, 40)
COLOR_WALL = (80, 80, 80)
COLOR_FLOOR = (100, 100, 100)

# Jugador
PLAYER_SIZE = 8
PLAYER_SPEED = 80  # píxeles/segundo
PLAYER_COLOR = (100, 200, 255)

# Enemigos
ENEMY_SIZE = 8
ENEMY_SPEED = 50  # más lento que el jugador, pero peligroso
ENEMY_COLOR = (200, 50, 50)
ENEMY_VISION_RANGE = 80
ENEMY_SPAWN_COOLDOWN = 2.0  # segundos

# Objetos
ITEM_SIZE = 6
ITEM_COLORS = {
    'llave': (255, 215, 0),
    'vela': (255, 165, 0),
    'pergamino': (200, 180, 100),
    'cruz': (200, 200, 200)
}

# Niveles de dificultad
DIFFICULTY = {
    'easy': {'enemy_count': 1, 'items_needed': 2},
    'normal': {'enemy_count': 2, 'items_needed': 3},
    'hard': {'enemy_count': 3, 'items_needed': 4}
}

GAME_DIFFICULTY = 'normal'

# Fisica
COLLISION_PADDING = 2
