import pygame
import math
from profiles import *

class Entity:
    """Clase base para todas las entidades"""
    def __init__(self, x, y, size, color):
        self.x = x
        self.y = y
        self.size = size
        self.color = color
        self.rect = pygame.Rect(x, y, size, size)
    
    def draw(self, surface):
        pygame.draw.rect(surface, self.color, self.rect)
    
    def update_rect(self):
        self.rect.x = self.x
        self.rect.y = self.y


class Player(Entity):
    """Jugador controlable"""
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_SIZE, PLAYER_COLOR)
        self.vx = 0
        self.vy = 0
        self.inventory = []
        self.health = 100
        self.alive = True
    
    def handle_input(self, keys):
        """Procesa entrada del teclado"""
        self.vx = 0
        self.vy = 0
        
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.vy = -PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.vy = PLAYER_SPEED
    
    def update(self, dt):
        """Actualiza posición del jugador"""
        if not self.alive:
            return
        
        self.x += self.vx * dt
        self.y += self.vy * dt
        
        # Mantener dentro de los límites
        self.x = max(0, min(SCREEN_WIDTH - self.size, self.x))
        self.y = max(0, min(SCREEN_HEIGHT - self.size, self.y))
        
        self.update_rect()
    
    def collides_with(self, other):
        """Detecta colisión con otra entidad"""
        return self.rect.colliderect(other.rect)
    
    def take_damage(self, damage):
        """Reduce la salud del jugador"""
        self.health -= damage
        if self.health <= 0:
            self.alive = False
    
    def collect_item(self, item):
        """Recoge un objeto"""
        self.inventory.append(item.item_type)
    
    def has_items(self, required_count):
        """Verifica si tiene suficientes objetos"""
        return len(self.inventory) >= required_count


class Enemy(Entity):
    """Enemigo que persigue al jugador"""
    def __init__(self, x, y):
        super().__init__(x, y, ENEMY_SIZE, ENEMY_COLOR)
        self.target = None
        self.chase_timer = 0
    
    def update(self, player, walls, dt):
        """Actualiza la IA del enemigo"""
        if not player.alive:
            return
        
        # Calcular distancia al jugador
        dx = player.x - self.x
        dy = player.y - self.y
        distance = math.sqrt(dx*dx + dy*dy)
        
        # Si está en rango de visión, perseguir
        if distance < ENEMY_VISION_RANGE:
            if distance > 0:
                # Normalizar y aplicar velocidad
                dx /= distance
                dy /= distance
                self.x += dx * ENEMY_SPEED * dt
                self.y += dy * ENEMY_SPEED * dt
        else:
            # Movimiento aleatorio cuando no ve al jugador
            import random
            if random.random() < 0.02:
                angle = random.uniform(0, 2 * math.pi)
                self.x += math.cos(angle) * ENEMY_SPEED * dt
                self.y += math.sin(angle) * ENEMY_SPEED * dt
        
        # Mantener dentro de los límites
        self.x = max(0, min(SCREEN_WIDTH - self.size, self.x))
        self.y = max(0, min(SCREEN_HEIGHT - self.size, self.y))
        
        self.update_rect()
    
    def draw(self, surface):
        """Dibuja enemigo con ojos"""
        pygame.draw.rect(surface, self.color, self.rect)
        # Ojos
        eye_size = 1
        pygame.draw.circle(surface, (255, 255, 255), 
                          (int(self.x + 2), int(self.y + 2)), eye_size)
        pygame.draw.circle(surface, (255, 255, 255), 
                          (int(self.x + 6), int(self.y + 2)), eye_size)


class Item(Entity):
    """Objeto que se puede recoger"""
    def __init__(self, x, y, item_type):
        self.item_type = item_type
        color = ITEM_COLORS.get(item_type, COLOR_GREEN)
        super().__init__(x, y, ITEM_SIZE, color)
        self.collected = False
    
    def update(self, dt):
        """Actualiza posición (puede flotar o parpadear)"""
        # Efecto de flotación simple
        self.y += math.sin(pygame.time.get_ticks() / 500) * 0.2
        self.update_rect()


class Door(Entity):
    """Puerta de escape"""
    def __init__(self, x, y):
        super().__init__(x, y, 15, COLOR_GREEN)
        self.locked = True
    
    def unlock(self):
        self.locked = False
        self.color = (0, 255, 0)
    
    def draw(self, surface):
        """Dibuja puerta con indicador de estado"""
        pygame.draw.rect(surface, self.color, self.rect)
        if self.locked:
            pygame.draw.line(surface, COLOR_RED, 
                            (self.x, self.y), 
                            (self.x + self.size, self.y + self.size), 2)
