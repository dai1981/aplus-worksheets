# -*- coding: utf-8 -*-
"""US ELA Grade 1 – phonics (RF.1.3), word parts and categories (L.1.4c, L.1.5) and reading (RL.1.3, RI.1.5). All texts written for this site."""
from ela_common import item, lesson, q, cap
import ela_words as W

PAS = "<span class='pas'>%s</span>"

# ------------------------------------------------------------ short and long vowels (RF.1.3b, c)
# (short word, long word with silent e)
PAIRS = [("cap", "cape", "a"), ("tap", "tape", "a"), ("hat", "hate", "a"), ("can", "cane", "a"), ("man", "mane", "a"), ("mad", "made", "a"),
         ("plan", "plane", "a"), ("at", "ate", "a"), ("kit", "kite", "i"), ("pin", "pine", "i"), ("rid", "ride", "i"), ("bit", "bite", "i"),
         ("dim", "dime", "i"), ("fin", "fine", "i"), ("rip", "ripe", "i"), ("slid", "slide", "i"), ("hop", "hope", "o"), ("not", "note", "o"),
         ("rob", "robe", "o"), ("glob", "globe", "o"), ("cod", "code", "o"), ("cub", "cube", "u"), ("tub", "tube", "u"), ("cut", "cute", "u"),
         ("us", "use", "u")]
LONG_TEAM = {"a": ["rain", "play", "train", "day", "snail", "tray"], "e": ["feet", "tree", "seed", "bee", "sheep", "leaf", "team"],
             "i": ["night", "light", "pie", "fly", "high"], "o": ["boat", "coat", "road", "snow", "toe", "soap"], "u": ["blue", "glue", "true", "flute"]}
SHORT = {"a": ["cat", "bag", "map", "hat", "jam", "fan", "ham", "pan", "ant"], "e": ["bed", "pet", "ten", "hen", "web", "leg", "net", "red", "egg"],
         "i": ["pig", "fish", "lip", "six", "bib", "hill", "zip", "pin"], "o": ["dog", "box", "pot", "fox", "mop", "top", "log", "sock"],
         "u": ["bug", "sun", "cup", "duck", "bus", "nut", "mud", "rug"]}
LONGW = {v: [l for s, l, x in PAIRS if x == v] + LONG_TEAM[v] for v in "aeiou"}
KEYW = {"a": "cake", "e": "feet", "i": "kite", "o": "bone", "u": "cube"}
KEYS = {"a": "cat", "e": "bed", "i": "pig", "o": "dog", "u": "bug"}
SENT = {"cap": "I wore a red ____ on my head.", "cape": "The hero wore a long red ____.", "tap": "Turn on the water ____.", "tape": "Fix the paper with ____.",
        "kit": "The doctor has a first aid ____.", "kite": "I flew a ____ in the wind.", "pin": "Stick the note on with a ____.", "pine": "A ____ tree has needles.",
        "hop": "Frogs can ____.", "hope": "I ____ it is sunny tomorrow.", "not": "I am ____ cold.", "note": "Mom left me a ____.",
        "cub": "A baby bear is a ____.", "cube": "Put an ice ____ in my drink.", "tub": "I took a bath in the ____.", "tube": "Squeeze the ____ of toothpaste.",
        "cut": "Mom ____ the cake.", "cute": "The puppy is so ____.", "man": "The ____ fixed the car.", "mane": "The lion has a big ____.",
        "rid": "We got ____ of the old box.", "ride": "I like to ____ my bike.", "bit": "I ate a ____ of cake.", "bite": "Take a ____ of the apple.",
        "fin": "A fish has a ____.", "fine": "I am ____, thank you.", "rip": "Do not ____ the paper.", "ripe": "The banana is ____ and yellow.",
        "plan": "We have a ____ for the trip.", "plane": "The ____ flew over the clouds.", "can": "I ____ jump high.", "cane": "Grandpa walks with a ____.",
        "mad": "Ben was ____ when his toy broke.", "made": "I ____ a card for Dad.", "rob": "The fox tried to ____ the hens.", "robe": "I wear a soft ____ after my bath.",
        "slid": "I ____ down the slide.", "slide": "Let's go down the ____!", "dim": "The light is ____.", "dime": "A ____ is worth ten cents."}


def u_vowels(U, P):
    R = U.R

    def m_long():
        v = R.choice("aeiou")
        a = R.choice(LONGW[v])
        wr = R.sample(SHORT[v], 3)
        return item("Which word has the <b>long %s</b> sound, like in <i>%s</i>?" % (v, KEYW[v]), a, wr,
                    "<b>%s</b> says the name of the letter %s. The others have the short %s sound, like in <i>%s</i>." % (a, v, v, KEYS[v]))

    def m_short():
        v = R.choice("aeiou")
        a = R.choice(SHORT[v])
        wr = R.sample(LONGW[v], 3)
        return item("Which word has the <b>short %s</b> sound, like in <i>%s</i>?" % (v, KEYS[v]), a, wr,
                    "<b>%s</b> has the short %s sound. The others say the letter’s name (long %s)." % (a, v, v))

    def m_sound():
        v = R.choice("aeiou")
        if R.random() < 0.5:
            w, ans = R.choice(SHORT[v]), "short %s" % v
        else:
            w, ans = R.choice(LONGW[v]), "long %s" % v
        o = R.choice([x for x in "aeiou" if x != v])
        wr = [("long %s" if ans.startswith("short") else "short %s") % v, "short %s" % o, "long %s" % o]
        return item("What vowel sound do you hear in <b>%s</b>?" % w, ans, wr, "<b>%s</b> has the %s sound." % (w, ans))

    def m_e():
        s, l, v = R.choice(PAIRS)
        o = R.sample([x for x in PAIRS if x[0] != s], 2)
        return item("Add a silent <b>e</b> to <b>%s</b>. What new word do you make?" % s, l, [s + "s", o[0][1], o[1][1]],
                    "<b>%s</b> + e = <b>%s</b>. The silent e makes the vowel say its name." % (s, l))

    def m_fit():
        s, l, v = R.choice([x for x in PAIRS if x[0] in SENT and x[1] in SENT])
        w = R.choice([s, l])
        other = l if w == s else s
        o = R.sample([x[R.randint(0, 1)] for x in PAIRS if x[0] != s], 2)
        return item("Which word fits?<br>%s" % q(SENT[w]), w, [other] + o, "<b>%s</b> makes sense here. <b>%s</b> is a different word." % (w, other))

    sets = U.sets([
        ("Short vowel sounds", [(m_short, 20)]),
        ("Long vowel sounds", [(m_long, 20)]),
        ("Silent e", [(m_e, 20)]),
        ("Short or long?", [(m_sound, 20)]),
        ("Which word fits?", [(m_fit, 20)]),
    ])
    body = lesson(
        "<p>The vowels are <b>a, e, i, o, u</b>.</p>"
        "<ul><li><b>Short</b> vowel: <i>cat, bed, pig, dog, bug</i></li><li><b>Long</b> vowel says its name: <i>cake, feet, kite, bone, cube</i></li></ul>"
        "<p>A <b>silent e</b> at the end makes the vowel long: <i>cap → cape</i>, <i>kit → kite</i>. Two vowels together often make a long sound too: <i>rain, boat, feet</i>.</p>",
        [("hop + e", ["The e is silent.", "The o says its name."], "hope"), ("Is the a in rain long or short?", ["ai says a."], "long a")],
        ["Saying the silent e out loud.", "Mixing up words like tub and tube, cub and cube."])
    faq = [("What is a long vowel?", "A vowel that says its own name, like the a in cake or the i in kite."),
           ("What does silent e do?", "It makes the vowel before it long: tap → tape."),
           ("What is a short vowel?", "A vowel sound like the a in cat, e in bed, i in pig, o in dog and u in bug.")]
    return dict(code="RF.1.3b, RF.1.3c", std="Decode regularly spelled one-syllable words. Know final -e and common vowel team conventions for representing long vowel sounds.",
                title="Short and Long Vowels", short="Short and long vowels",
                meta="Free Grade 1 phonics worksheets on short and long vowels and silent e: cap/cape, kit/kite, hop/hope. 100 questions with answers (Common Core RF.1.3).",
                kb="cap → cape, kit → kite", ks="A silent e at the end makes the vowel say its name.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ consonant digraphs (RF.1.3a)
DG = [("ship", "sh", "a big boat"), ("shell", "sh", "a sea animal’s hard home"), ("shop", "sh", "a store"), ("fish", "sh", "it swims"),
      ("dish", "sh", "a plate or bowl"), ("brush", "sh", "you use it on your hair"), ("sheep", "sh", "a farm animal with wool"), ("shoe", "sh", "you wear it on your foot"),
      ("chin", "ch", "it is under your mouth"), ("chick", "ch", "a baby hen"), ("lunch", "ch", "a meal in the middle of the day"), ("bench", "ch", "a long seat"),
      ("cheese", "ch", "a food made from milk"), ("chair", "ch", "you sit on it"), ("peach", "ch", "a soft fuzzy fruit"), ("chop", "ch", "to cut with an ax"),
      ("thumb", "th", "a short thick finger"), ("bath", "th", "you wash in it"), ("three", "th", "the number after two"), ("teeth", "th", "you bite with them"),
      ("moth", "th", "a bug like a butterfly"), ("think", "th", "to use your brain"), ("path", "th", "a trail to walk on"), ("thin", "th", "not thick"),
      ("whale", "wh", "a huge sea animal"), ("wheel", "wh", "a round part of a bike"), ("white", "wh", "the color of snow"), ("whisker", "wh", "a long hair on a cat’s face"),
      ("duck", "ck", "a bird that quacks"), ("sock", "ck", "you wear it on your foot"), ("clock", "ck", "it tells the time"), ("truck", "ck", "a big car for carrying things"),
      ("kick", "ck", "to hit with your foot"), ("rock", "ck", "a hard stone"), ("ring", "ng", "you wear it on your finger"), ("king", "ng", "a man who rules"),
      ("swing", "ng", "you ride it at the park"), ("wing", "ng", "a bird uses it to fly")]
DGS = ["sh", "ch", "th", "wh", "ck", "ng"]


def blank(w, d):
    i = w.index(d)
    return w[:i] + "__" + w[i + 2:]


def u_digraphs(U, P):
    R = U.R

    def m_fill():
        w, d, clue = R.choice(DG)
        b = blank(w, d)
        wr = [x for x in DGS if x != d]
        R.shuffle(wr)
        return item("Which letters complete the word? <b>%s</b> (%s)" % (b, clue), d, wr[:3], "<b>%s</b> + <b>%s</b> → <b>%s</b>." % (b.replace("__", ""), d, w))

    def m_which():
        d = R.choice(DGS)
        a = R.choice([x[0] for x in DG if x[1] == d])
        wr = R.sample([x[0] for x in DG if x[1] != d and d not in x[0]], 3)
        return item("Which word has <b>%s</b> in it?" % d, a, wr, "<b>%s</b> has the letters <b>%s</b>." % (a, d))

    def m_begin():
        d = R.choice(["sh", "ch", "th", "wh"])
        st = [x[0] for x in DG if x[0].startswith(d)]
        k, a = R.sample(st, 2)
        wr = R.sample([x[0] for x in DG if not x[0].startswith(d) and x[0][:2] in DGS], 3)
        return item("Which word begins with the same sound as <b>%s</b>?" % k, a, wr, "<b>%s</b> and <b>%s</b> both begin with <b>%s</b>." % (k, a, d))

    def m_end():
        d = R.choice(["sh", "ch", "th", "ck", "ng"])
        st = [x[0] for x in DG if x[0].endswith(d)]
        k, a = R.sample(st, 2)
        wr = R.sample([x[0] for x in DG if not x[0].endswith(d) and x[0][-2:] in DGS], 3)
        return item("Which word ends with the same sound as <b>%s</b>?" % k, a, wr, "<b>%s</b> and <b>%s</b> both end with <b>%s</b>." % (k, a, d))

    def m_clue():
        w, d, clue = R.choice(DG)
        wr = R.sample([x[0] for x in DG if x[0] != w and x[1] == d] or [x[0] for x in DG if x[0] != w], 3)
        return item("Which word means <i>%s</i>?" % clue, w, wr, "<b>%s</b> is %s." % (w, clue))

    sets = U.sets([
        ("Fill in the letters", [(m_fill, 20)]),
        ("Find the word", [(m_which, 20)]),
        ("Same first sound", [(m_begin, 20)]),
        ("Same last sound", [(m_end, 20)]),
        ("Mixed practice", [(m_clue, 10), (m_fill, 10)]),
    ])
    body = lesson(
        "<p>Some letter pairs make <b>one sound</b>. They are called <b>digraphs</b>.</p>"
        "<ul><li><b>sh</b>: ship, fish</li><li><b>ch</b>: chin, lunch</li><li><b>th</b>: thumb, bath</li><li><b>wh</b>: whale, wheel</li>"
        "<li><b>ck</b>: duck, sock</li><li><b>ng</b>: ring, king</li></ul>",
        [("fi__ (it swims)", ["fish"], "sh"), ("Which word begins like chin: chair or ship?", ["chin and chair start with ch."], "chair")],
        ["Saying the two letters as two sounds: s-h. Say them as one sound: sh.", "Mixing up ch and sh."])
    faq = [("What is a digraph?", "Two letters that make one sound, like sh, ch, th, wh, ck and ng."),
           ("Where does ck go?", "At the end of a short word after a short vowel: duck, sock, back."),
           ("Is th one sound?", "Yes. Put your tongue between your teeth: thumb, bath.")]
    return dict(code="RF.1.3a", std="Know the spelling-sound correspondences for common consonant digraphs.", title="Consonant Digraphs", short="Consonant digraphs",
                meta="Free Grade 1 phonics worksheets on consonant digraphs sh, ch, th, wh, ck and ng. 100 questions with answers (Common Core RF.1.3a).",
                kb="sh · ch · th · wh · ck", ks="Two letters, one sound: ship, chin, thumb, whale, duck.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ word endings -s, -ed, -ing (L.1.4b, c)
EV = {"jump": "on the bed", "walk": "to the park", "play": "with blocks", "help": "Dad", "look": "at the moon", "kick": "the ball", "pull": "the wagon",
      "cook": "dinner", "paint": "a picture", "climb": "the tree", "rest": "on the couch", "lick": "the ice pop", "pick": "flowers", "spill": "the milk",
      "fill": "the cup", "melt": "in the sun", "call": "Grandma", "push": "the cart", "wish": "for snow", "laugh": "at the joke", "yell": "for help",
      "smell": "the roses", "rock": "the baby", "lift": "the box", "plant": "seeds"}
NOS = {"melt"}


def u_endings(U, P):
    R = U.R
    vs = sorted(EV)

    def m_root():
        v = R.choice(vs)
        e = R.choice(["s", "ed", "ing"])
        w = {"s": W.third(v), "ed": W.past(v), "ing": W.ing(v)}[e]
        wr = list(dict.fromkeys(x for x in [w[:len(v) - 1], "-" + e, w] if x != v))
        if len(wr) < 3:
            return None
        return item("What is the root word in <b>%s</b>?" % w, v, wr, "Take off the ending <b>-%s</b>. The root word is <b>%s</b>." % (e, v))

    def m_meaning():
        v = R.choice(vs)
        e = R.choice(["ed", "ing"])
        w = W.past(v) if e == "ed" else W.ing(v)
        ans = "it already happened" if e == "ed" else "it is happening now"
        return item("What does the ending in <b>%s</b> tell you?" % w, ans,
                    [x for x in ("it already happened", "it is happening now", "it will happen", "there are many") if x != ans],
                    "<b>-%s</b> means %s." % (e, ans))

    def m_ing():
        v = R.choice([x for x in vs if x not in NOS])
        n = P.next()[0]
        s_ = "Look! %s is ____ %s." % (n, EV[v])
        return item("Which word fits?<br>%s" % q(s_), W.ing(v), [v, W.past(v), W.third(v)], "After <b>is</b>, add <b>-ing</b>: <b>%s</b>." % W.ing(v))

    def m_ed():
        v = R.choice([x for x in vs if x not in NOS])
        n = P.next()[0]
        s_ = "Yesterday %s ____ %s." % (n, EV[v])
        return item("Which word fits?<br>%s" % q(s_), W.past(v), [v, W.ing(v), W.third(v)], "<b>Yesterday</b> means the past, so add <b>-ed</b>: <b>%s</b>." % W.past(v))

    def m_s():
        v = R.choice([x for x in vs if x not in NOS])
        n = P.next()[0]
        s_ = "Every day %s ____ %s." % (n, EV[v])
        return item("Which word fits?<br>%s" % q(s_), W.third(v), [v, W.ing(v), W.past(v)], "One person, every day: add <b>-s</b>: <b>%s</b>." % W.third(v))

    def m_add():
        v = R.choice(vs)
        e = R.choice(["ed", "ing"])
        w = W.past(v) if e == "ed" else W.ing(v)
        wr = [v + e[0], v + e + e[-1], v + "-" + e] if e == "ed" else [v + "in", v + "ign", v + "-ing"]
        return item("Add <b>-%s</b> to <b>%s</b>." % (e, v), w, wr, "<b>%s</b> + %s = <b>%s</b>." % (v, e, w))

    sets = U.sets([
        ("Find the root word", [(m_root, 20)]),
        ("Add an ending", [(m_add, 20)]),
        ("-ed and -ing", [(m_ed, 10), (m_ing, 10)]),
        ("What does the ending mean?", [(m_meaning, 14), (m_s, 6)]),
        ("Mixed practice", [(m_s, 8), (m_ing, 6), (m_ed, 6)]),
    ])
    body = lesson(
        "<p>A <b>root word</b> is the main word: <i>jump</i>. An <b>ending</b> changes it a little.</p>"
        "<ul><li><b>-s</b>: one person, now or every day: <i>Mia jumps.</i></li><li><b>-ed</b>: it already happened: <i>Mia jumped.</i></li>"
        "<li><b>-ing</b>: it is happening now: <i>Mia is jumping.</i></li></ul>",
        [("What is the root word in looking?", ["Take off -ing."], "look"), ("Yesterday Sam ____ the ball. (kick)", ["Yesterday is the past."], "kicked")],
        ["Forgetting -ing after is: She is jump.", "Leaving off -ed for the past: Yesterday I walk."])
    faq = [("What is a root word?", "The main part of a word before an ending is added. Play is the root of playing."),
           ("What does -ed mean?", "It shows the action already happened."),
           ("What does -ing mean?", "It shows the action is happening now, as in is playing.")]
    return dict(code="L.1.4b, L.1.4c", std="Use frequently occurring affixes as a clue to the meaning of a word. Identify frequently occurring root words (e.g., look) and their inflectional forms (e.g., looks, looked, looking).",
                title="Word Endings -s, -ed, -ing", short="Word endings",
                meta="Free Grade 1 worksheets on root words and the endings -s, -ed and -ing: look, looks, looked, looking. 100 questions with answers (Common Core L.1.4c).",
                kb="look · looks · looked · looking", ks="-ed: it already happened. -ing: it is happening now.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ sorting words into categories (L.1.5a, b)
CATS = {"fruit": ["apple", "banana", "grape", "pear", "plum", "orange", "peach", "cherry"],
        "animal": ["cow", "horse", "lion", "bear", "goat", "zebra", "rabbit", "tiger"],
        "color": ["red", "blue", "green", "yellow", "purple", "pink", "brown", "black"],
        "shape": ["circle", "square", "triangle", "oval", "star", "heart", "rectangle", "diamond"],
        "vehicle": ["car", "bus", "truck", "train", "boat", "plane", "bike", "van"],
        "clothing": ["shirt", "sock", "coat", "hat", "dress", "boot", "scarf", "mitten"],
        "body part": ["hand", "foot", "nose", "ear", "knee", "elbow", "chin", "leg"],
        "furniture": ["bed", "chair", "table", "couch", "desk", "lamp", "shelf", "stool"],
        "drink": ["milk", "juice", "water", "tea", "cocoa", "lemonade"],
        "bug": ["ant", "bee", "fly", "beetle", "moth", "ladybug", "cricket", "wasp"],
        "weather": ["rain", "snow", "wind", "fog", "hail", "sunshine"],
        "toy": ["ball", "kite", "doll", "yo-yo", "puzzle", "top", "teddy bear", "jump rope"]}
DEF = [("duck", "bird", "that swims and quacks", ["owl", "eagle", "robin"]), ("owl", "bird", "that hoots at night", ["duck", "robin", "parrot"]),
       ("banana", "fruit", "that is long and yellow", ["grape", "cherry", "plum"]), ("lemon", "fruit", "that is yellow and sour", ["banana", "cherry", "grape"]),
       ("grape", "fruit", "that is small and grows in bunches", ["banana", "peach", "lemon"]), ("tiger", "animal", "with orange fur and black stripes", ["lion", "bear", "cow"]),
       ("zebra", "animal", "with black and white stripes", ["lion", "bear", "goat"]), ("giraffe", "animal", "with a very long neck", ["zebra", "lion", "goat"]),
       ("bus", "vehicle", "that carries many people to school", ["bike", "boat", "plane"]), ("plane", "vehicle", "that flies in the sky", ["bus", "car", "train"]),
       ("boat", "vehicle", "that floats on water", ["bus", "plane", "truck"]), ("bike", "vehicle", "with two wheels and pedals", ["bus", "plane", "boat"]),
       ("mitten", "piece of clothing", "that keeps your hand warm", ["sock", "hat", "scarf"]), ("hat", "piece of clothing", "you wear on your head", ["sock", "mitten", "boot"]),
       ("sock", "piece of clothing", "you wear on your foot", ["hat", "scarf", "mitten"]), ("scarf", "piece of clothing", "you wrap around your neck", ["sock", "boot", "mitten"]),
       ("bee", "bug", "that buzzes and makes honey", ["ant", "moth", "fly"]), ("ladybug", "bug", "that is red with black spots", ["ant", "moth", "bee"]),
       ("bed", "piece of furniture", "you sleep on", ["chair", "lamp", "desk"]), ("lamp", "piece of furniture", "that gives light", ["bed", "chair", "couch"]),
       ("chair", "piece of furniture", "you sit on", ["bed", "lamp", "shelf"]), ("milk", "drink", "that comes from cows", ["juice", "lemonade", "tea"]),
       ("lemonade", "drink", "made from lemons", ["milk", "cocoa", "water"]), ("snow", "kind of weather", "that is cold and white", ["rain", "wind", "fog"]),
       ("rain", "kind of weather", "made of drops of water", ["snow", "wind", "sunshine"]), ("kite", "toy", "that flies in the wind", ["doll", "puzzle", "top"]),
       ("puzzle", "toy", "with pieces that fit together", ["kite", "ball", "yo-yo"]), ("triangle", "shape", "with three sides", ["square", "circle", "oval"]),
       ("square", "shape", "with four sides that are the same", ["triangle", "circle", "oval"]), ("circle", "shape", "that is round", ["square", "triangle", "star"])]


def u_categories(U, P):
    R = U.R
    cats = sorted(CATS)

    def m_odd():
        c = R.choice(cats)
        ins = R.sample(CATS[c], 3)
        out = R.choice(CATS[R.choice([x for x in cats if x != c])])
        return item("Which word does <b>not</b> belong with the others?<br>%s" % q(", ".join(sorted(ins + [out]))), out, ins,
                    "%s are all %s words. <b>%s</b> is not." % (cap(", ".join(ins)), c, out))

    def m_cat():
        c = R.choice(cats)
        w = R.choice(CATS[c])
        return item("What group does <b>%s</b> belong to?" % w, c, R.sample([x for x in cats if x != c], 3), "<b>%s</b> is a kind of %s." % (w, c))

    def m_which():
        c = R.choice(cats)
        w = R.choice(CATS[c])
        wr = [R.choice(CATS[x]) for x in R.sample([x for x in cats if x != c], 3)]
        return item("Which one is a kind of <b>%s</b>?" % c, w, wr, "<b>%s</b> is a %s." % (w, c))

    def m_name():
        c = R.choice(cats)
        ws = R.sample(CATS[c], 3)
        return item("What is a good name for this group?<br>%s" % q(", ".join(ws)), c + "s" if c not in ("clothing", "furniture", "weather") else c,
                    [x + "s" if x not in ("clothing", "furniture", "weather") else x for x in R.sample([y for y in cats if y != c], 3)],
                    "%s are all kinds of %s." % (cap(", ".join(ws)), c))

    def m_def():
        w, c, attr, wr = R.choice(DEF)
        return item("Which word fits? A ____ is a %s %s." % (c, attr), w, wr, "A <b>%s</b> is a %s %s." % (w, c, attr))

    sets = U.sets([
        ("Which one does not belong?", [(m_odd, 20)]),
        ("Name the group", [(m_cat, 12), (m_name, 8)]),
        ("Find a kind of…", [(m_which, 20)]),
        ("Tell what it is", [(m_def, 20)]),
        ("Mixed practice", [(m_odd, 8), (m_def, 6), (m_name, 6)]),
    ])
    body = lesson(
        "<p>Words can be sorted into <b>groups</b> (categories).</p>"
        "<ul><li>Fruits: apple, pear, grape</li><li>Colors: red, blue, green</li><li>Vehicles: car, bus, train</li></ul>"
        "<p>To tell what something is, say its group and one special thing about it: <i>A duck is a <b>bird</b> that swims and quacks.</i></p>",
        [("cat, dog, pear, cow", ["cat, dog and cow are animals.", "pear is a fruit."], "pear"),
         ("A ____ is a vehicle that flies in the sky.", ["vehicle = the group", "flies = the special thing"], "plane")],
        ["Picking a word that fits a different group.", "Telling only the group (a bird) and not the special thing (that swims)."])
    faq = [("What is a category?", "A group of things that go together, like fruits, colors or animals."),
           ("How do I find the word that does not belong?", "Find the group most words fit in. The word that is not in it does not belong."),
           ("How do I define a word?", "Name its group and one special thing about it: A lemon is a fruit that is yellow and sour.")]
    return dict(code="L.1.5a, L.1.5b", std="Sort words into categories (e.g., colors, clothing) to gain a sense of the concepts the categories represent. Define words by category and by one or more key attributes (e.g., a duck is a bird that swims).",
                title="Sorting Words into Groups", short="Word categories",
                meta="Free Grade 1 vocabulary worksheets: sort words into categories and find the word that does not belong. 100 questions with answers (Common Core L.1.5a, L.1.5b).",
                kb="apple, pear, grape = fruits", ks="Words can be sorted into groups. A duck is a bird that swims.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ characters, setting, events (RL.1.3)
# (text, main character, [other characters], setting, [wrong settings], [events in order], feeling, [wrong feelings])
ST = [
    ("Lily went to the beach with her dad. She built a big sand castle. A wave knocked it down. Lily laughed and built a new one.",
     "Lily", ["Dad"], "the beach", ["the library", "a farm", "the classroom"], ["Lily built a sand castle.", "A wave knocked it down.", "Lily built a new one."], "happy", ["angry", "sleepy", "scared"]),
    ("Max could not find his cat, Pepper. He looked under the bed. He looked in the closet. At last he found Pepper asleep in the laundry basket.",
     "Max", ["Pepper"], "Max’s house", ["the zoo", "a pond", "the bus"], ["Max looked under the bed.", "He looked in the closet.", "He found Pepper in the basket."], "relieved", ["bored", "angry", "silly"]),
    ("It was the first day of school. Ana felt shy. A girl named Kim asked her to play. By lunch, Ana and Kim were friends.",
     "Ana", ["Kim"], "school", ["the beach", "a farm", "a store"], ["Ana felt shy.", "Kim asked her to play.", "They became friends."], "happy", ["sad", "angry", "scared"]),
    ("Grandpa and Ben went fishing at the lake. They waited and waited. Then Ben felt a tug. He pulled up a big fish!",
     "Ben", ["Grandpa"], "the lake", ["the city", "a desert", "the gym"], ["They went fishing.", "They waited.", "Ben pulled up a fish."], "excited", ["bored", "sleepy", "mad"]),
    ("A little duck got lost in the tall grass. She called and called. Her mother heard her and quacked back. The little duck ran to her.",
     "the little duck", ["her mother"], "the tall grass", ["a kitchen", "a train", "a school"], ["The duck got lost.", "She called for help.", "She ran to her mother."], "safe", ["lost", "angry", "silly"]),
    ("Sam wanted to win the race on field day. He ran as fast as he could. He tripped near the end but got up. He came in second and smiled.",
     "Sam", ["his class"], "field day at school", ["a bakery", "the moon", "a zoo"], ["Sam ran fast.", "He tripped.", "He came in second."], "proud", ["sad", "sleepy", "bored"]),
    ("Mia and Dad baked cookies in the kitchen. Mia added too much salt. The cookies tasted funny. They made a new batch together.",
     "Mia", ["Dad"], "the kitchen", ["a boat", "the park", "a cave"], ["They baked cookies.", "Mia added too much salt.", "They made a new batch."], "cheerful", ["scared", "lonely", "angry"]),
    ("On a snowy day, Leo and his sister made a snowman. They gave it a carrot nose. The sun came out and the snowman melted.",
     "Leo", ["his sister"], "a snowy yard", ["a sunny beach", "a library", "a bus"], ["They made a snowman.", "They gave it a nose.", "The snowman melted."], "a little sad", ["angry", "scared", "silly"]),
    ("Rosa’s tooth was loose. She wiggled it all day. At dinner, it fell out into her corn. Rosa put it under her pillow.",
     "Rosa", ["her family"], "Rosa’s home", ["a farm", "the zoo", "a pool"], ["Her tooth was loose.", "It fell out at dinner.", "She put it under her pillow."], "excited", ["bored", "angry", "scared"]),
    ("A bear woke up after a long winter sleep. He was very hungry. He walked to the river and caught a fish for breakfast.",
     "the bear", ["a fish"], "the woods and the river", ["a city", "a classroom", "a store"], ["The bear woke up.", "He was hungry.", "He caught a fish."], "full", ["cold", "scared", "lost"]),
    ("Eli’s kite got stuck in a tree at the park. He tugged the string. A gust of wind pulled it free, and it flew high again.",
     "Eli", ["no one else"], "the park", ["a kitchen", "a barn", "a library"], ["The kite got stuck.", "Eli tugged the string.", "The wind pulled it free."], "glad", ["angry", "sleepy", "scared"]),
    ("Zoe planted a seed in a cup. She gave it water and sun every day. After two weeks, a tiny green sprout came up.",
     "Zoe", ["no one else"], "Zoe’s window", ["the ocean", "a bus", "a gym"], ["Zoe planted a seed.", "She watered it every day.", "A sprout came up."], "proud", ["sad", "angry", "scared"]),
    ("The class went on a trip to the farm. They fed the goats. They rode in a wagon full of hay. On the bus home, everyone fell asleep.",
     "the class", ["the goats"], "the farm", ["a beach", "a store", "the moon"], ["They fed the goats.", "They rode in a wagon.", "They fell asleep on the bus."], "tired", ["angry", "scared", "lonely"]),
    ("Jack lost his red mitten in the snow. His friend Ava helped him look. Ava found it next to the slide. Jack said thank you.",
     "Jack", ["Ava"], "the playground", ["the kitchen", "a pool", "a store"], ["Jack lost his mitten.", "Ava helped him look.", "Ava found it."], "thankful", ["angry", "silly", "scared"]),
    ("A little turtle wanted to see the sea. He walked slowly across the sand. A crab showed him the way. At last he swam in the waves.",
     "the little turtle", ["a crab"], "the sandy beach", ["a forest", "a school", "a city"], ["The turtle walked across the sand.", "A crab showed him the way.", "He swam in the waves."], "happy", ["scared", "angry", "bored"]),
    ("Nora had a show at school. She was nervous before she sang. Then she saw her mom smile. Nora sang loud and clear.",
     "Nora", ["her mom"], "the school stage", ["a farm", "a beach", "a cave"], ["Nora was nervous.", "She saw her mom smile.", "She sang loud and clear."], "brave", ["sleepy", "angry", "bored"]),
    ("It rained all day. Omar could not play outside. He built a fort with blankets and pillows. He read books inside his fort.",
     "Omar", ["no one else"], "Omar’s living room", ["a soccer field", "a zoo", "a pond"], ["It rained.", "Omar built a fort.", "He read books inside."], "cozy", ["scared", "angry", "lost"]),
    ("A squirrel hid nuts all over the yard. When winter came, she forgot where they were. She dug and dug until she found one under the oak tree.",
     "the squirrel", ["no one else"], "the yard", ["a bus", "a store", "a pool"], ["The squirrel hid nuts.", "She forgot where they were.", "She found one under the tree."], "relieved", ["bored", "silly", "angry"]),
    ("Kai’s balloon floated away at the fair. He started to cry. A man selling balloons gave him a new blue one. Kai held the string tight.",
     "Kai", ["a man selling balloons"], "the fair", ["a library", "a farm", "a classroom"], ["The balloon floated away.", "Kai cried.", "A man gave him a new one."], "happy again", ["angry", "sleepy", "bored"]),
    ("Emma and her brother set up a lemonade stand. No one came at first. Then a neighbor stopped by, and then many more. They sold every cup.",
     "Emma", ["her brother", "a neighbor"], "the front yard", ["a cave", "the ocean", "a train"], ["They set up a stand.", "No one came at first.", "They sold every cup."], "proud", ["scared", "lonely", "angry"]),
]


def u_story(U, P):
    R = U.R

    def other_chars(s):
        return [x[1] for x in ST if x[1] != s[1]]

    def m_who():
        s = R.choice(ST)
        wr = [c for c in s[2] if c != "no one else"] + R.sample(other_chars(s), 3)
        wr = [cap(x) for x in wr if x.lower() != s[1].lower()][:3]
        return item("Read the story. Who is the main character?<br>%s" % PAS % s[0], cap(s[1]), wr, "The story is mostly about <b>%s</b>." % s[1])

    def m_where():
        s = R.choice(ST)
        return item("Read the story. Where does it happen (the setting)?<br>%s" % PAS % s[0], s[3], s[4], "The story takes place at <b>%s</b>." % s[3])

    def m_first():
        s = R.choice(ST)
        o = R.choice([x for x in ST if x != s])
        return item("Read the story. What happened <b>first</b>?<br>%s" % PAS % s[0], s[5][0], [s[5][1], s[5][2], o[5][0]],
                    "First: %s Next: %s Last: %s" % tuple(s[5]))

    def m_last():
        s = R.choice(ST)
        o = R.choice([x for x in ST if x != s])
        return item("Read the story. What happened at the <b>end</b>?<br>%s" % PAS % s[0], s[5][2], [s[5][0], s[5][1], o[5][2]],
                    "At the end: %s" % s[5][2])

    def m_feel():
        s = R.choice(ST)
        return item("Read the story. How does %s feel at the end?<br>%s" % (s[1], PAS % s[0]), s[6], s[7],
                    "Look at the end of the story: %s So %s feels <b>%s</b>." % (s[5][2], s[1], s[6]))

    sets = U.sets([
        ("Who is the main character?", [(m_who, 20)]),
        ("Where does it happen?", [(m_where, 20)]),
        ("What happened first?", [(m_first, 20)]),
        ("What happened at the end?", [(m_last, 20)]),
        ("How does the character feel?", [(m_feel, 20)]),
    ])
    body = lesson(
        "<p>Every story has <b>characters</b>, a <b>setting</b> and <b>events</b>.</p>"
        "<ul><li><b>Characters</b>: who is in the story. The main character is the one the story is mostly about.</li>"
        "<li><b>Setting</b>: where and when the story happens.</li><li><b>Events</b>: what happens first, next and last.</li></ul>",
        [("Lily built a sand castle at the beach. A wave knocked it down.", ["Who? Lily.", "Where? The beach."], "Lily, the beach"),
         ("What happened first?", ["Read the story from the start."], "Lily built a sand castle.")],
        ["Picking a character who is only in the story a little.", "Mixing up the order of events."])
    faq = [("What is a character?", "A person or animal in a story."),
           ("What is the setting?", "Where and when the story happens."),
           ("How do I find the main character?", "Ask who the story is mostly about.")]
    return dict(code="RL.1.3", std="Describe characters, settings, and major events in a story, using key details.", title="Characters, Setting and Events",
                short="Characters, setting and events",
                meta="Free Grade 1 reading worksheets: read short stories and find the characters, setting and events. 100 questions with answers (Common Core RL.1.3).",
                kb="Who? Where? What happened?", ks="Characters are who. The setting is where. Events are what happens.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ text features (RI.1.5)
FEAT = {"table of contents": "a list of the chapters and the pages where they start, at the front of the book",
        "glossary": "a list of hard words and what they mean, at the back of the book",
        "heading": "a title at the top of a part of the page that tells what that part is about",
        "caption": "words under a picture that tell about the picture",
        "label": "words with lines pointing to parts of a picture",
        "bold words": "dark, thick words that are important"}
TOPICS = [("Sharks", ["fin", "gills"], ["What Sharks Eat", "Shark Babies", "Where Sharks Live"]),
          ("Bees", ["hive", "pollen"], ["The Hive", "Making Honey", "Busy Workers"]),
          ("Frogs", ["tadpole", "webbed"], ["From Egg to Frog", "Frog Food", "Pond Homes"]),
          ("Plants", ["roots", "stem"], ["Seeds", "Roots and Stems", "Leaves and Light"]),
          ("Space", ["orbit", "planet"], ["The Sun", "The Moon", "The Planets"]),
          ("Weather", ["tornado", "drizzle"], ["Rain", "Snow", "Wind"]),
          ("Dinosaurs", ["fossil", "herbivore"], ["Big Dinosaurs", "Dinosaur Eggs", "Fossils"]),
          ("Penguins", ["flipper", "colony"], ["Life on the Ice", "Penguin Chicks", "Great Swimmers"])]


def toc(t, R):
    pages = sorted(R.sample(range(3, 24), 3))
    rows = "".join("<tr><td>%s</td><td>%d</td></tr>" % (c, p) for c, p in zip(t[2], pages))
    return "<table class='sn-table'><tr><th>Contents</th><th>Page</th></tr>%s</table>" % rows, pages


def u_text_features(U, P):
    R = U.R
    names = sorted(FEAT)

    def m_what():
        f = R.choice(names)
        return item("What is a <b>%s</b>?" % f, FEAT[f], [FEAT[x] for x in R.sample([x for x in names if x != f], 3)],
                    "A <b>%s</b> is %s." % (f, FEAT[f]))

    def m_use():
        t = R.choice(TOPICS)
        k = R.randint(0, 4)
        if k == 3 and t[0] in ("Space", "Weather"):
            return None
        w = R.choice(t[1])
        ch = R.choice(t[2])
        qs = [("You are reading a book about %s. You want to know what the word <i>%s</i> means. Where should you look?" % (t[0].lower(), w), "glossary"),
              ("You want to find the chapter called “%s” in a book about %s. Where should you look first?" % (ch, t[0].lower()), "table of contents"),
              ("A picture in a book about %s has words under it. What are those words called?" % t[0].lower(), "caption"),
              ("A picture of %s has lines pointing to its parts with words. What are those words called?" % ("a " + t[0][:-1].lower() if t[0].endswith("s") else t[0].lower()), "label"),
              ("At the top of a page in a book about %s it says “%s.” What is this called?" % (t[0].lower(), ch), "heading")][k]
        return item(qs[0], qs[1], R.sample([x for x in names if x != qs[1]], 3), "The <b>%s</b> is %s." % (qs[1], FEAT[qs[1]]))

    def m_toc():
        t = R.choice(TOPICS)
        tab, pages = toc(t, R)
        i = R.randint(0, 2)
        wr = [str(p) for j, p in enumerate(pages) if j != i] + [str(R.choice([x for x in range(2, 26) if x not in pages]))]
        return item("Look at the table of contents from a book about %s.%sOn what page does “%s” start?" % (t[0].lower(), tab, t[2][i]),
                    str(pages[i]), wr, "Find “%s” in the list and read the page number next to it: <b>%d</b>." % (t[2][i], pages[i]))

    def m_toc2():
        t = R.choice(TOPICS)
        tab, pages = toc(t, R)
        i = R.randint(0, 2)
        wr = [c for j, c in enumerate(t[2]) if j != i] + [R.choice(R.choice([x for x in TOPICS if x != t])[2])]
        return item("Look at the table of contents.%sWhich chapter starts on page %d?" % (tab, pages[i]), t[2][i], wr,
                    "Page %d is next to “%s.”" % (pages[i], t[2][i]))

    sets = U.sets([
        ("What is it?", [(m_what, 6), (m_use, 14)]),
        ("Where should you look?", [(m_use, 20)]),
        ("Table of contents", [(m_toc, 20)]),
        ("Find the chapter", [(m_toc2, 20)]),
        ("Mixed practice", [(m_use, 8), (m_toc, 6), (m_toc2, 6)]),
    ])
    body = lesson(
        "<p>Books that teach facts have <b>text features</b> that help you find information.</p>"
        "<ul><li><b>Table of contents</b>: chapters and page numbers, at the front</li><li><b>Glossary</b>: hard words and their meanings, at the back</li>"
        "<li><b>Heading</b>: tells what a part is about</li><li><b>Caption</b>: words under a picture</li><li><b>Label</b>: words that name parts of a picture</li>"
        "<li><b>Bold words</b>: dark, important words</li></ul>",
        [("What does tadpole mean?", ["Look in the glossary."], "glossary"), ("Where is the chapter “Pond Homes”?", ["Look in the table of contents."], "table of contents")],
        ["Looking in the table of contents for what a word means. Use the glossary.", "Mixing up captions and labels."])
    faq = [("What is a text feature?", "A part of a book that helps you find or understand information, like a heading or a glossary."),
           ("Where is the glossary?", "At the back of the book."),
           ("What is the difference between a caption and a label?", "A caption is a sentence under a picture. A label names one part of a picture.")]
    return dict(code="RI.1.5", std="Know and use various text features (e.g., headings, tables of contents, glossaries, electronic menus, icons) to locate key facts or information in a text.",
                title="Text Features", short="Text features",
                meta="Free Grade 1 worksheets on text features: table of contents, glossary, headings, captions and labels. 100 questions with answers (Common Core RI.1.5).",
                kb="Contents, glossary, captions", ks="Text features help you find facts in a book.",
                body=body, faq=faq, sets=sets)


UNITS = [("short-and-long-vowels", 11, u_vowels), ("consonant-digraphs", 12, u_digraphs), ("word-endings", 13, u_endings),
         ("word-categories", 14, u_categories), ("characters-setting-and-events", 15, u_story), ("text-features", 16, u_text_features)]
