import pygame
import sys
import config

class InputHandler:
    def __init__(self):
        self.praise_pressed = False
        self.scold_pressed = False

    def handle_events(self):
        self.praise_pressed = False
        self.scold_pressed = False
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    self.praise_pressed = True
                elif event.key == pygame.K_s:
                    self.scold_pressed = True
        return True

    def get_interaction_reward(self):
        reward = 0.0
        if self.praise_pressed:
            reward += config.PRAISE_REWARD
        if self.scold_pressed:
            reward += config.SCOLD_REWARD
        return reward
