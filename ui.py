import pygame
import config

class FloatingText:
    def __init__(self, x, y, text, color, font):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.font = font
        self.lifetime = config.FLOAT_TEXT_LIFETIME
        self.surface = self.font.render(self.text, True, self.color)
        
    def update(self, dt):
        self.lifetime -= dt
        self.y -= config.FLOAT_TEXT_SPEED * dt
        
    def draw(self, screen):
        if self.lifetime > 0:
            # Fade out effect
            alpha = int((self.lifetime / config.FLOAT_TEXT_LIFETIME) * 255)
            self.surface.set_alpha(alpha)
            screen.blit(self.surface, (int(self.x), int(self.y)))

class UI:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 18)
        self.large_font = pygame.font.SysFont("Arial", 24, bold=True)
        self.floating_texts = []

    def add_floating_text(self, x, y, text, color):
        self.floating_texts.append(FloatingText(x, y, text, color, self.large_font))

    def update(self, dt):
        for ft in self.floating_texts[:]:
            ft.update(dt)
            if ft.lifetime <= 0:
                self.floating_texts.remove(ft)

    def draw_bar(self, x, y, label, value, color):
        # Draw label
        text = self.font.render(f"{label}: {int(value)}", True, config.COLOR_BLACK)
        self.screen.blit(text, (x, y))
        
        # Draw bar background
        bar_width = 150
        bar_height = 15
        pygame.draw.rect(self.screen, (200, 200, 200), (x, y + 25, bar_width, bar_height))
        
        # Draw bar fill
        fill_width = int((value / config.MAX_DRIVE) * bar_width)
        pygame.draw.rect(self.screen, color, (x, y + 25, fill_width, bar_height))

    def draw_status(self, creature, last_action_name, last_reward):
        # Draw drive bars
        self.draw_bar(20, 20, "Hunger", creature.hunger, config.COLOR_RED)
        self.draw_bar(20, 70, "Energy", creature.energy, config.COLOR_BLUE)
        self.draw_bar(20, 120, "Boredom", creature.boredom, config.COLOR_YELLOW)
        
        # Draw discretised brain state
        state_text = self.font.render(f"Brain State: {creature.get_state_string()}", True, config.COLOR_BLACK)
        self.screen.blit(state_text, (20, 160))
        
        # Draw last action
        action_text = self.font.render(f"Last Action: {last_action_name}", True, config.COLOR_BLACK)
        self.screen.blit(action_text, (20, 185))
        
        # Draw reward
        reward_text = self.font.render(f"Last Reward: {last_reward:.2f}", True, config.COLOR_BLACK)
        self.screen.blit(reward_text, (20, 210))
        
        # Draw instructions
        instr_p = self.font.render("Praise (P): +10 Reward", True, config.COLOR_GREEN)
        instr_s = self.font.render("Scold (S): -10 Reward", True, config.COLOR_RED)
        self.screen.blit(instr_p, (config.SCREEN_WIDTH - 200, 20))
        self.screen.blit(instr_s, (config.SCREEN_WIDTH - 200, 45))
        
        # Draw floating texts
        for ft in self.floating_texts:
            ft.draw(self.screen)
