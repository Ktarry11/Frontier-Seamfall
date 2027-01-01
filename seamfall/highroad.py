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
    ("tom", "Halfway's straight across there. It's only a mile, but people die on it every winter."),
    ("tarek", "I can't see a mile. I can barely see my own feet."),
    ("tom", "You follow the poles. There's one every twenty steps. If you lose them, you stop walking, and you shout."),
    ("joss", "Where's the next one?"),
    ("tom", "It should be right here."),
    ("pasang", "Everybody stop. Don't talk. Something's walking when we walk."),
    ("freja", "How many?"),
    ("pasang", "Enough. Tom, get in the middle and stay there."),
]
WHITE_MOMENTS = (
    (("turn", 4), [("tom", "I can't feel my hands."), ("freja", "Put them under your arms, and stay behind me. We're nearly done.")]),
    (("foes down", 2), [("tarek", "They're starving. Look at their ribs."), ("freja", "So is everything up here. If they run, let them go.")]),
)
WHITE_WON = (
    ("tom", "Lights! There! That's the inn!"),
    ("joss", "We were that close the whole time?"),
    ("pasang", "It's usually close. Most of the people I find are a hundred steps from a door."),
    ("freja", "How do you keep going, when you can't see it?"),
    ("pasang", "I tell myself it's a hundred more. Then I tell myself again. Come on. He needs a fire."),
)
HALFWAY = [
    ("ivor", "Shut the door! Quick, get them by the fire. Is that Tom? We buried a coat for you, lad."),
    ("joss", "He was at the hut. He's cold, but he's all right."),
    ("ivor", "Then he's luckier than most. Sit down, all of you. There's soup. It's thin, but it's hot, and nobody pays for the first bowl."),
    ("mina", "Pasang?"),
    ("joss", "Do you two know each other?"),
    ("mina", "He turned me round on the mountain last winter. I hated him for it. The four people I was with kept going."),
    ("pasang", "Hello, Mina. I'm glad you're well."),
    ("mina", "I'm alive. I still haven't decided if I've forgiven you."),
]

# ---- if you told people the truth: the Drying Sheds
SHEDS_TALK = [
    ("anselm", "That's close enough. There's forty thousand sheets drying in there. One spark, and this valley doesn't eat this winter."),
    ("fiona", "Anselm. This is the man who makes it."),
    ("anselm", "I make paper. I don't make what goes on it."),
    ("joss", "People die when he writes on it!"),
    ("anselm", "I know that. My own cousin was on a sheet that I'd pressed myself."),
    ("tarek", "Then why do you still sell it to him?"),
    ("anselm", "Because we lost nineteen people to hunger the winter before he came, and we haven't lost one since. He pays on the first of the month. You tell me which nineteen to give back."),
    ("freja", "We only want to know where it goes."),
    ("anselm", "And if I tell you, he stops buying. I'm sorry. I've got forty people behind me, and every one of them has somebody at home."),
]
SHEDS_MOMENTS = (
    (("turn", 4), [("anselm", "Keep away from the racks! That's our bread!"), ("tarek", "Then call them off!"), ("anselm", "And do what in January?")]),
    (("hurt", "anselm", .5), [("fiona", "I'm not here to shut you down, Anselm."), ("anselm", "How many places have you said that to?"), ("fiona", "Too many. I mean it this time.")]),
)
SHEDS_WON = (
    ("anselm", "Enough. Put them down, all of you. I won't have anybody killed for this."),
    ("joss", "We're not going to burn it."),
    ("anselm", "You're not?"),
    ("joss", "You've got forty people to feed."),
    ("fiona", "People need paper for more than lists. Bread, seed, medicine. I know someone in Lowbridge who buys for the whole valley. I'll write to her tonight."),
    ("anselm", "If that falls through, we starve."),
    ("anselm", "It goes to the Letter House. Down the valley, past the crooked tree. I've never gone in. I told myself that I didn't want to know."),
    ("freja", "And now?"),
    ("anselm", "I always knew. I had children to feed."),
    ("anselm", "I'll walk there with you. If I've been feeding that place for six years, I ought to have to look at it."),
)

# ---- if you kept Walter's secret: the Long Night
NIGHT_TALK = [
    ("yusuf", "Good evening. Come to the fire, please. We heard that you've been to the house."),
    ("joss", "Who told you that?"),
    ("yusuf", "Nobody did. You came down from there, and none of you will look at the radio."),
    ("yusuf", "My name's Yusuf. I drove a taxi in Halifax for eleven years. There were ninety of us when we set off, and there are sixty now. We're going to the place where the voice comes from."),
    ("freja", "You're from Halifax?"),
    ("yusuf", "My wife has a flower shop by the park. Every morning he tells me if it's raining on her. That's all I've had for eight years. So I need you to say that it's true."),
    ("joss", "You've lost thirty people, Yusuf. There's worse ahead."),
    ("yusuf", "That isn't what I asked you."),
    ("tarek", "We can't take sixty people over that pass. Half of them would die."),
    ("yusuf", "Then give us the map, and we'll take ourselves. I can't tell them that the thirty were for nothing. I'm sorry."),
]
NIGHT_MOMENTS = (
    (("turn", 4), [("yusuf", "You could just say it! One word!"), ("joss", "I won't lie to you!"), ("yusuf", "Then you've already told me something.")]),
    (("hurt", "yusuf", .5), [("freja", "What sort of flowers does she sell?"), ("yusuf", "What?"), ("freja", "Your wife."), ("yusuf", "Tulips. In April it was always tulips.")]),
)
NIGHT_WON = (
    ("yusuf", "Stop. Please, stop. There are children here."),
    ("joss", "He's a good man, the one on the radio. He really does want it to be sunny for you."),
    ("yusuf", "That's a strange thing to say about a weatherman."),
    ("joss", "Yes."),
    ("yusuf", "I drove a lot of people home from the hospital. That's how they talk, when they can't say the other thing yet."),
    ("yusuf", "I won't tell the others. Not tonight. Let them sleep."),
    ("freja", "What will you do?"),
    ("yusuf", "Stop walking. Get them through the winter. And you should look at the Letter House, down the valley. Two men came from there and wrote down all of our names. Nine of those people are dead now."),
    ("joss", "We'll go tomorrow."),
    ("yusuf", "Then I'm coming with you. Nine of mine. I want to see who wrote it down."),
)

# ---- the Letter House
LETTERS_TALK = [
    ("pasang", "Let me go in first."),
    ("joss", "Why?"),
    ("pasang", "In case it goes wrong."),
    ("percy", "You're early. The next bag isn't ready until Friday. Oh. There are more of you."),
    ("pasang", "You've mistaken me for somebody else."),
    ("percy", "Have I? Yes. Of course. I'm sorry. I see a great many people."),
    ("freja", "What is this place?"),
    ("percy", "It's an office. A list comes in, and we make six good copies, and they go out. It's warm, and we're fed twice a day."),
    ("tarek", "Lists of names."),
    ("percy", "We don't write the names, sir. We only copy them."),
    ("joss", "Do you know what happens to them?"),
    ("percy", "There were fourteen clerks here when I came. One of them asked that question, and the next morning there were thirteen. I can't let you touch those files. Please don't make me."),
]
LETTERS_MOMENTS = (
    (("with", "anselm", 2), [("anselm", "That's my paper. All of it, up to the ceiling."), ("percy", "You're the paper maker? It's very good paper."), ("anselm", "Don't. Don't you dare say that to me.")]),
    (("with", "yusuf", 2), [("yusuf", "You came to my camp! You sat at my fire, and you asked how to spell my friend's name!"), ("percy", "I only sent them out to check the spelling! I didn't know!"), ("yusuf", "You didn't ask!")]),
    (("turn", 4), [("percy", "If a single page is missing, he'll know!"), ("tarek", "Then come with us!"), ("percy", "And go where?")]),
    (("hurt", "percy", .5), [("joss", "There's ink all up your arms."), ("percy", "It doesn't wash off. I've tried.")]),
)
LETTERS_WON = (
    ("percy", "I used to work at the passport office. People came in with nothing, and went out able to go anywhere. I was proud of that."),
    ("percy", "I thought this was the same sort of thing. I believed it for about a week."),
    ("freja", "How long have you been here?"),
    ("percy", "Six years."),
    ("joss", "How many are waiting to go out?"),
    ("percy", "Two hundred and twelve. They're in the blue trays. They go on Friday."),
    ("percy", "I'm going to go into the back room and close the door. Whatever you do with those trays, I didn't see it. That's as brave as I get."),
)
LETTERS_THEN = {
    "burn": [
        ("joss", "All of them. Put them in the stove."),
        ("tarek", "He'll write them again."),
        ("joss", "Then that's two hundred people who get a few more weeks."),
        ("pasang", "Be careful with that one. No. It's nothing. Put it in."),
        ("percy", "I can smell it from here. Go out the back way, and don't stop. He'll come and see why it's late."),
    ],
    "warn": [
        ("joss", "We've got two hundred and twelve addresses. So we write to them first."),
        ("freja", "Saying what?"),
        ("joss", "'Your name's been written down. Don't stay at home, and don't be alone.'"),
        ("pasang", "Good. Keep it short. They won't read a long one."),
        ("joss", "You sound like you've done this before."),
        ("pasang", "I've had letters like that. They were too long."),
        ("percy", "Put them in the Friday bag, with the others. The rider doesn't look. I'll see that it goes."),
    ],
}

# ---- the Frozen Lake
LAKE_TALK = [
    ("tobias", "Joss of Lowbridge? Tarek? Freja?"),
    ("joss", "Who's asking?"),
    ("tobias", "My name's Tobias. I mend boats. That's my daughter on the bank there, in the green coat. That's Ivy."),
    ("ivy", "Dad, don't do this! Dad!"),
    ("tobias", "Her name's in the book. I went and asked him what it would cost to take it out. He said three. Any three, he said, and then he gave me yours."),
    ("freja", "He's lying to you."),
    ("tobias", "Maybe he is. What would you do, if it was maybe?"),
    ("tarek", "I don't know."),
    ("tobias", "No. I didn't either. She's nineteen. She's all I've got left. I'm sorry."),
]
LAKE_MOMENTS = (
    (("turn", 4), [("ivy", "I'd rather be on the list than have you do this!"), ("tobias", "I know you would! That's why I didn't ask you!")]),
    (("hurt", "tobias", .5), [("tarek", "You don't want to do this. Your hands are shaking."), ("tobias", "They've shaken for a month.")]),
)
LAKE_WON = (
    ("ivy", "Dad. Stop now. Please. Sit down."),
    ("tobias", "I had to try, Ivy."),
    ("ivy", "And what was I supposed to do after that? How was I supposed to live with it?"),
    ("freja", "Let me look at that arm."),
    ("tobias", "You should leave it, after what I did."),
    ("freja", "Probably. Hold still."),
    ("tobias", "You've been to the Letter House. Is her name still in there? Just tell me."),
)
LAKE_THEN = {
    "safe": [
        ("joss", "It's gone. We saw it. It was crossed out."),
        ("tobias", "You saw it?"),
        ("joss", "With a thin line. Yes."),
        ("tobias", "Oh, thank God. Thank God. Ivy, did you hear that?"),
        ("ivy", "I heard, Dad."),
        ("ivy", "I know that wasn't true. But he hasn't slept in a month. So thank you."),
        ("tobias", "We'll go to Halfway, and I'll find work there. Take this shield. I never want to hold it again."),
    ],
    "know": [
        ("joss", "We don't know. We didn't find it, and we didn't find it crossed out. I'm sorry."),
        ("tobias", "You could have just said that it was."),
        ("joss", "I know."),
        ("ivy", "I'd rather have that than a lie. At least I know to be careful."),
        ("tobias", "Then it isn't finished. And I'm not going to sit at home and listen for the door."),
        ("tobias", "Ivy's going to stay at Halfway, where there are people. And I'm coming with you, if you'll have a man who just tried to kill you."),
        ("tarek", "I've got no children. But I think I'd have done the same. Come on."),
    ],
}

# ---- three more people from Earth
THREE_TALK = [
    ("cal", "Hello? Hey! Please, wait! Are you the ones who've been up to the house?"),
    ("joss", "Who are you?"),
    ("cal", "I'm Cal. That's Mateo, and Sami. We've been following the radio for two months. There were five of us."),
    ("sami", "There's a mast past the bridge. If we get there, we can find out where he's sending from. We might be able to talk to home."),
    ("mateo", "My little girl was two when I came here. She's ten now."),
    ("joss", "Three of you."),
    ("cal", "Three's enough. We've got food for four days. Just tell us which path to take. Left or right?"),
    ("joss", "No."),
    ("cal", "What do you mean, no?"),
    ("joss", "I mean go back. All of you. Turn round and go back to Halfway."),
    ("freja", "Joss."),
    ("joss", "I told the last three which path to take, Freja. They said thank you, and I never saw them again. I'm not doing that twice. If I have to carry these three down the mountain, I'll carry them."),
    ("mateo", "You don't get to decide that. She's my daughter. Get out of the way."),
    ("pasang", "He won't. I know that look."),
]
THREE_MOMENTS = (
    (("turn", 4), [("cal", "We're on the same side!"), ("joss", "I know we are! That's why I'm doing it!")]),
    (("hurt", "cal", .5), [("sami", "Cal, stop! Look where they're aiming! They're not trying to kill us!"), ("cal", "Then what do they want?"), ("joss", "I want you to still be alive next week!")]),
)
THREE_WON = (
    ("cal", "All right. That's enough. We can't get past you."),
    ("joss", "There's an inn at Halfway. Ask for Ivor. He won't turn you away."),
    ("sami", "Who were they? The last three?"),
    ("joss", "Hugo, Wyatt and Oliver. I knew them for one evening."),
    ("mateo", "And if it was your daughter on the other end of that radio?"),
    ("joss", "Then I'd hate me too. If we find a way to talk to Earth, I'll come and get you myself. I promise."),
    ("cal", "You'd better. We lost two people getting this far. Don't make it for nothing."),
)
THREE_FIRE = [
    ("joss", "You haven't said anything since this morning."),
    ("pasang", "I didn't think you wanted me to."),
    ("joss", "I had no right to do that to them. He just wants to hear his daughter's voice."),
    ("pasang", "No, you didn't have the right. And he's alive tonight."),
    ("joss", "They hate me."),
    ("pasang", "Yes. But they're doing it from inside a warm room."),
    ("joss", "Is that what it's like for you? On the mountain?"),
    ("pasang", "Every time."),
    ("joss", "And does it get easier?"),
    ("pasang", "No. You just get better at carrying people."),
    ("joss", "What if somebody won't turn round? What if you've tried everything?"),
    ("pasang", "Go to sleep, Joss."),
]

# ---- round the fire. Joss was born here, and wants to know
EARTH_FIRE = [
    ("joss", "Can I ask you something? What did you do there? Before, on Earth."),
    ("tarek", "Water. I kept it running, in Cairo. Twenty million people turned on a tap every morning, and nobody ever wondered where it came from."),
    ("joss", "Twenty million? In one town?"),
    ("freja", "He thinks you're making it up."),
    ("joss", "There were four hundred people in Lowbridge when I was born. I thought that was all of them."),
    ("freja", "I was a midwife, in Denmark. I was on my way home from a night shift when the worlds joined. I'd texted my husband to put the coffee on."),
    ("joss", "What's his name?"),
    ("freja", "William. He's an idiot, and I'd know his voice anywhere. I've checked every list I've ever seen. He isn't on them."),
    ("pasang", "Maybe he stayed there."),
    ("freja", "Maybe. Then he's had cold coffee for eight years."),
    ("tarek", "And you, Joss? Nobody ever asks your people what it was like."),
    ("joss", "I was nineteen. I was feeding the hens. There was a noise like a door closing, and then there was a train in the river."),
    ("joss", "We pulled people out all day. They kept on thanking us, and asking where they were, and I didn't know what to say. I said 'Lowbridge'."),
    ("freja", "I didn't think it was real. Did I ever tell you that, Tarek? The first morning, there was a woman having a baby at the side of the road. She called out to me. And I walked past her."),
    ("tarek", "No. You never told me."),
    ("freja", "I'd just come off a night shift, and I thought, I'm asleep on the bus. I'll wake up in a minute. Four hundred babies, and I walked straight past. I got as far as the next bend."),
    ("joss", "And then what?"),
    ("freja", "I went back. They're both fine. She called him William, because I'd been shouting for him. But I know how easy it was, Joss. It was the easiest thing that I've ever done."),
    ("tarek", "'Lowbridge'. That's what somebody said to me. It helped, you know. It was the first thing that anybody had been sure about."),
    ("freja", "Are your family still there, Joss?"),
    ("joss", "No."),
    ("joss", "I'll take the first watch."),
]
OURS_FIRE = [
    ("tarek", "Was it better here, before we came? You can say so."),
    ("joss", "It was quieter. My gran hated it. She said you'd all brought your hurry with you."),
    ("joss", "And there were farms that just weren't there any more. Edric Vane had a wife and two boys, and the next morning there was a car park where the house was."),
    ("freja", "I didn't know that."),
    ("joss", "People here don't say it to you. You'd all lost everything as well. It didn't seem like a thing to bring up."),
    ("tarek", "You should bring it up."),
    ("joss", "But then there's Ruth, and there's medicine, and my friend Jory married a girl from Lisbon, and they've got a daughter who talks both ways at once. I don't know how you'd add all that up."),
    ("freja", "You don't. You just look after who's there."),
]
STREET_FIRE = [
    ("freja", "Six houses on Tuesday, and three today. Four coats by the door. I can't stop thinking about it."),
    ("tarek", "I saw a bridge go like that once, in a flood. It doesn't all fall at the same time. First you lose the bits at the edge."),
    ("joss", "Lose them where?"),
    ("tarek", "If that street came here from Earth, then maybe it's gone back."),
    ("freja", "You think that the worlds are coming apart."),
    ("tarek", "I think that something which was joined isn't joined as well as it was."),
    ("joss", "Mina wrote to Lowbridge about those houses. She told me so. She wrote it all down, and she signed it."),
    ("freja", "And her name was in the book."),
    ("joss", "All of them. That's what they've got in common. They all saw something go missing, and they all told somebody."),
    ("joss", "Hugo and Wyatt and Oliver were about to climb a mast and listen for Earth. They'd have heard it. They'd have heard it going."),
    ("tarek", "So he isn't punishing anybody. He's keeping it quiet."),
    ("freja", "Pasang? You've gone very pale."),
    ("pasang", "I'm cold. That's all it is. Go to sleep, all of you. Please."),
]

# ---- where the street was
STREET_TALK = [
    ("tarek", "That's a road. A proper road, with a line down the middle."),
    ("freja", "It's from Earth. All of it. There's a post box."),
    ("joss", "Mina said there were six houses up here."),
    ("tarek", "I can see three."),
    ("joss", "She was here on Tuesday."),
    ("freja", "Look at the edge of that one. It isn't broken. It just stops. There's half a staircase."),
    ("pasang", "I don't like this. Where did the other half go?"),
    ("tarek", "Quiet. There's something in the kitchen."),
]
STREET_MOMENTS = (
    (("turn", 4), [("joss", "There's a kettle on that stove."), ("tarek", "It'll be eight years old."), ("joss", "It's warm, Tarek.")]),
    (("foes down", 2), [("freja", "That lamp post. Was it there when we came in?"), ("tarek", "Which lamp post?"), ("freja", "It was there a second ago.")]),
)
STREET_WON = (
    ("joss", "It's quiet now."),
    ("freja", "There's a calendar on the wall, and it's this year's. Somebody's been living here."),
    ("tarek", "There are four coats by the door. Two of them are small."),
    ("freja", "The table's set for dinner."),
    ("joss", "So where are they?"),
    ("pasang", "We should go. I don't want to be standing here if it happens again."),
    ("joss", "If what happens again?"),
    ("pasang", "I don't know. But six houses were here on Tuesday."),
)

# ---- the Bridge Gate
GATE_TALK = [
    ("marit", "The bridge is shut. Mr Dahl's orders."),
    ("joss", "How long for?"),
    ("marit", "Until he says it isn't. Nobody crosses, either way. I've turned back better armed people than you this week."),
    ("marit", "Wait. I know you, don't I? You're the one who brings the letters over."),
    ("pasang", "No."),
    ("marit", "You are. Every month, since the autumn. You don't usually come with anybody."),
    ("pasang", "I did carry some letters, once. Before I met you all."),
    ("joss", "You never said you'd been over the bridge."),
    ("pasang", "You never asked me."),
    ("freja", "We have asked you, Pasang. More than once."),
    ("marit", "I don't care who he is. There are forty people on the other side of this gate, and some of them have names in that book. I promised them they could sleep. Go back."),
]
GATE_MOMENTS = (
    (("turn", 4), [("marit", "I held this gate for three nights in the winter! I'll hold it now!"), ("tarek", "Against what?"), ("marit", "He only ever came alone! I never even saw his face!")]),
    (("hurt", "marit", .5), [("pasang", "Marit, please. Stay down."), ("marit", "I never told you my name.")]),
)
GATE_WON = (
    ("marit", "Go on, then. But you'll have to get past Mr Dahl, and he's more frightened than I am."),
    ("joss", "We don't want to hurt anybody over there."),
    ("marit", "Nobody ever does. And you. Every time you bring the letters, somebody dies the week after. I've only just worked that out."),
    ("pasang", "I'm sorry."),
    ("joss", "Pasang, what did she mean?"),
    ("pasang", "She's hurt, and she's tired. Come on. It's getting dark."),
)

# ---- the two towns. What you did about Walter decides which of them is there for you, and you never see the other
PRESSGATE = [
    ("anselm", "This is Pressgate. It isn't on any map. He didn't want it to be."),
    ("joss", "It's a whole town."),
    ("anselm", "Forty people and a boiler. I told them all last night what we've been making the paper for. Some of them already knew. Two families have packed up and left."),
    ("fiona", "The answer came from Lowbridge this morning. They'll take ten thousand sheets by spring."),
    ("anselm", "It's less than he paid. But it might get us through. The shop's open, if you need anything. We've never had anybody to open it for."),
]
NEWHALIFAX = [
    ("yusuf", "Mind the ropes. We've stopped walking, so we had to call it something."),
    ("joss", "'New Halifax.'"),
    ("yusuf", "The children painted the sign."),
    ("freja", "There was only a fire here last night."),
    ("yusuf", "Nobody slept. We've got sixty people, and it'll drop to twenty below next week. If these aren't up by then, we'll lose the old ones first."),
    ("yusuf", "There's a shop, of a sort. People have put out what they can spare. Take what you need, and pay what you can."),
]
ARRIVE = {"halfway": HALFWAY, "press": PRESSGATE, "newhalifax": NEWHALIFAX}

# fight -> what to ask, the choices, and what's said after each one
ASKS = {
    "letters": ("What do you do with the letters?", (("Burn them all", "burn"), ("Warn everybody on the list", "warn")), LETTERS_THEN),
    "lake": ("Is Ivy's name still in the book?", (("Tell him it's gone", "safe"), ("Tell him you don't know", "know")), LAKE_THEN),
}
FIRES = {"pass": EARTH_FIRE, "sheds": OURS_FIRE, "night": OURS_FIRE, "three": THREE_FIRE, "street": STREET_FIRE}


def _fewer(key):
    """Something you did earlier means there's one less of them here."""
    def change(b, story):
        foes = [u for u in b.side("foe") if u.id != b.leader]
        if f"chose {key}" in story.talked and len(foes) > 2:
            b.units.remove(foes[-1])
    return change


def _joins_in(b, story):
    """Whoever you beat last time has their own reasons for coming along to the Letter House."""
    from .highside import side
    name = "Anselm" if "chose truth" in story.talked else "Yusuf"
    if any(u.id == name.lower() for u in b.units):
        return
    squad = b.side("squad")
    near = squad[0].pos
    at = min((p for p in b._paths(squad[0], 999, through_units=True)[0] if not b.at(p) and b.tile(p).kind != "water"), key=lambda p: (abs(p[0] - near[0]) + abs(p[1] - near[1]), p))
    for u in b.side("foe"):                 # there's one more of you, so they're ready for it
        u.hp = u.max_hp = round(u.max_hp * 1.18)
    b.units.append(side.guest(name)(round(sum(u.level for u in squad) / len(squad)), at))


low.CHANGES.update(letters=_joins_in, lake=_fewer("burn"), gate=_fewer("warn"))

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
