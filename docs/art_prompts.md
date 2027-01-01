# Seamfall art

**Done and in the game:** outfits for all 16 classes (men and women, four ways), 36 item icons, 15 monsters, everyday enemies, and 24 painted battle effects. Skill icons are taken from the effects.

**1 Jan 2027:** Kyle has made all of the sheets below, plus plants, dragons in three stages and six bosses. They're all in the game except a spare second set of black and gold dragons, and Mina and the paper maker, who only stand around so far.

**Also 1 Jan 2027:** master class outfits for recruits, three outfits each for Graham and Salvador (the captain for Chapter 3), and 16 landmarks. The crane, the ship and the airship are ready for Chapters 3 and 4. Graham's sheet is done now.

**Rules:** heroes keep one look and portrait in every starter class. They get one better outfit at the intermediate tier and one at the master tier. Only general recruits change look by class and gender. Monsters get evolutions later: the names below are ideas, and Kyle can change any of them.

Cut sheets up with `tools/slice_sheet.py` (see the README). Hero outfits go in `assets/sprites/<who>/tier2` and `tier3`.

## 1. Hero outfits (attach style.png, heroes.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One outfit per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same outfit, in the same clothes and colours, at the same size.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons, wings and tails.

STYLE
- Match the attached style reference exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows three heroes: a portrait and four small sprites each. Keep each hero's face, hair, beard, skin tone, build and main colour exactly the same. Only the outfit gets better. Faces must be visible: no helmets, hoods up or masks.

ROWS
1. TAREK, second outfit. Strong man, short black hair, short black beard. His deep red coat now has steel shoulder and chest plates, with a better round steel shield and a flanged mace.
2. TAREK, final outfit. The same man in full dark steel plate with gold edges over deep red cloth, a short red cape, a large round shield with a plain gold rim, and a heavy mace.
3. FREJA, second outfit. Woman with long blonde braids. Her white robe and blue cloak now have a silver breastplate, silver arm guards and a taller wooden staff with a pale blue stone.
4. FREJA, final outfit. The same woman in a long white and gold robe with fine silver armor, a deep blue cloak with gold embroidery, and a silver staff holding a bright blue stone.
5. THE WANDERER, second outfit. Young man, messy dark wavy hair, light stubble, green scarf. A fitted dark leather coat with steel shoulder guards, a travel pack, and a better curved sword.
6. THE WANDERER, final outfit. The same man, still with the green scarf, in a long dark green and black coat with light steel armor and brass buckles, and two fine curved swords.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the sprites. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the sprites.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## 2. The opening three and the first new heroes, four ways (attach style.png, people1.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One person per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same person, in the same clothes and colours, at the same size.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons, wings and tails.

STYLE
- Match the attached style reference exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows a portrait and a front view of each person. Draw the same people, in the same clothes, from all four sides. Keep each face, hairstyle, build and every colour exactly the same.

ROWS
1. HUGO. Young man, ginger hair, big smile. Silver plate armor with blue cloth, a longsword and a blue shield.
2. WYATT. Man with sandy hair and a short beard. Red hooded cloak with the hood down, brown leathers, a longbow and a quiver.
3. OLIVER. Young man, short brown hair, round glasses. White and gold robe with gold shoulder armor and a staff with a small golden light.
4. PASANG. Middle-aged Himalayan man, kind face, short black hair, short grey beard, dark blue headscarf. Thick fur-collared coat, heavy boots, and a big two-handed hammer.
5. SOPHIA. Woman with dark curly hair and glasses. Red and gold robe, red cloak, and a wooden staff with a glowing orange crystal at the top.
6. GUNNAR. Big man, long light brown hair, long beard. Thick fur collar, chainmail, brown leather straps, and a large axe carried on his shoulder.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the sprites. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the sprites.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## 3. Saoirse, Walter and the townspeople, four ways (attach style.png, people2.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One person per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same person, in the same clothes and colours, at the same size.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons, wings and tails.

STYLE
- Match the attached style reference exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows a portrait and a front view of five of these six people (WALTER is new). Draw the same people, in the same clothes, from all four sides. Keep each face, hairstyle, build and every colour exactly the same.

ROWS
1. SAOIRSE. Athletic woman with red hair tied back. Silver plate armor with dark blue cloth, a spear, and a small round shield.
2. WALTER (new). Thin man of about 75, white hair, big white eyebrows, kind tired eyes. Brown knitted cardigan over a shirt and tie, old wool trousers, slippers, and large old radio headphones round his neck. He holds a mug of tea.
3. NELL. Sturdy innkeeper, white headscarf, blue dress, white apron, a basket of cloth under one arm.
4. RUTH. Black woman, pale patterned headscarf, purple blouse, red skirt, a basket of bread.
5. ABEL. Farmer with a short dark beard, wide straw hat, cream shirt, brown braces, brown trousers and boots, and a small trowel on his belt.
6. THE STRANGER. The reference only shows his black outline, one arm held out. Draw him as a tall figure in a long, ragged, pure black hooded robe, with the same outline. The hood is up, and there's only darkness where his face would be.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the sprites. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the sprites.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## 4. Monster evolutions, part 1 (attach style.png, beasts1.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One monster per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same monster, in the same clothes and colours, at the same size.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons, wings and tails.

STYLE
- Match the attached style reference exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE MONSTERS
The second attached image shows six monsters, one per row, in the same order as the rows below. Draw the grown-up, evolved form of each one. It must clearly be the same animal, but bigger, tougher and more striking, and it fills about a fifth more of its cell.

ROWS
1. FROST WOLF. From the grey wolf: a big white and pale blue wolf with a thick mane and ice along its back.
2. STONEBACK BEAR. From the brown bear: a huge dark bear with slabs of mossy rock grown into its shoulders and back.
3. IRON BOAR. From the brown boar: a massive black boar with long curved steel-grey tusks and hide like iron plates.
4. STORM EAGLE. From the brown hawk: a large dark blue eagle with golden eyes and small sparks along its wing edges, wings folded.
5. GRAVE HOWLER. From the spiny wolf: a lean black wolf with long bone-white spines and pale green eyes.
6. WIDOW QUEEN. From the black and red spider: a much larger spider with a crown of horns and deep red crystal on its back.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the sprites. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the sprites.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## 5. Monster evolutions, part 2 (attach style.png, beasts2.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One monster per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same monster, in the same clothes and colours, at the same size.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons, wings and tails.

STYLE
- Match the attached style reference exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE MONSTERS
The second attached image shows six monsters, one per row, in the same order as the rows below. Draw the grown-up, evolved form of each one. It must clearly be the same animal, but bigger, tougher and more striking, and it fills about a fifth more of its cell.

ROWS
1. GLASS SCORPION. From the black scorpion: a scorpion with a shell of dark green glass and an amber light in its stinger.
2. FIRE DRAKE. From the red drake: a bigger wingless drake with black scales, glowing orange cracks and swept-back horns.
3. MIRE DRAKE. From the green drake: a heavy swamp drake with a wide head, hanging moss, and small mushrooms along its spine.
4. BULL WARLORD. From the minotaur: a towering black minotaur with gold-tipped horns, dark iron armor and a great two-handed axe.
5. CATHEDRAL GARGOYLE. From the grey gargoyle: a large pale marble gargoyle with gold veins and wide stone wings, half folded.
6. BONE KNIGHT. From the skeleton: a skeleton in battered black plate armor, with a longsword, a tall shield, and blue light in its eyes.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the sprites. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the sprites.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## 6. Monster evolutions, part 3, and new mountain beasts (attach style.png, beasts3.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One monster per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same monster, in the same clothes and colours, at the same size.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons, wings and tails.

STYLE
- Match the attached style reference exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE MONSTERS
The second attached image shows three monsters, one per row: a zombie, a ghoul and a wraith. Rows 1 to 3 are the evolved forms of those three, in that order: clearly the same creature, but bigger, tougher and more striking. Rows 4 to 6 are new monsters.

ROWS
1. GRAVE HULK. From the zombie: a huge bloated zombie wrapped in broken chains, with a gravestone strapped to its back.
2. PALE STALKER. From the ghoul: a taller, thinner white ghoul with very long arms, black claws and torn grey cloth.
3. WRAITH LORD. From the blue wraith: a tall ghostly blue figure in a ragged crown and robe, holding a lantern of cold light.
4. RAM. A strong mountain ram with thick brown wool and big curled horns.
5. MOUNTAIN RAM. The evolved form of row 4: a larger white ram with slate-grey stone horns and frost in its wool.
6. SNOW LEOPARD. A lean grey and white spotted mountain cat with a long thick tail.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the sprites. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the sprites.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## Later, if wanted
Attack poses (files named strike_left.png and so on are picked up by themselves), generic faces, and master class outfits for recruits.
