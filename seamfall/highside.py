"""Everything off the road in the High Country: the people at Halfway, their quests, and what's under the snow."""
from . import lowbridge as low
from . import side
from .rules import FOG
from .scenario import LOOKS_LIKE

LOOKS_LIKE["ivor"] = ("folk_m", "Monk")
LOOKS_LIKE["lucia"] = ("folk_f", "Beastmaster")
LOOKS_LIKE["karim"] = ("folk_m", "Cleric")
LOOKS_LIKE["stan"] = ("folk_m", "Wanderer")
LOOKS_LIKE["tom"], LOOKS_LIKE["mina"] = ("tom", ""), ("mina", "")
side.PEOPLE.update({n: (side.somebody(n, look, job), job) for n, look, job in (("Greta", "f", "Engineer"), ("Omar", "m", "Ranger"), ("Karim", "m", "Cleric"), ("Nico", "m", "Beastmaster"), ("Joaquin", "m", "Skylancer"), ("Tobias", "m", "Knight"), ("Tom", "m", "Monk"))})
LOOKS_LIKE["tom"] = ("tom", "")
side.ART["Tom"] = "tom"
side.TOUGH.update(Tom=2.4, Nico=2.2, Joaquin=2.2, Omar=2)
side.JOINS.update(sled="Nico", nest="Joaquin")

# people who are only at Halfway some of the time
low.WHEN.update({
    "ivy": lambda st: "chose safe" in st.talked or "chose know" in st.talked,
    "tobias": lambda st: "chose safe" in st.talked,
})
low.FOLK["halfway"] = {
    "ivor": ((("ivor", "You're letting the warm out."), ("joss", "We came in an hour ago."), ("ivor", "And it's still going. What do you want? There's soup."), ("tarek", "What sort of soup?"), ("ivor", "Wet.")),
             (("ivor", "Door."),)),
    "lucia": ((("lucia", "You need something carried? I run the sleds. Me and my brother Nico. We're from Valparaíso. We'd never seen snow before we got here."), ("joss", "And now you drive sleds?"), ("lucia", "I got off the boat angry and never stopped moving. It turns out that's most of the job.")),
              (("lucia", "If it fits on a sled, I can lose it in a snowdrift for you."),)),
    "karim": ((("karim", "Sit. Show me your hands. No frostbite? Good. You've no idea how happy that makes me."), ("freja", "You're a doctor."), ("karim", "I'm a dentist, from Beirut. But nobody up here has asked to see a certificate, and somebody had to start.")),
              (("karim", "Keep your feet dry. That's ninety per cent of medicine. The other ten is being believed."),)),
    "mina": ((("mina", "He's told you about the mountain, hasn't he? He makes it sound as if he knocked me over."), ("joss", "Didn't he?"), ("mina", "He sat down in the path in front of me and wouldn't move. For nine hours. In the end I was so cold that I went home."),
              ("mina", "He left me a page afterwards, with my own name on it. It was crossed out, very thin. I never worked out what it was for."), ("joss", "What did you do with it?"), ("mina", "I kept it. It seemed rude not to.")),
             (("mina", "Look after him. He looks after everybody, and he's very bad at it."),)),
    "ivy": ((("ivy", "Ivor's got me washing up. He says my name's Door."), ("joss", "Are you all right?"), ("ivy", "I'm warm, and nobody's tried to save my life since breakfast. It's lovely.")),
            (("ivy", "I've started a book of my own. It's just people I like. You're in it."),)),
    "tobias": ((("tobias", "I'm mending the sleds. They're only boats that have given up."), ("tarek", "Are you sleeping?"), ("tobias", "Like a stone. Because of what you told me.")),
               (("tobias", "If you ever need a boat, I owe you one. Or three."),)),
}
LOOKS_LIKE["greta"], LOOKS_LIKE["emil"] = ("folk_f", "Engineer"), ("folk_m", "Mage")
LOOKS_LIKE["omar"], LOOKS_LIKE["beth"] = ("folk_m", "Ranger"), ("folk_f", "Cleric")
LOOKS_LIKE["hal"], LOOKS_LIKE["rosa"] = ("folk_m", "Wanderer"), ("folk_f", "Ranger")
low.FOLK["press"] = {
    "anselm": ((("anselm", "I've stopped making the thick white. I thought I'd feel braver than this."), ("tarek", "How do you feel?"), ("anselm", "Sick. But it's my own sort of sick.")),
               (("anselm", "Feel that. That's the thin brown. You could wrap a pie in it."),)),
    "greta": ((("greta", "I run the boiler. I was a ship's engineer, out of Bremerhaven. This one's worse than the ship."), ("joss", "What's wrong with it?"), ("greta", "It's haunted, or it's the valve. I've ordered a valve.")),
              (("greta", "Don't lean on that. Or that. Lean on Emil."),)),
    "emil": ((("emil", "I used to make the black ink. You boil it for three days. It's oak galls, and iron, and something he sends in a bottle."), ("freja", "What's in the bottle?"), ("emil", "I never asked. It was always cold, even on the stove.")),
             (("emil", "I make blue now. It's only flowers. I sleep a lot better."),)),
}
low.FOLK["newhalifax"] = {
    "yusuf": ((("yusuf", "I still listen to him in the mornings. He's trying so hard."), ("joss", "Do the others know?"), ("yusuf", "I think about half of them do. They sit next to the ones who don't.")),
              (("yusuf", "I've put in three rows of tulips. If they come up, I'll name the street after her."),)),
    "omar": ((("omar", "I was a radio engineer, in Cairo. Everybody here wants the weather, so I keep the set running. I don't ask questions about it."), ("freja", "Why not?"), ("omar", "Because I know how far a signal can go. And I like it here.")),
             (("omar", "It's a good little set. It's never once let me down."),)),
    "beth": ((("beth", "I'm the mayor! There was a vote while I was out fetching water."), ("tarek", "Congratulations."), ("beth", "Don't. I've had four complaints about the seagull.")),
             (("beth", "If you meet anybody who wants to be mayor, send them over. Don't tell them why."),)),
}
low.FOLK["yellow"] = {
    "hal": ((("hal", "It's you! You're the ones who wrote! 'Go and stay with a friend.' Well, I hadn't got one, so I went next door."), ("rosa", "I'm next door."), ("hal", "And then her cousin came, and his cousin. There are thirty-one of us now."), ("joss", "All of you were on the list?"), ("hal", "Every one of us. It's the best party I've ever been to.")),
            (("hal", "We keep the door yellow, so that people can find it in the snow."),)),
    "rosa": ((("rosa", "He came on Tuesday. The one in black. He knocked, and he asked for Hal by name."), ("freja", "What did you do?"), ("rosa", "Thirty-one people went to the door. He looked at all of us, and he closed his book, and he went away."), ("tarek", "He just went away?"), ("rosa", "I don't think anybody had ever answered together before.")),
             (("rosa", "There's always a bed here. Somebody'll be in it, but they'll budge up."),)),
}
low.FOLK["busstop"] = {
    "stan": ((("stan", "You'll have to queue."), ("joss", "For what?"), ("stan", "The number seven. It's late."), ("freja", "How late?"), ("stan", "Eight years."),
              ("stan", "I know how it sounds. I was waiting for it when I got here. I had my shopping. I looked up, and the stop had come with me and the road hadn't."), ("stan", "So I come on Thursdays. You've got to have something you do on Thursdays.")),
             (("stan", "It'll be along."),)),
}

# ---- Lucia's brother
SLED_TALK = [
    ("nico", "Don't shout! They don't like shouting! Also, hello! Please help me!"),
    ("joss", "Are you Nico?"),
    ("nico", "I'm Nico. This is my sled. Those are the leopards that want to eat my sled. It's mostly cheese."),
    ("tarek", "Then give them the cheese."),
    ("nico", "I gave them the cheese! That's why there are more of them now!"),
]
SLED_WON = (
    ("nico", "You see? They only wanted dinner. I can't be angry about that."),
    ("freja", "One of them's still sitting on your sled."),
    ("nico", "That's Paloma. She's mine now. We've talked about it."),
    ("joss", "Your sister's worried sick."),
    ("nico", "Lucia's never worried. She's only loud at different speeds. Listen, can I come with you? I've run out of cheese, and I like how you fight."),
)
SLED_MOMENTS = (
    (("turn", 4), [("nico", "Good kitty! Bad kitty! Very big kitty!"), ("tarek", "Is that helping?"), ("nico", "It's helping me!")]),
    (("foes down", 2), [("nico", "Aim for the tail end! No, not my tail end!")]),
)
# ---- the hot spring
SPRING_TALK = [
    ("joss", "Ivor said there was something in his bath."),
    ("freja", "That's not something. That's a turtle the size of a cart."),
    ("tarek", "She looks comfortable."),
    ("joss", "Excuse me! Madam! You're in the bath!"),
    ("freja", "Joss, you've made her open her eyes."),
]
SPRING_WON = (
    ("joss", "Well, it's free now."),
    ("tarek", "Nobody's looking. We could get in."),
    ("freja", "We've got two hundred miles to go, there's a madman writing down our names, and it's getting dark."),
    ("tarek", "So?"),
    ("freja", "So move over."),
)
SPRING_MOMENTS = (
    (("turn", 3), [("tarek", "It's very warm, actually."), ("freja", "Tarek, get out of the bath and hit something!")]),
    (("hurt", "boss", .5), [("joss", "She's going redder."), ("freja", "So would you be, if somebody did this in your bath.")]),
)
# ---- the garden in the snow
GARDEN_TALK = [
    ("karim", "There it is. I told you. A garden, in the middle of all that."),
    ("boss", "Off the grass."),
    ("karim", "Bram, it's only me. I need six of the blue ones. There's a fever at the inn, and I've got children in the beds."),
    ("boss", "You said three, last time. Then you came back for three more."),
    ("karim", "Because three wasn't enough!"),
    ("boss", "My wife planted these. There are forty-one of them. There were sixty. I can count, Karim. I know how this ends."),
    ("joss", "Couldn't you plant some more?"),
    ("boss", "They won't grow for me. They only ever grew for her. So no. I'm sorry for the children. I am. Off the grass."),
]
GARDEN_WON = (
    ("boss", "Take them, then. Six. I'll not watch."),
    ("karim", "Bram. Look at the edge of the bed. Down there, by your boot."),
    ("boss", "That's a weed."),
    ("karim", "It's blue."),
    ("boss", "I didn't plant that."),
    ("freja", "It's seeded itself. There are five or six of them. They've been growing under the snow."),
    ("boss", "I've been standing on them. All this time, I've been guarding the other end."),
    ("boss", "Take ten. Go on. Take ten, before I think about it."),
)
GARDEN_MOMENTS = (
    (("turn", 4), [("boss", "Mind the roses!"), ("tarek", "Which ones are the roses?"), ("boss", "The ones you're on!")]),
    (("hurt", "boss", .5), [("karim", "What would Else say, Bram?"), ("boss", "She'd say give him the flowers, you old fool! That's why I'm not asking her!")]),
)
# ---- Mina's school
SCHOOL_TALK = [
    ("joss", "So this is where you teach?"),
    ("freja", "It was. Mina said they all had to leave in the middle of a lesson. It's still up on the board."),
    ("tarek", "'What I did at the weekend.' Somebody called Pip fell in a river."),
    ("joss", "Were those statues always on the roof?"),
    ("freja", "Mina never mentioned any statues."),
]
SCHOOL_WON = (
    ("joss", "That's the last one. The roof's clear."),
    ("freja", "Here's the register. Nineteen names."),
    ("tarek", "I don't like lists of names any more."),
    ("freja", "It's a different sort of list. Look. She's ticked every one. Every day, for four years. 'Here. Here. Here.'"),
    ("joss", "That's the nicest thing I've ever read."),
)
SCHOOL_MOMENTS = (
    (("turn", 5), [("tarek", "I was always bad at school."), ("freja", "Duck!"), ("tarek", "That's not what they taught us, either.")]),
)
# ---- hidden places
ROPE_TALK = [
    ("joss", "Somebody lived in here. There's a bed, and a fire, and a line of socks."),
    ("freja", "Not for a long time. It's all frozen."),
    ("tarek", "So are they. Look behind you."),
]
ROPE_WON = (
    ("joss", "There's a rope on the wall. It's been hung up as if it matters."),
    ("tarek", "It's only half of a rope. It's been cut."),
    ("freja", "There's writing scratched into the rock above it. 'Day 61. Still no sign of W. He'd have named this place by now. Going over the bridge tomorrow.'"),
    ("joss", "And there's a letter at the end of it. It's a D."),
    ("tarek", "Joss. What did Wyatt say his friend was called?"),
    ("joss", "Dev. He was called Dev. He was here. He was looking for Wyatt the whole time."),
)
HOLLOW_TALK = [
    ("tarek", "We're under the lake. I can see the sky through the ice."),
    ("joss", "It's the most beautiful thing I've ever seen."),
    ("freja", "It is. Could everybody please whisper? It's asleep."),
    ("joss", "What is?"),
]
HOLLOW_WON = (
    ("joss", "She was curled up round something."),
    ("freja", "Is it an egg?"),
    ("tarek", "It's a chest. She thought that it was an egg."),
    ("joss", "Oh, no. Now I feel awful."),
)
NEST_TALK = [
    ("joaquin", "Hey! You down there! Get under something!"),
    ("joss", "Why?"),
    ("joaquin", "Because you're on their dinner table, friend! I've been stuck up this rock since Sunday!"),
    ("tarek", "What are you doing up there?"),
    ("joaquin", "I was a pilot! I like being high up! I'm having second thoughts about it!"),
]
NEST_WON = (
    ("joaquin", "Joaquín Reyes. I flew mail planes, out of Guadalajara. I can fly anything that's got wings, and two things that hadn't."),
    ("joss", "There's nothing to fly here."),
    ("joaquin", "That's what everybody tells me. But I've been sitting on that rock for five days, looking north, and I'm telling you that I saw a ship."),
    ("freja", "The sea's the other way."),
    ("joaquin", "I didn't say it was in the sea."),
)
NEST_MOMENTS = (
    (("turn", 4), [("joaquin", "On your left! No, my left!"), ("joss", "Which way are you facing?"), ("joaquin", "Down!")]),
)
CELLAR_TALK = [
    ("joss", "Ivor never said the inn had a second cellar."),
    ("tarek", "I don't think Ivor knows."),
    ("freja", "It's old. It's much older than the inn is. Those stones are as tall as you are, Tarek."),
    ("tarek", "Who needs a door that big?"),
]
CELLAR_WON = (
    ("joss", "There's a chair at the end. I could lie down on it."),
    ("freja", "And a cup. It's the size of a bucket. Somebody big used to sit here, and have a drink, and look at that wall."),
    ("tarek", "What's on the wall?"),
    ("joss", "It's a picture of a town. It's up in the clouds."),
    ("freja", "It'll be a story. People draw all sorts of things."),
)


# ---- only in Pressgate
BOILER_TALK = [
    ("greta", "It's not the valve."),
    ("joss", "How do you know?"),
    ("greta", "The valve came. I went to fit it, and something in there looked at me."),
    ("tarek", "With what?"),
    ("greta", "I didn't stay to count them! Keep them off me, and I'll shut the steam down. And don't stand on the vents."),
]
BOILER_WON = (
    ("greta", "Got it! Listen to that. She's purring."),
    ("freja", "They only came in for the heat, the poor things."),
    ("greta", "So did I. I've been down here for six years. It's the only warm job in the valley."),
    ("joss", "The hot water runs off down that pipe. They could have it outside, couldn't they?"),
    ("greta", "You want me to build a bath for spiders."),
    ("joss", "I want you to think about it."),
)
BOILER_MOMENTS = (
    (("turn", 3), [("greta", "Vents! Everybody off the vents!"), ("tarek", "You could put up a sign!"), ("greta", "There is a sign! You're standing on it!")]),
)
# ---- only in New Halifax
SIGNAL_TALK = [
    ("omar", "There. Do you hear that? That isn't him. That's underneath him."),
    ("joss", "It sounds like somebody tapping."),
    ("omar", "It's Morse code. It's been going round and round since Tuesday. It's coming from up here somewhere."),
    ("freja", "So is that growling."),
    ("omar", "Yes. I was hoping that was the radio."),
]
SIGNAL_WON = (
    ("omar", "Here it is. It's an old field radio. Somebody's wired it to a windmill."),
    ("tarek", "What does it say?"),
    ("omar", "'D. Alive. Gone north over bridge. If you climb, follow the ducks.' Then it starts again."),
    ("joss", "Follow the what?"),
    ("omar", "Ducks. I checked it twice."),
    ("joss", "Wyatt drew ducks. He drew them on everything. Somebody out there knows that."),
    ("omar", "Shall I switch it off?"),
    ("joss", "No. Leave it on. Please leave it on."),
)
SIGNAL_MOMENTS = (
    (("turn", 4), [("omar", "It's getting stronger!"), ("freja", "The signal, or the wolves?"), ("omar", "I'd rather not say!")]),
)
# ---- only if you burned the letters
STRONG_TALK = [
    ("joss", "It's just a door in a cliff."),
    ("freja", "With smoke coming out of it. That's our smoke. It's the same flue as the Letter House."),
    ("tarek", "So this is where he keeps the old ones."),
    ("joss", "And those are what he's got looking after them."),
]
STRONG_WON = (
    ("freja", "There are shelves all the way back. It's every list he's ever made. They go back eight years."),
    ("joss", "Look at the first one. It's the very first page."),
    ("tarek", "There's only one name on it."),
    ("joss", "I can't read it. He's crossed it out so many times that it's gone through the paper."),
    ("freja", "Whose name do you cross out first?"),
)


def _named(name, breed=None, hp=1.5, size=None, art=None):
    def change(u):
        u.id, u.name = "boss", name
        if breed:
            u.breed = breed
        if art:
            u.art = art
        u.hp = u.max_hp = round(u.hp * hp)
        if size:
            u.size = size
    return change


Place, quest_fight = low.Place, side.quest_fight
SNOW = (("Ram", 1), ("Snow Leopard", 5), ("Spinewolf", 3), ("Gargoyle", 6), ("Young White Dragon", 12))
CAT, RAM = "Snow Leopard", "Ram"
STAN_BUS = "explored street"


def _add(id, name, pos, text, seed, gang, talk, won, who=None, boss=None, moments=(), look="snow", weather=None, wild=SNOW, reward=(0, ()), hidden=True, goal=None):
    goal = goal or (f"Keep {who} alive" if who else "Defeat all enemies")
    low.PLACES[id] = Place(id, name, pos, text, look=look, weather=weather, foes=low.GANG2, wild=wild, hidden=hidden, reward=reward, region="high",
                           fight=quest_fight(id, name, goal, seed, gang, talk, won, who, boss, moments, look, weather))


from .highroad import STREET_MOMENTS, STREET_TALK, STREET_WON, WHITE_MOMENTS, WHITE_TALK, WHITE_WON  # noqa: E402    two main fights that are built like these

_add("white", "The White Mile", (470, 520), "It's only a mile, if you can find the poles.", 3, (CAT, RAM, RAM, RAM, "Spinewolf", RAM), WHITE_TALK, WHITE_WON, "Tom", None, WHITE_MOMENTS, weather=FOG, reward=(240, ("scarf",)), hidden=False)
_add("street", "Where the Street Was", (930, 176), "A piece of a road from Earth. There's less of it than there used to be.", 6, ("Gargoyle", "Wraith", "Skeleton", "Skeleton", "Skeleton", "Ghoul"), STREET_TALK, STREET_WON, None, None, STREET_MOMENTS, "street",
     wild=(("Skeleton", 1), ("Ghoul", 4), ("Wraith", 7), ("Gargoyle", 6)), reward=(300, ("charm",)), hidden=False)
_add("sled", "The Lost Sled", (742, 600), "There's cheese all over the snow.", 4, (CAT, CAT, RAM, CAT, CAT, RAM), SLED_TALK, SLED_WON, "Nico", None, SLED_MOMENTS, reward=(160, ()))
_add("spring", "Ivor's Bath", (214, 268), "Hot water, straight out of the ground.", 2, ("Snapper", "Toadstool", "Snapper", "Drake", "Snapper", "Toadstool"), SPRING_TALK, SPRING_WON, None, _named("The Duchess", "Snapper", 2, 1.4), SPRING_MOMENTS, "spring",
     wild=(("Snapper", 1), ("Drake", 6), ("Bog Drake", 8)), reward=(160, ()), goal="Defeat all enemies")
_add("garden", "The Green Garden", (650, 236), "It isn't cold here. Nobody knows why.", 5, ("Thornwarden", "Nightbloom", "Treant", "Bramble", "Nightbloom", "Treant"), GARDEN_TALK, GARDEN_WON, "Karim", _named("Bram", hp=1.3, art="folk_m"), GARDEN_MOMENTS, "garden",
     wild=(("Nightbloom", 1), ("Bramble", 1), ("Treant", 8), ("Toadstool", 2)), reward=(180, ()))
_add("school", "The Empty School", (336, 524), "Nineteen small chairs, all tucked in.", 7, ("Gargoyle", "Skeleton", "Skeleton", "Gargoyle", "Wraith", "Skeleton"), SCHOOL_TALK, SCHOOL_WON, None, None, SCHOOL_MOMENTS, weather=FOG, reward=(180, ()))
low.PLACES["busstop"] = Place("busstop", "The Bus Stop", (180, 490), "A bench, a sign and one old man.", "camp", region="high", look="snow", hidden=True)
_add("rope", "The Other Half of the Rope", (880, 560), "A cave somebody tried to make nice.", 8, ("Spinewolf", "Spider", "Spinewolf", "Gargoyle", "Spider", "Spinewolf"), ROPE_TALK, ROPE_WON, look="cave", wild=(("Spinewolf", 1), ("Spider", 1), ("Scorpion", 6), ("Gargoyle", 6)), reward=(200, ("rope",)))
_add("hollow", "The Blue Hollow", (1036, 520), "You can see the sky through the ice.", 9, ("Young White Dragon", "Wraith", "Snow Leopard", "Ram", "Wraith", "Snow Leopard"), HOLLOW_TALK, HOLLOW_WON, None, _named("The Sleeper", "Young White Dragon", 1.9, 1.2), (), "cave",
     reward=(420, ("rod3",)), goal="Defeat all enemies")
_add("nest", "The Lookout Rock", (1010, 92), "It's a long way up, and a longer way down.", 10, ("Hawk", "Gargoyle", "Hawk", "Spinewolf", "Hawk", "Hawk"), NEST_TALK, NEST_WON, "Joaquin", None, NEST_MOMENTS, "hills", wild=(("Hawk", 1), ("Gargoyle", 4), ("Young Gold Dragon", 13)), reward=(200, ()))
_add("cellar", "The Second Cellar", (262, 356), "The door's four times as tall as it needs to be.", 11, ("Minotaur", "Skeleton", "Minotaur", "Gargoyle", "Skeleton", "Minotaur"), CELLAR_TALK, CELLAR_WON, look="cave", wild=(("Skeleton", 1), ("Minotaur", 5), ("Spider", 1)), reward=(300, ("hammer3",)))

_add("boiler", "The Boiler Room", (556, 540), "It's very hot, and something's tapping on the pipes.", 12, ("Spider", "Scorpion", "Spider", "Scorpion", "Spider", "Spider"), BOILER_TALK, BOILER_WON, "Greta", None, BOILER_MOMENTS, "spring",
     wild=(("Spider", 1), ("Scorpion", 5)), reward=(220, ()))
_add("signal", "The Tapping Hill", (556, 540), "Somebody's left a radio up here, and it's still talking.", 13, ("Spinewolf", "Hawk", "Spinewolf", RAM, "Hawk", "Spinewolf"), SIGNAL_TALK, SIGNAL_WON, "Omar", None, SIGNAL_MOMENTS, reward=(220, ()))
_add("strongroom", "The Strongroom", (716, 250), "A door in a cliff, with smoke coming out of it.", 17, ("Minotaur", "Wraith", "Skeleton", "Skeleton", "Skeleton", "Skeleton"), STRONG_TALK, STRONG_WON, look="cave", wild=(("Skeleton", 1), ("Wraith", 5), ("Gargoyle", 5)), reward=(420, ("tome3",)))
low.PLACES["yellow"] = Place("yellow", "The Yellow Door", (716, 250), "You can hear the singing from the road.", "camp", region="high", look="snow", hidden=True)

Quest = side.Quest
low.QUESTS.update({q.id: q for q in (
    Quest("sled", "A Brother and Some Cheese", "lucia", "sled", "Find Nico's sled, in the trees near the Ice Steps.",
          (("lucia", "My brother was supposed to be here yesterday. He's fine. He's probably fine."), ("joss", "Do you want us to look for him?"), ("lucia", "No. Yes. He went round by the Ice Steps with a whole sled of cheese, like an idiot. Tell him I'm not worried.")),
          (("lucia", "He's alive? Good. I'm going to kill him."), ("joss", "He's asked to come with us."), ("lucia", "Of course he has. Take him. He's the best person I know, and if you tell him that, I'll say you're lying.")), (200, ("boots",))),
    Quest("post", "The Late Post", "lucia", "", "Take Lucia's letters to Nell and Abel, in Lowbridge.",
          (("lucia", "You came up from Lowbridge, yes? I've got two letters that are three winters late. The pass was shut, and then I forgot, and then I was embarrassed."), ("tarek", "Who are they for?"), ("lucia", "Somebody called Nell, and somebody called Abel. Just put them in their hands. Don't say my name.")),
          (("lucia", "Were they angry?"), ("joss", "Nell's put hers up over the bar."), ("lucia", "And the other one?"), ("joss", "He read it four times. He said that he can read, now."), ("lucia", "Hm. Good. There's something in my eye. It's the snow.")), (260, ("bracelet",)), ("sled",), steps=("post nell", "post abel")),
    Quest("spring", "Something in the Bath", "ivor", "spring", "Go to the hot spring, north-west of Halfway.",
          (("ivor", "I've a hot spring up the hill. It's the only bath for fifty miles. There's something in it."), ("freja", "What sort of something?"), ("ivor", "It didn't say. I shut the door.")),
          (("ivor", "You've used it, haven't you. Your hair's wet."), ("tarek", "Sorry."), ("ivor", "I'm not complaining. You smelled like a goat. Here.")), (220, ())),
    Quest("garden", "Six Blue Flowers", "karim", "garden", "Go with Karim to the garden, north of the road.",
          (("karim", "I've got four children upstairs with a fever. There's a flower that brings it down. It grows in one place, and the man who owns it has stopped talking to me."), ("freja", "Then we'll talk to him."), ("karim", "I'd hoped you'd say that. I'd also bring a shield.")),
          (("karim", "All four of them are asking for breakfast. Do you know how good that sounds?"), ("freja", "And Bram?"), ("karim", "He came down this morning, with a pot. He says it's a loan.")), (200, ("veil",)), ("spring",)),
    Quest("school", "Nineteen Chairs", "mina", "school", "Go to the old school, south of the White Mile.",
          (("mina", "I was a teacher, before all this. We had to leave in a hurry last winter, and I left the register on my desk."), ("joss", "Do you need it?"), ("mina", "No. I know all the names. I'd just like to have it. I don't want it to be found by somebody who collects them.")),
          (("mina", "You found it. Oh, look. I used to draw a little star if somebody had been kind."), ("joss", "Pip's got a lot of stars."), ("mina", "Pip fell in the river because he was getting another boy out of it. I'll start again on Monday. Ivor says I can use the back room, if they shut the door.")), (220, ("staff_s",))),
    Quest("boiler", "It's Probably the Valve", "greta", "boiler", "Go down to the boiler room with Greta.",
          (("greta", "Are you any good with boilers?"), ("joss", "No."), ("greta", "Are you any good with things that live in boilers?"), ("tarek", "Getting better.")),
          (("greta", "I've built it. Don't say anything."), ("joss", "You built the spiders a bath!"), ("greta", "It's an overflow tank. It's got a little ramp. Take your money and go away.")), (240, ("rifle_s",))),
    Quest("signal", "Something Underneath", "omar", "signal", "Go with Omar to find where the tapping's coming from.",
          (("omar", "You've got good ears. Come here. There's something else on his channel, very quiet, underneath the weather."), ("joss", "What is it?"), ("omar", "I don't know. That's why I'm asking people with swords.")),
          (("omar", "I've tuned the set so that we can hear both of them. The weather, and then the tapping."), ("joss", "Does anybody mind?"), ("omar", "The children dance to it.")), (240, ("bow_s",))),
    Quest("seven", "The Number Seven", "stan", "", "Look for a sign of Stan's bus. Explore any piece of Earth you find.",
          (("stan", "I don't suppose you've seen a bus, on your travels? A red one. It'll say seven on the front."), ("tarek", "I think it might not be coming, sir."), ("stan", "I know that, lad. I'm not daft. I'd only like to know what happened to it. There was a driver. He used to wait for me, if I was late.")),
          (("joss", "We found it, Stan. It's up on the old street. There's nobody in it, and there's nothing broken."), ("stan", "So he got out."), ("joss", "He left the lights off and the door shut. And he'd put this on the dashboard."), ("stan", "'Back in ten minutes. Sorry, Stan.'"), ("stan", "He remembered my name."),
           ("stan", "Well. Well, there we are, then. I think I'll go in and have some soup.")), (150, ("ring",)), steps=(STAN_BUS,)),
)})
side.GIVE["post"] = {
    "nell": (("joss", "This is for you, Nell. It's a bit late."), ("nell", "It's from my sister. It's three winters old. She says that she's sorry about the business with the goat, and do I want to come for midwinter."), ("joss", "Which midwinter?"), ("nell", "Well, she didn't say. So I suppose it's the next one. I'm putting this up over the bar.")),
    "abel": (("joss", "Post for you, Abel."), ("abel", "It's my brother's writing. He must have sent it before. Before."), ("joss", "Do you want me to read it to you?"), ("abel", "No, love. I've got my glasses. I can read it myself."), ("abel", "He says the food's terrible. He says that he ought to know, because he's cooking it.")),
}
side.HANDS["post"] = "Give letter"

low.EXPLORE.update({
    "steps": ((("freja", "There are initials cut into every step. Two or three on each one."), ("joss", "All the way up?"), ("freja", "All the way. I think that everybody who climbed it cut the next one. For whoever came after."), ("tarek", "Give me the chisel.")), 0, ("axe_s",), None),
    "white": ((("joss", "There's another line of poles. It goes off that way."), ("tarek", "Where does it go?"), ("freja", "There's a sign on it. It says 'Request Stop'.")), 40, (), "busstop"),
    "sheds": ((("joss", "He's pressed flowers into some of these. Right into the paper."), ("freja", "They're in a box marked 'not for sale'."), ("tarek", "There's one for each of the people who work here. They've got their names on.")), 120, (), None),
    "night": ((("tarek", "They've left us some firewood. They hardly had any."), ("joss", "There's a tulip bulb in with it, in a sock."), ("freja", "I'll look after it.")), 0, ("mace_s",), None),
    "letters": ((("freja", "There's a back door, and a path. Somebody used to smoke out here."), ("joss", "You can see a cave from here. There's something hanging up outside it."), ("tarek", "Socks.")), 90, (), "rope"),
    "lake": ((("joss", "Come and look at this. There's a hole in the bank, and it goes down."), ("freja", "Under the ice?"), ("joss", "There's a light in it. It's blue.")), 0, ("charm",), "hollow"),
    "three": ((("tarek", "They've left their map behind. It's very bad."), ("joss", "He's drawn a duck on it."), ("freja", "Lots of people draw ducks, Joss."), ("joss", "I know. I'm only saying.")), 80, ("light2",), None),
    "three warn": ((("joss", "There's a house up there. It's got a bright yellow door."), ("freja", "I can hear singing."), ("tarek", "There's a letter pinned to the gate. It's one of ours.")), 80, ("light2",), "yellow"),
    "three burn": ((("tarek", "There's smoke coming out of that cliff."), ("freja", "It smells of ink."), ("joss", "That's our fire. That's the other end of our fire!")), 80, ("light2",), "strongroom"),
    "street": ((("joss", "It's a bus. It's a red one, and it says seven on the front."), ("freja", "The door's shut. Somebody's been very tidy."), ("tarek", "There's a note on the dashboard."), ("joss", "Oh. Oh, we need to keep that safe. That belongs to somebody.")), 0, ("gun_s",), None),
    "gate": ((("tarek", "Marit's left her spyglass on the stool."), ("joss", "You can see right up the cliff. There's somebody waving."), ("freja", "Is he waving hello, or help?"), ("joss", "He's using both arms.")), 0, (), "nest"),
    "spring": ((("freja", "The water's running away somewhere. Down there, behind the rocks."), ("tarek", "It's a tunnel. It goes back towards the inn."), ("joss", "Those steps are enormous. Who were they for?")), 60, (), "cellar"),
    "garden": ((("joss", "There's a stone under the tree. 'Else. She said it'd grow.'"), ("freja", "There's a little bag of seeds, with a label on. 'For whoever asks nicely.'"), ("joss", "He can't have seen it. Put it where he'll find it.")), 0, ("halberd_s",), None),
    "school": ((("tarek", "There's a tin in the last desk. 'Private. Pip.'"), ("joss", "We shouldn't."), ("freja", "It's got a hole in it. There are coins coming out. And a list: 'Saving up for a boat.'"), ("joss", "We'll take it back to him.")), 0, ("rod_s",), None),
    "sled": ((("joss", "There's some cheese left under the snow."), ("tarek", "It's been there for two days."), ("joss", "It's been in a fridge for two days.")), 90, (), None),
    "rope": ((("joss", "He left a map behind. He's marked every place that he'd looked."), ("freja", "There are hundreds of them."), ("tarek", "And none of them have names. He's left a gap next to each one."), ("joss", "He was saving them for Wyatt.")), 0, ("ring",), None),
    "hollow": ((("freja", "There's a boat frozen into the roof. Upside down."), ("joss", "How do you get a boat up there?"), ("tarek", "You don't. The lake came down.")), 260, (), None),
    "nest": ((("joss", "He's scratched a drawing of it, up here. His ship."), ("tarek", "It's got no sails."), ("freja", "It's got no water, either.")), 0, ("scarf",), None),
    "cellar": ((("tarek", "There's a shelf up there. I can't reach it."), ("joss", "You can't reach it?"), ("tarek", "No. It's a new feeling. Get on my shoulders.")), 320, (), None),
})
