"""What you decide, and who remembers it.

Most of these come before a fight and change what happens: who you're standing next to, who's on the other side, or whether
there's a fight at all. The rest come afterwards. Every one leaves somebody who owes you or somebody who hates you, and
they don't forget. What each choice does later on is in DOES, prices, and chapter4."""
from dataclasses import dataclass, replace

from . import bonds
from . import chapter1, side
from . import lowbridge as low
from .rules import FOG, WIND
from .scenario import LOOKS_LIKE

chapter1.OTHERS["owen"] = "Owen", "folk_m"
LOOKS_LIKE["owen"] = ("folk_m", "Knight")


@dataclass(frozen=True)
class Pick:
    words: str                  # what the button says
    key: str                    # kept in Story.talked as "chose <key>"
    then: tuple = ()            # what's said straight after
    who: str = ""               # who remembers it
    good: bool = True           # whether they're glad
    did: str = ""               # what they remember
    gold: int = 0               # what you get, or what it costs
    items: tuple = ()
    heart: tuple = ()           # (who, points) closer to you
    fight: object = None        # a different fight
    skip: bool = False          # or none
    lean: dict = None           # which endings it leans towards, a little


BEFORE, AFTERWARDS = {}, {}     # place -> (lines, title, picks)
ALL = {}                        # key -> (pick, place)


def _ask(table, place, lines, title, *picks):
    table[place] = lines if callable(lines) else tuple(lines), title, picks
    for p in picks:
        ALL[p.key] = p, place


def other(place, name, goal, seed, gang, talk, won, along=None, moments=(), look=None, weather=None, shape=None, who=None, job=None, hp=1.5):
    """The same place on a different night. along is who's fighting next to you, and who is the one giving orders on the other side."""
    made = low.wild_fight(place, seed, gang, side.guest(along) if along else None, None, look, weather, shape or "ragged")

    def build(saved=None, party=None):
        b = made.build(saved, party)
        if who:
            chapter1.leader(b.side("foe")[0], who, job, hp)
            b.leader = who
        b.protect = along.lower() if along else ""
        return b
    return low.Fight(f"{place} 2", name, goal, build, lambda saved: talk, won, {**low.LOST, "guest down": (f"{along} was defeated", [])}, f"You won {name}", False, moments)


# ======== before any of it
_ask(AFTERWARDS, "quarry", [
    ("breaker0", "All right. Take it. Take the purse. Just don't take the boots, they're my brother's."),
    ("oliver", "How old is your brother?"),
    ("breaker0", "Nine."),
], "What do you do with Corrin's purse?",
    Pick("Let him keep it", "purse keep", (("hugo", "Keep it! Buy him his own boots!"), ("breaker0", "Is this a trick?"), ("wyatt", "No, he's just like that.")), "Corrin", True, "You let him keep the money for his little brother.", lean={"road": 1, "truth": 1}),
    Pick("Take it", "purse take", (("wyatt", "It's stolen money, Hugo. It was paid to him for pulling down the only voice we've got."), ("breaker0", "I'll remember that."), ("oliver", "I don't feel good about this.")), "Corrin", False, "You took his money, and he had a brother to feed.", 90, lean={"quiet": 1, "line": 1}))

# ======== Chapter 1
_ask(AFTERWARDS, "road", [
    ("tarek", "They've run off, and they've left their boss behind."),
    ("foreman", "Go on, then. What are you going to do with me?"),
    ("tarek", "He robbed the dead."),
    ("freja", "He's got a broken rib, and he's shaking."),
    ("foreman", "I've got eleven people who'll starve if I don't come back. I'm not asking you to like me."),
], "What do you do with Rusk?",
    Pick("Let him go", "rusk go", (("joss", "Go home. And leave people's packs alone."), ("foreman", "You're a soft lad. Somebody's going to kill you for it. It won't be me.")), "Rusk", True, "You let him walk home with a broken rib and no questions.", heart=("freja", 6), lean={"road": 1, "stay": 1}),
    Pick("Take him to Lowbridge", "rusk jail", (("tarek", "You can explain it to the people you've robbed."), ("foreman", "They'll put me to work on the roads. Two years. I'll count every day of it.")), "Rusk", False, "You handed him over, and he did two years' work in chains.", 120, heart=("tarek", 6), lean={"line": 1, "quiet": 1}))

NIGHT_TALK = [
    ("pasang", "Here. We stop here. Nobody walks any further in this."),
    ("joss", "You could have just left us. We'd turned round."),
    ("pasang", "People say that they've turned round. Then they wait until I'm asleep."),
    ("freja", "Has anybody ever really gone home, just because you asked?"),
    ("pasang", "You're the first. I don't know what to do with my evening."),
    ("tarek", "Something's coming up behind us."),
    ("pasang", "Yes. They follow me. They've learned that there's usually somebody too tired to run."),
]
_ask(BEFORE, "pass", [
    ("freja", "There's a man sitting in the middle of the path. He's built a wall, by himself."),
    ("tarek", "He's seen us. He's putting a pot on."),
    ("joss", "He looks worn out."),
], "How do you go up?",
    Pick("Go through him", "pass fight", lean={"truth": 1, "road": 1}),
    Pick("Turn back when he asks", "pass turn", who="Pasang", did="You're the only people who ever turned round when he asked.", heart=("pasang", 12), lean={"stay": 1, "quiet": 1},
         fight=other("pass", "One Night on the Mountain", "Keep Pasang alive", 6, ("Spinewolf", "Ram", "wolf", "Spinewolf", "Ram", "wolf"), NIGHT_TALK, (
             ("pasang", "They've gone. Is everybody still here? Say your names."),
             ("joss", "Joss."), ("tarek", "Tarek."), ("freja", "Freja. Are you crying?"),
             ("pasang", "It's the cold. I've counted people on this mountain for three years, and it's never once been the same number in the morning."),
             ("pasang", "You'll go up anyway. I can see it. So I'll take you, and I'll take you properly. Put this hat on."),
         ), "Pasang", ((("turn", 4), [("pasang", "Stay close to the rock! Don't chase them!"), ("joss", "You sound like you're enjoying this!"), ("pasang", "I've never had help before!")]),), "snow", FOG, "slant")))

MAST2_TALK = [
    ("sophia", "You're helping me? You haven't even heard my reasons."),
    ("joss", "Eleven people went over that pass to find him. We've met the man who carries them back."),
    ("sophia", "Then hold this rope, and pull when I say so."),
    ("owen", "Stop! What are you doing? That's the only way to hear him!"),
    ("gunnar", "There are a lot of them, Sophia."),
    ("owen", "We've walked for a month! My friend died on that road! You don't get to just switch it off!"),
    ("sophia", "I'm so sorry. I really am. Pull."),
]
_ask(BEFORE, "mast", [
    ("joss", "There's a woman up there with a saw. She's cutting it down."),
    ("tarek", "If that goes, we've got nothing to follow."),
    ("freja", "If it stays up, people keep dying on that pass. Pasang's got two empty coats in his tent."),
    ("pasang", "It isn't my place to say. But I'd sleep better."),
], "What do you do about the mast?",
    Pick("Stop her", "mast up", who="Owen", did="You kept the mast standing. His friends still had something to walk towards.", lean={"road": 2, "truth": 1}),
    Pick("Help her pull it down", "mast down", who="Owen", good=False, did="You pulled down the only thing that he was following.", heart=("sophia", 12), lean={"quiet": 2, "stay": 1},
         fight=other("mast", "Pulling It Down", "Defeat Owen", 5, ("Knight", "crossbow", "guard", "healer", "thrower", "axeman"), MAST2_TALK, (
             ("owen", "It's down. You've really done it. It's just noise now."),
             ("joss", "Go home, Owen. Please. Somebody's waiting for you."),
             ("owen", "Nobody's waiting for me. That's why I was walking."),
             ("sophia", "I thought that I'd feel better than this."),
             ("gunnar", "I'll stay with Mina and make soup. She's in the tent, with a cough."),
             ("pasang", "And Tom?"),
             ("sophia", "He went on, two weeks ago. There's a house, up at the end of the ridge. That's where it all comes from. I'd like to see his face, now that I've done this. I'll come with you."),
         ), "Sophia", ((("turn", 4), [("owen", "He told us it'd be nice in the park on Saturday!"), ("sophia", "I know! I know he did!")]),), "snow", None, "round", "owen", "Knight", 1.5)))
_ask(AFTERWARDS, "mast", [
    ("gunnar", "I said that I'd stay with Mina. But if you need me somewhere else, say so. I've got two good arms."),
], "Where do you send Gunnar?",
    Pick("Home to guard Lowbridge", "gunnar home", (("joss", "Lowbridge hasn't got anybody who can fight. Would you look after them?"), ("gunnar", "Is there beer?"), ("joss", "There's cider."), ("gunnar", "Then I'll look after them very well.")), "Gunnar", True, "You gave him a town to look after.", lean={"stay": 1, "truth": 1}),
    Pick("Stay here, with the sick", "gunnar stay", (("freja", "There are nine people in those tents with the same cough. They need somebody who can chop wood and boil water."), ("gunnar", "I can do both of those at once.")), "Gunnar", True, "You left him with the sick, and they all lived.", items=("mace_s",), heart=("freja", 6), lean={"road": 1, "line": 1}))

WAIT_TALK = [
    ("saoirse", "You're sitting down. Why are you sitting down?"),
    ("joss", "You said that they listen to the weather. We thought we'd wait until he's done."),
    ("saoirse", "Nobody's ever waited. Here, shove over. I've half a cake."),
    ("sophia", "Is he good? As a goalkeeper, the one who set fire to the shed?"),
    ("saoirse", "He's brutal. But he shows up. Do you hear that?"),
    ("tarek", "There are people on the road. They've got torches."),
    ("saoirse", "That's the crowd from the far valley. They've been saying it's him that's making things go missing. On your feet, so. They'll not stop for cake."),
]
_ask(BEFORE, "house", [
    ("sophia", "That's the house. There's somebody on the step, with a spear across her knees."),
    ("joss", "She's got a radio. She's listening to him."),
    ("freja", "She's smiling."),
], "How do you go up to the house?",
    Pick("Walk up and knock", "house knock", lean={"truth": 1, "line": 1}),
    Pick("Wait until the weather's finished", "house wait", who="Saoirse", did="You sat on the step and let him finish.", heart=("saoirse", 14), lean={"quiet": 1, "stay": 1},
         fight=other("house", "Half a Cake", "Keep Saoirse alive", 8, ("axeman", "thrower", "fire", "guard", "healer", "cutthroat"), WAIT_TALK, (
             ("saoirse", "That's the last of them. Would you look at the state of my cake."),
             ("joss", "They really thought that it was his fault."),
             ("saoirse", "They've lost a barn, and a well, and somebody's uncle. They'd like it to be somebody's fault. I would, too."),
             ("saoirse", "Go on in. But knock first. He's easily startled."),
         ), "Saoirse", ((("turn", 4), [("saoirse", "You could have been home in bed!"), ("tarek", "So could you!"), ("saoirse", "I've twenty-two children! I've not been in bed since March!")]),), "snow", None, "ell")))
_ask(AFTERWARDS, "mill", [
    ("wren", "So what happens now? Dad's going to want it back. And they've still got forty people."),
], "Whose mill is it?",
    Pick("Dana's people can stay", "mill dana", (("boss", "You mean it? We can stay?"), ("wren", "Dad's going to go through the roof. I'll tell him when I'm a long way away.")), "Dana", True, "You gave forty people somewhere to live.", lean={"road": 1, "truth": 1}),
    Pick("Share it, and make them both sign", "mill share", (("tarek", "Half the flour each, and half the work. And you both put your names to it."), ("boss", "He won't even look at us."), ("wren", "He'll look at the flour.")), "The miller", True, "You got him his mill back, and made him share it.", 80, lean={"line": 2}))
_ask(AFTERWARDS, "hunt", [
    ("freja", "It's over. Look at the size of him."),
    ("tarek", "That hide's worth a lot of money."),
    ("bryn", "Is it?"),
], "What do you do with the den?",
    Pick("Leave it to Bryn", "hunt leave", (("bryn", "I thought that I'd want to keep his claws. I don't want anything."), ("freja", "Then we'll just sit here for a bit.")), "Bryn", True, "You sat with her, and nobody talked.", lean={"stay": 1, "road": 1}),
    Pick("Take the hide", "hunt hide", (("joss", "It'd feed the camp until spring, Bryn."), ("bryn", "It'd feed you, you mean."), ("joss", "Both."), ("bryn", "Nine years. And you're measuring him.")), "Bryn", False, "You sold the hide of the bear that killed her brother.", 340, lean={"line": 1, "quiet": 1}))

# ======== Chapter 2
HUT_TALK = [
    ("isla", "You left your weapons at the bottom. Who does that?"),
    ("joss", "You've got eight people asleep in there. We didn't want to wake them up."),
    ("isla", "You're either very clever or very stupid."),
    ("tarek", "It was Joss's idea."),
    ("isla", "Aye. I thought so. Get down. Get down! They've followed you up!"),
    ("freja", "We haven't got anything to fight with!"),
    ("isla", "There's a whole rack of it by the door. I take it off people. Help yourselves!"),
]
_ask(BEFORE, "steps", [
    ("tarek", "There's somebody on the roof of that hut, with a crossbow. She's had us in her sights since the last corner."),
    ("pasang", "She's guarding something. Nobody sits on a roof in this for fun."),
    ("freja", "Then let's show her that we aren't a danger to it."),
], "How do you go up the steps?",
    Pick("Keep your weapons, and walk up", "steps armed", lean={"line": 1, "truth": 1}),
    Pick("Leave them at the bottom", "steps bare", who="Isla", did="You walked up to her crossbow with empty hands.", heart=("isla", 14), lean={"road": 1, "stay": 1},
         fight=other("steps", "The Hut on the Steps", "Keep Isla alive", 7, ("cutthroat", "axeman", "crossbow", "guard", "hexer", "healer"), HUT_TALK, (
             ("isla", "That's the lot of them. They'll have been sent for the eight in there."),
             ("tarek", "Or for us."),
             ("isla", "Aye, well. You stood in front of my door with somebody else's axe. I don't much care which."),
             ("tom", "Is it over? Is that Pasang? Pasang!"), ("pasang", "Tom. Put your hat on."),
             ("joss", "He's crying."), ("freja", "So are you."), ("pasang", "That's eleven. That's everybody."),
             ("isla", "Sleep here tonight, if you're quiet. I'll be on the roof. I'm always on the roof."),
         ), "Isla", ((("turn", 4), [("isla", "That's my good axe you've got!"), ("tarek", "It's very good!"), ("isla", "I know! I want it back!")]),), "snow", WIND, "deep")))
_ask(AFTERWARDS, "white", [
    ("tom", "They've been on half rations at the inn since the sled went missing. You can see it in the little ones."),
    ("tarek", "We've got eight days of food."),
    ("pasang", "We need six."),
], "What do you do with your food?",
    Pick("Give Halfway half of it", "fed", (("tarek", "Put it on the table. All of that. We'll catch something on the way."), ("tom", "Ivor's going to cry. Don't look at him when he does it.")), "Ivor", True, "You gave his town half your food in the middle of winter.", -90, heart=("tarek", 6), lean={"stay": 1, "road": 1}),
    Pick("Keep it", "kept food", (("joss", "We can't help anybody if we starve up there."), ("tom", "No. I know. I won't mention it to them.")), "Tom", False, "You had food to spare, and you didn't say so.", lean={"quiet": 1, "line": 1}))
_ask(AFTERWARDS, "paper", [
    ("fiona", "I'll ask you one more time, and I'll ask you nicely. Let me see the bags."),
    ("saoirse", "She's some neck on her."),
], "Do you let Fiona look?",
    Pick("Open your bags", "bags open", (("fiona", "Thank you. That's clean. That's clean. And whose is this one?"), ("pasang", "Mine."), ("fiona", "You've a lot of string."), ("fiona", "That's fine. That's all fine. Keep an eye on each other, will you?")), "Fiona", True, "You let her look, and she saw something that she didn't like.", heart=("fiona", 12), lean={"truth": 2}),
    Pick("Tell her no", "bags shut", (("joss", "No. We trust each other. That's the whole point of us."), ("fiona", "Aye. I've heard that from a lot of people. Usually just before.")), "Fiona", False, "She offered to check, and you were too proud to let her.", heart=("pasang", 8), lean={"quiet": 1, "line": 1}))
_ask(AFTERWARDS, "tents", [
    ("arthur", "Is that the young people? Is it true that you've met him? What's he like?"),
    ("graham", "It's up to you, love. I've told him so many lies, I've lost count."),
], "What do you tell Arthur?",
    Pick("The truth, gently", "arthur truth", (("joss", "He's called Walter. He makes it up. He does it every morning, because he was lonely, and then because you were."), ("arthur", "Does he? All of it? For eight years?"), ("arthur", "Well. Isn't that the kindest thing I ever heard."), ("graham", "I've been trying to work out how to say that for two months.")), "Graham", True, "You told Arthur, and Arthur was glad.", heart=("graham", 12), lean={"truth": 2}),
    Pick("That it'll be sunny", "arthur sun", (("joss", "He's lovely. He's got a kettle. He said to tell you that it'll be sunny, with a bit of cloud later on."), ("arthur", "That's good drying weather."), ("graham", "Yes, Arthur. It is.")), "Graham", True, "You gave Arthur one more sunny day.", heart=("graham", 6), lean={"quiet": 2}))
_ask(AFTERWARDS, "sheds", [
    ("anselm", "It's the winter that frightens me. If Lowbridge says no, we've got until about February."),
], "How do you leave the paper makers?",
    Pick("Buy their winter stock yourself", "paid", (("tarek", "How much is the whole shed?"), ("anselm", "You can't. That's everything you've got."), ("tarek", "It's most of it.")), "Anselm", True, "You spent your own money, so that forty people could stop working for him.", -260, lean={"stay": 1, "road": 1}),
    Pick("Write to Lowbridge, and hope", "hoped", (("fiona", "I'll write it tonight. I'm good at letters. People pay up just to make me stop."), ("anselm", "Hope's not much, in February.")), "Anselm", False, "You told him to hope.", heart=("fiona", 6), lean={"line": 1, "quiet": 1}))
_ask(AFTERWARDS, "night", [
    ("yusuf", "Sixty people, twenty spades, and the ground's like iron."),
], "Do you stay?",
    Pick("Stay and dig until morning", "dug", (("tarek", "Give me that one. Where do you want the first wall?"), ("yusuf", "You'll be dead on your feet tomorrow."), ("tarek", "Then put us somewhere flat.")), "Yusuf", True, "You dug foundations all night with people you'd just been fighting.", heart=("tarek", 8), lean={"stay": 2}),
    Pick("Go on, while there's moonlight", "walked on", (("joss", "We can't stop. Every day, he sends out more of those lists."), ("yusuf", "No. Go. We'll manage."), ("freja", "I counted. Nine of them won't.")), "Yusuf", False, "You left at midnight, and he buried four people by the spring.", 60, lean={"truth": 1, "line": 1}))
_ask(BEFORE, "three", [
    ("joss", "There are three people on the road ahead. They're singing."),
    ("freja", "They've got a map out. They're from Earth. Look at their coats."),
    ("pasang", "They're going to ask you which path to take."),
    ("joss", "I know they are."),
], "What do you do about them?",
    Pick("Make them go home", "three stop", who="Mateo", good=False, did="You stood between him and his daughter.", lean={"stay": 1, "line": 1}),
    Pick("Tell them: the left path", "three left", (
        ("cal", "Hello! Do you know the way to the bridge? Left or right?"),
        ("joss", "Left. It's always left. The right one goes into the gorge."),
        ("mateo", "Thank you. You don't know what this means. My little girl was two when I came here."),
        ("joss", "Keep together. Don't walk after dark. If somebody in a hood asks you your name, run."),
        ("sami", "You're scaring me a bit."),
        ("joss", "Good."),
        ("freja", "You let them go."),
        ("joss", "It isn't up to me. It never was. Hugo would have gone anyway."),
        ("pasang", "I hope you're right. I hope that very much."),
    ), "Mateo", True, "You told him the way, and you didn't pretend to know better.", skip=True, lean={"road": 2, "truth": 1}))
# why he always sleeps on the far side of the fire
_ask(AFTERWARDS, "gate", [
    ("freja", "You've put your blanket on the far side of the fire again."),
    ("joss", "It's warmer over here."),
    ("freja", "It isn't. You've done it every night since Lowbridge. You sleep with your boots on, and you never sit with your back to us."),
    ("tarek", "Freja. Leave him be."),
    ("freja", "I'm not cross. I'd just like to know what we did."),
    ("joss", "You didn't do anything."),
    ("pasang", "Somebody did, though."),
], "Does Joss tell them?",
    Pick("Tell them what happened", "family told", (
        ("joss", "It was the second week. There were people from Earth in every house by then. We had eleven in ours. My mum had them all asleep in the flour loft."),
        ("joss", "I was down at the river. I was pulling one of you out of it."),
        ("joss", "Four men came up the road with a cart. They wanted flour. My dad said that they could have half, and the rest had to do the town. And one of them laughed, and he said, 'That's what he told the last lot. Word for word.'"),
        ("tarek", "I don't understand."),
        ("joss", "They'd decided that he wasn't real. They kept on asking him, to see if he'd say the same thing again. And he did, because it was the answer."),
        ("joss", "He was called Ned. My mum was Alice. And Robin came down the stairs to see what the noise was. He was eleven. He'd lost his kite."),
        ("freja", "Oh, Joss."),
        ("joss", "I came home soaking wet, with a man from Earth on my back. I put him down on the step, and I went in."),
        ("pasang", "Did you ever find them?"),
        ("joss", "No. I looked for a year. I'd like to say that I don't know what I'd have done."),
        ("joss", "Then you two walked up to me in Nell's, and you offered to help. And I thought, I'll walk behind them. I've been trying to stop doing it, and I can't."),
        ("freja", "I walked past that woman, on the first morning. I thought that she wasn't real. I could have been one of those men."),
        ("joss", "You went back."),
        ("tarek", "Take your boots off. I'll sit up."),
        ("joss", "All night?"),
        ("tarek", "I don't sleep much anyway."),
    ), "Tarek and Freja", True, "You told them about your family, and you took your boots off.", heart=("freja", 8), lean={"truth": 1, "stay": 1}),
    Pick("Say that he's a light sleeper", "family kept", (
        ("joss", "I'm just a light sleeper."),
        ("freja", "All right."),
        ("joss", "It isn't you."),
        ("tarek", "You don't owe it to us, Joss. But we're here, if you ever want to."),
        ("joss", "I know. Goodnight."),
        ("freja", "He's gone back to the far side."),
    ), "Tarek and Freja", False, "You wouldn't tell them why you never turn your back on them.", lean={"quiet": 1, "line": 1}))
_ask(AFTERWARDS, "street", [
    ("freja", "Somebody should know that they were here. Four coats. Six houses."),
    ("pasang", "Everybody who writes it down ends up in the book."),
], "Do you write it down?",
    Pick("Write it down, and sign it", "signed", (("joss", "'Six houses on Tuesday. Three on Friday. There was a kettle on.' And that's my name."), ("pasang", "I wish you hadn't done that."), ("joss", "I know you do.")), "Maren", True, "Your letter reached her. It's how she knew that she wasn't mad.", lean={"truth": 2}),
    Pick("Remember it, and say nothing", "unsigned", (("joss", "I'll remember it. That'll have to do."), ("freja", "It doesn't feel like enough."), ("joss", "No.")), "Maren", False, "You saw a street vanish, and you didn't tell anybody.", lean={"quiet": 2}))
HOLD_TALK = [
    ("marit", "You want to what?"),
    ("joss", "Stand here with you, until it's light. Then you can decide if you want to let us through."),
    ("marit", "I've had four hours' sleep since Sunday. I'm not going to argue with an extra shield."),
    ("freja", "What is it that comes?"),
    ("marit", "They're not him. They come after him. Wherever he's been walking, the ground goes grey, and then the graves don't stay shut."),
    ("tarek", "How many?"),
    ("marit", "It was nine last night. Listen. That's the bell on the rope. They're early."),
]
_ask(BEFORE, "gate", [
    ("joss", "There's one woman on that gate. She's leaning on her hammer to stay up."),
    ("tarek", "We could be through there in a minute."),
    ("freja", "And then who's on the gate?"),
], "What do you do at the gate?",
    Pick("Get through", "gate through", who="Marit", good=False, did="You broke her gate, and then you left it broken.", lean={"truth": 1, "road": 1}),
    Pick("Hold it with her until morning", "gate hold", who="Marit", did="You stood on her gate all night, so that she could sit down.", heart=("freja", 8), lean={"stay": 1, "line": 1},
         fight=other("gate", "The Night Shift", "Keep Marit alive", 9, ("Skeleton", "Ghoul", "Zombie", "Wraith", "Zombie", "Zombie"), HOLD_TALK, (
             ("marit", "It's light. Look at that. It's getting light, and everybody's still here."),
             ("joss", "Is that usual?"),
             ("marit", "No. Go on through, all of you. I won't tell Mr Dahl that I smiled."),
             ("marit", "And you. In the fur. I know you, don't I? You bring the letters over."),
             ("pasang", "I did, once."),
             ("marit", "Every time you come, somebody dies the week after. I've only just worked that out."),
             ("joss", "Pasang, what did she mean?"),
             ("pasang", "She's tired. Come on. It's a long bridge."),
         ), "Marit", ((("turn", 4), [("marit", "I had a bakery, back on Earth! In Bergen!"), ("joss", "I know somebody you should meet!")]),), "graves", FOG, "neck")))
side.PEOPLE["Marit"] = (side.somebody("Marit", "f", "Oathbearer"), "Oathbearer")
side.TOUGH["Marit"] = 1.9
_ask(AFTERWARDS, "garden", [
    ("karim", "There are thirty of them. Thirty flowers. Halfway's going to need more than six before the winter's out."),
], "How many do you take?",
    Pick("Only what Bram offers", "six flowers", (("joss", "Six. That's what he said."), ("karim", "And if there are more children?"), ("joss", "Then we come back, and we ask him again.")), "Bram", True, "You took six, when you could have taken all of them.", lean={"stay": 1, "line": 1}),
    Pick("All of them", "all flowers", (("karim", "I've got a whole town to think of. I'm sorry, Bram. I'm so sorry."), ("boss", "They were for Else.")), "Bram", False, "You took every flower that his wife had planted.", items=("veil", "charm"), lean={"quiet": 1, "road": 1}))

# ======== Chapter 3
_ask(AFTERWARDS, "under", [
    ("jory", "There's Ned and Alice, back there. They didn't get out. I don't like leaving them in the water."),
    ("tarek", "It's rising."),
], "Do you go back for them?",
    Pick("Go back and carry them out", "carried", (("tarek", "Hold on to my belt, and don't let go."), ("jory", "You didn't even know them."), ("tarek", "You did.")), "Jory", True, "You went back into the dark for two people who were already dead.", heart=("jory", 14), lean={"stay": 1, "line": 1}),
    Pick("Leave them, and take their packs", "packs", (("freja", "There's medicine in there, Jory. And food. They'd want somebody to have it."), ("jory", "Yes. I know. You're right. I'll tell their families that it was quick.")), "Jory", False, "You took the packs, and left the people.", 260, lean={"road": 1, "quiet": 1}))
_ask(AFTERWARDS, "quay", [
    ("freja", "Edric's stopped at the end of the quay. He's waiting for us."),
    ("edric", "You've got a kind face, so I'll ask you straight. Do you think that they're alive? Anna, and the boys?"),
], "What do you tell Edric?",
    Pick("Promise to look for them", "edric look", (("joss", "I don't know. But I'll look. If we find anything that says where they went, I'll bring it to you first."), ("edric", "Nobody's ever said that. They mostly pat me on the arm.")), "Edric", True, "You promised to look for his boys.", lean={"truth": 1, "stay": 1}),
    Pick("Tell him that they're gone", "edric gone", (("joss", "No. I don't think that they are. I think that you know that, too."), ("edric", "I see."), ("edric", "I'd have preferred you to lie. I've still got to walk home with that.")), "Edric", False, "You told him that his children were dead.", lean={"truth": 2}))
_ask(AFTERWARDS, "toll", [
    ("hester", "I could bring him up today. Daniel. It's soft enough, if there were four of us with bars."),
    ("salvador", "And if the stone cracks with the ship on it?"),
], "Do you help Hester now?",
    Pick("Bring Daniel up", "daniel up", (("hester", "Gently. Gently. Mind his hand."), ("freja", "He looks as if he's just about to say something."), ("hester", "He always did. Put him back in his boat. He'd want to be in his boat.")), "Hester", True, "You dug her husband out of the sea with your hands.", heart=("freja", 6), lean={"stay": 1, "truth": 1}),
    Pick("It isn't safe. Keep moving", "daniel left", (("hester", "No. I understand. I've waited eight years. What's a bit longer?")), "Hester", False, "You told her that her husband could wait.", 120, lean={"quiet": 1, "road": 1}))
_ask(AFTERWARDS, "beacon", [
    ("neil", "I've got a wife. She's real. I mean, she's. Oh, you know what I mean. What happens to us?"),
], "What do you do with Neil?",
    Pick("Leave him in charge of the light", "neil light", (("joss", "You know this water better than anybody. So you're going to keep people off it."), ("neil", "You'd trust me with that? I drowned eleven people."), ("joss", "Then you know why it matters.")), "Neil", True, "You gave him a lighthouse, instead of a rope.", lean={"road": 1, "stay": 1}),
    Pick("Put the light out for good", "neil dark", (("tarek", "Nobody uses this rock again. Break the lamp."), ("neil", "People will hit it in the dark!"), ("tarek", "They'll know to stay away from it.")), "Neil", False, "You broke the lamp, and left him in the dark.", 200, lean={"line": 1, "quiet": 1}))
_ask(AFTERWARDS, "knots", [
    ("joss", "He tied these for us. If we leave them, somebody else could use them."),
    ("salvador", "And somebody could follow us."),
], "What do you do with the rope?",
    Pick("Tie it all back up", "rope back", (("joss", "Twice round, and then under. That's how he does it."), ("freja", "It'll take us until dark."), ("joss", "Then we'd better start.")), "Pasang", True, "You tied his rope back up, for whoever came next.", heart=("freja", 6), lean={"stay": 1, "road": 1}),
    Pick("Take it with you", "rope kept", (("joss", "He made it. I'm not leaving it out here for that boy to pull to pieces.")), "Pasang", False, "You took his rope, and two people missed the safe way.", items=("rope",), lean={"quiet": 1, "line": 1}))
_ask(BEFORE, "deck", [
    ("salvador", "She's flying a white cloth. She wants to talk. I don't like it when they want to talk."),
    ("joss", "They're after iron. Look, they've pulled all the nails out of their own rails."),
    ("salvador", "I've got two anchors, a mile of chain and a box of nails that I was saving. It's four hundred gold, in a harbour."),
], "What do you do about the other ship?",
    Pick("Get ready to fight", "deck fight", lean={"road": 1, "truth": 1}),
    Pick("Give him what he wants", "iron", (
        ("bastian", "You're giving it to me? All of it? I had a speech."),
        ("salvador", "I've had eight years of carrying two anchors across a rock, señor. Take them."),
        ("bastian", "Bastian Roe. I was in a town called Ferrow, the day that it went. I was talking to a man in his doorway. The house went, and he went with it, as far as the door did."),
        ("freja", "And the rest of him?"),
        ("bastian", "Stayed. She was holding his hand. So I don't think that anybody goes home. I think that we come apart. I've got forty iron pins in the ground, and where there's a pin, nothing's gone missing."),
        ("tarek", "It might be nothing."),
        ("bastian", "It might. I'm going to the white city, to read how long we've got. If you're there when I do, please don't stand in front of me. I won't forget this."),
    ), "Bastian", True, "You gave him your iron, and you let him keep his speech.", -400, heart=("salvador", -4), skip=True, lean={"stay": 2, "line": 1}))
_ask(BEFORE, "steps3", [
    ("joss", "There's a man at the top, and a big stone bowl next to him. It's full of bits of paper."),
    ("freja", "They're names. People have written their names down, and left them there."),
    ("tarek", "And he's the one who burns them."),
], "How do you go up to the city?",
    Pick("With your names", "named", lean={"truth": 2}),
    Pick("Leave them in the bowl", "nameless", (
        ("corwin", "You've done this before?"),
        ("joss", "No. But I've seen what people do to keep hold of one."),
        ("corwin", "It comes back to you, when you leave. That's what we say. I don't know if it's true. Nobody's ever left."),
        ("freja", "What do we call each other?"),
        ("corwin", "'You' does for most things. I'm Corwin, because somebody has to shout something when dinner's ready."),
        ("corwin", "A man comes here, and he never leaves his in the bowl. He can't seem to let go of it. He paid our mason for a stone with three names on. It's round the back, by the wall."),
        ("corwin", "Go up. Ask for Ilse. She'll like you. You're quiet."),
    ), "Corwin", True, "You left your name at his gate, and you didn't make him fight for it.", skip=True, lean={"quiet": 2}))
DIG_TALK = [
    ("edric", "You've brought a shovel."),
    ("joss", "I said that I'd look."),
    ("jory", "Joss, those are people's kings."),
    ("joss", "I know. We'll put them back."),
    ("maren", "This one's hollow underneath. There's a step. Edric, there's a step!"),
    ("edric", "Anna's ring. That's Anna's ring. It's just lying here. What's it doing here?"),
    ("maren", "Everything that goes has got to go somewhere. Oh. Oh, that's bad. Everybody back. They're not dead, they're only put away!"),
]
_ask(BEFORE, "tombs", [
    ("maren", "He's pulled nine of them up already. He isn't stopping to sleep."),
    ("jory", "I know that man. He taught me to set a snare."),
    ("freja", "He thinks that his children are under there."),
], "What do you do about Edric?",
    Pick("Stop him", "tombs stop", who="Ilse", did="You stood up for her kings, when nobody could tell her who they were.", lean={"line": 1, "quiet": 1}),
    Pick("Pick up a shovel", "tombs dig", who="Ilse", good=False, did="You dug up the kings of a city that had taken you in.", lean={"truth": 1, "road": 1},
         fight=other("tombs", "Under the Kings", "Keep Edric alive", 8, ("Gargoyle", "Zombie", "Zombie", "Gargoyle", "Zombie"), DIG_TALK, (
             ("edric", "It's hers. It's got the scratch on it, from the gate."),
             ("maren", "It went missing with the house. And it came out here. That's the only thing I've ever found again."),
             ("joss", "So they went somewhere. They didn't just stop."),
             ("edric", "Somewhere. That's a place. I can look for somewhere."),
             ("jory", "I don't know how you can be happy about this. If they come back, mine go."),
             ("edric", "I know, lad. I know. I'm sorry."),
             ("tarek", "Help me with this lid."),
         ), "Edric", ((("turn", 4), [("edric", "She lost it in the hay once! We looked for a week!"), ("joss", "You can tell me all of it! Just duck!")]),), "tombs", None, "cross")))
_ask(AFTERWARDS, "thaw", [
    ("salvador", "Joss. The whale."),
    ("joss", "What about it?"),
    ("salvador", "We left people in it. We told them to shut the door."),
    ("hester", "The stone's going from the middle out. You'd have an hour. Perhaps. There's no promising that you'd get back."),
], "Do you go back to the whale?",
    Pick("Go back for them", "whale back", (
        ("joss", "Get in. Everybody who can row."),
        ("salvador", "She's floating, she's got a hole in her, and I've never been so happy in my life. Pull!"),
        ("freja", "I can see the door! It's open! They're on the roof!"),
        ("tarek", "Twenty-nine. Thirty. That's all of them. That's all of them, Joss."),
        ("salvador", "We've lost the mast, and both of the cabins. It was a good trade."),
    ), "The people in the whale", True, "You promised to go back, and you went back.", -300, heart=("salvador", 14), lean={"stay": 2, "road": 1}),
    Pick("There isn't time", "whale lost", (
        ("joss", "If we go, we lose the ship, and everybody on it."),
        ("hester", "You'd lose the lot. There's no shame in saying it out loud."),
        ("joss", "I said that I'd go back. I said it to their faces."),
        ("freja", "I know."),
        ("salvador", "It's gone under. I can't see it any more."),
    ), "The people in the whale", False, "You told them to shut the door, and you never went back.", lean={"quiet": 2, "line": 1}))
_ask(AFTERWARDS, "ducks", [
    ("dev", "Was it quick? You can tell me. I've been on a lot of mountains."),
], "What do you tell Dev?",
    Pick("What really happened", "dev truth", (("joss", "No. It wasn't. He was the last one. He could have run, and he stopped to throw the map."), ("dev", "Of course he did. Idiot. Thank you. I'd have known if you were lying. He always said that I could smell it.")), "Dev", True, "You told him how Wyatt really died.", heart=("dev", 12), lean={"truth": 1, "road": 1}),
    Pick("That he didn't feel a thing", "dev lie", (("joss", "Yes. It was quick. He didn't know anything about it."), ("dev", "Right. Good. That's good."), ("dev", "You're a terrible liar, mate. But thanks.")), "Dev", True, "You lied to him, kindly, and he knew.", heart=("dev", 5), lean={"quiet": 1, "stay": 1}))


# ======== what they do
def outcome(st, key):
    """What happens straight away. Gives back what to say about it."""
    pick, _ = ALL[key]
    st.talked.add(f"chose {key}")
    out = []
    if key in low.chapter4.JOINS_BY:
        out += st.comes(low.chapter4.JOINS_BY[key])
    out += low.chapter5.told(st, key)
    if pick.gold:
        change = max(-st.gold, pick.gold)
        st.gold += change
        out.append(f"Gold {change:+d}")
    for i in pick.items:
        st.put(i)
    if pick.items:
        out.append(f"Found {', '.join(low.ITEMS[i].name for i in pick.items)}")
    if pick.heart and pick.heart[0] != "joss":
        k = bonds.pair("joss", pick.heart[0])
        st.bonds[k] = max(0, st.bonds.get(k, 0) + pick.heart[1])
    if pick.who:
        out.append(f"{pick.who} will remember that.")
    return out


def remembered(st):
    """Everybody who's got a reason to remember you: (name, glad or not, what you did)."""
    return [(p.who, p.good, p.did) for k, (p, _) in ALL.items() if p.who and f"chose {k}" in st.talked]


def open_to(st, place):
    """The choice waiting in front of a place, if it hasn't been made."""
    if place in BEFORE and place not in st.done and not any(f"chose {p.key}" in st.talked for p in BEFORE[place][2]):
        return BEFORE[place]
    return None


def fight_at(st, place):
    """The fight that's really happening there, after what you decided."""
    pick = next((p for p in BEFORE.get(place, ((), "", ()))[2] if f"chose {p.key}" in st.talked), None)
    return pick.fight if pick and pick.fight else low.chapter4.VARIANT[place](st) if place in low.chapter4.VARIANT else low.PLACES[place].fight


chose = lambda story, *keys: any(f"chose {k}" in story.talked for k in keys)
# town -> (choices that make things cheaper, choices that make them dearer)
PRICES = {"town": (("mill share", "gunnar home"), ("mill dana",)), "halfway": (("fed",), ("kept food", "all flowers")), "press": (("paid",), ("hoped",)), "newhalifax": (("dug",), ("walked on",)),
          "saltstair": (("carried", "daniel up"), ("packs", "daniel left")), "coral": (("whale back",), ()), "wrecks": (("neil light", "whale back"), ("neil dark",)), "whitecity": (("nameless", "tombs stop"), ("tombs dig",))}


def price(st, item, place):
    good, bad = PRICES.get(place, ((), ()))
    k = 1 - .1 * sum(chose(st, g) for g in good) + .15 * sum(chose(st, g) for g in bad)
    return round(item.price * k / 5) * 5


def _hurt(who, k):
    """Somebody on the other side is stronger or weaker because of you."""
    def change(b, story):
        for u in b.side("foe"):
            if who in (u.id, "all"):
                u.hp = u.max_hp = round(u.max_hp * k)
        if b.traitor and b.traitor[0].id == who:
            b.traitor[0].hp = b.traitor[0].max_hp = round(b.traitor[0].max_hp * k)
    return change


def _less(b, _):
    foes = [u for u in b.side("foe") if u.id != b.leader and u.id != "boss"]
    if len(foes) > 2:
        b.units.remove(foes[-1])


def _more(b, _):
    """One more of them, who came because of you."""
    foes = [u for u in b.side("foe") if u.id != b.leader]
    if len(b.side("foe")) < 6 and foes:
        like = foes[0]
        at = next((p for p in sorted(b._paths(like, 99, through_units=True)[0], key=lambda p: abs(p[0] - like.pos[0]) + abs(p[1] - like.pos[1])) if not b.at(p)), None)
        if at:
            b.units.append(replace(like, id=f"{like.id}x", pos=at, status={}, cooldowns={}))


# fight -> (choice, what it does there)
DOES = {
    "lake": (("rusk jail", _hurt("all", .92)),), "gate": (("signed", _more),), "bridge": (("bags open", _hurt("pasang", .78)),),
    "library": (("nameless", _more), ("signed", _less)), "tombs": (("edric look", _hurt("edric", .72)), ("edric gone", _hurt("edric", 1.2))), "thaw": (("iron", _more), ("rope back", _less)),
    "record": (("iron", _less), ("carried", _hurt("jory", .7)), ("packs", _hurt("jory", 1.2))), "whale": (("neil light", _less),),
}


def _with(old, rows):
    def change(b, story):
        if old:
            old(b, story)
        for key, do in rows:
            if chose(story, key):
                do(b, story)
    return change


def settle():
    """Called once everything's loaded."""
    from . import paths
    for place, rows in DOES.items():
        low.CHANGES[place] = _with(low.CHANGES.get(place), rows)
    for key, (p, _) in ALL.items():
        if p.lean:
            paths.LEANS.setdefault(key, (0, p.lean))
