"""Everything off the main road in Chapter 3: who lives in the four towns, what they need, and what's out on the stone."""
from . import lowbridge as low
from . import side
from .highside import _named
from .rules import FOG, WIND
from .scenario import LOOKS_LIKE

side.PEOPLE.update({n: (side.somebody(n, look, job), job) for n, look, job in (("Dev", "m", "Ranger"), ("Pell", "m", "Cleric"), ("Idris", "m", "Monk"), ("Ruby", "f", "Engineer"), ("Teo", "m", "Engineer"), ("Petr", "m", "Knight"))})
side.TOUGH.update(Dev=2, Pell=2.2, Idris=2, Ruby=2, Teo=2.2, Petr=1.8)
side.JOINS.update(ducks="Dev", hold="Ruby", pearl="Idris")
for who, art, job in (("daniel", "folk_m", "Tidecaller"), ("ines", "folk_f", "Mage"), ("bea", "folk_f", "Wanderer"), ("tilda", "folk_f", "Wanderer"), ("arturo", "folk_m", "Thornwarden"), ("gwen", "folk_f", "Cleric"), ("cadet", "folk_m", "Ranger"), ("dave", "folk_m", "Engineer"), ("kieran", "folk_m", "Assassin")):
    LOOKS_LIKE[who] = (art, job)
LOOKS_LIKE.update(maud=("folk_f", "Cleric"), jory=("jory", "Ranger"), hester=("hester", "Tidecaller"), lucan=("lucan", "Assassin"), salvador=("salvador", "Wanderer"), redactor=("redactor", ""))

low.WHEN.update({
    "jory": lambda st: "record" in st.done,
    "lucan": lambda st: "chose hand" in st.talked and "chose hide" not in st.talked,
    "idris": lambda st: "pearl" not in st.done,
    "ruby": lambda st: "hold" not in st.done,
    "hester": lambda st: "thaw" not in st.done,
    "daniel": lambda st: "thaw" in st.done,
})
low.FOLK["saltstair"] = {
    "ines": ((("ines", "You came in with Jory. He's told me about the tunnel. He left out the part where he nearly died, and Bea put it back in."), ("joss", "Where were you, when it happened?"), ("ines", "On a tram, in Lisbon. The 28. I had shopping. I remember that I was annoyed, because it was late. And then there wasn't any tram. I was sitting in a field, with the shopping."),
              ("joss", "What did you do?"), ("ines", "I walked until I found a house. There was a man chopping wood, and he gave me his coat. I still didn't speak a word of what he was saying. I married him a year later.")),
             (("ines", "I count my things, at night. I know that it's silly. I count her, too."),)),
    "pell": ((("pell", "I keep the light, out on the point. There's been nothing for it to shine on for eight years."), ("tarek", "Then why keep it?"), ("pell", "My mother kept it, and hers did. What if there's one boat? You can't know that there isn't one boat."), ("tarek", "No. You can't.")),
             (("pell", "I light it at dusk. If you're ever out there and you can't see, look for it."),)),
    "hester": ((("hester", "Daniel was on the side of the boat, mending a net. He'd got one hand in the water. I was up here, hanging out the washing. I shouted down that his tea was ready."), ("freja", "I'm sorry."), ("hester", "I walk out there on Sundays. You can still see that he's laughing. Somebody must have said something."), ("freja", "My husband was on the other side. I don't know if he's alive."),
                ("hester", "I don't know which of us has got it worse, love. I really don't.")),
               (("hester", "It's wet by his hand. I've told them, and nobody listens."),)),
    "daniel": ((("daniel", "I went out after breakfast. I was gone for a morning. Then I look up, and my wife's got grey hair, and there's a wee lass on the quay who calls me Uncle and she's taller than I am."), ("freja", "Don't you remember any of it?"), ("daniel", "Somebody said something funny. I was still laughing. And my hand was wet."),
                ("daniel", "She's had eight years of being angry with me, and I've had none. I'll have to catch up.")),
               (("daniel", "She won't let me near the boat. I don't blame her. I'm mending nets in the kitchen."),)),
    "jory": ((("jory", "I'm home. I don't know if I'm forgiven."), ("joss", "You didn't do anything wrong."), ("jory", "I pointed an arrow at you."), ("joss", "You missed."), ("jory", "I've never missed anything in my life, Joss."), ("joss", "I know.")),
             (("jory", "Bea's asked for a dog. She says that you promised."),)),
    "cadet": ((("cadet", "I was seventeen when we landed. I'm twenty-five now. I've been at sea for eight years, and I've never seen a wave."), ("joss", "Do you want to go home?"), ("cadet", "My mother thinks that I drowned. I'd like to tell her that I didn't. After that, I don't know. The captain's taught me everything I've got.")),
              (("cadet", "We grease the runners every morning. It's mostly goose fat. You get used to it."),)),
}
low.FOLK["coral"] = {
    "nerys": ((("nerys", "That's the well. It's the only sweet water between the two coasts. My grandmother's people dug it when this was the bottom of a lagoon."), ("joss", "Is everybody all right?"), ("nerys", "No. My aunt won't go outside. But the little ones are asking when they can go back and see the whale, so I suppose that they'll do."),
               ("nerys", "They kept saying that we weren't there. I talked the whole time. I thought that if I stopped, it might be true.")),
              (("nerys", "Drink as much as you like. We always gave it to anybody who asked. We still do."),)),
    "idris": ((("idris", "I'm Nerys's brother. I'm the one who opened the door to them."), ("tarek", "You were being kind."), ("idris", "I was. I'd do it again, and I hate that I would.")),
              (("idris", "Six of us take turns at the gate now. We never had a gate."),)),
    "gwen": ((("gwen", "I'm from Cardiff, before you ask. They took me in the first week. I was walking about on a stone ocean in my slippers."), ("joss", "Did Colin's people think that you were real?"), ("gwen", "They did. They said that I could come with them, and bring nobody. I told them where they could put that."), ("freja", "Good for you."), ("gwen", "I've got eight years of suppers with these people. You don't dream eight years of suppers.")),
             (("gwen", "There's fish stew. Don't ask how old the fish is. It was stone until Thursday."),)),
}
low.FOLK["wrecks"] = {
    "colin": ((("colin", "I told them. All of it, in assembly. Well. I still call it that. Nobody said anything for a very long time."), ("joss", "And then what?"), ("colin", "Ruby went out to the whale with two barrels of water and a cart, and she brought every one of those people home. She's nineteen. I'd always told her that it didn't matter."),
               ("colin", "I've written thirty letters. I don't know how to send them, or if I've any right to.")),
              (("colin", "I do the washing-up. They let me do the washing-up."),)),
    "ruby": ((("ruby", "I was eleven when we got here. I don't really remember Kettering. Everybody said that this wasn't a real place, so I never learned the names of anything."), ("joss", "That's a limpet. And that's a cormorant."), ("ruby", "Cormorant. Right. What's that one?"), ("joss", "That's just a rock."), ("ruby", "See, I wouldn't have known.")),
             (("ruby", "I've learned forty-one so far. Ask me any of them."),)),
    "dave": ((("dave", "You're the ones who hit Neil."), ("tarek", "He was wrecking ships."), ("dave", "I know. I held the lamp. I've got two kids in that boat behind me, and I told them that Dad was a fisherman."), ("freja", "What will you do now?"), ("dave", "Learn to fish, I suppose. They'll notice, otherwise.")),
             (("dave", "Anything with a hole in it is half price. That's most of it."),)),
}
low.FOLK["whitecity"] = {
    "ilse": ((("ilse", "We found a child's drawing behind a wall last spring. It's a man and a dog. There were nine hundred of us, and every one of us went to look at it, in case it was theirs."), ("freja", "Was it anybody's?"), ("ilse", "We'll never know. We hung it in the hall. He's everybody's dog now.")),
             (("ilse", "Nobody here asks how you are. It's thought to be a rather personal question."),)),
    "corwin": ((("corwin", "I've got a scar, all down here. I don't know who gave it to me. I look at people in the street, and I think, was it you? And then I think, did I give you yours?"), ("tarek", "Does that make you angry?"), ("corwin", "No. It makes me very polite.")),
               (("corwin", "The stone with the names on is round the back, by the wall. There are always fresh flowers on it, and I don't know who leaves them."),)),
    "petr": ((("petr", "I'm the mason. I've got good hands, so I must have been one before. I picked up a chisel, and they knew what to do."), ("joss", "You carved the stone. For Hugo and Wyatt and Oliver."), ("petr", "He spelled them out for me, one letter at a time. He checked it twice. I've never carved a name before. It felt like stealing something."), ("petr", "Did you know them?"), ("joss", "For one evening.")),
             (("petr", "White stone's the best for letters. It doesn't forgive you, though."),)),
    "tilda": ((("tilda", "I was nine when it happened. I don't remember being nine, and I'm not pretending."), ("joss", "What do you want to know about it?"), ("tilda", "Everything. Did we have a king? Was he nice? Did I have a brother? Nobody will say, and they look at the floor. So I'm going to start writing things down, and then the next person can just look it up.")),
              (("tilda", "It's my birthday on Friday. I might be seventeen. Nobody knows, so I picked Friday."),)),
    "lucan": ((("lucan", "The food's good. I hadn't expected that."), ("freja", "Are you all right?"), ("lucan", "I've been making a list. I know. It's everybody I can remember from Tollen. I've got a hundred and six. I don't want to cross any of them out."), ("freja", "Then don't.")),
              (("lucan", "A hundred and nine, now. It comes back at night."),)),
}
low.FOLK["greenship"] = {
    "arturo": ((("arturo", "Mind the beans! Walk on the boards!"), ("joss", "It's a garden. It's a whole garden, on a ship."), ("arturo", "She was carrying soil. Six thousand tonnes of it, for a golf course. We hit the stone, and the crew all walked away, and I thought, well, I've got soil. I was the cook."),
                ("freja", "You've been out here on your own for eight years?"), ("arturo", "Never! People come by. Everybody who's lost out here sees something green and thinks that they've gone mad, and then I give them a tomato.")),
               (("arturo", "Take a tomato. Take two. What am I going to do, sell them?"),)),
}

Place, quest_fight = low.Place, side.quest_fight
SEA = (("Scorpion", 1), ("Snapper", 1), ("Gargoyle", 1), ("Drake", 6), ("Wraith", 8), ("Young Gold Dragon", 12))
CITY = (("Gargoyle", 1), ("Skeleton", 1), ("Wraith", 5), ("Hawk", 1))


def _add(id, name, pos, text, seed, gang, talk, won, who=None, boss=None, moments=(), look="sea", weather=None, wild=SEA, reward=(0, ()), ship=True):
    low.PLACES[id] = Place(id, name, pos, text, look=look, weather=weather, foes=low.GANG2, wild=wild, hidden=True, reward=reward, region="sea",
                           fight=quest_fight(id, name, f"Keep {who} alive" if who else "Defeat all enemies", seed, gang, talk, won, who, boss, moments, look, weather))
    if ship:
        low.AFLOAT.add(id)


_add("boats", "The Hanging Boats", (128, 462), "Thirty boats on ropes, over dry stone. Something's nesting in them.", 3, ("Spider", "Hawk", "Spider", "Scorpion", "Spider"), [
    ("joss", "That's hers, at the end. The blue one."),
    ("tarek", "There's web all over it. It's as thick as rope."),
    ("freja", "And there are children's shoes under it. They've been playing in here."),
    ("joss", "How many of them?"),
    ("freja", "Two pairs. I can hear somebody breathing. Up there, in the bow. Don't call out to them."),
], (
    ("tarek", "You can come down now. It's over."),
    ("joss", "It's two boys. They've been in there since yesterday."),
    ("freja", "They had the sense to stay quiet. Somebody taught them that."),
    ("joss", "And here's the cradle. It hasn't got a scratch on it."),
), moments=((("turn", 4), [("freja", "Stay where you are, boys! Don't come out until I say your names!"), ("tarek", "You don't know their names!"), ("freja", "Then they'll stay put!")]),), look="shore", ship=False, reward=(300, ()))
_add("light", "The Dry Lighthouse", (392, 152), "It hasn't missed a night in eight years.", 5, ("Wraith", "Skeleton", "Wraith", "Gargoyle", "Skeleton", "Wraith"), [
    ("pell", "It's only when it's lit. They come up off the stone and they stand at the bottom. I think that they're looking for the way in."),
    ("joss", "Who are they?"),
    ("pell", "The ones who weren't on deck. I know some of them. That's Morris, he used to bring me eggs."),
    ("tarek", "We could put the light out."),
    ("pell", "No. They're lost, and it's a light. But they're breaking the door down, and if they get to the lamp, then it goes out for everybody."),
], (
    ("pell", "They've gone quiet. They're lying down again."),
    ("freja", "What did they want?"),
    ("pell", "To get in out of the weather. It's what I'd want."),
    ("joss", "Morris has left something on the step."),
    ("pell", "It's an egg. It's stone. Oh, Morris."),
), "Pell", moments=((("turn", 4), [("pell", "Morris! It's me! Go home, lad, you'll catch your death!"), ("joss", "Pell. He already has."), ("pell", "I know. I'm being polite.")]),), look="shore", weather=FOG, wild=(("Skeleton", 1), ("Wraith", 1), ("Gargoyle", 4)), reward=(340, ()))
_add("quarry3", "The Singing Quarry", (1136, 452), "The white stone hums if you hit it. Something's started humming back.", 7, ("Gargoyle", "Zombie", "Zombie", "Gargoyle", "Hawk"), [
    ("petr", "The best stone's at the back. I only need a small piece."),
    ("joss", "What's it for? You said that the stone was finished."),
    ("petr", "He only paid me for the names. It looks bare. I thought that they ought to have something underneath, and I don't know what to put. You do."),
    ("tarek", "Petr. Those statues weren't facing us when we came in."),
    ("petr", "We don't have any statues in here."),
], (
    ("petr", "This one. Listen to it. That's a good, clean note."),
    ("freja", "What would you put, Joss?"),
    ("joss", "Hugo was going to be a goalkeeper again. Wyatt was going to meet the weatherman. Oliver was going home to read to his dad."),
    ("petr", "That's too much for a small stone."),
    ("joss", "Then put, 'They were nearly there.'"),
), "Petr", moments=((("foes down", 2), [("petr", "I think I carved that one!"), ("tarek", "I'm sorry!"), ("petr", "Don't be! It's not my best!")]),), look="quarry", wild=CITY, reward=(340, ()), ship=False)
_add("pearl", "The Coral Mountain", (418, 512), "It was a reef. Now you need a rope for it.", 9, ("Scorpion", "Snapper", "Snapper", "Scorpion", "Snapper"), [
    ("idris", "There's a second spring up there. I've heard it running. If I can open it, then nobody ever has to fight us for the first one."),
    ("joss", "You want to give water to the people who tied you up?"),
    ("idris", "I want nobody to have a reason. That's not the same as liking them."),
    ("freja", "It's moving. The whole slope's moving."),
    ("idris", "They drink there. I didn't say that it would be easy."),
], (
    ("idris", "There! Put your hand in it! It's cold!"),
    ("tarek", "I can run that down to the village with a pipe. It's all downhill. Give me a day."),
    ("idris", "I've never been further than the well. Could I come along with you? I'd like to see what's on the other side of all this."),
    ("joss", "So would we."),
), "Idris", look="coral", reward=(360, ("pearl",)))
_add("hold", "The Flooded Hold", (418, 512), "The biggest ship at the market, and the only one that nobody goes down into.", 11, ("Zombie", "Snapper", "Zombie", "Wraith", "Snapper", "Zombie"), [
    ("ruby", "There's medicine down here. It says so on the list. We've never gone past the second deck, because of the noise."),
    ("freja", "What sort of medicine?"),
    ("ruby", "The sort that Dave's youngest needs. He's been coughing since Christmas. Colin used to say that it'd all be fine when we woke up."),
    ("joss", "There's water down here. It's up to my knees."),
    ("ruby", "There wasn't last month. What is that? Joss, what's that one called?"),
    ("joss", "Run. That one's called run."),
], (
    ("ruby", "Four boxes! They're still sealed!"),
    ("freja", "This is exactly what he needs. He'll be better by the end of the week."),
    ("ruby", "I don't want to stay here and sell bits of boats. Everybody I know is waiting to wake up. I've been awake the whole time."),
    ("joss", "Get your coat, then."),
), "Ruby", look="cave", wild=(("Zombie", 1), ("Snapper", 1), ("Wraith", 5)), reward=(360, ("watch",)))
_add("ducks", "Duck Rock", (764, 574), "Somebody's painted a duck on every stone from here to there.", 13, ("Drake", "Hawk", "Hawk", "Gargoyle", "Hawk", "Hawk"), [
    ("joss", "There's another one. That's twenty-two ducks."),
    ("dev", "Wyatt! Up here! Took you long enough, you lazy git! I've been stuck on this ledge for two days!"),
    ("freja", "Oh, no."),
    ("dev", "Who are you? Where's Wyatt? That's his map. You've got his map."),
    ("joss", "You're Dev."),
    ("dev", "Why have you got his map?"),
    ("tarek", "Behind you. On the rock. Get down!"),
], (
    ("dev", "Right. They've gone. Tell me."),
    ("joss", "It was on the Copper Hill, in the winter. There were three of them, and a man who nobody could touch. He threw the map clear. He made sure that somebody would find it."),
    ("dev", "Did he say anything?"),
    ("joss", "He talked about you all the time. He told everybody that you were the better climber."),
    ("dev", "He never. He never told me that. I've been painting these stupid ducks for eight years, so that he'd know which way I went."),
    ("joss", "It worked. We followed them."),
    ("dev", "Yeah. Well. I've got half a rope and nobody on the other end of it. Where are you lot going?"),
), "Dev", moments=((("turn", 4), [("dev", "Is he hurt? Just tell me that! Is he hurt?"), ("joss", "Dev. Please. After.")]), (("foes down", 3), [("dev", "You're not answering me."), ("freja", "No. I'm sorry."), ("dev", "Right. All right.")])), look="hills", weather=WIND, wild=(("Hawk", 1), ("Drake", 5), ("Gargoyle", 1)), reward=(300, ("dev_rope",)))
_add("reef", "The Glass Reef", (600, 642), "You can see down through the stone. There are lights.", 15, ("Young Gold Dragon", "Snapper", "Scorpion", "Snapper"), [
    ("joss", "It's like a window. There are fish in there. They're all pointing the same way."),
    ("freja", "What were they swimming away from?"),
    ("tarek", "That. The big one. With its mouth open."),
    ("joss", "It's stone, though. It's all stone."),
    ("freja", "Joss. Its eye moved."),
], (
    ("joss", "It was only waking up. I feel bad about it."),
    ("tarek", "It was going to eat you."),
    ("joss", "I'd have been hungry too, after eight years."),
), None, _named("The Golden Sleeper", "Young Gold Dragon", 1.8, 1.25), look="coral", reward=(700, ("rod3",)))
_add("ribs", "The Ship of Doors", (748, 204), "Somebody's been collecting front doors. They're all standing up, in a row.", 17, ("Zombie", "Wraith", "Ghoul", "Zombie", "Zombie"), [
    ("joss", "They're all front doors. That one's got a letterbox. That one's got a cat flap."),
    ("freja", "There aren't any houses."),
    ("tarek", "They're what was left. When the houses went. Somebody's gone round and saved the doors."),
    ("freja", "Somebody's knocking."),
    ("joss", "From which side?"),
], (
    ("freja", "It's stopped. They're just doors."),
    ("tarek", "There's a name on every one, and a place. It's good handwriting."),
    ("joss", "It's Maren's map, but made of doors. Somebody else has been counting."),
    ("freja", "There's a space at the end, and somebody's already swept it."),
), look="sea", weather=FOG, wild=(("Skeleton", 1), ("Wraith", 1), ("Ghoul", 1)), reward=(480, ("ring",)))
_add("oldroom", "The Clerk's House", (1166, 126), "A small house in a row of small houses. This one's been kept clean.", 18, ("Wraith", "Gargoyle", "Zombie", "Ghoul"), [
    ("joss", "This is where he lived? It's so ordinary."),
    ("freja", "There are two cups on the shelf. And a little one."),
    ("tarek", "The walls. Look at the walls."),
    ("joss", "It's names. It's thousands of names. They go right up over the ceiling."),
    ("freja", "None of them are crossed out."),
    ("tarek", "Somebody doesn't want us reading them."),
], (
    ("joss", "I've counted one wall. I think that there are about three thousand."),
    ("freja", "It's everybody who died here. He washed it out of the whole city, and then he wrote it all down in his own kitchen."),
    ("tarek", "So that somebody would know."),
    ("joss", "There are two at the top, in different ink. They've got the same last name. And then there's a gap next to them. He's left himself a gap."),
    ("freja", "I didn't want to feel sorry for him."),
    ("joss", "No. Me neither."),
), look="city", wild=CITY, reward=(300, ("dagger_k",)), ship=False)
_add("vault", "The Royal Store", (1166, 126), "Everything that they couldn't bear to burn.", 21, ("Gargoyle", "Minotaur", "Skeleton", "Skeleton", "Gargoyle"), [
    ("joss", "Ilse said that we could take one thing each, if we could get past the guards."),
    ("tarek", "What guards?"),
    ("freja", "I think that she meant those."),
    ("joss", "They've got no faces either."),
    ("tarek", "They don't seem to need them."),
], (
    ("freja", "There's a whole wall of wedding rings. Somebody's filed the insides, so you can't read who they were to."),
    ("joss", "And a toy horse. And a crown, and about forty chairs. They saved it all, and they don't know why any of it matters."),
    ("tarek", "They knew that it did, though. They got that far."),
    ("joss", "I don't want to take anything now."),
    ("freja", "She meant it kindly. Take the sword. Leave the horse."),
), look="library", wild=CITY, reward=(900, ("sword4",)), ship=False)
_add("crane", "The Crane on the Cliff", (1190, 566), "It's a harbour crane, six hundred feet above the harbour.", 23, ("Hawk", "Drake", "Hawk", "Hawk", "Hawk", "Ram"), [
    ("teo", "If you've come about the delivery, it's late!"),
    ("joss", "What delivery? You're on top of a cliff!"),
    ("teo", "I unload the ship. Every third month. I put the crates down, and I take the crates up, and they pay me in gold, and I don't ask. Joaquin says that I should ask."),
    ("freja", "You know Joaquin?"),
    ("teo", "He's the other person who's seen it. Everybody thinks that we drink. Can you do something about those birds? They've got my hook."),
], (
    ("teo", "Thank you. That's my lunch they had, as well."),
    ("joss", "What's in the crates?"),
    ("teo", "Going up? Food, mostly. More of it every time. Coming down, it used to be glass, and books, and these beautiful clocks. Last time, it was only the gold. There was a note. It said, 'Please send anything.'"),
    ("freja", "They're starving."),
    ("teo", "I put my lunch in. What else could I do?"),
), "Teo", look="hills", weather=WIND, wild=(("Hawk", 1), ("Drake", 5), ("Ram", 1)), reward=(420, ("rope",)), ship=False)
low.PLACES["greenship"] = Place("greenship", "The Green Ship", (646, 152), "It's got a tree on it.", "camp", region="sea", look="sea", hidden=True)
low.AFLOAT.add("greenship")
low.LANDMARK.update(boats=("ship",), light=("chapel",), quarry3=("statue",), hold=("ship",), ducks=("stones",), oldroom=("cottage",), vault=("statue",), crane=("crane",), ribs=("ship",), reef=("skull",))
low.ROADS.update({
    ("saltstair", "boats"): ((176, 430),), ("quay", "light"): ((400, 270),), ("whitecity", "quarry3"): ((1070, 370),), ("coral", "pearl"): ((470, 530),), ("wrecks", "hold"): ((470, 530),),
    ("whale", "ducks"): ((700, 520),), **{(p, "greenship"): ((560, 190),) for p in ("toll", "beacon", "knots")}, ("deck", "ribs"): ((750, 280),),
    ("whale", "reef"): ((650, 560),), ("library", "oldroom"): ((1150, 170),), ("library", "vault"): ((1150, 170),), ("thaw", "crane"): ((1060, 540),),
})

Quest = side.Quest
low.QUESTS.update({q.id: q for q in (
    Quest("boats", "The Blue Boat", "ines", "boats", "Look in the blue boat, just south of Saltstair.",
          (("ines", "Could I ask you for something? It's stupid. Jory carved a cradle for Bea, and we keep it in his grandfather's boat. It's the only thing in the house that we made together. Half his, half mine."), ("joss", "You want it where you can see it."), ("ines", "I want to put it next to my bed, and hold on to it. And there are noises in that boat.")),
          (("ines", "You found the Carter boys? Alive? Their mother's been out on the steps all night!"), ("joss", "They hid in your cradle. Well. One of them did."), ("ines", "Then it's done its job twice. Here. You look as if nobody's given you anything in a while.")), (300, ("bracelet",))),
    Quest("redhat", "The Man in the Red Hat", "maud", "", "Find out what happened to Edwin. He went north in the autumn, in a red hat. Explore along the way.",
          (("maud", "It's been nine weeks. I keep saying that he's slow, and people have started being nice to me. I don't like it when they're nice."), ("joss", "Do you want us to ask after him?"), ("maud", "I want to know. Whatever it is. I'm seventy-one, and I can stand nearly anything if I know what it is.")),
          (("maud", "You've got his hat."), ("joss", "He met a boy on the road. He's from Earth. He was sixteen when he came here, and the people who looked after him told him that we weren't real. None of us. So he didn't think that he was hurting anybody."),
           ("maud", "Oh."), ("joss", "Edwin asked him to tell you. That's nearly all that he said. He asked for it politely. And the boy remembered your name, all this time, and he didn't know why."),
           ("maud", "Does he know now? That we're real?"), ("freja", "Yes. He knows."), ("maud", "Then I'm sorry for him. I am. I'll hate him tomorrow. I've got to do something about his supper first. Edwin's. I've been keeping it."),
           ("joss", "We could stay."), ("maud", "He'd have liked you. He'd have talked your ear off. Yes. Stay a bit.")), (0, ("boots",)), steps=("explored white", "explored whale")),
    Quest("light", "Every Night at Dusk", "pell", "light", "Go with Pell to the lighthouse, out past the quay.",
          (("pell", "I don't like to bother people. But I've got visitors, at the light, and they're not well."), ("freja", "I can have a look at them."), ("pell", "I don't think that you can do much for them, love. They're dead. They're just very upset about it.")),
          (("pell", "I've put a lamp down at the bottom as well, on the rocks. So they've got something to stand round."), ("tarek", "Did they come back?"), ("pell", "They did. They just stood there. It was quite nice. Here, this was my mother's.")), (300, ("veil", "staff3"))),
    Quest("book", "The First Book", "tilda", "", "Get a line for Tilda's book from Ines and Pell in Saltstair, and from Corwin.",
          (("tilda", "I've got a blank one. I took it from the library. Well, they're all blank. I need people to put one true thing in it each. I've done mine."), ("joss", "What did you put?"), ("tilda", "'I like jam.' It's a start."), ("joss", "Who do you want to ask?"), ("tilda", "Somebody from Earth, and somebody old, and Corwin, because he says no to everything.")),
          (("tilda", "Three pages! It's got three whole pages!"), ("joss", "Four, with the jam."), ("tilda", "I'm going to read it to Ilse. She'll look at the floor. But I think that she'll listen."), ("tilda", "You can have my lucky thing. I don't know why it's lucky. I've just always had it.")), (200, ("quill",)), steps=("book ines", "book pell", "book corwin")),
    Quest("names", "Something Underneath", "petr", "quarry3", "Go with Petr to the quarry, south of the city.",
          (("petr", "That stone I did, with the three names. It isn't finished. I've been lying awake about it. Would you come up to the quarry with me?"), ("joss", "Of course we will.")),
          (("petr", "It's up. I did it this morning, before anybody was about."), ("joss", "'They were nearly there.'"), ("petr", "Somebody had already been. There was a white scarf on it. It was folded very neatly."), ("tarek", "He was here, then. Last night."), ("petr", "He'd swept it, too.")), (360, ("belt", "hammer3"))),
    Quest("pearl", "The Second Spring", "nerys", "pearl", "Go with Idris up the coral mountain, west of the village.",
          (("nerys", "My brother's going up the mountain, with or without anybody. I can't stop him. I'd feel better if there was somebody up there who could hit things."), ("tarek", "I can hit things.")),
          (("nerys", "There's water running down the street. There's a street! We didn't have a street, it was only where we walked."), ("freja", "Is he really leaving?"), ("nerys", "He's been packed since he was nine. You'll look after him. That wasn't a question.")), (360, ("light3",))),
    Quest("hold", "Below the Second Deck", "ruby", "hold", "Go down into the flooded ship with Ruby, west of the market.",
          (("ruby", "You're not scared of the dark, are you? I am, and I need to go somewhere dark."), ("freja", "What's down there?"), ("ruby", "Medicine. I can't ask anybody here. They'd say that he isn't really ill.")),
          (("dave", "Ruby told me to come. He's asleep. He's sleeping all the way through, and he's not coughing."), ("freja", "Keep giving it to him until it's finished. Even when he's better."), ("dave", "I told my boy that it doesn't matter, when he was crying. I used to say that to him. Every night.")), (360, ("light3",))),
    Quest("seeds", "Something Green", "arturo", "", "Find seeds for Arturo. Explore the Hanging Boats and the Singing Quarry.",
          (("arturo", "I've got beans, tomatoes, one fig tree and no flowers. Not one! Eight years! If you ever see any seeds, in a boat, in a wall, anywhere at all. I'd give you everything I've got."), ("joss", "What sort of flowers?"), ("arturo", "My mother had geraniums. But I'm not proud.")),
          (("arturo", "These are marigolds. And these, I don't even know what these are. They're not from Earth!"), ("joss", "Those are bellweed. They grow all over Lowbridge. My mum hated them."), ("arturo", "Then I'll put them right at the front.")), (200, ("scarf", "robe3")), steps=("explored boats", "explored quarry3")),
)})
side.GIVE["book"] = {
    "ines": (("joss", "There's a girl who's writing a book. She wants one true thing."), ("ines", "One? Let me think. 'The 28 was late, and I'm glad that it was.'"), ("joss", "Will she know what that means?"), ("ines", "No. But she'll ask somebody. That's what books are for.")),
    "pell": (("pell", "A true thing? 'You can't know that there isn't one boat.' Put that."), ("joss", "How do you spell your name?"), ("pell", "Oh, I don't need my name in it. Put, 'the man with the light'.")),
    "corwin": (("corwin", "No."), ("joss", "She said that you'd say that."), ("corwin", "It's against the law. Nobody writes anything down."), ("joss", "All right. I'll tell her."), ("corwin", "Wait. Is she going to have a page with my name on it, and nothing underneath?"), ("joss", "She's already ruled the lines."),
               ("corwin", "'I'm sorry, whoever you were.' That's all. Don't tell anybody that I said it.")),
}
side.HANDS["book"] = "Ask for a line"

GREEN = (("joss", "There's something green out there. Right out on the stone."), ("tarek", "You've had too much sun."), ("freja", "No. I can see it, too. It's got a tree."))
low.EXPLORE.update({
    "under": ((("joss", "There's a ticket office. It's got a clock in it, and the clock's going."), ("freja", "It's wound up. Somebody still comes down here and winds it."), ("tarek", "There's a rota on the wall. The last name's from Sunday.")), 120, (), None),
    "quay": ((("joss", "Edric's left his pack."), ("freja", "There's a wooden horse in it, and a wooden sheep. He's been carving them as he goes."), ("joss", "He's made two of each.")), 0, ("axe3",), None),
    "toll": (GREEN, 100, (), "greenship"), "beacon": (GREEN, 100, (), "greenship"), "knots": (GREEN, 100, (), "greenship"),
    "whale": ((("joss", "Kieran's been back at the wall. There are still eleven marks."), ("freja", "He's written something next to each one now. 'Lady, singing.' 'Had a dog.' 'Man with the red hat. Edwin. His wife is called Maud.'"), ("joss", "Oh, no. Oh, Maud."), ("tarek", "Leave it up. Somebody painted something on the tail, as well. Look."), ("joss", "It's a duck."), ("freja", "Isn't that Wyatt's duck?"), ("joss", "Wyatt's ducks had their feet wrong. This one's feet are right. And there's another one, over there.")), 90, (), "ducks"),
    "deck": ((("joss", "You can see right down from here. Through the stone. It's like glass."), ("salvador", "Don't lean out. What can you see?"), ("joss", "Lights.")), 160, (), "reef"),
    "steps3": ((("freja", "One of the kings has got something in his hand. It's a door handle."), ("joss", "There's a bit of string tied to it, and it goes off over the edge."), ("tarek", "It goes a very long way off over the edge.")), 0, ("charm",), "ribs"),
    "library": ((("maren", "I was in here for five weeks, and I talked to the books. Don't tell anybody."), ("joss", "Did they answer?"), ("maren", "One of them had a pressed flower in it. I thought that was very good manners.")), 140, (), None),
    "library bring": ((("lucan", "It's that one. The third house. He goes in with a loaf of bread, and he comes out without it."), ("joss", "You've never looked through the window?"), ("lucan", "He asked me not to.")), 140, (), "oldroom"),
    "library hand": ((("freja", "Ilse's sent a key. It's as long as my hand."), ("tarek", "And a note. 'Third arch. Please wipe your feet.'")), 140, (), "vault"),
    "tombs": ((("tarek", "He's put them all back, just as he said. He's even straightened the lids."), ("joss", "He's left the wooden horse on the smallest one.")), 220, (), None),
    "thaw": ((("joss", "There's a crane on top of that cliff. Who needs a crane up there?"), ("freja", "The hook's pointing up."), ("tarek", "That isn't how cranes work.")), 180, (), "crane"),
    "record": ((("maren", "He's left his pen."), ("joss", "Is it magic?"), ("maren", "It's a pen. The end's been chewed."), ("freja", "You can see how he held it, from where the ink's worn off. Put your hand there. It's horrible. It fits.")), 400, (), None),
    "boats": ((("freja", "There are seeds in the locker. Somebody's written 'for the front step' on the packet."), ("joss", "Arturo would cry.")), 60, (), None),
    "light": ((("joss", "He's kept every logbook. 'Dusk. Lit. No ships.' It's the same on every page."), ("tarek", "Not the last one. 'Dusk. Lit. Saw a light on the water, going the other way, and up.'")), 0, ("bracelet",), None),
    "quarry3": ((("joss", "There are flowers growing out of the rock face. Right up high."), ("freja", "They've gone to seed. Hold out your hat.")), 60, (), None),
    "pearl": ((("joss", "You can see both coasts from up here."), ("freja", "I've counted eleven pins. They're in a dead straight line."), ("tarek", "He's a soldier. Of course they are.")), 240, (), None),
    "hold": ((("tarek", "There's a crate of school chairs. Little ones."), ("joss", "Take them up to Colin."), ("freja", "Are you sure?"), ("joss", "They'll need somewhere to sit.")), 240, (), None),
    "ducks": ((("joss", "He's carved it into the rock. 'W + D. First ascent. W was late.'"), ("freja", "There's fresh paint on it. He's crossed out 'late'.")), 0, ("bow3",), None),
    "reef": ((("joss", "It was lying on something. It's a ship's bell."), ("tarek", "And the ship's pay chest.")), 800, (), None),
    "ribs": ((("freja", "There's a door from Lowbridge."), ("joss", "That's the cobbler's. He moved away. Everybody said that he'd moved away."), ("tarek", "There's a mask on the last one. It hasn't got a face."), ("joss", "Don't put it on. Freja. Freja, that's me. Why do you look like me?")), 260, (), None),
    "oldroom": ((("joss", "The bread's on the table. He's cut three slices, and he's only eaten one."), ("freja", "Leave it how it was. Shut the door quietly.")), 0, ("robe4",), None),
    "vault": ((("tarek", "There's a tiny door at the back, and it's full of children's drawings."), ("joss", "Tell Ilse. Tell her to bring Tilda.")), 0, ("shield3",), None),
    "crane": ((("joss", "There's a flag in the toolbox. It's blue, and there's a card with it. 'Wave this if you need us.'"), ("tarek", "Who's 'us'?"), ("freja", "I don't think that we should wave it until we know.")), 0, ("watch",), None),
})
