# Frontier: Seamfall

A small tactics game set in a sister world to Frontier. Two fights are playable, with a camp between them.

## Play
You need Python 3.10 or newer. On Windows, double-click `play.bat`. Anywhere else:

    pip install -r requirements.txt
    python main.py

## Controls
| | |
|---|---|
| Walk | Click a blue tile |
| Use a skill | Click it or press 1 to 6, then click a target |
| See where an enemy can hit | Put the mouse on them |
| Flat map with every height on it | T (you can give orders from it) |
| Speed things up | Hold F |
| Look around | Mouse wheel, or the arrow keys |
| Character sheet | C, or click a card |
| Full screen | F11 |
| Go back, or open the menu | Right-click or Esc |
| Take back a move | U |
| Go back a turn, up to 10 times | B |
| End the turn | E or Space, then an arrow key for the way to face |

## Skills
Every skill lists its range, potency, damage and cooldown. Potency 100 is a normal attack, so potency 150 hits half again as hard.

## Between fights
- Spin the ring at camp to change class (left and right, the mouse wheel, or click somebody). The stats show what would change.
- There are eight classes so far, with six skills and a passive each. Fighting levels up your class, and that unlocks its skills.
- You keep every skill you learn, whatever class you are. You can bring six.
- The game saves by itself after a fight and whenever you change something at camp.

## What matters
- Hits from the side do 20% more, and hits from behind do 50% more.
- Each level of height is worth 15%, up to two levels.
- Falling hurts, so mind who's standing near a ledge. That goes for you too.
- Do less and your next turn comes sooner. The turn order shows you where.
- There are no dice. The number you see before you hit is the number you get.

## For whoever's building it
- `seamfall/skills.py` has the classes and skills, `party.py` levels and who knows what, `camp.py` the ring, and `save.py` the save.
- `seamfall/rules.py` has the rules, `ai.py` the enemies, `scenario.py` the map and people, `screen.py` the map, and `hud.py` the frames and menus.
- The font is Lora, under the Open Font License (`assets/fonts/Lora-OFL.txt`).
- `python -m pytest` runs the tests (install pytest first). `python tools/sim.py` plays each fight 200 times and counts who wins.
- `python tools/screenshots.py` plays a fight through the real screen and saves pictures in `shots/`.
- `tools/slice_sheet.py` cuts up a four-way sprite sheet.
- Sprites: `assets/sprites/<who>/<down, left, right or up>.png`. An outfit goes in `assets/sprites/<who>/<job>/`. Anything missing falls back to `down.png`.

The story and class plans are in `docs/design.md`, with spoilers.
