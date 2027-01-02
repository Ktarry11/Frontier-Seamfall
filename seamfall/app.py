"""Moves between the title, the menus and the fight."""
import random

import pygame

from . import art, bonds, diorama, endings, lowbridge, names, save, secrets, settings
from .camp import Camp
from .hud import H, W
from .lowbridge import PLACES, Story
from .menus import Controls, Endings, Settings, Title, Wheel
from .party import FOR_WINNING, first_party, new_party
from .screen import Screen
from .window import Window
from .world import Evolving, Card, Choose, Hire, Log, NameIt, OnTheRadio, TheNinth, Shop, Talk, Town, WorldMap


class App:
    def __init__(self, surface=None):
        settings.load()
        self.window = None if surface else Window((W, H), settings.now["fullscreen"])
        self.s = surface or self.window.page
        self.pictures, self._story, self.where = {}, None, "town"
        self.done = False
        self.title()

    @property
    def story(self):
        return self._story

    @story.setter
    def story(self, st):
        """Whoever's playing decides how everybody looks."""
        old, self._story = getattr(self, "_story", None), st
        if st:
            st.dress()
        if st is not old:
            self.pictures.clear()

    @property
    def backdrop(self):
        """The title picture shows whoever you're playing."""
        st = self.story or save.load()
        return self.picture("title", lambda: diorama.Backdrop((W, H), st.part if st else 0))

    def title(self):
        self.scene = Title(self)

    def wheel(self):
        self.scene = Wheel(self)

    def options(self):
        self.scene = Settings(self)

    def controls(self):
        self.scene = Controls(self)

    def endings(self):
        self.scene = Endings(self)

    # ---- the game itself
    def picture(self, name, make):
        """Makes each background once."""
        if name not in self.pictures:
            self.pictures[name] = make()
        return self.pictures[name]

    def new_game(self):
        """You name yourself first. It's a while before you turn up."""
        def go(name):
            names.call(name)
            self.story = Story(first_party())
            self.scene = Choose(self, self.backdrop, "How hard should it be?", [(w + (f", {round(gold * 100 - 100)}% more gold" if gold > 1 else ""), i) for i, (w, *_, gold) in enumerate(settings.HARD)], begin)

        def begin(hard):
            settings.now["hard"] = hard
            settings.save()
            self.fight("ford")
        names.call(names.DEFAULT)
        self.scene = NameIt(self, "What's your name?", "This is you. You come into the story a little later.", names.DEFAULT, go, lambda size: art.face(new_party()[2].unit((0, 0)), size))

    def ending(self, news, found):
        """Walter, and what to do about him."""
        c, still = lowbridge.chapter1, self.view("house")

        def chose(key):
            self.story.talked.add(f"chose {key}")
            endings.mark(key)
            self.keep()
            end = lambda: setattr(self, "scene", Card(self, "End of Chapter 1", "There's more to come.", lambda: self.map(news, found)))
            self.say(still, c.THEN[key] + c.LAST, lambda: setattr(self, "scene", OnTheRadio(self, c.RADIO, c.RADIO_END, lambda: self.say(still, c.AFTER_RADIO, end))))
        self.say(still, c.WALTER, lambda: setattr(self, "scene", Choose(self, still, "What do you tell people?", c.CHOICES, chose)))

    def next_chapter(self, c, news, found):
        """Each chapter starts where the last one ended, and not everybody's coming."""
        first = getattr(c, "FIRST", False)
        if first:                           # this one's already started without you
            c.begin(self.story)
            self.pictures.clear()
            self.keep()

        def go():
            more = c.begin(self.story) if not first else []
            self.keep()
            self.map(news, [*found, *more])
        self.scene = Card(self, *c.TITLE, lambda: self.say(self.view(c.FROM), c.START, go))

    def decide(self, place, news, found):
        """A choice that doesn't end the chapter, but somebody will remember it."""
        title, rows, then = lowbridge.chapter2.ASKS[place]
        c = next(c for c in lowbridge.CHAPTERS if place in c.WORDS)
        still = self.view(place)

        def chose(key):
            more = c.outcome(self.story, key)
            self.keep()
            self.say(still, then[key], lambda: self.night(place, lambda: self.map(news, [*found, *more])))
        self.scene = Choose(self, still, title, rows, chose)

    def night(self, place, then):
        """What's said round the fire afterwards, if anybody has anything to say."""
        fire = lowbridge.chapter4.fire(self.story, place) or lowbridge.chapter5.fire(self.story, place)
        self.say(self.fire(fire), fire, then) if fire else then()

    def last_choice(self, c, news, found):
        """How a chapter ends."""
        st, still = self.story, self.view(c.LAST_FIGHT)

        def chose(key):
            more = c.decide(st, key)
            endings.mark(key)
            self.keep()
            self.say(still, c.after(st, key), lambda: setattr(self, "scene", Card(self, f"End of {c.TITLE[0]}", getattr(c, "TO_COME", "There's more to come."), lambda: self.map(news, [*found, *more]))))
        self.say(still, c.goodbye(st), lambda: setattr(self, "scene", Choose(self, still, "What do you do?", c.choices(st), chose)))

    def name_them(self, some, then):
        """One after another, for every monster that just joined."""
        if not some:
            return then()
        p, *rest = some

        def go(name):
            p.name = name
            self.keep()
            self.name_them(rest, then)
        self.scene = NameIt(self, f"Name your {p.job}", "You can change it at camp.", p.name, go, lambda size: art.face(p.unit((0, 0)), size))

    def resume(self):
        st = save.load()
        if st:
            self.story = st
            self.map()

    def keep(self):
        if self.story.done:
            save.store(self.story)

    def map(self, news=(), found=()):
        for c in lowbridge.CHAPTERS:
            if c.due(self.story):
                return self.next_chapter(c, news, found)
        part = lowbridge.chapter4.next_part(self.story)
        if part:
            return self.next_part(part, news, found)
        self.scene = WorldMap(self, news)
        self.scene.found = list(found)

    def next_part(self, part, news, found):
        """Somebody else's week, somewhere else."""
        def go():
            found.extend(lowbridge.chapter4.turn_to(self.story, part))
            self.keep()
            self.say(self.view(part.at), part.lines, lambda: self.map(news, found))
        found = list(found)
        self.scene = Card(self, part.title, part.text, go)

    def camp(self):
        self.scene = Camp(self, self.story.party)

    def town(self, place="town"):
        st = self.story
        self.where = place
        if place != "town":
            if place not in st.done:
                st.win(place)
                self.keep()
                self.view(place).life.enter()
                if place in lowbridge.chapter2.ARRIVE:
                    return self.say(self.view(place), lowbridge.chapter2.ARRIVE[place], lambda: self.town(place))
            self.scene = Town(self, self.view(place), place)
            return
        still = self.lowbridge()
        if "town" not in st.done:
            st.win("town")
            self.keep()
            still.life.enter()
            return self.say(still, lowbridge.ARRIVE, self.town)
        self.scene = Town(self, still)

    def lowbridge(self):
        st = self.story
        if st.era == 4:
            who = st.people()
            return self.picture(f"town4 {' '.join(who)}", lambda: diorama.town((W, H), 1, ("joss", "tarek", "freja"), who))
        return self.picture(f"town{st.part}", lambda: diorama.town((W, H), st.part))

    def view(self, place):
        """A picture of somewhere, with the three of them in it."""
        late = self.story.era == 4          # and by then it isn't always the same three of you
        squad = [p for p in self.story.party if not p.hired][:3] if late else ()
        if place in diorama.HIGH:           # not everybody's always there
            who = self.story.people(place)
            us = tuple(p.id for p in squad) or ("joss", "tarek", "freja")
            return self.picture(f"view {place} {' '.join(who)} {us}", lambda: diorama.halfway((W, H), who, place, us))
        if late:
            return self.picture(f"view {place} {' '.join(p.id + p.job for p in squad)}", lambda: diorama.view((W, H), place, squad))
        return self.picture(f"view {place}", lambda: diorama.view((W, H), place))

    def fire(self, lines):
        """Your squad round the fire, and always whoever's about to talk."""
        st, says = self.story, {who for who, *_ in lines}
        if not st.part:
            return self.picture("fire", lambda: diorama.Campfire((W, H)))
        who = sorted((p for p in st.party + st.rest if not p.beast), key=lambda p: (p.id not in says, p not in st.party))[:6]
        sky = lowbridge.PLACES[st.at].region == "sky"
        return self.picture(f"fire {sky} " + " ".join(f"{p.id}{p.job}" for p in who), lambda: diorama.Campfire((W, H), who, sky))

    def evolve(self, p):
        """There's no going back, but nobody's ever wanted to."""
        def done():
            self.camp()
            self.scene.who = self.scene.party.index(p)
        old = p.art
        p.evolve()
        self.keep()
        self.scene = Evolving(self, p, old, done)

    def log(self):
        self.scene = Log(self)

    def bond_talk(self, k, n):
        """Two people by the fire."""
        camp = self.scene

        def done():
            self.story.talked.add(f"bond {k} {n}")
            self.keep()
            self.scene = camp
        still = self.fire(bonds.TALKS[k][n])
        self.say(still, list(bonds.TALKS[k][n]), done)

    def explore(self, place):
        """Somebody notices something, and then it's in your bag or on your map."""
        lines = self.story.look(place)[0]

        def done():
            found = self.story.explore(place)
            self.keep()
            self.map(found=found)
        self.say(self.view(place), lines, done)

    def hire(self):
        self.scene = Hire(self, self.view(self.where) if self.where != "town" else self.lowbridge())

    def shop(self):
        st = self.story
        self.scene = Shop(self, self.view(self.where) if self.where != "town" else self.lowbridge())

    def say(self, still, lines, then):
        self.scene = Talk(self, still, lines, then)

    def crossroads(self, place, ask):
        """Something to decide before you go in. It might be a different fight, or no fight at all."""
        st, (lines, title, picks) = self.story, ask
        lines = lines(st) if callable(lines) else lines
        still = self.view(place)

        def chose(key):
            pick = next(p for p in picks if p.key == key)
            told = lowbridge.choices.outcome(st, key)
            self.keep()
            go = (lambda: self.go_by(place, told)) if pick.skip else (lambda: self.fight(place))
            self.say(still, list(pick.then), go) if pick.then else go()
        self.say(still, list(lines), lambda: setattr(self, "scene", Choose(self, still, title, [(p.words, p.key) for p in picks], chose)))

    def go_by(self, place, told):
        """On to the next place, without a fight."""
        st = self.story
        st.win(place)
        st.at = place
        self.keep()
        fire = lowbridge.chapter2.FIRES.get(place) if place == "deck" else lowbridge.chapter4.fire(st, place) or lowbridge.chapter5.fire(st, place)
        on = lambda: self.map(found=told)
        self.say(self.fire(fire), fire, on) if fire else on()

    def looking_back(self, place, then):
        """Something to decide once it's over."""
        lines, title, picks = lowbridge.choices.AFTERWARDS[place]
        still = self.view(place)

        def chose(key):
            pick = next(p for p in picks if p.key == key)
            told = lowbridge.choices.outcome(self.story, key)
            self.keep()
            self.say(still, list(pick.then), lambda: then(told))
        self.say(still, list(lines), lambda: setattr(self, "scene", Choose(self, still, title, [(p.words, p.key) for p in picks], chose)))

    def fight(self, place):
        st = self.story
        ask = lowbridge.choices.open_to(st, place)
        if ask:
            return self.crossroads(place, ask)
        self.place = place
        self.scene = Screen(self.s, leave=self.map if st.done else self.title, fight=lowbridge.stocked(lowbridge.choices.fight_at(st, place), place, st.party, st.part, True, story=st), saved=st.saved, party=st.party, go_on=self.won)

    def wild(self, place, ambush=False):
        """A random fight. It waits there until you win it. Walk into one and it might be an ambush."""
        st = self.story
        self.place = place
        seed = st.trouble.setdefault(place, random.randrange(10 ** 6))
        self.scene = Screen(self.s, leave=self.map, fight=lowbridge.stocked(lowbridge.wild_fight(place, seed), seed, st.party, st.part, False, ambush and seed % 2 == 0, st), saved=st.saved, party=st.party, go_on=self.won)

    def boss(self, place):
        st = self.story
        self.place, self.big = place, st.boss(place)
        self.scene = Screen(self.s, leave=self.map, fight=lowbridge.stocked((secrets.super_fight if isinstance(self.big, secrets.Super) else lowbridge.boss_fight)(self.big, st.party), self.big.name, st.party, st.part, True, story=st), saved=st.saved, party=st.party, go_on=self.won)

    def won(self, saved):
        b, st, place = self.scene.b, self.story, self.place
        big = next((x for x in lowbridge.BOSSES.values() if x.art == b.leader), None) if self.scene.fight.id != "super" else self.big
        first = place not in st.done
        had = {p.id for p in st.party + st.rest}
        found = st.spoils(place, b, first) + (st.beat(big) if big else [])
        new = [p for p in st.party + st.rest if p.id not in had]
        if first and st.part and not any(p.gear for p in st.party) and len(st.party) >= 4 and "secret Stray" not in st.talked:
            st.talked.add("secret Stray")           # with nothing on, and it didn't matter
            st.dress()
            found.append("Secret class: Stray")
        st.talked |= {f"forgot {who}" for who in b.crossed}
        st.win(place)
        st.at = place
        if first and place == "hill":
            st.saved = saved
            st.move_on()
            self.keep()
            self.pictures.pop("title", None)
            return self.say(self.picture("evening", lambda: diorama.evening((W, H))), lowbridge.FRIDAY,
                            lambda: setattr(self, "scene", Card(self, "Chapter 1", "The Lower Road", self.map)))
        news = []
        for p in st.party:
            if p.id in b.earned:
                amount = b.earned[p.id] + FOR_WINNING
                news.append((p.name, amount, p.gain(amount)))
            else:                               # sat this one out
                news.append((p.name, FOR_WINNING // 2, p.gain(FOR_WINNING // 2)))
        for p in st.rest:                   # they train at camp
            p.gain(FOR_WINNING // 2)
        self.keep()
        if first and place == "pines":
            return self.say(self.fire(lowbridge.CAMPFIRE), lowbridge.CAMPFIRE, lambda: self.map(news, found))
        stay = lowbridge.chapter1.STAY.get(place) if first else None
        more = (st.comes(stay) if stay else []) + (lowbridge.AFTER[place](st) if first and place in lowbridge.AFTER else [])
        if more:
            found += more
            self.keep()
        if first and place == "house":
            return self.ending(news, found)
        for c in lowbridge.CHAPTERS:
            if c.LAST_FIGHT in st.done and not any(f"chose {k}" in st.talked for k in c.THEN):
                return self.last_choice(c, news, found)
        if first and place in lowbridge.chapter2.ASKS:
            return self.decide(place, news, found)
        who = lowbridge.side.JOINS.get(place) if first else None
        if who and st.room:
            found.append(st.join(lowbridge.side.person(who, round(sum(p.level for p in st.party) / len(st.party)))))
            self.keep()

        def on(told=()):
            fire = (lowbridge.chapter2.FIRE if place == "steps" else lowbridge.chapter2.FIRES.get(place) or lowbridge.chapter4.fire(st, place) or lowbridge.chapter5.fire(st, place)) if first else None
            go = lambda: self.map(news, [*found, *told])
            by_fire = (lambda: self.say(self.fire(fire), fire, go)) if fire else go
            if first and place == "drop5":      # before anybody says anything
                return setattr(self, "scene", TheNinth(self, lowbridge.chapter5.register(st), lowbridge.chapter5.got_off(st), by_fire))
            self.name_them(new, by_fire)
        if first and place in lowbridge.choices.AFTERWARDS and not (place == "hunt" and b.tamed):
            return self.looking_back(place, on)
        on()

    def quit(self):
        self.done = True

    def flip_full(self):
        settings.now["fullscreen"] = not settings.now["fullscreen"]
        settings.save()
        if self.window:
            self.window.set_full(settings.now["fullscreen"])

    def show(self):
        self.window.show()

    def handle(self, e):
        if self.window:
            e = self.window.event(e)
        if e.type == pygame.QUIT:
            self.done = True
        elif e.type == pygame.KEYDOWN and e.key == pygame.K_F11:
            self.flip_full()
        else:
            self.scene.handle(e)
