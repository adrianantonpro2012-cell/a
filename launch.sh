#!/bin/bash
# Escape de la Mansión Oscura - Launcher Seguro
# Versión 1.0.0

# Función para verificar dependencias
check_dependencies() {
    echo "Verificando dependencias..."

    # Verificar Python
    if ! command -v python3 &> /dev/null; then
        echo "❌ Error: Python 3 no está instalado"
        echo "   Instala Python 3 desde tu gestor de paquetes"
        exit 1
    fi

    # Verificar pygame
    if ! python3 -c "import pygame" 2>/dev/null; then
        echo "❌ Error: pygame no está instalado"
        echo "   Instala con: pip install pygame"
        exit 1
    fi

    echo "✅ Dependencias verificadas"
}

# Función para mostrar información del juego
show_info() {
    echo ""
    echo "╔═══════════════════════════════════════════════════╗"
    echo "║     🏚️  ESCAPE DE LA MANSIÓN OSCURA  🏚️       ║"
    echo "║         Versión 1.0.0 - Launcher Seguro         ║"
    echo "╚═══════════════════════════════════════════════════╝"
    echo ""
    echo "Desarrollado por: Escape Games"
    echo "Licencia: MIT"
    echo "Plataforma: R36S, Linux, Windows, macOS"
    echo ""
}

# Función principal
main() {
    show_info
    check_dependencies

    echo "Iniciando juego..."
    echo "Si aparece una advertencia de seguridad:"
    echo "1. Haz clic en 'Ejecutar de todos modos' o 'Permitir'"
    echo "2. Agrega esta carpeta a excepciones de antivirus"
    echo ""
    echo "Presiona Ctrl+C para salir"
    echo ""

    # Ejecutar el juego
    cd "$(dirname "$0")"
    python3 main.py

    echo ""
    echo "¡Gracias por jugar!"
}

# Ejecutar función principal
main