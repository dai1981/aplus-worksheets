# -*- coding: utf-8 -*-
"""US ELA Kindergarten – language (L.K.1, L.K.2, L.K.5) and reading (RL.K.3). Very short questions, many pictures. All texts written for this site."""
from ela_common import item, item_cs, lesson, q, cap
import ela_words as W
import k_pics as KP
import sci_kids as K
from ela_g1a import pos_svg

PAS = "<span class='pas'>%s</span>"


def fig(svg):
    return "<div class='qfig'>%s</div>" % svg


# ------------------------------------------------------------ plural nouns -s / -es (L.K.1c)
ES = ["box", "bus", "dish", "fox", "glass", "bench", "brush", "peach", "dress", "lunch", "match", "watch", "kiss", "wish"]
S1 = ["cat", "dog", "hat", "cup", "pig", "bed", "car", "bag", "pen", "map", "bike", "kite", "book", "tree", "frog", "sock", "boat", "shoe"]
NUMW = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


def u_plurals(U, P):
    R = U.R

    def m_pic():
        kind = R.choice(KP.KINDS)
        n = R.randint(1, 6)
        sg, pl = KP.NAMES[kind]
        if sg == pl:
            return None
        ans = sg if n == 1 else pl
        wr = [pl if n == 1 else sg, sg + "es", sg + "z"]
        return item("%sLook. How many? <b>%d</b> ____" % (fig(KP.row_svg(n, kind)), n), ans, wr,
                    "%s, so use <b>%s</b>." % ("One" if n == 1 else "More than one", ans))

    def m_s():
        w = R.choice(S1)
        n = R.choice(sorted(NUMW))
        return item("one %s, %s ____" % (w, NUMW[n]), w + "s", [w, w + "es", w + "z"], "Add <b>-s</b>: %s → <b>%ss</b>." % (w, w))

    def m_es():
        w = R.choice(ES)
        n = R.choice(sorted(NUMW))
        return item("one %s, %s ____" % (w, NUMW[n]), w + "es", [w + "s", w, w + "ez"], "Words that end in s, x, sh or ch add <b>-es</b>: <b>%ses</b>." % w)

    def m_more():
        w = R.choice(S1 + ES)
        p = W.plural(w)
        wr = R.sample([x for x in S1 + ES if x != w], 3)
        return item("Which word means <b>more than one</b>?", p, wr, "<b>%s</b> means more than one %s." % (p, w))

    def m_which():
        w = R.choice(S1 + ES)
        p = W.plural(w)
        n = R.choice(sorted(NUMW))
        good = "I see %s %s." % (NUMW[n], p)
        wr = ["I see %s %s." % (NUMW[n], w), "I see %s %s." % (NUMW[n], w + ("s" if w in ES else "es")), "I see one %s." % p]
        return item("Which is correct?", good, wr, "%s means more than one, so use <b>%s</b>." % (cap(NUMW[n]), p))

    sets = U.sets([
        ("Count the pictures", [(m_pic, 20)]),
        ("Add -s", [(m_s, 20)]),
        ("Add -es", [(m_es, 14), (m_more, 6)]),
        ("More than one", [(m_more, 14), (m_pic, 6)]),
        ("Which is correct?", [(m_which, 20)]),
    ])
    body = lesson(
        "<p>One thing: <i>cat</i>. More than one: <i>cat<b>s</b></i>.</p>"
        "<p>Most words add <b>-s</b>: <i>dog → dogs</i>. Words that end in <b>s, x, sh, ch</b> add <b>-es</b>: <i>box → boxes, dish → dishes</i>.</p>",
        [("one cup, two ____", ["Add -s."], "cups"), ("one fox, three ____", ["fox ends in x.", "Add -es."], "foxes")],
        ["Forgetting the -s: two dog.", "Adding -s to words that need -es: boxs."])
    faq = [("What is a plural?", "A word that means more than one, like cats or boxes."),
           ("When do I add -es?", "When the word ends in s, x, sh or ch: buses, foxes, dishes, lunches."),
           ("Does every word add -s?", "Most do. A few are special, like one mouse, two mice.")]
    return dict(code="L.K.1c", std="Form regular plural nouns orally by adding /s/ or /es/ (e.g., dog, dogs; wish, wishes).", title="One and More Than One",
                short="Plural nouns", meta="Free Kindergarten plural noun worksheets with pictures: add -s or -es. 100 questions with answers (Common Core L.K.1c).",
                kb="cat → cats, box → boxes", ks="Add -s for more than one. Add -es after s, x, sh and ch.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ question words (L.K.1d)
# (question, question word, answers that really fit). Every question is shown with its own answers only.
QW = [("____ is your name?", "What", ["Lily", "Ben", "Rosa"]), ("____ color is the sky?", "What", ["blue", "gray"]),
      ("____ is in the lunch box?", "What", ["an apple", "a sandwich", "a cookie"]), ("____ do you like to eat?", "What", ["pizza", "soup", "corn"]),
      ("____ toy do you want?", "What", ["the red ball", "the toy car", "the kite"]),
      ("____ is your dog?", "Where", ["under the bed", "in the yard", "by the tree"]), ("____ do you live?", "Where", ["on Oak Street", "in a big city", "next to the park"]),
      ("____ are my shoes?", "Where", ["by the door", "under the chair", "in the closet"]), ("____ did the cat go?", "Where", ["up the tree", "behind the couch", "into the kitchen"]),
      ("____ is the milk?", "Where", ["on the table", "in the fridge"]),
      ("____ is your birthday?", "When", ["in May", "on Friday", "next week"]), ("____ do we eat lunch?", "When", ["at noon", "after recess"]),
      ("____ will Grandma come?", "When", ["tomorrow", "on Sunday", "after dinner"]), ("____ does school start?", "When", ["in the morning", "at eight o’clock"]),
      ("____ is the party?", "When", ["on Saturday", "tonight", "after school"]),
      ("____ is your teacher?", "Who", ["Mr. Lee", "Ms. Park"]), ("____ ate my cookie?", "Who", ["my brother", "Grandpa", "my friend Sam"]),
      ("____ can help me?", "Who", ["the nurse", "my dad", "a police officer"]), ("____ is your best friend?", "Who", ["Mia", "my cousin Leo"]),
      ("____ is at the door?", "Who", ["Aunt Rosa", "the mail carrier"]),
      ("____ are you sad?", "Why", ["because I lost my teddy", "because my friend moved away"]), ("____ is the baby crying?", "Why", ["because he is hungry", "because she wants her mom"]),
      ("____ did you run?", "Why", ["because I was late", "because a bee was near me"]), ("____ is the sky dark?", "Why", ["because it is night", "because a storm is coming"]),
      ("____ do you need a coat?", "Why", ["because it is cold", "because it is snowing"]),
      ("____ old are you?", "How", ["six years old", "five years old"]), ("____ many cats do you have?", "How", ["two cats", "just one cat"]),
      ("____ do you make a kite?", "How", ["with paper and string"]), ("____ do you get to school?", "How", ["by bus", "on my bike"]),
      ("____ are you today?", "How", ["very well, thank you", "fine, thanks"]), ("____ far is the park?", "How", ["two blocks away", "very far"])]
ANS = {w: [a for _, k, xs in QW if k == w for a in xs] for w in ("What", "Where", "When", "Who", "Why", "How")}
# kinds of answers that could also fit a question, so they are never used as wrong answers there
NOT_WRONG = {"____ ate my cookie?": ("What",), "____ is at the door?": ("What",), "____ far is the park?": ("Where",), "____ is your name?": ("Who",),
             "____ is your best friend?": ("What",), "____ is your teacher?": ("What",), "____ can help me?": ("What",)}
NOT_WRONG.update({s_: ("How",) for s_, k, _ in QW if k == "Where"})
ASK = {"What": "a thing", "Where": "a place", "When": "a time", "Who": "a person", "Why": "a reason", "How": "how or how many"}
QWS = sorted(ANS)


def u_question_words(U, P):
    R = U.R

    def m_fill():
        s_, a, good = R.choice(QW)
        ans = R.choice(good)
        wr = R.sample([x for x in QWS if x != a], 3)
        return item("Which question word fits?<br>%s<br>Answer: <b>%s</b>" % (q(s_), cap(ans) + "."), a, wr,
                    "The answer tells %s, so we ask <b>%s</b>." % (ASK[a], a))

    def m_answer():
        a = R.choice(QWS)
        # an answer that could belong to two question words is not used here
        ans = R.choice([x for x in ANS[a] if x not in ("Lily", "Ben", "Rosa", "Mia", "two blocks away")])
        wr = R.sample([x for x in QWS if x != a], 3)
        return item("The answer is <b>%s</b>. Which word did the question start with?" % ans, a, wr, "<i>%s</i> tells %s, so the question starts with <b>%s</b>." % (cap(ans), ASK[a], a))

    def m_ask():
        a = R.choice(QWS)
        wr = [ASK[x] for x in R.sample([x for x in QWS if x != a], 3)]
        return item("What does <b>%s</b> ask about?" % a, ASK[a], wr, "<b>%s</b> asks about %s." % (a, ASK[a]))

    def m_match():
        s_, a, fits = R.choice(QW)
        full = s_.replace("____", a)
        kinds = [x for x in QWS if x != a and x not in NOT_WRONG.get(s_, ())]
        wr = [R.choice(ANS[x]) for x in R.sample(kinds, 3)]
        return item("Which is the best answer?<br>%s" % q(full), R.choice(fits), wr, "<b>%s</b> asks about %s." % (a, ASK[a]))

    sets = U.sets([
        ("Who, what, where", [(m_fill, 14), (m_ask, 6)]),
        ("When, why, how", [(m_fill, 10), (m_match, 10)]),
        ("Pick the question word", [(m_answer, 20)]),
        ("Pick the answer", [(m_match, 20)]),
        ("Mixed practice", [(m_match, 10), (m_answer, 10)]),
    ])
    body = lesson(
        "<p><b>Question words</b> help us ask.</p>"
        "<ul><li><b>Who</b> – a person</li><li><b>What</b> – a thing</li><li><b>Where</b> – a place</li><li><b>When</b> – a time</li>"
        "<li><b>Why</b> – a reason</li><li><b>How</b> – how or how many</li></ul>",
        [("____ is your dog? At the park.", ["At the park is a place."], "Where"), ("____ ate my cookie? My sister.", ["My sister is a person."], "Who")],
        ["Mixing up where and when.", "Forgetting the question mark at the end."])
    faq = [("What are the question words?", "Who, what, where, when, why and how."),
           ("What does where ask about?", "A place, like at the park or in the box."),
           ("How do I answer a why question?", "Tell the reason. Answers often start with because.")]
    return dict(code="L.K.1d", std="Understand and use question words (interrogatives) (e.g., who, what, where, when, why, how).", title="Question Words",
                short="Question words", meta="Free Kindergarten worksheets on question words: who, what, where, when, why and how. 100 questions with answers (Common Core L.K.1d).",
                kb="Who? What? Where? When?", ks="Who asks about a person. Where asks about a place. When asks about a time.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ position words (L.K.1e)
COLS = [("red", "#e05a4f"), ("blue", "#3f7fd9"), ("green", "#3fa35b"), ("orange", "#f08c2e"), ("purple", "#8a5bd1"), ("pink", "#e86fa6"),
        ("yellow", "#f2c94c"), ("brown", "#8b5a2b"), ("gray", "#9aa0a6"), ("black", "#333333")]
KSENT = [("The bird is ____ the nest.", "in", ["under", "behind", "next to"]), ("The hat is ____ my head.", "on", ["under", "in", "behind"]),
         ("The cat sleeps ____ the bed, on the floor below.", "under", ["on", "above", "in"]), ("The fish swims ____ the water.", "in", ["on", "above", "under"]),
         ("The plane flies ____ the clouds.", "above", ["under", "in", "behind"]), ("The cup is ____ the table.", "on", ["in", "under", "behind"]),
         ("I sit ____ my friend, side by side.", "next to", ["under", "on", "in"]), ("The dog hides ____ the tree. I cannot see it.", "behind", ["on", "in", "above"]),
         ("Put the toys ____ the box.", "in", ["on", "under", "above"]), ("The rug is ____ the chair, on the floor.", "under", ["above", "in", "on"]),
         ("The sun is ____ the house, up in the sky.", "above", ["under", "in", "behind"]), ("The cookies are ____ the jar.", "in", ["on", "under", "above"]),
         ("Put your coat ____ the hook.", "on", ["in", "under", "behind"]), ("The ball rolled ____ the couch. Now it is dark there.", "under", ["on", "above", "next to"]),
         ("I stand ____ Mom in line, right by her side.", "next to", ["under", "in", "above"]), ("The kite is high ____ the trees.", "above", ["under", "in", "behind"]),
         ("The frog sits ____ the log.", "on", ["in", "under", "above"]), ("The moon hid ____ a cloud.", "behind", ["in", "on", "next to"]),
         ("The keys are ____ my pocket.", "in", ["on", "above", "behind"]), ("The bug crawled ____ the rock to hide.", "under", ["on", "above", "next to"])]
OPP_P = [("in", "out"), ("on", "off"), ("up", "down"), ("over", "under"), ("above", "below"), ("front", "back"), ("top", "bottom"), ("near", "far")]


def u_positions(U, P):
    R = U.R

    def m_pic():
        obj = R.choice(["table", "box"])
        pos = R.choice({"table": ["on", "under", "next to", "above"], "box": ["in", "on", "next to", "behind"]}[obj])
        cn, col = R.choice(COLS)
        wr = R.sample([x for x in ["in", "on", "under", "next to", "above", "behind"] if x != pos], 3)
        return item("%sWhere is the %s ball?" % (pos_svg(obj, pos, col), cn), "%s the %s" % (pos, obj), ["%s the %s" % (x, obj) for x in wr],
                    "The ball is <b>%s</b> the %s." % (pos, obj))

    def m_fill():
        s_, a, wr = R.choice(KSENT)
        return item("Which word fits?<br>%s" % q(s_), a, wr, "<b>%s</b> tells where." % a)

    def m_opp():
        a, b = R.choice(OPP_P)
        if R.random() < 0.5:
            a, b = b, a
        wr = R.sample([x for p in OPP_P for x in p if x not in (a, b)], 3)
        return item("What is the opposite of <b>%s</b>?" % a, b, wr, "<b>%s</b> and <b>%s</b> are opposites." % (a, b))

    sets = U.sets([
        ("Where is the ball?", [(m_pic, 20)]),
        ("In, on, under", [(m_pic, 20)]),
        ("Which word fits?", [(m_fill, 20)]),
        ("Opposites", [(m_opp, 14), (m_pic, 6)]),
        ("Mixed practice", [(m_pic, 18), (m_opp, 2)]),
    ])
    body = lesson(
        "<p><b>Position words</b> tell where something is.</p>"
        "<ul><li><b>in</b> the box</li><li><b>on</b> the table</li><li><b>under</b> the bed</li><li><b>next to</b> the door</li>"
        "<li><b>behind</b> the tree</li><li><b>above</b> the house</li></ul>",
        [("The bird is ____ the nest.", ["The bird is inside the nest."], "in"), ("What is the opposite of up?", ["up and down"], "down")],
        ["Mixing up in and on.", "Mixing up above and under."])
    faq = [("What are position words?", "Words that tell where something is, like in, on, under and next to."),
           ("What is the difference between in and on?", "In means inside. On means on top."),
           ("What is the opposite of under?", "Over or above.")]
    return dict(code="L.K.1e", std="Use the most frequently occurring prepositions (e.g., to, from, in, out, on, off, for, of, by, with).", title="Position Words",
                short="Position words", meta="Free Kindergarten position word worksheets with pictures: in, on, under, next to, behind and above. 100 questions with answers (Common Core L.K.1e).",
                kb="in · on · under · next to", ks="Position words tell where something is.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ capital letters, periods and words in a sentence (L.K.2a, b; RF.K.1c)
KS = ["I see a cat.", "The dog can run.", "I like my hat.", "We go to school.", "The sun is hot.", "My mom is here.", "I can hop.",
      "The frog is green.", "We like to play.", "I have a red ball.", "The bird can sing.", "It is a big box.", "I love my dad.",
      "The cake is good.", "We see the moon.", "My cat is fat.", "I am six.", "The bus is big.", "We can swim.", "I see a bee.",
      "The cat sat on my bed.", "My dad has a big red car.", "We can see the stars at night.", "The pig is in the mud.", "Mom and I like to read.",
      "The kids play in the snow."]
KQ = ["Can you hop?", "Is it hot?", "Do you like cake?", "Where is my hat?", "Can we play?", "Is the dog big?", "Who is here?", "Do you see it?"]


def u_sentences(U, P):
    R = U.R

    def m_right():
        s_ = R.choice(KS)
        wr = [s_[0].lower() + s_[1:], s_[:-1], s_[0].lower() + s_[1:-1]]
        if s_.startswith("I "):
            wr = ["i" + s_[1:], s_[:-1], "i" + s_[1:-1]]
        return item_cs("Which sentence is written correctly?", s_, wr, "A sentence starts with a capital letter and ends with a period.")

    def m_start():
        s_ = R.choice(KS)
        low = s_[0].lower() + s_[1:]
        first = low.split()[0]
        pool = sorted(set(x.strip(".") for x in low.split()[1:] if x.strip(".") != first))
        if len(pool) < 3:
            return None
        wr = R.sample(pool, 3)
        return item("Which word needs a capital letter?<br>%s" % q(low), first, wr, "The first word of a sentence starts with a capital letter: <b>%s</b>." % cap(first))

    def m_end():
        if R.random() < 0.6:
            s_ = R.choice(KS)
            ans = "period (.)"
        else:
            s_ = R.choice(KQ)
            ans = "question mark (?)"
        return item("What goes at the end?<br>%s" % q(s_[:-1] + " ___"), ans,
                    [x for x in ("period (.)", "question mark (?)", "comma (,)", "capital letter") if x != ans],
                    "A telling sentence ends with a period. An asking sentence ends with a question mark.")

    def m_count():
        s_ = R.choice(KS + KQ)
        n = len(s_.split())
        wr = [str(x) for x in (n - 1, n + 1, n + 2) if x > 0]
        if len(wr) < 3:
            wr.append(str(n + 3))
        return item("How many words are in this sentence?<br>%s" % q(s_), str(n), wr[:3], "Count the words: %s. That is %d." % (" / ".join(x.strip(".?") for x in s_.split()), n))

    def m_i():
        s_ = R.choice([x for x in KS if x.startswith("I ")])
        name = P.next()[0]
        s2 = "%s and i %s" % (name, s_[2:])
        good = "%s and I %s" % (name, s_[2:])
        return item_cs("Which word needs a capital letter?<br>%s" % q(s2), "i", ["and", s_.split()[1], s_.split()[-1].strip(".")],
                       "The word <b>I</b> is always a capital letter: <i>%s</i>" % good)

    sets = U.sets([
        ("Start with a capital", [(m_start, 20)]),
        ("End with a period", [(m_end, 20)]),
        ("Written correctly", [(m_right, 20)]),
        ("Count the words", [(m_count, 20)]),
        ("Mixed practice", [(m_i, 8), (m_end, 6), (m_count, 6)]),
    ])
    body = lesson(
        "<p>A sentence:</p><ul><li>starts with a <b>capital letter</b></li><li>ends with a <b>period (.)</b> or a <b>question mark (?)</b></li>"
        "<li>has spaces between the words</li></ul><p>The word <b>I</b> is always a capital letter.</p>",
        [("the dog can run", ["Capital T.", "Period at the end."], "The dog can run."), ("I see a cat.", ["I / see / a / cat"], "4 words")],
        ["Forgetting the period.", "Writing a small i for the word I."])
    faq = [("How does a sentence start?", "With a capital letter."), ("How does a telling sentence end?", "With a period (.)."),
           ("Is the word I always a capital?", "Yes. I is always written as a capital letter.")]
    return dict(code="L.K.2a, L.K.2b, RF.K.1c", std="Capitalize the first word in a sentence and the pronoun I. Recognize and name end punctuation. Understand that words are separated by spaces in print.",
                title="Capitals and Periods", short="Capitals and periods",
                meta="Free Kindergarten worksheets: capital letters, periods and counting the words in a sentence. 100 questions with answers (Common Core L.K.2a, L.K.2b).",
                kb="The dog can run.", ks="Start with a capital letter. End with a period.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ opposites (L.K.5b)
OPP = [("big", "small"), ("hot", "cold"), ("up", "down"), ("fast", "slow"), ("day", "night"), ("happy", "sad"), ("wet", "dry"), ("open", "closed"),
       ("tall", "short"), ("full", "empty"), ("in", "out"), ("loud", "quiet"), ("old", "new"), ("light", "dark"), ("hard", "soft"), ("clean", "dirty"),
       ("push", "pull"), ("stop", "go"), ("top", "bottom"), ("first", "last"), ("yes", "no"), ("black", "white"), ("near", "far"), ("thick", "thin"),
       ("left", "right"), ("give", "take"), ("win", "lose"), ("laugh", "cry"), ("awake", "asleep"), ("heavy", "light"),
       ("before", "after"), ("on", "off"), ("sweet", "sour"), ("early", "late"), ("smooth", "rough"), ("float", "sink")]
OS = [("An elephant is big. A mouse is ____.", "small", ["big", "tall", "loud"]), ("Fire is hot. Ice is ____.", "cold", ["hot", "wet", "loud"]),
      ("A cheetah is fast. A snail is ____.", "slow", ["fast", "big", "loud"]), ("The sun comes out in the day. The moon comes out at ____.", "night", ["day", "noon", "lunch"]),
      ("A giraffe is tall. A puppy is ____.", "short", ["tall", "fast", "hot"]), ("A drum is loud. A whisper is ____.", "quiet", ["loud", "big", "hot"]),
      ("A rock is hard. A pillow is ____.", "soft", ["hard", "loud", "tall"]), ("The glass of milk is full. The jar of cookies is ____.", "empty", ["full", "big", "hot"]),
      ("My shirt got wet in the rain. The towel is ____.", "dry", ["wet", "loud", "tall"]), ("A clown makes me laugh. A sad movie makes me ____.", "cry", ["laugh", "run", "sing"]),
      ("Green means go. Red means ____.", "stop", ["go", "up", "in"]), ("The owl is awake at night. The baby is ____ at night.", "asleep", ["awake", "loud", "fast"]),
      ("The new shoes are clean. The old shoes are ____.", "dirty", ["clean", "fast", "tall"]), ("The door was closed. Now it is ____.", "open", ["closed", "dark", "slow"])]


def u_opposites(U, P):
    R = U.R
    flat = sorted(set(x for p in OPP for x in p))

    def m_opp():
        a, b = R.choice(OPP)
        if R.random() < 0.5:
            a, b = b, a
        wr = R.sample([x for x in flat if x not in (a, b) and not (a == "light" and x in ("dark", "heavy"))], 3)
        return item("What is the opposite of <b>%s</b>?" % a, b, wr, "<b>%s</b> and <b>%s</b> are opposites." % (a, b))

    def m_sent():
        s_, a, wr = R.choice(OS)
        return item("Which word fits?<br>%s" % q(s_), a, wr, "<b>%s</b> is the opposite word that fits." % a)

    def m_pair():
        a, b = R.choice(OPP)
        good = "%s – %s" % (a, b)
        o = R.sample([p for p in OPP if p != (a, b)], 3)
        wr = ["%s – %s" % (a, o[0][0]), "%s – %s" % (o[1][0], b), "%s – %s" % (o[2][0], o[0][1])]
        if a == "light" or b == "light" or "light" in (o[0][0], o[1][0]):
            return None
        return item("Which two words are opposites?", good, wr, "<b>%s</b> and <b>%s</b> mean the opposite." % (a, b))

    sets = U.sets([
        ("Find the opposite", [(m_opp, 20)]),
        ("Opposite pairs", [(m_pair, 20)]),
        ("Opposites in sentences", [(m_sent, 14), (m_opp, 6)]),
        ("More opposites", [(m_opp, 14), (m_pair, 6)]),
        ("Mixed practice", [(m_pair, 10), (m_opp, 10)]),
    ])
    body = lesson(
        "<p><b>Opposites</b> are words that mean very different things.</p>"
        "<ul><li>big – small</li><li>hot – cold</li><li>up – down</li><li>fast – slow</li><li>day – night</li><li>happy – sad</li></ul>",
        [("What is the opposite of wet?", ["wet – dry"], "dry"), ("An elephant is big. A mouse is ____.", ["big – small"], "small")],
        ["Picking a word that means almost the same: big and tall are not opposites.", "Light can have two opposites: dark and heavy."])
    faq = [("What is an opposite?", "A word that means the very different thing, like hot and cold."),
           ("What is the opposite of open?", "Closed."),
           ("Can a word have two opposites?", "Yes. Light can be the opposite of dark or of heavy.")]
    return dict(code="L.K.5b", std="Demonstrate understanding of frequently occurring verbs and adjectives by relating them to their opposites (antonyms).",
                title="Opposites", short="Opposites",
                meta="Free Kindergarten opposites worksheets: big and small, hot and cold, up and down. 100 questions with answers (Common Core L.K.5b).",
                kb="big – small, hot – cold", ks="Opposites mean very different things.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ sorting into categories (L.K.5a), with pictures
GRP = {"animal": ["cat", "dog", "bear", "rabbit", "frog", "duck", "bird", "fish", "squirrel"],
       "weather": ["sun", "cloud", "rain", "snow", "storm"], "plant": ["tree", "flower", "leaf", "cactus", "plant"],
       "clothing": ["coat", "hat", "sock"], "thing that makes music": ["drum", "bell"], "thing in the sky": ["moon", "star", "sun", "cloud"]}
GRP2 = {"animal": GRP["animal"], "weather": ["rain", "snow", "storm", "wind"], "plant": GRP["plant"], "clothing": GRP["clothing"],
        "thing that makes music": GRP["thing that makes music"], "food": ["apple", "egg"], "thing in the kitchen": ["cup", "spoon"]}
WGRP = {"color": ["red", "blue", "green", "yellow", "pink", "orange"], "shape": ["circle", "square", "triangle", "star", "heart"],
        "number": ["one", "two", "three", "four", "five", "six"], "food": ["apple", "bread", "milk", "rice", "cheese", "carrot"],
        "animal": ["cow", "pig", "horse", "lion", "duck", "goat"], "toy": ["ball", "doll", "kite", "blocks", "puzzle", "yo-yo"]}


def u_sort(U, P):
    R = U.R

    def m_pic_which():
        g = R.choice(sorted(GRP2))
        a = R.choice(GRP2[g])
        wr = [R.choice(GRP2[x]) for x in R.sample([x for x in GRP2 if x != g], 3)]
        ch = [a] + wr
        R.shuffle(ch)
        return item("%sWhich one is %s <b>%s</b>?" % (fig(K.row(ch, words=[K.name(x) for x in ch], size=80)), "an" if g[0] in "aeiou" else "a", g),
                    K.name(a), [K.name(x) for x in wr], "The <b>%s</b> is %s %s." % (K.name(a), "an" if g[0] in "aeiou" else "a", g))

    def m_pic_odd():
        g = R.choice([x for x in GRP2 if len(GRP2[x]) >= 3])
        ins = R.sample(GRP2[g], 3)
        out = R.choice(GRP2[R.choice([x for x in GRP2 if x != g])])
        ch = ins + [out]
        R.shuffle(ch)
        return item("%sWhich one does <b>not</b> belong?" % fig(K.row(ch, words=[K.name(x) for x in ch], size=80)), K.name(out), [K.name(x) for x in ins],
                    "The others are all %s%s. The <b>%s</b> is not." % (g, "s" if not g.startswith(("weather", "clothing", "food")) else "", K.name(out)))

    def m_word_odd():
        g = R.choice(sorted(WGRP))
        ins = R.sample(WGRP[g], 3)
        out = R.choice(WGRP[R.choice([x for x in WGRP if x != g and x not in ("food",) or g != "food"])])
        if out in ins or out in WGRP[g]:
            return None
        return item("Which word does <b>not</b> belong?<br>%s" % q(", ".join(sorted(ins + [out]))), out, ins, "%s are all %ss. <b>%s</b> is not." % (", ".join(ins), g, out))

    def m_word_group():
        g = R.choice(sorted(WGRP))
        ws = R.sample(WGRP[g], 3)
        return item("What group do these words belong to?<br>%s" % q(", ".join(ws)), g + "s", [x + "s" for x in R.sample([x for x in WGRP if x != g], 3)],
                    "%s are all %ss." % (", ".join(ws), g))

    sets = U.sets([
        ("Find the picture", [(m_pic_which, 20)]),
        ("Which picture does not belong?", [(m_pic_odd, 20)]),
        ("Which word does not belong?", [(m_word_odd, 20)]),
        ("Name the group", [(m_word_group, 20)]),
        ("Mixed practice", [(m_pic_which, 8), (m_pic_odd, 6), (m_word_odd, 6)]),
    ])
    body = lesson(
        "<p>We can <b>sort</b> things into groups.</p>"
        "<ul><li>Animals: cat, dog, frog</li><li>Colors: red, blue, green</li><li>Weather: rain, snow, wind</li><li>Clothing: coat, hat, sock</li></ul>"
        "<p>Ask: <i>How are these the same?</i></p>",
        [("cat, dog, hat, frog", ["cat, dog and frog are animals."], "hat"), ("red, blue, green", ["They are all colors."], "colors")],
        ["Picking a word that fits a different group.", "Sorting by the first letter instead of by meaning."])
    faq = [("What does sort mean?", "To put things that are the same kind into a group."),
           ("Which one does not belong in cat, dog, apple, frog?", "Apple. The others are animals."),
           ("Why sort words?", "Sorting helps you understand what words mean and how they go together.")]
    return dict(code="L.K.5a", std="Sort common objects into categories (e.g., shapes, foods) to gain a sense of the concepts the categories represent.",
                title="Sorting Into Groups", short="Sorting into groups",
                meta="Free Kindergarten sorting worksheets with pictures: animals, colors, weather and more. Which one does not belong? 100 questions with answers (Common Core L.K.5a).",
                kb="Which one does not belong?", ks="Things that are the same kind go in one group.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ characters, setting and events (RL.K.3)
# (story, who, [wrong who], where, [wrong where], what happened, [wrong])
KST = [("Pam has a red ball. She kicks it at the park. The ball goes far.", "Pam", ["Tom", "a dog", "a frog"], "at the park", ["at the zoo", "in a car", "at the pool"],
        "Pam kicks a ball.", ["Pam eats a cake.", "Pam reads a book.", "Pam takes a nap."]),
       ("A frog sits on a log in the pond. A bug flies by. The frog eats the bug.", "a frog", ["a cat", "a girl", "a bear"], "in the pond", ["in a house", "at school", "in a tree"],
        "The frog eats a bug.", ["The frog sleeps.", "The frog sings.", "The frog swims away."]),
       ("Ben and Dad go to the farm. They see a pig and a cow. Ben pets the cow.", "Ben", ["Mom", "a duck", "a fox"], "at the farm", ["at the beach", "at school", "in a store"],
        "Ben pets a cow.", ["Ben rides a bike.", "Ben plays tag.", "Ben eats pizza."]),
       ("The cat is in the kitchen. She jumps on the table. She drinks the milk!", "the cat", ["a dog", "a boy", "a bird"], "in the kitchen", ["at the park", "in a boat", "at the farm"],
        "The cat drinks the milk.", ["The cat runs outside.", "The cat sleeps.", "The cat plays with a ball."]),
       ("Sue builds a sand castle at the beach. A big wave comes. The castle falls down.", "Sue", ["Max", "a crab", "a cat"], "at the beach", ["in the snow", "at home", "at the zoo"],
        "A wave knocks down the castle.", ["Sue eats ice cream.", "Sue goes to bed.", "Sue finds a dog."]),
       ("A bear wakes up in his den. He is hungry. He finds honey in a tree.", "a bear", ["a bee", "a girl", "a fish"], "in the woods", ["at school", "in a city", "at the pool"],
        "The bear finds honey.", ["The bear swims.", "The bear sings.", "The bear goes back to sleep."]),
       ("Tim has a new kite. He flies it on the hill. The wind takes it up high.", "Tim", ["Sue", "a bird", "Mom"], "on a hill", ["in a bath", "in a shop", "in bed"],
        "Tim flies a kite.", ["Tim digs a hole.", "Tim paints a picture.", "Tim eats lunch."]),
       ("Mom and Ana bake a cake in the kitchen. They put on pink frosting. It is for Dad.", "Ana", ["Ben", "a cat", "a frog"], "in the kitchen", ["at the park", "on a bus", "at the farm"],
        "They bake a cake.", ["They plant a tree.", "They go swimming.", "They read a book."]),
       ("A duck swims in the lake. Her ducklings swim behind her. They go to their nest.", "a duck", ["a frog", "a fox", "a boy"], "in the lake", ["in a tree", "at school", "in a car"],
        "The ducks swim to their nest.", ["The ducks fly to the moon.", "The ducks eat cake.", "The ducks go to sleep in a bed."]),
       ("Jon lost his shoe at school. He looks under his desk. He finds it there!", "Jon", ["Pam", "a dog", "the teacher"], "at school", ["at the beach", "at the farm", "in the woods"],
        "Jon finds his shoe.", ["Jon loses his hat.", "Jon eats a snack.", "Jon goes home."]),
       ("It is snowing. Kim and her dog play in the yard. They make a snowman.", "Kim", ["Tim", "a cat", "a bird"], "in a snowy yard", ["at the beach", "in a kitchen", "on a boat"],
        "They make a snowman.", ["They swim in a pool.", "They bake a pie.", "They ride a bus."]),
       ("A bird makes a nest in a tree. She lays three eggs. Soon the eggs hatch.", "a bird", ["a bear", "a girl", "a fish"], "in a tree", ["in a pond", "at school", "in a car"],
        "The eggs hatch.", ["The tree falls down.", "The bird swims.", "The eggs roll away."]),
       ("Max goes to the zoo with Grandma. He sees a tall giraffe. It eats leaves.", "Max", ["Grandpa", "a lion", "Ana"], "at the zoo", ["at home", "at the beach", "in the snow"],
        "Max sees a giraffe.", ["Max rides a horse.", "Max eats leaves.", "Max goes to bed."]),
       ("Liz has a little fish. She feeds it every day. The fish swims in its bowl.", "Liz", ["Max", "a cat", "Dad"], "at home", ["at the zoo", "at the farm", "on a hill"],
        "Liz feeds her fish.", ["Liz loses her fish.", "Liz goes fishing.", "Liz buys a dog."]),
       ("A mouse finds some cheese in the barn. A cat sees the mouse. The mouse runs into a hole.", "a mouse", ["a cow", "a boy", "a bee"], "in the barn", ["in a pool", "at school", "in a car"],
        "The mouse runs into a hole.", ["The mouse eats the cat.", "The mouse falls asleep.", "The mouse flies away."]),
       ("Sam and Lin go to the pool. They jump in the water. They swim and splash.", "Sam and Lin", ["Mom and Dad", "two cats", "a fish"], "at the pool", ["in the snow", "at the library", "in a tree"],
        "They swim and splash.", ["They build a snowman.", "They read books.", "They bake cookies."]),
       ("A bee flies to a flower. It gets food from the flower. Then it flies home to the hive.", "a bee", ["a bird", "a dog", "a boy"], "in a garden", ["in the sea", "in a car", "at school"],
        "The bee flies home to the hive.", ["The bee falls asleep.", "The bee eats a cake.", "The bee swims."]),
       ("Dan has a loose tooth. He eats an apple. The tooth comes out!", "Dan", ["Liz", "a horse", "Mom"], "at home", ["at the zoo", "in the woods", "on a bus"],
        "Dan’s tooth comes out.", ["Dan loses his apple.", "Dan goes to school.", "Dan buys a toy."]),
       ("A pup sees a puddle in the yard. He jumps in it. Now he is all wet and muddy!", "a pup", ["a cat", "a girl", "a duck"], "in the yard", ["in a store", "in a tree", "at school"],
        "The pup jumps in a puddle.", ["The pup takes a bath.", "The pup goes to sleep.", "The pup eats a bone."]),
       ("Gus rides the bus to school. He sits with his friend Joy. They talk all the way.", "Gus", ["Joy", "the driver", "a dog"], "on the bus", ["at the beach", "on a farm", "in the snow"],
        "Gus sits with Joy.", ["Gus walks home.", "Gus drives the bus.", "Gus sleeps."])]


def u_story(U, P):
    R = U.R

    def m_who():
        s = R.choice(KST)
        return item("Read the story. Who is in the story?<br>%s" % PAS % s[0], cap(s[1]), [cap(x) for x in s[2]], "The story is about <b>%s</b>." % s[1])

    def m_where():
        s = R.choice(KST)
        return item("Read the story. Where does the story happen?<br>%s" % PAS % s[0], s[3], s[4], "The story happens <b>%s</b>." % s[3])

    def m_what():
        s = R.choice(KST)
        return item("Read the story. What happens?<br>%s" % PAS % s[0], s[5], s[6], "In the story, %s" % s[5][0].lower() + s[5][1:])

    def m_kind():
        s = R.choice(KST)
        k = R.randint(0, 2)
        ans = ["a character (who)", "the setting (where)", "an event (what happens)"][k]
        part = [s[1], s[3], s[5]][k]
        return item("Read the story.<br>%s<br>Is <b>%s</b> a character, the setting or an event?" % (PAS % s[0], part), ans,
                    [x for x in ("a character (who)", "the setting (where)", "an event (what happens)") if x != ans] + ["the title"],
                    "<b>%s</b> is %s." % (part, ans))

    def m_end():
        s = R.choice(KST)
        last = s[0].rstrip(".!").split(". ")[-1].rstrip(".!") + "."
        o = R.sample([x for x in KST if x != s], 3)
        wr = [x[0].rstrip(".!").split(". ")[-1].rstrip(".!") + "." for x in o]
        return item("Read the story. What happens at the end?<br>%s" % PAS % s[0], last, wr, "The last part of the story: %s" % last)

    sets = U.sets([
        ("Who is in the story?", [(m_who, 20)]),
        ("Where is it?", [(m_where, 20)]),
        ("What happens?", [(m_what, 20)]),
        ("At the end", [(m_end, 20)]),
        ("Who, where or what?", [(m_kind, 20)]),
    ])
    body = lesson(
        "<p>When you read a story, ask:</p><ul><li><b>Who</b> is in the story? (the characters)</li><li><b>Where</b> is it? (the setting)</li>"
        "<li><b>What</b> happens? (the events)</li></ul>",
        [("Pam kicks a ball at the park.", ["Who? Pam.", "Where? The park.", "What? She kicks a ball."], "Pam, the park, kicks a ball")],
        ["Picking a character who is not in the story.", "Picking a place that is not in the story."])
    faq = [("What is a character?", "A person or animal in a story."),
           ("What is the setting?", "Where the story happens."),
           ("What is an event?", "Something that happens in the story.")]
    return dict(code="RL.K.3", std="With prompting and support, identify characters, settings, and major events in a story.", title="Who, Where, What Happens",
                short="Characters and setting", meta="Free Kindergarten reading worksheets: very short stories. Find who is in the story, where it happens and what happens. 100 questions with answers (Common Core RL.K.3).",
                kb="Who? Where? What happens?", ks="Characters are who. The setting is where. Events are what happens.",
                body=body, faq=faq, sets=sets)


UNITS = [("plural-nouns", 7, u_plurals), ("question-words", 8, u_question_words), ("position-words", 9, u_positions),
         ("capitals-and-periods", 10, u_sentences), ("opposites", 11, u_opposites), ("sorting-into-groups", 12, u_sort),
         ("characters-and-setting", 13, u_story)]
