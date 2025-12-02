# Chrome Dinosaur AI - NEAT 🦖

A Python implementation of the Chrome Dinosaur Game with an AI that learns to play using the NEAT (NeuroEvolution of Augmenting Topologies) algorithm.

## Features 🌟

*   **NEAT Algorithm**: Uses genetic algorithms to evolve neural networks.
*   **Modular Architecture**: Clean, organized code structure.
*   **Interactive Menu**: Choose between training the AI or playing manually.
*   **Dynamic Population**: Adjust the number of dinosaurs during training.
*   **Checkpointing**: Saves progress automatically and resumes from the latest checkpoint.
*   **Visualization**: Real-time view of the best dinosaur's neural network.
*   **Manual Mode**: Play the game yourself to test the physics.

## Project Structure 📂

```
Project Root/
├── modules/                # Game components and logic
│   ├── dino.py            # Dinosaur class
│   ├── obstacle.py        # Cactus and Bird classes
│   ├── ground.py          # Ground scrolling logic
│   ├── game_ai.py         # NEAT training loop
│   ├── game_manual.py     # Manual play loop
│   ├── menu.py            # Main menu system
│   ├── visualization.py   # Neural network drawing
│   ├── utils.py           # Helper functions
│   └── settings.py        # Constants and config
├── main.py                 # Entry point
├── config-feedforward.txt  # NEAT configuration
├── requirements.txt        # Dependencies
└── README.md              # This file
```

## Installation 🛠️

1.  **Clone the repository** (or download the files).
2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Mac/Linux
    source .venv/bin/activate
    ```
3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Usage 🚀

Run the game using Python:

```bash
python main.py
```

### Menu Options:
1.  **Train AI**: Starts the NEAT algorithm. You can enter a population size (default: 50).
2.  **Play Manually**: Control the dinosaur with arrow keys (Up/Space to jump, Down to duck).

## Controls (Manual Mode) 🎮

*   **Jump**: Spacebar or Up Arrow
*   **Duck**: Down Arrow
*   **Restart**: 'R' key (on Game Over)
*   **Menu**: 'M' key (on Game Over)

## AI Configuration 🧠

The AI behavior is controlled by `config-feedforward.txt`. Key parameters include:
*   `pop_size`: Number of dinosaurs per generation.
*   `compatibility_threshold`: Controls species diversity.
*   `mutation_rates`: How fast the AI evolves.

## Credits 👨‍💻

Developed by [Your Name] using `pygame` and `neat-python`.
