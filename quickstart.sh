#!/bin/bash
# Quick Start - Escape de la Mansión Oscura

clear

echo "================================"
echo "  Escape de la Mansión Oscura  "
echo "================================"
echo ""

# Detectar el sistema
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    OS="Linux"
elif [[ "$OSTYPE" == "darwin"* ]]; then
    OS="macOS"
elif [[ "$OSTYPE" == "msys" || "$OSTYPE" == "cygwin" ]]; then
    OS="Windows"
else
    OS="Desconocido"
fi

echo "Sistema detectado: $OS"
echo ""

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 no está instalado"
    echo "   Instala Python 3 desde: https://www.python.org/downloads/"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo "✓ Python $PYTHON_VERSION encontrado"

# Verificar pygame
if ! python3 -c "import pygame" 2>/dev/null; then
    echo "🔧 pygame no está instalado"
    echo "   Instalando pygame..."
    pip install pygame
    
    if ! python3 -c "import pygame" 2>/dev/null; then
        echo "❌ Error: No se pudo instalar pygame"
        exit 1
    fi
fi

echo "✓ pygame instalado"
echo ""

# Menú
echo "Opciones:"
echo "1) Jugar (Perfil actual: R36S)"
echo "2) Jugar (Modo Easy)"
echo "3) Jugar (Modo Hard)"
echo "4) Ver configuración"
echo "5) Instalar dependencias"
echo "6) Salir"
echo ""
read -p "Selecciona una opción (1-6): " option

case $option in
    1)
        echo "Iniciando juego..."
        python3 main.py
        ;;
    2)
        echo "Iniciando en modo Easy..."
        python3 -c "
import config
config.GAME_DIFFICULTY = 'easy'
exec(open('main.py').read())
" || python3 main.py
        ;;
    3)
        echo "Iniciando en modo Hard..."
        python3 -c "
import config
config.GAME_DIFFICULTY = 'hard'
exec(open('main.py').read())
" || python3 main.py
        ;;
    4)
        echo ""
        echo "Configuración actual:"
        python3 << 'EOF'
from profiles import *

print(f"Resolución: {SCREEN_WIDTH}x{SCREEN_HEIGHT}")
print(f"FPS: {FPS}")
print(f"Dificultad: {GAME_DIFFICULTY}")
print(f"Velocidad del jugador: {PLAYER_SPEED}")
print(f"Velocidad de enemigos: {ENEMY_SPEED}")
print("")
print("Para cambiar configuración, edita:")
print("  profiles.py (ACTIVE_PROFILE)")
print("  config.py   (GAME_DIFFICULTY)")
EOF
        ;;
    5)
        echo "Instalando dependencias..."
        pip install -r requirements.txt
        echo "✓ Dependencias instaladas"
        ;;
    6)
        echo "¡Hasta luego!"
        exit 0
        ;;
    *)
        echo "Opción no válida"
        exit 1
        ;;
esac

echo ""
read -p "Presiona ENTER para volver al menú..."
exec $0
