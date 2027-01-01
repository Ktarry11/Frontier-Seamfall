"""Chapter 2: Black Ink. Over the Ice Steps, and as far as the High Bridge.

What you decided about Walter sends you one of two ways in the middle. Somebody who loves you changes sides at the end,
and he isn't wrong about everything. Most people who leave just leave, and most of them come back."""
from . import highroad
from . import lowbridge as low
from .chapter1 import chapter_fight
from .rules import FOG, WIND
from .scenario import LOOKS_LIKE

LOOKS_LIKE["papermaker"] = ("papermaker", "")
LOOKS_LIKE["arthur"] = ("folk_m", "Cleric")

START = [
    ("joss", "It's all our names. He's got every one of them right. And he said please."),
    ("sophia", "Somebody puts these on your desk, Walter. At night, while you're asleep."),
    ("walter", "I never heard a thing. I thought that I'd lock the door, and then I thought, what good would that do?"),
    ("sophia", "Then I'll stay here, and I won't sleep at all. I'd like to see who it is."),
    ("tarek", "On your own?"),
    ("sophia", "I've got Walter. And I've got a loud voice. If he comes, half the ridge will know."),
    ("pasang", "It's a cold house at night. Take my blanket."),
    ("sophia", "You'll need it."),
    ("pasang", "I've been cold before. Take it."),
    ("saoirse", "I'll go along with the rest of you, so. One of my young ones came home last month and told me a man in the woods had asked her how to spell her name. She's nine. I'd like a word with him."),
    ("freja", "What about your knee?"),
    ("saoirse", "It'll hold."),
    ("joss", "This is good paper. It's thick. Nobody in Lowbridge has paper like this."),
    ("walter", "There's a mill, over the Ice Steps. It's the only place that makes it."),
    ("pasang", "I know the way. It's a long one. We could still go home."),
    ("joss", "Do you want to?"),
    ("pasang", "No. I only wanted to ask once."),
]

# ---- the Ice Steps
STEPS_TALK = [
    ("isla", "That's far enough. I've a bolt pointed at the tall one."),
    ("tarek", "Which tall one?"),
    ("isla", "Whichever one walks first."),
    ("joss", "We're only going to the paper mill."),
    ("isla", "I know who you are. Tarek, Freja and Joss. There was a page nailed to my door this morning."),
    ("isla", "There are eight people asleep in that hut behind me. When he writes a name, he comes to collect it, and he doesn't mind who's standing next to it."),
    ("freja", "We'd never put them in danger."),
    ("isla", "You're doing it now. You're doing it by standing there."),
    ("pasang", "She's right."),
    ("joss", "Pasang!"),
    ("pasang", "She is. We could go round."),
    ("tarek", "Round is nine days. We've got food for three."),
    ("isla", "Then I'm sorry. I don't miss, and I'd rather not prove it today."),
]
STEPS_MOMENTS = (
    (("turn", 4), [("isla", "I'm not aiming to kill you! Don't make me change my mind!"), ("tarek", "We're not your enemy!"), ("isla", "You're his! That's the trouble!")]),
    (("hurt", "isla", .5), [("freja", "We buried three people after that hill! We know what he does!"), ("isla", "Aye. Then you know why I'm up here, and not down there helping you.")]),
)
STEPS_WON = (
    ("isla", "Well. That's me told."),
    ("tarek", "You were aiming at our legs."),
    ("isla", "You noticed that?"),
    ("tarek", "I noticed I could still walk."),
    ("tom", "Is it over? Is that Pasang? Pasang!"),
    ("pasang", "Tom. Put your hat on."),
    ("tom", "I thought you'd be cross with me."),
    ("pasang", "I'm very cross. Come here."),
    ("joss", "He's crying."),
    ("freja", "So are you."),
    ("pasang", "That's eleven. That's everybody."),
    ("isla", "You can sleep here tonight, if you're quiet. I'll be on the roof. I'm always on the roof."),
)
FIRE = [
    ("pasang", "It's day four."),
    ("freja", "Is it?"),
    ("pasang", "On day four, people show you who they are. Usually I tell them about it."),
    ("joss", "Go on, then."),
    ("pasang", "Tarek doesn't eat until he's seen that everybody else has. Freja counts us when she thinks we're asleep. And Joss keeps looking back down the road, in case somebody's catching up."),
    ("joss", "They might be."),
    ("pasang", "Yes."),
    ("tarek", "And what about you?"),
    ("pasang", "Me? I'm the one who knows the way down."),
    ("freja", "Did you ever lose anybody?"),
    ("pasang", "Two. Since then, I've only cared about one thing. I count them going up, and I count them coming down. They can hate me on the way. I don't mind, if the number's the same."),
    ("joss", "We found Tom, though."),
    ("pasang", "Yes. It's a good night. Drink your tea."),
]

# ---- if you told people the truth: the Paper Mill
PAPER_TALK = [
    ("fiona", "Stop there. Hands where I can see them. You as well, with the shield."),
    ("joss", "We only want to ask somebody about some paper."),
    ("fiona", "Aye, I'm sure you do. I've been here six weeks, asking about the same paper. One man buys it. Two hundred sheets a month. And somebody else carries it over the pass for him."),
    ("fiona", "I was a fraud investigator, on Earth. Nine years. I find the one line that doesn't add up, and then everybody hates me until they check."),
    ("fiona", "I heard what you did about the weatherman. You told people the truth, and it cost you. So I'll tell you one back. The letters stopped. The same day that you lot set off from that ridge."),
    ("tarek", "What does that mean?"),
    ("fiona", "It means it's one of you."),
    ("freja", "That's ridiculous."),
    ("fiona", "It usually is."),
    ("saoirse", "Are you looking at me?"),
    ("fiona", "You came from the ridge, didn't you?"),
    ("saoirse", "One of my own girls is on his list! You think I'd carry it for him?"),
    ("fiona", "I'm having all your bags. You can have them back when I've read them."),
    ("freja", "There's medicine in mine. People need it. No."),
    ("fiona", "Then we'll do it the long way."),
]
PAPER_MOMENTS = (
    (("turn", 4), [("fiona", "Just empty your bags! If I'm wrong, I'll say so!"), ("joss", "And if you're right?"), ("fiona", "Then I've just saved your life!")]),
    (("hurt", "fiona", .5), [("fiona", "I've been right eleven times in my life, and nobody's once said thank you."), ("freja", "I'm sorry. That sounds lonely."), ("fiona", "Aye. Well. It is.")]),
)
PAPER_WON = (
    ("fiona", "All right. All right! Read it yourselves, then."),
    ("joss", "It's just names. There are hundreds of them."),
    ("fiona", "Look at the ones that are crossed out. Some of them have a thick line. I can't find any of those people. Not one."),
    ("fiona", "And some have a thin line, in somebody else's pen. I've found nine of those. They're all alive. They all turned round and went home."),
    ("tarek", "So somebody's been getting people off the list."),
    ("joss", "Hugo. Wyatt. Oliver. They've got both. A thin line, and then a thick one over the top."),
    ("freja", "What does that mean?"),
    ("fiona", "It means that somebody tried, love. And they were late."),
    ("saoirse", "So it wasn't me."),
    ("fiona", "I never said it was you. I said to check. Nobody ever checks."),
    ("joss", "We don't need to. We know each other."),
    ("fiona", "Aye. Everybody says that, as well. He lives over the High Bridge, your man. Mind how you go."),
)

# ---- if you kept Walter's secret: the tents
TENTS_TALK = [
    ("graham", "Evening. You look worn out, all of you. I'd ask you to sit down, but I can't let you come any closer."),
    ("joss", "We only need to get to the mill."),
    ("graham", "I know. The road goes straight through my tents, and that's the trouble."),
    ("graham", "I was a hospice nurse, on Earth. Nineteen years, mostly nights. I've got an old lad in there called Arthur. He's got about a week, and he's not frightened. Do you know why he's not frightened?"),
    ("freja", "He listens to the weather."),
    ("graham", "Every morning. He's going home, he says. It'll be nice when he gets there."),
    ("graham", "You lot have been up to that house. I can see it on your faces. And if I can see it, so can he."),
    ("joss", "We haven't told anybody."),
    ("graham", "No. And it's eating you alive, love. I've spent nineteen years looking at people who are trying not to tell somebody something. You're terrible at it."),
    ("pasang", "I'll wait back here."),
    ("tarek", "Is there another way round?"),
    ("graham", "There's another week. That's all I'm asking for."),
    ("freja", "We can't wait a week. I'm so sorry."),
    ("graham", "No, I know. Nobody ever can. Come on, then. Keep your voices down."),
]
TENTS_MOMENTS = (
    (("turn", 4), [("graham", "Keep it down, please! He's only just got off to sleep!"), ("tarek", "Then let us past!"), ("graham", "You know I can't.")]),
    (("hurt", "graham", .5), [("arthur", "Graham? Is that thunder?"), ("graham", "Yes, Arthur! It's only thunder!"), ("arthur", "He never said thunder."), ("joss", "He said some cloud, later on!"), ("arthur", "Oh! That's all right, then.")]),
)
TENTS_WON = (
    ("graham", "Go on, then. One at a time. And smile, for heaven's sake."),
    ("arthur", "Hello. Are you lot going to Halifax?"),
    ("joss", "We're trying to."),
    ("arthur", "I nearly went on further, you know. I had my name on a list. Then a big fella sat up with me, all one night, and asked me to stop here instead. He had a book, and he drew a line in it, very thin. He cried. I didn't like to ask."),
    ("freja", "Who was he?"),
    ("arthur", "I never got his name. He kept on saying sorry. I told him, you've nothing to be sorry for, lad."),
    ("tarek", "So somebody's been getting people off the list."),
    ("arthur", "What's it doing in Halifax?"),
    ("joss", "It's sunny until four. Then a little cloud."),
    ("arthur", "Lovely."),
    ("graham", "Thank you for that. The man you're after lives over the High Bridge. And your friend's still standing out there in the snow. Somebody should take him some tea."),
)

# ---- the High Bridge
BRIDGE_TALK = [
    ("henrik", "Please don't step on that. I haven't finished the calculation."),
    ("tarek", "Is it safe?"),
    ("henrik", "For three people, walking slowly, yes. For six, I don't know. I don't like 'I don't know'."),
    ("henrik", "I was a structural engineer, in Copenhagen. I said no to architects for twenty-one years. Forty people live on my side. If that bridge comes down, they've no way out until spring. So I'm saying no to you as well."),
    ("freja", "How long until you're sure?"),
    ("henrik", "Nine days."),
    ("joss", "We haven't got nine days."),
    ("henrik", "Everybody says that. It's usually how bridges fall down."),
    ("pasang", "Joss. Let's turn round. Please."),
    ("joss", "We're nearly there!"),
    ("pasang", "Yes. I know."),
]
TURNING = [
    ("sophia", "Joss! Joss, stop! Stop!"),
    ("joss", "Sophia? What are you doing here?"),
    ("sophia", "Nobody came! I sat at that desk every single night, and nobody came! There hasn't been one letter since he started walking with you!"),
    ("freja", "Since who did?"),
    ("sophia", "Look at his sleeve."),
    ("pasang", "It's ink. It doesn't wash out. I've tried."),
    ("tarek", "Pasang."),
    ("pasang", "He writes the names, and I carry them. If I can make somebody turn round, he lets me cross them out. That's all it is."),
    ("pasang", "Mina. Tom. Nine more. They're alive, and they're a bit angry with me. That's fine."),
    ("joss", "Hugo. Wyatt. Oliver."),
    ("pasang", "I put them on Walter's desk, so that they'd hear it and go home. I was one day late."),
    ("joss", "You gave me a hat."),
    ("pasang", "It was cold."),
    ("pasang", "If you cross that bridge, you'll die on the other side. I've seen it. So I'm going to carry you down, all of you, even if I have to knock you over first. I did say please."),
    ("henrik", "I don't know who any of you are. But he's right. Nobody crosses my bridge."),
]
BRIDGE_MOMENTS = (
    (("turn", 3), [("henrik", "You're standing on the weakest part!"), ("tarek", "Then let us across!"), ("henrik", "If it goes, forty people starve! Do you understand that?")]),
    (("turned", .5), [("pasang", "You've got better. Your breathing's good."), ("joss", "Shut up! Shut up, Pasang!"), ("pasang", "Yes. Good. Stay angry. It keeps you warm.")]),
)
BRIDGE_WON = (
    ("freja", "He's getting up. Pasang, stay down! You're hurt!"),
    ("henrik", "He's on the bridge. Why is he on the bridge? Get him off it!"),
    ("joss", "Pasang! Come back!"),
    ("pasang", "It's a good bridge, Mr Dahl. I'm sorry about it."),
    ("henrik", "He's cut the main rope. I marked it in chalk, so that nobody would touch it."),
    ("joss", "Did he fall?"),
    ("sophia", "No. He's on the other side. He's just standing there."),
)
AFTERWARDS = [
    ("tarek", "He's left his pack here. It's everything we gave him. He's folded it."),
    ("joss", "'He burned the porridge.' There was only us there. He was sitting right next to me, and he laughed."),
    ("sophia", "I heard it. Weeks ago. Every time he said sorry, it was a bit too big for what he'd done. I thought he was shy."),
    ("joss", "I told Nell he was coming for Sunday lunch."),
]
# whoever was closest to him
CLOSEST = {
    "joss": [("joss", "He told me about his son. I don't know if any of it was true."), ("sophia", "All of it was. That's what makes it so awful.")],
    "freja": [("freja", "I've still got his gloves."), ("tarek", "Keep them."), ("freja", "I was going to throw them off the edge."), ("tarek", "I know. Keep them.")],
    "tarek": [("tarek", "I made him lamb last night."), ("freja", "Did he like it?"), ("tarek", "He had three plates."), ("freja", "Come here."), ("tarek", "I'm fine."), ("freja", "I know you are. Come here.")],
}
STILL = [
    ("isla", "I saw it all from up on the ridge. I had him in front of me the whole time, and I couldn't do it."),
    ("joss", "He's still there."),
    ("henrik", "He's waiting to see if you'll go home."),
]
CHOICES = (("Let him go", "let go"), ("Send Isla after him", "after"))
ASK = ("Ask him to come back", "ask")
THEN = {
    "let go": [
        ("joss", "Come on. We're going."),
        ("freja", "Aren't you going to say anything to him?"),
        ("joss", "No. If I start, I won't be able to leave."),
        ("tarek", "He's waving."),
        ("joss", "I know. I can see him."),
        ("isla", "I'll come along with you, if you'll have me. You're short of somebody who can see what's coming."),
    ],
    "after": [
        ("joss", "Isla. Can you follow him?"),
        ("isla", "I followed a stag for eleven days once. What do you want me to do when I find him?"),
        ("joss", "Nothing. Don't hurt him. I just want to know where he goes."),
        ("isla", "Aye. And if he's cold?"),
        ("joss", "Then lend him a blanket. He gave his away."),
    ],
    "ask": [
        ("joss", "Pasang! Come back with us!"),
        ("pasang", "I can't!"),
        ("joss", "You can! We'd be angry for a month, and then we'd be fine! That's how it works!"),
        ("pasang", "There are still names in his book! If I'm not there, nobody draws the thin line!"),
        ("joss", "Then afterwards!"),
        ("pasang", "Not yet!"),
        ("freja", "He didn't say no."),
        ("tarek", "He's thrown something over. It's his rope."),
        ("isla", "I'll come with you. Somebody ought to, if he can't."),
    ],
}
LAST = {
    "let go": [("henrik", "There's another way, under the ice. I don't recommend it."), ("joss", "Is it safe?"), ("henrik", "No. But that's the first question, and nobody ever asks it first. So I'll draw you a map.")],
    "after": [("henrik", "There's another way for the rest of you, under the ice. I don't recommend it."), ("joss", "Is it safe?"), ("henrik", "No. But that's the first question, and nobody ever asks it first. So I'll draw you a map.")],
    "ask": [("henrik", "That's a good knot. I could build something with a man who ties knots like that. It's a shame."), ("joss", "Is there another way across?"), ("henrik", "Under the ice. I don't recommend it. I'll draw you a map.")],
}
# whoever you met in the middle comes along from here
ALONG = {
    "fiona": [("fiona", "I told you to check."), ("joss", "You did."), ("fiona", "That's twelve times I've been right. I'd have given anything for it to be eleven. Have you room for one more?"),
              ("sophia", "Thank you, Fiona."), ("fiona", "What for?"), ("sophia", "For being right. Somebody should have said it before.")],
    "graham": [("graham", "Arthur went on Tuesday morning, during the weather. Sunny, with a bit of cloud later on."), ("joss", "I'm so sorry."), ("graham", "Don't be. He was listening to it. I've no patients now, and you lot look terrible. Budge up."),
               ("tarek", "Pasang was the one who sat with him."), ("graham", "I know, love. I worked it out when I saw him standing in the snow.")],
}
# Nell doesn't know yet
NELL = {
    "": (("nell", "Where's the big fella? I've done him dumplings."), ("joss", "He isn't coming, Nell."), ("nell", "Oh, love. Not another one."), ("joss", "No. Not like that."), ("nell", "Is that better or worse?"), ("joss", "I don't know yet.")),
    "ask": (("nell", "Where's the big fella? I've done him dumplings."), ("joss", "He's not coming. Not yet."), ("nell", "Then I'll put some by for him. They keep.")),
}


ASKS, FIRES, ARRIVE = highroad.ASKS, highroad.FIRES, highroad.ARRIVE
# the main road, in order. In the middle it goes one of two ways
ROAD = ("steps", "white", "halfway", ("paper", "tents"), ("sheds", "night"), "letters", "lake", "three", "street", "gate", "bridge")
WORDS = {"steps": "Follow the paper, over the Ice Steps", "white": "Cross the White Mile with Tom", "halfway": "Get warm at Halfway", "paper": "Go to the Paper Mill", "tents": "Get past the tents on the road to the mill",
         "sheds": "Find out where the paper goes", "night": "Get past the people round the fire", "letters": "Go to the Letter House, past the crooked tree", "lake": "Cross the Frozen Lake",
         "three": "Find out who's on the road ahead", "street": "Go on towards the bridge", "gate": "Get through the Bridge Gate", "bridge": "Cross the High Bridge"}


def road(st):
    """The places on your way through the chapter, which depends on what you did about Walter."""
    return [p if isinstance(p, str) else p["chose truth" not in st.talked] for p in ROAD]


def opens(st):
    """Each one opens once you've done the one before."""
    way = road(st)
    town = {"press": "sheds" in st.done, "newhalifax": "night" in st.done}         # only ever one of these
    return {p: before in st.done for before, p in zip(["house"] + way, way)} | town


def goals(st):
    return [(p, WORDS[p]) for p in road(st)]


def outcome(st, key):
    """What a choice along the way changes. Gives back what to say about it."""
    st.talked.add(f"chose {key}")
    if key == "safe":
        st.put("shield_s")
        return ["Found Tower Shield"]
    if key == "know" and st.room:
        return [st.join(low.side.person("Tobias", round(sum(p.level for p in st.party) / len(st.party))))]
    return []


TITLE, FROM, LAST_FIGHT = ("Chapter 2", "Black Ink"), "house", "bridge"


def due(st):
    """Chapter 1's over, and nobody's said anything about what's next."""
    return "house" in st.done and "chapter 2" not in st.talked


def begin(st):
    """Who stays behind, and who comes instead."""
    st.talked.add("chapter 2")
    return st.leave("sophia") + st.comes("saoirse")


def after(st, key):
    return THEN[key] + ALONG[middle(st)] + LAST[key]


def middle(st):
    """Who you met on the way, which depends on what you did about Walter."""
    return "fiona" if "paper" in st.done else "graham"


def closest(st):
    """Whoever knew him best, if anybody did."""
    best = max(CLOSEST, key=lambda w: st.bonds.get(low.bonds.pair(w, "pasang"), 0))
    return best, st.bond(best, "pasang")


ROBIN = [
    ("joss", "I told him about Robin. He sat there and listened to all of it, and he'd already written my name down."),
    ("tarek", "He was crying, Joss. I was up. I saw him."),
]


def goodbye(st):
    who, hearts = closest(st)
    return AFTERWARDS + (CLOSEST[who] if hearts else []) + (ROBIN if "chose family told" in st.talked else []) + STILL


def choices(st):
    """If anybody's close to him, there's one more thing to try."""
    return CHOICES + ((ASK,) if closest(st)[1] >= 2 else ())


def decide(st, key):
    """Who comes, who goes, and what they leave behind. Gives back what to say about it."""
    st.talked.add(f"chose {key}")
    out = st.leave("pasang") + st.comes("sophia")
    if key != "after":
        out += st.comes("isla")
    out += st.comes(middle(st))
    if key == "ask":
        st.put("pasangs_rope")
        out.append("Found Pasang's Rope")
    return out


Place = low.Place
SNOW = (("Ram", 1), ("Snow Leopard", 5), ("Young White Dragon", 12), ("Spinewolf", 3), ("Gargoyle", 6), ("Wraith", 7))
low.PLACES.update({p.id: p for p in (
    Place("steps", "The Ice Steps", (620, 590), "Somebody cut these by hand, a long time ago.", look="snow", foes=low.GANG, wild=SNOW, weather=WIND, reward=(220, ("rifle1",)), region="high",
          fight=chapter_fight("steps", "The Ice Steps", "Defeat Isla", 2, ("thrower", "guard", "axeman", "crossbow", "healer", "spearman"), STEPS_TALK, STEPS_WON, STEPS_MOMENTS, "isla", "Ranger", 2.0, weather=WIND)),
    Place("paper", "The Paper Mill", (480, 330), "The only place that makes the thick white paper.", look="river", foes=low.GANG, wild=SNOW, reward=(260, ("tome2",)), region="high",
          fight=chapter_fight("paper", "The Paper Mill", "Defeat Fiona", 5, ("guard", "fire", "axeman", "thrower", "healer", "cutthroat"), PAPER_TALK, PAPER_WON, PAPER_MOMENTS, "fiona", "Oathbearer", 1.8, look="river")),
    Place("tents", "The Quiet Tents", (480, 330), "There's a radio playing in one of them, very softly.", look="snow", foes=low.GANG, wild=SNOW, weather=FOG, reward=(260, ("staff2",)), region="high",
          fight=chapter_fight("tents", "The Quiet Tents", "Defeat Graham", 7, ("hexer", "guard", "spearman", "frost", "healer", "axeman"), TENTS_TALK, TENTS_WON, TENTS_MOMENTS, "graham", "Necromancer", 1.5)),
    Place("bridge", "The High Bridge", (1092, 130), "It's a very long way down.", look="snow", foes=low.GANG, wild=SNOW, weather=WIND, reward=(350, ("greatsword2",)), region="high",
          fight=chapter_fight("bridge", "The High Bridge", "Defeat Henrik", 4, ("guard", "axeman", "frost", "thrower", "healer", "spearman"), BRIDGE_TALK, BRIDGE_WON, BRIDGE_MOMENTS, "henrik", "Hourwright", 1.3,
                              betrayal=(3, 24, TURNING, "Defeat Pasang"), traitor="pasang", friend="sophia")),
)})
low.ROADS.update({
    ("pass", "steps"): (), ("steps", "white"): ((560, 600),), ("white", "halfway"): ((400, 490),), ("halfway", "paper"): ((410, 350),), ("halfway", "tents"): ((410, 350),), ("paper", "sheds"): ((560, 380),), ("tents", "night"): ((560, 380),),
    ("sheds", "press"): ((610, 430),), ("night", "newhalifax"): ((610, 430),),
    ("sheds", "letters"): ((730, 400),), ("night", "letters"): ((730, 400),), ("letters", "lake"): ((880, 400),), ("lake", "three"): ((900, 330),), ("three", "street"): ((880, 260),), ("street", "gate"): ((990, 190),), ("gate", "bridge"): ((1060, 190),),
    # off the road
    ("steps", "sled"): ((680, 620),), ("halfway", "spring"): ((250, 350),), ("spring", "cellar"): ((222, 320),), ("paper", "garden"): ((570, 260),), ("tents", "garden"): ((570, 260),), ("white", "school"): ((400, 540),),
    ("halfway", "busstop"): ((260, 440),), ("press", "boiler"): ((556, 490),), ("newhalifax", "signal"): ((556, 490),), ("three", "yellow"): ((770, 280),), ("three", "strongroom"): ((770, 280),), ("letters", "rope"): ((850, 500),), ("lake", "hollow"): ((1010, 460),), ("street", "nest"): ((970, 120),),
})
