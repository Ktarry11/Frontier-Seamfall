"""Chapter 5: The Weight of It. Caelora, a city in the sky that can't hold itself up any more.

Every few years it lets a ring go, so that the rest can stay. Somebody has to work out which one, and when, and how many
people there's room for. He's very good at it, and he's kind, and he's Freja's husband.
There's nobody to beat in this one who's wrong about the numbers. They were only ever given the wrong question."""
from . import chapter4, highroad
from . import lowbridge as low
from .chapter1 import OTHERS, chapter_fight
from .choices import AFTERWARDS, BEFORE, DOES, PRICES, Pick, _ask, _hurt, _less, _more, other
from .rules import FOG, RAIN, WIND
from .scenario import LOOKS_LIKE, SPEAKERS

TITLE, FROM, LAST_FIGHT = ("Chapter 5", "The Weight of It."), "skyship", "spire5"
for who, name, art, job in (("vael", "Captain Vael", "vael", "Knight"), ("lund", "William", "folk_m", "Hourwright"), ("ione", "Ione", "ione", ""), ("theron", "Theron", "theron", "Oracle"), ("kesk", "Kesk", "kesk", "Legionnaire"),
                            ("irrik", "Irrik", "irrik", "Skylancer"), ("orrin", "Orrin", "orrin", "Oathbearer"), ("bashir", "Bashir", "folk_m", "Monk"), ("tomas", "Tomás", "folk_m", "Juggernaut"), ("luz", "Luz", "folk_f", "Ranger"),
                            ("ansa", "Ansa", "ansa", ""), ("corin", "Corin", "corin", ""), ("nye", "Nye", "nye", ""), ("quill", "Quill", "quill", "Oracle"), ("drast", "Commander Drast", "drast", "Legionnaire"), ("hale", "Hale", "hale", "Knight"),
                            ("sela", "Sela", "sela", ""), ("keeper", "The Keeper", "keeper5", "Juggernaut"), ("ostin", "Ostin", "folk_m", "Engineer"), ("woman5", "Woman", "folk_f", "Wanderer"), ("anna5", "Anna", "folk_f", "Cleric")):
    OTHERS[who] = name, art
    LOOKS_LIKE[who] = (art, job)
    SPEAKERS[who] = name
SPEAKERS["vael"] = "Vael"

EVERYBODY, AT_BEST = 312, 310                   # who lived on the Ninth, and the most that anybody could have got off it

START = [
    ("maren", "That's it. That's Aurelion. You can breathe out now, Joss."),
    ("joss", "How far down is the ground?"),
    ("maren", "You don't want to ask me that. I've measured it."),
    ("salvador", "Forty-one people have slept on my deck for nine days, because somebody told them that there's a city up here where nobody's hungry. I said to them, it's breaking. They said, so is the ground."),
    ("freja", "Is it true? That nobody's hungry?"),
    ("maren", "In the middle. It's built in rings. The middle's two thousand years old, and it's the most beautiful thing that you've ever seen. The further out you go, the newer it gets, and the less there is of everything."),
    ("tarek", "What's holding it up?"),
    ("maren", "There's a stone underneath that doesn't fall. It can carry so much and no more, and every year it carries a bit less. Nobody knows why. They don't like to talk about it."),
    ("joss", "What happens when it can't?"),
    ("maren", "They let a ring go. There used to be eleven. There are nine."),
    ("freja", "Let it go where?"),
    ("joss", "Something came down behind Ashby, six years ago. It left a hole that you could have put the whole of Lowbridge in. There were stairs in it, and a bath. There'd been two farms there. Nobody ever found out what it was."),
    ("maren", "That was the Eleventh."),
    ("salvador", "Everybody hold on to something! There are men on the dock, and they're waving us away!"),
]

# ======== the Long Dock
DOCK_LINES = [
    ("vael", "Turn your ship! This dock's shut!"),
    ("salvador", "I have forty people on board, and one engine! It isn't going to get better at this!"),
    ("vael", "The dock's at its weight! If you put that down here, I have to cut it loose, and there are sixty men standing on it! Do you understand me? Turn round!"),
    ("maren", "He's telling the truth. Look at the chains. They're shaking."),
    ("tarek", "We're too heavy by about a ton. We'd have to lose it before we land."),
]
_ask(BEFORE, "dock5", DOCK_LINES, "The ship's too heavy. What do you do?",
     Pick("Throw your own stores over", "stores over", (
         ("salvador", "That's the food for the way home, Joss. And the tools."),
         ("joss", "I know. Help me with this end."),
         ("tarek", "That's it. That's enough. She's coming up."),
         ("vael", "Put her in the end cradle! Slowly! Slowly!"),
     ), "The people on the ship", True, "You threw away what was yours, and left them what was theirs.", -500, lean={"stay": 2}),
     Pick("Throw the passengers' bags over", "bags over", (
         ("joss", "Everything that isn't a person. All of it. Over the side."),
         ("woman5", "That's my mother's clock. That's the only thing I've got that was hers."),
         ("joss", "I'm sorry. I need it to go."),
         ("woman5", "It only weighs a pound. You could let me keep a pound."),
         ("tarek", "If everybody keeps a pound, we don't land."),
         ("freja", "I'll do it. Give it to me. You don't have to be the one who lets go of it."),
     ), "The people on the ship", False, "You threw everything they owned off the side of a ship.", lean={"quiet": 1, "line": 2}),
     Pick("Land anyway", "landed", (
         ("joss", "Put her down."),
         ("salvador", "You heard him say it, Joss. He'll cut it."),
         ("joss", "He won't. Look at his face. Put her down."),
         ("vael", "Then God forgive you! Clear the end cradle! Get off it! Get off it, now!"),
         ("ostin", "My leg! It's on my leg!"),
         ("freja", "Let me through. Somebody hold his head."),
     ), "Ostin", False, "You landed when they told you not to, and the cradle came down on him.", lean={"road": 2}))
DOCK_TALK = [
    ("vael", "Stay where you are. All of you. Nobody steps over that line."),
    ("freja", "There are children on this ship who haven't been warm for nine days."),
    ("vael", "I can see them. I've got one at home who's about that size."),
    ("tarek", "Then let them through."),
    ("vael", "Everybody who goes through that gate has to be weighed, and there has to be a place for them. There aren't any places. If I let forty-six of you in tonight, then there are forty-six people who were all right this morning and aren't any more. Somebody I've never met will pick who."),
    ("joss", "So what happens to us?"),
    ("vael", "You go back."),
    ("salvador", "In what, Captain? Look at her. She's got a hole in her that I could put my head through."),
    ("vael", "I know. I haven't got an order for that. I've got one that says nobody crosses this line, and sixty men watching to see if I'll keep it. I'm asking you to sit down on the dock. Please."),
    ("joss", "For how long?"),
    ("vael", "I don't know."),
]
DOCK_MOMENTS = (
    (("turn", 5), [("vael", "Keep away from the edge! If one of you goes over, I'm the one who has to write to somebody!")]),
    (("hurt", "vael", .5), [("freja", "What's yours called? The one at home?"), ("vael", "Don't. Don't do that.")]),
)
DOCK_WON = (
    ("vael", "Stop. That's enough. I'm not having anybody killed over this."),
    ("vael", "There's the Ninth. It's the outside ring. They'll find room for you out there. They always do, and I don't know what with. I'll put down that you were weighed, and that you came to nothing. All forty-six of you."),
    ("maren", "They'd dismiss you for that."),
    ("vael", "They'd put me on the Ninth for it. That's where they put people."),
    ("freja", "Thank you."),
    ("vael", "Don't thank me. There's a notice on the bridge. You should read it before you unpack."),
)
_ask(AFTERWARDS, "dock5", [
    ("vael", "I've got to write down what you're here for. Your mapmaker's told half the city that you're experts."),
    ("maren", "I had to say something. They weren't going to let me bring you."),
    ("vael", "Are you? They'll ask me, out there. It's all that they'll ask me."),
], "What do you tell him?",
    Pick("'We've come to help'", "said fix", (
        ("joss", "We've come to stop it falling."),
        ("vael", "Can you do that?"),
        ("joss", "We've stopped things before."),
        ("vael", "I'll tell them tonight. You don't know how much they'll want to hear it."),
        ("tarek", "Joss. We don't know anything about it."),
        ("joss", "I know. Did you see his face, though?"),
    ), "The Ninth", True, "You told them that you'd come to stop it.", lean={"quiet": 1, "stay": 1}),
    Pick("'We don't know anything'", "said nothing", (
        ("joss", "We're not experts. I grew up over a bakery. We don't know why it's falling, and we don't know how to stop it."),
        ("vael", "Then why have you come?"),
        ("joss", "Somebody asked us."),
        ("vael", "I'll tell them that, then. It won't make you any friends."),
        ("tarek", "Good. If they know that, they'll pack."),
    ), "The Ninth", False, "You told them that there was nothing you could do.", lean={"truth": 2}))

# ======== the Ninth, while there's still one
NINTH_ARRIVE = [
    ("bashir", "Mind the step, it moves. Come in, come in. How many? Forty-six. All right. That's all right. Somebody put more water in the rice."),
    ("joss", "You don't know who we are."),
    ("bashir", "You're cold. I know that much."),
    ("tomas", "Every new person's another few seconds on that bridge. You know that, Bashir. I'm not saying send them back. I'm saying that somebody should say it."),
    ("bashir", "And now somebody has. Get them some bowls."),
    ("freja", "What does the notice say?"),
    ("luz", "'The Ninth Ring will be released at noon on the first of the month. Residents will be rehoused as places allow.'"),
    ("tarek", "'As places allow.'"),
    ("luz", "There are three hundred and twelve of us, counting you. They've found eighty."),
    ("joss", "Who decides which eighty?"),
    ("bashir", "There's a man at the Weigh House. They say that he's from Earth, like us. They say he does it all with a pencil."),
]

# ======== the chain underneath
CHAIN_LINES = [
    ("luz", "They're on the chain again. That's the third night. You can hear them chipping."),
    ("joss", "Who is?"),
    ("luz", "The Veyr. They live up in the high rocks. They come down here after dark, and they cut bits out of the stone that's holding us up, and they carry it home in baskets."),
    ("tarek", "What do they want it for?"),
    ("luz", "I don't know. Nobody's ever asked them. They've got axes."),
]
CHAIN_TALK = [
    ("irrik", "Go back down. This isn't yours."),
    ("joss", "There are three hundred people standing on it."),
    ("irrik", "There were sixty standing on ours. It went on Tuesday."),
    ("tarek", "How many of them got off?"),
    ("irrik", "We can fly. The ones who were old enough."),
    ("joss", "How old do they have to be?"),
    ("irrik", "About four."),
    ("irrik", "My father's holding up what's left with a few hundredweight of this, and I need one more piece. You'll drop a hand's width. You won't even spill your tea. So get out of my way."),
]
CHAIN_MOMENTS = (
    (("turn", 5), [("tarek", "If you cut that, it won't stop at a hand's width! Look at the crack!"), ("irrik", "I've looked at cracks all my life!")]),
    (("hurt", "irrik", .5), [("irrik", "I've got two sisters in that nest!"), ("joss", "I've got a whole town up here!")]),
)
CHAIN_WON = (
    ("irrik", "Go on, then. Throw me off. I've seen it done to us."),
    ("joss", "Nobody's throwing anybody off. How much do you need?"),
    ("irrik", "What?"),
    ("tarek", "The stone. How much does it take to hold up a nest?"),
    ("irrik", "That piece. The one I've been cutting. It's nearly out."),
)
ASKED_WHY = other("chain5", "The Loose Stone", "Keep Irrik alive", 6, ("stormhawk", "harpy", "skate", "harpy", "stormhawk", "skate"), [
    ("joss", "We're not armed. Well. We are. But we've put them down. Will you tell me what it's for?"),
    ("irrik", "You're asking?"),
    ("joss", "Yes."),
    ("irrik", "It holds up a nest. Ours went on Tuesday, with sixty of us on it. The ones who could fly are all right. You have to be about four, before you can fly."),
    ("tarek", "And there's another one going."),
    ("irrik", "My sisters are in it. Tikka and Sree. They're two."),
    ("irrik", "Be quiet. Don't move. It hums, when you cut it, and things come to listen."),
], (
    ("irrik", "They've gone. You could have let them have me."),
    ("joss", "I don't think that I could."),
    ("irrik", "Nobody's ever come up here and asked. My father says you never will. I'm going to have a bad time telling him."),
    ("irrik", "That piece is nearly out. I could finish it with my hands."),
), "Irrik", ((("turn", 5), [("irrik", "It's the humming! They think that it's one of their young!")]),), "skyrock", WIND, "ragged")
_ask(BEFORE, "chain5", CHAIN_LINES, "There are six Veyr on the chain. What do you do?",
     Pick("Drive them off it", "veyr fought", lean={"quiet": 1}),
     Pick("Climb up and ask them why", "veyr asked", who="Irrik", did="You put your weapons down and asked him what it was for.", lean={"truth": 1, "stay": 1}, fight=ASKED_WHY))
_ask(AFTERWARDS, "chain5", [
    ("luz", "If you let him have that, we'll feel it. Everybody will. We've only got till the first as it is."),
    ("irrik", "Tikka's the loud one. Sree doesn't say anything yet. She just holds on to your foot."),
    ("tarek", "It's three hundred people or it's two, Joss. I can't make that come out right."),
    ("joss", "It isn't, though. It's some of the three hundred, maybe. And it's those two for certain."),
], "Do you let him take the stone?",
    Pick("Let him take it", "stone given", (
        ("joss", "Take it. Quickly, before I think about it."),
        ("irrik", "I'll remember what you look like."),
        ("luz", "It dropped. Did you feel that? That was the whole ring."),
        ("tarek", "That was more than a hand's width."),
    ), "Kesk", True, "You gave his son the stone, and the Ninth dropped a foot.", heart=("irrik", 12), lean={"road": 1, "stay": 1}),
    Pick("Keep it where it is", "stone kept", (
        ("joss", "I can't. There are people asleep on it."),
        ("irrik", "I know. I'd have said the same. You'd better learn their names, though. There'll be nobody else down here who knows them."),
        ("joss", "Tikka and Sree."),
        ("irrik", "Tikka's the loud one."),
    ), "Kesk", False, "You sent his son home with an empty basket.", lean={"quiet": 1, "line": 1}))

# ======== the Weigh House
WEIGH_TALK = [
    ("orrin", "The office is shut. You can leave a letter."),
    ("joss", "We're from the Ninth. We want to see the list."),
    ("orrin", "Everybody wants to see the list. I had a woman here on Monday who'd brought her baby's shoes. She wanted to know how much they weighed."),
    ("freja", "What did you tell her?"),
    ("orrin", "An ounce and a half. He came down and did it himself. Then he went back up, and he didn't eat for two days."),
    ("tarek", "He's the one who picks."),
    ("orrin", "Before he came, they dropped the Eleventh with everybody still on it. Nine hundred people. The council said that nobody could have known. He sat down with a pencil, and he knew about the next one to the hour. They lost thirty-one on the Tenth. That's what he did. He turned nine hundred into thirty-one."),
    ("joss", "And how many's it going to be this time?"),
    ("orrin", "He thinks that he can get it to none. He's that close. So you're not going up there to stand in his light and call him a murderer. I've thrown out better people than you for it."),
]
WEIGH_MOMENTS = (
    (("turn", 5), [("freja", "There's somebody at the window!"), ("orrin", "You leave him be!")]),
    (("hurt", "orrin", .5), [("orrin", "You don't know what it costs him!"), ("tarek", "Then he can tell us himself!")]),
)
WEIGH_WON = (
    ("orrin", "Go back up, sir. I've got it in hand."),
    ("lund", "It's all right, Orrin. I heard somebody shouting. It sounded like."),
    ("lund", "It sounded like."),
    ("freja", "William?"),
    ("joss", "Freja? What is it?"),
    ("lund", "You've cut your hair."),
    ("freja", "You put the coffee on. I sent you a message from the bus, and you wrote back that you'd put the coffee on."),
    ("lund", "I did. I let it go cold. I thought that you'd missed your stop."),
    ("freja", "I've looked for you on every list that I've ever seen. Nine years. I've read names off walls."),
    ("lund", "Every ring that I let go, I had the houses filled first. Flour, and tools, and blankets, for whoever was underneath. I sewed my name in the blankets. I thought, if she's anywhere, she'll be the one that they bring the sick ones to."),
    ("freja", "There was a boy. Somebody left him on my step. He had a label."),
    ("lund", "Did it get there warm?"),
    ("freja", "Yes. It got there warm."),
)
_ask(AFTERWARDS, "weigh5", [
    ("lund", "Come up. All of you. There's a fire. I should tell you before you come in, because you'll see the shoes by the door."),
    ("ione", "William? Who is it? Is it about the Ninth?"),
    ("lund", "Ione, this is Freja."),
    ("ione", "Oh."),
    ("ione", "He told me about you before he told me his own surname. I always thought that he must have made you a bit better than you were. People do."),
    ("freja", "How long?"),
    ("lund", "Five years. I waited for three. I know that isn't."),
    ("freja", "No. It's a long time, three years."),
    ("anna5", "Papa? Is it morning?"),
    ("lund", "No, Anna. Go back to sleep."),
    ("freja", "Anna."),
    ("ione", "That was me. He was ashamed to ask me for it. He said that the two of you had been keeping it for somebody."),
    ("tarek", "Freja. We can go. You only have to say."),
    ("ione", "There's soup. I don't know what else to say to you. There's soup, and you look frozen."),
], "What do you say to Freja?",
    Pick("'Stay here tonight. We'll manage'", "freja stays", (
        ("joss", "Stay. Talk to him. We'll manage for a few days."),
        ("freja", "I counted you both on that hill. I said that I'd never not know where you were again."),
        ("tarek", "You'll know where we are. We'll be on the Ninth, eating rice. Go on."),
        ("freja", "I don't know what I'm going to say to him."),
        ("tarek", "He doesn't either. You can see it from here."),
        ("freja", "Tarek."),
        ("tarek", "Go and have some soup."),
    ), "Ione", True, "You left her at a table with her husband and his wife.", heart=("freja", 14), lean={"truth": 1, "stay": 1}),
    Pick("'You don't have to do this tonight'", "freja came", (
        ("joss", "You don't have to do this tonight. Come back with us."),
        ("freja", "Yes. I can't. I can't sit at that table."),
        ("lund", "Freja, there's so much that I."),
        ("freja", "I know. I made that coffee in my head every morning for nine years, William. You'll have to give me until tomorrow."),
        ("ione", "I'll leave the lamp on. I don't mean anything by it. I'll just leave it on."),
    ), "Ione", True, "You took her home, and the lamp stayed on all night.", heart=("freja", 10), lean={"line": 1, "quiet": 1}),
    Pick("'Ask him how many'", "freja asked", (
        ("joss", "Ask him how many."),
        ("tarek", "Not now, Joss."),
        ("freja", "No. He's right. How many, William?"),
        ("lund", "On the Ninth? If the weather holds, and they all go when the bell rings, then none. I only need another twenty minutes from somewhere."),
        ("freja", "And before?"),
        ("lund", "Thirty-one. I can tell you their names. I can tell you what they weighed."),
        ("freja", "Does Anna know what you do?"),
        ("lund", "She thinks that I work at the docks."),
        ("freja", "Show me the sheet. I want to see where your twenty minutes are. I know how long it takes to get people out of bed."),
    ), "William", True, "You made them talk about the Ninth instead of each other, and it helped.", heart=("freja", 2), lean={"truth": 2}))

# ======== Aurelion
AURELION_ARRIVE = [
    ("joss", "It's so quiet. Where is everybody?"),
    ("theron", "They're rehearsing. It's the Founders' Concert on the first. Three hundred voices. You must be the people who came up with Captain Vael."),
    ("tarek", "The first is the day that the Ninth goes."),
    ("theron", "Yes. That's at noon. The concert's in the evening."),
    ("joss", "You're going to sing. On the same day."),
    ("theron", "We sang when the Tenth went, and the Eleventh. My mother sang on the night that my father fell. I don't say it to shock you. It's the only thing we've got that everybody in the city can hear at the same time."),
    ("theron", "My name's Theron. I sit on the council. You'll want to hate me. I'd only ask that you look at the figures first."),
    ("joss", "We've seen the figures. We've met the people, too."),
    ("theron", "Then you're ahead of most of the council. There are two places that you could try for help. The Veyr have got wings, and no reason at all to lend them to us. And there's the House of Long Memory, where they keep whatever it is that we'd rather not know. You've time for one of them before the first. I'm sorry. I've worked that out as well."),
]

# ======== the Veyr
ROOST_TALK = [
    ("kesk", "That's close enough. You smell of the city."),
    ("joss", "We've come to ask for your help."),
    ("kesk", "So did they. Three of them, with spears, asking for their stone back. They're in that basket."),
    ("tarek", "They're boys."),
    ("kesk", "So was mine. He was three and a half. He'd have had his feathers by the autumn. I want somebody in that city to have to stand at a window and watch something fall."),
    ("joss", "It won't get him back."),
    ("kesk", "Do you think that I'm stupid? I know it won't."),
    ("joss", "Then give them to me."),
    ("kesk", "You'd have to come and take them."),
]
ROOST_MOMENTS = (
    (("turn", 5), [("joss", "There are three hundred people on that ring, and it goes in six days!"), ("kesk", "Six days! Nobody gave us six days! Nobody gave us a bell!")]),
    (("hurt", "kesk", .5), [("kesk", "My wife wanted to ask them for help, when the cracks came! I said that we'd never ask! I said it in front of everybody!")]),
)
ROOST_WON = (
    ("kesk", "That's enough. Bring the basket in. Gently. They're only boys."),
    ("joss", "How many of you are there who could carry something?"),
    ("kesk", "Forty."),
    ("tarek", "Could they carry a person?"),
    ("kesk", "A child. Not far. About as far as it is across a ring."),
    ("joss", "That's far enough."),
    ("kesk", "You want me to send my people down there, to catch theirs."),
    ("joss", "They're not theirs. The city doesn't want them either."),
    ("kesk", "I'll think about it. That's more than they ever did for us."),
)
_ask(AFTERWARDS, "roost5", [
    ("kesk", "I'll tell you what I think about. I think that when your bell rings, somebody in there's going to shut the gate."),
    ("kesk", "One of these three's called Emeric. He won't stop crying. He's told me that his brother's a captain on the docks."),
    ("tarek", "Vael."),
    ("kesk", "So I'll keep that one. If the gate's open on the day, he goes home. They'd open it for him. They won't for the others, and you know that they won't."),
], "What about the boy in the basket?",
    Pick("All three of them go home", "boys home", (
        ("joss", "No. They all go home. Today."),
        ("kesk", "And if the gate's shut?"),
        ("joss", "Then I'll have been wrong."),
        ("kesk", "That won't be any use to the people on the wrong side of it. All right. Cut them loose. You're a better man than I am. I hope it doesn't cost you much."),
    ), "Vael", True, "You sent his little brother home.", lean={"truth": 1, "road": 1}),
    Pick("Let him keep Emeric until then", "boy kept", (
        ("joss", "Don't hurt him."),
        ("tarek", "Joss."),
        ("joss", "It's three hundred people, Tarek. He'll be frightened for six days, and then he'll go home."),
        ("tarek", "I know. I'm only saying your name."),
        ("kesk", "He can sleep with the little ones. It's the warmest place. I'll send the captain a feather, so that he knows I mean it."),
    ), "Vael", False, "You left his little brother in a basket, to make him open a gate.", lean={"line": 2, "quiet": 1}))

# ======== the House of Long Memory
MEMORY_TALK = [
    ("quill", "We're closed. We've been closed for four hundred years, so please don't take it personally."),
    ("joss", "We want to know what happened to the first ring."),
    ("quill", "It fell."),
    ("tarek", "Why did it?"),
    ("quill", "I'm the only person alive who's read the answer to that. I read it when I was twenty-six. I used to sing. I haven't, since."),
    ("joss", "Then tell us."),
    ("quill", "If I tell you, you'll tell them, and they'll stop believing what the council says. And then one day the bell will ring, and some of them will stand there and say, 'Is that true?' They've got thirty minutes to get three hundred people over one bridge. I won't be the reason that they stopped to argue."),
    ("joss", "They've got a right to know."),
    ("quill", "They've got a right to be alive. I had to pick one. I pick it again every morning."),
    ("quill", "I'm eighty-one, and I'll burn the thing before I let you have it. Wardens, please."),
]
MEMORY_MOMENTS = (
    (("turn", 5), [("tarek", "What's in it that's worth this?"), ("quill", "Two pages! It's only two pages!")]),
    (("hurt", "quill", .5), [("quill", "They asked us for help! It's there in writing! They asked, and we wrote back!")]),
)
MEMORY_WON = (
    ("quill", "Let me sit down. It's the grey one, there, with the string round it."),
    ("tarek", "'To the council, from the Stone Watch. There are three hundred of us left at the chains, and there used to be nine hundred. We can't hold it by ourselves. Please send us your sons for one winter, so that ours can sleep.'"),
    ("joss", "Who are the Stone Watch?"),
    ("quill", "The Haldrun. The giants. They lived on the first ring, at the very bottom. They held up the stone. I think that they did it with their hands. It was meant to be three peoples, turn and turn about. But the Veyr had stopped coming, and we'd stopped coming, because we were busy."),
    ("tarek", "What did the council write back?"),
    ("quill", "'Your letter has been received.' That's the second page. And eleven days later, they cut them loose. It saved a great deal of weight."),
    ("joss", "With people on it."),
    ("quill", "They were asleep, we think. They'd been holding us up for two thousand years. They were very tired."),
)
_ask(AFTERWARDS, "archive5", [
    ("quill", "So now there are four of us who know. It doesn't get any lighter, I'm afraid. I thought that it might."),
    ("quill", "You could take it. I can't stop you. Or you could leave it here, and I'll do one thing for you instead. I've got keys to every gate in the city. Nobody remembers that I've got them."),
], "What do you do with the letter?",
    Pick("Take the letter", "letter taken", (
        ("joss", "They wrote it so that somebody would read it."),
        ("quill", "Yes. I've thought that, too, on the bad nights."),
        ("quill", "Keep it dry. And would you tell me, afterwards, what they say? I'd like to know if I was wrong. I'd like it very much if I was."),
    ), "Quill", False, "You took the letter that he'd kept hidden for fifty-five years.", items=("letter",), lean={"truth": 3}),
    Pick("Leave it, and take the keys", "keys taken", (
        ("joss", "Keep your letter. Which one's the gate to the Ninth?"),
        ("quill", "The black one. It sticks. You have to lift it."),
        ("tarek", "You'd have let us burn this place down for two pages. And you'd give us that?"),
        ("quill", "It's only a gate. Anybody can see what that's for."),
    ), "Quill", True, "You left his secret where it was, and he gave you the keys to the city.", lean={"quiet": 2, "line": 1}))

# ======== the night that it goes
DROP_TALK = [
    ("luz", "Up! Everybody up! Leave it! Leave all of it!"),
    ("joss", "Is that the bell? It's only Thursday."),
    ("bashir", "They said the first. It's three days till the first."),
    ("tomas", "It's going now! Look at the edge! Get to the bridge!"),
    ("nye", "The gate's shut. They've shut it on the other side. There's a man there with an order. He held it up to the bars for me, so that I could read it."),
    ("hale", "Forty at a time! That's the order! Get back behind the line!"),
    ("joss", "The ground's falling off behind us!"),
    ("hale", "I can see that! I've got eleven hundred people asleep behind me on the Eighth! If you all come over at once, then that one goes as well! Forty at a time! I've got to count you!"),
    ("tarek", "He's going to count them. He's really going to stand there and count them."),
    ("joss", "Then we open it ourselves. Stay off anything that's cracked. Go!"),
]
DROP_MOMENTS = (
    (("turn", 8), [("luz", "That's the school! That's the school gone!"), ("joss", "Keep moving! Don't look at it!")]),
    (("hurt", "hale", .5), [("hale", "My mum's on the Eighth! She's asleep back there!"), ("joss", "Then help us get them over!")]),
)
FREJA_COMES = (("with", "freja", 11), [
    ("freja", "Joss! Tarek! I'm on the other side! I'm coming through!"),
    ("tarek", "Stay there! Freja, stay where you are!"),
    ("freja", "He knew! He knew that it was tonight! He said it at supper, and he said it in the same voice that he'd asked me for the salt!")])
DROP_WON = (
    ("hale", "Open it. Open it. Just open it!"),
    ("tomas", "Two by two! Don't run! Hold on to whoever's in front of you!"),
    ("bashir", "Nadia? Has anybody seen Nadia? She's got the boys!"),
    ("tarek", "The chain's slipping. I can feel it in my feet. Joss, somebody's got to hold this end up, or the bridge goes with everybody on it."),
)
_ask(AFTERWARDS, "drop5", [
    ("tomas", "Where's Luz? The bell's still going. Why is the bell still going?"),
    ("nye", "She won't leave it. There are people out at the far end who haven't woken up. She said that as long as she can see somebody running, she's going to ring it."),
    ("tomas", "I can't let go of the winch. If I let go, the bridge drops. Joss. Please. I can't let go of it."),
    ("tarek", "I need you here. It's too heavy for two. There are forty people on those planks, and there are more behind them."),
    ("joss", "How long to the bell?"),
    ("nye", "Three minutes. And three minutes back."),
], "There isn't time for both.",
    Pick("Hold the bridge", "held", (
        ("joss", "I've got this side. Tomás, I'm sorry. I'm so sorry. Pull."),
        ("nye", "I'll go. I'm no use here. I can't lift anything."),
        ("tarek", "Keep coming! Don't look down! Keep coming!"),
        ("bashir", "That's them. That's my boys. That's all of us. Oh, thank God."),
        ("tomas", "I can still hear it."),
        ("tarek", "That's the last one. That's everybody that there is."),
        ("tomas", "I can still hear it."),
        ("joss", "It's stopped."),
    ), "Tomás", False, "You held the bridge. You didn't go back for Luz.", lean={"line": 2, "stay": 1}),
    Pick("Go back for Luz", "went back", (
        ("joss", "I'm going. Hold it for as long as you can."),
        ("tarek", "Joss!"),
        ("luz", "Who's that? Get off the ring! I'm not finished!"),
        ("joss", "Your dad sent me. Come on. They heard you. They all heard you."),
        ("luz", "There's a light on at the far end. There's still somebody."),
        ("joss", "I know. I know there is. Give me your hand."),
        ("tarek", "I can't hold it! Get off the planks! Everybody get off the."),
        ("tomas", "Luz. I've got you. I've got you. I've got you."),
        ("bashir", "Nadia was on the bridge."),
        ("bashir", "She was just in front of me. She had one in each hand. She was just in front of me."),
    ), "Bashir", False, "You let go of the bridge, and his wife and his sons were on it.", lean={"road": 2, "stay": 1}))

# ======== the steps
STEPS_START = [
    ("orrin", "They've been out there since it got light. I've put the shutters up. There's a child in the house."),
]
STEPS_TOMAS = STEPS_START + [
    ("tomas", "Move out of the way, Joss. I'm not here for you."),
    ("joss", "What are you going to do to him?"),
    ("tomas", "I'm going to show him what it weighs. I've got her bell rope. It's all that there was. I'm going to put it on his desk, and he can write it down."),
    ("freja", "Tomás. He's got a little girl."),
    ("tomas", "So did I."),
    ("tarek", "And after that? When you've done it, and she's seen it?"),
    ("tomas", "I don't know. I haven't got an after. Get out of my way."),
]
STEPS_BASHIR = STEPS_START + [
    ("bashir", "I sent him a dish of something every Friday. For six years. Did you know that? He always washed it before he sent it back."),
    ("joss", "Bashir. Come away. Come and sit down."),
    ("bashir", "You're telling me to sit down. You. You let go of the rope."),
    ("joss", "Yes."),
    ("bashir", "I can't be angry with you. I've tried. You went back for a girl. What sort of man would be angry about that? So it'll have to be him."),
    ("freja", "There's a child in there."),
    ("bashir", "I had two."),
]
STEPS_MOMENTS = {
    "held": ((("turn", 5), [("orrin", "There's a little girl behind this door! Will you look at yourselves!")]),
             (("hurt", "tomas", .5), [("tomas", "You were standing right there! You could have gone!"), ("joss", "I know! I know that I could!")])),
    "went back": ((("turn", 5), [("orrin", "There's a little girl behind this door! Will you look at yourselves!")]),
                  (("hurt", "bashir", .5), [("bashir", "Elias had his shoes on the wrong feet! I saw it! I was going to tell him, when we got over!")])),
}
STEPS_TOMAS_WON = (
    ("tomas", "I can't get up. I don't want to get up."),
    ("joss", "Then I'll sit down."),
    ("lund", "Let me through, Orrin. No. Let me through."),
    ("lund", "Mr Reyes. Her name was Luz, and she was twenty, and she rang it for thirty-four minutes. I'd only given you thirty. There were sixty people who came over in the last four. They were hers. I've got their names, if you want them."),
    ("tomas", "I don't want their names."),
    ("lund", "No."),
    ("tomas", "She used to time it. Every morning. She said that she could get from the bell to the bridge in two minutes and fifty seconds. She was proud of that."),
)
STEPS_BASHIR_WON = (
    ("bashir", "Let go of me. I'm finished. I haven't even got anything to hit him with."),
    ("lund", "Let me through, Orrin."),
    ("lund", "I've got one of your dishes. It's in the kitchen. I didn't know how to bring it back."),
    ("bashir", "Keep it."),
    ("lund", "Nadia, and Sami, and Elias. I had them down as a hundred and thirteen kilos, with their coats on."),
    ("bashir", "She'd lost weight."),
    ("lund", "Yes. I thought that she had."),
)
_ask(AFTERWARDS, "gate5", [
    ("vael", "The council wants him locked up. They say that it's to keep him safe. They'd also like people to know that it was his figure, and not theirs."),
    ("lund", "It was my figure."),
    ("freja", "Don't you dare help them, William."),
    ("lund", "The Eighth was starting to lean. If we'd waited for the first, we'd have lost the two of them together. Theron woke me up at four in the morning, and he asked me, and I said yes. I'd say it again. I've been sitting up there trying to find a way that I wouldn't."),
], "What happens to William?",
    Pick("He answers to the Ninth", "lund stands", (
        ("joss", "You don't answer to the council. You answer to them. They're sleeping on the floor of the concert hall. You can go and sleep there, too, and if anybody wants to ask you something, then they can ask."),
        ("lund", "Yes. All right. I'd like to take my pencil."),
        ("freja", "Leave the pencil."),
        ("ione", "I'll get his coat. Anna and I will come over in the morning. She might as well know where he works."),
    ), "The Ninth", True, "You made him go and look at them.", lean={"truth": 2, "line": 1}),
    Pick("Get him and his family out", "lund hidden", (
        ("joss", "Salvador's got a cabin. They can be on the ship before it gets dark."),
        ("vael", "There are people out there who've buried somebody today. You want me to tell them that he's gone?"),
        ("joss", "No. I want you to look the other way."),
        ("vael", "I'm getting very good at that."),
        ("freja", "Thank you. I know what that cost. I'd have asked you for it, and I'd have hated myself."),
    ), "The Ninth", False, "You got him away before anybody could ask him anything.", heart=("freja", 10), lean={"quiet": 2, "stay": 1}),
    Pick("Give him to the council", "lund jailed", (
        ("joss", "Take him."),
        ("freja", "Joss."),
        ("joss", "He said yes, Freja. He could have told us. You were sitting at his table, and he didn't even tell you to get your coat."),
        ("lund", "He's right. It's all right. Would you tell Anna that it's a work thing? It's not even a lie."),
    ), "Ione", False, "You gave her husband to the people who'd asked him to do it.", heart=("freja", -12), lean={"line": 2, "road": 1}))

# ======== the Eighth, and who's sitting at the desk now
LAKE_LINES = [
    ("vael", "I've been told to lock the inner gate at midnight. The Eighth's going. There are eleven hundred people on it, and the Seventh's got room for four hundred. After four hundred, I'm to shut it."),
    ("joss", "Whose number's that?"),
    ("vael", "Your friend's. I've been through it, and it's right. I've had the key in my hand for an hour, and it's right, and I can't make my legs walk back there."),
    ("tarek", "What's on the Seventh?"),
    ("vael", "Gardens, mostly. They belong to the old families. There's a lake."),
    ("tarek", "How much does a lake weigh?"),
    ("vael", "Nobody's ever asked me that."),
]
_ask(BEFORE, "eighth5", LAKE_LINES, "What do you do?",
     Pick("Let the lake out first", "lake out", (
         ("tarek", "There's a sluice. There's always a sluice. If I open it all the way, it'll take the wall and the summer houses as well."),
         ("vael", "My commander proposed to his wife in one of those."),
         ("joss", "Is there anybody in them?"),
         ("vael", "No. There never is. They only use them in August."),
         ("tarek", "Then mind your feet."),
     ), "The old families", False, "You put their lake, and four hundred years of roses, over the edge.", lean={"stay": 2, "line": 1}),
     Pick("Open the gate and get them in", "gate first", (
         ("joss", "There isn't time. Open it, and get people through, and we'll worry about the lake when they're standing in it."),
         ("vael", "It'll drop. It'll drop a long way, before it stops. If it stops."),
         ("joss", "I know."),
         ("freja", "There'll be people at the edge when it goes, Joss."),
         ("joss", "I know there will."),
     ), "The Eighth", True, "You opened the gate to all of them at once. Nine of them were too near the edge.", lean={"road": 2, "truth": 1}))
EIGHTH_TALK = [
    ("henrik", "Please stop there, Joss. I did ask them not to send anybody that I know."),
    ("joss", "There are seven hundred people on the wrong side of that gate."),
    ("henrik", "Six hundred and eighty-eight. It was seven hundred and four. I've been up for three nights, and I found a grain store that nobody had written down."),
    ("tarek", "Did you write down the lake?"),
    ("henrik", "The council says that the Seventh isn't available."),
    ("freja", "Isn't available."),
    ("henrik", "I was given the figure. I have to start from somewhere. If I begin asking whose garden it is, then I'll never get to the end of it, and I've only got until midnight. I can save four hundred and twelve people, properly, with a bell. Or you can open that gate, and there'll be eleven hundred on a ring that holds eight, and I'll have to watch."),
    ("joss", "You timed Tarek on that dam. Eleven hours. You told us that he should have fallen over after six."),
    ("henrik", "Yes. I never did find out why he didn't."),
    ("henrik", "I've got to ask the wardens to stop you. I'm so sorry. I do think that I'm right."),
]
EIGHTH_MOMENTS = (
    (("turn", 5), [("vael", "I've worn this coat for sixteen years! I've never once asked what was behind the hedge!")]),
    (("hurt", "henrik", .5), [("henrik", "I've checked it four times!"), ("tarek", "It isn't wrong, Henrik! Somebody gave you the wrong question!")]),
)
EIGHTH_WON = (
    ("henrik", "It's midnight. You'd better open it, then. I'd like to be told that I'm wrong. I'd honestly like that very much."),
    ("vael", "It's open. They're coming through. They're walking on the grass."),
    ("freja", "Is it holding?"),
    ("henrik", "It's dropped a foot. It's. No. The lake's going over the edge. Look at it. It's coming up again."),
    ("henrik", "It's holding eleven hundred. I had that lake down as 'ornamental'."),
    ("henrik", "I'd have shut it, Joss. I had my hand on it. I'd have gone home, and I'd have slept."),
)
_ask(AFTERWARDS, "eighth5", [
    ("henrik", "I don't know where I ought to go now. I've still got the key to the office."),
    ("tarek", "I've known you since the High Bridge. You made me soup on that dam, every night, and it was terrible."),
    ("henrik", "It was very bad soup, yes."),
], "What do you say to Henrik?",
    Pick("'Get your bag. You're with us'", "henrik back", (
        ("joss", "Get your bag."),
        ("henrik", "I nearly killed seven hundred people."),
        ("joss", "Yes. So you'd better come with us, where somebody can keep an eye on you."),
        ("henrik", "I'd feel better if you shouted at me."),
        ("joss", "I know. I'm not going to."),
    ), "Henrik", True, "You told him to get his bag.", heart=("henrik", 14), lean={"stay": 1, "road": 1}),
    Pick("'Go back, and do it properly'", "henrik desk", (
        ("joss", "Somebody's got to sit there. You were right about that. So go back, and ask them whose garden it is. Ask them every time. Write it on the top of the sheet."),
        ("henrik", "They'll dismiss me by the weekend."),
        ("joss", "Then you'll have had until the weekend."),
        ("henrik", "I'd better start with the council's wine cellar. It's enormous."),
    ), "Henrik", True, "You sent him back to the desk, with a better question.", lean={"line": 2, "truth": 1}),
    Pick("Say nothing", "henrik left", (
        ("henrik", "Joss?"),
        ("tarek", "He can't, Henrik. Not tonight."),
        ("henrik", "No. I see. Theron's asked for me, in any case. He's got something that he wants checked. I expect I'll see you."),
    ), "Henrik", False, "You walked past him, and you didn't say anything.", heart=("henrik", -14), lean={"quiet": 1, "line": 1}))

# ======== underneath
UNDER_TALK = [
    ("maren", "There isn't a map of this. I asked at nine different desks. They all said, 'Why would you want to go down there?'"),
    ("tarek", "Feel the wall. It's warm. It's like the back of a boiler."),
    ("joss", "There are three chairs."),
    ("maren", "Look at the arms of them. They're worn right down. People have sat here for a very long time."),
    ("freja", "That one's got claw marks on it. That one's our size. And that one isn't anybody's size."),
    ("tarek", "It's shifts. Three chairs, and three lots of people. I've worked in a room like this. You don't build something that needs the same man for ever. You build it so that somebody can go home."),
    ("joss", "So who's been doing it?"),
    ("freja", "There's something in the big one."),
    ("maren", "It's made of stone. They must have built it, whoever they were, when they couldn't do it any more. It's been holding on by itself, all this time. It's nearly worn through."),
    ("joss", "It's looking at us."),
    ("tarek", "It thinks that we've come to take it off the chain. I wouldn't let us, either."),
]
UNDER_MOMENTS = (
    (("turn", 5), [("maren", "Every time you hit it, the whole city shakes! Can't you hear that? That's plates! Those are people's plates!")]),
    (("hurt", "keeper", .5), [("tarek", "I'm not here to stop you! I'm your relief! Do you understand? You can go home!")]),
)
UNDER_WON = (
    ("tarek", "It's let go. It looked at me, and it let go."),
    ("joss", "Tarek, the floor's moving!"),
    ("freja", "Tarek? Don't sit there. Tarek, get out of it!"),
    ("tarek", "It's heavy. Oh, that's heavy. It isn't my arms. I can feel them, Joss. I can feel everybody who's walking about up there. There's somebody running a bath."),
    ("maren", "We've stopped falling. I don't mean that it's slowed down. We're going up."),
    ("joss", "Tarek? Can you hear us? It's been an hour. You have to come out of there."),
    ("tarek", "It can't have been. I've only just sat down."),
    ("freja", "Help me with him. Get his other arm. There's grey in your hair that wasn't there this morning."),
    ("maren", "It isn't broken. It was never broken. It's just that nobody's turned up."),
)
UNDER_FIRE = [
    ("freja", "I've had a proper look at you. I'd say that it was about a month. For one hour."),
    ("tarek", "It doesn't hurt."),
    ("freja", "Don't tell me that it doesn't hurt."),
    ("tarek", "There are nine thousand people up there, and there are about nine thousand hours in a year. I worked it out. They'd each do one. They'd each lose a month, every year, and nobody would ever have to ring that bell again."),
    ("joss", "That's not so bad."),
    ("tarek", "No. Now ask me who'd really end up in the chair."),
    ("joss", "Everybody from the Ninth."),
    ("tarek", "For money. It'd be a good wage, as well. They'd be grateful for it. They'd be old at forty, and after a while there'd be people upstairs who didn't know that there was a chair."),
    ("freja", "You don't know that."),
    ("tarek", "I kept the water on for twenty million people. Do you know how many of them ever asked me where it came from?"),
]
_ask(AFTERWARDS, "under5", [
    ("maren", "What do we tell them? They think that it's the stone. They've thought that it was the stone for a thousand years."),
    ("joss", "If we tell them that somebody could be sitting there, they'll want to know why nobody is."),
    ("tarek", "And then they'll want to know who's going to."),
], "Who do you tell?",
    Pick("Everybody", "chairs told", (
        ("joss", "Everybody. We'll stand in the avenue and shout it, if we have to."),
        ("maren", "I'll do a drawing. People believe a drawing."),
        ("freja", "There'll be some who say that it's a trick. And there'll be some who come down here tonight, by themselves, with a blanket."),
    ), "The city", True, "You told the whole city that there was a chair.", lean={"truth": 3}),
    Pick("Only the council", "chairs council", (
        ("joss", "The council. They can do something about it. If we tell everybody at once, they'll all be down here, pulling each other out of it."),
        ("tarek", "And you think that the council will tell them."),
        ("joss", "I think they might."),
        ("tarek", "All right. I hope so, too."),
    ), "Theron", True, "You told the council first, and trusted them with it.", lean={"line": 2, "quiet": 1}),
    Pick("Nobody, until we know more", "chairs kept", (
        ("joss", "Nobody. Not yet. Look at him, Freja. That was an hour."),
        ("freja", "They're going to find out that we knew."),
        ("joss", "I know they are."),
    ), "The city", False, "You found out how to hold it up, and you didn't tell them.", lean={"quiet": 3}))

# ======== the way over
LANCERS_TALK = [
    ("vael", "The council met at ten o'clock. They didn't ring for it. Theron's going to let all of it go, Joss. Every ring, tonight, with everybody asleep. He's going to keep the Spire, and six hundred people."),
    ("salvador", "There are ships in front of us! Three of them! They're very pretty, and they have cannon!"),
    ("joss", "Can we go round?"),
    ("drast", "Turn your ship about! The Spire's closed! Nobody lands until the morning!"),
    ("freja", "There won't be anybody left in the morning!"),
    ("drast", "There'll be six hundred! I've seen the list. It was done by lot, in front of me, and it was fair. I've got three children, and one of their names came out. He's nine."),
    ("tarek", "Then help us save the other two."),
    ("drast", "And if you're wrong? If I let you through, and you're wrong, then they all go. I've got one that's safe. I can't put him back in the hat. Don't ask me to do that."),
]
LANCERS_MOMENTS = (
    (("turn", 5), [("salvador", "He's put a hole in my ship! That's the second hole! I liked the first one better!")]),
    (("hurt", "drast", .5), [("drast", "Have you got children?"), ("tarek", "No!"), ("drast", "Then you don't know what you're asking me!")]),
)
LANCERS_WON = (
    ("drast", "Go on, then. I can't stop you. Go on."),
    ("drast", "He's called Aubin. He's on the second floor, in the blue room. If it goes wrong. If it goes wrong, would somebody just."),
    ("freja", "Yes. I'll go to him first."),
)

# ======== the Spire
SPIRE_TALK = [
    ("theron", "You've come up all those stairs. Sit down, if you'd like to. There's a little while yet."),
    ("joss", "Take your hand off that."),
    ("theron", "It's only a lever. It isn't even heavy. I've always thought that it should be."),
    ("theron", "There are nine thousand and forty people out there, and the stone's finished. It'll be this month, or it'll be next month. I can lose all of them slowly, with a bell each time. Or I can keep six hundred. It was done by lot. My daughter isn't on it. I'm not on it. I'm going down to sit with her, when I've done this. I've put on my good coat."),
    ("freja", "They're asleep."),
    ("theron", "Yes. I wanted to spare them the bell. Did you hear it, on the Ninth? I can't stop hearing it."),
    ("tarek", "There's another way. There are three chairs."),
    ("theron", "I know about the chairs. I've known since I was forty. It was in my grandfather's diary. It's a month for an hour, isn't it? Who would you have sent down there? I'd have had to make a list. Every year, for ever, I'd have had to make that list. I thought that this was kinder. I've gone over and over it, and I can't make it come out any other way."),
    ("joss", "You could have asked them."),
    ("theron", "And if they'd said no?"),
    ("theron", "I'm sixty-seven. I don't think that I could bear to find out that I was wrong. I've got to do it now, or I won't."),
]
SPIRE_MOMENTS = (
    (("turn", 5), [("theron", "They'll say that I was a monster. I know that. I only want there to be somebody left to say it.")]),
    (("hurt", "theron", .5), [("joss", "Your daughter's asleep down there!"), ("theron", "She's called Maia! Do you think that I don't know where she is?")]),
)
SPIRE_HENRIK = (("with", "henrik", 9), [("tarek", "Henrik! What are you doing up here?"), ("henrik", "He asked me if the sum was right! It is right! It's always right! I don't know how to stop it from being right!")])
SPIRE_WON = (
    ("theron", "Is it still up?"),
    ("joss", "Yes. They're all still asleep."),
    ("theron", "Oh. I was so sure."),
    ("freja", "Sit down. Give me your hand. Breathe in. That's your heart. It's all right, I've got you."),
    ("vael", "Joss, it's sinking. The whole city is. It's about a hand's width every hour. We've got until tomorrow night."),
)
GOODBYE = [
    ("vael", "They're awake. They're all out on the avenue. I told them everything. I thought that if it's going to be the last night, then I'd like to have said something true."),
    ("tarek", "There are the chairs. It'd hold. It'd cost every one of them a month, every year, for as long as they want to live up here. And somebody would have to make sure that it was every one of them."),
    ("maren", "Or I could land it. I think. We let it sink, and I steer. There's only one place that's flat enough, and it's the Colourless Country. There are nine villages there, and Saffron's in the middle of them. They'd have one day to get out of the way."),
    ("vael", "Or we do what we've always done, only properly. Open up the big houses, all of them, tonight. Put nine thousand people on the three inner rings, and let the rest go empty. Some of the families won't have it, and I'd have to be the one who makes them. It'd buy forty years. It might be fifty."),
    ("joss", "Why is it me?"),
    ("freja", "Because you're the only one who doesn't live here. Because all of them would rather that it was somebody else. I don't know, Joss. It's always got to be somebody."),
]
CHOICES = (("Ask them to sit in the chairs", "hold"), ("Bring the city down", "land"), ("Open the houses, and let the rings go", "cut"))
THEN = {
    "hold": [
        ("joss", "Ask them. Ask every one of them. If they say no, then it's no."),
        ("vael", "It's six thousand for, and some over. The old families were against it, mostly."),
        ("tarek", "Then the old families go first."),
        ("theron", "I'd like to be the first, if you'll let me. I don't know how much I've got left. I'd like to spend it on something."),
        ("irrik", "One of those chairs is ours. It's got our claws on it. I sat in it, just now. I could feel the nest. I could feel who was in it."),
        ("tarek", "I've cut it into the wall, as deep as I could. One hour, once a year, everybody. You can't pay somebody else to do it for you."),
        ("joss", "Will they keep to it?"),
        ("tarek", "For a while. Their children might. Then one day, somebody'll have a good reason. There's always a good reason."),
        ("irrik", "My father says that I'm to go with you. He says that somebody ought to know what you look like, if you ever need catching."),
    ],
    "land": [
        ("joss", "Bring it down."),
        ("della", "They came at four in the morning to tell us to get out. There are three hundred years of dye in those wells. Who said that they could do this?"),
        ("joss", "I did."),
        ("della", "Did you try to think of something else?"),
        ("joss", "Yes."),
        ("della", "Well. Then you'd better help me carry this."),
        ("vael", "It's down. It cracked from end to end, and there are eleven dead that I know of. There are nine thousand people standing in a field. Some of them won't let go of the railings."),
        ("theron", "What's that noise?"),
        ("freja", "That's a river. And that's the wind, in some trees."),
        ("theron", "I can't get my breath. Everything's so heavy."),
        ("freja", "The old ones aren't going to do well down here, Joss. They've never had to carry themselves before."),
        ("hollis", "There are nine thousand of them, and they don't know how to grow a potato. We've got two hundred and fifty people and one inn. I'm going to need a longer table."),
        ("vael", "I'm a dock captain, and there isn't a dock. Have you got any use for one?"),
    ],
    "cut": [
        ("joss", "Open the houses."),
        ("vael", "I knocked first. I want you to know that. I knocked at every one of them."),
        ("hale", "There was an old man at the fourth house who wouldn't let go of the door. I had forty people stood behind me in the cold. I didn't push him hard. I didn't think that it was hard."),
        ("freja", "How many?"),
        ("vael", "Seventeen. And nine thousand and twenty-three with a roof over them."),
        ("joss", "Before you ring it, look. Look in every house on every ring. Look under the beds."),
        ("tarek", "They're empty. I've been round twice. I shut all the doors. I don't know why I shut the doors."),
        ("vael", "There they go."),
        ("ione", "I've got thirty people in my kitchen, and one of them's already telling the others that they use too much water."),
        ("vael", "They want me on the council. They say that they'd feel safer."),
        ("hale", "Can I come with you? I was good at it, Joss. I don't want to be anywhere that needs me to be good at it."),
    ],
}
COFFEE = [
    ("freja", "I said goodbye to William. I took my time over it."),
    ("joss", "Are you all right?"),
    ("freja", "I had a picture of a kitchen, and I carried it about for nine years. It was a good picture. But he's a person, and so am I, and it's somebody else's kitchen. Anna gave me a drawing. I've got very big hands in it."),
    ("tarek", "I've made some coffee."),
    ("freja", "Is it hot?"),
    ("tarek", "Yes."),
    ("freja", "Then budge up."),
]
LAST = [
    ("maren", "Can anybody else hear that?"),
    ("joss", "It's a horn. It's a long way up."),
    ("vael", "There isn't anything further up than us."),
    ("tarek", "Somebody felt me sit down."),
    ("joss", "What?"),
    ("tarek", "In the chair. There was somebody else on the other end of it. It was like when you pick up one side of a table, and the other side comes up as well. I thought that I'd imagined it."),
    ("joss", "Who was it?"),
    ("tarek", "I don't know. But they were very tired. And I think they've been waiting a long time for somebody to write back."),
]
TO_COME = "Somebody's answered, from a long way up. That's Chapter 6, and it isn't here yet. Until then, there are still people up here who need something."

DROP_FIRE = [
    ("joss", "What's that? Is that singing?"),
    ("freja", "It's the concert. They've brought it forward. Theron says that it's so that people don't panic."),
    ("freja", "I went to see William. He'd got the sheet of paper there. He asked me if he'd done it wrong. I went through it three times, Joss, and I couldn't find a mistake."),
    ("tarek", "Then what's the matter with it?"),
    ("freja", "It doesn't say who they are."),
    ("joss", "I had to pick. Between her and them. It took me about as long as it takes to say it."),
    ("freja", "I know."),
    ("joss", "He does it with a pencil, and I did it with a rope. I don't know that there's any difference."),
    ("tarek", "You were on the bridge. That's the difference. You'd have gone with it."),
]
HENRIK_FIRE = [
    ("henrik", "I went up and looked at his desk, while you were all shouting. He's already ruled the lines for the Eighth."),
    ("joss", "They're doing the Eighth?"),
    ("henrik", "In nine days. It lost eleven tons last Tuesday, all from one side. It was a street that came from Earth, I think. It just went, like the ones at home. So it's started to lean. There are eleven hundred people on it, and nobody at the desk."),
    ("tarek", "Henrik. No."),
    ("henrik", "Who, then? If nobody does the sum, it doesn't stop falling. It only falls without a bell."),
    ("freja", "You saw what it did to him."),
    ("henrik", "I saw what he got it down to. I think that I could do better. I've thought about it all day, and I can't find the argument against it. I'd be very grateful if one of you could."),
    ("joss", "I don't want you to be the one who picks."),
    ("henrik", "No. Nobody wants it to be anybody. That's why it's always somebody that you don't know."),
]
FIRES = {"drop5": DROP_FIRE, "gate5": HENRIK_FIRE, "under5": UNDER_FIRE}


# ======== how it fits together
began = lambda st: "chapter 5" in st.talked
chose = lambda st, *keys: any(f"chose {k}" in st.talked for k in keys)
asked = lambda st: next((p for p in ("roost5", "archive5") if p in st.done), None)          # which of the two you had time for
ROAD = ("dock5", "ninth", "chain5", "weigh5", "aurelion", "drop5", "gate5", "eighth5", "under5", "lancers5", "spire5")
WORDS = {"dock5": "Get off the ship, and on to the Long Dock", "ninth": "Go to the Ninth, the ring on the outside", "chain5": "See who's on the chain under the Ninth", "weigh5": "Find the man at the Weigh House", "aurelion": "Go into Aurelion and ask for help",
         "drop5": "Do what you can for the Ninth. When you're ready, go to the bridge", "gate5": "There's a crowd on the Weigh House steps", "eighth5": "Meet Captain Vael at the gate to the Eighth", "under5": "Go down and see what's holding it up",
         "lancers5": "Get to the Spire, before it's too late", "spire5": "Climb the Spire", "roost5": "", "archive5": ""}


def opens(st):
    d, here = st.done, began(st)
    after = lambda p: here and p in d
    both = after("aurelion") and not asked(st)
    return {"skyship": here, "dock5": here, "ninth": after("dock5"), "chain5": after("ninth"), "weigh5": after("chain5"), "aurelion": after("weigh5"), "roost5": both, "archive5": both, "eyrie": after("roost5"), "memory": after("archive5"),
            "drop5": here and bool(asked(st)), "gate5": after("drop5"), "eighth5": after("gate5"), "under5": after("eighth5"), "lancers5": after("under5"), "spire5": after("lancers5")}


def shut(st, place):
    """The Ninth isn't there any more, and you only had time for one of the other two."""
    if place in ("ninth", "chain5", "tenth5"):
        return "drop5" in st.done
    if place == "seller5":
        return "drop5" in st.done and place not in st.done
    return place in ("roost5", "archive5", "eyrie", "memory") and bool(asked(st)) and asked(st) != {"eyrie": "roost5", "memory": "archive5"}.get(place, place)


def goals(st):
    if not began(st):
        return []
    now = [(p, WORDS[p]) for p in ROAD if p not in ("drop5",) or asked(st)]
    if "aurelion" in st.done and not asked(st):
        now = [("nothing yet", "Ask the Veyr for help, or the House of Long Memory. There's only time for one")]
    return now


def too_late(st, q):
    """Nobody can give you a quest, or thank you for one, if they're not there."""
    gone = "drop5" in st.done and q.giver in NINTH_ONLY and f"done {q.id}" not in st.talked
    return gone or q.place and q.place in low.PLACES and shut(st, q.place) and f"done {q.id}" not in st.talked


NINTH_ONLY = set()                  # skyside.py fills this in


def map_now(st):
    return "skyland" if chose(st, "land") else "sky2" if "drop5" in st.done else "sky"


LATER = {"dock5": "There's still a bit of rope on the end cradle.", "drop5": "Half a bridge. Somebody comes every morning and sweeps it.", "gate5": "Somebody's left a pair of small shoes on the top step.",
         "under5": "There are names cut in the wall, one under another, and an hour next to each.", "skyship": "Salvador's ship. She's got two holes in her."}


def about(st, p):
    if chose(st, "land") and p.id == "aurelion":
        return "It's in a field now. The fountains still work."
    return LATER[p.id] if p.id in LATER and "drop5" in st.done and p.id in st.done and p.kind != "wild" else p.text


def due(st):
    return "hill4" in st.done and any(f"chose {k}" in st.talked for k in chapter4.THEN) and not began(st)


def begin(st):
    st.talked.add("chapter 5")
    st.saved = None
    st.trouble.clear()
    st.done.add("skyship")
    st.at = "skyship"
    return [x for who in ("salvador", "maren") for x in st.comes(who)]


def outcome(st, key):
    st.talked.add(f"chose {key}")
    return []


# ---- who got off. Every one of these is something that you did, or didn't
HELPED = (("said nothing", 30), ("freja asked", 15), ("stone kept", 10), ("held", 40), ("went back", 8), ("boy kept", 20), ("keys taken", 25))
QUESTS = {"winch5": 25, "door5": 15, "places5": 20}


def got_off(st):
    """How many of the three hundred and twelve are still alive. Nobody could ever have got all of them."""
    n = 118 + sum(k for key, k in HELPED if chose(st, key)) + sum(k for q, k in QUESTS.items() if f"done {q}" in st.talked)
    return min(AT_BEST, n + (55 if "roost5" in st.done else 30))


def lived(st, who):
    """Whether somebody you knew on the Ninth is still here."""
    if who == "luz":
        return not chose(st, "held")
    if who in ("nadia", "sami", "elias"):
        return not chose(st, "went back")
    if who in ("ansa", "corin"):
        return "done door5" in st.talked
    if who == "nye":
        return not chose(st, "held")
    return True


def register(st):
    """Nye's register: everybody you might have met, and whether they're still here."""
    return [(name, lived(st, who)) for who, name in (("bashir", "Bashir"), ("nadia", "Nadia"), ("sami", "Sami, 8"), ("elias", "Elias, 6"), ("tomas", "Tomás"), ("luz", "Luz, who rang the bell"), ("ansa", "Ansa"), ("corin", "Corin, who built three houses"), ("nye", "Nye, who read out the list"))]



# ---- who comes and who goes
def freja_goes(st):
    """She keeps what she's wearing. She's only across the city."""
    p = next((p for p in st.party if p.id == "freja"), None)
    if p:
        st.party.remove(p)
        st.away.append(p)
        if st.rest and len(st.party) < 3:
            st.swap(st.rest[0])
    return ["Freja is staying with William for a few days."]


def freja_back(st):
    p = next((p for p in st.away if p.id == "freja"), None)
    if not p:
        return []
    st.away.remove(p)
    p.level = max(p.level, round(sum(o.level for o in st.party) / len(st.party)))
    if len(st.party) >= low.MAX_SIDE:
        st.rest.append(st.party.pop())
    st.party.insert(min(2, len(st.party)), p)
    return ["Freja came back."]


def after_drop(st):
    return freja_back(st)


def after_gate(st):
    """He's thought about it all day, and he can't find the argument against it."""
    return ["Henrik has taken William's place at the Weigh House."] if st.leave("henrik") else []


low.AFTER.update(drop5=after_drop, gate5=after_gate)
chapter4.JOINS_BY.update({"henrik back": "henrik"})


def told(st, key):
    """Anything else that happens straight after you've chosen."""
    return freja_goes(st) if key == "freja stays" else []


def fire(st, place):
    return FIRES.get(place)


def goodbye(st):
    return GOODBYE


def choices(st):
    return CHOICES


def decide(st, key):
    st.talked.add(f"chose {key}")
    k = "freja|tarek"
    st.bonds[k] = st.bonds.get(k, 0) + 12
    return st.comes({"hold": "irrik", "land": "vael", "cut": "hale"}[key])


def after(st, key):
    return THEN[key] + COFFEE + LAST


# ---- the fights
Place = low.Place
SKY = (("Hawk", 1), ("Gargoyle", 1), ("Drake", 10), ("Young Gold Dragon", 16))


def _place(id, name, pos, text, goal, seed, gang, talk, won, moments, who, job, hp, look="skycity", weather=None, reward=(0, ()), wild=SKY, **more):
    low.PLACES[id] = Place(id, name, pos, text, look=look, foes=low.GANG, wild=wild, weather=weather, reward=reward, region="sky",
                           fight=chapter_fight(id, name, goal, seed, gang, talk, won, moments, who, job, hp, look=look, weather=weather, **more))


def _town(id, name, pos, text, look="skycity"):
    low.PLACES[id] = Place(id, name, pos, text, "town", region="sky", look=look)


low.PLACES["skyship"] = Place("skyship", "The Ship", (112, 590), "Salvador's ship. She got you here, and she won't get you back for a while.", "camp", region="sky", look="deck")
_place("dock5", "The Long Dock", (206, 508), "It sticks out over nothing. It's shaking.", "Defeat Vael", 5, ("ringwarden", "sentinel", "bombardier", "lancer", "mender", "sentinel"), DOCK_TALK, DOCK_WON, DOCK_MOMENTS, "vael", "Knight", 1.5, "skyring", WIND, (600, ("shield6",)))
_town("ninth", "The Ninth", (352, 556), "The outside ring. Three hundred and twelve people, one kitchen and one bell.", "skyring")
_place("chain5", "Under the Ninth", (322, 652), "The chain that holds the Ninth. Somebody's cutting it.", "Defeat Irrik", 7, ("Skylancer", "talon", "windbow", "diver", "thunderpriest", "veyrguard"), CHAIN_TALK, CHAIN_WON, CHAIN_MOMENTS, "irrik", "Skylancer", 1.35, "skyrock", WIND, (600, ("bow6",)))
_place("weigh5", "The Weigh House", (556, 376), "There's a lamp on in the top window. There always is.", "Defeat Orrin", 4, ("Oathbearer", "ringwarden", "stormcaller", "sentinel", "mender", "bombardier"), WEIGH_TALK, WEIGH_WON, WEIGH_MOMENTS, "orrin", "Oathbearer", 1.45, reward=(640, ("staff6",)))
_town("aurelion", "Aurelion", (778, 356), "Two thousand years old, and very quiet.")
_place("roost5", "The High Perches", (330, 258), "The Veyr don't like visitors. They've got a basket hanging over the edge.", "Defeat Kesk", 6, ("Legionnaire", "talon", "windbow", "diver", "thunderpriest", "veyrguard"), ROOST_TALK, ROOST_WON, ROOST_MOMENTS, "kesk", "Legionnaire", 1.45, "veyr", WIND, (640, ("spear6",)))
_place("archive5", "The Shut Library", (980, 172), "It's been closed for four hundred years. There's a light on.", "Defeat Quill", 8, ("Oracle", "ringwarden", "sentinel", "stormcaller", "ironhound", "mender"), MEMORY_TALK, MEMORY_WON, MEMORY_MOMENTS, "quill", "Oracle", 1.5, "skylib", reward=(640, ("tome6",)))
_town("eyrie", "The Aerie", (206, 180), "A whole clan on one rock. Everybody's got somebody on their back.", "veyr")
_town("memory", "The Long Memory", (1108, 138), "Nine people and four hundred thousand books.", "skylib")
_place("gate5", "The Weigh House Steps", (640, 446), "They've been here since it got light.", "Defeat Tomás", 5, ("Juggernaut", "axeman", "thrower", "guard", "healer", "spearman"), STEPS_TOMAS, STEPS_TOMAS_WON, STEPS_MOMENTS["held"], "tomas", "Juggernaut", 1.4, reward=(680, ("bellrope",)))
_place("eighth5", "The Gate to the Seventh", (884, 486), "Roses on one side of it, and eleven hundred people on the other.", "Defeat Henrik before midnight. Keep Vael up.", 6, ("Hourwright", "ringwarden", "lancer", "stormcaller", "mender", "sentinel"), EIGHTH_TALK, EIGHTH_WON, EIGHTH_MOMENTS, "henrik", "Hourwright", 1.6, "skygarden", None, (720, ("sword6",)), along="vael")
_place("under5", "The Bottom of the City", (716, 600), "There are nine hundred steps, and nobody's been down them.", "Defeat the Keeper", 9, ("colossus", "ironhound", "drone", "ironhound", "drone", "colossus"), UNDER_TALK, UNDER_WON, UNDER_MOMENTS, "keeper", "Juggernaut", 2.1, "skydeep", reward=(760, ("heavy6",)))
_place("lancers5", "The Way to the Spire", (1056, 400), "Three ships, and a lot of sky.", "Defeat Drast", 7, ("Legionnaire", "lancer", "bombardier", "lancer", "mender", "stormcaller"), LANCERS_TALK, LANCERS_WON, LANCERS_MOMENTS, "drast", "Legionnaire", 1.5, "deck", WIND, (760, ("light6",)))
_place("spire5", "The Spire", (902, 220), "The oldest thing in the sky. There's a lever at the top.", "Defeat Theron", 11, ("Oracle", "ringwarden", "stormcaller", "lancer", "mender", "sentinel"), SPIRE_TALK, SPIRE_WON, SPIRE_MOMENTS, "theron", "Oracle", 1.9, reward=(1400, ("robe6",)))
low.SKIES.update(drop5="night", eighth5="night", lancers5="night", spire5="night", under5="dusk", gate5="dusk", archive5="dusk", chain5="dusk")


def _bridge(moments):
    """The Ninth, with one way off it, and less of it every round."""
    made = chapter_fight("drop5", "The Last Night of the Ninth", "Defeat Hale, and stay off anything that's cracked", 3, ("Knight", "ringwarden", "sentinel", "bombardier", "mender", "ringwarden"), DROP_TALK, DROP_WON, moments, "hale", "Knight", 1.3, look="skyring", weather=WIND)

    def build(saved=None, party=None):
        b = made.build(saved, party)
        safe = max(u.pos[1] for u in b.side("foe"))
        rows = [y for y in range(b.d - 1, max(5, min(safe, b.d // 2)), -1)]
        b.going = [{(x, y) for y in rows[i:i + 2] for x in range(b.w) if b.inside((x, y))} for i in range(0, len(rows) - 1, 2)]
        b.going = [s for s in b.going if s]
        b.goes = len(b.units) + 4
        return b
    from dataclasses import replace
    return replace(made, build=build)


low.SHAPED["drop5"] = ("deep", None)
DROPS = {False: _bridge(DROP_MOMENTS), True: _bridge((*DROP_MOMENTS, FREJA_COMES))}
low.PLACES["drop5"] = Place("drop5", "The Bridge to the Eighth", (476, 496), "It's the only way off the Ninth. Two people can walk side by side.", look="skyring", foes=low.GANG, wild=SKY, weather=WIND, region="sky", reward=(700, ("hammer6",)), fight=DROPS[False])
STEPS = {"held": low.PLACES["gate5"].fight,
         "went back": chapter_fight("gate5", "The Weigh House Steps", "Defeat Bashir", 5, ("Monk", "axeman", "thrower", "guard", "healer", "spearman"), STEPS_BASHIR, STEPS_BASHIR_WON, STEPS_MOMENTS["went back"], "bashir", "Warsaint", 1.35, look="skycity")}
SPIRES = {False: low.PLACES["spire5"].fight,
          True: chapter_fight("spire5", "The Spire", "Defeat Theron", 11, ("Oracle", "ringwarden", "Hourwright", "lancer", "mender", "sentinel"), SPIRE_TALK, SPIRE_WON, (*SPIRE_MOMENTS, SPIRE_HENRIK), "theron", "Oracle", 1.9, second=("henrik", "Hourwright", 1.1), look="skycity")}
chapter4.VARIANT.update(drop5=lambda st: DROPS[any(p.id == "freja" for p in st.away)], gate5=lambda st: STEPS["went back" if chose(st, "went back") else "held"], spire5=lambda st: SPIRES[chose(st, "henrik left")])
highroad.ARRIVE.update(ninth=NINTH_ARRIVE, aurelion=AURELION_ARRIVE)
low.LANDMARK.update(dock5=("pylon",), chain5=("anchor",), weigh5=("weighhouse",), roost5=("totem",), archive5=("orrery",), gate5=("weighhouse",), eighth5=("gatehouse",), under5=("chair5",), spire5=("heartstone",), drop5=("belltower",))
low.ROADS.update({
    ("hill4", "skyship"): (), ("skyship", "dock5"): ((150, 556),), ("dock5", "ninth"): ((276, 540),), ("ninth", "chain5"): ((350, 612),), ("ninth", "drop5"): ((420, 540),), ("drop5", "weigh5"): ((516, 440),), ("dock5", "weigh5"): ((300, 436), (430, 410)),
    ("weigh5", "aurelion"): ((664, 372),), ("weigh5", "roost5"): ((440, 320),), ("roost5", "eyrie"): ((268, 216),), ("aurelion", "archive5"): ((884, 300), (950, 220)), ("archive5", "memory"): ((1040, 150),), ("weigh5", "gate5"): ((600, 424),),
    ("gate5", "aurelion"): ((706, 420),), ("aurelion", "eighth5"): ((836, 430),), ("eighth5", "under5"): ((806, 560),), ("aurelion", "lancers5"): ((920, 392),), ("lancers5", "spire5"): ((1000, 300),), ("aurelion", "spire5"): ((850, 290),),
})


# ---- what you've done before changes who's there
def _late(b, story):
    """She comes from the other side of the gate."""
    p = next((p for p in story.away if p.id == "freja"), None)
    if p:
        b.late.append((11, p.unit((0, 0))))


low.CHANGES["drop5"] = _late
# worked out by playing each one a lot of times, the same as in Chapter 4
STRONG = {"dock5": 1.95, "chain5": 2.05, "chain5 veyr": 1.05, "weigh5": 2.1, "roost5": 1.85, "archive5": 2.1, "drop5": 1.95, "gate5": 2.1, "eighth5": 2.1, "under5": 1.95, "lancers5": 2.15, "spire5": 1.78,
          "tenth5": 1.5, "seller5": 1.65, "nest5": .9, "vault5": 1.65, "kitchen5": 1.5}


def _strong(place):
    def change(b, story):
        k = STRONG.get("chain5 veyr" if place == "chain5" and chose(story, "veyr asked") else place, 1)
        for u in b.side("foe"):
            u.hp = u.max_hp = round(u.max_hp * k)
            u.atk, u.mag = round(u.atk * (1 + (k - 1) * .5)), round(u.mag * (1 + (k - 1) * .5))
    return change


def settle(places):
    for p in places:
        low.CHANGES[p] = (lambda old, new: lambda b, story: (old and old(b, story), new(b, story)))(low.CHANGES.get(p), _strong(p))


settle((*(p for p in ROAD if p in low.PLACES and low.PLACES[p].fight), "roost5", "archive5"))
DOES.update({
    "dock5": (("stores over", _hurt("vael", .88)), ("landed", _more)),
    "weigh5": (("said nothing", _hurt("orrin", .93)),),
    "roost5": (("stone given", _hurt("kesk", .8)), ("stone kept", _hurt("kesk", 1.08)), ("veyr asked", _less)),
    "drop5": (("boy kept", _less), ("keys taken", _hurt("hale", .75))),
    "gate5": (("said fix", _more), ("stores over", _less)),
    "eighth5": (("lake out", _less), ("boy kept", _more), ("boys home", _hurt("henrik", .92))),
    "lancers5": (("chairs told", _less),),
    "spire5": (("chairs told", _hurt("theron", .88)), ("chairs kept", _hurt("theron", 1.08)), ("henrik desk", _less), ("letter taken", _hurt("theron", .94))),
})
PRICES.update(ninth=(("said fix",), ()), aurelion=(("henrik desk",), ("lake out",)), eyrie=(("stone given", "veyr asked"), ("stone kept",)), memory=(("keys taken",), ("letter taken",)))
