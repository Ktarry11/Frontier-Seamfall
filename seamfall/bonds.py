"""People who fight next to each other get closer. That helps in fights, and gives them something to talk about at camp."""
STEPS = (10, 26, 48)            # points for each level
BONUS = .05                     # extra damage for each level, next to each other
HEARTS = ("", "Friendly", "Close", "Inseparable")


def pair(a, b):
    return "|".join(sorted((a, b)))


def level(points):
    return sum(points >= s for s in STEPS)


# pair -> what they say at each level. Not every pair has something for each.
TALKS = {
    pair("tarek", "freja"): (
        (("freja", "You're bleeding."), ("tarek", "It's not much."), ("freja", "You said that last time, and I could see your elbow."), ("tarek", "You could always see my elbow."), ("freja", "I could see the inside of it. Sit down."), ("tarek", "Yes."), ("freja", "You could try ducking."), ("tarek", "If I duck, it hits you.")),
        (("tarek", "You're still awake."), ("freja", "So are you."), ("tarek", "I was counting who's asleep. It helps me."), ("freja", "How many did you get to?"), ("tarek", "Everybody except you."), ("freja", "I can't sleep until I've checked on you all. You keep being awake, so I can't finish."), ("tarek", "Then we're stuck."), ("freja", "We are. Budge up. I've brought the blanket.")),
        (("freja", "When this is finished, what will you do?"), ("tarek", "I thought I might open a place to eat. Small. Six tables."), ("freja", "Who'll do the cooking?"), ("tarek", "I will. I'm good at it. Nobody's ever let me show them."), ("freja", "Seven tables."), ("tarek", "Why seven?"), ("freja", "I'll need somewhere to sit."), ("tarek", "I'd already counted yours.")),
    ),
    pair("tarek", "joss"): (
        (("joss", "How do you stand there like that, and let them hit you?"), ("tarek", "I don't let them. I just don't move."), ("joss", "What's the difference?"), ("tarek", "About an hour, the next morning."), ("joss", "Could you teach me?"), ("tarek", "No. You're fast. I'll teach you to stand behind me.")),
        (("tarek", "You were born here."), ("joss", "In Lowbridge. Over the bakery. I'd never met anybody from Earth until I was grown up, and then there were thousands of you, all in one morning."), ("tarek", "Were you frightened?"), ("joss", "You were all crying. I made tea. It took me four days to stop making tea."), ("tarek", "Somebody gave me tea that morning. I've never forgotten it."), ("joss", "I don't think it was me."), ("tarek", "No. But thank you.")),
    ),
    pair("freja", "joss"): (
        (("joss", "Does it hurt you, when you heal people?"), ("freja", "No. It's like remembering a word. It's on the tip of your tongue, and then you've got it."), ("joss", "What's the word?"), ("freja", "It's different every time. Yours was 'biscuit'."), ("joss", "You healed me with a biscuit?"), ("freja", "It worked, didn't it?")),
        (("freja", "You never say their names."), ("joss", "Whose?"), ("freja", "Joss."), ("joss", "I told them to take the left path. I drew it on the table, in beer. If I'd said there was nothing up there, they'd have gone home."), ("freja", "Would they?"), ("joss", "No. Hugo would've gone to look at the nothing."), ("freja", "Say that again. I'd like to have met him.")),
    ),
    pair("pasang", "freja"): (
        (("pasang", "You gave your gloves to the boy with the bow."), ("freja", "He was cold."), ("pasang", "Now you're cold, and he's lost one of them."), ("freja", "Are you telling me off?"), ("pasang", "No. I'm giving you my spare pair. That's me telling you off."),),
    ),
    pair("pasang", "tarek"): (
        (("pasang", "You walk well."), ("tarek", "Thank you."), ("pasang", "You talk a lot less than people do on day four, too."), ("tarek", "What do people do on day four?"), ("pasang", "They tell you who they really are. Usually it's about food."), ("tarek", "I'd like some lamb."), ("pasang", "There it is.")),
    ),
    pair("pasang", "joss"): (
        (("joss", "Do you miss it? Your mountains?"), ("pasang", "I miss my son. He's twenty now. He'll be taller than me."), ("joss", "I'm sorry."), ("pasang", "When I see a good mountain, I tell him about it. Out loud. People think I'm praying."), ("joss", "What did you tell him about this one?"), ("pasang", "That it's a nice little hill.")),
    ),
    pair("sophia", "joss"): (
        (("sophia", "You say 'around' when you mean 'about'."), ("joss", "Is that wrong?"), ("sophia", "No. Nobody in Lowbridge does it, though. Who did you get it from?"), ("joss", "My gran. She came from over the sea."), ("sophia", "Then that's a piece of her, and you carry it about all day long."), ("joss", "You mean around."), ("sophia", "I do, yes.")),
    ),
    pair("sophia", "freja"): (
        (("sophia", "Can I ask you something unfair?"), ("freja", "Go on."), ("sophia", "If somebody's dying, and they ask you if they'll be all right, what do you say?"), ("freja", "I say, 'I'm here.'"), ("sophia", "That isn't an answer."), ("freja", "It's true, though. And it's what they were asking."),),
    ),
    pair("sophia", "pasang"): (
        (("pasang", "You hit very hard, for somebody who reads."), ("sophia", "You apologised every time you hit me. I counted. Eleven."), ("pasang", "Was it too many?"), ("sophia", "It was very distracting. I nearly said 'not at all' and dropped my staff.")),
    ),
}
