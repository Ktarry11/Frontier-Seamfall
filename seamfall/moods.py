"""Which face somebody pulls when they say something.

Anybody with more faces has them in assets/portraits/moods/<who>_<mood>.png. Anybody without keeps the one they've got, so this never has to be right for everybody at once.
Lines that matter are in SAID, and the main people's other lines are in faces.txt. The rest go by how they're written, and if it isn't obvious, nobody pulls a face."""
import functools
import pathlib
import re

MOODS = ("smile", "laugh", "serious", "sad", "cry", "worried", "angry", "shout", "shocked")
FIVE = ("smile", "sad", "worried", "angry", "shocked")          # people who aren't around for long
# the next best thing, for somebody who hasn't got that one
NEAR = {"laugh": ("smile",), "cry": ("sad",), "shout": ("angry",), "worried": ("sad",), "serious": (), "smile": (), "sad": (), "angry": (), "shocked": ("worried",)}

# (who, how the line starts): mood
SAID = {(who, first): mood for who, mood, starts in (
    # the opening
    ("joss", "serious", ("You're the three with the radio", "Nobody. I just don't", "Yes.", "I don't drink with people", "No.", "You're from Earth", "You two walk in front")),
    ("joss", "smile", ("Is that a duck", "Why's it a duck", "One drink. On Friday", "Left path through the pines")),
    # what happened to his family
    ("joss", "serious", ("It's warmer over here", "You didn't do anything", "It was the second week", "I was down at the river", "Four men came up", "They'd decided that he wasn't real", "No. I looked for a year", "I'm just a light sleeper", "I know. Goodnight", "Colin. There were four men", "The same as you did")),
    ("joss", "cry", ("He was called Ned", "I came home soaking wet", "That's Robin", "And Ned, and Alice", "Those are our stairs", "Robin. He was eleven", "It's got sugar on top", "Could I have the button", "Could I have it")),
    ("joss", "sad", ("Then you two walked up to me", "You went back", "It isn't you", "My brother. He was eleven", "I've been standing here hoping", "I only told them about the mast", "No. I just sent them", "I had a Robin as well", "There was flour all down you", "I couldn't be in the same room", "It's only a button", "I know. Some mornings", "Then who'd remember")),
    ("joss", "angry", ("It came off my brother's coat", "I've thought about this for eight years", "'He burned the porridge.'")),
    ("joss", "shocked", ("There wasn't anybody there", "I can't. Tarek, I can't be here", "Is somebody shouting", "Pasang.", "Nell.")),
    ("freja", "sad", ("Oh, Joss", "I walked past that woman", "Joss. That was him", "He's gone back to the far side", "You didn't send them up there")),
    ("freja", "worried", ("You've put your blanket", "It isn't. You've done it every night", "Joss? You've gone white", "Are your family still there")),
    ("freja", "shocked", ("Oh my God", "That was our names", "What have you done to him")),
    ("tarek", "sad", ("Take your boots off", "I don't sleep much", "He was crying, Joss", "I don't understand")),
    ("tarek", "worried", ("Joss. Your hands", "Then don't. Just walk")),
    ("ruth", "sad", ("I was in the loft", "There were ten people up there", "I thought that you couldn't stand")),
    ("ruth", "shocked", ("You know?",)),
    ("ruth", "smile", ("Oh, come here, you daft boy",)),
    ("kieran", "sad", ("It was me", "He had a red hat", "I don't know it. I never asked", "And you've been carrying buckets")),
    ("kieran", "shocked", ("It won't stop", "Yes. I remember all of it", "Nothing. They just stayed there")),
    ("pasang", "sad", ("It's ink", "He writes the names", "Did you ever find them", "I put them on Walter's desk", "If you cross that bridge", "Oh. Oh, no", "Tenzin")),
    ("pasang", "smile", ("Is that my name", "You're out of breath")),
    ("hester", "shocked", ("Be quiet. All of you", "What did he say", "Daniel. What day is it")),
    ("hester", "smile", ("It's gone cold, love",)),
) for first in starts}

GRIEF = re.compile(r"\b(died|dead|killed|drowned|buried|funeral|grave|murder\w*|lost (him|her|them))\b", re.I)
RULES = (
    ("shocked", re.compile(r"^(oh my god|what\?|no\. no|oh, no|oh god)", re.I)),
    ("cry", re.compile(r"\b(i can't stop crying|don't go yet)\b", re.I)),
    ("sad", re.compile(r"\b(i'm (so |truly |really )?sorry\b(?!\?)|i miss|i never got to|i should have)", re.I)),
    ("angry", re.compile(r"\b(how dare|shut up|get out of (the|my) way|don't you (ever|dare|tell me))\b", re.I)),
    ("shout", re.compile(r"^[^.?]*\b(stop|look out|behind you|get down|get up|run|hold on|pull|push|row|now|help)\b[^.?]*!", re.I)),
    ("laugh", re.compile(r"\b(ha ha|haha|that's the funniest)\b", re.I)),
    ("worried", re.compile(r"\b(i don't like (this|that|it)|be careful|are you (all right|hurt)|is (everybody|she|he) (all right|hurt)|you're bleeding|something's wrong|i'm scared|i'm frightened)\b", re.I)),
    ("smile", re.compile(r"^(thank you|good\.|lovely|hello|welcome|that's nice|i'd like that|well done|yes! )|\b(i like (it|that|him|her|you)|glad|brilliant|you daft|wonderful)\b", re.I)),
)


def start(words):
    """How a long line starts, or all of a short one."""
    return words if len(words) < 60 else words[:56].rsplit(" ", 1)[0]


@functools.cache
def picked():
    """{(who, how the line starts): mood} out of faces.txt."""
    out, now = {}, None
    for line in (pathlib.Path(__file__).parent / "faces.txt").read_text(encoding="utf-8").splitlines():
        if m := re.fullmatch(r"\[(\w+) (\w+)\]", line):
            now = m.groups()
        elif line and now:
            out[now[0], line] = now[1]
    return out


def mood(who, words):
    """smile, sad and so on, or None for their normal face."""
    for (one, first), face in SAID.items():
        if one == who and words.startswith(first) and (len(first) > 5 or words == first):
            return face
    if (who, start(words)) in picked():
        return picked()[who, start(words)]
    for face, rule in RULES:
        if rule.search(words):
            return face
    return "serious" if GRIEF.search(words) else None           # nobody grins about that


def best(has, want):
    """The closest face to the one you want. has(mood) says whether there's a picture."""
    return next((m for m in (want, *NEAR.get(want, ())) if has(m)), None) if want else None
