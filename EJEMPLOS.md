# 📍 Ejemplos de Uso

Este documento muestra cómo usar el juego en diferentes escenarios.

## Ejemplo 1: Ejecutar en R36S (Recomendado)

```bash
# En la consola R36S
ssh root@192.168.1.100  # O conectarse localmente

# Navegar a la carpeta del juego
cd /mnt/data/juegos/mansion-oscura

# Ejecutar (perfil R36S está predefinido)
python3 main.py

# O usar quickstart
bash quickstart.sh
```

**Resultado esperado**:
- Arranca rápido (<2s)
- Funciona fluido (30 FPS)
- Duración batería: ~3-4 horas
- Juego completamente jugable

## Ejemplo 2: Cambiar Dificultad

### Método 1: Editar profiles.py

```python
# En profiles.py, línea ~145
ACTIVE_PROFILE = 'r36s'  # Sin cambios

# Luego en config.py (legacy)
GAME_DIFFICULTY = 'hard'  # Cambiar aquí
```

### Método 2: Crear script personalizado

```bash
#!/bin/bash
# game-hard.sh

export PYTHONPATH=.
python3 << 'EOF'
import profiles
from game import Game

# Cambiar dificultad antes de crear Game
profiles.DIFFICULTY['normal'] = {
    'enemy_count': 4,
    'items_needed': 4
}

import main
main.main()
EOF
```

## Ejemplo 3: Usar en PC Moderna

```python
# En profiles.py
ACTIVE_PROFILE = 'pc_high'  # Cambiar esto

# Ejecutar
python3 main.py

# Resultado:
# - Resolución: 1024x768
# - FPS: 60
# - Dificultad mayor
```

## Ejemplo 4: Personalizar R36S Propia

```python
# En profiles.py, agregar nuevo perfil:

PROFILES = {
    # ... otros perfiles ...
    
    'mi_r36s': {
        'name': 'Mi R36S Personalizada',
        'screen_width': 320,
        'screen_height': 240,
        'fps': 25,  # Menos FPS = más batería
        'enemy_count': 1,
        'items_needed': 2,
        'enemy_speed': 40,
        'player_speed': 70,
        'description': 'Configuración ahorro de batería'
    },
}

# Luego cambiar:
ACTIVE_PROFILE = 'mi_r36s'
```

## Ejemplo 5: Juego Fácil para Niños

```python
# En profiles.py
ACTIVE_PROFILE = 'r36s'

# En config.py (legacy)
GAME_DIFFICULTY = 'easy'

# Resultado:
# - Solo 1 enemigo
# - Solo 2 items necesarios
# - Muy jugable para principiantes
```

## Ejemplo 6: Juego Extremo (R36S Pro)

```python
# En profiles.py
ACTIVE_PROFILE = 'r36s_pro'

# Opcionalmente, en config.py
GAME_DIFFICULTY = 'hard'

# Resultado:
# - Pantalla más grande (480x272)
# - 40 FPS
# - 3 enemigos
# - Muy desafiante
```

## Ejemplo 7: Emular R36S en Windows

```bash
# Instalar emulador (ej: RetroArch)
# Luego copiar archivos del juego
# En EmulationStation terminal:

python main.py
```

## Ejemplo 8: Stream/Grabar Gameplay

```bash
# Linux: Grabar con OBS
python3 main.py &
# Seleccionar ventana en OBS

# O con ffmpeg:
ffmpeg -f x11grab -i :0.0 -c:v libx264 -crf 23 -preset fast \
  -c:a aac output.mp4 &
python3 main.py
```

## Ejemplo 9: Benchmark de Rendimiento

```bash
# Monitorear rendimiento en tiempo real
watch -n 0.5 'ps aux | grep main.py'

# En otra terminal
python3 main.py

# Observar: CPU%, MEM%, time
```

## Ejemplo 10: Instalar en Sistema Custom

```bash
# Clonar repositorio
git clone <repo> mansion-oscura
cd mansion-oscura

# Instalar con script
bash install.sh

# O manual
pip install -r requirements.txt

# Ejecutar
python3 main.py

# Crear acceso directo (Linux)
cat > ~/.local/share/applications/mansion.desktop << EOF
[Desktop Entry]
Type=Application
Name=Mansion
Exec=python3 $(pwd)/main.py
Icon=application-games
Terminal=false
EOF
```

## Ejemplo 11: Múltiples Instancias

```bash
# Terminal 1: Modo fácil
PYTHONPATH=. python3 main.py &

# Terminal 2: Modo difícil (compilar con perfil diferente)
GAMENAME="mansion" python3 main.py &
```

## Ejemplo 12: Depuración

```python
# En game.py, agregar:

def debug_info(self):
    print(f"Jugador: {self.player.x}, {self.player.y}")
    print(f"Enemigos: {len(self.enemies)}")
    print(f"Items: {len(self.items)}")
    
# En update():
if DEBUG:
    self.debug_info()
```

Ejecutar con debug:
```bash
DEBUG=1 python3 main.py
```

## Ejemplo 13: Crear Launcher

```bash
#!/bin/bash
# launcher.sh

GAME_DIR="$(dirname "$0")"
cd "$GAME_DIR"

echo "🎮 Escape de la Mansión Oscura"
echo ""
echo "Perfiles disponibles:"
echo "1) R36S (Recomendado)"
echo "2) R36S Pro"
echo "3) PC Moderno"
echo "4) Modo Personalizado"
echo ""
read -p "Selecciona (1-4): " choice

case $choice in
    1) PROFILE='r36s';;
    2) PROFILE='r36s_pro';;
    3) PROFILE='pc_high';;
    4) 
        read -p "Nombre del perfil: " PROFILE
        ;;
    *) PROFILE='r36s';;
esac

sed -i "s/ACTIVE_PROFILE = '[^']*'/ACTIVE_PROFILE = '$PROFILE'/" profiles.py
python3 main.py
```

## Ejemplo 14: Integración con RetroPie

```bash
# Copiar archivos a RetroPie
scp -r . pi@retropie:/opt/retropie/roms/ports/mansion/

# Crear script de lanzador en RetroPie:
# /opt/retropie/roms/ports/mansion/mansion.sh

#!/bin/bash
cd "$(dirname "$0")"
python3 main.py
```

## Ejemplo 15: Testing Automático

```bash
# test.sh

#!/bin/bash
echo "Testing Escape de la Mansión Oscura..."

# Verificar Python
python3 -V || exit 1

# Verificar sintaxis
python3 -m py_compile *.py || exit 1

# Verificar imports
python3 -c "import game, entities, profiles, main" || exit 1

# Verificar pygame
python3 -c "import pygame; print('✓ pygame OK')" || \
    (pip install pygame && python3 -c "import pygame")

echo "✓ Todos los tests pasaron"
```

---

**Tip**: Experimenta con diferentes perfiles y dificultades para encontrar tu juego ideal.

**Nota**: Siempre puedes revertir cambios volviendo a git:
```bash
git checkout profiles.py config.py
```
