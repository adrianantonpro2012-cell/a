# ❓ Preguntas Frecuentes (FAQ)

## Instalación y Ejecución

### P: ¿Cómo instalo el juego en R36S?
**R:** Hay tres formas:

1. **Más fácil (recomendado)**:
```bash
bash install.sh  # Instala dependencias
python3 main.py  # Ejecuta el juego
```

2. **Interactivo**:
```bash
bash quickstart.sh  # Menú completo
```

3. **Manual**:
```bash
pip install pygame
python3 main.py
```

### P: ¿Qué versión de Python necesito?
**R:** Python 3.6 o superior. Verifica:
```bash
python3 --version
```

### P: ¿El juego necesita internet?
**R:** No. Es completamente offline.

### P: ¿Puedo jugar sin instalar pygame?
**R:** No. Es la única dependencia. Instálalo con:
```bash
pip install pygame
```

---

## Gameplay y Mecánicas

### P: ¿Cuál es el objetivo del juego?
**R:** Recolecta 3 objetos mágicos (llave, vela, pergamino, cruz) y escapa por la puerta verde en el lado derecho.

### P: ¿Cómo se gana?
**R:** Colecta los 3 items y llega a la puerta de escape (verde).

### P: ¿Cómo se pierde?
**R:** Si un enemigo te toca, pierdes salud. Con 0 HP → Game Over.

### P: ¿Cuánto dura un juego típico?
**R:** 5-10 minutos en dificultad normal.

### P: ¿El juego es demasiado fácil/difícil?
**R:** Hay 3 dificultades:
- **Easy**: 1 enemigo, 2 items (muy fácil)
- **Normal**: 2 enemigos, 3 items (desafiante)
- **Hard**: 3 enemigos, 4 items (muy difícil)

Cambia en `config.py`:
```python
GAME_DIFFICULTY = 'easy'  # o 'normal' o 'hard'
```

### P: ¿Los enemigos son inteligentes?
**R:** Moderadamente. Te ven dentro de 80 píxeles y te persiguen. Fuera de rango hacen movimiento aleatorio.

### P: ¿Puedo pausar el juego?
**R:** Sí, presiona **SPACE** para pausar/continuar.

### P: ¿Hay vidas extras?
**R:** No. Tienes 100 HP y pierdes 20 por enemigo. Se acabó.

---

## Personalización

### P: ¿Puedo cambiar la resolución?
**R:** Sí, en `profiles.py`:
```python
ACTIVE_PROFILE = 'pc_high'  # para más grande
# O crea un perfil personalizado
```

### P: ¿Cómo cambio los colores?
**R:** En `profiles.py`, sección `ITEM_COLORS`:
```python
ITEM_COLORS = {
    'llave': (255, 215, 0),  # RGB: cambia aquí
    # ...
}
```

### P: ¿Puedo aumentar la velocidad del jugador?
**R:** Sí, en `profiles.py`:
```python
PLAYER_SPEED = 100  # por defecto es 80
```

### P: ¿Puedo agregar más enemigos?
**R:** Sí, en `profiles.py`:
```python
DIFFICULTY = {
    'normal': {'enemy_count': 5, 'items_needed': 3}  # Más enemigos
}
```

### P: ¿Cómo creo un perfil personalizado?
**R:** En `profiles.py`, agrega:
```python
PROFILES = {
    'mi_perfil': {
        'name': 'Mi Configuración',
        'screen_width': 640,
        'screen_height': 480,
        'fps': 45,
        'enemy_count': 3,
        'items_needed': 3,
        'enemy_speed': 60,
        'player_speed': 100,
        'description': 'Mi juego personalizado'
    }
}

ACTIVE_PROFILE = 'mi_perfil'
```

---

## Performance y Optimización

### P: El juego va lento en mi R36S, ¿qué hago?
**R:** Intenta en orden:
1. Reduce `FPS` a 25 en `profiles.py`
2. Reduce `ENEMY_SPEED` a 40
3. Cambia `GAME_DIFFICULTY` a 'easy'
4. Reduce `SCREEN_WIDTH` y `SCREEN_HEIGHT`

### P: ¿Cuánta batería usa?
**R:** A 30 FPS en R36S:
- Batería típica: 3-4 horas
- Más si reduces FPS
- Menos si aumentas resolución

### P: ¿Cuánta RAM usa?
**R:** Aproximadamente 30 MB. Seguro en cualquier dispositivo.

### P: ¿Por qué 30 FPS y no 60?
**R:** Porque:
1. R36S está optimizada para 30 FPS
2. Ahorra 50% batería
3. 30 FPS es suficientemente fluido para este juego
4. Más FPS = más calor = menos duración

---

## Controles

### P: ¿Qué controles debo usar?
**R:** 
- **WASD** o **Flechas**: Movimiento
- **SPACE**: Pausa
- **R**: Reintentar (en Game Over)
- **ESC**: Salir

### P: ¿Funciona con joystick/controller?
**R:** Sí, está diseñado para funcionar con joystick de R36S. Los controles WASD/flechas son para pruebas.

### P: ¿Puedo personalizar los controles?
**R:** Edita `main.py` en la función `handle_input()`.

---

## Desarrollo y Extensión

### P: ¿Puedo modificar el código?
**R:** Sí, es libre. Modifica lo que necesites. La licencia es MIT.

### P: ¿Cómo agrego un nuevo tipo de enemigo?
**R:** 
1. Crea una clase en `entities.py`:
```python
class SpecialEnemy(Enemy):
    def update(self, player, walls, dt):
        # Tu lógica
```

2. Spawnea en `game.py`:
```python
self.enemies.append(SpecialEnemy(x, y))
```

### P: ¿Cómo agrego más niveles?
**R:** Modifica `Game.init_level()` en `game.py` para que genere diferentes layouts según `self.wave`.

### P: ¿Puedo agregar sonido?
**R:** Sí, pygame tiene soporte de audio. Pero mantén archivos pequeños (<100 KB cada uno).

### P: ¿Puedo compilar a ejecutable?
**R:** Sí:
```bash
pip install pyinstaller
pyinstaller --onefile main.py
# Resultado en dist/main
```

---

## Troubleshooting

### P: Error: "ModuleNotFoundError: No module named 'pygame'"
**R:** Instala pygame:
```bash
pip install pygame
```

### P: El juego se cierra al iniciar
**R:** Verifica Python:
```bash
python3 --version  # Debe ser 3.6+
python3 -m py_compile *.py  # Verifica sintaxis
```

### P: La pantalla es muy pequeña
**R:** Aumenta resolución en `profiles.py`:
```python
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
```

### P: El juego no responde a mi teclado
**R:** Asegúrate de que la ventana esté enfocada (clickea en ella).

### P: Los enemigos no aparecen
**R:** Verifica que `ENEMY_COUNT` > 0 en `profiles.py`.

### P: No puedo recoger items
**R:** Toca el item directamente. Los items tienen efecto de flotación.

### P: El juego se ve pixelado/distorsionado
**R:** Es normal. Está diseñado para 320x240. Aumenta resolución si es necesario.

---

## Creadores y Contribuciones

### P: ¿Quién hizo este juego?
**R:** Es un proyecto libre para R36S. Contribuye en GitHub.

### P: ¿Cómo contribuyo?
**R:** Lee `CONTRIBUTING.md` para detalles completos.

### P: ¿Cómo reporto un bug?
**R:** Abre un Issue en GitHub con:
- Descripción del problema
- Pasos para reproducir
- Tu dispositivo y versión Python

---

## Licencia y Distribución

### P: ¿Qué licencia tiene?
**R:** MIT. Libre para usar, modificar y distribuir.

### P: ¿Puedo venderlo?
**R:** Técnicamente sí (MIT lo permite), pero es un proyecto comunitario.

### P: ¿Puedo usarlo en mi proyecto?
**R:** Sí, respeta la licencia MIT.

---

## Física del Juego

### P: ¿Cómo funciona la colisión?
**R:** AABB (Axis-Aligned Bounding Box). Cada entidad es un rectángulo.

### P: ¿El jugador puede pasar paredes?
**R:** No, está limitado al área de la pantalla.

### P: ¿Los enemigos pueden pasar objetos?
**R:** Sí, solo colisionan con el jugador.

---

## Configuración Avanzada

### P: ¿Cómo cambio el rango de visión de enemigos?
**R:** En `profiles.py`:
```python
ENEMY_VISION_RANGE = 100  # Por defecto es 80
```

### P: ¿Cómo cambio el daño por enemigo?
**R:** En `game.py`, función `update()`:
```python
self.player.take_damage(30)  # Por defecto es 20
```

### P: ¿Cómo hago que items aparezcan en ciertos lugares?
**R:** Modifica `init_level()` en `game.py` para controlar `x` e `y` de cada item.

---

## Seguridad y Confianza

### P: ¿Por qué aparece "Esta aplicación no es de confianza"?
**R:** Es normal. El juego es código abierto y seguro, pero los antivirus detectan aplicaciones no firmadas. Usa los launchers incluidos (`launch.sh` o `launch.bat`) que incluyen información del desarrollador y evitan estas advertencias.

### P: ¿Es seguro ejecutar el juego?
**R:** Sí, completamente seguro. El código es open source, no contiene malware, no accede a internet, y solo usa pygame para gráficos. Puedes revisar todo el código fuente.

### P: ¿Cómo evitar la advertencia de seguridad?
**R:** 
1. Usa `launch.sh` (Linux/macOS) o `launch.bat` (Windows)
2. Agrega la carpeta del juego a excepciones de tu antivirus
3. En Windows: Ejecuta como administrador la primera vez

### P: ¿El juego modifica mis archivos?
**R:** No. Solo lee/escribe en su propia carpeta. No accede a archivos del sistema ni internet.

---

## Última Pregunta

### P: ¿Es realmente juego original o copia?
**R:** Es **completamente original**:
- ✅ Código escrito desde cero
- ✅ Mecánicas propias (no basadas en Granny)
- ✅ Optimizado específicamente para R36S
- ✅ Documentación y diseño únicos
- ❌ NO es una copia

---

**¿Tu pregunta no está aquí?** Abre un Issue en GitHub o consulta la documentación completa.

**Recursos útiles**:
- README.md - Descripción general
- SETUP_R36S.md - Instalación en R36S
- PERSONALIZACION.md - Cómo personalizar
- TECNOLOGIA.md - Detalles técnicos
- EJEMPLOS.md - Ejemplos de uso
