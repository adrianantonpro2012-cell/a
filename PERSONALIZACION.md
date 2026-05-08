# Personalizando "Escape de la Mansión Oscura"

Este documento te muestra cómo personalizar el juego sin tocar el código principal.

## 1. Cambiar Dispositivo/Perfil

El juego incluye perfiles preconfigurados para diferentes dispositivos.

**Archivo**: `profiles.py` (línea ~145)

```python
ACTIVE_PROFILE = 'r36s'  # Cambiar esto
```

**Perfiles disponibles**:
- `'r36s'` - R36S original (recomendado)
- `'r36s_pro'` - R36S Pro/mejorada
- `'rg350'` - Anbernic RG350
- `'pc_low'` - PC débil
- `'pc_high'` - PC moderno
- `'android_old'` - Android antiguo
- `'android_modern'` - Android moderno

## 2. Cambiar Dificultad

**Archivo**: `config.py`

```python
GAME_DIFFICULTY = 'normal'  # Cambiar a 'easy' o 'hard'
```

**Diferencias**:
```
Easy:   1 enemigo, 2 items
Normal: 2 enemigos, 3 items
Hard:   3 enemigos, 4 items
```

## 3. Ajustar Velocidades

**Archivo**: `config.py`

```python
PLAYER_SPEED = 80      # Más alto = más rápido (120 es el máximo recomendado)
ENEMY_SPEED = 50       # Enemigos más lentos = más fácil

ENEMY_VISION_RANGE = 80   # Rango en el que los enemigos ven al jugador
```

## 4. Cambiar Resolución

**Archivo**: `config.py`

```python
SCREEN_WIDTH = 320
SCREEN_HEIGHT = 240
```

**Recomendaciones**:
- R36S: 320x240 ✓
- Laptop: 640x480
- 4K: 1280x720

## 5. Cambiar FPS

**Archivo**: `config.py`

```python
FPS = 30  # Más bajo = menos batería, más lento
          # Más alto = más fluido, más consumo
```

**Recomendaciones**:
- Portátil antigua: 20-25 FPS
- R36S: 30 FPS ✓
- PC: 60 FPS

## 6. Personalizar Colores

**Archivo**: `config.py`

```python
# Cambiar código RGB para cada color
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)
COLOR_RED = (200, 0, 0)
COLOR_GREEN = (0, 150, 0)

# Colores de items
ITEM_COLORS = {
    'llave': (255, 215, 0),      # Dorado
    'vela': (255, 165, 0),       # Naranja
    'pergamino': (200, 180, 100), # Marrón
    'cruz': (200, 200, 200)      # Gris
}
```

**Formato RGB**: (Rojo, Verde, Azul)
- (255, 0, 0) = Rojo puro
- (0, 255, 0) = Verde puro
- (0, 0, 255) = Azul puro
- (255, 255, 255) = Blanco
- (0, 0, 0) = Negro

## 7. Cambiar Número de Enemigos

**Archivo**: `config.py`

```python
DIFFICULTY = {
    'easy': {'enemy_count': 1, 'items_needed': 2},
    'normal': {'enemy_count': 2, 'items_needed': 3},
    'hard': {'enemy_count': 3, 'items_needed': 4}
}
```

## 8. Crear Nuevo Perfil de Dispositivo

**Archivo**: `profiles.py`

Agrega un nuevo perfil en el diccionario `PROFILES`:

```python
PROFILES = {
    # ... otros perfiles ...
    
    'mi_dispositivo': {
        'name': 'Mi Dispositivo Especial',
        'screen_width': 800,
        'screen_height': 600,
        'fps': 45,
        'enemy_count': 2,
        'items_needed': 3,
        'enemy_speed': 55,
        'player_speed': 95,
        'description': 'Mi consola personalizada'
    },
}
```

Luego usa:
```python
ACTIVE_PROFILE = 'mi_dispositivo'
```

## 9. Ejemplos de Configuraciones

### Para R36S (Juego Rápido)
```python
ACTIVE_PROFILE = 'r36s'
GAME_DIFFICULTY = 'normal'
PLAYER_SPEED = 100
ENEMY_SPEED = 60
```

### Para PC Portátil (Juego Relajado)
```python
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
FPS = 40
GAME_DIFFICULTY = 'easy'
PLAYER_SPEED = 80
ENEMY_SPEED = 40
```

### Para Teléfono (Juego Intenso)
```python
ACTIVE_PROFILE = 'android_modern'
GAME_DIFFICULTY = 'hard'
FPS = 60
ENEMY_VISION_RANGE = 100
```

## 10. Testing de Cambios

Después de cambiar configuración:

```bash
# Ejecutar el juego
python3 main.py

# Si está lento:
# - Reduce FPS
# - Reduce ENEMY_SPEED
# - Activa GAME_DIFFICULTY = 'easy'

# Si está fácil:
# - Aumenta enemigos
# - Aumenta ENEMY_VISION_RANGE
# - Aumento PLAYER_SPEED para mantener desafío
```

## 11. Optimización Avanzada

### Activar Debug Mode (opcional)
Edita `game.py` y descomenta cualquier línea de `print()` para ver logs.

### Cambiar Spawn de Enemigos
**Archivo**: `entities.py`

```python
def spawn_enemy(self):
    # Modificar según necesites
```

### Cambiar Tipos de Items
**Archivo**: `game.py` en `init_level()`

```python
item_types = ['llave', 'vela', 'pergamino', 'cruz']
# Agrega más tipos aquí
```

---

**Consejo**: Haz cambios pequeños y prueba después de cada uno para ver el impacto.

**Preguntas frecuentes**:
- "¿El juego está muy rápido?" → Reduce FPS o PLAYER_SPEED
- "¿Es muy difícil?" → GAME_DIFFICULTY = 'easy'
- "¿Se ve pequeño?" → Aumenta SCREEN_WIDTH y SCREEN_HEIGHT
- "¿Se ve feo?" → Ajusta colores en ITEM_COLORS
