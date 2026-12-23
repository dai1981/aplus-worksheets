# -*- coding: utf-8 -*-
"""US ELA Grade 2 – Language units (L.2.1, L.2.2). Short sentences a 7–8 year old can read. All sentences written for this site."""
from ela_common import item, item_cs, lesson, q, u, cap, an
import ela_words as W

# ------------------------------------------------------------ collective nouns (L.2.1a)
COLL = {
    "herd": ["cows", "horses", "elephants", "buffalo", "zebras"],
    "flock": ["sheep", "birds", "pigeons", "seagulls"],
    "school": ["fish"],
    "pack": ["wolves", "dogs"],
    "swarm": ["bees", "mosquitoes", "flies"],
    "team": ["players", "swimmers"],
    "class": ["students", "second graders"],
    "crew": ["sailors", "firefighters"],
    "band": ["musicians"],
    "choir": ["singers"],
    "bunch": ["bananas", "grapes", "keys"],
    "stack": ["pancakes", "books", "plates"],
    "pod": ["whales", "dolphins"],
    "litter": ["puppies", "kittens"],
    "pride": ["lions"],
    "bouquet": ["roses", "tulips"],
    "deck": ["cards"],
    "pair": ["socks", "shoes", "mittens"],
    "fleet": ["ships", "trucks"],
    "crowd": ["people", "fans"],
    "colony": ["ants"],
    "gaggle": ["geese"],
    "troop": ["monkeys", "scouts"],
}
NEARG = {("team", "crew"), ("band", "choir"), ("pod", "school"), ("herd", "flock"), ("crowd", "class"), ("bunch", "bouquet"),
         ("stack", "deck"), ("crowd", "team"), ("swarm", "colony")}
WHERE = ["in the picture", "in the story", "in the movie"]
# a place that is right for every member of the group
PLACE_OF = {"herd": "by the river", "flock": "by the river", "school": "in the lake", "pack": "in the woods", "swarm": "near the flowers", "team": "at school",
            "class": "at the museum", "crew": "at the parade", "band": "on the stage", "choir": "on the stage", "bunch": "on the table", "stack": "on the table",
            "pod": "in the ocean", "litter": "in the basket", "pride": "in the tall grass", "bouquet": "on the table", "deck": "on the table",
            "pair": "under the bed", "fleet": "near the bay", "crowd": "at the game", "colony": "under the rock", "gaggle": "by the pond", "troop": "in the forest"}
DO_OF = {("flock", "sheep"): "rested near the barn", ("fleet", "trucks"): "rolled into town"}
DO = {"herd": "ate grass in the field", "flock": "flew over the barn", "school": "swam past the boat", "pack": "ran across the snow",
      "swarm": "buzzed around the tree", "team": "cheered after the game", "class": "lined up for lunch", "crew": "worked all night",
      "band": "played a loud song", "choir": "sang at the concert", "bunch": "sat on the table", "stack": "fell on the floor",
      "pod": "jumped out of the water", "litter": "slept in a basket", "pride": "rested in the shade", "bouquet": "smelled sweet",
      "deck": "was in the drawer", "pair": "was under the bed", "fleet": "sailed into the bay", "crowd": "clapped and shouted",
      "colony": "carried crumbs", "gaggle": "honked at us", "troop": "climbed the trees"}


def far_group(g, R, k):
    bad = {b for a, b in NEARG if a == g} | {a for a, b in NEARG if b == g}
    return R.sample(sorted(x for x in COLL if x != g and x not in bad), k)


def u_collective(U, P):
    R = U.R

    def pick():
        g = R.choice(sorted(COLL))
        return g, R.choice(COLL[g])

    def m_fill():
        g, m = pick()
        fr = R.choice(["We saw a ____ of %s %s.", "There was a ____ of %s %s.", "Look at that ____ of %s %s!"]) % (m, R.choice(WHERE + [PLACE_OF[g]] * 3))
        return item("Which word completes the sentence?<br>%s" % q(fr), g, far_group(g, R, 3),
                    "A group of %s is called a <b>%s</b>." % (m, g))

    def m_phrase():
        g, m = pick()
        return item("Which group name is correct?", "a %s of %s" % (g, m), ["a %s of %s" % (x, m) for x in far_group(g, R, 3)],
                    "We say <b>a %s of %s</b>." % (g, m))

    def m_member():
        g, m = pick()
        others = [R.choice(COLL[x]) for x in far_group(g, R, 3)]
        return item("Fill in the blank: <b>a %s of ____</b>" % g, m, others, "A <b>%s</b> is a group of %s." % (g, m))

    def m_find():
        g, m = pick()
        do = DO_OF.get((g, m), DO[g])
        words = do.split()
        s_ = "The %s of %s %s." % (g, m, do)
        wrong = [m] + [w for w in words if len(w) > 3][:2]
        if len(set(wrong)) < 3:
            return None
        return item("Which word is the <b>collective noun</b>?<br>%s" % q(s_), g, wrong,
                    "<b>%s</b> names a whole group (of %s)." % (g, m))

    def m_what():
        g, m = pick()
        opts = ["a group of %s" % m, "one of the %s" % m, "a place where %s live" % m, "a sound that %s make" % m]
        return item("In <b>a %s of %s</b>, what does the word <b>%s</b> mean?" % (g, m, g), opts[0], opts[1:],
                    "A collective noun names a group. A <b>%s</b> is a group of %s." % (g, m))

    sets = U.sets([
        ("Animal groups", [(m_fill, 12), (m_member, 8)]),
        ("Group names", [(m_phrase, 14), (m_what, 6)]),
        ("Find the collective noun", [(m_find, 20)]),
        ("Complete the sentence", [(m_fill, 12), (m_member, 8)]),
        ("Mixed practice", [(m_phrase, 6), (m_find, 6), (m_fill, 4), (m_member, 4)]),
    ])
    body = lesson(
        "<p>A <b>collective noun</b> names a group of people, animals or things as one.</p>"
        "<ul><li>a <b>herd</b> of cows</li><li>a <b>team</b> of players</li><li>a <b>bunch</b> of bananas</li><li>a <b>flock</b> of birds</li></ul>"
        "<p>Ask: <i>What is the name for the whole group?</i></p>",
        [("We saw a ____ of fish by the boat.", ["Fish swim together in a group.", "That group is called a school."], "school"),
         ("The ____ of players cheered.", ["Players are on one group that plays together.", "That group is a team."], "team")],
        ["Picking the member word (bees) instead of the group word (swarm).", "Mixing up group names: it is a pride of lions, not a herd of lions."])
    faq = [("What is a collective noun?", "A collective noun is a word for a group, like team, class, herd or flock."),
           ("What is a group of fish called?", "A group of fish is called a school."),
           ("Is a collective noun singular?", "Yes. We say <i>The team is ready.</i> The group is one thing.")]
    return dict(code="L.2.1a", std="Use collective nouns (e.g., group).", title="Collective Nouns", short="Collective nouns",
                meta="Free Grade 2 collective noun worksheets: a herd of cows, a team of players, a flock of birds. 100 questions with answers (Common Core L.2.1a).",
                kb="A collective noun names a group", ks="a herd of cows, a team of players, a bunch of bananas",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ irregular plural nouns (L.2.1b)
IRR2 = [("child", "children"), ("man", "men"), ("woman", "women"), ("foot", "feet"), ("tooth", "teeth"), ("mouse", "mice"),
        ("goose", "geese"), ("person", "people"), ("ox", "oxen")]
SAME2 = ["sheep", "deer", "fish", "moose", "trout", "bison", "salmon", "shrimp"]
F_IRR = {
    "child": ["The ____ played tag.", "Three ____ sat on the rug.", "The ____ ate lunch outside."],
    "man": ["Two ____ fixed the roof.", "The ____ carried the boxes.", "Three ____ waited for the train."],
    "woman": ["Two ____ ran in the race.", "The ____ sang a song.", "Four ____ planted the garden."],
    "foot": ["My ____ are cold.", "A duck has webbed ____.", "Wipe your ____ on the mat."],
    "tooth": ["Brush your ____ every night.", "The baby has two new ____.", "The shark has sharp ____."],
    "mouse": ["Three ____ hid in the barn.", "The cat chased the ____.", "Two ____ ate the cheese."],
    "goose": ["The ____ swam in the pond.", "Five ____ flew south.", "The ____ honked at us."],
    "person": ["Many ____ came to the fair.", "Ten ____ stood in line.", "The ____ clapped."],
    "ox": ["Two ____ pulled the cart.", "The ____ rested in the barn."],
    "sheep": ["The ____ ate the grass.", "We counted ten ____.", "The dog chased the ____."],
    "deer": ["Two ____ ran into the woods.", "We saw three ____ at dawn.", "The ____ drank from the stream."],
    "fish": ["Four ____ swam in the tank.", "We fed the ____.", "Many ____ live in the lake."],
    "moose": ["Two ____ stood by the lake.", "The ____ ate leaves."],
    "trout": ["Dad caught two ____.", "The ____ swam upstream."],
    "bison": ["Many ____ ran across the plain.", "Three ____ rested in the field."],
    "salmon": ["The ____ jumped up the river.", "We saw five ____."],
    "shrimp": ["We ate ten ____ for dinner.", "The ____ hid in the sand."],
}


def u_irregular_plurals(U, P):
    R = U.R
    allw = IRR2 + [(x, x) for x in SAME2]

    def wr(a):
        return W.wrong_plurals(a)

    def m_plural():
        a, b = R.choice(allw)
        return item("What is the plural of <b>%s</b>?" % a, b, wr(a),
                    "<b>%s</b> has a special plural: <b>%s</b>." % (a, b) if a != b else "<b>%s</b> stays the same: one %s, two %s." % (a, a, a))

    def m_fill():
        a, b = R.choice(allw)
        return item("Which word completes the sentence?<br>%s" % q(R.choice(F_IRR[a])), b, wr(a),
                    "More than one %s is <b>%s</b>." % (a, b))

    def m_single():
        a, b = R.choice(IRR2)
        others = R.sample([x for x, y in IRR2 if x != a], 3)
        return item("What is the singular (one) of <b>%s</b>?" % b, a, others, "One <b>%s</b>, many <b>%s</b>." % (a, b))

    def m_which():
        a, b = R.choice(allw)
        s0 = R.choice(F_IRR[a])
        return item("Which sentence is correct?", s0.replace("____", b), [s0.replace("____", x) for x in wr(a)],
                    "The plural of <b>%s</b> is <b>%s</b>." % (a, b))

    def m_wrong():
        a, b = R.choice(allw)
        s0 = R.choice(F_IRR[a])
        bad = R.choice(wr(a))
        return item("Which word should replace the underlined word?<br>%s" % q(s0.replace("____", u(bad))), b,
                    [x for x in wr(a) if x != bad] + [a], "<b>%s</b> is not a word. The plural of %s is <b>%s</b>." % (bad, a, b))

    sets = U.sets([
        ("Special plurals", [(m_plural, 10), (m_single, 6), (m_wrong, 4)]),
        ("Plurals that stay the same", [(m_fill, 14), (m_plural, 6)]),
        ("Complete the sentence", [(m_fill, 20)]),
        ("Which sentence is correct?", [(m_which, 20)]),
        ("Fix the mistake", [(m_wrong, 20)]),
    ])
    body = lesson(
        "<p>Most nouns add <b>-s</b> to mean more than one: <i>cat → cats</i>. Some nouns are <b>irregular</b>. They change in a special way.</p>"
        "<ul><li>child → <b>children</b></li><li>tooth → <b>teeth</b></li><li>foot → <b>feet</b></li><li>mouse → <b>mice</b></li>"
        "<li>man → <b>men</b>, woman → <b>women</b></li><li>goose → <b>geese</b>, person → <b>people</b></li></ul>"
        "<p>Some nouns stay the same: <i>one sheep, two <b>sheep</b></i>; <i>one fish, five <b>fish</b></i>; <i>one deer, three <b>deer</b></i>.</p>",
        [("Two ____ ran across the field. (mouse)", ["Mouse does not add -s.", "It changes to mice."], "mice"),
         ("We counted ten ____. (sheep)", ["Sheep stays the same."], "sheep")],
        ["Adding -s to an irregular noun: childs, foots, mouses.", "Adding -s to a word that is already plural: childrens, feets.",
         "Writing sheeps or deers. These words do not change."])
    faq = [("What is an irregular plural noun?", "It is a noun that does not add -s or -es to mean more than one, like child → children or tooth → teeth."),
           ("What is the plural of sheep?", "Sheep. One sheep, two sheep."),
           ("Is childrens a word?", "No. Children is already plural, so do not add -s.")]
    return dict(code="L.2.1b", std="Form and use frequently occurring irregular plural nouns (e.g., feet, children, teeth, mice, fish).",
                title="Irregular Plural Nouns", short="Irregular plural nouns",
                meta="Free Grade 2 irregular plural noun worksheets: children, feet, teeth, mice, sheep and fish. 100 questions with answers (Common Core L.2.1b).",
                kb="Some nouns change to mean many", ks="child → children, foot → feet, mouse → mice. Sheep and fish stay the same.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ reflexive pronouns (L.2.1c)
REFL = {"I": "myself", "you": "yourself", "he": "himself", "she": "herself", "it": "itself", "we": "ourselves", "they": "themselves"}
REFL_BAD = {"himself": ["hisself", "herself", "themselves"], "herself": ["himself", "hisself", "itself"],
            "themselves": ["theirselves", "themself", "himself"], "ourselves": ["ourself", "ourselfs", "themselves"],
            "myself": ["meself", "yourself", "himself"], "yourself": ["yourselfs", "myself", "himself"], "itself": ["itsself", "himself", "themselves"]}
REFL_DO = ["made ____ a sandwich", "taught ____ to whistle", "looked at ____ in the mirror", "poured ____ a glass of milk",
           "drew a picture of ____", "built ____ a fort", "bought ____ a snack", "dried ____ with a towel", "hurt ____ on the slide",
           "cheered for ____", "wrote ____ a note", "found ____ a seat", "tied the shoes by ____", "cleaned up the room by ____"]
IT_DO = [("The cat", "licked ____ clean"), ("The puppy", "scratched ____"), ("The robot", "turned ____ off"), ("The bird", "cleaned ____"),
         ("The door", "closed by ____"), ("The lamp", "turned ____ on")]


def u_reflexive(U, P):
    R = U.R

    def subj():
        k = R.randint(0, 5)
        if k == 0:
            n, he, _ = P.next()
            return n, "herself" if he == "she" else "himself"
        if k == 1:
            return "I", "myself"
        if k == 2:
            return "We", "ourselves"
        if k == 3:
            a, b = P.next()[0], P.next()[0]
            return "%s and %s" % (a, b), "themselves"
        if k == 4:
            return R.choice(["The twins", "My cousins", "The kids", "The players"]), "themselves"
        return "You", "yourself"

    def m_fill():
        s, r = subj()
        act = R.choice(REFL_DO)
        return item("Which word completes the sentence?<br>%s" % q("%s %s." % (s, act)), r, REFL_BAD[r],
                    "The word goes back to <b>%s</b>, so use <b>%s</b>." % (s, r))

    def m_it():
        s, act = R.choice(IT_DO)
        return item("Which word completes the sentence?<br>%s" % q("%s %s." % (s, act)), "itself", REFL_BAD["itself"],
                    "<b>%s</b> is one thing (it), so use <b>itself</b>." % s.lower().replace("the ", "the "))

    def m_which():
        s, r = subj()
        act = R.choice(REFL_DO)
        good = "%s %s." % (s, act.replace("____", r))
        return item("Which sentence is correct?", good, ["%s %s." % (s, act.replace("____", b)) for b in REFL_BAD[r]],
                    "<b>%s</b> matches <b>%s</b>." % (r, s))

    def m_find():
        s, r = subj()
        act = R.choice(REFL_DO)
        sent_ = "%s %s." % (s, act.replace("____", r))
        words = [w.strip(".") for w in act.replace("____", "").split() if len(w) > 2 and w not in ("the", "and")]
        if len(set(words)) < 3:
            return None
        return item("Which word is the <b>reflexive pronoun</b>?<br>%s" % q(sent_), r, R.sample(sorted(set(words)), 3),
                    "<b>%s</b> ends in -self or -selves and points back to %s." % (r, s))

    def m_match():
        p = R.choice(sorted(REFL))
        r = REFL[p]
        others = R.sample([x for x in REFL.values() if x != r], 3)
        return item("Which reflexive pronoun goes with <b>%s</b>?" % p, r, others, "<b>%s</b> goes with <b>%s</b>." % (p, r))

    sets = U.sets([
        ("Myself, himself, herself", [(m_fill, 14), (m_match, 6)]),
        ("Ourselves and themselves", [(m_fill, 17), (m_it, 3)]),
        ("Find the reflexive pronoun", [(m_find, 20)]),
        ("Which sentence is correct?", [(m_which, 20)]),
        ("Mixed practice", [(m_fill, 8), (m_which, 6), (m_it, 2), (m_find, 4)]),
    ])
    body = lesson(
        "<p>A <b>reflexive pronoun</b> ends in <b>-self</b> or <b>-selves</b>. It points back to the person who does the action.</p>"
        "<ul><li>I → <b>myself</b>, you → <b>yourself</b></li><li>he → <b>himself</b>, she → <b>herself</b>, it → <b>itself</b></li>"
        "<li>we → <b>ourselves</b>, they → <b>themselves</b></li></ul>"
        "<p><i>Mia made <b>herself</b> a sandwich.</i> Mia made it, and the sandwich is for Mia.</p>",
        [("Ben looked at ____ in the mirror.", ["Ben is a boy.", "Use himself."], "himself"),
         ("The kids cleaned up by ____.", ["Kids means more than one.", "Use themselves."], "themselves")],
        ["Writing hisself or theirselves. These are not words.", "Using -self when there are many people: use -selves (ourselves, themselves)."])
    faq = [("What are the reflexive pronouns?", "myself, yourself, himself, herself, itself, ourselves, yourselves and themselves."),
           ("Is hisself correct?", "No. The correct word is himself."),
           ("When do we use themselves?", "When the action goes back to more than one person: <i>The twins made themselves lunch.</i>")]
    return dict(code="L.2.1c", std="Use reflexive pronouns (e.g., myself, ourselves).", title="Reflexive Pronouns", short="Reflexive pronouns",
                meta="Free Grade 2 reflexive pronoun worksheets: myself, himself, herself, ourselves and themselves. 100 questions with answers (Common Core L.2.1c).",
                kb="Myself, herself, ourselves", ks="A reflexive pronoun points back to who did the action: Mia made herself lunch.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ irregular past tense (L.2.1d)
PAST2 = {
    "sit": "on the bench", "hide": "behind the tree", "tell": "a funny joke", "run": "to the bus stop", "eat": "a big apple",
    "go": "to the library", "see": "a rainbow", "come": "home early", "make": "a paper boat", "take": "a picture of the lake",
    "give": "the dog a bone", "find": "a shiny rock", "drink": "a cup of milk", "swim": "across the pool", "sing": "a song in class",
    "write": "a letter to Grandma", "ride": "a bike to the park", "fly": "a kite on the hill", "throw": "the ball to the dog",
    "draw": "a picture of a horse", "fall": "off the swing", "sleep": "in a tent", "keep": "the shell in a box",
    "buy": "a new pencil", "bring": "a snack to school", "catch": "the ball", "build": "a snowman", "lose": "a mitten",
    "win": "the race", "break": "the cookie in half", "wake": "up at seven", "wear": "a red hat", "stand": "in line",
    "hold": "the baby rabbit", "dig": "a hole in the sand", "grow": "two inches", "blow": "out the candles", "feel": "happy",
    "read": "a book about bugs", "get": "a letter in the mail", "begin": "a new book", "shake": "the bottle", "hear": "a loud noise",
}
PAST_OF = dict(W.IRR_VERBS)
PAST_OF.update({"read": "read", "hear": "heard"})


def wrong_past(v):
    p = PAST_OF[v]
    joined = v + ("d" if v.endswith("e") else "ed")
    out = [joined, W.third(v) if v != "read" else "reads", v if v != p else W.ing(v)]
    if p == "read":
        out = ["readed", "reads", "reading"]
    if v == "go":
        out = ["goed", "goes", "go"]
    return out


def u_irregular_past(U, P):
    R = U.R
    verbs = sorted(PAST2)

    def m_past():
        v = R.choice([x for x in verbs if x != "read"])
        p = PAST_OF[v]
        return item("What is the past tense of <b>%s</b>?" % v, p, wrong_past(v), "<b>%s</b> is irregular. Yesterday I <b>%s</b>." % (v, p))

    def m_fill():
        v = R.choice(verbs)
        p = PAST_OF[v]
        n = P.next()[0]
        t = R.choice(["Yesterday", "Last night", "Last week", "On Saturday", "This morning"])
        s_ = "%s, %s ____ %s. (%s)" % (t, n, PAST2[v], v)
        return item("Which word completes the sentence?<br>%s" % q(s_), p, wrong_past(v),
                    "<b>%s</b> tells it already happened. The past of %s is <b>%s</b>." % (t, v, p))

    def m_which():
        v = R.choice([x for x in verbs if x != "read"])
        p = PAST_OF[v]
        n = P.next()[0]
        good = "Yesterday %s %s %s." % (n, p, PAST2[v])
        return item("Which sentence is correct?", good, ["Yesterday %s %s %s." % (n, w, PAST2[v]) for w in wrong_past(v)],
                    "The past tense of <b>%s</b> is <b>%s</b>." % (v, p))

    def m_present():
        v = R.choice([x for x in verbs if x not in ("read",)])
        p = PAST_OF[v]
        others = R.sample([x for x in verbs if x != v and PAST_OF[x] != p], 3)
        return item("<b>%s</b> is the past tense of which word?" % p, v, others, "Today I %s. Yesterday I <b>%s</b>." % (v, p))

    def m_fix():
        v = R.choice([x for x in verbs if x != "read"])
        p = PAST_OF[v]
        bad = v + ("d" if v.endswith("e") else "ed")
        n = P.next()[0]
        s_ = "Last summer %s %s %s." % (n, u(bad), PAST2[v])
        return item("Which word should replace the underlined word?<br>%s" % q(s_), p, [x for x in wrong_past(v) if x != bad] + [W.ing(v)],
                    "<b>%s</b> is not a word. The past of %s is <b>%s</b>." % (bad, v, p))

    sets = U.sets([
        ("Past tense words", [(m_past, 14), (m_present, 6)]),
        ("Yesterday sentences", [(m_fill, 20)]),
        ("Which sentence is correct?", [(m_which, 20)]),
        ("Fix the mistake", [(m_fix, 20)]),
        ("Mixed practice", [(m_fill, 8), (m_past, 6), (m_present, 6)]),
    ])
    body = lesson(
        "<p>Most verbs add <b>-ed</b> to tell about the past: <i>jump → jumped</i>. <b>Irregular verbs</b> change in a special way.</p>"
        "<ul><li>sit → <b>sat</b>, run → <b>ran</b>, swim → <b>swam</b></li><li>go → <b>went</b>, see → <b>saw</b>, eat → <b>ate</b></li>"
        "<li>tell → <b>told</b>, find → <b>found</b>, hide → <b>hid</b></li><li>buy → <b>bought</b>, catch → <b>caught</b>, bring → <b>brought</b></li></ul>"
        "<p>Words like <i>yesterday</i> and <i>last night</i> tell you to use the past tense.</p>",
        [("Yesterday, Lily ____ a rainbow. (see)", ["Yesterday tells the past.", "The past of see is saw."], "saw"),
         ("Last night, Sam ____ a joke. (tell)", ["Tell is irregular.", "Not telled."], "told")],
        ["Adding -ed to an irregular verb: runned, eated, goed.", "Using the present tense after yesterday: Yesterday I see a dog."])
    faq = [("What is an irregular verb?", "A verb that does not add -ed in the past tense, like go → went or sit → sat."),
           ("What is the past tense of tell?", "Told. Yesterday Grandpa told a story."),
           ("How do I learn irregular verbs?", "Say them in pairs (sit–sat, hide–hid) and read them in sentences that start with yesterday.")]
    return dict(code="L.2.1d", std="Form and use the past tense of frequently occurring irregular verbs (e.g., sat, hid, told).",
                title="Irregular Past Tense Verbs", short="Irregular past tense",
                meta="Free Grade 2 irregular past tense verb worksheets: sat, hid, told, went, saw, ate and more. 100 questions with answers (Common Core L.2.1d).",
                kb="Some verbs change in the past", ks="sit → sat, hide → hid, tell → told, go → went. No -ed!",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ adjectives and adverbs (L.2.1e)
AA = {
    "quick": (["Leo is a ____ runner.", "We took a ____ walk."], ["Leo ran ____ to the bus.", "The rabbit hopped ____ away."]),
    "slow": (["The turtle is ____.", "It was a ____ ride up the hill."], ["The turtle moved ____.", "The old car drove ____."]),
    "quiet": (["The library is a ____ place.", "Be a ____ helper."], ["We read ____ in the library.", "The cat walked ____."]),
    "loud": (["The drum is ____.", "We heard a ____ bang."], ["The dog barked ____.", "The crowd cheered ____."]),
    "careful": (["Be ____ with the glass.", "Nina is a ____ painter."], ["Carry the eggs ____.", "Nina painted ____."]),
    "happy": (["The ____ baby smiled.", "It was a ____ day."], ["The kids played ____.", "The puppy wagged its tail ____."]),
    "soft": (["The kitten has ____ fur.", "I like my ____ pillow."], ["Mom sang ____.", "The snow fell ____."]),
    "brave": (["The ____ firefighter helped us.", "Sam was ____ at the doctor."], ["The knight fought ____.", "Sam ____ jumped in the pool."]),
    "neat": (["Ava has ____ handwriting.", "Keep your desk ____."], ["Ava wrote ____.", "Fold the shirts ____."]),
    "kind": (["She is a ____ friend.", "That was a ____ thing to do."], ["He spoke ____ to the new boy.", "The nurse smiled ____."]),
    "gentle": (["The horse is ____.", "Use a ____ touch."], ["Pet the bunny ____.", "The wind blew ____."]),
    "polite": (["Max is a ____ boy.", "Use ____ words."], ["Max asked ____ for help.", "We waited ____ in line."]),
    "proud": (["Dad was ____ of me.", "The ____ team held the cup."], ["She ____ showed her picture.", "The team marched ____."]),
    "sudden": (["We heard a ____ noise.", "There was a ____ storm."], ["The lights went out ____.", "The bus stopped ____."]),
    "bright": (["The sun is ____.", "I wore a ____ yellow coat."], ["The stars shone ____.", "The lamp glowed ____."]),
    "calm": (["The lake was ____.", "Stay ____ in a fire drill."], ["Walk ____ to the door.", "The baby slept ____."]),
    "sad": (["The ____ puppy cried.", "It was a ____ story."], ["Ella waved ____ goodbye.", "The boy looked ____ at the rain."]),
    "easy": (["The test was ____.", "That is an ____ puzzle."], ["Kim won the race ____.", "The lid came off ____."]),
}


def adv(a):
    return {"gentle": "gently", "easy": "easily", "happy": "happily", "sudden": "suddenly"}.get(a, a + "ly")


def u_adj_adv(U, P):
    R = U.R
    keys = sorted(AA)

    def m_fill():
        a = R.choice(keys)
        k = R.randint(0, 1)
        s_ = R.choice(AA[a][k])
        others = R.sample([x for x in keys if x != a], 2)
        if k == 0:
            ans, wrong = a, [adv(a)] + [adv(x) for x in others]
            e = "The blank describes a noun (a person, place or thing), so use the adjective <b>%s</b>." % a
        else:
            ans, wrong = adv(a), [a] + others
            e = "The blank tells <b>how</b> something is done, so use the adverb <b>%s</b>." % adv(a)
        return item("Which word completes the sentence?<br>%s" % q(s_), ans, wrong, e)

    def m_kind():
        a = R.choice(keys)
        k = R.randint(0, 1)
        w = a if k == 0 else adv(a)
        s_ = R.choice(AA[a][k]).replace("____", u(w))
        ans = ["adjective", "adverb"][k]
        e = "<b>%s</b> describes a noun, so it is an adjective." % w if k == 0 else "<b>%s</b> tells how, so it is an adverb." % w
        return item("Is the underlined word an adjective or an adverb?<br>%s" % q(s_), ans, [["adverb", "adjective"][k], "noun", "verb"], e)

    def m_which():
        a = R.choice(keys)
        k = R.randint(0, 1)
        s_ = R.choice(AA[a][k])
        good = s_.replace("____", a if k == 0 else adv(a))
        bad = s_.replace("____", adv(a) if k == 0 else a)
        o = R.sample([x for x in keys if x != a], 2)
        bads = [bad] + [s_.replace("____", adv(x) if k == 0 else x) for x in o]
        return item("Which sentence is correct?", good, bads,
                    "Adjectives describe nouns. Adverbs tell how an action happens (often with -ly).")

    def m_make():
        a = R.choice(keys)
        b = adv(a)
        wr = {"gently": ["gentlely", "gentley", "gentily"], "easily": ["easyly", "easly", "easiely"], "happily": ["happyly", "happly", "happiely"]}
        wrong = wr.get(b, [a + "y", a + "lly", a + "ily"])
        return item("Change the adjective <b>%s</b> into an adverb.", b, wrong, "<b>%s</b> + ly → <b>%s</b>." % (a, b)) if False else \
            item("Change the adjective <b>%s</b> into an adverb." % a, b, wrong, "<b>%s</b> → <b>%s</b>." % (a, b))

    sets = U.sets([
        ("Adjective or adverb?", [(m_kind, 20)]),
        ("Make an adverb", [(m_make, 14), (m_kind, 6)]),
        ("Choose the right word", [(m_fill, 20)]),
        ("Which sentence is correct?", [(m_which, 20)]),
        ("Mixed practice", [(m_fill, 8), (m_which, 6), (m_kind, 6)]),
    ])
    body = lesson(
        "<p>An <b>adjective</b> describes a noun: <i>a <b>quick</b> rabbit</i>, <i>The lake is <b>calm</b>.</i></p>"
        "<p>An <b>adverb</b> tells <b>how</b> something is done. Many adverbs end in <b>-ly</b>: <i>The rabbit hopped <b>quickly</b>.</i></p>"
        "<p>Ask: Does the word tell about a <b>thing</b> (adjective) or about an <b>action</b> (adverb)?</p>",
        [("The dog barked ____. (loud / loudly)", ["Barked is an action.", "How did it bark?"], "loudly"),
         ("Nina is a ____ painter. (careful / carefully)", ["Painter is a noun.", "Use the adjective."], "careful")],
        ["Using an adjective after an action word: He ran quick.", "Spelling: happy → happily (change y to i), gentle → gently."])
    faq = [("What is the difference between an adjective and an adverb?", "An adjective describes a noun. An adverb describes a verb, telling how, when or where."),
           ("Do all adverbs end in -ly?", "No, but many do. Quickly, softly and happily are adverbs."),
           ("How do I make happy into an adverb?", "Change the y to i and add -ly: happily.")]
    return dict(code="L.2.1e", std="Use adjectives and adverbs, and choose between them depending on what is to be modified.",
                title="Adjectives and Adverbs", short="Adjectives and adverbs",
                meta="Free Grade 2 adjectives and adverbs worksheets: quick or quickly? Choose the right word. 100 questions with answers (Common Core L.2.1e).",
                kb="Quick rabbit, hopped quickly", ks="Adjectives describe nouns. Adverbs tell how an action is done.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ compound sentences (L.2.1f)
PAIRS = [
    ("It was raining", "we stayed inside", "so"), ("The soup was hot", "I blew on it", "so"), ("Ben was hungry", "he ate an apple", "so"),
    ("The room was dark", "Mom turned on the lamp", "so"), ("Our cat was sleepy", "she curled up on the bed", "so"),
    ("The road was icy", "Dad drove slowly", "so"), ("I lost my pencil", "Ana gave me hers", "so"), ("The bus was late", "we waited at the corner", "so"),
    ("The plant was dry", "Zoe watered it", "so"), ("It was cold outside", "we wore our coats", "so"), ("The baby was tired", "she took a nap", "so"),
    ("The game ended", "we went home", "so"), ("The box was heavy", "two kids carried it", "so"),
    ("I like apples", "my sister likes pears", "but"), ("The sun was out", "the air was cold", "but"), ("Max ran fast", "he did not win", "but"),
    ("We looked for the ball", "we did not find it", "but"), ("The puppy is small", "it barks loudly", "but"), ("I wanted to swim", "the pool was closed", "but"),
    ("The cake looked good", "it tasted salty", "but"), ("Lily can read", "she cannot spell every word", "but"), ("The test was long", "it was easy", "but"),
    ("Tom likes soccer", "Ella likes swimming", "but"), ("The shop was open", "it had no milk", "but"),
    ("We can play tag", "we can read a book", "or"), ("You can have juice", "you can have water", "or"), ("We can walk", "we can ride our bikes", "or"),
    ("Do you want to paint", "do you want to draw", "or"), ("We can eat now", "we can eat after the game", "or"), ("You can sit here", "you can sit by the window", "or"),
    ("I can wear the red hat", "I can wear the blue one", "or"), ("We can go to the park", "we can stay home", "or"),
]


def u_compound(U, P):
    R = U.R

    def full(p):
        a, b, c = p
        end = "?" if a.startswith("Do you") else "."
        return "%s, %s %s%s" % (a, c, b, end)

    def m_join():
        p = R.choice(PAIRS)
        a, b, c = p
        s_ = "%s, ____ %s%s" % (a, b, "?" if a.startswith("Do you") else ".")
        e = {"so": "The second part happens <b>because of</b> the first part, so use <b>so</b>.",
             "but": "The two parts are <b>different</b> or surprising, so use <b>but</b>.",
             "or": "The sentence gives a <b>choice</b>, so use <b>or</b>."}[c]
        return item("Which word best joins the two parts?<br>%s" % q(s_), c, [x for x in ("so", "but", "or", "because") if x != c], e)

    def m_which():
        p = R.choice(PAIRS)
        a, b, c = p
        if a.startswith("Do you"):
            return None
        good = full(p)
        o = R.choice([x for x in PAIRS if x != p and not x[0].startswith("Do you")])
        wrong = ["%s." % a, "%s." % cap(b), "Because %s." % a[0].lower() + a[1:]]
        wrong[2] = "Because %s." % (a[0].lower() + a[1:]) if a.split()[0] not in ("I", "Ben", "Max", "Tom", "Lily", "Zoe", "Mom") else "Because %s." % a
        return item("Which is a <b>compound sentence</b>?", good, wrong,
                    "A compound sentence joins two complete sentences with a comma and <b>and, but, or, so</b>.")

    def m_comma():
        p = R.choice(PAIRS)
        a, b, c = p
        end = "?" if a.startswith("Do you") else "."
        good = full(p)
        w1 = "%s %s, %s%s" % (a, c, b, end)
        w2 = "%s %s %s%s" % (a, c, b, end)
        aw = a.split()
        w3 = "%s, %s %s %s%s" % (aw[0], " ".join(aw[1:]), c, b, end)
        return item_cs("Where does the comma go?", good, [w1, w2, w3],
                       "Put the comma <b>before</b> the joining word: <i>%s</i>" % good)

    def m_split():
        p = R.choice(PAIRS)
        a, b, c = p
        if a.startswith("Do you"):
            return None
        o = R.sample([x for x in PAIRS if x != p and not x[0].startswith("Do you")], 3)
        good = "%s. %s." % (a, cap(b))
        return item("Which two sentences were joined to make this sentence?<br>%s" % q(full(p)), good,
                    ["%s. %s." % (a, cap(x[1])) for x in o[:2]] + ["%s. %s." % (o[2][0], cap(b))],
                    "Take away the comma and <b>%s</b>. Two sentences are left: <i>%s</i>" % (c, good))

    def m_make():
        p = R.choice(PAIRS)
        a, b, c = p
        if a.startswith("Do you"):
            return None
        good = full(p)
        others = [x for x in ("so", "but", "or") if x != c]
        wrong = ["%s, %s %s." % (a, x, b) for x in others] + ["%s %s." % (a, b)]
        return item("Join the sentences: %s" % q("%s. %s." % (a, cap(b))), good, wrong,
                    "Use a comma and the word that fits the meaning: <b>%s</b>." % c)

    sets = U.sets([
        ("And, but, or, so", [(m_join, 20)]),
        ("Find the compound sentence", [(m_which, 20)]),
        ("Where does the comma go?", [(m_comma, 20)]),
        ("Join two sentences", [(m_make, 20)]),
        ("Mixed practice", [(m_split, 10), (m_join, 5), (m_comma, 5)]),
    ])
    body = lesson(
        "<p>A <b>simple sentence</b> has one idea: <i>It was raining.</i></p>"
        "<p>A <b>compound sentence</b> joins two simple sentences with a comma and a joining word.</p>"
        "<ul><li><b>so</b> – the second part happens because of the first.</li><li><b>but</b> – the parts are different.</li>"
        "<li><b>or</b> – there is a choice.</li><li><b>and</b> – it adds more.</li></ul>"
        "<p><i>It was raining, <b>so</b> we stayed inside.</i></p>",
        [("The sun was out. The air was cold.", ["These ideas are different.", "Use a comma and but."], "The sun was out, but the air was cold."),
         ("We can walk. We can ride our bikes.", ["It is a choice.", "Use a comma and or."], "We can walk, or we can ride our bikes.")],
        ["Leaving out the comma before and, but, or, so.", "Putting the comma after the joining word: so, we stayed.",
         "Using so when the ideas are different. Use but."])
    faq = [("What is a compound sentence?", "Two complete sentences joined by a comma and a word like and, but, or or so."),
           ("Where does the comma go?", "Before the joining word: <i>I like apples, but my sister likes pears.</i>"),
           ("Is “We ran and jumped” a compound sentence?", "No. It has one subject (we) doing two things. It is a simple sentence.")]
    return dict(code="L.2.1f", std="Produce, expand, and rearrange complete simple and compound sentences.",
                title="Compound Sentences", short="Compound sentences",
                meta="Free Grade 2 compound sentence worksheets: join two sentences with a comma and and, but, or, so. 100 questions with answers (Common Core L.2.1f).",
                kb="Join sentences with a comma and so", ks="It was raining, so we stayed inside. Put the comma before the joining word.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ capitalization (L.2.2a)
HOLI = ["Thanksgiving", "Halloween", "Earth Day", "Labor Day", "Memorial Day", "Valentine’s Day", "Mother’s Day", "Father’s Day",
        "New Year’s Day", "Presidents’ Day", "Independence Day", "Arbor Day"]
TOWNS = ["Texas", "Ohio", "Florida", "Chicago", "Boston", "Denver", "Mexico", "Canada", "Japan", "Alaska", "Maine", "Seattle"]
LANDMARK = ["Lake Erie", "the Rocky Mountains", "the Pacific Ocean", "the Grand Canyon", "the Mississippi River", "Yellowstone Park",
            "the Golden Gate Bridge"]
STREETS = ["Main Street", "Oak Street", "Pine Hill School", "Maple Street", "Lincoln School"]
PLACE = ["Texas", "Ohio", "Florida", "Chicago", "Boston", "Denver", "Mexico", "Canada", "Japan", "Alaska", "Maine", "Seattle",
         "Lake Erie", "the Rocky Mountains", "the Pacific Ocean", "the Grand Canyon", "the Mississippi River", "Main Street", "Oak Street",
         "Yellowstone Park", "Pine Hill School", "the Golden Gate Bridge"]
PROD = ["Sunny Crunch cereal", "Zip Zoom sneakers", "Happy Paws dog food", "Blue Sky juice", "Star Glow crayons", "Rocket Racer bikes",
        "Fluffy Cloud pillows", "Berry Burst yogurt"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
COMMON = ["park", "river", "store", "school", "lake", "city", "mountain", "ocean", "street", "holiday", "cereal", "juice", "town", "beach"]


def lowerp(s):
    return " ".join((w if w == "the" else w.lower()) for w in s.split())


def u_capitalization(U, P):
    R = U.R
    T_H = ["We have a party on %s.", "My family eats turkey on %s.", "We plant trees on %s.", "On %s we visit Grandma.", "Our school is closed on %s."]
    T_P = ["We went to %s last summer.", "My aunt lives in %s.", "Grandpa grew up in %s.", "Our trip to %s was fun."]
    T_R = ["Mom bought %s at the store.", "My brother wants %s.", "We saw an ad for %s.", "Grandma likes %s."]
    T_L = ["We took pictures of %s.", "Our trip to %s was fun.", "We drove to %s last summer.", "My class learned about %s."]
    T_S = {"Street": ["Our house is on %s.", "The parade went down %s."], "School": ["My sister goes to %s.", "We walked to %s."]}

    def pick():
        k = R.randint(0, 2)
        if k == 0:
            h = R.choice([x for x in HOLI if x not in ("Thanksgiving", "Halloween")] if R.random() < 0.3 else HOLI)
            t = R.choice(T_H)
            if "turkey" in t and h != "Thanksgiving":
                return None
            if "plant trees" in t and h not in ("Arbor Day", "Earth Day"):
                return None
            return t, h, "holiday"
        if k == 1:
            j = R.randint(0, 2)
            if j == 0:
                return R.choice(T_P), R.choice(TOWNS), "place"
            if j == 1:
                return R.choice(T_L), R.choice(LANDMARK), "place"
            w = R.choice(STREETS)
            return R.choice(T_S[w.split()[-1]]), w, "place"
        return R.choice(T_R), R.choice(PROD), "product"

    def m_right():
        x = pick()
        if not x:
            return None
        t, w, kind = x
        good = t % w
        lw = lowerp(w)
        wrong = [t % lw]
        ws = w.split()
        if len(ws) > 1:
            mix = ws[:]
            i = [j for j, y in enumerate(ws) if y != "the"][-1]
            mix[i] = mix[i].lower()
            wrong.append(t % " ".join(mix))
        else:
            wrong.append(t % w.upper() if len(w) < 6 else (t % w)[0].lower() + (t % w)[1:])
        words = good.split()
        k = R.choice([i for i, y in enumerate(words) if i > 0 and y.islower() and len(y) > 3 and y not in lw.split()] or [0])
        if k:
            words[k] = cap(words[k])
            wrong.append(" ".join(words))
        wrong.append(good[0].lower() + good[1:])
        wrong = list(dict.fromkeys(x for x in wrong if x != good))[:3]
        if len(wrong) < 3:
            return None
        why = {"holiday": "Holidays", "place": "Names of places", "product": "Names of products"}[kind]
        return item_cs("Which sentence uses capital letters correctly?", good, wrong,
                       "%s begin with capital letters: <b>%s</b>. The first word of a sentence does too." % (why, w))

    def m_word():
        k = R.randint(0, 3)
        if k == 0:
            w = R.choice([x for x in PLACE if " " not in x])
            s_ = R.choice(["we visited %s in the %s." % (w.lower(), R.choice(["fall", "spring", "summer"])),
                           "my cousin lives in %s near a big %s." % (w.lower(), R.choice(["lake", "park", "farm"]))])
        elif k == 1:
            w = R.choice(DAYS)
            s_ = "our class went to the %s on %s." % (R.choice(["zoo", "farm", "museum", "pond"]), w.lower())
        elif k == 2:
            w = R.choice(MONTHS)
            s_ = "my birthday is in %s, and we will have %s." % (w.lower(), R.choice(["cake", "tacos", "pizza", "pie"]))
        else:
            w = R.choice(["Thanksgiving", "Halloween"])
            s_ = "we wear %s on %s." % (R.choice(["costumes", "masks"]), w.lower()) if w == "Halloween" else "we eat %s on thanksgiving." % R.choice(["pie", "turkey", "corn"])
        s_ = cap(s_)
        cands = [x.strip(".,") for x in s_.split()[1:] if x.strip(".,") != w.lower() and len(x.strip(".,")) > 2]
        if len(set(cands)) < 3:
            return None
        wrong = R.sample(sorted(set(cands)), 3)
        return item("Which word in the sentence needs a capital letter?<br>%s" % q(s_), w.lower(), wrong,
                    "<b>%s</b> is the name of a %s, so it needs a capital letter." % (w, ["place", "day", "month", "holiday"][k]))

    def m_proper():
        k = R.randint(0, 2)
        if k == 0:
            w = R.choice(PLACE)
        elif k == 1:
            w = R.choice(HOLI)
        else:
            w = R.choice(PROD).rsplit(" ", 1)[0]
        wrong = R.sample(COMMON, 3)
        return item("Which one is a special name that needs capital letters?", w, wrong,
                    "<b>%s</b> names one special place, holiday or product, so it has capitals. Words like park or juice do not." % w)

    def m_fix():
        x = pick()
        if not x:
            return None
        t, w, kind = x
        bad = t % lowerp(w)
        ws = [y for y in w.split() if y != "the"]
        good = w
        wrong = [lowerp(w)]
        if len(ws) > 1:
            wrong += [" ".join(y if y == "the" else (cap(y) if i == 0 else y.lower()) for i, y in enumerate(w.split())), w.upper()]
        else:
            wrong += [w.upper(), w[:2].upper() + w[2:]]
        wrong = list(dict.fromkeys(z for z in wrong if z != good))[:3]
        if len(wrong) < 3:
            return None
        return item_cs("How should the name be written?<br>%s" % q(bad), good, wrong,
                       "Each important word in a name starts with a capital: <b>%s</b>." % w)

    sets = U.sets([
        ("Holidays, days and months", [(m_word, 20)]),
        ("Places", [(m_right, 12), (m_proper, 8)]),
        ("Write the name correctly", [(m_fix, 20)]),
        ("Which sentence is correct?", [(m_right, 20)]),
        ("Mixed practice", [(m_word, 6), (m_fix, 6), (m_right, 4), (m_proper, 4)]),
    ])
    body = lesson(
        "<p>Use a <b>capital letter</b> for special names:</p>"
        "<ul><li><b>Holidays</b>: Thanksgiving, Earth Day, Valentine’s Day</li><li><b>Days and months</b>: Monday, July</li>"
        "<li><b>Places</b>: Ohio, Chicago, Lake Erie, the Grand Canyon, Main Street</li><li><b>Product names</b>: Blue Sky juice</li></ul>"
        "<p>Common words like <i>lake</i>, <i>street</i> or <i>juice</i> do not need capitals unless they start a sentence or are part of a name.</p>",
        [("we went to lake erie.", ["The first word needs a capital.", "Lake Erie is a name."], "We went to Lake Erie."),
         ("my cousin lives in ohio.", ["Ohio is a state."], "My cousin lives in Ohio.")],
        ["Forgetting the second word in a name: Lake erie.", "Capitalizing common words: We went to the Park.", "Forgetting the first word of the sentence."])
    faq = [("Do holidays need capital letters?", "Yes. Halloween, Thanksgiving and Earth Day are names, so they start with capitals."),
           ("Do seasons need capital letters?", "No. Spring, summer, fall and winter are not names."),
           ("Why is Grand Canyon capitalized?", "It is the name of one special place. Each important word gets a capital.")]
    return dict(code="L.2.2a", std="Capitalize holidays, product names, and geographic names.", title="Capitalization", short="Capitalization",
                meta="Free Grade 2 capitalization worksheets: capital letters for holidays, product names and places. 100 questions with answers (Common Core L.2.2a).",
                kb="Special names get capital letters", ks="Holidays, places and product names: Thanksgiving, Lake Erie, Blue Sky juice.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ commas in greetings and closings (L.2.2b)
TO = ["Grandma", "Grandpa", "Aunt Rosa", "Uncle Ben", "Mr. Lee", "Ms. Park", "Coach Diaz", "Dr. Patel", "Mom", "Dad", "Nana", "Mrs. Gray",
      "Officer Reed", "Cousin Jay", "Mr. Brown", "Ms. Ortiz", "Coach Kim", "Aunt Lily", "Uncle Omar", "Mr. Chen",
      "Ms. Rivera", "Mrs. Hill", "Principal Hall", "Grandpa Joe", "Aunt Jo", "Mr. Green"]
CLOSE = ["Love", "Your friend", "Sincerely", "Your pal", "Best wishes", "Yours truly", "With love", "Thank you", "Your student",
         "Your grandson", "Your granddaughter", "Hugs", "Your buddy", "Your son",
         "Your daughter", "See you soon", "Your cousin", "Take care"]
BODY = ["Thank you for the book. I read it every night.", "I hope you can come to my game on Saturday.", "Our class went to the farm. I fed a goat!",
        "I lost my first tooth. It was on the bottom.", "We are planting a garden at school.", "I love the scarf you made for me.",
        "Can you visit us this summer?", "My puppy learned to sit. He is very smart."]


def letter_for(t):
    """closings and messages that make sense for the person the letter goes to"""
    book, game, farm, tooth, garden, scarf, visit, puppy = BODY
    if t.startswith(("Grand", "Nana")):
        return ["Love", "With love", "Hugs", "Your grandson", "Your granddaughter", "See you soon"], BODY
    if t in ("Mom", "Dad"):
        return ["Love", "With love", "Hugs", "Your son", "Your daughter"], [book, game, farm, garden, scarf]
    if t.startswith(("Aunt", "Uncle")):
        return ["Love", "With love", "Hugs", "See you soon", "Take care"], BODY
    if t.startswith("Cousin"):
        return ["Your cousin", "Your pal", "Your buddy", "See you soon"], [book, game, farm, tooth, garden, visit, puppy]
    if t.startswith("Coach"):
        return ["Sincerely", "Yours truly", "Best wishes", "Thank you"], [book, farm, tooth, puppy]
    if t.startswith(("Dr.", "Officer")):
        return ["Sincerely", "Yours truly", "Best wishes", "Thank you"], [book, farm, garden, puppy]
    return ["Sincerely", "Your student", "Best wishes", "Yours truly", "Thank you"], [book, game, tooth, puppy]


def u_letters(U, P):
    R = U.R

    def greet_wrong(t):
        return ["Dear %s" % t, "dear %s," % t, "Dear, %s" % t]

    def close_wrong(c):
        ws = c.split()
        w = ["%s" % c, "%s." % c, c[0].lower() + c[1:] + ","]
        if len(ws) > 1:
            w[1] = " ".join([ws[0]] + [cap(x) for x in ws[1:]]) + ","
        return w

    def m_greet():
        t = R.choice(TO)
        return item_cs("Which greeting is written correctly?", "Dear %s," % t, greet_wrong(t),
                       "A greeting starts with a capital letter and ends with a <b>comma</b>: <b>Dear %s,</b>" % t)

    def m_close():
        c = R.choice(CLOSE)
        return item_cs("Which closing is written correctly?", c + ",", close_wrong(c),
                       "A closing starts with a capital letter, only the first word is capitalized, and it ends with a <b>comma</b>: <b>%s,</b>" % c)

    def m_part():
        k = R.randint(0, 3)
        n = P.next()[0]
        t = R.choice(TO)
        c = R.choice(CLOSE)
        b = R.choice(BODY)
        part = [("Dear %s," % t, "greeting"), ("%s," % c, "closing"), (b, "body"), (n, "signature")][k]
        return item("Which part of a letter is this?<br>%s" % q(part[0]), part[1],
                    [x for x in ("greeting", "closing", "body", "signature") if x != part[1]],
                    {"greeting": "The greeting says hello to the person you write to.", "closing": "The closing comes before your name at the end.",
                     "body": "The body is the message in the middle.", "signature": "The signature is your name at the very end."}[part[1]])

    def m_letter():
        t = R.choice(TO)
        cl, bodies = letter_for(t)
        c = R.choice(cl)
        b = R.choice(bodies)
        n, he, _ = P.next()
        if c == "Thank you" and not b.startswith("Thank you"):
            return None
        if c in ("Your grandson", "Your son") and he != "he" or c in ("Your granddaughter", "Your daughter") and he != "she":
            return None
        k = R.randint(0, 1)
        if k == 0:
            txt = "<span class='pas'>____<br>%s<br>%s,<br>%s</span>" % (b, c, n)
            return item_cs("Which greeting belongs at the top of this letter?<br>%s" % txt, "Dear %s," % t, greet_wrong(t),
                           "Write <b>Dear</b>, the name and a comma.")
        txt = "<span class='pas'>Dear %s,<br>%s<br>____<br>%s</span>" % (t, b, n)
        return item_cs("Which closing belongs in the blank?<br>%s" % txt, c + ",", close_wrong(c), "The closing ends with a comma.")

    def m_where():
        c = R.choice(CLOSE + ["Dear %s" % x for x in TO])
        ws = c.split()
        good = c + ","
        if len(ws) == 1:
            return None
        wrong = [ws[0] + ", " + " ".join(ws[1:]), ",".join(ws), c + "."]
        return item_cs("Where does the comma go?", good, wrong, "The comma goes at the <b>end</b>: <b>%s</b>" % good)

    sets = U.sets([
        ("Greetings", [(m_greet, 12), (m_where, 8)]),
        ("Closings", [(m_close, 10), (m_where, 6), (m_part, 4)]),
        ("Parts of a letter", [(m_part, 16), (m_close, 4)]),
        ("Finish the letter", [(m_letter, 20)]),
        ("Mixed practice", [(m_greet, 6), (m_close, 6), (m_letter, 4), (m_part, 4)]),
    ])
    body = lesson(
        "<p>A friendly letter has a <b>greeting</b>, a <b>body</b>, a <b>closing</b> and a <b>signature</b>.</p>"
        "<ul><li>Greeting: <b>Dear Grandma,</b> (comma at the end)</li><li>Closing: <b>Love,</b> or <b>Your friend,</b> (comma at the end)</li></ul>"
        "<p>Only the <b>first word</b> of a closing gets a capital letter: <i>Your friend,</i> not <i>Your Friend,</i>.</p>",
        [("dear uncle ben", ["Capital D, capital U, capital B.", "Comma at the end."], "Dear Uncle Ben,"),
         ("Your Friend", ["Only the first word is capitalized.", "Add a comma."], "Your friend,")],
        ["Forgetting the comma after the greeting or closing.", "Putting the comma after Dear: Dear, Grandma.", "Capitalizing every word in a closing."])
    faq = [("Where do commas go in a letter?", "After the greeting (Dear Mom,) and after the closing (Love,)."),
           ("What are the parts of a friendly letter?", "Greeting, body, closing and signature. Some letters also have a date."),
           ("Is it Your Friend or Your friend?", "Your friend. Only the first word of a closing is capitalized.")]
    return dict(code="L.2.2b", std="Use commas in greetings and closings of letters.", title="Commas in Letters", short="Commas in letters",
                meta="Free Grade 2 worksheets on commas in letters: greetings, closings and the parts of a friendly letter. 100 questions with answers (Common Core L.2.2b).",
                kb="Dear Grandma, … Love,", ks="Put a comma after the greeting and after the closing.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ contractions and possessives (L.2.2c)
CONTR = [("do not", "don’t"), ("can not", "can’t"), ("is not", "isn’t"), ("it is", "it’s"), ("I am", "I’m"), ("you are", "you’re"),
         ("we are", "we’re"), ("they are", "they’re"), ("he is", "he’s"), ("she is", "she’s"), ("I will", "I’ll"), ("we will", "we’ll"),
         ("did not", "didn’t"), ("was not", "wasn’t"), ("are not", "aren’t"), ("have not", "haven’t"), ("let us", "let’s"),
         ("that is", "that’s"), ("I have", "I’ve"), ("you will", "you’ll"), ("could not", "couldn’t"), ("does not", "doesn’t"),
         ("has not", "hasn’t"), ("were not", "weren’t"), ("there is", "there’s"), ("what is", "what’s"), ("she will", "she’ll"), ("they will", "they’ll")]
CFR = {"don’t": "I ____ like spiders.", "can’t": "I ____ reach the top shelf.", "isn’t": "The milk ____ cold.", "it’s": "Look, ____ snowing!",
       "I’m": "____ seven years old.", "you’re": "____ my best friend.", "we’re": "____ going to the zoo.", "they’re": "____ playing tag.",
       "he’s": "____ in the kitchen.", "she’s": "____ my sister.", "I’ll": "____ help you clean up.", "we’ll": "____ be home soon.",
       "didn’t": "Sam ____ eat his peas.", "wasn’t": "The door ____ locked.", "aren’t": "The cookies ____ ready yet.",
       "haven’t": "I ____ seen that movie.", "let’s": "____ play outside!", "that’s": "____ my red bike.", "I’ve": "____ got a new kite.",
       "you’ll": "____ like this book.", "couldn’t": "We ____ find the ball.", "doesn’t": "My cat ____ like baths.",
       "hasn’t": "The bus ____ come yet.", "weren’t": "The kids ____ sleepy.", "there’s": "____ a frog in the pond!",
       "what’s": "____ your name?", "she’ll": "____ bring a snack.", "they’ll": "____ be here at noon."}
THINGS = ["ball", "bike", "hat", "lunch box", "kite", "book", "coat", "drawing", "backpack", "skateboard", "fish tank", "toy truck"]
ANIM = ["dog", "cat", "bird", "baby", "teacher", "rabbit", "horse", "frog"]
ANIM_T = {"dog": ["bone", "bowl", "leash"], "cat": ["bed", "toy mouse", "whiskers"], "bird": ["nest", "cage", "feathers"],
          "baby": ["bottle", "blanket", "rattle"], "teacher": ["desk", "pen", "glasses"], "rabbit": ["carrot", "hutch", "ears"],
          "horse": ["saddle", "barn", "tail"], "frog": ["pond", "lily pad", "legs"]}


def u_apostrophes(U, P):
    R = U.R

    def cwrong(full, c):
        a = c.replace("’", "")
        i = c.index("’")
        b = c[:i - 1] + "’" + c[i - 1] + c[i + 1:] if i > 1 else c[:i + 1] + "’" + c[i + 1:]
        o = R.choice([y for x, y in CONTR if y != c])
        return [a, b if b != c else full.replace(" ", "’"), o]

    def m_make():
        full, c = R.choice(CONTR)
        return item("What is the contraction for <b>%s</b>?" % full, c, cwrong(full, c),
                    "<b>%s</b> → <b>%s</b>. The apostrophe takes the place of the missing letter%s." % (full, c, "s" if len(full) - len(c) > 1 else ""))

    def m_expand():
        full, c = R.choice(CONTR)
        others = R.sample([x for x, y in CONTR if x != full], 3)
        return item("Which two words make the contraction <b>%s</b>?" % c, full, others, "<b>%s</b> is short for <b>%s</b>." % (c, full))

    def m_fill():
        full, c = R.choice(CONTR)
        s_ = CFR[c]
        w = cwrong(full, c)
        if s_.startswith("____"):
            w = [cap(x) for x in w]
            c2 = cap(c)
        else:
            c2 = c
        return item("Which contraction completes the sentence? (%s)<br>%s" % (full, q(s_)), c2, w,
                    "<b>%s</b> means %s." % (c2, full))

    def owner():
        if R.random() < 0.5:
            n = P.next()[0]
            return n, R.choice(THINGS)
        a = R.choice(ANIM)
        return "the " + a, R.choice(ANIM_T[a])

    def m_poss():
        o, t = owner()
        good = "%s’s %s" % (o, t)
        wrong = ["%ss %s" % (o, t), "%s %s" % (o, t), "%ss’ %s" % (o, t)]
        return item("Which shows that the %s belongs to %s?" % (t, o), good, wrong,
                    "Add an apostrophe and s to show who owns something: <b>%s</b>." % good)

    def m_sent():
        o, t = owner()
        k = R.randint(0, 1)
        if k == 0:
            s_ = "%s ____ is on the table." % cap(o)
            good = "%s’s %s" % (o, t)
        else:
            s_ = "I found ____ under the bed."
            good = "%s’s %s" % (o, t)
        if o.startswith("the "):
            s_ = s_.replace(cap(o) + " ____", "The ____")
            good = good.replace("the ", "", 1)
            wrong = [good.replace("’s", "s"), good.replace("’s", "s’"), good.replace("’s", "")]
        else:
            wrong = [good.replace("’s", "s"), good.replace("’s", "s’"), good.replace("’s", "")]
        if k == 0 and not o.startswith("the "):
            s_ = "____ is on the table."
            good, wrong = cap(good), [cap(x) for x in wrong]
        return item("Which words complete the sentence?<br>%s" % q(s_), good, wrong,
                    "<b>%s</b> shows that the %s belongs to %s." % (good, t, o))

    def m_kind():
        k = R.randint(0, 1)
        if k == 0:
            full, c = R.choice(CONTR)
            w = c
            ans = "a contraction (two words made into one)"
        else:
            o, t = owner()
            w = "%s’s" % o.replace("the ", "")
            ans = "a possessive (shows who owns something)"
        return item("What does the apostrophe in <b>%s</b> show?" % w, ans,
                    ["a contraction (two words made into one)" if k else "a possessive (shows who owns something)",
                     "a plural (more than one)", "the end of a sentence"],
                    "In <b>%s</b>, the apostrophe makes %s." % (w, ans.split(" (")[0]))

    sets = U.sets([
        ("Make a contraction", [(m_make, 14), (m_expand, 6)]),
        ("Contractions in sentences", [(m_fill, 16), (m_expand, 4)]),
        ("Show who owns it", [(m_poss, 20)]),
        ("Possessives in sentences", [(m_sent, 14), (m_kind, 6)]),
        ("Mixed practice", [(m_fill, 6), (m_poss, 6), (m_kind, 4), (m_make, 4)]),
    ])
    body = lesson(
        "<p>An <b>apostrophe</b> (’) has two jobs.</p>"
        "<p><b>1. Contractions.</b> Two words become one. The apostrophe takes the place of the missing letters: "
        "<i>do not → don’t</i>, <i>I am → I’m</i>, <i>it is → it’s</i>.</p>"
        "<p><b>2. Possessives.</b> Add <b>’s</b> to show who owns something: <i>Mia’s kite</i>, <i>the dog’s bone</i>.</p>",
        [("can not", ["Take out no.", "Put ’ where the letters were."], "can’t"),
         ("the bone that belongs to the dog", ["Add ’s to dog."], "the dog’s bone")],
        ["Putting the apostrophe in the wrong place: do’nt.", "Forgetting the apostrophe: dont, Mias kite.",
         "Using ’s to make a plural: three cat’s. Plurals do not need an apostrophe."])
    faq = [("What is a contraction?", "A short way to write two words, like don’t for do not. An apostrophe shows where letters are missing."),
           ("How do I show that something belongs to someone?", "Add an apostrophe and s: Ben’s hat, the cat’s bed."),
           ("Does it’s mean belongs to it?", "No. It’s means it is. Its (no apostrophe) means belongs to it.")]
    return dict(code="L.2.2c", std="Use an apostrophe to form contractions and frequently occurring possessives.",
                title="Contractions and Possessives", short="Contractions and possessives",
                meta="Free Grade 2 apostrophe worksheets: contractions like don’t and it’s, and possessives like Mia’s kite. 100 questions with answers (Common Core L.2.2c).",
                kb="don’t = do not, Mia’s = belongs to Mia", ks="An apostrophe shows missing letters or who owns something.",
                body=body, faq=faq, sets=sets)


UNITS = [("collective-nouns", 1, u_collective), ("irregular-plural-nouns", 2, u_irregular_plurals), ("reflexive-pronouns", 3, u_reflexive),
         ("irregular-past-tense-verbs", 4, u_irregular_past), ("adjectives-and-adverbs", 5, u_adj_adv), ("compound-sentences", 6, u_compound),
         ("capitalization", 7, u_capitalization), ("commas-in-letters", 8, u_letters), ("contractions-and-possessives", 9, u_apostrophes)]
