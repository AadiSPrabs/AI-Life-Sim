import numpy as np
import random
import os
import config

class Brain:
    def __init__(self, actions):
        self.actions = actions # ["EAT", "SLEEP", "PLAY", "WANDER"]
        self.num_actions = len(actions)
        self.num_states = 3 * 3 * 3 # 27 states
        
        self.q_table_path = "brain_qtable.npy"
        self.load_q_table()

    def load_q_table(self):
        if os.path.exists(self.q_table_path):
            self.q_table = np.load(self.q_table_path)
        else:
            # Initialize with small random values to encourage early exploration
            self.q_table = np.zeros((self.num_states, self.num_actions))

    def save_q_table(self):
        np.save(self.q_table_path, self.q_table)

    def state_to_index(self, state_tuple):
        # state_tuple: (hunger_level, energy_level, boredom_level)
        # levels are 0, 1, or 2
        h, e, b = state_tuple
        return h * 9 + e * 3 + b

    def choose_action(self, state_tuple):
        state_idx = self.state_to_index(state_tuple)
        
        if random.random() < config.EPSILON:
            return random.choice(range(self.num_actions))
        else:
            return np.argmax(self.q_table[state_idx])

    def update_q_table(self, state, action_idx, reward, next_state):
        s = self.state_to_index(state)
        s_prime = self.state_to_index(next_state)
        a = action_idx
        
        # Q-learning update rule:
        # Q(s,a) <- Q(s,a) + alpha * [r + gamma * max Q(s',a') - Q(s,a)]
        best_next_a = np.max(self.q_table[s_prime])
        td_target = reward + config.DISCOUNT_FACTOR * best_next_a
        td_error = td_target - self.q_table[s, a]
        self.q_table[s, a] += config.LEARNING_RATE * td_error

    def calculate_internal_reward(self, old_drives, new_drives):
        # Reward is proportional to how much a drive moves closer to 50
        # drives: (hunger, energy, boredom)
        reward = 0.0
        
        for old, new in zip(old_drives, new_drives):
            old_dist = abs(old - 50.0)
            new_dist = abs(new - 50.0)
            
            # If we got closer to 50, reward is positive
            improvement = old_dist - new_dist
            reward += improvement * 0.5 # Scale reward
            
            # Penalty for extreme values
            if new >= 90 or new <= 10:
                reward -= 5.0
                
        return reward
