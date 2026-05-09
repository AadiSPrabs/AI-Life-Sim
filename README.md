# Albia Reborn - AI Life Simulation

![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Pygame-CE](https://img.shields.io/badge/pygame--ce-2.5.7-green.svg)
![NumPy](https://img.shields.io/badge/numpy-latest-blue.svg)

**Albia Reborn** is a real-time, 2D artificial life simulation inspired by classic 90s games like *Creatures*. The project features an autonomous digital entity that learns to survive and thrive in its environment using **Reinforcement Learning** (Q-learning), guided by both its internal biological homeostasis and external human feedback.

## 🧠 Core Concept

The creature isn't hardcoded to know *how* to satisfy its needs; it has to learn through trial and error. By evaluating its internal drives and receiving praise or scolding from you (the player), it builds a memory bank (Q-table) of what actions are beneficial in different physical states.

### 🧬 The Creature & Homeostasis
The creature operates on a biological drive system, with three internal drives measured from 0 to 100:
1. **Hunger:** Increases steadily over time. Decreases when eating food.
2. **Energy:** Decreases when acting or moving. Increases when sleeping.
3. **Boredom:** Increases over time. Decreases when interacting with toys.

**The Goal:** The creature's biology strives to keep all drives near the optimal "setpoint" of **50**.

**Coupling Rules:** To simulate a living organism, the drives affect each other:
- *Stress Eating:* High Boredom (>70) causes Hunger to rise 20% faster.
- *Lethargy:* Low Energy (<20) causes Boredom to rise 50% faster.
- *Restless Sleep:* High Hunger (>80) slows Energy recovery during sleep by 30%.
- *Biological Safeguard:* Extreme deviations (e.g., Hunger > 95) override the brain, forcing the creature to act immediately to survive.

### 🤖 The Brain (Q-Learning AI)
- **State Space:** The brain perceives the world by discretizing the three drives into Low (0-39), Medium (40-60), and High (61-100), creating 27 possible unique states.
- **Actions:** The creature can choose to `EAT`, `SLEEP`, `PLAY`, or `WANDER`.
- **Learning Cycle:** Every 3 seconds, the creature evaluates its state, chooses an action (using epsilon-greedy exploration), and evaluates the result. If its drives moved closer to 50, it receives an internal reward.
- **Human Interaction:** You can press **P (Praise)** for a +10 reward, or **S (Scold)** for a -10 penalty. The brain combines biological and human rewards to update its Q-table.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher (tested on 3.14).

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/AadiSPrabs/AI-Life-Sim.git
   cd AI-Life-Sim
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: The project uses `pygame-ce` for modern Python compatibility).*

### Running the Simulation
Execute the main script to start the simulation:
```bash
python main.py
```

### Controls
- **Observe:** Watch the creature wander, eat, sleep, and play.
- **Praise (P):** Press the `P` key to reward the creature's current action.
- **Scold (S):** Press the `S` key to punish the creature's current action.

*The creature's memory (`brain_qtable.npy`) and state (`save.json`) are automatically saved upon exit and reloaded when you start the simulation again.*

---

## 📂 Architecture & File Structure

The project is highly modular, making it easy to extend and modify:

- `config.py`: The central hub for all simulation constants (speeds, decay rates, colors, learning parameters).
- `main.py`: The core engine loop. Synchronizes the AI's decision cycle with the Pygame rendering cycle.
- `creature.py`: Defines the `Creature` class, handling position, drawing, and complex drive mathematics.
- `brain.py`: Implements the Q-learning algorithm, state conversion, and Q-table persistence.
- `world.py`: Manages physical environment objects (Food, Bed, Toy) and spatial queries.
- `ui.py`: Handles the HUD, real-time drive bars, and floating text feedback.
- `input_handler.py`: Captures player keystrokes and calculates interaction rewards.

---

## 🔮 Future Roadmap (Post-MVP)

- **Advanced Brain Architecture:** Replace the discrete Q-table with a continuous Deep Q-Network (DQN) using PyTorch for smoother learning.
- **Genetics & Evolution:** Serialize neural network weights as a "genome" and introduce reproduction to observe natural selection over generations (e.g., using `neat-python`).
- **Entity Component System (ECS):** Refactor the codebase to an ECS architecture for better scalability.
- **Vocabulary & Teaching:** Implement a basic NLP parser allowing players to type and teach the creature words associated with specific actions or needs.

---

*Developed with AI-assisted coding as a prototype for artificial life and reinforcement learning mechanics.*