# Frontier: Seamfall

A small tactics game set in a sister world to Frontier. There's one small region to play through so far: a world map, a town, story fights and random ones.

## Play
You need Python 3.10 or newer. On Windows, double-click `play.bat`. Anywhere else:

    pip install -r requirements.txt
    python main.py

## Controls
| | |
|---|---|
| Walk | Click a blue tile |
| Use a skill | Click it or press its number, then click a target |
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

## Getting about
- Click a place on the world map to walk there. New places open as you win fights and talk to people.
- Enemies can turn up on roads you've cleared. You can also look for a random fight anywhere you've already won one.
- Weather changes some fights. It says what it does under the fight's name.

## Between fights
- Spin the ring at camp to change class (left and right, the mouse wheel, or click somebody). The stats show what would change.
- From Chapter 1 you can hire people in town, up to a squad of six, and dismiss them at camp.
- There are 16 classes so far. Starters have ten skills each, and the intermediate ones have eight and a mechanic of their own. An intermediate class opens when the two classes next to it are both at level 8.
- People go up to level 99, and classes up to level 20, where you learn the last skill.
- You keep every skill you learn, whatever class you are. You can bring six.
- The game saves by itself after a fight and whenever you change something at camp.

## What matters
- Hits from the side do 20% more, and hits from behind do 50% more.
- Each level of height is worth 15%, up to two levels.
- Falling hurts, so mind who's standing near a ledge. That goes for you too.
- Do less and your next turn comes sooner. The turn order shows you where.
- There are no dice. The number you see before you hit is the number you get.

## Monsters
- Put on a Hunter's Whistle (the shop sells them from Chapter 1) and use Tame on a beast that's below 40% health. It changes sides there and then, and it's yours to keep if you win.
- Beastmasters can tame without a whistle. Undead don't listen to one, but a Necromancer can bind them.
- Monsters keep the class they were born with. They learn six skills as they level, and they wear accessories.
- Your squad is six at most, and twelve more can wait at camp. Everybody waiting gets a little experience after each win.
- The world map says which monsters live where. New ones turn up as you level.

## Gear
- Buy weapons, armor and accessories in town, and put them on at camp. Everything says who can use it.
- Your basic attack uses your weapon's range. A spear reaches 2 tiles, and a bow reaches 2 to 5.
- Some skills only work with certain weapons. Some weapons teach a skill while you hold them.

## The look
The pixel art and the lighting can each be turned off in Settings. Turning off the lighting helps on a slow computer.

## For whoever's building it
- `seamfall/beasts.py` has the monsters. `FOES` and `group` in `lowbridge.py` have the everyday enemies and who turns up together.
- `seamfall/gear.py` has the items, and `effects.py` has the attack animations.
- `seamfall/skills.py` has the classes and skills, `party.py` levels and who knows what, `camp.py` the ring, and `save.py` the save.
- `seamfall/lowbridge.py` has the places, the story fights, what people say and the random maps. `world.py` draws the world map and the town, and `diorama.py` builds the pictures behind them. `light.py` is the glow and soft edges. `tools/paint_map.py` paints the world map.
- `seamfall/rules.py` has the rules, `ai.py` the enemies, `scenario.py` the map and people, `screen.py` the map, and `hud.py` the frames and menus.
- The font is Lora, under the Open Font License (`assets/fonts/Lora-OFL.txt`).
- `python -m pytest` runs the tests (install pytest first). `python tools/sim.py` plays each fight 200 times and counts who wins. `python tools/journey.py` plays the whole story in order, levelling up on the way.
- `python tools/screenshots.py` plays a fight through the real screen and saves pictures in `shots/`.
- `tools/slice_sheet.py` cuts up a four-way sprite sheet, `slice_icons.py` a sheet of item pictures, and `slice_effects.py` a sheet of battle effects.
- Battle effects: `assets/effects/<name>.png` is a strip of six frames. Anything without one is drawn in code. The names are in `effects.py`.
- A colour after a colon dyes an enemy's clothes, such as `mage_m:green`. The colours are in `art.py`.
- Sprites: `assets/sprites/<who>/<down, left, right or up>.png`. An outfit goes in `assets/sprites/<who>/<job>/`. Anything missing falls back to `down.png`.

The story and class plans are in `docs/design.md`, with spoilers.
