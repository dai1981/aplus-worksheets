# -*- coding: utf-8 -*-
"""US ELA Kindergarten – letters and sounds (RF.K.1–3). Very short questions, many pictures. All words and sentences written for this site."""
from ela_common import item, item_cs, lesson, q, an
import sci_kids as K


def fig(svg):
    return "<div class='qfig'>%s</div>" % svg


ABC = "abcdefghijklmnopqrstuvwxyz"
# picture words (word -> icon)
PICW = {"sun": "sun", "cloud": "cloud", "tree": "tree", "seed": "seed", "leaf": "leaf", "bee": "bee", "bird": "bird", "frog": "frog",
        "fish": "fish", "duck": "duck", "flower": "flower", "apple": "apple", "ball": "ball", "cup": "cup", "rock": "rock", "spoon": "spoon",
        "house": "house", "umbrella": "umbrella", "coat": "coat", "hat": "hat", "moon": "moon", "star": "star", "drum": "drum", "bell": "bell",
        "nest": "nest", "egg": "egg", "worm": "worm", "cat": "cat", "dog": "dog", "bear": "bear", "rabbit": "rabbit", "sock": "sock",
        "mountain": "mountain", "mirror": "mirror", "butterfly": "butterfly", "cactus": "cactus"}
WORDS = sorted(PICW)


# ------------------------------------------------------------ uppercase and lowercase letters (RF.K.1b, d)
def u_letters(U, P):
    R = U.R

    def m_low():
        c = R.choice(ABC)
        wr = R.sample([x for x in ABC if x != c], 3)
        return item_cs("Which is the lowercase (small) letter for <b>%s</b>?" % c.upper(), c, wr, "<b>%s</b> and <b>%s</b> are the same letter." % (c.upper(), c))

    def m_up():
        c = R.choice(ABC)
        wr = [x.upper() for x in R.sample([x for x in ABC if x != c], 3)]
        return item_cs("Which is the uppercase (capital) letter for <b>%s</b>?" % c, c.upper(), wr, "<b>%s</b> and <b>%s</b> are the same letter." % (c, c.upper()))

    def m_cap():
        c = R.choice(ABC)
        wr = R.sample([x for x in ABC if x != c], 3)
        return item_cs("Which one is a <b>capital</b> letter?", c.upper(), wr, "<b>%s</b> is a capital (uppercase) letter." % c.upper())

    def m_after():
        i = R.randint(0, 24)
        c, n = ABC[i], ABC[i + 1]
        wr = R.sample([x.upper() for x in ABC if x not in (c, n)], 3)
        return item_cs("Which letter comes <b>after</b> %s?" % c.upper(), n.upper(), wr, "%s, <b>%s</b>." % (c.upper(), n.upper()))

    def m_before():
        i = R.randint(1, 25)
        c, b = ABC[i], ABC[i - 1]
        wr = R.sample([x.upper() for x in ABC if x not in (c, b)], 3)
        return item_cs("Which letter comes <b>before</b> %s?" % c.upper(), b.upper(), wr, "<b>%s</b>, %s." % (b.upper(), c.upper()))

    def m_missing():
        i = R.randint(1, 24)
        a, m, c = ABC[i - 1:i + 2]
        wr = R.sample([x.upper() for x in ABC if x not in (a, m, c)], 3)
        return item_cs("Which letter is missing? <b>%s, ___, %s</b>" % (a.upper(), c.upper()), m.upper(), wr, "%s, <b>%s</b>, %s." % (a.upper(), m.upper(), c.upper()))

    sets = U.sets([
        ("Capital to small", [(m_low, 20)]),
        ("Small to capital", [(m_up, 20)]),
        ("Find the capital letter", [(m_cap, 20)]),
        ("ABC order", [(m_after, 10), (m_before, 10)]),
        ("Missing letters", [(m_missing, 20)]),
    ])
    body = lesson(
        "<p>Every letter has two forms: a <b>capital</b> (uppercase) letter and a <b>small</b> (lowercase) letter.</p>"
        "<p><b>A a, B b, C c, D d</b> … Names and the first word of a sentence start with a capital letter.</p>",
        [("Which small letter goes with G?", ["G and g are the same letter."], "g"), ("What comes after M?", ["L, M, N"], "N")],
        ["Mixing up b and d, or p and q. Look at which way the round part faces.", "Mixing up the order of letters."])
    faq = [("How many letters are in the alphabet?", "There are 26 letters."),
           ("What is a capital letter?", "The big form of a letter, like A, B and C."),
           ("Which letters look alike?", "b and d, p and q, m and w. Look at which way they face.")]
    return dict(code="RF.K.1d", std="Recognize and name all upper- and lowercase letters of the alphabet.", title="Capital and Small Letters", short="Letters",
                meta="Free Kindergarten worksheets on the alphabet: capital and small letters and ABC order. 100 questions with answers (Common Core RF.K.1d).",
                kb="A a, B b, C c", ks="Every letter has a capital form and a small form.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ beginning and ending sounds (RF.K.2d, RF.K.3a)
def u_sounds(U, P):
    R = U.R

    def m_first():
        w = R.choice(WORDS)
        wr = R.sample([x for x in ABC if x != w[0]], 3)
        return item("%sThis is %s. What letter does it start with?" % (fig(K.card(PICW[w], 100)), ("an" if w[0] in "aeiou" else "a") + " <b>%s</b>" % w), w[0], wr,
                    "<b>%s</b> starts with <b>%s</b>." % (w, w[0]))

    def m_last():
        w = R.choice([x for x in WORDS if x[-1] not in "e"])
        wr = R.sample([x for x in ABC if x != w[-1]], 3)
        return item("%sThis is %s. What letter does it end with?" % (fig(K.card(PICW[w], 100)), ("an" if w[0] in "aeiou" else "a") + " <b>%s</b>" % w), w[-1], wr,
                    "<b>%s</b> ends with <b>%s</b>." % (w, w[-1]))

    def m_word():
        w = R.choice(WORDS)
        wr = R.sample([x for x in WORDS if x[0] != w[0]], 3)
        return item("Which word starts with the letter <b>%s</b>?" % w[0], w, wr, "<b>%s</b> starts with <b>%s</b>." % (w, w[0]))

    def m_same():
        k = R.choice(WORDS)
        same = [x for x in WORDS if x[0] == k[0] and x != k]
        if not same:
            return None
        a = R.choice(same)
        wr = R.sample([x for x in WORDS if x[0] != k[0]], 3)
        ch = [a] + wr
        R.shuffle(ch)
        return item("%sWhich picture starts with the same sound as <b>%s</b>?" % (fig(K.row([PICW[x] for x in ch], words=ch, size=80)), k), a, wr,
                    "<b>%s</b> and <b>%s</b> both start with <b>%s</b>." % (k, a, k[0]))

    sets = U.sets([
        ("First letter", [(m_first, 20)]),
        ("Find the word", [(m_word, 20)]),
        ("Same first sound", [(m_same, 20)]),
        ("Last letter", [(m_last, 20)]),
        ("Mixed practice", [(m_first, 8), (m_last, 6), (m_same, 6)]),
    ])
    body = lesson(
        "<p>Say the word slowly. Listen to the <b>first sound</b> and the <b>last sound</b>.</p>"
        "<ul><li><i>sun</i>: first sound <b>s</b>, last sound <b>n</b></li><li><i>dog</i>: first sound <b>d</b>, last sound <b>g</b></li></ul>",
        [("cat", ["c-a-t", "The first sound is c."], "c"), ("drum", ["d-r-u-m", "The last sound is m."], "m")],
        ["Listening to the middle of the word instead of the start.", "Mixing up letters that sound alike, like b and p."])
    faq = [("How do I find the first sound?", "Say the word slowly and stretch it out. The first sound you say is the first sound."),
           ("What is the last sound?", "The sound at the very end of the word: the t in cat."),
           ("Why are sounds important?", "Knowing the sounds of letters helps you read and spell words.")]
    return dict(code="RF.K.2d, RF.K.3a", std="Isolate and pronounce the initial, medial vowel, and final sounds (phonemes) in three-phoneme words. Demonstrate basic knowledge of one-to-one letter-sound correspondences.",
                title="First and Last Sounds", short="First and last sounds",
                meta="Free Kindergarten phonics worksheets with pictures: first and last sounds of words. 100 questions with answers (Common Core RF.K.2d, RF.K.3a).",
                kb="sun starts with s", ks="Say the word slowly. Listen to the first sound and the last sound.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ rhyming words (RF.K.2a)
FAM = {"at": ["cat", "hat", "bat", "mat", "rat", "sat"], "og": ["dog", "log", "frog", "fog", "jog"], "ug": ["bug", "rug", "mug", "hug", "jug"],
       "en": ["hen", "pen", "ten", "men"], "ig": ["pig", "wig", "dig", "big"], "un": ["sun", "bun", "run", "fun"], "ell": ["bell", "shell", "well", "yell"],
       "ake": ["cake", "lake", "rake", "snake"], "ee": ["bee", "tree", "see", "three"], "ar": ["car", "star", "jar", "far"],
       "ock": ["sock", "rock", "clock", "lock"], "ing": ["ring", "king", "wing", "sing"], "ed": ["bed", "red", "sled", "fed"], "op": ["mop", "top", "hop", "stop"],
       "ox": ["box", "fox"], "ish": ["fish", "dish", "wish"]}
PIC_R = {"cat": "cat", "dog": "dog", "frog": "frog", "bug": "bug", "sun": "sun", "bell": "bell", "bee": "bee", "tree": "tree", "star": "star",
         "sock": "sock", "rock": "rock", "fish": "fish"}


def fam_of(w):
    for k, v in FAM.items():
        if w in v:
            return k


def u_rhymes(U, P):
    R = U.R
    allw = sorted(w for v in FAM.values() for w in v)

    def m_rhyme():
        f = R.choice(sorted(FAM))
        k, a = R.sample(FAM[f], 2)
        wr = R.sample([x for x in allw if fam_of(x) != f], 3)
        return item("Which word rhymes with <b>%s</b>?" % k, a, wr, "<b>%s</b> and <b>%s</b> both end with <b>-%s</b>." % (k, a, f))

    def m_pic():
        k = R.choice(sorted(PIC_R))
        f = fam_of(k)
        a = R.choice([x for x in FAM[f] if x != k])
        wr = R.sample([x for x in allw if fam_of(x) != f], 3)
        return item("%sWhich word rhymes with <b>%s</b>?" % (fig(K.card(PIC_R[k], 100)), k), a, wr, "<b>%s</b> and <b>%s</b> rhyme." % (k, a))

    def m_not():
        f = R.choice([x for x in FAM if len(FAM[x]) >= 4])
        ins = R.sample(FAM[f], 3)
        out = R.choice([x for x in allw if fam_of(x) != f])
        return item("Which word does <b>not</b> rhyme with the others?", out, ins, "%s rhyme. <b>%s</b> does not." % (", ".join(ins), out))

    def m_change():
        f = R.choice(sorted(FAM))
        k, a = R.sample(FAM[f], 2)
        if len(k) != len(a) or k[1:] != a[1:]:
            return None
        wr = [a[0] + k, k + a[0], R.choice([x for x in allw if fam_of(x) != f])]
        return item("Change the first letter of <b>%s</b> to <b>%s</b>. What word do you make?" % (k, a[0]), a, wr, "<b>%s</b> → <b>%s</b>. They rhyme." % (k, a))

    def m_yes():
        f = R.choice(sorted(FAM))
        if R.random() < 0.5:
            k, a = R.sample(FAM[f], 2)
            ans = "yes, they rhyme"
        else:
            k = R.choice(FAM[f])
            a = R.choice([x for x in allw if fam_of(x) != f])
            ans = "no, they do not rhyme"
        return item("Do <b>%s</b> and <b>%s</b> rhyme?" % (k, a), ans,
                    [x for x in ("yes, they rhyme", "no, they do not rhyme", "they start the same", "they are the same word") if x != ans],
                    "Rhyming words have the same ending sound.")

    sets = U.sets([
        ("Rhyme time", [(m_pic, 12), (m_rhyme, 8)]),
        ("Find the rhyme", [(m_rhyme, 20)]),
        ("Do they rhyme?", [(m_yes, 20)]),
        ("Which one does not rhyme?", [(m_not, 20)]),
        ("Make a new word", [(m_change, 14), (m_rhyme, 6)]),
    ])
    body = lesson(
        "<p>Words that <b>rhyme</b> have the same ending sound.</p>"
        "<ul><li>c<b>at</b>, h<b>at</b>, b<b>at</b></li><li>d<b>og</b>, fr<b>og</b>, l<b>og</b></li><li>s<b>un</b>, r<b>un</b>, f<b>un</b></li></ul>"
        "<p>Change the first sound to make a new rhyming word: <i>cat → hat</i>.</p>",
        [("Which word rhymes with bug? rug or bed", ["bug, rug: -ug"], "rug"), ("cat, hat, dog", ["dog does not end in -at."], "dog")],
        ["Picking a word that starts the same: cat and cup do not rhyme.", "Listening to the start instead of the end of the word."])
    faq = [("What are rhyming words?", "Words that sound the same at the end, like cake and lake."),
           ("Do cat and cup rhyme?", "No. They start the same, but the endings are different."),
           ("How can I make a rhyme?", "Keep the end of the word and change the first sound: pig → wig.")]
    return dict(code="RF.K.2a", std="Recognize and produce rhyming words.", title="Rhyming Words", short="Rhyming words",
                meta="Free Kindergarten rhyming worksheets with pictures: cat, hat, bat. Find words that rhyme. 100 questions with answers (Common Core RF.K.2a).",
                kb="cat, hat, bat rhyme", ks="Rhyming words have the same ending sound.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ syllables (RF.K.2b)
SYL = {1: ["cat", "dog", "sun", "hat", "ball", "bee", "tree", "fish", "frog", "duck", "sock", "star", "moon", "bell", "egg", "cup", "nest", "drum", "bear", "rock"],
       2: ["apple", "rabbit", "pencil", "tiger", "monkey", "flower", "water", "baby", "button", "kitten", "window", "turtle", "zebra", "muffin",
           "rocket", "pizza", "mitten", "cactus", "mirror", "puppy"],
       3: ["butterfly", "umbrella", "banana", "elephant", "dinosaur", "tomato", "potato", "bicycle", "octopus", "kangaroo", "telephone", "spaghetti"],
       4: ["caterpillar", "watermelon", "alligator", "helicopter", "avocado", "macaroni"]}
SPLIT = {"apple": "ap-ple", "rabbit": "rab-bit", "pencil": "pen-cil", "tiger": "ti-ger", "monkey": "mon-key", "flower": "flow-er", "water": "wa-ter",
         "baby": "ba-by", "button": "but-ton", "kitten": "kit-ten", "window": "win-dow", "turtle": "tur-tle", "zebra": "ze-bra", "muffin": "muf-fin",
         "rocket": "rock-et", "pizza": "piz-za", "mitten": "mit-ten", "cactus": "cac-tus", "mirror": "mir-ror", "puppy": "pup-py",
         "butterfly": "but-ter-fly", "umbrella": "um-brel-la", "banana": "ba-na-na", "elephant": "el-e-phant", "dinosaur": "di-no-saur",
         "tomato": "to-ma-to", "potato": "po-ta-to", "bicycle": "bi-cy-cle", "octopus": "oc-to-pus", "kangaroo": "kan-ga-roo", "telephone": "tel-e-phone",
         "spaghetti": "spa-ghet-ti", "caterpillar": "cat-er-pil-lar", "watermelon": "wa-ter-mel-on", "alligator": "al-li-ga-tor", "helicopter": "hel-i-cop-ter",
         "avocado": "av-o-ca-do", "macaroni": "mac-a-ro-ni"}
PIC_S = {"cat": "cat", "dog": "dog", "sun": "sun", "bee": "bee", "tree": "tree", "fish": "fish", "frog": "frog", "apple": "apple", "rabbit": "rabbit",
         "flower": "flower", "butterfly": "butterfly", "umbrella": "umbrella", "cactus": "cactus", "mirror": "mirror", "duck": "duck", "star": "star"}


def nsyl(w):
    for k, v in SYL.items():
        if w in v:
            return k


def u_syllables(U, P):
    R = U.R
    allw = sorted(w for v in SYL.values() for w in v)

    def m_count():
        w = R.choice(allw)
        n = nsyl(w)
        return item("Clap the word <b>%s</b>. How many claps (syllables)?" % w, str(n), [str(x) for x in (1, 2, 3, 4) if x != n],
                    "<b>%s</b> has %d clap%s%s." % (w, n, "" if n == 1 else "s", ": " + SPLIT[w] if w in SPLIT else ""))

    def m_pic():
        w = R.choice(sorted(PIC_S))
        n = nsyl(w)
        return item("%sClap the word <b>%s</b>. How many syllables?" % (fig(K.card(PIC_S[w], 100)), w), str(n), [str(x) for x in (1, 2, 3, 4) if x != n],
                    "<b>%s</b> has %d syllable%s." % (w, n, "" if n == 1 else "s"))

    def m_which():
        n = R.choice([1, 2, 3])
        a = R.choice(SYL[n])
        wr = [R.choice(SYL[x]) for x in (1, 2, 3, 4) if x != n]
        return item("Which word has <b>%d</b> syllable%s?" % (n, "" if n == 1 else "s"), a, wr,
                    "<b>%s</b> has %d: %s." % (a, n, SPLIT.get(a, a)))

    def m_split():
        w = R.choice(sorted(SPLIT))
        good = SPLIT[w]
        parts = good.split("-")
        bad = [w[:1] + "-" + w[1:], w[:-1] + "-" + w[-1:], "-".join(w[i:i + 2] for i in range(0, len(w), 2))]
        bad = [x for x in dict.fromkeys(bad) if x != good]
        if len(bad) < 3:
            return None
        return item("Which shows the claps in <b>%s</b>?" % w, good, bad[:3], "<b>%s</b>: %s, %d claps." % (w, good, len(parts)))

    sets = U.sets([
        ("Clap the picture", [(m_pic, 16), (m_count, 4)]),
        ("How many claps?", [(m_count, 20)]),
        ("Find the word", [(m_which, 20)]),
        ("Break it into parts", [(m_split, 20)]),
        ("Mixed practice", [(m_count, 8), (m_which, 6), (m_split, 6)]),
    ])
    body = lesson(
        "<p>A <b>syllable</b> is a beat in a word. Clap as you say the word.</p>"
        "<ul><li><i>cat</i>: 1 clap</li><li><i>rab-bit</i>: 2 claps</li><li><i>but-ter-fly</i>: 3 claps</li></ul>",
        [("apple", ["ap-ple", "2 claps"], "2"), ("banana", ["ba-na-na", "3 claps"], "3")],
        ["Clapping for each letter instead of each beat.", "Going too fast. Say the word slowly."])
    faq = [("What is a syllable?", "One beat in a word. Every syllable has a vowel sound."),
           ("How do I count syllables?", "Clap or tap as you say the word slowly. Count the claps."),
           ("How many syllables are in butterfly?", "Three: but-ter-fly.")]
    return dict(code="RF.K.2b", std="Count, pronounce, blend, and segment syllables in spoken words.", title="Syllables", short="Syllables",
                meta="Free Kindergarten syllable worksheets with pictures: clap and count the beats in words. 100 questions with answers (Common Core RF.K.2b).",
                kb="Clap the beats in a word", ks="cat = 1 clap, rab-bit = 2 claps, but-ter-fly = 3 claps",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ short vowels in CVC words (RF.K.2d, RF.K.3b)
CVC = {"a": ["cat", "hat", "map", "bag", "van", "jam", "fan", "pan", "rat", "cap"], "e": ["bed", "pen", "hen", "net", "web", "leg", "jet", "ten", "red", "pet"],
       "i": ["pig", "pin", "lip", "six", "wig", "bib", "kid", "fin", "dig", "sit"], "o": ["dog", "pot", "box", "mop", "log", "fox", "top", "hop", "cot", "dot"],
       "u": ["bug", "sun", "cup", "rug", "bus", "nut", "hug", "mud", "tub", "gum"]}


def u_vowels(U, P):
    R = U.R

    def m_mid():
        v = R.choice("aeiou")
        w = R.choice(CVC[v])
        return item("What is the middle sound in <b>%s_%s</b> (%s)?" % (w[0], w[2], w), v, R.sample([x for x in "aeiou" if x != v], 3),
                    "<b>%s</b>: %s-<b>%s</b>-%s." % (w, w[0], v, w[2]))

    def m_change():
        v = R.choice("aeiou")
        w = R.choice(CVC[v])
        outs = [x for x in "aeiou" if x != v and (w[0] + x + w[2]) in sum(CVC.values(), []) + ["cut", "hot", "pit", "pot", "hit", "bat", "bad", "tan"]]
        if not outs:
            return None
        n = R.choice(outs)
        new = w[0] + n + w[2]
        wr = [w, w[0] + w[2] + n, R.choice(CVC[R.choice([x for x in "aeiou" if x not in (v, n)])])]
        return item("Change the <b>%s</b> in <b>%s</b> to <b>%s</b>. What new word do you make?" % (v, w, n), new, wr, "%s → <b>%s</b>." % (w, new))

    def m_same():
        v = R.choice("aeiou")
        k, a = R.sample(CVC[v], 2)
        wr = [R.choice(CVC[x]) for x in R.sample([x for x in "aeiou" if x != v], 3)]
        return item("Which word has the same middle sound as <b>%s</b>?" % k, a, wr, "<b>%s</b> and <b>%s</b> both have <b>%s</b> in the middle." % (k, a, v))

    def m_find():
        v = R.choice("aeiou")
        a = R.choice(CVC[v])
        wr = [R.choice(CVC[x]) for x in R.sample([x for x in "aeiou" if x != v], 3)]
        return item("Which word has the short <b>%s</b> sound?" % v, a, wr, "<b>%s</b> has the short %s sound in the middle." % (a, v))

    sets = U.sets([
        ("The middle sound", [(m_mid, 20)]),
        ("Short a, e, i, o, u", [(m_find, 20)]),
        ("Same middle sound", [(m_same, 20)]),
        ("Change the vowel", [(m_change, 20)]),
        ("Mixed practice", [(m_mid, 8), (m_find, 6), (m_same, 6)]),
    ])
    body = lesson(
        "<p>The <b>vowels</b> are <b>a, e, i, o, u</b>. In short words like <i>cat</i>, the vowel is in the middle.</p>"
        "<ul><li>short <b>a</b>: cat</li><li>short <b>e</b>: bed</li><li>short <b>i</b>: pig</li><li>short <b>o</b>: dog</li><li>short <b>u</b>: bug</li></ul>"
        "<p>Change the vowel to make a new word: <i>pin → pen → pan</i>.</p>",
        [("What is the middle sound in sun?", ["s-u-n"], "u"), ("Change the a in hat to o.", ["h-o-t"], "hot")],
        ["Mixing up short e and short i: pen and pin.", "Listening to the first sound instead of the middle sound."])
    faq = [("What are the vowels?", "a, e, i, o and u."),
           ("What is a short vowel sound?", "The sound in the middle of words like cat, bed, pig, dog and bug."),
           ("How do I find the middle sound?", "Say the word slowly: c-a-t. The sound in the middle is a.")]
    return dict(code="RF.K.2d, RF.K.3b", std="Isolate and pronounce the medial vowel in three-phoneme (CVC) words. Associate the long and short sounds with common spellings for the five major vowels.",
                title="Short Vowel Sounds", short="Short vowels",
                meta="Free Kindergarten worksheets on short vowel sounds in words like cat, bed, pig, dog and bug. 100 questions with answers (Common Core RF.K.2d, RF.K.3b).",
                kb="cat, bed, pig, dog, bug", ks="The vowel is the sound in the middle: c-a-t.",
                body=body, faq=faq, sets=sets)


# ------------------------------------------------------------ sight words (RF.K.3c)
SW = {"the": ["I see the cat.", "The sun is hot."], "a": ["I have a dog.", "It is a big box."], "to": ["We go to school.", "I want to play."],
      "and": ["Mom and Dad are here.", "I like red and blue."], "is": ["The cat is big.", "It is fun."], "you": ["I see you.", "Can you jump?"],
      "see": ["I see a bird.", "We see the moon."], "I": ["I like cake.", "I can run."], "we": ["We can play.", "Can we go?"],
      "can": ["I can hop.", "We can swim."], "like": ["I like my hat.", "We like to read."], "go": ["Let us go home.", "I go to bed."],
      "my": ["This is my dog.", "I love my mom."], "he": ["He is my dad.", "He can run fast."], "she": ["She is my friend.", "She can sing."],
      "in": ["The fish is in the tank.", "Put it in the box."], "look": ["Look at me!", "Look at the star."], "for": ["This is for you.", "We look for the ball."],
      "up": ["Look up!", "The kite went up."], "me": ["Look at me.", "Give it to me."], "here": ["Come here.", "I am here."],
      "are": ["You are my friend.", "We are happy."], "was": ["It was fun.", "The cat was big."], "with": ["Come with me.", "I play with my dog."],
      "said": ["Mom said yes.", "He said hi."], "play": ["We play tag.", "Can we play?"], "come": ["Come and see.", "Come to my house."],
      "they": ["They are big.", "They can run."], "have": ["I have a cat.", "We have two balls."], "of": ["a cup of milk", "a lot of fun"]}


VERBS = {"see", "like", "go", "can", "look", "play", "come", "have", "said", "is", "are", "was"}
PRONS = {"I", "you", "we", "he", "she", "me", "they", "my"}


def scramble(w, R):
    out = set()
    tries = 0
    while len(out) < 3 and tries < 50:
        tries += 1
        l = list(w)
        R.shuffle(l)
        s = "".join(l)
        if s != w:
            out.add(s)
    extra = [w + w[-1], w[:-1], w[0] + w]
    for e in extra:
        if len(out) >= 3:
            break
        if e != w and e:
            out.add(e)
    return sorted(out)[:3]


def u_sight(U, P):
    R = U.R
    keys = sorted(SW)

    def m_find():
        w = R.choice([x for x in keys if len(x) > 2])
        wr = scramble(w, R)
        if len(wr) < 3:
            return None
        return item("Find the word <b>%s</b>." % w, w, wr, "<b>%s</b> is spelled %s." % (w, "-".join(w)))

    def m_fill():
        w = R.choice(keys)
        s_ = R.choice(SW[w])
        toks = s_.split()
        idx = [i for i, t in enumerate(toks) if t.strip(".!?,") == w or (i == 0 and t.strip(".!?,").lower() == w and w != "I")]
        if not idx:
            return None
        i = idx[0]
        word = toks[i].strip(".!?,")
        toks[i] = toks[i].replace(word, "____")
        cls = lambda x: "v" if x in VERBS else ("p" if x in PRONS else "f")
        wr = R.sample([x for x in keys if cls(x) != cls(w)], 3)
        if i == 0:
            wr = [x if x == "I" else x.capitalize() for x in wr]
        return item_cs("Which word fits?<br>%s" % q(" ".join(toks)), word, wr, "<i>%s</i>" % s_)

    def m_inside():
        w = R.choice(keys)
        s_ = R.choice(SW[w])
        others = [x for x in keys if x.lower() not in [t.strip(".!?,").lower() for t in s_.split()]]
        wr = R.sample(others, 3)
        return item("Which word is in this sentence?<br>%s" % q(s_), w, wr, "Find <b>%s</b> in the sentence." % w)

    def m_letters():
        w = R.choice([x for x in keys if len(x) >= 3])
        n = len(w)
        return item("How many letters are in the word <b>%s</b>?" % w, str(n), [str(x) for x in (2, 3, 4, 5) if x != n][:3],
                    "<b>%s</b>: %s. That is %d letters." % (w, ", ".join(w), n))

    sets = U.sets([
        ("Find the word", [(m_find, 16), (m_letters, 4)]),
        ("Which word fits?", [(m_fill, 20)]),
        ("Find it in the sentence", [(m_inside, 20)]),
        ("Count the letters", [(m_letters, 12), (m_inside, 8)]),
        ("Mixed practice", [(m_fill, 10), (m_inside, 10)]),
    ])
    body = lesson(
        "<p><b>Sight words</b> are words we see a lot. Learn to read them fast, without sounding them out.</p>"
        "<p><b>the, a, I, to, and, is, you, see, we, can, like, go, my, he, she, look, said, are, was, have</b></p>",
        [("I ____ a bird. (see / the)", ["I see a bird."], "see"), ("Find the word: the, teh, hte", ["t-h-e"], "the")],
        ["Mixing up words that look alike: was and saw, on and no.", "Writing the letters in the wrong order: teh."])
    faq = [("What are sight words?", "Common words that children learn to read by sight, like the, and, is and you."),
           ("How do I practice sight words?", "Read them in short sentences, find them in books and spell them out loud."),
           ("Why learn sight words?", "They are in almost every sentence, so knowing them makes reading faster.")]
    return dict(code="RF.K.3c", std="Read common high-frequency words by sight (e.g., the, of, to, you, she, my, is, are, do, does).", title="Sight Words", short="Sight words",
                meta="Free Kindergarten sight word worksheets: the, and, is, you, see, can, like, my and more. 100 questions with answers (Common Core RF.K.3c).",
                kb="the, and, is, you, see", ks="Sight words are words we see a lot. Read them fast.",
                body=body, faq=faq, sets=sets)


UNITS = [("capital-and-small-letters", 1, u_letters), ("first-and-last-sounds", 2, u_sounds), ("rhyming-words", 3, u_rhymes),
         ("syllables", 4, u_syllables), ("short-vowel-sounds", 5, u_vowels), ("sight-words", 6, u_sight)]
