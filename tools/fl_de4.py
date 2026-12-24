# -*- coding: utf-8 -*-
"""German for English speakers: makers (part 4) — wenn / als / wann, subordinate clauses, and question types that make learners
check, join, rewrite and explain instead of only filling gaps. Every sentence is written by hand so that exactly one option is right:
 - als rows carry a one-time marker (gestern, 1989, zum ersten Mal), repeated rows carry immer / jedes Mal / früher
 - the fourth option is denn: it never opens a clause with the verb at the end
 - conjunction gaps always show the English meaning, so weil / obwohl / wenn cannot all fit"""
import re
from fl_core import item, near
from fl_de import b, cap, low
import fl_de as S

PRON = ("ich", "du", "er", "sie", "es", "wir", "ihr", "man", "niemand")

# (subject, middle, verb, main verb, main subject, rest, English). verb "an|kam" = separable: joined at the end, split in second position
ONCE = [
 ("ich", "zehn", "war", "bekam", "ich", "einen Hund", "When I was ten, I got a dog."),
 ("ich", "gestern nach Hause", "kam", "war", "niemand", "da", "When I got home yesterday, nobody was there."),
 ("wir", "letztes Jahr in Rom", "waren", "regnete", "es", "die ganze Woche", "When we were in Rome last year, it rained all week."),
 ("mein Opa", "jung", "war", "gab", "es", "noch kein Internet", "When my grandpa was young, there was no internet."),
 ("ich", "noch klein", "war", "wohnten", "wir", "in Köln", "When I was still little, we lived in Cologne."),
 ("das Telefon", "gestern Abend", "klingelte", "schlief", "ich", "schon", "When the phone rang last night, I was already asleep."),
 ("Mia", "zum ersten Mal das Meer", "sah", "war", "sie", "ganz still", "When Mia saw the sea for the first time, she was very quiet."),
 ("die Mauer", "1989", "fiel", "war", "meine Mutter", "zwölf", "When the Wall came down in 1989, my mother was twelve."),
 ("wir", "um Mitternacht", "an|kamen", "war", "das Hotel", "schon zu", "When we arrived at midnight, the hotel was already closed."),
 ("ich", "heute Morgen", "auf|wachte", "lag", "überall Schnee", "", "When I woke up this morning, there was snow everywhere."),
 ("der Zug", "endlich", "kam", "war", "es", "schon dunkel", "When the train finally came, it was already dark."),
 ("Lena", "sechzehn", "wurde", "machte", "sie", "eine große Party", "When Lena turned sixteen, she had a big party."),
 ("ich", "am ersten Schultag in die Klasse", "kam", "kannte", "ich", "niemanden", "When I walked into class on the first day of school, I knew nobody."),
 ("wir", "nach Bonn", "um|zogen", "war", "ich", "acht Jahre alt", "When we moved to Bonn, I was eight years old."),
 ("das Licht", "plötzlich", "aus|ging", "schrie", "mein Bruder", "laut", "When the light suddenly went out, my brother screamed."),
 ("ich", "meinen besten Freund", "kennen|lernte", "war", "ich", "fünf", "When I met my best friend, I was five."),
 ("der Film", "gestern", "an|fing", "suchten", "wir", "noch unsere Plätze", "When the movie started yesterday, we were still looking for our seats."),
 ("ich", "dich am Dienstag", "an|rief", "warst", "du", "nicht zu Hause", "When I called you on Tuesday, you weren’t at home."),
 ("meine Eltern", "in meinem Alter", "waren", "hatten", "sie", "kein Handy", "When my parents were my age, they had no phone."),
 ("es", "letzte Nacht", "donnerte", "bellte", "der Hund", "eine Stunde lang", "When it thundered last night, the dog barked for an hour."),
 ("wir", "am Samstag im Zoo", "waren", "schlief", "der Löwe", "den ganzen Tag", "When we were at the zoo on Saturday, the lion slept all day."),
 ("Tim", "sich 2020 das Bein", "brach", "lag", "er", "drei Wochen im Bett", "When Tim broke his leg in 2020, he was in bed for three weeks."),
 ("ich", "die Prüfung endlich", "bestand", "freute", "sich", "die ganze Familie", "When I finally passed the exam, the whole family was happy."),
 ("der Krieg", "1945", "endete", "war", "mein Urgroßvater", "neun", "When the war ended in 1945, my great-grandfather was nine."),
 ("ich", "gestern die Tür", "auf|machte", "stand", "Oma", "vor mir", "When I opened the door yesterday, Grandma was standing in front of me."),
 ("wir", "uns zum ersten Mal", "trafen", "trugst", "du", "einen roten Hut", "When we met for the first time, you were wearing a red hat."),
 ("mein Bruder", "2015 geboren", "wurde", "war", "ich", "schon in der Schule", "When my brother was born in 2015, I was already at school."),
 ("ich", "gestern im Bus", "saß", "rief", "meine Chefin", "an", "When I was sitting on the bus yesterday, my boss called."),
]
REP = [
 ("es", "früher im Sommer", "regnete", "spielten", "wir", "immer Karten", "When it rained in summer, we always used to play cards."),
 ("ich", "früher krank", "war", "kochte", "meine Oma", "immer Suppe", "When I was ill, my grandma always used to make soup."),
 ("mein Vater", "damals von der Arbeit", "kam", "las", "er", "jeden Abend die Zeitung", "When my father came home from work, he read the paper every evening."),
 ("wir", "früher Oma", "besuchten", "gab", "es", "jedes Mal Kuchen", "When we visited Grandma, there was cake every time."),
 ("ich", "als Kind nicht schlafen", "konnte", "zählte", "ich", "immer Schafe", "When I couldn’t sleep as a child, I always counted sheep."),
 ("unser Team", "früher", "gewann", "feierten", "wir", "jedes Mal bis spät", "When our team won, we celebrated until late every time."),
 ("ich", "in der Grundschule eine gute Note", "bekam", "gab", "es", "immer ein Eis", "Whenever I got a good grade at school, there was always an ice cream."),
 ("der Bus", "damals zu spät", "kam", "liefen", "wir", "jedes Mal zur Schule", "When the bus was late, we walked to school every time."),
 ("mein Onkel", "früher zu Besuch", "kam", "brachte", "er", "immer Schokolade mit", "When my uncle came to visit, he always brought chocolate."),
 ("es", "früher", "schneite", "bauten", "wir", "immer einen Schneemann", "When it snowed, we always used to build a snowman."),
 ("ich", "früher Angst", "hatte", "rief", "ich", "immer meinen Bruder", "When I was scared, I always used to call my brother."),
 ("die Nachbarn", "damals laut", "waren", "klopfte", "mein Vater", "jedes Mal an die Wand", "When the neighbors were noisy, my father knocked on the wall every time."),
]
NOW = [
 ("es", "morgen", "regnet", "bleiben", "wir", "zu Hause", "If it rains tomorrow, we’ll stay at home."),
 ("ich", "Zeit", "habe", "lese", "ich", "gern ein Buch", "When I have time, I like reading a book."),
 ("du", "Hunger", "hast", "mache", "ich", "dir ein Brot", "If you’re hungry, I’ll make you a sandwich."),
 ("ich", "achtzehn", "bin", "mache", "ich", "den Führerschein", "When I’m eighteen, I’ll take my driving test."),
 ("wir", "im Sommer nach Wien", "fahren", "besuchen", "wir", "meine Tante", "When we go to Vienna in the summer, we’ll visit my aunt."),
 ("ich", "müde", "bin", "gehe", "ich", "früh ins Bett", "When I’m tired, I go to bed early."),
 ("der Film", "zu Ende", "ist", "gehen", "wir", "nach Hause", "When the movie is over, we’ll go home."),
 ("du", "fertig", "bist", "kannst", "du", "gehen", "When you’re finished, you can go."),
 ("ich", "nach Hause", "komme", "esse", "ich", "zuerst etwas", "When I get home, I eat something first."),
 ("es", "kalt", "ist", "trage", "ich", "immer eine Mütze", "When it’s cold, I always wear a hat."),
 ("der Unterricht", "um acht", "an|fängt", "stehe", "ich", "um sechs auf", "When lessons start at eight, I get up at six."),
 ("du", "mich heute Abend", "an|rufst", "erzähle", "ich", "dir alles", "When you call me this evening, I’ll tell you everything."),
 ("wir", "kein Geld", "haben", "bleiben", "wir", "im Sommer hier", "If we have no money, we’ll stay here in the summer."),
 ("ich", "Musik", "höre", "kann", "ich", "besser lernen", "When I listen to music, I can study better."),
 ("mein Hund", "eine Katze", "sieht", "bellt", "er", "laut", "When my dog sees a cat, he barks loudly."),
 ("die Sonne", "am Sonntag", "scheint", "grillen", "wir", "im Garten", "If the sun shines on Sunday, we’ll have a barbecue in the garden."),
 ("ich", "groß", "bin", "werde", "ich", "Ärztin", "When I grow up, I’ll be a doctor."),
 ("ihr", "Lust", "habt", "spielen", "wir", "eine Runde Karten", "If you all feel like it, we’ll play a round of cards."),
 ("der Bus", "nicht", "kommt", "gehen", "wir", "zu Fuß", "If the bus doesn’t come, we’ll walk."),
 ("ich", "nervös", "bin", "esse", "ich", "zu viel Schokolade", "When I’m nervous, I eat too much chocolate."),
 ("Oma", "nächste Woche", "kommt", "backen", "wir", "einen Kuchen", "When Grandma comes next week, we’ll bake a cake."),
 ("du", "das nicht", "verstehst", "hilft", "dir", "Frau Kaya", "If you don’t understand that, Ms Kaya will help you."),
]
# direct questions with wann: (finite verb, subject, middle, clause-final part, answer, direct English, indirect English)
WQ = [
 ("beginnt", "der Film", "heute Abend", "", "Um acht Uhr.", "When does the movie start tonight?", "when the movie starts tonight"),
 ("fährt", "der nächste Zug", "nach Köln", "", "Um 14.30 Uhr.", "When does the next train to Cologne leave?", "when the next train to Cologne leaves"),
 ("hat", "Lena", "Geburtstag", "", "Am dritten Mai.", "When is Lena’s birthday?", "when Lena’s birthday is"),
 ("kommt", "dein Bruder", "nach Hause", "", "Gegen sechs.", "When does your brother get home?", "when your brother gets home"),
 ("macht", "der Supermarkt", "am Samstag", "zu", "Um 20 Uhr.", "When does the supermarket close on Saturday?", "when the supermarket closes on Saturday"),
 ("kommt", "der Bus", "am Bahnhof", "an", "In zehn Minuten.", "When does the bus arrive at the station?", "when the bus arrives at the station"),
 ("schreiben", "wir", "den Mathetest", "", "Nächsten Dienstag.", "When do we have the math test?", "when we have the math test"),
 ("fangen", "die Sommerferien", "in Bayern", "an", "Ende Juli.", "When does the summer break start in Bavaria?", "when the summer break starts in Bavaria"),
 ("steht", "dein Vater", "am Wochenende", "auf", "Nicht vor zehn.", "When does your father get up at the weekend?", "when your father gets up at the weekend"),
 ("ist", "der Arzt", "wieder da", "", "Morgen um neun.", "When will the doctor be back?", "when the doctor will be back"),
 ("öffnet", "das Museum", "am Sonntag", "", "Um elf Uhr.", "When does the museum open on Sunday?", "when the museum opens on Sunday"),
 ("endet", "das Konzert", "heute", "", "Gegen Mitternacht.", "When does the concert end today?", "when the concert ends today"),
 ("spielt", "unsere Mannschaft", "gegen Bremen", "", "Am Samstagnachmittag.", "When does our team play Bremen?", "when our team plays Bremen"),
 ("gibt", "es", "heute Abendessen", "", "In einer halben Stunde.", "When is dinner today?", "when dinner is today"),
 ("fliegen", "deine Großeltern", "nach Spanien", "", "Im Oktober.", "When do your grandparents fly to Spain?", "when your grandparents fly to Spain"),
 ("ruft", "Jonas", "dich heute", "an", "Nach dem Training.", "When will Jonas call you today?", "when Jonas will call you today"),
 ("müssen", "wir", "am Flughafen", "sein", "Um fünf Uhr morgens.", "When do we have to be at the airport?", "when we have to be at the airport"),
 ("darf", "ich", "das Geschenk", "aufmachen", "Erst an Heiligabend.", "When may I open the present?", "when I may open the present"),
 ("kann", "man", "hier", "frühstücken", "Von sieben bis zehn Uhr.", "When can you have breakfast here?", "when you can have breakfast here"),
 ("wurde", "die Berliner Mauer", "", "gebaut", "Im August 1961.", "When was the Berlin Wall built?", "when the Berlin Wall was built"),
 ("hat", "Emma", "mit Deutsch", "angefangen", "Vor drei Jahren.", "When did Emma start German?", "when Emma started German"),
 ("wurde", "Mozart", "", "geboren", "Am 27. Januar 1756.", "When was Mozart born?", "when Mozart was born"),
 ("zieht", "eure Familie", "nach Hamburg", "um", "Im Frühling.", "When is your family moving to Hamburg?", "when your family is moving to Hamburg"),
 ("holt", "Papa", "uns", "ab", "Um Viertel nach drei.", "When is Dad picking us up?", "when Dad is picking us up"),
]
INF_END = ("sein", "aufmachen", "frühstücken", "gebaut", "angefangen", "geboren")
LEAD = [("Ich weiß nicht", "I don’t know", "."), ("Ich habe vergessen", "I’ve forgotten", "."), ("Niemand weiß", "Nobody knows", "."),
        ("Weißt du", "Do you know", "?"), ("Ich frage mich", "I wonder", "."), ("Hast du eine Ahnung", "Do you have any idea", "?")]
SINCE = [
 ("lernst du Deutsch?", "Seit zwei Jahren.", "Seit wann", "Since when have you been learning German?"),
 ("wohnt ihr in Berlin?", "Seit 2019.", "Seit wann", "Since when have you lived in Berlin?"),
 ("hast du den Hund?", "Seit letztem Sommer.", "Seit wann", "Since when have you had the dog?"),
 ("tut dir der Arm weh?", "Seit gestern.", "Seit wann", "Since when has your arm hurt?"),
 ("spielt Mia Geige?", "Seit der ersten Klasse.", "Seit wann", "Since when has Mia played the violin?"),
 ("müssen wir das Buch lesen?", "Bis Freitag.", "Bis wann", "By when do we have to read the book?"),
 ("bleibst du in Hamburg?", "Bis nächsten Montag.", "Bis wann", "Until when are you staying in Hamburg?"),
 ("hat die Bäckerei heute offen?", "Bis 18 Uhr.", "Bis wann", "Until when is the bakery open today?"),
 ("haben wir Ferien?", "Bis zum 6. Januar.", "Bis wann", "Until when are we on vacation?"),
 ("gibt es Karten für das Konzert?", "Ab nächster Woche.", "Ab wann", "From when can you get tickets for the concert?"),
 ("bist du morgen zu Hause?", "Ab vier Uhr.", "Ab wann", "From when will you be at home tomorrow?"),
 ("wohnt ihr in der neuen Wohnung?", "Ab dem ersten Mai.", "Ab wann", "From when will you live in the new apartment?"),
 ("hast du heute Schule?", "Von acht bis eins.", "Von wann bis wann", "From when until when do you have school today?"),
 ("arbeitet dein Vater?", "Von neun bis fünf.", "Von wann bis wann", "From when until when does your father work?"),
]
SINCE_W = {"Seit wann": ["Bis wann", "Ab wann", "Wie oft"], "Bis wann": ["Seit wann", "Ab wann", "Wie oft"], "Ab wann": ["Seit wann", "Bis wann", "Wie lange"],
           "Von wann bis wann": ["Seit wann", "Bis wann", "Wie oft"]}
SINCE_WHY = {"Seit wann": "asks for the starting point of something that is still going on", "Bis wann": "asks for the end point or deadline",
             "Ab wann": "asks for a starting point, usually now or in the future", "Von wann bis wann": "asks for both ends of a period"}
# English sentences with “when”: which German word?
EN_WHEN = [
 ("When I was born, my parents lived in Bonn.", "als"), ("When the lights went out last night, we were cooking.", "als"), ("When I saw the bill yesterday, I nearly fainted.", "als"),
 ("My sister was three when we moved house.", "als"), ("When Germany won the World Cup in 2014, I was watching.", "als"), ("I was in the shower when you called this morning.", "als"),
 ("When we were in Berlin last May, it was very hot.", "als"), ("He was nineteen when he left home.", "als"),
 ("When it snowed, we always used to go sledging.", "wenn"), ("When I visited my aunt as a child, she gave me a coin every time.", "wenn"),
 ("When Dad cooked, it always tasted awful.", "wenn"), ("When I called in those days, nobody ever answered.", "wenn"),
 ("When I’m older, I want to live in Vienna.", "wenn"), ("When you see Paul tomorrow, say hello from me.", "wenn"), ("When I’m cold, I drink tea.", "wenn"),
 ("Call me when you get to the station.", "wenn"), ("When the bell rings, we can go.", "wenn"), ("I’m always happy when the sun shines.", "wenn"),
 ("When does the bus come?", "wann"), ("I don’t know when the bank opens.", "wann"), ("When are you going to tidy your room?", "wann"),
 ("Nobody told me when the meeting starts.", "wann"), ("When did you last see your keys?", "wann"), ("Do you know when the lesson ends?", "wann"),
 ("She asked me when I was born.", "wann"), ("When is your birthday?", "wann"), ("I’ve forgotten when we have to be there.", "wann"), ("When was the bridge built?", "wann"),
]
CAT = {"once": "one event or one period in the past", "rep": "something that happened again and again in the past",
       "now": "a condition, or something in the present or future", "wann": "a question about time, direct or hidden in a longer sentence"}
CATW = {"once": "als", "rep": "wenn", "now": "wenn"}
ROWS = {"once": ONCE, "rep": REP, "now": NOW}
WHY = {"once": "one event or period in the past → %s" % b("als"), "rep": "again and again in the past (immer, jedes Mal) → %s" % b("wenn"),
       "now": "present or future → %s" % b("wenn"), "wann": "a question about time, also inside another sentence → %s" % b("wann")}


def j(*a):
    t = re.sub(r"\s+", " ", " ".join(x for x in a if x)).strip()
    return re.sub(r"\s+([.,?!])", r"\1", t)


def vend(v):
    return v.replace("|", "")


def v2nd(v):
    """(finite verb, prefix) in second position"""
    return tuple(reversed(v.split("|"))) if "|" in v else (v, "")


# a time or place phrase may follow the verb in everyday speech ("wann der Zug fährt nach Köln"),
# so for these the wrong answer has the verb in front of the subject instead
LOOSE = re.compile(r"^(am|im|in|nach|gegen|auf|zu|bis|um|an|mit|von|vor|ohne|aus|seit|heute|gestern|morgen|nächste|damals|früher)\b|\d{4}$|\b(um|gegen) \S+$", re.I)


def first(r, conj, sub="end", inv=True):
    """conj clause first. sub: 'end' right, 'v2' wrong; inv False = no inversion in the main clause (wrong)"""
    s, m, v, mv, ms, rest, _ = r
    if sub == "end":
        c = j(cap(conj), s, m, vend(v))
    else:
        f, p = v2nd(v)
        c = j(cap(conj), f, s, m) if not p and LOOSE.search(m) else j(cap(conj), s, f, m, p)
    return j(c + ",", mv, ms, rest + ".") if inv else j(c + ",", ms, mv, rest + ".")


def last(r, conj):
    s, m, v, mv, ms, rest, _ = r
    if ms == "sich":
        return j(cap(rest), "freute sich,", conj, s, m, vend(v) + ".")
    return j(cap(ms), mv, rest + ",", conj, s, m, vend(v) + ".")


def can_last(r):
    """no pronoun in the first clause that points forward to a noun in the second, no split main verb"""
    s, ms, rest = r[0], r[4], r[5]
    if r in REP or ms == "dir" or ms.startswith("überall") or not rest:
        return False
    return not (s not in PRON and ms in ("er", "sie"))


def _opts(ans):
    w = [x for x in ("wenn", "als", "wann", "denn") if x != ans.lower()]
    return [cap(x) for x in w] if ans[0].isupper() else w


def pick(R, cats):
    c = R.choice([x for x in cats for _ in range({"once": 5, "rep": 3, "now": 4}[x])])
    return c, R.choice(ROWS[c])


def waw_fill(cats=("once", "rep", "now")):
    def mk(R):
        c, r = pick(R, cats)
        k = CATW[c]
        if can_last(r) and R.random() < 0.4:
            sent, a = last(r, "____"), k
        else:
            sent, a = first(r, "____"), cap(k)
        full = sent.replace("____", a)
        return item("Fill the gap: %s “%s”" % (b(sent), r[6]), a, _opts(a), "%s: %s" % (cap(WHY[c]) if WHY[c][0] != "<" else WHY[c], b(full)))
    return mk


def direct(q):
    f, s, m, e, *_ = q
    return j("Wann", f, s, m, e + "?")


def indirect(q, k="wann", bad=0):
    """0 right · 1 verb second · 2 question order kept"""
    f, s, m, e, *_ = q
    if bad == 1:
        return j(k, s, f, m, e)
    if bad == 2:
        return j(k, f, s, m, e)
    return j(k, s, m, e, f) if e in INF_END or not e else j(k, s, m, e + f)


def wann_fill(kind=("dir", "ind")):
    def mk(R):
        q = R.choice(WQ)
        if R.choice(kind) == "dir":
            sent = direct(q).replace("Wann", "____", 1)
            return item("Fill the gap: %s “%s”" % (b(sent), q[5]), "Wann", ["Wenn", "Als", "Denn"],
                        "It asks for a time and can be answered with %s So: %s" % (b(q[4]), b(direct(q))))
        l, en, end = R.choice(LEAD)
        sent = "%s, %s%s" % (l, indirect(q, "____"), end)
        return item("Fill the gap: %s “%s %s%s”" % (b(sent), en, q[6], end), "wann", ["wenn", "als", "denn"],
                    "There is a hidden question: %s Test: “at what time” fits, so it is %s: %s" % (b(direct(q)), b("wann"), b(sent.replace("____", "wann"))))
    return mk


def wann_indirect():
    def mk(R):
        q = R.choice(WQ)
        l, en, end = R.choice(LEAD)
        f = lambda k, n: "%s, %s%s" % (l, indirect(q, k, n), end)
        a = f("wann", 0)
        w = [f("wann", 1)] if q[3] or not LOOSE.search(q[2]) else []
        w += [f("wann", 2), f("wenn", 0), f("als", 0)]
        R.shuffle(w)
        return item("Put the question %s into a longer sentence that starts with %s." % (b(direct(q)), b(l + " …")), a, w,
                    "%s stays, and the verb %s moves to the end: %s" % (b("wann"), b(q[0]), b(a)))
    return mk


def wann_answer():
    def mk(R):
        q = R.choice(WQ)
        a = direct(q)
        return item("Somebody answers: %s What was the question?" % b(q[4]), a, [a.replace("Wann", x, 1) for x in ("Wo", "Warum", "Wie oft")],
                    "%s is a time, so the question starts with %s: %s" % (b(q[4].rstrip(".")), b("wann"), b(a)))
    return mk


def since_maker():
    def mk(R):
        s, ans, a, en = R.choice(SINCE)
        return item("Complete the question: %s “%s”" % (b("____ %s – %s" % (s, ans)), en), a, SINCE_W[a],
                    "%s %s: %s" % (b(a), SINCE_WHY[a], b("%s %s – %s" % (a, s, ans))))
    return mk


def en_when(only=None):
    rows = [r for r in EN_WHEN if only is None or r[1] in only]
    why = {"als": "It happened once, or it was one period, in the past.", "wenn": "It is repeated, or it is in the present or future.", "wann": "It asks for a time (“at what time”)."}

    def mk(R):
        s, a = R.choice(rows)
        return item("You want to say this in German: “%s” Which word do you need for “when”?" % s, a, [x for x in ("als", "wenn", "wann", "denn") if x != a],
                    "%s So German uses %s." % (why[a], b(a)))
    return mk


def why_maker():
    def mk(R):
        if R.random() < 0.25:
            q = R.choice(WQ)
            l, _, end = R.choice(LEAD)
            sent, c, k = "%s, %s%s" % (l, indirect(q), end), "wann", "wann"
        else:
            c, r = pick(R, ("once", "rep", "now"))
            sent, k = first(r, CATW[c]), CATW[c]
        return item("Why is it %s here? %s" % (b(k), b(sent)), CAT[c], [v for x, v in CAT.items() if x != c],
                    "The clue is in the sentence: %s." % WHY[c], en=True)
    return mk


def build_maker(cats=("once", "rep", "now")):
    """translate: the conjunction and both verb positions must be right"""
    def mk(R):
        c, r = pick(R, cats)
        k = CATW[c]
        a = first(r, k)
        other = {"once": ["wenn", "wann"], "rep": ["wann"], "now": ["als", "wann"]}[c]
        w = [first(r, k, "v2"), first(r, k, "end", False), first(r, R.choice(other))]
        return item("Which sentence means “%s”?" % r[6], a, w,
                    "%s. The first verb goes to the end of its clause, then a comma, then straight away the second verb: %s" % (cap(WHY[c]) if WHY[c][0] != "<" else WHY[c], b(a)))
    return mk


def join_waw(cats=("once", "now")):
    def mk(R):
        c, r = pick(R, cats)
        k = CATW[c]
        s, m, v, mv, ms, rest, _ = r
        f, p = v2nd(v)
        if ms == "dir":
            return None
        two = "%s %s" % (cap(j(s, f, m, p + ".")), j("Überall", mv, ms[8:] + ".") if ms.startswith("überall") else cap(rest + " freute sich.") if ms == "sich" else j(cap(ms), mv, rest + "."))
        a = first(r, k)
        w = [first(r, k, "v2"), first(r, k, "end", False), first(r, k, "v2", False)]
        return item("Join the two sentences, starting with %s: %s" % (b(cap(k)), b(two)), a, w,
                    "%s sends its verb to the end (%s). The whole clause is idea number one, so the next verb (%s) follows the comma: %s" % (b(k), b(vend(v)), b(mv), b(a)))
    return mk


def _waw_wrong(R):
    x = R.random()
    if x < 0.3:
        q = R.choice(WQ)
        l, _, end = R.choice(LEAD)
        n = R.choice([("wenn", 0), ("als", 0), ("wann", 2)])
        good = "%s, %s%s" % (l, indirect(q), end)
        return "%s, %s%s" % (l, indirect(q, *n), end), good, ("It is a hidden question about time, so it needs %s." % b("wann")) if n[0] != "wann" else "In an indirect question the verb goes to the end."
    c, r = pick(R, ("once", "now"))
    k = CATW[c]
    good = first(r, k)
    y = R.random()
    if y < 0.5:
        return first(r, {"once": "wenn", "now": "als"}[c]), good, (cap(WHY[c]) if WHY[c][0] != "<" else WHY[c]) + "."
    if y < 0.75:
        return first(r, k, "v2"), good, "The verb of the %s-clause must go to the end." % b(k)
    return first(r, k, "end", False), good, "After the comma the main verb comes first."


def _waw_right(R):
    if R.random() < 0.3:
        q = R.choice(WQ)
        l, _, end = R.choice(LEAD)
        return "%s, %s%s" % (l, indirect(q), end)
    c, r = pick(R, ("once", "rep", "now"))
    return first(r, CATW[c])


def spot(wrong, right, n=3):
    def mk(R):
        bad, good, why = wrong(R)
        ok = []
        while len(ok) < n:
            x = right(R)
            if x not in ok and x != good and x != bad:
                ok.append(x)
        return item("Three of these sentences are correct. Which one has a mistake?", bad, ok, "%s Correct: %s" % (why, b(good)))
    return mk


def waw_spot():
    return spot(_waw_wrong, _waw_right)


# ------------------------------------------------------------------ subordinate clauses with weil, dass, wenn, obwohl, ob
# (main, main after a comma or None, conj, subject, middle, verb group, end mark, English)
# verb group: "bin" · "an|komme" separable · "gegangen+ist" participle or infinitive + finite verb
SUB = [
 ("Ich bleibe zu Hause", "bleibe ich zu Hause", "weil", "ich", "krank", "bin", ".", "I’m staying at home because I’m ill."),
 ("Ich lerne Deutsch", "lerne ich Deutsch", "weil", "ich", "in Wien", "studieren+will", ".", "I’m learning German because I want to study in Vienna."),
 ("Lena ist müde", None, "weil", "sie", "zu spät ins Bett", "gegangen+ist", ".", "Lena is tired because she went to bed too late."),
 ("Wir nehmen den Bus", "nehmen wir den Bus", "weil", "unser Auto", "kaputt", "ist", ".", "We’re taking the bus because our car is broken."),
 ("Er kommt nicht mit", "kommt er nicht mit", "weil", "er", "seine Großeltern", "besucht", ".", "He isn’t coming because he’s visiting his grandparents."),
 ("Ich mag Herrn Klein", None, "weil", "er", "alles gut", "erklärt", ".", "I like Mr Klein because he explains everything well."),
 ("Meine Mutter ist sauer", "ist meine Mutter sauer", "weil", "ich", "mein Zimmer nicht", "aufgeräumt+habe", ".", "My mother is angry because I haven’t tidied my room."),
 ("Das Picknick fällt aus", "fällt das Picknick aus", "weil", "es", "seit gestern", "regnet", ".", "The picnic is off because it has been raining since yesterday."),
 ("Tim ist froh", "ist Tim froh", "weil", "die Ferien", "morgen", "an|fangen", ".", "Tim is happy because our vacation starts tomorrow."),
 ("Ich stelle den Wecker", "stelle ich den Wecker", "weil", "ich", "um fünf Uhr", "auf|stehe", ".", "I’m setting the alarm because I get up at five."),
 ("Wir sparen Geld", "sparen wir Geld", "weil", "wir", "nach Italien", "fahren+wollen", ".", "We’re saving money because we want to go to Italy."),
 ("Paula weint", None, "weil", "ihr Hund", "gestern", "weggelaufen+ist", ".", "Paula is crying because her dog ran away yesterday."),
 ("Ich glaube", None, "dass", "du", "die Prüfung", "schaffst", ".", "I think that you’ll pass the exam."),
 ("Meine Lehrerin sagt", None, "dass", "ich", "mehr", "lesen+soll", ".", "My teacher says that I should read more."),
 ("Ich hoffe", None, "dass", "der Bus", "heute pünktlich", "kommt", ".", "I hope that the bus will be on time today."),
 ("Wir wissen", None, "dass", "du", "das Fenster", "zerbrochen+hast", ".", "We know that you broke the window."),
 ("Es ist schade", None, "dass", "ihr", "am Samstag nicht", "mitkommen+könnt", ".", "It’s a pity that you can’t come on Saturday."),
 ("Ich finde es gut", None, "dass", "unsere Schule", "einen Garten", "hat", ".", "I think it’s good that our school has a garden."),
 ("Jonas erzählt", None, "dass", "seine Schwester", "in Berlin", "studiert", ".", "Jonas says that his sister is studying in Berlin."),
 ("Es ist wichtig", None, "dass", "man", "genug", "schläft", ".", "It’s important that you get enough sleep."),
 ("Ich habe vergessen", None, "dass", "wir", "heute einen Test", "schreiben", ".", "I forgot that we have a test today."),
 ("Oma freut sich", None, "dass", "wir", "sie am Sonntag", "besuchen", ".", "Grandma is pleased that we’re visiting her on Sunday."),
 ("Der Arzt meint", None, "dass", "ich", "eine Woche im Bett", "bleiben+muss", ".", "The doctor says that I have to stay in bed for a week."),
 ("Ich bin sicher", None, "dass", "der Film", "dir", "gefällt", ".", "I’m sure that you’ll like the movie."),
 ("Wir gehen schwimmen", "gehen wir schwimmen", "wenn", "die Sonne", "morgen", "scheint", ".", "We’ll go swimming if the sun shines tomorrow."),
 ("Ich rufe dich an", "rufe ich dich an", "wenn", "ich", "zu Hause", "an|komme", ".", "I’ll call you when I get home."),
 ("Du kannst mein Fahrrad nehmen", "kannst du mein Fahrrad nehmen", "wenn", "du", "vorsichtig", "bist", ".", "You can take my bike if you’re careful."),
 ("Ich höre Musik", "höre ich Musik", "wenn", "ich", "meine Hausaufgaben", "mache", ".", "I listen to music when I do my homework."),
 ("Mein Bruder wird wütend", None, "wenn", "er", "beim Spielen", "verliert", ".", "My brother gets angry when he loses at games."),
 ("Wir bestellen eine Pizza", "bestellen wir eine Pizza", "wenn", "niemand", "heute Abend", "kochen+will", ".", "We’ll order a pizza if nobody wants to cook tonight."),
 ("Es ist gefährlich", "ist es gefährlich", "wenn", "man", "ohne Helm", "fährt", ".", "It’s dangerous if you ride without a helmet."),
 ("Ich mache das Licht aus", "mache ich das Licht aus", "wenn", "ich", "aus dem Zimmer", "gehe", ".", "I turn off the light when I leave the room."),
 ("Sag mir Bescheid", "sag mir Bescheid", "wenn", "du", "Hilfe", "brauchst", ".", "Let me know if you need help."),
 ("Er spielt Fußball", "spielt er Fußball", "obwohl", "er", "sehr müde", "ist", ".", "He’s playing soccer although he’s very tired."),
 ("Wir gehen spazieren", "gehen wir spazieren", "obwohl", "es", "draußen eiskalt", "ist", ".", "We’re going for a walk although it’s freezing outside."),
 ("Ich verstehe den Film", "verstehe ich den Film", "obwohl", "ich", "nicht jedes Wort", "kenne", ".", "I understand the movie although I don’t know every word."),
 ("Frau Beck geht zur Arbeit", None, "obwohl", "sie", "Fieber", "hat", ".", "Ms Beck is going to work although she has a fever."),
 ("Das Auto fährt noch", None, "obwohl", "es", "dreißig Jahre alt", "ist", ".", "The car still runs although it’s thirty years old."),
 ("Paul hat Hunger", None, "obwohl", "er", "gerade eine Pizza", "gegessen+hat", ".", "Paul is hungry although he has just eaten a pizza."),
 ("Ich bin nicht nervös", "bin ich nicht nervös", "obwohl", "ich", "morgen eine Prüfung", "habe", ".", "I’m not nervous although I have an exam tomorrow."),
 ("Wir haben verloren", "haben wir verloren", "obwohl", "wir", "sehr gut", "gespielt+haben", ".", "We lost although we played very well."),
 ("Mia steht früh auf", None, "obwohl", "sie", "heute", "ausschlafen+kann", ".", "Mia is getting up early although she can sleep in today."),
 ("Ich weiß nicht", None, "ob", "Mia", "heute Abend", "kommt", ".", "I don’t know if Mia is coming tonight."),
 ("Weißt du", None, "ob", "der Laden", "sonntags", "auf|macht", "?", "Do you know if the shop opens on Sundays?"),
 ("Ich frage mich", None, "ob", "wir", "den Zug noch", "schaffen", ".", "I wonder if we’ll still make the train."),
 ("Kannst du fragen", None, "ob", "die Suppe", "vegetarisch", "ist", "?", "Can you ask if the soup is vegetarian?"),
 ("Leon will wissen", None, "ob", "du", "am Freitag Zeit", "hast", ".", "Leon wants to know if you have time on Friday."),
 ("Mama fragt", None, "ob", "du", "dein Zimmer", "aufgeräumt+hast", ".", "Mom is asking if you’ve tidied your room."),
]
CONJ_EN = {"weil": "because", "dass": "that", "wenn": "if / when", "obwohl": "although", "ob": "if / whether"}
CONJ_WHY = {"weil": "gives the reason", "dass": "introduces what someone says, thinks or knows", "wenn": "gives a condition or a time (if, when)",
            "obwohl": "gives a surprising contrast (although)", "ob": "is a hidden yes / no question (if = whether)"}


def _split(v):
    if "|" in v:
        p, f = v.split("|")
        return f, p, p + f
    if "+" in v:
        r, f = v.split("+")
        return f, r, r + " " + f
    return v, "", v


def clause(r, conj=None, bad=0):
    """0 right · 1 verb second · 2 verb right after the conjunction · 3 verb group in the wrong order"""
    k, s, m, v = conj or r[2], r[3], r[4], r[5]
    f, rest, end = _split(v)
    if bad == 1:
        return j(k, s, f, m, rest)
    if bad == 2:
        return j(k, f, s, m, rest)
    if bad == 3:
        return j(k, s, m, f, rest)
    return j(k, s, m, end)


def sub_sent(r, conj=None, bad=0, comma=","):
    return "%s%s %s%s" % (r[0], comma, clause(r, conj, bad), r[6])


def sub_front(r, bad=0, inv=True):
    m = r[1] if inv else low(r[0])
    return "%s, %s%s" % (cap(clause(r, None, bad)), m, r[6])


def _subrows(conjs, group):
    rows = [r for r in SUB if (conjs is None or r[2] in conjs)]
    if group:
        rows = [r for r in rows if "|" in r[5] or "+" in r[5]]
    return rows


def _e_order(r):
    f, rest, end = _split(r[5])
    x = "%s sends the verb to the end: %s" % (b(r[2]), b(sub_sent(r)))
    if "|" in r[5]:
        x = "%s sends the verb to the end, and there the prefix joins it again (%s): %s" % (b(r[2]), b(end), b(sub_sent(r)))
    if "+" in r[5]:
        x = "%s sends the conjugated verb to the very end, after the %s (%s): %s" % (b(r[2]), "participle" if rest.startswith("ge") or rest in ("aufgeräumt", "zerbrochen", "weggelaufen") else "infinitive", b(end), b(sub_sent(r)))
    return x


def _loose(r):
    """„weil es regnet seit gestern“ is heard in everyday speech"""
    return not _split(r[5])[1] and bool(LOOSE.search(r[4]))


def _bads(r):
    w = [sub_sent(r, None, 1, "" if _loose(r) else ","), sub_sent(r, None, 2)]
    w.append(sub_sent(r, None, 3) if _split(r[5])[1] else sub_sent(r, None, 0, ""))
    return w


def sub_order(conjs=None, group=False):
    rows = _subrows(conjs, group)

    def mk(R):
        r = R.choice(rows)
        return item("Which sentence means “%s” and is written correctly?" % r[7], sub_sent(r), _bads(r), _e_order(r) + ("" if _split(r[5])[1] else " Don’t forget the comma."))
    return mk


def sub_join(conjs=("weil", "obwohl"), group=False):
    rows = [r for r in _subrows(conjs, group) if r[2] in ("weil", "obwohl", "wenn") and r[0] != "Sag mir Bescheid"]

    def mk(R):
        r = R.choice(rows)
        f, rest, _ = _split(r[5])
        two = "%s. %s." % (r[0], cap(j(r[3], f, r[4], rest)))
        return item("Join the sentences with %s (%s): %s" % (b(r[2]), CONJ_EN[r[2]], b(two)), sub_sent(r), _bads(r), _e_order(r))
    return mk


def sub_conj(conjs=None):
    rows = _subrows(conjs, False)

    def mk(R):
        r = R.choice(rows)
        w = [x for x in CONJ_EN if x != r[2]]
        R.shuffle(w)
        if r[2] == "ob" and "wenn" not in w[:3]:
            w[0] = "wenn"
        if r[2] == "wenn" and "ob" not in w[:3]:
            w[0] = "ob"
        return item("Choose the conjunction: %s “%s”" % (b(sub_sent(r, "____")), r[7]), r[2], w, "%s %s: %s" % (b(r[2]), CONJ_WHY[r[2]], b(sub_sent(r))))
    return mk


def sub_front_maker(conjs=("weil", "obwohl", "wenn")):
    rows = [r for r in _subrows(conjs, False) if r[1] and r[0] != "Sag mir Bescheid"]

    def mk(R):
        r = R.choice(rows)
        a = sub_front(r)
        n = 2 if _loose(r) else 1
        w = [sub_front(r, 0, False), sub_front(r, n), sub_front(r, n, False)]
        return item("Turn it round and start with %s: %s" % (b(cap(r[2])), b(sub_sent(r))), a, w,
                    "The whole %s-clause is idea number one, so the main verb follows straight after the comma: %s" % (b(r[2]), b(a)))
    return mk


def sub_spot(conjs=None):
    rows = _subrows(conjs, False)

    def wrong(R):
        r = R.choice(rows)
        f, rest, end = _split(r[5])
        n = 2 if _loose(r) else R.choice([1, 1, 2] + ([3] if rest else []))
        return sub_sent(r, None, n), sub_sent(r), "After %s the verb goes to the end (%s)." % (b(r[2]), b(end))
    return spot(wrong, lambda R: sub_sent(R.choice(rows)))


# ------------------------------------------------------------------ the same exercise in another shape
_GAP = re.compile(r"<b>([^<]*____[^<]*)</b>")


def _gap(mk, R):
    for _ in range(60):
        it = mk(R)
        if it and ("Complete" in it["q"] or "Choose the correct" in it["q"]) and "short form" not in it["q"]:
            m = _GAP.search(it["q"])
            if m and m.group(1).count("____") == 1:
                return it, m.group(1)
    return None, None


def as_check(mk):
    """gap exercise → is the underlined word right? (only for makers whose wrong options are wrong in every reading)"""
    def f(R):
        it, s = _gap(mk, R)
        if not it:
            return None
        a, w = it["c"][0], it["c"][1:]
        shown = a if R.random() < 0.25 else R.choice(w)
        lead = it["q"].split("<b>" + s)[0]
        m = re.search(r"\(([^)]*)\)", re.sub(r"“[^”]*”", "", lead))
        v = re.search(r"Choose the correct (.*?) form of (<b>[^<]*</b>)", lead)
        g = re.search(r"“[^”]*”", lead)
        hint = "%s of %s" % v.groups() if v else ", ".join(x for x in (g and g.group(0), m and m.group(1)) if x)
        return item("Check the underlined word. Which word should it be?%s <b>%s</b>" % (" (%s)" % hint if hint else "", s.replace("____", "<u>%s</u>" % shown)),
                    a, w, ("It is already right. " if shown == a else "%s is wrong here. " % b(shown)) + it["e"])
    return f


def as_spot(mk):
    """gap exercise → which of four sentences has a mistake?"""
    def f(R):
        it, s = _gap(mk, R)
        if not it:
            return None
        good, bad = s.replace("____", it["c"][0]), s.replace("____", R.choice(it["c"][1:]))
        ok = []
        for _ in range(40):
            x, t = _gap(mk, R)
            if x:
                y = t.replace("____", x["c"][0])
                if y not in ok and y not in (good, bad):
                    ok.append(y)
            if len(ok) == 3:
                break
        return item("Three of these sentences are correct. Which one has a mistake?", bad, ok, it["e"] if good in it["e"] else it["e"] + " Correct: " + b(good))
    return f


# ------------------------------------------------------------------ word order: rewrite, spot
def v2_rewrite(tenses=("pres", "perf")):
    import fl_de2 as T
    base = T.v2_maker(tenses)

    def mk(R):
        it = base(R)
        if not it:
            return None
        front = next((x for x in sorted(T.TIME_FRONT + ["Gestern", "Gestern Abend", "Letzte Woche", "Am Samstag", "Heute"], key=len, reverse=True) if it["c"][0].startswith(x + " ")), None)
        if not front:
            return None
        bad1 = it["c"][1]
        normal = cap(bad1[len(front) + 1:])
        return item("Say it again, but start with %s: %s" % (b(front), b(normal)), it["c"][0], [x for x in it["c"][1:]], it["e"])
    return mk


def v2_spot(tenses=("pres", "perf")):
    import fl_de2 as T
    base = T.v2_maker(tenses)

    def some(R):
        while True:
            it = base(R)
            if it:
                return it

    def wrong(R):
        it = some(R)
        return R.choice(it["c"][1:]), it["c"][0], "The verb must be the second idea."
    return spot(wrong, lambda R: some(R)["c"][0])


# ------------------------------------------------------------------ modal verbs in meaning
MOD_S = [("ich", 0, "I"), ("du", 1, "you"), ("Lena", 2, "Lena"), ("mein Bruder", 2, "my brother"), ("wir", 3, "we"), ("ihr", 4, "you all"), ("die Kinder", 5, "the children")]


def modal_mean():
    import fl_de3 as X

    def en(v, p):
        third = p == 2
        return {"können": "can", "müssen": "has to" if third else "have to", "dürfen": {0: "am"}.get(p, "is" if third else "are") + " allowed to",
                "wollen": "wants to" if third else "want to", "sollen": {0: "am"}.get(p, "is" if third else "are") + " supposed to", "möchten": "would like to"}[v]

    def ger(v, p):
        return (S.TAB["mögen"]["k2"] if v == "möchten" else S.TAB[v]["pres"]).split()[p]

    def mk(R):
        s, p, se = R.choice(MOD_S)
        c, ce = R.choice([x for x in X.MODAL_C if x[0] not in ("lauter sprechen", "gut schwimmen", "Tennis spielen", "Gitarre spielen")])
        v = R.choice(["können", "müssen", "dürfen", "wollen", "sollen", "möchten"])
        others = [x for x in ("können", "müssen", "dürfen", "wollen", "sollen", "möchten") if x != v and {x, v} not in ({"können", "dürfen"}, {"wollen", "möchten"}, {"müssen", "sollen"})]
        R.shuffle(others)
        S_ = lambda x: "%s %s %s." % (cap(s), ger(x, p), c)
        E_ = lambda x: "%s %s %s." % (cap(se), en(x, p), ce)
        if R.random() < 0.5:
            return item("Which sentence means “%s”?" % E_(v), S_(v), [S_(x) for x in others], "“%s” = %s: %s" % (en(v, p), b(v), b(S_(v))))
        return item("What does %s mean?" % b(S_(v)), E_(v), [E_(x) for x in others], "%s (%s) = %s: “%s”" % (b(ger(v, p)), b(v), X.MODAL_EN[v], E_(v)), en=True)
    return mk


# ------------------------------------------------------------------ passive as a gap
def passive_gap(tenses=("pres", "prat")):
    import fl_de3 as X

    def mk(R):
        s, v, pp, es, ev, epp = R.choice(X.PASS)
        pl = s in X.PL_SUBJ
        t = R.choice(tenses)
        a = {"pres": "werden" if pl else "wird", "prat": "wurden" if pl else "wurde"}[t]
        en = "%s %s %s." % (cap(es), {"pres": "are being" if pl else "is being", "prat": "were" if pl else "was"}[t], epp)
        w = ["haben" if pl else "hat", "hatten" if pl else "hatte", "wird" if pl else "werden", "wurde" if pl else "wurden", "worden", "wird" if t == "prat" and not pl else "wurden" if t == "pres" and pl else "worden"]
        w = [x for x in dict.fromkeys(w) if x != a]
        return item("Complete the passive sentence: %s “%s”" % (b("%s ____ %s." % (s, pp)), en), a, near(a, w, R),
                    "%s passive = %s + participle: %s" % ("Present" if t == "pres" else "Simple past", b("wird / werden" if t == "pres" else "wurde / wurden"), b("%s %s %s." % (s, a, pp))))
    return mk


# ------------------------------------------------------------------ translation, German → English
def translate_back(tenses=("pres", "perf", "fut")):
    import fl_de3 as X
    verbs = [v for v in S.V if v not in X.NO_TR and S.V[v]["comp"] and S.V[v]["enc"] is not None]
    mark = {"pres": ("", ""), "perf": ("gestern", " yesterday"), "fut": ("morgen", " tomorrow"), "prat": ("gestern", " yesterday")}

    def mk(R):
        v, t = R.choice(verbs), R.choice(tenses)
        p, s, se = R.choice(X.EN_SUBJ)
        c = S.V[v]["comp"]

        def en(vv, tt, pp, ss):
            return re.sub(r"\s+", " ", "%s %s %s%s." % (cap(ss), X.en_v(vv, tt, pp, ss), S.V[vv]["enc"], mark[tt][1])).replace(" .", ".")
        f, r = S.form(v, t, p)
        de = j(s, f, mark[t][0], c, r + ".")
        a = en(v, t, p, se)
        t2 = {"pres": "perf", "perf": "fut", "fut": "perf", "prat": "fut"}[t]
        p2, _, se2 = R.choice([x for x in X.EN_SUBJ if x[2] != se])
        v2 = R.choice([x for x in verbs if x != v and S.V[x]["en"] != S.V[v]["en"]])
        return item("What does %s mean?" % b(de.rstrip(".")), a, [en(v, t2, p, se), en(v, t, p2, se2), en(v2, t, p, se)],
                    "%s = %s, and %s is the %s of %s." % (b(s), "“%s”" % se, b(S.joined(v, t, p)), S.TSHORT[t], b(v)), en=True)
    return mk
