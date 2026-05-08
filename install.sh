#!/bin/bash
# Script de instalación para Escape de la Mansión Oscura

echo "================================"
echo "Instalando dependencias..."
echo "================================"

# Verificar si Python 3 está instalado
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 no está instalado"
    exit 1
fi

# Instalar pygame
pip install pygame

echo ""
echo "================================"
echo "¡Instalación completada!"
echo "================================"
echo ""
echo "Para ejecutar el juego:"
echo "  python3 main.py"
echo ""
