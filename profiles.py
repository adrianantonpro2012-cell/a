#!/usr/bin/env python3
"""
Perfiles de Configuración para diferentes dispositivos
Cambia ACTIVE_PROFILE para seleccionar el dispositivo
"""

# ============================================================
# DEFINICIÓN DE PERFILES
# ============================================================

PROFILES = {
    # R36S - Original (especificación estándar)
    'r36s': {
        'name': 'R36S (Original)',
        'screen_width': 320,
        'screen_height': 240,
        'fps': 30,
        'enemy_count': 2,
        'items_needed': 3,
        'enemy_speed': 50,
        'player_speed': 80,
        'description': 'Consola portátil retro R36S estándar'
    },
    
    # R36S Pro o mejorada
    'r36s_pro': {
        'name': 'R36S Pro',
        'screen_width': 480,
        'screen_height': 272,
        'fps': 40,
        'enemy_count': 3,
        'items_needed': 3,
        'enemy_speed': 60,
        'player_speed': 90,
        'description': 'R36S con procesador mejorado'
    },
    
    # Anbernic RG350 - Similar a R36S
    'rg350': {
        'name': 'Anbernic RG350',
        'screen_width': 320,
        'screen_height': 240,
        'fps': 30,
        'enemy_count': 2,
        'items_needed': 3,
        'enemy_speed': 50,
        'player_speed': 80,
        'description': 'Consola Anbernic RG350'
    },
    
    # PC/Laptop débil
    'pc_low': {
        'name': 'PC Débil',
        'screen_width': 640,
        'screen_height': 480,
        'fps': 50,
        'enemy_count': 3,
        'items_needed': 3,
        'enemy_speed': 60,
        'player_speed': 100,
        'description': 'Computadora de bajo rendimiento'
    },
    
    # PC Moderno
    'pc_high': {
        'name': 'PC Moderno',
        'screen_width': 1024,
        'screen_height': 768,
        'fps': 60,
        'enemy_count': 4,
        'items_needed': 3,
        'enemy_speed': 80,
        'player_speed': 120,
        'description': 'Computadora moderna'
    },
    
    # Teléfono Android viejo
    'android_old': {
        'name': 'Android Antiguo',
        'screen_width': 320,
        'screen_height': 480,
        'fps': 25,
        'enemy_count': 1,
        'items_needed': 2,
        'enemy_speed': 40,
        'player_speed': 70,
        'description': 'Dispositivo Android antiguo'
    },
    
    # Teléfono Android moderno
    'android_modern': {
        'name': 'Android Moderno',
        'screen_width': 1080,
        'screen_height': 1920,
        'fps': 60,
        'enemy_count': 5,
        'items_needed': 3,
        'enemy_speed': 100,
        'player_speed': 140,
        'description': 'Teléfono Android moderno'
    },
}

# ============================================================
# PERFIL ACTIVO - CAMBIAR AQUÍ
# ============================================================
ACTIVE_PROFILE = 'r36s'  # Cambiar este valor

# ============================================================
# CARGAR CONFIGURACIÓN DEL PERFIL ACTIVO
# ============================================================

def load_profile(profile_name):
    """Carga un perfil de configuración"""
    if profile_name not in PROFILES:
        print(f"⚠️  Perfil no encontrado: {profile_name}")
        print(f"Perfiles disponibles: {', '.join(PROFILES.keys())}")
        profile_name = 'r36s'
        print(f"Usando perfil por defecto: {profile_name}")
    
    profile = PROFILES[profile_name]
    print(f"✓ Juego configurado para: {profile['name']}")
    print(f"  {profile['description']}")
    
    return {
        'SCREEN_WIDTH': profile['screen_width'],
        'SCREEN_HEIGHT': profile['screen_height'],
        'FPS': profile['fps'],
        'ENEMY_COUNT': profile['enemy_count'],
        'ITEMS_NEEDED': profile['items_needed'],
        'ENEMY_SPEED': profile['enemy_speed'],
        'PLAYER_SPEED': profile['player_speed'],
    }

# ============================================================
# OBTENER CONFIGURACIÓN
# ============================================================

_profile = load_profile(ACTIVE_PROFILE)

# Exportar valores para que los use el juego
SCREEN_WIDTH = _profile['SCREEN_WIDTH']
SCREEN_HEIGHT = _profile['SCREEN_HEIGHT']
FPS = _profile['FPS']

# Dificultad
DIFFICULTY = {
    'easy': {
        'enemy_count': max(1, _profile['ENEMY_COUNT'] - 1),
        'items_needed': max(2, _profile['ITEMS_NEEDED'] - 1)
    },
    'normal': {
        'enemy_count': _profile['ENEMY_COUNT'],
        'items_needed': _profile['ITEMS_NEEDED']
    },
    'hard': {
        'enemy_count': min(5, _profile['ENEMY_COUNT'] + 1),
        'items_needed': min(5, _profile['ITEMS_NEEDED'] + 1)
    }
}

GAME_DIFFICULTY = 'normal'

# Velocidades
PLAYER_SPEED = _profile['PLAYER_SPEED']
ENEMY_SPEED = _profile['ENEMY_SPEED']

# ============================================================
# CONFIGURACIÓN GLOBAL (No varía por perfil)
# ============================================================

# Colores
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_RED = (200, 0, 0)
COLOR_GREEN = (0, 150, 0)
COLOR_DARK_GRAY = (40, 40, 40)
COLOR_WALL = (80, 80, 80)
COLOR_FLOOR = (100, 100, 100)

# Tamaños
PLAYER_SIZE = 8
ENEMY_SIZE = 8
ITEM_SIZE = 6

# Enemigos
ENEMY_VISION_RANGE = 80
ENEMY_SPAWN_COOLDOWN = 2.0

# Items
ITEM_COLORS = {
    'llave': (255, 215, 0),
    'vela': (255, 165, 0),
    'pergamino': (200, 180, 100),
    'cruz': (200, 200, 200)
}

# Physics
COLLISION_PADDING = 2

# Colores del jugador y enemigos (pueden variar)
PLAYER_COLOR = (100, 200, 255)
ENEMY_COLOR = (200, 50, 50)
