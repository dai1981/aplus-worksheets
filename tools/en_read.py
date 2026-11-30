# -*- coding: utf-8 -*-
"""
Reading, dialogues and situations (what do you say?) for English as a foreign language.
English texts here; instructions and situation descriptions from the language pack (P.t("sit_<id>")).
"""
from sci_common import item
from en_core import GIRLS, BOYS, TOWNS, AP, BL, cap

PETS = ["a dog", "a cat", "a rabbit", "a hamster", "two guinea pigs", "a budgie", "a tortoise", "three goldfish"]
COLS = ["blue", "green", "red", "yellow", "purple", "orange", "black", "pink"]
FOODS = ["pizza", "pasta", "chips", "pancakes", "curry", "burgers", "spaghetti", "fish fingers", "sushi", "tacos"]
NOTFOOD = ["fish", "carrots", "mushrooms", "tomatoes", "cheese", "eggs", "beans", "broccoli"]
SPORTS = ["play football", "play tennis", "play basketball", "play hockey", "go swimming", "do judo", "play volleyball", "go riding", "do gymnastics"]
INSTR = ["the guitar", "the piano", "the drums", "the violin", "the flute", "the trumpet"]
AGES = ["nine", "ten", "eleven", "twelve", "thirteen"]


def rd(P, text, q):
    return "%s<span class='pas'>%s</span>%s" % (P.t("read"), text, q)


class Read:
    def __init__(self, R, P):
        self.R = R
        self.P = P

    def _mk(self, q, a, pool, e):
        wr = [w for w in dict.fromkeys(pool) if w.lower() != a.lower()]
        self.R.shuffle(wr)
        if len(wr) < 3:
            return None
        return item(q, a, wr[:3], e)

    # ------------------------------------------------------------ 1. profile (Klasse 3–5)
    def profile(self):
        R = self.R

        def f():
            girl = R.random() < 0.5
            n = R.choice(GIRLS if girl else BOYS)
            he = "she" if girl else "he"
            age, town, pet, col = R.choice(AGES), R.choice(TOWNS), R.choice(PETS), R.choice(COLS)
            food, nf, sport = R.choice(FOODS), R.choice(NOTFOOD), R.choice(SPORTS)
            sib = R.choice(["a brother", "a sister", "two brothers", "a sister and a brother", "no brothers or sisters"])
            sibs = "I’ve got %s." % sib if sib != "no brothers or sisters" else "I haven’t got any brothers or sisters."
            text = ("Hi! My name is %s. I’m %s years old and I live in %s. %s I’ve also got %s. My favourite colour is %s. "
                    "I love %s, but I don’t like %s. After school I often %s." % (n, age, town, sibs, pet, col, food, nf, sport))
            k = R.randrange(7)
            if k == 0:
                return self._mk(rd(self.P, text, "How old is %s?" % n), "%s is %s." % (cap(he), age), ["%s is %s." % (cap(he), a) for a in AGES], self.P.t("rd_e", s="I’m %s years old." % age))
            if k == 1:
                return self._mk(rd(self.P, text, "Where does %s live?" % n), "In %s." % town, ["In %s." % t for t in TOWNS], self.P.t("rd_e", s="I live in %s." % town))
            if k == 2:
                return self._mk(rd(self.P, text, "What pet has %s got?" % n), cap(pet) + ".", [cap(p) + "." for p in PETS], self.P.t("rd_e", s="I’ve also got %s." % pet))
            if k == 3:
                return self._mk(rd(self.P, text, "What is %s%ss favourite colour?" % (n, AP)), cap(col) + ".", [cap(c) + "." for c in COLS], self.P.t("rd_e", s="My favourite colour is %s." % col))
            if k == 4:
                return self._mk(rd(self.P, text, "What doesn%st %s like?" % (AP, n)), cap(nf) + ".", [cap(food) + "."] + [cap(x) + "." for x in NOTFOOD], self.P.t("rd_e", s="I don’t like %s." % nf))
            if k == 5:
                from en_core import s3
                return self._mk(rd(self.P, text, "What does %s often do after school?" % n), "%s %s." % (cap(he), s3(sport)), ["%s %s." % (cap(he), s3(x)) for x in SPORTS], self.P.t("rd_e", s="After school I often %s." % sport))
            st = ["%s lives in %s." % (n, town), "%s is %s years old." % (n, age), "%s likes %s." % (n, food), "%s has got %s." % (n, pet)]
            good = R.choice(st)
            other_town = R.choice([t for t in TOWNS if t != town])
            other_age = R.choice([a for a in AGES if a != age])
            other_pet = R.choice([p for p in PETS if p != pet])
            wr = ["%s lives in %s." % (n, other_town), "%s is %s years old." % (n, other_age), "%s likes %s." % (n, nf), "%s has got %s." % (n, other_pet)]
            return self._mk(rd(self.P, text, "Which sentence is true?"), good, wr, self.P.t("rd_true"))
        return f

    # ------------------------------------------------------------ 2. day / routine (Klasse 4–6)
    def routine(self):
        R = self.R

        def f():
            n = R.choice(GIRLS + BOYS)
            he = "she" if n in GIRLS else "he"
            up = R.choice(["half past six", "seven o’clock", "quarter past seven", "quarter to seven"])
            br = R.choice(["toast", "cereal", "eggs", "porridge", "a banana"])
            how = R.choice(["by bus", "by bike", "on foot", "by car", "by train"])
            lunch = R.choice(["in the canteen", "at home", "in the classroom"])
            aft = R.choice(["plays football", "goes swimming", "does homework", "meets friends", "practises the piano", "walks the dog"])
            bed = R.choice(["nine o’clock", "half past nine", "ten o’clock", "half past eight"])
            text = ("%s gets up at %s. %s has %s for breakfast. Then %s goes to school %s. %s has lunch %s. "
                    "After school %s %s. In the evening %s watches TV. %s goes to bed at %s." %
                    (n, up, cap(he), br, he, how, cap(he), lunch, he, aft, he, cap(he), bed))
            k = R.randrange(6)
            UPS = ["half past six", "seven o’clock", "quarter past seven", "quarter to seven", "eight o’clock"]
            if k == 0:
                return self._mk(rd(self.P, text, "When does %s get up?" % n), "At %s." % up, ["At %s." % x for x in UPS], self.P.t("rd_e", s="%s gets up at %s." % (n, up)))
            if k == 1:
                return self._mk(rd(self.P, text, "How does %s get to school?" % n), cap(how) + ".", [cap(x) + "." for x in ["by bus", "by bike", "on foot", "by car", "by train"]], self.P.t("rd_e", s="%s goes to school %s." % (cap(he), how)))
            if k == 2:
                return self._mk(rd(self.P, text, "What does %s have for breakfast?" % n), cap(br) + ".", [cap(x) + "." for x in ["toast", "cereal", "eggs", "porridge", "a banana", "pancakes"]], self.P.t("rd_e", s="%s has %s for breakfast." % (cap(he), br)))
            if k == 3:
                return self._mk(rd(self.P, text, "What does %s do after school?" % n), cap(he) + " " + aft + ".", [cap(he) + " " + x + "." for x in ["plays football", "goes swimming", "does homework", "meets friends", "practises the piano", "walks the dog"]], self.P.t("rd_e", s="After school %s %s." % (he, aft)))
            if k == 4:
                return self._mk(rd(self.P, text, "Where does %s have lunch?" % n), cap(lunch) + ".", [cap(x) + "." for x in ["in the canteen", "at home", "in the classroom", "in the park"]], self.P.t("rd_e", s="%s has lunch %s." % (cap(he), lunch)))
            return self._mk(rd(self.P, text, "When does %s go to bed?" % n), "At %s." % bed, ["At %s." % x for x in ["nine o’clock", "half past nine", "ten o’clock", "half past eight", up]], self.P.t("rd_e", s="%s goes to bed at %s." % (cap(he), bed)))
        return f

    # ------------------------------------------------------------ 3. holiday email, past tense (Klasse 6–7)
    def holiday(self):
        R = self.R
        PLACES = [("Cornwall", "the beach", "surfing"), ("Scotland", "a castle", "hiking"), ("Wales", "the mountains", "climbing"),
                  ("London", "the British Museum", "a boat trip on the Thames"), ("Dublin", "a music festival", "a bike tour"),
                  ("the Lake District", "a lake", "kayaking"), ("Brighton", "the pier", "sailing")]

        def f():
            n = R.choice(GIRLS + BOYS)
            place, sight, act = R.choice(PLACES)
            wx = R.choice([("sunny", "hot"), ("rainy", "wet"), ("windy", "cold"), ("cloudy", "cool")])
            food = R.choice(["fish and chips", "a cream tea", "pancakes", "a huge burger"])
            days = R.choice(["three", "five", "seven", "ten"])
            day = R.choice(["Monday", "Tuesday", "Wednesday", "Thursday"])
            text = ("Hi Lisa, we arrived in %s on %s and we are staying here for %s days. On the first day it was %s, "
                    "so we visited %s. Yesterday we went %s – it was great! In the evening we had %s. See you soon, %s" %
                    (place, day, days, wx[0], sight, act if act.endswith("ing") else "on " + act, food, n))
            text = text.replace("went a ", "went on a ")
            k = R.randrange(5)
            if k == 0:
                return self._mk(rd(self.P, text, "Where is %s on holiday?" % n), "In %s." % place, ["In %s." % p[0] for p in PLACES], self.P.t("rd_e", s="we arrived in %s" % place))
            if k == 1:
                return self._mk(rd(self.P, text, "What was the weather like on the first day?"), "It was %s." % wx[0], ["It was %s." % w for w in ["sunny", "rainy", "windy", "cloudy", "snowy"]], self.P.t("rd_e", s="On the first day it was %s." % wx[0]))
            if k == 2:
                return self._mk(rd(self.P, text, "What did they have in the evening?"), cap(food) + ".", [cap(x) + "." for x in ["fish and chips", "a cream tea", "pancakes", "a huge burger", "pizza"]], self.P.t("rd_e", s="In the evening we had %s." % food))
            if k == 3:
                return self._mk(rd(self.P, text, "How long are they staying?"), "For %s days." % days, ["For %s days." % x for x in ["three", "five", "seven", "ten", "two"]], self.P.t("rd_e", s="we are staying here for %s days" % days))
            return self._mk(rd(self.P, text, "When did they arrive?"), "On %s." % day, ["On %s." % x for x in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]], self.P.t("rd_e", s="we arrived in %s on %s" % (place, day)))
        return f

    # ------------------------------------------------------------ 4. notices and adverts (Klasse 6–8)
    def notice(self):
        R = self.R
        CLUBS = [("Drama Club", "the school hall"), ("Chess Club", "Room 12"), ("Football Club", "the sports field"), ("Art Club", "the art room"),
                 ("Coding Club", "the computer room"), ("Choir", "the music room"), ("Climbing Club", "the sports centre")]

        def f():
            club, room = R.choice(CLUBS)
            day = R.choice(["Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays"])
            t1, t2 = R.choice([("3.30", "4.30"), ("4 pm", "5.30 pm"), ("12.30", "1.15"), ("3.15", "4.45")])
            price = R.choice(["free", "£1 per week", "£2 per session", "£15 per term"])
            bring = R.choice(["a water bottle", "trainers", "a pencil and a notebook", "a packed lunch", "your own laptop"])
            age = R.choice(["Years 7 and 8", "Years 7 to 9", "all students", "Years 8 and 9"])
            text = "%s. Every week on %s, %s – %s, in %s. For %s. Price: %s. Please bring %s. Ask Mrs Hall for more information." % (
                club.upper(), day, t1, t2, room, age, price, bring)
            k = R.randrange(5)
            if k == 0:
                return self._mk(rd(self.P, text, "When does the club meet?"), "On %s." % day, ["On %s." % x for x in ["Mondays", "Tuesdays", "Wednesdays", "Thursdays", "Fridays"]], self.P.t("rd_e", s="Every week on %s" % day))
            if k == 1:
                return self._mk(rd(self.P, text, "Where does the club meet?"), "In %s." % room, ["In %s." % r for _, r in CLUBS], self.P.t("rd_e", s="in %s" % room))
            if k == 2:
                return self._mk(rd(self.P, text, "How much does it cost?"), cap(price) + "." if price != "free" else "Nothing – it’s free.", ["%s." % cap(x) for x in ["£1 per week", "£2 per session", "£15 per term", "£5 per week"]] + ["Nothing – it’s free."], self.P.t("rd_e", s="Price: %s" % price))
            if k == 3:
                return self._mk(rd(self.P, text, "What do you have to bring?"), cap(bring) + ".", [cap(x) + "." for x in ["a water bottle", "trainers", "a pencil and a notebook", "a packed lunch", "your own laptop"]], self.P.t("rd_e", s="Please bring %s." % bring))
            return self._mk(rd(self.P, text, "Who can join the club?"), cap(age) + ".", [cap(x) + "." for x in ["Years 7 and 8", "Years 7 to 9", "all students", "Years 8 and 9", "only teachers"]], self.P.t("rd_e", s="For %s." % age))
        return f

    # ------------------------------------------------------------ 5. texts written by hand (Klasse 7–10)
    def passages(self, level):
        """bank of passages; level 7, 8, 9, 10"""
        import en_texts
        rows = [r for r in en_texts.PASSAGES if r[0] <= level <= r[1]]
        items = []
        for lo, hi, title, text, qs in rows:
            for q, a, wr in qs:
                items.append(item(rd(self.P, "<b>%s</b> – %s" % (title, text), q), a, wr, self.P.t("rd_text")))
        return items

    # ------------------------------------------------------------ dialogues
    DIA = [
        ("greet", "How are you?", "I’m fine, thanks. And you?"), ("greet", "Nice to meet you.", "Nice to meet you, too."),
        ("greet", "What’s your name?", "My name’s Lily."), ("greet", "Where are you from?", "I’m from Germany."),
        ("greet", "How old are you?", "I’m twelve."), ("greet", "Good night!", "Good night! Sleep well."),
        ("greet", "See you tomorrow!", "Bye! See you."), ("greet", "Thank you very much!", "You’re welcome."),
        ("shop", "Can I help you?", "Yes, please. I’m looking for a T-shirt."), ("shop", "How much is this cap?", "It’s £12."),
        ("shop", "What size are you?", "Medium, I think."), ("shop", "Can I try it on?", "Of course. The changing rooms are over there."),
        ("shop", "Do you want to pay by card?", "No, I’ll pay cash."), ("shop", "Anything else?", "No, thank you. That’s all."),
        ("cafe", "What would you like to drink?", "An orange juice, please."), ("cafe", "Are you ready to order?", "Yes, I’d like the vegetable soup, please."),
        ("cafe", "Eat in or take away?", "Take away, please."), ("cafe", "Can I have the bill, please?", "Of course. That’s £8.50."),
        ("way", "Excuse me, how do I get to the station?", "Go straight on and turn left at the traffic lights."),
        ("way", "Is there a bank near here?", "Yes, there’s one next to the post office."), ("way", "How far is it to the museum?", "It’s about ten minutes on foot."),
        ("way", "Which bus goes to the city centre?", "The number 12."),
        ("phone", "Hello, can I speak to Tom, please?", "Just a moment, please. I’ll get him."), ("phone", "Can I take a message?", "Yes, please tell her I called."),
        ("invite", "Would you like to come to my party on Saturday?", "Yes, I’d love to. Thanks!"), ("invite", "Let’s go to the cinema tonight!", "Good idea! What’s on?"),
        ("invite", "Shall we meet at six?", "OK, see you at six."), ("invite", "Do you want to play tennis with us?", "Sorry, I can’t. I have to do my homework."),
        ("sorry", "I’m sorry I’m late.", "That’s OK. Come in."), ("sorry", "Sorry, I broke your pen.", "Never mind. I’ve got another one."),
        ("ask", "Can I open the window?", "Yes, of course. It’s very hot in here."), ("ask", "Could you help me with this box?", "Sure, no problem."),
        ("ask", "Can I borrow your ruler, please?", "Here you are."), ("ask", "Do you mind if I sit here?", "No, not at all. Go ahead."),
        ("opinion", "What do you think of the film?", "I think it’s really exciting."), ("opinion", "Do you like our new teacher?", "Yes, she’s very nice."),
        ("opinion", "What’s your favourite subject?", "Art. I love painting."), ("opinion", "Which is better, cats or dogs?", "Dogs, because you can play with them."),
        ("doctor", "What’s the matter?", "I’ve got a terrible headache."), ("doctor", "How long have you had the cough?", "For about a week."),
        ("doctor", "Are you feeling better?", "Yes, much better, thanks."),
        ("travel", "Can I see your ticket, please?", "Here it is."), ("travel", "A return ticket to Oxford, please.", "That’s £24, please."),
        ("travel", "What time does the next train leave?", "At 10.15, from platform 3."), ("travel", "Have you got a room for two nights?", "Yes, we have a double room."),
        ("travel", "Is breakfast included?", "Yes, it’s served from seven to ten."),
    ]

    def dialogue(self, groups=None):
        R = self.R
        rows = [r for r in self.DIA if groups is None or r[0] in groups]

        def f():
            g, a, b = R.choice(rows)
            fix = getattr(self.P, "DIA_FIX", {})
            b = fix.get(b, b)
            other = [fix.get(x[2], x[2]) for x in self.DIA if x[0] != g]
            q = "%s<span class='pas'>A: %s<br>B: %s</span>" % (self.P.t("dia"), a, BL)
            return self._mk(q, b, other, self.P.t("dia_e", a=a, b=b))
        return f

    # ------------------------------------------------------------ situations (Sprachmittlung / what do you say?)
    SIT = [
        ("cola", "Can I have a cola, please?", ["Give me a cola.", "I am a cola, please.", "Where is a cola?"]),
        ("late", "Sorry I’m late.", ["Sorry, I’m early.", "You are late.", "Excuse me, it’s late."]),
        ("way_station", "Excuse me, how do I get to the station?", ["Where are you, station?", "Excuse me, is this a station?", "Go to the station!"]),
        ("price", "How much is this?", ["How many is this?", "How much costs this?", "How much are you?"]),
        ("name", "What’s your name?", ["How are you called?", "What is your call?", "Who name are you?"]),
        ("repeat", "Could you say that again, please?", ["Can you speak again, please?", "Say it new!", "What do you mean with that?"]),
        ("spell", "How do you spell that?", ["How do you letter that?", "How is the spelling from that?", "What is the spell?"]),
        ("help", "Can you help me, please?", ["Help me now!", "Can I help you, please?", "Do you need help?"]),
        ("birthday", "Happy birthday!", ["Good birthday!", "Happy party!", "Congratulations to birthday!"]),
        ("toilet", "Excuse me, where is the toilet?", ["Excuse me, where is the WC-room?", "Where can I make toilet?", "Toilet is where?"]),
        ("open_window", "Can I open the window, please?", ["Open the window!", "Can you open, please?", "I make the window open."]),
        ("understand", "Sorry, I don’t understand.", ["Sorry, I don’t know you.", "Sorry, I am not understanding you never.", "Sorry, I understand not."]),
        ("meet", "Nice to meet you.", ["Nice to meat you.", "Good to see you again.", "I meet you nice."]),
        ("thanks", "Thank you very much.", ["Thank you very well.", "Many thanks very.", "Please very much."]),
        ("weather", "What’s the weather like today?", ["How is the weather like today?", "What weather is it today?", "Is today weather?"]),
        ("hungry", "I’m hungry.", ["I have hunger.", "I am hunger.", "I make hungry."]),
        ("cold_room", "I’m cold.", ["It is me cold.", "I have cold.", "Me is cold."]),
        ("age", "I’m thirteen years old.", ["I have thirteen years.", "I am thirteen years.", "I’m thirteen old years."]),
        ("like_better", "I prefer tea to coffee.", ["I like tea more as coffee.", "I prefer tea than coffee.", "I better like tea."]),
        ("look_forward", "I’m looking forward to seeing you.", ["I’m looking forward to see you.", "I look forward you.", "I am waiting to see you forward."]),
        ("borrow", "Can I borrow your bike?", ["Can I lend your bike?", "Can you borrow me your bike?", "Give your bike me."]),
        ("since_years", "I have lived here for three years.", ["I live here since three years.", "I am living here since three years.", "I have lived here since three years."]),
        ("become", "I’d like to become a vet.", ["I’d like to get a vet.", "I want become a vet.", "I’d like to will a vet."]),
        ("get_present", "I got a bike for my birthday.", ["I became a bike for my birthday.", "I have become a bike to my birthday.", "I got a bike to my birthday."]),
        ("mobile", "Can I use your mobile phone?", ["Can I use your handy?", "Can I use your mobile handy?", "Can I take your handy phone?"]),
        ("ticket", "A single ticket to London, please.", ["One ticket London.", "A one ticket for London, please.", "A ticket alone to London, please."]),
        ("menu", "Could we see the menu, please?", ["Could we see the card, please?", "Give us the food list.", "Can we look the menu?"]),
        ("cheaper", "Have you got anything cheaper?", ["Have you got something more cheap?", "Is there cheaper?", "Make it cheaper, please."]),
        ("ill", "I don’t feel well.", ["I don’t feel me well.", "I feel me bad.", "I am not good feeling."]),
        ("agree", "I agree with you.", ["I am agree with you.", "I agree to you.", "I give you right."]),
        ("opinion", "In my opinion, it’s a great idea.", ["After my opinion, it’s a great idea.", "In my meaning, it’s a great idea.", "My opinion is a great idea."]),
        ("wait", "Can you wait a moment, please?", ["Wait you a moment!", "Can you await a moment?", "You can wait a moment!"]),
    ]

    def situation(self, ids=None):
        R = self.R
        rows = [r for r in getattr(self.P, "SIT", self.SIT) if ids is None or r[0] in ids]

        def f():
            k, good, wr = R.choice(rows)
            return item(self.P.t("sit_q", s=self.P.t("sit_" + k)), good, wr, self.P.t("sit_e", s=good, why=self.P.t("why_" + k) if ("why_" + k) in self.P.T else "").strip())
        return f
