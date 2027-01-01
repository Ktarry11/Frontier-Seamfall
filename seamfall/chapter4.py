"""Chapter 4: Wanted. Six months later, on your own, with your face on every door.

It starts three times, with three people who can't find each other. Then it's Friday. After that there are six places that
need you and only enough days for four of them, and whoever you don't get to doesn't forget it either.
Nobody here is lying, apart from the poster. They're frightened, and somebody's offered to make it stop."""
from dataclasses import dataclass

from . import chapter1, gear, highroad, masters, side
from . import lowbridge as low
from .chapter1 import OTHERS, chapter_fight, leader
from .choices import AFTERWARDS, ALL, BEFORE, DOES, PRICES, Pick, _ask, _hurt, _less, _more, other, remembered
from .rules import FOG, RAIN, WIND, Battle
from .scenario import GROUND, HEIGHTS, LOOKS_LIKE, make_tiles

TITLE, FROM, LAST_FIGHT = ("Chapter 4", "Wanted. Six months later."), "doors", "hill4"
FIRST = True                        # it's already begun by the time anybody says anything
for who, name, art, job in (("rusk", "Rusk", "breaker", "Juggernaut"), ("osric", "Osric", "folk_m", "Legionnaire"), ("della", "Della", "folk_f", "Ranger"), ("martin", "Martin", "folk_m", "Monk"),
                            ("wynn", "Wynn", "folk_m", "Engineer"), ("tam", "Tam", "folk_m", "Ranger"), ("aldous", "Mrs Aldous", "folk_f", "Cleric"), ("william", "William", "folk_m", "Engineer"), ("hunter", "Hunter", "folk_m", "Ranger")):
    OTHERS[who] = name, art
    LOOKS_LIKE[who] = (art, job)
LOOKS_LIKE.update(maud=("maud", ""), dev=("dev", ""), kieran=("kieran", ""), abel=("abel", ""))
OTHERS.update(kieran=("Kieran", "kieran"), abel=("Abel", "abel"))

START = [
    ("kieran", "That's ten. One more, and then you can sit down."),
    ("joss", "I'm all right."),
    ("kieran", "You've been saying that since Tuesday. You're walking like my nan."),
    ("joss", "How many doors opened today?"),
    ("kieran", "Three. That's one more than last week. Mrs Aldous gave me an onion."),
    ("joss", "Does she know who you are?"),
    ("kieran", "She knows I bring the water. I said that my name was Ben."),
    ("joss", "You'll have to tell them, one day."),
    ("kieran", "You told everybody yours was Robin. Who's Robin?"),
    ("joss", "My brother. He was eleven. Some people from Earth decided that he wasn't real."),
    ("kieran", "And you've been carrying buckets with me for six months."),
    ("joss", "I know. Some mornings I can't look at you. Then you go and fill both of them, and you give me the one that doesn't leak."),
    ("kieran", "There's a picture of you nailed to the well, Joss. It's really good. It's got the scar on it and everything."),
    ("joss", "What day is it?"),
    ("kieran", "You ask me that every day. It's Wednesday."),
]

# ======== one: Joss, and the boy with the buckets
WELL_TALK = [
    ("kieran", "There are people at the well."),
    ("rusk", "Afternoon, Robin."),
    ("joss", "Rusk."),
    ("rusk", "Six of us have walked nine days for this. You're worth four hundred. He's put the number on the bottom, in red, so that nobody has to read the rest."),
    ("hunter", "Is that him? He's smaller than I thought he'd be. Which one's the boy?"),
    ("rusk", "The boy isn't on it. Leave the boy alone."),
    ("hunter", "He's standing with him, so he counts. That's how it works, isn't it? You get the ones who are standing with them as well."),
    ("kieran", "I used to talk like that."),
    ("hunter", "Like what?"),
    ("kieran", "Like there's a how it works."),
    ("joss", "Put the buckets down, Kieran. Don't spill them. She's waiting on that."),
]
WELL_MOMENTS = (
    (("turn", 4), [("hunter", "Why does he keep looking at the houses?"), ("joss", "There are children in them!")]),
    (("hurt", "rusk", .5), [("rusk", "You could have run, at any point. I'd have let you."), ("joss", "There's one more bucket.")]),
)
WELL_WON = (
    ("rusk", "That'll do. Everybody, sit down. He's had us."),
    ("joss", "Are your eleven all right?"),
    ("rusk", "Nine. It was a long winter. Four hundred would've seen them through the next one."),
    ("rusk", "I'll tell you something for nothing. We're not the only ones out. Lowbridge has put up its own money. There's a fella called Hollis, with forty badges, and he's not doing it for the four hundred. He thinks that he's right."),
    ("joss", "Lowbridge put money on me?"),
    ("rusk", "They had a meeting about it. They're going to be at that inn of yours on Friday. Somebody's told them that you always said Friday."),
    ("kieran", "The bucket's still full. I didn't spill any of it."),
)
_ask(AFTERWARDS, "buckets", [
    ("aldous", "I've been stood at my window. I saw all that."),
    ("aldous", "He called you Kieran. You told me that it was Ben."),
    ("kieran", "I."),
    ("aldous", "My son had a dog. Somebody put an arrow in the pair of them, on the top road, and left them lying there. They told me it was a boy who was laughing. Why have you gone that colour?"),
], "Does he tell her?",
    Pick("Let him tell her", "kieran told", (("kieran", "It was me. I wasn't laughing. I think that I was. I thought you were all pretend."), ("aldous", "Say his name."), ("kieran", "I don't know it. I never asked. I wrote down that he had a dog."),
                                            ("aldous", "Peter. He was Peter. The dog was Biscuit."), ("kieran", "Peter. And Biscuit."), ("aldous", "You'll come tomorrow, and you'll bring the water, and I won't open the door. And then you'll come the next day."), ("kieran", "Yes."),
                                            ("joss", "Are you all right?"), ("kieran", "No. But I know what he was called.")), "Mrs Aldous", True, "You stood next to him while he told her.", heart=("kieran", 12), lean={"truth": 2}),
    Pick("Get him away from there", "kieran hid", (("joss", "He's not well, Mrs Aldous. He's been carrying water since five this morning. Come on, Ben."), ("aldous", "I asked him a question."), ("joss", "I know. I'm sorry."),
                                                  ("kieran", "You should have let me."), ("joss", "You'd have had to stay, and I need you to get me to Lowbridge. That's a terrible reason. I know that it is.")), "Mrs Aldous", False, "You took him away before he could tell her what she'd asked.", heart=("kieran", 4), lean={"quiet": 2}))

# ======== two: Tarek, and a dam that nobody remembers the use of
DAM_START = [
    ("henrik", "You've been at it since three. What is it this time?"),
    ("tarek", "The left gate sticks. If it goes in the night, there's forty houses down there with the river in their kitchens."),
    ("henrik", "You held it on your own in April. Eleven hours. I timed it. I watched a river try to get past you, and give up."),
    ("tarek", "You learn how to stand. Nothing gets by, if you stand right."),
    ("henrik", "They don't know that they've got a dam. I told the baker this morning. He was very polite about it. I told him yesterday, too."),
    ("tarek", "How many of them went up to have it done?"),
    ("henrik", "All but six. They stood in a line with their hats off. He sat at a little table and they each told him what it was that they couldn't carry, and he wrote it down, and then he crossed it out. They came home singing."),
    ("tarek", "And the colour went."),
    ("henrik", "By the morning. I've measured it. It starts at his table and it goes out as far as the last person who's forgotten. I've no idea why. I've stopped pretending that I might."),
    ("tarek", "He hasn't done anything to them that they didn't ask for."),
    ("henrik", "No. That's what keeps me awake, as well."),
]
DAM_LINES = [
    ("henrik", "There's somebody coming up the towpath, with people behind him. He's very large."),
    ("tarek", "I know that walk. That's Gunnar."),
    ("gunnar", "Tarek. I've been told to bring you in."),
    ("tarek", "By who?"),
    ("gunnar", "By people who've buried somebody. Will you come?"),
    ("tarek", "I've got a gate that's about to fail, and nobody else here who knows what it is."),
]
_ask(BEFORE, "dam", DAM_LINES, "What does Tarek say?",
     Pick("'You'll have to make me'", "gunnar fought", lean={"stay": 1}),
     Pick("'Help me mend it first'", "gunnar asked", who="Gunnar", did="You asked him to help you mend a dam before he arrested you.", heart=("tarek", 0), lean={"line": 1, "stay": 1},
          fight=other("dam", "The Left Gate", "Keep Gunnar alive", 4, ("Snapper", "Bog Drake", "Snapper"), [
              ("gunnar", "What do I hold?"),
              ("tarek", "That. Don't let go of it, whatever happens."),
              ("henrik", "There's something in the water. There's always something in the water, since they forgot to feed it."),
              ("gunnar", "They had a thing in the river, and they fed it?"),
              ("henrik", "For two hundred years, I gather. On Sundays. Nobody remembers now, and it's very hungry."),
          ], (
              ("gunnar", "It's holding. I can't feel my arms."),
              ("tarek", "You can let go now."),
              ("gunnar", "I was going to say that they told me you broke the sea. And then I stood here up to my neck, and I thought, this man can't leave a tap dripping."),
              ("tarek", "Who did you bury?"),
              ("gunnar", "A lad called Simon. He went to Saltstair for work. Somebody has to have done it, Tarek. I think that's what it is. It's easier if somebody did it."),
              ("gunnar", "I'll tell Hollis that I never found you. He'll be at Lowbridge on Friday. They all will. They're waiting for Joss."),
              ("tarek", "What day is it?"),
              ("henrik", "Wednesday."),
          ), "Gunnar", ((("turn", 4), [("gunnar", "It's moving! The gate's moving!"), ("tarek", "Then push!")]),), "moor", RAIN, "deep")))
DAM_TALK = [
    ("gunnar", "I don't want to do this with you."),
    ("tarek", "Then go home."),
    ("gunnar", "I buried a lad called Simon in March. He went to Saltstair for work. His mother asked me whose fault it was, and there's a piece of paper on her door that says it's yours. What would you have told her?"),
    ("tarek", "That I was pulling people out of that water."),
    ("gunnar", "I know you were. I know you. I told them that, and they asked me whose side I was on."),
    ("henrik", "For what it's worth, if you take him away, that gate fails on Thursday."),
    ("gunnar", "I can't go back with nothing, Tarek. I'm sorry. Put your shield up."),
]
DAM_MOMENTS = (
    (("turn", 4), [("henrik", "Could everybody please stay off the left gate! I can't stress that enough!")]),
    (("hurt", "gunnar", .5), [("tarek", "You're not even trying!"), ("gunnar", "Of course I'm not trying!")]),
)
DAM_WON = (
    ("gunnar", "Good. That's enough for them to believe me. Did you break my nose?"),
    ("tarek", "I think so. I'm sorry."),
    ("gunnar", "No, it's good. I'll show it to Hollis. He'll be at Lowbridge on Friday, they all will. They're waiting for Joss."),
    ("tarek", "He won't be stupid enough to go."),
    ("gunnar", "Won't he?"),
    ("tarek", "What day is it?"),
    ("henrik", "Wednesday."),
)
_ask(AFTERWARDS, "dam", [
    ("henrik", "It'll hold for a week. It won't hold for a month. Somebody has to open the gate a hand's width, every night, and shut it in the morning."),
    ("tarek", "We have to go to Lowbridge."),
    ("henrik", "Yes. I thought that you'd say that. So either we teach somebody, who'll have forgotten it by breakfast, or we open it all the way now, and the fields go under, but not the houses."),
], "What do you do about the dam?",
    Pick("Teach the six who still remember", "dam taught", (("tarek", "There are six who didn't go to the table. One of them's nine years old. I'll show her."), ("henrik", "You're going to leave forty houses to a child of nine."), ("tarek", "She asked me what it was for. She's the only one who's ever asked.")),
         "The girl at the dam", True, "You showed a girl of nine how to hold back a river.", lean={"stay": 2, "road": 1}),
    Pick("Open it, and lose the fields", "dam opened", (("henrik", "There it goes. That was going to be wheat."), ("tarek", "They'll be hungry."), ("henrik", "They'll be alive, and they'll wonder where the wheat went. They won't even be angry with you. I don't know why that's worse.")),
         "The people under the dam", False, "You put their fields under water, and they never knew why.", lean={"line": 2}))

# ======== three: Freja, who isn't called that any more
WARD_START = [
    ("freja", "That's nine new ones since Monday. They've all got the same look. Like they've had a good night's sleep."),
    ("PAL", "And how are you, Anna?"),
    ("freja", "Don't. I nearly didn't turn round the other day, when somebody said it. And then I did, and that was worse."),
    ("PAL", "You did it again last night. The man with the knife. You put your hands up, and he went through a door."),
    ("freja", "I know. I've only ever used it to mend people. It turns out that it's the same light. It just depends which way round you hold it."),
    ("PAL", "Who's the little one?"),
    ("freja", "I don't know. Somebody left him on the step. His whole street went up to the table, and I think they took him along, because there wasn't anybody to leave him with. He doesn't know his name. He's about seven."),
    ("freja", "There was a label in the blanket. It said William, so that's what I've been calling him."),
    ("PAL", "Freja. Wasn't that your husband's name?"),
    ("freja", "It's what it said on the label."),
]
PAL_SAYS = {
    "graham": [("freja", "You stayed."), ("graham", "They're dying, or they've forgotten how to live. I'm good at sitting with either. And nobody in here has ever asked me if it's going to be all right.")],
    "fiona": [("freja", "You came looking for a list, and you stayed for five months."), ("fiona", "I came to count how many he'd done. I got to three hundred, and somebody asked me to hold a bowl.")],
}
WARD_TALK = [
    ("marit", "I'm looking for a nurse. Tall, fair, from Aarhus. She'll have told you that she's called something else."),
    ("freja", "We've only got Anna."),
    ("marit", "Hello, Anna."),
    ("freja", "There are sixty people asleep in there, Marit. Can we do this outside?"),
    ("marit", "I know. My sister's in the fourth bed. She used to sing in the kitchen. She asked me yesterday if I worked here."),
    ("freja", "I didn't do that to her."),
    ("marit", "She went to him because she was frightened, and she was frightened because you read out that the world's ending, or you burned it, or you stole it. I've heard it all three ways. It doesn't matter. It was you."),
    ("PAL", "She's brought archers to a hospital."),
    ("marit", "I've brought archers to her. Everybody else can stay in bed."),
]
WARD_MOMENTS = (
    (("turn", 3), [("william", "Anna? What's the noise?"), ("freja", "Get back into bed, William! It's nothing! It's only people being silly!")]),
    (("hurt", "marit", .5), [("marit", "She doesn't know me!"), ("freja", "I know! She likes the window open! She told me! Somebody used to open it for her!"), ("marit", "That was me. That was me.")]),
)
WARD_WON = (
    ("marit", "Stop. Stop shooting. Just stop."),
    ("freja", "Sit there. Let me look at that arm."),
    ("marit", "I came here to arrest you."),
    ("freja", "You can do it with your arm in a sling. Hold this."),
    ("marit", "Does it come back?"),
    ("freja", "I don't know. I had a man who cried when he smelled bread, and couldn't tell me why. So it isn't all gone. I think that it's only the names."),
    ("marit", "Hollis will be at Lowbridge on Friday, with everybody he's got. They're waiting for your Joss. I shouldn't be telling you that."),
    ("freja", "What day is it?"),
    ("marit", "Wednesday. You'd have to leave now."),
)
_ask(AFTERWARDS, "ward", [
    ("william", "Are you going away?"),
    ("freja", "Only for a little while."),
    ("william", "That's what people say."),
    ("PAL", "It's three days on the road, and there'll be fighting at the end of it. But he's right. It is what people say."),
], "What does Freja do?",
    Pick("Take him with her", "boy taken", (("freja", "Have you got shoes?"), ("william", "I've got one."), ("freja", "Then I'll carry you on that side.")), "William", True, "You took him with you, with one shoe on.", lean={"stay": 2}),
    Pick("Leave him where it's safe", "boy left", (("freja", "Marit's going to look after you. She's very strong, and she opens windows."), ("william", "Will you come back?"), ("freja", "Yes."), ("marit", "Don't tell him that unless you mean it."), ("freja", "I said yes.")),
         "William", False, "You told him that you'd come back for him.", lean={"road": 1, "quiet": 1}))

# ======== Nell's, on a Friday
FRIDAY_START = [
    ("joss", "There's a light on."),
    ("kieran", "There are about forty people with badges on round the back of that stable, Joss."),
    ("joss", "I know. I counted them."),
    ("kieran", "So we're not going in."),
    ("joss", "I said that I'd be there on all of them. I've missed twenty-five."),
    ("kieran", "What if they don't come?"),
    ("joss", "Then I'll have had a drink."),
]
FRIDAY_TALK = [
    ("nell", "You're late."),
    ("joss", "Hello, Nell. Is there any soup?"),
    ("nell", "There's always soup. I told them you wouldn't be daft enough to come. Sit down. You're so thin. Joss, love, they're outside."),
    ("joss", "I know. I'll pay for the window."),
    ("hollis", "Joss of Lowbridge! Would you come out into the yard, please! I don't want to do this in front of Nell!"),
    ("joss", "Evening. I don't think that we've met."),
    ("hollis", "Hollis. I kept the toll on the coast road. I had a wife who worked at Saltstair, in the net loft. Eleven people drowned. She was the ninth one they found."),
    ("joss", "I'm so sorry. I was there. I was in the water."),
    ("hollis", "I know that you were there. It's the only thing that everybody agrees on."),
    ("abel", "Just go with him, lad. Please. It'd be over, then."),
    ("joss", "Abel. You've got your glasses on."),
    ("abel", "I can see you perfectly well. That's what's making it so hard."),
    ("kieran", "It's gone nine. They're not coming, are they?"),
    ("joss", "It's still Friday."),
]
FRIDAY_MOMENTS = (
    (("with", "tarek", 2), [("tarek", "You started without us!"), ("joss", "You're late!"), ("tarek", "I had to mend a dam!"), ("henrik", "He really did!")]),
    (("with", "freja", 5), [("freja", "Joss! Get away from that ledge! What have you done to your face?"), ("joss", "Freja! That's three! Kieran, that's three!"), ("freja", "I can count! I've been counting for six months!")]),
    (("with", "freja", 9), [("tarek", "Freja, did you just set fire to that man?"), ("freja", "He was standing on you! How many of them have tried to get past you?"), ("tarek", "All of them!")]),
    (("hurt", "hollis", .5), [("hollis", "Somebody has to have done it!"), ("joss", "Nobody did! I'd tell you! I'd tell you if it was me!")]),
)
FRIDAY_WON = (
    ("hollis", "That's enough. Let them up. Let everybody up."),
    ("freja", "Come here. Both of you. I need to look at you."),
    ("tarek", "You cut your hair."),
    ("freja", "You didn't. Joss, where did you get that coat?"),
    ("joss", "It's a long story. The red bit's Wyatt's. I thought that he ought to come."),
    ("nell", "There are three bowls on the table. I've put them out every Friday. I wasn't going to say anything."),
    ("hollis", "If it wasn't you, then it wasn't anybody. Is that what you're telling me? It just happened?"),
    ("joss", "Yes."),
    ("hollis", "I don't know what to do with that. I knew what to do with you."),
    ("abel", "You'd better hear the rest of it. They've voted, Joss. Lowbridge has. He's coming here with his table, a week on Sunday. A hundred and forty for it, and a hundred and twelve against."),
    ("joss", "For what?"),
    ("abel", "To have it all crossed out. The masts, the posters, eight years of it. We'd wake up on the Monday, and we'd never have been frightened."),
    ("freja", "You'd forget Ruth. You'd forget everybody who came from Earth. She's lived next door to you for eight years."),
    ("abel", "I know what I voted for."),
)
# somebody's been waiting a year to ask
_ask(AFTERWARDS, "friday", [
    ("maud", "You'll want something hot. All of you. Sit up to the table."),
    ("maud", "And who's this? You've been holding that bowl for ten minutes, love. Don't you like soup?"),
    ("kieran", "I do. Thank you. I'm."),
    ("maud", "You've got a kind face. Have you come a long way?"),
    ("kieran", "Are you Maud?"),
    ("maud", "I am. Do I know you?"),
    ("freja", "Joss. She doesn't know who he is."),
], "Who tells Maud?",
    Pick("Let him say it himself", "maud kieran", (
        ("kieran", "He had a red hat. He asked me to tell you. I was supposed to tell you, and I didn't know that it was real, and I've known your name for a year."),
        ("maud", "Oh."),
        ("kieran", "He wasn't angry. He said that you'd have kept his supper. He said to say he was sorry he was late."),
        ("maud", "He was always late."),
        ("kieran", "You can hit me. I'd like it if you hit me."),
        ("maud", "I'm seventy-two, love. What good would that do anybody? Eat your soup. I can't look at you. But eat your soup."),
    ), "Maud", True, "You let him tell her himself, and you didn't look away.", heart=("kieran", 14), lean={"truth": 2, "stay": 1}),
    Pick("Tell her for him", "maud joss", (
        ("joss", "Maud. This is the boy who met Edwin."),
        ("maud", "You mean that he's the one who."),
        ("joss", "Yes."),
        ("maud", "And you've brought him into the kitchen."),
        ("joss", "He's carried water to eleven families, every day, for half a year. I didn't know how to tell you. I'm not sure that there's a way."),
        ("maud", "No. There isn't. You should have let him do it, Joss. That was the only thing he had to give me."),
    ), "Maud", False, "You told her, so that he didn't have to.", lean={"line": 1, "road": 1}),
    Pick("Say nothing tonight", "maud nothing", (
        ("joss", "He's just tired, Maud. He's called Ben."),
        ("maud", "Well, Ben, there's a bed made up. It was for somebody else, but he won't be needing it."),
        ("kieran", "I can't sleep in that bed. Joss, I can't."),
        ("joss", "I know. I'll swap with you."),
    ), "Kieran", False, "You let her make up Edwin's bed for him.", lean={"quiet": 2}))

# ======== six places, and time for four
FOUR = 4
SAFFRON = [
    ("della", "Wipe your feet! You'll get grey on everything!"),
    ("joss", "It's all still here. There's yellow. There's so much yellow."),
    ("della", "We're dyers. It's been in our wells for three hundred years. He came with his table, and he sat there all day, and nobody went up. We didn't have anything that we wanted to be rid of."),
    ("freja", "Nothing at all?"),
    ("della", "My husband drank himself to death in this street. I remember every minute of it. It's mine."),
    ("della", "There are six of you, and you look like you've slept in a ditch. You'll be the ones off the poster. Your money's as good as anybody's."),
    ("henrik", "It's nine days until he gets to Lowbridge. Everything on this map's two days there and back. That's four. It isn't six."),
    ("tarek", "Then somebody gets left."),
    ("joss", "I know. Show me the map."),
]

PRESS_TALK = [
    ("percy", "Oh, no. Oh, it's you. I drew you, you know. I did the eyes eleven times."),
    ("joss", "Hello, Percy. You got out of the Letter House."),
    ("percy", "You told me to come with you. I thought about it for a week, and then I walked out of the door, and I was so frightened that I took the first job that anybody offered me. It was this."),
    ("tarek", "You print the posters."),
    ("percy", "A thousand a day. I told myself that it was only paper. I do know how that sounds. I've said it before."),
    ("freja", "People have been killed, Percy. They went after somebody in Ashby who looked a bit like me."),
    ("percy", "I know. I printed the apology."),
    ("percy", "There are men here with families, and he pays on a Friday, and they'll fight you for it. I think that I will, too. I've nowhere else to go. Isn't that awful?"),
]
PRESS_MOMENTS = (
    (("turn", 4), [("percy", "Mind the type! It takes a week to sort!"), ("joss", "You're worried about the type?"), ("percy", "It's the only thing in here that I know how to look after!")]),
    (("hurt", "percy", .5), [("tarek", "Come with us! I said it last time, and I meant it!"), ("percy", "Nobody ever asks twice!")]),
)
PRESS_WON = (
    ("percy", "That's that, then. He'll know by tonight. He always does."),
    ("joss", "How long would it take to print something else?"),
    ("percy", "On this? I could have a thousand by the morning. What would it say?"),
    ("freja", "Or we put a match to it."),
)
THEN_PRESS = {
    "press burned": [
        ("tarek", "There. Nobody gets drawn again."),
        ("percy", "I cleaned that machine every night for five months. It's a funny thing to cry about."),
        ("joss", "Where will your men go?"),
        ("percy", "The barge people are always short of hands. They hate us. Well. They hated this. They'll be pleased. They live down at the lock, and they don't tell anybody where it is."),
    ],
    "press kept": [
        ("joss", "Just our names. And where we were, that day, and how many we got off. And it says at the bottom that we don't know why it happened, and that we're sorry."),
        ("percy", "Nobody's ever asked me to print 'we don't know'. I'll need more Ks."),
        ("freja", "Will anybody believe it?"),
        ("percy", "Some of them. There's a loft over a cooper's yard, two days west. It's full of people who were on the lists. They'll put these up at night. They've been waiting for something to put up."),
    ],
}

HUNT_TALK = [
    ("isla", "That's them! That's all of them! Hands up, the lot of you!"),
    ("joss", "Isla?"),
    ("isla", "You don't know me! Shut up! Do you hear? You have never seen me before in your life!"),
    ("wynn", "That's the best tracker we've got. Six months, she's been on you. She's only ever been a day behind."),
    ("tarek", "Has she?"),
    ("isla", "Aye! Always just a day behind! It's been killing me!"),
    ("freja", "Oh. Oh, I see."),
    ("isla", "I'm going to shoot at you now, and you'd better be good at dodging, because there are five people watching me!"),
]
HUNT_MOMENTS = (
    (("turn", 3), [("wynn", "You missed!"), ("isla", "It's windy!"), ("wynn", "It isn't windy!")]),
    (("turn", 6), [("joss", "Are you eating all right?"), ("isla", "Will you stop talking to me!")]),
    (("hurt", "isla", .5), [("isla", "Ow! Joss, that one was real!"), ("joss", "Sorry!")]),
)
HUNT_WON = (
    ("isla", "They've run. Quick, before they come back. Is everybody here? Is that Henrik? Hello. Oh, I could cry. I'm not going to."),
    ("freja", "You've been sending them the wrong way for six months."),
    ("isla", "I sent them to the Bone Flats in February. They all got sunburn. I told them that Tarek was seen on a boat. He's never been near a boat, he's sick on a pond."),
    ("isla", "Here's the thing. They still think I'm one of them. If I went back tonight, with a black eye, I could send the whole lot north for a fortnight. They'd not be anywhere near Lowbridge."),
)
_ask(AFTERWARDS, "hunters", [
    ("tarek", "If they find out, they won't arrest her."),
    ("isla", "I know what they'd do. I've sat round their fire. They've got a wee song about it."),
], "What does Isla do?",
    Pick("She comes with you", "isla out", (("joss", "No. You've done six months of that. Come home."), ("isla", "Are you sure? I'm very good at it."), ("joss", "I know you are. Get your bag."), ("isla", "Oh, thank God.")), "Isla", True, "You told her that she'd done enough.", heart=("isla", 14), lean={"stay": 1, "line": 1}),
    Pick("She goes back to them", "isla in", (("isla", "Somebody'll have to hit me. In the face. It's got to look right."), ("tarek", "I'm not doing that."), ("freja", "I'm a midwife. I know where it won't break anything."), ("isla", "You're enjoying this. Ow! Right. That's. That's very good. See you on the Sunday.")),
         "Isla", False, "You let her go back to people who'd kill her if they knew.", lean={"truth": 1, "road": 1}))

ORCHARD_TALK = [
    ("della", "That's the last one. There were four hundred trees in this valley, and that's the last one that's still got red on it."),
    ("joss", "I can smell them. I haven't smelled an apple in months."),
    ("tam", "We come up here every night with pots and brushes. We've been painting the others. So that it's got company."),
    ("freja", "You've been painting the apples?"),
    ("tam", "My daughter can't remember what red's called. I show her this one every night, and she says it, and in the morning it's gone."),
    ("della", "Get back from the wall. They come at dusk. They used to be deer, I think. They eat anything that's got colour on it. They don't leave anything."),
]
ORCHARD_MOMENTS = (
    (("turn", 4), [("tam", "They're at the tree!"), ("della", "Not the branches! They don't grow back any more!")]),
    (("foes down", 3), [("joss", "It's gone red where they fell. Look at the grass."), ("freja", "It was in them. It was in them the whole time.")]),
)
ORCHARD_WON = (
    ("della", "It's still here. It's lost a branch, but it's still here."),
    ("tam", "There's one come down. It isn't bruised."),
    ("della", "That's the last ripe one. There won't be any more until next year, if there's a next year."),
)
_ask(AFTERWARDS, "orchard4", [
    ("tam", "If you boil it, you'd get a cup of dye. It'd do one coat, or one sail. It'd keep its colour, wherever he walks."),
    ("della", "Or you plant it. In nine years, you've got a tree."),
    ("tarek", "I don't know if anybody here's got nine years."),
], "What do you do with the last apple?",
    Pick("Plant it", "apple planted", (("joss", "Plant it. If I'm wrong, then it was only an apple."), ("tam", "I'll bring her up to see it. She can name it. She'll have to do it every morning.")), "Tam", True, "You put the last red apple in the ground, for somebody else.", lean={"stay": 2}),
    Pick("Let his daughter eat it", "apple eaten", (("joss", "Give it to her. Let her have a whole one. She might not remember what it's called, but she'll have had it."), ("tam", "She's got it all down her chin. She's laughing. She said red. She said it twice.")), "Tam", True, "You gave the last apple to his daughter, and she said its colour.", lean={"truth": 1, "road": 1}),
    Pick("Boil it for the dye", "apple dyed", (("joss", "I need it. I'm sorry. Where we're going, he'll be there, and I want something on me that he can't take."), ("tam", "I see."), ("della", "It's a good red. I'll not charge you.")), "Tam", False, "You took the last red apple, and turned it into a coat.", items=("redcoat",), lean={"line": 2}))

RIDGE_TALK = [
    ("saoirse", "That's far enough, all of you! I've told you, he's not coming out!"),
    ("martin", "We only want him to read it! It's one page! He's read the weather every night for eight years, he can read one page!"),
    ("sophia", "It says that Freja's a murderer, Martin. He isn't going to read that."),
    ("martin", "It's what's on the poster!"),
    ("saoirse", "Joss? Is that you? Would you ever get up here, I've been on this step for nine days!"),
    ("walter", "Is there somebody new? Tell them I'd come out, but I'm not allowed. I've been put in the pantry."),
    ("martin", "That's them. That's the ones. They've come to shut him up as well. Get hold of them!"),
    ("freja", "These are the people who used to bring him cakes."),
]
RIDGE_MOMENTS = (
    (("turn", 4), [("walter", "And tonight on the ridge, it's raining sticks, by the sound of it. Mind how you go."), ("saoirse", "Walter! Get away from the window!")]),
    (("hurt", "martin", .5), [("martin", "My wife went up to the table! She doesn't know our kids' names! Somebody's got to be told off for it!"), ("sophia", "I know. I know, Martin. It isn't him.")]),
)
RIDGE_WON = (
    ("martin", "He read out my mother's birthday, once. She's in Hull. She never heard it, but he read it out."),
    ("walter", "Edith. The ninth of March. Cold and bright, I think that I gave her."),
    ("martin", "You remembered."),
    ("walter", "I remember all of them. It's about the only thing I'm good for. Has anybody got a biscuit?"),
    ("saoirse", "Oh, come here to me, the lot of you. You look dreadful."),
    ("sophia", "I've kept the transmitter going. It still reaches as far as the Copper Hill. If anybody had something to say, Walter would read it."),
)
_ask(AFTERWARDS, "ridge", [
    ("walter", "I've never read out anything that mattered. It was always only the weather. What would you like me to say?"),
    ("sophia", "People still listen. Even the ones who've been to the table. They don't know why they do. They just stop at six o'clock and turn it on."),
], "What does Walter read tonight?",
    Pick("Everybody's birthday", "walter birthdays", (("walter", "Good evening. This is for Edith, who was eighty in March. And for a boy called Simon. And for somebody who used to sing in the kitchen."), ("saoirse", "He's going to be at it all night."), ("joss", "Good.")),
         "Martin", True, "You had Walter read out everybody's birthday, until four in the morning.", lean={"truth": 1, "stay": 1}),
    Pick("That you're coming to the hill", "walter warned", (("walter", "Good evening. There'll be a gathering on the Copper Hill, a week on Sunday. Bring a coat."), ("tarek", "You've just told everybody where we'll be."), ("joss", "I know. I want them to be able to say that they were asked.")),
         "The Redactor", False, "You told everybody where you'd be, and when.", lean={"road": 1, "truth": 1}),
    Pick("Only the weather", "walter weather", (("walter", "And in Halifax today, a little rain, clearing up by the evening. That's all from me. Sleep well."), ("saoirse", "That's the first time in six months that I've felt like a person.")), "Saoirse", True, "You let everybody have one ordinary night.", heart=("saoirse", 8), lean={"quiet": 2}))

CADET_LINES = [
    ("joss", "Nineteen of you. I said that I'd look after you, and I left you in a river for six months."),
    ("cadet", "We've been fine, sir. We've eaten a lot of eels. There's somebody at the lock, though. He says that he knows you."),
    ("jory", "Hello, Joss. I said that I wouldn't shoot first."),
    ("joss", "You came for the ship."),
    ("jory", "Saltstair wants to go. All of it. There's water in the cellars now, and nobody'll sleep by it. I told them what you did that day. I told them every night for a month. They'd rather that it was you, Joss. It's easier to hate somebody than a wave."),
    ("jory", "Sixty boats came home that day, and eleven people didn't. Nobody ever counts the boats."),
    ("jory", "There are two hundred of them, and one ship that still floats. Ines is out there. And Bea."),
    ("cadet", "She's the captain's, sir. He told us to keep her until he got back."),
]
CADET_TALK = [
    ("jory", "I was hoping that you'd say yes."),
    ("joss", "I promised him. They're nineteen kids, Jory, and it's the only home they've got."),
    ("jory", "I've got one kid. That's how it goes, isn't it? Everybody's got their number."),
    ("freja", "We could find another way. Give us a week."),
    ("jory", "They won't give me a week. They followed me here. They've got hooks with them. I'm sorry. Mind your left."),
]
_ask(BEFORE, "cadets", CADET_LINES, "What do you do about the Marisol?",
     Pick("Keep her for Salvador", "ship kept", who="Salvador", did="You kept his ship for him.", heart=("salvador", 12), lean={"line": 1, "road": 1}),
     Pick("Give her to Saltstair", "ship given", (
         ("joss", "Take her."),
         ("cadet", "Sir!"),
         ("joss", "They'll need people who can sail. There are nineteen of you. He'll be angry with me, and he'll be proud of you, and he'll say both of those at the same time."),
         ("jory", "I don't know what to say to you."),
         ("joss", "Say that you'll come with us. She can't take everybody, and I'm short of somebody who never misses."),
         ("jory", "Ines has already packed my bag. She said that you'd do this. I said you'd be mad to."),
     ), "Jory", True, "You gave two hundred frightened people somebody else's ship.", heart=("jory", 14), skip=True, lean={"truth": 1, "stay": 1}))
CADET_MOMENTS = (
    (("turn", 4), [("jory", "I'm aiming at your boots!"), ("joss", "I noticed! Thank you!")]),
    (("foes down", 3), [("cadet", "They're going, sir! They're leaving the hooks!")]),
)
CADET_WON = (
    ("jory", "That's it. They've seen it, now. They saw me try."),
    ("freja", "What will you tell them?"),
    ("jory", "That I lost. They'll understand that. Then I'll come with you, if you'll have me. Ines is taking Bea to her cousin's, in the hills. She says that I'm no use to anybody while I'm like this."),
    ("cadet", "We could go back and forth, sir. Not all at once. Forty at a time, and we'd keep the ship."),
    ("joss", "Why didn't any of us think of that?"),
    ("cadet", "You were all shouting, sir."),
)

# the last one depends on what became of the record
WATCH_TAKE = [
    ("bastian", "You took your time."),
    ("joss", "Have you still got it?"),
    ("bastian", "I've slept on it for six months. It's the worst pillow in the world. They've found me, though. They've been very civil about it."),
    ("corwin", "It's ours, Joss. I carried a boat with you, and I'm telling you, it's ours. You walked off with the only thing that we ever wrote down."),
    ("joss", "You'd have read it. We know what happened the last time."),
    ("corwin", "You know. We don't! That's the whole trouble! There's a scar down my face, and the only book that says who gave it to me is under that man's head!"),
    ("bastian", "He isn't wrong, lad. I've been sat here thinking it."),
    ("corwin", "Give it back. I don't want to have to ask you again. Please don't make me ask you again."),
]
WATCH_TAKE_WON = (
    ("corwin", "Go on, then. What's one more thing that I'm not allowed to know?"),
    ("joss", "Come up with us. When there's somebody who can read it to you properly, and it's safe to, you'll be there. I swear it."),
    ("corwin", "You swear it on what?"),
    ("joss", "On the stone that Petr made."),
    ("corwin", "All right. I keep the flowers on that. I'll hold you to it."),
    ("bastian", "I'm coming as well. I'm not sleeping on it for one more night."),
)
WATCH_HIDE = [
    ("lucan", "He's been digging for nine days. He hasn't stopped to eat. I've been putting bread where he'll find it."),
    ("joss", "Nobody knows that it's here. Only us and you."),
    ("edric", "You talk in your sleep, lad. You always did. You were at that inn in Ashby, in the next bed to a man I know."),
    ("tarek", "Edric. It won't say what you want it to."),
    ("edric", "There's the whole front of my barn showing now. It came up in April. And you saw that fleet, lad. Sixty boats, all standing up and asking for their tea. Don't you tell me that it can't happen! There's a swing. I'd forgotten that I ever made them a swing. So don't you tell me that it's not coming back, because I've sat on it!"),
    ("freja", "Did you see them?"),
    ("edric", "I saw a hand. At a window. It was only for a second. It was small. Now let me dig!"),
]
WATCH_HIDE_WON = (
    ("edric", "I can't get up. Somebody else will have to do it. It's only another foot."),
    ("lucan", "Here. Eat this. It's got cheese in it."),
    ("edric", "You're the one who's been leaving it. I thought that it was Anna. I thought that she'd found a way."),
    ("joss", "We're going to take it up there, above the cloud. If there's anybody who can tell you, they're up there. I'll ask them about your boys. I'll ask that first."),
    ("edric", "Before all the rest of it?"),
    ("joss", "Before any of it. Kit and Robin."),
    ("edric", "You remembered what they're called."),
    ("joss", "I had a Robin as well."),
    ("lucan", "I'll come. I know how he writes. You might need somebody who does."),
)
WATCH_GIVE = [
    ("hester", "Thank God. Come round this way, and keep your heads down. They were all right until the spring."),
    ("joss", "I thought that they'd read it together. I thought that it'd be different."),
    ("hester", "It was. There wasn't any killing. They read it, and they cried, and they hugged each other. And then they stopped doing the washing. Then they stopped planting. Ilse's let the goats go."),
    ("ilse", "Joss! Come and sit down. It's such a nice evening. We're not doing anything."),
    ("freja", "Ilse, when did you last eat?"),
    ("ilse", "It says how it ends, dear. Once you know, you don't really see the point of Tuesday. We've been going round and telling people. They're so relieved. They just put everything down."),
    ("tarek", "There's a baby crying in that house."),
    ("ilse", "Yes. It'll stop. Everything does."),
    ("hester", "Do you see? They won't be moved, and they won't let me near the children. I've never hit an old woman in my life, and I'm about to."),
]
WATCH_GIVE_WON = (
    ("ilse", "You're hurting my arm. That's interesting. I didn't think that I'd mind."),
    ("freja", "I've got the baby. She's all right. She's furious."),
    ("joss", "You had nine theatres, Ilse. What did people do in them, if they knew how every play was going to end?"),
    ("ilse", "They went anyway."),
    ("joss", "Well, then."),
    ("ilse", "I'd like to hold her, if I may. I had one. It says so, on page sixty. I'd read straight past it."),
    ("hester", "I'll get the goats in. And then I'm coming with you. Somebody gave them that book and walked off, and I'd like to be there when you put it right."),
)
WATCH_MOMENTS = {
    "take": ((("turn", 4), [("bastian", "I could still just give it to him!"), ("joss", "I know!")]), (("hurt", "corwin", .5), [("corwin", "I carried that boat with you!"), ("joss", "I know that you did!")])),
    "hide": ((("turn", 4), [("edric", "Another foot! It's only another foot!")]), (("hurt", "edric", .5), [("lucan", "Please stop! I don't want to write you down as well!")])),
    "give": ((("turn", 4), [("hester", "Get up, and fight properly! You're not even holding it right!"), ("ilse", "Does it matter?")]), (("hurt", "ilse", .5), [("joss", "You told me once that you'd been frightened of yourself for eight years!"), ("ilse", "Yes! And now I'm not! You've no idea how lovely that is!")])),
}

# ======== the way they went
FORK = [
    ("joss", "That's the last of the nine days. That's the Pines."),
    ("freja", "You've gone quiet."),
    ("joss", "This is where I told them to go left. I drew it on the table for them. In beer."),
    ("tarek", "There are lanterns on the left path."),
    ("joss", "That'll be Abel. He knows that I'd never go right. He taught me not to."),
]
ABEL_TALK = [
    ("abel", "I can see every leaf on that tree, Joss. Every one. Do you know how long that took me to get used to?"),
    ("joss", "Oliver made those for you."),
    ("abel", "And I'll not remember who he was. I do know that. I'll put them on in the morning, and I'll wonder where I got them."),
    ("joss", "Then why are you doing this?"),
    ("abel", "Because I lie there. Every night. I planted those trees with my wife, and one day I'll get up and there'll be half an orchard, and the next day there won't be one, and everybody I meet tells me that it's coming. I'm seventy-four. I'd like to not know."),
    ("freja", "Nobody can blame you for that."),
    ("abel", "No. So let us have it. We had a vote. It was fair. You weren't there."),
    ("joss", "You'd put a price on me."),
    ("abel", "Aye. Well. Get on with it, lad. I've got good eyes now, and I won't miss."),
]
ABEL_MOMENTS = (
    (("turn", 4), [("abel", "Mind the small ones! I only planted them last year!"), ("joss", "I'm minding them!")]),
    (("hurt", "abel", .5), [("tarek", "Abel, your glasses!"), ("abel", "Don't tread on them! Nobody move! Nobody tread on them!")]),
)
ABEL_WON = (
    ("joss", "Here. They're not broken. There's just a bit of mud."),
    ("abel", "You could have put your foot on them."),
    ("joss", "I know."),
    ("abel", "He's up there already. And there's somebody with him. Big fella, with a hat. He asked me if I was warm enough."),
    ("joss", "Pasang."),
    ("abel", "He didn't say. I asked him, and he said that he wasn't sure."),
)
BOG_TALK = [
    ("joss", "Right. We're going right."),
    ("tarek", "You always said that the right one goes into a bog."),
    ("joss", "It does. Wyatt put it on the map as a duck."),
    ("freja", "I'm up to my knees."),
    ("henrik", "Something just went past my leg."),
    ("joss", "It's all right. Nobody'll be waiting for us on this side. Nobody in Lowbridge would be stupid enough to."),
    ("tarek", "That isn't a log."),
]
BOG_WON = (
    ("freja", "I have lost a boot. I'm not going back for it."),
    ("joss", "It does look like a duck. When you get up here and look back. There's the beak."),
    ("tarek", "He must have climbed up to draw it."),
    ("joss", "He said that it was a bog. I thought he was just being silly. He'd drawn it properly."),
    ("joss", "Abel's still standing down there, on the left. I can see his lantern. He's put his glasses on."),
)
_ask(BEFORE, "pines4", lambda st: FORK + [x for p in LEADS if p not in st.done for x in LEFT[p]], "Which way do you go?",
     Pick("Left, past Abel", "left path", lean={"truth": 1, "road": 1}),
     Pick("Right, through the bog", "right path", who="Abel", did="You went through the bog, so that you didn't have to fight him.", lean={"stay": 1, "quiet": 1},
          fight=other("pines4", "The Duck", "Defeat all enemies", 7, ("Mire Drake", "Snapper", "Bog Drake", "Wraith", "Snapper", "Bog Drake"), BOG_TALK, BOG_WON, None, ((("turn", 4), [("freja", "How did they ever think of sending anybody this way?"), ("joss", "Nobody did! That's the point of it!")]),), "marsh", FOG, "islands")))
# whoever you didn't get to
LEFT = {
    "press4": [("tarek", "There were new posters on the gate. They've drawn Henrik now. They got his ears wrong.")],
    "hunters": [("freja", "Nobody's seen Isla. Somebody at the inn said that the hunters had found out about one of their own."), ("joss", "Don't. Please. Not tonight.")],
    "orchard4": [("henrik", "Saffron went grey on Thursday. I could see it go, from the ridge. It was like somebody blowing out a lamp.")],
    "ridge": [("tarek", "The radio's been off since Friday. There's only a hum. I keep turning it on at six."), ("freja", "He'll be all right. Saoirse's there."), ("tarek", "Then why doesn't she say so?")],
    "watch4": [("joss", "We never got to the record. I don't know who's got it now."), ("henrik", "Somebody has. I'd prefer not to think about it.")],
    "cadets": [("joss", "I told Salvador that I'd look after them."), ("freja", "You can't be everywhere."), ("joss", "I know. I still said it.")],
}

# ======== the Copper Hill
HILL_TALK = [
    ("joss", "It's exactly the same. There's the wall. That's where Hugo stood."),
    ("redactor", "Good evening. I did wonder if you'd come up this way."),
    ("joss", "You brought your table."),
    ("redactor", "It's the only place that you can see all of Lowbridge from. I like to look at it, while I'm doing it. I think that it's only manners."),
    ("pasang", "You're out of breath. All of you. Did you come up through the bog? Here. Sit down. I've got tea on."),
    ("joss", "Pasang."),
    ("pasang", "Is that my name? That's nice. He said that it was. I'm sorry, have we met?"),
    ("freja", "What have you done to him?"),
    ("redactor", "He asked me to. He asked me every day for five months. He said that he'd turned round a great many people, and that he could remember all of their coats."),
    ("tarek", "He's got a son."),
    ("pasang", "Have I? Nobody said."),
    ("redactor", "A hundred and forty, against a hundred and twelve. They were asked, and they answered. I've never once made anybody sit in that chair. Would you really go down there, and tell them that they're not allowed?"),
    ("joss", "I don't know. I just know that I can't watch."),
    ("pasang", "I think that I'm supposed to stop you. I don't want to. You've got kind faces. But he gave me a coat, and I've said that I will."),
]
HILL_MOMENTS = (
    (("turn", 3), [("pasang", "You put your feet where I would have put mine."), ("joss", "You showed me! On the Snow Gate! You said, twice round, and then under!"), ("pasang", "That's good advice. I wonder who told me.")]),
    (("turn", 2), [("redactor", "I'll make a start, if you don't mind. I thought that I'd do the ones who know you first. It seemed kinder."), ("freja", "He's crossing them out! Joss, he's doing it now, while we're standing here!"), ("joss", "Then hurry!")]),
    (("turn", 9), [("redactor", "That's Ruth's light going out. She's always the last. She'll have been up, making something for the morning.")]),
    (("hurt", "pasang", .5), [("pasang", "I don't know why I can't hit you properly. My arm won't do it."), ("freja", "Your arm remembers us!")]),
)
HILL_WON = (
    ("pasang", "I think I'd like to sit down."),
    ("joss", "I've got you. Mind the edge."),
    ("pasang", "There was a boy. I was going to tell him about a mountain. Was that you?"),
    ("joss", "No. But you told me about him."),
    ("pasang", "Was I good to him?"),
    ("joss", "You were brilliant."),
)
GOODBYE = [
    ("redactor", "Well. You've won, and it's ten o'clock, and there are two hundred and fifty-two people asleep down there. It's all in here. It only wants a line through it."),
    ("redactor", "I won't fight you for it. I find that I'm tired. You do it, Joss. Whatever you think is right. I'd honestly like to see."),
]
WITH = {        # what he's heard, and he says it back to you
    "press burned": [("redactor", "You burned my press. I didn't mind as much as I thought. I never liked that picture of you.")],
    "press kept": [("redactor", "I read your poster. 'We don't know why, and we're sorry.' I sat and looked at that for some time. In four thousand people, there wasn't one who thought of saying that.")],
    "kieran told": [("redactor", "You let a boy knock on a door and tell a woman the truth. She's opened it twice since. I had that down the other way.")],
    "ship given": [("redactor", "You gave away a ship that wasn't yours. Two hundred people slept dry last night. I had them written down as well.")],
    "apple dyed": [("redactor", "That's a good red. I can't seem to get it to go.")],
    "walter birthdays": [("redactor", "I listened to the birthdays. All of them. He got to mine. I hadn't heard it said in eight years.")],
    "maud nothing": [("redactor", "You let an old woman make up a bed for the boy who killed her husband, and you said nothing. I know exactly how you felt.")],
}
CHOICES = (("Cross it out", "forget"), ("Burn the book", "ashes"))
ALOUD = ("Read it aloud", "aloud")
THEN = {
    "forget": [
        ("joss", "They voted."),
        ("freja", "Joss. They'll forget you."),
        ("joss", "I know. Abel can't sleep, Freja. Hollis can't get up in the mornings. They asked for one thing, and it isn't mine to say no to."),
        ("joss", "Not the hundred and twelve, though. Just the ones who asked."),
        ("redactor", "That's fair. I hadn't thought of asking them separately. I don't know why I hadn't."),
        ("tarek", "You don't have to do it yourself."),
        ("joss", "I think that I do. There. That's Abel. I've spelled it right."),
        ("joss", "Nell's on here."),
        ("freja", "She's put three bowls out every night for a year and a half, Joss. I don't think that she could do it any more."),
        ("joss", "It's gone so quiet."),
        ("nell", "You lot look frozen. Are you travelling? I've got soup on, if you can pay for it."),
        ("joss", "Nell."),
        ("nell", "That's right. Have we met, love?"),
        ("joss", "No. I've just heard that it's good soup."),
        ("nell", "I don't know why I've got three bowls out. Isn't that silly? You may as well have them."),
        ("gunnar", "I voted no. There were a hundred and twelve of us this morning, and now we live in a town where nobody knows us. I'd like to come with you, if there's room."),
    ],
    "ashes": [
        ("joss", "Has anybody got a light?"),
        ("redactor", "If you burn that, then it can't ever be done again. Not for anybody. And it can't be undone for the ones who've had it. That boy of Freja's. This man here. You do understand that?"),
        ("freja", "Say that again. About the boy."),
        ("redactor", "He'll never know his name."),
        ("freja", "He's got a name. He's got it on a label."),
        ("joss", "You can't keep being the one who decides. And nor can I. So nobody gets to."),
        ("tarek", "It burns blue."),
        ("redactor", "Eight years of handwriting. Do you know, I feel a good deal lighter. I expect that'll wear off."),
        ("hollis", "We could see it from the yard. Was that it? Was that our names?"),
        ("joss", "Yes."),
        ("hollis", "So I've got to get up tomorrow, and know it."),
        ("joss", "I'm sorry. Nell's got soup on."),
        ("jory", "I'll walk down with him. Then I'm coming with you. Somebody ought to keep an eye out behind you, after that."),
        ("pasang", "I'll stay with the old man with the trees. He says that he needs somebody tall. I hope that you find your friend."),
    ],
    "aloud": [
        ("joss", "Is the mast still working?"),
        ("sophia", "It reaches from here. Walter's listening. He's got the big microphone on."),
        ("joss", "Then I'm going to read it. All the ones you've ever crossed out. Just their names, and whatever it was that they told you."),
        ("redactor", "They gave me those because they couldn't carry them."),
        ("joss", "By themselves, they couldn't."),
        ("joss", "Peter Aldous. He had a dog called Biscuit. Simon Hale. Edwin, who was always late. Marit's sister is called Liv, and she sings in the kitchen."),
        ("freja", "There are lights coming on. Joss, look down there. Keep going. Keep going."),
        ("joss", "Hugo. He was a goalkeeper. Wyatt. Oliver, who wrote it all down. Pasang Dorje. He's got a son, and he's twenty-one now, and he's called Tenzin."),
        ("joss", "And Ned, and Alice, and Robin, from over the bakery. He'd lost his kite. Those are mine."),
        ("pasang", "Tenzin."),
        ("pasang", "Oh. Oh, no. Oh, all of those coats."),
        ("joss", "I know. I've got you. We've all got you. Nobody has to hold it by themselves, that's the whole point."),
        ("redactor", "There's one on the first page. You've missed it out."),
        ("joss", "I can't read it. You crossed it out too hard."),
        ("redactor", "Yes. I suppose that I did."),
        ("abel", "There's people crying in every house in the street! And they've all come outside! They're all stood in the road in their nightshirts, holding on to each other!"),
    ],
}
SHIP = [
    ("kieran", "There's something coming down. Look! Out of the cloud!"),
    ("salvador", "Joss! You are alive! You have a new coat! Is everybody alive?"),
    ("joss", "Nearly everybody! You came back!"),
    ("maren", "It took us six months to make them turn round! They don't believe in down!"),
    ("salvador", "It is a city, Joss! In the air! With gardens, and bells, and people who've never seen the ground! And it's breaking! There are pieces falling off it, and they are all too polite to mention it!"),
    ("tarek", "How many can you take?"),
    ("maren", "All of you! I told them that you were experts!"),
    ("freja", "Experts in what?"),
    ("maren", "I didn't say!"),
]
SHIPS = {       # and what he says about the other one
    "ship given": [("salvador", "And where is my ship?"), ("joss", "I gave it to Saltstair."), ("salvador", "You gave away. My ship."), ("joss", "All two hundred of them got out."), ("salvador", "I'm going to shout at you for a week. And then I'm going to kiss you on both cheeks.")],
    "ship kept": [("salvador", "And my Marisol?"), ("joss", "She's fine. They've been ferrying people. They've all eaten a lot of eels."), ("salvador", "I knew it. I left her with the right man.")],
}
LAST = [
    ("joss", "I've never been any higher than this hill."),
    ("tarek", "Are you scared?"),
    ("joss", "Yes. Is that stupid?"),
    ("freja", "Hold on to my hand, and don't look down. One, two, three. That's everybody. I've counted."),
]
TO_COME = "Above the cloud, there's a city that's never heard of you. That's Chapter 5, and it isn't here yet. Until then, there's plenty down here that still needs somebody."


# ======== how it fits together
LEADS = ("press4", "hunters", "orchard4", "ridge", "watch4", "cadets")
WORDS = {"press4": "", "buckets": "Take the last bucket up to the well", "dam": "Keep the left gate shut", "ward": "Look after the ward", "friday": "Go to Nell's. It's Friday", "saffron": "Go west to Saffron, where there's still some colour",
         "pines4": "Go back to the Pines, before he gets to Lowbridge", "hill4": "Climb the Copper Hill"}
began = lambda st: "chapter 4" in st.talked
ended = lambda st: next((k for k in low.chapter3.THEN if f"chose {k}" in st.talked), "take")
pal = lambda st: "graham" if "chose truth" in st.talked else "fiona"         # whichever of them you never met
spent = lambda st: sum(p in st.done for p in LEADS)


@dataclass(frozen=True)
class Part:
    """Somebody else's week."""
    after: str
    at: str
    title: str
    text: str
    who: object
    lines: list


PARTS = (
    Part("buckets", "dam", "Tarek", "The same Wednesday, forty miles away", lambda st: ("tarek", "henrik"), DAM_START),
    Part("dam", "ward", "Freja", "The same Wednesday, in a school that's a hospital now", lambda st: ("freja", pal(st)), WARD_START),
    Part("ward", "friday", "Friday", "Lowbridge, just before nine", lambda st: ("joss", "kieran"), FRIDAY_START),
)


def named(lines, st):
    """Whichever friend is at the hospital says it."""
    return [(pal(st) if who == "PAL" else who, *words) for who, *words in lines]


def next_part(st):
    part = next((p for p in PARTS if began(st) and p.after in st.done and f"part {p.at}" not in st.talked and "friday" not in st.done), None)
    if part and part.at == "ward":
        part = Part(part.after, part.at, part.title, part.text, part.who, named(WARD_START, st) + PAL_SAYS[pal(st)])
    return part


def turn_to(st, part):
    st.talked.add(f"part {part.at}")
    st.switch(*part.who(st))
    st.at = part.at
    return learned(st)


def learned(st):
    """Six months is long enough to turn into somebody else. They come back as good at it as they were at whatever they did before."""
    told = []
    for job, id in masters.LATER.items():
        p = next((p for p in st.party if p.id == id), None)
        if not p or job in p.classes:
            continue
        before = p.job
        p.classes[job] = [max(9, p.class_level()), 0]
        p.become(job)
        p.second = before
        st.tidy(p)
        mine = {"Ironclad": "dam_mace", "Nightingale": "lamp"}[job]
        st.put(mine)
        st.wear(p, mine)
        if "armor" not in p.gear:               # the old one doesn't suit what they do now
            kind = gear.WEARS[job]
            have = [i for i in st.bag if low.ITEMS[i].kind == kind and low.ITEMS[i].slot == "armor"]
            if not have:
                st.put(f"{kind}4")
            st.wear(p, max(have, key=lambda i: low.ITEMS[i].price) if have else f"{kind}4")
        told.append(f"New class, only for {p.name}: {job}")
    return told


def shut(st, place):
    """You can't just walk home with your face on every door. Not until Friday."""
    if not began(st) or "friday" in st.done:
        return False
    now = next((p.at for p in reversed(PARTS) if f"part {p.at}" in st.talked), None)
    return place not in {None: ("doors", "buckets"), "dam": ("dam",), "ward": ("ward",), "friday": ("friday",)}[now]


def opens(st):
    ok, free = "friday" in st.done, spent(st) < FOUR
    return {"doors": began(st), "buckets": began(st), "dam": "part dam" in st.talked, "ward": "part ward" in st.talked, "friday": "part friday" in st.talked, "saffron": ok,
            **{p: "saffron" in st.done and free for p in LEADS}, "pines4": not free, "hill4": "pines4" in st.done, "barges": "chose press burned" in st.talked, "attic": "chose press kept" in st.talked}


def goals(st):
    if not began(st):
        return []
    now = [(p, WORDS[p]) for p in ("buckets", "dam", "ward", "friday") if "friday" in st.done or not shut(st, p)]
    if "friday" not in st.done:
        return now
    left = FOUR - spent(st)
    return now + [("saffron", WORDS["saffron"])] + ([("nothing yet", f"Choose where to go from Saffron. There's time for {left} more of these")] if left > 0 and "saffron" in st.done else []) + [(p, WORDS[p]) for p in ("pines4", "hill4")]


def due(st):
    return LAST_BEFORE in st.done and not began(st) and any(f"chose {k}" in st.talked for k in low.chapter3.THEN)


LAST_BEFORE = "record"


def begin(st):
    """Everybody's gone their own way. Some of them won't be back for a while."""
    st.talked.add("chapter 4")
    st.saved = None
    st.switch("joss", "kieran")
    st.done.add("doors")
    st.at = "doors"
    return []


def reunion(st):
    """Everybody who can get to Nell's does, and brings whoever they've been with."""
    told = []
    for id in ("tarek", "freja", "henrik", pal(st)):
        told += st.comes(id)
    for p in [p for p in st.away if p.hired]:           # people with no story of their own were only ever waiting to hear from you
        st.away.remove(p)
        p.level = max(p.level, st.party[0].level - 1)
        (st.party if len(st.party) < low.MAX_SIDE else st.rest).append(p)
    st.party.sort(key=lambda p: ("joss", "tarek", "freja").index(p.id) if p.id in ("joss", "tarek", "freja") else 9)
    return told + learned(st)


def outcome(st, key):
    st.talked.add(f"chose {key}")
    return ["There's a new town on your map."]


PAGE = [
    ("joss", "That's Robin. That's my brother."),
    ("redactor", "Yes. I've had it for two months. I didn't know if it'd be kinder to tell you."),
    ("redactor", "I could do yours, if you like. The stairs, and the cart, and all of it. It'd take a minute. You'd look at these two, and you'd never once be frightened of them."),
    ("joss", "Then who'd remember that he lost his kite?"),
    ("redactor", "Nobody. That's how it works."),
    ("joss", "No. Thank you. I'll keep it."),
]


def page(st):
    """One of the things in his book isn't from Lowbridge."""
    met = any(f"chose {k}" in st.talked for k in ("rafe told", "rafe spared", "rafe left"))
    return [("redactor", ("You've met the man who gave me this one." if met else "This one's from Ashby. A man gave it to me, and he cried so much that he couldn't hold the pen.")
             + " 'There was a boy on the stairs, in a blue coat. He only wanted to know if we'd seen his kite.'"),
            *([("freja", "Joss? You've gone white. What is it?")] if "chose family kept" in st.talked else []), *PAGE]


def goodbye(st):
    gone = forgotten(st)
    done = [("redactor", f"I got as far as {gone[-1] if 'Nell' not in gone else 'Nell'}, before you stopped me. {'That one was' if len(gone) == 1 else f'That makes {len(gone)} of them'}. They were asleep. They won't have felt it.") ,
            ("joss", "They don't know who I am."), ("redactor", "No.")] if gone else []
    return GOODBYE[:1] + done + [x for key, lines in WITH.items() if f"chose {key}" in st.talked for x in lines][:9] + page(st) + GOODBYE[1:]


def choices(st):
    """You can only read it out if somebody's kept the radio going."""
    return CHOICES + ((ALOUD,) if "ridge" in st.done else ())


def forgotten(st):
    """Everybody he got to before you could stop him."""
    return sorted(t[7:] for t in st.talked if t.startswith("forgot "))


def decide(st, key):
    st.talked.add(f"chose {key}")
    if key == "aloud":                      # he's heard it read out. They all have
        st.talked -= {f"forgot {who}" for who in forgotten(st)}
    told = st.comes({"forget": "gunnar", "ashes": "jory", "aloud": "pasang"}[key])
    return told + st.comes("salvador") + st.comes("maren")


def after(st, key):
    ship = next((SHIPS[k] for k in SHIPS if f"chose {k}" in st.talked), [])
    return THEN[key] + SHIP + ship + LAST


# ---- the fights
Place = low.Place
GREY = (("Hawk", 1), ("Skeleton", 1), ("Wraith", 1), ("Ghoul", 4), ("Gargoyle", 8), ("Minotaur", 8), ("Drake", 10))
MOOR = (("Snapper", 1), ("Bog Drake", 1), ("Wraith", 5), ("Ghoul", 6), ("Spider", 1))
low.STILL_BRIGHT |= {"saffron", "attic", "barges"}


def _place(id, name, pos, text, goal, seed, gang, talk, won, moments, who, job, hp, look="grey", weather=None, reward=(0, ()), wild=GREY, region="grey", **more):
    low.PLACES[id] = Place(id, name, pos, text, look=look, foes=low.GANG, wild=wild, weather=weather, reward=reward, region=region,
                           fight=chapter_fight(id, name, goal, seed, gang, talk, won, moments, who, job, hp, look=look, weather=weather, **more))


def _town(id, name, pos, text, look="village"):
    low.PLACES[id] = Place(id, name, pos, text, "town", region="grey", look=look)


low.PLACES["doors"] = Place("doors", "Eleven Doors", (1010, 560), "Eleven farms, a long way apart. None of them know each other's business.", "camp", region="grey", look="village")
_place("buckets", "The Well", (1120, 470), "There's a poster nailed to it. It's a good likeness.", "Defeat Rusk", 3, ("Juggernaut", "thrower", "looter"), WELL_TALK, WELL_WON, WELL_MOMENTS, "rusk", "Juggernaut", 1.0, reward=(300, ("dagger5",)))
_place("dam", "The Left Gate", (790, 620), "Forty houses, and a river that's been waiting for them.", "Defeat Gunnar", 5, ("Oathbearer", "spearman", "crossbow"), DAM_TALK, DAM_WON, DAM_MOMENTS, "gunnar", "Oathbearer", 1.05, "moor", RAIN, (300, ("shield5",)), MOOR)
_place("ward", "The Long Ward", (500, 110), "It was a school. There are sixty beds in it.", "Defeat Marit", 4, ("Oathbearer", "crossbow", "guard"), WARD_TALK, WARD_WON, WARD_MOMENTS, "marit", "Oathbearer", 1.0, "village", reward=(300, ("staff5",)))
_place("friday", "Nell's Yard", (476, 420), "It's Friday, and the light's on.", "Defeat Hollis", 6, ("Knight", "guard", "crossbow", "axeman"), FRIDAY_TALK, FRIDAY_WON, FRIDAY_MOMENTS, "hollis", "Legionnaire", 1.45, "yard", reward=(500, ()), region="low", wild=(("Hawk", 1), ("Wraith", 5)))
_town("saffron", "Saffron", (640, 372), "A dyers' village. It's the only place for miles that's kept its colour.")
_place("press4", "The Poster Press", (880, 236), "You can hear it from the road. It never stops.", "Defeat Percy", 9, ("Hourwright", "guard", "Engineer", "healer", "axeman", "crossbow"), PRESS_TALK, PRESS_WON, PRESS_MOMENTS, "percy", "Hourwright", 1.5, "village", reward=(520, ("tome5",)))
_place("hunters", "The Hunters' Road", (380, 292), "They've been after you for six months. They've been very unlucky.", "Defeat Isla", 5, ("Ranger", "axeman", "Engineer", "spearman", "healer", "thrower"), HUNT_TALK, HUNT_WON, HUNT_MOMENTS, "isla", "Ranger", 1.35, second=("wynn", "Engineer", 1.0), reward=(520, ("bow5",)))
_place("watch4", "The Watchtower", (930, 440), "Somebody's been living in it, and somebody's found out.", "Defeat Corwin", 7, ("Legionnaire", "spearman", "frost", "guard", "healer", "Ranger"), WATCH_TAKE, WATCH_TAKE_WON, WATCH_MOMENTS["take"], "corwin", "Legionnaire", 1.5, weather=WIND, reward=(560, ("greatsword5",)), along="bastian")
_place("cadets", "The Marisol", (196, 520), "A ship in a river, and nineteen people who won't leave her.", "Defeat Jory", 6, ("Ranger", "spearman", "axeman", "healer", "Tidecaller", "guard"), CADET_TALK, CADET_WON, CADET_MOMENTS, "jory", "Huntsman", 1.4, "shore", reward=(520, ("rifle5",)))
_place("pines4", "The Left Path", (470, 318), "You told them to go left.", "Defeat Abel", 8, ("Ranger", "guard", "thrower", "healer", "spearman", "Beastmaster"), ABEL_TALK, ABEL_WON, ABEL_MOMENTS, "abel", "Thornwarden", 1.45, "pines", RAIN, (560, ("spear5",)), (("Bear", 1), ("Spider", 1), ("Wraith", 5)), "low")
low.PLACES["orchard4"] = Place("orchard4", "The Last Red Tree", (560, 556), "Four hundred trees, and one of them's still red.", look="dye", foes=low.GANG2, wild=GREY, region="grey", reward=(520, ("robe5",)),
                               fight=side.quest_fight("orchard4", "The Last Red Tree", "Keep Tam alive", 3, ("Ghoul", "Wraith", "Ram", "Ghoul", "Wraith", "Ram"), ORCHARD_TALK, ORCHARD_WON, "Tam", None, ORCHARD_MOMENTS, "dye"))
low.PLACES["ridge"] = Place("ridge", "The Back of the Ridge", (230, 150), "The house at the end of the signal, from the other side.", look="snow", foes=low.GANG2, wild=(("Ram", 1), ("Spinewolf", 1), ("Wraith", 5)), region="grey", reward=(520, ("heavy5",)),
                            fight=chapter_fight("ridge", "The Back of the Ridge", "Defeat Martin", 4, ("Monk", "axeman", "fire", "guard", "healer", "thrower"), RIDGE_TALK, RIDGE_WON, RIDGE_MOMENTS, "martin", "Warsaint", 1.35, along="saoirse"))
side.PEOPLE["Tam"] = (side.somebody("Tam", "m", "Ranger"), "Ranger")
side.TOUGH["Tam"] = 2.2
VARIANT = {"watch4": lambda st: WATCH[ended(st)]}
WATCH = {
    "take": low.PLACES["watch4"].fight,
    "hide": chapter_fight("watch4", "The Watchtower", "Defeat Edric", 7, ("Knight", "Juggernaut", "Mage", "crossbow", "healer", "guard"), WATCH_HIDE, WATCH_HIDE_WON, WATCH_MOMENTS["hide"], "edric", "Warden", 1.4, look="grey", weather=WIND, along="lucan"),
    "give": chapter_fight("watch4", "The Watchtower", "Defeat Ilse", 7, ("Oracle", "guard", "spearman", "healer", "crossbow", "axeman"), WATCH_GIVE, WATCH_GIVE_WON, WATCH_MOMENTS["give"], "ilse", "Oracle", 1.4, look="village", weather=WIND, along="hester"),
}


def _copper_hill(saved=None, party=None):
    """The same hill as the first time, and nobody's forgotten where they stood. Except for him."""
    from .party import new_party
    party = party or new_party(20)
    tiles = make_tiles(HEIGHTS, GROUND)
    seats = ((6, 2), (4, 1), (7, 3), (3, 3), (8, 1), (5, 4))
    foes = low.match([low.foe(k, i, at) for i, (k, at) in enumerate(zip(("Juggernaut", "Veildancer", "healer", "crossbow", "guard", "Hourwright"), seats))], sorted(party, key=lambda p: -p.level)[:4])
    for u in foes:
        j = low.EVERY.get(u.job)
        if j:
            u.skills = tuple(s for need, s in j.skills if need <= max(2, min(20, u.level)))[-6:]
    leader(foes[0], "pasang", "Highlander", 2.0)
    b = Battle(tiles, [p.unit(at) for p, at in zip(party, ((5, 9), (7, 9), (4, 9), (6, 9), (8, 9), (3, 9)))] + foes, leader="pasang", weather=RAIN)
    b.grey = {(x, y) for y in range(len(tiles)) for x in range(len(tiles[0])) if y < 6}
    return b


low.PLACES["hill4"] = Place("hill4", "The Copper Hill, Again", (300, 120), "You can see all of Lowbridge from up there.", look="hills", foes=low.GANG, wild=(("Hawk", 1), ("Skeleton", 1), ("Wraith", 6)), reward=(900, ()),
                            fight=low.Fight("hill4", "The Copper Hill", "Defeat Pasang", _copper_hill, lambda saved: HILL_TALK, HILL_WON, low.LOST, "It's over", False, HILL_MOMENTS))

highroad.ASKS["press4"] = ("What do you do with the press?", (("Burn it", "press burned"), ("Print something true", "press kept")), THEN_PRESS)
highroad.ARRIVE["saffron"] = SAFFRON
FIRE_FOUR = [
    ("joss", "That's four."),
    ("henrik", "Yes. It's nine days. I'm sorry. I did check it twice."),
    ("freja", "Who haven't we got to?"),
    ("joss", "Don't. I know who."),
    ("tarek", "When I was in Cairo, there were three pumps, and one of me. I used to lie there and listen for the one that I hadn't been to. You can hear it. It's a sort of a silence."),
    ("joss", "How did you stand it?"),
    ("tarek", "I got up in the morning, and I went to that one first."),
    ("freja", "Lowbridge, then."),
    ("joss", "Lowbridge."),
]


def fire(st, place):
    """Something to say by the fire, when it's the last of the four."""
    return FIRE_FOUR if place in LEADS and spent(st) == FOUR else None


low.AFTER.update(friday=reunion, hunters=lambda st: [], ridge=lambda st: st.comes("sophia") + st.comes("saoirse"), watch4=lambda st: st.comes({"take": "bastian", "hide": "lucan", "give": "hester"}[ended(st)]), cadets=lambda st: st.comes("jory"))
JOINS_BY = {"isla out": "isla", "ship given": "jory"}        # a choice that brings somebody with it
low.LANDMARK.update(buckets=("hut",), dam=("mill",), ward=("barn",), friday=("inn",), press4=("papermill",), hunters=("towerdown",), watch4=("tower",), cadets=("ship",), ridge=("walter",), orchard4=("tree",), pines4=("stones",))
low.ROADS.update({
    ("doors", "buckets"): ((1076, 530),), ("road", "saffron"): (), ("town", "friday"): (), ("pines", "pines4"): (), ("pines4", "hill4"): ((380, 236),),
    ("saffron", "press4"): ((770, 290),), ("saffron", "hunters"): ((520, 350),), ("saffron", "orchard4"): ((610, 470),), ("hunters", "ridge"): ((290, 230),), ("saffron", "ridge"): ((500, 250), (350, 170)),
    ("saffron", "watch4"): ((800, 420),), ("saffron", "cadets"): ((420, 440), (300, 500)), ("orchard4", "dam"): ((680, 610),), ("press4", "barges"): ((1000, 200),), ("press4", "attic"): ((1000, 200),),
    ("watch4", "doors"): ((980, 500),), ("saffron", "ward"): ((560, 230),),
})


# ---- what you've done before decides who's in the yard
def _friday(b, story):
    """The other two turn up when they can. So does everybody else who's got a reason to."""
    people = {p.id: p for p in story.party + story.rest + story.away}
    for n, ids in ((2, ("tarek", "henrik")), (5, ("freja", pal(story)))):
        for id in ids:
            if id in people and not any(u.id == id for u in b.units):
                b.late.append((n, people[id].unit((0, 0))))
    liked = sum(1 if good else -1 for _, good, _ in remembered(story))
    if liked <= -2:
        _more(b, story)
    elif liked >= 7:
        _less(b, story)


low.CHANGES["friday"] = _friday


def _his_book(b, story):
    """One name every four turns. They're gone for good, unless you read them out."""
    us = {p.name for p in story.party + story.rest + story.away}
    known = dict.fromkeys(who for who, *_ in remembered(story) if who not in us and who not in ("The Redactor", "Tarek and Freja"))
    b.book = [*list(known)[-8:], "Maud", "Abel", "Ruth", "Nell"] if story.part else []
    b.book = list(dict.fromkeys(b.book))


low.CHANGES["hill4"] = _his_book
STRONG = {"buckets": 1.2, "ward": 1.57, "press4": 2.09, "orchard4": 1.66, "cadets": 2.18, "hill4": 1.62, "deerwood": 1.25, "ashby": 2.2, "night4": 2.2, "watch4 hide": 0.91,
          "dam": 1.62, "friday": 1.85, "hunters": 2.2, "ridge": 1.22, "pines4": 2.18, "toproad": 1.66, "table": 1.39, "lock4": 1.39, "watch4 take": 2.18, "watch4 give": 2.2}


def _strong(place):
    """By now you're good at this, so they have to be as well. Worked out by playing each one a lot of times, with Tarek and Freja in their new classes."""
    def change(b, story):
        k = STRONG.get(f"{place} {ended(story)}" if place == "watch4" else place, 1)
        for u in b.side("foe"):
            u.hp = u.max_hp = round(u.max_hp * k)
            u.atk, u.mag = round(u.atk * (1 + (k - 1) * .5)), round(u.mag * (1 + (k - 1) * .5))
    return change


for _p in ("buckets", "dam", "ward", "friday", *LEADS, "pines4", "hill4", "toproad", "deerwood", "table", "ashby", "lock4", "night4"):
    low.CHANGES[_p] = (lambda old, new: lambda b, story: (old and old(b, story), new(b, story)))(low.CHANGES.get(_p), _strong(_p))
DOES.update({
    "buckets": (("rusk go", _hurt("rusk", .8)), ("rusk jail", _hurt("rusk", 1.12))),
    "dam": (("gunnar stay", _hurt("gunnar", .88)),),
    "ward": (("gate hold", _hurt("marit", .82)),),
    "press4": (("bags open", _less), ("hoped", _hurt("percy", 1.1))),
    "hunters": (("daniel up", _less),),
    "ridge": (("house wait", _less), ("arthur sun", _hurt("martin", .9))),
    "watch4": (("nameless", _hurt("corwin", .85)), ("edric look", _hurt("edric", .8)), ("tombs stop", _hurt("ilse", .9))),
    "cadets": (("carried", _hurt("jory", .8)), ("packs", _more)),
    "pines4": (("press burned", _less), ("press kept", _less), ("isla in", _less), ("mill share", _hurt("abel", .9)), ("walter warned", _more)),
    "hill4": (("pass turn", _hurt("pasang", .9)), ("rope back", _hurt("pasang", .9)), ("isla in", _less), ("walter warned", _more), ("apple dyed", _hurt("all", .95))),
})
PRICES.update(saffron=(("apple planted", "apple eaten"), ("apple dyed",)), barges=(("ship given",), ()), attic=(("dug", "warn"), ("walked on",)))
