# -*- coding: utf-8 -*-
"""UK English Year 1 – SPaG (English Appendix 1 and 2, Year 1). Very short sentences. All sentences written for this site."""
from uk_eng import item, lesson, q, cap
from ela_common import item_cs

# ------------------------------------------------------------ capital letters and full stops
S1 = ["the cat sat on the mat", "we went to the park", "my hat is red", "the sun is hot", "a frog can hop", "the bus is big", "the dog likes bones",
      "we can see a ship", "the bell rang", "it is raining", "the fish swim in the pond", "my bag is on the peg", "we had fish for tea", "the baby is asleep",
      "a bee is on the flower", "the cup is full", "my sock has a hole", "the moon is bright", "he kicked the ball", "she has a pet rabbit", "the shop is shut",
      "we sang a song", "the tree is tall", "the egg is in the nest", "the car is red", "my dad can swim", "the box is empty", "a duck is on the pond",
      "the cake is pink", "we play in the sand", "the pig is in the mud", "my mum has a van", "the lamp is on", "a cow eats grass", "the hen sat on her eggs",
      "we made a den", "the man has a hat", "the snow is cold", "my coat is wet", "the bird can fly"]


def u_caps_stops(U):
    R = U.R

    def m_ok():
        s = R.choice(S1)
        g = cap(s) + "."
        return item_cs("Which sentence is correct?", g, [s + ".", cap(s), s], "A sentence starts with a capital letter and ends with a full stop.")

    def m_miss():
        s = R.choice(S1)
        k = R.randrange(3)
        show = [s + ".", cap(s), s][k]
        a = ["a capital letter", "a full stop", "a capital letter and a full stop"][k]
        return item("What is missing?<br>%s" % q(show), a, [x for x in ["a capital letter", "a full stop", "a capital letter and a full stop", "a question mark"] if x != a],
                    "It should be: %s." % cap(s))

    def m_count():
        n = R.choice([1, 2, 3])
        ss = R.sample(S1, n)
        t = " ".join(cap(x) + "." for x in ss)
        return item("How many sentences are there?<br>%s" % q(t), str(n), [str(x) for x in [1, 2, 3, 4] if x != n], "Count the full stops. There %s %d." % ("is" if n == 1 else "are", n))

    def m_cap():
        s = R.choice(S1)
        w = s.split()[0]
        o = R.sample([x for x in s.split()[1:] if x != w and len(x) > 1], min(3, len([x for x in s.split()[1:] if x != w and len(x) > 1])))
        if len(o) < 3:
            return None
        return item("Which word needs a capital letter?<br>%s" % q(s + "."), w, o, "The first word of a sentence starts with a capital letter: <b>%s</b>." % cap(w))

    sets = U.sets([
        ("Which is correct?", [(m_ok, 20)]),
        ("What is missing?", [(m_miss, 20)]),
        ("How many sentences?", [(m_count, 20)]),
        ("Find the capital letter", [(m_cap, 14), (m_ok, 6)]),
        ("Mixed practice", [(m_miss, 8), (m_count, 6), (m_cap, 6)]),
    ])
    body = lesson("<p>A sentence starts with a <b>capital letter</b>.</p><p>It ends with a <b>full stop</b>.</p><p><i>The cat sat on the mat.</i></p>",
                  [("the sun is hot", ["Make the t a capital T.", "Put a full stop at the end."], "The sun is hot.")],
                  ["Forgetting the full stop.", "Starting with a small letter."])
    faq = [("What is a full stop?", "A dot at the end of a sentence."), ("Where does the capital letter go?", "On the first letter of the first word.")]
    return dict(area="P", std="Begin sentences with a capital letter and end them with a full stop (English Appendix 2, Year 1).",
                title="Capital Letters and Full Stops", short="Capital letters and full stops",
                meta="Free Year 1 worksheets: start a sentence with a capital letter and end it with a full stop. 100 questions with answers.",
                kb="Capital letter, then a full stop", ks="A sentence starts with a capital letter and ends with a full stop: The cat sat on the mat.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ question marks and exclamation marks
QU = ["can you swim", "where is my hat", "what is your name", "do you like jam", "is it hot today", "who is at the door", "how old are you", "will you play with me",
      "are you ready", "did you see the fox", "can I have a drink", "where do you live", "when is lunch", "why is the sky blue", "is this your bag", "what time is it",
      "can a fish fly", "do you have a pet", "where are my shoes", "who has the ball"]
EX = ["what a big dog", "how lovely", "ouch, that hurts", "wow, look at that", "watch out", "hooray, we won", "what a mess", "what a funny joke", "oh no, it is raining",
      "how cold it is", "help, I am stuck", "yuck, I hate peas", "what a tall tree", "look out, a bee", "yippee, it is snowing", "how fast you are"]


def fm(s, m):
    return cap(s) + m


def u_q_ex(U):
    R = U.R

    def pick():
        k = R.choice(["s", "q", "e"])
        return k, R.choice({"s": S1, "q": QU, "e": EX}[k])

    MK = {"s": ".", "q": "?", "e": "!"}
    NM = {"s": "a full stop", "q": "a question mark", "e": "an exclamation mark"}

    def m_mark():
        k, s = pick()
        return item("Which mark goes at the end?<br>%s" % q(cap(s) + " ___"), MK[k], [x for x in [".", "?", "!", ","] if x != MK[k]],
                    "This sentence needs %s." % NM[k])

    def m_qok():
        s = R.choice(QU)
        return item_cs("Which question is correct?", fm(s, "?"), [fm(s, "."), s + "?", fm(s, ",")], "A question starts with a capital letter and ends with a question mark.")

    def m_eok():
        s = R.choice(EX)
        return item_cs("Which is correct?", fm(s, "!"), [fm(s, "?"), s + "!", fm(s, ",")], "This shows surprise or a strong feeling, so it ends with an exclamation mark.")

    def m_which():
        s = R.choice(QU)
        o = [fm(x, ".") for x in R.sample(S1, 2)] + [fm(R.choice(EX), "!")]
        return item("Which one is a <b>question</b>?", fm(s, "?"), o, "A question asks something. It ends with <b>?</b>")

    sets = U.sets([
        ("Which mark?", [(m_mark, 20)]),
        ("Question marks", [(m_qok, 16), (m_mark, 4)]),
        ("Exclamation marks", [(m_eok, 12), (m_mark, 8)]),
        ("Find the question", [(m_which, 16), (m_mark, 4)]),
        ("Mixed practice", [(m_mark, 14), (m_qok, 2), (m_eok, 2), (m_which, 2)]),
    ])
    body = lesson("<p>A <b>question</b> ends with a question mark: <i>Can you swim?</i></p>"
                  "<p>An <b>exclamation</b> shows a strong feeling. It ends with an exclamation mark: <i>What a big dog!</i></p>"
                  "<p>Other sentences end with a full stop.</p>",
                  [("where is my hat", ["It asks something.", "Start with a capital letter."], "Where is my hat?")],
                  ["Putting a full stop at the end of a question.", "Forgetting the capital letter."])
    faq = [("How do I know it is a question?", "It asks something. It often starts with who, what, where, when, why, how, can, is or do."),
           ("When do I use an exclamation mark?", "When someone is surprised, excited, hurt or shouting.")]
    return dict(area="P", std="Use question marks and exclamation marks to end sentences (English Appendix 2, Year 1).",
                title="Question Marks and Exclamation Marks", short="Question and exclamation marks",
                meta="Free Year 1 worksheets: full stop, question mark or exclamation mark? 100 punctuation questions with answers.",
                kb="? for questions, ! for feelings", ks="Can you swim? ends with a question mark. What a big dog! ends with an exclamation mark.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ capital letters for names and I
# ^ marks a word that needs a capital (n name, p place, d day, i the word I)
CN = ["^n:sam and ^i:i went to the park.", "on ^d:monday ^i:i went swimming.", "my dog is called ^n:rex.", "^n:amir lives in ^p:leeds.", "^i:i saw ^n:grandma on ^d:sunday.",
      "we went to ^p:london on the train.", "my best friend is ^n:ruby.", "^n:jack and ^i:i like football.", "the zoo is open on ^d:saturday.", "can ^i:i play with ^n:mia?",
      "my cat is called ^n:fluff.", "^n:ellie went to ^p:spain.", "on ^d:friday we have a test.", "^i:i love ^n:mum and ^n:dad.", "^n:tom has a sister called ^n:zoe.",
      "we visited ^p:wales in the summer.", "^n:leo and ^i:i built a den.", "it is ^n:oscar’s birthday on ^d:tuesday.", "^i:i think ^n:noah is funny.", "my teacher is ^n:mrs ^n:shah.",
      "we fed the ducks on ^d:wednesday.", "^n:ava lives near ^p:bristol.", "^n:priya and ^i:i are twins.", "the fair comes on ^d:thursday.", "^i:i went to ^p:scotland with ^n:gran.",
      "^n:max has a pony called ^n:star.", "on ^d:monday we go to the pool.", "^n:lily and ^n:sam live in ^p:york.", "the train goes to ^p:cardiff.",
      "^i:i have a goldfish called ^n:bubbles.", "my cousin ^n:kai lives in ^p:belfast.", "we bake cakes on ^d:sunday.", "^n:freya said that ^i:i can come.",
      "next ^d:friday is sports day.", "^n:grandad took ^n:ella to the zoo.", "^n:dan and ^i:i saw a fox.", "we flew to ^p:paris for a holiday.",
      "my rabbit ^n:snowy eats carrots.", "on ^d:tuesday ^n:zoe brought cakes.", "^i:i like ^d:saturday best."]
CN_T = {"n": "It is the name of a person or a pet.", "p": "It is the name of a place.", "d": "It is a day of the week.", "i": "The word I is always a capital letter."}


def parse_cn(s):
    out = []
    for i, w in enumerate(s.split()):
        if w.startswith("^"):
            t, x = w[1:].split(":", 1)
            out.append((x, t))
        else:
            out.append((w, None))
    return out


def build_cn(toks, low=None, up=None):
    ws = []
    for i, (w, t) in enumerate(toks):
        x = w
        if (t or i == 0) and i != low:
            x = w[0].upper() + w[1:]
        if i == up:
            x = w[0].upper() + w[1:]
        ws.append(x)
    return " ".join(ws)


def u_caps_names(U):
    R = U.R

    def m_ok():
        toks = parse_cn(R.choice(CN))
        good = build_cn(toks)
        marked = [i for i, (w, t) in enumerate(toks) if t and i > 0]
        plain = [i for i, (w, t) in enumerate(toks) if not t and i > 0 and len(w.strip(".?")) > 2]
        wr = [build_cn(toks, low=R.choice(marked)), build_cn(toks, up=R.choice(plain)), build_cn(toks, low=0)]
        if len({x for x in wr + [good]}) < 4:
            return None
        return item_cs("Which sentence has the capital letters right?", good, wr, "Names of people and places, days of the week and the word I need capital letters.")

    def m_which():
        toks = parse_cn(R.choice(CN))
        marked = [(w.replace("’s", "").strip(".?"), t) for i, (w, t) in enumerate(toks) if t and i > 0]
        w, t = R.choice(marked)
        plain = sorted({x.strip(".?") for i, (x, tt) in enumerate(toks) if not tt and i > 0 and len(x.strip(".?")) > 1})
        if len(plain) < 3:
            return None
        s = " ".join(x for x, tt in toks)
        s = s[0].upper() + s[1:]
        return item("Which word needs a capital letter?<br>%s" % q(s), w, R.sample(plain, 3), CN_T[t])

    def m_why():
        toks = parse_cn(R.choice(CN))
        marked = [(w, t) for i, (w, t) in enumerate(toks) if t and i > 0]
        w, t = R.choice(marked)
        good = build_cn(toks)
        word = w.replace("’s", "").strip(".?")
        word = "I" if t == "i" else word[0].upper() + word[1:]
        return item("Why does <b>%s</b> have a capital letter?<br>%s" % (word, q(good)), CN_T[t], [v for k, v in CN_T.items() if k != t], CN_T[t])

    sets = U.sets([
        ("Which is right?", [(m_ok, 20)]),
        ("Which word needs a capital?", [(m_which, 20)]),
        ("Why a capital letter?", [(m_why, 20)]),
        ("More practice", [(m_ok, 6), (m_which, 6), (m_why, 8)]),
        ("Mixed practice", [(m_ok, 4), (m_which, 4), (m_why, 12)]),
    ])
    body = lesson("<p>Use a <b>capital letter</b> for:</p><ul><li>names of people and pets: <i>Sam, Rex</i></li><li>names of places: <i>London, Wales</i></li>"
                  "<li>days of the week: <i>Monday</i></li><li>the word <b>I</b></li></ul>",
                  [("on monday i saw sam", ["Monday is a day.", "I is always a capital.", "Sam is a name."], "On Monday I saw Sam.")],
                  ["Writing i instead of I.", "Forgetting a capital for a name.", "Putting a capital on a word that is not a name."])
    faq = [("Why is I always a capital?", "It is a rule in English. Write I with a capital, even in the middle of a sentence."),
           ("Do days of the week need capitals?", "Yes: Monday, Tuesday and so on.")]
    return dict(area="P", std="Use a capital letter for names of people, places, the days of the week and the personal pronoun I (English Appendix 2, Year 1).",
                title="Capital Letters for Names and I", short="Capitals for names and I",
                meta="Free Year 1 worksheets: capital letters for names, places, days of the week and I. 100 questions with answers.",
                kb="Names and I need capitals", ks="Use capital letters for names (Sam), places (London), days (Monday) and the word I.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ joining with and
AND1 = [("I went to the park", "I played on the swings"), ("We ate cake", "we drank juice"), ("The dog barked", "the cat ran away"), ("She read a book", "she fell asleep"),
        ("I have a cat", "I have a dog"), ("We built a snowman", "we gave it a hat"), ("The sun came out", "we went outside"), ("He found a shell", "he gave it to his mum"),
        ("I washed my hands", "I ate my lunch"), ("The frog jumped", "it landed in the pond"), ("We went to the beach", "we swam in the sea"), ("The bell rang", "we went in"),
        ("Dad made pancakes", "we ate them all"), ("The bird sang", "the bees buzzed"), ("I put on my coat", "I went out"), ("We planted a seed", "it grew into a flower"),
        ("The wind blew", "the leaves fell"), ("She kicked the ball", "it went in the goal"), ("I brushed my teeth", "I went to bed"), ("We went to the shop", "we bought some milk"),
        ("The baby smiled", "it waved at me"), ("Gran knitted a hat", "she gave it to me"), ("We painted a picture", "we put it on the wall"), ("The car stopped", "the man got out"), ("I picked a flower", "I gave it to Gran"), ("We found a snail", "we put it on a leaf"),
        ("The cat sat on the wall", "it licked its paws"), ("Mum sang a song", "the baby fell asleep"), ("We went to the farm", "we fed the lambs"),
        ("The rain stopped", "a rainbow came out"), ("I made a card", "I wrote my name in it"), ("We had a bath", "we put on our pyjamas"),
        ("The bus came", "we got on"), ("Ella drew a dragon", "she coloured it green"), ("The dog dug a hole", "it hid its bone"), ("I tidied my room", "Dad gave me a sticker")]


def u_and(U):
    R = U.R

    def m_join():
        a, b = R.choice(AND1)
        good = "%s and %s." % (a, b)
        bb = cap(b)
        wr = ["%s %s." % (a, b), "%s and. %s." % (a, bb), "And %s %s." % (a[0].lower() + a[1:] if a[:2] != "I " else a, b)]
        if len(set(wr + [good])) < 4:
            return None
        return item("Join the two sentences with <b>and</b>.<br>%s" % q("%s. %s." % (a, bb)), good, wr, "Take away the full stop and put <b>and</b> between them.")

    def m_fill():
        a, b = R.choice(AND1)
        return item("Which word joins the two parts?<br>%s" % q("%s ___ %s." % (a, b)), "and", ["the", "is", "on"], "<b>and</b> joins two parts of a sentence.")

    def m_split():
        a, b = R.choice(AND1)
        good = "%s. %s." % (a, cap(b))
        wr = ["%s %s." % (a, b), "%s. %s." % (a, b) if b != cap(b) else "%s, %s." % (a, b), "%s and. %s." % (a, cap(b))]
        if len(set(wr + [good])) < 4:
            return None
        return item_cs("Split this into two sentences.<br>%s" % q("%s and %s." % (a, b)), good, wr, "Each sentence needs a capital letter and a full stop.")

    def m_which():
        a, b = R.choice(AND1)
        o = [cap(x[0]) + "." for x in R.sample([y for y in AND1 if y[0] != a], 3)]
        return item("Which sentence uses <b>and</b> to join two ideas?", "%s and %s." % (a, b), o, "<b>and</b> joins two ideas in one sentence.")

    sets = U.sets([
        ("Join with and", [(m_join, 20)]),
        ("Find the joining word", [(m_fill, 20)]),
        ("Make two sentences", [(m_split, 20)]),
        ("Which sentence uses and?", [(m_which, 14), (m_join, 6)]),
        ("Mixed practice", [(m_which, 8), (m_fill, 4), (m_split, 8)]),
    ])
    body = lesson("<p>You can join two sentences with <b>and</b>.</p><p><i>I went to the park. I played on the swings.</i><br>→ <i>I went to the park <b>and</b> I played on the swings.</i></p>",
                  [("The wind blew. The leaves fell.", ["Take away the full stop.", "Put and in the gap.", "Use a small t for the."], "The wind blew and the leaves fell.")],
                  ["Keeping the full stop before and.", "Keeping a capital letter after and."])
    faq = [("Is and a joining word?", "Yes. It is called a conjunction."), ("Can I use and lots of times?", "Try not to. Too many ands make a sentence hard to read.")]
    return dict(area="G", std="Join words and clauses using and (English Appendix 2, Year 1).",
                title="Joining Sentences with And", short="Joining with and",
                meta="Free Year 1 worksheets: join two sentences with and, and split a long sentence into two. 100 questions with answers.",
                kb="and joins two ideas", ks="I went to the park and I played on the swings. Take away the full stop and add and.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ plurals -s and -es
PL1 = ["cat", "dog", "hat", "book", "tree", "pen", "cup", "bed", "frog", "car", "ball", "shell", "duck", "sock", "egg", "bag", "boat", "kite", "train", "star",
       "box", "fox", "bus", "dish", "brush", "witch", "glass", "kiss", "dress", "church", "lunch", "beach", "peach", "bench", "watch", "match", "wish", "six"]
PL1 = [w for w in PL1 if w != "six"]


def plu(w):
    return w + "es" if w.endswith(("s", "x", "sh", "ch", "z")) else w + "s"


def u_plurals1(U):
    R = U.R

    def m_plural():
        w = R.choice(PL1)
        p = plu(w)
        es = p != w + "s"
        other = w + "s" if es else w + "es"
        dbl = w + w[-1] + p[len(w):]
        if dbl == other:
            dbl = w + "ss"
        return item("One %s, two ___" % w, p, [w, other, dbl], "Add <b>-es</b> after s, x, sh and ch. Add <b>-s</b> to most other words." if es else "Add <b>-s</b> to most words.")

    def m_rule():
        w = R.choice(PL1)
        a = "-es" if plu(w) != w + "s" else "-s"
        return item("Do we add <b>-s</b> or <b>-es</b> to <b>%s</b>?" % w, a, [x for x in ["-s", "-es", "-ies", "-ss"] if x != a], "The plural is <b>%s</b>." % plu(w))

    def m_which():
        w = R.choice(PL1)
        o = R.sample([x for x in PL1 if x != w], 3)
        return item("Which word means <b>more than one</b>?", plu(w), o, "<b>%s</b> means more than one %s." % (plu(w), w))

    def m_sent():
        w = R.choice(PL1)
        n = R.choice(["two", "three", "four", "five"])
        return item("Which word completes the sentence?<br>%s" % q("I can see %s ___." % n), plu(w), [w, w + ("s" if plu(w) != w + "s" else "es"), w + "z"],
                    "More than one: <b>%s</b>." % plu(w))

    sets = U.sets([
        ("One and more than one", [(m_plural, 20)]),
        ("-s or -es?", [(m_rule, 20)]),
        ("Find the plural", [(m_which, 20)]),
        ("Complete the sentence", [(m_sent, 20)]),
        ("Mixed practice", [(m_plural, 5), (m_rule, 5), (m_which, 5), (m_sent, 5)]),
    ])
    body = lesson("<p>A <b>plural</b> means more than one.</p><ul><li>Add <b>-s</b> to most words: <i>cat → cats</i></li>"
                  "<li>Add <b>-es</b> after s, x, sh and ch: <i>box → boxes, dish → dishes, lunch → lunches</i></li></ul>",
                  [("one fox, two ___", ["fox ends in x.", "Add -es."], "foxes")], ["Writing foxs or buss.", "Forgetting to add -s."])
    faq = [("Why do we add -es to box?", "So we can say it: box-es. It adds an extra sound."), ("What is a plural?", "A word that means more than one.")]
    return dict(area="S", std="Add the plural suffixes -s and -es to nouns (English Appendix 1 and 2, Year 1).",
                title="Plurals: -s and -es", short="Plurals -s and -es",
                meta="Free Year 1 plural worksheets: cats, dogs, boxes, dishes and lunches. 100 spelling questions with answers.",
                kb="Add -s or -es", ks="cat → cats, dog → dogs. Add -es after s, x, sh and ch: box → boxes, dish → dishes.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ -ing, -ed, -er
V1 = [("help", True), ("jump", False), ("play", True), ("kick", False), ("paint", True), ("look", False), ("climb", True), ("farm", True), ("lift", False),
      ("push", False), ("pull", False), ("walk", True), ("cook", False), ("rest", False), ("sing", True), ("read", True), ("teach", True), ("hunt", True),
      ("fish", False), ("bowl", True), ("milk", False), ("dust", False),
      ("work", True), ("dream", True), ("clean", True), ("print", True), ("own", True), ("talk", True), ("build", True), ("keep", True), ("speak", True), ("sweep", True)]
V1_ED = {"sing": None, "read": None, "teach": None, "build": None, "keep": None, "speak": None, "sweep": None}
ALT = {"ing": ["eing", "in"], "ed": ["d", "t"], "er": ["r", "or"]}
SENT_V = {"ing": "Look! I am ___ now.", "ed": "Yesterday I ___.", "er": "A ___ is someone who does it."}


def u_endings1(U):
    R = U.R

    def m_add():
        v, er = R.choice(V1)
        sfx = [x for x in ["ing", "ed", "er"] if (x != "ed" or v not in V1_ED) and (x != "er" or er)]
        s = R.choice(sfx)
        c = v + s
        wr = [v + v[-1] + s] + [v + a for a in ALT[s]]
        return item("Add <b>-%s</b> to <b>%s</b>." % (s, v), c, wr, "Just add the ending. <b>%s</b> + %s = <b>%s</b>." % (v, s, c))

    def m_which():
        v, er = R.choice([x for x in V1 if x[1]])
        return item("Which word means a person who does it? (<b>%s</b>)" % v, v + "er", [v + "ing", v + "ed" if v not in V1_ED else v + "s", v],
                    "Add <b>-er</b>: a %ser." % v)

    def m_sent():
        v = R.choice(["help", "jump", "play", "kick", "paint", "look", "climb", "push", "pull", "walk", "cook", "rest", "fish", "work", "dream", "clean", "print", "talk"])
        s = R.choice(["ing", "ed"])
        t = ("Look! I am ___ now." if s == "ing" else "Yesterday I ___.")
        return item("Which word fits?<br>%s" % q(t.replace("___", "___ (%s)" % v)), v + s, [v + x for x in ["ing", "ed", "s"] if x != s] + [v],
                    "Now: <b>%sing</b>. In the past: <b>%sed</b>." % (v, v))

    sets = U.sets([
        ("Add the ending", [(m_add, 20)]),
        ("A person who does it", [(m_which, 16), (m_add, 4)]),
        ("Now or in the past?", [(m_sent, 20)]),
        ("More practice", [(m_add, 12), (m_sent, 8)]),
        ("Mixed practice", [(m_add, 12), (m_which, 4), (m_sent, 4)]),
    ])
    body = lesson("<p>You can add <b>-ing</b>, <b>-ed</b> and <b>-er</b> to many words without changing them.</p>"
                  "<ul><li>help → help<b>ing</b>, help<b>ed</b>, help<b>er</b></li><li>jump → jump<b>ing</b>, jump<b>ed</b></li></ul>",
                  [("paint + er", ["Just add -er."], "painter")], ["Doubling the last letter: helpping.", "Writing helpt instead of helped."])
    faq = [("What does -er mean?", "It can mean a person who does something: a painter paints."), ("When do I use -ed?", "When something has already happened.")]
    return dict(area="S", std="Add the suffixes -ing, -ed and -er to verbs where no change is needed to the root word (English Appendix 1 and 2, Year 1).",
                title="Adding -ing, -ed and -er", short="Adding -ing, -ed and -er",
                meta="Free Year 1 worksheets: helping, helped, helper; jumping and jumped. 100 spelling questions with answers.",
                kb="Just add the ending", ks="help → helping, helped, helper. jump → jumping, jumped. The word does not change.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ prefix un-
UN1 = [("kind", "Do not be ___ to your friends."), ("happy", "The boy was ___ when his ice cream fell."), ("do", "Can you ___ this knot?"), ("lock", "Use the key to ___ the door."),
       ("tie", "Please ___ your laces."), ("pack", "Let’s ___ the bags."), ("well", "I feel ___ today."), ("safe", "The ice is ___."), ("fair", "That game was ___!"),
       ("zip", "___ your coat."), ("wrap", "I will ___ my present."), ("cover", "Dig to ___ the treasure."), ("fold", "___ the map."), ("tidy", "My room is ___."),
       ("load", "Help me ___ the car."), ("plug", "___ the lamp."), ("true", "That is ___!"), ("lucky", "I was ___ today."), ("button", "Can you ___ my coat?"), ("hook", "___ the gate."),
       ("clear", "The answer is ___."), ("dress", "Can you ___ the doll?"), ("able", "I was ___ to come."), ("even", "The path is bumpy and ___."),
       ("known", "The way was ___ to us."), ("wise", "It is ___ to play near the road."), ("seen", "The cat sat ___ behind the bush."),
       ("cooked", "The pasta is still ___."), ("ripe", "The bananas are green and ___."), ("painted", "The fence is ___.")]
NOT_UN = ["under", "uncle", "unit", "until", "unicorn", "uniform"]


def u_un(U):
    R = U.R

    def m_opp():
        r, s = R.choice(UN1)
        return item("Add <b>un-</b>. What is the opposite of <b>%s</b>?" % r, "un" + r, ["dis" + r, r + "un", "unn" + r], "<b>un-</b> makes the opposite: %s → un%s." % (r, r))

    def m_mean():
        r, s = R.choice(UN1)
        m = "not %s" % r if r in ("kind", "happy", "well", "safe", "fair", "tidy", "true", "lucky", "clear", "able", "even", "known", "wise", "seen", "cooked", "ripe", "painted") else "the opposite of %s" % r
        return item("What does <b>un%s</b> mean?" % r, m, ["very %s" % r, "%s again" % r, "a bit %s" % r], "<b>un-</b> means not, or the opposite.")

    def m_fill():
        r, s = R.choice(UN1)
        a = "un" + r
        o = R.sample(["un" + x[0] for x in UN1 if x[0] != r], 3)
        if s.startswith("___"):
            a, o = cap(a), [cap(x) for x in o]
        return item("Which word fits?<br>%s" % q(s), a, o, "<b>%s</b> fits the sentence." % a)

    def m_which():
        r, s = R.choice(UN1)
        return item("Which word has the prefix <b>un-</b> meaning not?", "un" + r, R.sample(NOT_UN, 3), "<b>un%s</b> = un + %s. In under or uncle, un is not a prefix." % (r, r))

    sets = U.sets([
        ("Make the opposite", [(m_opp, 20)]),
        ("What does it mean?", [(m_mean, 20)]),
        ("Which word fits?", [(m_fill, 20)]),
        ("Find the un- word", [(m_which, 16), (m_opp, 4)]),
        ("Mixed practice", [(m_mean, 7), (m_fill, 7), (m_which, 6)]),
    ])
    body = lesson("<p><b>un-</b> at the start of a word means <b>not</b>, or the opposite.</p><ul><li>un + kind = <b>unkind</b> (not kind)</li><li>un + lock = <b>unlock</b></li></ul>",
                  [("not happy", ["Add un-."], "unhappy")], ["Writing unn or dis instead of un.", "Thinking uncle or under has the prefix un-."])
    faq = [("Does the word change when I add un-?", "No. Just put un in front: un + tie = untie."), ("Is under an un- word?", "No. Under is a word on its own.")]
    return dict(area="S", std="Use the prefix un- to change the meaning of verbs and adjectives (English Appendix 1 and 2, Year 1).",
                title="The Prefix Un-", short="Prefix un-",
                meta="Free Year 1 worksheets on the prefix un-: unkind, unhappy, unlock and undo. 100 questions with answers.",
                kb="un- means not", ks="un + kind = unkind. un + lock = unlock. un- means not, or the opposite.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ days of the week and the alphabet
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAY_W = {"Monday": ["Munday", "Mondy", "monday"], "Tuesday": ["Tuseday", "Chewsday", "Teusday"], "Wednesday": ["Wensday", "Wendsday", "Wednsday"],
         "Thursday": ["Thersday", "Thurday", "Fursday"], "Friday": ["Fryday", "Firday", "Friyday"], "Saturday": ["Saterday", "Satday", "Sattuday"],
         "Sunday": ["Sundy", "Sonday", "sunday"]}
ABC = "abcdefghijklmnopqrstuvwxyz"
WORDS1 = ["apple", "ball", "cat", "dog", "egg", "fish", "goat", "hat", "ink", "jam", "kite", "lamp", "milk", "nest", "owl", "pig", "queen", "rug", "sun", "tent", "umbrella",
          "van", "web", "yak", "zip"]


def u_days_abc(U):
    R = U.R

    def m_next():
        i = R.randrange(7)
        a = DAYS[(i + 1) % 7]
        return item("Which day comes after <b>%s</b>?" % DAYS[i], a, R.sample([d for d in DAYS if d not in (a, DAYS[i])], 3), "%s, then %s." % (DAYS[i], a))

    def m_before():
        i = R.randrange(7)
        a = DAYS[(i - 1) % 7]
        return item("Which day comes before <b>%s</b>?" % DAYS[i], a, R.sample([d for d in DAYS if d not in (a, DAYS[i])], 3), "%s, then %s." % (a, DAYS[i]))

    def m_dspell():
        d = R.choice(DAYS)
        return item_cs("Which day is spelt correctly?", d, DAY_W[d], "Days start with a capital letter: <b>%s</b>." % d)

    def m_alpha():
        i = R.randrange(23)
        a = ABC[i + 3]
        return item("Which letter comes next?<br><b>%s, %s, %s, ___</b>" % tuple(ABC[i:i + 3]), a, R.sample([x for x in ABC if x != a and x not in ABC[i:i + 3]], 3),
                    "The alphabet goes %s, %s, %s, <b>%s</b>." % (ABC[i], ABC[i + 1], ABC[i + 2], a))

    def m_alphab():
        i = R.randrange(1, 24)
        a = ABC[i - 1]
        return item("Which letter comes before?<br><b>___, %s, %s, %s</b>" % tuple(ABC[i:i + 3]), a, R.sample([x for x in ABC if x != a and x not in ABC[i:i + 3]], 3),
                    "The alphabet goes <b>%s</b>, %s, %s, %s." % (a, ABC[i], ABC[i + 1], ABC[i + 2]))

    def m_abc():
        ws = R.sample(WORDS1, 4)
        a = min(ws)
        return item("Which word comes first in <b>ABC order</b>?<br><b>%s</b>" % ", ".join(ws), a, [w for w in ws if w != a], "Look at the first letter. <b>%s</b> comes first in the alphabet." % a[0])

    sets = U.sets([
        ("Days of the week", [(m_next, 7), (m_before, 7), (m_dspell, 6)]),
        ("What comes next?", [(m_alpha, 17), (m_abc, 3)]),
        ("ABC order", [(m_abc, 20)]),
        ("What comes before?", [(m_alphab, 17), (m_abc, 3)]),
        ("Mixed practice", [(m_abc, 14), (m_alpha, 3), (m_alphab, 3)]),
    ])
    body = lesson("<p>There are <b>7 days</b> in a week: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday. Days start with a capital letter.</p>"
                  "<p>The <b>alphabet</b> has 26 letters: a b c d e f g h i j k l m n o p q r s t u v w x y z.</p>"
                  "<p>To put words in <b>ABC order</b>, look at the first letter.</p>",
                  [("Which comes first: dog or cat?", ["c comes before d."], "cat")], ["Writing Wensday.", "Forgetting the capital letter on a day."])
    faq = [("Why does Wednesday have a d?", "It is a tricky word. Say Wed-nes-day to help you spell it."), ("How many letters are in the alphabet?", "26.")]
    return dict(area="S", std="Spell the days of the week and name the letters of the alphabet in order (English Appendix 1, Year 1).",
                title="Days of the Week and the Alphabet", short="Days and the alphabet",
                meta="Free Year 1 worksheets: days of the week, the alphabet in order and ABC order. 100 questions with answers.",
                kb="Monday to Sunday, a to z", ks="Learn the 7 days and the 26 letters in order. Days start with a capital letter.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ common exception words
CEW1 = [("said", ["sed", "sayd", "saide"], "Mum ___ it was time for bed."), ("says", ["sez", "sayz", "sais"], "Dad ___ we can go out."),
        ("are", ["ar", "aer", "arr"], "We ___ going to the zoo."), ("were", ["wer", "wur", "werr"], "They ___ very happy."), ("was", ["woz", "wos", "waz"], "It ___ a sunny day."),
        ("his", ["hiz", "hys", "hisz"], "Tom lost ___ hat."), ("has", ["haz", "hass", "hes"], "She ___ a red bike."), ("you", ["yoo", "yu", "yoe"], "Can ___ help me?"),
        ("your", ["yor", "yoor", "yur"], "Is this ___ coat?"), ("they", ["thay", "thei", "thae"], "Where are ___ going?"), ("here", ["heer", "hear", "heare"], "Come ___ please."),
        ("there", ["thair", "ther", "thare"], "Put the box over ___."), ("where", ["wair", "were", "whare"], "___ is my shoe?"), ("love", ["luv", "lov", "loove"], "I ___ my cat."),
        ("come", ["kum", "com", "comme"], "Can you ___ to my party?"), ("some", ["sume", "som", "somm"], "Can I have ___ milk?"), ("one", ["wun", "won", "wonn"], "I have ___ brother."),
        ("once", ["wunce", "wons", "wonce"], "___ upon a time, there was a king."), ("friend", ["frend", "freind", "frende"], "Ella is my best ___."),
        ("school", ["skool", "scool", "shool"], "I walk to ___."), ("put", ["poot", "puit", "pute"], "___ your bag on the peg."), ("push", ["poosh", "puch", "pusch"], "___ the door."),
        ("pull", ["pul", "pule", "pool"], "___ the rope."), ("full", ["ful", "fool", "fulle"], "My cup is ___."), ("house", ["houze", "howse", "hous"], "We live in a big ___."),
        ("our", ["owr", "are", "howr"], "This is ___ classroom."), ("today", ["tooday", "todday", "tuday"], "It is cold ___."), ("of", ["ov", "off", "uv"], "A cup ___ tea."),
        ("the", ["teh", "thu", "th"], "Look at ___ moon."), ("do", ["doo", "du", "dooh"], "What ___ you want?"), ("to", ["tu", "toh", "tooh"], "We went ___ the park."),
        ("ask", ["arsk", "aks", "aske"], "You can ___ the teacher."), ("by", ["bye", "bi", "buy"], "Sit ___ me.")]
REAL1 = {"hear", "were", "won", "are", "off", "pool", "bye", "buy", "fool"}


def u_cew1(U):
    R = U.R

    def m_spell():
        w, wr, s = R.choice(CEW1)
        a, o = (cap(w), [cap(x) for x in wr]) if s.startswith("___") else (w, wr)
        return item("Which word fits?<br>%s" % q(s), a, o, "<b>%s</b> is a tricky word. Learn it by heart." % w)

    def m_odd():
        w, wr, s = R.choice(CEW1)
        bad = R.choice([x for x in wr if x not in REAL1])
        o = R.sample([x[0] for x in CEW1 if x[0] != w], 3)
        return item("Which word is spelt <b>wrong</b>?", bad, o, "It should be <b>%s</b>." % w)

    def m_find():
        w, wr, s = R.choice(CEW1)
        bad = R.choice([x for x in wr if x not in REAL1])
        if s.startswith("___"):
            bad = cap(bad)
        sent = s.replace("___", bad)
        seen, o = set(), []
        for x in [y.strip(".,!?") for y in sent.split()]:
            if len(x) >= 2 and x.lower() != bad.lower() and x.lower() not in seen:
                seen.add(x.lower())
                o.append(x)
        if len(o) < 3:
            return None
        return item("Which word is spelt wrong?<br>%s" % q(sent), bad, R.sample(o, 3), "It should be <b>%s</b>." % (cap(w) if s.startswith("___") else w))

    sets = U.sets([
        ("Which word fits?", [(m_spell, 20)]),
        ("Spot the mistake", [(m_odd, 20)]),
        ("Find the wrong word", [(m_find, 20)]),
        ("More practice", [(m_spell, 10), (m_odd, 10)]),
        ("Mixed practice", [(m_spell, 4), (m_odd, 8), (m_find, 8)]),
    ])
    body = lesson("<p>Some words are <b>tricky</b>. They do not sound the way they are spelt.</p>"
                  "<p><i>said, was, were, you, your, they, come, some, one, friend, school, our</i></p><p>Look, say, cover, write, check.</p>",
                  [("Mum s___ it was time for bed.", ["It sounds like sed.", "It is spelt s-a-i-d."], "said")], ["Writing sed for said.", "Writing woz for was."])
    faq = [("What is a common exception word?", "A word that does not follow the usual sound rules, so you learn it by heart."),
           ("How can I learn them?", "Practise a few each day. Look, say, cover, write and check.")]
    return dict(area="S", std="Spell common exception words (English Appendix 1, Year 1).",
                title="Year 1 Tricky Words", short="Tricky words",
                meta="Free Year 1 spelling worksheets: common exception words such as said, was, you, they, friend and school. 100 questions with answers.",
                kb="Learn tricky words by heart", ks="said, was, you, they, one, friend and school do not sound the way they are spelt.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ putting sentences in order
ST1 = [["Sam got out of bed.", "He put on his clothes.", "He ate his breakfast.", "He walked to school."],
       ["We planted a seed.", "We watered it every day.", "A green shoot came up.", "It grew into a sunflower."],
       ["The hen laid an egg.", "The egg began to crack.", "A chick poked its head out.", "The chick ran to its mum."],
       ["Mia mixed the flour and eggs.", "She poured it into a tin.", "She baked it in the oven.", "Then she ate the cake."],
       ["It started to snow.", "We put on our hats and gloves.", "We built a snowman.", "We went in to get warm."],
       ["Leo found a puppy in the park.", "He took it home.", "He gave it some water.", "He called it Max."],
       ["The caterpillar ate lots of leaves.", "It made a cocoon.", "It slept for a long time.", "It came out as a butterfly."],
       ["Dad filled the bath.", "The baby got in.", "Dad washed her hair.", "He wrapped her in a towel."],
       ["We packed our bags.", "We got on the train.", "We got off at the seaside.", "We ran to the beach."],
       ["Ava picked up her pen.", "She wrote a letter to Gran.", "She put it in an envelope.", "She posted it."],
       ["The frog sat on a lily pad.", "A fly buzzed past.", "The frog stuck out its tongue.", "It ate the fly."],
       ["Ben put toothpaste on his brush.", "He brushed his teeth.", "He rinsed his mouth.", "He went to bed."],
       ["The tooth was wobbly.", "It fell out at lunch.", "Zoe put it under her pillow.", "In the morning, there was a coin."],
       ["The man saw a fire.", "He rang 999.", "The fire engine came.", "The firefighters put out the fire."],
       ["Grandad found an old box.", "He opened the lid.", "Inside was a map.", "We went to look for treasure."],
       ["We blew up the balloons.", "We put out the food.", "Our friends came.", "We had a party."],
       ["The bird found some twigs.", "It built a nest.", "It laid three eggs.", "Baby birds hatched."],
       ["Kai put on his coat.", "He went out in the rain.", "He jumped in a puddle.", "He got very wet."],
       ["The class lined up.", "They walked to the hall.", "They sat on the floor.", "They sang a song."],
       ["Mum cut up some apples.", "She put them in a pan.", "She added sugar.", "She made a pie."]]


def u_order1(U):
    R = U.R

    def m_first():
        st = R.choice(ST1)
        return item("Which happened <b>first</b>?", st[0], st[1:], "The story starts with: %s" % st[0])

    def m_last():
        st = R.choice(ST1)
        return item("Which happened <b>last</b>?", st[-1], st[:-1], "The story ends with: %s" % st[-1])

    def m_next():
        st = R.choice(ST1)
        i = R.randrange(3)
        o = [x for k, x in enumerate(st) if k != i + 1 and k != i]
        o.append(R.choice([s for x in ST1 if x is not st for s in x]))
        return item("What happened <b>next</b>?<br>%s" % q(st[i]), st[i + 1], o, "After “%s” comes “%s”" % (st[i], st[i + 1]))

    def m_order():
        st = R.choice(ST1)
        idx = list(range(4))
        R.shuffle(idx)
        lab = "ABCD"
        shown = "<br>".join("%s. %s" % (lab[k], st[j]) for k, j in enumerate(idx))
        good = ", ".join(lab[idx.index(j)] for j in range(4))
        wr = set()
        while len(wr) < 3:
            p = list(range(4))
            R.shuffle(p)
            s = ", ".join(lab[x] for x in p)
            if s != good:
                wr.add(s)
        return item("Which order makes sense?<br>%s" % shown, good, sorted(wr), "The story goes: %s" % " ".join(st))

    sets = U.sets([
        ("First and last", [(m_first, 10), (m_last, 10)]),
        ("What happened next?", [(m_next, 20)]),
        ("Put them in order", [(m_order, 20)]),
        ("More practice", [(m_next, 10), (m_order, 10)]),
        ("Mixed practice", [(m_first, 5), (m_last, 5), (m_next, 5), (m_order, 5)]),
    ])
    body = lesson("<p>A story happens in <b>order</b>. Think: what happened <b>first</b>, <b>next</b> and <b>last</b>?</p>"
                  "<p><i>We planted a seed. We watered it. A shoot came up. It grew into a sunflower.</i></p>",
                  [("It grew into a sunflower. / We planted a seed.", ["You plant the seed before it grows."], "We planted a seed. It grew into a sunflower.")],
                  ["Putting the ending first.", "Not reading all the sentences before choosing."])
    faq = [("Why does order matter?", "If sentences are in the wrong order, the story does not make sense."),
           ("Which words help with order?", "First, next, then, after that and last.")]
    return dict(area="R", std="Sequence sentences to form short narratives (English Appendix 2, Year 1).",
                title="Putting Sentences in Order", short="Sentences in order",
                meta="Free Year 1 worksheets: what happened first, next and last? Put sentences in order to tell a story. 100 questions with answers.",
                kb="First, next, last", ks="Put sentences in the order they happen so the story makes sense.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ ff, ll, ss, zz and ck
DB = [("duck", "ck", "a bird that says quack"), ("sock", "ck", "you wear it on your foot"), ("kick", "ck", "what you do to a ball with your foot"), ("neck", "ck", "it joins your head to your body"),
      ("lock", "ck", "you open it with a key"), ("back", "ck", "the opposite of front"), ("clock", "ck", "it tells the time"), ("truck", "ck", "a big lorry"),
      ("off", "ff", "the opposite of on"), ("cliff", "ff", "a high, steep rock by the sea"), ("sniff", "ff", "smell with short breaths"), ("puff", "ff", "a small breath of air"),
      ("stuff", "ff", "things"), ("ball", "ll", "you kick or throw it"), ("bell", "ll", "it rings"), ("hill", "ll", "a small mountain"), ("doll", "ll", "a toy that looks like a baby"),
      ("shell", "ll", "you find it on the beach"), ("well", "ll", "a deep hole for water"), ("kiss", "ss", "a peck on the cheek"), ("dress", "ss", "a girl’s or woman’s clothing"),
      ("miss", "ss", "not hit"), ("grass", "ss", "it grows on a lawn"), ("mess", "ss", "an untidy muddle"), ("buzz", "zz", "the sound a bee makes"), ("fizz", "zz", "bubbles in a drink"),
      ("jazz", "zz", "a kind of music"), ("fuzz", "zz", "soft fluffy hair"),
      ("pick", "ck", "choose"), ("stick", "ck", "a thin piece of wood"), ("spell", "ll", "write the letters of a word"), ("cross", "ss", "angry"),
      ("cuff", "ff", "the end of a sleeve"), ("whizz", "zz", "move very fast")]
DB_C = {"ck": ["ck", "k", "c", "kk"], "ff": ["ff", "f", "fe", "ph"], "ll": ["ll", "l", "le", "al"], "ss": ["ss", "s", "se", "z"], "zz": ["zz", "z", "ze", "s"]}


def u_double1(U):
    R = U.R

    def m_end():
        w, p, m = R.choice(DB)
        st = w[:-len(p)]
        return item("Which letters finish the word? <i>(%s)</i><br><b>%s___</b>" % (m, st), p, [x for x in DB_C[p] if x != p], "The word is <b>%s</b>." % w)

    def m_spell():
        w, p, m = R.choice(DB)
        st = w[:-len(p)]
        return item("Which is spelt right? <i>(%s)</i>" % m, w, [st + x for x in DB_C[p] if x != p], "Short words with one short vowel often end in ff, ll, ss, zz or ck: <b>%s</b>." % w)

    def m_same():
        w, p, m = R.choice(DB)
        a = R.choice([x[0] for x in DB if x[1] == p and x[0] != w])
        o = R.sample([x[0] for x in DB if x[1] != p], 3)
        return item("Which word ends like <b>%s</b>?" % w, a, o, "Both end in <b>%s</b>." % p)

    sets = U.sets([
        ("Finish the word", [(m_end, 20)]),
        ("Which is spelt right?", [(m_spell, 20)]),
        ("Same ending", [(m_same, 20)]),
        ("More practice", [(m_end, 6), (m_same, 14)]),
        ("Mixed practice", [(m_spell, 6), (m_same, 14)]),
    ])
    body = lesson("<p>Short words with one short vowel often end in a <b>double letter</b>: <b>ff, ll, ss, zz</b>.</p>"
                  "<p><i>off, ball, kiss, buzz</i></p><p>The k sound at the end is often <b>ck</b>: <i>duck, sock, back</i>.</p>",
                  [("du___ (a bird)", ["It ends with a k sound after a short u."], "duck")], ["Writing duk for duck.", "Writing bal for ball."])
    faq = [("Are there words that break the rule?", "Yes, a few, such as if, pal, us and yes."), ("Why ck and not k?", "After a short vowel, the k sound is usually ck.")]
    return dict(area="S", std="Spell words ending in ff, ll, ss, zz and ck (English Appendix 1, Year 1).",
                title="ff, ll, ss, zz and ck", short="ff, ll, ss, zz, ck",
                meta="Free Year 1 spelling worksheets: off, ball, kiss, buzz and duck. 100 questions with answers.",
                kb="Double the last letter", ks="Short words often end in ff, ll, ss, zz or ck: off, ball, kiss, buzz, duck.",
                body=body, faq=faq, sets=sets)


UNITS = [("capital-letters-and-full-stops", 1, u_caps_stops), ("question-marks-and-exclamation-marks", 2, u_q_ex), ("capital-letters-for-names-and-i", 3, u_caps_names),
         ("joining-with-and", 4, u_and), ("putting-sentences-in-order", 5, u_order1), ("plurals-s-and-es", 6, u_plurals1), ("adding-ing-ed-and-er", 7, u_endings1),
         ("prefix-un", 8, u_un), ("ff-ll-ss-zz-and-ck", 9, u_double1), ("days-of-the-week-and-the-alphabet", 10, u_days_abc), ("tricky-words", 11, u_cew1)]
