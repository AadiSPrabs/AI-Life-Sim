import pygame
import random
import config

class Creature:
    def __init__(self, x, y):
        # Position and appearance
        self.rect = pygame.Rect(x, y, config.CREATURE_SIZE, config.CREATURE_SIZE)
        self.color = config.COLOR_CREATURE
        
        # Internal Drives (0-100, start at 50)
        self.hunger = 50.0
        self.energy = 50.0
        self.boredom = 50.0
        
        # Last action taken and its reward (for learning)
        self.last_action = None
        self.last_reward = 0.0
        
        # Movement
        self.target_pos = None
        self.direction = (1, 0) # Default facing right

    def discretize_drive(self, value):
        # Low (0-39), Medium (40-60), High (61-100)
        if value < config.DRIVE_THRESHOLD_LOW:
            return 0 # Low
        elif value < config.DRIVE_THRESHOLD_HIGH:
            return 1 # Medium
        else:
            return 2 # High

    def get_state(self):
        # State: (Hunger_level, Energy_level, Boredom_level)
        return (
            self.discretize_drive(self.hunger),
            self.discretize_drive(self.energy),
            self.discretize_drive(self.boredom)
        )

    def get_state_string(self):
        labels = ["Low", "Med", "High"]
        state = self.get_state()
        return f"H:{labels[state[0]]} E:{labels[state[1]]} B:{labels[state[2]]}"

    def update_drives(self, dt, current_action):
        # Phase 2: Drive system coupling rules
        
        # 1. Base rates
        hunger_inc = config.HUNGER_RATE * dt
        energy_dec = config.ENERGY_DECAY_RATE * dt
        boredom_inc = config.BOREDOM_RATE * dt
        
        # 2. Coupling rules
        # High Boredom (>70) -> Hunger rises +20% faster
        if self.boredom > 70:
            hunger_inc *= 1.2
            
        # Low Energy (<20) -> Boredom rises +50% faster
        if self.energy < 20:
            boredom_inc *= 1.5
            
        # Apply base changes
        self.hunger += hunger_inc
        self.energy -= energy_dec
        self.boredom += boredom_inc
        
        # 3. Action specific changes
        if current_action == "SLEEP":
            # High Hunger (>80) -> Energy recovery from sleep slowed by 30%
            recovery = config.SLEEP_RECOVERY * dt
            if self.hunger > 80:
                recovery *= 0.7
            self.energy += recovery
            self.energy = min(self.energy, config.MAX_DRIVE)
        elif current_action == "EAT":
            # Eating is handled via collision, but we could add energy cost here
            self.energy -= config.EAT_ENERGY_COST * dt
        elif current_action == "PLAY":
            self.boredom -= config.PLAY_BOREDOM_REDUCTION * dt
            self.energy -= config.PLAY_ENERGY_COST * dt
        elif current_action == "WANDER":
            self.energy -= config.WANDER_ENERGY_COST * dt
            
        # Clamp drives
        self.hunger = max(min(self.hunger, config.MAX_DRIVE), config.MIN_DRIVE)
        self.energy = max(min(self.energy, config.MAX_DRIVE), config.MIN_DRIVE)
        self.boredom = max(min(self.boredom, config.MAX_DRIVE), config.MIN_DRIVE)

    def move_towards(self, target_pos, dt):
        if target_pos:
            tx, ty = target_pos
            cx, cy = self.rect.center
            
            dx = tx - cx
            dy = ty - cy
            dist = (dx**2 + dy**2)**0.5
            
            if dist > 5:
                # Update direction for drawing eyes
                self.direction = (dx / dist, dy / dist)
                
                # Move
                move_dist = config.CREATURE_SPEED * dt
                self.rect.x += self.direction[0] * move_dist
                self.rect.y += self.direction[1] * move_dist
                return False # Still moving
            else:
                return True # Reached target
        return True

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
        
        # Draw eyes based on direction
        eye_radius = 3
        eye_color = config.COLOR_BLACK
        
        # Calculate eye positions relative to center and direction
        cx, cy = self.rect.center
        offset_mag = config.CREATURE_SIZE // 3
        
        # Base forward position
        fx = cx + self.direction[0] * offset_mag
        fy = cy + self.direction[1] * offset_mag
        
        # Calculate normal vector for eye separation
        nx = -self.direction[1]
        ny = self.direction[0]
        sep = config.CREATURE_SIZE // 4
        
        eye1_pos = (int(fx + nx * sep), int(fy + ny * sep))
        eye2_pos = (int(fx - nx * sep), int(fy - ny * sep))
        
        pygame.draw.circle(screen, eye_color, eye1_pos, eye_radius)
        pygame.draw.circle(screen, eye_color, eye2_pos, eye_radius)
