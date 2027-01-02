"""Everything off the main road in Chapter 5: the people on the Ninth while there's still a Ninth, the towns in the sky, and what's hidden up there."""
from . import chapter5, side
from . import lowbridge as low
from .choices import AFTERWARDS, Pick, _ask
from .rules import FOG, WIND
from .scenario import LOOKS_LIKE, SPEAKERS

lived, done = chapter5.lived, lambda p: lambda st: p in st.done
before, since = lambda st: "drop5" not in st.done, lambda st: "drop5" in st.done
# the same people, somewhere else, afterwards
for who in ("bashir", "tomas", "luz", "ansa", "ione", "vael", "theron", "sela"):
    LOOKS_LIKE[f"{who}2"], SPEAKERS[f"{who}2"] = LOOKS_LIKE[who], SPEAKERS.get(who, who.capitalize())
for who, art, job in (("sree", "irrik", "Skylancer"), ("oona", "shaman5", ""), ("hask5", "elder5", ""), ("brother5", "nye", ""), ("pim", "engineer5", ""), ("seller", "merchant5", "Assassin")):
    LOOKS_LIKE[who] = (art, job)
SPEAKERS.update(hask5="Old Hask", brother5="Wend", seller="Corbin", pim="Pim", oona="Oona", sree="Veyr girl")
low.WHEN.update({
    "ostin": lambda st: "chose landed" in st.talked,
    "theron": before, "vael": before, "sela": before, "ione": before,
    "ione2": lambda st: since(st) and "chose lund hidden" not in st.talked, "sela2": since, "bashir2": since, "tomas2": since,
    "luz2": lambda st: since(st) and lived(st, "luz"), "ansa2": lambda st: since(st) and lived(st, "ansa"),
    "orrin": lambda st: since(st) and not lived(st, "luz"),
})
chapter5.NINTH_ONLY.update(("bashir", "tomas", "luz", "ansa", "nye", "corin", "ostin"))

low.FOLK["ninth"] = {
    "bashir": ((("tarek", "Where are you from?"), ("bashir", "Beirut. I had a restaurant. Nine tables."), ("tarek", "Cairo."), ("bashir", "I thought so. You looked at the pipes before you looked at me."),
                ("bashir", "When I was seven, the building next to ours came down in the night. We were under a table for six hours, with my mother's hand over my mouth. So when people here tell me that the floor's going to go, I don't get excited. I cook."),
                ("bashir", "People think that it's courage. I just don't know what else to do with my hands.")),
               (("bashir", "Eat. It's only rice. It's always only rice."),)),
    "tomas": ((("tomas", "I drove a crane, in Valparaíso. Here I drive a winch. It's the same job. You keep heavy things from landing on people."), ("joss", "What's this one for?"), ("tomas", "It holds the bridge. On the day, I'm the one who stands here until everybody's over."),
               ("joss", "How long does it take?"), ("tomas", "One bridge, two at a time, with bags? Fifty minutes. From when the bell starts, they give us thirty. So I need another bridge, or I need twenty minutes, or I need a hundred people to not be here.")),
              (("tomas", "Fifty minutes. I've timed it with sacks."),)),
    "luz": ((("luz", "I ring the bell. It's the only job on the ring that pays. If I hear the stone crack, I start, and I don't stop until everybody's over."), ("joss", "And then what do you do?"), ("luz", "Then I run. It's two minutes and fifty seconds from here to the bridge. I do it every morning, before my dad's up."),
             ("joss", "Does he know that you practise?"), ("luz", "No. He'd want to know why I thought that I needed to.")),
            (("luz", "Two minutes and forty-eight, today."),)),
    "ansa": ((("ansa", "This is our third house. We were on the Eleventh, and then we were on the Tenth. Corin built the first one himself. It took him nine years. It took them four minutes."), ("joss", "I'm sorry."),
              ("ansa", "When they let the Tenth go, they gave us a form to fill in. It asked us what we'd lost, and it had three lines."), ("corin", "I'm not doing it again."), ("ansa", "He says that. He said it the last time, too."), ("corin", "I mean it, Ansa.")),
             (("ansa", "He's sitting in the doorway. He's been there since breakfast."),)),
    "nye": ((("nye", "I've got eighty places, and three hundred and twelve people. They send me the list, and I read it out. I don't write it. I always tell people that, and it's never once made anybody feel better."), ("tarek", "How do they choose?"),
             ("nye", "Children under ten, and one parent. Then anybody who can mend something. After that, it's done by lot. It's very fair. I wish that it wasn't. I'd know who to shout at.")),
            (("nye", "I could read it to you. You're not on it. I'm sorry. I did look."),)),
    "ostin": ((("ostin", "They took it off above the knee. Your friend did it. She did it very well."), ("joss", "I'm the one who told him to land."), ("ostin", "I know you are. I saw you. You looked me right in the face."),
               ("ostin", "I worked on that dock for eleven years. They don't need a man who can't climb. So I've been moved out here. I'd like you to remember that, when you're looking at their list.")),
              (("ostin", "How fast do you think I can get over that bridge?"),)),
}
low.FOLK["aurelion"] = {
    "theron": ((("joss", "Have you ever been out to the Ninth?"), ("theron", "Once. I'd written a speech. There was a man there who gave me a bowl of rice before I could start, and I sat down and ate it, and then I went home. I've still got the speech."),
                ("theron", "I don't go any more. I found that I couldn't do my job afterwards, and somebody has to do it.")),
               (("theron", "Will you come to the concert? No. I don't suppose that you will."),)),
    "vael": ((("vael", "I'm off duty. You don't have to look at me like that. Did they find you somewhere to sleep?"), ("joss", "On somebody's floor."), ("vael", "I've got a spare room. I haven't told anybody. You're meant to tell them, if you've got a spare room."),
              ("vael", "I've started to write it down twice. It's my brother's. He's on patrol, up by the high rocks. I keep thinking, it's only one room.")),
             (("vael", "It's only one room."),)),
    "ione": ((("ione", "I teach the little ones. They play a game, in the yard. One of them's the bell, and the rest have to get across before she stops. They fight about who gets to be the bell."), ("joss", "Do you stop them?"), ("ione", "I did, at first. They're very quick, now.")),
             (("ione", "I've left the lamp on."),)),
    "sela": ((("sela", "You're admiring the hedge. It's four hundred years old. There's a lake behind it. You can't see it from here, of course, that's what the hedge is for."), ("tarek", "How big's the lake?"),
              ("sela", "I've never thought about it. I learned to swim in it. My husband's ashes are in it."), ("sela", "I do know what's happening on the Ninth. I've sent blankets. I don't know what else I could do.")),
             (("sela", "I've sent some more blankets."),)),
    "ione2": ((("ione", "Anna asked me why there are people sleeping in the concert hall. I said that their house fell down. She said, 'Did Papa know?'"), ("freja", "What did you tell her?"), ("ione", "I said yes. I thought that somebody in this house ought to start.")),
              (("ione", "She's been drawing you. She wants to know if you've really got hands that big."),)),
    "sela2": ((("sela", "They're sleeping in my music room. I said that they could have eleven. Twenty-six came."), ("sela", "There's a little boy who won't go near the window. I thought that he was being difficult. Then I worked it out."),
               ("sela", "I keep wanting to ask somebody when they'll be gone, and then I hear myself.")),
              (("sela", "I've had the piano moved. It takes up as much room as a family."),)),
    "orrin": ((("orrin", "I still unlock it in the mornings. I sweep the steps. There's a girl's name on the third one, somebody's cut it in. I sweep round that."),), (("orrin", "I keep listening for him walking about upstairs."),)),
}
low.FOLK["eyrie"] = {
    "kesk": ((("kesk", "You're light on your feet, for something that can't fly. Sit down. Not there. That was my son's."), ("joss", "What was he called?"), ("kesk", "You don't get a name until you've flown. That's the rule. I made a speech about it once. I said that it was good for them."),
              ("kesk", "I had one picked out. I can't tell it to anybody. I've never told my wife.")),
             (("kesk", "I'm still thinking about it. It's a long way down there."),)),
    "oona": ((("oona", "I sing the storms in. It used to be that we'd sing them for the city, and they'd catch the lightning, and there was enough for everybody's lamps. My great-grandmother went down there every spring. They gave her tea."), ("joss", "Why did it stop?"),
              ("oona", "One year she was ill, and nobody else wanted to go. And nobody came up to ask if she was all right. It wasn't a war. People always want to hear that it was a war.")),
             (("oona", "I know the song for it. I've never had anybody to sing it to."),)),
    "hask5": ((("hask5", "I'm too old to carry anything. So I sit on the eggs. It's an honour. That's what they told me."), ("tarek", "How many are there?"), ("hask5", "Nineteen. There used to be a hundred, every spring. It's the height. We've been sinking too, you know, only we did it without telling anybody.")),
              (("hask5", "Keep your voice down. That one's nearly ready."),)),
}
low.FOLK["memory"] = {
    "quill": ((("quill", "There are nine of us. When I came, there were sixty. Nobody's shut us down. They just stopped sending anybody new, and then we got old. It's a very polite way of closing a place."), ("joss", "Do you ever want to leave?"),
               ("quill", "I did leave. I was forty. I got as far as the bridge, and a woman asked me what I did. I opened my mouth, and I realised that I couldn't ever tell anybody. So I came back.")),
              (("quill", "I thought I'd feel better, now that you know. I don't. But it's nice to have somebody to talk to."),)),
    "brother5": ((("brother5", "I copy out the lists. Everybody who was on the Eleventh. Everybody who was on the Tenth. I do one page a day."), ("tarek", "What for?"), ("brother5", "Paper only lasts about two hundred years. If somebody doesn't copy them, then it happened to nobody.")),
                 (("brother5", "I've left some room at the end."),)),
    "pim": ((("pim", "I mend the clocks. They all stopped on the same day, eight years ago, for about a minute. Then they all started again."), ("joss", "When the worlds joined."), ("pim", "Yes. Only, they've done it twice more since. Last month it was nearly an hour. I haven't told the others.")),
            (("pim", "It's twenty to four. I think."),)),
}


low.FOLK["aurelion"].update({
    "bashir2": ((("bashir", "They've given me a kitchen. It's got a window, and eleven kinds of salt. I burned the rice. I've never burned rice in my life."),), (("bashir", "Eat. You have to eat something."),)),
    "tomas2": ((("tomas", "I don't sleep. I lie there, and I'm holding the winch. My hands do it by themselves."),), (("tomas", "Don't sit with me if you're going to be kind about it."),)),
    "luz2": ((("luz", "People keep thanking me. There's a woman here who was at the far end. She had a light on. She said that her sister was just behind her."), ("joss", "You couldn't have got to her."), ("luz", "I could have rung it for one more minute. You were the one who took my hand off it."),
              ("luz", "I know why you did it. My dad cries every time he looks at me. I'd have done it for him, too. I just don't know what I'm supposed to do with it.")),
             (("luz", "Two minutes and fifty seconds. I still wake up and run it."),)),
    "ansa2": ((("ansa", "He's put it up. It doesn't go anywhere. It's just a door, leaning on a wall in a concert hall. He opens it for people."), ("joss", "How is he?"), ("ansa", "He asked me what colour I'd like the kitchen. He's seventy-nine. He's going to build me another one.")),
              (("ansa", "Mind the step, he'll say. There isn't a step."),)),
})
low.GOODS.update(aurelion=("sword_h", "staff_h", "robe_h", "weight"), eyrie=("spear_v", "bow_v", "light_v", "feather"), memory=("tome_m", "mace_m", "heavy_m"))

Place, quest_fight = low.Place, side.quest_fight


def _add(id, name, pos, text, seed, gang, talk, won, who=None, boss=None, moments=(), look="skyrock", weather=None, wild=chapter5.SKY, reward=(0, ())):
    low.PLACES[id] = Place(id, name, pos, text, look=look, weather=weather, foes=low.GANG2, wild=wild, hidden=True, reward=reward, region="sky",
                           fight=quest_fight(id, name, f"Keep {who} alive" if who else "Defeat all enemies", seed, gang, talk, won, who, boss, moments, look, weather))


side.PEOPLE.update(Irrik=(side.somebody("Irrik", "m", "Skylancer"), "Skylancer"))
side.ART["Irrik"] = "irrik"
side.TOUGH["Irrik"] = 2.0
LOOKS_LIKE["irrik"] = ("irrik", "Skylancer")

_add("tenth5", "What's Left of the Tenth", (520, 640), "One corner of it never fell. Things live on it now.", 5, ("harpy", "stormhawk", "skate", "harpy", "stormhawk", "skate"), [
    ("tomas", "That's the winch house. It's the only bit that stayed up. Nobody's been back."),
    ("joss", "There's writing on the wall."),
    ("tarek", "It's names. Somebody's done them in chalk. I make it thirty-one."),
    ("tomas", "That was me. I had the winch on that one, too. Did you think that I'd only just started?"),
    ("tomas", "They nest in the chain. Keep them off me, and I can have it out in ten minutes."),
], (
    ("tomas", "It's out. It's heavier than I remember."),
    ("tarek", "Give me the other end."),
    ("tomas", "If I'd had two on the night, I'd have got them all. I knew that then. I asked for one. They told me that there was a form."),
), moments=((("turn", 5), [("tomas", "It's rusted in! Somebody hit it! Hit it again!")]),), weather=WIND, reward=(520, ("fists6",)))
_add("seller5", "The Man Who Sells Places", (700, 236), "There's a queue outside. Everybody in it has sold something.", 7, ("cutthroat", "thrower", "axeman", "hexer", "guard", "healer"), [
    ("seller", "One at a time, please. It's forty gold for a place on the list. I can do you a family for a hundred."),
    ("joss", "They're not real. We've seen the list. None of these people are on it."),
    ("seller", "No. I know that."),
    ("tarek", "They've stopped packing. They think that they've got somewhere to go. When that bell rings, they're going to walk up to a gate with a bit of paper in their hands."),
    ("seller", "And for three weeks, they've slept. You haven't seen them, before they get it, and after. I've given them the only good three weeks that they'll ever have. What did you give them?"),
    ("seller", "I've got four men and a cash box. I'd rather that you went away."),
], (
    ("seller", "It's all there. I haven't spent any. I was going to get my mother in, on the Fourth. She's ninety. She's on the Eighth."),
    ("joss", "Then you know how long the stairs take her."),
    ("seller", "Yes. That's why I needed it to be a lot of money."),
), look="skycity", weather=FOG, reward=(300, ()))
_ask(AFTERWARDS, "seller5", [
    ("seller", "You'll tell them, then. You'll go back there, and you'll tell them that it's only paper."),
    ("tarek", "There are fifty-two of them, Joss. Some of them have sold their beds."),
], "What do you do with the money?",
    Pick("Give it all back, and tell them", "places told", (
        ("joss", "It's forty gold each. I'm sorry. It isn't real. None of them were."),
        ("woman5", "I told my son that we were going to have a window."),
        ("joss", "I know. I'm sorry. You need to pack a bag."),
    ), "The Ninth", True, "You gave them their money back, and took away their window.", lean={"truth": 2}),
    Pick("Use it to get his mother out", "places mother", (
        ("joss", "What floor's she on?"),
        ("seller", "Why?"),
        ("tarek", "Because we're going to carry her down. And then you're going to go back to the Ninth with us, and you're going to say it to them yourself."),
        ("seller", "They'll kill me."),
        ("tarek", "No. They'll ask you for their beds back. It's worse."),
    ), "Corbin", True, "You carried his mother down nine flights of stairs.", lean={"stay": 2}))
_add("nest5", "The Last Nest", (110, 116), "Nineteen eggs, and something that wants them.", 4, ("stormhawk", "harpy", "stormhawk", "Storm Eagle", "harpy", "stormhawk"), [
    ("irrik", "They know that it's going. They can smell it. They'd never have come this close, when we were higher up."),
    ("tarek", "Can't you move the eggs?"),
    ("irrik", "You can't, for the last ten days. They stop if you move them. So we have to stay here, and it has to stay up, and that's all there is to it."),
    ("joss", "Then we'll stay here."),
], (
    ("irrik", "Listen. No, listen. Put your ear on it."),
    ("joss", "It's knocking."),
    ("irrik", "It'll be a week, still. It's just telling us that it's there."),
), "Irrik", look="veyr", weather=WIND, reward=(620, ("spear6",)))
_add("vault5", "The Locked Floor", (1196, 226), "The bottom floor of the library. It's been making a noise.", 8, ("ironhound", "drone", "ironhound", "colossus", "drone", "ironhound"), [
    ("quill", "They were made to guard it. Nobody's ever told them to stop. I used to throw them a book now and then, to keep them busy."),
    ("joss", "What's down here?"),
    ("quill", "The songs. All of the ones from before. There's one for three voices, and nobody knows what the third one sounded like. It's so low that it isn't written in notes. It's only got a drawing of a foot."),
], (
    ("quill", "This is it. That's the city's part, and that's the Veyr's. And there's the foot."),
    ("tarek", "It's not a foot. It's a beat. You'd feel it through the floor. It's how you'd keep time, if you were all pulling on the same chain."),
    ("quill", "I've looked at that for fifty years. I thought that it was a signature."),
), look="skylib", reward=(620, ("mace6",)))
_add("kitchen5", "A Kitchen", (1222, 414), "It's one room of somebody's house. It's been floating up here for years.", 6, ("harpy", "skate", "stormhawk", "skate", "harpy", "stormhawk"), [
    ("freja", "Stop. Wait. I know that door."),
    ("joss", "How can you know it?"),
    ("freja", "I painted it. It's called Morning Blue. We had an argument about it in the shop."),
    ("tarek", "There's something nesting on the roof, Freja. Let us go first."),
    ("freja", "It's got my boots by the mat."),
], (
    ("freja", "There's the pot. He did put it on. Look, it's gone hard in the bottom."),
    ("joss", "Do you want to take it?"),
    ("freja", "No. I don't think so. I just wanted to see how big the room was. I've had it so much bigger."),
    ("tarek", "Do you want us to wait outside?"),
    ("freja", "No. Come in. Sit down. There are two chairs. I'll stand."),
), look="skyrock", weather=WIND, reward=(900, ("staff6",)))
low.LANDMARK.update(tenth5=("winch",), seller5=("store_sky",), nest5=("nest",), vault5=("orrery",), kitchen5=("cottage_brick",))
low.SKIES.update(nest5="dusk", vault5="night", kitchen5="dusk", tenth5="dusk")
low.ROADS.update({("ninth", "tenth5"): ((440, 612),), ("aurelion", "seller5"): ((736, 300),), ("eyrie", "nest5"): ((150, 146),), ("memory", "vault5"): ((1160, 180),), ("lancers5", "kitchen5"): ((1140, 410),)})
chapter5.settle(("tenth5", "seller5", "nest5", "vault5", "kitchen5"))

Quest = side.Quest
low.QUESTS.update({q.id: q for q in (
    Quest("winch5", "A Second Winch", "tomas", "tenth5", "Get the winch off what's left of the Tenth, before the Ninth goes.",
          (("tomas", "There's a winch on the corner that stayed up, when the Tenth went. If I had that, I could put another bridge down. It'd only be planks. It'd be fifteen minutes off the time."), ("tarek", "I'll help you carry it."), ("tomas", "I wasn't going to ask. I've been not asking since you got here.")),
          (("tomas", "It's in. I've tried it with the sacks. Thirty-four minutes."), ("joss", "You need thirty."), ("tomas", "I know what I need. Yesterday it was fifty. Let me have today.")), (420, ("fists6",))),
    Quest("door5", "Thirty Kilos", "ansa", "", "Ask Bashir, Tomás and Nye to give up some of what they're allowed to carry.",
          (("ansa", "He'll go, if he can take the door. It's off the first house. It's the only thing we've got left of it. But it's thirty kilos, and we're only allowed ten each."), ("corin", "I'm not going anywhere without my door."), ("ansa", "He means that he's frightened. He's never said so in his life, so he says 'door'.")),
          (("ansa", "He's wrapped it in a sheet. He's got it by the bed, in case it's in the night."), ("corin", "Who gave up their kilos?"), ("joss", "Everybody that we asked."), ("corin", "Tell them it's a good door. Tell them I'll put it up where they can all use it.")), (300, ("belt",)), (), ("door5 bashir", "door5 tomas", "door5 nye")),
    Quest("places5", "Places for Sale", "bashir", "seller5", "Find out who's selling places on the list, somewhere in Aurelion. Do it before the Ninth goes.",
          (("bashir", "There are people here who've stopped packing. They've each got a piece of paper. They won't show it to me, they only smile. I've seen that smile. My uncle had it, when a man sold him a visa."), ("joss", "Where did they get it?"), ("bashir", "In the city. He's very nice, they all say. He asked after their children.")),
          (("bashir", "They're packing. Nobody's speaking to you, I'm afraid. I'd keep out of the kitchen tonight."), ("bashir", "I'm grateful. Somebody ought to say it, and it won't be them.")), (400, ("ring",))),
    Quest("blankets5", "Good Wool", "sela2", "", "Take a blanket to Bashir, and one to Tomás.",
          (("sela", "They're good wool. I had them for the guests. I can't carry them over there myself. I got as far as the door, and somebody looked up, and I came home."), ("joss", "I'll take them."), ("sela", "Would you not say who they're from?")),
          (("sela", "Did they say anything?"), ("joss", "Tomás asked me who'd sent it. I said that I didn't know."), ("sela", "Thank you."), ("sela", "I think I'll go over there tomorrow. I'll take the good cups.")), (500, ("veil",)), (), ("blankets5 bashir2", "blankets5 tomas2")),
    Quest("eggs5", "Nineteen Eggs", "kesk", "nest5", "Guard the last nest with Irrik, west of the Aerie.",
          (("kesk", "My son won't tell you, so I will. There are nineteen eggs on that rock, and he's been sitting up with them by himself. He's nineteen years old. He thinks that if he sleeps, they'll go."), ("tarek", "We'll take a turn."), ("kesk", "You'd do that? You don't even like heights.")),
          (("kesk", "He slept for eleven hours. His mother went in twice to see if he was breathing."), ("kesk", "I've thought about it. Forty of us will be there when your bell rings. I said that we'd never ask them for anything. I didn't say what we'd do if they asked us.")), (700, ("light6",))),
    Quest("song5", "The Third Voice", "quill", "vault5", "Go down to the locked floor with Quill, east of the library.",
          (("quill", "I'd like to hear something, before I go. There's a song on the bottom floor. I can't get past the dogs."),),
          (("quill", "We tried it last night. There are nine of us. Wend did the Veyr part, with a comb. We all stamped."), ("quill", "And something stamped back. I'm not being fanciful. Pim's clocks fell off the wall.")), (700, ("robe6",))),
)})
side.GIVE["door5"] = {
    "bashir": (("joss", "Could you leave ten kilos behind? It's for Corin's door."), ("bashir", "That's my big pot. I've had that pot since the day that we got here. It fed everybody, the first winter."), ("bashir", "Nadia's been telling me for years that it's too big. Take it out of my ten, before I change my mind.")),
    "tomas": (("tomas", "Ten kilos? That's my tools."), ("joss", "You could say no."), ("tomas", "I built nothing in my life that anybody would carry up a stair. He built a house with his hands three times. Put the spanner back. I'll keep the spanner.")),
    "nye": (("nye", "I've only got the register. It's nine kilos. It's everybody who's ever lived on this ring."), ("joss", "I can't ask you for that."), ("nye", "No. But I know it by heart. I've read it out often enough. Go on. Let him have his door.")),
}
side.HANDS["door5"] = "Ask about the door"
side.GIVE["blankets5"] = {
    "bashir2": (("joss", "Somebody's sent you this."), ("bashir", "It's good wool. It smells of roses. Who sends a blanket, and doesn't put their name on it?"), ("freja", "I knew somebody who did.")),
    "tomas2": (("tomas", "Who's it from?"), ("joss", "I don't know."), ("tomas", "You're a bad liar. Leave it there. No, there. On her chair.")),
}
side.HANDS["blankets5"] = "Give a blanket"
low.EXPLORE.update({
    "dock5": ((("tarek", "There's a bag caught on the chain. It's one of ours. It must have gone over when we landed."), ("joss", "There's a clock in it. It's stopped."), ("tarek", "It weighs about a pound.")), 400, (), None),
    "chain5": ((("joss", "There's a feather, stuck in the crack. It's tiny. It's still got the fluff on it."),), 0, ("bracelet",), None),
    "weigh5": ((("orrin", "He keeps a drawer. I shouldn't show you. It's everything that people have brought him, to ask how much it weighs."), ("joss", "There's a shoe. There's a violin string. There's a letter."), ("orrin", "He always offers to give it back. They never want it.")), 520, (), None),
    "roost5": ((("tarek", "They've cut something into the rock. It's the same all the way up. Three lines, and a circle on top of them."), ("joss", "It's three people, carrying something."), ("tarek", "One of them's a lot bigger than the other two.")), 300, ("rope",), None),
    "archive5": ((("joss", "There's a letter that hasn't been opened. It's from the Stone Watch. It's dated the day after."), ("tarek", "After they'd been cut loose?"), ("joss", "It says, 'We've received your letter.' That's all. 'We've received your letter, and we'll wait.'")), 0, ("charm",), None),
    "drop5": ((("joss", "The bell's still hanging there. On our side. It must have swung over with the last of the chain."), ("tarek", "Somebody's tied the clapper up, so that it can't ring.")), 0, ("scarf",), None),
    "gate5": ((("tarek", "There's a list stuck up by the door. It isn't one of theirs. It's in crayon."), ("joss", "'People who can sleep in my room.' There are fourteen names on it."), ("tarek", "She's put herself at the bottom.")), 0, ("drawing",), None),
    "eighth5": ((("joss", "You can see the bottom of the lake, now. There's a boat. There's a wedding ring. There's about a hundred years of coins."), ("tarek", "People threw them in for luck.")), 1100, (), None),
    "under5": ((("freja", "Somebody's written on the inside of the arm. It's very small. 'Is anybody there?'"), ("tarek", "There's another one. And another. They go all the way round."), ("joss", "Who answered?"), ("tarek", "Nobody did.")), 0, ("belt",), None),
    "lancers5": ((("joss", "What's that, out there? It's too square to be a rock."), ("tarek", "It's got a door."), ("freja", "It's got a blue door.")), 300, (), "kitchen5"),
    "spire5": ((("joss", "He left his coat. There's a bit of paper in the pocket. It's the list. It's the six hundred."), ("freja", "Somebody's rubbed one out, and written it in again. It's been done so many times that there's a hole."), ("joss", "'Maia.'")), 900, (), None),
})


chapter5.settle(("tenth5", "seller5", "nest5", "vault5", "kitchen5"))
