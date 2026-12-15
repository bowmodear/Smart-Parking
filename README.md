# Smart Parking

An AI assistant for a parking lot, built for **CS313 - Artificial Intelligence**.

A batch of cars arrives (normal, disabled-driver and large cars). The system decides
**which slot each car gets** and **how it drives there**, and shows everything in an animated window.

![Smart Parking GUI](docs/demo.png)

## How it works

| Step | Technique | What it does |
|---|---|---|
| 1 | **CSP** (Constraint Satisfaction Problem) | Gives every car a valid slot: backtracking search with MRV, the degree heuristic and forward checking. |
| 2 | **A\*** search | Finds the cheapest route from the entrance to the car's slot. A road cell costs 1, a speed bump costs 3, the heuristic is the Manhattan distance. |
| 3 | **GUI** (pygame) | Animates the search (explored cells, frontier, final path) and the cars parking. |

Slot rules (change them in `ALLOWED_SLOTS` in `src/csp.py`): normal car -> `S` or `L`, disabled driver -> `R`, large car -> `L`.

## Run it

Requires Python 3.9 or newer.

```
pip install -r requirements.txt
python main.py maps/lot1.txt --gui
```

If `pip install pygame` fails (for example on Python 3.14), install `pygame-ce` instead. It is a drop-in replacement.

Three cases worth trying:

```
python main.py maps/lot1.txt --gui                              # normal: wide lot, 12 cars
python main.py maps/lot2.txt --gui                              # harder: tight lot, long detours
python main.py maps/lot2.txt --cars normal=6,disabled=3 --gui   # limit: 3 disabled drivers, only 2 disabled slots -> NO SOLUTION
```

Without `--gui` the program only prints text (it then does not need pygame).

### Options

| Option | Meaning |
|---|---|
| `maps/lot1.txt` | which map to load (default `maps/lot1.txt`) |
| `--cars normal=8,disabled=1,large=3` | the batch of cars, in arrival order |
| `--types S` | slot letters A\* looks for in the text demo (R disabled, L large) |
| `--target ROW COL` | send A\* to one specific slot |
| `--paths` | draw the A\* path on the map in the terminal |
| `--gui` | open the animated window |

### Window keys

`SPACE` pause / resume, `N` one step, `UP` / `DOWN` speed, `R` restart, `Q` quit.
Colours: blue = explored cells, orange = frontier, red line = final path, coloured border = the slot the CSP reserved for a car.

## Maps

A map is a text file. One character is one cell:

| Symbol | Meaning | Symbol | Meaning |
|---|---|---|---|
| `#` | wall | `E` | entrance (exactly one) |
| `.` | road, cost 1 | `~` | speed bump, cost 3 |
| `S` `R` `L` | normal, disabled, large slot | `s` `r` `l` | the same slot, already occupied |

## Project structure

```
main.py             command-line demo, opens the window with --gui
maps/               lot1.txt, lot2.txt
src/parking_lot.py  the lot: grid, costs, slots, allowed moves
src/search.py       A* search
src/csp.py          slot assignment (CSP)
src/gui.py          pygame window and animation controls
src/drawing.py      draws the parking lot, cars, search steps and final paths
slides/             presentation
```
