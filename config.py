import numpy as np

# Window settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Drive Settings
MAX_DRIVE = 100.0
MIN_DRIVE = 0.0
DRIVE_SETPOINT = 50.0

# Base decay/increase rates (per second) - Slowed down
HUNGER_RATE = 0.5
ENERGY_DECAY_RATE = 0.3
BOREDOM_RATE = 0.4

# Action costs/benefits (per second or per event)
EAT_RECOVERY = 30.0
SLEEP_RECOVERY = 4.0
PLAY_BOREDOM_REDUCTION = 8.0

# Energy costs for actions (per second)
WANDER_ENERGY_COST = 0.5
PLAY_ENERGY_COST = 0.4
EAT_ENERGY_COST = 0.2
SLEEP_ENERGY_COST = 0.0 # Energy increases during sleep

# Learning Parameters
LEARNING_RATE = 0.1
DISCOUNT_FACTOR = 0.9
EPSILON = 0.1 # Exploration rate

# Player Rewards
PRAISE_REWARD = 10.0
SCOLD_REWARD = -10.0

# State Discretisation Thresholds
# Low: 0-39, Medium: 40-60, High: 61-100
DRIVE_THRESHOLD_LOW = 40.0
DRIVE_THRESHOLD_HIGH = 61.0

# World Objects
BED_POS = (600, 400)
BED_SIZE = (150, 100)
FOOD_RESPAWN_TIME = 10.0 # seconds
FOOD_SIZE = 20
TOY_POS = (100, 300)
TOY_SIZE = 40

# Floating Text Settings
FLOAT_TEXT_LIFETIME = 1.5 # seconds
FLOAT_TEXT_SPEED = 30.0 # pixels per second upwards

# Creature Settings
CREATURE_SIZE = 30
CREATURE_SPEED = 80.0 # pixels per second - Slowed down

# Colors
COLOR_WHITE = (255, 255, 255)
COLOR_BLACK = (0, 0, 0)
COLOR_RED = (200, 0, 0)
COLOR_GREEN = (0, 200, 0)
COLOR_BLUE = (0, 0, 200)
COLOR_YELLOW = (200, 200, 0)
COLOR_BROWN = (139, 69, 19)
COLOR_TOY = (0, 191, 255) # Deep Sky Blue
COLOR_CREATURE = (255, 105, 180) # Hot Pink
