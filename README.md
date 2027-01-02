# Frontier: Seamfall

A small tactics game set in a sister world to Frontier. You can play Chapters 1 to 5: a story that branches, five maps, 33 quests, 15 towns, two ships, hidden places to find, and random fights for as long as you like.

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
| Turn the camera | Q and R |
| Zoom | Z |
| Take back a move | U |
| Go back a turn, up to 10 times | B |
| End the turn | E or Space, then an arrow key for the way to face |

## Skills
Every skill lists its range, potency, damage and cooldown. Potency 100 is a normal attack, so potency 150 hits half again as hard.

## Getting about
- Click a place on the world map to walk there. New places open as you win fights and talk to people.
- Enemies can turn up on roads you've cleared. You can also look for a random fight anywhere you've already won one.
- Weather changes some fights. It says what it does under the fight's name.

## Before a fight
- You place your squad first, on the blue tiles. Zones come in different sizes and shapes, and some fights only let four or five of you in.
- Put the mouse on an enemy to see everywhere it could hit.
- Walk into enemies on the road and it might be an ambush. Then you place people without seeing where the enemies are.

## Classes
- Spin the ring at camp to change class (left and right, the mouse wheel, or click somebody). The stats show what would change.
- There are 24 classes with 12 skills each. An intermediate class opens when the two classes next to it are both at level 8, and a master class at level 15.
- Some heroes have a class of their own that nobody else can be. It opens when they reach level 10.
- People go up to level 99. Classes go up to level 20, and each level teaches something.
- You bring every skill from your class, and every skill from one other class you've learned.
- Then there are three passives: a reaction, a support and a movement. Classes teach them, and you keep them for good.

## Finding things to do
- Talk to people. Some of them have quests, and the Quests button keeps track.
- Explore a place once you've cleared it. It might lead somewhere that isn't on the map.
- Guests fight on your side, but they move by themselves. Keep them up if the goal says so.
- There are two chests on most maps, usually a long way from where you start. In story fights and quests, anybody who falls turns into a chest after two rounds.
- Story fights open and close with a scene: people walk in, look round and talk, and then things happen. Click to hurry it along, or press Skip Scene.
- From Chapter 1 you can hire people in town.

## Choices
Chapters end in different ways, and what you choose changes where you go and who you meet next. The Endings page on the title screen shows which ones you've seen, in every game you've played. Some choices along the way also open one town, shop or secret place and close another, so you can't see everything in one game.

## Bosses
Once you're strong enough, a boss might move into somewhere you've already cleared. Look for the word on the map.

## Bonds
People who end turns side by side, or help each other, get closer. Friends deal more damage next to each other, and they have things to talk about at camp.

## What matters
- Hits from the side do 20% more, and hits from behind do 50% more.
- Each level of height is worth 15%, up to two levels.
- Falling hurts, so mind who's standing near a ledge. That goes for you too.
- Do less and your next turn comes sooner. The turn order shows you where.
- There are no dice in a fight. The number you see before you hit is the number you get. Taming a monster is the only thing left to luck, and it shows you the chance first.
- Every class has a home ground, where it deals 15% more damage and takes 15% less. Put the mouse on a tile to see what it does: tall grass, mud, loose gravel, crystal, flowers, mushrooms, ice and steam vents all matter.

## Monsters
- Put on a Hunter's Whistle (the shop sells them from Chapter 1) and use Tame on a beast that's below 40% health. The weaker it is, the better your chance. It changes sides there and then, and it's yours to keep if you win.
- Beastmasters can tame without a whistle. Undead don't listen to one, but a Necromancer can bind them.
- Monsters keep the class they were born with. They learn six skills as they level, and they're stronger than people because most of them only wear accessories. The ones with hands can use more: a skeleton takes a sword, a shield and heavy armor.
- You can name them.
- Some evolve, at level 12 or later. Dragons do it twice. You choose when, at camp.
- Your squad is six at most, and twelve more can wait at camp. Everybody waiting gets a little experience after each win.
- The world map says which monsters live where. New ones turn up as you level.

## Gear
- Buy weapons, armor and accessories in town, and put them on at camp. Everything says who can use it.
- Your basic attack uses your weapon's range. A spear reaches 2 tiles, and a bow reaches 2 to 5.
- Some skills only work with certain weapons. Some weapons teach a skill while you hold them.

## The look
The pixel art and the lighting can each be turned off in Settings. Turning off the lighting helps on a slow computer.

## For whoever's building it
- `seamfall/chapter1.py` has the rest of Chapter 1, `chapter2.py` has Chapter 2 with its main road in `highroad.py` and its side places in `highside.py`, `chapter3.py` has Chapter 3 and `seaside.py` its towns and side places, `chapter4.py` has Chapter 4 and `greyside.py` its towns and side places, `chapter5.py` has Chapter 5 and `skyside.py` its towns and side places, `endings.py` the list of endings, `bosses.py` the bosses, `side.py` the quests, guests and hidden places, `bonds.py` the camp talks, `life.py` what people do at camp and in town, and `stage.py` the scenes (the `CUES` at the top say who does what, and when).
- `seamfall/terrain.py` says what each kind of ground does and who's at home on it.
- `seamfall/beasts.py` has the monsters. `FOES` and `group` in `lowbridge.py` have the everyday enemies and who turns up together.
- `seamfall/gear.py` has the items, and `effects.py` has the attack animations.
- `seamfall/choices.py` has what you decide before and after fights, and who remembers it. `shapes.py` has the shapes that maps can be, and `towns.py` lays out every town by hand.
- `seamfall/skills.py` has the classes and skills, `party.py` levels and who knows what, `camp.py` the ring, and `save.py` the save.
- `seamfall/lowbridge.py` has the places, the story fights, what people say and the random maps. `world.py` draws the world map and the town, and `diorama.py` builds the pictures behind them. `light.py` is the glow and soft edges. `tools/paint_map.py` paints the first two maps, and `tools/paint_sea.py` the third one with its ground, and `tools/paint_sky.py` the one in the sky.
- `seamfall/window.py` is the window and full screen.
- `seamfall/rules.py` has the rules, `ai.py` the enemies, `scenario.py` the map and people, `screen.py` the map, and `hud.py` the frames and menus.
- The font is Lora, under the Open Font License (`assets/fonts/Lora-OFL.txt`).
- `python -m pytest` runs the tests (install pytest first). `python tools/sim.py` plays each fight 200 times and counts who wins. `python tools/journey.py` plays the whole story in order, levelling up on the way.
- `python tools/screenshots.py` plays a fight through the real screen and saves pictures in `shots/`.
- `tools/slice_sheet.py` cuts up a four-way sprite sheet, `slice_icons.py` a sheet of item pictures, `slice_effects.py` a sheet of battle effects, and `slice_faces.py` a sheet of expressions. `seamfall/moods.py` picks the face for each line, `seamfall/faces.txt` has the ones picked by hand, and the prompts are in `docs/expression_prompts.md`.
- Battle effects: `assets/effects/<name>.png` is a strip of six frames. Anything without one is drawn in code. The names are in `effects.py`.
- A colour after a colon dyes an enemy's clothes, such as `mage_m:green`. The colours are in `art.py`.
- Heroes keep one look in every starter class. Put a better outfit in `assets/sprites/<who>/tier2/` for the intermediate classes and `tier3/` for the master ones, and it's used by itself.
- Sprites: `assets/sprites/<who>/<down, left, right or up>.png`. An outfit goes in `assets/sprites/<who>/<job>/`. Anything missing falls back to `down.png`.

The story and class plans are in `docs/design.md`, with spoilers.
