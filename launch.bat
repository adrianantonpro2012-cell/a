@echo off
REM Escape de la Mansión Oscura - Launcher Seguro para Windows
REM Versión 1.0.0

echo.
echo ╔═══════════════════════════════════════════════════╗
echo ║     🏚️  ESCAPE DE LA MANSIÓN OSCURA  🏚️       ║
echo ║         Versión 1.0.0 - Launcher Seguro         ║
echo ╚═══════════════════════════════════════════════════╝
echo.
echo Desarrollado por: Escape Games
echo Licencia: MIT
echo Plataforma: R36S, Linux, Windows, macOS
echo.

echo Verificando dependencias...

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python no está instalado
    echo    Descarga Python desde: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Verificar pygame
python -c "import pygame" >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: pygame no está instalado
    echo    Instala con: pip install pygame
    pause
    exit /b 1
)

echo ✅ Dependencias verificadas
echo.
echo Iniciando juego...
echo Si aparece una advertencia de seguridad:
echo 1. Haz clic en "Ejecutar de todos modos" o "Permitir"
echo 2. Agrega esta carpeta a excepciones de antivirus
echo.
echo Presiona Ctrl+C para salir
echo.

REM Ejecutar el juego
cd /d "%~dp0"
python main.py

echo.
echo ¡Gracias por jugar!
pause