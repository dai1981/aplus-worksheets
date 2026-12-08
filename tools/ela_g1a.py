# -*- coding: utf-8 -*-
"""US ELA Grade 1 – Language units (L.1.1, L.1.2). Very short sentences a 6–7 year old can read. All sentences written for this site."""
from ela_common import item, item_cs, lesson, q, u, cap
import ela_words as W

# ------------------------------------------------------------ common and proper nouns (L.1.1b)
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
TOWNS = ["Ohio", "Texas", "Chicago", "Boston", "Denver", "Florida", "Utah", "Iowa", "Miami", "Dallas"]
PETS = [("Rex", "dog"), ("Max", "dog"), ("Buddy", "dog"), ("Mittens", "cat"), ("Tiger", "cat"), ("Coco", "bird"), ("Bubbles", "fish"), ("Hops", "bunny")]
SCHOOLS = ["Pine Hill School", "Oak Park School", "Lake View School", "Elm Street School"]
COMMONS = ["dog", "cat", "park", "school", "teacher", "city", "ball", "hat", "boy", "girl", "store", "tree", "book", "mom", "day", "street",
           "cake", "bike", "house", "car"]
CAT_EX = {"city": ["Chicago", "Boston", "Denver", "Miami", "Dallas"], "day": DAYS, "month": MONTHS, "state": ["Ohio", "Texas", "Florida", "Utah", "Iowa"],
          "school": SCHOOLS}


def u_nouns(U, P):
    R = U.R

    def sent():
        k = R.randint(0, 4)
        if k == 0:
            n = P.next()[0]
            c = R.choice(["park", "store", "zoo", "beach", "library"])
            return "%s went to the %s." % (n, c), n, c
        if k == 1:
            d = R.choice(DAYS)
            c = R.choice(["cake", "pizza", "soup", "pancakes", "tacos"])
            return "We eat %s on %s." % (c, d), d, c
        if k == 2:
            p, a = R.choice(PETS)
            c = R.choice(["bed", "toy", "bowl"])
            return "My %s %s has a %s." % (a, p, c), p, c
        if k == 3:
            t = R.choice(TOWNS)
            c = R.choice(["aunt", "uncle", "cousin", "grandma"])
            return "My %s lives in %s." % (c, t), t, c
        m = R.choice(MONTHS)
        c = R.choice(["party", "trip", "picnic"])
        return "We have a %s in %s." % (c, m), m, c

    def m_kind():
        s_, pr, co = sent()
        k = R.randint(0, 1)
        w = [pr, co][k]
        ans = ["proper noun", "common noun"][k]
        e = "<b>%s</b> is the name of one special person, pet, place or day, so it is a proper noun." % pr if k == 0 else \
            "<b>%s</b> names any %s, not a special one, so it is a common noun." % (co, co)
        return item("Is the underlined word a common noun or a proper noun?<br>%s" % q(s_.replace(w, u(w), 1)), ans,
                    [["common noun", "proper noun"][k], "verb", "adjective"], e)

    def m_which():
        k = R.randint(0, 3)
        pr = [P.next()[0], R.choice(DAYS), R.choice(TOWNS), R.choice(PETS)[0]][k]
        return item("Which word is a <b>proper noun</b>?", pr, R.sample(COMMONS, 3), "<b>%s</b> is a special name, so it starts with a capital letter." % pr)

    def m_common():
        c = R.choice(COMMONS)
        o = [P.next()[0], R.choice(DAYS), R.choice(TOWNS)]
        return item("Which word is a <b>common noun</b>?", c, o, "<b>%s</b> names any %s. The other words are special names." % (c, c))

    def m_match():
        c = R.choice(sorted(CAT_EX))
        a = R.choice(CAT_EX[c])
        o = [R.choice(CAT_EX[x]) for x in R.sample([x for x in CAT_EX if x != c], 3)]
        return item("Which proper noun names a <b>%s</b>?" % c, a, o, "<b>%s</b> is the name of a %s." % (a, c))

    def m_cap():
        s_, pr, co = sent()
        low = s_.replace(pr, pr.lower(), 1)
        words = [x.strip(".") for x in low.split()[1:] if x.strip(".") != pr.lower()]
        words = sorted(set(w for w in words if len(w) > 2))
        if len(words) < 3:
            return None
        return item("Which word should start with a capital letter?<br>%s" % q(low), pr.lower(), R.sample(words, 3),
                    "<b>%s</b> is a proper noun, so write it with a capital letter." % pr)

    sets = U.sets([
        ("Common or proper?", [(m_kind, 20)]),
        ("Find the proper noun", [(m_which, 14), (m_common, 6)]),
        ("Names for people, places and days", [(m_match, 14), (m_which, 6)]),
        ("Capital letters", [(m_cap, 20)]),
        ("Mixed practice", [(m_kind, 8), (m_cap, 6), (m_common, 6)]),
    ])
    body = lesson(
        "<p>A <b>noun</b> names a person, place, animal or thing.</p>"
        "<ul><li>A <b>common noun</b> names any one: <i>girl, dog, city, day</i>.</li>"
        "<li>A <b>proper noun</b> names a special one: <i>Mia, Rex, Chicago, Monday</i>. It starts with a capital letter.</li></ul>",
        [("Mia went to the park.", ["Mia is a special name.", "park is any park."], "Mia = proper, park = common"),
         ("my dog rex likes to run.", ["Rex is a special name."], "Rex needs a capital letter")],
        ["Forgetting the capital letter on a name.", "Using a capital letter for a common noun: the Park."])
    faq = [("What is a proper noun?", "A special name for a person, pet, place, day or month, like Sam, Texas or Friday."),
           ("What is a common noun?", "A word for any person, place or thing, like boy, city or cat."),
           ("Why do proper nouns get capital letters?", "The capital letter shows that it is a special name.")]
    return dict(code="L.1.1b", std="Use common, proper, and possessive nouns.", title="Common and Proper Nouns", short="Common and proper nouns",
                meta="Free Grade 1 common and proper noun worksheets: girl or Mia, city or Chicago. 100 questions with answers (Common Core L.1.1b).",
                kb="dog or Rex? city or Chicago?", ks="Common nouns name any one. Proper nouns name a special one and start with a capital.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ singular and plural nouns with matching verbs (L.1.1c)
NV = [("dog", "bark", "at the cat"), ("cat", "sleep", "on the bed"), ("bird", "sing", "in the tree"), ("frog", "jump", "into the pond"),
      ("duck", "swim", "in the lake"), ("girl", "read", "a book"), ("boy", "kick", "the ball"), ("bee", "buzz", "by the flowers"),
      ("fox", "run", "into the woods"), ("bus", "stop", "at the corner"), ("baby", "cry", "at night"), ("horse", "eat", "hay"),
      ("cow", "eat", "grass"), ("kid", "play", "tag"), ("bell", "ring", "at noon"), ("star", "shine", "at night"), ("pig", "roll", "in the mud"),
      ("bunny", "hop", "in the grass"), ("clock", "tick", "on the wall"), ("car", "go", "down the road"), ("dish", "sit", "in the sink"),
      ("monkey", "climb", "the tree"), ("lamb", "drink", "milk"), ("puppy", "dig", "in the yard"), ("box", "fall", "off the shelf")]
NUM = ["two", "three", "four", "five", "six", "many"]


def u_plural(U, P):
    R = U.R

    def m_plural():
        n = R.choice([x[0] for x in NV] + W.PL_S[:20])
        p = W.plural(n)
        return item("What is the plural of <b>%s</b>? (more than one)" % n, p, W.wrong_plurals(n), "One %s, two <b>%s</b>." % (n, p))

    def m_count():
        n, v, ph = R.choice(NV)
        p = W.plural(n)
        k = R.choice(NUM)
        return item("Which word completes it?<br>%s" % q("I see one %s and %s ____." % (n, k)), p, W.wrong_plurals(n),
                    "<b>%s</b> means more than one, so use <b>%s</b>." % (k, p))

    def m_verb():
        n, v, ph = R.choice(NV)
        p = W.plural(n)
        k = R.randint(0, 1)
        if k == 0:
            s_ = "The %s ____ %s." % (n, ph)
            ans, wr = W.third(v), [v, W.ing(v), "to " + v]
            e = "One %s, so the verb ends in <b>-s</b>: <b>%s</b>." % (n, ans)
        else:
            s_ = "The %s ____ %s." % (p, ph)
            ans, wr = v, [W.third(v), W.ing(v), "to " + v]
            e = "More than one %s, so the verb has no -s: <b>%s</b>." % (n, ans)
        return item("Which verb completes the sentence?<br>%s" % q(s_), ans, wr, e)

    def m_which():
        n, v, ph = R.choice(NV)
        p = W.plural(n)
        if R.random() < 0.5:
            good = "The %s %s %s." % (n, W.third(v), ph)
            wr = ["The %s %s %s." % (n, v, ph), "The %s %s %s." % (p, W.third(v), ph), "A %s %s %s." % (p, v, ph)]
            e = "One %s goes with <b>%s</b>." % (n, W.third(v))
        else:
            good = "The %s %s %s." % (p, v, ph)
            wr = ["The %s %s %s." % (p, W.third(v), ph), "The %s %s %s." % (n, v, ph), "A %s %s %s." % (p, W.third(v), ph)]
            e = "More than one %s goes with <b>%s</b>." % (n, v)
        return item("Which sentence is correct?", good, wr, e)

    def m_one():
        n, v, ph = R.choice(NV)
        p = W.plural(n)
        k = R.randint(0, 1)
        s_ = "The %s %s %s." % ([n, p][k], [W.third(v), v][k], ph)
        ans = ["one", "more than one"][k]
        return item("Is it one or more than one?<br>%s" % q(s_.replace([n, p][k], u([n, p][k]), 1)), ans,
                    [["one", "more than one"][1 - k], "none", "we cannot tell"],
                    "<b>%s</b> means %s." % ([n, p][k], ans))

    sets = U.sets([
        ("One or more than one?", [(m_one, 20)]),
        ("Make it plural", [(m_plural, 14), (m_count, 6)]),
        ("How many?", [(m_count, 20)]),
        ("Nouns and verbs that match", [(m_verb, 20)]),
        ("Which sentence is correct?", [(m_which, 20)]),
    ])
    body = lesson(
        "<p>A <b>singular</b> noun means one: <i>dog</i>. A <b>plural</b> noun means more than one: <i>dogs</i>.</p>"
        "<p>Most nouns add <b>-s</b>. Nouns that end in s, x, sh or ch add <b>-es</b>: <i>box → boxes</i>.</p>"
        "<p>The verb must match: <i>The dog <b>barks</b>.</i> <i>The dogs <b>bark</b>.</i></p>",
        [("The cats ____ on the bed. (sleep / sleeps)", ["Cats is more than one.", "No -s on the verb."], "sleep"),
         ("one box, two ____", ["box ends in x.", "Add -es."], "boxes")],
        ["Adding -s to the noun and the verb: The dogs barks.", "Forgetting -es: boxs, dishs."])
    faq = [("What is a plural noun?", "A noun that means more than one, like cats or boxes."),
           ("Why does the verb change?", "With one noun the verb adds -s (The dog runs). With more than one it does not (The dogs run)."),
           ("When do I add -es?", "When the word ends in s, x, sh or ch: buses, foxes, dishes, lunches.")]
    return dict(code="L.1.1c", std="Use singular and plural nouns with matching verbs in basic sentences (e.g., He hops; We hop).",
                title="Singular and Plural Nouns", short="Singular and plural nouns",
                meta="Free Grade 1 singular and plural noun worksheets: dog or dogs, box or boxes, and verbs that match. 100 questions with answers (Common Core L.1.1c).",
                kb="The dog barks. The dogs bark.", ks="One: dog. More than one: dogs. The verb has to match.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ pronouns (L.1.1d)
SUBJ_P = ["I", "you", "he", "she", "it", "we", "they"]
OBJ_P = ["me", "you", "him", "her", "it", "us", "them"]
POSS_P = ["my", "your", "his", "her", "its", "our", "their"]
THINGS = ["ball", "kite", "bike", "hat", "book", "cake", "box", "drum"]
ACT = ["likes to swim", "is six", "can run fast", "has a red hat", "sings well", "is at the park", "reads a lot", "loves pizza"]
ACT2 = ["like to swim", "are six", "can run fast", "have red hats", "sing well", "are at the park", "read a lot", "love pizza"]


def u_pronouns(U, P):
    R = U.R

    def m_replace():
        k = R.randint(0, 3)
        if k == 0:
            n, he, _ = P.next()
            i = R.randrange(len(ACT))
            s_, w, ans = "%s %s." % (n, ACT[i]), n, cap(he)
        elif k == 1:
            a, b = P.next()[0], P.next()[0]
            i = R.randrange(len(ACT2))
            s_, w, ans = "%s and %s %s." % (a, b, ACT2[i]), "%s and %s" % (a, b), "They"
        elif k == 2:
            t = R.choice(THINGS)
            s_, w, ans = "The %s is %s." % (t, R.choice(["red", "new", "big", "on the bed", "under the table"])), "The " + t, "It"
        else:
            n = P.next()[0]
            i = R.randrange(len(ACT2))
            s_, w, ans = "%s and I %s." % (n, ACT2[i]), "%s and I" % n, "We"
        wr = [x for x in ["He", "She", "It", "They", "We"] if x != ans]
        return item("Which word can take the place of the underlined words?<br>%s" % q(s_.replace(w, u(w), 1)), ans, R.sample(wr, 3),
                    "<b>%s</b> can take the place of <i>%s</i>." % (ans, w))

    def m_poss():
        k = R.randint(0, 4)
        t = R.choice(["cat", "dog", "kite", "bike", "house", "hat", "fish"])
        adj = R.choice(["black", "big", "red", "new", "small", "old"])
        if k == 0:
            n, he, his = P.next()
            s_, ans = "%s has a %s. ____ %s is %s." % (n, t, t, adj), cap(his)
        elif k == 1:
            s_, ans = "I have a %s. ____ %s is %s." % (t, t, adj), "My"
        elif k == 2:
            s_, ans = "We have a %s. ____ %s is %s." % (t, t, adj), "Our"
        elif k == 3:
            a, b = P.next()[0], P.next()[0]
            s_, ans = "%s and %s have a %s. ____ %s is %s." % (a, b, t, t, adj), "Their"
        else:
            s_, ans = "You have a %s. ____ %s is %s." % (t, t, adj), "Your"
        wr = [x for x in ["My", "His", "Her", "Our", "Their", "Your"] if x != ans]
        return item("Which word completes the sentence?<br>%s" % q(s_), ans, R.sample(wr, 3),
                    "<b>%s</b> shows who the %s belongs to." % (ans, t))

    def m_obj():
        k = R.randint(0, 3)
        t = R.choice(["the book", "a card", "the ball", "a cookie", "a flower", "the map"])
        if k == 0:
            n, he, _ = P.next()
            s_, ans = "I gave %s to %s. I gave %s to ____." % (t, n, t), "him" if he == "he" else "her"
        elif k == 1:
            a, b = P.next()[0], P.next()[0]
            s_, ans = "Mom gave %s to %s and %s. Mom gave %s to ____." % (t, a, b, t), "them"
        elif k == 2:
            s_, ans = "Dad gave %s to my sister and me. Dad gave %s to ____." % (t, t), "us"
        else:
            s_, ans = "Grandma gave %s to me. Grandma gave %s to ____." % (t, t), "me"
        wr = [x for x in ["him", "her", "them", "us", "me", "I", "they"] if x != ans and not (ans == "me" and x == "I") and not (ans == "them" and x == "they")]
        return item("Which word completes the sentence?<br>%s" % q(s_), ans, R.sample(wr, 3), "Use <b>%s</b> after the action word." % ans)

    def m_find():
        n, he, his = P.next()
        t = R.choice(THINGS)
        s_ = "%s and %s %s %s." % (cap(he), R.choice(["Grandpa", "Mom", "Dad", "Aunt Rosa"]), R.choice(["fixed", "found", "painted"]), "the " + t)
        words = [x.strip(".") for x in s_.split() if x.strip(".").lower() != he]
        return item("Which word is a <b>pronoun</b>?<br>%s" % q(s_), cap(he), R.sample(words, 3), "<b>%s</b> takes the place of a name." % cap(he))

    sets = U.sets([
        ("He, she, it, we, they", [(m_replace, 20)]),
        ("Find the pronoun", [(m_find, 14), (m_replace, 6)]),
        ("My, his, her, our, their", [(m_poss, 20)]),
        ("Me, him, her, us, them", [(m_obj, 20)]),
        ("Mixed practice", [(m_replace, 6), (m_poss, 7), (m_obj, 7)]),
    ])
    body = lesson(
        "<p>A <b>pronoun</b> takes the place of a noun.</p>"
        "<ul><li><i>Mia</i> → <b>she</b>, <i>Sam</i> → <b>he</b>, <i>the ball</i> → <b>it</b></li><li><i>Mia and Sam</i> → <b>they</b>, <i>Sam and I</i> → <b>we</b></li>"
        "<li>After an action: <b>me, him, her, us, them</b></li><li>To show who owns it: <b>my, his, her, our, their</b></li></ul>",
        [("Ben has a dog. ____ dog is big.", ["Ben is a boy.", "Use his."], "His"),
         ("I gave the ball to Ana and Leo.", ["Two people.", "Use them."], "I gave the ball to them.")],
        ["Using he for a girl or she for a boy.", "Using they for one person.", "Writing Me and Sam went home. Write Sam and I went home."])
    faq = [("What is a pronoun?", "A word that takes the place of a noun, like he, she, it, we or they."),
           ("When do I use they?", "When you talk about more than one person or thing."),
           ("Is it his or her?", "His is for a boy or man. Her is for a girl or woman.")]
    return dict(code="L.1.1d", std="Use personal, possessive, and indefinite pronouns (e.g., I, me, my; they, them, their; anyone, everything).",
                title="Pronouns", short="Pronouns",
                meta="Free Grade 1 pronoun worksheets: he, she, it, they, we, his, her, their and them. 100 questions with answers (Common Core L.1.1d).",
                kb="Mia → she, Mia and Sam → they", ks="A pronoun takes the place of a noun.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ verb tenses (L.1.1e)
VT = {"walk": "to school", "play": "with my dog", "help": "Mom cook", "paint": "a picture", "kick": "the ball", "climb": "the tree",
      "jump": "on the bed", "cook": "eggs", "clean": "my room", "pick": "apples", "watch": "a movie", "plant": "seeds", "visit": "Grandma",
      "pull": "the wagon", "fix": "the bike", "wash": "the car", "look": "at the stars", "bake": "cookies", "open": "the gift", "kiss": "the baby"}
PAST_T = ["Yesterday", "Last night", "Last week", "Last summer"]
NOW_T = ["Every day", "Now", "Each morning", "Every week"]
FUT_T = ["Tomorrow", "Next week", "Later today", "Next summer"]


def u_tenses(U, P):
    R = U.R
    verbs = sorted(VT)

    def forms(v):
        return [W.past(v), v, "will " + v, W.ing(v)]

    def m_fill():
        v = R.choice(verbs)
        k = R.randint(0, 2)
        t = R.choice([PAST_T, NOW_T, FUT_T][k])
        subj = R.choice(["I", "We", "They"])
        f = forms(v)
        ans = f[k]
        s_ = "%s, %s ____ %s." % (t, subj if subj == "I" else subj.lower(), VT[v])
        if t == "Now":
            return None
        e = ["<b>%s</b> tells about the past, so use <b>%s</b>." % (t, ans), "<b>%s</b> tells about now, so use <b>%s</b>." % (t, ans),
             "<b>%s</b> tells about the future, so use <b>%s</b>." % (t, ans)][k]
        return item("Which verb completes the sentence?<br>%s" % q(s_), ans, [x for x in f if x != ans], e)

    def m_when():
        v = R.choice(verbs)
        k = R.randint(0, 2)
        subj = R.choice(["I", "We", "They"])
        s_ = "%s %s %s." % (subj, forms(v)[k], VT[v])
        ans = ["in the past", "now", "in the future"][k]
        return item("When does it happen?<br>%s" % q(s_), ans, [x for x in ("in the past", "now", "in the future", "never") if x != ans],
                    "<b>%s</b> %s." % (forms(v)[k], ["ends in -ed, so it already happened", "tells about now", "has will, so it has not happened yet"][k]))

    def m_change():
        v = R.choice(verbs)
        k = R.choice([0, 2])
        subj = R.choice(["I", "We", "They"])
        s_ = "%s %s %s." % (subj, v, VT[v])
        ans = forms(v)[k]
        word = ["yesterday", "tomorrow"][k // 2]
        return item("Tell it about <b>%s</b>.<br>%s" % (word, q(s_)), "%s %s %s." % (subj, ans, VT[v]),
                    ["%s %s %s." % (subj, x, VT[v]) for x in forms(v) if x != ans], "For <b>%s</b>, use <b>%s</b>." % (word, ans))

    def m_word():
        v = R.choice(verbs)
        k = R.randint(0, 2)
        lab = ["the past", "now", "the future"][k]
        ans = forms(v)[k]
        return item("Which verb tells about <b>%s</b>?" % lab, ans, [x for x in forms(v) if x != ans],
                    ["Add -ed for the past: <b>%s</b>.", "Now: <b>%s</b>.", "Use will for the future: <b>%s</b>."][k] % ans)

    sets = U.sets([
        ("Past, present or future?", [(m_when, 20)]),
        ("Yesterday, today, tomorrow", [(m_fill, 20)]),
        ("Which verb tells when?", [(m_word, 20)]),
        ("Change the sentence", [(m_change, 20)]),
        ("Mixed practice", [(m_fill, 8), (m_when, 6), (m_change, 6)]),
    ])
    body = lesson(
        "<p>Verbs tell <b>when</b> something happens.</p>"
        "<ul><li><b>Past</b> (it already happened): add <b>-ed</b>. <i>Yesterday I walked.</i></li>"
        "<li><b>Present</b> (now or every day): <i>Every day I walk.</i></li>"
        "<li><b>Future</b> (it will happen): add <b>will</b>. <i>Tomorrow I will walk.</i></li></ul>",
        [("Yesterday we ____ the ball. (kick)", ["Yesterday is the past.", "Add -ed."], "kicked"),
         ("Tomorrow I ____ cookies. (bake)", ["Tomorrow is the future.", "Use will."], "will bake")],
        ["Using the present after yesterday: Yesterday I walk.", "Adding -ed after will: will walked."])
    faq = [("What does -ed mean?", "It shows the action already happened, in the past."),
           ("How do I talk about the future?", "Put will before the verb: I will play."),
           ("What words tell about the past?", "Yesterday, last night, last week.")]
    return dict(code="L.1.1e", std="Use verbs to convey a sense of past, present, and future (e.g., Yesterday I walked home; Today I walk home; Tomorrow I will walk home).",
                title="Past, Present and Future", short="Verb tenses",
                meta="Free Grade 1 verb tense worksheets: walked, walk, will walk. Past, present and future. 100 questions with answers (Common Core L.1.1e).",
                kb="walked · walk · will walk", ks="Past: add -ed. Present: now or every day. Future: will + verb.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ adjectives (L.1.1f)
ADJ_KIND = {"color": ["red", "blue", "green", "yellow", "pink", "brown", "purple"], "size": ["big", "small", "tall", "tiny", "long", "short"],
            "number": ["two", "three", "five", "ten", "six", "four"], "feel": ["soft", "hard", "wet", "sticky", "bumpy", "smooth"],
            "taste": ["sweet", "sour", "salty", "spicy"], "feeling": ["happy", "sad", "mad", "scared", "silly"]}
FIT = [("snow", "cold", ["hot", "sticky", "orange"]), ("sun", "hot", ["cold", "wet", "tiny"]), ("lemon", "sour", ["sweet", "soft", "blue"]),
       ("candy", "sweet", ["sour", "bumpy", "loud"]), ("elephant", "big", ["tiny", "pink", "wet"]), ("ant", "tiny", ["huge", "loud", "tall"]),
       ("pillow", "soft", ["hard", "sour", "sharp"]), ("rock", "hard", ["soft", "sweet", "wet"]), ("feather", "light", ["heavy", "loud", "sour"]),
       ("night", "dark", ["bright", "sunny", "sweet"]), ("giraffe", "tall", ["short", "flat", "round"]), ("pond", "wet", ["dry", "sour", "loud"]),
       ("fire", "hot", ["cold", "wet", "soft"]), ("drum", "loud", ["quiet", "sour", "soft"]), ("turtle", "slow", ["fast", "loud", "sweet"]),
       ("cheetah", "fast", ["slow", "sour", "soft"]), ("ice", "cold", ["hot", "fuzzy", "sweet"]), ("honey", "sticky", ["dry", "loud", "sharp"]),
       ("knife", "sharp", ["soft", "fuzzy", "sweet"]), ("kitten", "fuzzy", ["sharp", "sour", "wet"]), ("ball", "round", ["flat", "sour", "sharp"]),
       ("pancake", "flat", ["round", "tall", "loud"]), ("mouse", "quiet", ["loud", "huge", "tall"])]
ADJ_S = {"cat": ["fluffy", "sleepy", "orange"], "dog": ["muddy", "happy", "brown"], "hat": ["red", "funny", "big"], "cake": ["sweet", "yummy", "pink"],
         "bug": ["tiny", "green", "fast"], "box": ["heavy", "empty", "brown"], "kite": ["blue", "long", "high"], "duck": ["yellow", "wet", "little"],
         "frog": ["green", "slimy", "small"], "bus": ["yellow", "big", "noisy"], "baby": ["sleepy", "little", "happy"], "pie": ["warm", "yummy", "apple"],
         "horse": ["brown", "tall", "fast"], "flower": ["pink", "pretty", "tall"]}
VB_S = {"cat": "naps", "dog": "barks", "hat": "fell", "cake": "is here", "bug": "crawls", "box": "is here", "kite": "flies", "duck": "quacks",
        "frog": "hops", "bus": "stops", "baby": "sleeps", "pie": "is here", "horse": "runs", "flower": "grows"}


def u_adjectives(U, P):
    R = U.R

    def m_find():
        n = R.choice(sorted(ADJ_S))
        a = R.choice(ADJ_S[n])
        s_ = "The %s %s %s." % (a, n, VB_S[n])
        wr = [n] + VB_S[n].split()[:1] + ["The"]
        return item("Which word is an <b>adjective</b> (a describing word)?<br>%s" % q(s_), a, wr, "<b>%s</b> tells about the %s." % (a, n))

    def m_kind():
        k = R.choice(sorted(ADJ_KIND))
        a = R.choice(ADJ_KIND[k])
        o = [R.choice(ADJ_KIND[x]) for x in R.sample([x for x in ADJ_KIND if x != k], 3)]
        return item("Which adjective tells a <b>%s</b>?" % k, a, o, "<b>%s</b> is a %s word." % (a, k))

    def m_fit():
        n, a, wr = R.choice(FIT)
        fr = R.choice(["The %s is ____.", "Look at the ____ %s."])
        s_ = fr % n
        return item("Which adjective fits best?<br>%s" % q(s_), a, wr, "A %s is <b>%s</b>." % (n, a))

    def m_which():
        n, a, wr = R.choice(FIT)
        return item("Which word tells about a <b>%s</b>?" % n, a, wr, "A %s is %s." % (n, a))

    def m_group():
        k = R.choice(sorted(ADJ_KIND))
        a = R.choice(ADJ_KIND[k])
        o = R.sample([x for x in sorted(ADJ_KIND) if x != k], 3)
        return item("What does the word <b>%s</b> tell?" % a, k, o, "<b>%s</b> tells a %s." % (a, k))

    sets = U.sets([
        ("Find the adjective", [(m_find, 20)]),
        ("Color, size, number", [(m_kind, 14), (m_group, 6)]),
        ("Which word fits?", [(m_fit, 20)]),
        ("Describe it", [(m_which, 14), (m_group, 6)]),
        ("Mixed practice", [(m_find, 6), (m_fit, 8), (m_kind, 6)]),
    ])
    body = lesson(
        "<p>An <b>adjective</b> is a describing word. It tells about a noun.</p>"
        "<ul><li>Color: <i>a <b>red</b> hat</i></li><li>Size: <i>a <b>big</b> dog</i></li><li>Number: <i><b>three</b> cats</i></li>"
        "<li>How it feels or tastes: <i>a <b>soft</b> pillow, a <b>sour</b> lemon</i></li></ul>",
        [("The fluffy cat naps.", ["What tells about the cat?"], "fluffy"),
         ("The snow is ____. (cold / hot)", ["Snow is cold."], "cold")],
        ["Picking the noun (cat) instead of the describing word (fluffy).", "Picking an adjective that does not fit: hot snow."])
    faq = [("What is an adjective?", "A word that describes a noun, like big, red or soft."),
           ("Where do adjectives go?", "Often before the noun (a big dog) or after is (The dog is big)."),
           ("Can a number be an adjective?", "Yes. In three cats, three tells how many.")]
    return dict(code="L.1.1f", std="Use frequently occurring adjectives.", title="Adjectives", short="Adjectives",
                meta="Free Grade 1 adjective worksheets: describing words for color, size, number, feel and taste. 100 questions with answers (Common Core L.1.1f).",
                kb="An adjective describes a noun", ks="a red hat, a big dog, three cats, a soft pillow",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ conjunctions (L.1.1g)
CJ = [("I like cats ____ dogs.", "and"), ("We have milk ____ cookies.", "and"), ("Sam ____ Mia went to the park.", "and"), ("I can hop ____ skip.", "and"),
      ("We ate soup ____ bread.", "and"), ("The flag is red ____ white.", "and"), ("I see a cow ____ a pig.", "and"), ("Dad sings ____ dances.", "and"),
      ("Do you want milk ____ juice?", "or"), ("Is the cat big ____ small?", "or"), ("Do you like red ____ blue?", "or"), ("Can we walk ____ ride?", "or"),
      ("Is it hot ____ cold?", "or"), ("Do you want a pear ____ a plum?", "or"), ("Should we read ____ draw?", "or"), ("Is it a frog ____ a toad?", "or"),
      ("I want to play, ____ it is raining.", "but"), ("The dog is big, ____ it is kind.", "but"), ("I ran fast, ____ I did not win.", "but"),
      ("The cake looks good, ____ it is hot.", "but"), ("I looked for my hat, ____ I did not find it.", "but"), ("Tom is little, ____ he is strong.", "but"),
      ("The box is big, ____ it is light.", "but"), ("I like soup, ____ I do not like peas.", "but"),
      ("I was hungry, ____ I ate a snack.", "so"), ("It was cold, ____ I wore a coat.", "so"), ("The dog was dirty, ____ we gave it a bath.", "so"),
      ("I was tired, ____ I went to bed.", "so"), ("It got dark, ____ we went home.", "so"), ("The bus was late, ____ we waited.", "so"),
      ("My hands were wet, ____ I dried them.", "so"), ("The plant was dry, ____ I watered it.", "so"),
      ("I wore a coat ____ it was cold.", "because"), ("I went to bed ____ I was tired.", "because"), ("We stayed in ____ it was raining.", "because"),
      ("Mia smiled ____ she was happy.", "because"), ("I ate a snack ____ I was hungry.", "because"), ("The baby cried ____ she was sad.", "because"),
      ("We ran ____ we were late.", "because"), ("I put on a hat ____ it was sunny.", "because")]
CJ_E = {"and": "<b>and</b> joins two things that go together.", "or": "<b>or</b> gives a choice.", "but": "<b>but</b> shows something different or surprising.",
        "so": "<b>so</b> tells what happened next because of the first part.", "because": "<b>because</b> tells why."}


def cj_choices(ans):
    pool = ["and", "but", "so", "because"] if ans == "and" else ["but", "or", "so", "because"]
    return [x for x in pool if x != ans][:3] if ans in pool else pool[:3]


def u_conjunctions(U, P):
    R = U.R

    def m_fill():
        s_, a = R.choice(CJ)
        return item("Which joining word fits?<br>%s" % q(s_), a, cj_choices(a), CJ_E[a])

    def m_which():
        s_, a = R.choice(CJ)
        return item("Which sentence makes sense?", s_.replace("____", a), [s_.replace("____", x) for x in cj_choices(a)], CJ_E[a])

    def m_find():
        s_, a = R.choice(CJ)
        full = s_.replace("____", a)
        words = sorted(set(x.strip(",.?") for x in full.split() if x.strip(",.?") != a and len(x.strip(",.?")) > 2))
        if len(words) < 3:
            return None
        return item("Which word is the <b>joining word</b>?<br>%s" % q(full), a, R.sample(words, 3), "<b>%s</b> joins the two parts." % a)

    def m_why():
        s_, a = R.choice([x for x in CJ if x[1] in ("because", "so")])
        full = s_.replace("____", a)
        ans = {"because": "It tells why.", "so": "It tells what happened next."}[a]
        return item("What does <b>%s</b> do in this sentence?<br>%s" % (a, q(full)), ans,
                    [x for x in ("It tells why.", "It tells what happened next.", "It gives a choice.", "It asks a question.") if x != ans], CJ_E[a])

    sets = U.sets([
        ("And, or, but", [(m_fill, 20)]),
        ("Find the joining word", [(m_find, 20)]),
        ("So and because", [(m_why, 12), (m_fill, 8)]),
        ("Which sentence makes sense?", [(m_which, 20)]),
        ("Mixed practice", [(m_fill, 8), (m_which, 8), (m_why, 4)]),
    ])
    body = lesson(
        "<p><b>Joining words</b> (conjunctions) put words or ideas together.</p>"
        "<ul><li><b>and</b> – adds: <i>cats and dogs</i></li><li><b>or</b> – a choice: <i>milk or juice?</i></li>"
        "<li><b>but</b> – something different: <i>big, but kind</i></li><li><b>so</b> – what happens next: <i>I was cold, so I got a coat.</i></li>"
        "<li><b>because</b> – why: <i>I got a coat because I was cold.</i></li></ul>",
        [("Do you want milk ____ juice?", ["It is a choice."], "or"), ("I wore a coat ____ it was cold.", ["It tells why."], "because")],
        ["Mixing up so and because: so tells what happens next, because tells why.", "Using and when there is a choice. Use or."])
    faq = [("What is a conjunction?", "A joining word like and, but, or, so or because."),
           ("What is the difference between so and because?", "Because tells why. So tells what happened as a result."),
           ("When do I use or?", "When there is a choice: Do you want a pear or a plum?")]
    return dict(code="L.1.1g", std="Use frequently occurring conjunctions (e.g., and, but, or, so, because).", title="Conjunctions", short="Conjunctions",
                meta="Free Grade 1 conjunction worksheets: and, but, or, so and because. 100 questions with answers (Common Core L.1.1g).",
                kb="and · but · or · so · because", ks="Joining words put ideas together. Because tells why. Or gives a choice.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ prepositions (L.1.1i) with pictures
COLORS = [("red", "#e05a4f"), ("blue", "#3f7fd9"), ("green", "#3fa35b"), ("orange", "#f08c2e"), ("purple", "#8a5bd1"), ("pink", "#e86fa6")]


def pos_svg(obj, pos, col):
    # obj: box or table; ball drawn at pos
    out = ["<svg viewBox='0 0 220 140' width='220' height='140' role='img' aria-label='a ball and a %s'>" % obj]
    out.append("<line x1='10' y1='128' x2='210' y2='128' stroke='#888' stroke-width='2'/>")
    ball = {"table": {"on": (110, 50), "under": (110, 112), "next to": (190, 112), "above": (110, 22)},
            "box": {"in": (110, 98), "on": (110, 56), "next to": (185, 112), "behind": (132, 64)}}[obj][pos]
    bx, by = ball
    ballsvg = "<circle cx='%d' cy='%d' r='14' fill='%s' stroke='#333' stroke-width='2'/>" % (bx, by, col)
    if obj == "table":
        tab = ("<rect x='50' y='64' width='120' height='10' fill='#b07b4f' stroke='#333' stroke-width='2'/>"
               "<rect x='58' y='74' width='8' height='54' fill='#b07b4f' stroke='#333' stroke-width='2'/>"
               "<rect x='154' y='74' width='8' height='54' fill='#b07b4f' stroke='#333' stroke-width='2'/>")
        out += [tab, ballsvg]
    else:
        box = "<path d='M70 70 L70 128 L150 128 L150 70' fill='#d9b77a' stroke='#333' stroke-width='2'/>"
        boxf = "<rect x='70' y='70' width='80' height='58' fill='#d9b77a' stroke='#333' stroke-width='2'/>"
        if pos == "in":
            out += [box, ballsvg, "<rect x='70' y='104' width='80' height='24' fill='#d9b77a' stroke='#333' stroke-width='2'/>"]
        elif pos == "behind":
            out += [ballsvg, boxf]
        else:
            out += [boxf, ballsvg]
    out.append("</svg>")
    return "<div class='qfig'>%s</div>" % "".join(out)


PREP_S = [("The fish swims ____ the water.", "in", ["on", "over", "next to"]), ("The bird flies ____ the house.", "over", ["in", "under", "into"]),
          ("Put your shoes ____ your feet.", "on", ["over", "into", "from"]), ("The worm lives ____ the ground.", "under", ["over", "on top of", "above"]),
          ("We sat ____ the fire to get warm.", "near", ["far from", "under", "inside"]), ("The cow jumped ____ the moon.", "over", ["under", "into", "inside"]),
          ("The plane flies ____ the clouds.", "above", ["under", "inside", "below"]), ("I put the milk ____ the fridge.", "in", ["on top of", "under", "behind"]),
          ("The cat walked ____ the box and hid inside.", "into", ["out of", "on", "over"]), ("The kids ran ____ the school at the end of the day.", "out of", ["into", "on", "under"]),
          ("The picture hangs ____ the wall.", "on", ["in", "under", "into"]), ("The roots grow ____ the dirt.", "in", ["on", "above", "over"]),
          ("The moon is ____ the sky.", "in", ["under", "below", "on"]), ("Write your name ____ the top of the page.", "at", ["under", "into", "in"]),
          ("The ball rolled ____ the hill, down to the bottom.", "down", ["up", "into", "over"]), ("We climbed ____ the hill to the top.", "up", ["down", "under", "into"]),
          ("The train goes ____ the tunnel.", "through", ["over", "on", "above"]), ("I sit ____ Mia and Leo. Mia is on my left, and Leo is on my right.", "between", ["under", "over", "behind"]),
          ("The sun goes ____ the hill at night.", "behind", ["into", "on", "over"]), ("We walk ____ the bridge to cross the river.", "over", ["under", "into", "below"]),
          ("The mail is ____ the mailbox.", "in", ["on", "above", "under"]), ("Hang your coat ____ the hook.", "on", ["in", "under", "into"]),
          ("The dog sleeps ____ the bed, where it is dark.", "under", ["on top of", "above", "over"]), ("The bee flew ____ the flower to get a drink.", "to", ["from", "under", "below"]),
          ("I wear a hat ____ my head.", "on", ["in", "under", "into"]), ("The kids jumped ____ the pool and got wet.", "into", ["out of", "over", "above"]),
          ("Stars shine ____ us at night.", "above", ["below", "under", "inside"]), ("My socks are ____ the drawer.", "in", ["on", "above", "over"]),
          ("We waited ____ the door until it opened.", "at", ["into", "under", "above"]), ("The duck swam ____ the pond, from one side to the other.", "across", ["under", "into", "above"]),
          ("I ate lunch ____ recess, so I could play after.", "before", ["after", "under", "into"]), ("We went home ____ the game ended.", "after", ["before", "under", "into"])]


def u_prepositions(U, P):
    R = U.R

    def m_pic():
        obj = R.choice(["table", "box"])
        pos = R.choice({"table": ["on", "under", "next to", "above"], "box": ["in", "on", "next to", "behind"]}[obj])
        cn, col = R.choice(COLORS)
        allp = ["in", "on", "under", "next to", "above", "behind"]
        wr = R.sample([x for x in allp if x != pos], 3)
        return item("%sWhere is the %s ball? The ball is ____ the %s." % (pos_svg(obj, pos, col), cn, obj), pos, wr,
                    "The ball is <b>%s</b> the %s." % (pos, obj))

    def m_fill():
        s_, a, wr = R.choice(PREP_S)
        return item("Which word fits best?<br>%s" % q(s_), a, wr, "<b>%s</b> tells where." % a)

    def m_find():
        s_, a, wr = R.choice(PREP_S)
        full = s_.replace("____", a)
        words = sorted(set(x.strip(",.").lower() for x in full.split() if x.strip(",.").lower() not in a.split() + ["the", "and", "where", "until"] and len(x.strip(",.")) > 2))
        if len(words) < 3:
            return None
        return item("Which word tells <b>where</b>?<br>%s" % q(full), a, R.sample(words, 3), "<b>%s</b> is a position word (a preposition)." % a)

    def m_opp():
        pairs = [("in", "out"), ("on", "off"), ("up", "down"), ("over", "under"), ("above", "below"), ("into", "out of"), ("near", "far"), ("before", "after")]
        a, b = R.choice(pairs)
        if R.random() < 0.5:
            a, b = b, a
        wr = R.sample([x for p in pairs for x in p if x not in (a, b)], 3)
        return item("What is the opposite of <b>%s</b>?" % a, b, wr, "<b>%s</b> and <b>%s</b> are opposites." % (a, b))

    sets = U.sets([
        ("Where is the ball?", [(m_pic, 20)]),
        ("In, on, under", [(m_pic, 10), (m_opp, 10)]),
        ("Choose the position word", [(m_fill, 20)]),
        ("Find the position word", [(m_find, 20)]),
        ("Mixed practice", [(m_pic, 8), (m_fill, 6), (m_opp, 6)]),
    ])
    body = lesson(
        "<p><b>Position words</b> (prepositions) tell <b>where</b> something is.</p>"
        "<ul><li><b>in</b> the box, <b>on</b> the table, <b>under</b> the bed</li><li><b>next to</b> the door, <b>behind</b> the tree, <b>above</b> the house</li>"
        "<li><b>between</b> two friends, <b>over</b> the bridge, <b>into</b> the pond</li></ul>",
        [("The fish swims ____ the water.", ["The fish is inside the water."], "in"),
         ("I sit ____ Mia and Leo.", ["Mia on one side, Leo on the other."], "between")],
        ["Mixing up on and in: The milk is on the fridge.", "Mixing up over and under."])
    faq = [("What is a preposition?", "A word that tells where something is, like in, on, under or next to."),
           ("What is the difference between in and on?", "In means inside. On means on top of."),
           ("What does between mean?", "In the middle of two things.")]
    return dict(code="L.1.1i", std="Use frequently occurring prepositions (e.g., during, beyond, toward).", title="Prepositions", short="Prepositions",
                meta="Free Grade 1 preposition worksheets with pictures: in, on, under, next to, behind, over. 100 questions with answers (Common Core L.1.1i).",
                kb="in · on · under · next to", ks="Position words tell where something is.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ articles and determiners (L.1.1h)
A_N = ["dog", "cat", "hat", "ball", "book", "cake", "kite", "pig", "bus", "car", "bed", "cup", "frog", "drum", "tree", "box", "sock", "nest"]
AN_N = ["apple", "egg", "owl", "ant", "elephant", "orange", "igloo", "octopus", "umbrella", "ice cube", "inch", "otter", "eagle", "acorn", "oven"]
NEAR = [("bird", "birds"), ("shoe", "shoes"), ("flower", "flowers"), ("star", "stars"), ("boat", "boats"), ("rock", "rocks"), ("tree", "trees"),
        ("bug", "bugs"), ("cookie", "cookies"), ("crayon", "crayons"), ("horse", "horses"), ("shell", "shells")]


def u_articles(U, P):
    R = U.R

    def m_aan():
        if R.random() < 0.5:
            n, a = R.choice(A_N), "a"
        else:
            n, a = R.choice(AN_N), "an"
        fr = R.choice(["I see ____ %s.", "Here is ____ %s.", "She has ____ %s."]) % n
        return item("Which word fits?<br>%s" % q(fr), a, [["an", "a"][a == "an"], "these", "those"],
                    "<b>%s</b> starts with a %s sound, so use <b>%s</b>." % (n, "vowel" if a == "an" else "consonant", a))

    def m_this():
        n, p = R.choice(NEAR)
        k = R.randint(0, 3)
        near = k in (0, 2)
        many = k >= 2
        noun = p if many else n
        where = "here in my hand" if near else "over there"
        s_ = "Look at ____ %s %s." % (noun, where)
        ans = ["this", "that", "these", "those"][k]
        return item("Which word fits?<br>%s" % q(s_), ans, [x for x in ("this", "that", "these", "those") if x != ans],
                    "%s and %s, so use <b>%s</b>." % ("More than one" if many else "One", "near" if near else "far", ans))

    def m_right():
        if R.random() < 0.5:
            n = R.choice(AN_N)
            good, wr = "an " + n, ["a " + n, "an " + W.plural(n), "a " + W.plural(n)]
        else:
            n = R.choice(A_N)
            good, wr = "a " + n, ["an " + n, "a " + W.plural(n), "an " + W.plural(n)]
        return item("Which is correct?", good, wr, "Use <b>%s</b> before %s, and only with one thing." % (good.split()[0], n))

    def m_the():
        n = R.choice(A_N + AN_N)
        k = R.randint(0, 1)
        if k == 0:
            s_ = "I have %s %s. ____ %s is new." % ("an" if n in AN_N else "a", n, n)
            ans, wr = "The", ["A", "An", "These"]
            e = "We already know which %s, so use <b>The</b>." % n
        else:
            s_ = "Can you see ____ %s on the left or the one on the right?" % n
            ans, wr = "the", ["a", "these", "those"]
            e = "We mean one special %s, so use <b>the</b>." % n
        if n in AN_N and k == 0:
            wr = ["A", "An", "These"]
        return item("Which word fits?<br>%s" % q(s_), ans, wr, e)

    sets = U.sets([
        ("A or an?", [(m_aan, 20)]),
        ("Which is correct?", [(m_right, 20)]),
        ("This, that, these, those", [(m_this, 20)]),
        ("The", [(m_the, 14), (m_aan, 6)]),
        ("Mixed practice", [(m_this, 8), (m_right, 6), (m_the, 6)]),
    ])
    body = lesson(
        "<p>Little words come before nouns.</p>"
        "<ul><li><b>a</b> before a consonant sound: <i>a dog</i></li><li><b>an</b> before a vowel sound: <i>an apple</i></li>"
        "<li><b>the</b> for one special thing: <i>the sun</i></li>"
        "<li><b>this</b> (one, near), <b>that</b> (one, far), <b>these</b> (many, near), <b>those</b> (many, far)</li></ul>",
        [("____ egg", ["egg starts with e, a vowel."], "an egg"), ("Look at ____ stars over there.", ["Many stars, far away."], "those")],
        ["Writing a apple. Write an apple.", "Using this with more than one: this birds. Write these birds."])
    faq = [("When do I use an?", "Before a word that starts with a vowel sound: an ant, an egg, an owl."),
           ("What is the difference between this and that?", "This is near you. That is far away."),
           ("When do I use these and those?", "For more than one thing: these (near), those (far).")]
    return dict(code="L.1.1h", std="Use determiners (e.g., articles, demonstratives).", title="A, An, The, This, That", short="Articles and determiners",
                meta="Free Grade 1 worksheets on a, an, the, this, that, these and those. 100 questions with answers (Common Core L.1.1h).",
                kb="a dog, an apple, these stars", ks="Use an before a vowel sound. This and that are for one, these and those for many.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ types of sentences and end marks (L.1.1j, L.1.2b)
STATE = ["The cat is on the mat.", "I like to read.", "We have a red car.", "The sun is hot.", "My dog has a bone.", "It is time for lunch.",
         "Ben has two sisters.", "The frog is green.", "We went to the zoo.", "Mia plays the drum.", "The bus is yellow.", "I see a bird.",
         "Grandma bakes bread.", "The leaves are falling.", "Our class has a fish.", "Dad reads me a story."]
ASK = ["Where is my hat?", "Can you see the moon?", "Do you like pizza?", "What is your name?", "Is it raining?", "Who ate the cake?",
       "When is lunch?", "Can I play too?", "How old are you?", "Why is the sky blue?", "Do frogs swim?", "Is the dog hungry?",
       "Which book is yours?", "Are we there yet?", "Can birds fly?", "Where do bees live?"]
EXCL = ["Wow, that is a big cake!", "Oh no, I lost my shoe!", "Hooray, we won the game!", "Yay, it is snowing!", "Look out, a bee!",
        "Wow, the fireworks are bright!", "Oh no, the milk spilled!", "We did it!", "Ouch, that hurt!", "What a fun day!", "I love it!",
        "Help, my kite is stuck!", "Hooray, Grandpa is here!", "Wow, look at that rainbow!"]
CMD = ["Please shut the door.", "Wash your hands.", "Sit down, please.", "Put on your coat.", "Feed the cat.", "Pick up your toys.",
       "Please pass the salt.", "Brush your teeth.", "Line up at the door.", "Close your eyes.", "Take out a pencil.", "Turn off the light."]
KIND = [("telling sentence", STATE, "."), ("asking sentence", ASK, "?"), ("exclamation", EXCL, "!"), ("command", CMD, ".")]


def u_sentences(U, P):
    R = U.R

    def m_kind():
        lab, lst, mk = R.choice(KIND)
        s_ = R.choice(lst)
        e = {"telling sentence": "It tells something and ends with a period.", "asking sentence": "It asks something and ends with a question mark.",
             "exclamation": "It shows strong feeling and ends with an exclamation point.", "command": "It tells someone to do something."}[lab]
        return item("What kind of sentence is this?<br>%s" % q(s_), lab, [x[0] for x in KIND if x[0] != lab], e)

    def m_mark():
        k = R.randint(0, 2)
        s_ = R.choice([STATE, ASK, EXCL][k])
        mk = ".?!"[k]
        bare = s_[:-1]
        nm = ["period (.)", "question mark (?)", "exclamation point (!)"]
        return item("Which mark goes at the end?<br>%s" % q(bare + " ____"), nm[k], [x for x in nm if x != nm[k]] + ["comma (,)"],
                    ["It tells something, so it ends with a period.", "It asks something, so it ends with a question mark.",
                     "It shows strong feeling, so it ends with an exclamation point."][k])

    def m_right():
        k = R.randint(0, 2)
        s_ = R.choice([STATE, ASK, EXCL][k])
        good = s_
        bare = s_[:-1]
        others = [m for m in ".?!" if m != s_[-1]]
        wr = [bare + others[0], bare + others[1], s_[0].lower() + s_[1:]]
        return item_cs("Which sentence is written correctly?", good, wr, "Start with a capital letter and end with the right mark.")

    def m_find():
        lab, lst, mk = R.choice(KIND)
        good = R.choice(lst)
        wr = [R.choice(x[1]) for x in KIND if x[0] != lab]
        return item("Which one is %s <b>%s</b>?" % ("an" if lab[0] in "aeiou" else "a", lab), good, wr,
                    "<i>%s</i> is %s %s." % (good, "an" if lab[0] in "aeiou" else "a", lab))

    sets = U.sets([
        ("Telling or asking?", [(m_kind, 20)]),
        ("End marks", [(m_mark, 20)]),
        ("Find the kind of sentence", [(m_find, 20)]),
        ("Written correctly", [(m_right, 20)]),
        ("Mixed practice", [(m_kind, 7), (m_mark, 7), (m_find, 6)]),
    ])
    body = lesson(
        "<p>There are four kinds of sentences.</p>"
        "<ul><li><b>Telling</b> (statement): <i>The cat is on the mat.</i> ends with a period (.)</li>"
        "<li><b>Asking</b> (question): <i>Where is my hat?</i> ends with a question mark (?)</li>"
        "<li><b>Exclamation</b>: <i>Wow, it is snowing!</i> ends with an exclamation point (!)</li>"
        "<li><b>Command</b>: <i>Shut the door.</i> tells someone to do something.</li></ul>"
        "<p>Every sentence starts with a capital letter.</p>",
        [("Can you see the moon", ["It asks something."], "Can you see the moon?"), ("Hooray, we won", ["It shows strong feeling."], "Hooray, we won!")],
        ["Ending a question with a period.", "Forgetting the capital letter at the start."])
    faq = [("What are the four kinds of sentences?", "Telling, asking, exclamation and command."),
           ("What mark ends a question?", "A question mark (?)."),
           ("What is a command?", "A sentence that tells someone to do something, like Wash your hands.")]
    return dict(code="L.1.1j, L.1.2b", std="Produce and expand complete simple and compound declarative, interrogative, imperative, and exclamatory sentences in response to prompts. Use end punctuation for sentences.",
                title="Kinds of Sentences", short="Kinds of sentences",
                meta="Free Grade 1 worksheets on kinds of sentences and end marks: telling, asking, exclamation and command. 100 questions with answers (Common Core L.1.1j, L.1.2b).",
                kb="Telling . Asking ? Wow !", ks="A telling sentence ends with a period. A question ends with a question mark.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ capital letters and commas in dates and lists (L.1.2a, L.1.2c)
LAST = ["Lopez", "Smith", "Brown", "Kim", "Patel", "Garcia", "Jones", "Nguyen", "Hill", "Reed"]
LISTS = [["apples", "pears", "plums"], ["red", "blue", "green"], ["cats", "dogs", "fish"], ["milk", "juice", "water"], ["hats", "coats", "boots"],
         ["Mom", "Dad", "Grandma"], ["pens", "paper", "glue"], ["cows", "pigs", "hens"], ["eggs", "toast", "jam"], ["swim", "run", "jump"],
         ["bats", "balls", "gloves"], ["rice", "beans", "corn"], ["sun", "moon", "stars"], ["Mia", "Leo", "Ava"], ["ducks", "geese", "swans"],
         ["socks", "shoes", "hats"], ["grapes", "plums", "limes"], ["crayons", "markers", "paint"], ["buses", "cars", "trucks"], ["forks", "spoons", "cups"]]
LIST_FR = {"swim": "We like to %s.", "Mom": "I hugged %s.", "Mia": "I played with %s.", "red": "The flag has %s.", "sun": "We drew the %s."}


def u_capcomma(U, P):
    R = U.R

    def m_date():
        m = R.choice(MONTHS)
        d = R.randint(1, 28)
        y = R.choice([2025, 2026, 2027])
        good = "%s %d, %d" % (m, d, y)
        wr = ["%s %d, %d" % (m.lower(), d, y), "%s %d %d" % (m, d, y), "%s, %d %d" % (m, d, y)]
        return item_cs("Which date is written correctly?", good, wr, "Write the month with a capital letter and put a comma between the day and the year: <b>%s</b>." % good)

    def m_day():
        d = R.choice(DAYS)
        n = P.next()[0]
        s_ = "%s has %s on %s." % (n, R.choice(["art", "music", "swim class", "soccer"]), d)
        wr = [s_.replace(d, d.lower()), s_.replace(n, n.lower(), 1), s_.replace(d, d.lower()).replace(n, n.lower(), 1)]
        return item_cs("Which sentence uses capital letters correctly?", s_, wr, "Names of people and days of the week start with capital letters.")

    def m_name():
        n = P.next()[0]
        l = R.choice(LAST)
        good = "%s %s" % (n, l)
        wr = ["%s %s" % (n.lower(), l.lower()), "%s %s" % (n, l.lower()), "%s %s" % (n.lower(), l)]
        return item_cs("Which name is written correctly?", good, wr, "A first name and a last name both start with a capital letter.")

    def m_list():
        lst = R.choice(LISTS)
        fr = LIST_FR.get(lst[0], "I have %s.")
        if lst[0] in ("Mia", "Mom", "swim"):
            pass
        a, b, c = lst
        good = fr % ("%s, %s, and %s" % (a, b, c))
        wr = [fr % ("%s %s and %s" % (a, b, c)), fr % ("%s, %s and, %s" % (a, b, c)), fr % ("%s %s, and, %s" % (a, b, c))]
        return item_cs("Which sentence has the commas in the right places?", good, wr,
                       "Put a comma after each thing in a list, before <b>and</b>: <i>%s, %s, and %s</i>." % (a, b, c))

    def m_where():
        lst = R.choice(LISTS)
        a, b, c = lst
        fr = LIST_FR.get(a, "I have %s.")
        bare = fr % ("%s %s and %s" % (a, b, c))
        good = "after %s and after %s" % (a, b)
        wr = ["after %s and after %s" % (b, c), "after %s only" % c, "after and"]
        return item("Where do the commas go?<br>%s" % q(bare), good, wr, "Write it like this: <i>%s</i>" % (fr % ("%s, %s, and %s" % (a, b, c))))

    sets = U.sets([
        ("Capital letters for names", [(m_name, 12), (m_day, 8)]),
        ("Days and months", [(m_day, 12), (m_date, 8)]),
        ("Commas in dates", [(m_date, 20)]),
        ("Commas in a list", [(m_list, 12), (m_where, 8)]),
        ("Mixed practice", [(m_name, 6), (m_date, 6), (m_list, 4), (m_where, 4)]),
    ])
    body = lesson(
        "<p><b>Capital letters</b>: names of people (<i>Mia Lopez</i>), days (<i>Monday</i>) and months (<i>June</i>).</p>"
        "<p><b>Commas in dates</b>: put a comma between the day and the year: <i>June 5, 2026</i>.</p>"
        "<p><b>Commas in a list</b>: <i>I have apples, pears, and plums.</i></p>",
        [("june 5 2026", ["Capital J.", "Comma after 5."], "June 5, 2026"),
         ("I like red blue and green.", ["Three colors in a list."], "I like red, blue, and green.")],
        ["Forgetting the capital letter for a month or day.", "Putting the comma after the month: June, 5 2026."])
    faq = [("Where does the comma go in a date?", "Between the day and the year: May 4, 2026."),
           ("Do days of the week need capital letters?", "Yes. Monday, Tuesday and Sunday are names."),
           ("How do I write a list?", "Put a comma after each thing before the word and: cats, dogs, and fish.")]
    return dict(code="L.1.2a, L.1.2c", std="Capitalize dates and names of people. Use commas in dates and to separate single words in a series.",
                title="Capital Letters and Commas", short="Capital letters and commas",
                meta="Free Grade 1 worksheets on capital letters for names, days and months, and commas in dates and lists. 100 questions with answers (Common Core L.1.2a, L.1.2c).",
                kb="June 5, 2026 · Mia Lopez", ks="Names, days and months get capital letters. Commas go in dates and lists.",
                body=body, faq=faq, sets=sets)


UNITS = [("common-and-proper-nouns", 1, u_nouns), ("singular-and-plural-nouns", 2, u_plural), ("pronouns", 3, u_pronouns),
         ("verb-tenses", 4, u_tenses), ("adjectives", 5, u_adjectives), ("conjunctions", 6, u_conjunctions), ("prepositions", 7, u_prepositions),
         ("articles-and-determiners", 8, u_articles), ("kinds-of-sentences", 9, u_sentences), ("capital-letters-and-commas", 10, u_capcomma)]
