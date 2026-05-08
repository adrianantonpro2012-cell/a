# Guía de Desarrollo y Contribución

## Para Desarrolladores

Si quieres expandir o mejorar "Escape de la Mansión Oscura", sigue esta guía.

## Estructura del Proyecto

```
.
├── main.py           # Punto de entrada - game loop principal
├── profiles.py       # Perfiles de dispositivos y configuración
├── entities.py       # Clases de entidades (Player, Enemy, Item, Door)
├── game.py          # Lógica principal del juego
├── config.py        # Configuración legacy (puede ser eliminado)
├── requirements.txt # Dependencias
├── LICENSE          # Licencia MIT
├── README.md        # Descripción principal
├── SETUP_R36S.md    # Guía específica para R36S
├── PERSONALIZACION.md # Cómo personalizar sin editar código
└── CONTRIBUTING.md  # Este archivo
```

## Cómo Contribuir

### 1. Reportar Bugs

Usa la sección de Issues con:
- Descripción clara del problema
- Pasos para reproducir
- Dispositivo y versión de Python
- Captura de pantalla si es posible

### 2. Sugerir Características

Abre una Issue con:
- Descripción de la característica
- Caso de uso
- Impacto en rendimiento esperado

### 3. Enviar Pull Request

1. Fork el repositorio
2. Crea una rama: `git checkout -b feature/nombre-feature`
3. Haz commits claros: `git commit -m "Agrega feature X"`
4. Push: `git push origin feature/nombre-feature`
5. Abre Pull Request

## Guías de Código

### Estilo

- Usa nombres descriptivos en inglés para variables
- Comenta código complejo
- Máximo 80 caracteres por línea
- 4 espacios de indentación (Python standard)

### Performance

Mantén el juego optimizado para R36S:
- Evita cálculos innecesarios en el game loop
- No uses librerías pesadas
- Mantén FPS a 30 máximo sin optimizaciones especiales

### Ejemplos de Contribuciones Bienvenidas

✅ Mejoras de rendimiento
✅ Corrección de bugs
✅ Nuevos perfiles de dispositivos
✅ Mejoras visuales minimalistas
✅ Lógica de IA mejorada
✅ Documentación traducida
❌ Efectos gráficos complejos
❌ Dependencias externas pesadas
❌ Online multiplayer (no soportado)

## Arquitectura del Código

### Clases Principales

#### `Entity` (entities.py)
Base para todas las entidades renderizables.

```python
class Entity:
    def __init__(self, x, y, size, color)
    def draw(surface)
    def update_rect()
```

#### `Player` (entities.py)
Personaje controlado por el usuario.

```python
class Player(Entity):
    def handle_input(keys)
    def update(dt)
    def collides_with(other)
    def take_damage(damage)
    def collect_item(item)
```

#### `Enemy` (entities.py)
Enemigos que persiguen al jugador.

```python
class Enemy(Entity):
    def update(player, walls, dt)
    # IA simple: ve al jugador si está cerca
```

#### `Item` (entities.py)
Objetos coleccionables.

```python
class Item(Entity):
    def update(dt)  # Efecto de flotación
```

#### `Game` (game.py)
Controlador principal del juego.

```python
class Game:
    def init_level()
    def update(keys, dt)
    def draw()
    def handle_input(event)
```

## Desarrollo Paso a Paso

### Agregar un Nuevo Tipo de Enemigo

1. En `entities.py`:
```python
class SpecialEnemy(Enemy):
    def __init__(self, x, y):
        super().__init__(x, y)
        self.special_behavior = True
    
    def update(self, player, walls, dt):
        # Implementar comportamiento único
        pass
```

2. En `game.py`:
```python
# En init_level()
self.enemies.append(SpecialEnemy(x, y))
```

### Agregar un Nuevo Nivel

1. Crea método en `Game`:
```python
def next_level(self):
    self.wave += 1
    self.init_level()
    # Aumentar dificultad
```

### Agregar Un Nuevo Item Type

1. En `profiles.py`, agrega color:
```python
ITEM_COLORS = {
    'llave': (255, 215, 0),
    'nuevo_item': (100, 150, 200),
}
```

2. En `game.py`, agrega en spawn:
```python
item_types = ['llave', 'vela', 'pergamino', 'cruz', 'nuevo_item']
```

## Testing

### Testing Manual

```bash
# Crear un perfil temporal para probar
python3 main.py

# Probar cada dificultad
# - easy: debe ser muy fácil
# - normal: desafiante pero justo
# - hard: muy difícil
```

### Testing de Performance

```python
# Agregar en game.py para debug
import time
before = time.time()
# código
after = time.time()
print(f"Tiempo: {after - before}ms")
```

### Testing en R36S Real

```bash
ssh root@192.168.1.X
cd /directorio/juego
python3 main.py
# Monitorear con: top
```

## Roadmap Sugerido

### v1.0 (Actual)
- ✅ Mecánica básica
- ✅ Un nivel
- ✅ AI simple

### v1.1 (Próximo)
- Múltiples niveles
- Sistema de puntuación mejorado
- Sonido básico (opcional)

### v1.2 (Futuro)
- Diferentes tipos de enemigos
- Power-ups
- Puzles más complejos

### v2.0 (Largo plazo)
- Modo multijugador local (si es posible)
- Generación procedural de niveles
- Modo historia

## Herramientas Recomendadas

- **Editor**: VS Code, Vim, o Emacs
- **Testing**: pytest (opcional)
- **Profiling**: cProfile
- **Emulador R36S**: DinguxCommander o Similar

## Preguntas Frecuentes de Desarrollo

**¿Puedo agregar música?**
Sí, pero usa archivos muy pequeños (8-bit, 8000Hz)

**¿Puedo cambiar la engine?**
No es recomendado, pygame está optimizado para esto

**¿Puedo agregar conectividad?**
No es el alcance del proyecto (R36S no tiene WiFi)

**¿Puedo traducir a otros idiomas?**
Sí, crea un archivo de traducciones y envía PR

## Contacto

Para preguntas sobre desarrollo, abre una Issue con tag `[development]`

---

**Gracias por contribuir a hacer este juego mejor para R36S y otros dispositivos.** 🎮👾
