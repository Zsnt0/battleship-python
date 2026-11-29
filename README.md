# Battleship (Python, terminal)

A two-board Battleship game in the terminal: you against the computer.

> Course project · EE202 · King Abdulaziz University · Fall 2024

## Features

- 10×10 boards with five ships: Aircraft Carrier (5), Battleship (4), Submarine (3), Destroyer (3) and Patrol Boat (2).
- Place your ships manually (e.g. `A1h`) or randomly. Bad input is rejected and you are asked again.
- **Hunt-and-target AI:** the computer fires randomly until it hits, then targets the neighbouring cells until the ship sinks.
- The game announces "sunk" for each ship and stops when one fleet is destroyed.

## Run

```bash
python battleship.py
```

Python 3, standard library only.

## Files

| File | What it is |
|---|---|
| `battleship.py` | Current version: bug fixes plus the hunt-and-target AI |
| `battleship_original.py` | The original course submission, kept for comparison |
