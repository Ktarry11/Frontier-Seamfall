"""Everything off the main road in Chapter 4: who's still talking to you in Lowbridge, the towns in the Colourless Country, and what people left behind there."""
from . import chapter4, side
from . import lowbridge as low
from .choices import AFTERWARDS, Pick, _ask
from .highside import _named
from .rules import FOG, RAIN, WIND
from .scenario import LOOKS_LIKE

side.PEOPLE.update({n: (side.somebody(n, look, job), job) for n, look, job in (("Keel", "m", "Monk"), ("Ada", "f", "Engineer"), ("Liss", "f", "Ranger"), ("Osric", "m", "Knight"))})
side.TOUGH.update(Keel=2.2, Ada=2.2, Liss=2.2, Osric=2.2)
side.JOINS.update(lock4="Keel", night4="Ada")
for who, art, job in (("keel", "folk_m", "Monk"), ("ada", "folk_f", "Engineer"), ("liss", "folk_f", "Ranger"), ("mick", "folk_m", "Wanderer"), ("rafe", "folk_m", "Wanderer"), ("perry", "folk_m", "Cleric"), ("joan", "folk_f", "Knight"), ("hob", "folk_m", "Monk")):
    LOOKS_LIKE[who] = (art, job)

# ---- Lowbridge, after Friday. Half of them voted to forget you
low.WHEN.update({
    "abel4": lambda st: False,
    "william": lambda st: "chose boy taken" in st.talked,
    "tam": lambda st: "orchard4" in st.done,
    "hob": lambda st: "orchard4" not in st.done,
    "keel": lambda st: "lock4" not in st.done,
    "ada": lambda st: "night4" not in st.done,
})
low.TOWN[4] = {
    "nell": ([("nell", "Half of them won't come in, now that you're in here. More soup for the rest of us."), ("joss", "Which way did you vote, Nell?"), ("nell", "Don't ask me that, love."), ("joss", "All right."), ("nell", "I put those bowls out every night. Every night. Do you know how long it takes me to put them away again?")],
             [("nell", "Eat. I like to watch somebody eat.")]),
    "ruth": ([("ruth", "I'm one of the things they'd be forgetting. Did you know that? Abel told me over the fence. He was ever so nice about it."), ("freja", "Ruth, I'm so sorry."), ("ruth", "He said that we'd probably get on, if we met. I've taken that man a loaf every morning for nine years."),
              ("ruth", "I was in the loft, you know. That day. I've never told you. I had my hand over my mouth."),
              ("joss", "I know."),
              ("ruth", "You know?"),
              ("joss", "There was flour all down you, when I came in. You were trying to light the oven."),
              ("ruth", "There were ten people up there who hadn't eaten. I didn't know what else to do. Why did you never say, Joss? It's been eight years."),
              ("joss", "I couldn't be in the same room as any of you. But you got up every morning, and you lit my dad's oven, and the whole street smelled right again. I used to stand outside."),
              ("ruth", "I thought that you couldn't stand the sight of me."),
              ("joss", "Have you got any buns?"),
              ("ruth", "You don't eat them."),
              ("joss", "I know. I'd like one."),
              ("joss", "It's got sugar on top. It's like snow."),
              ("ruth", "Oh, come here, you daft boy.")],
             [("ruth", "More butter, and sugar on top, like snow. I've never once got it wrong since.")]),
    "hollis": ([("hollis", "I've told the lads to leave you be. Most of them will."), ("joss", "How are you?"), ("hollis", "I get up. I go to the gate. There isn't anybody to stop. She used to bring me my dinner, at the gate. I still go and stand there at twelve."),
                ("hollis", "I voted for it. I'll be straight with you. I don't want to forget her. I want to forget the bit where they came and told me, and he says that it doesn't work like that. It's all the one piece.")],
               [("hollis", "It's twelve o'clock. I'd better go and stand there.")]),
    "maud": ([("maud", "I've been knitting. It's all the same red. I bought too much of it, for the first one."), ("joss", "Who are they for?"), ("maud", "I don't know yet. I find that out at the end.")],
             [("maud", "It's a very bright red. You'd see it from a long way off.")]),
    "william": ([("william", "This is a good house. There's a lady who gives you soup, and then she gives you soup."), ("freja", "Have you got both your shoes?"), ("william", "I've got three.")],
                [("william", "I've thought of a name for you. You can be Freja.")]),
}

low.FOLK["doors"] = {
    "aldous": ((("aldous", "You'll be looking for a bed. I've got a barn. It's dry at one end."), ("joss", "Thank you, Mrs Aldous."), ("aldous", "I haven't asked what you're called. I've seen the picture. I thought that I'd better not ask.")),
               (("aldous", "The water came today. He never spills any.")),),
    "joan": ((("joan", "I'm the sixth door. I had a brother who sang. He sang all the time, he was a nightmare. They found him by the whale."), ("joss", "I'm sorry."), ("joan", "That boy of yours hums, when he's filling the trough. He stops when he sees me. I wish that he wouldn't stop.")),
             (("joan", "It was a lady, they told us. 'Lady, singing.' He'd have laughed himself sick at that. He did have long hair."),)),
    "hob": ((("hob", "My neighbour went up to the table. She'd lost two, in the flood. Next day, she came round to borrow some salt, and she was whistling."), ("kieran", "That's good, though. Isn't it?"), ("hob", "She's got two little beds upstairs. She asked me what they were for.")),
            (("hob", "I told her that they were for the cats."),)),
}
low.FOLK["saffron"] = {
    "della": ((("della", "That's weld, for the yellow. Madder, for the red. You boil it for two days, and it stinks, and then it's that."), ("joss", "How did you keep it, when he came?"), ("della", "I don't know that we did anything. He sat in the square with his pen. Old Wynn went up, and he sat in the chair, and he thought about it for an hour. Then he said, 'No, I think I'll hang on to it', and he went home."),
               ("della", "He'd had a terrible life, Wynn. Honestly, if anybody was going to.")),
              (("della", "Wipe your feet."),)),
    "tam": ((("tam", "She said red again this morning. I didn't even ask her. She was pointing at the door."), ("freja", "Was the door red?"), ("tam", "No. It's brown. But it's a start.")),
            (("tam", "I'd do anything for that kid. I expect that you can tell."),)),
    "hob": ((("hob", "You've come from Eleven Doors? I walked here, after you'd gone. I wanted to see if it was true about the yellow."), ("joss", "What do you think?"), ("hob", "I've been sat looking at that wall for two days.")),
            (("hob", "It's a good wall."),)),
    "rafe": ((("rafe", "I did go up to the table, over at Ashby. I'm told that I had a wife. I've got the ring. And I've got a blue button, and nobody can tell me what that's off."), ("tarek", "Do you wish you hadn't?"), ("rafe", "I don't wish anything. That's the trouble with it. Somebody asked me what I wanted for my tea, and I had to sit down.")),
             (("rafe", "I've been trying on that ring. It's the right size. It's the only thing that I've got that is."),)),
}
low.FOLK["barges"] = {
    "keel": ((("keel", "You burned it! You really burned it! We could see it from the lock! Get that man a drink!"), ("joss", "You lot hated that press."), ("keel", "It took the water. It took the whole cut, to turn the wheel. We had forty boats sat in the mud for a year, so that he could draw your eyebrows.")),
             (("keel", "There's water in the cut! Listen to it!"),)),
    "liss": ((("liss", "We don't have an address. That's how we've done it. He can't get you on a list if nobody knows where to send the letter."), ("freja", "Don't you get lonely?"), ("liss", "There are two hundred of us on forty boats. I'd pay good money to be lonely.")),
             (("liss", "Mind the rope. Mind that rope as well."),)),
    "mick": ((("mick", "We were on a canal holiday. Me and my dad. Stoke Bruerne. We went into a tunnel in the one world, and came out in the other. He said, 'That's not Blisworth.'"), ("joss", "What did you do?"), ("mick", "We had our sandwiches. He always said you can't deal with anything on an empty stomach.")),
              (("mick", "He's in the next boat. He's still cross about the deposit."),)),
}
low.FOLK["attic"] = {
    "ada": ((("ada", "Who told you about here?"), ("joss", "Percy."), ("ada", "He drew me. Two years ago. I've got it framed. It's the only picture that anybody's ever done of me."), ("ada", "There are thirty-one of us up here. We've all been crossed out. We're officially nobody. You'd be surprised how much you can get done.")),
            (("ada", "Keep your voice down. The cooper thinks that we're pigeons."),)),
    "perry": ((("perry", "He came past yesterday. I sat very still."),), (("perry", "Coo."),)),
    "joan": ((("joan", "I walked here from Eleven Doors, with a letter for my brother's friends. They're all up here. They sing, at night, very quietly. They do his parts.")), (("joan", "You have to lean right in to hear it."),)),
    "liss": ((("liss", "I used to be in the barges. I can't be up there now. There's a poster with my face on it, and my mum would give them what for, and then she'd be on one."), ("tarek", "Does she know that you're all right?"), ("liss", "I whistle, when they go past. She whistles back.")),
             (("liss", "It's the same tune every time. She's only got the one."),)),
}
low.FOLK["attic"]["joan"] = ((("joan", "I walked here from Eleven Doors, with a letter for my brother's friends. They're all up here. They sing, at night, very quietly. They do his parts."),), (("joan", "You have to lean right in to hear it."),))
low.FOLK["doors"]["aldous"] = (low.FOLK["doors"]["aldous"][0], (("aldous", "The water came today. He never spills any."),))
low.GOODS.update(barges=("hook_b", "bow_b", "light_b", "eel"), attic=("sword_a", "tome_a", "robe_a", "paste"))
chapter4._town("barges", "The Lock", (1130, 186), "Forty barges, and water in the cut again. It isn't on any map.")
chapter4._town("attic", "The Cooper's Loft", (1130, 186), "Thirty-one people who've been crossed out. They're very quiet.")
highway = {"barges": [
    ("liss", "Who's that on the towpath? Say who you are, or I'll have you in the water!"),
    ("joss", "Percy sent us! We're the ones who burned the press!"),
    ("keel", "You never! Kettle on! Everybody! Get the kettle on!"),
], "attic": [
    ("joss", "It's just a loft. There's nobody here."),
    ("freja", "Somebody's left thirty-one cups out."),
    ("ada", "Shut the hatch. Were you followed? No? Then you can sit down. Don't sit there, that's Perry."),
]}
chapter4.highroad.ARRIVE.update(highway)

Place, quest_fight, GREY, MOOR = low.Place, side.quest_fight, chapter4.GREY, chapter4.MOOR


def _add(id, name, pos, text, seed, gang, talk, won, who=None, boss=None, moments=(), look="grey", weather=None, wild=GREY, reward=(0, ())):
    low.PLACES[id] = Place(id, name, pos, text, look=look, weather=weather, foes=low.GANG2, wild=wild, hidden=True, reward=reward, region="grey",
                           fight=quest_fight(id, name, f"Keep {who} alive" if who else "Defeat all enemies", seed, gang, talk, won, who, boss, moments, look, weather))


_add("toproad", "The Top Road", (1190, 590), "Somebody left a dog's bowl up here, and something's been using it.", 5, ("wolf", "Ram", "wolf", "Ghoul", "wolf"), [
    ("freja", "There. In the heather. They're not wolves. Look at their ears."),
    ("joss", "They're Biscuit's. Mrs Aldous said that she'd had a litter."),
    ("tarek", "There are wolves as well, though."),
    ("freja", "Yes. I think that the wolves have noticed them, too."),
], (
    ("joss", "How many is that?"),
    ("freja", "Five. And a very small one that's asleep in my hood."),
    ("tarek", "That one's looking at you, Joss."),
    ("joss", "I promised somebody a dog. I said it a year ago. I said that there'd be a dog in this one."),
), moments=((("foes down", 2), [("joss", "That puppy's got hold of a wolf's tail!"), ("freja", "Good for her!")]),), look="moor", weather=WIND, reward=(380, ()))
_add("deerwood", "The Deer Wood", (606, 656), "It's all grey, apart from the water.", 7, ("Ghoul", "Wraith", "Nightbloom", "Ghoul", "Wraith", "Treant"), [
    ("joss", "They're drinking. They're only drinking."),
    ("freja", "Look at the pool. It's got every colour in it. That's where it's all been going."),
    ("tarek", "It runs downhill. Everything that he crosses out runs down here, and they drink it, because there isn't anything else."),
    ("joss", "Then they're not stealing it."),
    ("freja", "No. They're starving, and somebody's poured a whole valley into their water. Look at them. They're sick with it."),
], (
    ("freja", "They've lain down. They look like deer again."),
    ("joss", "Is there any left in the pool?"),
    ("tarek", "A little. It's running the other way. It's going back up."),
    ("freja", "Somebody's going to wake up tomorrow, and know what yellow's called."),
), moments=((("turn", 4), [("freja", "Don't drink it! Nobody touch the water!"), ("joss", "I can hear somebody singing in there! Somebody's kitchen!")]),), look="marsh", wild=MOOR, reward=(420, ()))
_add("table", "The Empty Chair", (1046, 336), "A table and a chair, in the middle of a field. He's left his hat.", 9, ("Wraith", "Ghoul", "Wraith", "Zombie", "Wraith", "Ghoul"), [
    ("joss", "This is where he sat. There's ink on the grass."),
    ("tarek", "Don't sit in it."),
    ("joss", "I wasn't going to."),
    ("freja", "You had your hand on the back of it."),
    ("joss", "Do you hear that? It's people. It's hundreds of people, all talking at the same time."),
    ("freja", "'I left him in the car.' 'I said that I'd be back.' 'I should have held on.' Oh. It's them. It's what they put down. It's still here."),
    ("tarek", "He takes it off them. Nobody ever said where it goes."),
], (
    ("joss", "They've stopped."),
    ("freja", "I don't think that they wanted to hurt us. I think they wanted somebody to have them."),
    ("joss", "I've got one. I can feel it. There's a boy on the stairs. He's got a blue coat on, and he's cross about a kite."),
    ("tarek", "Whose is it?"),
    ("joss", "Those are our stairs. That's my house."),
), look="grey", weather=FOG, wild=(("Wraith", 1), ("Ghoul", 1), ("Zombie", 1)), reward=(520, ("hat",)))
# the man who put that one down doesn't know that he did
_ask(AFTERWARDS, "table", [
    ("rafe", "Hello? Sorry. I followed you from Saffron. I thought that I heard somebody say my name."),
    ("freja", "You're the man with the ring."),
    ("rafe", "And the button. I keep thinking that it must be somebody's. It's blue, look, and I've never had a blue coat."),
    ("joss", "Let me see it."),
    ("tarek", "Joss. Your hands are shaking."),
    ("rafe", "Do you know whose it is?"),
], "What does Joss tell him?",
    Pick("Tell him what he did", "rafe told", (
        ("joss", "It came off my brother's coat. You were in Lowbridge, in the second week. There were four of you, and you had a cart."),
        ("rafe", "Did I hurt him?"),
        ("joss", "Yes."),
        ("rafe", "Is he all right now?"),
        ("joss", "No."),
        ("rafe", "I can't find it. I'm looking, and there's nothing there. I'm so sorry. I want to be sorrier than this. It isn't fair, is it? That you've still got it, and I haven't."),
        ("joss", "No. It isn't."),
        ("rafe", "What was he called?"),
        ("joss", "Robin. He was eleven."),
        ("rafe", "Then I'll say it every morning. I'll write it on the wall, so that I know to."),
        ("joss", "I've thought about this for eight years. I thought that I'd want to hit you."),
        ("joss", "Could I have the button, please?"),
    ), "Rafe", True, "You told him what he'd done. He said sorry, and he couldn't remember what for.", items=("button",), lean={"truth": 2}),
    Pick("Say that it's only a button", "rafe spared", (
        ("joss", "It's only a button."),
        ("rafe", "Oh. I did hope that it'd be somebody's."),
        ("joss", "Could I have it?"),
        ("rafe", "Of course you can. You've been crying. Did I say something?"),
        ("joss", "No. Go back to Saffron, Rafe. It's getting cold. Have you got somewhere to sleep?"),
        ("rafe", "They've given me a bed. They're ever so kind, and I don't know what I did to deserve it."),
        ("joss", "Nor do I."),
        ("freja", "Joss. That was him."),
        ("joss", "No. That was somebody else. That one's gone, and I don't get to shout at him."),
    ), "Rafe", True, "You told him that it was only a button.", items=("button",), lean={"quiet": 2}),
    Pick("Walk away", "rafe left", (
        ("joss", "I can't. Tarek, I can't be here. I can't look at him."),
        ("tarek", "Then don't. Just walk. I'm right behind you."),
        ("rafe", "Did I do something?"),
        ("freja", "Yes."),
        ("rafe", "What did I do?"),
        ("freja", "I don't think I'm the one who should tell you."),
    ), "Rafe", False, "You left him standing in a field, and he still doesn't know what he did.", lean={"road": 1, "line": 1}))
_add("ashby", "Ashby", (764, 130), "They thought that they'd found Freja. They hadn't.", 4, ("axeman", "thrower", "guard", "healer", "cutthroat", "fire"), [
    ("osric", "That's the house. She was called Helen. She taught the piano."),
    ("freja", "Did she look like me?"),
    ("osric", "She was fifty-eight. She was fair, and she was tall. They'd all had a drink."),
    ("joss", "And those are them. On the steps."),
    ("osric", "They live in it, now. They say that they're guarding it, in case you come back. They've put her piano on the fire."),
    ("freja", "I want to talk to them."),
    ("osric", "They'll say that it was a mistake. They say that to everybody. They say, 'How were we to know that she was real?'"),
], (
    ("freja", "Her name was Helen. You're going to say it."),
    ("tarek", "Freja. He's said it. He's said it four times."),
    ("freja", "I know. I'm going to go and sit in the garden for a bit."),
    ("osric", "There's one thing that they hadn't burned. It's the music. It's got her pencil all over it. 'Slower', it says. 'Slower, you're not on a horse.'"),
), "Osric", moments=((("turn", 4), [("freja", "It's me! I'm the one that you wanted! Look at me! Did she look like me?")]),), look="village", reward=(460, ()))
_add("lock4", "The Bottom Lock", (1224, 250), "The press took the water for a year. Something liked the mud.", 6, ("Snapper", "Mire Drake", "Snapper", "Bog Drake", "Snapper", "Bog Drake"), [
    ("keel", "There's forty ton of barge sat on the other side of that gate, with my gran on it."),
    ("joss", "Why can't they open it?"),
    ("keel", "Well, there's that. And there's that, look. And there's that big one behind it."),
    ("tarek", "How long has your gran been on the other side?"),
    ("keel", "A year. She shouts. She's got quite a lot to say."),
], (
    ("keel", "She's through! Gran! Gran, it's me!"),
    ("freja", "What's she saying?"),
    ("keel", "She says I've let the kettle go rusty. She's crying, though. You can tell. Can I come with you? I'd like to go somewhere with no water in it."),
), "Keel", look="marsh", weather=RAIN, wild=MOOR, reward=(480, ("spade",)))
_add("night4", "Posting Night", (1224, 250), "Three streets, one pot of paste, and a lot of men with sticks.", 8, ("guard", "crossbow", "guard", "spearman", "healer", "Assassin"), [
    ("ada", "Right. I paste, you hold them off, and we go from that end of the street to this one. Two hundred by the morning."),
    ("joss", "What if they just pull them down again?"),
    ("ada", "Then they'll have had to read it. You can't pull a thing down without looking at it. That's the beauty of it."),
    ("tarek", "'We don't know why it happened, and we're sorry.'"),
    ("ada", "I cried, when I read that. Don't tell the others. Here they come."),
], (
    ("ada", "Two hundred and four. I did some of the horses."),
    ("freja", "There's somebody reading one. Look. Under the lamp."),
    ("joss", "He's taken it down."),
    ("ada", "No. He's taking it home. I've been nobody for two years, and I'd quite like to see what it's like out there. Is there room for one more?"),
), "Ada", look="village", weather=FOG, reward=(480, ("greataxe5",)))

low.ROADS.update({("doors", "toproad"): (), ("orchard4", "deerwood"): (), ("saffron", "deerwood"): ((690, 520),), ("watch4", "table"): (), ("saffron", "table"): ((860, 340),), ("press4", "ashby"): (), ("saffron", "ashby"): ((700, 240),), ("barges", "lock4"): (), ("attic", "night4"): ()})
low.LANDMARK.update(ashby=("cottage",), table=("stones",), lock4=("hull",), night4=("store_brick",), toproad=("stones",), deerwood=("tree",))

Quest = side.Quest
low.QUESTS.update({q.id: q for q in (
    Quest("pups", "Biscuit's Lot", "aldous", "toproad", "Look for the puppies on the top road, south-east of Eleven Doors.",
          (("aldous", "Peter's dog had a litter, the week before. I never found them. I've been up there calling, but I'm no good on that hill."), ("joss", "It's been more than a year, Mrs Aldous."), ("aldous", "Somebody's been emptying the bowl.")),
          (("aldous", "That's her face. That's Biscuit's face exactly, and that one's got her ears."), ("joss", "Could I keep one? There's a little girl in the hills, and I promised her."), ("aldous", "Take the one in the hood. She's picked you already. Here, this was his. They come to it.")), (300, ("biscuit",))),
    Quest("deer", "Where They Drink", "tam", "deerwood", "Follow the deer into the wood, south of the last red tree.",
          (("tam", "I followed one, last night. They all go to the same place. I didn't like to go in by myself."), ("freja", "What did you see?"), ("tam", "There's a light in there. It's every colour there is.")),
          (("tam", "She woke me up at five. She'd gone all round the house with a bit of chalk, writing it on things. Red. Blue. Red. I can't read half of it."), ("tarek", "That's wonderful."), ("tam", "She's done the cat.")), (420, ("light5",))),
    Quest("helen", "Somebody Who Looked Like Her", "hollis", "ashby", "Go to Ashby with Osric, north of Saffron.",
          (("hollis", "There was a woman killed in Ashby. They thought that she was Freja. Some of them were mine. I'd given them the badges."), ("freja", "What was her name?"), ("hollis", "I don't know. That's why I'm telling you. I ought to have known it, and I didn't ask. Osric lives there. He'll show you.")),
          (("freja", "She was called Helen. She taught the piano. She thought that everybody played too fast."), ("hollis", "Helen."), ("hollis", "I've written it down. I'm going to go up there. I'll stand at her gate, for a bit. I've had practice.")), (460, ("ring", "mace5"))),
    Quest("hats", "Eleven Hats", "maud", "", "Give one of Maud's hats to Mrs Aldous, to Della in Saffron, and to Ruth.",
          (("maud", "I've finished them. There's eleven. I worked it out, in the end. It's one for each of them."), ("joss", "For the families?"), ("maud", "He'd have given it to anybody who was cold, Edwin. He'd have come home without it, and I'd have told him off. Would you take the first few? I can't do that hill.")),
          (("joss", "Mrs Aldous put hers on, and then she shut the door. She opened it again, and she said thank you."), ("maud", "That'll be how she does it."), ("maud", "There's one over. I did twelve. I must have miscounted. It's a bit big. It'd fit a boy with a lot of hair, if anybody happened to know one.")), (200, ("hat",)), steps=("hats aldous", "hats della", "hats ruth")),
    Quest("gate4", "Gran's Barge", "keel", "lock4", "Go to the bottom lock with Keel, just east of the barges.",
          (("keel", "I don't like to ask, after everything. But have you ever met my gran?"), ("joss", "No."), ("keel", "No. Nobody has, for a year. That's what I wanted to talk to you about.")),
          (("liss", "She's been round every boat already. She's moved my curtains."),), (480, ("bow5",))),
    Quest("paste4", "Two Hundred by the Morning", "ada", "night4", "Put up the posters with Ada, just east of the loft.",
          (("ada", "Percy's sent us a bale. They're good. They're really good. We just need somebody to stand between me and a stick."), ("tarek", "I can do that.")),
          (("liss", "There was a man crying at the pump this morning. He had one folded up in his hat. He said, 'They don't know either.' He was so happy."),), (480, ("fists5",))),
)})
side.GIVE["hats"] = {
    "aldous": (("joss", "This is from somebody called Maud. In Lowbridge. Her husband was on the wall, as well."), ("aldous", "Which one was he?"), ("joss", "The man with the red hat."), ("aldous", "Oh, the poor woman. And she's sat there, and she's made me one.")),
    "della": (("della", "Who dyed this?"), ("joss", "I don't know. It's from Lowbridge."), ("della", "It's madder, and somebody's done it twice, because they wanted to be sure. I had a cousin on that wall, love. The one with the cart. Tell her that it's a good red.")),
    "ruth": (("ruth", "For me? I wasn't one of them."), ("joss", "She said that it's for whoever's next door to somebody who might forget them."), ("ruth", "I'm going to wear it to take him his bread.")),
}
side.HANDS["hats"] = "Give a hat"
low.EXPLORE.update({
    "buckets": ((("kieran", "Somebody's left something on the edge of the well. It's wrapped up in a cloth."), ("joss", "It's bread. It's still warm."), ("kieran", "Who's it for?"), ("joss", "There's a name on it. It says Ben.")), 60, ("rope",), None),
    "dam": ((("henrik", "I found the old lock-keeper's book. He's got a line in here for every Sunday. 'Fed it. It was pleased.'"), ("tarek", "For two hundred years?"), ("henrik", "He missed one. In 1841, or whatever they'd call it. It only says, 'Sorry.'")), 300, (), None),
    "ward": ((("freja", "They've drawn on the wall, behind the beds. They've all drawn the same thing."), ("joss", "It's a hill. With a town under it."), ("freja", "None of them have ever been to Lowbridge.")), 0, ("veil",), None),
    "friday": ((("nell", "Somebody's carved something into the table. That corner one. It was there on Saturday morning."), ("joss", "It's a duck."), ("nell", "Well, I didn't do it."), ("tarek", "Its feet are wrong.")), 0, ("scarf",), None),
    "press4": ((("joss", "There's a drawer of them. All the ones that he got wrong."), ("freja", "In this one you've got a moustache."), ("tarek", "He's drawn Hugo. And Wyatt, and Oliver. They were never on a poster."), ("joss", "He must have done it from memory. He's got Wyatt's nose exactly right.")), 380, (), None),
    "hunters": ((("isla", "I buried the good stuff. I didn't want those eejits to have it."), ("joss", "You marked it with a stick."), ("isla", "It's a very particular stick.")), 420, ("rifle4",), None),
    "orchard4": ((("freja", "There are names cut into the trunk. Pairs of them. There must be fifty."), ("joss", "The ones at the bottom are really old."), ("freja", "He's been past here with his pen, and he never touched it. He could have.")), 0, ("ring",), None),
    "ridge": ((("walter", "I've kept all the letters. There's one here from a lady who wants to know if it'll be fine on the ninth, because her daughter's getting married."), ("joss", "What did you tell her?"), ("walter", "I said that it'd be glorious. I was so worried. I didn't sleep. And do you know, it was.")), 0, ("charm", "staff4"), None),
    "watch4": ((("joss", "You can see for miles. What's that, out in the field?"), ("henrik", "It's a chair."), ("freja", "Who puts a chair in the middle of a field?")), 200, (), "table"),
    "cadets": ((("cadet", "We've been writing the captain's speech, sir. For his daughter's wedding. He's told us bits of it so often that we thought we'd better get it down."), ("joss", "How long is it?"), ("cadet", "It's in four volumes, sir.")), 260, ("gun4",), None),
    "pines4": ((("joss", "There's an onion. Somebody's planted it, by the old fire."), ("freja", "It's come up."), ("joss", "It's a big onion.")), 0, ("boots",), None),
})
