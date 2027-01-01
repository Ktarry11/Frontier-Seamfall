# Seamfall art

**Done and in the game:** outfits for all 16 classes (men and women, four ways), 36 item icons, 15 monsters, everyday enemies, and 24 painted battle effects. Skill icons are taken from the effects.

**1 Jan 2027:** Kyle has made all of the sheets below, plus plants, dragons in three stages and six bosses. They're all in the game except a spare second set of black and gold dragons, and Mina and the paper maker, who only stand around so far.

**Also 1 Jan 2027:** master class outfits for recruits, three outfits each for Graham and Salvador (the captain for Chapter 3), and 16 landmarks. The crane, the ship and the airship are ready for Chapters 3 and 4. Graham's sheet is done now.

**Rules:** heroes keep one look and portrait in every starter class. They get one better outfit at the intermediate tier and one at the master tier. Only general recruits change look by class and gender. Monsters get evolutions later: the names below are ideas, and Kyle can change any of them.

Cut sheets up with `tools/slice_sheet.py` (see the README). Hero outfits go in `assets/sprites/<who>/tier2` and `tier3`.

**Waiting:** the twelve people of Chapter 4, straight below. Everything else is made and in the game, including the time skip (1 Jan 2027).

## Waiting for art: the people of Chapter 4

Chapter 4 is playable without any of these. Right now these twelve wear their class's outfit, so they look like anybody you could hire. Do the portraits first, then attach your new portrait sheet to the other two.

### 1. Twelve portraits (attach time_skip_people.png)
```
Create ONE sheet of twelve character portraits for a fantasy tactics game. Landscape canvas, 3072 x 2304.

LAYOUT
- A strict grid of 4 columns and 3 rows, one person per cell.
- Head and shoulders, turned slightly to the viewer's left, eyes on the viewer. Every head is the same size and centred in its cell, with empty space all round it. Nothing crosses into another cell.

STYLE
- Match the painted faces in the attached image exactly: semi-realistic hand-painted fantasy portraits, soft brushwork, warm light from the upper left, clean edges. These are twelve NEW people. Don't copy anybody's face from the attached image.

THE PEOPLE
Ordinary people in a hard year. Nobody is a villain, and nobody is glamorous.

TOP ROW
1. HOLLIS, about 45, a toll keeper. Square jaw, short grey-brown beard, red-rimmed eyes that haven't slept. Plain steel breastplate over a brown wool coat, and a brass town badge.
2. MARIT, late 30s, Norwegian. Strong face, braided dark blonde hair, broken nose. Padded grey coat with a steel collar. Angry and close to tears.
3. PERCY, about 50, an office clerk. Thin, balding, round glasses, ink on his cheek and his cuffs. A buttoned brown waistcoat and a limp tie. Ashamed and polite.
4. CORWIN, about 35. Handsome, with one long old scar from his forehead to his jaw. Short black hair. A white and grey city guard's coat. Stubborn and sad.
MIDDLE ROW
5. ILSE, about 65. Long silver hair, loose. A white robe with no marks on it at all. A very peaceful smile that doesn't reach her eyes.
6. WILLIAM, a boy of 7. Messy fair hair, gap in his front teeth, serious grey eyes. A blanket round his shoulders with a paper label pinned to it. Fully clothed, innocent and warm.
7. COLIN, about 55, a headmaster. Grey side parting, soft face, cardigan under a patched coat, reading glasses on a string. Somebody who can't forgive himself.
8. MARTIN, about 45, from Hull. Big, red-faced, unshaven, woolly hat. A thick fisherman's jumper. Shouting because he's frightened.
BOTTOM ROW
9. KEEL, about 25, a bargeman. Wide grin, curly dark brown hair, freckles, tarred waistcoat over a striped shirt.
10. TAM, about 35, Lebanese, a farmer and a dad. Kind tired eyes, short black beard, red and yellow dye on his hands and his collar.
11. ADA, about 30, Mexican. Short black hair tied in a scarf, paste on her sleeve, a knowing half smile. A dark coat with too many pockets.
12. MRS ALDOUS, about 68, a farmer. Weathered, thin, white hair under a headscarf, sharp blue eyes. A black shawl.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the art. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the people.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

### 2. Hollis, Marit, Percy, Corwin, Ilse and William (attach style.png first, then your new portrait sheet)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One person per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same person, in the same outfit and colours, at the same size. Everybody on the sheet is drawn to the same scale.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons and cloaks.

STYLE
- Match the first attached image exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows their portraits. Keep each face, hair, beard, skin tone and age exactly the same. Faces must be visible: no helmets, masks, or hoods up.

ROWS
1. HOLLIS. A plain steel breastplate over a brown wool coat, a brass badge on his chest, and a long pike.
2. MARIT. A padded grey coat with steel shoulders and a steel collar, and a long war hammer.
3. PERCY. A brown waistcoat, rolled-up sleeves with ink up to the elbows, and a big printer's ledger under one arm.
4. CORWIN. A white and grey guard's coat, light steel plates, a white half cloak, and a spear.
5. ILSE. A long white robe with no marks on it, bare feet, and a blank open book in her hands.
6. WILLIAM. A nightshirt over trousers, a blanket round his shoulders like a cape, one shoe on and one foot in a sock. He's a child, and a bit more than half the height of the adults.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the art. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the people.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

### 3. Colin, Martin, Keel, Tam, Ada and Mrs Aldous (attach style.png first, then your new portrait sheet)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One person per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same person, in the same outfit and colours, at the same size. Everybody on the sheet is drawn to the same scale.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons and cloaks.

STYLE
- Match the first attached image exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows their portraits. Keep each face, hair, beard, skin tone and age exactly the same. Faces must be visible: no helmets, masks, or hoods up.

ROWS
1. COLIN. A cardigan under a long patched coat, glasses on a string, and a tall wooden staff with a school bell tied to the top.
2. MARTIN. A thick navy fisherman's jumper, heavy boots, a woolly hat, and a wooden club.
3. KEEL. A tarred waistcoat over a striped shirt, bare forearms, and a long barge pole with a hook.
4. TAM. A linen shirt and apron splashed with red and yellow dye, a short bow on his back, and a paintbrush in one hand.
5. ADA. A dark coat with many pockets, a headscarf, a bucket of paste in one hand and a wide brush in the other.
6. MRS ALDOUS. A black shawl, a long grey skirt, a headscarf, and a dog's lead held in both hands.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the art. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the people.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## Done: the time skip (Chapter 4)

Kyle, 1 Jan 2027: "joss gets new outfit in ch4 bro. That's fucking iconic." Chapter 4 is six months after Chapter 3. Everybody's scattered and wanted, and Joss has to look like a legend: one clean shape, black and red. Wyatt's torn red cloak is the half cape, and his own green scarf is wound round the sword. (Claude's first try had him carrying five keepsakes. Kyle: "Make him look cool. Not like a sears display rack.")

Do the portraits first. Then attach your new portrait sheet to the other two, so the faces stay the same.

### 1. Six portraits (attach time_skip_people.png)
```
Create ONE sheet of six character portraits for a fantasy tactics game. Landscape canvas, 3072 x 2048.

LAYOUT
- A strict grid of 3 columns and 2 rows, one person per cell.
- Head and shoulders, turned slightly to the viewer's left, eyes on the viewer. Every head is the same size and centred in its cell, with empty space all round it. Nothing crosses into another cell.

STYLE
- Match the painted faces in the attached image exactly: semi-realistic hand-painted fantasy portraits, soft brushwork, warm light from the upper left, clean edges.

THE PEOPLE
Six months have passed, and the first three have been hunted the whole time. Keep the faces of Joss, Tarek and Freja exactly as they are in the attached image, so that anybody would know them. Only what's described below has changed.

TOP ROW
1. JOSS, 27, the hero, and the best-looking person on the sheet. The same handsome face, but leaner and harder, and the easy smile is gone. His wavy dark brown hair is longer and swept back, with a few loose strands across his forehead. Short, sharp stubble. One thin scar through his left eyebrow. A long black coat with a high, turned-up collar, open at the throat, and a torn deep red cloak over his left shoulder only. Calm, dangerous, looking straight at you. No scarf, no fur, no bags, no straps.
2. TAREK, late 30s, Egyptian. The same face, with a fuller, untidy black beard and a little grey at the temples. Tired, steady eyes. A heavy charcoal cloak over plain black iron armor, with one red sash.
3. FREJA, early 30s, Danish. The same face, with her blonde braids cut off: her hair is now short, rough and chin length. A graze on one cheek. A fitted slate grey coat with the collar up and a deep blue lining.

BOTTOM ROW
4. SALVADOR, about 50, Mexican ship's captain. Exactly the man in the bottom right of the attached image: neat black moustache, swept-back black hair with grey at the sides, navy blue captain's coat with gold buttons, white neckcloth. Proud, warm, amused.
5. DEV, early 40s, British Indian climber. Lean and weathered, short black hair going grey, stubble, laughter lines, sunburnt nose. An old orange climbing jacket patched with leather, and a coil of worn rope over one shoulder.
6. KIERAN, 24, English. Pale and thin, shaved light brown hair, dark circles under his eyes, no beard. He looks as if he hasn't slept and has just understood something terrible. A plain dark grey coat that's too big for him, buttoned wrong.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the art. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the people.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

### 2. Joss and Tarek, three outfits each (attach style.png first, then your new portrait sheet, then time_skip_people.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One outfit per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same person, in the same outfit and colours, at the same size. Everybody on the sheet is drawn to the same scale, so nobody looks tiny.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons and cloaks.

STYLE
- Match the first attached image exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows the new portraits. Keep each face, hair, beard, scar, skin tone and build exactly the same in every row that person appears in. Only the clothes and weapons change. Faces must be visible: no helmets, masks, or hoods up.

ROWS
1. JOSS, on the run. The coolest person in any room. Tall and lean, with a strong, simple shape that you'd know from its shadow: a long, fitted black coat that flares below the waist, with a high turned-up collar, over a dark open-necked shirt, slim black trousers and tall boots. One torn, deep red half cape hangs from his left shoulder only. Black fingerless gloves. A slim curved sword held low in his right hand, with a strip of dark green cloth wound round the grip. Black and red, and nothing else. No fur, no rope, no bags, no pouches, no extra belts.
2. JOSS, second outfit. The same man and the same shape, sharper. The black coat now has clean dark steel edging and one sleek, dark steel shoulder plate on the right. The red half cape is longer and better made. The sword is longer, with the same green grip. Still no bags, pouches or clutter.
3. JOSS, final outfit. The same man and the same shape at its most striking. A long black coat with thin gold lines along every edge and a deep red lining that shows as it moves, a sleek black and gold breastplate under it, a full, flowing red half cape from the left shoulder, and a beautiful long curved sword with the same green grip. He looks like a legend, and simple enough to draw in five lines.
4. TAREK, on the run. A big man, exactly as tall as Joss and much broader, solid and quiet. Plain black iron armor with clean lines, a heavy charcoal cloak, one red sash, a mace, and a large round shield of scarred black iron with nothing painted on it.
5. TAREK, second outfit. The same man, still as tall as Joss. The black iron is thicker and edged with bronze, the same red sash, a taller shield with a bronze rim, and a heavier mace.
6. TAREK, final outfit. The same man, still as tall as Joss, and he should fill the cell. Full black and bronze plate with a lion's head on the shield, a deep red cloak, and a great bronze mace.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the art. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the people.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

### 3. Freja's three outfits, and Dev, Kieran and Maud (attach style.png first, then your new portrait sheet, then time_skip_people.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One outfit per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same person, in the same outfit and colours, at the same size. Everybody on the sheet is drawn to the same scale, so nobody looks tiny.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons and cloaks.

STYLE
- Match the first attached image exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows the new portraits. Keep each face, hair, beard, scar, skin tone and build exactly the same in every row that person appears in. Only the clothes and weapons change. Faces must be visible: no helmets, masks, or hoods up.

ROWS
1. FREJA, on the run. Short blonde hair. A long, fitted slate grey coat, belted at the waist and split for riding, tall boots, a deep blue lining, and a plain dark staff. Graceful and tough.
2. FREJA, second outfit. The same woman. The same shape in white with the deep blue lining, slim silver shoulder guards, a short blue cape, and a silver-tipped staff.
3. FREJA, final outfit. The same woman. White and silver armor over a long white coat, a full deep blue cloak with gold stitching, and a tall staff with a bright sun-shaped head.
4. DEV, one outfit. Lean climber in his early 40s, short greying black hair. Old orange jacket patched with leather, a harness with metal clips, half a rope coiled on his shoulder, a short bow, and a small duck painted on his pack.
5. KIERAN, one outfit. Thin man of 24, shaved light brown hair. A dark grey coat that's too big for him, buttoned wrong, empty hands, and two full water buckets on a yoke across his shoulders.
6. MAUD, one outfit. Small woman of 71 with white hair in a bun, a grey wool dress, a thick knitted shawl, and a bright red knitted hat held in both hands.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the art. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the people.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## Local heroes: Edric and Jory (attach style.png first, then edric_and_jory.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One outfit per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same person, in the same outfit and colours, at the same size.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons and cloaks.

STYLE
- Match the first attached image exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows the portraits of the two people named below. Keep each face, hair, beard, skin tone, build and main colour exactly the same in all three outfits. Only the clothes and weapons get better. Faces must be visible: no helmets, hoods up or masks.

ROWS
1. EDRIC VANE, first outfit. Broad man, 41, dark blond hair tied back, short greying beard. Worn grey plate over a dark grey coat, a faded yellow cloth round his upper arm, and a plain two-handed sword.
2. EDRIC VANE, second outfit. The same man. Better steel plate with a long grey coat under it, the same yellow cloth, and a longer two-handed sword with a dark grip.
3. EDRIC VANE, final outfit. The same man. Full dark steel plate with dull gold edges, a torn grey cape, the same yellow cloth, and a huge, plain two-handed sword.
4. JORY PIKE, first outfit. Lean man, 28, short curly dark brown hair, stubble, freckles. Dark green hunter's coat, brown trousers and boots, a longbow and a quiver.
5. JORY PIKE, second outfit. The same man. The green coat now has leather armor over it and fur at the collar, with a bigger bow and a hunting knife.
6. JORY PIKE, final outfit. The same man. A long dark green coat with light steel shoulder guards and a short fur cloak, and a tall, beautifully made bow.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the sprites. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the sprites.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## Local heroes: Bastian and Lucan (attach style.png first, then bastian_and_lucan.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One outfit per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same person, in the same outfit and colours, at the same size.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons and cloaks.

STYLE
- Match the first attached image exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows the portraits of the two people named below. Keep each face, hair, beard, skin tone, build and main colour exactly the same in all three outfits. Only the clothes and weapons get better. Faces must be visible: no helmets, hoods up or masks.

ROWS
1. BASTIAN ROE, first outfit. Very big man, 55, bald, full grey beard. Brown leather and dented steel, a dark blue cloak, a heavy mace and a round wooden shield.
2. BASTIAN ROE, second outfit. The same man. Solid steel chest and shoulder plates over brown leather, the dark blue cloak, a flanged mace and a round steel shield.
3. BASTIAN ROE, final outfit. The same man. Massive dark steel armor with brass rivets, a long dark blue cloak with a fur collar, a great iron mace and a tall steel shield.
4. LUCAN THORNE, first outfit. Slim man, 23, black hair over one eye, olive skin. A close-fitting black coat with a high collar and silver buttons, black gloves, and two thin daggers.
5. LUCAN THORNE, second outfit. The same man. A longer black coat with dark leather armor at the shoulders and forearms, a grey scarf, and two curved daggers.
6. LUCAN THORNE, final outfit. The same man. A split black coat with fine silver edging, light black steel armor, a long grey scarf, and two long silver daggers.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the sprites. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the sprites.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

## Local heroes: Hester and Maren (attach style.png first, then hester_and_maren.png)
```
Create ONE sprite sheet for a fantasy tactics game. Portrait canvas, 2048 x 3072.

LAYOUT
- A strict grid of 4 columns and 6 rows, 24 sprites in total. One outfit per row.
- Columns, left to right: 1) front view, facing the viewer. 2) side view, facing LEFT. 3) side view, facing RIGHT. 4) back view, facing away.
- All four views in a row are the same person, in the same outfit and colours, at the same size.
- Every sprite is centred in its own cell with its feet on the same line, and plenty of empty space around it. Nothing touches or crosses into another cell, including weapons and cloaks.

STYLE
- Match the first attached image exactly: detailed hand-painted retro fantasy sprites with a clean dark outline, soft shading, and light from the upper left.
- Full body, standing calmly, seen from very slightly above.

THE PEOPLE
The second attached image shows the portraits of the two people named below. Keep each face, hair, beard, skin tone, build and main colour exactly the same in all three outfits. Only the clothes and weapons get better. Faces must be visible: no helmets, hoods up or masks.

ROWS
1. HESTER MARSH, first outfit. Strong woman, 47, long dark braid with grey streaks, brown skin. A heavy teal oilskin coat with brass clasps, sea boots, a coil of rope, and a long wooden boat hook.
2. HESTER MARSH, second outfit. The same woman. The teal coat now has dark leather armor at the chest and shoulders, with a steel-tipped boat hook and a small brass lantern on her belt.
3. HESTER MARSH, final outfit. The same woman. A long teal and dark blue coat with brass scale armor at the shoulders, and a tall brass and dark wood staff shaped like a boat hook, holding a pale green light.
4. MAREN HOLT, first outfit. Woman, 31, short messy copper-red hair, freckles. A dark ochre coat with many pockets, a satchel of rolled maps, a brass compass on a chain, and a thick leather book.
5. MAREN HOLT, second outfit. The same woman. A longer ochre coat with leather shoulder guards, brass measuring tools on her belt, and a bigger book with brass corners.
6. MAREN HOLT, final outfit. The same woman. A long dark ochre and brown coat with gold stitching like the lines on a map, light brass armor at the shoulders, and a large open book with pages that glow softly gold.

BACKGROUND
- One flat, solid magenta, exactly #FF00FF, everywhere behind the sprites. No gradient, no floor, no shadows on the ground, no glow spilling onto the background.
- Don't use magenta, hot pink or bright purple on the sprites.

DON'T ADD
- No text, labels, numbers, grid lines, borders, frames, or extra characters.
- Everything is an original design. Don't copy any existing game, film or brand.
```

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
