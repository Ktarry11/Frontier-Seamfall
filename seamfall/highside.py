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
side.PEOPLE.update({n: (side.somebody(n, look, job), job) for n, look, job in (("Greta", "f", "Engineer"), ("Omar", "m", "Ranger"), ("Karim", "m", "Cleric"), ("Anselm", "m", "Engineer"), ("Yusuf", "m", "Cleric"), ("Nico", "m", "Beastmaster"), ("Joaquin", "m", "Skylancer"), ("Tobias", "m", "Knight"), ("Tom", "m", "Monk"))})
LOOKS_LIKE["tom"], LOOKS_LIKE["anselm"] = ("tom", ""), ("papermaker", "")
side.ART.update(Tom="tom", Anselm="papermaker")
side.TOUGH.update(Tom=2.4, Nico=2.2, Joaquin=2.2, Omar=2, Anselm=1.8, Yusuf=1.8)
side.JOINS.update(sled="Nico", nest="Joaquin")

# people who are only at Halfway some of the time
low.WHEN.update({
    "ivy": lambda st: "chose safe" in st.talked or "chose know" in st.talked,
    "tobias": lambda st: "chose safe" in st.talked,
})
low.FOLK["halfway"] = {
    "ivor": ((("ivor", "I was born in this inn. My father's fields were out the back. One morning I got up, and there was a road across them, and a hundred people standing on it in their nightclothes."), ("tarek", "What did you do?"), ("ivor", "I put the soup on. What else do you do? One fellow wouldn't wear his boots, because it was only a dream. He lost four toes, and then he believed it. Another one broke my brother's arm, and he laughed, because it wasn't really happening. Half of them died that first winter anyway. We didn't know how to feed them all."), ("joss", "And now?"), ("ivor", "Now I make more soup.")),
             (("ivor", "Shut the door behind you."),)),
    "lucia": ((("lucia", "My brother and I run the sleds. We're from Valparaíso. We'd never seen snow before we got here."), ("joss", "What's it like there?"), ("lucia", "It's all hills, and every house is a different colour, and you can see the sea from the kitchen."), ("joss", "I'd like to see that."), ("lucia", "So would I.")),
              (("lucia", "Everything you've eaten in this town came in on one of my sleds. So tell people to stop shooting at them."),)),
    "karim": ((("karim", "Sit. Show me your hands. No frostbite. Good."), ("freja", "You're a doctor?"), ("karim", "I was a dentist, in Beirut. There were two real doctors here, and the first winter took them both. So now it's me, and a book with pages missing."), ("freja", "I was a midwife. I'll stay and help you tonight."), ("karim", "You don't know how long I've waited for somebody to say that.")),
              (("karim", "Keep your feet dry. I've taken off eleven toes since the autumn."),)),
    "mina": ((("mina", "He sat down in the path in front of me and wouldn't move. Nine hours. I was so cold that in the end I went home."), ("joss", "And the people you were with?"), ("mina", "They stepped round him. There was a light on the ridge that night, and in the morning there wasn't anybody there."),
              ("mina", "He left me a page afterwards, with my own name on it, crossed out very thin. He wouldn't tell me what it was."), ("joss", "Have you still got it?"), ("mina", "I keep it with me. I don't know why. I think it's the reason I'm alive.")),
             (("mina", "Look after him. He looks after everybody else, and it's killing him."),)),
    "ivy": ((("ivy", "Ivor's given me a job and a room. I keep waking up and checking the door."), ("joss", "Are you all right?"), ("ivy", "No. But I'm warm, and I'm not on my own. That's more than I had last week.")),
            (("ivy", "I was eleven when the worlds joined. I hardly remember Earth now. Dad gets upset when I say that."),)),
    "tobias": ((("tobias", "I'm mending the sleds. It's good to have something to do with my hands."), ("tarek", "Are you sleeping?"), ("tobias", "For the first time in a month. Because of what you told me.")),
               (("tobias", "If you ever need a boat, come to me. I owe you more than that."),)),
}
LOOKS_LIKE["greta"], LOOKS_LIKE["emil"] = ("folk_f", "Engineer"), ("folk_m", "Mage")
LOOKS_LIKE["omar"], LOOKS_LIKE["beth"] = ("folk_m", "Ranger"), ("folk_f", "Cleric")
LOOKS_LIKE["hal"], LOOKS_LIKE["rosa"] = ("folk_m", "Wanderer"), ("folk_f", "Ranger")
low.FOLK["press"] = {
    "anselm": ((("anselm", "I've stopped making the thick white. I thought I'd feel braver than this."), ("tarek", "How do you feel?"), ("anselm", "Frightened. He hasn't been to ask why yet.")),
               (("anselm", "If it's a choice between going hungry and going back to that, I know which one I want. I only hope the others still agree in February."),)),
    "greta": ((("greta", "I run the boiler. I was a ship's engineer, out of Bremerhaven, until the worlds joined. Then I was a ship's engineer with no sea."), ("joss", "What's wrong with it?"), ("greta", "Everything. But it's the only thing between these people and the winter, so it isn't allowed to stop.")),
              (("greta", "Listen to that. As long as you can hear it, we're all right."),)),
    "emil": ((("emil", "I used to make the black ink. You boil it for three days. Oak galls, and iron, and something he sends in a bottle."), ("freja", "What's in the bottle?"), ("emil", "I never asked. It was always cold, even on the stove.")),
             (("emil", "I've still got one bottle left. I don't know how to get rid of it. I don't like to pour it on the ground."),)),
}
low.FOLK["newhalifax"] = {
    "yusuf": ((("yusuf", "I still listen to him in the mornings."), ("joss", "Do the others know?"), ("yusuf", "I think about half of them do. They sit next to the ones who don't.")),
              (("yusuf", "I've put in three rows of tulips. She'd say I've done it wrong. I hope so. I'd like to hear it."),)),
    "omar": ((("omar", "I was a radio engineer, in Cairo."), ("tarek", "Which part?"), ("omar", "Shubra. And you?"), ("tarek", "Heliopolis. I kept the water running."), ("omar", "Then you owe me for a whole summer, my friend. Sit down. Talk to me. I don't care what about.")),
             (("omar", "Everybody here wants the weather, so I keep the set going. I know how far a signal can go. I don't say anything."),)),
    "beth": ((("beth", "I was a ward sister. They asked me to run the camp, because I can count. We've got food for nineteen days."), ("tarek", "And then?"), ("beth", "Then we eat less. Nobody's dying of hunger on my ward.")),
             (("beth", "Seventeen days, now. Lucia's promised me a sled."),)),
}
low.FOLK["yellow"] = {
    "hal": ((("hal", "You're the ones who wrote to us. 'Don't be alone.' I hadn't spoken to anybody in a year. I went next door and knocked."), ("rosa", "I had a knife behind my back when I opened it."), ("hal", "Then her cousin came, with his letter, and a family from the valley. There are thirty-one of us now."), ("joss", "And all of you were on the list?"), ("hal", "Every one.")),
            (("hal", "We painted the door yellow so that people can find it in the snow."),)),
    "rosa": ((("rosa", "He came on Tuesday. The one in black. He knocked, and asked for Hal by name."), ("freja", "What did you do?"), ("rosa", "Thirty-one people went to the door. I've never been so frightened. He looked at all of us, and he closed his book, and he went away."), ("tarek", "He just went away?"), ("rosa", "I don't think he can do it if people are watching. Or he doesn't want to be seen. Either way, nobody sleeps alone here.")),
             (("rosa", "There's always room. We'll make room."),)),
}
low.FOLK["busstop"] = {
    "stan": ((("stan", "Are you waiting for the seven as well?"), ("freja", "Is there a bus here?"), ("stan", "No, love. I know there isn't. I was standing at this stop when the worlds joined. I had my wife's prescription in my pocket."),
              ("joss", "How long ago did you last have something to eat?"), ("stan", "I come on Thursdays. That's when it was. I think that if it goes back, it'll go back from here. I don't want to miss it.")),
             (("stan", "It was a Thursday. Ten past four."),)),
}

# ---- Lucia's brother
SLED_TALK = [
    ("nico", "Keep your voices down! They've been circling since last night!"),
    ("joss", "Are you Nico? Your sister sent us."),
    ("nico", "Thank God. This sled's the whole winter for Halfway. Grain, salt meat, and the medicine for the children. I couldn't leave it."),
    ("tarek", "You could have left it, and lived."),
    ("nico", "And gone home to tell them what? Here they come!"),
]
SLED_WON = (
    ("nico", "Is that all of them? I can't stop shaking."),
    ("freja", "You've been out here two nights. That's the cold. Drink this."),
    ("nico", "One of them's still here, look. She's only a cub. We've killed her mother, haven't we?"),
    ("joss", "I think so. I'm sorry."),
    ("nico", "Then she's coming with me. And I'd like to come with you, if you'll have me. I've been scared for eight years, and I was less scared standing next to you."),
)
SLED_MOMENTS = (
    (("turn", 4), [("nico", "Don't let them get behind the sled!"), ("tarek", "Stay on top of it and keep your head down!")]),
    (("foes down", 2), [("nico", "They're as hungry as we are."), ("freja", "I know. It doesn't help, does it?")]),
)
# ---- the hot spring
SPRING_TALK = [
    ("joss", "So this is why nobody's had hot water for a week."),
    ("freja", "She's nesting. Look behind her. She's come up here for the heat, like everybody else."),
    ("tarek", "Ivor's got children with frostbite. They need this."),
    ("joss", "Could we get her to move?"),
    ("freja", "Not with eggs behind her. I wouldn't move either."),
]
SPRING_WON = (
    ("joss", "It's clear. We can bring them up tonight."),
    ("tarek", "I'll run a pipe down to the inn. It's not far, and it's downhill all the way. I could do it in two days."),
    ("freja", "Is that what you used to do?"),
    ("tarek", "For fourteen years. It's the first useful thing I've built here."),
    ("freja", "Then get your boots off first, and get warm. That's an order."),
)
SPRING_MOMENTS = (
    (("turn", 3), [("tarek", "Mind the vents! That water will take your skin off!")]),
    (("hurt", "boss", .5), [("joss", "She won't back away from the eggs."), ("freja", "No. She won't.")]),
)
# ---- the garden in the snow
GARDEN_TALK = [
    ("karim", "There it is. It's the only green thing for a hundred miles."),
    ("boss", "That's far enough, Karim."),
    ("karim", "Bram, I need six of the blue ones. I've got four children with a fever, and one of them stopped drinking this morning."),
    ("boss", "You said three, last time. Then you came back for three more."),
    ("karim", "Because three wasn't enough, and the girl died."),
    ("boss", "My wife planted these. There were sixty, and there are forty-one. When they're gone, there's nothing left of her."),
    ("joss", "Couldn't you grow some more?"),
    ("boss", "They won't grow for me. I've tried for two years. I'm sorry for the children. I am. But I can't do it again."),
]
GARDEN_WON = (
    ("boss", "Take them, then. I won't watch."),
    ("karim", "Bram. Look at the edge of the bed. Down there, by your boot."),
    ("boss", "That's a weed."),
    ("karim", "It's blue."),
    ("boss", "I didn't plant that."),
    ("freja", "It's seeded itself. There are five or six of them, growing under the snow."),
    ("boss", "Two years. I've been standing guard over the old ones, and I never once looked down."),
    ("boss", "Take ten. Take what you need. She'd have given them to you the first time you asked."),
)
GARDEN_MOMENTS = (
    (("turn", 4), [("boss", "Get away from that bed!"), ("karim", "There are children dying, Bram!"), ("boss", "I know! Don't you think I know?")]),
    (("hurt", "boss", .5), [("karim", "What would Else say, if she could see this?"), ("boss", "Don't. Don't you use her name.")]),
)
# ---- Mina's school
SCHOOL_TALK = [
    ("joss", "This is where Mina used to teach?"),
    ("freja", "Until last winter. They had to leave in the middle of a lesson. It's still up on the board."),
    ("tarek", "'Where were you when the worlds joined?' They've all written an answer."),
    ("joss", "Were those statues always on the roof?"),
    ("freja", "No. Get away from the windows."),
]
SCHOOL_WON = (
    ("joss", "That's the last of them."),
    ("freja", "Here's the register. Nineteen names."),
    ("tarek", "I don't like lists of names any more."),
    ("freja", "This one's different. She's ticked them off every morning, for four years. It only says that they're here."),
    ("joss", "Half of these are Earth names, and half of them are ours. I never saw a list like that when I was at school."),
)
SCHOOL_MOMENTS = (
    (("turn", 5), [("joss", "They got all nineteen children out past these things?"), ("freja", "Mina did. On her own.")]),
)
# ---- hidden places
ROPE_TALK = [
    ("joss", "Somebody lived in here. There's a bed, and a fire pit."),
    ("freja", "Not for a long time. It's all frozen."),
    ("tarek", "We're not alone. Behind you."),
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
    ("tarek", "We're under the lake. That's the sky, through the ice."),
    ("joss", "I've lived here all my life, and I never knew that this was here."),
    ("freja", "Quiet. Look at the back wall. It's breathing."),
    ("joss", "Oh, no."),
]
HOLLOW_WON = (
    ("joss", "She was curled up round something."),
    ("freja", "Is it an egg?"),
    ("tarek", "No. It's a chest. She must have thought it was one."),
    ("joss", "How long do you think she's been keeping it warm?"),
)
NEST_TALK = [
    ("joaquin", "You down there! Get under cover! They hunt this rock!"),
    ("joss", "Are you hurt?"),
    ("joaquin", "My leg. I've been up here five days. I had a friend with me, but he tried to climb down."),
    ("tarek", "Stay where you are. We're coming up."),
    ("joaquin", "They're coming back! Get down!"),
]
NEST_WON = (
    ("joaquin", "Joaquín Reyes. I flew mail planes, out of Guadalajara. Thank you. I'd stopped thinking that anybody would come."),
    ("freja", "It's broken, but it's clean. What were you doing up here?"),
    ("joaquin", "Looking north. People said that there was something out there, and nobody believed them. I saw it on the second day. It was a ship."),
    ("freja", "The sea's the other way."),
    ("joaquin", "It wasn't in the sea."),
)
NEST_MOMENTS = (
    (("turn", 4), [("joaquin", "On your left! They always come out of the sun!"), ("joss", "Keep calling them out!")]),
)
CELLAR_TALK = [
    ("joss", "Ivor never said that the inn had a second cellar."),
    ("tarek", "I don't think he knows."),
    ("freja", "It's much older than the inn. Look at the size of those stones."),
    ("tarek", "Who needs a door that big?"),
]
CELLAR_WON = (
    ("joss", "There's a chair at the end. Three of us could sit on it."),
    ("freja", "And a cup the size of a bucket. Somebody used to sit here on their own, and look at that wall."),
    ("tarek", "What's on the wall?"),
    ("joss", "It's a picture of a town, up in the clouds. My gran used to tell me stories about that."),
    ("freja", "Did she say what happened to it?"),
)


# ---- only in Pressgate
BOILER_TALK = [
    ("greta", "The steam's been dropping for three days. If this boiler goes out, forty people freeze."),
    ("joss", "What's wrong with it?"),
    ("greta", "Something's living in the pipes. It got my apprentice's arm. He's seventeen."),
    ("tarek", "I know pipes. What do you need?"),
    ("greta", "Ten minutes at that valve, with nothing trying to kill me. And stay off the vents."),
]
BOILER_WON = (
    ("greta", "That's it. Pressure's coming up. They'll have heat in an hour."),
    ("freja", "They only came in to get warm."),
    ("greta", "So did I. I was a ship's engineer. I walked in here half dead, eight years ago, and they gave me a job and a bed."),
    ("joss", "Would you go home, if you could?"),
    ("greta", "I used to say yes before people had finished asking. Now I think about who'd look after the boiler."),
)
BOILER_MOMENTS = (
    (("turn", 3), [("greta", "Vents! Get clear of the vents!"), ("tarek", "How long between them?"), ("greta", "Not long enough!")]),
)
# ---- only in New Halifax
SIGNAL_TALK = [
    ("omar", "There. Do you hear that? That isn't him. That's underneath him."),
    ("joss", "It sounds like somebody tapping."),
    ("omar", "It's Morse code. It's been going round and round since Tuesday, and it's coming from up here."),
    ("freja", "So is that growling."),
    ("omar", "Then stay close to me. I need to know what it says."),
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
    (("turn", 4), [("omar", "It's getting stronger! It's just over that rise!"), ("freja", "Then keep behind us until we get there!")]),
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
_add("sled", "The Lost Sled", (742, 600), "There's a sled in the trees, and something's circling it.", 4, (CAT, CAT, RAM, CAT, CAT, RAM), SLED_TALK, SLED_WON, "Nico", None, SLED_MOMENTS, reward=(160, ()))
_add("spring", "Ivor's Bath", (214, 268), "The only hot water for fifty miles.", 2, ("Snapper", "Toadstool", "Snapper", "Drake", "Snapper", "Toadstool"), SPRING_TALK, SPRING_WON, None, _named("Old Shellback", "Snapper", 2, 1.4), SPRING_MOMENTS, "spring",
     wild=(("Snapper", 1), ("Drake", 6), ("Bog Drake", 8)), reward=(160, ()), goal="Defeat all enemies")
_add("garden", "The Green Garden", (650, 236), "It isn't cold here. Nobody knows why.", 5, ("Thornwarden", "Nightbloom", "Treant", "Bramble", "Nightbloom", "Treant"), GARDEN_TALK, GARDEN_WON, "Karim", _named("Bram", hp=1.3, art="folk_m"), GARDEN_MOMENTS, "garden",
     wild=(("Nightbloom", 1), ("Bramble", 1), ("Treant", 8), ("Toadstool", 2)), reward=(180, ()))
_add("school", "The Empty School", (336, 524), "Nineteen small chairs, all tucked in.", 7, ("Gargoyle", "Skeleton", "Skeleton", "Gargoyle", "Wraith", "Skeleton"), SCHOOL_TALK, SCHOOL_WON, None, None, SCHOOL_MOMENTS, weather=FOG, reward=(180, ()))
low.PLACES["busstop"] = Place("busstop", "The Bus Stop", (180, 490), "A bench, a sign and one old man.", "camp", region="high", look="snow", hidden=True)
_add("rope", "The Other Half of the Rope", (880, 560), "Somebody lived in this cave, for a while.", 8, ("Spinewolf", "Spider", "Spinewolf", "Gargoyle", "Spider", "Spinewolf"), ROPE_TALK, ROPE_WON, look="cave", wild=(("Spinewolf", 1), ("Spider", 1), ("Scorpion", 6), ("Gargoyle", 6)), reward=(200, ("rope",)))
_add("hollow", "The Blue Hollow", (1036, 520), "You can see the sky through the ice.", 9, ("Young White Dragon", "Wraith", "Snow Leopard", "Ram", "Wraith", "Snow Leopard"), HOLLOW_TALK, HOLLOW_WON, None, _named("The Sleeper", "Young White Dragon", 1.9, 1.2), (), "cave",
     reward=(420, ("rod3",)), goal="Defeat all enemies")
_add("nest", "The Lookout Rock", (1010, 92), "It's a long way up, and a longer way down.", 10, ("Hawk", "Gargoyle", "Hawk", "Spinewolf", "Hawk", "Hawk"), NEST_TALK, NEST_WON, "Joaquin", None, NEST_MOMENTS, "hills", wild=(("Hawk", 1), ("Gargoyle", 4), ("Young Gold Dragon", 13)), reward=(200, ()))
_add("cellar", "The Second Cellar", (262, 356), "The door's four times as tall as it needs to be.", 11, ("Minotaur", "Skeleton", "Minotaur", "Gargoyle", "Skeleton", "Minotaur"), CELLAR_TALK, CELLAR_WON, look="cave", wild=(("Skeleton", 1), ("Minotaur", 5), ("Spider", 1)), reward=(300, ("hammer3",)))

_add("boiler", "The Boiler Room", (556, 540), "It's the only thing keeping the town warm, and something's got into it.", 12, ("Spider", "Scorpion", "Spider", "Scorpion", "Spider", "Spider"), BOILER_TALK, BOILER_WON, "Greta", None, BOILER_MOMENTS, "spring",
     wild=(("Spider", 1), ("Scorpion", 5)), reward=(220, ()))
_add("signal", "The Tapping Hill", (556, 540), "Somebody's left a radio up here, and it's still talking.", 13, ("Spinewolf", "Hawk", "Spinewolf", RAM, "Hawk", "Spinewolf"), SIGNAL_TALK, SIGNAL_WON, "Omar", None, SIGNAL_MOMENTS, reward=(220, ()))
_add("strongroom", "The Strongroom", (716, 250), "A door in a cliff, with smoke coming out of it.", 17, ("Minotaur", "Wraith", "Skeleton", "Skeleton", "Skeleton", "Skeleton"), STRONG_TALK, STRONG_WON, look="cave", wild=(("Skeleton", 1), ("Wraith", 5), ("Gargoyle", 5)), reward=(420, ("tome3",)))
low.PLACES["yellow"] = Place("yellow", "The Yellow Door", (716, 250), "You can hear the singing from the road.", "camp", region="high", look="snow", hidden=True)

Quest = side.Quest
low.QUESTS.update({q.id: q for q in (
    Quest("sled", "The Winter Sled", "lucia", "sled", "Find Nico's sled, in the trees near the Ice Steps.",
          (("lucia", "My brother should have been back yesterday. He's got the whole town's winter on that sled."), ("joss", "Which way did he come?"), ("lucia", "Round by the Ice Steps. I'd go myself, but if I don't come back either, there's nobody left who knows the roads. Please.")),
          (("lucia", "He's alive. He's really alive?"), ("joss", "He's asked to come with us."), ("lucia", "He's all the family I've got on this side. So you bring him back. Do you hear me? You bring him back.")), (200, ("boots",))),
    Quest("post", "The Late Post", "lucia", "", "Take Lucia's letters to Nell and Abel, in Lowbridge.",
          (("lucia", "You came up from Lowbridge, yes? I've got two letters that are three winters late. They were in a bag we found in the snow, with the man who was carrying them."), ("tarek", "Who are they for?"), ("lucia", "Somebody called Nell, and somebody called Abel. He died trying to get them there. Somebody ought to finish it.")),
          (("lucia", "Did you find them?"), ("joss", "Nell's put hers up over the bar."), ("lucia", "And the other one?"), ("joss", "He read it four times. He said that he can read, now."), ("lucia", "Good. His name was Wendell, the man with the bag. I'll go up and tell him.")), (260, ("bracelet",)), ("sled",), steps=("post nell", "post abel")),
    Quest("spring", "Hot Water", "ivor", "spring", "Go to the hot spring, north-west of Halfway.",
          (("ivor", "There's a hot spring up the hill. It's how we thaw people out. Something moved into it last week, and it put two of my lads in bed."), ("freja", "How many frostbite cases have you got?"), ("ivor", "Nine. Four of them are children.")),
          (("ivor", "They're up there now. The little ones were laughing. I haven't heard that since the autumn."), ("tarek", "I've drawn you a plan for a pipe. You won't have to carry anybody up the hill."), ("ivor", "You keep your money in this town. You hear me? Here.")), (220, ())),
    Quest("garden", "Six Blue Flowers", "karim", "garden", "Go with Karim to the garden, north of the road.",
          (("karim", "I've got four children upstairs with a fever. There's a flower that brings it down. It grows in one place, and the man who owns it won't give me any more."), ("freja", "Then we'll talk to him."), ("karim", "I've talked to him. Bring your shield.")),
          (("karim", "All four of them are asking for breakfast. Do you know how good that sounds?"), ("freja", "And Bram?"), ("karim", "He came down this morning, with a pot of them. He sat with the smallest one all day.")), (200, ("veil",)), ("spring",)),
    Quest("school", "Nineteen Names", "mina", "school", "Go to the old school, south of the White Mile.",
          (("mina", "I was a teacher, before all this. We had to leave in a hurry last winter, and I left the register on my desk."), ("joss", "Do you need it?"), ("mina", "No. I know all the names. I'd just like to have it. I don't want it to be found by somebody who collects them.")),
          (("mina", "You found it. Oh, look. I used to draw a little star if somebody had been kind."), ("joss", "Pip's got a lot of stars."), ("mina", "Pip fell in the river because he was getting another boy out of it. I'll start again on Monday. Ivor says I can use the back room.")), (220, ("staff_s",))),
    Quest("boiler", "Keeping Warm", "greta", "boiler", "Go down to the boiler room with Greta.",
          (("greta", "You carry weapons. I need somebody who can use them. There's something in my boiler room, and the town's got about two days of heat left."), ("tarek", "Show us.")),
          (("greta", "She's held steady all night. My apprentice is going to keep the arm, your healer says."), ("freja", "He asked when he could come back to work."), ("greta", "Of course he did. Here. It isn't much. Nobody's ever earned it more.")), (240, ("rifle_s",))),
    Quest("signal", "Something Underneath", "omar", "signal", "Go with Omar to find where the tapping's coming from.",
          (("omar", "You've got good ears. Come here. There's something else on his channel, very quiet, underneath the weather."), ("joss", "What is it?"), ("omar", "I don't know. But nobody's supposed to be able to send on that channel except him.")),
          (("omar", "I've tuned the set so that we can hear both of them. The weather, and then the tapping."), ("joss", "Does anybody mind?"), ("omar", "No. It's somebody else who's still alive out there. We could do with that.")), (240, ("bow_s",))),
    Quest("seven", "The Number Seven", "stan", "", "Look for a sign of Stan's bus. Explore any piece of Earth you find.",
          (("stan", "If you find a red bus on your travels, with a seven on the front, would you tell me? I know it isn't coming. I'd only like to know what happened to them."), ("tarek", "Who was on it?"), ("stan", "The driver. He always waited, if I was late. And my neighbour, and her little boy. I could see them through the window, and then I couldn't.")),
          (("joss", "We found it, Stan. It's up on the old street. There's nobody in it, and there's nothing broken."), ("stan", "So he got out."), ("joss", "He left the lights off and the door shut. And he'd put this on the dashboard."), ("stan", "'Back in ten minutes. Sorry, Stan.'"), ("stan", "He remembered my name."),
           ("stan", "Then they got off. They were all right. Eight years, I've wondered. I think I'd like to go in and get warm now.")), (150, ("ring",)), steps=(STAN_BUS,)),
)})
side.GIVE["post"] = {
    "nell": (("joss", "This is for you, Nell. It's a bit late."), ("nell", "It's from my sister. It's three winters old. She says that her village is half in and half out of an Earth town, and they're all getting on with it, and do I want to come for midwinter."), ("joss", "You should go."), ("nell", "I thought she'd died, Joss. I'm putting this up over the bar.")),
    "abel": (("joss", "Post for you, Abel."), ("abel", "It's my brother's writing. He must have sent it before. Before."), ("joss", "Do you want me to read it to you?"), ("abel", "No, love. I've got my glasses. I can read it myself."), ("abel", "He says it's nearly over, and he'll be home for the apples.")),
}
side.HANDS["post"] = "Give letter"

low.EXPLORE.update({
    "steps": ((("freja", "There are initials cut into every step. Two or three on each one."), ("joss", "All the way up?"), ("freja", "All the way. I think that everybody who climbed it cut the next one. For whoever came after."), ("tarek", "Then let's do ours.")), 0, ("axe_s",), None),
    "white": ((("freja", "There's a hat on that pole. A red one. It's hand-knitted."), ("joss", "Maud's husband has got a red hat."), ("tarek", "It hasn't blown there. Somebody's hung it up. And there's a line scratched on the wood, under it. Just the one line."), ("joss", "There's another line of poles. It goes off that way."), ("tarek", "Where does it go?"), ("freja", "There's a sign on it. It says 'Request Stop'.")), 40, (), "busstop"),
    "sheds": ((("joss", "He's pressed flowers into some of these. Right into the paper."), ("freja", "They're in a box marked 'not for sale'."), ("tarek", "There's one for each of the people who work here. They've got their names on.")), 120, (), None),
    "night": ((("tarek", "They've left us some firewood. They hardly had any."), ("joss", "There's a tulip bulb in with it, in a sock."), ("freja", "I'll look after it.")), 0, ("mace_s",), None),
    "letters": ((("freja", "There's a back door, and a path. Somebody used to smoke out here."), ("joss", "You can see a cave from here. There's something hanging up outside it."), ("tarek", "It looks like washing.")), 90, (), "rope"),
    "lake": ((("joss", "Come and look at this. There's a hole in the bank, and it goes down."), ("freja", "Under the ice?"), ("joss", "There's a light in it. It's blue.")), 0, ("charm",), "hollow"),
    "three": ((("tarek", "They had a fire here. There were five places round it, and only three of them have been slept in."), ("joss", "They laid the other two out anyway."), ("freja", "People do that. I did it for a year.")), 80, ("light2",), None),
    "three warn": ((("joss", "There's a house up there. It's got a bright yellow door."), ("freja", "I can hear singing."), ("tarek", "There's a letter pinned to the gate. It's one of ours.")), 80, ("light2",), "yellow"),
    "three burn": ((("tarek", "There's smoke coming out of that cliff."), ("freja", "It smells of ink."), ("joss", "That's our fire. That's the other end of our fire!")), 80, ("light2",), "strongroom"),
    "street": ((("joss", "It's a bus. It's a red one, and it says seven on the front."), ("freja", "The door's shut. Somebody's been very tidy."), ("tarek", "There's a note on the dashboard."), ("joss", "Oh. Oh, we need to keep that safe. That belongs to somebody.")), 0, ("gun_s",), None),
    "gate": ((("tarek", "Marit's left her spyglass on the stool."), ("joss", "You can see right up the cliff. There's somebody waving."), ("freja", "He's using both arms. That's somebody in trouble.")), 0, (), "nest"),
    "spring": ((("freja", "The water's running away somewhere. Down there, behind the rocks."), ("tarek", "It's a tunnel. It goes back towards the inn."), ("joss", "Those steps are enormous. Who were they for?")), 60, (), "cellar"),
    "garden": ((("joss", "There's a stone under the tree. 'Else. She said it'd grow.'"), ("freja", "There's a little bag of seeds, with a label on. 'For whoever asks nicely.'"), ("joss", "He can't have seen it. Put it where he'll find it.")), 0, ("halberd_s",), None),
    "school": ((("tarek", "There's a tin in the last desk. 'Private. Pip.'"), ("joss", "We shouldn't."), ("freja", "It's got a hole in it. There are coins coming out. And a list: 'Saving up for a boat.'"), ("joss", "We'll take it back to him.")), 0, ("rod_s",), None),
    "sled": ((("joss", "There's a sack of grain he missed, under the snow."), ("tarek", "That's a week's bread for somebody."), ("freja", "Put it on the sled. And take the money he dropped back to his sister.")), 90, (), None),
    "rope": ((("joss", "He left a map behind. He's marked every place that he'd looked."), ("freja", "There are hundreds of them."), ("tarek", "And none of them have names. He's left a gap next to each one."), ("joss", "He was saving them for Wyatt.")), 0, ("ring",), None),
    "hollow": ((("freja", "There's a boat frozen into the roof. Upside down."), ("joss", "How do you get a boat up there?"), ("tarek", "You don't. The lake came down.")), 260, (), None),
    "nest": ((("joss", "He's scratched a drawing of it, up here. His ship."), ("tarek", "It's got no sails."), ("freja", "It's got no water, either.")), 0, ("scarf",), None),
    "cellar": ((("tarek", "There's a shelf up there, and even I can't reach it. Get on my shoulders."), ("joss", "There's money. It's as big as plates. And a child's shoe. It's the size of my arm."), ("freja", "There's a pair of dice. They're as big as my head, and one of them's only got sixes on it."), ("joss", "So that's how you get to be a giant.")), 320, (), None),
})
