# -*- coding: utf-8 -*-
"""French for English speakers: makers (part 2) — greetings, numbers, dates, time, être / avoir, aller, questions,
negation, possessives, demonstratives, partitive articles, prepositions with places, opinions."""
import re
from fl_core import item, near, bank_maker, pairs_maker
import fl_fr as S
from fl_fr import V, b, cap, el, vow, subj, low, PNAME, TNAME
import fr_common as FC


# ------------------------------------------------------------------ greetings
GREET = [
    ("Salut ! Ça va ?", "Hi! How are you?"), ("Bonjour.", "Hello / Good morning."), ("Bonsoir.", "Good evening."), ("Bonne nuit.", "Good night."),
    ("Au revoir.", "Goodbye."), ("À bientôt.", "See you soon."), ("À demain.", "See you tomorrow."), ("À plus tard.", "See you later."),
    ("Comment tu t’appelles ?", "What is your name?"), ("Je m’appelle Chloé.", "My name is Chloé."), ("Tu as quel âge ?", "How old are you?"),
    ("J’ai douze ans.", "I am twelve years old."), ("Où habites-tu ?", "Where do you live?"), ("J’habite à Marseille.", "I live in Marseille."),
    ("Tu es d’où ?", "Where are you from?"), ("Je suis de Lyon.", "I am from Lyon."), ("Enchanté.", "Pleased to meet you."),
    ("Ça va bien, merci.", "I am fine, thanks."), ("Ça ne va pas.", "I am not OK."), ("Comme ci, comme ça.", "So-so."), ("Et toi ?", "And you?"),
    ("S’il te plaît.", "Please (to a friend)."), ("S’il vous plaît.", "Please (formal)."), ("Merci beaucoup.", "Thank you very much."),
    ("De rien.", "You’re welcome."), ("Pardon.", "Sorry / Excuse me."), ("Je suis désolé.", "I am sorry."),
    ("C’est quand, ton anniversaire ?", "When is your birthday?"), ("Mon anniversaire, c’est le cinq mai.", "My birthday is on May 5."),
    ("Tu as des frères et sœurs ?", "Do you have any brothers or sisters?"), ("Comment dit-on « book » en français ?", "How do you say “book” in French?"),
    ("Je ne comprends pas.", "I don’t understand."), ("Tu peux répéter, s’il te plaît ?", "Can you repeat, please?"), ("Ça s’écrit comment ?", "How do you spell it?"),
    ("Je te présente mon ami Thomas.", "This is my friend Thomas."), ("Quelle heure est-il ?", "What time is it?"), ("Bienvenue !", "Welcome!"),
    ("Comment allez-vous ?", "How are you? (formal)"), ("Joyeux anniversaire !", "Happy birthday!"), ("Tu parles anglais ?", "Do you speak English?"),
    ("Bonne journée !", "Have a nice day!"), ("Bon appétit !", "Enjoy your meal!"),
]
SITUATION = [
    ("You meet your teacher at 9 a.m. What do you say?", "Bonjour, madame.", ["Bonsoir, madame.", "Bonne nuit, madame.", "Salut, madame."], "In the day, use <b>Bonjour</b>; <b>Salut</b> is only for friends."),
    ("You meet a friend at 8 p.m. What do you say?", "Bonsoir !", ["Bonne nuit !", "Bonne journée !", "Au revoir !"], "In the evening, say <b>Bonsoir</b>. <b>Bonne nuit</b> is only for going to bed."),
    ("You go to bed. What do you say to your family?", "Bonne nuit !", ["Bonsoir !", "Bonjour !", "Enchanté !"], "At bedtime, use <b>Bonne nuit</b>."),
    ("Someone says “Merci.” What do you answer?", "De rien.", ["S’il te plaît.", "Pardon.", "Au revoir."], "<b>De rien</b> means “you’re welcome”."),
    ("You want to know someone’s name. What do you ask?", "Comment tu t’appelles ?", ["Tu as quel âge ?", "Où habites-tu ?", "Ça va ?"], "<b>Comment tu t’appelles ?</b> means “What is your name?”."),
    ("You want to know someone’s age. What do you ask?", "Tu as quel âge ?", ["Comment tu t’appelles ?", "Tu es d’où ?", "Ça va ?"], "Age uses <b>avoir</b>: <b>Tu as quel âge ?</b>"),
    ("You did not understand the teacher. What do you say?", "Je ne comprends pas.", ["Je n’aime pas.", "Je ne sais pas nager.", "De rien."], "<b>Je ne comprends pas</b> means “I don’t understand”."),
    ("You meet someone for the first time. What do you say?", "Enchanté.", ["Désolé.", "À demain.", "Et toi ?"], "<b>Enchanté</b> means “pleased to meet you”."),
    ("You bump into someone. What do you say?", "Pardon !", ["De rien !", "Enchanté !", "Bonsoir !"], "<b>Pardon</b> means “sorry / excuse me”."),
    ("You leave and will see your friend the next day. What do you say?", "À demain !", ["À plus tard !", "Bonjour !", "Bienvenue !"], "<b>À demain</b> means “see you tomorrow”."),
    ("A friend asks “Ça va ?” and you feel great. What do you answer?", "Ça va très bien, merci.", ["Comme ci, comme ça.", "Ça ne va pas.", "Je m’appelle Paul."], "<b>Très bien</b> means “very well”."),
    ("You want the teacher to say it again. What do you say?", "Vous pouvez répéter, s’il vous plaît ?", ["Comment vous appelez-vous ?", "Quelle heure est-il ?", "À bientôt !"], "<b>Répéter</b> means “to repeat”; use <b>vous</b> with a teacher."),
    ("You ask a classmate where they are from. What do you say?", "Tu es d’où ?", ["Où habites-tu ?", "Ça va ?", "C’est quand ?"], "Origin uses <b>être de</b>: <b>Tu es d’où ?</b>"),
    ("You introduce your friend Thomas. What do you say?", "Je te présente Thomas.", ["Je m’appelle Thomas.", "Je suis de Thomas.", "J’ai Thomas."], "<b>Je te présente</b> introduces someone."),
    ("You want to know the time. What do you ask?", "Quelle heure est-il ?", ["Ça va ?", "Tu as quel âge ?", "Où est-il ?"], "<b>Quelle heure est-il ?</b> asks the time."),
    ("You ask an adult you don’t know how they are. What do you say?", "Comment allez-vous ?", ["Ça va, toi ?", "Salut, ça va ?", "Tu vas bien ?"], "With adults you don’t know, use <b>vous</b>: <b>Comment allez-vous ?</b>"),
    ("Your family starts eating. What do you say?", "Bon appétit !", ["Bonne nuit !", "Bienvenue !", "À bientôt !"], "<b>Bon appétit</b> is said before a meal."),
]


def greet_makers():
    m1 = pairs_maker(GREET, "What does <b>{t}</b> mean?", "How do you say “{g}” in French?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")
    return m1, bank_maker(SITUATION)


# ------------------------------------------------------------------ numbers
def num_words(n):
    if n == 1000000:
        return "un million"
    if n > 1000000 and n % 1000000 == 0:
        return FC.lettres(n // 1000000) + " millions"
    return FC.lettres(n)


def fmt(n):
    return "{:,}".format(n) if n >= 10000 else str(n)


def number_maker(lo, hi):
    def mk(R):
        n = R.randint(lo, hi)
        ans = num_words(n)
        cands = set()
        for d in (1, -1, 10, -10, 2, 20, 100, -100, 1000):
            if lo <= n + d <= hi:
                cands.add(n + d)
        t, u = divmod(n % 100, 10)
        if 70 <= n % 100 < 80:
            cands.add(n - 10)
        if 90 <= n % 100 < 100:
            cands.add(n - 10)
        if 60 <= n % 100 < 70:
            cands.add(n + 10)
        if 80 <= n % 100 < 90:
            cands.add(n + 10)
        cands = [c for c in cands if c != n and c >= 0 and lo <= c <= hi + 20]
        if R.random() < 0.5:
            w = near(ans, [num_words(c) for c in cands], R)
            e = "%s = %s." % (fmt(n), b(ans))
            if 70 <= n % 100 < 100:
                e += " 70–99 are built on 60 and 80: soixante-dix = 60 + 10, quatre-vingt-dix = 4 × 20 + 10."
            return item("How do you write %s in French?" % fmt(n), ans, w, e)
        w = [fmt(c) for c in R.sample(cands, min(3, len(cands)))]
        return item("What number is %s?" % b(ans), fmt(n), w, "%s = %s." % (b(ans), fmt(n)))
    return mk


def sum_maker(hi):
    def mk(R):
        a, c = R.randint(1, hi // 2), R.randint(1, hi // 2)
        op = R.choice(["plus", "moins"])
        if op == "moins" and a < c:
            a, c = c, a
        r = a + c if op == "plus" else a - c
        if r <= 0:
            return None
        ans = num_words(r)
        w = near(ans, [num_words(x) for x in (r + 1, r - 1, r + 10, r - 10, a + c if op == "moins" else a - c, r + 20) if 0 < x <= 2 * hi and x != r], R)
        return item("Solve in French: %s" % b("%s %s %s = ?" % (num_words(a), op, num_words(c))), ans, w,
                    "%d %s %d = %d, %s." % (a, "+" if op == "plus" else "−", c, r, b(ans)))
    return mk


def price_maker():
    items_ = [("un croissant", "a croissant", (1, 3)), ("un livre", "a book", (8, 25)), ("un tee-shirt", "a T-shirt", (10, 30)), ("un vélo", "a bike", (150, 600)),
              ("un ordinateur", "a computer", (400, 1200)), ("une voiture", "a car", (12000, 40000)), ("un billet de train", "a train ticket", (20, 120)),
              ("une pizza", "a pizza", (9, 18)), ("un sac", "a bag", (20, 90)), ("un portable", "a phone", (150, 900))]
    def mk(R):
        fr, en, (lo, hi) = R.choice(items_)
        n = R.randint(lo, hi)
        if n >= 1000:
            n = n // 100 * 100
        ans = "%s euros" % num_words(n)
        cands = [num_words(x) + " euros" for x in (n + 10, n - 10, n + 100, n * 2, n + 1) if x > 0 and x != n]
        return item("%s coûte %s €. How do you say the price?" % (b(cap(fr)), fmt(n)), ans, near(ans, cands, R), "%s € = %s." % (fmt(n), b(ans)))
    return mk


# ------------------------------------------------------------------ days, months, dates
DAYS = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
DAYS_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
SEASONS = [("le printemps", "spring", "au printemps"), ("l’été", "summer", "en été"), ("l’automne", "autumn", "en automne"), ("l’hiver", "winter", "en hiver")]


def day_maker():
    def mk(R):
        k = R.randint(0, 6)
        r = R.random()
        if r < 0.3:
            return item("What does %s mean?" % b(DAYS[k]), DAYS_EN[k], near(DAYS_EN[k], DAYS_EN, R), "%s = %s." % (b(DAYS[k]), DAYS_EN[k]), en=True)
        if r < 0.55:
            return item("How do you say “%s” in French?" % DAYS_EN[k], DAYS[k], near(DAYS[k], DAYS, R), "%s = %s. Days are not capitalized in French." % (DAYS_EN[k], b(DAYS[k])))
        if r < 0.8:
            a = DAYS[(k + 1) % 7]
            return item("Which day comes after %s?" % b(DAYS[k]), a, near(a, [d for d in DAYS if d != DAYS[k]], R), "After %s comes %s." % (b(DAYS[k]), b(a)))
        a = DAYS[(k - 1) % 7]
        return item("Which day comes before %s?" % b(DAYS[k]), a, near(a, [d for d in DAYS if d != DAYS[k]], R), "Before %s comes %s." % (b(DAYS[k]), b(a)))
    return mk


def month_maker():
    def mk(R):
        k = R.randint(0, 11)
        r = R.random()
        if r < 0.3:
            return item("What does %s mean?" % b(MONTHS[k]), MONTHS_EN[k], near(MONTHS_EN[k], MONTHS_EN, R), "%s = %s." % (b(MONTHS[k]), MONTHS_EN[k]), en=True)
        if r < 0.55:
            return item("How do you say “%s” in French?" % MONTHS_EN[k], MONTHS[k], near(MONTHS[k], MONTHS, R), "%s = %s." % (MONTHS_EN[k], b(MONTHS[k])))
        if r < 0.8:
            a = MONTHS[(k + 1) % 12]
            return item("Which month comes after %s?" % b(MONTHS[k]), a, near(a, [m for m in MONTHS if m != MONTHS[k]], R), "After %s comes %s." % (b(MONTHS[k]), b(a)))
        if k in (2, 5, 8, 11):
            return None
        s = [3, 3, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3][k]
        a = SEASONS[s][2]
        return item("In France, which season is %s in?" % b(MONTHS[k]), a, [x[2] for x in SEASONS if x[2] != a],
                    "%s (%s) is %s (in %s). Note: %s but %s." % (b(MONTHS[k]), MONTHS_EN[k], b(a), SEASONS[s][1], b("au printemps"), b("en été / en automne / en hiver")))
    return mk


def ordinal(n):
    w = num_words(n)
    if w.endswith("cinq"):
        return w + "uième"
    if w.endswith("neuf"):
        return w[:-1] + "vième"
    if w.endswith("e"):
        w = w[:-1]
    return w + "ième"


def date_fr(d, m):
    return "le %s %s" % ("premier" if d == 1 else num_words(d), MONTHS[m])


def date_maker():
    def mk(R):
        m, d = R.randint(0, 11), R.randint(1, 28)
        fr = date_fr(d, m)
        en = "%s %d" % (MONTHS_EN[m], d)
        alts = [(d + 1, m), (d, (m + 1) % 12), (d + 10, m), (d, (m + 11) % 12)]
        if R.random() < 0.5:
            w = [date_fr(x, y) for x, y in alts if x <= 28]
            if d == 1:
                w.append("le un %s" % MONTHS[m])
            else:
                w.append("le %s %s" % (ordinal(d), MONTHS[m]))
            note = " The 1st is <b>le premier</b>; other days use the plain number." if d == 1 else " French dates use the plain number: <b>le + number + month</b>."
            return item("How do you say the date “%s” in French?" % en, fr, near(fr, w, R), "%s = %s.%s" % (en, b(fr), note))
        w = ["%s %d" % (MONTHS_EN[y], x) for x, y in alts if x <= 28]
        return item("What date is %s?" % b(fr), en, near(en, w, R), "%s = %s." % (b(fr), en), en=True)
    return mk


# ------------------------------------------------------------------ time
def hour_w(h):
    if h == 12:
        return "midi"
    return "une heure" if h == 1 else "%s heures" % num_words(h)


def time_fr(h, m):
    """12-hour French clock time"""
    if m > 30:
        h2 = h + 1
        mins = 60 - m
        mw = "le quart" if mins == 15 else num_words(mins)
        return "Il est %s moins %s" % (hour_w(h2), mw)
    if m == 0:
        return "Il est %s" % hour_w(h)
    mw = {15: "et quart", 30: "et demie"}.get(m, num_words(m))
    if h == 12 and m == 30:
        mw = "et demi"
    return "Il est %s %s" % (hour_w(h), mw)


def time_maker(quarters=True):
    def mk(R):
        h = R.randint(1, 11)
        m = R.choice([0, 15, 30, 45] if quarters else [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
        ans = time_fr(h, m)
        lab = lambda hh, mm: ("12:%02d" % mm) if hh == 12 else "%d:%02d" % (hh, mm)
        en = lab(h, m)
        cands = [time_fr(h % 11 + 1, m), time_fr((h - 2) % 11 + 1, m), time_fr(h, (m + 15) % 60), time_fr(h, (m + 30) % 60)]
        if m in (15, 45):
            cands.append(time_fr(h, 60 - m))
        if m == 45:
            cands.append("Il est %s moins le quart" % hour_w(h))
        if R.random() < 0.6:
            return item("How do you say %s in French?" % b(en), ans + ".", [c + "." for c in near(ans, cands, R)],
                        "%s is %s." % (en, b(ans + ".")) + (" After half past, use the next hour and <b>moins</b>." if m > 30 else ""))
        ens = [lab(*x) for x in ((h % 11 + 1, m), (h, (m + 30) % 60), ((h - 2) % 11 + 1, m), (h + 1, 60 - m if m in (15, 45) else (m + 15) % 60))]
        return item("What time is it: %s" % b(ans + "."), en, near(en, [e for e in ens if e != en], R), "%s = %s." % (b(ans + "."), en))
    return mk


def time24_maker():
    def mk(R):
        h = R.randint(13, 23)
        m = R.choice([0, 10, 15, 20, 30, 40, 45, 50])
        ans = "%s heures%s" % (num_words(h), "" if m == 0 else " " + num_words(m))
        en = "%d:%02d" % (h, m)
        cands = ["%s heures%s" % (num_words(x), "" if y == 0 else " " + num_words(y)) for x, y in ((h - 12, m), (h + 1 if h < 23 else h - 1, m), (h, (m + 10) % 60), (h - 10, m))]
        return item("The train leaves at %s. How do you say it?" % b(en), "à " + ans, ["à " + c for c in near(ans, cands, R)],
                    "Timetables use the 24-hour clock: %s = %s (%d:%02d = %d:%02d p.m.)." % (en, b("à " + ans), h, m, h - 12, m))
    return mk


# ------------------------------------------------------------------ être, avoir
ETRE_BANK = [("Je ____ en sixième.", "suis", 0), ("Tu ____ fatigué ?", "es", 1), ("Ma mère ____ médecin.", "est", 2), ("Nous ____ français.", "sommes", 3),
             ("Vous ____ prêts ?", "êtes", 4), ("Mes amis ____ sympas.", "sont", 5), ("Paul ____ en retard.", "est", 2), ("Elles ____ dans le jardin.", "sont", 5),
             ("On ____ en vacances.", "est", 2), ("Tu ____ de Bruxelles ?", "es", 1), ("Je ____ content.", "suis", 0), ("Nous ____ à la maison.", "sommes", 3),
             ("Vous ____ professeur ?", "êtes", 4), ("Le chat ____ noir.", "est", 2), ("Mes parents ____ en Espagne.", "sont", 5), ("Je ____ timide.", "suis", 0),
             ("Ils ____ au collège.", "sont", 5), ("Tu ____ très drôle.", "es", 1), ("La maison ____ grande.", "est", 2), ("Nous ____ amis.", "sommes", 3),
             ("Je ____ au parc avec mon frère.", "suis", 0), ("Tu ____ dans quelle classe ?", "es", 1), ("Mon père ____ ingénieur.", "est", 2), ("Nous ____ en retard ce matin.", "sommes", 3),
             ("Vous ____ très gentils.", "êtes", 4), ("Les fenêtres ____ ouvertes.", "sont", 5), ("Je ____ fan de basket.", "suis", 0), ("Tu ____ sûr ?", "es", 1),
             ("La boulangerie ____ fermée le lundi.", "est", 2), ("Nous ____ dans le bus.", "sommes", 3), ("Vous ____ de Montréal ?", "êtes", 4), ("Mes sœurs ____ à la piscine.", "sont", 5),
             ("Je ____ malade aujourd’hui.", "suis", 0), ("Tu ____ prêt pour le contrôle ?", "es", 1), ("Le film ____ génial.", "est", 2), ("Nous ____ contents de te voir.", "sommes", 3),
             ("Vous ____ dans la cuisine ?", "êtes", 4), ("Les chiens ____ fatigués.", "sont", 5), ("Je ____ grand pour mon âge.", "suis", 0), ("Tu ____ toujours en avance.", "es", 1),
             ("Ma grand-mère ____ très active.", "est", 2), ("Nous ____ voisins.", "sommes", 3), ("Vous ____ au troisième étage.", "êtes", 4), ("Les magasins ____ ouverts le samedi.", "sont", 5)]
AVOIR_BANK = [("J’____ un chien.", "ai", 0), ("Tu ____ un stylo ?", "as", 1), ("Il ____ les yeux bleus.", "a", 2), ("Nous ____ cours de maths.", "avons", 3),
              ("Vous ____ des frères ?", "avez", 4), ("Elles ____ un vélo.", "ont", 5), ("Ma sœur ____ quinze ans.", "a", 2), ("Nous ____ une grande maison.", "avons", 3),
              ("Tu ____ quel âge ?", "as", 1), ("Mes parents ____ une voiture rouge.", "ont", 5), ("On ____ un examen demain.", "a", 2), ("Vous ____ faim ?", "avez", 4),
              ("Ils ____ beaucoup de devoirs.", "ont", 5), ("Le professeur ____ des lunettes.", "a", 2), ("Tu ____ soif ?", "as", 1), ("Nous ____ de la chance.", "avons", 3)]


def etre_avoir_maker(which="être"):
    rows = ETRE_BANK if which == "être" else AVOIR_BANK
    def mk(R):
        s, a, p = R.choice(rows)
        tab = V[which]["pres"]
        w = [x for x in tab if x != a]
        other = V["avoir" if which == "être" else "être"]["pres"][p]
        w = [other] + R.sample([x for x in w if x != other], 3)
        sent = s
        if s.startswith("J’____"):
            sent = s
        return item("Complete with %s: %s" % (b(which), b(sent)), a, w[:3], "%s → %s: %s." % (b(PNAME[p].split(" (")[0]), b(a), b(s.replace("’____", "’" + a).replace("____", a))))
    return mk


AVOIR_EXP = [("faim", "hungry", "hunger"), ("soif", "thirsty", "thirst"), ("froid", "cold", "cold"), ("chaud", "hot", "heat"), ("sommeil", "sleepy", "sleep"),
             ("peur", "scared", "fear"), ("raison", "right", "reason"), ("tort", "wrong", "wrong"), ("de la chance", "lucky", "luck")]
EN_BE = {0: ("I", "am"), 1: ("You", "are"), 2: ("Léa", "is"), 3: ("We", "are"), 4: ("You", "are"), 5: ("They", "are")}
FR_SUBJ = {0: "J’", 1: "Tu ", 2: "Léa ", 3: "Nous ", 4: "Vous ", 5: "Ils "}


def _s(p, verb):
    return el("Je", verb) if p == 0 else FR_SUBJ[p] + verb


def avoir_exp_maker():
    def mk(R):
        p = R.choice(S.PERS)
        r = R.random()
        s, be = EN_BE[p]
        if r < 0.55:
            x, en, lit = R.choice(AVOIR_EXP)
            ans = _s(p, V["avoir"]["pres"][p] + " " + x + ".")
            w = [_s(p, V["être"]["pres"][p] + " " + x + "."), _s(p, V["avoir"]["pres"][(p + 1) % 6] + " " + x + "."),
                 _s(p, V["faire"]["pres"][p] + " " + x + ".")]
            return item("Which sentence means “%s %s %s”?" % (s, be, en), ans, w, "French uses %s + noun here (literally “have %s”): %s." % (b("avoir"), lit, b(ans)))
        n = R.randint(2, 90)
        ans = _s(p, V["avoir"]["pres"][p] + " " + num_words(n) + " ans.")
        w = [_s(p, V["être"]["pres"][p] + " " + num_words(n) + " ans."), _s(p, V["avoir"]["pres"][p] + " " + num_words(n) + "."),
             _s(p, V["être"]["pres"][p] + " " + num_words(n) + ".")]
        return item("Which sentence means “%s %s %d years old”?" % (s, be, n), ans, w, "Age uses %s: %s." % (b("avoir … ans"), b(ans)))
    return mk


def pronoun_maker():
    rows = [("I", "je"), ("you (one friend)", "tu"), ("he", "il"), ("she", "elle"), ("we (informal)", "on"), ("we", "nous"), ("you (formal or plural)", "vous"),
            ("they (all male or mixed)", "ils"), ("they (all female)", "elles")]
    def mk(R):
        en, fr = R.choice(rows)
        if R.random() < 0.5:
            w = near(fr, [r[1] for r in rows if r[1] != fr], R)
            return item("Which French pronoun means “%s”?" % en, fr, w, "“%s” = %s." % (en, b(fr)))
        w = near(en, [r[0] for r in rows if r[1] != fr], R)
        return item("What does %s mean?" % b(fr), en, w, "%s = %s." % (b(fr), en), en=True)
    return mk


# ------------------------------------------------------------------ aller, near future, venir de
PLACES = [("cinéma", "m", "the movies"), ("piscine", "f", "the pool"), ("école", "f", "school"), ("parc", "m", "the park"), ("gare", "f", "the station"),
          ("hôpital", "m", "the hospital"), ("toilettes", "pl", "the restroom"), ("magasins", "pl", "the stores"), ("plage", "f", "the beach"),
          ("supermarché", "m", "the supermarket"), ("bibliothèque", "f", "the library"), ("musée", "m", "the museum"), ("église", "f", "church"),
          ("stade", "m", "the stadium"), ("boulangerie", "f", "the bakery"), ("aéroport", "m", "the airport"), ("États-Unis", "pl", "the United States"),
          ("marché", "m", "the market"), ("concert", "m", "the concert"), ("restaurant", "m", "the restaurant")]


def a_art(n, g):
    if g == "pl":
        return "aux " + n
    if vow(n):
        return "à l’" + n
    return ("au " if g == "m" else "à la ") + n


def de_art(n, g):
    if g == "pl":
        return "des " + n
    if vow(n):
        return "de l’" + n
    return ("du " if g == "m" else "de la ") + n


def aller_a_maker():
    def mk(R):
        n, g, en = R.choice(PLACES)
        p, s, _, _ = subj(R)
        ans = a_art(n, g)
        w = {a_art(n, gg) for gg in ("m", "f", "pl")} | {"à le " + n, "à les " + n, "en " + n}
        w.discard(ans)
        if vow(n):
            w |= {"au " + n, "à la " + n}
        sent = "%s ____." % S.sv(s, V["aller"]["pres"][p])
        rule = "à + le = au, à + les = aux, à + la and à + l’ stay the same"
        return item("Complete (going to %s): %s" % (en, b(sent)), ans, near(ans, sorted(w), R), "%s. So: %s." % (cap(rule), b(sent.replace("____", ans))))
    return mk


NEAR_V = [v for v in S.FR if v not in ("être", "avoir", "aller", "savoir", "connaître", "vouloir", "croire", "comprendre", "préférer")]


def near_future_maker():
    def mk(R):
        p, s, _, _ = subj(R)
        v = R.choice(NEAR_V)
        ans = V["aller"]["pres"][p]
        m = R.choice(["Demain", "Ce soir", "Samedi", "La semaine prochaine", "Cet été"])
        if s == "Je":
            sent = "%s, ____ %s %s." % (m, v, S.comp(v))
            A = "je vais"
            w = ["je vas", "je va", "j’allons", "je vais aller", "je suis"]
        else:
            sent = "%s, %s ____ %s %s." % (m, low(s), v, S.comp(v))
            A = ans
            w = [V["aller"]["pres"][x] for x in S.PERS if V["aller"]["pres"][x] != ans] + [V["aller"]["fut"][p], V["être"]["pres"][p]]
        return item("Complete with the near future (aller + infinitive): %s" % b(sent), A, near(A, w, R),
                    "Near future = present of %s + infinitive: %s." % (b("aller"), b(sent.replace("____", A))))
    return mk


def venir_de_maker():
    verbs = [v for v in S.FR if v not in ("être", "avoir", "savoir", "connaître", "vouloir", "croire", "préférer", "vivre", "habiter") and not S.FR[v][0].startswith("à ")]
    def mk(R):
        p, s, _, _ = subj(R)
        v = R.choice(verbs)
        vd = V["venir"]["pres"][p]
        de = el("de", v)
        ans = vd + " " + de
        w = [vd + " " + v, V["venir"]["pres"][(p + 1) % 6] + " " + de, V["aller"]["pres"][p] + " " + v, vd + " à " + v]
        if s == "Je":
            sent = "____ %s." % S.comp(v)
            ans, w = "Je " + ans, ["Je " + x if not vow(x) else el("Je", x) for x in w]
        else:
            sent = "%s ____ %s." % (s, S.comp(v))
        return item("Complete (“have just …”): %s" % b(sent), ans, near(ans, w, R),
                    "Recent past = present of %s + %s + infinitive: %s." % (b("venir"), b("de"), b(sent.replace("____", ans))))
    return mk


DEPUIS = [("J’habite ici ____ cinq ans.", "depuis", "for (and still now)"), ("Je joue du piano ____ deux ans.", "depuis", "for (and still now)"),
          ("Il pleut ____ ce matin.", "depuis", "since"), ("J’ai habité à Lyon ____ trois ans.", "pendant", "for (finished period)"),
          ("J’ai dormi ____ huit heures.", "pendant", "for (finished period)"), ("Je suis arrivé ____ deux jours.", "il y a", "ago"),
          ("Elle apprend le français ____ septembre.", "depuis", "since"), ("Nous attendons le bus ____ vingt minutes.", "depuis", "for (and still now)"),
          ("Il est parti ____ une heure.", "il y a", "ago"), ("J’ai voyagé en Italie ____ deux semaines.", "pendant", "for (finished period)"),
          ("Ils sont mariés ____ 2010.", "depuis", "since"), ("Je l’ai vu ____ trois jours.", "il y a", "ago"), ("On se connaît ____ l’école primaire.", "depuis", "since"),
          ("Il a travaillé ____ tout l’été.", "pendant", "for (finished period)"), ("Le film a commencé ____ dix minutes.", "il y a", "ago"),
          ("Je fais du judo ____ trois mois.", "depuis", "for (and still now)")]


def depuis_maker():
    def mk(R):
        s, a, why = R.choice(DEPUIS)
        w = [x for x in ("depuis", "pendant", "il y a", "pour") if x != a]
        return item("Complete (“%s”): %s" % (why, b(s)), a, w, "%s means “%s”: %s." % (b(a), why, b(s.replace("____", a))))
    return mk


# ------------------------------------------------------------------ question words and questions
QW = [("____ tu t’appelles ?", "Comment", "Je m’appelle Inès."), ("____ habites-tu ?", "Où", "J’habite à Nice."), ("Tu as ____ frères ?", "combien de", "J’ai deux frères."),
      ("C’est ____, ton anniversaire ?", "quand", "C’est le dix avril."), ("____ est ton professeur ?", "Qui", "C’est madame Martin."),
      ("____ apprends-tu le français ?", "Pourquoi", "Parce que c’est utile."), ("____ est ta couleur préférée ?", "Quelle", "Le bleu."),
      ("____ tu fais le week-end ?", "Qu’est-ce que", "Je joue au foot."), ("____ heure est-il ?", "Quelle", "Il est deux heures."),
      ("____ coûte le tee-shirt ?", "Combien", "Il coûte dix euros."), ("____ vas-tu au collège ?", "Comment", "En bus."), ("____ est la gare ?", "Où", "Elle est à gauche."),
      ("____ tu arrives en retard ?", "Pourquoi", "Parce que j’ai raté le bus."), ("____ sports pratiques-tu ?", "Quels", "Le tennis et le basket."),
      ("____ chaussures préfères-tu ?", "Quelles", "Les noires."), ("____ veux-tu boire ?", "Que", "De l’eau, s’il te plaît."), ("____ est cette fille ?", "Qui", "C’est ma cousine."),
      ("Le film commence à ____ heure ?", "quelle", "À vingt heures."), ("____ est ton film préféré ?", "Quel", "Le Roi lion."), ("____ pars-tu en vacances ?", "Quand", "En juillet."),
      ("Tu vas à la piscine avec ____ ?", "qui", "Avec mon frère."), ("Il y a ____ élèves dans ta classe ?", "combien d’", "Il y a vingt-huit élèves."),
      ("____ est-ce que tu habites ?", "Où", "J’habite en Bretagne."), ("____ est-ce que tu manges à midi ?", "Qu’", "Je mange un sandwich."),
      ("____ est ton anniversaire ?", "Quand", "Le trois mai."), ("____ s’appelle ton chien ?", "Comment", "Il s’appelle Rex."), ("____ habite ta grand-mère ?", "Où", "À Lyon."),
      ("____ rentres-tu à la maison ?", "Quand", "À cinq heures."), ("____ as-tu fait ce week-end ?", "Qu’", "Je suis allé au cinéma."),
      ("____ est ton numéro de téléphone ?", "Quel", "C’est le zéro six, douze…"), ("____ langues parles-tu ?", "Quelles", "Le français et l’anglais."),
      ("____ pleures-tu ?", "Pourquoi", "Parce que je suis triste."), ("____ t’a donné ce cadeau ?", "Qui", "Ma tante."), ("____ coûtent les pommes ?", "Combien", "Deux euros le kilo."),
      ("____ est la météo aujourd’hui ?", "Quelle", "Il fait beau."), ("____ vas-tu en vacances ?", "Où", "Au Portugal."), ("____ trouves-tu ce livre ?", "Comment", "Il est super."),
      ("____ jeux vidéo préfères-tu ?", "Quels", "Les jeux de foot."), ("____ part le train ?", "Quand", "À dix heures."), ("Tu as ____ ans ?", "quel âge", "J’ai treize ans."),
      ("____ fait ton père ?", "Que", "Il est infirmier."), ("____ dort le chat ?", "Où", "Sur le canapé.")]
QW_EN = {"Comment": "how / what", "Où": "where", "combien de": "how many", "combien d’": "how many", "Combien": "how much", "quand": "when", "Quand": "when",
         "Qui": "who", "qui": "who (whom)", "Pourquoi": "why", "Quelle": "which / what (f)", "quelle": "which / what (f)", "Quel": "which / what (m)",
         "Quels": "which (m pl)", "Quelles": "which (f pl)", "Qu’est-ce que": "what (+ subject + verb)", "Que": "what (+ inverted verb)", "Qu’": "what", "quel âge": "how old"}


def qmatch_maker():
    """which question does this answer go with?"""
    def mk(R):
        q, a, ans_ = R.choice(QW)
        full = lambda r: (r[0].replace("____", r[1]) if not r[0].startswith("____") else r[1] + r[0][4:])
        right = full((q, a, ans_))
        others = [full(r) for r in QW if r[2] != ans_ and r[1].lower() != a.lower()]
        return item("Which question goes with this answer? %s" % b(ans_), right, near(right, others, R),
                    "%s asks for this information (%s = %s)." % (b(right), b(a), QW_EN.get(a, QW_EN.get(cap(a), ""))))
    return mk


def etre_subject_maker():
    """choose the subject that fits the form of être"""
    SUBJ6 = {0: ["Je"], 1: ["Tu"], 2: ["Il", "Elle", "On"], 3: ["Nous"], 4: ["Vous"], 5: ["Ils", "Elles"]}
    def mk(R):
        s, a, p = R.choice(ETRE_BANK)
        first = s.split(" ____")[0]
        if first not in ("Je", "Tu", "Nous", "Vous", "Ils", "Elles", "On"):
            return None
        rest = s.split("____ ", 1)[1]
        w = [R.choice(SUBJ6[q]) for q in R.sample([q for q in range(6) if q != p], 3)]
        sent = "____ %s %s" % (a, rest)
        return item("Choose the subject: %s" % b(sent), first, w, "%s goes with %s: %s." % (b(a), b(first), b(s.replace("____", a))))
    return mk


def qword_maker():
    def mk(R):
        q, a, ans_ = R.choice(QW)
        A = a
        pool = [x for x in QW_EN if x != a and QW_EN[x] != QW_EN[a]]
        if q.startswith("____"):
            pool = [cap(x) for x in pool]
        else:
            pool = [x[0].lower() + x[1:] for x in pool]
        if R.random() < 0.7:
            w = near(A, list(dict.fromkeys(pool)), R)
            return item("Choose the question word. Answer: “%s” %s" % (ans_, b(q)), A, w, "%s means %s: %s" % (b(a), QW_EN[a], b(q.replace("____ ", a + " ").replace("____", a))))
        w = near(QW_EN[a], [QW_EN[x] for x in QW_EN if QW_EN[x] != QW_EN[a]], R)
        return item("What does %s mean in %s?" % (b(a), b(q.replace("____ ", a + " ").replace("____", a))), QW_EN[a], w, "%s means “%s”." % (b(a), QW_EN[a]), en=True)
    return mk


QFORM = [("Tu aimes le chocolat.", "Est-ce que tu aimes le chocolat ?", ["Est-ce tu aimes le chocolat ?", "Aimes tu le chocolat ?", "Tu est-ce que aimes le chocolat ?"]),
         ("Vous parlez anglais.", "Parlez-vous anglais ?", ["Vous-parlez anglais ?", "Parlez vous anglais ?", "Est-ce que parlez-vous anglais ?"]),
         ("Il habite à Paris.", "Habite-t-il à Paris ?", ["Habite-il à Paris ?", "Il habite-t-il à Paris ?", "Habite il à Paris ?"]),
         ("Elle a un chat.", "A-t-elle un chat ?", ["A-elle un chat ?", "Elle a-t-elle un chat ?", "Est-ce qu’a-t-elle un chat ?"]),
         ("Tu viens ce soir.", "Viens-tu ce soir ?", ["Tu-viens ce soir ?", "Viens tu ce soir ?", "Est-ce que viens-tu ce soir ?"]),
         ("Nous partons demain.", "Partons-nous demain ?", ["Nous-partons demain ?", "Partons nous demain ?", "Est-ce nous partons demain ?"]),
         ("Ils jouent au foot.", "Jouent-ils au foot ?", ["Jouent-t-ils au foot ?", "Ils jouent-ils au foot ?", "Jouent ils au foot ?"]),
         ("Il aime la musique.", "Aime-t-il la musique ?", ["Aime-il la musique ?", "Il aime-t-il la musique ?", "Est-ce qu’aime-t-il la musique ?"]),
         ("Elle va au cinéma.", "Va-t-elle au cinéma ?", ["Va-elle au cinéma ?", "Elle va-t-elle au cinéma ?", "Va elle au cinéma ?"]),
         ("Tu as faim.", "As-tu faim ?", ["As tu faim ?", "Tu-as faim ?", "Est-ce que as-tu faim ?"]),
         ("Il est en retard.", "Est-ce qu’il est en retard ?", ["Est-ce que il est en retard ?", "Est-il-ce en retard ?", "Est-ce il est en retard ?"]),
         ("Elles font du sport.", "Font-elles du sport ?", ["Font-t-elles du sport ?", "Elles font-elles du sport ?", "Font elles du sport ?"]),
         ("Vous avez une voiture.", "Avez-vous une voiture ?", ["Vous-avez une voiture ?", "Avez vous une voiture ?", "Avez-t-vous une voiture ?"]),
         ("On mange à midi.", "Est-ce qu’on mange à midi ?", ["Est-ce que on mange à midi ?", "Mange-on à midi ?", "Est-ce on mange à midi ?"]),
         ("Il parle chinois.", "Parle-t-il chinois ?", ["Parle-il chinois ?", "Parle il chinois ?", "Il parle-t-il chinois ?"]),
         ("Tu habites ici.", "Est-ce que tu habites ici ?", ["Est-ce tu habites ici ?", "Tu est-ce que habites ici ?", "Est-ce qu’tu habites ici ?"]),
         ("Vous connaissez Marc.", "Connaissez-vous Marc ?", ["Connaissez vous Marc ?", "Vous-connaissez Marc ?", "Connaissez-t-vous Marc ?"]),
         ("Elle travaille le samedi.", "Travaille-t-elle le samedi ?", ["Travaille-elle le samedi ?", "Elle travaille-t-elle le samedi ?", "Travaille elle le samedi ?"]),
         ("Ils ont un jardin.", "Ont-ils un jardin ?", ["Ont-t-ils un jardin ?", "Ils ont-ils un jardin ?", "Ont ils un jardin ?"]),
         ("Tu sais nager.", "Sais-tu nager ?", ["Sais tu nager ?", "Tu-sais nager ?", "Est-ce que sais-tu nager ?"]),
         ("Il a un frère.", "A-t-il un frère ?", ["A-il un frère ?", "Il a-t-il un frère ?", "A il un frère ?"]),
         ("Elle regarde la télé.", "Regarde-t-elle la télé ?", ["Regarde-elle la télé ?", "Regarde elle la télé ?", "Elle regarde-t-elle la télé ?"]),
         ("Vous prenez le train.", "Est-ce que vous prenez le train ?", ["Est-ce vous prenez le train ?", "Est-ce qu’vous prenez le train ?", "Vous est-ce que prenez le train ?"]),
         ("Elle aime lire.", "Est-ce qu’elle aime lire ?", ["Est-ce que elle aime lire ?", "Est-ce elle aime lire ?", "Elle est-ce qu’aime lire ?"]),
         ("Nous avons cours demain.", "Avons-nous cours demain ?", ["Avons nous cours demain ?", "Nous-avons cours demain ?", "Avons-t-nous cours demain ?"]),
         ("Tu veux du thé.", "Veux-tu du thé ?", ["Veux tu du thé ?", "Tu-veux du thé ?", "Est-ce que veux-tu du thé ?"]),
         ("Il va pleuvoir.", "Va-t-il pleuvoir ?", ["Va-il pleuvoir ?", "Va il pleuvoir ?", "Il va-t-il pleuvoir ?"]),
         ("Ils aiment le rap.", "Est-ce qu’ils aiment le rap ?", ["Est-ce que ils aiment le rap ?", "Est-ce ils aiment le rap ?", "Ils est-ce qu’aiment le rap ?"]),
         ("Elle chante bien.", "Chante-t-elle bien ?", ["Chante-elle bien ?", "Elle chante-t-elle bien ?", "Chante elle bien ?"]),
         ("Vous finissez à cinq heures.", "Finissez-vous à cinq heures ?", ["Finissez vous à cinq heures ?", "Vous-finissez à cinq heures ?", "Est-ce que finissez-vous à cinq heures ?"]),
         ("Tu es d’accord.", "Es-tu d’accord ?", ["Es tu d’accord ?", "Tu-es d’accord ?", "Est-ce que es-tu d’accord ?"]),
         ("Il mange à la cantine.", "Mange-t-il à la cantine ?", ["Mange-il à la cantine ?", "Mange il à la cantine ?", "Il mange-t-il à la cantine ?"]),
         ("Elles arrivent ce soir.", "Arrivent-elles ce soir ?", ["Arrivent-t-elles ce soir ?", "Elles arrivent-elles ce soir ?", "Arrivent elles ce soir ?"]),
         ("Tu fais tes devoirs.", "Est-ce que tu fais tes devoirs ?", ["Est-ce tu fais tes devoirs ?", "Est-ce qu’tu fais tes devoirs ?", "Tu est-ce que fais tes devoirs ?"]),
         ("Il écoute de la musique.", "Est-ce qu’il écoute de la musique ?", ["Est-ce que il écoute de la musique ?", "Est-ce il écoute de la musique ?", "Écoute-il de la musique ?"])]


def question_form_maker():
    def mk(R):
        st, a, w = R.choice(QFORM)
        kind = "inversion" if "-" in a.split(" ")[0] and not a.startswith("Est-ce") else "est-ce que"
        why = ("Est-ce que goes before the statement (est-ce qu’ before a vowel)." if kind == "est-ce que" else
               "Inversion: verb-hyphen-pronoun; add -t- between two vowels (a-t-il, aime-t-elle).")
        return item("Turn into a question: %s" % b(st), a, w, "%s %s" % (b(a), why))
    return mk


# ------------------------------------------------------------------ negation
NEG = [("pas", "not"), ("jamais", "never"), ("plus", "not any more"), ("rien", "nothing"), ("personne", "nobody")]
DET_NEG = re.compile(r"^(un |une |du |de la |de l’|des )")


def neg_comp(c):
    m = DET_NEG.match(c)
    if not m:
        return c
    rest = c[m.end():]
    return el("de", rest)


NEG_V = ["parler", "écouter", "regarder", "jouer", "manger", "acheter", "chercher", "finir", "choisir", "vendre", "attendre", "lire", "écrire", "voir",
         "boire", "prendre", "faire", "aimer", "habiter", "travailler", "porter", "envoyer", "recevoir", "ouvrir", "fermer", "préparer", "dessiner", "utiliser"]


def negation_maker(tenses=("pres",), words=("pas",)):
    def mk(R):
        v = R.choice([x for x in NEG_V if x in S.FR])
        t = R.choice(tenses)
        p, s, _, g = subj(R)
        word, en = R.choice([n for n in NEG if n[0] in words and n[0] not in ("rien", "personne")] or [NEG[0]])
        c = S.FR[v][0]
        f = S.form(v, t, p)
        pos = S.sv(s, f) + " " + c + "."
        cn = neg_comp(c) if word in ("pas", "jamais", "plus") else c
        if t in ("pc", "pqp"):
            aux, pp = f.split(" ", 1)
            ne = el("ne", aux)
            good = "%s %s %s %s %s." % (s if s != "Je" else "Je", ne, word, pp, cn)
            if s == "Je":
                good = "Je %s %s %s %s." % (ne, word, pp, cn)
            bad = ["%s %s %s %s %s." % (s, el("ne", aux), pp, word, cn), "%s %s %s %s %s." % (s, "ne", word, aux, pp + " " + cn),
                   "%s %s %s %s %s." % (s, aux, el("ne", pp), word, cn), "%s %s %s %s %s." % (s, el("ne", aux), word, pp, c)]
        else:
            ne = el("ne", f)
            good = "%s %s %s %s." % (s, ne, word, cn)
            bad = ["%s %s %s %s." % (s, word, f, cn), "%s %s %s %s %s." % (s, "ne", word, f, cn), "%s %s %s %s." % (s, f, "ne " + word, cn),
                   "%s %s %s %s." % (s, ne, word, c)]
        good = re.sub(r"\s+", " ", good).replace(" .", ".")
        bad = [re.sub(r"\s+", " ", x).replace(" .", ".") for x in bad if x != good]
        bad = [x for x in bad if x.lower() != good.lower()]
        note = " After a negative, un / une / du / de la / des become %s." % b("de (d’)") if cn != c else ""
        pl = "around the auxiliary" if t in ("pc", "pqp") else "around the verb"
        x = R.random()
        if x > 0.42 and len(bad) > 2:
            first = s.split(" ")[0] if s in ("Je", "Tu", "Il", "Elle", "On", "Nous", "Vous", "Ils", "Elles") else s
            w1 = "n’" if ne.startswith("n’") else "ne"
            if x < 0.62:
                full = el("ne", (f if t not in ("pc", "pqp") else aux))
                verb = full[2:].strip()
                gap = "%s ____ %s ____ %s." % (first, verb, (pp + " " if t in ("pc", "pqp") else "") + cn)
                return item("Complete with the words for “%s”: %s" % (en, b(re.sub(r"\s+", " ", gap).replace(" .", "."))), "%s … %s" % (w1, word),
                            R.sample(["%s … %s" % (w1, y) for y in ("pas", "jamais", "plus", "rien") if y != word], 2) + ["%s … %s" % ("n’" if w1 == "ne" else "ne", word)],
                            "%s goes %s: %s.%s" % (b("ne … " + word), pl, b(good[:-1]), note))
            if x < 0.80 and R.random() < 0.8:
                h, k = good[len(first) + 1:-1], R.choice([y for y in bad if y.startswith(first + " ")] or bad)
                shown = good if R.random() < 0.25 else k
                return item("Check the underlined part. What should it be? (%s) %s" % (en, b(first + " <u>" + shown[len(first) + 1:-1] + "</u>.")), h, [y[len(first) + 1:-1] for y in bad if y.startswith(first + " ")],
                            ("It is already right. " if shown == good else "") + "%s goes %s: %s.%s" % (b("ne … " + word), pl, b(good[:-1]), note)) if h and k != good else None
            if word == "pas":
                return None
            m = {"pas": "not", "jamais": "never", "plus": "no longer, not any more"}[word]
            return item("What does %s mean in %s?" % (b("ne … " + word), b(good[:-1])), m, [y for y in ("not", "never", "no longer, not any more", "nobody", "nothing") if y != m][:3] if R.random() < 0.5 else [y for y in ("nothing", "never", "no longer, not any more", "not", "not yet") if y != m][:3],
                        "%s = %s. It goes %s.%s" % (b("ne … " + word), m, pl, note), en=True)
        return item("Make it negative with %s (%s): %s" % (b("ne … " + word), en, b(pos)), good, near(good, bad, R),
                    "%s goes %s: %s.%s" % (b("ne … " + word), pl, b(good[:-1]), note))
    return mk


NEG_BANK = [("I see nobody.", "Je ne vois personne.", ["Je ne vois pas personne.", "Je vois ne personne.", "Je ne personne vois."]),
            ("I eat nothing.", "Je ne mange rien.", ["Je ne mange pas rien.", "Je mange ne rien.", "Je ne rien mange."]),
            ("Nobody is here.", "Personne n’est là.", ["Personne est pas là.", "Ne personne est là.", "Personne n’est pas là."]),
            ("Nothing is easy.", "Rien n’est facile.", ["Rien est pas facile.", "Ne rien est facile.", "Rien n’est pas facile."]),
            ("I didn’t see anything.", "Je n’ai rien vu.", ["Je n’ai vu rien.", "Je n’ai pas vu rien.", "Je ne rien ai vu."]),
            ("I didn’t see anybody.", "Je n’ai vu personne.", ["Je n’ai personne vu.", "Je n’ai pas vu personne.", "Je ne personne ai vu."]),
            ("She never eats meat.", "Elle ne mange jamais de viande.", ["Elle ne mange jamais la viande.", "Elle mange jamais de viande.", "Elle ne jamais mange de viande."]),
            ("We don’t live here any more.", "Nous n’habitons plus ici.", ["Nous ne habitons plus ici.", "Nous n’habitons pas plus ici.", "Nous habitons ne plus ici."]),
            ("He has no brothers.", "Il n’a pas de frères.", ["Il n’a pas des frères.", "Il n’a pas les frères.", "Il a pas de frères."]),
            ("I don’t have any money.", "Je n’ai pas d’argent.", ["Je n’ai pas de l’argent.", "Je n’ai pas du argent.", "Je ne ai pas d’argent."]),
            ("There is no milk.", "Il n’y a pas de lait.", ["Il n’y a pas du lait.", "Il y a pas de lait.", "Il ne y a pas de lait."]),
            ("I only have one euro.", "Je n’ai qu’un euro.", ["Je n’ai pas qu’un euro.", "Je ai qu’un euro.", "Je n’ai que pas un euro."]),
            ("They never went to Paris.", "Ils ne sont jamais allés à Paris.", ["Ils ne sont allés jamais à Paris.", "Ils sont jamais allés à Paris.", "Ils ne jamais sont allés à Paris."]),
            ("I don’t want to go out.", "Je ne veux pas sortir.", ["Je ne veux sortir pas.", "Je veux ne pas sortir.", "Je ne pas veux sortir."]),
            ("Don’t touch!", "Ne touche pas !", ["Touche pas ne !", "Ne pas touche !", "Touche ne pas !"]),
            ("Nobody called.", "Personne n’a appelé.", ["Personne a pas appelé.", "Personne n’a pas appelé.", "Ne personne a appelé."])]


# ------------------------------------------------------------------ possessives, demonstratives
POSS = {0: ("mon", "ma", "mes", "my"), 1: ("ton", "ta", "tes", "your (tu)"), 2: ("son", "sa", "ses", "his / her"), 3: ("notre", "notre", "nos", "our"),
        4: ("votre", "votre", "vos", "your (vous)"), 5: ("leur", "leur", "leurs", "their")}
OBJ = [("maison", "f"), ("chien", "m"), ("voiture", "f"), ("vélo", "m"), ("professeur", "m"), ("grand-mère", "f"), ("livre", "m"), ("trousse", "f"),
       ("frère", "m"), ("sœur", "f"), ("ville", "f"), ("jardin", "m"), ("ami", "m"), ("amie", "f"), ("école", "f"), ("chat", "m"), ("histoire", "f"), ("oncle", "m")]
NICE = {"m": "sympa", "f": "sympa"}


def poss_form(p, n, g, pl):
    a = POSS[p]
    if pl:
        return a[2]
    if g == "f" and not vow(n):
        return a[1]
    return a[0]


def possessive_maker():
    def mk(R):
        p = R.choice(S.PERS)
        n, g = R.choice(OBJ)
        pl = R.random() < 0.4
        ans = poss_form(p, n, g, pl)
        nn = S.plural(n) if pl else n
        if n == "grand-mère" and pl:
            nn = "grands-mères"
        adj = "sympas" if pl else "sympa"
        if n in ("maison", "voiture", "vélo", "livre", "trousse", "ville", "jardin", "école", "histoire"):
            adj = {("m", False): "nouveau", ("f", False): "nouvelle", ("m", True): "nouveaux", ("f", True): "nouvelles"}[(g, pl)]
        sent = "____ %s %s %s." % (nn, "sont" if pl else "est", adj)
        en = POSS[p][3]
        if p == 2:
            en = R.choice(["his", "her"])
        wr = set(POSS[p][:3]) | {POSS[(p + 1) % 6][0], POSS[(p + 1) % 6][2]}
        if g == "f" and vow(n) and not pl:
            wr |= {POSS[p][1]}
        wr.discard(ans)
        if g == "f" and vow(n) and not pl:
            why = "%s is feminine but starts with a vowel, so %s becomes %s" % (b(n), b(POSS[p][1]), b(ans))
        else:
            why = "“%s” + %s %s noun = %s" % (en, "masculine" if g == "m" else "feminine", "plural" if pl else "singular", b(ans))
        if p == 2:
            why += ". Son / sa / ses agree with the thing owned, not the owner"
        return item("Complete with “%s”: %s" % (en, b(sent)), cap(ans), [cap(w) for w in near(ans, sorted(wr), R, 6)], why + ".")
    return mk


DEM_N = [("livre", "m"), ("chemise", "f"), ("garçon", "m"), ("maison", "f"), ("arbre", "m"), ("film", "m"), ("robe", "f"), ("hôtel", "m"), ("école", "f"),
         ("ordinateur", "m"), ("montagne", "f"), ("gâteau", "m"), ("jupe", "f"), ("homme", "m"), ("idée", "f"), ("appartement", "m"), ("chaussures", "pl")]


def dem_form(n, g, pl):
    if pl or g == "pl":
        return "ces"
    if g == "f":
        return "cette"
    return "cet" if vow(n) else "ce"


def demonstrative_maker():
    def mk(R):
        n, g = R.choice(DEM_N)
        pl = g != "pl" and R.random() < 0.3
        ans = dem_form(n, g, pl)
        nn = S.plural(n) if pl else n
        if g == "pl" or pl:
            adj = "chères"
            gg = "f" if g == "f" or n == "chaussures" else "m"
            adj = "chères" if gg == "f" else "chers"
        else:
            adj = "cher" if g == "m" else "chère"
        if n in ("garçon", "homme"):
            adj = {"cher": "sympa", "chers": "sympas"}.get(adj, adj)
        if n == "idée":
            adj = "géniale"
        sent = "____ %s %s %s." % (nn, "sont" if (pl or g == "pl") else "est", adj)
        w = [x for x in ("ce", "cet", "cette", "ces") if x != ans]
        why = {"ce": "masculine singular noun starting with a consonant", "cet": "masculine singular noun starting with a vowel or silent h",
               "cette": "feminine singular noun", "ces": "plural noun"}[ans]
        return item("Complete with “this / these”: %s" % b(sent), cap(ans), [cap(x) for x in w], "%s is used with a %s: %s." % (b(ans), why, b(cap(ans) + " " + nn)))
    return mk


# ------------------------------------------------------------------ partitive and articles after verbs
FOOD = [("pain", "m", "bread"), ("fromage", "m", "cheese"), ("lait", "m", "milk"), ("eau", "f", "water"), ("viande", "f", "meat"), ("poulet", "m", "chicken"),
        ("salade", "f", "salad"), ("confiture", "f", "jam"), ("jus d’orange", "m", "orange juice"), ("soupe", "f", "soup"), ("riz", "m", "rice"),
        ("glace", "f", "ice cream"), ("chocolat", "m", "chocolate"), ("café", "m", "coffee"), ("thé", "m", "tea"), ("huile", "f", "oil"),
        ("frites", "pl", "French fries"), ("pâtes", "pl", "pasta"), ("fraises", "pl", "strawberries"), ("légumes", "pl", "vegetables"),
        ("céréales", "pl", "cereal"), ("œufs", "pl", "eggs"), ("poisson", "m", "fish"), ("beurre", "m", "butter"), ("argent", "m", "money")]
EAT_V = [("manger", "eat"), ("boire", "drink"), ("acheter", "buy"), ("prendre", "have"), ("vouloir", "want")]
LIKE_V = [("aimer", "like"), ("adorer", "love"), ("détester", "hate"), ("préférer", "prefer")]
DRINK = {"lait", "eau", "jus d’orange", "café", "thé"}


def part(n, g):
    if g == "pl":
        return "des " + n
    if vow(n):
        return "de l’" + n
    return ("du " if g == "m" else "de la ") + n


def defart(n, g):
    if g == "pl":
        return "les " + n
    if vow(n):
        return "l’" + n
    return ("le " if g == "m" else "la ") + n


def article_choice_maker(kinds=("part", "like", "neg")):
    LIKE_PRES = {"aimer": ["aime", "aimes", "aime", "aimons", "aimez", "aiment"], "adorer": ["adore", "adores", "adore", "adorons", "adorez", "adorent"],
                 "détester": ["déteste", "détestes", "déteste", "détestons", "détestez", "détestent"]}
    def mk(R):
        k = R.choice(kinds)
        n, g, en = R.choice([f for f in FOOD if f[0] != "argent"] if k != "neg" else FOOD)
        p, s, _, _ = subj(R, R.choice([0, 1, 2, 3, 5]))
        if k == "like":
            v, ven = R.choice(LIKE_V)
            f = LIKE_PRES[v][p] if v in LIKE_PRES else V[v]["pres"][p]
            ans = defart(n, g)
            why = "After verbs of liking (aimer, adorer, détester, préférer) French uses the definite article: %s." % b(ans)
        else:
            v, ven = R.choice([x for x in EAT_V if not (x[0] == "boire" and n not in DRINK) and not (x[0] == "manger" and n in DRINK)])
            if n == "argent":
                v = "vouloir"
            f = V[v]["pres"][p]
            if k == "part":
                ans = part(n, g)
                why = "“Some” / an unknown amount uses the partitive: %s." % b(ans)
            else:
                ans = el("de", n)
                why = "After a negative (ne … pas), du / de la / des become %s: %s." % (b("de (d’)"), b(ans))
        sv = S.sv(s, f) if k != "neg" else "%s %s" % (s, el("ne", f)) + " pas"
        sent = "%s ____." % sv
        w = {part(n, g), defart(n, g), el("de", n), "un " + n if g != "pl" else "des " + n, "de le " + n}
        w.discard(ans)
        return item("Complete (%s): %s" % ({"part": "some %s", "neg": "not … any %s", "like": "%s in general"}[k] % en, b(sent)), ans, near(ans, sorted(w), R), why)
    return mk


# ------------------------------------------------------------------ countries and cities
COUNTRIES = [("France", "f", "France"), ("Espagne", "f", "Spain"), ("Italie", "f", "Italy"), ("Allemagne", "f", "Germany"), ("Angleterre", "f", "England"),
             ("Belgique", "f", "Belgium"), ("Suisse", "f", "Switzerland"), ("Chine", "f", "China"), ("Russie", "f", "Russia"), ("Inde", "f", "India"),
             ("Canada", "m", "Canada"), ("Japon", "m", "Japan"), ("Maroc", "m", "Morocco"), ("Portugal", "m", "Portugal"), ("Brésil", "m", "Brazil"),
             ("Mexique", "m", "Mexico"), ("Sénégal", "m", "Senegal"), ("États-Unis", "pl", "the United States"), ("Pays-Bas", "pl", "the Netherlands"),
             ("Iran", "m", "Iran"), ("Australie", "f", "Australia"), ("Irlande", "f", "Ireland"), ("Écosse", "f", "Scotland"), ("Pays de Galles", "m", "Wales")]
CITIES = ["Paris", "Londres", "Rome", "Madrid", "Bruxelles", "Montréal", "Dakar", "Tokyo", "New York", "Genève", "Marseille", "Berlin"]


def en_country(n, g):
    if g == "pl":
        return "aux " + n
    if g == "f" or vow(n):
        return "en " + n
    return "au " + n


def de_country(n, g):
    if g == "pl":
        return "des " + n
    if g == "f" or vow(n):
        return el("de", n)
    return "du " + n


def country_maker():
    def mk(R):
        r = R.random()
        p, s, _, _ = subj(R)
        if r < 0.25:
            c = R.choice(CITIES)
            ans = "à " + c
            w = ["en " + c, "au " + c, "dans " + c]
            sent = "%s ____." % S.sv(s, V["habiter"]["pres"][p])
            return item("Complete (live in %s): %s" % (c, b(sent)), ans, w, "Cities take %s: %s." % (b("à"), b(sent.replace("____", ans))))
        n, g, en = R.choice(COUNTRIES)
        if r < 0.75:
            ans = en_country(n, g)
            v = R.choice(["habiter", "aller", "voyager"])
            sent = "%s ____." % S.sv(s, V[v]["pres"][p])
            w = {"en " + n, "au " + n, "aux " + n, "à " + n, "à la " + n}
            w.discard(ans)
            rule = {"f": "feminine countries (most end in -e) take en", "m": "masculine countries take au", "pl": "plural countries take aux"}[g]
            if g == "m" and vow(n):
                rule = "masculine countries starting with a vowel take en"
            return item("Complete (to / in %s): %s" % (en, b(sent)), ans, near(ans, sorted(w), R), "%s: %s." % (cap(rule), b(sent.replace("____", ans))))
        ans = de_country(n, g)
        sent = "%s ____." % S.sv(s, V["venir"]["pres"][p])
        w = {"de " + n, "du " + n, "des " + n, "de la " + n, el("de", n), "en " + n}
        w.discard(ans)
        return item("Complete (come from %s): %s" % (en, b(sent)), ans, near(ans, sorted(w), R),
                    "From: feminine countries %s, masculine %s, plural %s: %s." % (b("de / d’"), b("du"), b("des"), b(sent.replace("____", ans))))
    return mk


# ------------------------------------------------------------------ opinions
OPINION = [("J’adore la musique.", "I love music."), ("Je déteste le poisson.", "I hate fish."), ("J’aime bien le tennis.", "I quite like tennis."),
           ("Je n’aime pas du tout le froid.", "I don’t like cold at all."), ("Je préfère les chats.", "I prefer cats."), ("À mon avis, c’est génial.", "In my opinion, it is great."),
           ("Je pense que c’est trop cher.", "I think it is too expensive."), ("C’est nul !", "It is rubbish!"), ("C’est super !", "It is great!"),
           ("C’est ennuyeux.", "It is boring."), ("C’est facile.", "It is easy."), ("C’est amusant.", "It is fun."), ("Je trouve ça intéressant.", "I find it interesting."),
           ("J’aime jouer au foot.", "I like playing soccer."), ("J’adore lire.", "I love reading."), ("Je déteste faire mes devoirs.", "I hate doing my homework."),
           ("Ça me plaît.", "I like it."), ("Ça ne me plaît pas.", "I don’t like it."), ("Je suis d’accord.", "I agree."), ("Je ne suis pas d’accord.", "I disagree."),
           ("parce que c’est utile", "because it is useful"), ("car c’est relaxant", "because it is relaxing"), ("mais c’est difficile", "but it is difficult"),
           ("Je m’intéresse à l’histoire.", "I am interested in history."), ("Ce qui me plaît, c’est la mer.", "What I like is the sea.")]
LIKE_INF = [("jouer au tennis", "playing tennis"), ("lire", "reading"), ("nager", "swimming"), ("danser", "dancing"), ("chanter", "singing"),
            ("faire du vélo", "cycling"), ("regarder des films", "watching movies"), ("dessiner", "drawing"), ("cuisiner", "cooking"), ("voyager", "traveling")]


def like_inf_maker():
    def mk(R):
        inf, en = R.choice(LIKE_INF)
        p, s, s_en, _ = subj(R, R.choice([0, 2, 3]))
        v = R.choice(["aimer", "adorer", "détester"])
        conj = {"aimer": "aime", "adorer": "adore", "détester": "déteste"}[v] if p != 3 else {"aimer": "aimons", "adorer": "adorons", "détester": "détestons"}[v]
        ans = inf
        sent = "%s ____." % S.sv(s, conj)
        head = inf.split(" ")[0]
        rest = inf[len(head):]
        ing = {"jouer": "jouant", "lire": "lisant", "nager": "nageant", "danser": "dansant", "chanter": "chantant", "faire": "faisant",
               "regarder": "regardant", "dessiner": "dessinant", "cuisiner": "cuisinant", "voyager": "voyageant"}[head]
        pres = V[head]["pres"][p] if head in V else head[:-2] + "e"
        w = [ing + rest, "à " + inf, pres + rest]
        return item("Complete (%s %s): %s" % ({"aimer": "like", "adorer": "love", "détester": "hate"}[v], en, b(sent)), ans, w,
                    "After aimer, adorer and détester use the infinitive (English uses -ing): %s." % b(sent.replace("____", ans)))
    return mk
