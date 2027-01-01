"""The rest of Chapter 2's main road: over the White Mile, through Halfway, and on to the bridge.

Everybody up here is frightened of the same man, and each of them has found a different way to live with it."""
from . import lowbridge as low
from .chapter1 import OTHERS, chapter_fight
from .rules import FOG, WIND
from .scenario import LOOKS_LIKE

# people with a reason: id -> (name, art), and the class they fight as
for who, name, art, job in (("anselm", "Anselm", "papermaker", "Engineer"), ("yusuf", "Yusuf", "folk_m", "Cleric"), ("percy", "Percy", "folk_m", "Hourwright"), ("tobias", "Tobias", "folk_m", "Knight"),
                            ("cal", "Cal", "folk_m", "Knight"), ("mateo", "Mateo", "folk_m", "Ranger"), ("sami", "Sami", "folk_m", "Engineer"), ("marit", "Marit", "folk_f", "Oathbearer")):
    OTHERS[who] = name, art
    LOOKS_LIKE[who] = (art, "" if art == "papermaker" else job)
LOOKS_LIKE["ivy"] = ("folk_f", "Cleric")

# ---- the White Mile
WHITE_TALK = [
    ("tom", "Halfway's just across there. It's only a mile."),
    ("tarek", "I can't see a mile. I can't see my feet."),
    ("tom", "That's why they call it the White Mile. You follow the poles. There's a pole every twenty steps."),
    ("joss", "Where's the next pole?"),
    ("tom", "It was there yesterday."),
    ("pasang", "Everybody stop. Don't talk. Something's walking when we walk."),
    ("freja", "How many?"),
    ("pasang", "Enough. Tom, get in the middle and stay there."),
]
WHITE_MOMENTS = (
    (("turn", 4), [("tom", "I've found a pole!"), ("joss", "Is it standing up?"), ("tom", "No!")]),
    (("foes down", 2), [("tarek", "They're hungry. Look at their ribs."), ("freja", "Then let them go if they run.")]),
)
WHITE_WON = (
    ("tom", "Lights! Look, that's the inn!"),
    ("joss", "It was right there the whole time."),
    ("pasang", "It usually is. Most people lie down a hundred steps from the door."),
    ("freja", "Is that true?"),
    ("pasang", "Yes. So I always walk a hundred more. That's the whole secret. People think there's another one."),
)
HALFWAY = [
    ("ivor", "Door! Shut the door! Were you born in a field?"),
    ("joss", "Nearly."),
    ("ivor", "Six of you. And Tom, who owes me for a window. Sit down. It's soup. It's always soup."),
    ("mina", "Pasang?"),
    ("joss", "Do you two know each other?"),
    ("mina", "He turned me round on a mountain once. I was furious with him. Hello, you."),
    ("pasang", "Hello, Mina. You look well."),
    ("mina", "I am well. That's what's so annoying about it."),
]

# ---- if you told people the truth: the Drying Sheds
SHEDS_TALK = [
    ("anselm", "That's close enough. That's forty thousand sheets drying in there, and one spark would do it."),
    ("fiona", "Morning, Anselm. This is the man who makes it."),
    ("anselm", "I make paper. I don't make what goes on it."),
    ("joss", "People die when he writes on it!"),
    ("anselm", "I know that. I can read. My own cousin was on a sheet I'd pressed myself."),
    ("tarek", "Then why do you still sell it to him?"),
    ("anselm", "There were forty people starving in this valley before he came. He pays at the start of the month, and he's never once been late. You tell me which forty to send home."),
    ("freja", "We only want to know where it goes."),
    ("anselm", "And if I tell you, he stops buying. So no. I'm sorry. I've got the whole shift behind me, and they've all got children."),
]
SHEDS_MOMENTS = (
    (("turn", 4), [("anselm", "Mind the racks! That's a week's work!"), ("tarek", "I'm being careful!"), ("anselm", "You're the size of a barn!")]),
    (("hurt", "anselm", .5), [("fiona", "Nobody wants to shut you down, Anselm!"), ("anselm", "You've said that at every place you ever shut down, I'll bet!"), ("fiona", "Aye, well. That's fair.")]),
)
SHEDS_WON = (
    ("anselm", "Enough. Put the poles down, all of you. Nobody's getting hurt for a stack of paper."),
    ("joss", "We're not going to burn it."),
    ("anselm", "You're not?"),
    ("joss", "You've got forty people to feed."),
    ("fiona", "They wrap bread in paper, you know. And books. Somebody in Lowbridge would take ten thousand sheets by spring."),
    ("anselm", "Would they? Nobody's ever asked me for anything but the thick white."),
    ("anselm", "It goes to the Letter House. It's down the valley, past the crooked tree. They copy things out there. I've never gone in. I told myself that I didn't want to know."),
    ("freja", "And now?"),
    ("anselm", "Now I know. I think I knew already."),
)

# ---- if you kept Walter's secret: the Long Night
NIGHT_TALK = [
    ("yusuf", "Good evening. Please, come to the fire. We heard that you've been to the house."),
    ("joss", "Who told you that?"),
    ("yusuf", "Nobody did. You came down from there, and you won't look at the radio."),
    ("yusuf", "My name's Yusuf. I drove a taxi in Halifax for eleven years. The real one. There are sixty of us now. We're walking to the place where the voice comes from."),
    ("freja", "You're from Halifax?"),
    ("yusuf", "My wife has a flower shop on the corner by the park. Every day he tells me whether she'll put the buckets outside. Do you understand? So I only need you to say that it's true."),
    ("joss", "It's a long walk, Yusuf. People die on it."),
    ("yusuf", "That isn't what I asked you."),
    ("tarek", "We can't take sixty people over that pass."),
    ("yusuf", "Then we'll take the map, and we'll take ourselves. I'm sorry. I'd have liked to be friends."),
]
NIGHT_MOMENTS = (
    (("turn", 4), [("yusuf", "You could simply say it! One word!"), ("joss", "I don't want to lie to you!"), ("yusuf", "Then you've already told me something!")]),
    (("hurt", "yusuf", .5), [("freja", "What sort of flowers?"), ("yusuf", "What?"), ("freja", "In the shop. What sort does she sell?"), ("yusuf", "Tulips. In April it's all tulips.")]),
)
NIGHT_WON = (
    ("yusuf", "All right. We won't follow you. I'm too old to run at people with spears."),
    ("joss", "He's a good man. The one on the radio. He really does want it to be sunny for you."),
    ("yusuf", "That's a strange thing to say about a weatherman."),
    ("joss", "Yes."),
    ("yusuf", "I've driven a lot of people home from hospitals. They all say something like that, when they don't want to say the other thing."),
    ("yusuf", "I won't tell the others. Not tonight. They're singing."),
    ("freja", "What will you do?"),
    ("yusuf", "Stay the winter. Plant something. There's a place down the valley that they call the Letter House. They came and asked for all of our names. I didn't like how neatly they wrote them. You should go and look."),
)

# ---- the Letter House
LETTERS_TALK = [
    ("pasang", "Let me go in first."),
    ("joss", "Why?"),
    ("pasang", "I'm quiet."),
    ("percy", "Deliveries round the back, please! Oh. You're not a delivery. Well, one of you is."),
    ("pasang", "We've never met."),
    ("percy", "Haven't we? No. No, I see. My mistake. I see so many people."),
    ("freja", "What is this place?"),
    ("percy", "It's an office. Nine till five, with a stove and a half-day on Friday. A list comes in, and we make six good copies of it, and they go out."),
    ("tarek", "Lists of names."),
    ("percy", "We don't write the names, sir. We only copy them."),
    ("joss", "Do you know what happens to them?"),
    ("percy", "We've asked not to be told. It was a whole meeting. I'm afraid I can't let you touch the files. I did sign something."),
]
LETTERS_MOMENTS = (
    (("turn", 4), [("percy", "Please don't bleed on the G's!"), ("tarek", "Whose blood is it?"), ("percy", "I don't mind whose it is!")]),
    (("hurt", "percy", .5), [("joss", "There's a name on your sleeve! It's come off on your sleeve!"), ("percy", "It washes out."), ("joss", "Does it?"), ("percy", "No. No, it doesn't, actually.")]),
)
LETTERS_WON = (
    ("percy", "I was a clerk at the passport office. I liked it. People came in with nothing, and went out able to go anywhere."),
    ("percy", "I thought this was the same sort of thing. I thought that for about a week."),
    ("freja", "How long have you been here?"),
    ("percy", "Six years."),
    ("joss", "How many are waiting to go out?"),
    ("percy", "Two hundred and twelve. They're in the blue trays. They go on Friday."),
    ("percy", "I'm going to go and make some tea now, and I'll be quite a long time. Whatever you do with the blue trays, I shan't have seen it."),
)
LETTERS_THEN = {
    "burn": [
        ("joss", "All of them. Put them in the stove."),
        ("tarek", "He'll write them again."),
        ("joss", "Then it'll take him a while, won't it?"),
        ("pasang", "Be careful with that one. No. It's nothing. Put it in."),
        ("percy", "Is something burning? No, don't tell me. It smells like a half-day."),
    ],
    "warn": [
        ("joss", "We've got two hundred and twelve addresses. So we'll write to them first."),
        ("freja", "Saying what?"),
        ("joss", "'Somebody's written your name down. Go and stay with a friend.'"),
        ("pasang", "That's good. Keep it short. People read short ones."),
        ("joss", "You sound like you've done this before."),
        ("pasang", "I've had a lot of letters."),
        ("percy", "You'll need stamps. Top drawer. I haven't seen you take those, either."),
    ],
}

# ---- the Frozen Lake
LAKE_TALK = [
    ("tobias", "Joss of Lowbridge? Tarek? Freja?"),
    ("joss", "Who's asking?"),
    ("tobias", "My name's Tobias. I mend boats. That's my daughter on the bank there, in the green coat. That's Ivy."),
    ("ivy", "Dad, don't do this! Dad!"),
    ("tobias", "Her name's in the book. I went and asked him what it'd cost to take it out. He said three. He said any three, and then he gave me yours."),
    ("freja", "He's lying to you."),
    ("tobias", "Maybe he is. What would you do, if it was maybe?"),
    ("tarek", "I don't know."),
    ("tobias", "No. I didn't either. I've been sick twice this morning. I'm sorry. The ice is thin by the reeds, so keep off it. I don't want anybody to drown."),
]
LAKE_MOMENTS = (
    (("turn", 4), [("ivy", "I'd rather be on the list than have you do this!"), ("tobias", "I know you would, love! That's why I didn't ask you!")]),
    (("hurt", "tobias", .5), [("tarek", "You don't want to do this. Your hands are shaking."), ("tobias", "They've shaken for a month.")]),
)
LAKE_WON = (
    ("ivy", "Dad. Stop now. Please. Sit down."),
    ("tobias", "I can't even do it properly."),
    ("ivy", "Good! I'm glad you can't! What was I supposed to do afterwards? Say thank you?"),
    ("freja", "Let me look at that arm."),
    ("tobias", "You should leave it. After what I did."),
    ("freja", "I should do a lot of things. Hold still."),
    ("tobias", "Is her name still in there? You've been to the Letter House. Just tell me."),
)
LAKE_THEN = {
    "safe": [
        ("joss", "It's gone. We saw it. It was crossed out."),
        ("tobias", "You saw it?"),
        ("joss", "With a thin line. Yes."),
        ("tobias", "Oh, thank God. Thank God. Ivy, did you hear that?"),
        ("ivy", "I heard, Dad."),
        ("ivy", "You're a terrible liar. But he hasn't slept in a month. So thank you."),
        ("tobias", "We'll go to Halfway. I'll find work there. Here, take this shield. I never want to hold it again."),
    ],
    "know": [
        ("joss", "We don't know. We didn't find it, and we didn't find it crossed out. I'm sorry."),
        ("tobias", "You could have just said that it was."),
        ("joss", "I know."),
        ("ivy", "I'd rather know that nobody knows. It's better than being told that it's fine."),
        ("tobias", "Then it's not finished. And I'm not going to sit at home and listen for the door."),
        ("tobias", "Ivy's going to stay at Halfway, where there are people. And I'm coming with you, if you'll have a man who just tried to kill you."),
        ("tarek", "It was a very polite try."),
    ],
}

# ---- three more people from Earth
THREE_TALK = [
    ("cal", "Hey! Hello! Are you the ones who've been up to the house?"),
    ("joss", "Who are you?"),
    ("cal", "I'm Cal! I coach football. Well, I did. That's Mateo, he climbs things, and Sami's the clever one. We've been following that radio for two months!"),
    ("sami", "We heard there was a mast past the bridge. Nobody's been up there yet, so we're going to be first."),
    ("mateo", "I've already thought of a name for it."),
    ("joss", "Three of you."),
    ("cal", "Three's plenty! Could you just tell us which path to take? Left or right?"),
    ("joss", "No."),
    ("cal", "Sorry?"),
    ("joss", "I said no. Go home. All of you, turn round and go home!"),
    ("freja", "Joss."),
    ("joss", "I told the last three which path to take, Freja! I told them, and they said thank you! I'm not doing it again. If I have to knock them down and carry them to Halfway, then that's what I'll do."),
    ("mateo", "Are you being serious?"),
    ("pasang", "Yes. This is what serious looks like."),
]
THREE_MOMENTS = (
    (("turn", 4), [("cal", "We're on the same side!"), ("joss", "I know we are! That's why I'm doing it!")]),
    (("hurt", "cal", .5), [("sami", "Cal, stop! They don't want to hurt us! Look where they're aiming!"), ("cal", "Then why are they winning?")]),
)
THREE_WON = (
    ("cal", "All right! We'll go back! Blimey."),
    ("joss", "There's soup at Halfway. Ask for Ivor. He'll shout at you about the door."),
    ("sami", "Who were they? The last three?"),
    ("joss", "Hugo shouted a lot. Wyatt named things. Oliver wrote it all down."),
    ("mateo", "Oh."),
    ("joss", "They were really nice. You'd have got on."),
    ("cal", "Can I just say, I think you're a bit mad. But nobody's ever fought me to make me stay alive before. So, thanks?"),
)
THREE_FIRE = [
    ("joss", "You're very quiet."),
    ("pasang", "I'm always quiet."),
    ("joss", "I know what you're going to say. I had no right to do that to them."),
    ("pasang", "No. I was going to say that you did it well."),
    ("joss", "They hated me."),
    ("pasang", "A bit. They'll hate you from inside a warm room, with soup. It's a good way to be hated."),
    ("joss", "Is that what it's like for you? On the mountain?"),
    ("pasang", "Every time."),
    ("joss", "And does it get easier?"),
    ("pasang", "No. You just get better at carrying people."),
    ("joss", "What if somebody won't turn round? What if you've tried everything?"),
    ("pasang", "Go to sleep, Joss."),
]

# ---- where the street was
STREET_TALK = [
    ("tarek", "That's a road. That's a proper road, with a line down the middle."),
    ("freja", "It's from Earth. All of it. There's a post box."),
    ("joss", "Mina said there were six houses up here."),
    ("tarek", "I can see three."),
    ("joss", "She was here on Tuesday."),
    ("freja", "Look at the edge of that one. It isn't broken. It just stops. There's half a staircase."),
    ("pasang", "I don't like this. Where did the other half go?"),
    ("tarek", "There's something in the kitchen."),
]
STREET_MOMENTS = (
    (("turn", 4), [("joss", "Somebody's left the kettle on the stove."), ("tarek", "Eight years ago."), ("joss", "It's warm, Tarek.")]),
    (("foes down", 2), [("freja", "Was that lamp post there before?"), ("tarek", "Which lamp post?"), ("freja", "Oh.")]),
)
STREET_WON = (
    ("joss", "It's quiet now."),
    ("freja", "There's a calendar on the wall. It's this year's. Somebody's been living here."),
    ("tarek", "Somebody from Earth?"),
    ("freja", "It doesn't say. It says 'bins' every Thursday."),
    ("joss", "So where are they?"),
    ("pasang", "We should move on. I don't want to be standing here if it happens again."),
    ("joss", "If what happens again?"),
    ("pasang", "I don't know. That's why I don't want to be standing here."),
)

# ---- the Bridge Gate
GATE_TALK = [
    ("marit", "The bridge is shut. Mr Dahl's orders."),
    ("joss", "How long for?"),
    ("marit", "Until he says it isn't. I've got a stool, and a flask, and a very big hammer, so I'm happy either way."),
    ("marit", "Hang on. I know you, don't I? You're the one who brings the post over."),
    ("pasang", "No."),
    ("marit", "You are. Big lad, sad face. You bring me humbugs."),
    ("pasang", "I did carry some post, once. Before I met you all."),
    ("joss", "You never said you'd been over the bridge."),
    ("pasang", "You never asked me."),
    ("freja", "Pasang, we've asked you about six times."),
    ("marit", "Well, it doesn't matter who you are. Nobody's going past this gate today. There are forty people living over there, and I've told them they can sleep."),
]
GATE_MOMENTS = (
    (("turn", 4), [("marit", "I was a school caretaker! I've thrown out bigger than you!"), ("tarek", "Bigger than me?"), ("marit", "All right, no! But louder!")]),
    (("hurt", "marit", .5), [("pasang", "Marit, please sit down. You'll hurt your back again."), ("marit", "How do you know about my back?"), ("pasang", "You're leaning.")]),
)
GATE_WON = (
    ("marit", "Oh, go on, then. But you'll have to get past Mr Dahl, and he's worse than me. He does sums at people."),
    ("joss", "We'll be polite."),
    ("marit", "You'd better be. And you, post boy. Whatever you're up to, stop it. You've not got the face for it."),
    ("pasang", "No. Everybody says that."),
    ("joss", "What did she mean?"),
    ("pasang", "I owe her for some humbugs. Come on. It's getting dark."),
)

# ---- the two towns. What you did about Walter decides which of them is there for you, and you never see the other
PRESSGATE = [
    ("anselm", "Well, this is it. Pressgate. It isn't on any map, because he didn't want it to be."),
    ("joss", "It's a whole town!"),
    ("anselm", "It was forty people and a boiler. But your friend wrote to somebody in Lowbridge about wrapping bread, and the cart came this morning. It's a real order. It's for real paper, for putting round buns."),
    ("fiona", "I told you. Ten thousand sheets."),
    ("anselm", "I had to sit down. Have a look round. The shop's open. We've never had anybody to open it for."),
]
NEWHALIFAX = [
    ("yusuf", "Mind the ropes! Welcome, welcome! We've stopped walking, so we had to call it something."),
    ("joss", "'New Halifax.'"),
    ("yusuf", "The children painted the sign. That's supposed to be a seagull."),
    ("freja", "Yesterday there was only a fire."),
    ("yusuf", "And today there's a street. It's not a straight one. Sixty people can do a great deal when they aren't going anywhere."),
    ("yusuf", "Come and see. We've got a shop, and a school, and somebody's already complaining about the parking."),
]
ARRIVE = {"halfway": HALFWAY, "press": PRESSGATE, "newhalifax": NEWHALIFAX}

# fight -> what to ask, the choices, and what's said after each one
ASKS = {
    "letters": ("What do you do with the letters?", (("Burn them all", "burn"), ("Warn everybody on the list", "warn")), LETTERS_THEN),
    "lake": ("Is Ivy's name still in the book?", (("Tell him it's gone", "safe"), ("Tell him you don't know", "know")), LAKE_THEN),
}
FIRES = {"three": THREE_FIRE}


def _fewer(key):
    """Something you did earlier means there's one less of them here."""
    def change(b, story):
        foes = [u for u in b.side("foe") if u.id != b.leader]
        if f"chose {key}" in story.talked and len(foes) > 2:
            b.units.remove(foes[-1])
    return change


low.CHANGES.update(lake=_fewer("burn"), gate=_fewer("warn"))

Place = low.Place
SNOW = (("Ram", 1), ("Snow Leopard", 5), ("Spinewolf", 3), ("Gargoyle", 6), ("Young White Dragon", 12), ("Wraith", 7))


def _place(id, name, pos, text, goal, seed, gang, talk, won, moments, who, job, hp, look="snow", weather=None, reward=(0, ()), wild=SNOW, **more):
    low.PLACES[id] = Place(id, name, pos, text, look=look, foes=low.GANG, wild=wild, weather=weather, reward=reward, region="high",
                           fight=chapter_fight(id, name, goal, seed, gang, talk, won, moments, who, job, hp, look=look, weather=weather, **more))


low.PLACES["halfway"] = Place("halfway", "Halfway", (330, 420), "The only town up here. It has an inn and a lot of snow.", "town", region="high", look="snow")
low.PLACES["press"] = Place("press", "Pressgate", (560, 452), "A paper town that nobody was supposed to know about.", "town", region="high", look="snow")
low.PLACES["newhalifax"] = Place("newhalifax", "New Halifax", (560, 452), "Yesterday it was a fire. Now it's a town.", "town", region="high", look="snow")
low.GOODS.update(press=("tome_p", "hammer_p", "light_p", "ink"), newhalifax=("mace_n", "spear_n", "robe_n", "tulip"))
_place("sheds", "The Drying Sheds", (640, 384), "Thousands of sheets, hung up like washing.", "Defeat Anselm", 3, ("axeman", "thrower", "guard", "healer", "fire", "spearman"), SHEDS_TALK, SHEDS_WON, SHEDS_MOMENTS, "anselm", "Engineer", 1.7, reward=(260, ("gun2",)))
_place("night", "The Long Night", (640, 384), "Sixty people round one fire.", "Defeat Yusuf", 6, ("spearman", "crossbow", "guard", "cultist", "hexer", "axeman"), NIGHT_TALK, NIGHT_WON, NIGHT_MOMENTS, "yusuf", "Cleric", 1.8, weather=FOG, reward=(260, ("mace2",)))
_place("letters", "The Letter House", (800, 452), "An office in the middle of nowhere, with the lights on.", "Defeat Percy", 9, ("guard", "frost", "cutthroat", "healer", "hexer", "axeman"), LETTERS_TALK, LETTERS_WON, LETTERS_MOMENTS, "percy", "Hourwright", 1.6, reward=(280, ("tome2",)))
_place("lake", "The Frozen Lake", (960, 400), "The ice is thick in most places.", "Defeat Tobias", 5, ("axeman", "thrower", "spearman", "healer", "crossbow", "cutthroat"), LAKE_TALK, LAKE_WON, LAKE_MOMENTS, "tobias", "Knight", 1.7, look="lake", weather=WIND, reward=(280, ()))
_place("three", "Three More", (832, 322), "Somebody's been singing on the road ahead of you.", "Defeat Cal", 8, ("Knight", "Ranger", "guard", "healer", "thrower", "axeman"), THREE_TALK, THREE_WON, THREE_MOMENTS, "cal", "Knight", 1.5,
       reward=(280, ("bow2",)), others={1: ("mateo", "Ranger", 1.15), 2: ("sami", "Engineer", 1.15)})
_place("gate", "The Bridge Gate", (1036, 246), "A gate, a stool, and somebody with a hammer.", "Defeat Marit", 4, ("guard", "thrower", "axeman", "healer", "frost", "spearman"), GATE_TALK, GATE_WON, GATE_MOMENTS, "marit", "Oathbearer", 1.7, weather=WIND, reward=(300, ("shield2",)))
