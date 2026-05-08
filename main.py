#!/usr/bin/env python3
"""
Escape de la Mansión Oscura
Juego de horror/supervivencia optimizado para R36S
"""

import pygame
import sys
from profiles import *
from game import Game

def main():
    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Escape de la Mansión Oscura")
    
    clock = pygame.time.Clock()
    game = Game(screen)
    
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                game.handle_input(event)
            elif event.type == pygame.JOYBUTTONDOWN:
                game.handle_joystick(event)
        
        keys = pygame.key.get_pressed()
        game.update(keys, dt)
        game.draw()
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
