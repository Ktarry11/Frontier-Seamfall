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
    pair("salvador", "tarek"): (
        (("salvador", "You check the ropes every night. I've seen you."), ("tarek", "Somebody should."), ("salvador", "I check them after you. And then Inigo checks them after me. He's twenty-six, and he's been doing it since he was eighteen."), ("tarek", "Has anything ever been wrong with them?"), ("salvador", "Never. That's how you know that we're doing it right.")),
        (("tarek", "You lost twenty-one of them."), ("salvador", "Who told you that?"), ("tarek", "Nobody. You had forty. You lay the table for forty, and then you put some of it back."), ("salvador", "I have a letter for each of their mothers. I've written them all. I rewrite them when I think of something better."), ("tarek", "I'd like to hear about them. If you ever want to."), ("salvador", "Sit down. This could take all night.")),
    ),
    pair("joss", "maren"): (
        (("joss", "Is Lowbridge on your map?"), ("maren", "It is. It's all in pencil, which is good. I only use ink when a place is gone."), ("joss", "Could you put the bakery on it? And Nell's?"), ("maren", "I've got both. What's the field at the back?"), ("joss", "That's where I learned to swim. It floods."), ("maren", "'Field. Floods. Joss swam here.' There. If it goes, somebody will know.")),
        (("maren", "You never ask me how long we've got."), ("joss", "Do you know?"), ("maren", "I've got a number. I've done it six different ways, and I keep getting the same one."), ("joss", "Then don't tell me. Not tonight. Is it enough time for breakfast?"), ("maren", "Yes. It's enough for that."), ("joss", "Then I'll make pancakes.")),
    ),
    pair("freja", "jory"): (
        (("jory", "You delivered babies. Before."), ("freja", "Four hundred and twelve."), ("jory", "Inês had Bea in our kitchen, in a snowstorm. There was only me. I've skinned a lot of rabbits, and I fainted."), ("freja", "Everybody faints. What matters is which way they fall."), ("jory", "I fell on the cat."), ("freja", "Was the cat all right?"), ("jory", "She's never forgiven me.")),
    ),
    pair("bastian", "tarek"): (
        (("bastian", "You hold your shield too low."), ("tarek", "I've got short friends."), ("bastian", "Hm. That's a better reason than any they gave me."), ("tarek", "What was your daughter's name?"), ("bastian", "Elin. She lives with my sister. She doesn't talk much, and she won't go through a door first."), ("tarek", "We'll write to her tomorrow. I'll help you."), ("bastian", "What would I say?"), ("tarek", "That you're eating.")),
    ),
    pair("freja", "lucan"): (
        (("lucan", "Why do you always give me the biggest piece?"), ("freja", "You eat as if somebody's going to take it off you."), ("lucan", "Somebody usually did."), ("freja", "Then have mine as well."), ("lucan", "He used to do that. He'd cut the bread and give me his. Was that a lie, do you think?"), ("freja", "No. I think that he meant it. That's what makes it so hard."), ("lucan", "I'd rather he'd been horrible.")),
    ),
    pair("freja", "hester"): (
        (("hester", "I buried him on Tuesday. Properly, up on the hill. He still looked thirty-nine."), ("freja", "How are you?"), ("hester", "I'm forty-seven. I'd got so used to being older than him. I told him all the news. It took me two hours, and then I didn't know what to do with my hands."), ("freja", "Mine do that. I knit. I'm terrible at it."), ("hester", "Show me. Oh, love. What is that meant to be?"), ("freja", "A sock."), ("hester", "Give it here.")),
    ),
    pair("hugo", "wyatt"): (
        (("wyatt", "You snore."), ("hugo", "I don't snore. I breathe with confidence."), ("wyatt", "There was a bear last night. It heard you and it left."), ("hugo", "Then you're welcome!"), ("wyatt", "I've actually got used to it. I couldn't sleep at the inn. Too quiet."), ("hugo", "I'll stand outside your door next time.")),
        (("hugo", "If you could have one thing from home, what would it be?"), ("wyatt", "Coffee. Bad coffee, from a petrol station, at five in the morning, on the way to a wall."), ("hugo", "I'd have my sister laughing at me."), ("wyatt", "I laugh at you."), ("hugo", "You do. It helps.")),
    ),
    pair("hugo", "oliver"): (
        (("oliver", "Hugo, can you read that sign?"), ("hugo", "Of course! It says 'Lowbridge'."), ("oliver", "It says 'Beware of the dog'."), ("hugo", "Ah."), ("oliver", "How long have you needed glasses?"), ("hugo", "I was a goalkeeper, Oliver. Please don't tell anybody."), ("oliver", "I'll make them very small.")),
        (("hugo", "I'm wearing them. Look."), ("oliver", "What do you think?"), ("hugo", "You've got freckles!"), ("oliver", "I've always had freckles."), ("hugo", "Eight years, and you didn't say!")),
    ),
    pair("oliver", "wyatt"): (
        (("wyatt", "What did you write about me today?"), ("oliver", "That you fell in the river."), ("wyatt", "I didn't fall. I checked how deep it was."), ("oliver", "I put that in, too. I wrote, 'He says he was checking how deep it was.'"), ("wyatt", "Your dad's going to think I'm an idiot."), ("oliver", "He's going to love you.")),
        (("oliver", "Do you think it's wrong, that I'm writing to him? He might not be there any more."), ("wyatt", "I talk to Dev all the time. He's definitely not there."), ("oliver", "Does he answer?"), ("wyatt", "He says I've tied this knot wrong. And I have, look. So who knows?")),
    ),
    pair("tarek", "freja"): (
        (("freja", "You're bleeding."), ("tarek", "It's not much."), ("freja", "You said that last time, and I could see your elbow."), ("tarek", "You could always see my elbow."), ("freja", "I could see the inside of it. Sit down."), ("tarek", "Yes."), ("freja", "You could try ducking."), ("tarek", "If I duck, it hits you.")),
        (("tarek", "You're still awake."), ("freja", "So are you."), ("tarek", "I was counting who's asleep. It helps me."), ("freja", "How many did you get to?"), ("tarek", "Everybody except you."), ("freja", "I can't sleep until I've checked on you all. You keep being awake, so I can't finish."), ("tarek", "Then we're stuck."), ("freja", "We are. Budge up. I've brought the blanket.")),
        (("freja", "When this is finished, what will you do?"), ("tarek", "I thought I might open a place to eat. Small. Six tables."), ("freja", "Who'll do the cooking?"), ("tarek", "I will. I'm good at it. Nobody's ever let me show them."), ("freja", "Seven tables."), ("tarek", "Why seven?"), ("freja", "I'll need somewhere to sit."), ("tarek", "I'd already counted yours.")),
    ),
    pair("tarek", "joss"): (
        (("joss", "How do you stand there like that, and let them hit you?"), ("tarek", "I don't let them. I just don't move."), ("joss", "What's the difference?"), ("tarek", "About an hour, the next morning."), ("joss", "Could you teach me?"), ("tarek", "No. You're fast. I'll teach you to stand behind me.")),
        (("tarek", "You were born here."), ("joss", "In Lowbridge. Over the bakery. I'd never met anybody from Earth until I was grown up, and then there were thousands of you, all in one morning."), ("tarek", "Were you frightened?"), ("joss", "You were all crying. My mum made tea, and I carried it round. She didn't stop for four days."), ("tarek", "Somebody gave me tea that morning. A woman. I've never forgotten it."), ("joss", "Did she have flour on her?"), ("tarek", "All down one side."), ("joss", "She had it on everything.")),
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
        (("joss", "Do you remember all of them? The people you've taken up?"), ("pasang", "Every name."), ("joss", "How many is that?"), ("pasang", "Two hundred and six. And two cousins."), ("joss", "What happened to your cousins?"), ("pasang", "Same rope. Same day. I don't say those two out loud."), ("joss", "You don't have to."), ("pasang", "I know. That's why I'm telling you.")),
    ),
    pair("sophia", "joss"): (
        (("sophia", "You say 'around' when you mean 'about'."), ("joss", "Is that wrong?"), ("sophia", "No. Nobody in Lowbridge does it, though. Who did you get it from?"), ("joss", "My gran. She came from over the sea."), ("sophia", "Then that's a piece of her, and you carry it about all day long."), ("joss", "You mean around."), ("sophia", "I do, yes.")),
    ),
    pair("sophia", "freja"): (
        (("sophia", "Can I ask you something unfair?"), ("freja", "Go on."), ("sophia", "If somebody's dying, and they ask you if they'll be all right, what do you say?"), ("freja", "I say, 'I'm here.'"), ("sophia", "That isn't an answer."), ("freja", "It's true, though. And it's what they were asking."),),
    ),
    pair("sophia", "pasang"): (
        (("pasang", "You hit very hard, for somebody who reads."), ("sophia", "You apologised every time you hit me. I counted. Eleven."), ("pasang", "Was it too many?"), ("sophia", "It was very distracting. I nearly said 'not at all' and dropped my staff.")),
        (("sophia", "You've got ink on your sleeve."), ("pasang", "I write to my son."), ("sophia", "That's nice. What do you tell him?"), ("pasang", "That I'm eating well."), ("sophia", "Is that all?"), ("pasang", "He worries.")),
    ),
}
