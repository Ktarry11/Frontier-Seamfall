"""Everything off the main road: places to find, quests, and the guests who come along."""
from dataclasses import dataclass

from . import lowbridge as low
from .party import HEROES, hireling, OWN_ART
from .rules import FOG
from .scenario import LOOKS_LIKE


@dataclass(frozen=True)
class Quest:
    id: str
    name: str
    giver: str                  # who to talk to
    place: str                  # where it happens
    goal: str                   # for the quest log
    ask: tuple
    thanks: tuple
    reward: tuple = (0, ())     # gold and items
    after: tuple = ()           # quests that have to be done first
    steps: tuple = ()           # for quests with no fight: who you have to talk to


def somebody(name, look, job):
    """A seed for a hired person with the right face."""
    LOOKS_LIKE[name.lower()] = (f"folk_{look}", job)
    return next(s for s in range(9000, 9999) if hireling(s, 1).art == f"folk_{look}" and s not in _USED and not _USED.add(s))


ART = {}                    # guests with a picture of their own
TOUGH = {}                  # and the ones who can look after themselves a bit better
_USED = set()
PEOPLE = {n: (somebody(n, look, job), job) for n, look, job in (
    ("Wren", "f", "Ranger"), ("Odile", "f", "Necromancer"), ("Clive", "m", "Engineer"), ("Bryn", "f", "Beastmaster"))}
LOOKS_LIKE["hask"] = ("folk_m", "Ranger")


def person(name, level):
    """One of them, ready to join or to fight."""
    seed, job = PEOPLE[name]
    p = hireling(seed, level)
    p.name = name
    p.art = OWN_ART.get(name, p.art)
    p.classes, p.second = {job: [max(3, min(12, level)), 0]}, ""
    p.job = job
    return p


def guest(name):
    from .chapter1 import guest as hero
    if name.lower() in HEROES:
        return hero(name.lower())

    def make(level, at):
        u = person(name, level).unit(at)
        u.id, u.guest, u.art = name.lower(), True, ART.get(name, u.art)
        u.hp = u.max_hp = round(u.hp * TOUGH.get(name, 1.3))      # so that one bad turn doesn't lose you the fight
        return u
    return make


def quest_fight(id, name, goal, seed, gang, talk, won, who=None, boss=None, moments=(), look=None, weather=None):
    made = low.wild_fight(id, seed, gang, guest(who) if who else None, boss, look, weather)

    def build(saved=None, party=None):
        b = made.build(saved, party)
        b.protect = who.lower() if who else ""
        b.leader = "boss" if boss else None
        return b
    lost = {**low.LOST, "guest down": (f"{who} was defeated", [])}
    return low.Fight(id, name, goal, build, lambda saved: talk, won, lost, f"You won {name}", False, moments)


# ---- the Old Mill
MILL_TALK = [
    ("wren", "Shh! Get down. They'll see you."),
    ("tarek", "Who are you?"),
    ("wren", "Wren. It's my dad's mill. They turned up on Monday and put us out, and I've been sitting in this hedge ever since."),
    ("freja", "You've been in a hedge since Monday?"),
    ("wren", "I went home for dinner."),
    ("boss", "I can hear you, you know! I don't want to hurt anybody. Take your girl and go home."),
    ("joss", "It's her mill!"),
    ("boss", "And it's the only flour for thirty miles, and I've got forty people up the river who haven't eaten since Sunday. So I'm sorry. But no."),
]
MILL_WON = (
    ("boss", "All right. All right, that's enough. Everybody put it down."),
    ("tarek", "Forty people?"),
    ("boss", "Dana. I drove a school bus, back on Earth. I had forty kids on it the day we got here. They're not kids any more, but they're still mine."),
    ("boss", "We came to this door in the spring and asked to buy flour. He said he didn't serve Earth people, and he shut it."),
    ("wren", "My dad did?"),
    ("boss", "I'm not saying it makes it right."),
    ("wren", "No. It doesn't. But it doesn't make him right, either."),
    ("joss", "How much flour is in there?"),
    ("wren", "Enough for forty. I'll drive the cart myself."),
    ("freja", "And then what will you tell your dad?"),
    ("wren", "I'll write him a letter. From a long way away. Can I come with you?"),
)
MILL_MOMENTS = (
    (("turn", 5), [("wren", "You could have just asked!"), ("boss", "We did!")]),
    (("foes down", 2), [("tarek", "They're fighting like they've nowhere else to go."), ("joss", "Maybe they haven't.")]),
    (("hurt", "boss", .5), [("freja", "You're hurt. You can stop."), ("boss", "I really can't, love.")]),
)
# ---- the Drowned Chapel
CHAPEL_TALK = [
    ("odile", "You're standing on somebody."),
    ("joss", "Sorry!"),
    ("odile", "She won't mind. She was very patient."),
    ("freja", "Are you the one who's been singing out here?"),
    ("odile", "No. That's them. The sea came into the churchyard last spring, and they've been up ever since. I look after the graves. I used to, anyway."),
    ("tarek", "What do they want?"),
    ("odile", "To lie down somewhere dry. I can do that for them, but they have to stop moving first."),
]
CHAPEL_WON = (
    ("odile", "There. Listen."),
    ("joss", "I can't hear anything."),
    ("odile", "No. Isn't it nice?"),
    ("freja", "What will you do now?"),
    ("odile", "I don't know. Nobody's needed me before who could say so. Could I walk with you for a bit?"),
)
CHAPEL_MOMENTS = (
    (("turn", 5), [("odile", "That's Mister Hale. He kept bees."), ("tarek", "Can he hear you?"), ("odile", "I don't know. I talk to him anyway.")]),
    (("foes down", 2), [("odile", "Goodnight. Mind the step."), ("joss", "You say that to all of them?"), ("odile", "Somebody should.")]),
)
# ---- the hunt
HUNT_TALK = [
    ("bryn", "That's him. Old Marrow. I've been after him for nine years."),
    ("joss", "He's the size of a house."),
    ("bryn", "He was smaller when he took my brother."),
    ("freja", "I'm sorry. What was his name?"),
    ("bryn", "Tam. I was supposed to be on watch, and I fell asleep."),
    ("tarek", "That was nine years ago."),
    ("bryn", "It was this morning. It's always this morning. If you've got a whistle, you can try it on him. I don't know if I want you to."),
]
HUNT_WON = (
    ("bryn", "Well. That's that, then."),
    ("joss", "Are you all right?"),
    ("bryn", "I thought I'd feel something. I've thought about it every day for nine years."),
    ("freja", "What was he like? Tam?"),
    ("bryn", "Nobody's asked me that since he died. Sit down. I'll tell you about him."),
)
HUNT_MOMENTS = (
    (("turn", 4), [("bryn", "Don't stand in front of him!"), ("tarek", "Somebody has to!")]),
    (("hurt", "boss", .5), [("bryn", "He's slowing down. He's old. I never thought of him getting old."), ("joss", "Do you want to stop?"), ("bryn", "I don't know.")]),
)
# ---- the Crystal Hollow
CAVE_TALK = [
    ("clive", "Hello? Is that people? Please say you're people."),
    ("joss", "We're people!"),
    ("clive", "Oh, thank God. Clive Webb. I'm a surveyor. I came down here to measure the cave, and then something moved, and I've been up on this rock for two days."),
    ("freja", "You're from Earth."),
    ("clive", "Birmingham. Don't touch the vents, they go off every few minutes. I've timed them. I've had nothing else to do."),
    ("tarek", "What moved?"),
    ("clive", "The statues did."),
]
CAVE_WON = (
    ("clive", "I'd like to go outside now, please."),
    ("joss", "It's that way. Mind your head."),
    ("clive", "I've drawn you a map of the whole cave. It's very accurate. I had two days."),
    ("freja", "Come and eat something first."),
    ("clive", "Do you need a surveyor? I can fix things, too. And I don't want to be on my own again. Not for a while."),
)
CAVE_MOMENTS = (
    (("turn", 3), [("clive", "Vents! Everybody off the vents!"), ("joss", "How long have we got?"), ("clive", "Forty seconds! I'll count!")]),
    (("foes down", 2), [("clive", "There were three of us. The other two ran. I heard it happen."), ("tarek", "Stay behind me, Clive.")]),
)
# ---- the Old Battlefield
GRAVES_TALK = [
    ("joss", "Abel's brother is here somewhere. Third row, he said. There's a tin cup on the stone."),
    ("freja", "There's the cup."),
    ("tarek", "The ground's been dug up. From the inside."),
    ("joss", "That isn't him, is it?"),
    ("freja", "No. That's somebody in armour. Abel's brother was a cook."),
]
GRAVES_WON = (
    ("joss", "His stone's all right. So's the cup."),
    ("tarek", "I'll put the ground back. It won't take long."),
    ("freja", "I'll help you."),
    ("joss", "I'm going to fill this cup. I think Abel would like that."),
)


def _dana(u):
    u.id, u.name, u.art = "boss", "Dana", "soldier_f:red"
    u.hp = round(u.hp * 1.5)
    u.max_hp = u.hp


def _marrow(u):
    u.id, u.name, u.breed = "boss", "Old Marrow", "Bear"
    u.hp = round(u.hp * 2)
    u.max_hp, u.atk, u.size = u.hp, round(u.atk * 1.15), 1.35


Place = low.Place
low.PLACES.update({p.id: p for p in (
    Place("mill", "The Old Mill", (304, 376), "Somebody's taken over the mill. Nobody's asked them why.", look="river", hidden=True, foes=low.GANG, wild=(("Spider", 1), ("Bog Drake", 7)), reward=(120, ("bow1",)),
          fight=quest_fight("mill", "The Old Mill", "Defeat Dana. Keep Wren up.", 11, ("guard", "thrower", "axeman", "cutthroat", "healer", "spearman"), MILL_TALK, MILL_WON, "Wren", _dana, MILL_MOMENTS)),
    Place("chapel", "The Drowned Chapel", (846, 566), "People hear singing out here at night.", look="marsh", hidden=True, foes=low.GANG, weather=FOG,
          wild=(("Zombie", 1), ("Toadstool", 2), ("Bramble", 3), ("Ghoul", 3), ("Bog Drake", 5), ("Wraith", 6)), reward=(160, ("shield2",)),
          fight=quest_fight("chapel", "The Drowned Chapel", "Defeat all enemies. Keep Odile up.", 5, ("Zombie", "Wraith", "Skeleton", "Zombie", "Ghoul", "Skeleton"), CHAPEL_TALK, CHAPEL_WON, "Odile", None, CHAPEL_MOMENTS, weather=FOG)),
    Place("camp", "The Hunters' Camp", (716, 214), "A few tents and a big pot of stew.", "camp", hidden=True),
    Place("hunt", "Marrow's Den", (610, 150), "Bryn's old bear lives up here.", look="pines", hidden=True, foes=("wolf",), wild=(("Bear", 1), ("Spinewolf", 4), ("Minotaur", 8)), reward=(200, ("scarf",)),
          fight=quest_fight("hunt", "Marrow's Den", "Defeat Old Marrow or tame him. Keep Bryn up.", 7, ("Bear", "wolf", "Bear", "wolf", "Spinewolf", "wolf"), HUNT_TALK, HUNT_WON, "Bryn", _marrow, HUNT_MOMENTS)),
    Place("cave", "The Crystal Hollow", (980, 196), "A cave behind the quarry, full of blue light.", look="cave", hidden=True, foes=low.GANG2, wild=(("Scorpion", 1), ("Gargoyle", 1), ("Drake", 6)), reward=(180, ("rod_s",)),
          fight=quest_fight("cave", "The Crystal Hollow", "Defeat all enemies. Keep Clive up.", 9, ("Gargoyle", "Spider", "Scorpion", "Gargoyle", "Spider", "Scorpion"), CAVE_TALK, CAVE_WON, "Clive", None, CAVE_MOMENTS)),
    Place("graves", "The Old Battlefield", (74, 352), "Nobody remembers what they were fighting about.", look="graves", hidden=True, foes=low.GANG, wild=(("Skeleton", 1), ("Zombie", 1), ("Ghoul", 4), ("Wraith", 6), ("Young Black Dragon", 12)), reward=(150, ("shield_s",)),
          fight=quest_fight("graves", "The Old Battlefield", "Defeat all enemies", 4, ("Skeleton", "Wraith", "Skeleton", "Zombie", "Ghoul", "Skeleton"), GRAVES_TALK, GRAVES_WON)),
)})
low.ROADS.update({
    ("town", "mill"): ((360, 420),), ("orchard", "chapel"): ((748, 600),), ("pines", "camp"): ((650, 290),), ("camp", "hunt"): ((668, 160),),
    ("quarry", "cave"): ((922, 250),), ("road", "graves"): ((110, 290),),
})
JOINS = {"mill": "Wren", "chapel": "Odile", "cave": "Clive"}           # guests who stay on once their fight's won

low.QUESTS.update({q.id: q for q in (
    Quest("mill", "The Missing Miller", "nell", "mill", "Go to the Old Mill, north-west of Lowbridge.",
          (("nell", "I've no flour. The miller's never late, and he's a week late. Would you have a look?"),
           ("joss", "We'll go today."),
           ("nell", "Take the path by the river. And if he's just forgotten, tell him he owes Ruth forty loaves.")),
          (("nell", "I've heard. Forty of them, and he shut the door."), ("joss", "He was frightened, I think."), ("nell", "So were they. I've sent the big pot up the river, and I'm going up with it on Sunday. You'll be wanting your money."), ("joss", "Put it in the pot."), ("nell", "Don't be daft. Take it.")), (150, ())),
    Quest("buns", "A Dozen Buns", "ruth", "", "Take Ruth's buns to Abel, and to the hunters past the Pines. Explore the Pines to find them.",
          (("ruth", "I keep making them. I can't seem to stop. Would you take some round for me? They should go to people who'll eat them."),
           ("tarek", "Who would you like to have them?"),
           ("ruth", "Abel never cooks for himself. And there are hunters camped somewhere past the Pines. Find them, would you?")),
          (("ruth", "Did they like them?"),
           ("joss", "Abel had three. The hunters want to know if you'll marry them."),
           ("ruth", "Oh, that's made me laugh. I haven't laughed since. Well. Take the last ones, love. Hugo would've wanted you to have them.")), (60, ("boots",)), steps=("buns abel", "buns bryn")),
    Quest("chapel", "Singing at Night", "ruth", "chapel", "Go to the Drowned Chapel, on the coast past Abel's Orchard.",
          (("ruth", "You'll think I'm silly. There's singing at night, down at the old chapel by the sea."),
           ("freja", "What's silly about that?"),
           ("ruth", "The sea took that chapel last spring. There's nobody there to sing.")),
          (("ruth", "I slept right through last night. What was it?"), ("joss", "Just some people who needed tucking in."), ("ruth", "I'm not going to ask.")), (150, ("veil",)), ("buns",)),
    Quest("graves", "The Tin Cup", "abel", "graves", "Go to the Old Battlefield, past the Lower Road.",
          (("abel", "My brother's buried up at the old battlefield, past the Lower Road. He wasn't a soldier. He was the cook."),
           ("abel", "I could see it from the road yesterday, with these glasses. Somebody's been digging up there. I'm too old to go and shout at them."),
           ("tarek", "We'll shout at them for you.")),
          (("abel", "You filled his cup? What with?"), ("joss", "Your cider."), ("abel", "He hated my cider."), ("joss", "Oh no. I'm sorry."), ("abel", "No, no. It's perfect. He'll be furious.")), (200, ("belt",)), ("mill",)),
    Quest("hunt", "Nine Years", "bryn", "hunt", "Help Bryn find Old Marrow. His den is just past the camp.",
          (("bryn", "You lot look like you can handle yourselves. I'm going up to the den tomorrow, and I'd rather not go alone."),
           ("freja", "What's in the den?"),
           ("bryn", "The bear that killed my brother.")),
          (("bryn", "I went up this morning and put a stone there, for Tam. I should have done that first, nine years ago."), ("joss", "Do you want us to come up with you?"), ("bryn", "Next time. I'd like that.")), (150, ("whistle",)), steps=()),
)})

low.FOLK["camp"] = {
    "bryn": ((("bryn", "If you're here to sell something, the answer's no. If you've brought food, sit down."), ("joss", "We're just looking around."), ("bryn", "Then you can sit near the food.")),
             (("bryn", "There's stew. Don't ask what's in it. I don't know either."),)),
    "hask": ((("hask", "Do you want to know how to tame a beast? Wear it down first. Nobody makes friends when they're winning."),
              ("hask", "Under half its strength, and the less the better. Then the whistle. If it breaks free, try again. They remember you tried."),
              ("joss", "Does it always work?"), ("hask", "I've got seven fingers. What do you think?")),
             (("hask", "Every beast has ground it likes. Fight a wolf in the long grass and you deserve what you get."),)),
}
# things to hand over: quest -> who -> what's said. Each one counts as the step "quest who"
GIVE = {"buns": {
    "abel": (("joss", "Ruth sent these."), ("abel", "Are those the ones with the sugar on top?"), ("joss", "Like snow."), ("abel", "He told me about them, you know. The tall one. He said they'd be worth waiting for."), ("abel", "He was right.")),
    "bryn": (("bryn", "Is that bread? Is that sweet bread?"), ("tarek", "They're from the baker in Lowbridge."), ("bryn", "Hask! Put the stew down! We don't need the stew!"), ("bryn", "You tell that baker that if she ever wants a husband, there are four of us.")),
}}
HANDS = {"buns": "Give buns"}
low.EXPLORE.update({         # what's said, gold, items, and a place it leads to
    "ford": ((("joss", "There's an old boat under the bank. It's been here for years."), ("tarek", "There's something wrapped up in the front of it."), ("freja", "Rope. Good rope, too. And somebody's savings."), ("joss", "Do we take it?"), ("freja", "There's a note. It says, 'If I'm not back by spring, have it.' It's dated six years ago.")), 90, ("rope",), None),
    "orchard": ((("freja", "Look up. There, in the big tree."), ("joss", "Is that a pair of glasses?"), ("tarek", "He's hung up the spare pair. So the tree can see him back, I suppose."), ("joss", "Leave them. There's a basket of apples here with our names on it, though.")), 60, ("charm",), None),
    "pines": ((("joss", "Do you smell that?"), ("tarek", "Smoke. And onions."), ("freja", "There's a path. Somebody's moved the branches to hide it."), ("joss", "Well, now I have to know.")), 40, (), "camp"),
    "quarry": ((("joss", "Somebody's scratched words into the top of that wall."), ("freja", "How did they get up there?"), ("joss", "'Dev's Wall.' And there's a tiny duck next to it."), ("tarek", "That's Wyatt's duck."), ("joss", "He really did it. He climbed it, and he named it."), ("freja", "There's a gap behind the top ledge. I can see blue light.")), 0, ("ring",), "cave"),
    "hill": ((("freja", "Somebody's been here. Look, by the mast."), ("joss", "Three piles of stones. And three bowls."), ("tarek", "That's a long way to walk, for a woman who runs an inn."), ("joss", "She told me she'd put them away."), ("tarek", "There are gloves under the first one. Big ones, with sticky palms. Somebody's mended them."), ("joss", "Put them on, Tarek. He'd want somebody to have a go.")), 0, ("scarf",), None),
    "house": ((("walter", "Take this, if you like. It's my old almanac. I did study it properly once, you know. Forty years of it."), ("joss", "So you could have told the real weather?"), ("walter", "Oh, yes. It was usually rain. Nobody wants to hear that every day."), ("freja", "He's written in the margins. 'If you say it kindly enough, it listens.'")), 0, ("charm",), None),
    "road": ((("tarek", "Rusk's lot were camped behind this wall."), ("joss", "They left in a hurry. There's money under the fire."), ("freja", "That's an odd place to keep it."), ("tarek", "It worked until now.")), 140, (), None),
    "mill": ((("joss", "There's a loose board under the millstone."), ("freja", "Cheese. He's been hiding cheese."), ("tarek", "And his savings. Behind the cheese."), ("joss", "We'll take the coins he owes us and leave the cheese.")), 80, (), None),
    "chapel": ((("freja", "The bell's still up there. You can see it when the tide's out."), ("joss", "There's a box tied under it. It's dry inside."), ("tarek", "Candles, and a veil. Somebody was going to be married here.")), 0, ("veil", "bracelet"), None),
    "cave": ((("joss", "It hums. The whole cave. Put your hand on it."), ("freja", "It's warm."), ("tarek", "I don't like it."), ("joss", "You don't like anything that hums."), ("tarek", "That's correct.")), 0, ("staff_s",), None),
    "graves": ((("joss", "There are two flags on the same pole. They've buried both sides together."), ("freja", "Somebody sensible did that."), ("tarek", "There's a sword here. It's had more care than the flags.")), 0, ("sword2",), None),
    "hunt": ((("joss", "There are boots in here. And a hat, with a name sewn in it. Tam."), ("freja", "Give it to me. I'll take it to her.")), 110, (), None),
})
