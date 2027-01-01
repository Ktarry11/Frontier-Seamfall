"""The rest of Chapter 1: over the pass, and up to the house at the end of the signal.

Nobody in here is wicked. Pasang shuts the pass because people die on it. Sophia pulls the mast down because it isn't true.
Saoirse guards the door because it helps. They're all a bit right."""
from . import lowbridge as low
from .party import EVERY, HEROES
from .rules import FOG
from .scenario import LOOKS_LIKE
from .skills import STRIP
from .terrain import HOMES

LOOKS_LIKE["walter"] = ("walter", "")


OTHERS = {}             # people with a name and a reason who wear their class's outfit: who -> (name, art)


def leader(u, id, job, hp):
    """Turns the first enemy into somebody with a name, a class, and a reason."""
    h, j = HEROES.get(id), EVERY[job]
    level = u.level
    u.id, u.name, u.job, u.art, u.portrait = id, h.name if h else OTHERS[id][0], job, id if h else OTHERS[id][1], id if h else ""
    u.hp = u.max_hp = round((j.hp + 3 * level) * hp)
    u.atk, u.mag = round((j.atk + level * .8) * .82), round((j.mag + level * .8) * .9)
    u.dfn, u.res, u.speed, u.move, u.climb, u.trait, u.home = j.dfn, j.res, j.speed, j.move, j.climb, j.trait, HOMES[job]
    u.skills = tuple(s for need, s in j.skills if need <= max(4, min(16, level)))[-7:]


def guest(id):
    def make(level, at):
        p = HEROES[id].person(level)
        u = p.unit(at)
        u.guest = True
        u.hp = u.max_hp = round(u.hp * 1.3)      # so that one bad turn doesn't lose you the fight
        return u
    return make


def chapter_fight(id, name, goal, seed, gang, talk, won, moments, who, job, hp=1.7, second=None, along=None, look="snow", mast=0, weather=None, betrayal=(), traitor=None, friend=None, others=None):
    made = low.wild_fight(id, seed, gang, guest(along) if along else None, None, look, weather)

    def build(saved=None, party=None):
        b = made.build(saved, party)
        foes = b.side("foe")
        leader(foes[0], who, job, hp)
        if second:
            leader(foes[2], *second)
        for i, more in (others or {}).items():
            leader(foes[i], *more)
        b.leader, b.protect = who, along or ""
        if betrayal:
            level = round(sum(u.level for u in b.side("squad")) / len(b.side("squad")))
            b.traitor = HEROES[traitor].person(level).unit((0, 0)), HEROES[friend].person(level).unit((0, 0))
        if mast:
            # the mast goes somewhere that nobody has to walk through
            def clear(p):
                x, y = p
                near = [(x + dx, y + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx or dy) and b.inside((x + dx, y + dy))]
                return not b.at(p) and not b.tile(p).solid and len(near) == 8 and not any(b.tile(q).solid for q in near)
            spots = [(x, y) for y in range(1, b.d // 2 + 1) for x in range(1, b.w - 1) if clear((x, y))]
            at = min(spots, key=lambda p: (sum(abs(p[0] - f.pos[0]) + abs(p[1] - f.pos[1]) for f in foes), p))
            b.tile(at).kind = "mast"
            b.mast, b.copper, b.max_copper = at, mast, mast
            for f in [f for f in foes if f.id not in (who, second and second[0])][:2]:
                f.role, f.skills = "strip", (*f.skills, STRIP)
        else:
            b.mast = None
        return b
    name_of = HEROES[along].name if along else ""
    lost = {**low.LOST, "guest down": (f"{name_of} was defeated", []), "mast down": ("The mast came down", [])}
    return low.Fight(id, name, goal, build, lambda saved: talk, won, lost, f"You won {name}", False, moments, betrayal)


# ---- the Snow Gate
PASS_TALK = [
    ("pasang", "Your pace is wrong."),
    ("joss", "Sorry?"),
    ("pasang", "You'll be sweating by the ridge and freezing by dark. Go home, please. The pass is closed."),
    ("tarek", "Who closed it?"),
    ("pasang", "I did."),
    ("freja", "We're following the radio."),
    ("pasang", "Everybody who comes up here is following the radio. Eleven of them, this winter. I carried nine back down."),
    ("joss", "What happened to the other two?"),
    ("pasang", "I'm still looking."),
    ("joss", "Three of our friends died for this. We're not turning round."),
    ("pasang", "Then I'll turn you round. I'm sorry. I'm very tired of carrying people."),
]
PASS_MOMENTS = (
    (("turn", 4), [("pasang", "Slow your breathing. You won't get enough air up here."), ("joss", "We're in a fight!"), ("pasang", "Yes. That's when it matters.")]),
    (("hurt", "pasang", .5), [("freja", "You know the way. You could take us!"), ("pasang", "I used to take people up. Nineteen seasons. Here, I only ever bring them down.")]),
)
PASS_WON = (
    ("pasang", "All right. Sit down. Drink some water, all of you. Slowly."),
    ("freja", "Are you hurt?"),
    ("pasang", "No. I'm embarrassed. It passes."),
    ("pasang", "I was a guide, on Earth. In nineteen years I never once stopped somebody who'd made up their mind. I only told them how to do it without dying."),
    ("joss", "Would you tell us?"),
    ("pasang", "I'll do better than that. You'll walk behind me, you'll walk slowly, and you'll put that hat on."),
    ("joss", "And the other two? The ones you're looking for?"),
    ("pasang", "Mina and Tom. If they got over, they'll have gone to the next mast. So that's where we'll ask."),
)
# ---- the Second Mast
MAST_TALK = [
    ("sophia", "Stop there, please. I'd like to finish a sentence before anybody hits anybody."),
    ("joss", "You're pulling down the mast."),
    ("sophia", "Yes."),
    ("tarek", "Is somebody paying you?"),
    ("sophia", "A man with a book offered. I told him I'd do it for nothing."),
    ("freja", "Why?"),
    ("sophia", "I was an interpreter, on Earth. Fourteen years of sitting in a glass box, listening to people's voices. I know what somebody sounds like when they're reading, and when they're remembering, and when they're making it up."),
    ("sophia", "He's making it up. There's no weather in Halifax. There's just a man somewhere, being kind."),
    ("joss", "You can't know that."),
    ("sophia", "I can. And people leave their children to go and find him. So it's coming down, and they'll hate me for it, and they'll stay at home."),
    ("gunnar", "I told her somebody would come. I said that we should talk to them first."),
]
MAST_MOMENTS = (
    (("turn", 4), [("pasang", "Is Mina here?"), ("sophia", "She's in the tent, with a cough. She's all right."), ("pasang", "Thank you."), ("sophia", "You could stop, now that you know that."), ("pasang", "I promised these ones, too.")]),
    (("hurt", "sophia", .5), [("joss", "What if you're wrong?"), ("sophia", "Then I've hurt a lot of people for nothing. I think about that every day. Don't you?")]),
    (("foes down", 2), [("gunnar", "We can still stop this! Nobody's been killed yet!"), ("tarek", "Then leave the mast alone!"), ("gunnar", "That's not up to me!")]),
)
MAST_WON = (
    ("sophia", "Leave it up, then. One of us is right, and I honestly hope it's you."),
    ("joss", "Come with us. You can ask him yourself."),
    ("sophia", "I've had that conversation in my head so many times. I always win."),
    ("gunnar", "Go. I'll stay with Mina and make soup. Real soup, with beer in it."),
    ("pasang", "And Tom?"),
    ("sophia", "He went on, two weeks ago. There's a house, up at the end of the ridge. He said he'd wave."),
    ("gunnar", "And be careful on the road. There are some young ones from Earth out there who've decided that this isn't a real place. They killed a shepherd for his coat. I found them eating his lunch, and they were joking about it."),
    ("freja", "Joking?"),
    ("gunnar", "They weren't cruel. That was the worst thing. They were like children with a toy. One of them asked me what I was worth."),
    ("joss", "Did they have a cart with them?"),
    ("gunnar", "A cart? No. Why?"),
    ("joss", "No reason. It was a long time ago."),
    ("joss", "If you're right about the radio, then Hugo and Wyatt and Oliver..."),
    ("freja", "Don't. Not yet. Let's go and see."),
)
# ---- the house at the end
HOUSE_TALK = [
    ("saoirse", "Ah, no. No, no. That's close enough."),
    ("sophia", "Is he in there?"),
    ("saoirse", "He is. He's having his tea, and he'll be having it in peace."),
    ("joss", "We only want to talk to him."),
    ("saoirse", "I know what you want. You want to know if it's real. Then you'll go home and tell everybody."),
    ("saoirse", "I've twenty-two young ones down in the valley. Every morning they stop messing for two whole minutes and listen to the weather. It's the only time they're ever quiet. You're not taking that off them."),
    ("sophia", "Even if it isn't true?"),
    ("saoirse", "I'd one lad who got it into his head that none of this was real. None of us. He set light to the shed, with two little ones asleep in it, to see what would happen. He was eleven, and he wasn't even angry."),
    ("freja", "Were they hurt?"),
    ("saoirse", "We got them out. Do you know what fixed it? The weather. He thought, nobody would bother dreaming up drizzle. He's in goal for me now."),
    ("saoirse", "Eleven of them have nobody. That voice is the only thing in their day that's the same as it was before the worlds joined. So no. Even if it isn't true."),
    ("tarek", "We've come a long way. We're going in."),
    ("saoirse", "You're going through me, then. I'm sorry. I don't want to do this."),
]
HOUSE_MOMENTS = (
    (("turn", 4), [("saoirse", "I don't want to hurt you! Just go home!"), ("freja", "Then move!"), ("saoirse", "I can't! I gave them my word!")]),
    (("hurt", "saoirse", .5), [("joss", "Three people died trying to meet him! They were my friends!"), ("saoirse", "What were their names?"), ("joss", "Hugo. Wyatt. Oliver."), ("saoirse", "Then I'm sorry. I really am. But I've still got to stand here.")]),
)
HOUSE_WON = (
    ("saoirse", "Grand. That's me done. That's the bad knee, as well."),
    ("freja", "Let me look at it."),
    ("saoirse", "In a minute. Go on in, so. But knock first. He's easily startled."),
)
WALTER = [
    ("walter", "Oh! Hello. Did you knock? I had the kettle on."),
    ("joss", "It's you. You're the man on the radio."),
    ("walter", "I suppose I am. Walter. You've come a long way. Everybody has."),
    ("sophia", "Is it real? The weather?"),
    ("walter", "No, love."),
    ("walter", "I lived in Halifax for fifty-one years. When we all turned up here, I had a radio, and nobody to talk to. So one morning I said what the weather might be doing at home. It was only for company."),
    ("walter", "Then somebody answered. She was crying. She asked me if it would be nice in the park on Saturday. What was I meant to say?"),
    ("tarek", "So you've done it every day for eight years."),
    ("walter", "I look out of the window, and I think about home, and I make it nice when I can."),
    ("freja", "You said three names, one night. Hugo, Wyatt and Oliver."),
    ("walter", "That one wasn't mine. It was on my desk in the morning, in very neat black ink. I thought somebody wanted them to have a mention. I haven't slept well since I heard."),
    ("joss", "One of them wanted to meet you. Wyatt. He listened every single day. He said that if there wasn't a way home, he'd still like to shake your hand."),
    ("walter", "I'd have liked that."),
    ("joss", "I could do it for him."),
    ("tarek", "Take your time. Both of you."),
    ("freja", "Oliver wrote a journal for his dad. His dad's blind. He wanted to read it to him when he got home."),
    ("walter", "Well, I've got a transmitter, and there's nothing on after the weather. I could read him a page a night. Just in case it gets there."),
    ("joss", "And Hugo was in goal when it happened. He never found out if he saved the penalty."),
    ("walter", "Then that's the football results, isn't it? He saved it."),
    ("saoirse", "So that's him. Now, what are you going to tell everybody?"),
]
CHOICES = (("Tell people the truth", "truth"), ("Keep Walter's secret", "secret"))
THEN = {
    "truth": [
        ("joss", "They should know. They can decide for themselves if they want to keep listening."),
        ("walter", "They'll be angry with me."),
        ("sophia", "Some of them will. I'll stand next to you."),
        ("saoirse", "I think you're wrong. But you'd better let me tell my lot. I'll do it after the match."),
    ],
    "secret": [
        ("joss", "It isn't ours to tell."),
        ("sophia", "I think that's a mistake."),
        ("joss", "You might be right."),
        ("sophia", "I'll keep it. I won't like it, but I'll keep it."),
        ("saoirse", "Thank you. You've no idea. Well, you do. That's why you said it."),
    ],
}
LAST = [
    ("walter", "You'll stay for the six o'clock, won't you? I only ever read it to the wall."),
    ("freja", "Of course we will."),
    ("walter", "Sit anywhere. Now, where did I put my glasses?"),
    ("saoirse", "Walter. The radio's on."),
    ("walter", "It can't be, love. I'm the one who does it, and I'm standing here."),
]
# then the radio talks, and it isn't him. {names} is everybody you've got, whatever you've called them
RADIO = ("Good evening.", "This isn't Walter.", "Last night you slept behind the long wall, out of the wind.", "{you} took the second watch. He burned the porridge, and nobody minded.", "There are {many} of you.")
RADIO_END = ("I'd hate to have to read these out again.", "Please turn round.")
AFTER_RADIO = [
    ("tarek", "Turn it off."),
    ("walter", "It is off. It isn't even plugged in."),
    ("freja", "That was our names. That was all of our names."),
    ("joss", "There wasn't anybody there last night. I was on watch. I'd have seen them. There was only us."),
    ("sophia", "He wasn't making it up. I know what that sounds like. He was reading. Somebody's written all of that down for him."),
    ("saoirse", "Who'd know about the porridge?"),
    ("walter", "There's a sheet of paper on my desk. It wasn't there when I got up to look for my glasses. The ink's still wet."),
    ("pasang", "It's getting dark. We should go."),
]
# what people at home say afterwards, once
AFTER = {
    "nell": {"truth": (("nell", "So he makes it all up."), ("joss", "All of it. I'm sorry, Nell."), ("nell", "Don't be. I've had it on all morning. It's going to be nice for the park.")),
             "secret": (("nell", "Did you find him?"), ("joss", "We did."), ("nell", "And?"), ("joss", "He says hello. And it's sunny until four."), ("nell", "They'd have liked that."))},
    "ruth": {"truth": (("ruth", "I cried, and then I was cross, and then it was time for the weather and I put it on anyway."), ("ruth", "He read out something new last night. It was about an onion. I laughed so much that I burned a tray."), ("joss", "That's one of Oliver's."), ("ruth", "Will you have a bun? You never do. Eight years, and you've never had a single one."), ("joss", "I'm not hungry, Ruth. Thank you.")),
             "secret": (("ruth", "He read out something new last night, after the weather. It was about an onion. I laughed so much that I burned a tray."), ("joss", "That's one of Oliver's."), ("ruth", "I know, love. I could tell. Will you have a bun? You never do. Eight years, and you've never had a single one."), ("joss", "I'm not hungry, Ruth. Thank you."))},
    "maud": {k: (("maud", "Did you see him? The hat?"), ("joss", "Not yet. We'll keep looking."), ("maud", "He'll have found somebody to talk to. He once took four hours to buy a stamp.")) for k in ("truth", "secret")},
    "abel": {k: (("abel", "I've put the radio out in the orchard. The trees like it."), ("joss", "Did they say so?"), ("abel", "They look happier. I can see that now.")) for k in ("truth", "secret")},
}

Place = low.Place
low.PLACES.update({p.id: p for p in (
    Place("pass", "The Snow Gate", (486, 116), "The only way north. Somebody's closed it.", look="snow", foes=low.GANG, wild=(("Ram", 1), ("Spinewolf", 3), ("Gargoyle", 6), ("Wraith", 7)), reward=(150, ("scarf",)),
          fight=chapter_fight("pass", "The Snow Gate", "Defeat Pasang", 6, ("guard", "thrower", "axeman", "lookout", "spearman", "healer"), PASS_TALK, PASS_WON, PASS_MOMENTS, "pasang", "Juggernaut", 1.1)),
    Place("mast", "The Second Mast", (306, 100), "You can see the top of it from the pass.", look="snow", foes=low.GANG, wild=(("Ram", 1), ("Spinewolf", 3), ("Gargoyle", 6), ("Wraith", 7)), weather=FOG, reward=(200, ("staff2",)),
          fight=chapter_fight("mast", "The Second Mast", "Defeat Sophia before the mast comes down", 8, ("fire", "axeman", "guard", "cutthroat", "spearman", "healer"), MAST_TALK, MAST_WON, MAST_MOMENTS,
                              "sophia", "Mage", 2.0, ("gunnar", "Oathbearer", 1.2), None, mast=8)),
    Place("house", "The House on the Ridge", (132, 122), "There's a light in the window.", look="snow", foes=low.GANG, wild=(("Ram", 1), ("Spinewolf", 3), ("Gargoyle", 6), ("Wraith", 7)), reward=(300, ("sword2", "robe2")),
          fight=chapter_fight("house", "The House on the Ridge", "Defeat Saoirse. Keep Sophia up.", 3, ("guard", "thrower", "spearman", "healer", "axeman", "cultist"), HOUSE_TALK, HOUSE_WON, HOUSE_MOMENTS, "saoirse", "Skylancer", 1.9, None, "sophia")),
)})
low.ROADS.update({("hill", "pass"): ((440, 160),), ("pass", "mast"): ((396, 84),), ("mast", "house"): ((220, 94),)})
STAY = {"pass": "pasang", "house": "sophia"}         # who joins you for good, and when
