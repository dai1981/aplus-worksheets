# -*- coding: utf-8 -*-
"""Spanish for English speakers: grammar makers (part 2) and question banks."""
import re
from fl_core import item, near, bank_maker, pairs_maker
import fl_es as S
from fl_es import V, b, rg, form, subj, PNAME, TNAME
import es_common as EC


def P():
    return S.PERS


def low(s):
    return s if s in ("Ana", "Usted") else s[0].lower() + s[1:]


# ------------------------------------------------------------------ greetings, numbers, dates, time
GREET = [
    ("¡Hola! ¿Qué tal?", "Hi! How are you?"), ("Buenos días.", "Good morning."), ("Buenas tardes.", "Good afternoon."), ("Buenas noches.", "Good evening / Good night."),
    ("Adiós.", "Goodbye."), ("Hasta luego.", "See you later."), ("Hasta mañana.", "See you tomorrow."), ("¿Cómo te llamas?", "What is your name?"),
    ("Me llamo Lucía.", "My name is Lucía."), ("¿Cuántos años tienes?", "How old are you?"), ("Tengo doce años.", "I am twelve years old."),
    ("¿Dónde vives?", "Where do you live?"), ("Vivo en Madrid.", "I live in Madrid."), ("¿De dónde eres?", "Where are you from?"),
    ("Soy de Colombia.", "I am from Colombia."), ("Mucho gusto.", "Nice to meet you."), ("Encantado.", "Pleased to meet you."),
    ("Estoy bien, gracias.", "I am fine, thanks."), ("Estoy fatal.", "I feel awful."), ("Más o menos.", "So-so."), ("¿Y tú?", "And you?"),
    ("Por favor.", "Please."), ("Gracias.", "Thank you."), ("De nada.", "You’re welcome."), ("Perdón.", "Sorry / Excuse me."),
    ("Lo siento.", "I am sorry."), ("¿Cuándo es tu cumpleaños?", "When is your birthday?"), ("Mi cumpleaños es el cinco de mayo.", "My birthday is on May 5."),
    ("¿Tienes hermanos?", "Do you have any brothers or sisters?"), ("¿Cómo se dice “book” en español?", "How do you say “book” in Spanish?"),
    ("No entiendo.", "I don’t understand."), ("¿Puedes repetir, por favor?", "Can you repeat, please?"), ("¿Cómo se escribe?", "How do you spell it?"),
    ("Te presento a mi amigo Pablo.", "This is my friend Pablo."), ("¿Qué hora es?", "What time is it?"), ("Hasta pronto.", "See you soon."),
    ("Bienvenido.", "Welcome."), ("¿Cómo estás?", "How are you?"), ("Feliz cumpleaños.", "Happy birthday."), ("¿Hablas inglés?", "Do you speak English?"),
]
SITUATION = [
    ("You meet your teacher at 9 a.m. What do you say?", "Buenos días.", ["Buenas noches.", "Hasta luego.", "De nada."], "Before lunch, use <b>Buenos días</b>."),
    ("You meet a friend at 4 p.m. What do you say?", "Buenas tardes.", ["Buenos días.", "Buenas noches.", "Hasta mañana."], "In the afternoon, use <b>Buenas tardes</b>."),
    ("You go to bed. What do you say to your family?", "Buenas noches.", ["Buenos días.", "Buenas tardes.", "Mucho gusto."], "At night, use <b>Buenas noches</b>."),
    ("Someone says “Gracias.” What do you answer?", "De nada.", ["Por favor.", "Lo siento.", "Hasta luego."], "<b>De nada</b> means “you’re welcome”."),
    ("You want to know someone’s name. What do you ask?", "¿Cómo te llamas?", ["¿Cuántos años tienes?", "¿Dónde vives?", "¿Qué tal?"], "<b>¿Cómo te llamas?</b> means “What is your name?”."),
    ("You want to know someone’s age. What do you ask?", "¿Cuántos años tienes?", ["¿Cómo te llamas?", "¿De dónde eres?", "¿Cómo estás?"], "Age uses <b>tener</b>: <b>¿Cuántos años tienes?</b>"),
    ("You did not understand the teacher. What do you say?", "No entiendo.", ["No me gusta.", "No tengo.", "De nada."], "<b>No entiendo</b> means “I don’t understand”."),
    ("You meet someone for the first time. What do you say?", "Mucho gusto.", ["Lo siento.", "Hasta mañana.", "¿Y tú?"], "<b>Mucho gusto</b> means “nice to meet you”."),
    ("You step on someone’s foot. What do you say?", "Lo siento.", ["De nada.", "Mucho gusto.", "Buenas tardes."], "<b>Lo siento</b> means “I am sorry”."),
    ("You leave and will see your friend the next day. What do you say?", "Hasta mañana.", ["Hasta luego.", "Buenos días.", "Bienvenido."], "<b>Hasta mañana</b> means “see you tomorrow”."),
    ("A friend asks “¿Qué tal?” and you feel great. What do you answer?", "Muy bien, gracias.", ["Más o menos.", "Estoy fatal.", "Me llamo Ana."], "<b>Muy bien</b> means “very well”."),
    ("You want the teacher to say it again. What do you say?", "¿Puedes repetir, por favor?", ["¿Cómo te llamas?", "¿Qué hora es?", "Hasta pronto."], "<b>Repetir</b> means “to repeat”."),
    ("You ask a classmate where they are from. What do you say?", "¿De dónde eres?", ["¿Dónde vives?", "¿Cómo estás?", "¿Cuándo es?"], "Origin uses <b>ser de</b>: <b>¿De dónde eres?</b>"),
    ("You introduce your friend Pablo. What do you say?", "Te presento a Pablo.", ["Me llamo Pablo.", "Soy de Pablo.", "Tengo a Pablo."], "<b>Te presento a</b> introduces someone."),
    ("You want to know the time. What do you ask?", "¿Qué hora es?", ["¿Qué tal?", "¿Cuántos años tienes?", "¿Dónde está?"], "<b>¿Qué hora es?</b> asks the time."),
]


def greet_makers():
    m1 = pairs_maker(GREET, "What does <b>{t}</b> mean?", "How do you say “{g}” in Spanish?", "<b>{t}</b> means “{g}”.", "“{g}” is <b>{t}</b>.")
    return m1, bank_maker(SITUATION)


def num_words(n):
    return EC.letra(n)


def number_maker(lo, hi):
    def mk(R):
        n = R.randint(lo, hi)
        ans = num_words(n)
        cands = set()
        for d in (1, -1, 10, -10, 100, -100, 2, 20):
            if lo <= n + d <= hi:
                cands.add(n + d)
        s = str(n)
        if len(s) == 2:
            cands.add(int(s[::-1]))
            if n % 10 == 6 or n % 10 == 7:
                cands.add(n + (1 if n % 10 == 6 else -1))
        for x in (n // 10 * 10 + (6 if n % 10 == 7 else 7), 60 + n % 10, 70 + n % 10, 500 + n % 100, 50 + n % 10):
            if lo <= x <= hi:
                cands.add(x)
        cands.discard(n)
        cands = [c for c in cands if c >= 0]
        if R.random() < 0.5:
            w = near(ans, [num_words(c) for c in cands], R)
            return item("How do you write %s in Spanish?" % ("{:,}".format(n) if n >= 10000 else str(n)), ans, w, "%s = %s." % ("{:,}".format(n) if n >= 10000 else n, b(ans)))
        fmt = lambda x: "{:,}".format(x) if x >= 10000 else str(x)
        w = [fmt(c) for c in R.sample(cands, min(3, len(cands)))]
        return item("What number is %s?" % b(ans), fmt(n), w, "%s = %s." % (b(ans), fmt(n)))
    return mk


def sum_maker(hi):
    def mk(R):
        a, c = R.randint(1, hi // 2), R.randint(1, hi // 2)
        op = R.choice(["más", "menos"])
        if op == "menos" and a < c:
            a, c = c, a
        r = a + c if op == "más" else a - c
        if r <= 0:
            return None
        ans = num_words(r)
        w = near(ans, [num_words(x) for x in (r + 1, r - 1, r + 10, r - 10, a + c if op == "menos" else a - c) if 0 < x <= 2 * hi and x != r], R)
        return item("Solve in Spanish: %s" % b("%s %s %s = ?" % (num_words(a), op, num_words(c))), ans, w,
                    "%d %s %d = %d, %s." % (a, "+" if op == "más" else "−", c, r, b(ans)))
    return mk


DAYS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
DAYS_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
SEASONS = [("la primavera", "spring"), ("el verano", "summer"), ("el otoño", "autumn"), ("el invierno", "winter")]


def day_maker():
    def mk(R):
        k = R.randint(0, 6)
        r = R.random()
        if r < 0.3:
            return item("What does %s mean?" % b(DAYS[k]), DAYS_EN[k], near(DAYS_EN[k], DAYS_EN, R), "%s = %s." % (b(DAYS[k]), DAYS_EN[k]), en=True)
        if r < 0.55:
            return item("How do you say “%s” in Spanish?" % DAYS_EN[k], DAYS[k], near(DAYS[k], DAYS, R), "%s = %s. Days are not capitalized in Spanish." % (DAYS_EN[k], b(DAYS[k])))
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
            return item("How do you say “%s” in Spanish?" % MONTHS_EN[k], MONTHS[k], near(MONTHS[k], MONTHS, R), "%s = %s." % (MONTHS_EN[k], b(MONTHS[k])))
        if r < 0.8:
            a = MONTHS[(k + 1) % 12]
            return item("Which month comes after %s?" % b(MONTHS[k]), a, near(a, [m for m in MONTHS if m != MONTHS[k]], R), "After %s comes %s." % (b(MONTHS[k]), b(a)))
        s = [3, 3, 0, 0, 0, 1, 1, 1, 2, 2, 2, 3][k]
        if k in (2, 5, 8, 11):
            return None
        a = SEASONS[s][0]
        return item("In the Northern Hemisphere, which season is %s in?" % b(MONTHS[k]), a, [x[0] for x in SEASONS if x[0] != a],
                    "%s (%s) is in %s (%s) north of the equator." % (b(MONTHS[k]), MONTHS_EN[k], b(a), SEASONS[s][1]))
    return mk


def date_maker():
    def mk(R):
        m, d = R.randint(0, 11), R.randint(1, 28)
        dw = "primero" if d == 1 else num_words(d)
        es = "el %s de %s" % (dw if d == 1 else num_words(d), MONTHS[m])
        if d == 1:
            es = "el uno de %s" % MONTHS[m]
        en = "%s %d" % (MONTHS_EN[m], d)
        if R.random() < 0.5:
            w = ["el %s de %s" % (num_words(x), MONTHS[y]) for x, y in ((d + 1, m), (d, (m + 1) % 12), (d + 10, m), (d, (m + 11) % 12)) if x <= 28]
            return item("How do you say the date “%s” in Spanish?" % en, es, near(es, w, R), "Dates use %s: %s." % (b("el + number + de + month"), b(es)))
        w = ["%s %d" % (MONTHS_EN[y], x) for x, y in ((d + 1, m), (d, (m + 1) % 12), (d + 10, m), (d, (m + 11) % 12)) if x <= 28]
        return item("What date is %s?" % b(es), en, near(en, w, R), "%s = %s." % (b(es), en), en=True)
    return mk


def time_es(h, m):
    """Spanish clock time, 12-hour, quarters with y cuarto / menos cuarto."""
    if m > 30:
        h2, mins = h % 12 + 1, 60 - m
        mw = "cuarto" if mins == 15 else num_words(mins)
        return ("Es la una menos %s" % mw) if h2 == 1 else "Son las %s menos %s" % (num_words(h2), mw)
    if m == 0:
        return "Es la una" if h == 1 else "Son las %s" % num_words(h)
    mw = {15: "cuarto", 30: "media"}.get(m, num_words(m))
    return ("Es la una y %s" % mw) if h == 1 else "Son las %s y %s" % (num_words(h), mw)


def time_maker(quarters=True):
    def mk(R):
        h = R.randint(1, 12)
        m = R.choice([0, 15, 30, 45] if quarters else [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55])
        ans = time_es(h, m)
        en = "%d:%02d" % (h, m)
        cands = [time_es(h % 12 + 1, m), time_es((h - 2) % 12 + 1, m), time_es(h, (m + 15) % 60), time_es(h, (m + 30) % 60)]
        if m in (15, 45):
            cands.append(time_es(h, 60 - m))
        if R.random() < 0.6:
            return item("How do you say %s in Spanish?" % b(en), ans + ".", [c + "." for c in near(ans, cands, R)],
                        "%s is %s." % (en, b(ans + ".")) + (" After half past, count down to the next hour with <b>menos</b>." if m > 30 else ""))
        ens = ["%d:%02d" % x for x in ((h % 12 + 1, m), (h, (m + 30) % 60), ((h - 2) % 12 + 1, m), (h, 60 - m if m in (15, 45) else (m + 15) % 60))]
        return item("What time is %s?" % b(ans + "."), en, near(en, [e for e in ens if e != en], R), "%s = %s." % (b(ans + "."), en))
    return mk


# ------------------------------------------------------------------ ser / estar
SER_ESTAR = [  # sentence, verb, person, reason
    ("Mi madre ____ médica.", "ser", 2, "a profession"), ("Nosotros ____ de Argentina.", "ser", 3, "origin"), ("Hoy ____ lunes.", "ser", 2, "the day / date"),
    ("____ las tres de la tarde.", "ser", 5, "the time"), ("La mesa ____ de madera.", "ser", 2, "what something is made of"), ("Mis hermanos ____ altos y rubios.", "ser", 5, "a description that does not change"),
    ("Tú ____ muy inteligente.", "ser", 1, "a personality trait"), ("El examen ____ el viernes.", "ser", 2, "when an event takes place"), ("Yo ____ estudiante.", "ser", 0, "who someone is"),
    ("La fiesta ____ en mi casa.", "ser", 2, "where an event takes place"), ("Ellas ____ mis primas.", "ser", 5, "a relationship"), ("El libro ____ de Pablo.", "ser", 2, "possession"),
    ("Mi padre ____ muy simpático.", "ser", 2, "a personality trait"), ("Usted ____ colombiano, ¿verdad?", "ser", 2, "nationality"), ("El café ____ para mi abuela.", "ser", 2, "who something is for"),
    ("Mi ciudad ____ grande y moderna.", "ser", 2, "a description that does not change"), ("Nosotros ____ hermanos.", "ser", 3, "a relationship"), ("Yo ____ alto.", "ser", 0, "a physical description"),
    ("Hoy ____ el dos de mayo.", "ser", 2, "the date"), ("Los zapatos ____ de cuero.", "ser", 5, "what something is made of"), ("Tú ____ mi mejor amigo.", "ser", 1, "a relationship"),
    ("Mi perro ____ muy perezoso.", "ser", 2, "a personality trait"), ("Ellos ____ profesores.", "ser", 5, "a profession"), ("El concierto ____ en el parque.", "ser", 2, "where an event takes place"),
    ("____ la una y media.", "ser", 2, "the time"), ("La comida mexicana ____ deliciosa.", "ser", 2, "a general quality"), ("Yo ____ de Chile.", "ser", 0, "origin"),
    ("La sopa ____ fría.", "estar", 2, "a temporary state"), ("Yo ____ cansado hoy.", "estar", 0, "a temporary condition"), ("Madrid ____ en España.", "estar", 2, "location"),
    ("Mis padres ____ en el trabajo.", "estar", 5, "location"), ("Nosotros ____ muy contentos.", "estar", 3, "an emotion"), ("Tú ____ enfermo.", "estar", 1, "a temporary condition"),
    ("El baño ____ al lado de la cocina.", "estar", 2, "location"), ("La puerta ____ abierta.", "estar", 2, "the result of an action"), ("Ana ____ estudiando.", "estar", 2, "the progressive (-ando / -iendo)"),
    ("Las ventanas ____ cerradas.", "estar", 5, "the result of an action"), ("Yo ____ nervioso antes del examen.", "estar", 0, "an emotion"), ("¿Dónde ____ mis llaves?", "estar", 5, "location"),
    ("Mi abuela ____ en el hospital.", "estar", 2, "location"), ("El café ____ muy caliente.", "estar", 2, "a temporary state"), ("Ellos ____ jugando al fútbol.", "estar", 5, "the progressive (-ando / -iendo)"),
    ("Tú ____ muy guapa hoy.", "estar", 1, "how someone looks right now"), ("El museo ____ cerrado los lunes.", "estar", 2, "a temporary state"), ("Nosotros ____ en clase.", "estar", 3, "location"),
    ("Yo ____ aburrido en casa.", "estar", 0, "an emotion"), ("La leche ____ en la nevera.", "estar", 2, "location"), ("Mi hermana ____ triste.", "estar", 2, "an emotion"),
    ("Usted ____ ocupado ahora.", "estar", 2, "a temporary condition"), ("Los niños ____ durmiendo.", "estar", 5, "the progressive (-ando / -iendo)"), ("La casa ____ sucia.", "estar", 2, "a temporary state"),
    ("Yo ____ de vacaciones.", "estar", 0, "a temporary situation"), ("El partido ____ empatado.", "estar", 2, "a temporary state"),
]


def ser_estar_maker(reason=False):
    rows = [r for r in SER_ESTAR if not ("vosotros" in r[0].lower() and S.REG != "es")]
    def mk(R):
        sent, v, p, why = R.choice(rows)
        if sent.startswith("____ la una"):
            ans = "Es"
        elif sent.startswith("____"):
            ans = "Son"
        else:
            ans = V[v]["pres"][p]
        other = "estar" if v == "ser" else "ser"
        if reason:
            reasons = sorted({r[3] for r in SER_ESTAR if r[1] == v and r[3] != why})
            oth = sorted({r[3] for r in SER_ESTAR if r[1] == other})
            q = "Why is %s used in %s?" % (b(v), b(sent.replace("____", ans)))
            w = near(why, oth, R)
            return item(q, "because it describes " + why, ["because it describes " + x for x in w],
                        "%s uses %s because it describes %s." % (b(sent.replace("____", ans)), b(v), why), en=True)
        wr = [V[other]["pres"][p], V[v]["pres"][(p + 2) % 6] if (p + 2) % 6 in S.PERS else V[v]["pres"][0], V[other]["pres"][2 if p != 2 else 5]]
        if sent.startswith("____"):
            wr = ["Está" if ans == "Es" else "Están", "Son" if ans == "Es" else "Es", "Hay"]
        q = "Choose %s or %s: %s" % (b("ser"), b("estar"), b(sent))
        return item(q, ans, wr, "We use %s for %s: %s." % (b(v), why, b(sent.replace("____", ans))))
    mk.size = len(rows)
    return mk


# ------------------------------------------------------------------ gustar and similar verbs
EXP = [(0, "A mí", "me", "I"), (1, "A ti", "te", "you"), (2, "A Ana", "le", "Ana"), (2, "A mi padre", "le", "my father"), (3, "A nosotros", "nos", "we"),
       (4, "A vosotros", "os", "you all"), (5, "A mis padres", "les", "my parents"), (5, "A mis amigos", "les", "my friends")]
LIKE_S = [("el fútbol", "soccer"), ("la música", "music"), ("el chocolate", "chocolate"), ("la historia", "history"), ("el cine", "the movies"),
          ("la pizza", "pizza"), ("el verano", "summer"), ("leer", "reading"), ("bailar", "dancing"), ("nadar", "swimming"), ("el té", "tea"),
          ("la playa", "the beach"), ("el arte", "art"), ("cocinar", "cooking"), ("viajar", "traveling")]
LIKE_P = [("los perros", "dogs"), ("las matemáticas", "math"), ("los videojuegos", "video games"), ("las fresas", "strawberries"),
          ("los deportes", "sports"), ("las películas de terror", "horror movies"), ("los gatos", "cats"), ("las verduras", "vegetables"),
          ("los lunes", "Mondays"), ("las ciencias", "science"), ("los exámenes", "exams"), ("los conciertos", "concerts")]
GUSTAR_LIKE = {"gustar": ("gusta", "gustan", "like"), "encantar": ("encanta", "encantan", "love"), "interesar": ("interesa", "interesan", "be interested in"),
               "molestar": ("molesta", "molestan", "be bothered by")}


def gustar_maker(which="verb", verbs=("gustar",)):
    exps = [e for e in EXP if e[0] in S.PERS]
    def mk(R):
        vb = R.choice(verbs)
        sg, pl, _ = GUSTAR_LIKE[vb]
        e = R.choice(exps)
        plural = R.random() < 0.45
        thing = R.choice(LIKE_P if plural else LIKE_S)
        neg = R.random() < 0.25
        lead = e[1] + " " if R.random() < 0.5 or e[0] == 2 or e[0] == 5 or which != "verb" else ""
        vform = pl if plural else sg
        if which == "verb":
            sent = "%s%s%s ____ %s." % (lead, "no " if neg else "", e[2], thing[0])
            sent = sent[0].upper() + sent[1:]
            wr = [sg if plural else pl, {"gustar": "gusto", "encantar": "encanto", "interesar": "intereso", "molestar": "molesto"}[vb],
                  {"gustar": "gustamos", "encantar": "encantamos", "interesar": "interesamos", "molestar": "molestamos"}[vb],
                  {"gustar": "gustas", "encantar": "encantas", "interesar": "interesas", "molestar": "molestas"}[vb]]
            q = "Complete with %s: %s" % (b(vb), b(sent))
            ex = "The verb agrees with the thing (it is the subject): %s is %s, so %s." % (b(thing[0]), "plural" if plural else "singular (or an infinitive)", b(vform))
            return item(q, vform, wr, ex)
        sent = "%s%s ____ %s %s." % (lead, "no" if neg else "", vform, thing[0])
        sent = re.sub(r"\s+", " ", sent).strip()
        sent = sent[0].upper() + sent[1:]
        wr = [x for x in ("me", "te", "le", "nos", "les", "os", "se", "lo") if x != e[2] and (x != "os" or S.REG == "es")]
        if e[2] == "le":
            wr = ["les", "lo", "se", "la"]
        if e[2] == "les":
            wr = ["le", "los", "se", "nos"]
        q = "Complete with the right pronoun: %s" % b(sent)
        ex = "%s → %s: %s." % (e[1], b(e[2]), b(sent.replace("____", e[2])))
        return item(q, e[2], R.sample(wr, len(wr)), ex)
    return mk


def gustar_translate_maker():
    exps = [e for e in EXP if e[0] in S.PERS and e[0] != 4]
    def mk(R):
        e = R.choice(exps)
        plural = R.random() < 0.5
        thing = R.choice(LIKE_P if plural else LIKE_S)
        vform = "gustan" if plural else "gusta"
        en_subj = e[3]
        en_v = "likes" if e[0] == 2 else "like"
        en = "%s %s %s." % (en_subj[0].upper() + en_subj[1:], en_v, thing[1])
        lead = "" if e[0] in (0, 1, 3) else e[1] + " "
        ans = (lead + e[2] + " " + vform + " " + thing[0] + ".")
        ans = ans[0].upper() + ans[1:]
        wr = [(lead + e[2] + " " + ("gusta" if plural else "gustan") + " " + thing[0] + "."),
              (lead + {"me": "Yo gusto", "te": "Tú gustas", "nos": "Nosotros gustamos"}.get(e[2], e[1] + " gusta")).strip() + " " + thing[0] + ".",
              (lead + ("les" if e[2] == "le" else "le" if e[2] == "les" else "se") + " " + vform + " " + thing[0] + ".")]
        wr = [w[0].upper() + w[1:] for w in wr]
        wr = [re.sub(r"^(A \w+(?: \w+)?) (A \w+(?: \w+)?) gusta", r"\1 gusta", w) for w in wr]
        return item("Which sentence means “%s”?" % en, ans, wr, "“%s” = %s (literally, %s pleases %s)." % (en, b(ans), thing[1], en_subj))
    return mk


# ------------------------------------------------------------------ tener expressions, hay, ir a
TENER_EXP = [("hambre", "hungry"), ("sed", "thirsty"), ("frío", "cold"), ("calor", "hot"), ("sueño", "sleepy"), ("miedo", "afraid"),
             ("prisa", "in a hurry"), ("razón", "right"), ("suerte", "lucky")]
EN_BE = {0: ("I", "am"), 1: ("You", "are"), 2: ("Ana", "is"), 3: ("We", "are"), 4: ("You all", "are"), 5: ("They", "are")}
ES_SUBJ = {0: "", 1: "", 2: "Ana ", 3: "", 4: "", 5: "Ellos "}


def tener_maker():
    def mk(R):
        p = R.choice(S.PERS)
        r = R.random()
        if r < 0.55:
            x, en = R.choice(TENER_EXP)
            s, be = EN_BE[p]
            ans = (ES_SUBJ[p] + V["tener"]["pres"][p] + " " + x + ".").strip()
            ans = ans[0].upper() + ans[1:]
            wr = [ES_SUBJ[p] + V["estar"]["pres"][p] + " " + x + ".", ES_SUBJ[p] + V["ser"]["pres"][p] + " " + x + ".",
                  ES_SUBJ[p] + V["tener"]["pres"][(p + 1) % 6 if (p + 1) % 6 in S.PERS else 0] + " " + x + "."]
            wr = [w.strip()[0].upper() + w.strip()[1:] for w in wr]
            return item("Which sentence means “%s %s %s”?" % (s, be, en), ans, wr,
                        "In Spanish you “have” %s: %s (tener %s = to be %s)." % (en, b(ans), b(x), en))
        if r < 0.8:
            n = R.randint(2, 90)
            s, be = EN_BE[p]
            ans = (ES_SUBJ[p] + V["tener"]["pres"][p] + " " + num_words(n).replace("veintiuno", "veintiún").replace(" y uno", " y un") + " años.").strip()
            ans = ans[0].upper() + ans[1:]
            wr = [(ES_SUBJ[p] + V["ser"]["pres"][p] + " " + num_words(n) + " años.").strip(), (ES_SUBJ[p] + V["estar"]["pres"][p] + " " + num_words(n) + " años.").strip(),
                  (ES_SUBJ[p] + V["tener"]["pres"][p] + " " + num_words(n) + ".").strip()]
            wr = [w[0].upper() + w[1:] for w in wr]
            if n == 1:
                return None
            return item("Which sentence means “%s %s %d years old”?" % (s, be, n), ans, wr, "Age uses %s: %s." % (b("tener … años"), b(ans)))
        v = R.choice(["estudiar", "trabajar", "limpiar", "descansar", "comer", "salir", "volver", "dormir", "escribir", "leer"])
        s_es = subj(R, p)
        ans = V["tener"]["pres"][p] + " que"
        sent = "%s ____ %s %s." % (s_es[1], v, S.comp(v))
        wr = [V["tener"]["pres"][p], V["tener"]["pres"][p] + " de", V["deber"]["pres"][p] + " que"]
        return item("Complete (“have to”): %s" % b(sent), ans, wr, "“Have to” = %s + infinitive: %s." % (b("tener que"), b(sent.replace("____", ans))))
    return mk


def ir_a_maker():
    verbs = [v for v in S.FR if v not in ("ser", "estar", "ir", "venir", "saber", "conocer", "querer", "preferir", "creer", "entender", "comprender", "recordar")]
    def mk(R):
        p, s_es, s_en = subj(R)
        v = R.choice(verbs)
        ans = V["ir"]["pres"][p] + " a"
        m = R.choice(["Mañana", "Esta tarde", "El sábado", "La semana que viene", "Esta noche"])
        sent = "%s %s ____ %s %s." % (m, low(s_es), v, S.comp(v))
        wr = [V["ir"]["pres"][p], V["ir"]["pres"][p] + " al", V["ir"]["pres"][(p + 2) % 6 if (p + 2) % 6 in S.PERS else 2] + " a",
              V["ir"]["pret"][p] + " a"]
        return item("Complete (near future): %s" % b(sent), ans, near(ans, wr, R), "Near future = %s + infinitive: %s." % (b("ir a"), b(sent.replace("____", ans))))
    return mk


HAY = [("Hay un parque en mi barrio.", "There is a park in my neighborhood."), ("No hay leche.", "There is no milk."),
       ("¿Hay un banco por aquí?", "Is there a bank around here?"), ("Hay muchos turistas en verano.", "There are lots of tourists in summer."),
       ("Hay que estudiar.", "You have to study."), ("Había mucha gente.", "There were a lot of people."), ("Hay treinta alumnos.", "There are thirty pupils.")]


# ------------------------------------------------------------------ question words
QW = [
    ("¿____ te llamas?", "Cómo", "Me llamo Sara."), ("¿____ vives?", "Dónde", "Vivo en Quito."), ("¿____ años tienes?", "Cuántos", "Tengo quince años."),
    ("¿____ es tu cumpleaños?", "Cuándo", "Es el diez de abril."), ("¿____ es tu profesor?", "Quién", "Es el señor Ruiz."), ("¿____ estudias español?", "Por qué", "Porque me gusta."),
    ("¿____ es tu color favorito?", "Cuál", "El azul."), ("¿____ eres?", "De dónde", "Soy de Perú."), ("¿____ vas?", "Adónde", "Voy al parque."),
    ("¿____ hora es?", "Qué", "Son las dos."), ("¿____ cuesta la camiseta?", "Cuánto", "Cuesta diez dólares."), ("¿____ hermanas tienes?", "Cuántas", "Tengo dos hermanas."),
    ("¿____ haces el fin de semana?", "Qué", "Juego al fútbol."), ("¿____ estás?", "Cómo", "Estoy bien."), ("¿____ son tus amigos?", "Quiénes", "Son Ana y Luis."),
    ("¿____ es la clase de historia?", "Cuándo", "Es el martes."), ("¿____ está el baño?", "Dónde", "Está a la derecha."), ("¿____ vienes al colegio?", "Cómo", "Vengo en autobús."),
    ("¿____ llegas tarde?", "Por qué", "Porque perdí el autobús."), ("¿____ libro prefieres, este o ese?", "Qué", "Este."), ("¿____ de estos zapatos te gustan?", "Cuáles", "Los negros."),
    ("¿____ es tu número de teléfono?", "Cuál", "Es el 555 123."), ("¿____ personas hay en tu familia?", "Cuántas", "Somos cinco."), ("¿____ vas a la piscina?", "Con quién", "Con mi hermano."),
    ("¿____ es esa chica?", "Quién", "Es mi prima."), ("¿____ termina la película?", "A qué hora", "A las diez."), ("¿____ quieres beber?", "Qué", "Agua, por favor."),
    ("¿____ libros lees al año?", "Cuántos", "Unos veinte."), ("¿____ es Madrid?", "Cómo", "Es grande y bonita."), ("¿____ llegaste?", "Cuándo", "Ayer."),
]
QW_EN = {"Cómo": "how / what", "Dónde": "where", "Cuántos": "how many", "Cuántas": "how many", "Cuánto": "how much", "Cuándo": "when", "Quién": "who",
         "Quiénes": "who (plural)", "Por qué": "why", "Cuál": "which / what", "Cuáles": "which (plural)", "De dónde": "where … from", "Adónde": "where … to",
         "Qué": "what", "Con quién": "who … with", "A qué hora": "at what time"}


# question words that would also be possible in that question
QW_ALSO = {"¿____ es tu profesor?": ["Cuál"], "¿____ es esa chica?": ["Cuál"], "¿____ vas?": ["Dónde", "Cuándo"], "¿____ son tus amigos?": ["Cuáles", "Cómo"],
           "¿____ libro prefieres, este o ese?": ["Cuál"], "¿____ termina la película?": ["Cuándo"], "¿____ de estos zapatos te gustan?": ["Cuál"]}


def qword_maker():
    rows = [r for r in QW if S.REG == "es" or "colegio" not in r[0]]
    def mk(R):
        q, a, ans_ = R.choice(rows)
        if R.random() < 0.7:
            w = near(a, [x for x in QW_EN if x != a and QW_EN[x] != QW_EN[a] and x not in QW_ALSO.get(q, ())], R)
            return item("Choose the question word. Answer: “%s” %s" % (ans_, b(q)), a, w, "%s means %s: %s" % (b(a), QW_EN[a], b(q.replace("____", a))))
        w = near(QW_EN[a], [QW_EN[x] for x in QW_EN if QW_EN[x] != QW_EN[a]], R)
        return item("What does %s mean in %s?" % (b(a.lower() if a not in ("Qué",) else a), b(q.replace("____", a))), QW_EN[a], w,
                    "%s means “%s”." % (b(a), QW_EN[a]), en=True)
    return mk


# ------------------------------------------------------------------ possessives, demonstratives
POSS = {0: ("mi", "mis", "my"), 1: ("tu", "tus", "your (tú)"), 2: ("su", "sus", "his / her / its"), 3: ("nuestro", "nuestros", "our"),
        4: ("vuestro", "vuestros", "your (plural)"), 5: ("su", "sus", "their")}
OBJ = [("casa", "f"), ("perro", "m"), ("coche", "m"), ("bicicleta", "f"), ("profesor", "m"), ("abuela", "f"), ("libro", "m"), ("mochila", "f"),
       ("hermano", "m"), ("hermana", "f"), ("ciudad", "f"), ("jardín", "m"), ("amigo", "m"), ("amiga", "f"), ("habitación", "f"), ("gato", "m")]


def possessive_maker():
    def mk(R):
        p = R.choice(S.PERS)
        n, g = R.choice(OBJ)
        pl = R.random() < 0.45
        sg_, pl_, en = POSS[p]
        if p in (3, 4):
            base = sg_[:-1] + ("o" if g == "m" else "a")
            ans = base + ("s" if pl else "")
        else:
            ans = pl_ if pl else sg_
        nn = S.noun_pl(n) if pl else n
        verb = "son" if pl else "es"
        adj = {"m": "simpático", "f": "simpática"}[g] if n in ("profesor", "abuela", "hermano", "hermana", "amigo", "amiga") else {"m": "bonito", "f": "bonita"}[g]
        if pl:
            adj += "s"
        sent = "____ %s %s %s." % (nn, verb, adj)
        en_p = en if p != 2 else R.choice(["his", "her"])
        wr = {sg_, pl_}
        if p in (3, 4):
            wr = {sg_[:-1] + x for x in ("o", "a", "os", "as")}
        q2 = (p + 1) % 6
        if q2 == 4 and S.REG != "es":
            q2 = 5
        wr |= {POSS[q2][0], POSS[q2][1], "sus" if not pl else "su"}
        if p == 3 and S.REG != "es":
            wr |= {"nuestro" + x for x in ("", "s")} | {"nuestra" + x for x in ("", "s")}
        if p == 5 and R.random() < 0.5:
            en_p = "their"
        q = "Complete with “%s”: %s" % (en_p, b(sent))
        ex = "“%s” + %s %s noun = %s." % (en_p, "masculine" if g == "m" else "feminine", "plural" if pl else "singular", b(ans))
        return item(q, ans[0].upper() + ans[1:], [w[0].upper() + w[1:] for w in near(ans, list(wr), R, 6)], ex)
    return mk


DEM = {"this": ("este", "esta"), "these": ("estos", "estas"), "that": ("ese", "esa"), "those": ("esos", "esas"),
       "that (over there)": ("aquel", "aquella"), "those (over there)": ("aquellos", "aquellas")}
DEM_N = [("libro", "m"), ("camisa", "f"), ("chico", "m"), ("casa", "f"), ("coche", "m"), ("película", "f"), ("zapato", "m"), ("montaña", "f"),
         ("pastel", "m"), ("falda", "f"), ("árbol", "m"), ("silla", "f")]


def demonstrative_maker():
    def mk(R):
        k = R.choice(list(DEM))
        n, g = R.choice(DEM_N)
        pl = k in ("these", "those", "those (over there)")
        nn = S.noun_pl(n) if pl else n
        ans = DEM[k][0 if g == "m" else 1]
        allf = [x for pair in DEM.values() for x in pair]
        sent = "____ %s %s %s." % (nn, "son" if pl else "es", R.choice(["alt", "simpátic", "pelirroj"] if n in ("chico", "chica") else ["bonit", "alt"] if n in ("montaña", "árbol") else ["car", "nuev", "bonit"]) + ("o" if g == "m" else "a") + ("s" if pl else ""))
        q = "Complete with “%s”: %s" % (k, b(sent))
        return item(q, ans[0].upper() + ans[1:], [w[0].upper() + w[1:] for w in near(ans, allf, R)], "“%s” + %s %s = %s." % (k, "masculine" if g == "m" else "feminine",
                                                                                                                               "plural" if pl else "singular", b(ans)))
    return mk
