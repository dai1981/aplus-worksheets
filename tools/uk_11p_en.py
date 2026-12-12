# -*- coding: utf-8 -*-
"""11+ English (1): spelling, punctuation, grammar, word classes (1000 questions each).
Every sentence is built here from word lists; choices come from the mistakes pupils really make."""
import re
from sci_common import lesson, item
from ela_common import item_cs
import uk_11p_lex as L

NAMES = ["Amy", "Ben", "Chloe", "Dev", "Ella", "Finn", "Grace", "Harry", "Isla", "Jack", "Kiran", "Lily", "Max", "Nia", "Oscar",
         "Priya", "Ruby", "Sam", "Tom", "Zara", "Leo", "Mia", "Noah", "Aisha", "Ethan", "Freya", "Omar", "Poppy", "Alfie", "Evie"]
GIRLS = {"Amy", "Chloe", "Ella", "Grace", "Isla", "Lily", "Nia", "Priya", "Ruby", "Zara", "Mia", "Aisha", "Freya", "Poppy", "Evie"}


def he(n):
    return "she" if n in GIRLS else "he"


def his(n):
    return "her" if n in GIRLS else "his"


def mcq(q, ans, wrong, e, cs=False):
    w = []
    for x in wrong:
        x = str(x)
        if (x.strip() if cs else x.strip().lower()) != (str(ans).strip() if cs else str(ans).strip().lower()) and x not in w:
            if cs or x.strip().lower() not in [y.strip().lower() for y in w]:
                w.append(x)
    if len(w) < 3:
        return None
    return (item_cs if cs else item)(q, str(ans), w[:3], e)


def cap(s):
    return s[0].upper() + s[1:]


def TIER(lv, *xs):
    return xs[min(int(lv * len(xs)), len(xs) - 1)]


# ============================================================ 1. spelling
EASY = """accident actually address answer appear arrive believe bicycle breath breathe build busy business calendar caught
centre century certain circle complete consider continue decide describe different difficult disappear early earth eight
enough exercise experience experiment extreme famous favourite february forward fruit grammar group guard guide heard heart
height history imagine increase important interest island knowledge learn length library material medicine mention minute
natural naughty notice occasion often opposite ordinary particular peculiar perhaps popular position possess possible
potatoes pressure probably promise purpose quarter question recent regular reign remember sentence separate special straight
strange strength suppose surprise therefore though although thought through various weight woman women beautiful because
friend people different tomorrow necessary disappoint scissors science beginning several whole would should could""".split()
HARD = """accommodate accompany according achieve aggressive amateur ancient apparent appreciate attached available average
awkward bargain bruise category cemetery committee communicate community competition conscience conscious controversy
convenience correspond criticise curiosity definite desperate determined develop dictionary disastrous embarrass environment
equipped equipment especially exaggerate excellent existence explanation familiar foreign forty frequently government guarantee
harass hindrance identity immediately individual interfere interrupt language leisure lightning marvellous mischievous muscle
neighbour nuisance occupy occur opportunity parliament persuade physical prejudice privilege profession programme pronunciation
queue recognise recommend relevant restaurant rhyme rhythm sacrifice secretary shoulder signature sincerely soldier stomach
sufficient suggest symbol system temperature thorough twelfth variety vegetable vehicle yacht occurred beginning believable
separately successful accidentally argument rhythm conscientious embarrassment knowledgeable occasionally possession
receive deceive ceiling weird seize""".split()
EASY = [w for w in dict.fromkeys(EASY) if w != "february"]
HARD = [w for w in dict.fromkeys(HARD) if w not in EASY]
US_SP = re.compile(r"(ize|yze|ization|center|meter|liter|color|favor|behavior|neighbor|program$|gray|catalog|traveled|marvelous|jewelry)")

ENDS = [("ible", "able"), ("able", "ible"), ("ance", "ence"), ("ence", "ance"), ("ant", "ent"), ("ent", "ant"),
        ("ary", "ery"), ("ery", "ary"), ("ous", "ious"), ("ious", "ous"), ("tion", "sion"), ("sion", "tion"), ("ful", "full"),
        ("ly", "ley"), ("ise", "ice"), ("ure", "er"), ("our", "or")]
VOW = "aeiou"


def mis(w):
    """{misspelling: kind}"""
    out = {}
    n = len(w)
    fv = next((i for i, c in enumerate(w) if c in VOW), 0)
    for i in range(1, n - 1):
        if w[i] == w[i + 1] and w[i] not in VOW:
            out[w[:i] + w[i + 1:]] = "double"
    for i in range(1, n - 1):
        if w[i] not in VOW and w[i - 1] in VOW and w[i + 1] in VOW and w[i] not in "hwxy" and not (w.endswith("e") and i == n - 2):
            out[w[:i] + w[i] + w[i:]] = "single"
    for a, b in (("ie", "ei"), ("ei", "ie")):
        i = w.find(a)
        if i >= 0:
            out[w[:i] + b + w[i + 2:]] = "ie"
    for a, b in ENDS:
        if w.endswith(a) and len(w) > len(a) + 2:
            out[w[:-len(a)] + b] = "ending"
    for i in range(1, n - 1):
        c = w[i]
        if c in "aei" and w[i - 1] not in VOW and w[i + 1] not in VOW and i > fv + 1:
            for d in "aei":
                if d != c:
                    out.setdefault(w[:i] + d + w[i + 1:], "vowel")
    for i in range(n):
        c, b, a = w[i], w[i - 1] if i else "", w[i + 1] if i + 1 < n else ""
        if (c == "k" and a == "n") or (c == "w" and a == "r") or (c == "b" and b == "m") or (c == "h" and b in "grw" and b) \
                or (c == "u" and b == "g") or (c == "g" and a in "hn" and a) or (c == "t" and b == "s" and a in "el" and a) or (c == "c" and b == "s"):
            out.setdefault(w[:i] + w[i + 1:], "silent")
        elif c in "ae" and fv + 1 < i < n - 2 and b not in VOW and a not in VOW and w[i + 2:i + 3] in VOW:
            out.setdefault(w[:i] + w[i + 1:], "vowel")
    return {m: k for m, k in out.items() if m != w and not L.valid(m) and not US_SP.search(m) and not L.badspan(m)}


PAT = {}
for _w in EASY + HARD:
    PAT[_w] = mis(_w)
SPELL = [w for w in EASY + HARD if len(PAT[w]) >= 3]


def tip(w):
    t = []
    d = sorted({w[i] for i in range(len(w) - 1) if w[i] == w[i + 1]})
    if d:
        t.append("it has a double " + " and a double ".join(d))
    if "ie" in w or "ei" in w:
        t.append("it is spelt with <b>%s</b>" % ("ie" if "ie" in w else "ei"))
    for a, _ in ENDS:
        if w.endswith(a) and len(w) > len(a) + 2:
            t.append("it ends in <b>-%s</b>" % a)
            break
    return ("Remember: " + "; ".join(t) + ".") if t else "Say it slowly in syllables and picture each part."


def pick3(R, w):
    m = list(PAT[w].items())
    R.shuffle(m)
    m.sort(key=lambda x: {"double": 0, "single": 1, "ie": 0, "ending": 0, "vowel": 2, "silent": 1}[x[1]] + R.random() * 1.5)
    return [x for x, _ in m]


def spelling(G):
    E = [w for w in SPELL if w in EASY]
    H = [w for w in SPELL if w in HARD]

    def words(R, lv):
        return E if R.random() > lv * 0.9 else H

    def correct(R, lv):
        w = R.choice(words(R, lv))
        wr = pick3(R, w)
        it = mcq("Which is the correct spelling?", w, wr, "The correct spelling is <b>%s</b>. %s" % (w, tip(w)))
        if it:
            it["key"] = w
        return it

    def fix(R, lv):
        w = R.choice(words(R, lv))
        wr = pick3(R, w)
        if len(wr) < 4:
            return None
        bad = wr[0]
        return mcq("This word is spelt wrongly: <b>%s</b>. Which is the correct spelling?" % bad, w, wr[1:4],
                   "<b>%s</b> should be <b>%s</b>. %s" % (bad, w, tip(w)))

    def odd_wrong(R, lv):
        ws = R.sample(words(R, lv), 4)
        bad_i = R.randrange(4)
        badw = pick3(R, ws[bad_i])[0]
        shown = [badw if i == bad_i else ws[i] for i in range(4)]
        it = mcq("Which word is spelt <b>incorrectly</b>?", badw, [x for x in shown if x != badw],
                 "<b>%s</b> is wrong. The correct spelling is <b>%s</b>; the other three are correct. %s" % (badw, ws[bad_i], tip(ws[bad_i])))
        if it:
            it["key"] = " ".join(sorted(shown))
        return it

    def odd_right(R, lv):
        ws = R.sample(words(R, lv), 4)
        good = R.randrange(4)
        shown = [ws[i] if i == good else pick3(R, ws[i])[0] for i in range(4)]
        e = "<b>%s</b> is the only correct spelling. The others should be %s." % (
            ws[good], ", ".join("<b>%s</b>" % ws[i] for i in range(4) if i != good))
        it = mcq("Which word is spelt <b>correctly</b>?", ws[good], [shown[i] for i in range(4) if i != good], e)
        if it:
            it["key"] = " ".join(sorted(shown))
        return it

    def sent(R, lv):
        """a short sentence with one word missing letters? -> choose the correct spelling to fill the gap"""
        w = R.choice(words(R, lv))
        wr = pick3(R, w)
        frame = R.choice(["Ella wrote the word ____ in her spelling book.", "The teacher asked Sam to spell ____.",
                          "Which spelling of ____ would you use in your story?", "Copy the word ____ carefully.",
                          "Kiran checked the word ____ in a dictionary.", "Mia underlined ____ in her writing."])
        it = mcq(frame.replace("____", "<b>____</b>") + " Choose the correct spelling.", w, wr, "The correct spelling is <b>%s</b>. %s" % (w, tip(w)))
        if it:
            it["key"] = w + frame
        return it

    sets = G.sets([(2, correct), (2, fix), (3, odd_wrong), (3, odd_right), (1, sent)])
    body = lesson(
        "<p>In the 11+, spelling questions hide one wrong word among correct ones. Read each word slowly, syllable by syllable, "
        "and look for the usual traps: <b>double letters</b> (necessary, accommodate), <b>ie or ei</b> (believe, receive), "
        "<b>endings</b> such as -able/-ible, -ance/-ence and -ary/-ery, and <b>silent letters</b> (knowledge, rhythm).</p>"
        "<p>If a word looks odd, try writing it the other way in your head and see which looks right.</p>",
        [("Which is correct: seperate, separate, separete?", ["Break it up: sep-a-rate.", "There is 'a rat' in the middle."], "separate"),
         ("Which is wrong: receive, believe, recieve, ceiling?", ["After c we usually write ei: receive, ceiling.", "So 'recieve' is wrong."], "recieve")],
        ["Spelling a word the way you say it (Febuary, libary).",
         "Missing one of a pair of double letters (neccessary, acomodate).",
         "Mixing up -able and -ible, or -ance and -ence."])
    return dict(short="Spelling", title="11+ English Spelling: Find the Correct and Incorrect Spellings",
                meta="11+ English spelling practice: 1000 questions on tricky words, double letters, ie and ei, word endings and silent letters, with answers.",
                kb="Read slowly and check every syllable",
                ks="Look for double letters, ie or ei, tricky endings (-able, -ible, -ance, -ence) and silent letters.",
                std="Spell common and tricky words correctly, including words with double letters, silent letters and suffixes",
                body=body, sets=sets,
                faq=[("How can I get better at 11+ spelling?", "Learn a few tricky words a day. Split each into syllables, find the hard part and test yourself the next day."),
                     ("Is the ie rule always true?", "'i before e except after c' works for words like believe and receive, but not always: weird, seize and science break it."),
                     ("Which spelling should I use?", "Always use British spelling in the 11+: colour, centre, favourite and programme.")])


# ============================================================ 2. punctuation
OWN_S = ["dog", "cat", "teacher", "girl", "boy", "farmer", "baby", "horse", "king", "doctor", "pupil", "rabbit", "pilot", "baker"]
OWN_P = {"dog": "dogs", "cat": "cats", "teacher": "teachers", "girl": "girls", "boy": "boys", "farmer": "farmers", "baby": "babies",
         "horse": "horses", "king": "kings", "doctor": "doctors", "pupil": "pupils", "rabbit": "rabbits", "pilot": "pilots", "baker": "bakers"}
IRREG = [("child", "children"), ("man", "men"), ("woman", "women"), ("mouse", "mice"), ("person", "people"), ("goose", "geese")]
THINGS = {"dog": ["bowl", "lead", "basket", "ball"], "cat": ["collar", "bed", "dish", "toy"], "teacher": ["desk", "pen", "car", "bag"],
          "girl": ["bike", "coat", "book", "scarf"], "boy": ["bike", "coat", "football", "cap"], "farmer": ["tractor", "barn", "field", "boots"],
          "baby": ["cot", "rattle", "blanket", "bottle"], "horse": ["saddle", "stable", "hay", "mane"], "king": ["crown", "castle", "throne", "horse"],
          "doctor": ["bag", "room", "notes", "chair"], "pupil": ["pencil", "book", "tray", "chair"], "rabbit": ["hutch", "carrots", "ears", "tail"],
          "pilot": ["hat", "plane", "seat", "map"], "baker": ["oven", "apron", "shop", "bread"], "child": ["toys", "games", "shoes", "drawings"],
          "man": ["hats", "coats", "team", "shoes"], "woman": ["team", "coats", "club", "bags"], "mouse": ["tails", "nest", "cheese", "holes"],
          "person": ["names", "bags", "seats", "votes"], "goose": ["eggs", "feathers", "nest", "pond"]}
CONTR = [("do not", "don't"), ("does not", "doesn't"), ("did not", "didn't"), ("cannot", "can't"), ("will not", "won't"), ("is not", "isn't"),
         ("are not", "aren't"), ("was not", "wasn't"), ("were not", "weren't"), ("have not", "haven't"), ("has not", "hasn't"),
         ("could not", "couldn't"), ("should not", "shouldn't"), ("would not", "wouldn't"), ("I am", "I'm"), ("you are", "you're"),
         ("they are", "they're"), ("we are", "we're"), ("it is", "it's"), ("she is", "she's"), ("I have", "I've"), ("we have", "we've"),
         ("they have", "they've"), ("I will", "I'll"), ("you will", "you'll"), ("she will", "she'll"), ("I would", "I'd"),
         ("we would", "we'd"), ("they would", "they'd"), ("let us", "let's"), ("who is", "who's"), ("there is", "there's"),
         ("must not", "mustn't"), ("might not", "mightn't"), ("he would", "he'd"), ("you have", "you've")]
PLACES = ["London", "Cardiff", "Leeds", "Bristol", "York", "Oxford", "Brighton", "Bath", "Cornwall", "Wales", "Scotland", "Paris", "Spain"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["January", "March", "April", "May", "June", "July", "August", "October", "November", "December"]
ITEMS = ["a towel", "a hat", "some sun cream", "a book", "a torch", "two apples", "a map", "a rain coat", "some crisps", "a camera",
         "a water bottle", "a pencil case", "a ruler", "some sandwiches", "a blanket", "a compass", "a whistle", "a jumper", "some plasters"]
LIST_START = ["For the trip, {N} packed", "In {his} bag, {N} found", "At the shop, {N} bought", "For the picnic, we needed",
              "On the table, there was", "In the cupboard, Mum kept"]
SPEECH = [("Can we go to the park", "?", "asked"), ("Where is my blue jumper", "?", "asked"), ("Is it time for lunch", "?", "asked"),
          ("I have finished my homework", ".", "said"), ("The bus is late again", ".", "said"), ("It is raining outside", ".", "said"),
          ("Watch out for the puddle", "!", "shouted"), ("Look at that rainbow", "!", "cried"), ("Stop running in the corridor", "!", "shouted"),
          ("Please pass me the salt", ".", "said"), ("Have you seen my keys", "?", "asked"), ("We won the match", "!", "cheered"),
          ("I think I can hear thunder", ".", "whispered"), ("Who left the gate open", "?", "asked"), ("Hurry up or we will miss the train", "!", "shouted"),
          ("This soup is delicious", "!", "said"), ("Could you open the window", "?", "asked"), ("My tooth has fallen out", "!", "gasped"),
          ("I will tidy my room later", ".", "promised"), ("The library closes at five", ".", "explained"), ("What a beautiful day", "!", "sighed"),
          ("Are you coming to my party", "?", "asked"), ("Do not touch the oven", "!", "warned"), ("I am going to be a vet one day", ".", "said")]
END = [("What time does the film start", "?", "a question"), ("How many sweets are left", "?", "a question"), ("Where did you put the scissors", "?", "a question"),
       ("Why is the sky blue", "?", "a question"), ("Can you help me carry this box", "?", "a question"), ("Did anyone see the fox", "?", "a question"),
       ("Which coat is yours", "?", "a question"), ("When does the shop open", "?", "a question"), ("Who wants another biscuit", "?", "a question"),
       ("How brave you were", "!", "an exclamation"), ("What a mess this room is", "!", "an exclamation"), ("How tall that tree has grown", "!", "an exclamation"),
       ("What a lovely surprise", "!", "an exclamation"), ("How quickly the time went", "!", "an exclamation"), ("What an amazing goal", "!", "an exclamation"),
       ("The train leaves at six o'clock", ".", "a statement"), ("My grandad lives in a cottage by the sea", ".", "a statement"),
       ("Owls hunt at night", ".", "a statement"), ("The museum was closed on Monday", ".", "a statement"), ("We planted sunflowers in May", ".", "a statement"),
       ("Close the door quietly", ".", "a command"), ("Put your coats on the pegs", ".", "a command"), ("Wash your hands before lunch", ".", "a command"),
       ("Turn left at the end of the road", ".", "a command"), ("Write your name at the top", ".", "a command"),
       ("I wonder whether it will snow", ".", "a statement"), ("She asked if we were ready", ".", "a statement")]
FRONT = ["After lunch", "Before the storm", "Later that day", "In the morning", "As the sun set", "Without a sound", "Every Saturday",
         "At the end of the road", "Just in time", "Slowly and carefully", "During the holidays", "Under the old bridge", "Once upon a time"]
MAIN = ["we played football in the park", "the children went home", "the fox crept across the garden", "Grandma baked a cake",
        "the bus arrived at the station", "the cat climbed onto the roof", "Dad mended the fence", "the birds flew south",
        "the twins built a den", "the team trained hard", "Mia read her favourite book", "the farmer fed the hens"]


def punctuation(G):
    def poss(R, lv):
        k = R.random()
        if k < 0.4 or lv < 0.2:
            o = R.choice(OWN_S)
            th = R.choice(THINGS[o])
            good = "the %s's %s" % (o, th)
            wr = ["the %ss %s" % (o, th) if o != "baby" else "the babys %s" % th, "the %s' %s" % (o, th), "the %s %s's" % (o, th)]
            q = "Which is correct for <b>the %s that belongs to one %s</b>?" % (th, o)
            e = "One owner: add <b>'s</b> to the owner. <b>%s</b>." % cap(good)
        elif k < 0.75:
            o = R.choice(OWN_S)
            p = OWN_P[o]
            th = R.choice(THINGS[o])
            good = "the %s' %s" % (p, th)
            wr = ["the %s's %s" % (o, th), "the %s's %s" % (p, th), "the %s %s" % (p, th)]
            q = "Which is correct for <b>the %s that belongs to several %s</b>?" % (th, p)
            e = "Several owners and the plural ends in s, so add just an apostrophe after the s: <b>%s</b>." % good
        else:
            o, p = R.choice(IRREG)
            th = R.choice(THINGS[o])
            good = "the %s's %s" % (p, th)
            wr = ["the %s' %s" % (p, th), "the %ss' %s" % (o, th), "the %ss %s" % (p, th)]
            q = "Which is correct for <b>the %s that belong to the %s</b>?" % (th, p)
            e = "<b>%s</b> is a plural that does not end in s, so add <b>'s</b>: <b>%s</b>." % (p, good)
        return mcq(q, good, wr, e)

    def contr(R, lv):
        full, c = R.choice(CONTR)
        base = c.replace("'", "")
        i = c.index("'")
        wr = [base, c[:i - 1] + "'" + c[i - 1:i] + c[i + 1:] if i > 1 else c + "s", c[:i + 1] + "'" + c[i + 1:] if i + 1 < len(c) else c]
        wr = [w.replace("''", "'") for w in wr]
        wr.append(c.replace("'", "") + "'")
        it = mcq("Which is the correct short form of <b>%s</b>?" % full, c, wr,
                 "The apostrophe goes where letters are missing: <b>%s</b> → <b>%s</b>." % (full, c) + (" (won't is a special case)" if c == "won't" else ""))
        if it:
            it["key"] = full
        return it

    def its(R, lv):
        n = R.choice(NAMES)
        frames = [("____ going to rain this afternoon, so take a coat.", "It's", "it is"),
                  ("The dog wagged ____ tail when {N} came home.", "its", "belongs to it"),
                  ("I think ____ the best film {N} has ever seen.", "it's", "it is"),
                  ("The tree lost all ____ leaves in the storm.", "its", "belongs to it"),
                  ("{N} says ____ too cold to play outside.", "it's", "it is"),
                  ("The school changed ____ uniform last year.", "its", "belongs to it"),
                  ("____ been a long day for {N}.", "It's", "it has"),
                  ("The bird built ____ nest in our hedge.", "its", "belongs to it"),
                  ("Where is the box? I need ____ lid.", "its", "belongs to it"),
                  ("Do you know if ____ open on Sunday?", "it's", "it is")]
        f, a, why = R.choice(frames)
        q = "Choose the word for the gap: " + f.replace("{N}", n).replace("____", "<b>____</b>")
        wr = ["its'", "Its'" if a[0].isupper() else "its's", ("Its" if a == "It's" else "It's") if a[0].isupper() else ("it's" if a == "its" else "its")]
        e = "Use <b>it's</b> only when you mean <b>it is</b> or <b>it has</b>. Here the word means '%s', so it is <b>%s</b>." % (why, a)
        return mcq(q, a, wr, e, cs=True)

    def caps(R, lv):
        n = R.choice(NAMES)
        pl, d, m = R.choice(PLACES), R.choice(DAYS), R.choice(MONTHS)
        frames = ["On {d}, {n} and I visited {pl}.", "In {m}, {n} is going to {pl}.", "{n} said that {pl} was cold in {m}.",
                  "Every {d} {n} goes swimming.", "My cousin {n} lives in {pl}.", "We will see {n} on {d} in {pl}."]
        f = R.choice(frames)
        good = f.format(d=d, n=n, pl=pl, m=m)
        toks = good.split(" ")
        props = [i for i, t in enumerate(toks) if t[0].isupper() and i > 0]
        wr = []
        for i in props:
            t = toks[:]
            t[i] = t[i][0].lower() + t[i][1:]
            wr.append(" ".join(t))
        t = toks[:]
        t[0] = t[0].lower()
        wr.append(" ".join(t))
        com = [i for i, t2 in enumerate(toks) if t2[0].islower() and t2.strip(".,") not in ("and", "is", "on", "in", "to", "was", "that", "will", "a")]
        if com:
            i = R.choice(com)
            t = toks[:]
            t[i] = t[i][0].upper() + t[i][1:]
            wr.append(" ".join(t))
        R.shuffle(wr)
        return mcq("Which sentence uses capital letters correctly?", good, wr,
                   "Names of people, places, days and months always start with a capital letter, and so does the first word: <b>%s</b>" % good, cs=True)

    def lists(R, lv):
        n = R.choice(NAMES)
        st = R.choice(LIST_START).replace("{N}", n).replace("{his}", his(n))
        its_ = R.sample(ITEMS, R.choice((3, 4)))
        good = "%s %s and %s." % (st, ", ".join(its_[:-1]), its_[-1])
        wr = ["%s %s, and %s." % (st, ", ".join(its_[:-1]), its_[-1]) if False else "%s, %s and %s." % (st, ", ".join(its_[:-1]), its_[-1]),
              "%s %s and %s." % (st, " ".join(its_[:-1]), its_[-1]),
              "%s %s, and, %s." % (st, ", ".join(its_[:-1]), its_[-1]),
              "%s %s, %s." % (st, ", ".join(its_[:-1]), its_[-1])]
        return mcq("Which sentence uses commas correctly?", good, wr,
                   "Put a comma between the items in a list, but use <b>and</b> (with no comma) before the last item. "
                   "A comma also follows an opening phrase such as '%s'." % st.split(",")[0])

    def speech(R, lv):
        line, mark, verb = R.choice(SPEECH)
        n = R.choice(NAMES)
        if mark == ".":
            good = "“%s,” %s %s." % (line, verb, n)
            wr = ["“%s.” %s %s." % (line, verb, n), "“%s”, %s %s." % (line, verb, n), "“%s, %s %s.”" % (line, verb, n), "%s, “%s %s.”" % (line, verb, n)]
        else:
            good = "“%s%s” %s %s." % (line, mark, verb, n)
            wr = ["“%s”%s %s %s." % (line, mark, verb, n), "“%s,” %s %s%s" % (line, verb, n, mark), "“%s%s %s %s.”" % (line, mark, verb, n),
                  "“%s%s” %s %s%s" % (line, mark, verb, n, mark)]
        if R.random() < 0.5 and lv > 0.4:
            # speaker first
            good = "%s %s, “%s%s”" % (n, verb, line, mark)
            wr = ["%s %s “%s%s”" % (n, verb, line, mark), "%s %s, “%s”%s" % (n, verb, line, mark), "%s %s, “%s%s" % (n, verb, line[0].lower() + line[1:], mark),
                  "%s %s, %s%s" % (n, verb, line, mark)]
        e = "The spoken words go inside the inverted commas, together with their punctuation mark. " \
            + ("When the speech comes first and is a statement, end it with a comma inside the inverted commas." if mark == "." else
               "A question mark or exclamation mark stays inside the inverted commas.") + " So: <b>%s</b>" % good
        return mcq("Which sentence is punctuated correctly?", good, wr, e, cs=True)

    def endp(R, lv):
        s, mark, kind = R.choice(END)
        e = "This sentence is <b>%s</b>, so it ends with <b>%s</b>." % (kind, {"?": "a question mark", "!": "an exclamation mark", ".": "a full stop"}[mark])
        if kind == "an exclamation":
            e += " Sentences starting 'What a…' or 'How…' that are not asking anything are exclamations."
        if s.startswith("I wonder") or s.startswith("She asked"):
            e += " It reports a question but does not ask one."
        it = mcq("Which punctuation mark should end this sentence? <b>%s</b>" % s, mark, [x for x in (".", "?", "!", ",") if x != mark], e)
        return it

    def front(R, lv):
        fa, mn = R.choice(FRONT), R.choice(MAIN)
        good = "%s, %s." % (fa, mn)
        w = fa.split(" ")
        k = max(1, len(w) - 1)
        wr = ["%s %s." % (fa, mn), "%s, %s." % (" ".join(w[:k]), " ".join(w[k:]) + " " + mn) if len(w) > 1 else "%s %s, ." % (fa, mn),
              "%s %s." % (fa, mn.replace(" ", ", ", 1)), ",%s %s." % (fa, mn)]
        return mcq("Where should the comma go? Choose the correct sentence.", good, wr,
                   "<b>%s</b> is a fronted adverbial – it tells us when, where or how. Put a comma straight after it: <b>%s</b>" % (fa, good))

    def apos_plural(R, lv):
        th = R.choice(["apples", "carrots", "tickets", "books", "cakes", "eggs", "plants", "shoes", "pens", "biscuits"])
        price = R.choice(["50p each", "£1 each", "3 for £2", "on sale today", "half price", "for sale"])
        good = "Fresh %s %s" % (th, price) if th in ("apples", "carrots", "eggs", "cakes", "biscuits") else "New %s %s" % (th, price)
        wrong1 = good.replace(th, th[:-1] + "'s")
        wrong2 = good.replace(th, th + "'")
        wrong3 = good.replace(th, th[:-1] + "s's")
        return mcq("Which sign is punctuated correctly?", good, [wrong1, wrong2, wrong3],
                   "Simple plurals (more than one) do not need an apostrophe: <b>%s</b>. Apostrophes show belonging or missing letters." % th)

    sets = G.sets([(2, poss), (2, contr), (2, its), (2, caps), (2, lists), (3, speech), (2, endp), (2, front), (1, apos_plural)])
    body = lesson(
        "<p>Punctuation helps a reader understand a sentence. Check these one at a time:</p>"
        "<ul><li><b>Capital letters</b> start sentences and names of people, places, days and months.</li>"
        "<li><b>End marks</b>: a full stop for statements and commands, a question mark for questions, an exclamation mark for exclamations.</li>"
        "<li><b>Apostrophes</b> show missing letters (don't, it's) or belonging (the dog's bowl, the dogs' bowls).</li>"
        "<li><b>Commas</b> separate items in a list and come after a fronted adverbial.</li>"
        "<li><b>Inverted commas</b> go around spoken words, together with the speech's own punctuation.</li></ul>",
        [("the girls' coats or the girl's coats? (many girls)", ["Several owners, plural ends in s.", "Put the apostrophe after the s."], "the girls' coats"),
         ("“Where are you going” asked Tom.", ["It is a question, so a question mark goes inside the inverted commas."], "“Where are you going?” asked Tom.")],
        ["Adding an apostrophe to a simple plural (apple's for sale).",
         "Writing it's when you mean belonging to it (its).",
         "Putting the comma or question mark outside the inverted commas."])
    return dict(short="Punctuation", title="11+ English Punctuation: Apostrophes, Commas, Speech and Capitals",
                meta="11+ English punctuation practice: 1000 questions on apostrophes, its and it's, commas, inverted commas, capital letters and end marks, with answers.",
                kb="Apostrophes show belonging or missing letters",
                ks="Check capital letters, end marks, apostrophes, commas and inverted commas one at a time.",
                std="Use capital letters, full stops, question marks, exclamation marks, commas, apostrophes and inverted commas correctly",
                body=body, sets=sets,
                faq=[("When do I use it's?", "Only when you could say 'it is' or 'it has' instead. Belonging to it is always its, with no apostrophe."),
                     ("Where does the apostrophe go for plurals?", "If the plural ends in s, put the apostrophe after the s (the boys' changing room). If not, add 's (the children's toys)."),
                     ("Do I need a comma before 'and' in a list?", "In the 11+, no: write apples, pears and plums.")])


# ============================================================ 3. grammar
AGR_SUBJ = {"P": (["The teacher", "My brother", "She", "He", "Our neighbour", "Each of the boys", "Every pupil", "One of the girls", "Nobody"],
                   ["The children", "My friends", "The players", "We", "They", "The twins", "Our neighbours"]),
            "A": (["The dog", "The kitten", "The pony", "Each of the puppies"], ["The puppies", "The ducks", "Our cats"]),
            "T": (["This box", "The tree", "The box of pencils", "The old shed"], ["Those boxes", "The trees", "The windows"])}
AGR_REST = {"P": [("very tired after yesterday's race", "past"), ("in the garden all afternoon", None), ("happy with the result", None), ("late for school yesterday", "past"),
                  ("ready for the trip now", "pres"), ("excited about the holiday", None), ("too noisy last night", "past"), ("in the hall at nine o'clock yesterday", "past")],
            "A": [("hungry after the walk", None), ("too noisy last night", "past"), ("asleep in the basket now", "pres"), ("in the garden all afternoon", None)],
            "T": [("covered in snow last winter", "past"), ("very old", None), ("in the way", None), ("covered in snow now", "pres")]}
REST_HAVE = ["a new bike", "lost the key", "finished the puzzle", "a cold", "seen the film", "a big garden", "eaten all the grapes"]
IRR = [("go", "went", "gone"), ("see", "saw", "seen"), ("eat", "ate", "eaten"), ("write", "wrote", "written"), ("bring", "brought", "brought"),
       ("buy", "bought", "bought"), ("catch", "caught", "caught"), ("teach", "taught", "taught"), ("think", "thought", "thought"),
       ("swim", "swam", "swum"), ("run", "ran", "run"), ("begin", "began", "begun"), ("drink", "drank", "drunk"), ("sing", "sang", "sung"),
       ("ring", "rang", "rung"), ("take", "took", "taken"), ("give", "gave", "given"), ("fall", "fell", "fallen"), ("freeze", "froze", "frozen"),
       ("break", "broke", "broken"), ("choose", "chose", "chosen"), ("speak", "spoke", "spoken"), ("throw", "threw", "thrown"),
       ("grow", "grew", "grown"), ("draw", "drew", "drawn"), ("fly", "flew", "flown"), ("know", "knew", "known"), ("ride", "rode", "ridden"),
       ("hide", "hid", "hidden"), ("bite", "bit", "bitten"), ("tear", "tore", "torn"), ("wear", "wore", "worn"), ("steal", "stole", "stolen"),
       ("forget", "forgot", "forgotten"), ("shake", "shook", "shaken"), ("lay", "laid", "laid"), ("sleep", "slept", "slept"),
       ("keep", "kept", "kept"), ("feel", "felt", "felt"), ("leave", "left", "left"), ("find", "found", "found"), ("hold", "held", "held"),
       ("dig", "dug", "dug"), ("sting", "stung", "stung"), ("swing", "swung", "swung"), ("blow", "blew", "blown"), ("weave", "wove", "woven")]
IRR_OBJ = {"go": "to the seaside", "see": "a deer in the woods", "eat": "all the strawberries", "write": "a letter to Grandma",
           "bring": "a cake to the party", "buy": "a new pair of trainers", "catch": "the ball with one hand", "teach": "the dog a new trick",
           "think": "about the answer for a long time", "swim": "two lengths of the pool", "run": "all the way home", "begin": "a new book",
           "drink": "a glass of milk", "sing": "a song in assembly", "ring": "the bell three times", "take": "the bus into town",
           "give": "the puppy a bath", "fall": "off the wall", "freeze": "the leftover soup", "break": "a plate in the kitchen",
           "choose": "the red jumper", "speak": "to the head teacher", "throw": "the ball over the fence", "grow": "sunflowers in the garden",
           "draw": "a map of the island", "fly": "a kite on the hill", "know": "the answer straight away", "ride": "a pony on the beach",
           "hide": "the presents under the bed", "bite": "into a crunchy apple", "tear": "a hole in the poster", "wear": "a funny hat",
           "steal": "the last biscuit", "forget": "the packed lunch", "shake": "the snow globe", "lay": "the table for dinner",
           "sleep": "in a tent", "keep": "a diary", "feel": "a raindrop on the cheek", "leave": "the umbrella on the train",
           "find": "a shell on the beach", "hold": "the baby rabbit", "dig": "a deep hole", "sting": "the gardener's arm",
           "swing": "on the rope", "blow": "out the candles", "weave": "a basket from reeds"}
STD = [("We ____ playing in the park when it started to rain.", "were", ["was", "is", "be"], "We takes were in Standard English (we were, you were, they were)."),
       ("{N} and I ____ going to the cinema later.", "are", ["is", "am", "be"], "Two people (X and I) take are."),
       ("I ____ my homework before tea.", "did", ["done", "do", "doed"], "Done needs a helper (I have done). On its own, use did."),
       ("You should ____ told me earlier!", "have", ["of", "off", "has"], "'Should have' sounds like 'should of', but of is never correct after should, could or would."),
       ("Can you pass me ____ books on the shelf?", "those", ["them", "they", "these here"], "Them is not a determiner in Standard English: use those books."),
       ("Mum gave the tickets to {N} and ____.", "me", ["I", "myself", "mine"], "Take away '{N} and': Mum gave the tickets to me."),
       ("{N} and ____ built a sandcastle.", "I", ["me", "myself", "mine"], "Take away '{N} and': I built a sandcastle."),
       ("There ____ three cakes left on the plate.", "are", ["is", "was", "be"], "Three cakes is plural, so use are."),
       ("There ____ a spider in the bath!", "is", ["are", "were", "be"], "One spider takes is."),
       ("{N} ____ sweets left.", "doesn't have any", ["don't have no", "don't have any", "doesn't have no"], "One person takes doesn't, and one negative is enough."),
       ("I haven't got ____ money left.", "any", ["no", "none", "nothing"], "Haven't is already negative, so use any, not no."),
       ("The cake was ____ than the biscuits.", "nicer", ["more nicer", "nicest", "more nice"], "Short adjectives add -er; do not add more as well."),
       ("This is the ____ film I have ever seen.", "best", ["bestest", "most best", "goodest"], "Good, better, best is irregular."),
       ("{N} ran ____ than everyone else.", "faster", ["more faster", "fastest", "more fast"], "Short adjectives add -er; do not add more as well."),
       ("She sang ____ at the concert.", "beautifully", ["beautiful", "more beautiful", "beauty"], "To describe how she sang (a verb), use an adverb ending in -ly."),
       ("{N} did the test really ____.", "well", ["good", "goodly", "best"], "Good describes nouns; to say how something was done, use well."),
       ("There were ____ people at the match than last week.", "fewer", ["less", "lesser", "lest"], "Use fewer for things you can count (people) and less for amounts (water)."),
       ("We need ____ sugar in this recipe.", "less", ["fewer", "lesser", "lessen"], "Sugar cannot be counted one by one, so use less."),
       ("Who ____ eaten my sandwich?", "has", ["have", "had of", "haves"], "Who is treated as one person here: who has."),
       ("Each of the pupils ____ a reading book.", "has", ["have", "are having", "were having"], "Each means one at a time, so it takes has."),
       ("Neither of my brothers ____ to swim.", "likes", ["like", "are liking", "were liking"], "Neither means 'not either one', so use likes."),
       ("If I ____ you, I would take an umbrella.", "were", ["was", "am", "be"], "After 'If I…' for something imaginary, formal English uses were."),
       ("The dog, ____ was very muddy, jumped into the bath.", "which", ["who", "what", "whom"], "Use which (or that) for animals and things, who for people."),
       ("The girl ____ won the race is my cousin.", "who", ["which", "what", "whose"], "Use who for people."),
       ("The man ____ car was stolen called the police.", "whose", ["who's", "who", "which"], "Whose shows belonging; who's means who is."),
       ("{N} is taller ____ {M}.", "than", ["then", "that", "as"], "Use than to compare; then is about time."),
       ("We washed the car and ____ we had lunch.", "then", ["than", "that", "them"], "Then tells you when; than is for comparing."),
       ("Between you and ____, I think the film was boring.", "me", ["I", "myself", "mine"], "After a word like between, use me."),
       ("{N} could ____ won if {he} had trained harder.", "have", ["of", "off", "has"], "Could have, never could of."),
       ("Our class ____ been to the castle twice.", "has", ["have", "were", "are"], "A class is one group, so has.")]
CONJ = [("I wanted to play outside, ____ it was pouring with rain.", "but", ["because", "so", "if"], "but shows a contrast"),
        ("{N} was hungry, ____ {he} made a sandwich.", "so", ["but", "although", "unless"], "so shows a result"),
        ("We stayed indoors ____ it was too cold.", "because", ["although", "so", "unless"], "because gives a reason"),
        ("____ it was late, {N} kept reading.", "Although", ["Because", "So", "If"], "although shows that something happened anyway"),
        ("You can't go out ____ you tidy your room.", "unless", ["because", "and", "so"], "unless means 'if not'"),
        ("Wait here ____ I get the car.", "while", ["unless", "although", "so"], "while means 'during the time that'"),
        ("{N} brushed {his} teeth ____ {he} went to bed.", "before", ["unless", "although", "because"], "before tells us the order"),
        ("Take a coat ____ it rains.", "in case", ["unless", "so", "although"], "in case means 'because it might'"),
        ("The road was icy, ____ the bus drove slowly.", "so", ["but", "unless", "although"], "so shows a result"),
        ("{N} enjoyed the trip ____ the long coach journey.", "despite", ["because", "unless", "so"], "despite means 'even though there was'"),
        ("I will help you ____ I finish my lunch.", "after", ["unless", "although", "despite"], "after tells us when"),
        ("{N} was tired ____ {he} had run five miles.", "because", ["although", "unless", "so"], "because gives a reason"),
        ("The film was long, ____ it was very exciting.", "but", ["because", "unless", "so"], "but shows a contrast"),
        ("We can have a picnic ____ the weather is fine.", "if", ["but", "although", "despite"], "if gives a condition"),
        ("{N} stayed calm ____ everyone else panicked.", "while", ["so", "unless", "because of"], "while can show a contrast between two things happening")]


def grammar(G):
    def agree(R, lv):
        typ = R.choice("PPPAT")
        plural = R.random() < 0.5
        s = R.choice(AGR_SUBJ[typ][1 if plural else 0])
        if R.random() < 0.35 and typ == "P":
            rest = R.choice(REST_HAVE)
            good, wr = ("have", ["has", "haves", "having"]) if plural else ("has", ["have", "haves", "had of"])
            e = "<b>%s</b> is %s, so use <b>%s</b>." % (s, "plural" if plural else "singular", good)
            return mcq("Choose the word that completes the sentence: %s <b>____</b> %s." % (s, rest), good, wr, e)
        rest, when = R.choice(AGR_REST[typ])
        past = when == "past" or (when is None and R.random() < 0.5)
        if plural:
            good, wr = ("were", ["was", "is", "be"]) if past else ("are", ["is", "was", "am"])
            e = "<b>%s</b> is plural, so the verb is <b>%s</b>." % (s, good)
        else:
            good, wr = ("was", ["were", "are", "be"]) if past else ("is", ["are", "were", "be"])
            e = "<b>%s</b> is singular (just one), so the verb is <b>%s</b>." % (s, good)
            if s.startswith(("Each", "Every", "One of", "The box", "Nobody")):
                e += " Watch out: the main word is %s, not the plural noun after it." % s.split()[0].lower()
        if when:
            mk_ = re.search(r"yesterday|last night|last winter|now", rest).group(0)
            e += " %s '%s' tell%s us it is in the %s." % ("The words" if " " in mk_ else "The word", mk_, "" if " " in mk_ else "s", "past" if when == "past" else "present")
        return mcq("Choose the word that completes the sentence: %s <b>____</b> %s." % (s, rest), good, wr, e)

    def irr(R, lv):
        v, p, pp = R.choice(IRR)
        n = R.choice(NAMES)
        o = IRR_OBJ[v].replace("the cheek", his(n) + " cheek")
        reg = v + ("d" if v.endswith("e") else "ed")
        if R.random() < 0.5:
            when = R.choice(["Yesterday", "Last week", "On Saturday", "Last summer", "This morning"])
            q = "%s, %s <b>____</b> %s." % (when, n, o)
            good, wr = p, [pp if pp != p else v + "s", reg, v + "ing" if not v.endswith("e") else v[:-1] + "ing", v]
            e = "<b>%s</b> tells us it is in the past, and %s is irregular: %s → <b>%s</b>." % (when, v, v, p)
        else:
            aux = R.choice(["has", "had"])
            q = "%s %s <b>____</b> %s." % (n, aux, o)
            good, wr = pp, [p if p != pp else reg, reg, v, v + "s"]
            e = "After <b>%s</b> we need the past participle: %s, %s, <b>%s</b>." % (aux, v, p, pp)
        return mcq("Choose the correct verb: " + q, good, wr, e)

    def std(R, lv):
        f, a, wr, why = R.choice(STD)
        n, m = R.sample(NAMES, 2)
        q = f.replace("{N}", n).replace("{M}", m).replace("{he}", he(n)).replace("____", "<b>____</b>")
        q = cap(q)
        return mcq("Which word or words complete the sentence in Standard English? " + q, a if not q.startswith("<b>") else cap(a), wr,
                   why.replace("{N}", n) + " Answer: <b>%s</b>." % a)

    def tense(R, lv):
        n = R.choice(NAMES)
        VO = {"walk": "to the shop", "play": "football", "climb": "the tall tree", "paint": "a picture", "watch": "a film",
              "visit": "the museum", "bake": "a cake", "open": "the presents", "carry": "the shopping", "jump": "over the puddle",
              "laugh": "at the clown", "shout": "for help", "clean": "the windows", "plant": "some seeds", "wash": "the car"}
        v = R.choice(sorted(VO))
        o = VO[v]
        p = (v[:-1] + "ied") if v.endswith("y") and v != "play" else (v + "d" if v.endswith("e") else v + "ed")
        ing = v[:-1] + "ing" if v.endswith("e") else v + "ing"
        k = R.random()
        if k < 0.4:
            when = R.choice(["Yesterday", "Last night", "On Saturday", "Last week"])
            good, wr = p, [v, v + "es" if v.endswith("sh") else v + "s", "will " + v]
            e = "<b>%s</b> tells us it already happened, so use the past tense <b>%s</b>." % (when, p)
        elif k < 0.7:
            when = R.choice(["Tomorrow", "Next week", "On Sunday"])
            good, wr = "will " + v, [p, "has " + p, v]
            e = "<b>%s</b> is in the future, so use <b>will %s</b>." % (when, v)
        else:
            when = R.choice(["Right now", "At the moment"])
            good, wr = "is " + ing, [p, "will " + v, "has " + p]
            e = "<b>%s</b> means it is happening now: <b>is %s</b>." % (when, ing)
        return mcq("Choose the verb that fits: %s, %s <b>____</b> %s." % (when, n, o), good, wr, e)

    def conj(R, lv):
        f, a, wr, why = R.choice(CONJ)
        n = R.choice(NAMES)
        q = f.replace("{N}", n).replace("{he}", he(n)).replace("{his}", his(n)).replace("____", "<b>____</b>")
        return mcq("Which word best completes the sentence? " + q, a, wr, "<b>%s</b> fits because %s." % (a, why))

    def odd(R, lv):
        """Which sentence is grammatically correct? (one Standard English, three with mistakes)"""
        f, a, wr, why = R.choice(STD)
        n, m = R.sample(NAMES, 2)
        def fill(x):
            s = f.replace("{N}", n).replace("{M}", m).replace("{he}", he(n)).replace("____", x)
            return cap(s)
        good = fill(a)
        bads = [fill(x) for x in wr]
        return mcq("Which sentence is written correctly in Standard English?", good, bads, why.replace("{N}", n) + " Correct: <b>%s</b>" % good)

    sets = G.sets([(3, agree), (3, irr), (3, std), (2, tense), (2, conj), (2, odd)])
    body = lesson(
        "<p>Grammar questions check that a sentence is written in <b>Standard English</b>.</p>"
        "<ul><li>Make the verb agree with its subject: one dog <b>was</b>, two dogs <b>were</b>.</li>"
        "<li>Keep the same tense, and know irregular verbs: go, <b>went</b>, <b>gone</b>.</li>"
        "<li>Choose the right pronoun: Sam and <b>I</b> went; it was for Sam and <b>me</b>.</li>"
        "<li>Use one negative, not two: I haven't got <b>any</b>.</li></ul>",
        [("Each of the players ____ a shirt. (has / have)", ["The subject is 'each' – one at a time."], "has"),
         ("They have ____ to the park. (went / gone)", ["After 'have' we need the past participle."], "gone")],
        ["Matching the verb to the nearest noun instead of the subject (The box of pencils are…).",
         "Writing 'should of' instead of 'should have'.",
         "Using 'good' instead of 'well' after a verb."])
    return dict(short="Grammar", title="11+ English Grammar: Standard English, Verbs and Conjunctions",
                meta="11+ English grammar practice: 1000 questions on subject–verb agreement, irregular verbs, tenses, pronouns, conjunctions and Standard English, with answers.",
                kb="The verb must agree with its subject",
                ks="Find the subject, check singular or plural, keep the tense steady and use Standard English forms.",
                std="Use Standard English: subject–verb agreement, verb tenses, irregular verbs, pronouns, adverbs and conjunctions",
                body=body, sets=sets,
                faq=[("What is Standard English?", "The form of English used in formal writing and tests. 'We were' is Standard English; 'we was' is not."),
                     ("How do I know whether to say 'I' or 'me'?", "Cover the other person. 'Sam and I went' becomes 'I went'; 'for Sam and me' becomes 'for me'."),
                     ("What is the difference between fewer and less?", "Fewer is for things you can count (fewer apples); less is for amounts (less juice).")])


# ============================================================ 4. word classes
ANIMALS = [("dog", "barked", "loudly angrily suddenly"), ("cat", "purred", "softly happily quietly"), ("horse", "galloped", "quickly proudly eagerly"),
           ("owl", "hooted", "softly suddenly loudly"), ("frog", "croaked", "loudly suddenly happily"), ("lion", "roared", "loudly angrily proudly"),
           ("puppy", "whimpered", "quietly nervously sadly"), ("duck", "quacked", "loudly happily noisily"), ("snake", "slithered", "silently slowly quietly"),
           ("rabbit", "hopped", "quickly nervously happily"), ("fox", "crept", "silently slowly carefully"), ("deer", "leapt", "gracefully quickly suddenly"),
           ("mouse", "scurried", "quickly nervously silently"), ("goat", "climbed", "slowly carefully eagerly"), ("swan", "glided", "gracefully slowly silently"),
           ("pony", "trotted", "happily slowly proudly"), ("hedgehog", "shuffled", "slowly quietly carefully"), ("squirrel", "scampered", "quickly eagerly nervously")]
ADJS = ["old", "tiny", "brown", "sleepy", "clever", "hungry", "young", "nervous", "proud", "little", "huge", "muddy", "grey", "wild"]
PP = [("across", "field"), ("under", "fence"), ("over", "wall"), ("through", "garden"), ("beside", "stream"), ("behind", "hedge"),
      ("along", "path"), ("towards", "barn"), ("around", "pond"), ("into", "meadow"), ("past", "gate"), ("near", "bridge"), ("down", "lane"),
      ("up", "hill"), ("onto", "log")]
SOUND = {"barked", "purred", "hooted", "croaked", "roared", "whimpered", "quacked"}
CL2 = [("because", "it heard a noise"), ("when", "the moon rose"), ("after", "the rain had stopped"), ("while", "the farmer slept"),
       ("before", "night fell"), ("until", "it reached home"), ("as", "the sun set"), ("because", "it was hungry"), ("when", "it saw the dog"),
       ("although", "it was very tired"), ("since", "the gate was open"), ("and", "it disappeared"), ("but", "nobody saw it")]
DETS = ["the", "a", "every", "that", "this", "some", "my", "our"]
PRONS = ["it", "she", "he", "they", "we", "them", "her", "him"]
CLASS = ["noun", "verb", "adjective", "adverb", "preposition", "conjunction", "determiner", "pronoun"]
DUAL = {"light": [("Please <b>light</b> the candles.", "verb"), ("The <b>light</b> was too bright.", "noun"), ("The box was <b>light</b> enough to lift.", "adjective")],
        "fast": [("The cheetah is a <b>fast</b> runner.", "adjective"), ("The cheetah runs <b>fast</b>.", "adverb"), ("The doctor asked him to <b>fast</b> before the test.", "verb")],
        "play": [("We watched a <b>play</b> at the theatre.", "noun"), ("Let's <b>play</b> outside.", "verb")],
        "round": [("The table was <b>round</b>.", "adjective"), ("The runners went <b>round</b> the track.", "preposition"), ("We won the first <b>round</b>.", "noun")],
        "hard": [("The rock was very <b>hard</b>.", "adjective"), ("She worked <b>hard</b> all day.", "adverb")],
        "water": [("Please <b>water</b> the plants.", "verb"), ("The <b>water</b> was freezing.", "noun")],
        "park": [("We walked in the <b>park</b>.", "noun"), ("Dad tried to <b>park</b> the car.", "verb")],
        "after": [("We went home <b>after</b> the match.", "preposition"), ("We went home <b>after</b> the match had finished.", "conjunction")],
        "before": [("Wash your hands <b>before</b> lunch.", "preposition"), ("Wash your hands <b>before</b> you eat.", "conjunction")],
        "that": [("Pass me <b>that</b> book.", "determiner"), ("I want <b>that</b>!", "pronoun"), ("I knew <b>that</b> she was right.", "conjunction")],
        "well": [("You sang <b>well</b>.", "adverb"), ("They drew water from the <b>well</b>.", "noun")],
        "early": [("We caught the <b>early</b> train.", "adjective"), ("We arrived <b>early</b>.", "adverb")],
        "down": [("The ball rolled <b>down</b> the hill.", "preposition"), ("The pillow was full of soft <b>down</b>.", "noun")],
        "near": [("The shop is <b>near</b> the station.", "preposition"), ("They are <b>near</b> neighbours.", "adjective")],
        "kind": [("What <b>kind</b> of dog is it?", "noun"), ("It was a <b>kind</b> thing to do.", "adjective")],
        "this": [("<b>This</b> cake is delicious.", "determiner"), ("<b>This</b> is delicious.", "pronoun")],
        "dream": [("I had a strange <b>dream</b>.", "noun"), ("I often <b>dream</b> about flying.", "verb")],
        "since": [("I have lived here <b>since</b> May.", "preposition"), ("I have been happy <b>since</b> we moved.", "conjunction")]}
DESC = {"noun": "a naming word (a person, place, thing or idea)", "verb": "a doing or being word", "adjective": "describes a noun",
        "adverb": "tells us how, when or where something happens", "preposition": "shows where or when (under, after, across)",
        "conjunction": "joins two parts of a sentence", "determiner": "comes before a noun to say which one or how many",
        "pronoun": "stands in place of a noun (he, it, them)"}


def _wc_sentence(R):
    d1 = R.choice(["The", "A", "That", "This", "My", "Our"])
    a = R.choice(ADJS)
    an, v, advs = R.choice(ANIMALS)
    adv = R.choice(advs.split())
    p, pl = R.choice(PP if v not in SOUND else [x for x in PP if x[0] in ("under", "beside", "behind", "near", "across")])
    d2 = R.choice(["the", "a", "that", "our"])
    toks = [(d1, "determiner"), (a, "adjective"), (an, "noun"), (v, "verb"), (adv, "adverb"), (p, "preposition"), (d2, "determiner"), (pl, "noun")]
    if d1 == "A" and a[0] in "aeiou":
        toks[0] = ("An", "determiner")
    if R.random() < 0.5:
        c, cl = R.choice(CL2)
        toks.append((c, "conjunction"))
        for w in cl.split():
            toks.append((w, "pronoun" if w == "it" else "x"))
    if R.random() < 0.3:
        advt = toks.pop(4)
        toks.insert(0, (cap(advt[0]), "adverb"))
        toks[1] = (toks[1][0].lower(), toks[1][1])
        toks[0] = (toks[0][0], "adverb", ",")
    return toks


def _join(toks, under=None):
    out = []
    for j, t in enumerate(toks):
        w = ("<u>%s</u>" % t[0]) if j == under else t[0]
        out.append(w + (t[2] if len(t) > 2 else ""))
    return " ".join(out) + "."


def word_classes(G):
    def which(R, lv):
        toks = _wc_sentence(R)
        cls = sorted({t[1] for t in toks} - {"x"})
        target = R.choice(cls)
        good = [t[0] for t in toks if t[1] == target]
        ans = R.choice(good)
        others = [t[0] for t in toks if t[1] not in (target, "x") and t[0].lower() != ans.lower()]
        R.shuffle(others)
        s = _join(toks)
        others = [o for o in dict.fromkeys(others) if o.lower() not in [g.lower() for g in good]]
        return mcq("Which word in this sentence is <b>%s</b>? <i>%s</i>" % (("an " if target[0] in "aeiou" else "a ") + target, s), ans, others,
                   "<b>%s</b> is %s – %s." % (ans, ("an " if target[0] in "aeiou" else "a ") + target, DESC[target]))

    def what(R, lv):
        toks = _wc_sentence(R)
        idx = [i for i, t in enumerate(toks) if t[1] != "x"]
        i = R.choice(idx)
        w, c = toks[i][:2]
        s = _join(toks, i)
        wr = R.sample([x for x in CLASS if x != c], 6)
        it = mcq("What word class is the underlined word? %s" % s, c, wr, "<b>%s</b> is %s – %s." % (w, ("an " if c[0] in "aeiou" else "a ") + c, DESC[c]))
        if it:
            it["key"] = str(i)
        return it

    def dual(R, lv):
        w = R.choice(sorted(DUAL))
        uses = DUAL[w]
        s, c = R.choice(uses)
        wr = [x for x in CLASS if x != c]
        R.shuffle(wr)
        other = [u for u in uses if u[1] != c]
        wr = [u[1] for u in other] + wr
        e = "Here <b>%s</b> is %s – %s." % (w, ("an " if c[0] in "aeiou" else "a ") + c, DESC[c])
        if other:
            e += " The same word can be a different class in another sentence: %s (%s)." % (other[0][0], other[0][1])
        return mcq("What word class is the word in bold? %s" % s, c, wr, e)

    def pick_sentence(R, lv):
        allu = [(w, x, c) for w in sorted(DUAL) for x, c in DUAL[w]]
        w, s, c = R.choice(allu)
        others = [u for u in allu if u[2] != c]
        R.shuffle(others)
        wrong = [u[1] for u in others[:3]]
        art = ("an " if c[0] in "aeiou" else "a ") + c
        return mcq("In which sentence is the word in bold %s?" % art, s, wrong,
                   "In '%s' the word <b>%s</b> is %s – %s. In the other sentences the bold word does a different job." % (s, w, art, DESC[c]))

    sets = G.sets([(4, which), (4, what), (2, dual), (1, pick_sentence)])
    body = lesson(
        "<p>Every word in a sentence has a <b>word class</b> (part of speech). Ask what job the word is doing:</p>"
        "<ul>" + "".join("<li><b>%s</b>: %s</li>" % (k, v) for k, v in DESC.items()) + "</ul>"
        "<p>The same word can belong to different classes: <i>light the candle</i> (verb), <i>a bright light</i> (noun), <i>a light bag</i> (adjective).</p>",
        [("The hungry fox crept silently across the garden. Which word is an adverb?", ["Ask how the fox crept.", "Silently tells us how."], "silently"),
         ("We went home after the match. What class is 'after'?", ["It comes before a noun phrase (the match) and shows when."], "preposition")],
        ["Thinking every word ending in -ly is an adverb (friendly and lonely are adjectives).",
         "Calling the, a and every adjectives – they are determiners.",
         "Forgetting that a word's class depends on how it is used."])
    return dict(short="Word Classes", title="11+ English Word Classes: Nouns, Verbs, Adjectives and More",
                meta="11+ English word classes practice: 1000 questions on nouns, verbs, adjectives, adverbs, prepositions, conjunctions, determiners and pronouns, with answers.",
                kb="Ask what job each word does in the sentence",
                ks="Nouns name, verbs do, adjectives describe nouns, adverbs describe verbs, prepositions show where or when.",
                std="Identify nouns, verbs, adjectives, adverbs, prepositions, conjunctions, determiners and pronouns in sentences",
                body=body, sets=sets,
                faq=[("Are all words ending in -ly adverbs?", "No. Friendly, lovely and lonely are adjectives: a friendly dog."),
                     ("What is a determiner?", "A word before a noun that tells you which one or how many: the, a, this, those, every, some, my."),
                     ("How can 'after' be two word classes?", "Before a noun it is a preposition (after lunch). Before a whole clause it is a conjunction (after we had eaten).")])


UNITS = [("spelling", 3, spelling), ("punctuation", 4, punctuation), ("grammar", 5, grammar), ("word-classes", 6, word_classes)]
