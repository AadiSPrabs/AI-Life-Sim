import pygame
import random
import json
import os
import config
from creature import Creature
from brain import Brain
from world import World
from ui import UI
from input_handler import InputHandler

def main():
    # README Reference: Phase 1 - Skeleton & Window
    # Set up Pygame window (800x600, caption "Albia Reborn").
    pygame.init()
    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    pygame.display.set_caption("Albia Reborn - AI Life Simulation")
    clock = pygame.time.Clock()

    # README Reference: Phase 3 & 4 - Components
    world = World()
    creature = Creature(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2)
    actions = ["EAT", "SLEEP", "PLAY", "WANDER"]
    brain = Brain(actions)
    ui = UI(screen)
    input_handler = InputHandler()

    # README Reference: Phase 6 - Persistence
    # Save/Load of Q-table and drives (JSON + .npy)
    save_path = "save.json"
    generation = 1
    if os.path.exists(save_path):
        try:
            with open(save_path, "r") as f:
                data = json.load(f)
                creature.hunger = data.get("hunger", 50.0)
                creature.energy = data.get("energy", 50.0)
                creature.boredom = data.get("boredom", 50.0)
                generation = data.get("generation", 1) + 1
        except:
            pass

    current_action_idx = 3 # Start with WANDER
    action_timer = 0
    ACTION_DURATION = 3.0 # Decision frequency (3 seconds for more deliberate actions)
    
    # State tracking for RL
    last_state = creature.get_state()
    start_drives = (creature.hunger, creature.energy, creature.boredom)
    accumulated_interaction_reward = 0.0

    # README Reference: Phase 1 - Main game loop
    running = True
    while running:
        dt = clock.tick(config.FPS) / 1000.0 # Delta time in seconds
        
        # README Reference: Phase 5 - Player Interaction
        # Implement key handlers: P sends +10 reward, S sends -10
        if not input_handler.handle_events():
            running = False
            
        # README Reference: Phase 3 - World Update
        world.update(dt)
        ui.update(dt)
        
        # README Reference: Phase 2 - Drive coupling & Force Action
        # Extreme deviations (e.g. Hunger >= 95) trigger a forced behaviour
        forced = False
        if creature.hunger > 95:
            current_action_idx = 0 # Forced EAT
            forced = True
        elif creature.energy < 5:
            current_action_idx = 1 # Forced SLEEP
            forced = True

        # Action name for execution
        current_action_name = actions[current_action_idx]
        
        # README Reference: Phase 2 - Update drives
        creature.update_drives(dt, current_action_name)
        
        # Accumulate interaction rewards over the 3 second period
        interaction_reward = input_handler.get_interaction_reward()
        accumulated_interaction_reward += interaction_reward
        
        # Spawn floating text if interacted
        if input_handler.praise_pressed:
            ui.add_floating_text(creature.rect.centerx, creature.rect.top - 20, "+10 Good!", config.COLOR_GREEN)
        elif input_handler.scold_pressed:
            ui.add_floating_text(creature.rect.centerx, creature.rect.top - 20, "-10 Bad!", config.COLOR_RED)

        # README Reference: Phase 4 - Brain decision loop
        # Each tick, brain selects action, creature executes it.
        action_timer += dt
        if action_timer >= ACTION_DURATION and not forced:
            action_timer = 0
            
            # 1. New state after the previous action's duration
            current_state = creature.get_state()
            end_drives = (creature.hunger, creature.energy, creature.boredom)
            
            # 2. Reward = internal drive-based reward + player-given reward
            internal_reward = brain.calculate_internal_reward(start_drives, end_drives)
            total_reward = internal_reward + accumulated_interaction_reward
            creature.last_reward = total_reward
            
            # 3. README Reference: Phase 4 - Learning Rule
            # Update the Q-table ONCE for the completed action
            brain.update_q_table(last_state, current_action_idx, total_reward, current_state)
            
            # 4. Choose NEXT action using epsilon-greedy
            current_action_idx = brain.choose_action(current_state)
            creature.last_action = actions[current_action_idx]
            
            # 5. Reset RL tracking for the new action
            last_state = current_state
            start_drives = end_drives
            accumulated_interaction_reward = 0.0

        # README Reference: Phase 4 - Action Execution Logic
        if current_action_name == "EAT":
            target_food = world.get_nearest_food(creature.rect.center)
            if target_food:
                if creature.move_towards(target_food.rect.center, dt):
                    # Phase 3: Food can be consumed when creature overlaps it
                    target_food.active = False
                    creature.hunger -= config.EAT_RECOVERY
                    creature.hunger = max(creature.hunger, 0)
            else:
                # Fallback to wander if no food available
                current_action_name = "WANDER" 
        
        if current_action_name == "SLEEP":
            # Phase 3: Bed triggers sleeping action when creature is on it
            creature.move_towards(world.bed.rect.center, dt)
            
        elif current_action_name == "PLAY":
            # Demo Polish: Move towards Toy
            creature.move_towards(world.toy.rect.center, dt)
            
        elif current_action_name == "WANDER":
            # Phase 4: Wander (random movement)
            if creature.target_pos is None or creature.move_towards(creature.target_pos, dt):
                creature.target_pos = (random.randint(50, 750), random.randint(50, 550))

        # README Reference: Phase 5 - UI Display
        # Draw simple HUD: three bars (Hunger, Energy, Boredom)
        screen.fill(config.COLOR_WHITE)
        world.draw(screen)
        creature.draw(screen)
        ui.draw_status(creature, current_action_name, creature.last_reward)
        
        pygame.display.flip()

    # README Reference: Phase 6 - Persistence on Exit
    brain.save_q_table()
    save_data = {
        "hunger": creature.hunger,
        "energy": creature.energy,
        "boredom": creature.boredom,
        "generation": generation
    }
    with open(save_path, "w") as f:
        json.dump(save_data, f)
    
    pygame.quit()

if __name__ == "__main__":
    main()
