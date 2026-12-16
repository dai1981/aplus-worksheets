# -*- coding: utf-8 -*-
"""
English as a foreign language: question generators that are the same for every country.
The English (sentences, choices) is here; the learner's language (instructions, explanations,
translations) comes from a language pack P (for example en_de.P for Germany).

  E = En(R, P)          R = random.Random, P = language pack
  mk = E.ps_3sg()       every method returns a maker: a function that returns one item (or None)

The pack gives:
  P.t(key, **kw)        instruction / explanation strings
  P.word(w)             translation of an English word (vocabulary)
British English (the UK is the model in most European textbooks): colour, favourite, at the weekend, got (past participle).
Apostrophes in English are ’ (U+2019).
"""
import re
from sci_common import item

AP = "’"
BL = "____"
NB = " "

GIRLS = ["Emma", "Lily", "Amy", "Grace", "Chloe", "Sophie", "Lucy", "Mia", "Ella", "Ruby", "Zoe", "Hannah", "Olivia", "Jess", "Kate", "Holly"]
BOYS = ["Tom", "Ben", "Jack", "Sam", "Harry", "Max", "Leo", "Dan", "Oliver", "Jake", "Luke", "Adam", "Ryan", "Joe", "Noah", "Alfie"]
TOWNS = ["London", "Leeds", "York", "Bristol", "Oxford", "Brighton", "Cardiff", "Glasgow", "Manchester", "Liverpool", "Cambridge", "Bath", "Dublin", "Edinburgh"]


def cap(s):
    return s[:1].upper() + s[1:]


def low(s):
    return s if s.startswith(("I ", "I’")) or s == "I" or s in GIRLS + BOYS or s.split(" ")[0] in GIRLS + BOYS else s[:1].lower() + s[1:]


# ------------------------------------------------------------ verbs
IRREG = {
    "be": ("was", "been"), "have": ("had", "had"), "do": ("did", "done"), "go": ("went", "gone"), "come": ("came", "come"),
    "see": ("saw", "seen"), "eat": ("ate", "eaten"), "drink": ("drank", "drunk"), "write": ("wrote", "written"),
    "read": ("read", "read"), "take": ("took", "taken"), "give": ("gave", "given"), "get": ("got", "got"),
    "make": ("made", "made"), "buy": ("bought", "bought"), "bring": ("brought", "brought"), "think": ("thought", "thought"),
    "teach": ("taught", "taught"), "catch": ("caught", "caught"), "fly": ("flew", "flown"), "swim": ("swam", "swum"),
    "run": ("ran", "run"), "sing": ("sang", "sung"), "ring": ("rang", "rung"), "begin": ("began", "begun"),
    "know": ("knew", "known"), "grow": ("grew", "grown"), "throw": ("threw", "thrown"), "draw": ("drew", "drawn"),
    "speak": ("spoke", "spoken"), "break": ("broke", "broken"), "choose": ("chose", "chosen"), "forget": ("forgot", "forgotten"),
    "wear": ("wore", "worn"), "ride": ("rode", "ridden"), "drive": ("drove", "driven"), "fall": ("fell", "fallen"),
    "find": ("found", "found"), "lose": ("lost", "lost"), "leave": ("left", "left"), "meet": ("met", "met"),
    "sleep": ("slept", "slept"), "feel": ("felt", "felt"), "keep": ("kept", "kept"), "send": ("sent", "sent"),
    "spend": ("spent", "spent"), "build": ("built", "built"), "sit": ("sat", "sat"), "stand": ("stood", "stood"),
    "understand": ("understood", "understood"), "tell": ("told", "told"), "sell": ("sold", "sold"), "hear": ("heard", "heard"),
    "say": ("said", "said"), "pay": ("paid", "paid"), "put": ("put", "put"), "cut": ("cut", "cut"), "hit": ("hit", "hit"),
    "win": ("won", "won"), "become": ("became", "become"), "hide": ("hid", "hidden"), "steal": ("stole", "stolen"),
    "wake": ("woke", "woken"), "lend": ("lent", "lent"), "hold": ("held", "held"), "shut": ("shut", "shut"),
    "feed": ("fed", "fed"), "light": ("lit", "lit"), "show": ("showed", "shown"), "blow": ("blew", "blown"),
    "dig": ("dug", "dug"), "lie": ("lay", "lain"), "bite": ("bit", "bitten"), "learn": ("learnt", "learnt"),
    "set": ("set", "set"), "oversleep": ("overslept", "overslept"), "let": ("let", "let"), "upset": ("upset", "upset"),
}
DOUBLE = {"stop", "swim", "run", "sit", "get", "put", "shop", "plan", "travel", "begin", "cut", "hit", "jog", "chat", "drop",
          "hop", "skip", "win", "forget", "prefer", "clap", "rob", "hug", "nod", "dig", "fit", "set", "let", "regret", "admit"}


def s3(v):
    if " " in v:
        a, b = v.split(" ", 1)
        return s3(a) + " " + b
    sp = {"have": "has", "be": "is", "do": "does", "go": "goes"}
    if v in sp:
        return sp[v]
    if re.search(r"(s|x|z|ch|sh|o)$", v):
        return v + "es"
    if re.search(r"[^aeiou]y$", v):
        return v[:-1] + "ies"
    return v + "s"


def ing(v):
    if " " in v:
        a, b = v.split(" ", 1)
        return ing(a) + " " + b
    if v == "be":
        return "being"
    if v.endswith("ie"):
        return v[:-2] + "ying"
    if v.endswith("e") and not v.endswith(("ee", "ye", "oe")) and v not in ("be",):
        return v[:-1] + "ing"
    if v in DOUBLE:
        return v + v[-1] + "ing"
    return v + "ing"


def ed(v):
    if " " in v:
        a, b = v.split(" ", 1)
        return ed(a) + " " + b
    if v.endswith("e"):
        return v + "d"
    if re.search(r"[^aeiou]y$", v):
        return v[:-1] + "ied"
    if v in DOUBLE:
        return v + v[-1] + "ed"
    return v + "ed"


def past(v):
    if " " in v:
        a, b = v.split(" ", 1)
        return past(a) + " " + b
    return IRREG[v][0] if v in IRREG else ed(v)


def pp(v):
    if " " in v:
        a, b = v.split(" ", 1)
        return pp(a) + " " + b
    return IRREG[v][1] if v in IRREG else ed(v)


def bad_s3(v):
    """typical wrong 3rd person forms"""
    a = v.split(" ")[0]
    rest = v[len(a):]
    out = [a + "s" + rest, a + "es" + rest]
    if a.endswith("y"):
        out += [a + "s" + rest if not re.search(r"[aeiou]y$", a) else a[:-1] + "ies" + rest]
    return [x for x in out if x != s3(v)]


def bad_ing(v):
    a = v.split(" ")[0]
    rest = v[len(a):]
    out = [a + "ing" + rest, a + a[-1] + "ing" + rest, a[:-1] + "ing" + rest, a + "eing" + rest]
    if a.endswith("ie"):
        out += [a[:-2] + "iing" + rest, a[:-1] + "ying" + rest]
    if a.endswith("e"):
        out += [a[:-1] + a[-2] + "ing" + rest]
    return [x for x in dict.fromkeys(out) if x != ing(v) and x != v]


def bad_ed(v):
    a = v.split(" ")[0]
    rest = v[len(a):]
    out = [a + "ed" + rest, a + "d" + rest, a + a[-1] + "ed" + rest]
    if a.endswith("y"):
        out += [a + "ed" + rest, a[:-1] + "ied" + rest]
    return [x for x in out if x != ed(v) and x != v]


REGULAR = ["play", "stop", "study", "live", "cry", "plan", "travel", "carry", "watch", "drop", "tidy", "like", "shop", "hurry", "enjoy", "stay",
           "smile", "jog", "chat", "try", "walk", "talk", "clean", "paint", "open", "dance", "arrive", "close", "hope", "love", "move", "marry",
           "worry", "copy", "clap", "hug", "visit", "listen", "wait", "phone", "help", "start", "finish", "want", "need", "cook", "climb", "miss",
           "kiss", "fix", "laugh", "rain", "ask", "answer", "decide", "use", "hate", "share", "prefer", "nod"]


# ------------------------------------------------------------ subjects
# (subject, person) person: 1 = I, 2 = you, 3 = he/she/it, P = we/they/plural
def subjects(R, names=True, pron=True, kids=False):
    out = []
    if pron:
        out += [("I", "1"), ("you", "2"), ("he", "3"), ("she", "3"), ("we", "P"), ("they", "P")]
    if names:
        g, b = R.choice(GIRLS), R.choice(BOYS)
        out += [(g, "3"), (b, "3"), ("my sister", "3"), ("my brother", "3"), ("my friends", "P"), ("%s and %s" % (g, b), "P")]
        if not kids:
            out += [("my parents", "P"), ("our teacher", "3")]
    return out


BE = {"1": "am", "2": "are", "3": "is", "P": "are"}
BE_NEG = {"1": "’m not", "2": "aren’t", "3": "isn’t", "P": "aren’t"}
WAS = {"1": "was", "2": "were", "3": "was", "P": "were"}
HAVE = {"1": "have", "2": "have", "3": "has", "P": "have"}


def vform(v, p):
    return s3(v) if p == "3" else v


def sent(subj, rest):
    return cap(subj) + " " + rest


# ------------------------------------------------------------ verb phrases（sensible with people as subject）
# (verb, complement)
VP_HABIT = [
    ("play", "football after school"), ("play", "the guitar"), ("play", "computer games"), ("play", "tennis on Fridays"),
    ("watch", "TV in the evening"), ("watch", "films at the weekend"), ("go", "to school by bus"), ("go", "swimming on Saturdays"),
    ("go", "to bed at nine"), ("like", "pizza"), ("like", "horror films"), ("love", "animals"), ("read", "comics"),
    ("eat", "cereal for breakfast"), ("drink", "milk in the morning"), ("live", "in a small flat"), ("speak", "three languages"),
    ("help", "in the kitchen"), ("tidy", "the room on Sundays"), ("study", "for tests"), ("do", "homework after lunch"),
    ("have", "lunch at school"), ("get up", "at seven o’clock"), ("wash", "the car on Sundays"), ("finish", "school at half past three"),
    ("carry", "a big bag"), ("ride", "a bike to school"), ("walk", "the dog every day"), ("cook", "dinner on Sundays"),
    ("visit", "Grandma at the weekend"), ("listen", "to music"), ("buy", "sweets at the corner shop"), ("miss", "the bus"),
    ("catch", "the bus at eight"), ("fly", "a kite on windy days"), ("teach", "maths"), ("work", "in a hospital"),
    ("sing", "in a choir"), ("dance", "at parties"), ("draw", "comics"), ("write", "emails to friends"), ("feed", "the cat"),
    ("go", "shopping on Saturdays"), ("hate", "spiders"), ("want", "a new phone"), ("need", "a new pair of shoes"),
    ("cry", "at sad films"), ("worry", "about tests"), ("enjoy", "long walks"), ("brush", "the dog every week"),
    ("fix", "bikes"), ("mix", "colours in art"), ("relax", "on the sofa"), ("hurry", "to school"),
]
VP_NOW = [
    ("play", "football in the park"), ("swim", "in the lake"), ("run", "to the bus stop"), ("read", "a book"),
    ("make", "a cake"), ("sit", "in the garden"), ("write", "an email"), ("watch", "a film"), ("dance", "in the kitchen"),
    ("lie", "on the sofa"), ("shop", "in town"), ("ride", "a horse"), ("talk", "on the phone"), ("sleep", "on the sofa"),
    ("cook", "dinner"), ("wait", "for the bus"), ("take", "photos"), ("clean", "the kitchen"), ("wear", "a red jumper"),
    ("have", "a shower"), ("get", "dressed"), ("plan", "a party"), ("dig", "in the garden"), ("chat", "with friends"),
    ("drive", "to work"), ("carry", "a big box"), ("study", "for a test"), ("fix", "the bike"), ("paint", "a picture"),
    ("jog", "in the park"), ("tidy", "the room"), ("drink", "tea"), ("eat", "lunch"), ("sing", "a song"),
]
# past: (verb, complement)
VP_PAST = [
    ("go", "to the zoo"), ("see", "a great film"), ("eat", "fish and chips"), ("buy", "a new jacket"), ("meet", "some friends"),
    ("visit", "the museum"), ("play", "basketball"), ("watch", "a football match"), ("write", "a letter"), ("read", "a funny book"),
    ("make", "pancakes"), ("take", "the train to London"), ("swim", "in the sea"), ("win", "the match"), ("lose", "the keys"),
    ("find", "a wallet"), ("stop", "at a café"), ("travel", "to Scotland"), ("study", "for the test"), ("carry", "the shopping"),
    ("drop", "a glass"), ("plan", "a party"), ("tidy", "the garage"), ("cook", "dinner"), ("phone", "Grandma"),
    ("bring", "a cake"), ("catch", "a fish"), ("drink", "lemonade"), ("ride", "a horse"), ("sing", "karaoke"),
    ("fly", "to Spain"), ("forget", "the homework"), ("break", "a window"), ("leave", "early"), ("sleep", "badly"),
    ("give", "Grandma a present"), ("send", "a postcard"), ("spend", "all the money"), ("build", "a sandcastle"), ("draw", "a map"),
    ("hear", "a strange noise"), ("tell", "a funny story"), ("sell", "the old bike"), ("wear", "a costume"), ("cry", "a lot"),
    ("hurry", "home"), ("clean", "the windows"), ("paint", "the fence"), ("climb", "a mountain"), ("enjoy", "the concert"),
]
PAST_TIME = ["yesterday", "last week", "last Saturday", "two days ago", "last summer", "on Monday", "last night", "three weeks ago", "in 2019"]

# ------------------------------------------------------------ nouns
# plural: (singular, plural, kind) kind: s, es, ies, ves, irr, same
NOUNS_PL = [
    ("book", "books", "s"), ("pen", "pens", "s"), ("dog", "dogs", "s"), ("cat", "cats", "s"), ("apple", "apples", "s"),
    ("girl", "girls", "s"), ("boy", "boys", "s"), ("day", "days", "s"), ("key", "keys", "s"), ("toy", "toys", "s"),
    ("house", "houses", "s"), ("table", "tables", "s"), ("tree", "trees", "s"), ("horse", "horses", "s"),
    ("bus", "buses", "es"), ("box", "boxes", "es"), ("dress", "dresses", "es"), ("watch", "watches", "es"),
    ("bench", "benches", "es"), ("dish", "dishes", "es"), ("glass", "glasses", "es"), ("brush", "brushes", "es"),
    ("fox", "foxes", "es"), ("class", "classes", "es"), ("tomato", "tomatoes", "es"), ("potato", "potatoes", "es"),
    ("baby", "babies", "ies"), ("city", "cities", "ies"), ("family", "families", "ies"), ("party", "parties", "ies"),
    ("story", "stories", "ies"), ("country", "countries", "ies"), ("lady", "ladies", "ies"), ("cherry", "cherries", "ies"),
    ("knife", "knives", "ves"), ("leaf", "leaves", "ves"), ("wife", "wives", "ves"), ("shelf", "shelves", "ves"),
    ("wolf", "wolves", "ves"), ("half", "halves", "ves"), ("loaf", "loaves", "ves"),
    ("child", "children", "irr"), ("man", "men", "irr"), ("woman", "women", "irr"), ("foot", "feet", "irr"),
    ("tooth", "teeth", "irr"), ("mouse", "mice", "irr"), ("goose", "geese", "irr"),
    ("sheep", "sheep", "same"), ("deer", "deer", "same"),
]


def bad_plural(sg, pl, kind):
    out = []
    if kind in ("s", "es"):
        out = [sg + ("es" if kind == "s" else "s"), sg, sg + "’s"]
    elif kind == "ies":
        out = [sg + "s", sg[:-1] + "ys", sg + "es", sg + "’s"]
    elif kind == "ves":
        out = [sg + "s", re.sub("fe?$", "fs", sg), re.sub("fe?$", "vs", sg), sg + "’s"]
    elif kind == "irr":
        out = [sg + "s", pl + "s", pl + "es", sg + "’s"]
    elif kind == "same":
        out = [sg + "s", sg + "es", sg + "’s"]
    return [x for x in dict.fromkeys(out) if x != pl]


# a / an: (word, article)
ART = [
    ("apple", "an"), ("orange", "an"), ("egg", "an"), ("elephant", "an"), ("umbrella", "an"), ("ice cream", "an"),
    ("hour", "an"), ("idea", "an"), ("old car", "an"), ("English book", "an"), ("animal", "an"), ("onion", "an"),
    ("interesting film", "an"), ("easy test", "an"), ("uncle", "an"), ("email", "an"), ("artist", "an"), ("owl", "an"),
    ("honest man", "an"), ("aunt", "an"),
    ("book", "a"), ("dog", "a"), ("house", "a"), ("university", "a"), ("uniform", "a"), ("horse", "a"),
    ("banana", "a"), ("unicorn", "a"), ("big apple", "a"), ("new idea", "a"), ("European city", "a"), ("useful tip", "a"),
    ("one-way ticket", "a"), ("yellow egg cup", "a"), ("happy child", "a"), ("hat", "a"), ("pencil", "a"), ("hotel", "a"),
]

# ------------------------------------------------------------ adjectives: comparative and superlative
ADJ = {
    "big": ("bigger", "biggest"), "small": ("smaller", "smallest"), "tall": ("taller", "tallest"), "old": ("older", "oldest"),
    "young": ("younger", "youngest"), "fast": ("faster", "fastest"), "slow": ("slower", "slowest"), "long": ("longer", "longest"),
    "short": ("shorter", "shortest"), "cheap": ("cheaper", "cheapest"), "hot": ("hotter", "hottest"), "cold": ("colder", "coldest"),
    "heavy": ("heavier", "heaviest"), "happy": ("happier", "happiest"), "easy": ("easier", "easiest"), "funny": ("funnier", "funniest"),
    "large": ("larger", "largest"), "nice": ("nicer", "nicest"), "thin": ("thinner", "thinnest"), "high": ("higher", "highest"),
    "busy": ("busier", "busiest"), "wet": ("wetter", "wettest"), "dry": ("drier", "driest"), "strong": ("stronger", "strongest"),
    "interesting": ("more interesting", "most interesting"), "expensive": ("more expensive", "most expensive"),
    "beautiful": ("more beautiful", "most beautiful"), "dangerous": ("more dangerous", "most dangerous"),
    "popular": ("more popular", "most popular"), "difficult": ("more difficult", "most difficult"),
    "exciting": ("more exciting", "most exciting"), "comfortable": ("more comfortable", "most comfortable"),
    "good": ("better", "best"), "bad": ("worse", "worst"), "far": ("further", "furthest"),
}


def bad_comp(a):
    c, s = ADJ[a]
    if c.startswith("more "):
        return ["%ser" % a, "%sier" % a[:-1] if a.endswith("y") else a + "er", "more %ser" % a, "most " + a, s]
    if a == "good":
        return ["gooder", "more good", "best", "weller"]
    if a == "bad":
        return ["badder", "more bad", "worst", "badest"]
    if a == "far":
        return ["farer", "more far", "furthest", "farest"]
    out = ["more " + a, s, a + "er" if a + "er" != c else a + a[-1] + "er", "more " + c]
    if a.endswith("y"):
        out.append(a + "er")
    if a.endswith("e"):
        out.append(a + "er")
    return out


def bad_sup(a):
    c, s = ADJ[a]
    if s.startswith("most "):
        return ["%sest" % a, "more " + a, "most %sest" % a, c]
    if a == "good":
        return ["goodest", "most good", "better", "bestest"]
    if a == "bad":
        return ["baddest", "most bad", "worse", "badest"]
    if a == "far":
        return ["farest", "most far", "further", "farthestest"]
    out = ["most " + a, c, a + "est" if a + "est" != s else a + a[-1] + "est", "most " + s]
    if a.endswith("y"):
        out.append(a + "est")
    return out


# true comparisons: (adj, bigger thing, smaller thing)
COMPARE = [
    ("big", "An elephant", "a mouse"), ("big", "London", "Oxford"), ("tall", "A giraffe", "a horse"), ("fast", "A plane", "a train"),
    ("fast", "A cheetah", "a dog"), ("slow", "A snail", "a rabbit"), ("long", "The Nile", "the Thames"), ("hot", "Summer", "spring"),
    ("cold", "Winter", "autumn"), ("heavy", "A car", "a bike"), ("small", "A mouse", "a cat"), ("old", "My grandpa", "my dad"),
    ("young", "My little sister", "me"), ("high", "Mount Everest", "Ben Nevis"), ("expensive", "A car", "a bike"),
    ("dangerous", "A shark", "a goldfish"), ("cheap", "A pen", "a laptop"), ("strong", "An elephant", "a horse"),
    ("busy", "London", "a small village"), ("wet", "Wales", "Spain"), ("short", "February", "March"), ("thin", "A pencil", "a tree"),
    ("comfortable", "A sofa", "a wooden chair"), ("difficult", "A marathon", "a short walk"), ("popular", "Football", "cricket in Germany"),
    ("large", "The Pacific", "the North Sea"), ("dry", "A desert", "a rainforest"), ("long", "A year", "a month"),
]
SUPER = [
    ("big", "The blue whale is", "animal in the world"), ("tall", "The giraffe is", "animal in the world"),
    ("fast", "The cheetah is", "land animal"), ("high", "Mount Everest is", "mountain in the world"),
    ("long", "The Nile is one of", "rivers in the world"), ("cold", "Antarctica is", "place on Earth"),
    ("hot", "July is often", "month of the year in Germany"), ("short", "February is", "month of the year"),
    ("large", "The Pacific is", "ocean"), ("big", "Russia is", "country in the world"), ("good", "This is", "pizza in town"),
    ("bad", "That was", "film I have ever seen"), ("popular", "Football is", "sport in England"),
    ("expensive", "This is", "phone in the shop"), ("old", "My grandma is", "person in our family"),
    ("young", "Lily is", "girl in our class"), ("funny", "Ben tells", "jokes"), ("dangerous", "The box jellyfish is one of", "animals in the sea"),
    ("dry", "The Atacama is", "desert in the world"), ("interesting", "History is", "subject for me"),
    ("easy", "Question 1 is", "question in the test"), ("heavy", "The elephant is", "land animal"),
    ("beautiful", "It is", "beach in Cornwall"), ("busy", "Saturday is", "day in the shop"),
]


class En:
    """English generators. Every method returns a maker."""

    def __init__(self, R, P):
        self.R = R
        self.P = P

    def t(self, k, **kw):
        return self.P.t(k, **kw)

    def mk(self, q, a, wrongs, e, n=3):
        out = []
        al = a.lower().strip()
        for w in wrongs:
            if w is None:
                continue
            wl = w.lower().strip()
            if wl == al or wl in [o.lower() for o in out] or w.strip() == "":
                continue
            out.append(w)
        if len(out) < n:
            return None
        q = q.replace(") ,", "),")
        pool = out[:]
        self.R.shuffle(pool)
        return item(q, a, pool[:n], e)

    def one(self, f):
        """maker from a function"""
        return f

    # ------------------------------------------------------------------ be
    def be(self, kind="aff"):
        R = self.R
        COMP = {"any": ["hungry", "tired", "happy", "at home", "in the garden", "late", "from %s" % R.choice(TOWNS), "in the kitchen",
                        "at school", "ready", "cold", "ill today", "very busy", "on holiday", "in Year 7", "in the park", "good at maths"],
                "sg": ["twelve years old", "my best friend", "a good singer", "eleven", "in the bathroom"],
                "pl": ["good friends", "twins", "in the same class", "fans of Chelsea"]}

        def f():
            subj, p = R.choice(subjects(R, kids=True))
            pool = COMP["any"] + (COMP["sg"] if p in "13" else COMP["pl"] if p == "P" else [])
            c = R.choice(pool)
            if kind == "aff":
                a = BE[p]
                s = "%s %s %s." % (cap(subj), a, c)
                q = self.t("fill") + " %s %s %s." % (cap(subj), BL, c)
                return self.mk(q, a, ["am", "is", "are", "be", "be’s"][:4], self.t("be", subj=subj, form=a, s=s))
            if kind == "neg":
                a = {"1": "am not", "2": "aren’t", "3": "isn’t", "P": "aren’t"}[p]
                s = "%s %s %s." % (cap(subj), a, c)
                q = self.t("fill_neg") + " %s %s %s." % (cap(subj), BL, c)
                return self.mk(q, a, ["isn’t", "aren’t", "am not", "don’t", "not", "doesn’t"], self.t("be_neg", subj=subj, form=a, s=s))
            a = BE[p]
            if subj == "I":
                return None
            s = "%s %s %s?" % (cap(a), low(subj), c)
            q = self.t("fill_q") + " %s %s %s?" % (BL, low(subj), c)
            return self.mk(q, cap(a), ["Am", "Is", "Are", "Do", "Does"], self.t("be_q", subj=subj, form=a, s=s))
        return f

    def be_short(self):
        R = self.R
        C = ["hungry", "tired", "from %s" % R.choice(TOWNS), "at home", "ready", "in Year 7", "happy", "late", "ill", "twelve"]

        def f():
            k = R.randrange(4)
            yes = R.random() < 0.5
            c = R.choice(C)
            if k == 0:
                q, sp, a = "Are you %s?" % c, "I", "am" if yes else "’m not"
            elif k == 1:
                n = R.choice(GIRLS)
                q, sp, a = "Is %s %s?" % (n, c), "she", "is" if yes else "isn’t"
            elif k == 2:
                n = R.choice(BOYS)
                q, sp, a = "Is %s %s?" % (n, c), "he", "is" if yes else "isn’t"
            else:
                q, sp, a = "Are your friends %s?" % c, "they", "are" if yes else "aren’t"
            good = ("Yes, %s %s." % (sp, a)) if yes else ("No, %s%s." % (sp, a) if a.startswith("’") else "No, %s %s." % (sp, a))
            if yes:
                wr = ["Yes, %s %s." % (sp, x) for x in ["am", "is", "are", "do", "does"] if x != a]
            else:
                wr = ["No, %s %s." % (sp, x) for x in ["isn’t", "aren’t", "don’t", "doesn’t", "not"] if x != a] + ["No, %s am not." % sp if sp != "I" else "No, I amn’t."]
            return self.mk(self.t("answer") + " %s – %s" % (q, BL), good, wr, self.t("be_short", s=good))
        return f

    # ------------------------------------------------------------------ have got
    def have_got(self, kind="aff"):
        R = self.R
        OBJ = ["a dog", "a new bike", "two sisters", "a big brother", "blue eyes", "long hair", "a cold", "a guinea pig", "a lot of homework",
               "a tablet", "three cousins", "a garden", "a skateboard", "an old car", "a nice flat", "curly hair", "a headache", "a new phone"]

        def f():
            subj, p = R.choice(subjects(R, kids=True))
            o = R.choice(OBJ)
            if kind == "aff":
                a = "has got" if p == "3" else "have got"
                s = "%s %s %s." % (cap(subj), a, o)
                q = self.t("fill") + " %s %s %s." % (cap(subj), BL, o)
                return self.mk(q, a, ["has got", "have got", "is got", "are got", "have gotten" if a == "has got" else "haves got"], self.t("have_got", subj=subj, form=a, s=s))
            if kind == "neg":
                a = "hasn’t got" if p == "3" else "haven’t got"
                s = "%s %s %s." % (cap(subj), a, o)
                q = self.t("fill_neg") + " %s %s %s." % (cap(subj), BL, o)
                return self.mk(q, a, ["hasn’t got", "haven’t got", "isn’t got", "don’t got", "not got"], self.t("have_got_neg", subj=subj, form=a, s=s))
            if subj == "I":
                return None
            a = "Has" if p == "3" else "Have"
            s = "%s %s got %s?" % (a, low(subj), o)
            q = self.t("fill_q") + " %s %s got %s?" % (BL, low(subj), o)
            return self.mk(q, a, ["Has", "Have", "Is", "Are", "Does"], self.t("have_got_q", subj=subj, form=a.lower(), s=s))
        return f

    # ------------------------------------------------------------------ plural
    def plural(self, kinds=None):
        R = self.R
        rows = [r for r in NOUNS_PL if kinds is None or r[2] in kinds]

        def f():
            sg, pl, k = R.choice(rows)
            q = self.t("plural", w=sg)
            return self.mk(q, pl, bad_plural(sg, pl, k), self.t("plural_" + k, sg=sg, pl=pl))
        return f

    def plural_sent(self, kinds=None):
        R = self.R
        rows = [r for r in NOUNS_PL if kinds is None or r[2] in kinds]

        def f():
            sg, pl, k = R.choice(rows)
            n = R.choice(["two", "three", "four", "five", "six", "ten", "many", "some"])
            q = self.t("fill_plural", w=sg) + " I can see %s %s." % (n, BL)
            return self.mk(q, pl, bad_plural(sg, pl, k), self.t("plural_" + k, sg=sg, pl=pl))
        return f

    # ------------------------------------------------------------------ a / an
    def a_an(self):
        R = self.R

        def f():
            w, art = R.choice(ART)
            others = R.sample([r for r in ART if r[0] != w], 3)
            good = "%s %s" % (art, w)
            wr = ["%s %s" % ("a" if a == "an" else "an", x) for x, a in others]
            q = self.t("a_an_q")
            return self.mk(q, good, wr, self.t("a_an_" + art, w=w, s=good))
        return f

    ART_SENT = [("an", "I eat %s apple every day."), ("an", "She has %s orange in her bag."), ("an", "I had %s egg for breakfast."),
                ("an", "We saw %s elephant at the zoo."), ("an", "Take %s umbrella – it’s raining."), ("an", "Can I have %s ice cream, please?"),
                ("an", "The film lasts %s hour."), ("an", "I’ve got %s idea!"), ("an", "He drives %s old car."), ("an", "This is %s English book."),
                ("an", "A cow is %s animal."), ("an", "She is %s artist."), ("an", "My uncle is %s engineer."), ("an", "I wrote %s email to Grandma."),
                ("an", "Look! There’s %s owl in the tree."), ("an", "It was %s easy test."), ("an", "He is %s honest man."), ("an", "Is there %s Italian café here?"),
                ("a", "I read %s book about dogs."), ("a", "We have %s dog."), ("a", "She lives in %s house near the park."), ("a", "My sister goes to %s university in York."),
                ("a", "We wear %s uniform at school."), ("a", "He has %s horse."), ("a", "I eat %s banana every morning."), ("a", "Paris is %s European city."),
                ("a", "That’s %s useful tip."), ("a", "I found %s one-pound coin."), ("a", "She is %s happy child."), ("a", "He wears %s hat."),
                ("a", "Can I borrow %s pencil?"), ("a", "We stayed in %s hotel."), ("a", "My dad is %s pilot."), ("a", "It’s %s big apple.")]

    def a_an_fill(self):
        R = self.R

        def f():
            art, fr = R.choice(self.ART_SENT)
            good = fr % art
            others = R.sample([r for r in self.ART_SENT if r[1] != fr], 3)
            wr = [o % ("a" if a == "an" else "an") for a, o in others]
            wr[0] = fr % ("a" if art == "an" else "an")
            return self.mk(self.t("which_right"), good, wr, self.t("a_an_" + art, w="", s=good.rstrip(".!")))
        return f

    # ------------------------------------------------------------------ possessive determiners
    def poss_det(self):
        R = self.R
        OWN = [("I", "my"), ("you", "your"), ("he", "his"), ("she", "her"), ("we", "our"), ("they", "their"), ("it", "its")]
        THINGS = ["bike", "bag", "phone", "jacket", "dog", "skateboard", "watch", "computer", "scooter", "tablet"]

        def f():
            k = R.randrange(6)
            g, b = R.choice(GIRLS), R.choice(BOYS)
            th = R.choice(THINGS)
            if k == 0:
                q, a, ex = "%s has got a %s. %s %s is %s." % (g, th, BL, th, R.choice(["new", "red", "old", "blue", "really cool"])), "Her", g
            elif k == 1:
                q, a, ex = "%s has got a %s. %s %s is %s." % (b, th, BL, th, R.choice(["new", "black", "old", "green", "really cool"])), "His", b
            elif k == 2:
                q, a, ex = "%s and %s have got a cat. %s cat is black." % (g, b, BL), "Their", "%s and %s" % (g, b)
            elif k == 3:
                q, a, ex = "We have got a new car. %s car is red." % BL, "Our", "we"
            elif k == 4:
                q, a, ex = "The dog is hungry. %s bowl is empty." % BL, "Its", "the dog"
            else:
                q, a, ex = "I love my family. %s mum is a doctor." % BL, "My", "I"
            wr = [w for w in ["His", "Her", "Their", "Our", "Its", "My", "Your", "She", "He", "It’s", "They"] if w != a]
            if a == "Its":
                wr = ["It’s", "His", "Their", "Her"]
            return self.mk(self.t("fill") + " " + q, a, wr, self.t("poss_det", who=ex, form=a.lower()))
        return f

    def genitive(self):
        R = self.R
        TH = ["bike", "phone", "room", "bag", "dog", "jacket", "book", "computer", "birthday", "shoes"]

        def f():
            k = R.randrange(3)
            th = R.choice(TH)
            if k == 0:
                n = R.choice(GIRLS + BOYS)
                good = "%s%ss %s" % (n, AP, th)
                wr = ["%ss %s" % (n, th), "%s%s %s" % (n, AP, th), "the %s %s%ss" % (th, n, AP), "%s %s" % (n, th)]
                e = self.t("gen_sg", s=good)
            elif k == 1:
                o = R.choice(["my parents", "the girls", "my friends", "the teachers", "the boys"])
                th = R.choice({"my parents": ["car", "house", "garden", "bedroom"], "the girls": ["room", "bikes", "team"], "my friends": ["bikes", "names", "parents"],
                               "the teachers": ["room", "car park", "meeting"], "the boys": ["room", "football", "bikes"]}[o])
                good = "%s%s %s" % (o, AP, th)
                wr = ["%s%ss %s" % (o, AP, th), "%s%s %s" % (o[:-1], AP, th), "%s %s" % (o, th), "the %s of %s%s" % (th, o, AP)]
                e = self.t("gen_pl", s=good)
            else:
                o = R.choice(["the children", "the men", "the women", "the people"])
                th = R.choice({"the children": ["toys", "room", "books", "teacher"], "the men": ["team", "shoes", "changing room"],
                               "the women": ["team", "changing room", "football club"], "the people": ["questions", "ideas", "cars"]}[o])
                good = "%s%ss %s" % (o, AP, th)
                wr = ["%s%s %s" % (o, AP, th), "%ss%s %s" % (o, AP, th), "%s %s" % (o, th), "%ss %s" % (o, th)]
                e = self.t("gen_irr", s=good)
            return self.mk(self.t("a_an_q"), good, wr, e)
        return f

    # ------------------------------------------------------------------ this / that / these / those
    def demonstr(self):
        R = self.R
        SG = ["book", "bag", "jacket", "picture", "house", "bike", "cake", "hat"]
        PL = ["books", "shoes", "apples", "flowers", "trousers", "glasses", "pictures", "boys"]

        def f():
            pl = R.random() < 0.5
            near = R.random() < 0.5
            n = R.choice(PL if pl else SG)
            vb = "are" if pl else "is"
            adj = R.choice(["new", "nice", "old", "expensive", "beautiful", "mine"])
            where = R.choice(["here", "in my hand"]) if near else R.choice(["over there", "on that shelf over there"])
            a = {(False, True): "This", (False, False): "That", (True, True): "These", (True, False): "Those"}[(pl, near)]
            q = self.t("fill") + " %s %s %s %s %s." % (BL, n, where, vb, adj)
            return self.mk(q, a, ["This", "That", "These", "Those"], self.t("demonstr", form=a.lower(), w=n, near=self.t("near") if near else self.t("far"), pl=self.t("plural_w") if pl else self.t("singular_w")))
        return f

    # ------------------------------------------------------------------ simple present
    def ps_3sg(self, verbs=None):
        R = self.R

        def f():
            v, c = R.choice([x for x in VP_HABIT if verbs is None or x[0] in verbs])
            subj, p = R.choice(subjects(R))
            a = vform(v, p)
            q = self.t("fill") + " %s %s (%s) %s." % (cap(subj), BL, v, c)
            s = "%s %s %s." % (cap(subj), a, c)
            wr = ([v, ing(v)] + bad_s3(v)) if p == "3" else [s3(v), ing(v), "is " + ing(v)]
            key = "ps_3sg" if p == "3" else "ps_base"
            return self.mk(q, a, wr, self.t(key, subj=subj, form=a, s=s))
        return f

    def ps_spell(self):
        R = self.R
        VB = ["watch", "go", "do", "fix", "miss", "study", "carry", "cry", "fly", "tidy", "play", "buy", "enjoy", "wash", "kiss",
              "relax", "push", "worry", "hurry", "say", "pay", "teach", "catch", "have", "mix", "brush", "touch", "copy"]

        def f():
            v = R.choice(VB)
            a = s3(v)
            q = self.t("he_form", w=v)
            return self.mk(q, a, bad_s3(v) + [v + "s", v[:-1] + "ies" if v.endswith("y") else v + "es"], self.t("ps_spell", w=v, form=a))
        return f

    def ps_neg(self):
        R = self.R

        def f():
            v, c = R.choice(VP_HABIT)
            if v == "have":
                return None
            subj, p = R.choice(subjects(R))
            a = "doesn’t" if p == "3" else "don’t"
            q = self.t("fill_neg") + " %s %s %s %s." % (cap(subj), BL, v, c)
            s = "%s %s %s %s." % (cap(subj), a, v, c)
            return self.mk(q, a, ["don’t", "doesn’t", "isn’t", "aren’t", "not", "haven’t"], self.t("ps_neg", subj=subj, form=a, s=s))
        return f

    def ps_q(self):
        R = self.R

        def f():
            v, c = R.choice(VP_HABIT)
            subj, p = R.choice([x for x in subjects(R) if x[0] != "I"])
            a = "Does" if p == "3" else "Do"
            q = self.t("fill_q") + " %s %s %s %s?" % (BL, low(subj), v, c)
            s = "%s %s %s %s?" % (a, low(subj), v, c)
            return self.mk(q, a, ["Do", "Does", "Is", "Are", "Has"], self.t("ps_q", subj=subj, form=a, s=s))
        return f

    def ps_short(self):
        R = self.R

        def f():
            v, c = R.choice(VP_HABIT)
            n = R.choice(GIRLS + BOYS)
            pr = "she" if n in GIRLS else "he"
            subj, p = R.choice([(n, "3"), ("you", "2"), ("your parents", "P")])
            yes = R.random() < 0.5
            aux = "Does" if p == "3" else "Do"
            ans_subj = {"3": pr, "2": "I", "P": "they"}[p]
            do = ("does" if p == "3" else "do") if yes else ("doesn’t" if p == "3" else "don’t")
            a = "%s, %s %s." % ("Yes" if yes else "No", ans_subj, do)
            q = self.t("answer") + " %s %s %s %s? – %s" % (aux, low(subj), v, c, BL)
            wr = ["%s, %s %s." % ("Yes" if yes else "No", ans_subj, x) for x in (["is", "do" if p == "3" else "does", s3(v) if yes else "not", "has"] if yes else ["isn’t", "don’t" if p == "3" else "doesn’t", "not", "no"])]
            wr += ["%s, %s %s." % ("Yes" if yes else "No", ans_subj, v)]
            return self.mk(q, a, wr, self.t("ps_short", s=a))
        return f

    def ps_qform(self):
        """Welche Frage ist richtig? 4 questions, one correct"""
        R = self.R

        def f():
            v, c = R.choice(VP_HABIT)
            n = R.choice(GIRLS + BOYS)
            good = "Does %s %s %s?" % (n, v, c)
            wr = ["Does %s %s %s?" % (n, s3(v), c), "Do %s %s %s?" % (n, v, c), "%s %s %s?" % (n, s3(v), c) if R.random() < 0.3 else "Is %s %s %s?" % (n, v, c),
                  "Do %s %s %s?" % (n, s3(v), c)]
            return self.mk(self.t("which_q"), good, wr, self.t("ps_q", subj=n, form="Does", s=good))
        return f

    # ------------------------------------------------------------------ adverbs of frequency
    def freq(self):
        R = self.R
        STATIVE = {"like", "love", "hate", "want", "need", "live", "speak", "teach", "work"}

        def f():
            adv = R.choice(["always", "never"])
            subj, p = R.choice(subjects(R))
            if R.random() < 0.35:
                c = R.choice(["late", "tired after school", "happy at the weekend", "at home on Sundays", "hungry in the morning", "nervous before tests", "on time"])
                be = BE[p]
                good = "%s %s %s %s." % (cap(subj), be, adv, c)
                wr = ["%s %s %s %s." % (cap(subj), adv, be, c), "%s %s %s %s." % (cap(adv), low(subj), be, c), "%s %s %s %s." % (cap(subj), be, c, adv)]
                return self.mk(self.t("which_right"), good, wr, self.t("freq_be", adv=adv, s=good))
            v, c = R.choice([x for x in VP_HABIT if x[0] not in STATIVE])
            vf = vform(v, p)
            vp = vf.split(" ")
            good = "%s %s %s %s." % (cap(subj), adv, vf, c)
            wr = ["%s %s %s %s %s." % (cap(subj), vp[0], adv, " ".join(vp[1:]), c) if len(vp) > 1 else "%s %s %s %s." % (cap(subj), vf, adv, c),
                  "%s %s %s %s." % (cap(subj), vf, c, adv), "%s %s %s %s." % (cap(adv), low(subj), vf, c)]
            wr = [w.replace("  ", " ") for w in wr]
            return self.mk(self.t("which_right"), good, wr, self.t("freq", adv=adv, s=good))
        return f

    # ------------------------------------------------------------------ can
    CAN_FACTS = [("Fish", "swim", True), ("Fish", "walk", False), ("Birds", "fly", True), ("Penguins", "fly", False),
                 ("Penguins", "swim", True), ("Dogs", "bark", True), ("Cats", "talk", False), ("Babies", "drive a car", False),
                 ("Kangaroos", "jump", True), ("Snakes", "climb trees", True), ("Elephants", "fly", False), ("Monkeys", "climb trees", True),
                 ("Parrots", "talk", True), ("Horses", "run fast", True), ("Snails", "run fast", False), ("Ducks", "swim", True),
                 ("Chickens", "fly far", False), ("Bats", "fly", True), ("Cows", "climb trees", False), ("Frogs", "jump", True),
                 ("Ostriches", "fly", False), ("Ostriches", "run fast", True), ("Whales", "walk", False), ("Dolphins", "swim", True)]

    def can_fact(self):
        R = self.R

        def f():
            s, v, yes = R.choice(self.CAN_FACTS)
            a = "can" if yes else "can’t"
            q = self.t("fill_fact") + " %s %s %s." % (s, BL, v)
            return self.mk(q, a, ["can" if not yes else "can’t", "cans", "do", "are", "can to"], self.t("can_fact", s="%s %s %s." % (s, a, v)))
        return f

    def can_form(self):
        R = self.R
        ACT = ["swim", "ride a bike", "play the piano", "speak French", "cook pasta", "dance", "sing", "play chess", "skate", "draw horses", "juggle"]

        def f():
            k = R.randrange(3)
            subj, p = R.choice(subjects(R))
            v = R.choice(ACT)
            if k == 0:
                good = "%s can %s." % (cap(subj), v)
                wr = ["%s cans %s." % (cap(subj), v), "%s can %s." % (cap(subj), s3(v)) if p != "3" or True else None, "%s can to %s." % (cap(subj), v), "%s is can %s." % (cap(subj), v)]
                if wr[1] == good:
                    wr[1] = "%s can %s." % (cap(subj), ing(v))
                return self.mk(self.t("which_right"), good, wr, self.t("can_form", s=good))
            if k == 1:
                if subj == "I":
                    return None
                good = "Can %s %s?" % (low(subj), v)
                wr = ["Do %s can %s?" % (low(subj), v), "%s can %s?" % (cap(subj), v) if R.random() < 0.5 else "Can %s %s?" % (low(subj), ing(v)),
                      "Can %s to %s?" % (low(subj), v), "Does %s can %s?" % (low(subj), v)]
                return self.mk(self.t("which_q"), good, wr, self.t("can_q", s=good))
            pr = R.choice([("you", "I"), ("Lily", "she"), ("Tom", "he"), ("your friends", "they")])
            yes = R.random() < 0.5
            a = "%s, %s %s." % ("Yes" if yes else "No", pr[1], "can" if yes else "can’t")
            q = self.t("answer") + " Can %s %s? – %s" % (pr[0], v, BL)
            wr = ["%s, %s %s." % ("Yes" if yes else "No", pr[1], x) for x in (["do", "is", "cans", "does"] if yes else ["don’t", "isn’t", "not", "doesn’t"])]
            return self.mk(q, a, wr, self.t("can_short", s=a))
        return f

    # ------------------------------------------------------------------ question words
    WH = [
        ("What", "is your name?", "My name is Lily."), ("Where", "do you live?", "In Leeds."), ("How old", "are you?", "I’m eleven."),
        ("When", "is your birthday?", "In May."), ("Who", "is that boy?", "That’s my cousin Sam."), ("What", "is your favourite colour?", "Blue."),
        ("How many", "brothers have you got?", "Two."), ("Where", "is the cat?", "Under the bed."), ("What time", "is it?", "It’s ten o’clock."),
        ("Why", "are you late?", "Because I missed the bus."), ("How", "are you?", "I’m fine, thanks."), ("Whose", "bag is this?", "It’s Emma’s."),
        ("Which", "jacket do you like, the red one or the blue one?", "The red one."), ("How much", "is the T-shirt?", "It’s £8."),
        ("When", "do you get up?", "At seven o’clock."), ("Where", "are my keys?", "On the table."), ("Who", "is your teacher?", "Mr Brown."),
        ("What", "do you do after school?", "I play football."), ("How", "do you get to school?", "By bus."), ("Why", "do you like dogs?", "Because they are friendly."),
        ("How many", "people are in your family?", "Four."), ("What time", "does the film start?", "At half past seven."),
        ("Whose", "shoes are these?", "They’re Tom’s."), ("How much", "are the apples?", "Fifty pence each."), ("Where", "does your aunt work?", "In a hospital."),
        ("When", "do you have maths?", "On Tuesdays."), ("Who", "is your best friend?", "Grace."), ("What", "is the capital of Scotland?", "Edinburgh."),
        ("How", "do you spell your name?", "S-A-M."), ("Which", "subject do you like best?", "Art."), ("How often", "do you go swimming?", "Twice a week."),
        ("How long", "is the film?", "Two hours."), ("What", "colour is your bike?", "Green."), ("Where", "are you from?", "From Ireland."),
        ("How old", "is your grandma?", "She’s seventy."), ("Why", "is she crying?", "Because she is sad."), ("Who", "lives in that house?", "Mrs Smith."),
        ("What", "is your favourite food?", "Pizza."), ("Where", "is the bus stop?", "Next to the bank."), ("When", "does school start?", "At ten to eight."),
        ("Who", "is your favourite singer?", "Taylor Swift."), ("Why", "do you want a dog?", "Because dogs are fun."), ("How", "is the weather today?", "It’s sunny."),
        ("How old", "is your little brother?", "He’s four."), ("How many", "pets have you got?", "Three – two cats and a dog."), ("How much", "is a ticket?", "£5."),
        ("Whose", "phone is this?", "It’s my dad’s."), ("Which", "colour do you like best?", "Green."), ("What time", "do you go to bed?", "At nine o’clock."),
        ("How often", "do you play tennis?", "Every Saturday."), ("How long", "does the lesson last?", "Forty-five minutes."), ("What", "are you doing?", "I’m reading."),
        ("Where", "do your grandparents live?", "In Scotland."), ("When", "is the party?", "On Friday evening."), ("Who", "is the girl with the red hair?", "That’s Ruby."),
        ("Why", "are you so tired?", "Because I went to bed late."), ("How", "do you feel today?", "Much better, thanks."), ("How many", "students are in your class?", "Twenty-six."),
        ("How much", "milk do we need?", "Two litres."), ("Whose", "jacket is on the chair?", "It’s Ben’s."), ("Which", "bus goes to the station?", "The number 7."),
        ("What time", "does the shop close?", "At six."), ("How often", "do you see your cousins?", "Twice a year."), ("How long", "have you lived here?", "For five years."),
        ("What", "does your mum do?", "She’s a nurse."), ("Where", "did you go on holiday?", "To Spain."), ("When", "did you get your dog?", "Last year."),
    ]

    def wh(self):
        R = self.R
        ALL = ["What", "Where", "When", "Who", "Why", "How", "How old", "How many", "How much", "Whose", "Which", "What time", "How often", "How long"]
        CONF = {"What": ["Which", "Where", "Who"], "Where": ["When", "What", "Who"], "When": ["Where", "What time", "How long"],
                "Who": ["Whose", "What", "Which"], "Why": ["What", "How", "When"], "How": ["What", "Who", "Why"],
                "How old": ["How many", "How much", "How long"], "How many": ["How much", "How old", "How often"],
                "How much": ["How many", "How often", "What"], "Whose": ["Who", "Which", "What"], "Which": ["What", "Who", "Whose"],
                "What time": ["When", "How long", "What"], "How often": ["How many", "How long", "When"], "How long": ["How often", "When", "How many"]}

        def f():
            w, rest, ans = R.choice(self.WH)
            q = self.t("fill_wh") + " %s %s – %s" % (BL, rest, ans)
            return self.mk(q, w, CONF[w] + R.sample(ALL, 4), self.t("wh_" + w.lower().replace(" ", "_"), s="%s %s" % (w, rest)))
        return f

    # ------------------------------------------------------------------ prepositions of time
    PT = [("at", "School starts %s eight o’clock."), ("at", "We have lunch %s half past twelve."), ("at", "Owls hunt %s night."),
          ("at", "We often visit Grandma %s the weekend."), ("at", "We open our presents %s Christmas."), ("at", "The shop closes %s six."),
          ("at", "The film starts %s quarter past seven."), ("at", "I’m busy %s the moment."), ("at", "The clock strikes twelve %s midnight."),
          ("at", "We eat our sandwiches %s lunchtime."), ("on", "We have English %s Monday."), ("on", "I play football %s Fridays."),
          ("on", "My party is %s my birthday."), ("on", "Most shops are closed %s Christmas Day."), ("on", "The school trip is %s the 3rd of May."),
          ("on", "We go to the market %s Saturday morning."), ("on", "There are fireworks %s New Year’s Eve."), ("on", "I was born %s 14th June."),
          ("on", "We don’t go to school %s Sundays."), ("on", "The test is %s Tuesday."), ("in", "My birthday is %s July."),
          ("in", "I read the newspaper %s the morning."), ("in", "We watch TV %s the evening."), ("in", "It’s very hot here %s summer."),
          ("in", "It often snows %s winter."), ("in", "My grandpa was born %s 1955."), ("in", "I do my homework %s the afternoon."),
          ("in", "We go skiing %s February."), ("in", "We go camping %s the summer holidays."), ("in", "Flowers grow %s spring."),
          ("at", "My dad gets home %s five o’clock."), ("at", "We get up early %s Easter."), ("at", "The museum opens %s ten."),
          ("at", "Many people go to parties %s New Year."), ("at", "My brother goes to bed %s half past eight."),
          ("on", "We have a maths test %s Thursday."), ("on", "Grandma comes for lunch %s Sundays."), ("on", "The concert is %s Friday evening."),
          ("on", "Valentine’s Day is %s the 14th of February."), ("on", "We play tennis %s Wednesday afternoons."),
          ("in", "The leaves fall %s autumn."), ("in", "Shakespeare died %s 1616."), ("in", "We have long holidays %s August."),
          ("in", "I feel tired %s the evening."), ("in", "The swimming pool is busy %s the summer."), ("in", "Our school was built %s 1990.")]

    def prep_time(self):
        R = self.R

        def f():
            p, fr = R.choice(self.PT)
            q = self.t("fill") + " " + fr % BL
            return self.mk(q, p, ["in", "on", "at", "to", "by"], self.t("pt_" + p, w="", s=fr % p))
        return f

    # ------------------------------------------------------------------ prepositions of place (picture)
    def prep_place(self):
        R = self.R
        import k_pics
        REL = {"behind": "behind", "front": "in front of", "beside": "next to", "above": "above"}

        def f():
            kind = R.choice(["ball", "apple", "duck", "cup", "flower"])
            if R.random() < 0.5:
                rel = R.choice(list(REL))
                svg = k_pics.box_scene_svg(kind, rel)
                a = REL[rel]
                thing = "box"
            else:
                rel = R.choice(["above", "below", "beside"])
                svg = k_pics.table_scene_svg(kind, rel)
                a = {"above": "on", "below": "under", "beside": "next to"}[rel]
                if rel == "above":
                    return None
                thing = "table"
            q = "<div class='qfig'>%s</div>%s Where is the %s? It’s %s the %s." % (self.P.label_svg(svg), self.t("look"), kind, BL, thing)
            return self.mk(q, a, ["in", "on", "under", "behind", "in front of", "next to", "above"], self.t("pp_place", w=a))
        return f

    def prep_place_txt(self):
        R = self.R
        PP = [("in", "The milk is %s the fridge."), ("on", "The picture is %s the wall."), ("under", "The cat is sleeping %s the bed."),
              ("in", "My pencils are %s my pencil case."), ("on", "Your book is %s the desk."), ("between", "The bank is %s the café and the cinema."),
              ("next to", "Sit down %s me."), ("behind", "The garden is %s the house."), ("in front of", "The bus stop is %s the school."),
              ("opposite", "The park is %s the station, on the other side of the road."), ("at", "We are %s the bus stop."),
              ("in", "She lives %s London."), ("on", "The clock is %s the wall."), ("under", "Your shoes are %s the table."),
              ("above", "The lamp hangs %s the table."), ("in", "The children are playing %s the garden."),
              ("on", "The cat is sleeping %s the sofa."), ("under", "I found my sock %s the bed."), ("between", "Ben is sitting %s Emma and Tom."),
              ("behind", "The sun is %s the clouds."), ("in front of", "Let’s meet %s the cinema."), ("next to", "The bakery is %s the bank."),
              ("in", "Put the milk %s the fridge, please."), ("on", "There’s a spider %s the ceiling!"), ("opposite", "The school is %s the church, across the street."),
              ("at", "My mum is %s work."), ("in", "There are 30 students %s my class."), ("under", "The dog is hiding %s the table."),
              ("above", "There’s a mirror %s the sink."), ("behind", "Hide %s the door!")]

        def f():
            a, fr = R.choice(PP)
            q = self.t("fill") + " " + fr % BL
            return self.mk(q, a, ["in", "on", "under", "behind", "between", "next to", "at", "opposite", "above", "to"], self.t("pp_place", w=a))
        return f

    # ------------------------------------------------------------------ present progressive
    def pp_form(self):
        R = self.R

        def f():
            v, c = R.choice(VP_NOW)
            subj, p = R.choice(subjects(R))
            a = "%s %s" % (BE[p], ing(v))
            sig = R.choice(["Look!", "Listen!", "Be quiet!", "Right now", "At the moment", "Shh!"])
            if sig in ("Right now", "At the moment"):
                q = self.t("fill") + " %s %s %s (%s) %s." % (sig, low(subj) if subj != "I" else subj, BL, v, c)
                s = "%s %s %s %s." % (sig, low(subj) if subj != "I" else subj, a, c)
            else:
                q = self.t("fill") + " %s %s %s (%s) %s." % (sig, cap(subj), BL, v, c)
                s = "%s %s %s %s." % (sig, cap(subj), a, c)
            wr = [vform(v, p), "%s %s" % (BE[p], v), ing(v), "%s %s" % ({"1": "is", "2": "is", "3": "are", "P": "is"}[p], ing(v))]
            wr += ["%s %s" % (BE[p], b) for b in bad_ing(v)]
            return self.mk(q, a, wr, self.t("prog", subj=subj, s=s))
        return f

    def ing_spell(self):
        R = self.R
        VB = ["swim", "run", "make", "write", "sit", "lie", "dance", "shop", "get", "come", "take", "ride", "stop", "plan", "die",
              "smile", "travel", "begin", "put", "have", "drive", "cut", "jog", "chat", "hop", "tie", "win"]

        def f():
            v = R.choice(VB)
            return self.mk(self.t("ing_form", w=v), ing(v), bad_ing(v) + [v + "ing", v[:-1] + "ing"], self.t("ing_spell", w=v, form=ing(v)))
        return f

    def pp_neg_q(self):
        R = self.R

        def f():
            v, c = R.choice(VP_NOW)
            subj, p = R.choice([x for x in subjects(R) if x[0] != "I"])
            if R.random() < 0.5:
                a = "%s %s" % (cap(BE[p]), low(subj))
                q = self.t("fill_q") + " %s %s %s now?" % (BL, ing(v), c)
                s = "%s %s %s now?" % (a, ing(v), c)
                wr = ["Do %s" % low(subj), "Does %s" % low(subj), "%s %s" % ("Are" if BE[p] == "is" else "Is", low(subj)), "%s %s" % (cap(low(subj)), BE[p])]
                return self.mk(q, a, wr, self.t("prog_q", s=s))
            a = BE_NEG[p]
            q = self.t("fill_neg") + " %s %s %s %s at the moment." % (cap(subj), BL, ing(v), c)
            s = "%s %s %s %s at the moment." % (cap(subj), a, ing(v), c)
            return self.mk(q, a, ["don’t", "doesn’t", "not", "isn’t" if a != "isn’t" else "aren’t", "aren’t" if a != "aren’t" else "isn’t"], self.t("prog_neg", s=s))
        return f

    def simple_or_prog(self):
        R = self.R
        NOW = ["Look!", "Listen!", "at the moment", "now", "right now", "today", "Be quiet!"]
        HAB = ["every day", "usually", "often", "on Sundays", "never", "every morning", "always", "once a week"]

        def f():
            now = R.random() < 0.5
            subj, p = R.choice(subjects(R))
            if now:
                v, c = R.choice(VP_NOW)
                sig = R.choice(NOW)
                a = "%s %s" % (BE[p], ing(v))
                if sig[-1] == "!":
                    q = "%s %s %s (%s) %s." % (sig, cap(subj), BL, v, c)
                else:
                    q = "%s %s (%s) %s %s." % (cap(subj), BL, v, c, sig)
                e = self.t("sop_now", sig=sig)
            else:
                v, c = R.choice(VP_HABIT)
                sig = R.choice(HAB)
                if re.search(r"every|on [A-Z]|week|day|morning|evening|night|weekend|o’clock|after|before", c):
                    sig = R.choice(["usually", "often", "never", "always"])
                a = vform(v, p)
                if sig in ("usually", "often", "never", "always"):
                    q = "%s %s %s (%s) %s." % (cap(subj), sig, BL, v, c)
                else:
                    q = "%s %s (%s) %s %s." % (cap(subj), BL, v, c, sig)
                e = self.t("sop_hab", sig=sig)
            wr = [vform(v, p), "%s %s" % (BE[p], ing(v)), v if p == "3" else s3(v), ing(v), "%s %s" % (BE[p], v)]
            return self.mk(self.t("fill") + " " + q, a, wr, e)
        return f

    # ------------------------------------------------------------------ simple past
    def was_were(self):
        R = self.R
        C = ["at home yesterday", "in London last week", "very tired last night", "at the cinema on Friday", "ill last week", "late for school yesterday",
             "on holiday in July", "happy with the result", "at a party last Saturday", "in the garden an hour ago", "hungry after the match", "really nervous before the test"]

        def f():
            subj, p = R.choice(subjects(R))
            c = R.choice(C)
            k = R.randrange(3)
            if k == 0:
                a = WAS[p]
                q = self.t("fill") + " %s %s %s." % (cap(subj), BL, c)
                return self.mk(q, a, ["was", "were", "is", "are", "been"], self.t("was_were", subj=subj, form=a, s="%s %s %s." % (cap(subj), a, c)))
            if k == 1:
                a = "wasn’t" if WAS[p] == "was" else "weren’t"
                q = self.t("fill_neg") + " %s %s %s." % (cap(subj), BL, c)
                return self.mk(q, a, ["wasn’t", "weren’t", "didn’t", "isn’t", "aren’t"], self.t("was_were", subj=subj, form=a, s="%s %s %s." % (cap(subj), a, c)))
            if subj == "I":
                return None
            a = cap(WAS[p])
            q = self.t("fill_q") + " %s %s %s?" % (BL, low(subj), c)
            return self.mk(q, a, ["Was", "Were", "Did", "Is", "Are"], self.t("was_were", subj=subj, form=a.lower(), s="%s %s %s?" % (a, low(subj), c)))
        return f

    def past_form(self, irr=None):
        """irr: True only irregular, False only regular, None both"""
        R = self.R

        def f():
            v, c = R.choice([x for x in VP_PAST if irr is None or (x[0] in IRREG) == irr])
            subj, p = R.choice(subjects(R))
            tm = R.choice(PAST_TIME)
            a = past(v)
            if tm.startswith("in ") or R.random() < 0.5:
                q = "%s %s (%s) %s %s." % (cap(subj), BL, v, c, tm)
                s = "%s %s %s %s." % (cap(subj), a, c, tm)
            else:
                q = "%s %s %s (%s) %s." % (cap(tm), low(subj), BL, v, c)
                s = "%s %s %s %s." % (cap(tm), low(subj), a, c)
            if subj == "I" and not q.startswith("I"):
                q = q.replace(" i ", " I ")
                s = s.replace(" i ", " I ")
            wr = [v, vform(v, p), ed(v) if v in IRREG else None, pp(v) if pp(v) != a else None, "did " + v] + (bad_ed(v) if v not in IRREG else [])
            e = self.t("past_irr" if v in IRREG else "past_reg", w=v, form=a, s=s)
            return self.mk(self.t("fill") + " " + q, a, wr, e)
        return f

    def past_of(self, irr=True):
        R = self.R
        BASES = [v for v in IRREG if v not in ("be", "learn", "lie", "light", "read", "put", "cut", "hit", "shut", "let", "set", "upset", "oversleep")] if irr else REGULAR

        def f():
            v = R.choice(BASES)
            a = past(v)
            if irr:
                wr = [ed(v), pp(v) if pp(v) != a else None, v, ed(a) if not a.endswith(("ed", "t", "d")) else None, a + "ed" if a.endswith(("t", "d")) else None]
            else:
                wr = bad_ed(v) + [v, v + "s"]
            return self.mk(self.t("past_of", w=v), a, wr, (self.t("past_irr" if irr else "past_reg", w=v, form=a, s="")).strip())
        return f

    def past_neg_q(self):
        R = self.R

        def f():
            v, c = R.choice(VP_PAST)
            subj, p = R.choice(subjects(R))
            tm = R.choice(PAST_TIME)
            k = R.randrange(3)
            if k == 0:
                q = self.t("fill_neg") + " %s %s %s %s %s." % (cap(subj), BL, v, c, tm)
                s = "%s didn’t %s %s %s." % (cap(subj), v, c, tm)
                return self.mk(q, "didn’t", ["don’t", "doesn’t", "wasn’t", "weren’t", "haven’t"], self.t("past_neg", s=s))
            if k == 1:
                if subj == "I":
                    return None
                q = self.t("fill_q") + " %s %s %s %s %s?" % (BL, low(subj), v, c, tm)
                s = "Did %s %s %s %s?" % (low(subj), v, c, tm)
                return self.mk(q, "Did", ["Do", "Does", "Was", "Were", "Have"], self.t("past_q", s=s))
            n = R.choice(GIRLS + BOYS)
            good = "Did %s %s %s %s?" % (n, v, c, tm)
            wr = ["Did %s %s %s %s?" % (n, past(v), c, tm), "Does %s %s %s %s?" % (n, v, c, tm), "%s did %s %s %s?" % (n, v, c, tm),
                  "Was %s %s %s %s?" % (n, v, c, tm)]
            return self.mk(self.t("which_q"), good, wr, self.t("past_q", s=good))
        return f

    # ------------------------------------------------------------------ some / any, much / many
    def some_any(self):
        R = self.R
        ROWS = [("some", "There are %s apples in the bowl.", "pos"), ("any", "There aren’t %s eggs left.", "neg"), ("any", "Have you got %s pets?", "q"),
                ("some", "I need %s new shoes.", "pos"), ("any", "We haven’t got %s milk.", "neg"), ("some", "Would you like %s tea?", "offer"),
                ("any", "Are there %s good films on TV tonight?", "q"), ("some", "She bought %s bread.", "pos"), ("any", "I didn’t have %s money.", "neg"),
                ("some", "Can I have %s water, please?", "offer"), ("any", "Is there %s cheese in the fridge?", "q"), ("some", "There is %s juice in the glass.", "pos"),
                ("any", "He doesn’t eat %s meat.", "neg"), ("some", "Could you give me %s help?", "offer"), ("any", "Did you take %s photos?", "q"),
                ("some", "We met %s nice people on holiday.", "pos"), ("any", "There aren’t %s shops in our village.", "neg"),
                ("some", "Do you want %s biscuits?", "offer"), ("any", "Have you got %s questions?", "q"), ("some", "I’ve got %s good news.", "pos")]

        def f():
            a, fr, k = R.choice(ROWS)
            q = self.t("fill") + " " + fr % BL
            return self.mk(q, a, ["some", "any", "a", "an", "many"], self.t("sa_" + k, s=fr % a))
        return f

    def much_many(self):
        R = self.R
        C = ["apples", "people", "books", "friends", "cars", "eggs", "children", "students", "photos", "tickets", "potatoes", "questions"]
        U = ["water", "money", "milk", "time", "homework", "sugar", "bread", "juice", "rain", "information", "music", "cheese"]

        def f():
            k = R.randrange(3)
            if k == 0:
                cnt = R.random() < 0.5
                n = R.choice(C if cnt else U)
                a = "many" if cnt else "much"
                q = self.t("fill") + " How %s %s %s there?" % (BL, n, "are" if cnt else "is")
                return self.mk(q, a, ["many", "much", "lot", "a lot", "some"], self.t("mm_count" if cnt else "mm_unc", w=n))
            if k == 1:
                cnt = R.random() < 0.5
                n = R.choice(C if cnt else U)
                a = "many" if cnt else "much"
                q = self.t("fill") + " We haven’t got %s %s." % (BL, n)
                return self.mk(q, a, ["many", "much", "lot", "a few", "a little"], self.t("mm_count" if cnt else "mm_unc", w=n))
            cnt = R.random() < 0.5
            n = R.choice(C if cnt else U)
            q = self.t("fill") + " There %s %s %s here." % ("are" if cnt else "is", BL, n)
            return self.mk(q, "a lot of", ["much", "a lot", "lots", "many of", "much of"], self.t("mm_lot", w=n))
        return f

    def few_little(self):
        R = self.R
        C = ["friends", "apples", "people", "minutes", "eggs", "questions", "days", "books"]
        U = ["money", "time", "milk", "sugar", "water", "luck", "patience", "rain"]

        def f():
            cnt = R.random() < 0.5
            n = R.choice(C if cnt else U)
            pos = R.random() < 0.5
            if pos:
                a = "a few" if cnt else "a little"
                q = self.t("fill") + " I’ve still got %s %s, so it’s OK." % (BL, n)
            else:
                a = "few" if cnt else "little"
                q = self.t("fill") + " Very %s %s came – it was a pity." % (BL, n) if cnt and n == "people" else self.t("fill") + " There %s only %s %s left." % ("are" if cnt else "is", BL, n)
                a = "few" if "Very" in q else ("a few" if cnt else "a little")
            return self.mk(q, a, ["a few", "a little", "few", "little", "much", "many"], self.t("fl_count" if cnt else "fl_unc", w=n))
        return f

    # ------------------------------------------------------------------ comparison
    def comp_form(self):
        R = self.R

        def f():
            a = R.choice(list(ADJ))
            sup = R.random() < 0.4
            if sup:
                return self.mk(self.t("sup_of", w=a), ADJ[a][1], bad_sup(a), self.t("sup_" + self.P.adj_kind(a), w=a, form=ADJ[a][1]))
            return self.mk(self.t("comp_of", w=a), ADJ[a][0], bad_comp(a), self.t("comp_" + self.P.adj_kind(a), w=a, form=ADJ[a][0]))
        return f

    def comp_sent(self):
        R = self.R

        def f():
            if R.random() < 0.55:
                a, x, y = R.choice(COMPARE)
                vb = "are" if x.endswith("s") and x not in ("Wales",) else "is"
                if x in ("My little sister",):
                    vb = "is"
                s = "%s %s %s than %s." % (x, vb, ADJ[a][0], y)
                q = self.t("fill") + " %s %s %s (%s) than %s." % (x, vb, BL, a, y)
                return self.mk(q, ADJ[a][0], bad_comp(a), self.t("comp_" + self.P.adj_kind(a), w=a, form=ADJ[a][0]) + " " + s)
            a, x, y = R.choice(SUPER)
            pre = "the " if not x.endswith(" of") else "the "
            good = ADJ[a][1]
            q = self.t("fill") + " %s %s%s (%s) %s." % (x, pre, BL, a, y)
            return self.mk(q, good, bad_sup(a), self.t("sup_" + self.P.adj_kind(a), w=a, form=good) + " %s %s%s %s." % (x, pre, good, y))
        return f

    def than_as(self):
        R = self.R

        def f():
            k = R.randrange(3)
            if k == 0:
                a, x, y = R.choice(COMPARE)
                q = self.t("fill") + " %s is %s %s %s." % (x, ADJ[a][0], BL, y)
                return self.mk(q, "than", ["then", "as", "like", "that"], self.t("than", s="%s is %s than %s." % (x, ADJ[a][0], y)))
            if k == 1:
                n1, n2 = R.sample(GIRLS + BOYS, 2)
                ad = R.choice(["tall", "old", "fast", "clever", "funny", "strong"])
                q = self.t("fill") + " %s is as %s %s %s." % (n1, ad, BL, n2)
                return self.mk(q, "as", ["than", "like", "then", "so"], self.t("as_as", s="%s is as %s as %s." % (n1, ad, n2)))
            n1, n2 = R.sample(GIRLS + BOYS, 2)
            ad = R.choice(["tall", "old", "fast", "clever"])
            q = self.t("fill") + " %s isn’t as %s %s %s." % (n1, ad, BL, n2)
            return self.mk(q, "as", ["than", "like", "then", "so"], self.t("as_as", s="%s isn’t as %s as %s." % (n1, ad, n2)))
        return f

    # ------------------------------------------------------------------ future
    def going_to(self):
        R = self.R
        PLAN = [("visit", "Grandma next weekend"), ("watch", "a film tonight"), ("buy", "a new bike"), ("play", "tennis tomorrow"),
                ("cook", "pasta for dinner"), ("have", "a party on Saturday"), ("learn", "Spanish next year"), ("travel", "to Italy in August"),
                ("paint", "my room blue"), ("start", "a new hobby"), ("clean", "the car later"), ("stay", "at home this evening")]

        def f():
            v, c = R.choice(PLAN)
            subj, p = R.choice(subjects(R))
            a = "%s going to %s" % (BE[p], v)
            q = self.t("fill") + " %s %s (%s) %s." % (cap(subj), BL, v, c)
            wr = ["going to %s" % v, "%s going %s" % (BE[p], v), "%s go to %s" % (BE[p], v), "%s going to %s" % (BE[p], s3(v)),
                  "%s going to %s" % ({"1": "is", "2": "is", "3": "are", "P": "is"}[p], v), "will going to %s" % v]
            return self.mk(q, a, wr, self.t("going_to", s="%s %s %s." % (cap(subj), a, c)))
        return f

    def going_to_sign(self):
        R = self.R
        ROWS = [("Look at those black clouds!", "It", "rain"), ("Watch out! That glass", "", "fall"), ("He’s running too fast. He", "", "fall"),
                ("The baby is tired. She", "", "cry"), ("Look at the score: 4–0! We", "", "win"), ("The bus is very late. We", "", "miss the train"),
                ("Hurry up! The film", "", "start"), ("Look at that car! It", "", "crash"), ("She has packed her bags. She", "", "leave")]

        def f():
            pre, it, v = R.choice(ROWS)
            subj = it or pre.split(" ")[-1]
            p = "P" if subj in ("We", "They") else "3"
            if it:
                q = "%s %s %s." % (pre, BL, v)
                s = "%s %s %s going to %s." % (pre.replace(" " + it, ""), it, BE[p], v)
                a = "is going to" if p == "3" else "are going to"
                q = "%s %s %s %s." % (pre.replace(" " + it, ""), it, BL, v)
            else:
                a = "%s going to" % BE[p]
                q = "%s %s %s." % (pre, BL, v)
            wr = ["%s going to" % ("is" if p != "3" else "are"), "going to", "%s go to" % BE[p], "%s going" % BE[p]]
            return self.mk(self.t("fill") + " " + q, a, wr, self.t("going_sign"))
        return f

    def will(self):
        R = self.R
        ROWS = [("I think it", "be sunny tomorrow", "pred"), ("Maybe I", "become a doctor one day", "pred"), ("In 2050 people", "live on Mars", "pred"),
                ("Don’t worry, I", "help you", "offer"), ("The phone is ringing. – I", "get it", "spont"), ("I’m sure you", "pass the test", "pred"),
                ("It’s cold. – I", "close the window", "spont"), ("I promise I", "phone you tonight", "promise"), ("Perhaps we", "win the cup this year", "pred"),
                ("I’m hungry. – I", "make you a sandwich", "offer"), ("She probably", "be late", "pred"), ("I", "be fourteen next month", "fact"),
                ("Robots", "do a lot of jobs in the future", "pred"), ("I don’t think he", "come to the party", "pred"), ("I", "carry your bag for you", "offer"),
                ("You look thirsty. – I", "get you some water", "offer"), ("I’m sure your team", "win the match", "pred"), ("Next year my sister", "be eighteen", "fact"),
                ("We’ve run out of milk. – I", "buy some on the way home", "spont"), ("Don’t worry, I", "tell anyone", "promise_neg"), ("Probably it", "snow at Christmas", "pred"),
                ("I think Lisa", "like this present", "pred"), ("That’s heavy. – I", "help you with it", "offer"), ("I", "send you a postcard from Spain", "promise"),
                ("In the future cars", "drive themselves", "pred"), ("The match is cancelled? Then I", "stay at home", "spont")]

        def f():
            pre, v, k = R.choice(ROWS)
            neg = (R.random() < 0.25 and k == "pred" and "think" not in pre) or k == "promise_neg"
            if k == "promise_neg":
                k = "promise"
            a = "won’t" if neg else "will"
            q = self.t("fill") + " %s %s %s." % (pre, BL, v)
            return self.mk(q, a, (["will", "don’t", "isn’t", "not will"] if neg else ["won’t", "is", "going", "am", "wills", "does"]), self.t("will_" + k, s="%s %s %s." % (pre, a, v)))
        return f

    def future_mix(self):
        R = self.R
        ROWS = [("Look at the sky! It %s.", "is going to rain", ["will rain", "rains", "is raining"], "going_sign"),
                ("I’m meeting Tom at six. We %s to the cinema.", "are going", ["will go", "go", "went"], "fut_arr"),
                ("I think robots %s our homework one day.", "will do", ["are doing", "do", "did"], "will_pred"),
                ("The train %s at 8.15 tomorrow morning.", "leaves", ["is leaving now", "left", "has left"], "fut_timetable"),
                ("A: The bag is so heavy. B: I %s it for you.", "will carry", ["am carrying", "carry", "carried"], "will_offer"),
                ("We have bought the tickets. We %s Paris in May.", "are going to visit", ["will be visit", "visit yesterday", "visited"], "going_to"),
                ("School %s at 8 o’clock on Monday.", "starts", ["started", "is start", "will starting"], "fut_timetable"),
                ("I’m sure she %s the race.", "will win", ["is winning yesterday", "wins yesterday", "won next week"], "will_pred"),
                ("What %s next summer? – We’re going camping.", "are you doing", ["did you do", "have you done", "you do"], "fut_arr"),
                ("Hurry up! The film %s in five minutes.", "starts", ["started", "has started", "starting"], "fut_timetable"),
                ("I promise I %s you tomorrow.", "will call", ["called", "am calling yesterday", "have called"], "will_promise"),
                ("Careful! You %s that vase!", "are going to break", ["broke", "have broken", "break yesterday"], "going_sign")]

        def f():
            fr, a, wr, k = R.choice(ROWS)
            q = self.t("fill") + " " + fr % BL
            return self.mk(q, a, wr, self.t(k, s=fr % a))
        return f

    # ------------------------------------------------------------------ pronouns
    def obj_pron(self):
        R = self.R
        SUBJ = [("I", "me"), ("you", "you"), ("he", "him"), ("she", "her"), ("it", "it"), ("we", "us"), ("they", "them")]

        def f():
            k = R.randrange(6)
            g, b = R.choice(GIRLS), R.choice(BOYS)
            rows = [("I like %s. I often phone %s." % (g, BL), "her", g), ("%s is my friend. I play with %s every day." % (b, BL), "him", b),
                    ("Where are my keys? I can’t find %s." % BL, "them", "my keys"), ("We’re lost. Can you help %s?" % BL, "us", "we"),
                    ("I’m hungry. Can you give %s an apple?" % BL, "me", "I"), ("That film is great. Have you seen %s?" % BL, "it", "that film"),
                    ("Mr Brown is our teacher. We like %s a lot." % BL, "him", "Mr Brown"), ("My grandparents live in York. We visit %s at Easter." % BL, "them", "my grandparents"),
                    ("Lisa, this present is for %s!" % BL, "you", "you"), ("This is my cat. I feed %s twice a day." % BL, "it", "my cat"),
                    ("%s and I are friends. Our teacher sometimes sits next to %s." % (g, BL), "us", "%s and I" % g)]
            q, a, w = R.choice(rows)
            return self.mk(self.t("fill") + " " + q, a, ["he", "she", "they", "him", "her", "them", "us", "we", "me", "I", "it", "its"], self.t("obj_pron", w=w, form=a))
        return f

    def poss_pron(self):
        R = self.R
        ROWS = [("I", "mine", "my"), ("you", "yours", "your"), ("he", "his", "his"), ("she", "hers", "her"), ("we", "ours", "our"), ("they", "theirs", "their")]
        TH = ["bag", "pen", "jacket", "bike", "ball", "umbrella", "book", "phone"]

        def f():
            s, a, d = R.choice(ROWS)
            th = R.choice(TH)
            q = self.t("fill") + " Is this your %s? – Yes, it’s %s. (%s)" % (th, BL, s)
            wr = {"mine": ["my", "mines", "me"], "yours": ["your", "your’s", "you"], "his": ["him", "he", "he’s"], "hers": ["her", "her’s", "she"],
                  "ours": ["our", "our’s", "us"], "theirs": ["their", "their’s", "them"]}[a]
            return self.mk(q, a, wr, self.t("poss_pron", form=a, det=d, w=th))
        return f

    def reflexive(self):
        R = self.R
        ROWS = [("I", "myself", "I cut %s with a knife."), ("you", "yourself", "Did you hurt %s?"), ("he", "himself", "He taught %s to play the guitar."),
                ("she", "herself", "She looked at %s in the mirror."), ("we", "ourselves", "We enjoyed %s at the party."),
                ("they", "themselves", "They built the house %s."), ("it", "itself", "The cat is washing %s."), ("you (Plural)", "yourselves", "Help %s to some cake, children!"),
                ("he", "himself", "Tom made the cake %s."), ("she", "herself", "Lucy fell and hurt %s."), ("I", "myself", "I taught %s to swim."),
                ("we", "ourselves", "We painted the room %s."), ("they", "themselves", "The children dressed %s."), ("you", "yourself", "Be careful! Don’t cut %s!"),
                ("he", "himself", "Ben introduced %s to the class."), ("she", "herself", "Emma bought %s a new dress."), ("I", "myself", "I often talk to %s."),
                ("they", "themselves", "My parents enjoyed %s on holiday."), ("he", "himself", "He looked at %s in the shop window."),
                ("we", "ourselves", "We made %s some sandwiches."), ("she", "herself", "She taught %s French."), ("I", "myself", "I can do it %s, thank you."),
                ("you (Plural)", "yourselves", "Did you enjoy %s, children?"), ("they", "themselves", "The twins can dress %s now."), ("it", "itself", "The robot can turn %s off."),
                ("he", "himself", "Did he hurt %s when he fell?"), ("she", "herself", "My sister bought %s a new phone."), ("you", "yourself", "Look after %s!"),
                ("we", "ourselves", "We built the treehouse %s.")]

        def f():
            s, a, fr = R.choice(ROWS)
            q = self.t("fill") + " " + fr % BL
            wr = ["himself", "herself", "themselves", "myself", "ourselves", "yourself", "hisself", "theirselves", "yourselfs", "itself"]
            return self.mk(q, a, wr, self.t("reflex", form=a, s=fr % a))
        return f

    # ------------------------------------------------------------------ present perfect
    PP_VP = [("see", "that film"), ("eat", "sushi"), ("be", "to London"), ("read", "this book"), ("visit", "Scotland"), ("lose", "the keys"),
             ("finish", "the homework"), ("buy", "a new phone"), ("write", "the email"), ("break", "a window"), ("meet", "a famous person"),
             ("fly", "in a helicopter"), ("try", "Indian food"), ("win", "a prize"), ("ride", "a camel"), ("forget", "the password"),
             ("clean", "the kitchen"), ("make", "a cake"), ("drink", "coconut milk"), ("swim", "in the sea"), ("take", "the dog out"),
             ("find", "the remote control"), ("do", "the shopping"), ("go", "home"), ("speak", "to the head teacher"), ("leave", "the party"),
             ("travel", "by plane"), ("watch", "that series"), ("cook", "dinner"), ("study", "French")]

    def presperf_form(self):
        R = self.R

        def f():
            v, c = R.choice(self.PP_VP)
            subj, p = R.choice(subjects(R))
            a = "%s %s" % (HAVE[p], pp(v))
            if v == "be" and c == "to London":
                pass
            sig = R.choice(["already", "just", "", "", "never"])
            if sig:
                a = "%s %s %s" % (HAVE[p], sig, pp(v))
            q = self.t("fill") + " %s %s (%s%s) %s." % (cap(subj), BL, (sig + ", ") if sig else "", v, c)
            s = "%s %s %s." % (cap(subj), a, c)
            hv = HAVE[p]
            other = "has" if hv == "have" else "have"
            wr = ["%s %s%s" % (hv, (sig + " ") if sig else "", past(v)) if past(v) != pp(v) else "%s %s%s" % (hv, (sig + " ") if sig else "", v),
                  "%s %s%s" % (other, (sig + " ") if sig else "", pp(v)), ("%s " % sig if sig else "") + past(v), "%s %s%s" % ("is", (sig + " ") if sig else "", pp(v)),
                  "%s %s%s" % (hv, (sig + " ") if sig else "", ed(v) if v in IRREG else v)]
            return self.mk(q, a, wr, self.t("presperf", s=s, form=pp(v), w=v))
        return f

    def pp_of(self):
        R = self.R

        def f():
            v = R.choice([x for x in IRREG if x not in ("be", "learn", "lie", "light", "read", "put", "cut", "hit", "shut", "let", "set", "upset", "oversleep")])
            a = pp(v)
            single = re.sub(r"([bcdfglmnprstz])\1en$", r"\1en", a)
            wr = [past(v) if past(v) != a else None, ed(v), v if v != a else None, single if single != a else None, v + "en" if v + "en" != a else None, past(v) + "en" if past(v) != a else None]
            return self.mk(self.t("pp_of", w=v), a, wr, self.t("pp_irr", w=v, p=past(v), form=a))
        return f

    def since_for(self):
        R = self.R
        SINCE = ["2019", "last summer", "Monday", "I was six", "8 o’clock", "Christmas", "January", "my last birthday", "the beginning of the year", "breakfast"]
        FOR = ["three years", "two weeks", "a long time", "ten minutes", "six months", "ages", "a few days", "an hour", "two hours", "a week"]
        FR = [("I have lived here %s %s.", "have lived"), ("She has known him %s %s.", "has known"), ("We have had our dog %s %s.", "have had"),
              ("He has been ill %s %s.", "has been"), ("They have been friends %s %s.", "have been"), ("I haven’t seen her %s %s.", "haven’t seen"),
              ("It has rained %s %s.", "has rained"), ("Tom has played the drums %s %s.", "has played")]

        def f():
            fr, _ = R.choice(FR)
            sn = R.random() < 0.5
            x = R.choice(SINCE if sn else FOR)
            if "rained" in fr and x in ("I was six", "2019", "three years", "six months", "last summer", "January", "my last birthday", "the beginning of the year", "Christmas", "ages", "a few days"):
                return None
            a = "since" if sn else "for"
            q = self.t("fill") + " " + fr % (BL, x)
            return self.mk(q, a, ["since", "for", "ago", "from", "during", "in"], self.t("since" if sn else "for", w=x, s=fr % (a, x)))
        return f

    def ever_never(self):
        R = self.R
        ROWS = [("Have you %s been to Paris?", "ever", "ever"), ("I have %s been to Paris. I’d love to go!", "never", "never"),
                ("I have %s finished my homework. Can I go out now?", "already", "already"), ("Have you finished your homework %s?", "yet", "yet_q"),
                ("I haven’t had lunch %s.", "yet", "yet_neg"), ("She has %s left – you missed her by a minute.", "just", "just"),
                ("Has Tom %s ridden a horse?", "ever", "ever"), ("We have %s seen this film – let’s watch another one.", "already", "already"),
                ("He has %s eaten sushi. He doesn’t like fish.", "never", "never"), ("The bus hasn’t come %s.", "yet", "yet_neg"),
                ("I’ve %s heard the news. It’s great!", "just", "just"), ("Have they arrived %s?", "yet", "yet_q"),
                ("Has she %s met a famous person?", "ever", "ever"), ("They have %s bought the tickets. They did it last week.", "already", "already"),
                ("My grandma has %s used a smartphone.", "never", "never"), ("Look! It has %s started to snow.", "just", "just")]

        def f():
            fr, a, k = R.choice(ROWS)
            q = self.t("fill") + " " + fr % BL
            return self.mk(q, a, ["ever", "never", "already", "yet", "just", "since"], self.t("adv_" + k, s=fr % a))
        return f

    def pp_or_past(self):
        R = self.R

        def f():
            v, c = R.choice([x for x in self.PP_VP if x[0] not in ("be",)])
            subj, p = R.choice(subjects(R))
            if R.random() < 0.5:
                tm = R.choice(["yesterday", "last week", "two days ago", "in 2020", "last Sunday", "when I was ten"])
                a = past(v)
                q = "%s %s (%s) %s %s." % (cap(subj), BL, v, c, tm)
                e = self.t("pop_past", sig=tm)
                wr = ["%s %s" % (HAVE[p], pp(v)), "%s %s" % ("has" if HAVE[p] == "have" else "have", pp(v)), v if p != "3" else s3(v), "did " + v]
            else:
                tm = R.choice(["already", "never", "just", "ever"])
                a = "%s %s %s" % (HAVE[p], tm, pp(v))
                if tm == "ever":
                    return None
                q = "%s %s (%s, %s) %s." % (cap(subj), BL, tm, v, c)
                e = self.t("pop_perf", sig=tm)
                wr = ["%s %s" % (tm, past(v)), "%s %s %s" % ("has" if HAVE[p] == "have" else "have", tm, pp(v)), "%s %s %s" % (HAVE[p], tm, past(v)) if past(v) != pp(v) else "%s %s" % (tm, v), "%s %s" % (tm, vform(v, p))]
            return self.mk(self.t("fill") + " " + q, a, wr, e)
        return f

    def pp_progressive(self):
        R = self.R
        ROWS = [("wait", "for the bus", "twenty minutes"), ("play", "tennis", "two hours"), ("learn", "English", "four years"), ("rain", "", "three days"),
                ("work", "on this project", "a week"), ("live", "in Bristol", "2018"), ("watch", "TV", "this morning"), ("run", "", "an hour"),
                ("study", "for the exam", "Monday"), ("cook", "", "6 o’clock"), ("practise", "the piano", "years"), ("talk", "on the phone", "lunchtime")]

        def f():
            v, c, x = R.choice(ROWS)
            subj, p = R.choice([s for s in subjects(R) if not (v == "rain")] if v != "rain" else [("It", "3")])
            sf = "since" if x[0].isdigit() or x in ("this morning", "Monday", "lunchtime", "6 o’clock") else "for"
            a = "%s been %s" % (HAVE[p], ing(v))
            q = self.t("fill") + " %s %s (%s) %s %s %s." % (cap(subj), BL, v, c, sf, x) if c else self.t("fill") + " %s %s (%s) %s %s." % (cap(subj), BL, v, sf, x)
            q = q.replace("  ", " ")
            wr = ["%s %s" % (HAVE[p], pp(v)) if R.random() < 0.3 else "%s been %s" % ("has" if HAVE[p] == "have" else "have", ing(v)), "%s %s" % (BE[p], ing(v)), "%s been %s" % (BE[p], ing(v)),
                  "%s %s %s" % (HAVE[p], "being", ing(v)), "was %s" % ing(v)]
            return self.mk(q, a, wr, self.t("ppp", form=a))
        return f

    # ------------------------------------------------------------------ past progressive
    def past_prog(self):
        R = self.R
        LONG = [("watch", "TV"), ("read", "a book"), ("have", "dinner"), ("walk", "home"), ("sleep", ""), ("do", "homework"), ("cook", "lunch"),
                ("play", "football"), ("wait", "for the bus"), ("talk", "to Emma"), ("ride", "my bike"), ("take", "a shower")]
        SHORT = ["the phone rang", "it started to rain", "the lights went out", "my friend arrived", "I heard a noise", "someone knocked at the door", "the dog barked", "I saw an accident"]

        def f():
            v, c = R.choice(LONG)
            subj, p = R.choice(subjects(R, kids=True))
            sh = R.choice(SHORT)
            a = "%s %s" % (WAS[p], ing(v))
            body = ("%s %s (%s) %s when %s." % (cap(subj), BL, v, c, sh)).replace("  ", " ")
            if R.random() < 0.3:
                body = ("While %s %s (%s) %s, %s." % (low(subj) if subj != "I" else "I", BL, v, c, sh)).replace("  ", " ")
            wr = [past(v), "%s %s" % ("were" if WAS[p] == "was" else "was", ing(v)), "%s %s" % (BE[p], ing(v)), "%s %s" % (WAS[p], v), ing(v)]
            return self.mk(self.t("fill") + " " + body, a, wr, self.t("past_prog", s=body.replace(BL + " (%s)" % v, a)))
        return f

    def when_while(self):
        R = self.R
        ROWS = [("I was reading %s the phone rang.", "when"), ("%s I was cooking, my brother was laying the table.", "While"),
                ("She fell asleep %s she was watching TV.", "while"), ("%s we arrived, the film had started.", "When"),
                ("It started to rain %s we were playing tennis.", "while"), ("I was walking home %s I saw the accident.", "when"),
                ("%s Dad was sleeping, we made him a cake.", "While"), ("He broke his leg %s he was skiing.", "while"),
                ("We were having breakfast %s the postman came.", "when"), ("%s I opened the door, the cat ran out.", "When")]

        def f():
            fr, a = R.choice(ROWS)
            ch = ["when", "while", "during", "as soon"] if a.islower() else ["When", "While", "During", "Since"]
            return self.mk(self.t("fill") + " " + fr % BL, a, ch, self.t("when_while_" + a.lower(), s=fr % a))
        return f

    # ------------------------------------------------------------------ conditionals
    IF1 = [("rain", "stay at home", "it", "we"), ("hurry", "catch the bus", "you", "you"), ("study", "pass the test", "she", "she"),
           ("be late", "miss the start", "we", "we"), ("have time", "help you", "I", "I"), ("eat too much", "feel sick", "he", "he"),
           ("ask him", "help you", "you", "he"), ("be sunny", "go to the beach", "it", "we"), ("not hurry", "be late", "you", "you"),
           ("find my phone", "call you", "I", "I"), ("practise", "get better", "they", "they"), ("go to bed late", "be tired tomorrow", "I", "I"),
           ("snow", "build a snowman", "it", "we"), ("miss the bus", "walk to school", "I", "I"), ("feel better", "come to the party", "she", "she"),
           ("win the match", "celebrate", "they", "they"), ("not water the plants", "die", "you", "they"), ("leave now", "arrive on time", "we", "we"),
           ("touch the plate", "burn your fingers", "you", "you"), ("save money", "buy a new bike", "he", "he"), ("be hungry", "make a sandwich", "you", "I"),
           ("need help", "ask the teacher", "I", "I"), ("rain tomorrow", "go to the museum", "it", "we"), ("lose the key", "be in trouble", "she", "she"),
           ("work hard", "get good marks", "you", "you"), ("ask nicely", "lend you his bike", "you", "he"), ("not take a coat", "get cold", "you", "you")]

    def if1(self):
        R = self.R

        def f():
            c, m, s1, s2 = R.choice(self.IF1)
            p1 = {"I": "1", "you": "2", "we": "P", "they": "P"}.get(s1, "3")
            if c.startswith("not "):
                cv = ("don’t " if p1 != "3" else "doesn’t ") + c[4:]
            elif c.startswith("be "):
                cv = BE[p1] + c[2:]
            else:
                cv = vform(c.split(" ")[0], p1) + c[len(c.split(" ")[0]):]
            if R.random() < 0.5:
                q = "If %s %s (%s), %s will %s." % (s1, BL, c, s2, m)
                a = cv
                wr = ["will " + c.replace("not ", "not "), "would " + c, past(c.split(" ")[0]) + c[len(c.split(" ")[0]):], c if c != cv else "will be"]
                e = self.t("if1_if", s="If %s %s, %s will %s." % (s1, cv, s2, m))
            else:
                q = "If %s %s, %s %s (%s)." % (s1, cv, s2, BL, m)
                a = "will " + m
                wr = [m if s2 != "he" and s2 != "she" else s3(m.split(" ")[0]) + m[len(m.split(" ")[0]):], "would " + m, "would have " + pp(m.split(" ")[0]) + m[len(m.split(" ")[0]):], "will " + s3(m.split(" ")[0]) + m[len(m.split(" ")[0]):]]
                e = self.t("if1_main", s="If %s %s, %s will %s." % (s1, cv, s2, m))
            return self.mk(self.t("fill") + " " + q, a, wr, e)
        return f

    IF2 = [("have", "more money", "buy a new bike", "I", "I"), ("be", "rich", "travel around the world", "I", "I"), ("live", "near the sea", "go swimming every day", "we", "we"),
           ("know", "the answer", "tell you", "I", "I"), ("have", "a dog", "walk it every day", "she", "she"), ("speak", "Chinese", "get a job in Beijing", "he", "he"),
           ("win", "the lottery", "buy a big house", "they", "they"), ("be", "you", "say sorry", "I", "I"), ("can", "fly", "visit you every weekend", "I", "I"),
           ("not have", "so much homework", "come to the party", "I", "I"), ("study", "harder", "get better marks", "you", "you"), ("live", "in London", "visit museums every week", "I", "I"),
           ("have", "a car", "drive to school", "my mum", "she"), ("be", "older", "go to concerts alone", "I", "I"), ("know", "her number", "call her", "we", "we"),
           ("find", "a wallet", "take it to the police", "I", "I"), ("go", "to bed earlier", "be less tired", "you", "you"), ("speak", "English better", "travel more", "they", "they"),
           ("have", "wings", "fly to school", "I", "I"), ("meet", "the King", "ask him a lot of questions", "I", "I"), ("eat", "more vegetables", "feel healthier", "he", "he"),
           ("be", "the head teacher", "change the school rules", "I", "I"), ("get", "up earlier", "have time for breakfast", "you", "you"), ("live", "on an island", "go fishing every day", "we", "we"),
           ("not live", "so far away", "visit us more often", "my grandparents", "they")]

    def if2(self):
        R = self.R

        def f():
            v, o, m, s1, s2 = R.choice(self.IF2)
            if v == "be":
                cv = "were"
            elif v == "can":
                cv = "could"
            elif v.startswith("not "):
                cv = "didn’t " + v[4:]
            else:
                cv = past(v)
            mv = m.split(" ")[0]
            if R.random() < 0.5:
                q = "If %s %s (%s) %s, %s would %s." % (s1, BL, v, o, s2, m)
                a = cv
                vb = v[4:] if v.startswith("not ") else v
                wr = ["would " + v, vform(vb, {"I": "1", "you": "2", "we": "P", "they": "P", "my grandparents": "P"}.get(s1, "3")) if not v.startswith("not ") else "don’t " + vb, "had " + (pp(vb) if v != "can" else "been able to " + v), "will " + v]
                if v == "be":
                    wr = ["am" if s1 == "I" else "is", "would be", "had been", "will be"]
                e = self.t("if2_if", s="If %s %s %s, %s would %s." % (s1, cv, o, s2, m))
            else:
                q = "If %s %s %s, %s %s (%s)." % (s1, cv, o, s2, BL, m)
                a = "would " + m
                wr = ["will " + m, past(mv) + m[len(mv):], "would have " + pp(mv) + m[len(mv):], "would " + past(mv) + m[len(mv):]]
                e = self.t("if2_main", s="If %s %s %s, %s would %s." % (s1, cv, o, s2, m))
            return self.mk(self.t("fill") + " " + q, a, wr, e)
        return f

    IF3 = [("study", "harder", "pass the exam", "I", "I"), ("leave", "earlier", "catch the train", "we", "we"), ("take", "an umbrella", "get wet", "she", "she", "neg"),
           ("know", "about the party", "come", "I", "I"), ("see", "the sign", "stop", "he", "he"), ("listen", "to the teacher", "make the mistake", "you", "you", "neg"),
           ("have", "more time", "visit the museum", "we", "we"), ("set", "an alarm", "oversleep", "I", "I", "neg"), ("hurry", "", "be on time", "they", "they"),
           ("tell", "me the truth", "be angry", "you", "I", "neg"), ("save", "money", "buy the guitar", "she", "she"), ("check", "the weather", "go to the beach", "we", "we", "neg"),
           ("read", "the instructions", "break the machine", "he", "he", "neg"), ("ask", "for directions", "get lost", "they", "they", "neg"), ("wear", "a helmet", "hurt his head", "he", "he", "neg"),
           ("know", "your address", "send you a card", "I", "I"), ("practise", "more", "win the competition", "we", "we"), ("go", "to bed earlier", "feel so tired", "I", "I", "neg"),
           ("call", "me", "pick you up", "you", "I"), ("buy", "the tickets earlier", "pay so much", "we", "we", "neg"), ("listen", "to the weather forecast", "take a coat", "she", "she"),
           ("run", "faster", "catch the bus", "he", "he"), ("bring", "a map", "find the way", "they", "they"), ("eat", "breakfast", "be so hungry", "I", "I", "neg"),
           ("revise", "for the test", "get a better mark", "you", "you")]

    def if3(self):
        R = self.R

        def f():
            row = R.choice(self.IF3)
            v, o, m, s1, s2 = row[:5]
            neg = len(row) > 5
            mv = m.split(" ")[0]
            mpp = pp(mv) + m[len(mv):]
            mpart = ("wouldn’t have " if neg else "would have ") + mpp
            cond = ("%s had %s %s" % (s1, pp(v), o)).strip()
            if R.random() < 0.5:
                q = ("If %s %s (%s) %s, %s %s." % (s1, BL, v, o, s2, mpart)).replace("  ", " ")
                a = "had " + pp(v)
                wr = ["would have " + pp(v), past(v) if past(v) != pp(v) else "has " + pp(v), "have " + pp(v), "would " + v]
                e = self.t("if3_if", s=("If %s, %s %s." % (cond, s2, mpart)).replace("  ", " "))
            else:
                q = ("If %s, %s %s (%s%s)." % (cond, s2, BL, "not " if neg else "", m)).replace("  ", " ")
                a = ("wouldn’t have " if neg else "would have ") + pp(mv)
                q = ("If %s, %s %s%s." % (cond, s2, BL, m[len(mv):])).replace("  ", " ")
                q = q[:-1] + " (%s%s)." % ("not " if neg else "", mv)
                wr = [("won’t " if neg else "will ") + mv, ("wouldn’t " if neg else "would ") + mv, ("hadn’t " if neg else "had ") + pp(mv), ("wouldn’t have " if neg else "would have ") + past(mv) if past(mv) != pp(mv) else ("wouldn’t " if neg else "would ") + pp(mv)]
                e = self.t("if3_main", s=("If %s, %s %s." % (cond, s2, mpart)).replace("  ", " "))
            return self.mk(self.t("fill") + " " + q, a, wr, e)
        return f

    def if_type(self):
        """mixed: which form fits (types 1–3)"""
        mk = [self.if1(), self.if2(), self.if3()]
        R = self.R

        def f():
            return R.choice(mk)()
        return f

    # ------------------------------------------------------------------ adverbs
    ADV = {"quick": "quickly", "slow": "slowly", "careful": "carefully", "quiet": "quietly", "loud": "loudly", "happy": "happily",
           "easy": "easily", "beautiful": "beautifully", "bad": "badly", "good": "well", "fast": "fast", "hard": "hard",
           "terrible": "terribly", "polite": "politely", "angry": "angrily", "early": "early", "late": "late", "nice": "nicely", "clear": "clearly",
           "sad": "sadly", "fluent": "fluently", "patient": "patiently", "bright": "brightly", "honest": "honestly", "correct": "correctly",
           "safe": "safely", "perfect": "perfectly", "nervous": "nervously", "comfortable": "comfortably", "lucky": "luckily", "gentle": "gently"}
    ADV_FR = [("She sings %s.", ["beautiful", "bad", "good", "loud", "terrible", "perfect"]), ("Please drive %s.", ["careful", "slow", "safe"]),
              ("He speaks English very %s.", ["good", "bad", "quick", "slow", "perfect"]), ("The children played %s in the garden.", ["happy", "quiet", "nice"]),
              ("Tom runs very %s.", ["fast", "slow", "quick"]), ("She works %s.", ["hard", "careful", "quick"]), ("He answered %s.", ["polite", "angry", "nervous", "quick"]),
              ("We arrived %s.", ["early", "late", "safe"]), ("The test was so easy. I did it %s.", ["easy", "quick"]), ("The baby is sleeping %s.", ["quiet", "comfortable", "peaceful"]),
              ("The old man walked %s.", ["slow", "careful"]), ("She smiled %s.", ["happy", "nice", "nervous"]), ("Please talk %s in the library.", ["quiet"]),
              ("Our team played %s.", ["bad", "good", "terrible", "perfect"]), ("He closed the door %s.", ["quiet", "loud", "angry", "careful", "gentle"]),
              ("The dog barked %s.", ["loud", "angry"]), ("We got home %s.", ["safe", "late", "early"]),
              ("Read the instructions %s.", ["careful", "quick"]), ("The teacher explained it %s.", ["clear", "slow", "perfect"]), ("He looked at me %s.", ["angry", "nervous", "sad"]),
              ("They worked %s all day.", ["hard", "quiet", "careful"]), ("She speaks French %s.", ["fluent", "perfect", "good", "bad"]), ("The bus arrived %s.", ["late", "early"]),
              ("The children waited %s.", ["patient", "quiet", "nervous"]), ("He fixed the bike %s.", ["easy", "quick", "careful"]), ("The sun shone %s.", ["bright"]),
              ("He laughed %s at the joke.", ["loud", "happy"]), ("You must answer %s.", ["honest", "polite", "correct"])]

    def adverb(self):
        R = self.R

        def f():
            fr, adjs = R.choice(self.ADV_FR)
            adj = R.choice([a for a in adjs if a in self.ADV])
            a = self.ADV[adj]
            SPECIAL = {"good": ["good", "goodly", "wellly"], "fast": ["fastly", "faster", "fasting"], "hard": ["hardly", "hardy", "harder"],
                       "early": ["earlily", "earlyly", "earlier"], "late": ["lately", "latly", "later"]}
            if adj in SPECIAL:
                wr = SPECIAL[adj]
            elif adj.endswith("y"):
                wr = [adj, adj + "ly", adj[:-1] + "yly", adj[:-1] + "ly"]
            elif adj.endswith("le"):
                wr = [adj, adj + "ly", adj[:-1] + "ey", adj[:-2] + "ly"]
            elif adj.endswith("l"):
                wr = [adj, adj[:-1] + "y", adj + "lly", adj + "ey"]
            else:
                wr = [adj, adj + "ley", adj + "ely", adj + "lly"]
            q = self.t("fill") + " " + fr % ("%s (%s)" % (BL, adj))
            return self.mk(q, a, wr, self.t("adv_irr" if a in ("well", "fast", "hard", "early", "late") else "adv_ly", w=adj, form=a))
        return f

    def adj_or_adv(self):
        R = self.R
        ROWS = [("The soup tastes %s.", "good", "well", "link"), ("She plays the piano %s.", "well", "good", "verb"), ("You look %s today.", "happy", "happily", "link"),
                ("He drives very %s.", "carefully", "careful", "verb"), ("This is a %s question.", "difficult", "difficultly", "noun"), ("The music is too %s.", "loud", "loudly", "link"),
                ("Speak %s, please!", "slowly", "slow", "verb"), ("The flowers smell %s.", "nice", "nicely", "link"), ("She is a %s driver.", "careful", "carefully", "noun"),
                ("I feel %s.", "tired", "tiredly", "link"), ("They won the match %s.", "easily", "easy", "verb"), ("It was a %s day.", "beautiful", "beautifully", "noun"),
                ("He is very %s at maths.", "good", "well", "link"), ("Listen %s!", "carefully", "careful", "verb"), ("The cake looks %s.", "delicious", "deliciously", "link"),
                ("She is a %s singer.", "beautiful", "beautifully", "noun"), ("She sings %s.", "beautifully", "beautiful", "verb"), ("He seems %s.", "nervous", "nervously", "link"),
                ("He waited %s.", "nervously", "nervous", "verb"), ("That was an %s test.", "easy", "easily", "noun"), ("I passed the test %s.", "easily", "easy", "verb"),
                ("The room was %s.", "quiet", "quietly", "link"), ("Please close the door %s.", "quietly", "quiet", "verb"), ("My grandpa is a %s driver.", "slow", "slowly", "noun"),
                ("My grandpa drives %s.", "slowly", "slow", "verb"), ("The milk smells %s.", "bad", "badly", "link"), ("We played %s and lost.", "badly", "bad", "verb"),
                ("You did that very %s!", "well", "good", "verb"), ("This pizza tastes %s.", "great", "greatly", "link"), ("They answered all questions %s.", "correctly", "correct", "verb")]

        def f():
            fr, a, w, k = R.choice(ROWS)
            return self.mk(self.t("fill") + " " + fr % BL, a, [w, "goodly" if a in ("good", "well") else a + "ness", "more " + a], self.t("aoa_" + k, s=fr % a))
        return f

    # ------------------------------------------------------------------ relative clauses
    REL = [("The girl %s lives next door is my friend.", "who", "person"), ("The book %s I’m reading is exciting.", "which", "thing"),
           ("That’s the boy %s dog bit me.", "whose", "whose"), ("This is the house %s I was born.", "where", "place"),
           ("Do you know the man %s is talking to Mum?", "who", "person"), ("I like films %s make me laugh.", "which", "thing"),
           ("The woman %s car was stolen called the police.", "whose", "whose"), ("The café %s we met is closed now.", "where", "place"),
           ("A vet is a person %s helps sick animals.", "who", "person"), ("A fridge is a machine %s keeps food cold.", "which", "thing"),
           ("Is that the girl %s brother plays in a band?", "whose", "whose"), ("That’s the park %s we play football.", "where", "place"),
           ("The students %s won the quiz got a prize.", "who", "person"), ("The bike %s I bought last year is broken.", "which", "thing"),
           ("I have a friend %s father is a pilot.", "whose", "whose"), ("This is the town %s my grandparents live.", "where", "place"),
           ("The teacher %s teaches us art is very nice.", "who", "person"), ("The shoes %s she wants are very expensive.", "which", "thing"),
           ("He’s the singer %s songs are always on the radio.", "whose", "whose"), ("We stayed at a hotel %s had a big pool.", "which", "thing"),
           ("A baker is someone %s makes bread.", "who", "person"), ("A dictionary is a book %s explains words.", "which", "thing"), ("Is this the restaurant %s you had your birthday party?", "where", "place"),
           ("I met a boy %s sister is in my class.", "whose", "whose"), ("The man %s helped us was very kind.", "who", "person"), ("The museum %s we visited was free.", "which", "thing"),
           ("The village %s my dad grew up is very small.", "where", "place"), ("She has a cat %s eyes are blue.", "whose", "whose"), ("The players %s scored the goals were happy.", "who", "person"),
           ("I lost the watch %s Grandma gave me.", "which", "thing"), ("That’s the shop %s I bought my shoes.", "where", "place"), ("He’s the boy %s parents own the café.", "whose", "whose"),
           ("Do you know anyone %s speaks Italian?", "who", "person"), ("The jeans %s I want are too expensive.", "which", "thing"), ("This is the room %s we have music lessons.", "where", "place"),
           ("The girl %s phone was stolen went to the police.", "whose", "whose"), ("A pilot is a person %s flies planes.", "who", "person"), ("The cake %s Mum made was delicious.", "which", "thing"),
           ("Berlin is the city %s my cousin lives.", "where", "place"), ("The author %s book I read is coming to our school.", "whose", "whose")]

    def relative(self):
        R = self.R

        def f():
            fr, a, k = R.choice(self.REL)
            return self.mk(self.t("fill") + " " + fr % BL, a, ["who", "which", "whose", "where", "what", "when"], self.t("rel_" + k, s=fr % a))
        return f

    DEFS = [("vet", "a person who helps sick animals"), ("pilot", "a person who flies planes"), ("baker", "a person who makes bread and cakes"),
            ("nurse", "a person who looks after people in hospital"), ("firefighter", "a person who puts out fires"), ("dentist", "a person who looks after your teeth"),
            ("waiter", "a person who brings food in a restaurant"), ("farmer", "a person who grows food and keeps animals"), ("journalist", "a person who writes for a newspaper"),
            ("mechanic", "a person who repairs cars"), ("hairdresser", "a person who cuts hair"), ("lawyer", "a person who helps people with legal problems"),
            ("teacher", "a person who works at a school"), ("police officer", "a person who catches criminals"), ("shop assistant", "a person who helps customers in a shop"),
            ("fridge", "a machine which keeps food cold"), ("dictionary", "a book which explains words"), ("calculator", "a machine which does sums"),
            ("passport", "a document which you need to travel abroad"), ("umbrella", "a thing which keeps you dry in the rain"), ("charger", "a thing which fills up the battery of your phone"),
            ("map", "a picture which shows where places are"), ("library", "a place where you can borrow books"), ("station", "a place where trains stop"),
            ("campsite", "a place where you can put up a tent"), ("hospital", "a place where doctors look after ill people"), ("museum", "a place where you can see old and interesting things"),
            ("bakery", "a shop where you can buy bread"), ("cooker", "a machine which you use to cook food"), ("suitcase", "a big bag which you take on holiday")]

    def definitions(self):
        R = self.R

        def f():
            w, d = R.choice(self.DEFS)
            kind = "who" if " who " in d else "where" if " where " in d else "which"
            same = [x for x, dd in self.DEFS if x != w and ((" who " in dd) == (kind == "who"))]
            art = "An" if w[0] in "aeiou" else "A"
            q = self.t("which_word") + " %s %s is %s." % ("A/An", BL, d)
            q = self.t("which_word") + " " + cap(d) + "."
            return self.mk(q, w, same, self.t("rel_" + {"who": "person", "which": "thing", "where": "place"}[kind], s="%s %s is %s." % (art, w, d)))
        return f

    def contact(self):
        """Can the relative pronoun be left out? (contact clauses)"""
        R = self.R
        ROWS = [("The film (which) we saw was great.", True), ("The man (who) lives next door is a doctor.", False), ("The cake (which) you made is delicious.", True),
                ("The girl (who) I met at the party is from Spain.", True), ("The bus (which) goes to the station is late.", False), ("The book (that) she gave me is boring.", True),
                ("The boy (who) won the race is my cousin.", False), ("The song (which) they played was new.", True), ("The dog (which) barks all night belongs to Mr Smith.", False),
                ("The people (who) we visited were very friendly.", True), ("The phone (that) broke was new.", False), ("The teacher (who) we like most is Mrs Hill.", True),
                ("The pizza (which) we ordered was cold.", True), ("The woman (who) called you is my aunt.", False), ("The shoes (that) I bought hurt my feet.", True),
                ("The boy (who) sits next to me is funny.", False), ("The game (which) we played was exciting.", True), ("The car (which) hit the tree was red.", False),
                ("The friend (who) I told the secret to told everyone.", True), ("The man (who) repaired our roof was very fast.", False), ("The photo (that) you took is great.", True),
                ("The train (which) leaves at six is always full.", False), ("The jacket (that) Lisa wore was new.", True), ("The girl (who) won the prize is in Year 8.", False)]

        def f():
            s, ok = R.choice(ROWS)
            good = re.sub(r" \(\w+\)", "", s) if ok else re.sub(r"\((\w+)\)", r"\1", s)
            if ok:
                wr = [re.sub(r"\((\w+)\)", "what", s), re.sub(r"\((\w+)\)", "whose", s), re.sub(r"\((\w+)\)", "where", s), re.sub(r"\((\w+)\)", "how", s)]
                e = self.t("contact_ok", s=good)
            else:
                wr = [re.sub(r" \(\w+\)", "", s), re.sub(r"\((\w+)\)", "what", s), re.sub(r"\((\w+)\)", "whose", s), re.sub(r"\((\w+)\)", "where", s)]
                e = self.t("contact_no", s=good)
            return self.mk(self.t("which_right"), good, wr, e)
        return f

    # ------------------------------------------------------------------ modals
    def modal_fill(self):
        R = self.R
        ROWS = [("You %s smoke here. It’s not allowed.", "mustn’t", ["don’t have to", "needn’t", "can"], "mustnt"),
                ("It’s Saturday. We %s get up early.", "don’t have to", ["mustn’t", "can’t", "haven’t to"], "donthave"),
                ("You %s wear a helmet when you ride a bike. It’s important.", "must", ["mustn’t", "needn’t", "can’t"], "must"),
                ("%s I open the window? – Yes, of course.", "Can", ["Must", "Have", "Do"], "can_perm"),
                ("Students %s use their phones in class. It’s against the rules.", "mustn’t", ["don’t have to", "needn’t", "have to"], "mustnt"),
                ("You %s bring food. There’s a café at the museum.", "needn’t", ["mustn’t", "can’t", "hasn’t to"], "neednt"),
                ("Tom %s wear a uniform at his school.", "has to", ["have to", "must to", "has"], "have_to"),
                ("I %s swim when I was five.", "could", ["can", "must", "was able"], "could"),
                ("Yesterday we %s stay at school until five.", "had to", ["must", "have to", "musted"], "had_to"),
                ("You look tired. You %s go to bed.", "should", ["mustn’t", "shouldn’t", "needn’t"], "should"),
                ("You %s eat so many sweets. They’re bad for your teeth.", "shouldn’t", ["should", "don’t have to", "needn’t"], "shouldnt"),
                ("We %s be quiet in the library.", "have to", ["has to", "don’t have to", "mustn’t"], "have_to"),
                ("She %s come tomorrow because the meeting is cancelled.", "doesn’t have to", ["mustn’t", "don’t have to", "hasn’t to"], "donthave"),
                ("You %s cross the road when the light is red!", "mustn’t", ["needn’t", "don’t have to", "should"], "mustnt"),
                ("%s I borrow your pen, please?", "May", ["Must", "Should", "Do"], "can_perm"),
                ("In the future I %s to speak Spanish well.", "will be able", ["can", "will can", "could"], "be_able"),
                ("Next year we %s to stay up late on Fridays.", "will be allowed", ["will can", "may", "must"], "be_allowed"),
                ("You %s pay. The concert is free.", "don’t have to", ["mustn’t", "can’t", "don’t must"], "donthave"),
                ("You %s feed the animals at the zoo. It’s dangerous for them.", "mustn’t", ["don’t have to", "needn’t", "must"], "mustnt"),
                ("I %s go to the dentist tomorrow. I have an appointment.", "have to", ["mustn’t", "has to", "can"], "have_to"),
                ("We %s wear school uniform. Our school hasn’t got one.", "don’t have to", ["mustn’t", "can’t", "doesn’t have to"], "donthave"),
                ("You %s be 18 to vote in Germany.", "must", ["mustn’t", "needn’t", "can’t"], "must"),
                ("When she was young, she %s run very fast.", "could", ["can", "must", "may"], "could"),
                ("Last night I %s finish my homework before dinner.", "had to", ["must", "have to", "has to"], "had_to"),
                ("You %s use your phone during the exam!", "mustn’t", ["don’t have to", "needn’t", "should"], "mustnt"),
                ("He %s get up early tomorrow – it’s a holiday.", "doesn’t have to", ["mustn’t", "don’t have to", "can’t"], "donthave"),
                ("You %s see a doctor about that cough.", "should", ["mustn’t", "needn’t", "shouldn’t"], "should"),
                ("You %s watch so much TV. You should go outside more.", "shouldn’t", ["should", "needn’t", "must"], "shouldnt"),
                ("%s I go to the toilet, please?", "May", ["Must", "Should", "Have"], "can_perm"),
                ("Tomorrow I %s to sleep late because it’s Sunday.", "will be able", ["can", "will can", "could"], "be_able"),
                ("When I’m 16, I %s to stay out until midnight.", "will be allowed", ["will can", "may", "can"], "be_allowed"),
                ("We %s hurry. We have lots of time.", "needn’t", ["mustn’t", "can’t", "haven’t"], "neednt"),
                ("Drivers %s stop at a red light.", "must", ["mustn’t", "needn’t", "can"], "must"),
                ("My little brother %s read yet – he’s only three.", "can’t", ["mustn’t", "needn’t", "doesn’t have to"], "cant"),
                ("Can you help me? I %s open this jar.", "can’t", ["mustn’t", "needn’t", "don’t have to"], "cant"),
                ("You %s take photos in the museum. It’s not allowed.", "mustn’t", ["don’t have to", "needn’t", "can"], "mustnt"),
                ("We %s take the bus yesterday because Dad’s car was broken.", "had to", ["must", "have to", "musted"], "had_to"),
                ("You %s bring your books. We’re watching a film today.", "needn’t", ["mustn’t", "can’t", "hasn’t to"], "neednt"),
                ("%s you swim when you were five?", "Could", ["Can", "Must", "Did"], "could"),
                ("She %s to come to the party, but she was ill.", "wasn’t able", ["couldn’t to", "can’t", "didn’t can"], "be_able_past"),
                ("Students %s bring food into the computer room.", "aren’t allowed to", ["don’t have to", "needn’t", "aren’t allow to"], "not_allowed")]

        def f():
            fr, a, wr, k = R.choice(ROWS)
            al = a.lower()
            if al in ("must", "have to", "has to"):
                extra = ["can"]
            elif al in ("should", "shouldn’t"):
                extra = []
            else:
                extra = ["must", "can", "have to"]
            wr = wr + extra
            if fr.startswith("%s"):
                wr = [cap(w) for w in wr]
            return self.mk(self.t("fill") + " " + fr % BL, a, wr, self.t("mod_" + k, s=fr % a))
        return f

    # ------------------------------------------------------------------ passive
    PASS = [("speak", "English", "in many countries", "is", "spoken"), ("make", "Cheese", "from milk", "is", "made"), ("build", "The bridge", "in 1890", "was", "built"),
            ("write", "Harry Potter", "by J. K. Rowling", "was", "written"), ("invent", "The telephone", "by Bell", "was", "invented"), ("grow", "Rice", "in Asia", "is", "grown"),
            ("sell", "Newspapers", "in this shop", "are", "sold"), ("clean", "The classrooms", "every day", "are", "cleaned"), ("steal", "My bike", "last night", "was", "stolen"),
            ("paint", "The Mona Lisa", "by Leonardo da Vinci", "was", "painted"), ("produce", "A lot of cars", "in Germany", "are", "produced"),
            ("find", "The keys", "under the sofa", "were", "found"), ("deliver", "The letters", "every morning", "are", "delivered"),
            ("take", "These photos", "on holiday", "were", "taken"), ("eat", "Fish and chips", "all over Britain", "is", "eaten"),
            ("discover", "Penicillin", "in 1928", "was", "discovered"), ("send", "The emails", "yesterday", "were", "sent"),
            ("play", "Cricket", "in summer", "is", "played"), ("translate", "The book", "into twenty languages", "was", "translated"),
            ("wear", "Uniforms", "at most British schools", "are", "worn"), ("build", "The Eiffel Tower", "in 1889", "was", "built"),
            ("sell", "Tickets", "online", "are", "sold"), ("speak", "Spanish", "in Mexico", "is", "spoken"), ("make", "These shoes", "in Italy", "are", "made"),
            ("give", "The prizes", "to the winners last Friday", "were", "given"), ("open", "The new library", "last month", "was", "opened"),
            ("catch", "The thief", "by the police yesterday", "was", "caught"), ("break", "The window", "during the storm", "was", "broken"),
            ("use", "Smartphones", "by millions of people", "are", "used"), ("drink", "Tea", "all over the world", "is", "drunk"), ("forget", "His birthday", "by everybody", "was", "forgotten"),
            ("write", "The emails", "in English", "are", "written"), ("feed", "The animals", "twice a day", "are", "fed"), ("pay", "The workers", "every month", "are", "paid"),
            ("cancel", "The match", "because of the rain", "was", "cancelled"), ("grow", "Oranges", "in Spain", "are", "grown"), ("teach", "French", "at our school", "is", "taught"),
            ("make", "The film", "in 2015", "was", "made"), ("invite", "We", "to the wedding", "were", "invited"), ("hold", "The meetings", "on Mondays", "are", "held")]

    def passive_simple(self):
        R = self.R

        def f():
            v, s, c, be, part = R.choice(self.PASS)
            a = "%s %s" % (be, part)
            q = self.t("fill") + " %s %s (%s) %s." % (s, BL, v, c)
            wr = [past(v) if be in ("was", "were") else s3(v) if be == "is" else v, "%s %s" % (be, past(v)) if past(v) != part else "%s %s" % (be, v),
                  "%s %s" % ({"is": "are", "are": "is", "was": "were", "were": "was"}[be], part), "%s %s" % ({"is": "was", "are": "were", "was": "is", "were": "are"}[be], part),
                  "has %s" % part]
            k = "pass_past" if be in ("was", "were") else "pass_pres"
            return self.mk(q, a, wr, self.t(k, s="%s %s %s." % (s, a, c)))
        return f

    def passive_tenses(self):
        R = self.R
        ROWS = [("The new school %s next year.", "build", "will be built", "fut"), ("The room %s at the moment.", "clean", "is being cleaned", "prog"),
                ("My car %s. I can drive it again.", "repair", "has been repaired", "perf"), ("The match %s because of the rain.", "cancel", "has been cancelled", "perf"),
                ("The results %s tomorrow.", "announce", "will be announced", "fut"), ("The homework %s by Friday.", "must / finish", "must be finished", "mod"),
                ("Phones %s in the exam room.", "can’t / use", "can’t be used", "mod"), ("The road %s when we drove past.", "repair", "was being repaired", "pastprog"),
                ("The thief %s yet.", "not / catch", "hasn’t been caught", "perf"), ("The parcel %s before we got home.", "deliver", "had been delivered", "pastperf"),
                ("This window %s every week.", "should / clean", "should be cleaned", "mod"), ("Many trees %s in the storm last night.", "destroy", "were destroyed", "past"),
                ("The film %s in more than 50 countries so far.", "show", "has been shown", "perf"), ("A new hospital %s in our town at the moment.", "build", "is being built", "prog"),
                ("The winners %s next week.", "announce", "will be announced", "fut"), ("Your bike %s yet.", "not / repair", "hasn’t been repaired", "perf"),
                ("The kitchen %s when I came home.", "paint", "was being painted", "pastprog"), ("The letter %s before I arrived.", "send", "had been sent", "pastperf"),
                ("The rubbish %s every Monday.", "collect", "is collected", "pres"), ("The car %s last week.", "steal", "was stolen", "past"),
                ("Tickets %s online.", "can / buy", "can be bought", "mod"), ("This film %s by children under 12.", "mustn’t / watch", "mustn’t be watched", "mod"),
                ("Three new shops %s this year.", "open", "have been opened", "perf"), ("The match %s on TV tonight.", "show", "will be shown", "fut"),
                ("The patients %s by the nurse right now.", "examine", "are being examined", "prog"), ("The cake %s by the time the guests arrived.", "eat", "had been eaten", "pastperf"),
                ("All the questions %s already.", "answer", "have been answered", "perf"), ("The new bridge %s in 2030.", "finish", "will be finished", "fut"),
                ("The windows %s once a month.", "clean", "are cleaned", "pres"), ("The castle %s in the 12th century.", "build", "was built", "past"),
                ("Bikes %s in the school building.", "mustn’t / leave", "mustn’t be left", "mod"), ("The streets %s when the parade started.", "close", "had been closed", "pastperf"),
                ("The road %s at the moment, so we have to take a different way.", "repair", "is being repaired", "prog"), ("More trees %s next spring.", "plant", "will be planted", "fut")]

        def f():
            fr, v, a, k = R.choice(ROWS)
            base = v.split(" / ")[-1]
            if k in ("pres", "past"):
                wr = [past(base) if k == "past" else s3(base), a.replace(pp(base), base), a.replace("is ", "has ").replace("are ", "have ").replace("was ", "has been ").replace("were ", "have been "), "will be " + pp(base)]
                return self.mk(self.t("fill") + " " + fr % ("%s (%s)" % (BL, v)), a, wr, self.t("pass_" + k, s=fr % a))
            wr = [a.replace(" be ", " ").replace(" been ", " ").replace("being ", ""), a.replace(pp(base), past(base)) if past(base) != pp(base) else a.replace(pp(base), base),
                  "will %s" % base, "is %s" % pp(base), "has %s" % pp(base), a.replace("been", "being") if "been" in a else a.replace("be ", "been ")]
            return self.mk(self.t("fill") + " " + fr % ("%s (%s)" % (BL, v)), a, wr, self.t("pass_" + k, s=fr % a))
        return f

    def active_to_passive(self):
        R = self.R
        ROWS = [("Thousands of people visit the castle every year.", "The castle is visited by thousands of people every year."),
                ("Shakespeare wrote Romeo and Juliet.", "Romeo and Juliet was written by Shakespeare."),
                ("The police caught the thief.", "The thief was caught by the police."),
                ("Mum makes the cakes.", "The cakes are made by Mum."),
                ("A dog bit the postman.", "The postman was bitten by a dog."),
                ("The children painted the pictures.", "The pictures were painted by the children."),
                ("My dad cleans the car every Sunday.", "The car is cleaned by my dad every Sunday."),
                ("The storm destroyed the old tree.", "The old tree was destroyed by the storm."),
                ("Millions of people watch the show.", "The show is watched by millions of people."),
                ("A famous architect designed the museum.", "The museum was designed by a famous architect."),
                ("The teacher checks the homework.", "The homework is checked by the teacher."), ("Our neighbour found the cat.", "The cat was found by our neighbour."),
                ("J. K. Rowling wrote the Harry Potter books.", "The Harry Potter books were written by J. K. Rowling."), ("The farmers grow potatoes.", "Potatoes are grown by the farmers."),
                ("A boy broke the window.", "The window was broken by a boy."), ("Many tourists visit London.", "London is visited by many tourists."),
                ("The chef cooks the meals.", "The meals are cooked by the chef."), ("Bell invented the telephone.", "The telephone was invented by Bell."),
                ("The students made the posters.", "The posters were made by the students."), ("The postman delivers the letters.", "The letters are delivered by the postman.")]

        def f():
            act, pas = R.choice(ROWS)
            m = re.match(r"The (.+?) (is|are|was|were) (\w+) by (.+)\.$", pas)
            wr = [pas.replace(" was ", " is ") if " was " in pas else pas.replace(" is ", " was "), pas.replace(" by ", " from "),
                  pas.replace(" by ", " of "),
                  re.sub(r" (was|were|is|are) ", " has ", pas, 1)]
            return self.mk(self.t("to_passive", s=act), pas, wr, self.t("pass_rule", s=pas))
        return f

    # ------------------------------------------------------------------ reported speech
    RS = [("I am tired.", "she", "was tired", "is_was"), ("I like pizza.", "he", "liked pizza", "pres_past"), ("I can swim.", "she", "could swim", "can_could"),
          ("I will help you.", "he", "would help me", "will_would"), ("I have finished.", "she", "had finished", "perf_pastperf"),
          ("I saw the film.", "he", "had seen the film", "past_pastperf"), ("We are playing football.", "they", "were playing football", "prog"),
          ("I don’t like fish.", "she", "didn’t like fish", "pres_past"), ("I’m going to buy a car.", "he", "was going to buy a car", "is_was"),
          ("I must go.", "she", "had to go", "must"), ("My brother lives in Leeds.", "he", "his brother lived in Leeds", "pres_past"),
          ("I have lost my keys.", "she", "had lost her keys", "perf_pastperf"), ("We will be late.", "they", "would be late", "will_would"),
          ("I don’t know the answer.", "he", "didn’t know the answer", "pres_past")]

    def reported(self):
        R = self.R

        def f():
            d, pr, rep, k = R.choice(self.RS)
            n = R.choice(GIRLS if pr == "she" else BOYS) if pr != "they" else R.choice(["My friends", "The boys", "The girls"])
            subj = pr if rep.startswith(("was", "liked", "could", "would", "had", "were", "didn", "lived")) else ""
            if rep.startswith("his brother"):
                full = rep
            else:
                full = "%s %s" % (pr, rep)
            q = self.t("report", n=n, d=d) + " %s said that %s." % (n, BL)
            s = "%s said that %s." % (n, full)
            # wrong: no backshift, wrong pronoun, double past
            nob = d.rstrip(".").replace("I am", pr + " is").replace("I’m", pr + " is").replace("I ", pr + " ").replace("We ", pr + " ").replace("My ", ("his " if pr == "he" else "her ")).replace("my ", "his " if pr == "he" else "her ")
            nob = nob[0].lower() + nob[1:]
            wr = [nob, "I " + rep if not rep.startswith("his") else "my " + rep.split(" ", 1)[-1], d.rstrip(".").replace("We", "we").replace("My", "my"),
                  full.replace("had ", "has ") if "had " in full else full.replace(" was ", " has been ").replace(" were ", " have been ")]
            return self.mk(q, full, wr, self.t("rs_" + k, s=s))
        return f

    def reported_q(self):
        R = self.R
        ROWS = [("Where do you live?", "where I lived"), ("What is your name?", "what my name was"), ("Do you like football?", "if I liked football"),
                ("Are you hungry?", "if I was hungry"), ("When did you arrive?", "when I had arrived"), ("Can you swim?", "if I could swim"),
                ("How old are you?", "how old I was"), ("Have you finished?", "if I had finished"), ("Why are you late?", "why I was late"),
                ("What are you doing?", "what I was doing"), ("Will you help me?", "if I would help her"), ("Where is the station?", "where the station was")]

        def f():
            d, rep = R.choice(ROWS)
            n = R.choice(GIRLS)
            q = self.t("report_q", n=n, d=d) + " %s asked me %s." % (n, BL)
            words = rep.split(" ")
            if words[0] == "if":
                wr = ["if " + " ".join(words[2:3] + words[1:2] + words[3:]),
                      d.rstrip("?").lower(), rep.replace("if ", "that "), rep.replace(" I ", " you ")]
            else:
                inv = words[0] + " " + " ".join(words[2:3] + words[1:2] + words[3:]) if len(words) > 2 else rep
                wr = [inv, d.rstrip("?")[0].lower() + d.rstrip("?")[1:], rep.replace(" I ", " you "), rep + "?"]
            return self.mk(q, rep, wr, self.t("rs_q", s="%s asked me %s." % (n, rep)))
        return f

    def reported_cmd(self):
        R = self.R
        ROWS = [("Open the window!", "to open the window"), ("Don’t be late!", "not to be late"), ("Sit down, please.", "to sit down"),
                ("Don’t touch the paint!", "not to touch the paint"), ("Turn off your phone!", "to turn off my phone"), ("Don’t run in the corridor!", "not to run in the corridor"),
                ("Close the door, please.", "to close the door"), ("Don’t forget your homework!", "not to forget my homework"), ("Be quiet!", "to be quiet"),
                ("Don’t eat in class!", "not to eat in class")]

        def f():
            d, rep = R.choice(ROWS)
            n = R.choice(["The teacher", "Mum", "Dad", "My coach"])
            q = self.t("report_cmd", n=n, d=d) + " %s told me %s." % (n, BL)
            neg = rep.startswith("not")
            wr = (["don’t " + rep[7:], "to not " + rep[7:], "that I don’t " + rep[7:], rep[7:]] if neg else
                  [rep[3:], "that I " + rep[3:], "to " + ing(rep[3:].split(" ")[0]) + rep[3 + len(rep[3:].split(" ")[0]):], "for " + rep])
            return self.mk(q, rep, wr, self.t("rs_cmd", s="%s told me %s." % (n, rep)))
        return f

    # ------------------------------------------------------------------ gerund / infinitive
    GER = [("enjoy", "swimming", "swim"), ("finish", "doing", "do"), ("mind", "waiting", "wait"), ("avoid", "eating", "eat"), ("suggest", "going", "go"),
           ("keep", "talking", "talk"), ("give up", "smoking", "smoke"), ("can’t stand", "losing", "lose"), ("practise", "playing", "play"), ("miss", "seeing", "see")]
    INF = [("want", "to go", "go"), ("decide", "to stay", "stay"), ("hope", "to win", "win"), ("plan", "to visit", "visit"), ("learn", "to drive", "drive"),
           ("would like", "to meet", "meet"), ("promise", "to help", "help"), ("forget", "to call", "call"), ("need", "to buy", "buy"), ("agree", "to come", "come")]
    PREP_GER = [("interested in", "learning", "learn"), ("good at", "drawing", "draw"), ("afraid of", "flying", "fly"), ("tired of", "waiting", "wait"),
                ("looking forward to", "seeing", "see"), ("thinking about", "buying", "buy"), ("famous for", "making", "make"), ("instead of", "watching", "watch")]

    def ger_inf(self):
        R = self.R
        CTX = {"swim": "in the sea", "do": "the washing-up", "wait": "", "eat": "sweets", "go": "to the beach", "talk": "in class", "smoke": "", "lose": "",
               "play": "the piano", "see": "friends", "stay": "at home", "win": "the match", "visit": "Rome", "drive": "", "meet": "your parents", "help": "",
               "call": "Grandma", "buy": "a new phone", "come": "with us", "learn": "Japanese", "draw": "animals", "fly": "", "make": "chocolate", "watch": "TV"}

        def f():
            k = R.randrange(3)
            subj = R.choice(["I", "We", "They"])
            if k == 0:
                v, a, b = R.choice(self.GER)
                pre = "%s %s" % (subj, v)
                e = self.t("gerund_verb", w=v, s="%s %s %s." % (pre, a, CTX[b]))
            elif k == 1:
                v, a, b = R.choice(self.INF)
                pre = "%s %s" % (subj, v)
                e = self.t("inf_verb", w=v, s="%s %s %s." % (pre, a, CTX[b]))
            else:
                v, a, b = R.choice(self.PREP_GER)
                be = {"I": "am", "We": "are", "They": "are"}[subj] if not v.startswith(("looking", "thinking")) else {"I": "am", "We": "are", "They": "are"}[subj]
                if v == "instead of":
                    pre = "%s read a book" % subj
                else:
                    pre = "%s %s %s" % (subj, be, v)
                e = self.t("gerund_prep", w=v.split(" ")[-1], s="%s %s %s." % (pre, a, CTX[b]))
            q = (self.t("fill") + " %s %s (%s) %s." % (pre, BL, b, CTX[b])).replace("  ", " ").replace(" .", ".")
            e = e.replace("  ", " ").replace(" .", ".")
            wr = [ing(b), "to " + b, b, "to " + ing(b), "for " + ing(b) if k < 2 else "to " + b]
            return self.mk(q, a, wr, e)
        return f

    # ------------------------------------------------------------------ question tags
    TAGS = [("You’re Tom,", "aren’t you"), ("She can swim,", "can’t she"), ("They went home,", "didn’t they"), ("He doesn’t like fish,", "does he"),
            ("It’s cold today,", "isn’t it"), ("You haven’t seen my keys,", "have you"), ("We’re late,", "aren’t we"), ("Your sister plays tennis,", "doesn’t she"),
            ("I’m right,", "aren’t I"), ("You won’t tell anyone,", "will you"), ("Let’s go to the cinema,", "shall we"), ("He was at school yesterday,", "wasn’t he"),
            ("They aren’t from London,", "are they"), ("You’ve got a dog,", "haven’t you"), ("She didn’t call,", "did she"), ("Tom can’t drive,", "can he"),
            ("The film was great,", "wasn’t it"), ("You like chocolate,", "don’t you"), ("We should go now,", "shouldn’t we"), ("It wasn’t your fault,", "was it"),
            ("You’ll help me,", "won’t you"), ("Ben has finished,", "hasn’t he"), ("Open the door,", "will you"), ("Nobody called,", "did they"),
            ("She’s from Spain,", "isn’t she"), ("They can’t come,", "can they"), ("We met last year,", "didn’t we"), ("You don’t eat meat,", "do you"),
            ("He’s got a sister,", "hasn’t he"), ("It isn’t raining,", "is it"), ("Your parents work in Leeds,", "don’t they"), ("You weren’t at home,", "were you"),
            ("Lisa plays the piano,", "doesn’t she"), ("They haven’t finished yet,", "have they"), ("You should call him,", "shouldn’t you"), ("The bus was late,", "wasn’t it"),
            ("We won’t be late,", "will we"), ("He didn’t say anything,", "did he"), ("You’re coming with us,", "aren’t you"), ("It’s a nice day,", "isn’t it"),
            ("Tom can swim,", "can’t he"), ("Your sister lives in Berlin,", "doesn’t she"), ("They were tired,", "weren’t they"), ("She hasn’t got a dog,", "has she")]

    def tags(self):
        R = self.R

        def f():
            s, a = R.choice(self.TAGS)
            aux, pr = a.split(" ")
            neg = aux.endswith("n’t")
            posaux = {"aren’t": "are", "can’t": "can", "didn’t": "did", "isn’t": "is", "wasn’t": "was", "haven’t": "have", "doesn’t": "does",
                      "won’t": "will", "shouldn’t": "should", "hasn’t": "has", "don’t": "do"}
            negaux = {v: k for k, v in posaux.items()}
            flip = posaux.get(aux) if neg else negaux.get(aux, aux + "n’t")
            wr = ["%s %s" % (flip, pr), "%s %s" % (aux, {"you": "he", "she": "her", "they": "them", "he": "him", "it": "this", "we": "us", "I": "me"}.get(pr, pr)),
                  "isn’t it" if a != "isn’t it" else "doesn’t it", "don’t you" if a != "don’t you" else "aren’t you", "%s not %s" % (posaux.get(aux, aux), pr)]
            if a == "aren’t I":
                wr = ["am I", "amn’t I", "isn’t I", "am not I"]
            if a == "shall we":
                wr = ["will we", "don’t we", "won’t we", "aren’t we"]
            return self.mk(self.t("fill_tag") + " %s %s?" % (s, BL), a, wr, self.t("tag_" + ("special" if a in ("aren’t I", "shall we", "will you", "did they") and s.split(",")[0] in ("I’m right", "Let’s go to the cinema", "Open the door", "Nobody called") else ("pos" if neg else "neg")), s="%s %s?" % (s, a)))
        return f

    # ------------------------------------------------------------------ false friends (rows from the language pack)
    def false_friends(self):
        R = self.R
        rows = self.P.FALSE_FRIENDS

        def f():
            l1, good, false, l1_false = R.choice(rows)
            if R.random() < 0.5:
                others = [r[1] for r in rows if r[1] != good and r[2] != false]
                q = self.t("ff_to_en", w=l1)
                return self.mk(q, good, [false] + R.sample(others, 3), self.t("ff_e", w=l1, good=good, false=false, l1f=l1_false))
            others = [r[0] for r in rows if r[0] != l1 and r[3] != l1_false]
            q = self.t("ff_to_l1", w=false)
            return self.mk(q, l1_false, [l1] + R.sample(others, 3), self.t("ff_e2", w=false, l1f=l1_false, l1=l1, good=good))
        return f

    # ------------------------------------------------------------------ past perfect
    def past_perfect(self):
        R = self.R
        ROWS = [("When we arrived, the film %s already %s.", "start", "had", "started"), ("She was sad because she %s her phone.", "lose", "had", "lost"),
                ("After he %s his homework, he went out.", "finish", "had", "finished"), ("I %s never %s snow before I went to Canada.", "see", "had", "seen"),
                ("The train %s already %s when we got to the station.", "leave", "had", "left"), ("They were tired because they %s all day.", "work", "had", "worked"),
                ("Before the party started, we %s the room.", "decorate", "had", "decorated"), ("He didn’t know the film because he %s never %s it.", "watch", "had", "watched"),
                ("When I got home, Mum %s already %s dinner.", "cook", "had", "cooked"), ("We couldn’t get in because someone %s the door.", "lock", "had", "locked"),
                ("By the time the police arrived, the thief %s.", "escape", "had", "escaped"), ("She didn’t want to see the film because she %s it before.", "see", "had", "seen"),
                ("He was hungry because he %s anything all day.", "not eat", "had", "not eaten"), ("When I arrived at the party, most people %s already %s.", "leave", "had", "left"),
                ("I recognised her because I %s her before.", "meet", "had", "met"), ("After we %s dinner, we watched a film.", "have", "had", "had"),
                ("The ground was wet because it %s all night.", "rain", "had", "rained"), ("They were late because they %s the bus.", "miss", "had", "missed"),
                ("When Dad came home, we %s already %s the kitchen.", "clean", "had", "cleaned"), ("I couldn’t pay because I %s my wallet at home.", "leave", "had", "left"),
                ("She was happy because she %s the test.", "pass", "had", "passed"), ("Before he became a teacher, he %s in a bank.", "work", "had", "worked"),
                ("When we got to the cinema, the tickets %s already %s out.", "sell", "had", "sold"), ("Tom felt sick because he %s too much cake.", "eat", "had", "eaten"),
                ("I didn’t know the answer because I %s the text.", "not read", "had", "not read"), ("After she %s the letter, she started to cry.", "read", "had", "read"),
                ("We had to walk because our car %s down.", "break", "had", "broken"), ("He told me that he %s never %s on a plane before.", "fly", "had", "flown"),
                ("When the teacher came in, the students %s already %s the test.", "start", "had", "started"), ("The flowers died because nobody %s them.", "water", "had", "watered")]

        def f():
            fr, v, h, part = R.choice(ROWS)
            if fr.count("%s") == 3:
                q = fr % ("%s (%s)" % (BL, v), "", "")
                q = q.replace(" already ", " already ")
                a = "had"
                return None
            if v.startswith("not "):
                vb = v[4:]
                body = fr % ("%s (%s)" % (BL, v))
                a = "hadn’t " + pp(vb)
                wr = ["didn’t " + vb, "hasn’t " + pp(vb), "hadn’t " + vb, "wasn’t " + pp(vb)]
                return self.mk(self.t("fill") + " " + body, a, wr, self.t("pastperf", s=body.replace("%s (%s)" % (BL, v), a)))
            if "%s already %s" in fr or "%s never %s" in fr:
                adv = "already" if "already" in fr else "never"
                body = fr.replace("%s %s %s" % ("%s", adv, "%s"), "%s") % ("%s (%s, %s)" % (BL, adv, v))
                a = "had %s %s" % (adv, part)
                wr = ["has %s %s" % (adv, part), "%s %s" % (adv, past(v)), "had %s %s" % (adv, v), "was %s %s" % (adv, part)]
            else:
                body = fr % ("%s (%s)" % (BL, v))
                a = "had " + part
                wr = ["has " + part, past(v) if past(v) != part else "did " + v, "had " + v, "was " + part]
            return self.mk(self.t("fill") + " " + body, a, wr, self.t("pastperf", s=body.replace("%s (%s)" % (BL, v), a).replace("%s (%s, %s)" % (BL, "already", v), a).replace("%s (%s, %s)" % (BL, "never", v), a)))
        return f

    # ------------------------------------------------------------------ linking words, word order, articles
    LINK = [("I stayed at home %s I was ill.", "because", "reason"), ("It was raining, %s we went for a walk.", "but", "contrast"),
            ("%s it was cold, we went swimming.", "Although", "although"), ("She was tired. %s, she finished her homework.", "However", "however"),
            ("%s the rain, the match took place.", "Despite", "despite"), ("I was hungry, %s I made a sandwich.", "so", "result"),
            ("We can go by bus %s by train.", "or", "or"), ("He studied hard. %s, he passed the exam.", "Therefore", "therefore"),
            ("%s she is very rich, she isn’t happy.", "Although", "although"), ("I like tea, %s my sister prefers coffee.", "whereas", "whereas"),
            ("%s being tired, he kept running.", "Despite", "despite"), ("Wear a coat %s you don’t get cold.", "so that", "so_that"),
            ("%s the weather was bad, we enjoyed the trip.", "Even though", "although"), ("First, open the box. %s, take out the parts.", "Then", "then"),
            ("The film was boring. %s, it was too long.", "Moreover", "moreover"), ("You won’t pass %s you study.", "unless", "unless"),
            ("We went home early %s we were tired.", "because", "reason"), ("%s it rained all day, the festival was a success.", "Although", "although"),
            ("He’s very rich. %s, he isn’t happy.", "However", "however"), ("%s his injury, he finished the race.", "Despite", "despite"),
            ("I missed the bus, %s I was late for school.", "so", "result"), ("Tom likes sport, %s his brother prefers music.", "whereas", "whereas"),
            ("Speak slowly %s everybody can understand you.", "so that", "so_that"), ("The hotel was expensive. %s, the rooms were small.", "Moreover", "moreover"),
            ("We can’t go out %s the rain stops.", "unless", "unless"), ("The roads were icy. %s, many schools were closed.", "Therefore", "therefore"),
            ("%s she was tired, she went to the party.", "Even though", "although"), ("She practised every day. %s, she won the competition.", "Therefore", "therefore"),
            ("I like the city, %s I prefer the countryside.", "but", "contrast"), ("%s the bad weather, we had a great time.", "Despite", "despite"),
            ("First, mix the eggs and the sugar. %s, add the flour.", "Then", "then"), ("Would you like tea %s coffee?", "or", "or"),
            ("She stayed in bed %s she had a high temperature.", "because", "reason"), ("%s the traffic, we arrived on time.", "Despite", "despite"),
            ("%s he was hungry, he didn’t eat anything.", "Although", "although"), ("The tickets were sold out, %s we stayed at home.", "so", "result"),
            ("My sister is very tidy, %s I’m really messy.", "whereas", "whereas"), ("Write it down %s you don’t forget it.", "so that", "so_that"),
            ("You can’t come in %s you have a ticket.", "unless", "unless"), ("The museum was interesting. %s, it was free.", "Moreover", "moreover"),
            ("It was very cold. %s, the match was cancelled.", "Therefore", "therefore"), ("The test was difficult. %s, most students passed.", "However", "however"),
            ("%s being only twelve, she won the adult competition.", "Despite", "despite"), ("We left early %s we wanted to get good seats.", "because", "reason"),
            ("I studied hard, %s I passed the exam.", "so", "result"), ("%s we had a map, we got lost.", "Even though", "although"),
            ("Do you want to walk %s take the bus?", "or", "or"), ("Our flat is small, %s our grandparents’ house is huge.", "whereas", "whereas"),
            ("She saved money %s she could buy a new bike.", "so that", "so_that"), ("I won’t go to the party %s you come too.", "unless", "unless"),
            ("The film was too long. %s, the ending was boring.", "Moreover", "moreover"), ("He broke his leg. %s, he couldn’t play in the final.", "Therefore", "therefore"),
            ("The hotel was nice. %s, the food was terrible.", "However", "however"), ("Wash your hands. %s, dry them with a clean towel.", "Then", "then")]

    def linking(self):
        R = self.R
        ALL = ["because", "but", "although", "however", "despite", "so", "or", "therefore", "whereas", "so that", "unless", "then", "moreover", "even though"]
        EXC = {"contrast": {"whereas", "although", "even though", "however"}, "whereas": {"but", "although", "even though", "however"},
               "although": {"although", "even though"}, "however": {"but"}, "so_that": {"so"}, "therefore": {"so"}, "result": {"therefore"},
               "moreover": {"then"}, "then": {"moreover"}}

        def f():
            fr, a, k = R.choice(self.LINK)
            capf = a[0].isupper()
            pool = [x for x in ALL if x.lower() != a.lower()]
            if k in ("although", "despite", "however"):
                pool = ["although", "despite", "however", "because", "but"]
            pool = [x for x in pool if x.lower() != a.lower() and x not in EXC.get(k, ())]
            wr = [cap(x) if capf else x for x in pool]
            return self.mk(self.t("fill") + " " + fr % BL, a, wr, self.t("link_" + k, s=fr % a))
        return f

    # ------------------------------------------------------------------ modal perfect (must have / can’t have / should have …)
    MPERF = [("The ground is wet. It %s (rain) in the night.", "must have rained", "must"), ("Her eyes are red. She %s (cry).", "must have cried", "must"),
             ("He knows all the answers. He %s (study) a lot.", "must have studied", "must"), ("The lights are off. They %s (go) out.", "must have gone", "must"),
             ("Tom was in Paris yesterday. You %s (see) him in Berlin.", "can’t have seen", "cant"), ("She was at home all evening. She %s (break) the window at school.", "can’t have broken", "cant"),
             ("The shop was closed. You %s (buy) the bread there.", "can’t have bought", "cant"), ("He doesn’t speak French. He %s (write) this French letter.", "can’t have written", "cant"),
             ("I’m not sure where my keys are. I %s (leave) them in the car.", "might have left", "might"), ("She isn’t here yet. She %s (miss) the bus.", "might have missed", "might"),
             ("They’re late. They %s (get) lost.", "may have got", "might"), ("You failed the test. You %s (study) harder.", "should have studied", "should"),
             ("I’m so tired. I %s (go) to bed earlier.", "should have gone", "should"), ("It was a secret. You %s (not / tell) anybody.", "shouldn’t have told", "shouldnt"),
             ("I feel sick. I %s (not / eat) so much cake.", "shouldn’t have eaten", "shouldnt"), ("We %s (take) a taxi, but we walked because it was a nice evening.", "could have taken", "could"),
             ("You %s (ask) me for help! Why didn’t you?", "could have asked", "could"), ("Be careful! You %s (hurt) yourself.", "could have hurt", "could"),
             ("The window is broken and the TV has gone. Somebody %s (break) in.", "must have broken", "must"), ("You %s (forget) her birthday – she reminded you every day!", "can’t have forgotten", "cant")]

    def modal_perfect(self):
        R = self.R

        def f():
            fr, a, k = R.choice(self.MPERF)
            mod, _, part = a.partition(" have ")
            base = self._base_of(part)
            alt = {"must have": ["can’t have", "should have"], "can’t have": ["must have", "shouldn’t have"], "might have": ["should have", "can’t have"],
                   "may have": ["should have", "can’t have"], "should have": ["must have", "can’t have"], "shouldn’t have": ["mustn’t have", "can’t have"],
                   "could have": ["must have", "can’t have"]}[mod + " have"]
            wr = ["%s %s" % (x, part) for x in alt] + ["%s %s" % (mod, base), "%s has %s" % (mod, part), "%s have %s" % (mod, past(base) if past(base) != part else base + "ed")]
            return self.mk(self.t("fill") + " " + fr.replace("%s", BL), a, wr,
                           self.t("mperf_" + k, s=re.sub(r" \([^)]*\)", "", fr % a)))
        return f

    # ------------------------------------------------------------------ phrasal verbs
    PHRASAL = [("look after", "My grandma %s our dog when we are on holiday.", "looks after", "kümmert sich um"), ("give up", "Don’t %s! You can do it.", "give up", "aufgeben"),
               ("find out", "I want to %s more about the history of the town.", "find out", "herausfinden"), ("put on", "It’s cold. %s your coat.", "Put on", "anziehen"),
               ("take off", "Please %s your shoes in the hall.", "take off", "ausziehen"), ("turn on", "Can you %s the light? It’s dark.", "turn on", "einschalten"),
               ("turn off", "Please %s your phones before the film starts.", "turn off", "ausschalten"), ("look up", "If you don’t know a word, %s it in a dictionary.", "look it up", "nachschlagen"),
               ("get on with", "I %s my sister very well.", "get on with", "mit jemandem auskommen"), ("run out of", "We have %s milk. Can you buy some?", "run out of", "ausgehen (Vorrat)"),
               ("come across", "I %s an old photo while I was tidying up.", "came across", "zufällig finden"), ("set off", "We %s early in the morning to avoid the traffic.", "set off", "aufbrechen"),
               ("pick up", "Can you %s me from the station?", "pick me up", "abholen"), ("look forward to", "I’m %s the holidays.", "looking forward to", "sich freuen auf"),
               ("grow up", "She %s in a small village in Wales.", "grew up", "aufwachsen"), ("break down", "Our car %s on the motorway.", "broke down", "eine Panne haben"),
               ("fill in", "Please %s this form.", "fill in", "ausfüllen"), ("go on", "Please %s. I’m listening.", "go on", "weitermachen"),
               ("wake up", "I usually %s at seven.", "wake up", "aufwachen"), ("get up", "I %s at half past six on school days.", "get up", "aufstehen"),
               ("sit down", "Please %s and open your books.", "sit down", "sich hinsetzen"), ("call back", "She’s busy. Can she %s later?", "call you back", "zurückrufen"),
               ("throw away", "Don’t %s the bottles – recycle them!", "throw away", "wegwerfen"), ("put off", "We had to %s the party until next week.", "put off", "verschieben"),
               ("carry on", "%s reading – I’ll be back in a minute.", "Carry on", "weitermachen"), ("show off", "He always %s with his new phone.", "shows off", "angeben"),
               ("make up", "That isn’t true – you %s that story!", "made up", "sich ausdenken"), ("check in", "You have to %s two hours before the flight.", "check in", "einchecken"),
               ("turn down", "Could you %s the music? It’s too loud.", "turn down", "leiser stellen"), ("look for", "I’m %s my keys. Have you seen them?", "looking for", "suchen")]

    REALPV = {(v, p) for v, ps in [("look", "up out after for over in on back down"), ("give", "up in away back out over"), ("find", "out"), ("put", "on off up down away out back in over"),
              ("take", "off on up over out away back down in"), ("turn", "on off up down over out in back away"), ("get", "on off up down out in over back away"),
              ("run", "out away over up down off in"), ("come", "across back in out up down on over off away"), ("set", "off up out back down in"),
              ("pick", "up out on"), ("grow", "up out"), ("break", "down up out in off away"), ("fill", "in up out"), ("go", "on off out up down in over back away"),
              ("wake", "up"), ("sit", "down up in back out on"), ("call", "back off up out in on"), ("throw", "away out up off in"), ("carry", "on out off over away"),
              ("show", "off up"), ("make", "up out off over"), ("check", "in out up over on")] for p in ps.split()}

    def phrasal(self):
        R = self.R
        ALLP = sorted({x[2].replace(" me", "").replace(" you", "").replace(" it", "") for x in self.PHRASAL})

        def f():
            pv, fr, a, de = R.choice(self.PHRASAL)
            de = getattr(self.P, "PHRASAL_L1", {}).get(pv, de)
            verb, *parts = pv.split(" ")
            # wrong particles with the same verb form
            form = a.split(" ")[0]
            pron = [w for w in a.split(" ")[1:] if w in ("me", "it", "you")]
            parts2 = [w for w in a.split(" ")[1:] if w not in ("me", "it", "you")]
            alts = ["up", "off", "on", "out", "down", "in", "away", "back", "over"]
            wr = []
            for alt in alts:
                if parts2 and alt != parts2[0]:
                    cand = " ".join([form] + pron + [alt] + parts2[1:])
                    if cand.replace(" me", "").replace(" you", "").replace(" it", "") not in ALLP and cand != a:
                        wr.append(cand)
            R.shuffle(wr)
            return self.mk(self.t("phrasal_q", de=de) + " " + fr % BL, a, wr, self.t("phrasal", w=pv, de=de, s=fr % a))
        return f

    # ------------------------------------------------------------------ word formation
    WF = [("noun", "decide", "decision", ["decidement", "deciding", "decidation"]), ("noun", "invent", "invention", ["inventment", "inventness", "inventity"]),
          ("noun", "improve", "improvement", ["improvation", "improvity", "improveness"]), ("noun", "happy", "happiness", ["happyness", "happity", "happiment"]),
          ("noun", "kind", "kindness", ["kindity", "kindment", "kindation"]), ("noun", "possible", "possibility", ["possibleness", "possiblement", "possiblation"]),
          ("noun", "educate", "education", ["educatement", "educateness", "educativity"]), ("noun", "develop", "development", ["developation", "developness", "developity"]),
          ("noun", "free", "freedom", ["freeness", "freeity", "freement"]), ("noun", "friend", "friendship", ["friendhood", "friendness", "friendity"]),
          ("noun", "child", "childhood", ["childship", "childness", "childity"]), ("noun", "pollute", "pollution", ["pollutement", "polluteness", "pollutity"]),
          ("noun", "explain", "explanation", ["explainment", "explaination", "explainness"]), ("noun", "describe", "description", ["describation", "describement", "describeness"]),
          ("noun", "dark", "darkness", ["darkity", "darkment", "darkdom"]), ("noun", "employ", "employment", ["employation", "employness", "employity"]),
          ("noun", "popular", "popularity", ["popularness", "popularment", "popularation"]), ("noun", "communicate", "communication", ["communicatement", "communicateness", "communicativity"]),
          ("adj", "danger", "dangerous", ["dangerful", "dangery", "dangerable"]), ("adj", "help", "helpful", ["helpous", "helpable", "helpy"]),
          ("adj", "success", "successful", ["successous", "successy", "successable"]), ("adj", "comfort", "comfortable", ["comfortful", "comfortous", "comforty"]),
          ("adj", "fame", "famous", ["fameful", "famy", "fameable"]), ("adj", "health", "healthy", ["healthful", "healthous", "healthable"]),
          ("adj", "nature", "natural", ["natureful", "naturous", "naturable"]), ("adj", "use", "useful", ["useous", "usy", "usical"]),
          ("adj", "music", "musical", ["musicful", "musicous", "musicy"]), ("adj", "wonder", "wonderful", ["wonderous", "wondery", "wonderable"]),
          ("adj", "sun", "sunny", ["sunful", "sunous", "sunable"]), ("adj", "care", "careful", ["careous", "cary", "careable"]),
          ("adj", "environment", "environmental", ["environmentful", "environmentous", "environmenty"]), ("adj", "power", "powerful", ["powerous", "powery", "powerable"]),
          ("opp", "happy", "unhappy", ["inhappy", "dishappy", "imhappy"]), ("opp", "possible", "impossible", ["unpossible", "inpossible", "dispossible"]),
          ("opp", "honest", "dishonest", ["unhonest", "inhonest", "imhonest"]), ("opp", "legal", "illegal", ["unlegal", "inlegal", "dislegal"]),
          ("opp", "regular", "irregular", ["unregular", "inregular", "disregular"]), ("opp", "polite", "impolite", ["unpolite", "inpolite", "dispolite"]),
          ("opp", "correct", "incorrect", ["uncorrect", "imcorrect", "discorrect"]), ("opp", "agree", "disagree", ["unagree", "inagree", "misagree"]),
          ("opp", "like", "dislike", ["unlike", "inlike", "imlike"]), ("opp", "friendly", "unfriendly", ["infriendly", "disfriendly", "imfriendly"]),
          ("opp", "responsible", "irresponsible", ["unresponsible", "inresponsible", "disresponsible"]), ("opp", "patient", "impatient", ["unpatient", "inpatient", "dispatient"]),
          ("opp", "understand", "misunderstand", ["ununderstand", "disunderstand", "inunderstand"]), ("opp", "expensive", "inexpensive", ["unexpensive", "disexpensive", "imexpensive"]),
          ("opp", "fair", "unfair", ["infair", "disfair", "imfair"]), ("opp", "visible", "invisible", ["unvisible", "disvisible", "imvisible"]),
          ("noun", "weak", "weakness", ["weakity", "weakment", "weakation"]), ("noun", "argue", "argument", ["arguation", "argueness", "arguity"]),
          ("noun", "inform", "information", ["informment", "informness", "informity"]), ("noun", "ill", "illness", ["illity", "illment", "illdom"]),
          ("adj", "luck", "lucky", ["luckful", "luckous", "luckable"]), ("adj", "beauty", "beautiful", ["beautous", "beauty-able", "beautical"]),
          ("adj", "rain", "rainy", ["rainful", "rainous", "rainable"]), ("adj", "fashion", "fashionable", ["fashionful", "fashionous", "fashiony"]),
          ("opp", "tidy", "untidy", ["intidy", "distidy", "imtidy"]), ("opp", "perfect", "imperfect", ["unperfect", "inperfect", "disperfect"]),
          ("opp", "appear", "disappear", ["unappear", "inappear", "misappear"]), ("opp", "lucky", "unlucky", ["inlucky", "dislucky", "imlucky"]),
          ("person", "teach", "teacher", ["teachist", "teachor", "teachian"]), ("person", "art", "artist", ["arter", "artor", "artian"]),
          ("person", "act", "actor", ["acter", "actist", "actian"]), ("person", "music", "musician", ["musicer", "musicist", "musicor"]),
          ("person", "science", "scientist", ["sciencer", "sciencor", "sciencian"]), ("person", "visit", "visitor", ["visiter", "visitist", "visitian"]),
          ("person", "journal", "journalist", ["journaler", "journalor", "journalian"]), ("person", "invent", "inventor", ["inventer", "inventist", "inventian"])]

    def word_form(self, kinds=None):
        R = self.R
        rows = [r for r in self.WF if kinds is None or r[0] in kinds]

        def f():
            k, base, good, wr = R.choice(rows)
            q = self.t("wf_" + k, w=base)
            return self.mk(q, good, list(wr), self.t("wf_e_" + k, w=base, form=good))
        return f

    # ------------------------------------------------------------------ participle clauses
    PART = [("The boy who is sitting next to Emma is my cousin.", "The boy sitting next to Emma is my cousin.", "pres"),
            ("The car which was stolen yesterday has been found.", "The car stolen yesterday has been found.", "past"),
            ("People who live in big cities often feel stressed.", "People living in big cities often feel stressed.", "pres"),
            ("The book which was written by my aunt is a bestseller.", "The book written by my aunt is a bestseller.", "past"),
            ("The girl who is wearing a red dress is my sister.", "The girl wearing a red dress is my sister.", "pres"),
            ("The goods which are sold in this shop are cheap.", "The goods sold in this shop are cheap.", "past"),
            ("Students who want to join the club should see Mr Lee.", "Students wanting to join the club should see Mr Lee.", "pres"),
            ("The photos which were taken at the party are great.", "The photos taken at the party are great.", "past"),
            ("The man who is talking to the teacher is my dad.", "The man talking to the teacher is my dad.", "pres"),
            ("The houses which were built in the 1960s are very small.", "The houses built in the 1960s are very small.", "past"),
            ("The train which leaves at six goes to London.", "The train leaving at six goes to London.", "pres"),
            ("The languages which are spoken in Switzerland are German, French, Italian and Romansh.", "The languages spoken in Switzerland are German, French, Italian and Romansh.", "past"),
            ("Children who play outside are often healthier.", "Children playing outside are often healthier.", "pres"),
            ("The money which was found on the bus was given to the police.", "The money found on the bus was given to the police.", "past"),
            ("While I was walking home, I met an old friend.", "Walking home, I met an old friend.", "adv"),
            ("Because she felt tired, she went to bed early.", "Feeling tired, she went to bed early.", "adv"),
            ("After he had finished his homework, he played football.", "Having finished his homework, he played football.", "adv_perf"),
            ("As he didn’t know the way, he asked a policeman.", "Not knowing the way, he asked a policeman.", "adv"),
            ("When she opened the door, she saw a big parcel.", "Opening the door, she saw a big parcel.", "adv"),
            ("After they had eaten lunch, they went for a walk.", "Having eaten lunch, they went for a walk.", "adv_perf")]

    def participle(self):
        R = self.R

        def f():
            long, short, k = R.choice(self.PART)
            words = short.split(" ")
            wr = []
            if k == "pres":
                m = re.search(r"(\w+ing)\b", short)
                ingw = m.group(1)
                base = ingw[:-3]
                wr = [short.replace(ingw, "is " + ingw, 1), short.replace(ingw, pp(base) if pp(base) != base else base + "ed", 1), short.replace(ingw, "who " + ingw, 1)]
            elif k == "past":
                m = re.search(r" (\w+) (yesterday|by|in|on|at)\b", short)
                part = m.group(1)
                wr = [short.replace(" %s " % part, " was %s " % part, 1), short.replace(" %s " % part, " %s " % ing(self._base_of(part)), 1), short.replace(" %s " % part, " which %s " % part, 1)]
            else:
                first = words[0]
                rest = " ".join(words[1:])
                if k == "adv_perf":
                    w2 = words[1]
                    wr = ["Have %s %s" % (w2, " ".join(words[2:])), "Had %s %s" % (w2, " ".join(words[2:])), "Having %s %s" % (self._base_of(w2), " ".join(words[2:]))]
                else:
                    wr = ["%s %s" % (first[:-3] if first != "Not" else "Not", rest), "%s %s" % (cap(pp(self._base_of(first.lower()))) if first != "Not" else "Not known", rest), "Been %s" % short[0].lower() + short[1:]]
            return self.mk(self.t("part_q", s=long), short, wr, self.t("part_" + k, s=short))
        return f

    def _base_of(self, w):
        for v in list(IRREG) + REGULAR + ["sit", "wear", "want", "talk", "leave", "live", "play", "walk", "feel", "know", "open", "build", "steal", "write", "sell", "take", "speak", "find", "finish", "eat"]:
            if w in (v, ing(v), pp(v), past(v)):
                return v
        return w

    # ------------------------------------------------------------------ collocations (make / do / take / have …)
    COLL = [("make", "a mistake"), ("make", "a decision"), ("make", "a phone call"), ("make", "friends"), ("make", "noise"), ("make", "a cake"), ("make", "money"),
            ("make", "an effort"), ("make", "progress"), ("make", "the bed"), ("do", "homework"), ("do", "the shopping"), ("do", "sport"), ("do", "the washing-up"),
            ("do", "your best"), ("do", "a favour"), ("do", "an exam"), ("do", "research"), ("do", "the housework"), ("take", "a photo"), ("take", "a break"),
            ("take", "a bus"), ("take", "a shower"), ("take", "part in"), ("take", "care of"), ("take", "a seat"), ("have", "breakfast"), ("have", "a party"),
            ("have", "fun"), ("have", "a good time"), ("have", "a look"), ("have", "a rest"), ("pay", "attention"), ("pay", "a visit"), ("keep", "a secret"),
            ("keep", "in touch"), ("tell", "the truth"), ("tell", "a lie"), ("say", "sorry"), ("catch", "a cold"), ("break", "a promise"), ("save", "time"),
            ("spend", "time"), ("give", "advice"), ("get", "married"), ("get", "lost")]
    COLL_FR = {"a mistake": "Everybody can %s a mistake.", "a decision": "We have to %s a decision now.", "a phone call": "Can I %s a phone call?",
               "friends": "It’s easy to %s friends at this school.", "noise": "Please don’t %s so much noise!", "a cake": "Let’s %s a cake for Mum’s birthday.",
               "money": "He wants to %s a lot of money.", "an effort": "You must %s an effort to be on time.", "progress": "Your English is getting better – you %s good progress.",
               "the bed": "%s your bed every morning!", "homework": "I always %s my homework after lunch.", "the shopping": "Can you %s the shopping today?",
               "sport": "I %s sport three times a week.", "the washing-up": "Whose turn is it to %s the washing-up?", "your best": "Just %s your best!",
               "a favour": "Could you %s me a favour?", "an exam": "She has to %s an exam next week.", "research": "Scientists %s research on climate change.",
               "the housework": "We share the work: everybody helps to %s the housework.", "a photo": "Can you %s a photo of us?", "a break": "Let’s %s a break.",
               "a bus": "We can %s a bus to the city centre.", "a shower": "I %s a shower every morning.", "part in": "Ten schools will %s part in the competition.",
               "care of": "Who will %s care of the cat?", "a seat": "Please %s a seat.", "breakfast": "We %s breakfast at seven.", "a party": "Let’s %s a party!",
               "fun": "%s fun at the concert!", "a good time": "Did you %s a good time?", "a look": "Can I %s a look at your photos?", "a rest": "You look tired. %s a rest!",
               "attention": "Please %s attention to the next slide.", "a visit": "We will %s a visit to our grandparents.", "a secret": "Can you %s a secret?",
               "in touch": "Let’s %s in touch after the holidays.", "the truth": "Always %s the truth.", "a lie": "Don’t %s a lie!", "sorry": "You should %s sorry to her.",
               "a cold": "Wear a coat or you will %s a cold.", "a promise": "Never %s a promise.", "time": "The new road will %s time.",
               "advice": "Can you %s me some advice?", "married": "They want to %s married next year.", "lost": "Take a map so you don’t %s lost."}

    def collocation(self, verbs=None):
        R = self.R
        rows = [r for r in self.COLL if verbs is None or r[0] in verbs]

        def f():
            v, o = R.choice(rows)
            fr = self.COLL_FR[o]
            if o == "time" and R.random() < 0.5:
                fr, v = "I %s a lot of time with my friends.", "spend"
            capf = fr.startswith("%s")
            others = ["make", "do", "take", "have", "give", "get", "say", "tell", "keep", "pay", "spend"]
            # verbs that would also be right
            ok = {v} | {x for x, y in self.COLL if y == o}
            wr = [cap(x) if capf else x for x in others if x not in ok]
            a = cap(v) if capf else v
            return self.mk(self.t("fill") + " " + fr % BL, a, wr[:6], self.t("coll", s=(fr % a)))
        return f

    # ------------------------------------------------------------------ I wish / if only
    WISH = [("I wish I %s (have) a dog.", "had", ["have", "would have", "had had"], "wish_now"), ("I wish I %s (be) taller.", "were", ["am", "would be", "had been"], "wish_now"),
            ("I wish I %s (can) speak Spanish.", "could", ["can", "would can", "had can"], "wish_now"), ("I wish it %s (not / rain) so much here.", "didn’t rain", ["doesn’t rain", "won’t rain", "hadn’t rained"], "wish_now"),
            ("I wish I %s (know) the answer.", "knew", ["know", "would know", "have known"], "wish_now"), ("I wish we %s (live) by the sea.", "lived", ["live", "would live", "have lived"], "wish_now"),
            ("I wish I %s (not / eat) so much cake yesterday.", "hadn’t eaten", ["didn’t eat", "wouldn’t eat", "haven’t eaten"], "wish_past"),
            ("I wish I %s (study) harder for the test last week.", "had studied", ["studied", "would study", "have studied"], "wish_past"),
            ("She wishes she %s (go) to the party last Saturday.", "had gone", ["went", "would go", "has gone"], "wish_past"),
            ("I wish you %s (stop) talking so loudly!", "would stop", ["stopped", "had stopped", "stop"], "wish_would"),
            ("I wish my brother %s (tidy) his room for once!", "would tidy", ["tidied", "tidies", "had tidied"], "wish_would"),
            ("If only I %s (have) more time!", "had", ["have", "would have", "had had"], "wish_now"),
            ("If only we %s (not / miss) the train yesterday!", "hadn’t missed", ["didn’t miss", "wouldn’t miss", "haven’t missed"], "wish_past"),
            ("I wish I %s (be) on holiday now.", "were", ["am", "would be", "have been"], "wish_now"), ("He wishes he %s (be) older.", "were", ["is", "would be", "has been"], "wish_now"),
            ("I wish I %s (not / say) that to her.", "hadn’t said", ["didn’t say", "wouldn’t say", "don’t say"], "wish_past")]

    def wish(self):
        R = self.R

        def f():
            fr, a, wr, k = R.choice(self.WISH)
            return self.mk(self.t("fill") + " " + fr % BL, a, wr, self.t(k, s=re.sub(r" \([^)]*\)", "", fr % a)))
        return f

    # ------------------------------------------------------------------ reported speech: time and place words
    RS_TIME = [("now", "then"), ("today", "that day"), ("tomorrow", "the next day"), ("yesterday", "the day before"), ("next week", "the following week"),
               ("last week", "the week before"), ("here", "there"), ("this", "that"), ("ago", "before"), ("tonight", "that night")]

    def rs_time(self):
        R = self.R
        FR = {"now": ("„I’m busy now,“ said Tom.", "Tom said that he was busy %s."), "today": ("„It’s my birthday today,“ said Lisa.", "Lisa said that it was her birthday %s."),
              "tomorrow": ("„I’ll call you tomorrow,“ said Ben.", "Ben said that he would call me %s."), "yesterday": ("„I saw a fox yesterday,“ said Amy.", "Amy said that she had seen a fox %s."),
              "next week": ("„We’re moving next week,“ said Sam.", "Sam said that they were moving %s."), "last week": ("„I was ill last week,“ said Grace.", "Grace said that she had been ill %s."),
              "here": ("„I like it here,“ said Mia.", "Mia said that she liked it %s."), "this": ("„This book is great,“ said Leo.", "Leo said that %s book was great."),
              "ago": ("„I moved to Leeds two years ago,“ said Kate.", "Kate said that she had moved to Leeds two years %s."), "tonight": ("„I’m going out tonight,“ said Jack.", "Jack said that he was going out %s.")}

        def f():
            d, rep = R.choice(self.RS_TIME)
            orig, frame = FR[d]
            wr = [x[1] for x in self.RS_TIME if x[1] != rep]
            q = self.t("report_time", d=orig) + " " + frame % BL
            return self.mk(q, rep, R.sample(wr, 4), self.t("rs_time", w=d, form=rep))
        return f

    # ------------------------------------------------------------------ formal and informal language
    FORMAL = [("Dear Sir or Madam,", ["Hi guys,", "Hey there,", "Hello mate,"], "greet"), ("Yours faithfully,", ["Love,", "See you,", "Cheers,"], "close_ff"),
              ("Yours sincerely,", ["Lots of love,", "Bye for now,", "Take care, mate,"], "close_s"), ("I am writing to apply for the job as a waiter.", ["I want the job as a waiter.", "Give me the waiter job, please.", "Hey, I wanna be a waiter."], "purpose"),
              ("I look forward to hearing from you.", ["Write back soon!", "Talk soon!", "Hope to hear from you, mate."], "end"),
              ("I would be grateful if you could send me more information.", ["Send me more info.", "Tell me more, OK?", "I want more information now."], "request"),
              ("Could you please tell me when the course starts?", ["When does the course start, then?", "Tell me when the course starts.", "Course start – when?"], "request"),
              ("I am afraid I will not be able to attend the meeting.", ["Sorry, can’t come.", "I won’t come, sorry, mate.", "No way I’m coming."], "decline"),
              ("Thank you for your letter of 3 May.", ["Thanks for your letter!", "Cheers for writing!", "Great to get your letter!"], "thanks"),
              ("I would like to complain about the service in your hotel.", ["Your hotel was rubbish.", "The service was awful, OK?", "I’m really angry about your silly hotel."], "complain"),
              ("Please find attached my CV.", ["Here’s my CV, have a look!", "My CV is in the email somewhere.", "I sent you my CV, check it out."], "attach"),
              ("I am interested in the summer job advertised on your website.", ["I saw your job ad and I want it.", "Your job looks cool!", "Hey, is the summer job still free?"], "purpose"),
              ("I apologise for the late reply.", ["Sorry I’m so late, lol.", "Oops, late again!", "Sorry, mate, I forgot."], "apology"),
              ("Should you have any questions, please do not hesitate to contact me.", ["Just ask if you want.", "Any questions? Text me!", "Call me if you like."], "offer")]

    def formal(self):
        R = self.R

        def f():
            good, wr, k = R.choice(self.FORMAL)
            return self.mk(self.t("formal_q"), good, wr, self.t("formal_" + k, s=good))
        return f

    # ------------------------------------------------------------------ typical mistakes (which sentence is correct?)
    ERR = [("I have lived here for three years.", ["I live here since three years.", "I am living here since three years.", "I have lived here since three years."], "since_for"),
           ("I am looking forward to seeing you.", ["I am looking forward to see you.", "I look forward to see you.", "I am looking forward seeing you."], "look_forward"),
           ("She is good at maths.", ["She is good in maths.", "She is well in maths.", "She is good on maths."], "good_at"),
           ("I didn’t see him yesterday.", ["I haven’t seen him yesterday.", "I didn’t saw him yesterday.", "I not saw him yesterday."], "past"),
           ("He doesn’t like fish.", ["He don’t like fish.", "He doesn’t likes fish.", "He not likes fish."], "ps_neg"),
           ("There are a lot of people here.", ["There are much people here.", "There is a lot of people here.", "It has a lot of people here."], "there_are"),
           ("I’m interested in history.", ["I’m interesting in history.", "I’m interested for history.", "I interest me for history."], "interested"),
           ("We discussed the problem.", ["We discussed about the problem.", "We discussed over the problem.", "We have discussed about the problem."], "discuss"),
           ("I’m 15 years old.", ["I have 15 years.", "I am 15 years.", "I have 15 years old."], "age"),
           ("If it rains, we will stay at home.", ["If it will rain, we will stay at home.", "If it rains, we stay at home tomorrow.", "If it would rain, we will stay at home."], "if1"),
           ("I go to school by bus every day.", ["I go every day with the bus to school.", "I go to school with the bus every day.", "Every day go I to school by bus."], "word_order"),
           ("She explained the problem to me.", ["She explained me the problem.", "She explained to me the problem.", "She has explained me the problem."], "explain"),
           ("My brother is older than me.", ["My brother is older as me.", "My brother is more old than me.", "My brother is older then me."], "than"),
           ("The news is good.", ["The news are good.", "The newses are good.", "The new is good."], "news"),
           ("I need some information.", ["I need some informations.", "I need an information.", "I need many informations."], "information"),
           ("He gave me some good advice.", ["He gave me some good advices.", "He gave me a good advice.", "He gave me many advices."], "advice"),
           ("I’m used to getting up early.", ["I’m used to get up early.", "I use to getting up early.", "I’m using to get up early."], "used_to"),
           ("Everybody knows the answer.", ["Everybody know the answer.", "Everybody are knowing the answer.", "Everybodys know the answer."], "everybody"),
           ("I agree with you.", ["I am agree with you.", "I agree to you.", "I’m agreeing you."], "agree"),
           ("He made me laugh.", ["He made me to laugh.", "He made me laughing.", "He made that I laughed."], "make_let"),
           ("Let me help you.", ["Let me to help you.", "Let me helping you.", "Let that I help you."], "make_let"),
           ("I want you to come.", ["I want that you come.", "I want you come.", "I want that you will come."], "want_you"),
           ("How long have you known her?", ["How long do you know her?", "Since when do you know her?", "How long are you knowing her?"], "since_for"),
           ("I’m afraid of spiders.", ["I have fear of spiders.", "I’m afraid from spiders.", "I’m afraid before spiders."], "afraid"),
           ("It depends on the weather.", ["It depends from the weather.", "It depends of the weather.", "It depends about the weather."], "depend"),
           ("She has been waiting for an hour.", ["She is waiting since an hour.", "She waits since one hour.", "She has been waiting since an hour."], "since_for"),
           ("Did you enjoy yourself at the party?", ["Did you enjoy at the party?", "Did you enjoy you at the party?", "Have you enjoyed yourself at the party yesterday?"], "enjoy"),
           ("I don’t have any money.", ["I don’t have no money.", "I have any money.", "I don’t have some money."], "any"),
           ("Can you lend me your pen?", ["Can you borrow me your pen?", "Can you lend your pen to I?", "Can you borrow your pen to me?"], "lend"),
           ("When I was a child, I lived in Bonn.", ["When I was a child, I have lived in Bonn.", "As I was a child, I lived in Bonn.", "If I was a child, I lived in Bonn."], "when_as")]

    def errors(self, keys=None):
        R = self.R
        rows = [r for r in getattr(self.P, "ERR", self.ERR) if keys is None or r[2] in keys]

        def f():
            good, wr, k = R.choice(rows)
            return self.mk(self.t("which_right"), good, wr, self.t("err_" + k, s=good))
        return f

    WO = [("I", "go", "to school", "every day"), ("We", "played", "football", "yesterday"), ("She", "visits", "her grandma", "on Sundays"),
          ("They", "watched", "a film", "last night"), ("He", "reads", "the newspaper", "every morning"), ("I", "met", "my friends", "in town on Saturday"),
          ("We", "are going", "to London", "next week"), ("My dad", "drinks", "coffee", "in the morning"), ("Emma", "did", "her homework", "after school"),
          ("I", "saw", "Tom", "at the station yesterday")]

    def word_order(self):
        R = self.R

        def f():
            s, v, o, t = R.choice(self.WO)
            good = "%s %s %s %s." % (s, v, o, t)
            wr = ["%s %s %s %s." % (s, v, t, o), "%s %s %s %s." % (cap(t), v, low(s), o), "%s %s %s %s." % (s, o, v, t), "%s %s %s %s." % (s, t, v, o)]
            return self.mk(self.t("which_order"), good, wr, self.t("word_order", s=good))
        return f

    ARTICLES = [("I love %s music.", "no", "general"), ("%s sun is very hot today.", "The", "unique"), ("She plays %s tennis.", "no", "sport"),
                ("He plays %s guitar.", "the", "instrument"), ("We go to %s school by bus.", "no", "institution"), ("Can you close %s door, please?", "the", "specific"),
                ("%s life is beautiful.", "no", "general"), ("My sister is %s doctor.", "a", "job"), ("I had %s breakfast at seven.", "no", "meal"),
                ("%s children love games.", "no", "general_pl"), ("%s Thames flows through London.", "The", "river"), ("She lives in %s Germany.", "no", "country"),
                ("They live in %s USA.", "the", "country_the"), ("I want to be %s engineer.", "an", "job"), ("%s nature is important for us.", "no", "general"),
                ("Look at %s moon!", "the", "unique"), ("We went to %s cinema last night.", "the", "specific"), ("He is in %s hospital with a broken leg.", "no", "institution")]

    def articles(self):
        R = self.R

        def f():
            fr, a, k = R.choice(self.ARTICLES)
            capf = fr.startswith("%s")
            ch = {"no": self.t("no_article"), "the": "the", "The": "The", "a": "a", "an": "an"}
            ans = ch[a]
            pool = ["the", "a", "an", self.t("no_article")]
            if capf:
                pool = ["The", "A", "An", self.t("no_article")]
            wr = [x for x in pool if x != ans]
            s = (fr % ("" if a == "no" else a)).replace("  ", " ").strip()
            s = cap(s)
            return self.mk(self.t("fill_article") + " " + fr % BL, ans, wr, self.t("art_" + k, s=s))
        return f

    # ------------------------------------------------------------------ numbers, time, dates
    ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen",
            "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    TENS = {20: "twenty", 30: "thirty", 40: "forty", 50: "fifty", 60: "sixty", 70: "seventy", 80: "eighty", 90: "ninety"}

    def word_num(self, n):
        if n < 20:
            return self.ONES[n]
        if n == 100:
            return "a hundred"
        t, o = n // 10 * 10, n % 10
        return self.TENS[t] + ("-" + self.ONES[o] if o else "")

    def numbers(self, lo=1, hi=20):
        R = self.R

        def bad(n):
            w = self.word_num(n)
            out = []
            if 13 <= n <= 19:
                out += [self.word_num((n - 10) * 10) if (n - 10) * 10 in self.TENS else None, w.replace("teen", "ty")]
            if n in self.TENS or (n > 20 and n % 10):
                t = n // 10 * 10
                if 2 <= t // 10 <= 9 and t // 10 + 10 < 20:
                    out.append(self.ONES[t // 10 + 10] + ("-" + self.ONES[n % 10] if n % 10 else ""))
            out += [w.replace("forty", "fourty"), w.replace("fifteen", "fiveteen").replace("fifty", "fivety"), w.replace("twelve", "twelf"),
                    w.replace("eight", "eigth"), w.replace("nine", "nein"), w.replace("three", "tree"), w.replace("-", " ")]
            if n > 20 and n % 10:
                out.append(self.ONES[n % 10] + "-" + self.TENS[n // 10 * 10])
                out.append(self.ONES[n % 10] + "-and-" + self.TENS[n // 10 * 10])
            if n < hi:
                out.append(self.word_num(n + 1))
            if n > lo:
                out.append(self.word_num(n - 1))
            return [x for x in out if x and x != w]

        def f():
            n = R.randint(lo, hi)
            w = self.word_num(n)
            if R.random() < 0.5:
                return self.mk(self.t("num_word", n=n), w, bad(n), self.t("num", n=n, w=w))
            other = [self.word_num(m) for m in R.sample([x for x in range(max(0, lo - 3), hi + 4) if x != n and x <= 100], 3)]
            if 13 <= n <= 19 or n in self.TENS:
                other = [self.word_num(m) for m in {n + 10 if n < 20 and n + 10 > 19 else n - 1, (n - 10) * 10 if 13 <= n <= 19 else n // 10 + 10 if n // 10 + 10 < 20 else n - 2, n + 1} if 0 <= m <= 100 and m != n]
            return self.mk(self.t("word_num", w=w), str(n), [str(m) for m in ([(n - 10) * 10 if 13 <= n <= 19 else None, n // 10 + 10 if n in self.TENS and n // 10 + 10 < 20 else None, n + 1, n - 1, n + 2] ) if m is not None and 0 <= m <= 100], self.t("num", n=n, w=w))
        return f

    def num_sum(self, hi=20):
        """three plus four = seven"""
        R = self.R

        def f():
            op = R.choice("+-")
            if op == "+":
                a = R.randint(1, hi - 1); b = R.randint(1, hi - a); r = a + b
                q = "%s plus %s = %s" % (self.word_num(a), self.word_num(b), BL)
            else:
                a = R.randint(2, hi); b = R.randint(1, a - 1); r = a - b
                q = "%s minus %s = %s" % (self.word_num(a), self.word_num(b), BL)
            wr = [self.word_num(x) for x in (r - 1, r + 1, r + 2, r - 2, r + 10 if r < 10 else r - 10) if 1 <= x <= max(hi, 20) and x != r]
            return self.mk(self.t("num_sum") + " " + q, self.word_num(r), wr,
                           self.t("num_sum_e", s="%d %s %d = %d" % (a, op.replace("-", "−"), b, r), w=self.word_num(r)))
        return f

    ORD = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth", 10: "tenth", 11: "eleventh",
           12: "twelfth", 13: "thirteenth", 14: "fourteenth", 15: "fifteenth", 16: "sixteenth", 17: "seventeenth", 18: "eighteenth", 19: "nineteenth",
           20: "twentieth", 21: "twenty-first", 22: "twenty-second", 23: "twenty-third", 24: "twenty-fourth", 25: "twenty-fifth", 26: "twenty-sixth",
           27: "twenty-seventh", 28: "twenty-eighth", 29: "twenty-ninth", 30: "thirtieth", 31: "thirty-first"}
    MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

    @staticmethod
    def sfx(n):
        return "%d%s" % (n, "th" if 11 <= n % 100 <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))

    def ordinals(self):
        R = self.R

        def f():
            n = R.randint(1, 31)
            a = self.ORD[n]
            w = self.word_num(n) if n < 100 else ""
            wr = [w + "th", w, w.replace("y", "ieth") if w.endswith("y") else w + "st", a.replace("th", "st") if a.endswith("th") else a + "th",
                  {1: "oneth", 2: "twoth", 3: "threeth", 5: "fiveth", 8: "eightth", 9: "nineth", 12: "twelveth", 20: "twentyth", 22: "twenty-twoth", 21: "twenty-oneth", 23: "twenty-threeth", 30: "thirtyth", 31: "thirty-oneth"}.get(n)]
            if R.random() < 0.5:
                return self.mk(self.t("ord_word", n=self.sfx(n)), a, wr, self.t("ord", n=self.sfx(n), w=a))
            num = self.sfx(n)
            wr2 = ["%d%s" % (n, s) for s in ("st", "nd", "rd", "th") if "%d%s" % (n, s) != num]
            return self.mk(self.t("ord_short", w=a), num, wr2, self.t("ord", n=num, w=a))
        return f

    def dates(self):
        R = self.R

        def f():
            d, m = R.randint(1, 28), R.randrange(12)
            num = self.sfx(d)
            a = "the %s of %s" % (self.ORD[d], self.MONTHS[m])
            wr = ["the %s of %s" % (self.word_num(d), self.MONTHS[m]), "the %s %s" % (self.MONTHS[m], self.ORD[d]),
                  "the %s of %s" % (self.ORD[d], self.MONTHS[(m + 1) % 12]), "the %s of %s" % (self.ORD[min(d + 1, 28)] if d < 28 else self.ORD[d - 1], self.MONTHS[m])]
            return self.mk(self.t("say_date", d="%d.%d." % (d, m + 1)), a, wr, self.t("date", s="%s %s – the %s of %s" % (num, self.MONTHS[m], self.ORD[d], self.MONTHS[m])))
        return f

    def days_months(self):
        R = self.R

        def f():
            k = R.randrange(4)
            if k == 0:
                i = R.randrange(7)
                q = self.t("day_after", w=self.DAYS[i])
                a = self.DAYS[(i + 1) % 7]
                return self.mk(q, a, [self.DAYS[(i - 1) % 7], self.DAYS[(i + 2) % 7], self.DAYS[(i + 3) % 7], self.DAYS[i]], self.t("days_list"))
            if k == 1:
                i = R.randrange(12)
                q = self.t("month_after", w=self.MONTHS[i])
                a = self.MONTHS[(i + 1) % 12]
                return self.mk(q, a, [self.MONTHS[(i - 1) % 12], self.MONTHS[(i + 2) % 12], self.MONTHS[(i + 6) % 12]], self.t("months_list"))
            if k == 2:
                i = R.randrange(12)
                q = self.t("month_n", n=i + 1)
                return self.mk(q, self.MONTHS[i], [self.MONTHS[(i + d) % 12] for d in (1, -1, 2, 6)], self.t("months_list"))
            w = R.choice(self.DAYS + self.MONTHS)
            bad = [w.lower(), w.replace("ue", "eu").replace("ues", "eus") if "ue" in w else w[:-1] if len(w) > 5 else w + "e",
                   {"Wednesday": "Wensday", "February": "Febuary", "Thursday": "Thurstday", "Saturday": "Saterday", "Tuesday": "Tusday",
                    "Monday": "Mondey", "Friday": "Fryday", "Sunday": "Sonday", "January": "Januar", "March": "Märch", "May": "Mai",
                    "June": "Juni", "July": "Juli", "August": "Augusst", "September": "Septemper", "October": "Oktober", "November": "Novembar",
                    "December": "Dezember", "April": "Aprill"}[w]]
            return self.mk(self.t("spell_right"), w, bad, self.t("cap_days", w=w))
        return f

    def clock_time(self, step=30):
        R = self.R

        def say(h, m):
            hh = lambda x: self.word_num((x - 1) % 12 + 1)
            if m == 0:
                return "It’s %s o’clock." % hh(h)
            if m == 30:
                return "It’s half past %s." % hh(h)
            if m == 15:
                return "It’s quarter past %s." % hh(h)
            if m == 45:
                return "It’s quarter to %s." % hh(h + 1)
            if m < 30:
                return "It’s %s past %s." % (self.word_num(m), hh(h))
            return "It’s %s to %s." % (self.word_num(60 - m), hh(h + 1))

        def f():
            h = R.randint(1, 12)
            m = R.choice([0, 30] if step == 30 else [0, 15, 30, 45] if step == 15 else list(range(0, 60, 5)))
            a = say(h, m)
            wr = [say(h, (m + 30) % 60) if m in (0, 30) else say(h, 60 - m if m != 30 else 0), say(h + 1, m), say(h - 1, m),
                  "It’s half %s." % self.word_num(h % 12 + 1) if m == 30 else None,
                  "It’s half past %s." % self.word_num(h % 12 + 1) if m == 30 else None]
            if m in (15, 45):
                wr += [say(h, 60 - m)]
            svg = self.P.clock(h, m)
            q = "%s%s" % (svg, self.t("what_time"))
            ex = self.t("time_half") if m == 30 else self.t("time_qtr") if m in (15, 45) else self.t("time_oclock") if m == 0 else self.t("time_5")
            return self.mk(q, a, wr, ex + " " + a)
        return f

    def money(self):
        R = self.R

        def f():
            p = R.randint(1, 19)
            c = R.choice([0, 50, 20, 99, 75, 30, 10, 5])
            num = "£%d.%02d" % (p, c) if c else "£%d" % p
            pw = "pound" if p == 1 else "pounds"
            a = ("%s %s %s" % (self.word_num(p), pw, self.word_num(c))) if c else "%s %s" % (self.word_num(p), pw)
            wr = ["%s %s" % (self.word_num(c) if c else self.word_num(p + 1), "pence" if c else "pounds"), ("%s pound %s" % (self.word_num(p), self.word_num(c))) if p != 1 else "%s pounds %s" % (self.word_num(p), self.word_num(c) if c else "zero"),
                  "%s %s %s" % (self.word_num(p + 1), "pounds", self.word_num(c)) if c else "%s euros" % self.word_num(p), "%s %s" % (self.word_num(p), "pound" if p != 1 else "pounds")]
            return self.mk(self.t("say_price", n=num), a, wr, self.t("price", s="%s = %s" % (num, a)))
        return f


import en_adv as _adv
_adv.install(En)


# ---------------------------------------------------------------------- “Which sentence is correct?”
# Gap-fill makers sometimes ask for the whole correct sentence instead (same options, put into the sentence).
CHOOSE_RATE = 0.3
CHOOSE = ["if1", "if2", "if3", "past_prog", "pp_progressive", "presperf_form", "since_for", "pp_or_past", "simple_or_prog", "will",
          "going_to", "future_mix", "obj_pron", "poss_pron", "poss_det", "reflexive", "some_any", "much_many", "adverb", "wish",
          "past_perfect", "when_while", "linking"]


def _to_sentence(self, it):
    fill = self.t("fill")
    q = it["q"]
    if not q.startswith(fill):
        return None
    body = q[len(fill):].strip()
    if body.count(BL) != 1 or "<" in body or "„" in body or "“" in body:
        return None
    opts = it["c"]
    if any(re.search(r"[/–—…]", o) for o in opts):
        return None
    ans = opts[it["a"]]
    b = re.sub(re.escape(BL) + r" \([^)]*\)", BL, body, count=1)
    b = re.sub(r" \([^)]*\)([.?!])$", r"\1", b)
    if "(" in b:
        return None

    def put(o):
        s = b.replace(BL, o, 1)
        s = re.sub(r"\s+", " ", s).strip()
        return s[0].upper() + s[1:]
    good = put(ans)
    return self.mk(self.t("adv_choose"), good, [put(o) for o in opts if o != ans], it["e"])


def _wrap(name):
    orig = getattr(En, name)

    def meth(self, *a, **k):
        mk = orig(self, *a, **k)

        def f():
            it = mk()
            if it and self.R.random() < CHOOSE_RATE:
                it2 = _to_sentence(self, it)
                if it2:
                    return it2
            return it
        f.__name__ = getattr(mk, "__name__", name)
        return f
    meth.__name__ = name
    setattr(En, name, meth)


for _n in CHOOSE:
    if hasattr(En, _n):
        _wrap(_n)
