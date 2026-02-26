# Langton's Ants Simulation

A Python simulation of **Langton's Ants** extended to two ants with pheromone mechanics — self/cross-pheromone recognition and linear decay — built using OpenCV.

## Structure
```
├── .gitignore
├── README.md
├── Problem_Statement.pdf
├── requirements.txt
└── src/
    └── langtons_ants.py
```

## Rules

- **White square:** Turn 90° clockwise, flip color, release pheromone, move forward
- **Black square:** Turn 90° counter-clockwise, flip color, release pheromone, move forward
- **Self-pheromone:** 80% chance to go straight instead of turning
- **Cross-pheromone:** 20% chance to go straight (reversed probabilities)
- **Decay:** Pheromone influence fades to zero over 5 steps
- Grid wraps around (toroidal)

## Setup & Run
```bash
pip install -r requirements.txt
python src/langtons_ants.py
```

## Controls

| Input | Action |
|---|---|
| `Spacebar` | Pause / Resume |
| `[X]` button | Quit |

## Configuration

In `src/langtons_ants.py`:

| Variable | Default | Description |
|---|---|---|
| `DELAY` | `1` | ms between steps |
| `ONE_GRID` | `7` | Pixel size per cell (must be **odd**) |

> Decrease `ONE_GRID` to `5` if the window exceeds your screen size.

## Dependencies
```
opencv-python
numpy
```