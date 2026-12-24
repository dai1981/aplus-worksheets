# -*- coding: utf-8 -*-
"""German for English speakers: makers (part 2) — greetings, numbers, dates, time, sein / haben, pronouns, questions, negation,
word order, likes, cases (accusative, dative, genitive), prepositions, possessives, personal pronouns, comparison."""
import re
from fl_core import item, near, bank_maker, pairs_maker
import fl_de as S
from fl_de import b, cap, PNAME, NOUN, NOUNS, ART, GW, DEF, INDEF, KEIN, noun_case, poss, adj_end

# ------------------------------------------------------------------ greetings
GREET = [
    ("Hallo! Wie geht’s?", "Hi! How are you?"), ("Guten Morgen.", "Good morning."), ("Guten Tag.", "Hello / Good afternoon."), ("Guten Abend.", "Good evening."),
    ("Gute Nacht.", "Good night."), ("Tschüss!", "Bye!"), ("Auf Wiedersehen.", "Goodbye."), ("Bis bald!", "See you soon!"), ("Bis morgen!", "See you tomorrow!"),
    ("Bis später!", "See you later!"), ("Wie heißt du?", "What is your name?"), ("Ich heiße Mia.", "My name is Mia."), ("Wie alt bist du?", "How old are you?"),
    ("Ich bin zwölf Jahre alt.", "I am twelve years old."), ("Wo wohnst du?", "Where do you live?"), ("Ich wohne in Hamburg.", "I live in Hamburg."),
    ("Woher kommst du?", "Where are you from?"), ("Ich komme aus Wien.", "I am from Vienna."), ("Freut mich.", "Pleased to meet you."),
    ("Mir geht’s gut, danke.", "I am fine, thanks."), ("Es geht.", "So-so."), ("Mir geht’s schlecht.", "I am not well."), ("Und dir?", "And you?"),
    ("Bitte.", "Please / You’re welcome."), ("Danke schön.", "Thank you very much."), ("Entschuldigung!", "Excuse me! / Sorry!"), ("Es tut mir leid.", "I am sorry."),
    ("Wann hast du Geburtstag?", "When is your birthday?"), ("Hast du Geschwister?", "Do you have any brothers or sisters?"),
    ("Wie sagt man „book“ auf Deutsch?", "How do you say “book” in German?"), ("Ich verstehe das nicht.", "I don’t understand that."),
    ("Kannst du das bitte wiederholen?", "Can you repeat that, please?"), ("Wie schreibt man das?", "How do you spell that?"),
    ("Das ist mein Freund Tom.", "This is my friend Tom."), ("Wie spät ist es?", "What time is it?"), ("Willkommen!", "Welcome!"),
    ("Wie geht es Ihnen?", "How are you? (formal)"), ("Alles Gute zum Geburtstag!", "Happy birthday!"), ("Sprichst du Englisch?", "Do you speak English?"),
    ("Schönen Tag noch!", "Have a nice day!"), ("Guten Appetit!", "Enjoy your meal!"), ("Gute Reise!", "Have a good trip!"), ("Viel Glück!", "Good luck!"),
]
SITUATION = [
    ("You meet your teacher at 9 a.m. What do you say?", "Guten Morgen, Frau Weber.", ["Gute Nacht, Frau Weber.", "Tschüss, Frau Weber.", "Hallo, Weber."], "In the morning say <b>Guten Morgen</b>; use <b>Frau / Herr</b> + surname with adults."),
    ("You meet a friend at 8 p.m. What do you say?", "Guten Abend!", ["Gute Nacht!", "Guten Morgen!", "Auf Wiedersehen!"], "In the evening say <b>Guten Abend</b>. <b>Gute Nacht</b> is for going to bed."),
    ("You go to bed. What do you say to your family?", "Gute Nacht!", ["Guten Abend!", "Guten Tag!", "Freut mich!"], "At bedtime use <b>Gute Nacht</b>."),
    ("Someone says “Danke.” What do you answer?", "Bitte schön.", ["Entschuldigung.", "Tschüss.", "Gute Nacht."], "<b>Bitte</b> also means “you’re welcome”."),
    ("You want to know someone’s name. What do you ask?", "Wie heißt du?", ["Wie alt bist du?", "Wo wohnst du?", "Wie geht’s?"], "<b>Wie heißt du?</b> means “What is your name?”."),
    ("You want to know someone’s age. What do you ask?", "Wie alt bist du?", ["Wie heißt du?", "Woher kommst du?", "Wie spät ist es?"], "Age uses <b>sein</b>: <b>Wie alt bist du?</b>"),
    ("You did not understand the teacher. What do you say?", "Ich verstehe das nicht.", ["Ich mag das nicht.", "Ich weiß nicht, wo.", "Bitte schön."], "<b>Ich verstehe das nicht</b> means “I don’t understand that”."),
    ("You meet someone for the first time. What do you say?", "Freut mich.", ["Es tut mir leid.", "Bis morgen.", "Und dir?"], "<b>Freut mich</b> means “pleased to meet you”."),
    ("You bump into someone. What do you say?", "Entschuldigung!", ["Bitte schön!", "Freut mich!", "Guten Abend!"], "<b>Entschuldigung</b> means “sorry / excuse me”."),
    ("You will see your friend the next day. What do you say?", "Bis morgen!", ["Bis später!", "Guten Tag!", "Willkommen!"], "<b>Bis morgen</b> means “see you tomorrow”."),
    ("A friend asks “Wie geht’s?” and you feel great. What do you answer?", "Sehr gut, danke.", ["Es geht.", "Schlecht, danke.", "Ich heiße Paul."], "<b>Sehr gut</b> means “very well”."),
    ("You want the teacher to say it again. What do you say?", "Können Sie das bitte wiederholen?", ["Wie heißen Sie?", "Wie spät ist es?", "Bis bald!"], "Use <b>Sie</b> with a teacher; <b>wiederholen</b> means “to repeat”."),
    ("You ask a classmate where they are from. What do you say?", "Woher kommst du?", ["Wo wohnst du?", "Wie geht’s?", "Wohin gehst du?"], "<b>Woher</b> = from where."),
    ("You introduce your friend Tom. What do you say?", "Das ist mein Freund Tom.", ["Ich heiße Tom.", "Ich komme aus Tom.", "Ich habe Tom."], "<b>Das ist …</b> introduces someone."),
    ("You want to know the time. What do you ask?", "Wie spät ist es?", ["Wie geht’s?", "Wie alt bist du?", "Wo ist es?"], "<b>Wie spät ist es?</b> or <b>Wie viel Uhr ist es?</b> asks the time."),
    ("You ask an adult you don’t know how they are. What do you say?", "Wie geht es Ihnen?", ["Wie geht’s dir?", "Hallo, wie geht’s?", "Und dir?"], "With adults you don’t know, use <b>Sie</b>: <b>Wie geht es Ihnen?</b>"),
    ("Your family starts eating. What do you say?", "Guten Appetit!", ["Gute Nacht!", "Willkommen!", "Bis bald!"], "<b>Guten Appetit</b> is said before a meal."),
    ("A friend has a test tomorrow. What do you say?", "Viel Glück!", ["Gute Reise!", "Guten Appetit!", "Freut mich!"], "<b>Viel Glück</b> = good luck."),
    ("Your friend is leaving for a vacation. What do you say?", "Gute Reise!", ["Gute Nacht!", "Guten Appetit!", "Es geht!"], "<b>Gute Reise</b> = have a good trip."),
    ("You leave a store. What do you say to the salesperson?", "Auf Wiedersehen!", ["Gute Nacht!", "Hallo!", "Freut mich!"], "<b>Auf Wiedersehen</b> is the polite goodbye."),
]


def greet_makers():
    m1 = pairs_maker(GREET, "What does <b>{t}</b> mean?", "How do you say “{g}” in German?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")
    return m1, bank_maker(SITUATION)


DU_SIE = [("your best friend", "du"), ("your little brother", "du"), ("a classmate", "du"), ("your grandma", "du"), ("your dog", "du"), ("your cousin", "du"),
          ("a teacher", "Sie"), ("a police officer", "Sie"), ("a salesperson in a store", "Sie"), ("your friend’s father", "Sie"), ("a doctor", "Sie"),
          ("a stranger in the street", "Sie"), ("a waiter in a restaurant", "Sie"), ("your school principal", "Sie"), ("a bus driver", "Sie"),
          ("your mother", "du"), ("a child you meet in the park", "du"), ("your aunt", "du"), ("the receptionist at a hotel", "Sie"), ("a new neighbor (adult)", "Sie")]


def du_sie_maker():
    def mk(R):
        who, a = R.choice(DU_SIE)
        w = ["Sie" if a == "du" else "du", "ihr", "er"]
        return item("You talk to %s. Do you use %s or %s?" % (who, b("du"), b("Sie")), a, w,
                    ("Use %s with family, friends, children and animals." if a == "du" else "Use %s with adults you don’t know well and in formal situations.") % b(a))
    return mk


# ------------------------------------------------------------------ numbers
ONES = ["null", "eins", "zwei", "drei", "vier", "fünf", "sechs", "sieben", "acht", "neun", "zehn", "elf", "zwölf", "dreizehn", "vierzehn", "fünfzehn",
        "sechzehn", "siebzehn", "achtzehn", "neunzehn"]
TENS = ["", "", "zwanzig", "dreißig", "vierzig", "fünfzig", "sechzig", "siebzig", "achtzig", "neunzig"]


def _u100(n, comb=False):
    if n < 20:
        if n == 1 and comb:
            return "ein"
        return ONES[n]
    t, u = divmod(n, 10)
    if u == 0:
        return TENS[t]
    return ("ein" if u == 1 else ONES[u]) + "und" + TENS[t]


def num_words(n):
    if n == 0:
        return "null"
    if n >= 1000000:
        m = n // 1000000
        rest = n % 1000000
        s = "eine Million" if m == 1 else num_words(m) + " Millionen"
        return s + (" " + num_words(rest) if rest else "")
    out = ""
    th, r = divmod(n, 1000)
    if th:
        out += ("ein" if th == 1 else num_words(th)) + "tausend"
    h, r2 = divmod(r, 100)
    if h:
        out += ("ein" if h == 1 else ONES[h]) + "hundert"
    if r2:
        out += _u100(r2, comb=False) if not out else (ONES[1] if r2 == 1 else _u100(r2))
    return out


def year_words(y):
    if 1100 <= y < 2000:
        h, r = divmod(y, 100)
        return ONES[h] + "hundert" + (_u100(r) if r else "")
    return num_words(y)


def fmt(n):
    return "{:,}".format(n) if n >= 10000 else str(n)


def _swap_digits(n):
    t, u = divmod(n % 100, 10)
    if t >= 2 and u and t != u:
        return n - n % 100 + u * 10 + t
    return None


def number_maker(lo, hi):
    def mk(R):
        n = R.randint(lo, hi)
        ans = num_words(n)
        cands = set()
        for d in (1, -1, 10, -10, 2, 20, 100, -100, 1000):
            if lo <= n + d <= hi:
                cands.add(n + d)
        sw = _swap_digits(n)
        if sw and sw >= 0:
            cands.add(sw)
            cands.add(sw)
        if 13 <= n % 100 <= 19:
            cands.add(n - n % 100 + (n % 10) * 10 if n % 10 >= 2 else n + 1)
        cands = [c for c in cands if c != n and c >= 0]
        if R.random() < 0.5:
            pool = [num_words(c) for c in cands]
            if sw:
                pool += [num_words(sw)] * 2
            w = near(ans, pool, R)
            e = "%s = %s." % (fmt(n), b(ans))
            if sw:
                e += " German says the ones before the tens: %d = %s-und-%s." % (n % 100, ONES[n % 10] if n % 10 != 1 else "ein", TENS[(n % 100) // 10])
            return item("How do you write %s in German?" % fmt(n), ans, w, e)
        w = [fmt(c) for c in R.sample(cands, min(3, len(cands)))]
        if sw and fmt(sw) not in w:
            w = [fmt(sw)] + w[:2]
        return item("What number is %s?" % b(ans), fmt(n), w, "%s = %s." % (b(ans), fmt(n)) + (" The ones come first: %s = %d." % (b(_u100(n % 100)), n % 100) if sw else ""))
    return mk


def sum_maker(hi):
    def mk(R):
        a, c = R.randint(2, hi // 2), R.randint(2, hi // 2)
        op = R.choice(["plus", "minus", "mal"])
        if op == "mal":
            a, c = R.randint(2, 10), R.randint(2, 10)
        if op == "minus" and a < c:
            a, c = c, a
        r = {"plus": a + c, "minus": a - c, "mal": a * c}[op]
        if r <= 0:
            return None
        ans = num_words(r)
        cands = [x for x in (r + 1, r - 1, r + 10, r - 10, _swap_digits(r) or 0, r + 2) if x and 0 < x and x != r]
        w = near(ans, [num_words(x) for x in cands], R)
        return item("Solve in German: %s" % b("%s %s %s = ?" % (num_words(a), op, num_words(c))), ans, w,
                    "%d %s %d = %d, %s." % (a, {"plus": "+", "minus": "−", "mal": "×"}[op], c, r, b(ans)))
    return mk


def price_maker():
    items_ = [("ein Brötchen", "a bread roll", (1, 3)), ("ein Buch", "a book", (8, 25)), ("ein T-Shirt", "a T-shirt", (10, 30)), ("ein Fahrrad", "a bike", (150, 600)),
              ("ein Computer", "a computer", (400, 1200)), ("ein Auto", "a car", (12000, 40000)), ("eine Fahrkarte", "a train ticket", (20, 120)),
              ("eine Pizza", "a pizza", (9, 18)), ("eine Tasche", "a bag", (20, 90)), ("ein Handy", "a phone", (150, 900))]

    def mk(R):
        de, en, (lo, hi) = R.choice(items_)
        n = R.randint(lo, hi)
        if n >= 1000:
            n = n // 100 * 100
        ans = "%s Euro" % num_words(n)
        cands = [num_words(x) + " Euro" for x in (n + 10, n - 10, n + 100, n * 2, n + 1, _swap_digits(n) or 0) if x > 0 and x != n]
        cands.append(num_words(n) + " Euros")
        return item("%s kostet %s €. How do you say the price?" % (b(cap(de)), fmt(n)), ans, near(ans, cands, R),
                    "%s € = %s. %s has no plural -s after a number." % (fmt(n), b(ans), b("Euro")))
    return mk


def year_maker():
    def mk(R):
        y = R.choice(list(range(1789, 1800)) + list(range(1914, 1920)) + list(range(1939, 1950)) + list(range(1989, 2031)))
        ans = year_words(y)
        w = [year_words(x) for x in (y + 1, y - 10, y + 100, y - 1, y + 10) if x != y]
        if y < 2000:
            w.append(num_words(y))
        else:
            w.append("zwanzig" + (_u100(y % 100) if y % 100 else "hundert"))
        note = " Years before 2000 are said in hundreds: 19 hundred + 98." if y < 2000 else " From 2000, years are said like normal numbers."
        return item("How do you say the year %d in German?" % y, ans, near(ans, w, R), "%d = %s.%s" % (y, b(ans), note))
    return mk


# ------------------------------------------------------------------ days, months, dates
DAYS = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
DAYS_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
SEASONS = [("der Frühling", "spring", "im Frühling"), ("der Sommer", "summer", "im Sommer"), ("der Herbst", "autumn", "im Herbst"), ("der Winter", "winter", "im Winter")]
SEASON_OF = [3, 3, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3]


def day_maker():
    def mk(R):
        i = R.randrange(7)
        r = R.random()
        if r < 0.35:
            return item("What is %s in German?" % DAYS_EN[i], DAYS[i], near(DAYS[i], [d for d in DAYS if d != DAYS[i]], R), "%s = %s." % (DAYS_EN[i], b(DAYS[i])))
        if r < 0.65:
            ans = DAYS[(i + 1) % 7]
            w = [DAYS[(i - 1) % 7], DAYS[(i + 2) % 7], DAYS[i]]
            return item("Which day comes after %s?" % b(DAYS[i]), ans, w, "After %s comes %s." % (b(DAYS[i]), b(ans)))
        if r < 0.85:
            ans = DAYS_EN[i]
            return item("What does %s mean?" % b(DAYS[i]), ans, near(ans, [d for d in DAYS_EN if d != ans], R), "%s = %s." % (b(DAYS[i]), ans), en=True)
        ans = "am " + DAYS[i]
        return item("How do you say “on %s”?" % DAYS_EN[i], ans, ["im " + DAYS[i], "um " + DAYS[i], "in " + DAYS[i]],
                    "With days use %s (an + dem): %s." % (b("am"), b(ans)))
    return mk


def month_maker():
    def mk(R):
        i = R.randrange(12)
        r = R.random()
        if r < 0.3:
            return item("What is %s in German?" % MONTHS_EN[i], MONTHS[i], near(MONTHS[i], [m for m in MONTHS if m != MONTHS[i]], R), "%s = %s." % (MONTHS_EN[i], b(MONTHS[i])))
        if r < 0.55:
            ans = MONTHS[(i + 1) % 12]
            return item("Which month comes after %s?" % b(MONTHS[i]), ans, [MONTHS[(i - 1) % 12], MONTHS[(i + 2) % 12], MONTHS[(i + 6) % 12]],
                        "After %s comes %s." % (b(MONTHS[i]), b(ans)))
        if r < 0.8:
            s = SEASONS[SEASON_OF[i]]
            return item("In which season is %s (in Germany)?" % b(MONTHS[i]), s[2], [x[2] for x in SEASONS if x != s],
                        "%s is %s. With seasons and months use %s: %s." % (b(MONTHS[i]), s[1], b("im"), b(s[2])))
        ans = "im " + MONTHS[i]
        return item("How do you say “in %s”?" % MONTHS_EN[i], ans, ["am " + MONTHS[i], "um " + MONTHS[i], "in " + MONTHS[i]],
                    "With months use %s (in + dem): %s." % (b("im"), b(ans)))
    return mk


ORD = {1: "erste", 3: "dritte", 7: "siebte", 8: "achte"}


def ordinal(d):
    if d in ORD:
        return ORD[d]
    return _u100(d) + ("te" if d < 20 else "ste")


def date_de(d, m, am=True):
    o = ordinal(d)
    return ("am %sn %s" % (o, MONTHS[m])) if am else ("der %s %s" % (o, MONTHS[m]))


def date_maker():
    def mk(R):
        m, d = R.randint(0, 11), R.randint(1, 31)
        if d > 28 and m == 1:
            d = 28
        if d == 31 and m in (3, 5, 8, 10):
            d = 30
        am = R.random() < 0.5
        de = date_de(d, m, am)
        en = ("on " if am else "") + "%s %d" % (MONTHS_EN[m], d)
        alts = [(d % 28 + 1, m), (d, (m + 1) % 12), ((d + 9) % 28 + 1, m), (d, (m + 11) % 12)]
        if R.random() < 0.55:
            w = [date_de(x, y, am) for x, y in alts]
            w.append(("am %s %s" % (_u100(d), MONTHS[m])) if am else ("der %s %s" % (_u100(d), MONTHS[m])))
            w.append(date_de(d, m, not am))
            note = " After %s the ordinal ends in -en: %s." % (b("am"), b("am " + ordinal(d) + "n")) if am else " Dates use the ordinal: %s." % b(ordinal(d))
            return item("How do you say “%s” in German?" % en, de, near(de, w, R), "%s = %s.%s" % (en, b(de), note))
        w = [("on " if am else "") + "%s %d" % (MONTHS_EN[y], x) for x, y in alts]
        return item("What date is %s?" % b(de), en, near(en, w, R), "%s = %s." % (b(de), en), en=True)
    return mk


# ------------------------------------------------------------------ time
def hw(h, uhr=False):
    h = (h - 1) % 12 + 1
    if h == 1:
        return "ein Uhr" if uhr else "eins"
    return ONES[h] + (" Uhr" if uhr else "")


def time_de(h, m):
    if m == 0:
        return "Es ist %s" % hw(h, True)
    if m == 15:
        return "Es ist Viertel nach %s" % hw(h)
    if m == 30:
        return "Es ist halb %s" % hw(h + 1)
    if m == 45:
        return "Es ist Viertel vor %s" % hw(h + 1)
    if m < 25:
        return "Es ist %s nach %s" % (num_words(m), hw(h))
    if m == 25:
        return "Es ist fünf vor halb %s" % hw(h + 1)
    if m == 35:
        return "Es ist fünf nach halb %s" % hw(h + 1)
    return "Es ist %s vor %s" % (num_words(60 - m), hw(h + 1))


def time_maker(quarters=True):
    def mk(R):
        h = R.randint(1, 11)
        m = R.choice([0, 15, 30, 45] if quarters else [5, 10, 20, 25, 35, 40, 50, 55, 30])
        ans = time_de(h, m)
        en = "%d:%02d" % (h, m)
        cands = [time_de(h % 11 + 1, m), time_de(h, (m + 15) % 60), time_de(h, (m + 30) % 60)]
        if m == 30:
            cands += ["Es ist halb %s" % hw(h)] * 2
        if m in (15, 45):
            cands.append(time_de(h, 60 - m))
        if m == 25:
            cands.append("Es ist fünf nach halb %s" % hw(h + 1))
        if R.random() < 0.6:
            note = ""
            if m in (25, 30, 35):
                note = " German counts toward the next hour: %s means half way to %s." % (b("halb " + hw(h + 1)), hw(h + 1))
            elif m > 30:
                note = " After half past, use %s and the next hour." % b("vor")
            return item("How do you say %s in German?" % b(en), ans + ".", [c + "." for c in near(ans, cands, R)], "%s is %s.%s" % (en, b(ans + "."), note))
        ens = ["%d:%02d" % x for x in (((h - 2) % 11 + 1, m), (h, (m + 30) % 60), (h % 11 + 1, m), (h, (m + 15) % 60))]
        if m == 30:
            ens = ["%d:30" % ((h - 2) % 11 + 1 if h > 1 else 11)] + ens
        return item("What time is it: %s" % b(ans + "."), en, near(en, [e for e in ens if e != en], R), "%s = %s." % (b(ans + "."), en))
    return mk


def time24_maker():
    def mk(R):
        h = R.randint(13, 23)
        m = R.choice([0, 10, 15, 20, 30, 40, 45, 50])
        f = lambda x, y: "%s Uhr%s" % (num_words(x), "" if y == 0 else " " + num_words(y))
        ans = f(h, m)
        en = "%d:%02d" % (h, m)
        cands = [f(x, y) for x, y in ((h - 12, m), (h + 1 if h < 23 else h - 1, m), (h, (m + 10) % 60), (h - 10, m))]
        return item("The train leaves at %s. How do you say it?" % b(en), "um " + ans, ["um " + c for c in near(ans, cands, R)],
                    "Timetables use the 24-hour clock: %s = %s (%d:%02d p.m.). “At” a time is %s." % (en, b("um " + ans), h - 12, m, b("um")))
    return mk


# ------------------------------------------------------------------ sein, haben
SEIN_BANK = [("Ich ____ in der siebten Klasse.", "bin", 0), ("Du ____ müde, oder?", "bist", 1), ("Meine Mutter ____ Ärztin.", "ist", 2), ("Wir ____ Freunde.", "sind", 3),
             ("Ihr ____ zu spät.", "seid", 4), ("Meine Freunde ____ nett.", "sind", 5), ("Paul ____ krank.", "ist", 2), ("Die Kinder ____ im Garten.", "sind", 5),
             ("Das Wetter ____ schön.", "ist", 2), ("Du ____ aus Köln?", "bist", 1), ("Ich ____ froh.", "bin", 0), ("Wir ____ zu Hause.", "sind", 3),
             ("Sind Sie Lehrer? – Ja, ich ____ Lehrer.", "bin", 0), ("Die Katze ____ schwarz.", "ist", 2), ("Meine Eltern ____ in Spanien.", "sind", 5), ("Ich ____ schüchtern.", "bin", 0),
             ("Ihr ____ sehr lustig.", "seid", 4), ("Das Haus ____ groß.", "ist", 2), ("Wir ____ Nachbarn.", "sind", 3), ("Du ____ sehr klug.", "bist", 1),
             ("Mein Vater ____ Ingenieur.", "ist", 2), ("Ihr ____ immer pünktlich.", "seid", 4), ("Die Fenster ____ offen.", "sind", 5), ("Ich ____ Fan von Bayern München.", "bin", 0),
             ("Die Bäckerei ____ am Montag geschlossen.", "ist", 2), ("Wir ____ im Bus.", "sind", 3), ("Ihr ____ aus Wien?", "seid", 4), ("Meine Schwestern ____ im Schwimmbad.", "sind", 5),
             ("Ich ____ heute krank.", "bin", 0), ("Bist du fertig? – Ja, ich ____ fertig.", "bin", 0), ("Der Film ____ super.", "ist", 2), ("Wir ____ froh, dich zu sehen.", "sind", 3),
             ("Ihr ____ in der Küche.", "seid", 4), ("Die Hunde ____ müde.", "sind", 5), ("Du ____ mein bester Freund.", "bist", 1), ("Meine Oma ____ sehr aktiv.", "ist", 2),
             ("Wo ____ meine Schlüssel?", "sind", 5), ("Wo ____ du?", "bist", 1), ("Wie alt ____ du?", "bist", 1), ("Ich ____ dreizehn Jahre alt.", "bin", 0)]
HABEN_BANK = [("Ich ____ einen Hund.", "habe", 0), ("Du ____ einen Kuli?", "hast", 1), ("Er ____ blaue Augen.", "hat", 2), ("Wir ____ heute Mathe.", "haben", 3),
              ("Ihr ____ Geschwister?", "habt", 4), ("Meine Freunde ____ ein Fahrrad.", "haben", 5), ("Meine Schwester ____ lange Haare.", "hat", 2), ("Wir ____ ein großes Haus.", "haben", 3),
              ("Wann ____ du Geburtstag?", "hast", 1), ("Meine Eltern ____ ein rotes Auto.", "haben", 5), ("Man ____ morgen eine Prüfung.", "hat", 2), ("Ihr ____ Hunger?", "habt", 4),
              ("Die Kinder ____ viele Hausaufgaben.", "haben", 5), ("Die Lehrerin ____ eine Brille.", "hat", 2), ("Du ____ Durst?", "hast", 1), ("Wir ____ Glück.", "haben", 3),
              ("Ich ____ keine Zeit.", "habe", 0), ("Jonas ____ Fieber.", "hat", 2), ("Ihr ____ ein schönes Zimmer.", "habt", 4), ("Ich ____ Angst vor Spinnen.", "habe", 0)]


def sein_haben_maker(which="sein"):
    rows = SEIN_BANK if which == "sein" else HABEN_BANK
    tabs = {"sein": S.TAB["sein"]["pres"].split(), "haben": S.TAB["haben"]["pres"].split()}

    def mk(R):
        s, a, p = R.choice(rows)
        other = tabs["haben" if which == "sein" else "sein"][p]
        w = [other] + R.sample([x for x in tabs[which] if x != a], 3)
        return item("Complete with %s: %s" % (b(which), b(s)), a, w[:3],
                    "%s → %s: %s." % (b(PNAME[p].split(" (")[0]), b(a), b(s.replace("____", a))))
    return mk


def sein_subject_maker():
    forms = S.TAB["sein"]["pres"].split()

    def mk(R):
        s, a, p = R.choice(SEIN_BANK)
        if not s.startswith(("Ich ____", "Du ____", "Wir ____", "Ihr ____")):
            subj = s.split(" ____")[0]
            if " " in subj or subj in ("Wo", "Wie"):
                pass
        good = {0: ["Ich"], 1: ["Du"], 2: ["Er", "Lena", "Mein Bruder", "Das Kind"], 3: ["Wir"], 4: ["Ihr"], 5: ["Meine Eltern", "Die Kinder"]}
        f = R.choice(forms)
        ps = [i for i, x in enumerate(forms) if x == f]
        ans = R.choice([g for i in ps for g in good[i]])
        bad = [R.choice(good[i]) for i in range(6) if i not in ps]
        R.shuffle(bad)
        return item("Which subject fits? %s" % b("____ " + f + " müde."), ans, bad[:3],
                    "%s goes with %s." % (b(f), PNAME[ps[0]].split(" (")[0] if len(ps) == 1 else "wir and sie (plural)"))
    return mk


HABEN_EXP = [("Hunger", "hungry"), ("Durst", "thirsty"), ("Angst", "scared"), ("Recht", "right"), ("Glück", "lucky"), ("Fieber", "running a fever"),
             ("keine Zeit", "busy (have no time)"), ("Lust auf Pizza", "in the mood for pizza")]
EN_BE = {0: ("I", "am"), 1: ("You", "are"), 2: ("Lena", "is"), 3: ("We", "are"), 4: ("You (all)", "are"), 5: ("They", "are")}
DE_SUBJ = {0: "Ich", 1: "Du", 2: "Lena", 3: "Wir", 4: "Ihr", 5: "Sie"}


def haben_exp_maker():
    h = S.TAB["haben"]["pres"].split()
    s_ = S.TAB["sein"]["pres"].split()

    def mk(R):
        p = R.choice(S.PERS)
        s, be = EN_BE[p]
        r = R.random()
        if r < 0.45:
            x, en = R.choice(HABEN_EXP)
            ans = "%s %s %s." % (DE_SUBJ[p], h[p], x)
            w = ["%s %s %s." % (DE_SUBJ[p], s_[p], x), "%s %s %s." % (DE_SUBJ[p], h[(p + 1) % 6], x), "%s %s %s." % (DE_SUBJ[p], s_[p], x.lower())]
            return item("Which sentence means “%s %s %s”?" % (s, be, en), ans, w, "German uses %s + noun here: %s." % (b("haben"), b(ans)))
        if r < 0.75:
            n = R.randint(2, 90)
            ans = "%s %s %s Jahre alt." % (DE_SUBJ[p], s_[p], num_words(n))
            w = ["%s %s %s Jahre alt." % (DE_SUBJ[p], h[p], num_words(n)), "%s %s %s Jahre." % (DE_SUBJ[p], h[p], num_words(n)),
                 "%s %s %s Jahren alt." % (DE_SUBJ[p], s_[p], num_words(n))]
            return item("Which sentence means “%s %s %d years old”?" % (s, be, n), ans, w, "Age uses %s, like English: %s." % (b("sein … Jahre alt"), b(ans)))
        x, en = R.choice([("kalt", "cold"), ("warm", "warm"), ("heiß", "hot"), ("schlecht", "sick (feel unwell)"), ("langweilig", "bored")])
        dat = {0: "Mir", 1: "Dir", 2: "Ihr", 3: "Uns", 4: "Euch", 5: "Ihnen"}[p]
        ans = "%s ist %s." % (dat, x)
        w = ["%s %s %s." % (DE_SUBJ[p], s_[p], x), "%s %s %s." % (DE_SUBJ[p], h[p], x), "%s %s %s." % (dat, s_[p], x)]
        return item("Which sentence means “%s %s %s” (how you feel)?" % (s, be, en), ans, w,
                    "For feeling %s, German uses the dative + %s: %s. %s would describe a person’s character or temperature to touch." % (en, b("ist"), b(ans), b(w[0])))
    return mk


def pronoun_maker():
    rows = [("I", "ich"), ("you (one friend)", "du"), ("he", "er"), ("she", "sie"), ("it", "es"), ("we", "wir"), ("you (several friends)", "ihr"),
            ("they", "sie"), ("you (formal)", "Sie"), ("one / people", "man")]

    def mk(R):
        en, de = R.choice(rows)
        if R.random() < 0.5:
            w = near(de, [r[1] for r in rows if r[1] != de and r[1].lower() != de.lower()], R)
            return item("Which German pronoun means “%s”?" % en, de, w, "“%s” = %s." % (en, b(de)))
        if de == "sie":
            return None
        w = near(en, [r[0] for r in rows if r[1] != de], R)
        return item("What does %s mean?" % b(de), en, w, "%s = %s." % (b(de), en), en=True)
    return mk


def noun_pronoun_maker():
    """der Tisch → er, die Lampe → sie, das Buch → es"""
    def mk(R):
        n, g, pl, en = R.choice(NOUNS)
        if R.random() < 0.25:
            ans = "sie"
            return item("Replace the noun with a pronoun: %s" % b("Die %s sind neu. → ____ sind neu." % pl), "Sie", ["Er", "Es", "Ihr"],
                        "Plural nouns become %s." % b("sie"))
        ans = {"m": "Er", "f": "Sie", "n": "Es"}[g]
        return item("Replace the noun with a pronoun: %s" % b("%s %s ist neu. → ____ ist neu." % (cap(ART[g]), n)), ans,
                    [x for x in ("Er", "Sie", "Es", "Ihr") if x != ans][:3],
                    "%s is %s, so it becomes %s%s." % (b(ART[g] + " " + n), GW[g], b(ans), "" if n in S.PEOPLE else " (for things too, where English says “it”)"))
    return mk


# ------------------------------------------------------------------ questions
QW = [("____ heißt du?", "Wie", "Ich heiße Lena."), ("____ wohnst du?", "Wo", "Ich wohne in Bonn."), ("____ kommst du?", "Woher", "Ich komme aus Italien."),
      ("____ gehst du?", "Wohin", "Ich gehe ins Kino."), ("____ ist das?", "Wer", "Das ist mein Bruder."), ("____ machst du?", "Was", "Ich lese."),
      ("____ beginnt der Film?", "Wann", "Um acht Uhr."), ("____ lernst du Deutsch?", "Warum", "Weil ich nach Berlin fahren will."),
      ("____ kostet das?", "Wie viel", "Zehn Euro."), ("____ Geschwister hast du?", "Wie viele", "Ich habe zwei Brüder."),
      ("____ alt bist du?", "Wie", "Ich bin vierzehn."), ("____ Farbe magst du?", "Welche", "Ich mag Blau."), ("____ Buch liest du?", "Welches", "Ich lese „Momo“."),
      ("____ fährst du nach Hause?", "Wie", "Mit dem Bus."), ("____ hilfst du?", "Wem", "Ich helfe meiner Oma."), ("____ siehst du?", "Wen", "Ich sehe den Lehrer."),
      ("____ spät ist es?", "Wie", "Es ist drei Uhr."), ("____ ist dein Lieblingsfach?", "Was", "Mein Lieblingsfach ist Musik."), ("____ wartest du?", "Worauf", "Auf den Bus."),
      ("____ fahrt ihr in Urlaub?", "Wann", "Im August."), ("____ wohnt deine Oma?", "Wo", "In Dresden."), ("____ spielt ihr heute?", "Was", "Wir spielen Fußball."),
      ("____ ist dein Lehrer?", "Wer", "Herr Schmidt."), ("____ bist du traurig?", "Warum", "Weil mein Hund krank ist."), ("____ Uhr ist es?", "Wie viel", "Es ist neun Uhr."),
      ("____ kommt ihr?", "Woher", "Wir kommen aus der Schweiz."), ("____ fliegt ihr?", "Wohin", "Nach Spanien."), ("____ ist die Party?", "Wann", "Am Samstag.")]
QW_EN = {"Wie": "how / what", "Wo": "where", "Woher": "where … from", "Wohin": "where … to", "Wer": "who", "Was": "what", "Wann": "when", "Warum": "why",
         "Wie viel": "how much", "Wie viele": "how many", "Welche": "which", "Welches": "which", "Wem": "(to) whom (dative)", "Wen": "whom (accusative)",
         "Worauf": "what … for (auf)"}


QW_ALSO = {"____ kostet das?": ("Was",), "____ ist dein Lieblingsfach?": ("Welches", "Welche")}      # also correct in German, so never offered as a mistake


def qword_maker():
    words = sorted({x[1] for x in QW})

    def mk(R):
        q, a, ans_ = R.choice(QW)
        w = [x for x in words if x != a and x not in QW_ALSO.get(q, ()) and not (a.startswith("Wie") and x.startswith("Wie") and R.random() < 0.5)]
        if a in ("Wo", "Woher", "Wohin"):
            w = [x for x in ("Wo", "Woher", "Wohin", "Wann", "Wie") if x != a]
        if a in ("Wen", "Wem", "Wer"):
            w = [x for x in ("Wer", "Wen", "Wem", "Was") if x != a]
        return item("Complete the question (answer: %s): %s" % (b(ans_), b(q)), a, near(a, w, R),
                    "%s means “%s”: %s" % (b(a), QW_EN[a], b(q.replace("____", a))))
    return mk


def qmatch_maker():
    def mk(R):
        q, a, ans_ = R.choice(QW)
        full = q.replace("____", a)
        others = [x[0].replace("____", x[1]) for x in QW if x[2] != ans_ and x[1] != a and not ("Uhr" in x[2] and "Uhr" in ans_)]
        return item("Which question goes with this answer? %s" % b(ans_), full, near(full, others, R), "%s → %s" % (b(full), b(ans_)))
    return mk


QFORM = [("Du spielst Tennis.", "Spielst du Tennis?", ["Spielst Tennis du?", "Spielt du Tennis?", "Tust du spielen Tennis?"]),
         ("Er wohnt in Berlin.", "Wohnt er in Berlin?", ["Er in Berlin wohnt?", "Wohnt in Berlin er?", "Tut er wohnen in Berlin?"]),
         ("Ihr habt einen Hund.", "Habt ihr einen Hund?", ["Ihr einen Hund habt?", "Haben ihr einen Hund?", "Habt einen Hund ihr?"]),
         ("Sie kommen aus Österreich.", "Kommen Sie aus Österreich?", ["Kommen aus Österreich Sie?", "Kommt Sie aus Österreich?", "Aus Österreich Sie kommen?"]),
         ("Du kannst schwimmen.", "Kannst du schwimmen?", ["Kannst du schwimmen können?", "Kannst schwimmen du?", "Du schwimmen kannst?"]),
         ("Lena liest gern.", "Liest Lena gern?", ["Liest gern Lena lesen?", "Lest Lena gern?", "Lena gern liest?"]),
         ("Du stehst früh auf.", "Stehst du früh auf?", ["Aufstehst du früh?", "Stehst du auf früh?", "Du früh aufstehst?"]),
         ("Ihr fahrt nach Hamburg.", "Fahrt ihr nach Hamburg?", ["Fährt ihr nach Hamburg?", "Ihr nach Hamburg fahrt?", "Fahrt nach Hamburg ihr?"]),
         ("Das Kind hat Hunger.", "Hat das Kind Hunger?", ["Das Kind Hunger hat?", "Hat Hunger das Kind?", "Habt das Kind Hunger?"]),
         ("Du hast den Film gesehen.", "Hast du den Film gesehen?", ["Hast du gesehen den Film?", "Du den Film gesehen hast?", "Hast den Film du gesehen?"]),
         ("Er isst kein Fleisch.", "Isst er kein Fleisch?", ["Esst er kein Fleisch?", "Er kein Fleisch isst?", "Isst kein Fleisch er?"]),
         ("Du willst mitkommen.", "Willst du mitkommen?", ["Willst du kommen mit?", "Du mitkommen willst?", "Willst mitkommen du?"]),
         ("Wir gehen ins Kino.", "Gehen wir ins Kino?", ["Wir ins Kino gehen?", "Geht wir ins Kino?", "Gehen ins Kino wir?"]),
         ("Ihr seid müde.", "Seid ihr müde?", ["Ihr müde seid?", "Sind ihr müde?", "Seid müde ihr?"]),
         ("Du trinkst Kaffee.", "Trinkst du Kaffee?", ["Du Kaffee trinkst?", "Trinkt du Kaffee?", "Tust du Kaffee trinken?"]),
         ("Paul hat Geschwister.", "Hat Paul Geschwister?", ["Paul Geschwister hat?", "Haben Paul Geschwister?", "Hat Geschwister Paul?"])]


def question_form_maker():
    def mk(R):
        st, a, w = R.choice(QFORM)
        return item("Make a yes / no question from %s" % b(st), a, list(w),
                    "For a yes / no question, put the verb first: %s. German has no helper verb like “do”." % b(a))
    return mk


JA_DOCH = [("Hast du keinen Hunger?", "Doch, ich habe Hunger.", ["Ja, ich habe Hunger.", "Nein, ich habe Hunger.", "Doch, ich habe keinen Hunger."]),
           ("Kommst du nicht mit?", "Doch, ich komme mit.", ["Ja, ich komme mit.", "Nein, ich komme mit.", "Doch, ich komme nicht mit."]),
           ("Spielst du nicht Gitarre?", "Doch, ich spiele Gitarre.", ["Ja, ich spiele Gitarre.", "Nein, ich spiele Gitarre.", "Doch, ich spiele nicht Gitarre."]),
           ("Hast du keine Geschwister?", "Doch, ich habe einen Bruder.", ["Ja, ich habe einen Bruder.", "Nein, ich habe einen Bruder.", "Doch, ich habe keinen Bruder."]),
           ("Ist das nicht dein Fahrrad?", "Doch, das ist mein Fahrrad.", ["Ja, das ist mein Fahrrad.", "Nein, das ist mein Fahrrad.", "Doch, das ist nicht mein Fahrrad."]),
           ("Magst du keine Schokolade?", "Doch, ich mag Schokolade.", ["Ja, ich mag Schokolade.", "Nein, ich mag Schokolade.", "Doch, ich mag keine Schokolade."])]


def doch_maker():
    return bank_maker([("Answer “yes, I do” to the negative question %s" % b(q), a, w,
                        "To contradict a negative question, German uses %s, not %s: %s" % (b("doch"), b("ja"), b(a))) for q, a, w in JA_DOCH])


# ------------------------------------------------------------------ negation
NICHT = [("Ich spiele ____ Fußball.", "nicht", "kein", "Fußball has no article here, but spielen + sport is negated with nicht"),
         ("Ich habe ____ Hund.", "keinen", "nicht", "kein replaces ein (einen Hund → keinen Hund)"),
         ("Das ist ____ mein Buch.", "nicht", "kein", "mein Buch has a possessive, so use nicht"),
         ("Wir haben ____ Zeit.", "keine", "nicht", "kein replaces “no article” (Zeit → keine Zeit)"),
         ("Er kommt heute ____.", "nicht", "kein", "nicht negates the verb and goes to the end"),
         ("Ich trinke ____ Kaffee.", "keinen", "nicht", "Kaffee has no article, so use kein (masculine accusative: keinen)"),
         ("Sie ist ____ müde.", "nicht", "kein", "nicht goes before an adjective"),
         ("Ich habe ____ Geschwister.", "keine", "nicht", "plural without article → keine"),
         ("Das ist ____ Problem.", "kein", "nicht", "ein Problem → kein Problem"),
         ("Ich wohne ____ in Berlin.", "nicht", "kein", "nicht goes before a place phrase"),
         ("Wir gehen ____ ins Kino.", "nicht", "kein", "nicht goes before a direction phrase"),
         ("Ich esse ____ Fleisch.", "kein", "nicht", "Fleisch is neuter, no article → kein"),
         ("Hast du ____ Hunger?", "keinen", "nicht", "Hunger (m) → keinen Hunger"),
         ("Der Film war ____ gut.", "nicht", "kein", "nicht goes before an adjective"),
         ("Ich kenne den Lehrer ____.", "nicht", "kein", "den Lehrer has a definite article, so use nicht"),
         ("Wir haben ____ Auto.", "kein", "nicht", "ein Auto → kein Auto"),
         ("Ich kann ____ schwimmen.", "nicht", "kein", "nicht goes before the infinitive at the end"),
         ("Sie hat ____ Bruder.", "keinen", "nicht", "einen Bruder → keinen Bruder"),
         ("Das ist ____ Katze, das ist ein Hund.", "keine", "nicht", "eine Katze → keine Katze"),
         ("Ich mag ____ Tomaten.", "keine", "nicht", "plural without article → keine"),
         ("Er hat ____ Handy.", "kein", "nicht", "ein Handy → kein Handy"),
         ("Ich finde das ____ lustig.", "nicht", "kein", "nicht goes before the adjective"),
         ("Heute regnet es ____.", "nicht", "kein", "nicht negates the verb"),
         ("Wir haben heute ____ Schule.", "keine", "nicht", "Schule (f), no article → keine Schule")]


def neg_maker():
    def mk(R):
        s, a, other, why = R.choice(NICHT)
        w = [other] + [x for x in ("nicht", "kein", "keine", "keinen", "keinem") if x not in (a, other) and not ("Fußball" in s and x == "keinen")]
        return item("Complete with %s or a form of %s: %s" % (b("nicht"), b("kein"), b(s)), a, near(a, w, R)[:3] if len(w) > 3 else w,
                    "%s: %s." % (cap(why), b(s.replace("____", a))))
    return mk


NEG_POS = [("I don’t play tennis today.", "Ich spiele heute nicht Tennis.", ["Ich nicht spiele heute Tennis.", "Ich spiele heute kein Tennis nicht.", "Nicht spiele ich heute Tennis."]),
           ("I can’t come.", "Ich kann nicht kommen.", ["Ich kann kommen nicht.", "Ich nicht kann kommen.", "Nicht kann ich kommen."]),
           ("We didn’t see the movie.", "Wir haben den Film nicht gesehen.", ["Wir haben den nicht Film gesehen.", "Wir nicht haben den Film gesehen.", "Wir haben den Film gesehen nicht."]),
           ("He doesn’t live here.", "Er wohnt nicht hier.", ["Er nicht wohnt hier.", "Er wohnt kein hier.", "Nicht wohnt er hier."]),
           ("I don’t understand that.", "Ich verstehe das nicht.", ["Ich nicht verstehe das.", "Nicht verstehe ich das.", "Ich verstehe kein das."]),
           ("She isn’t at home.", "Sie ist nicht zu Hause.", ["Sie ist zu Hause nicht.", "Sie nicht ist zu Hause.", "Sie ist kein zu Hause."]),
           ("They don’t get up early.", "Sie stehen nicht früh auf.", ["Sie stehen nicht auf früh.", "Sie nicht stehen früh auf.", "Sie stehen früh auf nicht."]),
           ("I don’t want to go.", "Ich will nicht gehen.", ["Ich will gehen nicht.", "Ich nicht will gehen.", "Ich will kein gehen."]),
           ("We aren’t going to school.", "Wir gehen nicht in die Schule.", ["Wir gehen in die Schule nicht.", "Wir nicht gehen in die Schule.", "Wir gehen keine Schule in."]),
           ("You never help.", "Du hilfst nie.", ["Du nie hilfst.", "Du hilfst nicht nie.", "Nie du hilfst."]),
           ("I have no time.", "Ich habe keine Zeit.", ["Ich habe nicht Zeit.", "Ich habe nicht keine Zeit.", "Ich keine habe Zeit."]),
           ("Nobody is here.", "Niemand ist hier.", ["Niemand ist nicht hier.", "Nicht niemand ist hier.", "Kein ist hier."]),
           ("I see nothing.", "Ich sehe nichts.", ["Ich sehe nicht nichts.", "Ich nichts sehe.", "Ich sehe kein."])]


def neg_sentence_maker():
    return bank_maker([("Which sentence means “%s”?" % en, a, w, "Correct: %s. %s goes after the verb and the object, but before adjectives, places, infinitives and participles." % (b(a), b("nicht")))
                       for en, a, w in NEG_POS])


# ------------------------------------------------------------------ word order
TIME_FRONT = ["Heute", "Morgen", "Am Wochenende", "Jeden Tag", "Nach der Schule", "Um acht Uhr", "Im Sommer", "Gestern Abend", "Manchmal", "Danach"]


def v2_maker(tenses=("pres",)):
    verbs = [v for v in S.PLAIN if v not in S.STATIVE] + S.SEPV

    def mk(R):
        v = R.choice(verbs)
        t = R.choice(tenses)
        front = R.choice(TIME_FRONT)
        if t == "perf" and front in ("Morgen", "Jeden Tag", "Manchmal", "Im Sommer"):
            front = R.choice(["Gestern", "Gestern Abend", "Letzte Woche", "Am Samstag"])
        if t == "pres" and front in ("Gestern Abend",):
            front = "Heute"
        p, s, _, _ = S.subj(R)
        sl = S.low(s)
        f, r = S.form(v, t, p)
        c = S.V[v]["comp"]
        if re.search(r"\b(Uhr|am Samstag|früh)\b", c) and front in ("Um acht Uhr", "Nach der Schule", "Gestern Abend"):
            return None
        if "am Samstag" in c and front not in ("Manchmal", "Danach", "Im Sommer"):
            return None
        tail = c + (" " + r if r else "")
        good = "%s %s %s %s." % (front, f, sl, tail)
        bad1 = "%s %s %s %s." % (front, sl, f, tail)
        if not r or S.LOOSE.match(c):   # "Wir kommen mit ins Kino", "Sie sind gefahren nach …" are heard, so they are no wrong answers
            bad2 = "%s, %s %s %s." % (front, sl, f, tail)
        else:
            bad2 = "%s %s %s %s %s." % (front, f, sl, r, c)
        bad3 = "%s %s %s %s." % (sl[0].upper() + sl[1:] if sl == s else s, front[0].lower() + front[1:], f, tail)
        return item("Which sentence has the correct word order?", good, [bad1, bad2, bad3],
                    "The verb is always the second idea. When %s comes first, the subject goes after the verb: %s." % (b(front), b(good)))
    return mk


SUB_C = [("weil", "because", "cause"), ("dass", "that", "content"), ("wenn", "if / when", "condition"), ("obwohl", "although", "contrast"),
         ("ob", "whether", "question"), ("als", "when (once in the past)", "past")]
MAIN_INTRO = {"weil": ["Das ist toll", "Ich bin froh", "Das ist schön"], "dass": ["Ich glaube", "Sie sagt", "Ich weiß"],
              "wenn": ["Das ist toll", "Ich finde es gut", "Das ist kein Problem"], "obwohl": ["Das ist okay", "Alles ist gut", "Das ist kein Problem"],
              "ob": ["Ich weiß nicht", "Er fragt", "Weißt du"], "als": ["Ich war glücklich", "Es regnete", "Wir waren zu Hause"]}


def sub_clause_maker(conjs=("weil", "dass", "wenn", "obwohl")):
    verbs = [v for v in S.PLAIN if v not in S.STATIVE] + S.SEPV

    def mk(R):
        k = R.choice(conjs)
        v = R.choice(verbs)
        t = "prat" if k == "als" else R.choice(["pres", "pres", "perf"])
        if k == "wenn":
            t = "pres"
        p, s, _, _ = S.subj(R)
        sl = S.low(s)
        intro = R.choice(MAIN_INTRO[k])
        c = S.V[v]["comp"]
        vf = S.sub_form(v, t, p)
        f, r = S.form(v, t, p)
        good = "%s, %s %s %s %s." % (intro, k, sl, c, vf)
        if r and t in ("pres", "prat"):
            bad1 = "%s, %s %s %s %s %s." % (intro, k, sl, f, c, r)
            bad2 = "%s, %s %s %s %s %s." % (intro, k, f, sl, c, r)
        elif r:
            bad1 = "%s, %s %s %s %s %s." % (intro, k, sl, f, c, r)
            bad2 = "%s, %s %s %s %s %s." % (intro, k, sl, c, f, r)
        else:
            bad1 = "%s, %s %s %s %s." % (intro, k, sl, f, c)
            bad2 = "%s, %s %s %s %s." % (intro, k, f, sl, c)
        bad3 = "%s %s %s %s %s." % (intro, k, sl, c, vf)
        return item("Which sentence is correct? (%s = %s)" % (b(k), dict((x[0], x[1]) for x in SUB_C)[k]), good, [bad1, bad2, bad3],
                    "%s sends the verb to the end of its clause, and a comma separates the clauses: %s." % (b(k), b(good)) +
                    (" A separable verb joins up again at the end: %s." % b(vf.split()[-1] if " " not in vf else vf) if r and t == "pres" else ""))
    return mk


CONJ_PICK = [("Ich bleibe zu Hause, ____ ich krank bin.", "weil", "cause"), ("Ich glaube, ____ er recht hat.", "dass", "content"),
             ("____ es regnet, nehme ich einen Schirm.", "Wenn", "condition"), ("Er spielt Fußball, ____ er müde ist.", "obwohl", "contrast"),
             ("Ich weiß nicht, ____ sie kommt.", "ob", "question"), ("____ ich klein war, wohnten wir in Bonn.", "Als", "past"),
             ("Ich lerne Deutsch, ____ ich in Wien studieren will.", "weil", "cause"), ("Sie sagt, ____ der Film gut ist.", "dass", "content"),
             ("____ du Hunger hast, iss einen Apfel.", "Wenn", "condition"), ("Wir gehen spazieren, ____ es kalt ist.", "obwohl", "contrast"),
             ("Kannst du mir sagen, ____ der Zug pünktlich ist?", "ob", "question"), ("____ ich in Berlin war, habe ich viel gesehen.", "Als", "past"),
             ("Ich bin müde, ____ ich spät ins Bett gegangen bin.", "weil", "cause"), ("Es ist schade, ____ du nicht mitkommst.", "dass", "content"),
             ("Ich trinke Tee, ____ ich krank bin.", "wenn", "condition"), ("Er ist glücklich, ____ er das Spiel verloren hat.", "obwohl", "contrast"),
             ("Ich frage mich, ____ ich das schaffe.", "ob", "question"), ("Ich habe mich gefreut, ____ du angerufen hast.", "dass", "content"),
             ("Ich gehe ins Bett, ____ ich müde bin.", "weil", "cause"), ("Er war sauer, ____ der Bus zu spät kam.", "weil", "cause")]
CONJ_ALL = ["weil", "dass", "wenn", "obwohl", "ob", "als", "denn", "aber"]


def conj_pick_maker():
    def mk(R):
        s, a, kind = R.choice(CONJ_PICK)
        lo = a.lower()
        w = [x for x in CONJ_ALL if x != lo]
        if a[0].isupper():
            w = [cap(x) for x in w]
        en = dict((x[0], x[1]) for x in SUB_C)[lo]
        return item("Choose the conjunction: %s" % b(s), a, near(a, w, R), "%s means “%s” here: %s." % (b(a), en, b(s.replace("____", a))))
    return mk


# ------------------------------------------------------------------ likes
GERN_V = [("spielen", "Fußball", "playing soccer"), ("lesen", "Bücher", "reading books"), ("schwimmen", "", "swimming"), ("tanzen", "", "dancing"),
          ("kochen", "", "cooking"), ("singen", "", "singing"), ("wandern", "", "hiking"), ("malen", "", "painting"), ("reisen", "", "traveling"),
          ("fahren", "Rad", "cycling"), ("hören", "Musik", "listening to music"), ("sehen", "Filme", "watching movies")]


def gern_maker():
    def mk(R):
        v, c, en = R.choice(GERN_V)
        p, s, s_en, _ = S.subj(R, R.choice([0, 1, 2, 3]))
        f = S.form(v, "pres", p)[0]
        sl = s
        mode = R.random()
        if mode < 0.4:
            ans = ("%s %s gern %s." % (sl, f, c)).replace("  ", " ").replace(" .", ".")
            w = [("Gern %s %s %s." % (sl if sl[:3] in ("Len", "Jon", "Pau", "Tim", "Mia") else sl[0].lower() + sl[1:], f, c)).replace("  ", " "),
                 ("%s gern %s %s." % (sl, f, c)).replace("  ", " "), ("%s %s %s gern." % (sl, "liebe" if p == 0 else "liebt", v))]
            w = [x.replace(" .", ".") for x in w]
            be = {0: "like", 1: "like", 2: "likes", 3: "like"}[p]
            return item("Which sentence means “%s %s %s”?" % (cap(s_en) if s_en not in ("I",) else s_en, be, en), ans, w,
                        "Verb + %s means “like doing”: %s." % (b("gern"), b(ans)))
        if mode < 0.7:
            lvl = R.choice([("gern", "like"), ("lieber", "prefer"), ("am liebsten", "like … most")])
            ans = lvl[0]
            return item("Complete (%s): %s" % (lvl[1], b("Ich spiele ____ Tennis." if lvl[0] != "lieber" else "Ich spiele ____ Tennis als Fußball.")), ans,
                        [x for x in ("gern", "lieber", "am liebsten", "nicht gern") if x != ans], "gern → lieber → am liebsten: %s." % b(ans))
        thing = R.choice([("Pizza", "f"), ("Hunde", "pl"), ("Mathe", "f"), ("den Winter", "m"), ("Schokolade", "f"), ("Katzen", "pl")])
        mag = S.TAB["mögen"]["pres"].split()[p]
        ans = "%s %s %s." % (sl, mag, thing[0])
        w = ["%s %s %s." % (sl, S.TAB["mögen"]["k2"].split()[p], thing[0]), "%s gern %s." % (sl, thing[0]),
             "%s %s %s." % (sl, S.TAB["mögen"]["pres"].split()[(p + 1) % 4], thing[0])]
        en = {"Pizza": "pizza", "Hunde": "dogs", "Mathe": "math", "den Winter": "winter", "Schokolade": "chocolate", "Katzen": "cats"}[thing[0]]
        return item("Which sentence says that %s %s %s (a fact, not a wish)?" % (s_en, "likes" if p == 2 else "like", en), ans, w,
                    "%s = like (things and people); %s = would like (a wish). %s" % (b("mögen"), b("möchten"), b(ans)))
    return mk


OPINION = [("Ich finde Mathe interessant.", "I find math interesting."), ("Ich mag keine Spinnen.", "I don’t like spiders."), ("Ich spiele lieber Tennis.", "I prefer playing tennis."),
           ("Am liebsten lese ich.", "Most of all I like reading."), ("Das gefällt mir.", "I like that."), ("Das finde ich blöd.", "I think that’s stupid."),
           ("Ich möchte ein Eis.", "I would like an ice cream."), ("Meiner Meinung nach ist das wichtig.", "In my opinion that is important."),
           ("Ich hasse Rosenkohl.", "I hate Brussels sprouts."), ("Ich interessiere mich für Musik.", "I am interested in music."),
           ("Das macht Spaß.", "That is fun."), ("Ich finde, dass Sport gesund ist.", "I think that sport is healthy."), ("Die Jacke gefällt mir nicht.", "I don’t like the jacket."),
           ("Ich esse gern Pizza.", "I like eating pizza."), ("Mein Lieblingsessen ist Pasta.", "My favorite food is pasta."), ("Ich bin dafür.", "I am for it."),
           ("Ich bin dagegen.", "I am against it."), ("Das ist mir egal.", "I don’t mind / I don’t care.")]


def opinion_maker():
    return pairs_maker(OPINION, "What does <b>{t}</b> mean?", "Which sentence means “{g}”?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")


# ------------------------------------------------------------------ cases
ACC_V = [("Ich sehe", "see"), ("Ich kaufe", "buy"), ("Ich habe", "have"), ("Ich suche", "look for"), ("Ich brauche", "need"), ("Ich mag", "like"),
         ("Ich finde", "find"), ("Ich nehme", "take")]
THINGS = ["Hund", "Tisch", "Stuhl", "Ball", "Apfel", "Garten", "Brief", "Koffer", "Schlüssel", "Kuchen", "Computer", "Film", "Rucksack", "Stift", "Hut",
          "Katze", "Blume", "Tasche", "Lampe", "Uhr", "Zeitung", "Jacke", "Flasche", "Kamera", "Wohnung", "Haus", "Buch", "Auto", "Bett", "Fahrrad",
          "Heft", "Handy", "Bild", "Glas", "Kleid", "Geschenk", "Foto", "Hemd", "Spiel"]
PEOPLE_N = ["Lehrer", "Bruder", "Vater", "Freund", "Mann", "Arzt", "Junge", "Frau", "Mutter", "Schwester", "Lehrerin", "Freundin", "Kind", "Mädchen"]


def acc_maker(art="def", which=("m", "f", "n")):
    def mk(R):
        n = R.choice([x for x in THINGS + ["Lehrer", "Bruder", "Arzt", "Junge", "Mutter", "Kind"] if NOUN[x][1] in which])
        g = NOUN[n][1]
        if R.random() < 0.15 and art == "def":
            pl = NOUN[n][2]
            vs, ven = R.choice(ACC_V) if n not in PEOPLE_N else ("Ich sehe", "see")
            return item("Complete with the article: %s" % b("%s ____ %s." % (vs, pl)), "die", ["den", "der", "dem"],
                        "Plural accusative is %s, like the nominative: %s." % (b("die"), b("%s die %s." % (vs, pl))))
        vs, ven = R.choice(ACC_V)
        if n in PEOPLE_N:
            vs, ven = R.choice([("Ich sehe", "see"), ("Ich suche", "look for"), ("Ich kenne", "know"), ("Ich frage", "ask")] if art == "def" else [("Ich sehe", "see"), ("Ich suche", "look for")])
        if (ven == "like") and art != "def":
            vs = "Ich kaufe"
        tab = DEF if art == "def" else INDEF
        ans = tab["acc"][g]
        nn = noun_case(n, g, "acc")
        sent = "%s ____ %s." % (vs, nn)
        w = [tab["nom"][g], tab["dat"][g]] + [x for x in (["den", "der", "das", "die", "dem"] if art == "def" else ["ein", "eine", "einen", "einem", "einer"])
                                              if x not in (ans, tab["nom"][g], tab["dat"][g])]
        w = [x for x in w if x != ans and not (x == "die" and NOUN[n][2] == nn)]      # die Koffer would be a correct plural
        e = "%s is the direct object (accusative). %s is %s: %s → %s." % (b(n), b(n), GW[g], b(tab["nom"][g]), b(ans))
        if g != "m":
            e = "%s is the direct object (accusative). Only masculine changes; %s stays %s." % (b(n), GW[g], b(ans))
        if nn != n:
            e += " %s also adds -n (a weak noun)." % b(n)
        return item("Complete with the article: %s" % b(sent), ans, w[:3], e)
    return mk


def nom_acc_maker():
    """subject or object? Der Hund sieht den Mann. / Den Mann sieht der Hund."""
    def mk(R):
        a, c = R.sample(["Hund", "Lehrer", "Junge", "Arzt", "Bruder", "Vater", "Mann", "Freund"], 2)
        v, en = R.choice([("sieht", "sees"), ("fragt", "asks"), ("ruft", "calls"), ("sucht", "is looking for"), ("findet", "finds"), ("besucht", "visits")])
        if R.random() < 0.5:
            s = "Den %s %s der %s." % (noun_case(c, "m", "acc"), v, a)
        else:
            s = "Der %s %s den %s." % (a, v, noun_case(c, "m", "acc"))
        ans = "The %s %s the %s." % (NOUN[a][3], en, NOUN[c][3])
        w = ["The %s %s the %s." % (NOUN[c][3], en, NOUN[a][3])]
        w += ["The %s and the %s %s." % (NOUN[a][3], NOUN[c][3], {"sieht": "see", "fragt": "ask", "ruft": "call", "sucht": "are looking", "findet": "find", "besucht": "visit"}[v]),
              "The %s %s himself." % (NOUN[c][3], en)]
        return item("What does %s mean?" % b(s), ans, w,
                    "%s is the subject (nominative), %s is the object (accusative), whatever the word order." % (b("der " + a), b("den " + noun_case(c, "m", "acc"))), en=True)
    return mk


def kein_maker():
    def mk(R):
        n = R.choice(THINGS)
        g = NOUN[n][1]
        c = R.choice(["nom", "acc"])
        if c == "nom":
            sent = "Das ist ____ %s." % n
        else:
            sent = "Ich habe ____ %s." % n
        ans = KEIN[c][g]
        w = [x for x in ("kein", "keine", "keinen", "keinem", "keiner", "nicht") if x != ans and not (x == "keine" and c == "acc" and NOUN[n][2] == n)]
        return item("Complete with %s: %s" % (b("kein"), b(sent)), ans, near(ans, w, R),
                    "%s works like %s: %s → %s." % (b("kein"), b("ein"), b(INDEF[c][g] + " " + n), b(ans + " " + n)))
    return mk


DAT_V = [("Ich gebe ____ %s das Buch.", "give"), ("Ich helfe ____ %s.", "help"), ("Ich schreibe ____ %s eine Karte.", "write"),
         ("Ich zeige ____ %s die Fotos.", "show"), ("Ich danke ____ %s.", "thank"), ("Das Fahrrad gehört ____ %s.", "belong"), ("Ich schenke ____ %s ein Buch.", "give (as a present)"),
         ("Ich antworte ____ %s.", "answer")]


def dat_maker(art="def"):
    def mk(R):
        if R.random() < 0.2:
            n = R.choice(PEOPLE_N)
            pl = NOUN[n][2]
            pat, ven = R.choice(DAT_V)
            plc = noun_case(n, NOUN[n][1], "dat", pl=True)
            sent = pat % plc
            return item("Complete with the article (plural): %s" % b(sent), "den", ["die", "dem", "der"],
                        "Dative plural is %s, and the noun adds -n: %s." % (b("den"), b(sent.replace("____", "den"))))
        n = R.choice(PEOPLE_N + ["Hund", "Katze", "Pferd"])
        g = NOUN[n][1]
        pat, ven = R.choice(DAT_V) if n in PEOPLE_N else ("Ich helfe ____ %s.", "help")
        tab = DEF if art == "def" else INDEF
        ans = tab["dat"][g]
        nn = noun_case(n, g, "dat")
        sent = pat % nn
        w = [tab["acc"][g], tab["nom"][g]] + [x for x in (["dem", "der", "den", "das", "die"] if art == "def" else ["einem", "einer", "einen", "ein", "eine"])
                                              if x not in (ans, tab["acc"][g], tab["nom"][g])]
        if noun_case(n, g, "dat", pl=True) == nn:
            w = [x for x in w if x != "den"]                # den Mädchen would be a correct plural
        return item("Complete with the article: %s" % b(sent), ans, near(ans, w, R),
                    "The person who receives / is helped is in the dative. %s is %s: %s." % (b(n), GW[g], b(ans + " " + nn)))
    return mk


# prepositions
ACC_P = {"für": "for", "durch": "through", "gegen": "against", "ohne": "without", "um": "around"}
DAT_P = {"mit": "with", "bei": "at (someone’s place)", "nach": "after / to", "aus": "out of / from", "von": "from / of", "zu": "to", "seit": "since / for",
         "gegenüber": "opposite"}
PREP_S = [("Das Geschenk ist für ____ %s.", "für"), ("Wir laufen durch ____ %s.", "durch"), ("Ich fahre ohne ____ %s.", "ohne"),
          ("Er läuft gegen ____ %s.", "gegen"), ("Wir gehen um ____ %s.", "um"), ("Ich fahre mit ____ %s.", "mit"), ("Ich wohne bei ____ %s.", "bei"),
          ("Ich komme aus ____ %s.", "aus"), ("Das ist ein Brief von ____ %s.", "von"), ("Ich gehe zu ____ %s.", "zu"), ("Das Café ist gegenüber ____ %s.", "gegenüber")]
PREP_N = {"für": ["Lehrer", "Bruder", "Vater", "Mutter", "Kind", "Freundin", "Schwester"], "durch": ["Garten", "Stadt", "Haus", "Park"],
          "ohne": ["Bruder", "Freund", "Rucksack", "Jacke", "Handy", "Schlüssel"], "gegen": ["Baum", "Tür", "Fenster", "Tisch"],
          "um": ["Tisch", "Haus", "Stadt", "Baum"], "mit": ["Bus", "Zug", "Fahrrad", "Auto", "Freund", "Schwester", "Kind"],
          "bei": ["Freund", "Freundin", "Arzt", "Bruder", "Schwester"], "aus": ["Haus", "Schule", "Stadt", "Zimmer", "Kirche"],
          "von": ["Vater", "Mutter", "Lehrer", "Freund", "Freundin"], "zu": ["Schule", "Arzt", "Bahnhof", "Freund", "Kirche", "Museum"],
          "gegenüber": ["Kirche", "Schule", "Hotel", "Museum", "Bahnhof"]}
for _x in ("Park", "Bahnhof"):
    if _x not in NOUN:
        NOUN[_x] = (_x, "m", _x + "s" if _x == "Park" else "Bahnhöfe", "park" if _x == "Park" else "station")
CONTR = {("zu", "m"): "zum", ("zu", "n"): "zum", ("zu", "f"): "zur", ("bei", "m"): "beim", ("bei", "n"): "beim", ("von", "m"): "vom", ("von", "n"): "vom"}


def prep_maker(kind=("acc", "dat"), contract=False):
    rows = [r for r in PREP_S if ("acc" in kind and r[1] in ACC_P) or ("dat" in kind and r[1] in DAT_P)]

    def mk(R):
        pat, p = R.choice(rows)
        n = R.choice(PREP_N[p])
        g = NOUN[n][1]
        c = "acc" if p in ACC_P else "dat"
        ans = DEF[c][g]
        nn = noun_case(n, g, c)
        sent = pat % nn
        if contract and (p, g) in CONTR:
            full = sent.replace(" %s ____" % p, " ____")
            a2 = CONTR[(p, g)]
            w = ["%s %s" % (p, DEF[c][g]), "%s %s" % (p, DEF["acc" if c == "dat" else "dat"][g]), CONTR.get((p, "f" if g != "f" else "m"), p + " die")]
            return item("Complete with the short form: %s" % b(full), a2, [x for x in w if x != a2][:3],
                        "%s + %s = %s: %s." % (b(p), b(DEF[c][g]), b(a2), b(full.replace("____", a2))))
        w = [DEF["dat" if c == "acc" else "acc"][g], DEF["nom"][g]] + [x for x in ("den", "dem", "der", "das", "die") if x not in (ans,)]
        w = [x for x in dict.fromkeys(w) if x != ans]
        why = ("%s always takes the accusative (für, durch, gegen, ohne, um)" if c == "acc" else "%s always takes the dative (aus, bei, mit, nach, seit, von, zu, gegenüber)") % b(p)
        return item("Complete with the article: %s" % b(sent), ans, w[:3], "%s. %s is %s: %s." % (why, b(n), GW[g], b(sent.replace("____", ans))))
    return mk


def prep_case_maker(kind=("acc", "dat")):
    ps = ([p for p in ACC_P] if "acc" in kind else []) + ([p for p in DAT_P] if "dat" in kind else [])

    def mk(R):
        p = R.choice(ps)
        c = "accusative" if p in ACC_P else "dative"
        return item("Which case comes after %s (%s)?" % (b(p), ACC_P.get(p) or DAT_P.get(p)), c,
                    ["dative" if c == "accusative" else "accusative", "nominative", "genitive"],
                    "%s always takes the %s." % (b(p), c), en=True)
    return mk


# two-way prepositions
WECHSEL = [("in", "in / into"), ("an", "at / on (vertical)"), ("auf", "on (top of)"), ("über", "above / over"), ("unter", "under"), ("vor", "in front of"),
           ("hinter", "behind"), ("neben", "next to"), ("zwischen", "between")]
WO_S = [("Die Katze liegt %s ____ %s.", "dat", "where something is (wo?)"), ("Das Buch ist %s ____ %s.", "dat", "where something is (wo?)"),
        ("Ich lege das Buch %s ____ %s.", "acc", "movement to a place (wohin?)"), ("Er stellt die Lampe %s ____ %s.", "acc", "movement to a place (wohin?)"),
        ("Wir sitzen %s ____ %s.", "dat", "where something is (wo?)"), ("Ich hänge das Bild %s ____ %s.", "acc", "movement to a place (wohin?)"),
        ("Die Schuhe stehen %s ____ %s.", "dat", "where something is (wo?)"), ("Ich stelle den Korb %s ____ %s.", "acc", "movement to a place (wohin?)")]
WS_N = {"in": ["Schrank", "Tasche", "Zimmer", "Garten", "Küche"], "an": ["Wand", "Tür", "Fenster", "Tafel"], "auf": ["Tisch", "Stuhl", "Bett", "Sofa"],
        "über": ["Tisch", "Bett", "Sofa"], "unter": ["Tisch", "Bett", "Stuhl", "Sofa"], "vor": ["Tür", "Haus", "Fenster", "Schrank"],
        "hinter": ["Tür", "Haus", "Schrank", "Sofa"], "neben": ["Tisch", "Bett", "Lampe", "Fenster", "Schrank"]}
for _n, _g, _pl, _en in [("Schrank", "m", "Schränke", "closet"), ("Küche", "f", "Küchen", "kitchen"), ("Wand", "f", "Wände", "wall"), ("Tafel", "f", "Tafeln", "board"),
                         ("Sofa", "n", "Sofas", "sofa")]:
    NOUN.setdefault(_n, (_n, _g, _pl, _en))
IN_C = {("in", "m", "dat"): "im", ("in", "n", "dat"): "im", ("in", "n", "acc"): "ins", ("an", "m", "dat"): "am", ("an", "n", "dat"): "am", ("an", "n", "acc"): "ans"}


# which places make sense for which action
WO_P = {WO_S[0][0]: "in auf unter vor hinter neben", WO_S[1][0]: "in auf unter neben", WO_S[2][0]: "in auf unter neben", WO_S[3][0]: "in auf neben vor",
        WO_S[4][0]: "in an auf vor neben", WO_S[5][0]: "an über neben", WO_S[6][0]: "in unter vor hinter neben", WO_S[7][0]: "in auf hinter"}
WO_NOUN = {(WO_S[3][0], "in"): ["Zimmer", "Garten", "Küche", "Schrank"], (WO_S[4][0], "in"): ["Zimmer", "Garten", "Küche"], (WO_S[4][0], "an"): ["Fenster", "Tisch"],
           (WO_S[4][0], "auf"): ["Bett", "Sofa"], (WO_S[4][0], "vor"): ["Haus", "Fenster"], (WO_S[4][0], "neben"): ["Lampe", "Fenster", "Tür"],
           (WO_S[5][0], "an"): ["Wand", "Tür", "Tafel"], (WO_S[5][0], "neben"): ["Fenster", "Tür", "Schrank"], (WO_S[7][0], "in"): ["Garten", "Küche", "Zimmer"],
           (WO_S[7][0], "hinter"): ["Haus", "Schrank", "Sofa"]}


def two_way_maker(case=None):
    def mk(R):
        pat, c, why = R.choice([x for x in WO_S if case is None or x[1] == case])
        p = R.choice(WO_P[pat].split())
        n = R.choice(WO_NOUN.get((pat, p)) or WS_N[p])
        g = NOUN[n][1]
        ans = DEF[c][g]
        sent = pat % (p, n)
        other = DEF["acc" if c == "dat" else "dat"][g]
        w = [other] + [x for x in ("den", "dem", "der", "das", "die") if x not in (ans, other)]
        full = sent.replace("____", ans)
        short = IN_C.get((p, g, c))
        e = "%s + %s → %s: %s." % (b(p), why, CNAME_[c], b(full))
        if short:
            e += " Short form: %s." % b(full.replace(p + " " + ans, short))
        return item("Complete with the article: %s" % b(sent), ans, w[:3], e)
    return mk


CNAME_ = {"acc": "accusative", "dat": "dative"}


def wo_wohin_maker():
    rows = [("Ich gehe ins Kino.", "Wohin?"), ("Ich bin im Kino.", "Wo?"), ("Er legt das Handy auf den Tisch.", "Wohin?"), ("Das Handy liegt auf dem Tisch.", "Wo?"),
            ("Wir fahren in die Stadt.", "Wohin?"), ("Wir wohnen in der Stadt.", "Wo?"), ("Sie hängt die Jacke an die Tür.", "Wohin?"), ("Die Jacke hängt an der Tür.", "Wo?"),
            ("Der Ball rollt unter das Sofa.", "Wohin?"), ("Der Ball liegt unter dem Sofa.", "Wo?"), ("Ich setze mich neben den Lehrer.", "Wohin?"),
            ("Ich sitze neben dem Lehrer.", "Wo?"), ("Stell die Flasche in den Kühlschrank!", "Wohin?"), ("Die Flasche steht im Kühlschrank.", "Wo?"),
            ("Ich komme aus der Schule.", "Woher?"), ("Er kommt aus Spanien.", "Woher?"),
            ("Wir gehen in den Park.", "Wohin?"), ("Wir spielen im Park.", "Wo?"), ("Sie fährt an den See.", "Wohin?"), ("Sie schwimmt im See.", "Wo?"),
            ("Er stellt das Fahrrad vor das Haus.", "Wohin?"), ("Das Fahrrad steht vor dem Haus.", "Wo?"), ("Ich lege den Schlüssel neben die Lampe.", "Wohin?"),
            ("Der Schlüssel liegt neben der Lampe.", "Wo?"), ("Die Katze springt auf das Bett.", "Wohin?"), ("Die Katze schläft auf dem Bett.", "Wo?"),
            ("Wir fahren in die Berge.", "Wohin?"), ("Wir wandern in den Bergen.", "Wo?"), ("Er hängt die Lampe über den Tisch.", "Wohin?"),
            ("Die Lampe hängt über dem Tisch.", "Wo?"), ("Sie kommt gerade vom Arzt.", "Woher?"), ("Das Paket kommt aus Österreich.", "Woher?"),
            ("Ich gehe zur Bäckerei.", "Wohin?"), ("Ich arbeite in einer Bäckerei.", "Wo?"), ("Der Hund läuft hinter das Haus.", "Wohin?"),
            ("Der Hund schläft hinter dem Haus.", "Wo?"), ("Wir kommen aus dem Kino.", "Woher?"), ("Wir sind im Kino.", "Wo?")]

    def mk(R):
        s, a = R.choice(rows)
        w = [x for x in ("Wo?", "Wohin?", "Woher?", "Wann?") if x != a]
        why = {"Wo?": "a position (dative)", "Wohin?": "movement to a place (accusative)", "Woher?": "where something comes from"}[a]
        return item("Which question does %s answer?" % b(s), a, w, "%s describes %s, so it answers %s." % (b(s), why, b(a)))
    return mk


# possessives
POSS_P = [(0, "mein", "my", "Ich"), (1, "dein", "your", "Du"), (2, "sein", "his", "Er"), (2, "ihr", "her", "Lena"), (3, "unser", "our", "Wir"),
          (4, "euer", "your (plural)", "Ihr"), (5, "ihr", "their", "Meine Eltern")]
HAVE = {0: "habe", 1: "hast", 2: "hat", 3: "haben", 4: "habt", 5: "haben"}


def possessive_maker(cases=("nom", "acc")):
    def mk(R):
        p, st, en, sub = R.choice(POSS_P)
        c = R.choice(cases)
        n = R.choice(["Bruder", "Schwester", "Freund", "Freundin", "Lehrer", "Lehrerin", "Mutter", "Vater", "Arzt"] if c == "dat" else THINGS[:30] + ["Bruder", "Schwester", "Freund", "Freundin", "Lehrer"])
        g = NOUN[n][1]
        pl = R.random() < 0.15 and c != "dat" and NOUN[n][2] != n
        gg = "pl" if pl else g
        nn = NOUN[n][2] if pl else n
        ans = S.poss(st, c, gg) if st != "euer" else S.poss("euer", c, gg)
        if c == "nom":
            sent = "Wo ist ____ %s?" % nn if not pl else "Wo sind ____ %s?" % nn
            q = "Complete with “%s”: %s" % (en, b(sent))
        elif c == "acc":
            sent = "%s %s ____ %s gefunden." % (sub, HAVE[p], nn)
            q = "Complete with “%s” (accusative): %s" % (en, b(sent))
        else:
            sent = "%s %s mit ____ %s gesprochen." % (sub, HAVE[p], noun_case(n, g, "dat"))
            q = "Complete with “%s” (dative): %s" % (en, b(sent))
        cands = [S.poss(st, x, gg) for x in ("nom", "acc", "dat")] + [S.poss(o, c, gg) for o in ("mein", "dein", "sein", "ihr", "unser") if o != st]
        w = [x for x in dict.fromkeys(cands) if x != ans]
        return item(q, ans, near(ans, w, R),
                    "“%s” = %s. %s is %s%s, so the ending is the same as for %s: %s." % (en, b(st), b(nn), "plural" if pl else GW[g], {"nom": "", "acc": " accusative", "dat": " dative"}[c],
                                                                                      b(INDEF[c][g] if not pl else KEIN[c]["pl"]), b(ans + " " + nn)))
    return mk


def poss_choice_maker():
    rows = [("Lena", "f", "her"), ("Jonas", "m", "his"), ("Meine Eltern", "pl", "their"), ("Wir", "1pl", "our"), ("Ihr", "2pl", "your")]

    def mk(R):
        who, g, en = R.choice(rows)
        st = {"f": "ihr", "m": "sein", "pl": "ihr", "1pl": "unser", "2pl": "euer"}[g]
        verb = {"f": "sucht", "m": "sucht", "pl": "suchen", "1pl": "suchen", "2pl": "sucht"}[g]
        n = R.choice(["Hund", "Katze", "Fahrrad", "Rucksack", "Jacke", "Handy"])
        ng = NOUN[n][1]
        ans = S.poss(st, "acc", ng)
        w = [S.poss(o, "acc", ng) for o in ("sein", "ihr", "unser", "euer", "dein") if S.poss(o, "acc", ng) != ans]
        return item("%s %s ____ %s. (= %s %s)" % (b(who), b(verb), b(n), en, NOUN[n][3]), ans, near(ans, w, R),
                    "“%s” = %s; %s is %s accusative: %s." % (en, b(st), b(n), GW[ng], b(ans + " " + n)))
    return mk


# personal pronouns in the accusative / dative
PP = {"nom": ["ich", "du", "er", "sie", "es", "wir", "ihr", "sie", "Sie"], "acc": ["mich", "dich", "ihn", "sie", "es", "uns", "euch", "sie", "Sie"],
      "dat": ["mir", "dir", "ihm", "ihr", "ihm", "uns", "euch", "ihnen", "Ihnen"]}
PP_EN = ["me", "you", "him", "her", "it", "us", "you (all)", "them", "you (formal)"]
PP_ACC_S = [("Ich sehe ____.", "see"), ("Er fragt ____.", "ask"), ("Wir besuchen ____.", "visit"), ("Sie ruft ____ an.", "call"), ("Ich liebe ____.", "love"),
            ("Kennst du ____?", "know"), ("Ich warte auf ____.", "wait for"), ("Das ist für ____.", "for")]
PP_DAT_S = [("Ich helfe ____.", "help"), ("Er gibt ____ das Buch.", "give"), ("Wie geht es ____?", "how is"), ("Das gehört ____.", "belong"),
            ("Ich danke ____.", "thank"), ("Kommst du mit ____?", "with"), ("Ich schreibe ____ eine E-Mail.", "write"), ("Das Kleid gefällt ____.", "like")]


def pers_pron_maker(cases=("acc", "dat")):
    def mk(R):
        c = R.choice(cases)
        s, en = R.choice(PP_ACC_S if c == "acc" else PP_DAT_S)
        i = R.choice([0, 1, 2, 3, 5, 6, 7])
        if s.startswith("Ich") and i == 0 or s.startswith("Er") and i == 2 or s.startswith("Wir") and i == 5 or s.startswith("Kennst du") and i == 1:
            i = 7
        ans = PP[c][i]
        oc = "dat" if c == "acc" else "acc"
        w = [PP[oc][i], PP["nom"][i]] + [PP[c][j] for j in (0, 1, 2, 3, 5, 7) if PP[c][j] != ans]
        w = [x for x in dict.fromkeys(w) if x != ans and x.lower() != ans.lower()]
        why = ("%s takes the accusative" if c == "acc" else "%s takes the dative") % b(s.split("____")[0].split()[-1] if "auf" in s or "für" in s or "mit" in s else s.split()[1] if not s.startswith("Wie") else "es geht + dative")
        return item("Complete with the pronoun for “%s”: %s" % (PP_EN[i], b(s)), ans, near(ans, w, R),
                    "“%s” after %s is %s in the %s: %s." % (PP_EN[i], b(s.replace("____", "…")), b(ans), CNAME_[c], b(s.replace("____", ans))))
    return mk


# comparison
CMP = [("groß", "größer", "am größten", "tall / big"), ("klein", "kleiner", "am kleinsten", "small"), ("alt", "älter", "am ältesten", "old"),
       ("jung", "jünger", "am jüngsten", "young"), ("schnell", "schneller", "am schnellsten", "fast"), ("langsam", "langsamer", "am langsamsten", "slow"),
       ("teuer", "teurer", "am teuersten", "expensive"), ("billig", "billiger", "am billigsten", "cheap"), ("warm", "wärmer", "am wärmsten", "warm"),
       ("kalt", "kälter", "am kältesten", "cold"), ("lang", "länger", "am längsten", "long"), ("kurz", "kürzer", "am kürzesten", "short"),
       ("stark", "stärker", "am stärksten", "strong"), ("klug", "klüger", "am klügsten", "clever"), ("schön", "schöner", "am schönsten", "beautiful"),
       ("interessant", "interessanter", "am interessantesten", "interesting"), ("lustig", "lustiger", "am lustigsten", "funny"),
       ("gut", "besser", "am besten", "good"), ("viel", "mehr", "am meisten", "much"), ("gern", "lieber", "am liebsten", "gladly (like)"),
       ("hoch", "höher", "am höchsten", "high"), ("nah", "näher", "am nächsten", "near"), ("dunkel", "dunkler", "am dunkelsten", "dark")]
CMP_SUBJ = [("Mein Bruder", "meine Schwester"), ("Berlin", "Bonn"), ("Der Zug", "der Bus"), ("Die Katze", "der Hund"), ("Das Buch", "der Film"),
            ("Mein Opa", "meine Oma"), ("Der Sommer", "der Winter"), ("Lena", "Jonas")]
CMP_OK = {"Mein Bruder": "groß klein alt jung stark klug lustig schnell langsam", "Berlin": "groß interessant teuer",
          "Der Zug": "schnell langsam teuer billig lang kurz", "Die Katze": "klein groß alt jung schnell langsam lustig klug",
          "Das Buch": "gut interessant lang kurz lustig teuer billig", "Mein Opa": "alt jung groß klein stark lustig", "Der Sommer": "warm schön",
          "Lena": "groß klein alt jung stark klug lustig schnell langsam"}


def wrong_comp(a, c):
    if a in ("gut",):
        return ["guter", "mehr gut"]
    if a == "viel":
        return ["vieler"]
    plain = a + ("er" if not a.endswith("e") else "r")
    out = [plain] if plain != c else []
    return out + ["mehr " + a]


def compar_maker():
    def mk(R):
        s, o = R.choice(CMP_SUBJ)
        a = R.choice([x for x in CMP if x[0] in CMP_OK[s].split()])
        r = R.random()
        if r < 0.55:
            sent = "%s ist ____ als %s." % (s, o)
            ans = a[1]
            w = wrong_comp(a[0], a[1]) + [a[2], a[0], "so " + a[0]]
            return item("Complete with the comparative (%s): %s" % (a[3], b(sent)), ans, near(ans, [x for x in w if x != ans], R),
                        "Comparative = adjective + -er%s, and “than” is %s: %s." % (", often with an umlaut" if any(ch in a[1] for ch in "äöü") and not any(ch in a[0] for ch in "äöü") else "", b("als"), b(sent.replace("____", ans))))
        if r < 0.8 and s not in ("Berlin", "Der Sommer"):
            sent = "%s ist so %s ____ %s." % (s, a[0], o)
            return item("Complete (as … as): %s" % b(sent), "wie", ["als", "dass", "wenn"], "Equal comparison: %s + adjective + %s: %s." % (b("so"), b("wie"), b(sent.replace("____", "wie"))))
        sent = "Von allen ist %s ____." % s.replace("Mein ", "mein ").replace("Die ", "die ").replace("Der ", "der ").replace("Das ", "das ")
        ans = a[2]
        w = [a[1], "am " + a[0] + "sten", "der " + a[1]]
        if ans == "am " + a[0] + "sten":
            w[1] = "am " + a[0] + "esten" if not a[0].endswith(("t", "z", "ß", "s")) else "am " + a[0] + "sten" + "s"
        return item("Complete with the superlative (%s): %s" % (a[3], b(sent)), ans, near(ans, [x for x in w if x != ans], R),
                    "Superlative after %s: %s." % (b("sein"), b("am … -sten") + " → " + b(ans)))
    return mk


IRR_CMP = [("Ich spiele ____ Tennis als Fußball. (prefer)", "lieber", ["gerner", "mehr gern", "besser"], "gern → lieber → am liebsten"),
           ("Pizza schmeckt mir ____ als Salat. (better)", "besser", ["guter", "mehr gut", "lieber"], "gut → besser → am besten"),
           ("Wir haben ____ Zeit als ihr. (more)", "mehr", ["vieler", "viel", "am meisten"], "viel → mehr → am meisten"),
           ("Die Zugspitze ist der ____ Berg in Deutschland. (highest)", "höchste", ["hochste", "hohste", "höhere"], "hoch → höher → am höchsten / der höchste"),
           ("Die Schule ist ____ als der Park. (nearer)", "näher", ["naher", "nahher", "nächste"], "nah → näher → am nächsten"),
           ("Am ____ esse ich Schokolade. (most of all)", "liebsten", ["meisten", "besten", "gernsten"], "gern → lieber → am liebsten"),
           ("Er läuft am ____. (fastest)", "schnellsten", ["schnellesten", "schneller", "schnellen"], "schnell → am schnellsten"),
           ("Sie ist die ____ Schülerin der Klasse. (best)", "beste", ["guteste", "besser", "bestes"], "gut → besser → der / die / das beste"),
           ("Der Rhein ist ____ als die Mosel. (longer)", "länger", ["langer", "mehr lang", "längst"], "lang → länger (umlaut)"),
           ("Im Winter ist es ____ als im Herbst. (colder)", "kälter", ["kalter", "mehr kalt", "kältest"], "kalt → kälter (umlaut)"),
           ("Mein Opa ist ____ als meine Oma. (older)", "älter", ["alter", "mehr alt", "ältest"], "alt → älter (umlaut)"),
           ("Die meisten Leute finden Berlin ____ als Bonn. (more interesting)", "interessanter", ["mehr interessant", "interessantiger", "am interessantesten"], "German never uses “mehr” for the comparative: interessanter")]


def irr_comp_maker():
    return bank_maker([("Complete: %s" % b(s.split(" (")[0]) + " (" + s.split(" (")[1], a, w, "%s: %s." % (why, b(s.split(" (")[0].replace("____", a)))) for s, a, w, why in IRR_CMP])


# es gibt / countries
COUNTRIES = [("Deutschland", "Germany", "nach Deutschland", "aus Deutschland"), ("Österreich", "Austria", "nach Österreich", "aus Österreich"),
             ("die Schweiz", "Switzerland", "in die Schweiz", "aus der Schweiz"), ("Frankreich", "France", "nach Frankreich", "aus Frankreich"),
             ("Spanien", "Spain", "nach Spanien", "aus Spanien"), ("Italien", "Italy", "nach Italien", "aus Italien"), ("die Türkei", "Turkey", "in die Türkei", "aus der Türkei"),
             ("die USA", "the USA", "in die USA", "aus den USA"), ("England", "England", "nach England", "aus England"), ("Japan", "Japan", "nach Japan", "aus Japan"),
             ("die Niederlande", "the Netherlands", "in die Niederlande", "aus den Niederlanden"), ("Polen", "Poland", "nach Polen", "aus Polen")]


def country_maker():
    def mk(R):
        de, en, to, fr = R.choice(COUNTRIES)
        if R.random() < 0.5:
            others = ["nach " + de.replace("die ", ""), "in " + de, "zu " + de.replace("die ", "der ")]
            if to.startswith("nach"):
                others = ["in " + de, "zu " + de, "nach dem " + de]
            return item("How do you say “to %s”? (Ich fahre ____.)" % en, to, [x for x in others if x != to],
                        ("Countries without an article take %s. " % b("nach")) + ("Countries with an article (die Schweiz, die Türkei, die USA) take %s: %s." % (b("in + accusative"), b(to)) if to.startswith("in") else b(to) + "."))
        w = ["von " + de.replace("die ", ""), "aus " + de if fr != "aus " + de else "von " + de, "nach " + de.replace("die ", "")]
        return item("How do you say “from %s”? (Ich komme ____.)" % en, fr, [x for x in w if x != fr],
                    "“From” a country is %s + dative: %s." % (b("aus"), b(fr)))
    return mk


def es_gibt_maker():
    rows = [("In meiner Stadt ____ ein Kino.", "gibt es", ["ist es", "es gibt", "hat es"], "es gibt + accusative = there is / there are. After a time or place at the start, the verb comes second: gibt es."),
            ("____ einen Park in der Nähe.", "Es gibt", ["Es ist", "Gibt es", "Da sind"], "es gibt + accusative = there is"),
            ("____ hier einen Supermarkt?", "Gibt es", ["Es gibt", "Ist es", "Hat es"], "In a question the verb comes first: Gibt es …?"),
            ("Im Kühlschrank ____ keine Milch mehr.", "gibt es", ["ist es", "es gibt", "sind es"], "es gibt is used for both singular and plural."),
            ("Es gibt ____ Bahnhof in unserem Dorf.", "keinen", ["kein", "nicht", "keine"], "es gibt takes the accusative: kein Bahnhof → keinen Bahnhof."),
            ("Es gibt ____ Problem.", "ein", ["einen", "eine", "einem"], "Problem is neuter: ein Problem."),
            ("Heute ____ Spaghetti zum Mittagessen.", "gibt es", ["sind es", "es gibt", "haben es"], "es gibt also means “there is (food)”."),
            ("Es gibt viele ____ in Berlin.", "Museen", ["Museums", "Museum", "Museumen"], "das Museum → die Museen.")]
    return bank_maker([("Complete: %s" % b(s), a, w, "%s %s" % (why, b(s.replace("____", a)))) for s, a, w, why in rows])


# ------------------------------------------------------------------ more data (pool sizes)
QW += [("____ fängt das Konzert an?", "Wann", "Um halb acht."), ("____ hat dir das Buch gegeben?", "Wer", "Meine Tante."), ("____ trinkst du?", "Was", "Einen Tee."),
       ("____ lange dauert der Film?", "Wie", "Zwei Stunden."), ("____ oft spielst du Tennis?", "Wie", "Zweimal pro Woche."), ("____ fährt der Bus?", "Wohin", "Zum Bahnhof."),
       ("____ kommt der Zug?", "Woher", "Aus München."), ("____ ist mein Handy?", "Wo", "Auf dem Tisch."), ("____ lachst du?", "Warum", "Weil der Film so lustig ist."),
       ("____ Jacke gehört dir?", "Welche", "Die rote."), ("____ Schuhe kaufst du?", "Welche", "Die schwarzen."), ("____ Zimmer ist deins?", "Welches", "Das kleine."),
       ("____ Leute kommen zur Party?", "Wie viele", "Ungefähr zwanzig."), ("____ Zucker nimmst du?", "Wie viel", "Zwei Löffel."), ("____ rufst du an?", "Wen", "Meinen Opa."),
       ("____ schenkst du die Blumen?", "Wem", "Meiner Mutter."), ("____ gehört der Hund?", "Wem", "Dem Nachbarn."), ("____ triffst du heute?", "Wen", "Meine Freundin."),
       ("____ wohnt neben dir?", "Wer", "Familie Weber."), ("____ isst du zum Frühstück?", "Was", "Ein Brot mit Käse."), ("____ geht es dir?", "Wie", "Gut, danke."),
       ("____ hast du Ferien?", "Wann", "Im Juli."), ("____ lernst du für den Test?", "Wo", "In der Bibliothek."), ("____ fährst du am Wochenende?", "Wohin", "Zu meiner Oma."),
       ("____ ist dein Hund so nass?", "Warum", "Weil er im See geschwommen ist."), ("____ ist deine Lieblingsfarbe?", "Was", "Grün."),
       ("____ ist das Wetter heute?", "Wie", "Sonnig und warm."), ("____ hat Lena Geburtstag?", "Wann", "Am zwölften März.")]
QFORM += [("Du gehst morgen schwimmen.", "Gehst du morgen schwimmen?", ["Du morgen schwimmen gehst?", "Geht du morgen schwimmen?", "Tust du morgen schwimmen gehen?"]),
          ("Sie sprechen Deutsch.", "Sprechen Sie Deutsch?", ["Sie Deutsch sprechen?", "Spricht Sie Deutsch?", "Sprechen Deutsch Sie?"]),
          ("Er hat eine Schwester.", "Hat er eine Schwester?", ["Er eine Schwester hat?", "Habt er eine Schwester?", "Hat eine Schwester er?"]),
          ("Ihr wohnt in Wien.", "Wohnt ihr in Wien?", ["Ihr in Wien wohnt?", "Wohnen ihr in Wien?", "Wohnt in Wien ihr?"]),
          ("Du musst heute arbeiten.", "Musst du heute arbeiten?", ["Du heute arbeiten musst?", "Musst heute arbeiten du?", "Muss du heute arbeiten?"]),
          ("Mia fährt nach Berlin.", "Fährt Mia nach Berlin?", ["Mia nach Berlin fährt?", "Fahrt Mia nach Berlin?", "Fährt nach Berlin Mia?"]),
          ("Du siehst gern fern.", "Siehst du gern fern?", ["Fernsiehst du gern?", "Siehst du fern gern?", "Du gern fernsiehst?"]),
          ("Ihr habt Hunger.", "Habt ihr Hunger?", ["Ihr Hunger habt?", "Hat ihr Hunger?", "Haben ihr Hunger?"]),
          ("Er ist nach Hause gegangen.", "Ist er nach Hause gegangen?", ["Ist nach Hause gegangen er?", "Er nach Hause gegangen ist?", "Hat er nach Hause gegangen?"]),
          ("Du liest die Zeitung.", "Liest du die Zeitung?", ["Lest du die Zeitung?", "Du die Zeitung liest?", "Tust du die Zeitung lesen?"]),
          ("Ihr könnt gut tanzen.", "Könnt ihr gut tanzen?", ["Ihr gut tanzen könnt?", "Können ihr gut tanzen?", "Könnt ihr tanzen gut?"]),
          ("Der Film ist spannend.", "Ist der Film spannend?", ["Der Film spannend ist?", "Ist spannend der Film?", "Sind der Film spannend?"])]
PREP_S += [("Ich kaufe Blumen für ____ %s.", "für"), ("Er geht ohne ____ %s zur Schule.", "ohne"), ("Der Ball fliegt gegen ____ %s.", "gegen"),
           ("Wir fahren mit ____ %s in die Stadt.", "mit"), ("Ich spreche oft mit ____ %s.", "mit"), ("Er kommt gerade aus ____ %s.", "aus"),
           ("Ich habe eine Karte von ____ %s bekommen.", "von"), ("Heute Abend gehe ich zu ____ %s.", "zu"), ("Nach ____ %s gehe ich nach Hause.", "nach"),
           ("Ich übernachte heute bei ____ %s.", "bei")]
PREP_N.update({"für": PREP_N["für"] + ["Oma", "Opa", "Lehrerin", "Freund", "Nachbarn"], "ohne": PREP_N["ohne"] + ["Schwester", "Tasche", "Mütze", "Brille"],
               "gegen": PREP_N["gegen"] + ["Wand", "Auto"], "durch": PREP_N["durch"] + ["Wald", "Dorf", "Tunnel"],
               "mit": PREP_N["mit"] + ["Oma", "Opa", "Lehrerin", "Mutter", "Vater", "Bruder"], "bei": PREP_N["bei"] + ["Oma", "Opa", "Tante", "Onkel"],
               "aus": PREP_N["aus"] + ["Kino", "Supermarkt", "Bad", "Garten", "Museum"], "von": PREP_N["von"] + ["Oma", "Opa", "Tante", "Onkel", "Schwester"],
               "zu": PREP_N["zu"] + ["Oma", "Opa", "Tante", "Supermarkt", "Post", "Bäckerei", "Party"], "nach": ["Schule", "Film", "Essen", "Training", "Party", "Unterricht"],
               "gegenüber": PREP_N["gegenüber"] + ["Post", "Supermarkt", "Kino", "Rathaus"]})
for _n, _g, _pl, _en in [("Oma", "f", "Omas", "grandma"), ("Opa", "m", "Opas", "grandpa"), ("Nachbarn", "m", "Nachbarn", "neighbor"), ("Mütze", "f", "Mützen", "hat"),
                         ("Brille", "f", "Brillen", "glasses"), ("Wald", "m", "Wälder", "forest"), ("Dorf", "n", "Dörfer", "village"), ("Tunnel", "m", "Tunnel", "tunnel"),
                         ("Tante", "f", "Tanten", "aunt"), ("Onkel", "m", "Onkel", "uncle"), ("Kino", "n", "Kinos", "movie theater"), ("Supermarkt", "m", "Supermärkte", "supermarket"),
                         ("Bad", "n", "Bäder", "bathroom"), ("Post", "f", "Posten", "post office"), ("Bäckerei", "f", "Bäckereien", "bakery"), ("Party", "f", "Partys", "party"),
                         ("Essen", "n", "Essen", "meal"), ("Training", "n", "Trainings", "training"), ("Unterricht", "m", "Unterrichte", "lessons"), ("Rathaus", "n", "Rathäuser", "town hall")]:
    NOUN.setdefault(_n, (_n, _g, _pl, _en))
NOUN["Nachbarn"] = ("Nachbarn", "m", "Nachbarn", "neighbor")
QFORM += [("Sie hat ein Auto.", "Hat sie ein Auto?", ["Sie ein Auto hat?", "Haben sie ein Auto?", "Hat ein Auto sie?"])]
