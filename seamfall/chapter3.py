"""Chapter 3: Stone and Salt. Under the ice, over the Petrified Sea, and into a city that forgot itself on purpose.

How you left Pasang decides who gets you across. Who you find room for on the ship decides which town you'll ever see.
Everybody here has a different idea of what's coming, and nobody knows."""
from . import chapter1, highroad, side
from . import lowbridge as low
from .chapter1 import OTHERS, chapter_fight
from .rules import FOG, WIND
from .scenario import LOOKS_LIKE

for who, name, art, job in (("neil", "Neil", "folk_m", "Engineer"), ("colin", "Colin", "folk_m", "Oracle"), ("corwin", "Corwin", "folk_m", "Legionnaire"), ("ilse", "Ilse", "folk_f", "Oracle"),
                            ("nerys", "Nerys", "folk_f", "Tidecaller"), ("kieran", "Kieran", "folk_m", "Assassin"), ("hollis", "Hollis", "folk_m", "Knight")):
    OTHERS[who] = name, art
    LOOKS_LIKE[who] = (art, job)

TITLE, FROM, LAST_FIGHT = ("Chapter 3", "Stone and Salt"), "bridge", "record"
START = [
    ("henrik", "There. It's drawn to scale. You go down by the third pillar, and you follow the old ferry tunnel under the ice until it ends."),
    ("joss", "What's at the end?"),
    ("henrik", "The sea. Or what's left of it."),
    ("saoirse", "This is where I get off. I've twenty-two kids down in the valley, and somebody has to tell them what's going on. I'd rather it was me."),
    ("tarek", "You don't know what's going on. None of us do."),
    ("saoirse", "Then I'll tell them that. They can always tell when you're making it up."),
    ("freja", "Will you go and see Nell?"),
    ("saoirse", "It's the first place I'm going. Mind yourselves. I mean it."),
    ("joss", "I've never seen the sea."),
    ("henrik", "You still won't have."),
]

# ---- Under the Ice
UNDER_TALK = [
    ("joss", "It's warm down here. Why's it warm?"),
    ("tarek", "Put your hand on the wall. It's shaking."),
    ("jory", "Don't shout. Please. Keep your voices down and walk towards me."),
    ("freja", "Who are you?"),
    ("jory", "Jory Pike. I hunt, mostly. I bring people through here when there's people to bring. There were nine of us this morning, and now there's me."),
    ("joss", "What happened to them?"),
    ("jory", "Something's woken up. They used to sleep right through the winter. Now there's water coming up through the floor, and they don't like it any more than we do."),
    ("freja", "Are the others dead?"),
    ("jory", "Two are. The rest ran, and I'm hoping they ran the right way. They're behind you. Don't turn round fast."),
]
UNDER_MOMENTS = (
    (("turn", 4), [("jory", "My girl's five. I told her I'd be home on Sunday."), ("tarek", "Then you'll be home on Sunday. Stay behind me.")]),
    (("foes down", 3), [("joss", "There's water on the floor. It wasn't there before."), ("jory", "No. It wasn't there last week, either.")]),
)
UNDER_WON = (
    ("jory", "That's the way out. You can feel the wind."),
    ("freja", "There are footprints. Seven people. They got out, Jory."),
    ("jory", "Oh, thank God. Is that what you say? My wife says it. She's from Lisbon."),
    ("tarek", "Where is she now?"),
    ("jory", "At Saltstair, with our daughter. It's a day's walk. I'll take you there, and then I'd like to come with you, if you're going over."),
    ("joss", "Why would you want to?"),
    ("jory", "Because things are going missing. Her things. Her mother's ring went last month, off the shelf, in the night. I've got a wife from one world and I'm from the other, and nobody will tell me which one Bea belongs to."),
)

# ---- Saltstair
SALTSTAIR = [
    ("jory", "That's Saltstair. My grandfather built half of it. It used to have a tide."),
    ("joss", "That's the sea? It's rock. It's all rock. It's got waves on it."),
    ("jory", "I was on the steps that morning. It was blowing hard, and then it stopped. All of it, in the time it takes to sit down. There were sixty boats out."),
    ("freja", "With people on them?"),
    ("jory", "The ones on deck walked home. The ones who'd gone in to swim, or fallen in. Well. They're still there."),
    ("hester", "If you've come to cross, you can turn round. That's a grave out there, not a road."),
    ("jory", "That's Hester. She ran the ferry for twenty years. Her husband was mending a net over the side."),
    ("tarek", "We're sorry."),
    ("hester", "Everybody's sorry. And then they ask me the way."),
]

# ---- the Stone Quay: Edric wants the ship
QUAY_TALK = [
    ("salvador", "Not one step further with that torch, my friend."),
    ("edric", "I've asked you three times now. Get your people off it. I don't burn anything with somebody inside."),
    ("joss", "Is that a ship? On legs?"),
    ("salvador", "On runners. She sails on stone the way a sledge runs on snow. Good morning! Captain Salvador Ibarra. This is the Marisol, and she's the only ship on this coast that still goes anywhere."),
    ("edric", "She came from your side. She doesn't belong here."),
    ("tarek", "Why does it matter to you?"),
    ("edric", "I had a farm up the valley. A wife, Anna. Two boys. I went out to see to the sheep, and when I came back over the hill, there was a car park on it. Four hundred cars, all neatly parked. And no house."),
    ("freja", "I'm so sorry."),
    ("edric", "When that comes off, they'll be underneath. I know they will. And every time I break something of yours, a bit more goes. I've seen it. There's a wall of my barn showing now."),
    ("joss", "You don't know that it's because of you!"),
    ("edric", "No. But I know what I'll do until somebody proves it isn't. Stand away from the ship."),
]
QUAY_MOMENTS = (
    (("turn", 4), [("salvador", "I had forty cadets when we arrived! Seventeen years old, most of them! I have nineteen left, and they live on that ship!"), ("edric", "Then tell them to get off it!")]),
    (("hurt", "edric", .5), [("freja", "What are your boys called?"), ("edric", "Kit. And Robin. Robin would be twelve."), ("freja", "Would they want you to do this?"), ("edric", "They'd want to be found.")]),
)
QUAY_WON = (
    ("edric", "All right. Put the torches down. Nobody's dying over a boat."),
    ("joss", "We could help you look for them."),
    ("edric", "You'd have to believe me first. You don't, do you? It's all right. I can see it on you. You're being kind."),
    ("edric", "There's a city on the other side that wrote it all down. What happened, and how it ends. If it says how to make this go faster, I'll be there before you."),
    ("tarek", "He isn't stupid."),
    ("salvador", "No. I'd do the same, if it were my house. So! You stood in front of my ship, and you don't even know me. Where do you want to go?"),
    ("joss", "Across."),
    ("salvador", "Nobody goes across. It's four days, there's no water, and the last three ships that tried it are still out there. I've been waiting eight years for somebody to ask."),
)
SHIP_FIRE = [
    ("joss", "What's it like, when it moves? The sea, I mean. The real one."),
    ("salvador", "You've never seen it? No, how would you. It's never the same twice. It's blue, and then you look again and it's green. And it's loud. You'd hate it for a week, and then you couldn't sleep without it."),
    ("freja", "Where were you, when it happened?"),
    ("salvador", "Three days out of Veracruz. I was teaching a boy to tie a bowline. I looked up, and there were mountains. He finished the knot before he looked up. He was very pleased with it."),
    ("joss", "Did you have a family there?"),
    ("salvador", "My daughter is Marisol. She was getting married in the June. I had a speech. I still add to it, sometimes."),
    ("tarek", "How long is it now?"),
    ("salvador", "About four hours. It's a very bad speech. She'd cry all the way through it."),
]

# ---- the Toll: if you let him go. Hester doesn't want anybody walking on them
TOLL_TALK = [
    ("salvador", "There's a rope across the channel. I can't go round it. It's the only flat stone for miles."),
    ("hester", "That's why I put it there."),
    ("jory", "Hester. How did you get out here?"),
    ("hester", "I know the sea better than he does. You see those, in the stone? The darker shapes? That's the Saltstair fleet. That's my sister's boy. That one there is Daniel. He's got his hand up."),
    ("joss", "We didn't know."),
    ("hester", "You'd have run your ship straight over his face. They all do. They come through here looking for treasure, or for home, and they don't look down."),
    ("freja", "Then show us a way that doesn't cross them."),
    ("hester", "There isn't one. And it's getting soft. I put my hand on the stone by his hand last week, and it was wet. If it's going to let go of him, then he's going to come up into the air, and not under somebody's hull."),
    ("tarek", "People are dying on the other side of this as well."),
    ("hester", "People are always dying on the other side. I'm sorry. Turn your ship round."),
]
TOLL_MOMENTS = (
    (("turn", 4), [("hester", "Mind where you put your feet! That's my sister's boy!"), ("joss", "I'm trying! I'm really trying!")]),
    (("hurt", "hester", .5), [("salvador", "Señora, we can carry the ship! If everybody pulls!"), ("hester", "Nobody's ever offered to do that.")]),
)
TOLL_WON = (
    ("hester", "You said that you'd carry it."),
    ("salvador", "Take the sails down. Everybody on the ropes. We go round by the rocks, and nobody treads on anybody."),
    ("tarek", "How far is it?"),
    ("hester", "Half a mile. It'll take you all day."),
    ("joss", "Then it'll take us all day."),
    ("hester", "I'll walk in front. I know where they all are. And if it does start to move, captain, get off it, quick as you can. Water doesn't wait for anybody."),
)

# ---- the False Light: if Isla went after him
BEACON_TALK = [
    ("salvador", "A light. Somebody's marking the channel for us."),
    ("joss", "It's blinking. Long, short, short. That's Isla! She said she'd do that!"),
    ("salvador", "Then why are there two of them?"),
    ("isla", "Joss! Don't steer for the big one! That's rocks! That's what they do!"),
    ("neil", "Oh, for heaven's sake. She's very good. I thought we'd tied her up properly."),
    ("tarek", "You're wrecking ships."),
    ("neil", "We're collecting supplies. It isn't wrecking if there's nobody on them."),
    ("freja", "There are nineteen children on this one!"),
    ("neil", "There are nineteen of something. Look, I used to fix photocopiers in Slough. Now I live on a stone ocean. I've thought about it a great deal, and one of those is real and one isn't."),
    ("neil", "My wife's real. My friends are real, and Colin. The rest of you are very detailed. Put the light out, would you, Dave?"),
]
BEACON_MOMENTS = (
    (("turn", 4), [("isla", "I've been lying on that rock for two days! Could you hurry up?"), ("joss", "We're trying!")]),
    (("hurt", "neil", .5), [("neil", "That hurts. That really does hurt."), ("freja", "Yes. It does. It hurts all of us."), ("neil", "No. Don't. Don't do that.")]),
)
BEACON_WON = (
    ("isla", "I was following Pasang, and I walked straight into them. I'm getting old."),
    ("joss", "Did you find him?"),
    ("isla", "I did. He goes over to the white city with a full pack, and he comes back with an empty one. He leaves food on doorsteps all the way home. Then he sits outside for a while. I don't think he sleeps."),
    ("freja", "Did he see you?"),
    ("isla", "He left me a blanket. So, yes."),
    ("isla", "There are a lot more of them. They've got a place inside the whale, and they've got people in there. People who aren't their friends."),
)

# ---- the Knots: if you asked him to come back
KNOTS_TALK = [
    ("salvador", "Somebody's laid a line. Look. It goes right the way out, from rock to rock."),
    ("joss", "I know that knot. Freja. I know that knot."),
    ("freja", "It's his. He's marked the safe way for us."),
    ("tarek", "He must have been out here for days."),
    ("lucan", "Three. I've been undoing them for two. He's very quick, for a big man."),
    ("joss", "Who are you?"),
    ("lucan", "I collect things that have been written down. I also tidy up. You weren't meant to get this far, and he was meant to make sure of it. So now it's me."),
    ("freja", "You work for him. How old are you?"),
    ("lucan", "Twenty-three. I was fifteen when he found me. Our village had eaten the seed corn, and then the dogs. He came up the road with a cart of bread, and he sat with us until we could keep it down. What did you do that winter?"),
    ("joss", "Do you know what happens to the people on the lists?"),
    ("lucan", "I've never asked. You should turn round. I've still got four knots to do, and it's going to get dark."),
]
KNOTS_MOMENTS = (
    (("turn", 4), [("lucan", "He could be punished for this, you know! For helping you!"), ("joss", "Then stop undoing it, and nobody has to know!")]),
    (("hurt", "lucan", .5), [("lucan", "You're better than he said."), ("tarek", "What did he say?"), ("lucan", "That you were kind. He said it as if it was a shame.")]),
)
KNOTS_WON = (
    ("lucan", "That's enough. I can count. There's more of you than there is of me."),
    ("joss", "Is Pasang all right?"),
    ("lucan", "Why do you care? He sold you."),
    ("joss", "I know what he did. Is he all right?"),
    ("lucan", "He's thin. He gives his food away. I don't understand any of you."),
    ("tarek", "He's gone. He went straight up that rock."),
    ("salvador", "He left the last four knots. Did he forget?"),
    ("freja", "No. I don't think he forgot."),
)

# ---- Inside the Whale
WHALE_TALK = [
    ("salvador", "I've sailed past this a hundred times. My cadets call her Abuela."),
    ("joss", "It's a whale. It's a whole whale, and it's stone. There's a door in it."),
    ("colin", "Hello! Come in, come in, it's perfectly dry. I'm Colin. I was head of a primary school in Kettering. Mind the step."),
    ("freja", "There are people tied up at the back."),
    ("colin", "I know how it looks. They had a well, and we needed it. It's very hard, at the start. Everybody finds it hard."),
    ("nerys", "We let them in! They were thirsty, and we let them in!"),
    ("joss", "That's a whole village. There are babies."),
    ("colin", "I taught for thirty-one years. I know what a child is. These are very like them. But I went to sleep in Kettering, and I woke up in a place where the sea's made of rock. What would you think?"),
    ("colin", "You'd think that you were ill, or dreaming. And then you'd look round for the faces you knew. I've got twenty-six of them. I'll get them home, whatever it takes, and when we wake up none of this will have happened."),
    ("kieran", "Are we doing this or not? The big one with the shield's a tank. Take the healer first. It's always the healer first."),
    ("freja", "What did he say?"),
    ("colin", "Kieran was sixteen when we arrived. He's very good at it. He worked out how this place goes before any of us."),
    ("kieran", "It's not hard. You hit them, they drop things. I'm on eleven."),
    ("joss", "Eleven what?"),
    ("kieran", "On the wall. Look. I keep count."),
    ("tarek", "Colin. Those are people. And if all of this is real?"),
    ("colin", "Then I've done something unforgivable. So you can see why I don't let them talk about it."),
]
WHALE_MOMENTS = (
    (("turn", 2), [("kieran", "See? They all talk. They've all got a sad story. You just click through it."), ("freja", "I was a midwife! I'm from Aarhus! Look at me!"), ("kieran", "They always say they're from somewhere.")]),
    (("hurt", "kieran", .5), [("kieran", "Ow! That's actually. That's loads of blood."), ("tarek", "Put it down, son. Put the knife down.")]),
    (("turn", 4), [("nerys", "My name's Nerys! I've got a brother! I don't like onions! Does that sound like a dream to you?"), ("colin", "Please stop her. Somebody, please, make her stop.")]),
    (("hurt", "colin", .5), [("joss", "What's the name of your school?"), ("colin", "Hawthorn Road. We had a pond."), ("joss", "I believe you. I've never seen it, and I believe you. Why can't you do that for her?")]),
)
WHALE_WON = (
    ("colin", "I'd like to sit down now, please."),
    ("freja", "Cut them loose. Who needs water first?"),
    ("nerys", "The little ones. Eleven of us can't walk."),
    ("colin", "She said that she doesn't like onions."),
    ("tarek", "Yes."),
    ("colin", "You wouldn't bother with that, would you? If you were making somebody up. You wouldn't bother with the onions. Oh dear. Oh, no."),
    ("kieran", "It won't stop. Somebody make it stop. It's supposed to stop after a bit."),
    ("freja", "Hold this here, and press. It hurts because you're hurt. What's your whole name?"),
    ("kieran", "Kieran Walsh. I was doing my GCSEs."),
    ("freja", "What happened to the eleven, Kieran? Afterwards?"),
    ("kieran", "Nothing. They just stayed there. I kept waiting for them to fade."),
    ("joss", "Nobody fades here."),
    ("kieran", "There was one who asked me to tell his wife. I thought that it was a quest."),
    ("freja", "Do you remember her name?"),
    ("kieran", "Yes. I remember all of it. Oh, God. I remember all of it."),
    ("tarek", "He was sixteen, Colin, and he asked you if it was real."),
    ("colin", "And I said no. I wanted him to be able to sleep."),
    ("joss", "Colin. There were four men with a cart, in Lowbridge. It was the second week. Were any of them yours?"),
    ("colin", "No. We were never near there. I'm sorry."),
    ("joss", "I've been standing here hoping that it was you."),
    ("kieran", "What did they do?"),
    ("joss", "The same as you did."),
    ("salvador", "I don't want to hurry anybody, but there's a dust storm coming, a big one. I've got room below for thirty. There are thirty villagers, and there are twenty-six of these."),
    ("freja", "And everybody else?"),
    ("salvador", "They stay here and shut the door. There's food for two weeks. But the well's in the village, and the wreckers' families are at the wrecks with nobody to look after them. One lot can get home today."),
)
WHALE_THEN = {
    "villagers": [
        ("joss", "Nerys. Get your people on the ship."),
        ("colin", "That's right. That's what I'd do. We'll stay. We've got plenty to think about."),
        ("kieran", "There are eleven families. I know where some of them live. I'm going to have to go, aren't I?"),
        ("freja", "Yes. Not today. But yes."),
        ("nerys", "I don't know if I can sit here and say thank you. I've got thirty people who thought nobody was coming."),
        ("freja", "You don't have to say anything."),
        ("nerys", "Come to the village. It's south of here, in the coral. You'll never find it unless somebody shows you."),
        ("salvador", "Everybody below! Mind your heads! Small ones first!"),
    ],
    "wakeful": [
        ("joss", "How many of your families are at the wrecks?"),
        ("colin", "Forty. Most of them don't know what we've been doing. They think that we trade."),
        ("nerys", "You're taking them? Them, and not us?"),
        ("joss", "You've got food here, and a door that shuts, and nobody's going to hurt you now. There are forty people out there with no water. I'm sorry. I'll come back for you. I promise."),
        ("nerys", "They tied up my brother. I want you to know that I heard you say it."),
        ("kieran", "I could stay. I could carry water, for her lot. I won't talk to anybody."),
        ("nerys", "You'll look at us when you do it. Every one of us. That's what you'll do."),
        ("colin", "I'll tell them myself, when we get there. All of it. They ought to hear it from me."),
    ],
}

# ---- Two Decks: Bastian
DECK_TALK = [
    ("salvador", "There's a ship ahead of us. She isn't moving, and she's got no flag up."),
    ("joss", "I can see people on her. They're putting boards out."),
    ("salvador", "Everybody on deck! They're coming alongside!"),
    ("bastian", "Good afternoon. Bastian Roe. I'm sorry about this. I need your iron. The nails, the chain, the anchor if you've got one. Then you can go."),
    ("salvador", "Without the nails, señor, she's a pile of wood."),
    ("bastian", "Yes. I'll put your people up at my camp. I've never left anybody out here."),
    ("tarek", "What do you want it for?"),
    ("bastian", "I was a soldier for thirty years. I was in a town called Ferrow the day that it went. I was talking to a man in his doorway. He was from Earth, and he'd married a girl from there. The house went. He went with it, as far as the door did."),
    ("freja", "I don't understand."),
    ("bastian", "The rest of him stayed. She was holding his hand. So I don't think that anybody goes home. I think it comes apart, and we come apart with it. I've got forty iron pins in the ground now, from here to the white city. Where there's a pin, nothing's gone missing."),
    ("joss", "How long have they been there?"),
    ("bastian", "Two years. It might be nothing. But I'm not going to stop and find out."),
]
DECK_MOMENTS = (
    (("turn", 4), [("bastian", "That's a good shield! What's your name?"), ("tarek", "Tarek!"), ("bastian", "When this is over, Tarek, come and see the pins!")]),
    (("foes down", 3), [("bastian", "Get our wounded back over the boards! Leave the chain!"), ("joss", "He's stopping to carry them. In the middle of it.")]),
)
DECK_WON = (
    ("bastian", "That'll do. Hold. Everybody hold."),
    ("salvador", "You can have one anchor. I've got two. I don't know why. There's nothing to anchor to."),
    ("bastian", "You'd give me that, after this?"),
    ("salvador", "If you're right, I'd like you to have it. If you're wrong, I've lost an anchor in a sea with no water."),
    ("bastian", "I'll remember that. There's something written down in the white city that says how long we've got. I'm going to get it. If you're there when I do, please don't stand in front of me. I've liked today."),
    ("freja", "He's frightened."),
    ("tarek", "He's the most frightened person we've met. He's just got very good manners."),
)
DECK_FIRE = [
    ("joss", "So Edric thinks that he'll get them back. Bastian thinks that we all die. And Colin thought we weren't here at all."),
    ("freja", "And Yusuf's people, and that boy Cal. They all think that it's the way home."),
    ("joss", "Who's right?"),
    ("tarek", "I fixed water pipes for a living. If you don't know what's wrong, you say so, and you turn the water off. I can't find anything to turn off."),
    ("jory", "Does nobody mind? That we don't know?"),
    ("freja", "I mind all the time. I've got a husband who might be over there, and a life that's over here. Some nights I hope it holds, and then I feel sick, because what does that say about me?"),
    ("joss", "It says that you like us."),
    ("freja", "Yes. Well. That's what makes it hard."),
    ("jory", "I asked Bea which world she'd pick. She said the one with the dog in it."),
]

# ---- the White Steps
STEPS_TALK = [
    ("salvador", "There. I never thought that I'd see it. That's the other side."),
    ("joss", "All the statues have had their faces cut off."),
    ("corwin", "That's far enough. Nobody comes up with paper on them, or ink, or a name."),
    ("joss", "We can't leave our names here!"),
    ("corwin", "You can. I did. I'm called Corwin because somebody has to shout something when dinner's ready. I don't know what my mother called me. I don't know who she was."),
    ("freja", "Everybody here has forgotten?"),
    ("corwin", "There's a wall inside with a thousand doors, and nobody knows who built it. We've got tombs, and no names on them. Eight years ago, we decided to forget. That's the last thing that we wrote down, and then we burned that too."),
    ("tarek", "Why would a whole city do that?"),
    ("corwin", "I don't know. That's what it's for. But we were four thousand, and there are nine hundred of us now. Whatever it was that we knew, I don't ever want to know it again."),
    ("corwin", "You've got questions all over you. I'm sorry. I can't let you in with those."),
]
STEPS_MOMENTS = (
    (("turn", 4), [("corwin", "Three came this month! One had a hammer, one had a torch! What've you got?"), ("joss", "A kettle!")]),
    (("hurt", "corwin", .5), [("freja", "You're protecting people from something, and you don't even know what it is."), ("corwin", "Have you never done that?")]),
)
STEPS_WON = (
    ("corwin", "You're not very angry, are you? The others were very angry."),
    ("joss", "We want to know why three of our friends were killed. That's all. It started with them."),
    ("corwin", "A man comes here. He brings food, and he asks for nothing. Last week he paid our mason for a stone with three names on it. It's the only stone in the kingdom that's got any."),
    ("joss", "Big? Fur coat? Says sorry a lot?"),
    ("corwin", "That's him. I put it where you can see the sea. I shouldn't have. It's against the law."),
    ("corwin", "Go up. Ask for Ilse. And please, if you do find out what we knew, think very hard before you tell me."),
)

# ---- the White City
WHITECITY = [
    ("ilse", "So you're the ones with names. I'm the Speaker. It means that I speak when nobody else wants to."),
    ("joss", "It's beautiful here. It's so quiet."),
    ("ilse", "We were a loud city, I think. There are nine theatres. Nobody remembers any of the plays."),
    ("freja", "There's fresh paint over that wall. It's still wet."),
    ("ilse", "Somebody drew on it in the night. They're starting to want to know, the young ones. They weren't there, or they don't remember being there. I can't keep telling them that it's for their own good."),
    ("tarek", "Is there a record? People keep saying that there is."),
    ("ilse", "If there is, I'm not supposed to know about it. So I'll tell you something else. We've got a woman locked in the library for drawing maps, and a young man went in after her an hour ago with a knife. I'd go and look at the library."),
]

# ---- the Blank Library: Lucan and Maren
LIBRARY_TALK = [
    ("joss", "They're blank. All of them. There must be a million books in here, and there's nothing in any of them."),
    ("maren", "They're not blank. They've been washed. You can still feel the letters, if you've got patient fingers. Who are you? Have you got anything to eat?"),
    ("tarek", "Here. You're the mapmaker?"),
    ("maren", "Maren Holt. I draw what isn't there any more. It's sixty-one places now. The first ones were a year apart. The last one was nine days."),
    ("freja", "Your name will be in his book."),
    ("maren", "I'd be insulted if it wasn't."),
    ("lucan", "It's on page four. Good evening. I'll need the maps, please. All of them, and the copies, and the one that you've got in your boot."),
    ("maren", "People live in these places. They ought to be told that there's nine days."),
    ("lucan", "And what would they do with nine days? I've seen what people do when they're frightened. I was a child, and I saw all of it. He says that they're happier not knowing, and he's the only person who's ever been right."),
    ("joss", "I've got three friends who'd have liked nine days."),
]
LIBRARY_MOMENTS = (
    (("turn", 4), [("maren", "Don't let him near the lamps! It's all paper!"), ("lucan", "I'd never burn a book. What do you think I am?")]),
    (("hurt", "lucan", .5), [("joss", "When did you last ask him a question?"), ("lucan", "I don't need to."), ("joss", "That isn't what I asked.")]),
)
LIBRARY_WON = (
    ("lucan", "I can't feel my arm."),
    ("freja", "It's only numb. Let me see it. Hold still."),
    ("lucan", "Why are you doing that? I came here to rob her."),
    ("freja", "Because you're bleeding on the floor."),
    ("maren", "Look at this one. That's Tollen. Is that where you're from? You've got the accent."),
    ("lucan", "It was. What does the mark mean?"),
    ("maren", "It went in October. I've got it written down that there were two hundred people."),
    ("lucan", "He didn't tell me. He knew, and he didn't tell me. He said that he'd sent them a cart."),
    ("maren", "I'm coming with you lot, if that's all right. I've had enough of this room."),
    ("corwin", "I heard the noise. He broke in with a knife, and that's a matter for the city. There's a cell for it. It's clean."),
    ("lucan", "I know where he goes, when he comes here. I could show you. I'd like to ask him something."),
)
LIBRARY_THEN = {
    "hand": [
        ("joss", "He tried to hurt somebody. Take him, Corwin. But feed him properly."),
        ("lucan", "You're just like him. You're very polite about it."),
        ("corwin", "He'll get the same dinner I do. You've done right by us. There are things that we don't show people from outside. I think that Ilse would like you to see them."),
        ("maren", "I hope he's all right in there."),
        ("joss", "So do I."),
    ],
    "bring": [
        ("joss", "He's coming with us."),
        ("corwin", "He came here to rob a prisoner."),
        ("joss", "I know. But he's just found out that his whole village is gone. I don't think that he should be on his own tonight."),
        ("lucan", "I'm not your friend."),
        ("joss", "No. Have you eaten?"),
        ("lucan", "He's got a room here. From before. I've never been allowed in. I'll show you where it is."),
    ],
}

# ---- the Nameless Tombs: Edric again
TOMBS_TALK = [
    ("maren", "Every king they ever had is down here, and there isn't a name on one of them."),
    ("joss", "Somebody's digging."),
    ("edric", "It isn't in this one, either. Try the next."),
    ("jory", "Edric?"),
    ("edric", "Jory Pike. You've grown a beard. I taught you to set a snare when you were eight."),
    ("jory", "You sat at our table every midwinter. Anna used to do the singing. What are you doing, pulling up dead people?"),
    ("edric", "Looking. It's under here somewhere, what they wrote. Half my barn's back, Jory. I've stood in it. I could smell the hay."),
    ("jory", "And when it all comes back? When it's all just how it was? Where does that leave Inês?"),
    ("edric", "At home, I suppose. In her own world."),
    ("jory", "And Bea?"),
    ("edric", "I don't know, lad."),
    ("jory", "You don't know. You've thought about it, though, haven't you? And you did it anyway."),
    ("edric", "I've got two boys under four hundred cars. You tell me which of us should stop."),
]
TOMBS_MOMENTS = (
    (("turn", 4), [("jory", "I cried for those boys! I helped you dig!"), ("edric", "I know you did! Then help me now!")]),
    (("hurt", "edric", .5), [("joss", "What if the record says you're wrong?"), ("edric", "Then at least it'll have been somebody who told me. It won't just have been nobody.")]),
)
TOMBS_WON = (
    ("edric", "Leave it. Leave it, all of you. It isn't here."),
    ("freja", "Sit down. You haven't slept in days."),
    ("edric", "I hear them. When I'm in the barn. I can't tell you what they're saying, but I know that it's them."),
    ("maren", "I could mark it on the map. Your farm. If it's coming back, I'd see how fast."),
    ("edric", "You'd do that?"),
    ("maren", "I'd want to know too."),
    ("edric", "I'm sorry about the kings. I'll put them back how they were."),
    ("tarek", "I'll get a shovel."),
)
JORY_FIRE = [
    ("jory", "I need to say something, and I'd like to get to the end of it."),
    ("joss", "Go on."),
    ("jory", "I've been lying awake. Edric's going to take my wife away from me, if he's right. Nobody means it, and it'll happen all the same. And Bastian's the only one I've met who's trying to stop it."),
    ("freja", "Jory. He thinks that a pin in the ground is holding up the sky."),
    ("jory", "Maybe it is. You don't know. None of you know, and you're all right with that, and I'm not. I've got a little girl who's half of each."),
    ("tarek", "You're going to him."),
    ("jory", "In the morning. I didn't want to just be gone when you woke up. I wanted to tell you to your faces. If we end up on opposite sides, I won't shoot first."),
    ("joss", "Take the good blanket. It's cold on the tops."),
    ("jory", "Don't be nice about it, Joss. It's hard enough."),
    ("joss", "I can't help it. Tell Bea that there's a dog in this one."),
]

# ---- the Day It Moved
THAW_TALK = [
    ("joss", "What's that noise?"),
    ("salvador", "No. No, it can't be. Be quiet, everybody. Listen."),
    ("salvador", "That's a wave."),
    ("corwin", "There's water coming up the steps! Real water! The whole bottom of the bay's gone soft!"),
    ("hester", "Then why are you all stood about? There are forty families living on that stone between here and Saltstair! I've got six boats, and I need people who can carry!"),
    ("freja", "What happens if they're still on it?"),
    ("hester", "I know exactly what happens if they're still on it."),
    ("tarek", "There's something else out there. It's under the surface. It's big."),
    ("hester", "It's been asleep for eight years, and it's hungry. Keep it off my boats. That's all I'm asking. Just keep it off my boats!"),
]
THAW_MOMENTS = (
    (("turn", 3), [("hester", "That's two boats in! Four more!"), ("corwin", "There's a child on the rocks!"), ("hester", "I see him! Row!")]),
    (("turn", 6), [("salvador", "She's floating. Joss, look at her. The Marisol's floating!"), ("joss", "Is it always this loud?"), ("salvador", "Always!")]),
    (("foes down", 3), [("hester", "Daniel's boat's come up. I can see it. It's the right way up.")]),
)
THAW_WON = (
    ("hester", "That's all of them. Forty families. Count them again."),
    ("corwin", "I've counted them three times. They're all here."),
    ("hester", "Then I'm going out there. He's been waiting eight years. I'd like to bring him in myself."),
    ("salvador", "I'll row you, señora."),
    ("joss", "Is somebody shouting?"),
    ("corwin", "There's nobody out there. There's only the old fleet."),
    ("hester", "Be quiet. All of you, be quiet."),
    ("daniel", "Hester! I'm coming! I'm coming, I heard you the first time! Is it still hot?"),
    ("hester", "What did he say?"),
    ("daniel", "My tea! You said that it was ready!"),
    ("freja", "Oh my God. Look at the boats. Joss, look at the boats."),
    ("corwin", "They're standing up. There's sixty boats out there, and they're all standing up."),
    ("daniel", "Why's everybody crying? Hester, love, what's happened to your hair?"),
    ("hester", "Daniel. What day is it?"),
    ("daniel", "It's Thursday."),
    ("hester", "It's gone cold, love. I'll put some more on."),
    ("joss", "It's blue. And now it's green. He said it would do that."),
    ("maren", "That's the first thing that's ever come back. Everything else I've drawn has gone. It means it isn't slowing down, Joss. It means that it's nearly here."),
    ("corwin", "There's a light on in the old tower. Nobody's been up there since before. Somebody's gone in."),
)

# ---- the Last Record
RECORD_TALK = [
    ("joss", "There's a lamp lit. And one chair, and one book."),
    ("maren", "He's kept it dusted."),
    ("bastian", "I asked you not to be standing here."),
    ("joss", "I know. I'm sorry."),
    ("jory", "Hello, Joss."),
    ("joss", "Hello. Did you take the blanket?"),
    ("jory", "I've got it on."),
    ("bastian", "You saw the sea this morning. It's started, and that book says how it ends. If there's a way to hold it, I'll hold it. I don't care what it costs, and I don't much care who I have to ask."),
    ("freja", "And if it says that there isn't one?"),
    ("bastian", "Then I'd like to be the one who knows, so that nobody else has to. I've had practice."),
    ("tarek", "That's what he thinks, too. The man who wrote the lists. He's sure that he's the only one who can carry it."),
    ("bastian", "Then I've got more in common with him than I'd like. Pick up your shield, Tarek. Let's get it done."),
]
RECORD_MOMENTS = (
    (("turn", 3), [("jory", "I said that I wouldn't shoot first!"), ("joss", "You didn't! It's all right!")]),
    (("turn", 5), [("maren", "The lamp's still burning. Who lit it? It wasn't him."), ("tarek", "Ask me in a minute!")]),
    (("hurt", "bastian", .5), [("freja", "Bastian, you were holding her hand as well, weren't you? The girl in the doorway."), ("bastian", "She was my daughter.")]),
)
RECORD_WON = (
    ("bastian", "I'm done. I can't lift it any more. Jory, go home, son."),
    ("jory", "I'm sorry, Joss."),
    ("joss", "Go and see your family. I mean it. I'd have done the same."),
)

# ---- him
GOODBYE = [
    ("redactor", "Good evening. Please don't get up. You're all very tired."),
    ("tarek", "Get behind me. All of you."),
    ("redactor", "There's no need. Not in here. I promised them that I'd never cross out a name inside these walls, and I've kept it for eight years."),
    ("joss", "You killed Hugo. And Wyatt, and Oliver. They hadn't even done anything."),
    ("redactor", "They were about to. They'd have put a wire up on a hill, and listened, and heard it going. And they were so very good at telling people things."),
    ("maren", "You worked here. That's your chair."),
    ("redactor", "I was the clerk. When it happened, we were the only people in the world who understood it, and we wrote it down. We were proud of it. Four thousand people read it."),
    ("redactor", "It doesn't matter what it says. It matters what they did. Some of them packed to leave. Some of them locked their doors. Some of them decided that their neighbours weren't real. By the end of the month there were nine hundred, and nobody had raised a hand who wasn't a good man."),
    ("freja", "So you made them forget."),
    ("redactor", "They asked me to. I washed the books, and cut the faces off the kings that they'd been killing each other for. Then I crossed out the first name. It was mine."),
    ("joss", "You could have just told us to stop."),
    ("redactor", "I sent a very kind man to do that. He loves you, and you didn't stop."),
    ("redactor", "I don't ask people, as a rule. But you carried Hester's boats in today, with your own hands. So I'm asking. It's written in our old letters. You can't read it, and there are perhaps six people left who can. What are you going to do with it?"),
]
# he's read everything you've done, and he says it back to you
HEARD = {
    "truth": [("redactor", "You told a whole valley that the weather was made up. Eleven people left their homes that week. I don't suppose that anybody mentioned it."), ("joss", "No. Nobody did.")],
    "secret": [("redactor", "You kept Walter's secret. I thought about that for a long time. You knew something true, and you looked at all those people, and you said nothing. That's all that I've ever done."), ("joss", "Don't. It isn't the same."), ("redactor", "Isn't it?")],
    "burn": [("redactor", "You burned two hundred letters, and never told anybody what was in them. I understood you, that day.")],
    "warn": [("redactor", "You wrote to two hundred people to say that they were on a list. Nine of them have slept in a bed since. I can show you the figures."), ("maren", "And how many of them are still alive?"), ("redactor", "All of them. So far.")],
    "villagers": [("redactor", "You left a schoolteacher in the dark with what he'd done, and took the others home. I'd have chosen the same. I wouldn't have slept.")],
    "wakeful": [("redactor", "You left thirty people in the place where they'd been tied up, because forty others were thirsty. That's arithmetic. I've been doing it for eight years. Does it feel the way you thought it would?"), ("joss", "I said that I'd go back for them."), ("redactor", "Yes. I used to say that.")],
    "whale back": [("redactor", "You went back into that sea for thirty people. I watched you do it. I'd already written them down as gone."), ("joss", "Then you'd better cross it out.")],
    "whale lost": [("redactor", "You told thirty people to shut the door and wait for you. I haven't written that one down. You'll remember it without me.")],
    "iron": [("bastian", "They gave me their iron. Every nail. Nobody asked them to."), ("redactor", "I know. I thought that it was the strangest thing I'd read all year.")],
    "nameless": [("redactor", "You left your names in Corwin's bowl. I took them out again. I thought that you might want them back.")],
    "tombs dig": [("redactor", "You dug up the kings. I spent a winter burying what they'd done.")],
    "hand": [("redactor", "You gave Lucan to the city. He was hungry when I found him. I hope that they're feeding him."), ("freja", "They are. I checked.")],
    "bring": [("lucan", "Did you know about Tollen?"), ("redactor", "Yes."), ("lucan", "You let me talk about going back there."), ("redactor", "You were happy when you talked about it.")],
}
# and the one who isn't here
OUTSIDE = {
    "let go": [("isla", "There's somebody down by the wall. Big lad. He's sweeping round that stone."), ("joss", "I know. I saw him from the window."), ("freja", "Do you want to go down?"), ("joss", "I said that if I started, I wouldn't be able to leave. That hasn't changed. Leave him some of the bread.")],
    "after": [("isla", "He was under the window the whole time. Six of Bastian's men came up the back stairs, and he sat on them until it was finished."), ("tarek", "He sat on them?"), ("isla", "He said sorry to every one of them."), ("joss", "Where is he now?"), ("isla", "Walking. I could still catch him up, if you want me to."), ("joss", "No. Let him walk.")],
    "ask": [("pasang", "You left the last knot too loose. On the rope, by the steps. Somebody could have fallen."), ("joss", "Pasang."), ("pasang", "I can't stay. He doesn't know that I'm here. I think that he does know, and he's pretending, and that's worse."), ("freja", "You're so thin."), ("joss", "Is it yet?"), ("pasang", "Not yet. But it's nearly. Tie it properly next time. Twice round, and then under.")],
}
CHOICES = (("Take it with you", "take"), ("Hide it again", "hide"), ("Give it to the city", "give"))
THEN = {
    "take": [
        ("joss", "We're taking it with us."),
        ("redactor", "To whom?"),
        ("joss", "I don't know yet. Somebody who can do something about it. You've had it in a room for eight years, and things are still going missing."),
        ("bastian", "There are people who live up there. Above the cloud. I've heard sailors say it. If anybody knows how to hold a thing up, it'd be them."),
        ("redactor", "Then your names go in the book tonight. All of them. I'm truly sorry. I did like you."),
        ("joss", "You'd better get a move on, then. We've got a ship."),
        ("bastian", "I'd like to come with you. I've got no right to ask it."),
        ("tarek", "Can you still carry a shield?"),
        ("bastian", "Give me till the morning."),
    ],
    "hide": [
        ("joss", "We'll hide it. Somewhere that isn't here. Too many people know about this room now."),
        ("maren", "Joss! They've got a right to know!"),
        ("joss", "I know they have. I saw what was inside that whale, Maren. He was a headmaster. I don't know what people would do."),
        ("redactor", "Thank you. I didn't think that anybody would ever say that to me."),
        ("joss", "It isn't for you. And I want something for it. Stop. No more lists."),
        ("redactor", "I can't promise you that. I can promise you a month. And I'll take your names out. All of you, and the girl with the maps."),
        ("lucan", "You told me that you'd sent them a cart."),
        ("redactor", "Lucan. I did send it. There was nobody there to meet it. I should have told you. I didn't know how."),
        ("lucan", "I'm going with them. I think that somebody should see what it's like when people do know things."),
    ],
    "give": [
        ("joss", "It's theirs. It isn't yours, and it isn't ours. They wrote it."),
        ("redactor", "You'll have nine hundred deaths on you by the spring."),
        ("joss", "Maybe. But they get to choose. You never let anybody choose."),
        ("ilse", "We heard. We've been on the stairs for some time. The whole street's out there."),
        ("redactor", "Ilse. Please. You don't remember what you did."),
        ("ilse", "No. And I've been frightened of myself for eight years. I think that I'd rather know. Shut the door behind you, would you, Joss? This is ours."),
        ("freja", "They're reading it out. I can hear her voice, but I can't hear the words."),
        ("tarek", "Somebody's crying."),
        ("joss", "Somebody's laughing, as well. I don't know which is worse."),
        ("hester", "They're staying in there together. That's something. Last time, they all went home and bolted the doors."),
        ("hester", "I'll stop here with them for a bit. Daniel says to. He says that I've been looking at him like he's going to melt, and he can't eat."),
    ],
}
# a week later. He doesn't come for them. He tells everybody that they did it
BLAMED = {
    "take": [("sophia", "It was nailed to the door of the inn. There's one on every door in the street."), ("tarek", "'Wanted. For the theft of the kingdom's last record, and for the breaking of the sea.'")],
    "hide": [("sophia", "It was nailed to the door of the inn. There's one on every door in the street."), ("tarek", "'Wanted. For burning the kingdom's last record, and for the breaking of the sea.'"), ("maren", "Burning it! We didn't burn it!"), ("joss", "We can't say that, can we? They'd ask us where it is.")],
    "give": [("sophia", "It was nailed to the door of the inn. There's one on every door in the street."), ("tarek", "'Wanted. For spreading a false record, to frighten honest people, and for the breaking of the sea.'"), ("maren", "It isn't false! Ilse read it out herself!"), ("sophia", "Two hundred of them left the next morning, to tell their cousins. Nobody believes a word that they say. They only remember who started it.")],
}
LAST = [
    ("joss", "Those are our faces. That's a good likeness of Freja."),
    ("freja", "Eleven people drowned at Saltstair, when the water came in. It says that we did that."),
    ("salvador", "We got forty families off that stone!"),
    ("freja", "They don't know that. They know that we went out there, and then it broke."),
    ("isla", "It's on that thick white paper. It's his ink. He could have killed us, and he's done this."),
    ("joss", "He said that we were good at telling people things. So he's made sure that nobody will ever listen to us again."),
    ("tarek", "There are men on the coast road. Forty, and more behind. They've got Lowbridge badges on."),
    ("joss", "From home?"),
    ("tarek", "I saw Abel."),
    ("salvador", "Wait. Joss! All of you, look up! Look at that!"),
    ("freja", "It's coming down out of the cloud. It hasn't got any water under it."),
    ("maren", "They're throwing a rope. Two! They can take two! They're saying that it's food or people, and they can't lift both!"),
    ("salvador", "I've been at sea for thirty-four years, and I've never wanted anything so much. But I've got nineteen cadets."),
    ("joss", "I'll look after them. Go. Take Maren, and take her maps. Somebody up there has to see them."),
    ("sophia", "I'll go back to Walter. He'll be reading those posters out soon, if nobody stops him. I'd like to be in the room."),
    ("isla", "I'll lead that lot on the road a dance. I'll give you two days. Maybe three."),
    ("tarek", "We shouldn't split up."),
    ("joss", "They're looking for all of us together. Nobody looks twice at one person with a bag."),
    ("freja", "I don't like this. I count you at night. How am I supposed to count you?"),
    ("joss", "We'll meet up. When it's gone quiet."),
    ("tarek", "Where?"),
    ("joss", "Nell's. On a Friday."),
    ("freja", "Which Friday?"),
    ("joss", "I don't know. I'll be there on all of them."),
]
TO_COME = "Nobody says which Friday."

ASKS, FIRES, ARRIVE = highroad.ASKS, highroad.FIRES, highroad.ARRIVE
ROAD = ("under", "saltstair", "quay", ("toll", "beacon", "knots"), "whale", "deck", "steps3", "whitecity", "library", "tombs", "thaw", "record")
WORDS = {"under": "Go under the ice, by Henrik's map", "saltstair": "Find a way across at Saltstair", "quay": "Go down to the Stone Quay", "toll": "Sail out along the channel", "beacon": "Sail towards the light",
         "knots": "Follow the line of knots", "whale": "Sail on to the stone whale", "deck": "See what the other ship wants", "steps3": "Land at the White Steps", "whitecity": "Go up to the White City",
         "library": "Go to the Blank Library", "tombs": "Find out who's digging in the tombs", "thaw": "Go down to the water", "record": "Go up to the lit room in the old tower"}


def across(st):
    """Who gets you over the sea, which depends on how you left Pasang."""
    return "beacon" if "chose after" in st.talked else "knots" if "chose ask" in st.talked else "toll"


def road(st):
    return [p if isinstance(p, str) else across(st) for p in ROAD]


def opens(st):
    way = road(st)
    started = "chapter 3" in st.talked
    chain = {p: started and (i == 0 or way[i - 1] in st.done) for i, p in enumerate(way)}
    return chain | {"coral": "chose villagers" in st.talked, "wrecks": "chose wakeful" in st.talked}


def goals(st):
    return [(p, WORDS[p]) for p in road(st)] if "chapter 3" in st.talked else []


def due(st):
    return "bridge" in st.done and "chapter 3" not in st.talked and any(f"chose {k}" in st.talked for k in low.chapter2.THEN)


def begin(st):
    """Saoirse goes home to tell her kids the truth about not knowing."""
    st.talked.add("chapter 3")
    return st.leave("saoirse")


def outcome(st, key):
    st.talked.add(f"chose {key}")
    return ["You can sail to a new town." if key in ("villagers", "wakeful") else "There's somewhere new to find near the library."]


def goodbye(st):
    """He goes through what you've done, just before he asks."""
    gone = {"villagers", "wakeful"} if {"chose whale back", "chose whale lost"} & st.talked else set()          # what you did in the end matters more
    did = [lines for key, lines in HEARD.items() if f"chose {key}" in st.talked and key not in gone]
    return GOODBYE[:-1] + [x for lines in did for x in lines] + GOODBYE[-1:]


def choices(st):
    return CHOICES


def decide(st, key):
    """Each way, somebody different comes along."""
    st.talked.add(f"chose {key}")
    return st.comes({"take": "bastian", "hide": "lucan", "give": "hester"}[key])


def after(st, key):
    left = next((k for k in OUTSIDE if f"chose {k}" in st.talked), "let go")
    return THEN[key] + OUTSIDE[left] + [*BLAMED[key]] + LAST


ASKS.update({
    "whale": ("Who goes on the ship?", (("Take the villagers home", "villagers"), ("Take Colin's people to their families", "wakeful")), WHALE_THEN),
    "library": ("What do you do about Lucan?", (("Hand him over to the city", "hand"), ("Bring him with you", "bring")), LIBRARY_THEN),
})
STONE_FIRE = [
    ("freja", "You were gone a long time. Did you find it?"),
    ("joss", "It's round the back, by the wall. It's just a white stone. He's spelled Oliver with two Ls, and then he's gone back and fixed it."),
    ("tarek", "What did you say to them?"),
    ("joss", "I told them about the sea. That it came back. Wyatt would have had his shoes off before it got to the steps. Hugo would have shouted at it. Oliver would have been writing it all down, and missing it."),
    ("freja", "How long did you know them, in the end?"),
    ("joss", "An evening. I drew them a map in beer. I've thought about it every day, and it was an evening."),
    ("joss", "I only told them about the mast so that they'd go. I wanted all of you to go home. And then he drew a duck, and I said yes to a drink. I'd never said yes to one of you before."),
    ("freja", "You didn't send them up there to die, Joss."),
    ("joss", "No. I just sent them."),
    ("tarek", "I had a neighbour in Cairo, Mr Nabil. I fixed his tap. Twenty minutes. He gave me an orange. I've thought about that orange for eight years, and I couldn't tell you why."),
    ("joss", "If it goes back how it was. If you two wake up over there, and I'm here. Will you remember this, do you think?"),
    ("freja", "I don't know."),
    ("joss", "You could say yes."),
    ("freja", "I could. Would you believe me?"),
    ("joss", "No. Sit next to me anyway."),
]
FIRES.update(thaw=STONE_FIRE, quay=SHIP_FIRE, deck=DECK_FIRE, tombs=JORY_FIRE)
chapter1.STAY.update(under="jory", quay="salvador", library="maren")
low.AFTER.update(tombs=lambda st: st.leave("jory"), beacon=lambda st: st.comes("isla"))


def _along(b, story):
    """Whoever you trusted at the library comes down to the tombs with you."""
    squad = b.side("squad")
    near, level = squad[0].pos, round(sum(u.level for u in squad) / len(squad))
    at = min((p for p in b._paths(squad[0], 999, through_units=True)[0] if not b.at(p) and b.tile(p).kind != "water"), key=lambda p: (abs(p[0] - near[0]) + abs(p[1] - near[1]), p))
    for u in b.side("foe"):
        u.hp = u.max_hp = round(u.max_hp * 1.18)
    b.units.append(chapter1.guest("lucan")(level, at) if "chose bring" in story.talked else side.guest("Corwin")(level, at))


low.CHANGES.update(tombs=_along, quay=highroad._fewer("truth"), library=highroad._fewer("warn"), deck=highroad._fewer("burn"), steps3=highroad._fewer("secret"))
side.PEOPLE["Corwin"] = (side.somebody("Corwin", "m", "Oathbearer"), "Oathbearer")
LOOKS_LIKE["corwin"] = ("folk_m", "Oathbearer")
side.TOUGH["Corwin"] = 1.8

Place = low.Place
SEA = (("Scorpion", 1), ("Snapper", 1), ("Gargoyle", 1), ("Drake", 6), ("Wraith", 8), ("Young Gold Dragon", 12))
SHORE = (("Hawk", 1), ("Ram", 1), ("Snapper", 1), ("Scorpion", 5), ("Drake", 8))
CITY = (("Gargoyle", 1), ("Skeleton", 1), ("Wraith", 5), ("Hawk", 1), ("Young Royal Dragon", 14))


def _place(id, name, pos, text, goal, seed, gang, talk, won, moments, who, job, hp, look="sea", stage=None, weather=None, reward=(0, ()), wild=SEA, **more):
    low.PLACES[id] = Place(id, name, pos, text, look=look, foes=low.GANG, wild=wild, weather=weather, reward=reward, region="sea",
                           fight=chapter_fight(id, name, goal, seed, gang, talk, won, moments, who, job, hp, look=stage or look, weather=weather, **more))


def _town(id, name, pos, text):
    low.PLACES[id] = Place(id, name, pos, text, "town", region="sea", look="shore")


_town("saltstair", "Saltstair", (226, 362), "A harbour with no tide. The boats hang over dry stone.")
_town("coral", "Coralhome", (520, 540), "Thirty people and a well, inside a reef.")
_town("wrecks", "The Wreck Market", (520, 540), "Six dead ships, roped together. People live in them.")
_town("whitecity", "The White City", (986, 262), "Nine theatres, a thousand doors, and nobody knows who built it.")
low.GOODS.update(coral=("spear_c", "staff_c", "light_c", "pearl"), wrecks=("rifle_w", "axe_w", "heavy_w", "watch"))

low.PLACES["under"] = Place("under", "Under the Ice", (128, 236), "An old ferry tunnel. It's warmer than it should be.", look="cave", foes=low.GANG2, wild=(("Spider", 1), ("Scorpion", 1), ("Snapper", 1), ("Wraith", 6), ("Drake", 8)), region="sea", reward=(320, ("boots",)),
                            fight=side.quest_fight("under", "Under the Ice", "Keep Jory alive", 4, ("Spider", "Snapper", "Spider", "Scorpion", "Snapper", "Scorpion"), UNDER_TALK, UNDER_WON, "Jory", None, UNDER_MOMENTS, "cave"))
_place("quay", "The Stone Quay", (360, 402), "A ship on runners, and a man with a torch.", "Defeat Edric", 3, ("Knight", "thrower", "axeman", "fire", "guard", "healer"), QUAY_TALK, QUAY_WON, QUAY_MOMENTS, "edric", "Warden", 1.5, "shore", reward=(360, ("bow3",)), wild=SHORE, along="salvador")
_place("toll", "The Saltstair Fleet", (476, 276), "There's a rope across the channel, and somebody standing behind it.", "Defeat Hester", 5, ("Tidecaller", "spearman", "healer", "crossbow", "guard", "lizard"), TOLL_TALK, TOLL_WON, TOLL_MOMENTS, "hester", "Ferrywoman", 1.5, reward=(360, ("staff3",)))
_place("beacon", "The False Light", (476, 276), "Two lights, a long way apart. Only one of them's honest.", "Defeat Neil", 6, ("Engineer", "crossbow", "axeman", "thrower", "healer", "guard"), BEACON_TALK, BEACON_WON, BEACON_MOMENTS, "neil", "Juggernaut", 1.5, weather=FOG, reward=(360, ("rifle3",)), along="isla")
_place("knots", "The Line of Knots", (476, 276), "Somebody's tied a rope from rock to rock, all the way out.", "Defeat Lucan", 7, ("Assassin", "axeman", "hexer", "guard", "healer", "thrower"), KNOTS_TALK, KNOTS_WON, KNOTS_MOMENTS, "lucan", "Collector", 1.35, weather=WIND, reward=(360, ("dagger3",)))
_place("whale", "Inside the Whale", (624, 448), "It swam here once. Now it's got a front door.", "Defeat Colin", 5, ("Oracle", "guard", "axeman", "crossbow", "healer", "spearman"), WHALE_TALK, WHALE_WON, WHALE_MOMENTS, "colin", "Oracle", 1.25, "whale", reward=(380, ("robe3",)), second=("kieran", "Assassin", .8))
_place("deck", "Two Decks", (720, 352), "A ship with no flag, and boards going out.", "Defeat Bastian", 2, ("Oathbearer", "Skylancer", "crossbow", "healer", "Ranger", "thrower"), DECK_TALK, DECK_WON, DECK_MOMENTS, "bastian", "Marshal", 2.0, stage="deck", reward=(400, ("heavy3",)))
_place("steps3", "The White Steps", (858, 346), "Ninety steps, and a king with no face on every tenth one.", "Defeat Corwin", 9, ("Legionnaire", "spearman", "frost", "guard", "healer", "Ranger"), STEPS_TALK, STEPS_WON, STEPS_MOMENTS, "corwin", "Legionnaire", 1.5, "city", reward=(400, ("light3",)), wild=CITY)
_place("library", "The Blank Library", (1106, 226), "A million books, and not a word in any of them.", "Defeat Lucan", 4, ("Assassin", "axeman", "hexer", "thrower", "guard", "healer"), LIBRARY_TALK, LIBRARY_WON, LIBRARY_MOMENTS, "lucan", "Collector", 1.45, "library", reward=(420, ("tome3",)), wild=CITY, along="maren")
_place("tombs", "The Nameless Tombs", (1172, 336), "Every king they ever had. Nobody knows which is which.", "Defeat Edric", 6, ("Knight", "Juggernaut", "Mage", "crossbow", "guard", "Cleric"), TOMBS_TALK, TOMBS_WON, TOMBS_MOMENTS, "edric", "Warden", 2.2, "tombs", reward=(440, ("greatsword3",)), wild=CITY)


def _deep(u):
    u.id, u.name, u.art, u.size = "boss", "The Thing Under the Stone", "seaserpent", 1.5
    u.hp = u.max_hp = round(u.hp * 1.9)


low.PLACES["thaw"] = Place("thaw", "The Day It Moved", (936, 430), "Yesterday you could walk on it.", look="thaw", foes=low.GANG, wild=(("Snapper", 1), ("Bog Drake", 1), ("Wraith", 5), ("Young Gold Dragon", 12)), region="sea", reward=(460, ("spear3",)),
                           fight=side.quest_fight("thaw", "The Day It Moved", "Keep Hester alive", 5, ("Bog Drake", "Snapper", "Snapper", "Bog Drake", "Snapper", "Bog Drake"), THAW_TALK, THAW_WON, "Hester", _deep, THAW_MOMENTS, "thaw", FOG))
_place("record", "The Last Record", (1016, 124), "Somebody's left a lamp on.", "Defeat Bastian", 3, ("Oathbearer", "guard", "Ranger", "healer", "spearman", "axeman"), RECORD_TALK, RECORD_WON, RECORD_MOMENTS, "bastian", "Marshal", 1.3, "library", reward=(600, ("crown",)), wild=CITY, second=("jory", "Huntsman", 1.0))

low.AFLOAT |= {"quay", "toll", "beacon", "knots", "whale", "coral", "wrecks", "deck", "steps3"}
low.LANDMARK.update(under=("skull",), quay=("ship",), toll=("ship",), beacon=("towerdown",), knots=("stones",), whale=("skull",), steps3=("statue",), library=("statue",), tombs=("stones",), thaw=("crane",), record=("statue",))
low.ROADS.update({
    ("bridge", "under"): (), ("under", "saltstair"): ((150, 310),), ("saltstair", "quay"): ((290, 404),),
    **{("quay", p): ((430, 350),) for p in ("toll", "beacon", "knots")}, **{(p, "whale"): ((560, 330), (590, 390)) for p in ("toll", "beacon", "knots")},
    ("whale", "coral"): ((590, 510),), ("whale", "wrecks"): ((590, 510),), ("whale", "deck"): ((690, 420),), ("deck", "steps3"): ((790, 330),), ("steps3", "whitecity"): ((920, 290),),
    ("whitecity", "library"): ((1046, 258),), ("library", "tombs"): ((1160, 270),), ("steps3", "thaw"): ((880, 400),), ("whitecity", "record"): ((1000, 190),),
})
ARRIVE.update(saltstair=SALTSTAIR, whitecity=WHITECITY)
