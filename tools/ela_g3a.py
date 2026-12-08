# -*- coding: utf-8 -*-
"""US ELA Grade 3 – grammar units (L.3.1). Each function takes a Unit and returns the unit fields."""
from ela_common import item, bank, lesson, q, u, cap, pick, an
import ela_words as W

# ------------------------------------------------------------ sentence parts for parts of speech
SUBJ = {
    "cat": (["sleepy", "fluffy", "old", "orange"], ["stretched", "yawned", "purred", "napped"], ["slowly", "happily", "lazily", "softly"]),
    "puppy": (["playful", "tiny", "muddy", "brown"], ["barked", "wiggled", "jumped", "howled"], ["loudly", "happily", "wildly", "eagerly"]),
    "baby": (["tired", "little", "hungry", "sweet"], ["cried", "giggled", "smiled", "slept"], ["softly", "loudly", "peacefully", "suddenly"]),
    "wind": (["cold", "strong", "gentle", "icy"], ["blew", "howled", "whistled", "roared"], ["fiercely", "gently", "loudly", "suddenly"]),
    "frog": (["green", "slippery", "small", "spotted"], ["hopped", "croaked", "jumped", "splashed"], ["quickly", "loudly", "happily", "suddenly"]),
    "crowd": (["excited", "huge", "noisy", "happy"], ["cheered", "clapped", "shouted", "waited"], ["loudly", "wildly", "eagerly", "patiently"]),
    "horse": (["brown", "strong", "wild", "gentle"], ["galloped", "neighed", "trotted", "rested"], ["swiftly", "proudly", "calmly", "loudly"]),
    "bell": (["old", "shiny", "brass", "heavy"], ["rang", "clanged", "chimed", "rattled"], ["loudly", "softly", "suddenly", "twice"]),
    "owl": (["wise", "gray", "sleepy", "snowy"], ["hooted", "blinked", "flew", "waited"], ["softly", "silently", "slowly", "patiently"]),
    "children": (["cheerful", "busy", "young", "curious"], ["laughed", "sang", "played", "danced"], ["happily", "loudly", "quietly", "together"]),
}
TRANS = [("painted", "fence", ["old", "wooden", "white"]), ("opened", "door", ["heavy", "red", "creaky"]),
         ("baked", "pie", ["warm", "apple", "huge"]), ("washed", "dishes", ["dirty", "greasy", "sticky"]),
         ("carried", "box", ["heavy", "large", "brown"]), ("planted", "seeds", ["tiny", "round", "sunflower"]),
         ("found", "shell", ["pink", "shiny", "smooth"]), ("fixed", "bike", ["broken", "rusty", "old"]),
         ("read", "book", ["thick", "new", "funny"]), ("built", "tower", ["tall", "wobbly", "wooden"]),
         ("hugged", "puppy", ["soft", "sleepy", "tiny"]), ("kicked", "ball", ["red", "muddy", "bouncy"]),
         ("wrapped", "gift", ["small", "special", "secret"]), ("climbed", "hill", ["steep", "grassy", "rocky"])]
ADV2 = ["carefully", "quickly", "gently", "proudly", "slowly", "happily", "quietly", "bravely"]
PRON = ["She", "He", "They", "We", "I"]
POS = ["noun", "verb", "adjective", "adverb"]


def s_tokens(R, P):
    k = R.randint(0, 2)
    if k == 0:
        n = R.choice(list(SUBJ))
        adj, vb, av = SUBJ[n]
        return [("The", "article"), (R.choice(adj), "adjective"), (n, "noun"), (R.choice(vb), "verb"), (R.choice(av), "adverb")]
    v, o, adjs = R.choice(TRANS)
    if k == 1:
        name = P.next()[0]
        return [(name, "noun"), (R.choice(ADV2), "adverb"), (v, "verb"), ("the", "article"), (R.choice(adjs), "adjective"), (o, "noun")]
    return [(R.choice(PRON), "pronoun"), (v, "verb"), ("the", "article"), (R.choice(adjs), "adjective"), (o, "noun"), (R.choice(ADV2), "adverb")]


def sent(toks, mark=None):
    out = []
    for i, (w, t) in enumerate(toks):
        out.append(u(w) if i == mark else w)
    return q(" ".join(out) + ".")


WHY = {"noun": "names a person, place, animal or thing", "verb": "tells the action", "adjective": "describes a noun",
       "adverb": "tells how, when or where an action happens", "pronoun": "takes the place of a noun"}


def u_parts_of_speech(U, P):
    R = U.R

    def m_tag():
        toks = s_tokens(R, P)
        i = R.choice([j for j, (w, t) in enumerate(toks) if t != "article"])
        w, t = toks[i]
        ch = POS if t != "pronoun" else ["pronoun", "noun", "verb", "adjective"]
        return item("What part of speech is the underlined word?<br>%s" % sent(toks, i), t, [c for c in ch if c != t][:3],
                    "<b>%s</b> is %s %s because it %s." % (w, "an" if t[0] in "aeiou" else "a", t, WHY[t]))

    def m_find(tag):
        def f():
            toks = s_tokens(R, P)
            hit = [w for w, t in toks if t == tag]
            if len(hit) != 1:
                return None
            others = [w for w, t in toks if t not in (tag, "article")]
            if len(others) < 3:
                return None
            return item("Which word in this sentence is %s %s?<br>%s" % ("an" if tag[0] in "aeiou" else "a", tag, sent(toks)), hit[0],
                        R.sample(others, 3), "<b>%s</b> is the %s: it %s." % (hit[0], tag, WHY[tag]))
        return f

    def m_describe():
        toks = s_tokens(R, P)
        i = [j for j, (w, t) in enumerate(toks) if t == "adjective"][0]
        noun = toks[i + 1][0]
        others = [w for w, t in toks if t in ("verb", "adverb", "noun", "pronoun") and w != noun]
        if len(others) < 3:
            return None
        return item("The word <b>%s</b> is an adjective. Which word does it describe?<br>%s" % (toks[i][0], sent(toks)), noun,
                    R.sample(others, 3), "An adjective describes a noun. <b>%s</b> tells what kind of <b>%s</b>." % (toks[i][0], noun))

    def m_adverb_tells():
        toks = s_tokens(R, P)
        i = [j for j, (w, t) in enumerate(toks) if t == "adverb"][0]
        verb = [w for w, t in toks if t == "verb"][0]
        others = [w for w, t in toks if t in ("noun", "adjective", "pronoun")]
        if len(others) < 3:
            return None
        return item("The adverb <b>%s</b> tells how something happened. Which word does it tell about?<br>%s" % (toks[i][0], sent(toks)),
                    verb, R.sample(others, 3), "Adverbs tell about verbs. <b>%s</b> tells how the action <b>%s</b> happened." % (toks[i][0], verb))

    def m_pron():
        rows = [("Maya", "She"), ("Leo", "He"), ("Maya and Leo", "They"), ("The dog", "It"), ("My brother and I", "We"),
                ("Grandma", "She"), ("Mr. Lee", "He"), ("The twins", "They"), ("The bike", "It"), ("Ava and I", "We")]
        n, p = R.choice(rows)
        v, o, adjs = R.choice(TRANS)
        wr = [x for x in ["She", "He", "They", "It", "We"] if x != p]
        return item("Which pronoun can take the place of the underlined words?<br>%s" % q("%s %s the %s %s." % (u(n), v, R.choice(adjs), o)),
                    p, R.sample(wr, 3), "<b>%s</b> can be replaced by the pronoun <b>%s</b>." % (n, p))

    def m_noun_kind():
        rows = [("teacher", "person"), ("doctor", "person"), ("farmer", "person"), ("sister", "person"), ("pilot", "person"),
                ("park", "place"), ("library", "place"), ("kitchen", "place"), ("beach", "place"), ("school", "place"),
                ("lion", "animal"), ("turtle", "animal"), ("goldfish", "animal"), ("rabbit", "animal"), ("eagle", "animal"),
                ("pencil", "thing"), ("chair", "thing"), ("umbrella", "thing"), ("drum", "thing"), ("backpack", "thing")]
        w, k = R.choice(rows)
        return item("The noun <b>%s</b> names what?" % w, "a " + k if k != "animal" else "an animal",
                    [("a " + x if x != "animal" else "an animal") for x in ["person", "place", "animal", "thing"] if x != k],
                    "<b>%s</b> is a noun that names %s." % (w, "a " + k if k != "animal" else "an animal"))

    sets = U.sets([
        ("Nouns and verbs", [(m_find("noun"), 7), (m_find("verb"), 7), (m_noun_kind, 6)]),
        ("Adjectives and adverbs", [(m_find("adjective"), 7), (m_find("adverb"), 7), (m_describe, 6)]),
        ("Pronouns", [(m_pron, 10), (m_find("pronoun"), 6), (m_tag, 4)]),
        ("Name the part of speech", [(m_tag, 14), (m_adverb_tells, 6)]),
        ("Mixed practice", [(m_tag, 8), (m_describe, 4), (m_adverb_tells, 4), (m_find("adverb"), 4)]),
    ])
    body = lesson(
        "<p>Every word in a sentence has a job. The job is called its <b>part of speech</b>.</p>"
        "<ul><li>A <b>noun</b> names a person, place, animal or thing: <i>girl, park, frog, book</i>.</li>"
        "<li>A <b>pronoun</b> takes the place of a noun: <i>he, she, it, we, they, I</i>.</li>"
        "<li>A <b>verb</b> tells the action: <i>run, jumped, sang</i>.</li>"
        "<li>An <b>adjective</b> describes a noun: <i>tall, green, sleepy</i>.</li>"
        "<li>An <b>adverb</b> tells how, when or where an action happens. Many adverbs end in <i>-ly</i>: <i>slowly, loudly</i>.</li></ul>",
        [("What part of speech is <u>fluffy</u> in <i>The fluffy cat napped.</i>?", ["Ask: what does <i>fluffy</i> do?", "It tells what kind of cat."], "adjective"),
         ("Find the adverb: <i>The horse galloped swiftly.</i>", ["Find the verb: galloped.", "Which word tells how it galloped? swiftly."], "swiftly")],
        ["Calling every <i>-ly</i> word an adverb. Most are, but check what the word does in the sentence.",
         "Mixing up adjectives and adverbs: adjectives describe nouns, adverbs describe verbs.",
         "Forgetting that names like <i>Maya</i> are nouns too."])
    faq = [("What are the parts of speech in Grade 3?", "Grade 3 students learn nouns, pronouns, verbs, adjectives and adverbs and explain what each one does in a sentence (Common Core L.3.1a)."),
           ("How can I tell an adjective from an adverb?", "Ask what the word describes. If it tells about a noun (a green frog), it is an adjective. If it tells about a verb (hopped quickly), it is an adverb."),
           ("Is a pronoun a kind of noun?", "A pronoun takes the place of a noun, so it does the same job. Words like he, she, it, we and they are pronouns.")]
    return dict(code="L.3.1a", std="Explain the function of nouns, pronouns, verbs, adjectives, and adverbs in general and their functions in particular sentences.",
                title="Parts of Speech: Nouns, Pronouns, Verbs, Adjectives and Adverbs", short="Parts of speech",
                meta="Free Grade 3 parts of speech worksheets: find nouns, pronouns, verbs, adjectives and adverbs in sentences. 100 practice questions with answers and a printable worksheet (Common Core L.3.1a).",
                kb="Every word has a job in a sentence", ks="Nouns name, verbs act, adjectives describe nouns and adverbs tell how, when or where.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ plural nouns
def u_plural_nouns(U, P):
    R = U.R
    COUNT = ["two", "three", "four", "five", "six", "many", "several", "ten"]

    def fill(ws, need=3):
        out = [x for x in dict.fromkeys(ws)]
        return out

    def wr(w):
        return W.wrong_plurals(w)

    def m_plural(pool, rule):
        def f():
            w = R.choice(pool) if isinstance(pool[0], str) else R.choice(pool)[0]
            p = W.plural(w)
            return item("What is the plural of <b>%s</b>?" % w, p, wr(w), "%s: <b>%s</b> → <b>%s</b>." % (rule, w, p))
        return f

    def m_sentence():
        allw = W.PL_S + W.PL_ES + W.PL_IES + W.PL_YS + [a for a, b in W.PL_VES + W.PL_IRR] + W.PL_SAME
        w = R.choice(allw)
        p = W.plural(w)
        n = R.choice(COUNT)
        if w in ("inch", "half", "life", "body", "species", "aircraft", "country"):
            return None
        return item("Which word completes the sentence?<br>%s" % q("We counted %s ____ in the picture." % n),
                    p, wr(w), "After <b>%s</b> you need the plural: <b>%s</b>." % (n, p))

    def m_which():
        allw = W.PL_S + W.PL_ES + W.PL_IES + [a for a, b in W.PL_VES + W.PL_IRR]
        w = R.choice(allw)
        p = W.plural(w)
        bad = wr(w)
        n = R.choice(COUNT[:6])
        good = "There are %s %s in the picture." % (n, p)
        return item("Which sentence uses the correct plural?", good, ["There are %s %s in the picture." % (n, b) for b in bad],
                    "The plural of <b>%s</b> is <b>%s</b>." % (w, p))

    def m_rule():
        rows = [("box", "add -es"), ("fox", "add -es"), ("dish", "add -es"), ("lunch", "add -es"), ("bus", "add -es"),
                ("baby", "change y to i and add -es"), ("city", "change y to i and add -es"), ("story", "change y to i and add -es"),
                ("puppy", "change y to i and add -es"), ("cherry", "change y to i and add -es"),
                ("toy", "add -s"), ("key", "add -s"), ("monkey", "add -s"), ("kite", "add -s"), ("frog", "add -s"),
                ("leaf", "change f to v and add -es"), ("wolf", "change f to v and add -es"), ("shelf", "change f to v and add -es"),
                ("half", "change f to v and add -es"), ("loaf", "change f to v and add -es")]
        w, r = R.choice(rows)
        rules = ["add -s", "add -es", "change y to i and add -es", "change f to v and add -es"]
        return item("How do you make <b>%s</b> plural?" % w, r, [x for x in rules if x != r],
                    "<b>%s</b> → <b>%s</b>, so you %s." % (w, W.plural(w), r))

    def m_irr():
        a, b = R.choice(W.PL_IRR + [(x, x) for x in W.PL_SAME])
        frames = ["The farmer has five ____.", "Look at all the ____!", "We read about ____ in science class.",
                  "There were many ____ near the lake.", "I drew three ____ on my paper."]
        if a in ("tooth", "foot", "man", "woman", "child", "person"):
            frames = ["There were many ____ at the fair.", "I drew three ____ on my paper.", "Look at all those ____!"]
        if a == "tooth":
            frames = ["The baby has two new ____.", "Brush your ____ every night."]
        if a == "foot":
            frames = ["My ____ are cold.", "A duck has webbed ____."]
        return item("Which word completes the sentence? (singular: <b>%s</b>)<br>%s" % (a, q(R.choice(frames))), b, wr(a),
                    "<b>%s</b> has a special plural: <b>%s</b>." % (a, b) if a != b else "<b>%s</b> stays the same in the plural." % a)

    sets = U.sets([
        ("Add -s or -es", [(m_plural(W.PL_S, "Most nouns add -s"), 8), (m_plural(W.PL_ES, "Nouns ending in s, x, ch or sh add -es"), 10), (m_rule, 4)]),
        ("Nouns ending in y", [(m_plural(W.PL_IES, "Consonant + y: change y to i and add -es"), 10), (m_plural(W.PL_YS, "Vowel + y: just add -s"), 7), (m_rule, 4)]),
        ("Nouns ending in f or fe, and o", [(m_plural(W.PL_VES, "f or fe often changes to v and adds -es"), 9), (m_plural(W.PL_OES, "Some nouns ending in o add -es"), 5), (m_plural(W.PL_OS, "Many nouns ending in o add -s"), 6)]),
        ("Irregular plurals", [(m_plural(W.PL_IRR, "This noun has an irregular plural"), 10), (m_plural(W.PL_SAME, "This noun is the same in the singular and the plural"), 8), (m_irr, 6)]),
        ("Plurals in sentences", [(m_sentence, 8), (m_which, 8), (m_irr, 4), (m_rule, 3)]),
    ])
    body = lesson(
        "<p>A <b>plural</b> noun names more than one. Most nouns add <b>-s</b>, but some follow other rules.</p>"
        "<ul><li>Ends in <i>s, x, ch, sh</i>: add <b>-es</b> (box → boxes, lunch → lunches).</li>"
        "<li>Consonant + <i>y</i>: change y to i and add <b>-es</b> (baby → babies). Vowel + <i>y</i>: add -s (toy → toys).</li>"
        "<li>Many nouns ending in <i>f</i> or <i>fe</i>: change to <b>v</b> and add -es (leaf → leaves, knife → knives).</li>"
        "<li><b>Irregular</b> plurals change the word: child → children, mouse → mice, foot → feet. Some stay the same: sheep, deer, fish.</li></ul>",
        [("What is the plural of <b>berry</b>?", ["It ends in a consonant + y.", "Change y to i and add -es."], "berries"),
         ("What is the plural of <b>goose</b>?", ["Goose is irregular.", "You have to remember it."], "geese")],
        ["Adding -s to words that need -es: <i>boxs</i> should be <i>boxes</i>.", "Writing <i>toies</i>: a vowel before y keeps the y (toys).",
         "Adding -s to an irregular plural: <i>childrens</i>, <i>feets</i>."])
    faq = [("What is an irregular plural noun?", "An irregular plural does not add -s or -es. The word changes instead, like child → children, tooth → teeth and mouse → mice."),
           ("When do you add -es?", "Add -es when a noun ends in s, x, ch or sh (bus → buses, fox → foxes, peach → peaches, dish → dishes)."),
           ("Which nouns stay the same in the plural?", "Some animal names stay the same: one sheep, two sheep; one deer, three deer; one fish, many fish.")]
    return dict(code="L.3.1b", std="Form and use regular and irregular plural nouns.",
                title="Regular and Irregular Plural Nouns", short="Plural nouns",
                meta="Free Grade 3 plural nouns worksheets: add -s or -es, change y to i, f to v, and learn irregular plurals like children, mice and feet. 100 questions with answers (Common Core L.3.1b).",
                kb="Plural means more than one", ks="Most nouns add -s or -es. Irregular plurals change the word: child → children, mouse → mice.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ abstract nouns
ABS_SENT = [("We felt great <u>joy</u> when the puppy came home.", "joy"), ("Her <u>kindness</u> made the new girl smile.", "kindness"),
            ("It takes <u>courage</u> to dive off the high board.", "courage"), ("The firefighter showed great <u>bravery</u>.", "bravery"),
            ("Our <u>friendship</u> began in first grade.", "friendship"), ("Leo shook with <u>fear</u> during the storm.", "fear"),
            ("<u>Honesty</u> is always the best choice.", "honesty"), ("Planting a garden takes a lot of <u>patience</u>.", "patience"),
            ("The baby's <u>curiosity</u> led her to every drawer.", "curiosity"), ("I had a great <u>idea</u> for the science fair.", "idea"),
            ("Grandpa shared his <u>wisdom</u> with us.", "wisdom"), ("We have <u>hope</u> that the rain will stop.", "hope"),
            ("The team felt <u>pride</u> after the big win.", "pride"), ("The birds sang with <u>happiness</u>.", "happiness"),
            ("Her <u>knowledge</u> of planets is amazing.", "knowledge"), ("The <u>surprise</u> on his face was funny.", "surprise"),
            ("We need <u>peace</u> and quiet to study.", "peace"), ("Sam's <u>anger</u> faded after a walk.", "anger"),
            ("The dog showed <u>loyalty</u> to its owner.", "loyalty"), ("Practice builds <u>confidence</u>.", "confidence"),
            ("The rope has great <u>strength</u>.", "strength"), ("My best <u>memory</u> is our trip to the lake.", "memory")]
CON_SENT = [("The <u>puppy</u> chewed my shoe.", "puppy"), ("We ate a <u>sandwich</u> at lunch.", "sandwich"),
            ("The <u>river</u> was cold and fast.", "river"), ("Mom bought a new <u>backpack</u>.", "backpack"),
            ("The <u>teacher</u> read us a story.", "teacher"), ("A <u>bridge</u> crosses the creek.", "bridge"),
            ("I left my <u>helmet</u> in the car.", "helmet"), ("The <u>candle</u> smelled like vanilla.", "candle"),
            ("Our <u>garden</u> has three rows of beans.", "garden"), ("The <u>tiger</u> paced in its cage.", "tiger"),
            ("Grandma knitted a warm <u>blanket</u>.", "blanket"), ("My <u>sister</u> plays the drums.", "sister")]


def u_abstract_nouns(U, P):
    R = U.R

    def m_which_abs():
        a = R.choice(W.ABSTRACT)
        return item("Which noun is an <b>abstract</b> noun?", a, R.sample(W.CONCRETE, 3),
                    "<b>%s</b> is an idea or feeling. You cannot see, hear, touch, taste or smell it." % a)

    def m_which_con():
        c = R.choice(W.CONCRETE)
        return item("Which noun is a <b>concrete</b> noun?", c, R.sample(W.ABSTRACT, 3),
                    "<b>%s</b> is concrete: you can see or touch it." % c)

    def m_make(pairs):
        def f():
            a, n = R.choice(pairs)
            wrong = [a + "ly", a + "ful" if not a.endswith("y") else a[:-1] + "iful", "un" + a, a + "er", a + "ish"]
            wrong = [w for w in wrong if w != n]
            return item("Which abstract noun is made from <b>%s</b>?" % a, n, R.sample(wrong[:4], 3),
                        "<b>%s</b> → <b>%s</b>. The abstract noun names the quality or idea." % (a, n))
        return f

    def m_sent(rows, kind):
        def f():
            s, w = R.choice(rows)
            ch = ["abstract noun", "concrete noun", "verb", "adjective"]
            ans = kind + " noun"
            return item("What kind of word is underlined?<br>%s" % q(s), ans, [c for c in ch if c != ans],
                        "<b>%s</b> is %s: %s." % (w, an(ans), "it names an idea or feeling" if kind == "abstract" else "it names something you can see or touch"))
        return f

    def m_complete():
        rows = [("The class clapped to show their ____ for the band.", "respect", "kitchen"), ("Thank you for your ____ while we waited.", "patience", "pencil"),
                ("The lost hiker was filled with ____ when she saw the trail.", "hope", "boots"), ("He told the ____ about the broken vase.", "truth", "table"),
                ("Your ____ is more important than winning.", "safety", "helmet"), ("The mystery book filled me with ____.", "excitement", "pages"),
                ("We cried tears of ____ at the wedding.", "joy", "cake"), ("Her ____ at drawing won the contest.", "skill", "crayon"),
                ("The puppy's ____ made everyone laugh.", "silliness", "collar"), ("Thank you for your ____ and help.", "kindness", "sweater")]
        s, a, c = R.choice(rows)
        others = [x for x in W.CONCRETE if x != c]
        return item("Which abstract noun best completes the sentence?<br>%s" % q(s), a, [c] + R.sample(others, 2),
                    "The sentence needs an idea or feeling: <b>%s</b>." % a)

    sets = U.sets([
        ("Abstract or concrete?", [(m_which_abs, 12), (m_which_con, 10)]),
        ("Abstract nouns in sentences", [(m_sent(ABS_SENT, "abstract"), 14), (m_sent(CON_SENT, "concrete"), 8)]),
        ("Make abstract nouns", [(m_make(W.ADJ_TO_ABS), 16), (m_make(W.NOUN_TO_ABS), 6)]),
        ("Choose the abstract noun", [(m_complete, 10), (m_which_abs, 6), (m_which_con, 6)]),
        ("Mixed practice", [(m_sent(ABS_SENT, "abstract"), 6), (m_make(W.ADJ_TO_ABS), 6), (m_which_abs, 6), (m_complete, 4)]),
    ])
    body = lesson(
        "<p>A <b>concrete noun</b> names something you can see, hear, touch, taste or smell: <i>apple, drum, puppy</i>.</p>"
        "<p>An <b>abstract noun</b> names an idea, feeling or quality that you cannot touch: <i>joy, courage, friendship, honesty</i>.</p>"
        "<p>Many abstract nouns are made from other words: kind → kind<b>ness</b>, free → free<b>dom</b>, friend → friend<b>ship</b>, child → child<b>hood</b>.</p>",
        [("Is <i>bravery</i> abstract or concrete?", ["Can you touch bravery? No.", "It is a quality."], "abstract"),
         ("Make an abstract noun from <b>happy</b>.", ["Change y to i.", "Add -ness."], "happiness")],
        ["Thinking that a noun must be a thing you can hold. Feelings and ideas are nouns too.",
         "Mixing up the adjective and the noun: <i>brave</i> describes, <i>bravery</i> names the idea.",
         "Spelling: happy → happ<b>i</b>ness (change y to i)."])
    faq = [("What is an abstract noun?", "An abstract noun names something you cannot see or touch, like an idea, a feeling or a quality: love, fear, freedom, honesty."),
           ("What suffixes make abstract nouns?", "Common endings are -ness (kindness), -dom (freedom), -ship (friendship), -hood (childhood), -ty or -ity (safety, curiosity)."),
           ("Is 'idea' an abstract noun?", "Yes. You can think of an idea, but you cannot touch it, so it is abstract.")]
    return dict(code="L.3.1c", std="Use abstract nouns (e.g., childhood).", title="Abstract and Concrete Nouns", short="Abstract nouns",
                meta="Free Grade 3 abstract nouns worksheets: tell abstract from concrete nouns and make nouns like kindness, freedom and friendship. 100 questions with answers (Common Core L.3.1c).",
                kb="Abstract nouns name ideas and feelings", ks="You can touch a concrete noun (apple). You cannot touch an abstract noun (joy, courage, friendship).",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ irregular verbs
def u_irregular_verbs(U, P):
    R = U.R
    ACT = [(v, r) for v, r in W.ACTS if v in W.IRR and v != "read"]

    def wrong_past(v):
        p = W.IRR[v]
        reg = v + "d" if v.endswith("e") else v + "ed"
        out = [reg, p + ("d" if p.endswith("e") else "ed"), v, W.third(v)]
        return [x for x in dict.fromkeys(out) if x != p][:3]

    def m_past():
        v, p = R.choice(W.IRR_VERBS)
        return item("What is the past tense of <b>%s</b>?" % v, p, wrong_past(v),
                    "<b>%s</b> is irregular. Its past tense is <b>%s</b>, not <i>%sed</i>." % (v, p, v.rstrip("e")))

    def m_base():
        v, p = R.choice(W.IRR_VERBS)
        others = [x for x, y in W.IRR_VERBS if x != v]
        return item("<b>%s</b> is the past tense of which verb?" % p, v, R.sample(others, 3), "<b>%s</b> → <b>%s</b>." % (v, p))

    def m_fill():
        v, rest = R.choice(ACT)
        name = P.next()[0]
        t = R.choice(W.PAST_TIME)
        return item("Which verb completes the sentence?<br>%s" % q("%s, %s ____ %s." % (t, name, rest)), W.IRR[v], wrong_past(v),
                    "<b>%s</b> tells about the past, so use <b>%s</b>." % (t, W.IRR[v]))

    def m_correct():
        v, rest = R.choice(ACT)
        name = P.next()[0]
        t = R.choice(W.PAST_TIME)
        good = "%s, %s %s %s." % (t, name, W.IRR[v], rest)
        bad = ["%s, %s %s %s." % (t, name, w, rest) for w in wrong_past(v)]
        return item("Which sentence is correct?", good, bad, "The past tense of <b>%s</b> is <b>%s</b>." % (v, W.IRR[v]))

    def m_odd():
        v1 = R.sample([x for x, y in W.IRR_VERBS], 3)
        reg = R.choice(W.REG)
        ans = W.past(reg)
        return item("Three of these past-tense verbs are irregular. Which one is <b>regular</b> (it just adds -ed)?", ans,
                    [W.IRR[x] for x in v1], "<b>%s</b> is regular: %s + ed. The others change their spelling." % (ans, reg))

    sets = U.sets([
        ("Common irregular verbs", [(m_past, 20)]),
        ("Find the present tense", [(m_base, 14), (m_past, 6)]),
        ("Complete the sentence", [(m_fill, 20)]),
        ("Which sentence is correct?", [(m_correct, 14), (m_odd, 6)]),
        ("Mixed practice", [(m_fill, 8), (m_correct, 6), (m_past, 6)]),
    ])
    body = lesson(
        "<p>Most verbs add <b>-ed</b> to tell about the past: <i>jump → jumped</i>. <b>Irregular verbs</b> do not. They change in other ways, and you have to learn them.</p>"
        "<ul><li>Vowel changes: sing → sang, swim → swam, ride → rode, grow → grew.</li>"
        "<li>New endings: catch → caught, think → thought, buy → bought, teach → taught.</li>"
        "<li>Totally new words: go → went, eat → ate, be → was.</li></ul>",
        [("Yesterday we ____ (swim) in the lake.", ["Yesterday means the past.", "swim is irregular."], "swam"),
         ("Last week Grandpa ____ (teach) me a card trick.", ["Past tense of teach.", "It is not teached."], "taught")],
        ["Adding -ed to an irregular verb: <i>runned, catched, goed</i>.", "Adding -ed to the past form: <i>wented</i>.",
         "Using the present form with a past time word: <i>Yesterday I eat lunch.</i>"])
    faq = [("What is an irregular verb?", "An irregular verb does not add -ed in the past tense. For example, the past tense of go is went, and the past tense of see is saw."),
           ("How do you learn irregular verbs?", "Say them in groups that sound alike (sing–sang, ring–rang, drink–drank; buy–bought, bring–brought, think–thought) and practice them in sentences."),
           ("Is 'brang' a word?", "No. The past tense of bring is brought.")]
    return dict(code="L.3.1d", std="Form and use regular and irregular verbs.", title="Irregular Past Tense Verbs", short="Irregular verbs",
                meta="Free Grade 3 irregular verbs worksheets: ran, swam, caught, brought, went and more in sentences. 100 practice questions with answers and a printable worksheet (Common Core L.3.1d).",
                kb="Irregular verbs do not add -ed", ks="go → went, catch → caught, swim → swam. Learn them and use them with past time words.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ verb tenses
def u_verb_tenses(U, P):
    R = U.R

    def forms(v, sub_plural):
        return {"past": W.past(v), "present": v if sub_plural else W.third(v), "future": "will " + v}

    def subj():
        k = R.randint(0, 3)
        if k == 0:
            return P.next()[0], False
        return R.choice([("my brother", False), ("our class", False), ("Grandma", False), ("the twins", True), ("we", True),
                         ("my friends", True), ("I", True), ("they", True)]) if k else None

    def m_fill(tense):
        def f():
            v, rest = R.choice(W.ACTS)
            if tense == "present" and v in W.ONCE:
                return None
            s, pl = subj()
            t = R.choice({"past": W.PAST_TIME, "present": W.NOW_TIME, "future": W.FUT_TIME}[tense])
            fo = forms(v, pl)
            wrong = [fo[x] for x in fo if x != tense] + [W.ing(v)]
            return item("Which verb completes the sentence?<br>%s" % q("%s, %s ____ %s." % (t, s, rest)), fo[tense], wrong,
                        "<b>%s</b> tells about the %s, so use the %s tense: <b>%s</b>." % (t, tense, tense, fo[tense]))
        return f

    def m_name():
        v, rest = R.choice(W.ACTS)
        s, pl = subj()
        tense = R.choice(["past", "present", "future"])
        fo = forms(v, pl)
        ch = ["past tense", "present tense", "future tense", "it has no verb"]
        return item("What is the tense of the underlined verb?<br>%s" % q(cap("%s %s %s." % (s, u(fo[tense]), rest))), tense + " tense",
                    [c for c in ch if c != tense + " tense"],
                    "<b>%s</b> is the %s tense%s." % (fo[tense], tense, " (will + verb)" if tense == "future" else ""))

    def m_time():
        v, rest = R.choice(W.ACTS)
        s, pl = subj()
        tense = R.choice(["past", "present", "future"])
        if tense == "present" and v in W.ONCE:
            return None
        fo = forms(v, pl)
        right = R.choice({"past": W.PAST_TIME, "present": W.NOW_TIME, "future": W.FUT_TIME}[tense])
        other = [x for x in ["past", "present", "future"] if x != tense]
        wr = [R.choice({"past": W.PAST_TIME, "present": W.NOW_TIME, "future": W.FUT_TIME}[o]) for o in other]
        third = R.choice({"past": W.PAST_TIME, "present": W.NOW_TIME, "future": W.FUT_TIME}[R.choice(other)])
        wr.append(third)
        if len(set(wr)) < 3:
            return None
        return item("Which time words fit this sentence?<br>%s" % q("____, %s %s %s." % (s, fo[tense], rest)), right, wr,
                    "<b>%s</b> is the %s tense, so it needs a %s time word like <b>%s</b>." % (fo[tense], tense, tense, right))

    def m_change():
        v, rest = R.choice(W.ACTS)
        s, pl = subj()
        a, b = R.sample(["past", "present", "future"], 2)
        fo = forms(v, pl)
        wrong = [fo[x] for x in fo if x != b] + [W.ing(v)]
        return item("Change the verb to the <b>%s</b> tense.<br>%s" % (b, q(cap("%s %s %s." % (s, u(fo[a]), rest)))), fo[b], wrong,
                    "The %s tense of <b>%s</b> here is <b>%s</b>." % (b, v, fo[b]))

    sets = U.sets([
        ("Past tense", [(m_fill("past"), 20)]),
        ("Present tense", [(m_fill("present"), 20)]),
        ("Future tense", [(m_fill("future"), 20)]),
        ("Name the tense", [(m_name, 10), (m_time, 10)]),
        ("Change the tense", [(m_change, 14), (m_name, 3), (m_time, 3)]),
    ])
    body = lesson(
        "<p>A verb's <b>tense</b> tells <b>when</b> the action happens.</p>"
        "<ul><li><b>Past</b>: it already happened. <i>Yesterday I walked the dog.</i></li>"
        "<li><b>Present</b>: it happens now or every day. <i>I walk the dog every day. She walks the dog.</i></li>"
        "<li><b>Future</b>: it will happen later. Use <b>will</b> + verb. <i>Tomorrow I will walk the dog.</i></li></ul>"
        "<p>Time words help: <i>yesterday, last week</i> (past); <i>every day, on Sundays</i> (present); <i>tomorrow, next week</i> (future).</p>",
        [("Tomorrow, Maya ____ (bake) cookies.", ["Tomorrow is the future.", "Use will + verb."], "will bake"),
         ("Every Saturday, Leo ____ (play) soccer.", ["Every Saturday means it happens again and again: present.", "Leo is one person, so add -s."], "plays")],
        ["Mixing tenses: <i>Yesterday I will walk.</i>", "Forgetting the -s in the present tense with he, she or one person: <i>She walk.</i>",
         "Writing <i>will walked</i>. After will, use the plain verb: <i>will walk</i>."])
    faq = [("What are the three simple verb tenses?", "Past (walked), present (walk or walks) and future (will walk)."),
           ("How do you make the future tense?", "Put will in front of the plain verb: will play, will read, will go."),
           ("Why does the verb sometimes end in -s?", "In the present tense, add -s when the subject is one person or thing other than I or you: she plays, the dog barks.")]
    return dict(code="L.3.1e", std="Form and use the simple (e.g., I walked; I walk; I will walk) verb tenses.",
                title="Simple Verb Tenses: Past, Present and Future", short="Verb tenses",
                meta="Free Grade 3 verb tense worksheets: past, present and future tense with time words. 100 practice questions with answers and a printable worksheet (Common Core L.3.1e).",
                kb="Tense tells when an action happens", ks="Past: I walked. Present: I walk, she walks. Future: I will walk.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ agreement
def u_agreement(U, P):
    R = U.R
    PEOPLE_S = ["my sister", "our teacher", "Grandpa", "my friend", "the coach", "he", "she", "my cousin", "the baker"]
    PEOPLE_P = ["my sisters", "the students", "my grandparents", "my friends", "we", "they", "you", "I", "my cousins"]
    PRES = [("eat", "lunch at noon"), ("sing", "in the car"), ("walk", "to the park"), ("read", "before bed"),
            ("play", "outside after school"), ("wash", "the dishes"), ("ride", "the bus to school"), ("watch", "cartoons after dinner"),
            ("fix", "broken toys"), ("go", "to the library"), ("do", "homework at the table"), ("brush", "their teeth"),
            ("carry", "a heavy backpack"), ("drink", "milk with dinner"), ("teach", "the class a song"), ("catch", "the early bus")]
    ANIMAL = [("the dog", "bark", "at the mail carrier"), ("the dogs", "bark", "at the mail carrier"), ("the bird", "sing", "in the morning"),
              ("the birds", "fly", "south in the fall"), ("the baby", "cry", "when it is tired"), ("the babies", "cry", "when they are tired"),
              ("the cat", "chase", "the ball of yarn"), ("the cats", "chase", "the ball of yarn"), ("the bee", "buzz", "around the flowers"),
              ("the bees", "buzz", "around the flowers"), ("the frog", "catch", "flies with its tongue"), ("the frogs", "catch", "flies with their tongues")]

    def pick_sv():
        if R.random() < 0.3:
            s_, v, rest = R.choice(ANIMAL)
            pl = s_.endswith("s") and s_ not in ("the bus",)
            return s_, pl, v, rest
        pl = R.random() < 0.5
        s_ = R.choice(PEOPLE_P if pl else PEOPLE_S)
        v, rest = R.choice(PRES)
        if v == "brush":
            rest = {"he": "his teeth", "she": "her teeth", "Grandpa": "his teeth", "my sister": "her teeth", "I": "my teeth", "we": "our teeth",
                    "you": "your teeth"}.get(s_, "their teeth" if pl else None)
            if rest is None:
                return None
        return s_, pl, v, rest

    def m_verb():
        r = pick_sv()
        if not r:
            return None
        s_, pl, v, rest = r
        good = v if pl else W.third(v)
        bad = W.third(v) if pl else v
        t = R.choice(["Every day", "Most days", "Usually", "Every week"])
        wr = [bad, W.ing(v), ("is " if pl else "are ") + W.ing(v)]
        return item("Which verb agrees with the subject?<br>%s" % q("%s, %s ____ %s." % (t, s_, rest)), good, wr,
                    "<b>%s</b> is %s, so the verb is <b>%s</b>." % (s_, "plural (or I/you)" if pl else "singular", good))

    def m_be():
        rows = [("The kittens", "are", "asleep in the basket"), ("My shoe", "is", "under the bed"), ("The cookies", "are", "still warm"),
                ("Our bus", "is", "late today"), ("You", "are", "a great friend"), ("I", "am", "ready for the test"),
                ("The flowers", "are", "in a blue vase"), ("This puzzle", "is", "very hard"), ("We", "are", "on the same team"),
                ("She", "is", "in third grade"), ("The ducks", "are", "on the pond"), ("My backpack", "is", "by the door"),
                ("Those apples", "are", "ripe"), ("The water", "is", "too cold for swimming"), ("They", "are", "at the library"),
                ("He", "is", "my older brother"), ("The library books", "are", "due on Friday"), ("My grandma", "is", "a great cook"),
                ("I", "am", "nine years old"), ("Our teachers", "are", "in a meeting"), ("The soup", "is", "too salty"),
                ("The stars", "are", "bright tonight"), ("It", "is", "time for lunch"), ("You", "are", "late again")]
        s_, b, rest = R.choice(rows)
        return item("Which word completes the sentence?<br>%s" % q("%s ____ %s." % (s_, rest)), b, [x for x in ["is", "are", "am", "be"] if x != b],
                    "<b>%s</b> goes with <b>%s</b>." % (s_, b))

    def m_pron():
        rows = [("Maya lost ____ red mitten.", "her"), ("Leo forgot ____ lunch box.", "his"), ("The twins rode ____ bikes.", "their"),
                ("The tree dropped ____ leaves.", "its"), ("Ava and I cleaned ____ room.", "our"), ("Mr. Brown parked ____ truck.", "his"),
                ("The girls packed ____ bags.", "their"), ("Grandma watered ____ roses.", "her"), ("The puppy wagged ____ tail.", "its"),
                ("Sam and Omar finished ____ project.", "their"), ("My sister brushed ____ hair.", "her"), ("The bird built ____ nest.", "its"),
                ("Noah fed ____ goldfish.", "his"), ("We ate ____ snacks.", "our"), ("The players shook ____ hands.", "their"),
                ("Mrs. Garcia graded ____ papers.", "her"), ("The team won ____ first game.", "its")]
        s, p = R.choice(rows)
        return item("Which pronoun completes the sentence?<br>%s" % q(s), p, [x for x in ["her", "his", "their", "its", "our"] if x != p][:3] if p != "our" else ["her", "his", "their"],
                    "The pronoun must match the noun it refers to: <b>%s</b>." % p)

    def m_correct():
        r = pick_sv()
        if not r:
            return None
        s_, pl, v, rest = r
        if s_ in ("I", "you"):
            return None
        good = cap("%s %s %s." % (s_, v if pl else W.third(v), rest))
        bad1 = cap("%s %s %s." % (s_, W.third(v) if pl else v, rest))
        bad3 = cap("%s %s %s." % (s_, W.ing(v), rest))
        bad2 = cap("%s %s %s." % (s_, ("is " if pl else "are ") + W.ing(v), rest))
        return item("Which sentence is correct?", good, [bad1, bad2, bad3], "<b>%s</b> needs the verb <b>%s</b>." % (s_, v if pl else W.third(v)))

    sets = U.sets([
        ("One or more than one?", [(m_verb, 20)]),
        ("Is, am or are", [(m_be, 16), (m_verb, 4)]),
        ("Pronouns that agree", [(m_pron, 17), (m_be, 3)]),
        ("Which sentence is correct?", [(m_correct, 20)]),
        ("Mixed practice", [(m_verb, 7), (m_pron, 6), (m_correct, 7)]),
    ])
    body = lesson(
        "<p>The subject and the verb must <b>agree</b>. In the present tense:</p>"
        "<ul><li>One person or thing (he, she, it, the dog): the verb ends in <b>-s</b>. <i>The dog barks.</i></li>"
        "<li>More than one, or I and you: no -s. <i>The dogs bark. I bark.</i></li>"
        "<li>With <i>be</i>: I <b>am</b>, he/she/it <b>is</b>, we/you/they <b>are</b>.</li></ul>"
        "<p>A <b>pronoun</b> must agree with the noun it stands for: <i>Maya lost <b>her</b> mitten. The twins rode <b>their</b> bikes.</i></p>",
        [("The birds ____ (sing / sings) in the morning.", ["Birds is plural.", "Plural subjects do not add -s."], "sing"),
         ("The puppy wagged ____ tail.", ["The puppy is one animal, not a he or she here.", "Use its."], "its")],
        ["Adding -s to a plural subject: <i>The students reads.</i>", "Using <i>is</i> with a plural: <i>The cookies is warm.</i>",
         "Using <i>their</i> for one person: <i>Leo forgot their lunch</i> when you mean his."])
    faq = [("What is subject-verb agreement?", "The verb must match the subject. One subject: The cat sleeps. More than one: The cats sleep."),
           ("Why do we say 'I run' and not 'I runs'?", "I and you use the plain verb in the present tense, even though they are one person."),
           ("What is pronoun-antecedent agreement?", "A pronoun must match the noun it replaces. If the noun is plural, use a plural pronoun like their.")]
    return dict(code="L.3.1f", std="Ensure subject-verb and pronoun-antecedent agreement.", title="Subject-Verb and Pronoun Agreement", short="Subject-verb agreement",
                meta="Free Grade 3 subject-verb agreement worksheets: is or are, run or runs, and pronouns that match. 100 practice questions with answers (Common Core L.3.1f).",
                kb="The subject and the verb must agree", ks="One dog barks. Two dogs bark. I am, she is, they are.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ comparatives
TWO = [("kite", "high"), ("kite", "colorful"), ("drawing", "colorful"), ("drawing", "neat"), ("puppy", "small"), ("puppy", "playful"),
       ("puppy", "fluffy"), ("story", "funny"), ("story", "scary"), ("story", "long"), ("story", "exciting"), ("sandcastle", "tall"),
       ("sandcastle", "big"), ("sandcastle", "wide"), ("costume", "scary"), ("costume", "silly"), ("costume", "colorful"),
       ("garden", "big"), ("garden", "pretty"), ("bike", "fast"), ("bike", "shiny"), ("joke", "funny"), ("joke", "silly"),
       ("backpack", "heavy"), ("backpack", "messy"), ("room", "tidy"), ("room", "messy"), ("room", "dark"), ("tower", "tall"),
       ("tower", "wobbly"), ("snowman", "big"), ("snowman", "tall"), ("cookie", "sweet"), ("cookie", "tasty"), ("voice", "loud"),
       ("voice", "soft"), ("paper airplane", "fast"), ("hat", "large"), ("hat", "warm"), ("sweater", "soft")]
SUP = [("funny", "part of the story"), ("scary", "part of the story"), ("exciting", "part of the game"), ("hot", "day of the summer"),
       ("cold", "night of the winter"), ("windy", "day of the week"), ("rainy", "month of the year"), ("cute", "puppy at the shelter"),
       ("tiny", "puppy at the shelter"), ("playful", "kitten in the litter"), ("colorful", "costume in the parade"), ("silly", "costume in the parade"),
       ("fast", "ride at the fair"), ("scary", "ride at the fair"), ("tall", "tree in the park"), ("old", "tree in the park"),
       ("delicious", "pie at the bake sale"), ("big", "pumpkin at the farm"), ("heavy", "pumpkin at the farm"), ("loud", "drum in the band"),
       ("long", "line at the store"), ("busy", "day of the week"), ("happy", "day of my life"), ("easy", "question on the test"),
       ("hard", "question on the test"), ("difficult", "puzzle in the book"), ("beautiful", "sunset of the summer"), ("deep", "part of the pool"),
       ("dangerous", "part of the trail"), ("steep", "hill on the trail"), ("muddy", "part of the trail"), ("good", "game of the season"),
       ("bad", "storm of the year"), ("important", "rule in our class"), ("interesting", "book in the library"), ("famous", "painting in the museum"),
       ("shiny", "car in the parking lot"), ("strange", "bug in the garden"), ("noisy", "room in the school"), ("quiet", "room in the library")]
W.ADJ_ER.append("steep")


def u_comparatives(U, P):
    R = U.R

    def wr(a, want):
        c, s = W.comp(a)
        if a in W.ADJ_MORE:
            base = [c, s, a + "er", a + "est", a]
        elif a in W.ADJ_IRR:
            base = [c, s, a + "er", a + "est", "more " + c]
        else:
            base = [c, s, "more " + c, "most " + s, "more " + a, a]
        return [x for x in dict.fromkeys(base) if x != want][:3]

    def m_two():
        name1, name2 = P.next()[0], P.next()[0]
        noun, a = R.choice(TWO)
        c, s = W.comp(a)
        return item("Which word completes the sentence?<br>%s" % q("%s's %s is ____ than %s's %s." % (name1, noun, name2, noun)), c, wr(a, c),
                    "<b>than</b> compares two things, so use <b>%s</b>." % c)

    def m_most():
        a, noun = R.choice(SUP)
        c, s_ = W.comp(a)
        return item("Which word completes the sentence?<br>%s" % q("That was the ____ %s." % noun), s_, wr(a, s_),
                    "Three or more things are compared, so use the superlative <b>%s</b>." % s_)

    def m_fact():
        k = R.choice(list(W.ORDERS))
        xs = W.ORDERS[k]
        i, j = sorted(R.sample(range(len(xs)), 2))
        small, big = xs[i], xs[j]
        c, s = W.comp(k)
        art = lambda w: ("An " if w[0] in "aeiou" else "A ") + w
        art2 = lambda w: ("an " if w[0] in "aeiou" else "a ") + w
        return item("Which word completes the sentence?<br>%s" % q("%s is ____ than %s." % (art(big), art2(small))), c, wr(k, c),
                    "Two things are compared, so use the comparative <b>%s</b>." % c)

    def m_which_fact():
        k = R.choice(list(W.ORDERS))
        xs = W.ORDERS[k]
        pick4 = sorted(R.sample(range(len(xs)), 4))
        c, s = W.comp(k)
        ans = xs[pick4[-1]]
        return item("Which one is the <b>%s</b>?" % s, ans, [xs[i] for i in pick4[:-1]], "Of these four, the %s is the %s." % (ans, s))

    def m_form(which):
        def f():
            a = R.choice(W.ADJ_ER + W.ADJ_Y + W.ADJ_E + W.ADJ_DBL + W.ADJ_MORE + list(W.ADJ_IRR)[:3])
            c, s = W.comp(a)
            want = c if which == "c" else s
            return item("What is the <b>%s</b> form of <b>%s</b>?" % ("comparative" if which == "c" else "superlative", a), want, wr(a, want),
                        "%s → %s → %s." % (a, c, s))
        return f

    sets = U.sets([
        ("Comparing two: -er", [(m_two, 10), (m_fact, 10)]),
        ("Comparing three or more: -est", [(m_most, 12), (m_which_fact, 8)]),
        ("Spelling rules", [(m_form("c"), 10), (m_form("s"), 10)]),
        ("More and most", [(m_form("c"), 6), (m_form("s"), 6), (m_most, 8)]),
        ("Mixed practice", [(m_two, 6), (m_most, 6), (m_fact, 5), (m_which_fact, 3)]),
    ])
    body = lesson(
        "<p>Adjectives and adverbs can <b>compare</b>.</p>"
        "<ul><li>Two things: add <b>-er</b> and use <i>than</i>. <i>A horse is taller than a cat.</i></li>"
        "<li>Three or more: add <b>-est</b> and use <i>the</i>. <i>The giraffe is the tallest animal here.</i></li>"
        "<li>Long words use <b>more</b> and <b>most</b>: more careful, most beautiful.</li>"
        "<li>Spelling: big → bigger (double the last letter), happy → happier (y to i), nice → nicer (just add -r).</li>"
        "<li>Irregular: good → better → best, bad → worse → worst.</li></ul>",
        [("This puzzle is ____ (easy) than that one.", ["Two puzzles: comparative.", "easy ends in y: change to i, add -er."], "easier"),
         ("That was the ____ (good) movie of the year.", ["Many movies: superlative.", "good is irregular."], "best")],
        ["Using <i>more</i> and <i>-er</i> together: <i>more taller</i>.", "Writing <i>gooder</i> or <i>baddest</i>.",
         "Using -est for only two things: <i>the tallest of the two</i>."])
    faq = [("What is a comparative adjective?", "A comparative compares two things. It usually ends in -er or uses more: taller, faster, more careful."),
           ("What is a superlative adjective?", "A superlative compares three or more things. It usually ends in -est or uses most: tallest, fastest, most careful."),
           ("When do you use more instead of -er?", "Use more and most with longer adjectives, like beautiful, careful and important.")]
    return dict(code="L.3.1g", std="Form and use comparative and superlative adjectives and adverbs, and choose between them depending on what is to be modified.",
                title="Comparative and Superlative Adjectives", short="Comparatives and superlatives",
                meta="Free Grade 3 comparative and superlative worksheets: taller and tallest, more and most, good, better, best. 100 practice questions with answers (Common Core L.3.1g).",
                kb="-er compares two, -est compares more", ks="taller than (two things), the tallest (three or more). Long words: more careful, most careful.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ conjunctions
CONJ = {
    "so": [("It was raining", "we played board games inside"), ("Ava was hungry", "she made a sandwich"), ("The road was icy", "Dad drove slowly"),
           ("I forgot my coat", "I borrowed my sister's jacket"), ("The baby was sleeping", "we whispered"), ("The bus was late", "we walked to school"),
           ("Leo practiced every day", "he played the song perfectly"), ("The lights went out", "we lit a candle"), ("The cookies were hot", "we waited for them to cool"),
           ("The store was closed", "we went home"), ("My shoes were muddy", "I left them outside"), ("The puppy was thirsty", "Omar filled its bowl"),
           ("It was very windy", "we flew our kites"), ("Zoe wanted to grow tall sunflowers", "she watered them every day"), ("The bridge was closed", "we took a different road")],
    "but": [("I wanted to play outside", "it was raining"), ("The soup smelled good", "it was too hot to eat"), ("Sam studied hard", "he still missed one word"),
            ("The hill was steep", "we made it to the top"), ("Mia likes cats", "her brother likes dogs"), ("The box was big", "it was not heavy"),
            ("We looked everywhere", "we could not find the key"), ("The movie was long", "it was very exciting"), ("I like pizza", "I do not like olives"),
            ("The water was cold", "we swam anyway"), ("Our team played well", "we lost the game"), ("The shirt was pretty", "it was too small"),
            ("Owen is the youngest", "he is the tallest"), ("The test was hard", "everyone passed it"), ("The park is close", "it is always crowded")],
    "or": [("We can walk to the park", "we can ride our bikes"), ("You can have an apple", "you can have a banana"), ("We can paint the fence white", "we can paint it blue"),
           ("We can read a book", "we can play a game"), ("We can eat inside", "we can have a picnic"), ("You can wear the red hat", "you can wear the green one"),
           ("We could bake cookies", "we could make muffins"), ("Grandma will visit on Friday", "she will visit on Saturday"), ("You can borrow my red pen", "you can use a pencil"),
           ("We can take the bus", "Dad can drive us"), ("Hurry up", "you will miss the bus"), ("Wear your boots", "your feet will get wet")],
    "because": [("We stayed inside", "it was raining"), ("Ava made a sandwich", "she was hungry"), ("Dad drove slowly", "the road was icy"),
                ("We whispered", "the baby was sleeping"), ("The plant died", "nobody watered it"), ("Nora wore a coat", "it was cold outside"),
                ("The class cheered", "they won the contest"), ("I went to bed early", "I was very tired"), ("The dog barked", "it heard a noise"),
                ("We cleaned the beach", "it was covered in trash"), ("Kai smiled", "he got a letter from his cousin"), ("The ice melted", "the sun was hot"),
                ("The game was canceled", "there was a storm"), ("Ella brought an umbrella", "the sky was gray"), ("The library was quiet", "people were reading")],
    "and": [("Maya plays the piano", "her brother plays the drums"), ("We ate lunch", "then we went swimming"), ("The sun came out", "the snow began to melt"),
            ("I set the table", "Dad cooked dinner"), ("The bell rang", "the students lined up"), ("The wind blew", "the leaves fell"),
            ("Leo fed the cat", "Ava walked the dog"), ("We planted seeds", "we watered them"), ("The music started", "everyone began to dance"),
            ("Mom made pancakes", "I poured the juice"), ("The lights dimmed", "the show began"), ("Grandpa told a joke", "we all laughed")],
}


def u_conjunctions(U, P):
    R = U.R
    ALL = ["and", "but", "or", "so", "because"]

    def m_pick(c):
        def f():
            a, b = R.choice(CONJ[c])
            sep = "" if c == "because" else ","
            others = [x for x in ALL if x != c]
            if c == "so":
                others = [x for x in others if x != "and"]
            if c == "because":
                others = [x for x in others if x not in ("and",)]
            if c == "and":
                others = [x for x in others if x not in ("so",)]
            return item("Which conjunction best completes the sentence?<br>%s" % q("%s%s ____ %s." % (a, sep, b)), c, R.sample(others, 3),
                        "<b>%s</b> %s." % (c, {"so": "tells the result", "but": "shows a difference or surprise", "or": "gives a choice",
                                                "because": "tells the reason", "and": "adds another idea"}[c]))
        return f

    def m_compound():
        c = R.choice(["so", "but", "or", "and"])
        a, b = R.choice(CONJ[c])
        good = "%s, %s %s." % (a, c, b)
        bad = ["%s %s, %s." % (a, c, b), "%s, %s, %s." % (a, c, b), "%s. %s %s." % (a, cap(c), b)]
        return item("Which compound sentence is punctuated correctly?", good, bad,
                    "In a compound sentence, put a comma <b>before</b> the conjunction: <i>%s</i>" % good)

    def m_is_compound():
        c = R.choice(["so", "but", "and"])
        a, b = R.choice(CONJ[c])
        good = "%s, %s %s." % (a, c, b)
        simple = [x for x in ["The puppy chased its tail.", "We ate lunch on the porch.", "My sister and I walked to the store.",
                              "The tall tree swayed in the wind.", "Grandma baked bread and muffins.", "The kids ran and jumped in the leaves.",
                              "After school, Leo read a book.", "The red bird sang a song."]]
        return item("Which one is a <b>compound sentence</b>?", good, R.sample(simple, 3),
                    "A compound sentence joins two complete sentences with a comma and a conjunction: <i>%s</i>" % good)

    def m_reason():
        a, b = R.choice(CONJ["because"])
        return item("Read the sentence. What is the <b>reason</b>?<br>%s" % q("%s because %s." % (a, b)), cap(b) + ".",
                    [cap(a) + "."] + [cap(x[1]) + "." for x in R.sample([y for y in CONJ["because"] if y[1] != b], 2)],
                    "The part after <b>because</b> tells the reason: %s." % b)

    sets = U.sets([
        ("And, but, or", [(m_pick("and"), 6), (m_pick("but"), 8), (m_pick("or"), 6)]),
        ("So and because", [(m_pick("so"), 10), (m_pick("because"), 10)]),
        ("Compound sentences", [(m_compound, 12), (m_is_compound, 8)]),
        ("Reasons and results", [(m_reason, 10), (m_pick("so"), 4), (m_pick("because"), 4)]),
        ("Mixed practice", [(m_pick("but"), 5), (m_pick("or"), 4), (m_compound, 6), (m_is_compound, 5)]),
    ])
    body = lesson(
        "<p>A <b>conjunction</b> joins words or sentences.</p>"
        "<ul><li><b>and</b> adds: <i>I set the table, and Dad cooked.</i></li><li><b>but</b> shows a difference: <i>The hill was steep, but we made it.</i></li>"
        "<li><b>or</b> gives a choice: <i>We can walk, or we can ride.</i></li><li><b>so</b> tells a result: <i>It rained, so we stayed in.</i></li>"
        "<li><b>because</b> tells a reason: <i>We stayed in because it rained.</i></li></ul>"
        "<p>A <b>compound sentence</b> is two sentences joined with a comma and <i>and, but, or, so</i>.</p>",
        [("The store was closed, ____ we went home.", ["The second part is what happened as a result.", "Result → so."], "so"),
         ("Join: <i>The water was cold. We swam anyway.</i>", ["The ideas are different (surprise).", "Comma + but."], "The water was cold, but we swam anyway.")],
        ["Putting the comma after the conjunction: <i>It rained so, we stayed in.</i>", "Mixing up so (result) and because (reason).",
         "Joining two sentences with only a comma: <i>It rained, we stayed in.</i>"])
    faq = [("What are coordinating conjunctions?", "The most common ones are and, but, or and so (also for, nor, yet). They join two equal parts."),
           ("What is a subordinating conjunction?", "It starts a part that cannot stand alone, like because, when, if, after and before: because it rained."),
           ("Where does the comma go in a compound sentence?", "Before the conjunction: We were tired, so we went to bed.")]
    return dict(code="L.3.1h, L.3.1i", std="Use coordinating and subordinating conjunctions. Produce simple, compound, and complex sentences.",
                title="Conjunctions and Compound Sentences", short="Conjunctions",
                meta="Free Grade 3 conjunctions worksheets: and, but, or, so and because, and how to punctuate compound sentences. 100 questions with answers (Common Core L.3.1h).",
                kb="Conjunctions join ideas", ks="and adds, but contrasts, or gives a choice, so tells a result, because tells a reason.",
                body=body, faq=faq, sets=sets)


UNITS = [("parts-of-speech", 1, u_parts_of_speech), ("plural-nouns", 2, u_plural_nouns), ("abstract-nouns", 3, u_abstract_nouns),
         ("irregular-verbs", 4, u_irregular_verbs), ("verb-tenses", 5, u_verb_tenses), ("subject-verb-agreement", 6, u_agreement),
         ("comparative-and-superlative", 7, u_comparatives), ("conjunctions", 8, u_conjunctions)]
