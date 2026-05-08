#!/usr/bin/env python3
"""
Escape de la Mansión Oscura - Inicio Rápido
Ejecuta este archivo para verificar que todo está listo
"""

import sys
import os

def print_header():
    print("""
    ╔═══════════════════════════════════════════════════╗
    ║     🏚️  ESCAPE DE LA MANSIÓN OSCURA  🏚️       ║
    ║         Versión 1.0.0 - Inicio Rápido           ║
    ╚═══════════════════════════════════════════════════╝
    """)

def check_python():
    """Verifica que Python sea compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 6):
        print("❌ Python 3.6+ requerido")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True

def check_pygame():
    """Verifica que pygame esté instalado"""
    try:
        import pygame
        print(f"✅ pygame {pygame.version.ver}")
        return True
    except ImportError:
        print("❌ pygame no instalado")
        print("   Instala con: pip install pygame")
        return False

def check_files():
    """Verifica que los archivos necesarios existan"""
    required_files = [
        'main.py',
        'game.py',
        'entities.py',
        'profiles.py',
        'requirements.txt'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - NO ENCONTRADO")
            all_exist = False
    
    return all_exist

def print_instructions():
    """Imprime instrucciones de inicio"""
    print("""
    ╔═══════════════════════════════════════════════════╗
    ║              PRÓXIMOS PASOS                       ║
    ╚═══════════════════════════════════════════════════╝
    
    1️⃣  EJECUTAR EL JUEGO (MÉTODO SEGURO):
        Linux/R36S/macOS: ./launch.sh
        Windows: launch.bat
    
    2️⃣  EJECUTAR EL JUEGO (MÉTODO DIRECTO):
        python3 main.py
    
    3️⃣  SI APARECE ADVERTENCIA DE SEGURIDAD:
        - Es normal y seguro
        - Haz clic en "Ejecutar de todos modos"
        - Agrega la carpeta a excepciones de antivirus
        - Usa los launchers para evitar futuras advertencias
    
    4️⃣  CAMBIAR PERFIL (en profiles.py):
        - 'r36s' para R36S original
        - 'pc_high' para PC moderno
        - 'android_modern' para teléfono
    
    5️⃣  CAMBIAR DIFICULTAD (en config.py):
        - 'easy' para principiantes
        - 'normal' para desafío balanceado
        - 'hard' para expertos
    
    6️⃣  LEER DOCUMENTACIÓN:
        - README.md - Descripción general
        - FAQ.md - Preguntas frecuentes (incluye seguridad)
        - SETUP_R36S.md - Instalación en R36S
        - PERSONALIZACION.md - Personalizar sin código
    
    ╔═══════════════════════════════════════════════════╗
    ║              CONTROLES DEL JUEGO                 ║
    ╚═══════════════════════════════════════════════════╝
    
    ⬆️⬇️⬅️➡️  WASD o Flechas - Movimiento
    ⏸️  SPACE - Pausa
    🔄 R - Reintentar (en Game Over)
    ❌ ESC - Salir
    
    ╔═══════════════════════════════════════════════════╗
    ║              OBJETIVO DEL JUEGO                  ║
    ╚═══════════════════════════════════════════════════╝
    
    1. Recurre la mansión oscura
    2. Recolecta 3 objetos mágicos:
       🔑 Llave (dorada)
       🕯️ Vela (naranja)
       📜 Pergamino (marrón)
       ✨ Cruz (plata)
    3. Evita los espíritus enemigos
    4. Escapa por la puerta verde
    
    ¡Buena suerte! 👻
    """)

def main():
    print_header()
    
    print("Verificando sistema...\n")
    
    checks = [
        ("Python", check_python),
        ("pygame", check_pygame),
        ("Archivos", check_files)
    ]
    
    all_ok = True
    for name, check_func in checks:
        print(f"\n{name}:")
        if not check_func():
            all_ok = False
    
    print("\n" + "="*51)
    
    if all_ok:
        print("✅ ¡SISTEMA LISTO PARA JUGAR!\n")
        print_instructions()
    else:
        print("❌ FALTA INSTALAR DEPENDENCIAS\n")
        print("Ejecuta:")
        print("  pip install -r requirements.txt")
        print("\nO:")
        print("  bash install.sh")

if __name__ == "__main__":
    main()
