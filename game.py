import pygame
import random
import math
from profiles import *
from entities import Player, Enemy, Item, Door

class Game:
    """Lógica principal del juego"""
    
    def __init__(self, screen):
        self.screen = screen
        self.font_small = pygame.font.Font(None, 12)
        self.font_large = pygame.font.Font(None, 16)
        
        # Estados del juego
        self.state = "playing"  # playing, paused, gameover, won
        self.wave = 0
        self.time_survived = 0
        self.spawn_timer = 0
        
        # Dificultad
        difficulty_config = DIFFICULTY[GAME_DIFFICULTY]
        self.max_enemies = difficulty_config['enemy_count']
        self.items_needed = difficulty_config['items_needed']
        
        # Inicializar entidades
        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.enemies = []
        self.items = []
        self.doors = []
        
        self.init_level()
    
    def init_level(self):
        """Inicializa el nivel"""
        self.enemies = []
        self.items = []
        self.doors = []
        
        # Spawn inicial de enemigos
        for _ in range(self.max_enemies):
            self.spawn_enemy()
        
        # Items en el mapa
        item_types = ['llave', 'vela', 'pergamino', 'cruz']
        for i in range(self.items_needed):
            item_type = item_types[i % len(item_types)]
            x = random.randint(20, SCREEN_WIDTH - 20)
            y = random.randint(20, SCREEN_HEIGHT - 20)
            self.items.append(Item(x, y, item_type))
        
        # Puerta de escape
        door = Door(SCREEN_WIDTH - 20, SCREEN_HEIGHT // 2)
        self.doors.append(door)
    
    def spawn_enemy(self):
        """Spawned un enemigo en un lugar aleatorio"""
        # Spawn en un edge del mapa, lejos del jugador
        side = random.choice(['left', 'right', 'top', 'bottom'])
        
        if side == 'left':
            x = 5
            y = random.randint(0, SCREEN_HEIGHT - ENEMY_SIZE)
        elif side == 'right':
            x = SCREEN_WIDTH - ENEMY_SIZE - 5
            y = random.randint(0, SCREEN_HEIGHT - ENEMY_SIZE)
        elif side == 'top':
            x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE)
            y = 5
        else:  # bottom
            x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE)
            y = SCREEN_HEIGHT - ENEMY_SIZE - 5
        
        self.enemies.append(Enemy(x, y))
    
    def handle_input(self, event):
        """Maneja entrada de teclado"""
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if self.state == "paused":
                    self.state = "playing"
                elif self.state == "playing":
                    self.state = "paused"
            elif event.key == pygame.K_r and self.state in ["gameover", "won"]:
                self.__init__(self.screen)
    
    def handle_joystick(self, event):
        """Maneja entrada de joystick para R36S"""
        pass
    
    def update(self, keys, dt):
        """Actualiza lógica del juego"""
        if self.state != "playing":
            return
        
        # Actualizar tiempo
        self.time_survived += dt
        self.spawn_timer += dt
        
        # Actualizar jugador
        self.player.handle_input(keys)
        self.player.update(dt)
        
        # Actualizar enemigos
        for enemy in self.enemies:
            enemy.update(self.player, [], dt)
        
        # Actualizar items
        for item in self.items:
            item.update(dt)
        
        # Detección de colisiones: jugador con enemigos
        for enemy in self.enemies:
            if self.player.collides_with(enemy):
                self.player.take_damage(20)
        
        # Detección de colisiones: jugador con items
        for item in self.items:
            if not item.collected and self.player.collides_with(item):
                item.collected = True
                self.player.collect_item(item)
                self.items.remove(item)
        
        # Detección de colisiones: jugador con puerta
        if self.player.has_items(self.items_needed):
            # Desbloquear puterta
            if self.doors[0].locked:
                self.doors[0].unlock()
            
            # Escape
            if self.player.collides_with(self.doors[0]):
                self.state = "won"
                self.win_time = self.time_survived
        
        # Game Over
        if not self.player.alive:
            self.state = "gameover"
        
        # Spawn additional enemies si hay espacio
        if len(self.enemies) < self.max_enemies and self.spawn_timer > ENEMY_SPAWN_COOLDOWN:
            self.spawn_enemy()
            self.spawn_timer = 0
    
    def draw(self):
        """Dibuja el juego"""
        self.screen.fill(COLOR_DARK_GRAY)
        
        # Dibujar piso
        pygame.draw.rect(self.screen, COLOR_FLOOR, 
                        pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
        
        # Dibujar fronteras
        pygame.draw.rect(self.screen, COLOR_WALL, 
                        pygame.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT), 2)
        
        # Dibujar puertas
        for door in self.doors:
            door.draw(self.screen)
        
        # Dibujar items
        for item in self.items:
            item.draw(self.screen)
        
        # Dibujar jugador
        self.player.draw(self.screen)
        
        # Dibujar enemigos
        for enemy in self.enemies:
            enemy.draw(self.screen)
        
        # Dibujar HUD
        self.draw_hud()
        
        # Dibujar estado
        if self.state == "paused":
            self.draw_pause_screen()
        elif self.state == "gameover":
            self.draw_gameover_screen()
        elif self.state == "won":
            self.draw_win_screen()
        
        pygame.display.flip()
    
    def draw_hud(self):
        """Dibuja interfaz de usuario"""
        # Salud
        health_text = self.font_small.render(f"HP: {self.player.health}", True, COLOR_WHITE)
        self.screen.blit(health_text, (5, 5))
        
        # Items recogidos
        items_text = self.font_small.render(
            f"Items: {len(self.player.inventory)}/{self.items_needed}", 
            True, COLOR_WHITE
        )
        self.screen.blit(items_text, (5, 15))
        
        # Tiempo
        time_text = self.font_small.render(
            f"Tiempo: {int(self.time_survived)}s", 
            True, COLOR_WHITE
        )
        self.screen.blit(time_text, (SCREEN_WIDTH - 80, 5))
        
        # Enemigos
        enemies_text = self.font_small.render(f"Enemigos: {len(self.enemies)}", True, COLOR_RED)
        self.screen.blit(enemies_text, (SCREEN_WIDTH - 80, 15))
        
        # Instrucciones si necesita items
        if not self.doors[0].locked:
            door_text = self.font_small.render("PUERTA ABIERTA! ->", True, COLOR_GREEN)
            self.screen.blit(door_text, (SCREEN_WIDTH // 2 - 60, 5))
    
    def draw_pause_screen(self):
        """Dibuja pantalla de pausa"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))
        
        pause_text = self.font_large.render("PAUSADO", True, COLOR_WHITE)
        continue_text = self.font_small.render("Presiona SPACE para continuar", True, COLOR_WHITE)
        
        self.screen.blit(pause_text, (SCREEN_WIDTH // 2 - 30, SCREEN_HEIGHT // 2 - 20))
        self.screen.blit(continue_text, (SCREEN_WIDTH // 2 - 70, SCREEN_HEIGHT // 2 + 10))
    
    def draw_gameover_screen(self):
        """Dibuja pantalla de Game Over"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font_large.render("ATRAPADO", True, COLOR_RED)
        time_text = self.font_small.render(f"Duraste: {int(self.time_survived)}s", True, COLOR_WHITE)
        restart_text = self.font_small.render("Presiona R para reintentar", True, COLOR_WHITE)
        
        self.screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 40, SCREEN_HEIGHT // 2 - 30))
        self.screen.blit(time_text, (SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT // 2 - 5))
        self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - 70, SCREEN_HEIGHT // 2 + 20))
    
    def draw_win_screen(self):
        """Dibuja pantalla de victoria"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill(COLOR_BLACK)
        self.screen.blit(overlay, (0, 0))
        
        win_text = self.font_large.render("ESCAPASTE!", True, COLOR_GREEN)
        time_text = self.font_small.render(f"Tiempo: {int(self.time_survived)}s", True, COLOR_WHITE)
        restart_text = self.font_small.render("Presiona R para jugar de nuevo", True, COLOR_WHITE)
        
        self.screen.blit(win_text, (SCREEN_WIDTH // 2 - 40, SCREEN_HEIGHT // 2 - 30))
        self.screen.blit(time_text, (SCREEN_WIDTH // 2 - 50, SCREEN_HEIGHT // 2 - 5))
        self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - 75, SCREEN_HEIGHT // 2 + 20))
