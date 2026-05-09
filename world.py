import pygame
import random
import config

class Food:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, config.FOOD_SIZE, config.FOOD_SIZE)
        self.active = True
        self.respawn_timer = 0

    def update(self, dt):
        if not self.active:
            self.respawn_timer += dt
            if self.respawn_timer >= config.FOOD_RESPAWN_TIME:
                self.active = True
                self.respawn_timer = 0

    def draw(self, screen):
        if self.active:
            pygame.draw.rect(screen, config.COLOR_GREEN, self.rect)

class Bed:
    def __init__(self, x, y, w, h):
        self.rect = pygame.Rect(x, y, w, h)

    def draw(self, screen):
        pygame.draw.rect(screen, config.COLOR_BROWN, self.rect)

class Toy:
    def __init__(self, x, y, size):
        self.rect = pygame.Rect(x, y, size, size)
        
    def draw(self, screen):
        # Draw toy as a circle for visual distinction
        pygame.draw.circle(screen, config.COLOR_TOY, self.rect.center, self.rect.width // 2)

class World:
    def __init__(self):
        self.food_items = [
            Food(100, 100),
            Food(100, 500),
            Food(400, 300)
        ]
        self.bed = Bed(config.BED_POS[0], config.BED_POS[1], config.BED_SIZE[0], config.BED_SIZE[1])
        self.toy = Toy(config.TOY_POS[0], config.TOY_POS[1], config.TOY_SIZE)

    def update(self, dt):
        for food in self.food_items:
            food.update(dt)

    def draw(self, screen):
        self.bed.draw(screen)
        self.toy.draw(screen)
        for food in self.food_items:
            food.draw(screen)

    def get_nearest_food(self, pos):
        active_food = [f for f in self.food_items if f.active]
        if not active_food:
            return None
        
        nearest = min(active_food, key=lambda f: (f.rect.centerx - pos[0])**2 + (f.rect.centery - pos[1])**2)
        return nearest
