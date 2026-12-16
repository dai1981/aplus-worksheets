# -*- coding: utf-8 -*-
"""11+ Verbal Reasoning: word question types (1000 questions each). Answers come from everyday words;
every question is checked against a large word list so that only one answer works."""
from sci_common import lesson
from uk_11p_vr import mcq, WORDS
import uk_11p_lex as L
import uk_11p_vr2data as D

ABCL = "abcdefghijklmnopqrstuvwxyz"

# everyday words a 10-year-old knows (answers are taken from here)
_kid = set(WORDS)
for g in D.SYN:
    _kid.update(g)
for p in D.ANT:
    _kid.update(p)
for ws in D.CAT.values():
    _kid.update(w for w in ws if w.isalpha())
for a, b in D.COMP:
    _kid.update((a, b, a + b))
for k, (_, prs) in D.REL.items():
    for p in prs or []:
        _kid.update(w for w in p if w.islower())
_kid.update(w for w in L.common((3, 4, 5), 4.3) if len(w) > 2)
KID = sorted(w for w in _kid if w.isalpha() and w.islower() and L.valid(w) and not L.bad(w) and not L.american(w))
KIDS = set(KID)
BY = {}
for w in KID:
    BY.setdefault(len(w), []).append(w)


def V(w):
    return L.valid(w)


def low(lv, a, b):
    return a if lv < 0.5 else b


# ------------------------------------------------------------ 10. hidden words
NAMES = "Amy Ben Cara Dan Eve Finn Gus Hana Ivy Jack Kim Leo Mia Ned Ola Pip Rosa Sam Tia Will Zoe Omar Ruby Ella Noah Isla Theo Lily Alfie Freya Raj Priya Owen Nina".split()
PEOPLE = ["the farmer", "my sister", "our teacher", "the baker", "his uncle", "her mother", "the pilot", "my cousin", "the old man",
          "the twins", "my brother", "the vet", "our neighbour", "the captain", "his aunt", "the gardener", "the little girl", "the boy"]
VERBS = "found saw carried dropped bought painted washed lost hid fetched cleaned brought collected mended wrapped packed opened kicked threw caught chose picked moved sold borrowed filled emptied".split()
ADJ = "red blue green old new small big shiny heavy little wooden yellow round soft muddy empty broken striped spotty orange purple tiny huge".split()
OBJ = "kite basket ball hat box umbrella bucket lamp coat book apple kettle drum scarf boat parcel ladder rope teapot bottle jug spade sack trunk cushion".split()
PLACE = ["near the river", "by the gate", "in the garden", "under the bridge", "behind the shed", "at the market", "on the beach",
         "after lunch", "before school", "in the attic", "next to the oven", "on Monday", "at the park", "under a tree", "in the hall",
         "by the pond", "after tea", "at the station", "on the bus", "in the barn", "along the lane", "inside the tent", "every evening"]


def _an(w):
    return "an" if w[0] in "aeiou" else "a"


def _sentence(R):
    k = R.random()
    S = R.choice(NAMES) if R.random() < 0.5 else R.choice(PEOPLE)
    v, a, o, p = R.choice(VERBS), R.choice(ADJ), R.choice(OBJ), R.choice(PLACE)
    if k < 0.35:
        s = "%s %s the %s %s %s." % (S, v, a, o, p)
    elif k < 0.6:
        s = "%s %s %s %s %s." % (S, v, _an(a), a, o)
    elif k < 0.8:
        s = "%s and %s %s the %s %s." % (R.choice(NAMES), R.choice(NAMES), v, o, p)
    else:
        s = "%s %s %s %s %s." % (p.capitalize(), S, v, "the", o)
    return s[0].upper() + s[1:]


def _spans(words, n):
    """(span, i, k): span of n letters made of the last k letters of word i and the first n-k of word i+1"""
    out = []
    for i in range(len(words) - 1):
        a, b = words[i], words[i + 1]
        for k in range(1, n):
            if k <= len(a) and n - k <= len(b):
                out.append((a[-k:] + b[:n - k], i, k))
    return out


def hidden_words(G):
    def one(R, lv):
        n = 3 if lv < 0.15 else (4 if lv < 0.8 or R.random() < 0.5 else 5)
        s = _sentence(R)
        words = [w.strip(".,").lower() for w in s.split()]
        sp = _spans(words, n)
        real = [x for x in sp if V(x[0])]
        if len(real) != 1 or real[0][0] not in KIDS:
            return None
        ans, i, k = real[0]
        wr = [x[0] for x in sp if x[0] != ans and not L.badspan(x[0])]
        R.shuffle(wr)
        orig = s.split()
        hl = []
        for j, w in enumerate(orig):
            core, tail = w.rstrip(".,"), w[len(w.rstrip(".,")):]
            if j == i:
                hl.append(core[:-k] + "<b>" + core[-k:] + "</b>" + tail)
            elif j == i + 1:
                hl.append("<b>" + core[:n - k] + "</b>" + core[n - k:] + tail)
            else:
                hl.append(w)
        q = ("A <b>%d-letter word</b> is hidden at the end of one word and the start of the next. Which word is it?"
             "<br><i>%s</i>" % (n, s))
        e = "%s → <b>%s</b>. The other letter groups are not words." % (" ".join(hl), ans)
        if R.random() < 0.35:
            pl = [" ".join(w.strip(".,") for w in orig[j:j + 2]) for j in range(len(orig) - 1)]
            good = pl[i]
            return mcq("A <b>%d-letter word</b> is hidden across two words that are next to each other. Which two words hide it?<br><i>%s</i>" % (n, s),
                       good, [x for x in pl if x != good], e)
        return mcq(q, ans, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>The hidden word starts near the <b>end of one word</b> and finishes at the <b>start of the next</b>. "
        "Ignore the gaps between the words. Slide along the sentence one letter at a time and read each group of letters.</p>",
        [("Find the 4-letter word: <i>Amy saw the man eat.</i>",
          ["Look across each gap: am<b>y saw</b>, sa<b>w the</b>, th<b>e man</b>, ma<b>n eat</b> …",
           "4 letters across the gap between <i>man</i> and <i>eat</i>: <b>m</b>an <b>eat</b>? 'anea', 'neat' …",
           "ma<b>n eat</b> → <b>neat</b>: a word!"], "neat"),
         ("Find the 3-letter word: <i>Pip sat on a box.</i>",
          ["Across each gap: pi<b>p s</b>at → 'psa', s<b>at o</b>n → 'ato', sa<b>t on</b> → 'ton' …",
           "<b>ton</b> is a word (a heavy weight)."], "ton")],
        ["Choosing a word that sits inside one word (it must cross a gap).",
         "Missing a word that uses only one letter of one of the words.",
         "Stopping at the first group that looks like a word without checking it carefully."])
    return dict(short="Hidden Words", title="Hidden Words: Find the Word Across the Gap",
                meta="11+ verbal reasoning hidden words: 1000 questions where a word is hidden across two words in a sentence, from easy to exam level, with answers.",
                kb="The word crosses the gap between two words",
                ks="Ignore the spaces and slide along the sentence one letter at a time. The hidden word uses the end of one word and the start of the next.",
                std="Hidden words: find a word of a given length hidden across the end of one word and the start of the next",
                body=body, sets=sets,
                faq=[("Can the hidden word be inside one word?", "No. It must use the end of one word and the beginning of the next, so it always crosses a gap."),
                     ("How do I avoid missing it?", "Check every gap in turn. For a 4-letter word, try 1+3, 2+2 and 3+1 letters across each gap."),
                     ("Does punctuation matter?", "No. Ignore capital letters, full stops and commas and look only at the letters.")])


# ------------------------------------------------------------ 11. missing letter
def missing_letter(G):
    ENDS, STARTS = {}, {}
    for w in KID:
        if 3 <= len(w) <= 6:
            ENDS.setdefault(w[-1], []).append(w)
            STARTS.setdefault(w[0], []).append(w)

    def one(R, lv):
        x = R.choice([c for c in ABCL if len(ENDS.get(c, [])) > 8 and len(STARTS.get(c, [])) > 8])
        mx = 4 if lv < 0.3 else (5 if lv < 0.7 else 6)
        e1 = [w for w in ENDS[x] if len(w) <= mx]
        s1 = [w for w in STARTS[x] if len(w) <= mx]
        a, c = R.sample(e1, 2)
        b, d = R.sample(s1, 2)
        if len({a, b, c, d}) < 4:
            return None
        pa, sb, pc, sd = a[:-1], b[1:], c[:-1], d[1:]
        for y in ABCL:
            if y != x and V(pa + y) and V(y + sb) and V(pc + y) and V(y + sd):
                return None
        wr = R.sample([y for y in ABCL if y != x], 6)
        q = ("Find the <b>one letter</b> that ends the first word and starts the second word in <b>both</b> pairs."
             "<br><b>%s [ ? ] %s &nbsp; &nbsp; %s [ ? ] %s</b>" % (pa, sb, pc, sd))
        e = "With <b>%s</b>: %s and %s, %s and %s." % (x, a, b, c, d)
        if R.random() < 0.3:
            alt = [pa + y for y in wr if not V(pa + y)][:3] if True else []
            return mcq("The same letter completes all four words.<br><b>%s [ ? ] %s &nbsp; &nbsp; %s [ ? ] %s</b><br>Which word does it make at the start of the first pair?" % (pa, sb, pc, sd),
                       a, alt, e)
        return mcq(q, x, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>The same letter must do <b>four jobs</b>: finish two words and start two words. "
        "Start with the pair you find hardest, list the letters that could fit, then test each one on the other words.</p>",
        [("lam [ ? ] ark &nbsp; ma [ ? ] ill", ["lam_ could be lamb or lamp.",
                                               "Try b: lamb + bark, mab? – no. Try p: lamp + park, map + pill.",
                                               "All four words work with p."], "p"),
         ("pla [ ? ] ear &nbsp; ra [ ? ] ellow", ["_ellow: bellow, fellow, mellow, yellow.",
                                                 "Try y: play + year, ray + yellow. All four work."], "y")],
        ["Checking only the first pair: the letter must work in both pairs.",
         "Forgetting that the letter must end one word and start the next.",
         "Making a name or a word that is not in the dictionary."])
    return dict(short="Missing Letter", title="Missing Letter: One Letter for Four Words",
                meta="11+ verbal reasoning missing letter: 1000 questions where one letter ends one word and starts the next in two pairs, with answers.",
                kb="One letter ends one word and starts the next",
                ks="List the letters that fit the hardest pair, then test each one on the other three words until all four are real words.",
                std="Missing letter: find the letter that completes the first word and begins the second word in two pairs",
                body=body, sets=sets,
                faq=[("Where should I start?", "Start with the word ending or beginning that has the fewest possible letters, then test those letters on the others."),
                     ("Can the answer be a vowel?", "Yes. Any letter of the alphabet can be the answer, so do not rule vowels out."),
                     ("Do all four words have to be real?", "Yes. If one of the four is not a word, that letter is wrong.")])


# ------------------------------------------------------------ 12. move a letter
def move_letter(G):
    REM, INS = {}, {}
    for w in KID:
        if 4 <= len(w) <= 6:
            for i in range(len(w)):
                r = w[:i] + w[i + 1:]
                if r in KIDS and len(r) >= 3:
                    REM.setdefault(w[i], []).append((w, r))
        if 3 <= len(w) <= 5:
            for c in ABCL:
                for i in range(len(w) + 1):
                    n = w[:i] + c + w[i:]
                    if n in KIDS:
                        INS.setdefault(c, []).append((w, n))
    LET = [c for c in ABCL if len(REM.get(c, [])) > 3 and len(INS.get(c, [])) > 3]

    def one(R, lv):
        c = R.choice(LET)
        w1, r1 = R.choice(REM[c])
        w2, n2 = R.choice(INS[c])
        if w1 == w2 or (lv < 0.4 and len(w1) > 5):
            return None
        for i, y in enumerate(w1):
            if y == c:
                continue
            r = w1[:i] + w1[i + 1:]
            if V(r) and any(V(w2[:j] + y + w2[j:]) for j in range(len(w2) + 1)):
                return None
        opts = sorted(set(w1) - {c})
        if len(opts) < 3:
            opts += [y for y in R.sample(ABCL, 6) if y not in w1]
        R.shuffle(opts)
        q = ("Move <b>one letter</b> from the first word to the second word to make <b>two new words</b>. Which letter moves?"
             "<br><b>%s &nbsp; &nbsp; %s</b>" % (w1.upper(), w2.upper()))
        e = "Take <b>%s</b> out of %s to make <b>%s</b>, and put it into %s to make <b>%s</b>." % (
            c.upper(), w1.upper(), r1.upper(), w2.upper(), n2.upper())
        if R.random() < 0.3:
            good = "%s and %s" % (r1.upper(), n2.upper())
            bad = []
            for y in opts:
                if y in w1:
                    i = w1.index(y)
                    r = w1[:i] + w1[i + 1:]
                    bad.append("%s and %s" % (r.upper(), (w2[:1] + y + w2[1:]).upper()))
            bad.append("%s and %s" % (w1.upper(), n2.upper()))
            return mcq("Move <b>one letter</b> from the first word to the second word to make <b>two new words</b>. Which two words do you make?"
                       "<br><b>%s &nbsp; &nbsp; %s</b>" % (w1.upper(), w2.upper()), good, bad, e)
        return mcq(q, c.upper(), [y.upper() for y in opts], e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Try taking out each letter of the first word in turn. Keep only the letters that leave a real word. "
        "Then see if one of those letters can go <b>anywhere</b> in the second word to make a new word. "
        "The other letters stay in the same order.</p>",
        [("CLAMP &nbsp; FAT", ["Take out each letter: LAMP (no C), CAMP (no L), CLMP, CLAP (no M), CLAM (no P).",
                              "Try C in FAT: no. Try L: FLAT – yes!", "So L moves: CAMP and FLAT."], "L"),
         ("SPEAR &nbsp; HOT", ["Take out each letter: PEAR (no S), SEAR, SPAR (no E), SPER, SPEA.",
                              "Try S in HOT: HOST, SHOT – yes!", "So S moves: PEAR and SHOT (or HOST)."], "S")],
        ["Only adding the letter to the end of the second word (it can go anywhere).",
         "Changing the order of the other letters.",
         "Checking only one of the two new words."])
    return dict(short="Move a Letter", title="Move a Letter: Make Two New Words",
                meta="11+ verbal reasoning move a letter: 1000 questions where one letter moves from one word to another to make two new words, with answers.",
                kb="Take one letter out and put it in the other word",
                ks="Take out each letter in turn and keep the ones that leave a word. Then try each of those letters anywhere in the second word.",
                std="Move a letter: move one letter from the first word into the second to make two new words without rearranging the other letters",
                body=body, sets=sets,
                faq=[("Can I put the letter anywhere?", "Yes. The letter can go at the start, the end or in the middle of the second word."),
                     ("Can I change the order of the letters?", "No. All the other letters must stay in the same order."),
                     ("What is the quickest way?", "First find which letters leave a real word when taken out of the first word. That usually leaves only one or two to test.")])


# ------------------------------------------------------------ 13. compound words
def compound_words(G):
    FIRST = sorted({a for a, b in D.COMP})
    SECOND = sorted({b for a, b in D.COMP})
    BYF, BYS = {}, {}
    for a, b in D.COMP:
        BYF.setdefault(a, []).append(b)
        BYS.setdefault(b, []).append(a)

    def one(R, lv):
        k = R.random()
        if k < 0.35:                       # one word in front of three
            a = R.choice([x for x in FIRST if len(BYF[x]) >= 3])
            ends = R.sample(BYF[a], 3)
            wr = [x for x in R.sample(FIRST, 12) if x != a and sum(V(x + e) for e in ends) < 3]
            q = "Which word can go <b>in front of</b> all three words to make three new words?<br><b>%s</b>" % (
                " &nbsp; ".join("___" + e for e in ends))
            e = "%s → <b>%s</b>." % (", ".join(a + e for e in ends), a)
            return mcq(q, a, wr, e)
        if k < 0.5:                        # one word after three
            b = R.choice([x for x in SECOND if len(BYS[x]) >= 3])
            fronts = R.sample(BYS[b], 3)
            wr = [x for x in R.sample(SECOND, 12) if x != b and sum(V(f + x) for f in fronts) < 3]
            q = "Which word can go <b>after</b> all three words to make three new words?<br><b>%s</b>" % (
                " &nbsp; ".join(f + "___" for f in fronts))
            e = "%s → <b>%s</b>." % (", ".join(f + b for f in fronts), b)
            return mcq(q, b, wr, e)
        a, b = R.choice(D.COMP)
        g1 = [a] + R.sample([x for x in FIRST if x != a], 2)
        g2 = [b] + R.sample([x for x in SECOND if x != b], 2)
        for x in g1:
            for y in g2:
                if (x, y) != (a, b) and V(x + y):
                    return None
        R.shuffle(g1)
        R.shuffle(g2)
        ans = "%s + %s" % (a, b)
        wr = ["%s + %s" % (x, y) for x in g1 for y in g2 if (x, y) != (a, b)]
        R.shuffle(wr)
        q = ("Choose one word from each group to make one new word. The word from the first group comes first."
             "<br><b>( %s ) &nbsp; ( %s )</b>" % (" &nbsp; ".join(g1), " &nbsp; ".join(g2)))
        e = "%s + %s = <b>%s</b>." % (a, b, a + b)
        return mcq(q, ans, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>A compound word is two words joined together: <b>sun + flower = sunflower</b>. "
        "Take the first word of the first group and say it in front of each word in the second group. "
        "Then do the same with the next word. Stop when you hear a real word.</p>",
        [("( rain &nbsp; snow &nbsp; sun ) &nbsp; ( drop &nbsp; ball &nbsp; set )", ["rain + drop = raindrop. But check the others too:",
                                                                                   "snow + ball = snowball, sun + set = sunset …",
                                                                                   "A real test question has only one answer, so make sure the other pairs are not words."], "Check every pair"),
         ("Which word goes in front of: ___fish, ___light, ___dust?", ["Think of words that end in fish: starfish, jellyfish, goldfish.",
                                                                      "star + light = starlight, star + dust = stardust."], "star")],
        ["Joining the words the wrong way round (the first group always comes first).",
         "Choosing two words that sound right together but do not make one word.",
         "Stopping at the first pair without checking the others."])
    return dict(short="Compound Words", title="Compound Words: Join Two Words to Make One",
                meta="11+ verbal reasoning compound words: 1000 questions on joining two words to make a new word and finding the word that goes with three others.",
                kb="sun + flower = sunflower",
                ks="Say each word from the first group in front of each word from the second group. The pair that makes one real word is the answer.",
                std="Compound words: join a word from one group to a word from another to make a new word, or find the word that completes three compounds",
                body=body, sets=sets,
                faq=[("What is a compound word?", "A word made of two smaller words, like rainbow (rain + bow) or cupboard (cup + board)."),
                     ("Does the order matter?", "Yes. The word from the first group must come first."),
                     ("Do the sounds change?", "Sometimes the sound changes (cupboard), but the spelling of both words stays the same.")])


# ------------------------------------------------------------ 14 / 15. synonyms and antonyms
SYNG = {}
for i, g in enumerate(D.SYN):
    for w in g:
        SYNG.setdefault(w, set()).add(i)
OPP = {}
for a, b in D.ANT:
    OPP.setdefault(a, set()).add(b)
    OPP.setdefault(b, set()).add(a)
ALLW = sorted(w for w in set(SYNG) | set(OPP) if len(w) > 2)


def syn(a, b):
    return a != b and bool(SYNG.get(a, set()) & SYNG.get(b, set()))


def opp(a, b):
    return b in OPP.get(a, ())


def _close(rel, R, lv, name):
    words = sorted(SYNG) if rel is syn else sorted(OPP)
    x = R.choice(words)
    good = [w for w in ALLW if rel(x, w)]
    if not good:
        return None
    y = R.choice(good)
    k = R.random()
    if k < 0.15 and rel is syn and len(good) >= 3:          # which is NOT a synonym
        three = R.sample(good, 3)
        bad = [w for w in sorted(OPP.get(x, ())) + R.sample(ALLW, 12) if w != x and not syn(x, w) and w not in three]
        if not bad:
            return None
        odd = bad[0]
        return mcq("Which word does <b>not</b> mean the same as <b>%s</b>?" % x, odd, three,
                   "%s all mean nearly the same as %s. <b>%s</b> does not." % (", ".join(three), x, odd))
    if k < 0.3:                                              # which pair
        pairs, tries = [], 0
        while len(pairs) < 3 and tries < 60:
            tries += 1
            a, b = R.sample(ALLW, 2)
            if not rel(a, b) and not syn(a, b) and not opp(a, b) and (a, b) not in pairs:
                pairs.append((a, b))
        if rel is syn:
            trap = sorted(OPP.get(x, ()))
            if trap:
                pairs[0] = (x, trap[0])
        else:
            trap = [w for w in ALLW if syn(x, w)]
            if trap:
                pairs[0] = (x, trap[0])
        good_p = "%s – %s" % (x, y)
        return mcq("Which pair of words %s?" % ("mean the same" if rel is syn else "are opposites"), good_p,
                   ["%s – %s" % p for p in pairs], "<b>%s</b> %s %s." % (y, "means nearly the same as" if rel is syn else "is the opposite of", x))
    if lv < 0.2 or k < 0.55:
        wr = [w for w in R.sample(ALLW, 15) if w != x and not rel(x, w) and not syn(x, w) and w != y]
        if rel is syn:     # an opposite is a good trap
            wr = sorted(OPP.get(x, ()))[:1] + wr
        else:
            wr = [w for w in ALLW if syn(x, w)][:1] + wr
        q = "Which word is <b>%s</b> <b>%s</b>?" % (name, x)
        e = "<b>%s</b> %s %s." % (y, "means nearly the same as" if rel is syn else "is the opposite of", x)
        return mcq(q, y, wr, e)
    # one word from each group
    g1 = [x] + [w for w in R.sample(ALLW, 10) if w not in (x, y)][:2]
    g2 = [y] + [w for w in R.sample(ALLW, 10) if w not in (x, y) and w not in g1][:2]
    if len(g1) < 3 or len(g2) < 3:
        return None
    for a in g1:
        for b in g2:
            if (a, b) != (x, y) and (rel(a, b) or a == b):
                return None
    for a in g1 + g2:
        for b in g1 + g2:
            if a != b and rel(a, b) and {a, b} != {x, y} and ((a in g1) != (b in g1)):
                return None
    R.shuffle(g1)
    R.shuffle(g2)
    ans = "%s – %s" % (x, y)
    wr = ["%s – %s" % (a, b) for a in g1 for b in g2 if (a, b) != (x, y)]
    R.shuffle(wr)
    what = "closest in meaning" if rel is syn else "most opposite in meaning"
    q = ("Find <b>two words, one from each group</b>, that are %s.<br><b>( %s ) &nbsp; ( %s )</b>" % (
        what, " &nbsp; ".join(g1), " &nbsp; ".join(g2)))
    e = "<b>%s</b> and <b>%s</b> %s." % (x, y, "mean nearly the same" if rel is syn else "are opposites")
    return mcq(q, ans, wr, e)


def synonyms(G):
    sets = G.sets([(1, lambda R, lv: _close(syn, R, lv, "closest in meaning to"))])
    body = lesson(
        "<p>A <b>synonym</b> is a word that means the same, or nearly the same, as another word: <b>big</b> and <b>large</b>. "
        "Put each choice into a short sentence in place of the word. The one that keeps the meaning is the synonym. "
        "Watch out for opposites, which are often put in as traps.</p>",
        [("Which word is closest in meaning to <b>brave</b>? (timid, bold, kind, quick)", ["'The brave knight' → 'the bold knight' keeps the meaning.",
                                                                                         "Timid is the opposite – a trap."], "bold"),
         ("( happy &nbsp; tall &nbsp; cold ) &nbsp; ( short &nbsp; glad &nbsp; wet )", ["Test each word from the first group against the second.",
                                                                                       "happy – glad mean the same.", "tall – short are opposites, not synonyms."], "happy – glad")],
        ["Choosing the opposite instead of the word with the same meaning.",
         "Choosing a word that is only linked (cold and ice) rather than the same in meaning.",
         "Not testing the word in a sentence."])
    return dict(short="Synonyms", title="Synonyms: Words That Mean the Same",
                meta="11+ verbal reasoning synonyms: 1000 questions on finding words with the same or nearly the same meaning, including one word from each group.",
                kb="big = large: same meaning",
                ks="Put each choice into a sentence in place of the word. The one that keeps the meaning is the synonym. Opposites are often traps.",
                std="Synonyms: find the word closest in meaning to a given word, or one word from each of two groups that are closest in meaning",
                body=body, sets=sets,
                faq=[("What is a synonym?", "A word that means the same, or nearly the same, as another word, like quick and fast."),
                     ("How can I learn more synonyms?", "When you read, notice words the writer uses instead of simple ones like big, good or said, and keep a list."),
                     ("Why is the opposite often one of the choices?", "Because it is linked to the word. Read the question carefully: same meaning or opposite?")])


def antonyms(G):
    sets = G.sets([(1, lambda R, lv: _close(opp, R, lv, "most opposite in meaning to"))])
    body = lesson(
        "<p>An <b>antonym</b> is a word with the opposite meaning: <b>hot</b> and <b>cold</b>. "
        "Ask yourself: what is the opposite of this word? Then look for it, or for a word that means the same as your opposite. "
        "Watch out for synonyms, which are often put in as traps.</p>",
        [("Which word is most opposite in meaning to <b>ancient</b>? (old, modern, tall, rare)", ["Ancient means very old.",
                                                                                                "The opposite of very old is new or modern.",
                                                                                                "Old means the same – a trap."], "modern"),
         ("( arrive &nbsp; sing &nbsp; jump ) &nbsp; ( fly &nbsp; depart &nbsp; walk )", ["Look for a pair that are opposites.",
                                                                                         "arrive – depart: to come and to leave."], "arrive – depart")],
        ["Choosing a synonym instead of the opposite.",
         "Choosing a word that is just different, not opposite (hot and wet).",
         "Forgetting that prefixes like un-, dis- and in- often make opposites."])
    return dict(short="Antonyms", title="Antonyms: Words with Opposite Meanings",
                meta="11+ verbal reasoning antonyms: 1000 questions on finding words with opposite meanings, including one word from each group.",
                kb="hot ↔ cold: opposite meanings",
                ks="Think of the opposite first, then look for it among the choices. Words with the same meaning are often traps.",
                std="Antonyms: find the word most opposite in meaning to a given word, or one word from each of two groups that are opposites",
                body=body, sets=sets,
                faq=[("What is an antonym?", "A word with the opposite meaning, like early and late or generous and mean."),
                     ("Can a prefix make an opposite?", "Yes. un-, dis-, in- and im- often make opposites: kind and unkind, possible and impossible."),
                     ("What if I cannot think of the opposite?", "Check each choice: put 'not' in front of the word and see which choice means that.")])


# ------------------------------------------------------------ 16. odd two out
CAPS = {"months", "days", "planets", "countries", "capitals"}
MEM = {}
for c, ws in D.CAT.items():
    for w in ws:
        MEM.setdefault(w, set()).add(c)


def _show(w, c):
    return w.capitalize() if c in CAPS else w


def odd_two(G):
    cats = sorted(D.CAT)

    def one(R, lv):
        A, B = R.sample(cats, 2)
        if lv > 0.5 and R.random() < 0.5:     # closer groups are harder
            near = {"fruits": "vegetables", "vegetables": "fruits", "birds": "insects", "trees": "flowers", "flowers": "trees",
                    "fish": "reptiles", "farm animals": "wild animals", "wild animals": "farm animals", "boats": "vehicles",
                    "vehicles": "boats", "clothes": "footwear", "footwear": "clothes", "metals": "gems", "gems": "metals",
                    "water": "land", "land": "water", "rooms": "buildings", "buildings": "rooms", "countries": "capitals",
                    "capitals": "countries", "tools": "kitchen items", "kitchen items": "tools", "drinks": "dairy", "dairy": "drinks"}
            if A in near:
                B = near[A]
        a3 = R.sample([w for w in D.CAT[A] if B not in MEM[w]], 3)
        b2 = R.sample([w for w in D.CAT[B] if A not in MEM[w] and w not in a3], 2)
        if len(MEM[b2[0]] & MEM[b2[1]] & set(MEM[a3[0]])) or any(len(MEM[w]) > 1 for w in a3 + b2):
            return None
        allw = [_show(w, A) for w in a3] + [_show(w, B) for w in b2]
        R.shuffle(allw)
        b2s = sorted(_show(w, B) for w in b2)
        ans = "%s and %s" % tuple(b2s)
        wr = []
        for i in range(5):
            for j in range(i + 1, 5):
                p = sorted((allw[i], allw[j]))
                s = "%s and %s" % tuple(p)
                if s != ans:
                    wr.append(s)
        R.shuffle(wr)
        q = "Three of these words are related in some way. Which <b>two</b> do not belong?<br><b>%s</b>" % " &nbsp; ".join(allw)
        e = "%s are all %s. <b>%s</b> are %s." % (", ".join(_show(w, A) for w in a3), A, ans, B)
        if R.random() < 0.35:
            four = [w for w in D.CAT[A] if w not in a3 and B not in MEM[w] and len(MEM[w]) == 1]
            if not four:
                return None
            g = _show(R.choice(four), A)
            others = [c for c in cats if c != A]
            bad = [_show(w, B) for w in b2]
            for c in R.sample(others, len(others)):
                ws = [w for w in D.CAT[c] if A not in MEM[w] and len(MEM[w]) == 1]
                if ws:
                    bad.append(_show(R.choice(ws), c))
                if len(bad) == 4:
                    break
            return mcq("Which word belongs with these three?<br><b>%s</b>" % " &nbsp; ".join(_show(w, A) for w in a3), g, bad,
                       "%s are all %s, and so is <b>%s</b>." % (", ".join(_show(w, A) for w in a3), A, g))
        return mcq(q, ans, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Find what <b>three</b> of the words have in common, then pick the two that are left over. "
        "Be as exact as you can: 'animals' may fit all five, but 'birds' fits only three. "
        "The two odd words often belong to a group of their own.</p>",
        [("robin &nbsp; ant &nbsp; eagle &nbsp; wasp &nbsp; owl", ["robin, eagle and owl are birds.", "ant and wasp are insects."], "ant and wasp"),
         ("oak &nbsp; tulip &nbsp; elm &nbsp; daisy &nbsp; ash", ["oak, elm and ash are trees.", "tulip and daisy are flowers."], "tulip and daisy")],
        ["Choosing a group that is too wide, so that all five words fit.",
         "Picking two words that are odd for different reasons.",
         "Forgetting that a word can have more than one meaning."])
    return dict(short="Odd Two Out", title="Odd Two Out: Find the Two That Do Not Belong",
                meta="11+ verbal reasoning odd two out: 1000 questions where three words share a group and two do not, from easy to exam level.",
                kb="Three belong together, two do not",
                ks="Find the exact group that three words share. The two left over are the answer, and they usually share a group of their own.",
                std="Odd two out: find the two words that do not belong with the other three",
                body=body, sets=sets,
                faq=[("How exact should the group be?", "As exact as possible. 'Living things' might fit all five words, but 'birds' fits only three."),
                     ("Do the two odd words have to be linked?", "Usually they belong to another group, which helps you check your answer."),
                     ("What if a word fits two groups?", "Look at the other words. The group that fits exactly three words is the right one.")])


# ------------------------------------------------------------ 17. word analogies
def _pairs(rel):
    if rel == "opposite":
        return [p for p in D.ANT]
    if rel == "same":
        out = []
        for g in D.SYN:
            for i in range(len(g)):
                for j in range(i + 1, len(g)):
                    out.append((g[i], g[j]))
        return out
    return D.REL[rel][1]


def word_analogies(G):
    easy = ["young", "home", "sound", "female", "opposite", "plural", "past"]
    hard = ["group", "worker", "place", "part", "material", "more", "language", "same", "opposite", "past", "home", "young"]

    def one(R, lv):
        rel = R.choice(easy if lv < 0.35 else (easy + hard if lv < 0.7 else hard))
        P = _pairs(rel)
        (a, b), (c, d) = R.sample(P, 2)
        if len({a, b, c, d}) < 4 or c == a:
            return None
        if any(cc == c and dd != d for cc, dd in P):     # c must have one answer in this relation
            return None
        pool = [y for x, y in P if y not in (d, b)] + [x for x, y in P if x not in (c, a)]
        wr = R.sample(pool, min(6, len(pool)))
        if rel not in ("opposite", "same") and c in OPP:
            wr = sorted(OPP[c])[:1] + wr
        wr = [w for w in wr if w != d and not (rel == "same" and syn(c, w)) and not (rel == "opposite" and opp(c, w))]
        q = "<b>%s</b> is to <b>%s</b> as <b>%s</b> is to ?" % (a, b, c)
        e = "%s → %s: %s. In the same way, %s → <b>%s</b>." % (a, b, D.REL_TEXT[rel], c, d)
        return mcq(q, d, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Work out how the first two words are linked, and say it as a sentence: '<b>a kitten is a young cat</b>'. "
        "Then use the same sentence with the third word: 'a ___ is a young dog'. "
        "Links include young animals, homes, sounds, opposites, past tenses, plurals, jobs and tools, and parts of things.</p>",
        [("cat is to kitten as dog is to ?", ["A kitten is a young cat.", "A young dog is a puppy."], "puppy"),
         ("bee is to hive as bird is to ?", ["A bee lives in a hive.", "A bird lives in a nest."], "nest"),
         ("swim is to swam as sing is to ?", ["Swam is the past tense of swim.", "The past tense of sing is sang."], "sang")],
        ["Choosing a word that is linked to the third word in a different way.",
         "Turning the link round (the second word must be the young, the home, the past tense …).",
         "Not saying the link as a sentence, so the pattern is not clear."])
    return dict(short="Word Analogies", title="Word Analogies: A Is to B as C Is to ?",
                meta="11+ verbal reasoning word analogies: 1000 questions on word pairs linked by young animals, homes, sounds, opposites, tenses and more.",
                kb="cat : kitten = dog : puppy",
                ks="Say the link between the first two words as a sentence, then use the same sentence with the third word.",
                std="Word analogies: complete a pair of words so that it is linked in the same way as a given pair",
                body=body, sets=sets,
                faq=[("What kinds of links come up?", "Young animals, animal homes and sounds, opposites, synonyms, past tenses, plurals, jobs and tools, parts and wholes, materials and groups."),
                     ("How do I find the link?", "Make a short sentence: 'a foal is a young horse'. Then put the third word in the same sentence."),
                     ("Why are there tempting wrong answers?", "Some choices are linked to the third word in a different way. Check that the link is exactly the same.")])


# ------------------------------------------------------------ 18. missing three letters
def missing_three(G):
    V3 = [w for w in L.VALID if len(w) == 3]
    K3 = set(BY[3])
    LONG = sorted(set(w for w in KID if 5 <= len(w) <= 10) | set(L.common((5, 6, 7, 8, 9, 10), 3.3)))
    QS = []
    for w in LONG:
        for i in range(len(w) - 2):
            t, pre, suf = w[i:i + 3], w[:i], w[i + 3:]
            if t in K3 and (pre or suf) and [x for x in V3 if V(pre + x + suf)] == [t]:
                QS.append((-L.zf(w) + 0.15 * len(w), w, i))
    QS.sort()

    def one(R, lv):
        n = len(QS)
        c = int(lv * (n - 1))
        j = min(n - 1, max(0, c + R.randint(-n // 8, n // 8)))
        _, w, i = QS[j]
        t, pre, suf = w[i:i + 3], w[:i], w[i + 3:]
        wr = [x for x in R.sample(sorted(K3), 14) if x != t and not V(pre + x + suf)]
        shown = " ".join(list(pre.upper())) + (" " if pre else "") + "_ _ _" + (" " if suf else "") + " ".join(list(suf.upper()))
        q = "Three letters next to each other are missing from this word. They spell a <b>three-letter word</b>. Which one?<br><b>%s</b>" % shown
        e = "%s + <b>%s</b> + %s = <b>%s</b>." % (pre.upper() or "–", t.upper(), suf.upper() or "–", w.upper())
        if R.random() < 0.3:
            return mcq("A three-letter word fits in the gap to make a longer word. Which longer word is it?<br><b>%s</b>" % shown,
                       w.upper(), [(pre + x + suf).upper() for x in wr], e)
        return mcq(q, t.upper(), [x.upper() for x in wr], e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Read the letters you can see and think of words that fit, saying the word aloud. "
        "When you have a word, check that the three missing letters spell a word of their own. "
        "Then try each choice in the gap: only one should make a real word.</p>",
        [("S H _ _ _ R", ["Words that start SH and end R with 6 letters: SHOWER.", "The missing letters are O W E: OWE is a word.",
                         "SH + OWE + R = SHOWER."], "OWE"),
         ("C A R _ _ _", ["Words starting CAR with 6 letters: CARPET, CARROT, CARTON.", "The last three letters must be a word:",
                          "CAR + PET = CARPET. PET is a word."], "PET")],
        ["Choosing three letters that make the long word but are not a word themselves.",
         "Changing the order of the letters that are shown.",
         "Not counting the gaps: exactly three letters are missing."])
    return dict(short="Missing Three Letters", title="Missing Three Letters: Find the Word Inside the Word",
                meta="11+ verbal reasoning missing three letters: 1000 questions where three missing letters spell a word that completes a longer word.",
                kb="CAR + PET = CARPET",
                ks="Think of a word that fits the letters you can see, then check that the three missing letters spell a word of their own.",
                std="Missing three letters: find the three-letter word that completes a longer word",
                body=body, sets=sets,
                faq=[("Do the missing letters always make a word?", "Yes. The three missing letters, in order, always spell a three-letter word."),
                     ("Where can the gap be?", "At the start, in the middle or at the end of the long word."),
                     ("How do I check?", "Put the three letters into the gap and read the whole word aloud. It must be a real word.")])


# ------------------------------------------------------------ 19. word ladders
def word_ladders(G):
    def nb(w, pool):
        out = []
        for i in range(len(w)):
            for c in ABCL:
                if c != w[i]:
                    x = w[:i] + c + w[i + 1:]
                    if x in pool:
                        out.append(x)
        return out
    V4 = {w for w in L.VALID if len(w) == 4}
    V5 = {w for w in L.VALID if len(w) == 5}

    def one(R, lv):
        n = 4 if lv < 0.7 or R.random() < 0.4 else 5
        VN = V4 if n == 4 else V5
        a = R.choice([w for w in BY[n]])
        mids = [m for m in nb(a, KIDS) if len(m) == n]
        if not mids:
            return None
        m = R.choice(mids)
        bs = [b for b in nb(m, KIDS) if b != a and sum(x != y for x, y in zip(a, b)) == 2]
        if not bs:
            return None
        b = R.choice(bs)
        both = [x for x in nb(a, VN) if sum(p != q for p, q in zip(x, b)) == 1]
        if both != [m]:
            return None
        wr = [x for x in nb(a, KIDS) + nb(b, KIDS) if x not in (m, a, b)]
        if len(wr) < 3:
            return None
        R.shuffle(wr)
        q = ("Change <b>one letter</b> at a time to turn the first word into the last word. Each step must make a real word. "
             "Which word goes in the middle?<br><b>%s → ? → %s</b>" % (a.upper(), b.upper()))
        e = "%s → <b>%s</b> → %s: one letter changes each time." % (a.upper(), m.upper(), b.upper())
        if R.random() < 0.3:
            good = "%s → %s → %s" % (a.upper(), m.upper(), b.upper())
            bad = ["%s → %s → %s" % (a.upper(), x.upper(), b.upper()) for x in wr[:3]]
            return mcq("Which of these is a correct word ladder? Only one letter may change at each step, and every step must be a real word.",
                       good, bad, e)
        return mcq(q, m.upper(), [x.upper() for x in wr], e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Compare the first and last words letter by letter. Exactly <b>two</b> letters are different. "
        "The middle word changes <b>one</b> of them, so it shares one changed letter with the first word and the other with the last word. "
        "Try changing each different letter in turn and see which gives a real word.</p>",
        [("CASE → ? → LAST", ["CASE and LAST differ in the 1st letter (C/L) and the 4th letter (E/T).",
                              "Change the 1st letter: LASE – not a word.", "Change the 4th letter: CAST – a word. CAST → LAST works."], "CAST"),
         ("HOME → ? → HOLD", ["The 3rd letters (M/L) and the 4th letters (E/D) are different.",
                              "Change the 3rd letter: HOLE – a word. HOLE → HOLD works.", "Change the 4th letter: HOMD – not a word."], "HOLE")],
        ["Changing two letters in one step.",
         "Choosing a word that is one step from the first word but two from the last.",
         "Changing a letter that is the same in both words."])
    return dict(short="Word Ladders", title="Word Ladders: One Letter at a Time",
                meta="11+ verbal reasoning word ladders: 1000 questions on changing one letter at a time to turn one word into another, with answers.",
                kb="Change one letter at each step",
                ks="Find the two letters that differ between the first and last words. The middle word changes just one of them and must be a real word.",
                std="Word ladders: find the word that links two words when one letter changes at each step",
                body=body, sets=sets,
                faq=[("How many letters change at each step?", "Exactly one. The other letters stay the same and in the same place."),
                     ("How do I find the middle word?", "Spot the two letters that differ, then change one of them. Check the word you make is real and is one step from the last word."),
                     ("Can the letters move around?", "No. Each letter stays in its place; you only swap one letter for another.")])


UNITS = [("hidden-words", 10, hidden_words), ("missing-letter", 11, missing_letter), ("move-a-letter", 12, move_letter),
         ("compound-words", 13, compound_words), ("synonyms", 14, synonyms), ("antonyms", 15, antonyms),
         ("odd-two-out", 16, odd_two), ("word-analogies", 17, word_analogies), ("missing-three-letters", 18, missing_three),
         ("word-ladders", 19, word_ladders)]
