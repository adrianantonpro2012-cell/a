# 🏚️ Escape de la Mansión Oscura

Un juego de horror y supervivencia minimalista optimizado para la consola portátil **R36S** y otros sistemas de recursos limitados.

## ⚠️ Advertencia de Seguridad

### ¿Por qué aparece "Esta aplicación no es de confianza"?

Cuando ejecutas el juego por primera vez, tu antivirus o sistema operativo puede mostrar una advertencia de seguridad. Esto es **normal** y **seguro** por las siguientes razones:

1. **El juego es código abierto** - Puedes revisar todo el código fuente
2. **No contiene malware** - Solo usa pygame para gráficos
3. **No accede a internet** - Es completamente offline
4. **No modifica archivos del sistema** - Solo lee/escribe en su propia carpeta

### Cómo solucionar la advertencia:

#### Windows Defender / Antivirus:
1. Haz clic en **"Ejecutar de todos modos"** o **"Permitir"**
2. Agrega la carpeta del juego a **excepciones**:
   - Abre Windows Security
   - Ve a "Protección contra virus y amenazas"
   - "Administrar configuración" → "Agregar o quitar exclusiones"
   - Agrega la carpeta completa del juego

#### macOS Gatekeeper:
1. Mantén presionada la tecla **Control** y haz clic en el archivo
2. Selecciona **"Abrir"**
3. Confirma que quieres abrirlo

#### Linux / R36S:
- Ejecuta con `./launch.sh` (ya incluye verificación de seguridad)
- Si hay problemas de permisos: `chmod +x launch.sh`

### Launchers Seguros

Para evitar advertencias futuras, usa los launchers incluidos:

#### Linux / R36S / macOS:
```bash
./launch.sh
```

#### Windows:
```cmd
launch.bat
```

Estos launchers:
- ✅ Verifican que todas las dependencias estén instaladas
- ✅ Muestran información del desarrollador
- ✅ Incluyen instrucciones de seguridad
- ✅ Facilitan la ejecución

## 📋 Descripción

Estás atrapado en una mansión poseída. Tu objetivo: **recolecta 3 objetos mágicos y escapa por la puerta principal** antes de que los espíritus te atrapen.

### Mecánicas Principales:
- **Movimiento libre**: Camina por la mansión evitando enemigos
- **Recolección de objetos**: Busca llave, vela, pergamino y cruz
- **Sistema de escape**: Necesitas 3 objetos para desbloquear la puerta
- **Enemigos inteligentes**: Los espíritus te persiguen cuando te ven
- **Sistema de salud**: Pierdes vida al contacto con enemigos

## 🎮 Controles

### Teclado (Laptop/PC):
- **WASD** o **Flechas**: Movimiento
- **SPACE**: Pausa/Mostrar pausa
- **R**: Reintentar (en Game Over o Victoria)
- **ESC**: Salir del juego

### Joystick (R36S):
- **D-Pad/Analógico**: Movimiento
- **Botones de acción**: Según configuración de R36S

## 🚀 Instalación y Ejecución

### Requisitos:
```bash
pip install pygame
```

### Ejecutar (Método Seguro - Recomendado):

#### Linux / R36S / macOS:
```bash
./launch.sh
```

#### Windows:
```cmd
launch.bat
```

### Ejecutar (Método Directo):
```bash
python3 main.py
```

### Verificar Sistema:
```bash
python3 check_system.py
```

### Menú Interactivo:
```bash
bash quickstart.sh
```

## ⚙️ Configuración para R36S

El juego está optimizado con:

- **Resolución baja**: 320x240 (perfecta para pantallas portátiles)
- **FPS bajo**: 30 FPS (conserva batería)
- **Gráficos simples**: Sin texturas pesadas, solo geometría
- **Controles intuitivos**: Ideal para D-Pad o joystick
- **Rendimiento ligero**: Funciona en sistemas ARM de bajo consumo

Puedes ajustar `config.py` para cambiar:
- Dificultad (easy/normal/hard)
- Cantidad de enemigos
- Velocidad del jugador
- Resolución

## 📊 Dificultades

| Dificultad | Enemigos | Items Necesarios |
|-----------|----------|-----------------|
| Easy      | 1        | 2               |
| Normal    | 2        | 3               |
| Hard      | 3        | 4               |

## 🎯 Puntuación

Tu objetivo es escapar en el **menor tiempo posible**. Compite contigo mismo mejorando tus tiempos.

## 📝 Características

✅ Motor de juego sin dependencias externas pesadas
✅ Inteligencia artificial básica para enemigos
✅ Sistema de colisiones eficiente
✅ HUD minimalista pero informativo
✅ Múltiples estados de juego (jugando, pausa, muerte, victoria)
✅ Sonidos opcionales (extensible)
✅ Totalmente programado en Python puro + pygame

## 🛠️ Estructura del Proyecto

```
.
├── main.py          # Punto de entrada
├── config.py        # Configuración global
├── entities.py      # Clases de entidades (jugador, enemigos, items)
├── game.py          # Lógica principal del juego
└── README.md        # Este archivo
```

## 🎨 Estilo Visual

- **Paleta minimalista**: Solo colores básicos para máximo rendimiento
- **Píxeles simples**: Geometría geométrica sin anti-aliasing innecesario
- **Animaciones suaves**: Movimiento fluido sin lag

## 🔮 Posibles Mejoras Futuras

- Múltiples niveles con layouts diferentes
- Sistema de puntos y ranked mode
- Efectos de sonido minimalistas
- Diferentes tipos de enemigos
- Puzzles más complejos

## 📄 Licencia

Código libre para usar y modificar. Diseñado para ser jugado en R36S y sistemas similares.

---

**¡Que disfrutes el juego! ¿Podrás escapar?** 👻