# -*- coding: utf-8 -*-
"""11+ Verbal Reasoning: question types made from letters and numbers (1000 questions each)."""
from sci_common import item, lesson

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ABC = "<p class='abc'><b>A B C D E F G H I J K L M N O P Q R S T U V W X Y Z</b></p>"


def sh(c, k):
    return A[(A.index(c) + k) % 26]


def mirror(c):
    return A[25 - A.index(c)]


def sg(k):
    return "+%d" % k if k > 0 else "−%d" % -k


def mcq(q, ans, wrong, e):
    w = []
    for x in wrong:
        x = str(x)
        if x != str(ans) and x not in w:
            w.append(x)
    if len(w) < 3:
        return None
    return item(q, str(ans), w[:3], e)


# A short word list for the code questions (common words, British spelling)
WORDS = """
able acid aged also arch area army arts aunt away baby back bake band bank barn bath bead beak bean bear beat bell belt bend best bike bird bite blue boat body bold bone book boot born bowl brag bush busy cake calm came camp card care cart case cash cast cave chat chin chip city clap claw clay clip coat code coin cold come cook cool cope corn cost crab crew crop crow cube cups cute dame damp dare dark dart date dawn days dear deck deep deer desk dial dice dine dirt dish dive dock does dome door dose dove down drag draw drip drop drum duck dusk dust each earn east easy edge exit face fact fade fair fame farm fast fate fawn fear feast feet felt fern film find fine fire firm fish fist five flag flat flew flip flock flow foal foam fold folk fond food fork form fort four frog from fuel fume gain game gate gave gear gift girl give glad glow glue goal goat gold golf good gown grab gram grew grin grip grow gulp hail hair half hall hand hard harm hat have hawk head heal heap heat herb hero hide high hike hill hint hive hold hole home hope horn hose host hour huge hung hunt idea inch into iron item jams jaw joke jump just keen kept kind king kite knot lace lamb lamp land lane last late lead leaf lean left lend lens life lift like lime line lion list live load loaf lock loft long lord lose loud love luck lump made mail main make mane many mark mask meal melt mild milk mine mint mist mole mood moon more most moth move much mule name near neat neck nest news next nice note oval oven over pace pack page paid pain pair palm park part past path peak pear pick pile pine pink pint plan play plot plum poem pole pond pony pool port post pour pram prey prom pull pump pure push race raft rain ramp rang rate read reap rest rice rich ride ring ripe rise road roam robe rock rode role roof room rope rose ruby rude rule rush rust safe sage said sail salt same sand sang save scar seal seat seed shed ship shoe shop shot show shut sick side sign silk sing sink site size skip slab slip slot slow snap snow soak soap sock soft soil sold sole song soup sour spin spot star stay stem step stir stop such suit sung swan swim tail take tale talk tame tank tape team tear tent term than them then they thin tide tidy time tiny tire told tone took tool torn town toys trap tray tree trip true tube tune twig type unit upon used vase very vest view vote wade wait wake walk wand want warm warn wash wave wear west what when whip wide wife wild wind wine wing wipe wise wish wolf word wore work worm wrap yard yarn year yell yolk zone
ant arm art ask bag bat bed bee big bin box boy bud bug bun bus cab cap car cat cot cow cry cub cup cut dad den dig dog dot dry ear eat egg elf end fan fed few fig fin fit fix fly fog fox fun fur gap gas gem got gum gun hat hen hid hip hit hop hot hug hum hut ice ink jam jar jet jog joy jug key kid kit lab lap leg let lid lip log lot low mad map mat men met mix mop mud mug nap net new nod not now nut oak oar odd oil old one owl own pad pan paw pea pen pet pie pig pin pit pot pub pup put rag ram ran rat raw red rib rid rim rip rob rod row rub rug run sad sat saw sea set sew shy sip sit six ski sky sly sob son sow spy sum sun tab tag tan tap tar tea ten tie tin tip toe top toy tub tug two use van vet wag war was wax way web wet wig win wit won yak yes yet zip zoo
apple beach bread brick brush candy chair chalk cloud crown dance dream drink eagle earth feast field flame flute fruit ghost giant glass globe grape grass green heart horse house juice knife lemon light lunch magic metal money month mouse music night ocean onion paint paper party peach pearl piano pilot place plane plant plate queen quiet radio river robin rocky round salad sauce scarf seven shark sheep shelf shell shirt skate slide smile snake space spoon sport stamp stone storm story sugar table teeth tiger toast tooth tower train treat truck uncle under watch water whale wheel world wrist yacht zebra planet stream garden winter summer castle bridge carpet silver parrot rabbit kitten basket bucket butter button candle carrot circle cousin dragon finger flower forest friend ginger hammer insect island jacket ladder lizard market monkey orange pencil pepper pillow pirate pocket potato puppet puzzle rocket saddle school shadow spider spring stable ticket tomato turtle wallet window wizard yellow
""".split()
WORDS = sorted({w for w in WORDS if w.isalpha() and w == w.lower() and w not in ("candy",)})
W4 = [w for w in WORDS if len(w) in (3, 4, 5) and len(set(w)) == len(w)]


# ------------------------------------------------------------ 1. letter series
def letter_series(G):
    def one(R, lv):
        kind = R.random()
        n = 5 if lv < 0.5 else R.choice((5, 6))
        if lv < 0.25 or (lv < 0.5 and kind < 0.3):          # single letters, one step
            k = R.choice((1, 2, 3, 4, -1, -2) if lv < 0.15 else (2, 3, 4, 5, -1, -2, -3, -4))
            n = R.choice((4, 5, 6))
            s = A.index(R.choice(A))
            seq = [A[(s + k * i) % 26] for i in range(n + 1)]
            if R.random() < 0.35:                                  # a gap in the middle
                g = R.randint(1, n - 1)
                show = " ".join("?" if i == g else seq[i] for i in range(n + 1))
                wr = [sh(seq[g], 1), sh(seq[g], -1), sh(seq[g], k), sh(seq[g], -k)]
                e = "Each letter moves %s, so the missing letter is <b>%s</b>." % (sg(k), seq[g])
                return mcq("Find the missing letter in the series.<br><b>%s</b>" % show, seq[g], wr, e)
            wr = [A[(s + (k + d) * n) % 26] for d in (1, -1, 2)] + [A[(s + k * n + 1) % 26]]
            e = "Each letter moves %s: %s → <b>%s</b>." % (sg(k), " ".join(seq[:-1]), seq[-1])
            q = "Find the next letter in the series.<br><b>%s ?</b>" % " ".join(seq[:-1])
            return mcq(q, seq[-1], wr, e)
        if lv < 0.6 or kind < 0.4:                           # pairs, each letter has its own step
            k1 = R.choice((1, 2, 3, -1, -2) if lv < 0.45 else (1, 2, 3, 4, 5, -1, -2, -3, -4))
            k2 = R.choice((1, 2, 3, -1, -2) if lv < 0.45 else (1, 2, 3, 4, 5, -1, -2, -3, -4))
            a, b = A.index(R.choice(A)), A.index(R.choice(A))
            seq = [A[(a + k1 * i) % 26] + A[(b + k2 * i) % 26] for i in range(n + 1)]
            ans = seq[-1]
            x, y = A[(a + k1 * n) % 26], A[(b + k2 * n) % 26]
            wr = [sh(x, 1) + y, x + sh(y, 1), sh(x, -1) + y, x + sh(y, -1), y + x]
            R.shuffle(wr)
            e = "First letters move %s (%s), second letters move %s (%s), so the next pair is <b>%s</b>." % (
                sg(k1), " ".join(p[0] for p in seq[:-1]), sg(k2), " ".join(p[1] for p in seq[:-1]), ans)
            q = "Find the next pair of letters in the series.<br><b>%s ?</b>" % " ".join(seq[:-1])
            f = R.random()
            if f < 0.3:                                          # a missing pair in the middle
                g = R.randint(1, n - 1)
                x, y = seq[g]
                wr = [sh(x, 1) + y, x + sh(y, 1), sh(x, -1) + y, x + sh(y, -1), y + x]
                return mcq("Find the missing pair of letters in the series.<br><b>%s</b>" % " ".join("?" if i == g else p for i, p in enumerate(seq)),
                           seq[g], wr, "First letters move %s and second letters move %s, so the missing pair is <b>%s</b>." % (sg(k1), sg(k2), seq[g]))
            if f < 0.45:                                         # which pair would come two places later
                a2 = A[(a + k1 * (n + 1)) % 26] + A[(b + k2 * (n + 1)) % 26]
                wr = [ans, sh(a2[0], 1) + a2[1], a2[0] + sh(a2[1], -1), a2[::-1]]
                return mcq("The series carries on in the same way. Which pair comes <b>two places</b> after the last pair shown?<br><b>%s</b>" % " ".join(seq[:-1]),
                           a2, wr, "The next pair is %s, and the one after that is <b>%s</b>." % (ans, a2))
            return mcq(q, ans, wr, e)
        # growing steps (+1, +2, +3 ...) or a two-letter pair where one letter grows
        a, b = A.index(R.choice(A)), A.index(R.choice(A))
        st = R.choice((1, 2))
        k2 = R.choice((1, -1, 2, -2, 3))
        pos, steps = [a], []
        for i in range(n):
            steps.append(st + i)
            pos.append(pos[-1] + st + i)
        seq = [A[pos[i] % 26] + A[(b + k2 * i) % 26] for i in range(n + 1)]
        ans = seq[-1]
        x, y = ans
        wr = [sh(x, -1) + y, sh(x, 1) + y, x + sh(y, 1), A[(pos[-2] + steps[-2]) % 26] + y]
        R.shuffle(wr)
        e = "The first letters move %s, then %s, then %s … (one more each time); the second letters move %s. Next: <b>%s</b>." % (
            sg(steps[0]), sg(steps[1]), sg(steps[2]), sg(k2), ans)
        q = "Find the next pair of letters in the series.<br><b>%s ?</b>" % " ".join(seq[:-1])
        return mcq(q, ans, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Write the alphabet at the top of your page and count the jumps between letters. "
        "With pairs, look at the <b>first letters</b> on their own and then the <b>second letters</b> on their own.</p>" + ABC
        + "<p>After Z the alphabet starts again at A (Y +3 → B).</p>",
        [("AC  BD  CE  DF  ?", ["First letters: A B C D (+1) → E.", "Second letters: C D E F (+1) → G."], "EG"),
         ("ZB  XE  VH  TK  ?", ["First letters: Z X V T (−2) → R.", "Second letters: B E H K (+3) → N."], "RN")],
        ["Counting the letter you start on as one of the steps (from C to F is +3, not +4).",
         "Forgetting that the series can go backwards through the alphabet.",
         "Working out only the first letter and guessing the second."])
    return dict(short="Letter Series", title="Letter Series: Find the Next Letters",
                meta="11+ verbal reasoning letter series practice: 1000 questions from easy to exam level. Find the next letter or pair of letters, with answers and explanations.",
                kb="Count the jumps for each letter on its own",
                ks="Write out A–Z, then find the step for the first letters and for the second letters. After Z, start again at A.",
                std="Letter series: find the next letter or pair of letters by spotting the pattern of jumps through the alphabet",
                body=body, sets=sets,
                faq=[("How do I get faster at letter series?", "Learn the position of each letter (A=1 … Z=26) and the halfway letters such as E=5, J=10, O=15, T=20. Then you can count jumps quickly."),
                     ("What if the steps keep changing?", "Write the step between each pair of letters under the series. You may see +1, +2, +3 … or two steps that take turns."),
                     ("Does the series wrap round the alphabet?", "Yes. In most 11+ tests, after Z you carry on from A, and before A you go back to Z.")])


# ------------------------------------------------------------ 2. number series
def number_series(G):
    def one(R, lv):
        n = 5 if lv < 0.6 else 6
        r = R.random()
        if lv < 0.2 or (lv < 0.4 and r < 0.5):
            d = R.randint(2, 9) if lv < 0.2 else R.randint(3, 15)
            if R.random() < 0.35:
                d = -d
            s = R.randint(1, 30) if d > 0 else R.randint(-d * n + 1, -d * n + 40)
            seq = [s + d * i for i in range(n + 1)]
            why = "Each number goes up by %d." % d if d > 0 else "Each number goes down by %d." % -d
            wr = [seq[-1] + 1, seq[-1] - 1, seq[-1] + d, seq[-2] + 2 * d + (1 if d > 0 else -1)]
        elif lv < 0.55 and r < 0.6 or r < 0.25:
            k = R.choice((2, 3)) if lv < 0.7 else R.choice((2, 3, 4))
            s = R.randint(1, 6)
            seq = [s * k ** i for i in range(n + 1)]
            if seq[-1] > 3000:
                return None
            why = "Each number is multiplied by %d." % k
            wr = [seq[-1] + seq[-2], seq[-2] * (k + 1), seq[-1] - k, seq[-1] + k]
        elif r < 0.5:                                         # growing differences
            s, d0, g = R.randint(1, 20), R.randint(1, 5), R.choice((1, 2))
            seq = [s]
            for i in range(n):
                seq.append(seq[-1] + d0 + g * i)
            diffs = [seq[i + 1] - seq[i] for i in range(n)]
            why = "The gaps grow: %s, so the next gap is %d." % (", ".join("+%d" % x for x in diffs[:-1]), diffs[-1])
            wr = [seq[-2] + diffs[-2], seq[-1] + 1, seq[-1] + g, seq[-2] + diffs[-1] + g]
        elif r < 0.72:                                        # two series taking turns
            a, b = R.randint(1, 20), R.randint(30, 60)
            da, db = R.randint(2, 6), -R.randint(1, 5)
            seq = []
            for i in range(n + 1):
                seq.append(a + da * (i // 2) if i % 2 == 0 else b + db * (i // 2))
            why = "Two series take turns: %s (%s each time) and %s (%s each time)." % (
                ", ".join(str(x) for x in seq[0::2][:-1] if True), sg(da), ", ".join(str(x) for x in seq[1::2]), sg(db))
            if n % 2 == 0:
                why = "Two series take turns: %s (%s each time) and %s (%s each time)." % (
                    ", ".join(str(x) for x in seq[0:n:2]), sg(da), ", ".join(str(x) for x in seq[1:n:2]), sg(db))
            nxt = seq[-1]
            other = seq[-2] + (da if n % 2 == 1 else db)
            wr = [other, nxt + 1, nxt - 1, seq[-3] if len(seq) > 3 else nxt + 2]
        elif r < 0.85:                                        # squares or cubes
            off = R.randint(1, 5)
            p = 2 if R.random() < 0.75 else 3
            seq = [(off + i) ** p for i in range(n + 1)]
            if R.random() < 0.4:
                c = R.choice((1, -1, 2))
                seq = [x + c for x in seq]
                why = "These are the %s numbers %s %d: %d² … so next is %d." % ("square" if p == 2 else "cube", "plus" if c > 0 else "minus", abs(c), off, seq[-1]) if p == 2 else "These are cube numbers %s %d." % ("plus" if c > 0 else "minus", abs(c))
            else:
                why = "These are %s numbers: %s." % ("square" if p == 2 else "cube", ", ".join("%d%s" % (off + i, "²" if p == 2 else "³") for i in range(n + 1)))
            wr = [seq[-1] + 1, seq[-1] - 1, 2 * seq[-2] - seq[-3], seq[-2] + (seq[-2] - seq[-3]) + 1]
        else:                                                 # add the two before
            a, b = R.randint(1, 6), R.randint(1, 8)
            seq = [a, b]
            while len(seq) < n + 1:
                seq.append(seq[-1] + seq[-2])
            why = "Each number is the sum of the two before it (%d + %d = %d)." % (seq[-3], seq[-2], seq[-1])
            wr = [seq[-1] + 1, seq[-2] * 2, seq[-1] - 1, seq[-2] + (seq[-2] - seq[-3])]
        if min(seq) < 0:
            return None
        form = R.random()
        if form < 0.2 and len(seq) >= 6:                       # a gap in the middle
            g = R.randint(2, len(seq) - 3)
            show = ", ".join("?" if i == g else str(x) for i, x in enumerate(seq))
            v = seq[g]
            wr = [v + 1, v - 1, seq[g - 1] + seq[g + 1] - v + 2 if seq[g - 1] + seq[g + 1] - v + 2 != v else v + 2, v + (seq[g + 1] - seq[g - 1])]
            return mcq("What is the missing number in this series?<br><b>%s</b>" % show, v, [x for x in wr if x >= 0],
                       "%s So the missing number is <b>%d</b>." % (why, v))
        if form < 0.35:                                         # the next two numbers
            nxt = seq[-1]
            q = "What are the next two numbers in the series?<br><b>%s, ?, ?</b>" % ", ".join(str(x) for x in seq[:-2])
            ans = "%d, %d" % (seq[-2], nxt)
            wr = ["%d, %d" % (seq[-2], x) for x in wr if x >= 0 and x != nxt][:2] + ["%d, %d" % (seq[-2] + 1, nxt + 1), "%d, %d" % (nxt, seq[-2])]
            return mcq(q, ans, wr, "%s The next two numbers are <b>%s</b>." % (why, ans))
        if form < 0.5 and len(seq) >= 6:                       # one number is wrong
            g = R.randint(1, len(seq) - 2)
            bad = seq[g] + R.choice((1, -1, 2, -2, 10))
            if bad < 0 or bad in seq:
                return None
            show = seq[:g] + [bad] + seq[g + 1:]
            return mcq("One number in this series is wrong. Which one?<br><b>%s</b>" % ", ".join(str(x) for x in show), bad,
                       [x for i, x in enumerate(show) if i != g and i not in (0,)][:5],
                       "%s So <b>%d</b> should be %d." % (why, bad, seq[g]))
        q = "What number comes next?<br><b>%s, ?</b>" % ", ".join(str(x) for x in seq[:-1])
        e = "%s The answer is <b>%d</b>." % (why, seq[-1])
        return mcq(q, seq[-1], [x for x in wr if x >= 0], e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Write the <b>gap</b> between each pair of numbers underneath the series. Most series follow one of a few rules: "
        "add or take away the same number, multiply, gaps that grow, two series taking turns, square numbers, or adding the two numbers before.</p>",
        [("4, 9, 14, 19, ?", ["The gaps are +5, +5, +5.", "19 + 5 = 24."], "24"),
         ("2, 3, 5, 8, 12, ?", ["The gaps are +1, +2, +3, +4.", "The next gap is +5: 12 + 5 = 17."], "17"),
         ("40, 3, 36, 6, 32, ?", ["Odd places: 40, 36, 32 (−4). Even places: 3, 6 (+3).", "The next number is in an even place: 6 + 3 = 9."], "9")],
        ["Looking only at the last two numbers instead of all the gaps.",
         "Missing two series that take turns, because the numbers jump up and down.",
         "Adding the gap again when the gaps themselves are growing."])
    return dict(short="Number Series", title="Number Series: What Comes Next?",
                meta="11+ verbal reasoning number series: 1000 practice questions from easy to exam level, including growing gaps, two series and square numbers, with explanations.",
                kb="Write the gaps under the numbers",
                ks="Most series add, take away or multiply. If the gaps change, look at the gaps themselves, or at every second number.",
                std="Number series: find the next number by working out the rule (equal steps, multiplying, growing gaps, alternating series, squares)",
                body=body, sets=sets,
                faq=[("What are the most common rules?", "Adding or subtracting the same number, multiplying, gaps that grow by one each time, and two series that take turns."),
                     ("How do I spot two series taking turns?", "If the numbers go up and down, look at the 1st, 3rd and 5th numbers, then the 2nd, 4th and 6th."),
                     ("Should I learn square numbers?", "Yes. Knowing 1, 4, 9, 16, 25, 36, 49, 64, 81, 100 and 121, 144 makes these questions much faster.")])


# ------------------------------------------------------------ 3. letter codes (shifts and mirror)
def letter_codes(G):
    def enc(w, rule):
        kind, k = rule
        if kind == "shift":
            return "".join(sh(c, k) for c in w)
        if kind == "pos":
            return "".join(sh(c, k * (i + 1)) for i, c in enumerate(w))
        return "".join(mirror(c) for c in w)

    def dec(w, rule):
        kind, k = rule
        if kind == "shift":
            return "".join(sh(c, -k) for c in w)
        if kind == "pos":
            return "".join(sh(c, -k * (i + 1)) for i, c in enumerate(w))
        return "".join(mirror(c) for c in w)

    def say(rule):
        kind, k = rule
        if kind == "shift":
            return "each letter moves %s in the alphabet" % sg(k)
        if kind == "pos":
            return "the 1st letter moves %s, the 2nd %s, the 3rd %s and so on" % (sg(k), sg(2 * k), sg(3 * k))
        return "each letter is swapped with its mirror letter (A↔Z, B↔Y, C↔X …)"

    def one(R, lv):
        if lv < 0.3:
            rule = ("shift", R.choice((1, 2, 3, -1)))
        elif lv < 0.6:
            rule = R.choice((("shift", R.choice((2, 3, 4, 5, -2, -3))), ("mirror", 0)))
        else:
            rule = R.choice((("pos", 1), ("pos", -1), ("mirror", 0), ("shift", R.choice((4, 5, 6, -4, -5)))))
        pool = [w for w in WORDS if (3 if lv < 0.5 else 4) <= len(w) <= (4 if lv < 0.5 else 6)]
        a, b = R.sample(pool, 2)
        A1, B1 = a.upper(), b.upper()
        ca, cb = enc(A1, rule), enc(B1, rule)
        alts = [("shift", rule[1] + 1 if rule[0] != "mirror" else 1), ("shift", rule[1] - 1 if rule[0] != "mirror" else -1),
                ("shift", -rule[1] if rule[0] != "mirror" else 2), ("pos", 1 if rule != ("pos", 1) else -1)]
        if R.random() < 0.5:
            q = "If the code for <b>%s</b> is <b>%s</b>, what is the code for <b>%s</b>?" % (A1, ca, B1)
            wr = [enc(B1, r) for r in alts if r != rule] + [cb[:-1] + sh(cb[-1], 1)]
            e = "In the code %s. So %s → <b>%s</b>." % (say(rule), B1, cb)
            return mcq(q, cb, wr, e)
        q = "If <b>%s</b> is written as <b>%s</b>, what does <b>%s</b> mean?" % (A1, ca, cb)
        wr = [enc(cb, r) for r in alts if enc(cb, r) != B1] + [dec(cb, r) for r in alts if r != rule]
        R.shuffle(wr)
        e = "In the code %s. Work backwards: %s → <b>%s</b>." % (say(rule), cb, B1)
        return mcq(q, B1, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Line up the word and its code letter by letter and count how far each letter moves. "
        "Check the rule on every letter before you use it, then apply the same rule to the new word. "
        "If you are working backwards from a code, move the letters the <b>other</b> way.</p>" + ABC,
        [("If CAT is DBU, what is DOG?", ["C→D, A→B, T→U: every letter moves +1.", "D→E, O→P, G→H."], "EPH"),
         ("If LAMP is OZNK, what is BOX?", ["L→O, A→Z: these are mirror letters (A↔Z, L↔O).", "B→Y, O→L, X→C."], "YLC")],
        ["Moving the letters the same way when you are decoding (you must move them back).",
         "Checking only the first letter: some codes move each letter a different amount.",
         "Losing count when the code goes past Z and back to A."])
    return dict(short="Letter Codes", title="Letter Codes: Crack the Code",
                meta="11+ verbal reasoning letter codes: 1000 questions on letter shift codes and mirror codes, from easy to exam level, with step-by-step answers.",
                kb="Match each letter to its code letter",
                ks="Find how far each letter moves (or whether it is a mirror code), check it on every letter, then use the same rule.",
                std="Letter codes: work out how a word is turned into a code (letter shifts, position shifts or mirror letters) and use the rule to encode or decode",
                body=body, sets=sets,
                faq=[("What is a mirror code?", "A becomes Z, B becomes Y, C becomes X and so on. Each pair of letters adds up to 27 if A=1 and Z=26."),
                     ("How do I decode quickly?", "Do the opposite of the rule. If the code moved each letter +2, move each code letter −2."),
                     ("Why should I check every letter?", "Some codes move the 1st letter +1, the 2nd +2 and the 3rd +3. Checking only one letter would give the wrong rule.")])


# ------------------------------------------------------------ 4. number codes
def number_codes(G):
    def one(R, lv):
        lo, hi = (4, 4) if lv < 0.35 else (4, 5) if lv < 0.7 else (5, 6)
        bases = [w for w in WORDS if lo <= len(w) <= hi and len(set(w)) == len(w)]
        w = R.choice(bases)
        sub = [x for x in WORDS if x != w and len(x) >= 3 and len(set(x)) == len(x) and set(x) <= set(w)]
        if not sub:
            return None
        v = R.choice(sub)
        digs = R.sample(range(1, 10), len(w))
        code = {c: d for c, d in zip(w, digs)}
        cw = "".join(str(code[c]) for c in w)
        cv = "".join(str(code[c]) for c in v)
        W, V = w.upper(), v.upper()
        if R.random() < 0.55:
            q = "If <b>%s</b> is written as <b>%s</b>, how is <b>%s</b> written in the same code?" % (W, cw, V)
            wr = [cv[::-1], cv[1:] + cv[0], cv[:-1] + str((int(cv[-1]) % 9) + 1), cv[0] + cv[2:] + cv[1] if len(cv) > 2 else cv + "1"]
            e = "%s. So %s = <b>%s</b>." % (", ".join("%s = %d" % (c.upper(), code[c]) for c in w), V, cv)
            return mcq(q, cv, wr, e)
        others = [x for x in sub if x != v and len(x) == len(v)]
        fakes = ["".join(R.sample(v, len(v))) for _ in range(6)]
        wr = [x.upper() for x in others] + [x.upper() for x in fakes if x != v]
        R.shuffle(wr)
        q = "If <b>%s</b> is written as <b>%s</b>, what does <b>%s</b> stand for?" % (W, cw, cv)
        e = "%s. So %s = <b>%s</b>." % (", ".join("%d = %s" % (code[c], c.upper()) for c in w), cv, V)
        return mcq(q, V, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Each letter has its own number. Write the letters of the word above the numbers of its code, "
        "then read off the numbers you need for the new word, one letter at a time.</p>",
        [("If STAMP is 41736, how is MAST written?", ["S=4, T=1, A=7, M=3, P=6.", "M A S T → 3 7 4 1."], "3741"),
         ("If PLATE is 52469, what does 6429 stand for?", ["P=5, L=2, A=4, T=6, E=9.", "6 4 2 9 → T A L E."], "TALE")],
        ["Copying the code in the order of the first word instead of the new word.",
         "Mixing up two numbers when you write the code for each letter.",
         "Choosing an answer that is not a real word when decoding."])
    return dict(short="Number Codes", title="Number Codes: Letters as Numbers",
                meta="11+ verbal reasoning number codes: 1000 questions where words are written as numbers. Encode and decode words, from easy to exam level, with answers.",
                kb="Write each letter above its number",
                ks="Each letter always has the same number. Make a key (S=4, T=1 …), then use it for the new word.",
                std="Number codes: use the code for one word to write or read another word made from the same letters",
                body=body, sets=sets,
                faq=[("Do letters always keep the same number?", "Yes. In these questions each letter has one number, and no two letters share a number."),
                     ("What is the quickest method?", "Write a small key, for example S=4 T=1 A=7, before you start. It stops you mixing up the numbers."),
                     ("How do I check my answer?", "Turn your answer back into letters with the key. It should spell the word in the question.")])


# ------------------------------------------------------------ 5. letter analogies
def letter_analogies(G):
    def one(R, lv):
        L = 2 if lv < 0.6 else R.choice((2, 3))
        kind = R.random()
        if lv < 0.3 or kind < 0.5:
            ks = [R.choice((1, 2, 3, -1, -2)) for _ in range(L)] if lv >= 0.3 else [R.choice((1, 2, 3, -1))] * L
            f = lambda p: "".join(sh(c, k) for c, k in zip(p, ks))
            why = "each letter moves " + ", ".join(sg(k) for k in ks) if len(set(ks)) > 1 else "each letter moves %s" % sg(ks[0])
        elif kind < 0.75:
            f = lambda p: "".join(mirror(c) for c in p)
            why = "each letter becomes its mirror letter (A↔Z, B↔Y …)"
        else:
            k = R.choice((1, 2, -1))
            f = lambda p: "".join(sh(c, k) for c in p[::-1])
            why = "the letters are reversed and then each moves %s" % sg(k)
        a = "".join(R.choice(A) for _ in range(L))
        b = "".join(R.choice(A) for _ in range(L))
        if a == b:
            return None
        fa, fb = f(a), f(b)
        wr = [fb[:-1] + sh(fb[-1], 1), sh(fb[0], 1) + fb[1:], fb[::-1], "".join(sh(c, 1) for c in b), "".join(mirror(c) for c in b)]
        R.shuffle(wr)
        q = "Find the letters that complete the sentence in the best way.<br><b>%s</b> is to <b>%s</b> as <b>%s</b> is to <b>?</b>" % (a, fa, b)
        e = "From %s to %s %s. Do the same to %s: <b>%s</b>." % (a, fa, why, b, fb)
        fq = R.random()
        if fq < 0.3:                                            # the third part is missing
            back = [x for x in ["".join(sh(c, 1) for c in b), b[::-1], b[:-1] + sh(b[-1], 1), sh(b[0], -1) + b[1:], fb] if x != b]
            if any(f(x) == fb for x in back):
                return None
            return mcq("Find the letters that complete the sentence in the best way.<br><b>%s</b> is to <b>%s</b> as <b>?</b> is to <b>%s</b>" % (a, fa, fb),
                       b, back, "From %s to %s %s. Which letters change in the same way to make %s? <b>%s</b>." % (a, fa, why, fb, b))
        if fq < 0.45:                                           # which pair follows the same rule
            c = "".join(R.choice(A) for _ in range(L))
            good = "%s → %s" % (c, f(c))
            bad = ["%s → %s" % (c, x) for x in ("".join(sh(ch, 1) for ch in c), c[::-1], "".join(mirror(ch) for ch in c) if f(c) != "".join(mirror(ch) for ch in c) else c[1:] + c[0], f(c)[:-1] + sh(f(c)[-1], 1)) if x != f(c)]
            return mcq("Which pair follows the same rule as <b>%s → %s</b>?" % (a, fa), good, bad,
                       "In %s → %s, %s. Only <b>%s</b> does the same." % (a, fa, why, good))
        return mcq(q, fb, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Find exactly how the first group of letters changes into the second (how far each letter moves, a mirror swap, or a reversal). "
        "Then make the same change to the third group.</p>" + ABC,
        [("CF is to DG as PS is to ?", ["C→D (+1), F→G (+1).", "P→Q, S→T."], "QT"),
         ("AY is to ZB as DW is to ?", ["A↔Z and Y↔B are mirror letters.", "D↔W, W↔D."], "WD")],
        ["Using a rule that works for the first letter but not for the second.",
         "Counting a mirror swap as a big jump forward.",
         "Applying the rule to the answer pair instead of the third group."])
    return dict(short="Letter Analogies", title="Letter Analogies: AB Is to CD As …",
                meta="11+ verbal reasoning letter analogies: 1000 questions such as 'AB is to CD as PQ is to ?', with letter shifts, mirror letters and reversals.",
                kb="Find the change, then make the same change",
                ks="Work out how each letter changes from the first group to the second, then do exactly the same to the third group.",
                std="Letter analogies: complete pairs of letter groups by finding the change (shifts, mirror letters, reversal)",
                body=body, sets=sets,
                faq=[("Do both letters always move the same amount?", "No. In harder questions the first letter might move +1 and the second −2, so check each letter."),
                     ("What is a mirror pair?", "Letters the same distance from each end of the alphabet: A and Z, B and Y, C and X, M and N."),
                     ("How can I check my answer?", "Put your answer into the sentence and check that the same change happens in both pairs.")])


# ------------------------------------------------------------ 6. number connections
RULES = [
    ("a + b", lambda a, b: a + b, 0),
    ("a × b", lambda a, b: a * b, 0),
    ("a − b", lambda a, b: a - b, 0),
    ("(a + b) × 2", lambda a, b: (a + b) * 2, 1),
    ("a × b + 1", lambda a, b: a * b + 1, 1),
    ("a × b − 1", lambda a, b: a * b - 1, 1),
    ("(a + b) ÷ 2", lambda a, b: (a + b) // 2 if (a + b) % 2 == 0 else None, 1),
    ("a × 2 + b", lambda a, b: a * 2 + b, 2),
    ("a + b + 5", lambda a, b: a + b + 5, 2),
    ("a × b ÷ 2", lambda a, b: a * b // 2 if a * b % 2 == 0 else None, 2),
    ("(a − b) × 3", lambda a, b: (a - b) * 3, 2),
    ("a × a + b", lambda a, b: a * a + b, 2),
]


def number_connections(G):
    def one(R, lv):
        top = 0 if lv < 0.3 else 1 if lv < 0.65 else 2
        cands = [r for r in RULES if r[2] <= top and (r[2] == top or R.random() < 0.35)]
        name, f, _ = R.choice(cands)
        rows = []
        for _ in range(3):
            a, b = R.randint(2, 12 if top < 2 else 15), R.randint(1, 10)
            if "−" in name and a <= b:
                a, b = b + R.randint(1, 6), a
            v = f(a, b)
            if v is None or v < 0 or v > 400:
                return None
            rows.append((a, b, v))
        for nm, g, _ in RULES:                                   # the first two must fit only one rule
            if nm != name and all(g(a, b) == v for a, b, v in rows[:2]):
                return None
        (a1, b1, v1), (a2, b2, v2), (a3, b3, v3) = rows
        q = "Find the missing number. The numbers in each group are worked out in the same way.<br><b>%d (%d) %d &nbsp; %d (%d) %d &nbsp; %d (?) %d</b>" % (a1, v1, b1, a2, v2, b2, a3, b3)
        wr = []
        for nm, g, _ in RULES:
            if nm != name:
                x = g(a3, b3)
                if x is not None and x >= 0:
                    wr.append(x)
        R.shuffle(wr)
        wr = [v3 + 1, v3 - 1] + wr if lv < 0.3 else wr + [v3 + 1]
        rule = name.replace("a", "first").replace("b", "second")
        fq = R.random()
        if fq < 0.25:
            others = [nm.replace("a", "first").replace("b", "second") for nm, g, _ in RULES
                      if nm != name and not all(g(x, y) == v for x, y, v in rows)]
            R.shuffle(others)
            return mcq("In each group the number in brackets is made from the two outside numbers in the same way.<br><b>%d (%d) %d &nbsp; %d (%d) %d &nbsp; %d (%d) %d</b><br>Which rule is used?" % (
                a1, v1, b1, a2, v2, b2, a3, v3, b3), rule, others,
                "Test each rule on every group: %s. The rule is <b>%s</b>." % ("; ".join(name.replace("a", str(x)).replace("b", str(y)) + " = %d" % v for x, y, v in rows), rule))
        if fq < 0.4:
            bad = v3 + R.choice((1, -1, 2, 3))
            if bad < 0:
                return None
            gs = ["%d (%d) %d" % (a1, v1, b1), "%d (%d) %d" % (a2, v2, b2), "%d (%d) %d" % (a3, bad, b3)]
            a4, b4 = R.randint(2, 12), R.randint(1, 10)
            v4 = f(a4, b4)
            if v4 is None or v4 < 0 or "−" in name and a4 <= b4:
                return None
            gs.append("%d (%d) %d" % (a4, v4, b4))
            return mcq("Three of these groups follow the same rule. Which group does <b>not</b>?", gs[2], [gs[0], gs[1], gs[3]],
                       "The rule is %s. For %d and %d it gives %d, not %d, so <b>%s</b> is the odd one out." % (rule, a3, b3, v3, bad, gs[2]))
        e = "The middle number is %s: %s. So %s = <b>%d</b>." % (rule, "; ".join(
            name.replace("a", str(a)).replace("b", str(b)) + " = %d" % v for a, b, v in rows[:2]), name.replace("a", str(a3)).replace("b", str(b3)), v3)
        return mcq(q, v3, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Each group has an outside number on the left, one on the right and the answer in brackets. "
        "Try simple rules on the <b>first group</b> (add, multiply, take away), then check the rule on the <b>second group</b> before using it.</p>",
        [("3 (15) 5 &nbsp; 4 (24) 6 &nbsp; 2 (?) 7", ["3 × 5 = 15 and 4 × 6 = 24: multiply.", "2 × 7 = 14."], "14"),
         ("6 (20) 4 &nbsp; 3 (16) 5 &nbsp; 7 (?) 2", ["6 + 4 = 10, 10 × 2 = 20. 3 + 5 = 8, 8 × 2 = 16.", "(7 + 2) × 2 = 18."], "18")],
        ["Using a rule that fits the first group but not the second.",
         "Doing the steps in the wrong order, for example multiplying before adding when the rule is (a + b) × 2.",
         "Taking away the wrong way round."])
    return dict(short="Number Connections", title="Number Connections: Find the Missing Number",
                meta="11+ verbal reasoning number connections: 1000 'missing number in brackets' questions from easy to exam level, with the rule explained each time.",
                kb="Test a rule on two groups, then use it",
                ks="Try add, take away and multiply on the first group. The rule must also work for the second group before you use it on the third.",
                std="Number connections: find the rule linking the outside numbers to the number in brackets and use it on a new group",
                body=body, sets=sets,
                faq=[("Which rules come up most?", "Add, multiply and take away, then two-step rules such as (a + b) × 2, a × b + 1 or a × 2 + b."),
                     ("Why must I check the second group?", "Several rules can give the same answer for one group. Only the right rule works for both."),
                     ("What if nothing works?", "Try two steps: multiply then add or take away 1, or add the numbers and double.")])


# ------------------------------------------------------------ 7. letters for numbers
def letters_numbers(G):
    def one(R, lv):
        n = 5
        vals = sorted(R.sample(range(1, 13 if lv < 0.5 else 25), n))
        L = A[:n]
        val = dict(zip(L, vals))
        for _ in range(30):
            if lv < 0.3:
                x, y = R.sample(L, 2)
                op = R.choice("+−")
                ex, v = "%s %s %s" % (x, op, y), val[x] + val[y] if op == "+" else val[x] - val[y]
            elif lv < 0.65:
                x, y, z = R.sample(L, 3)
                op = R.choice(("+−", "×−", "×+", "÷+"))
                if op[0] == "÷":
                    if val[x] % val[y]:
                        continue
                    v = val[x] // val[y] + val[z]
                elif op[0] == "×":
                    v = val[x] * val[y] + (val[z] if op[1] == "+" else -val[z])
                else:
                    v = val[x] + val[y] - val[z]
                ex = "%s %s %s %s %s" % (x, op[0], y, op[1], z)
            else:
                x, y, z = R.sample(L, 3)
                op = R.choice(("(+)÷", "(×)÷", "(−)×"))
                if op == "(+)÷":
                    if (val[x] + val[y]) % val[z]:
                        continue
                    v, ex = (val[x] + val[y]) // val[z], "(%s + %s) ÷ %s" % (x, y, z)
                elif op == "(×)÷":
                    if (val[x] * val[y]) % val[z]:
                        continue
                    v, ex = val[x] * val[y] // val[z], "%s × %s ÷ %s" % (x, y, z)
                else:
                    v, ex = (val[x] - val[y]) * val[z], "(%s − %s) × %s" % (x, y, z)
            ans = [k for k in L if val[k] == v]
            if ans:
                break
        else:
            return None
        a = ans[0]
        wr = [k for k in L if k != a]
        R.shuffle(wr)
        key = ", ".join("%s = %d" % (k, val[k]) for k in L)
        q = "%s.<br>What is <b>%s</b>? Give your answer as a letter." % (key, ex)
        work = ex
        for k in L:
            work = work.replace(k, str(val[k]))
        e = "%s = %d, and %d is the value of <b>%s</b>." % (work, v, v, a)
        fq = R.random()
        if fq < 0.25:                                   # which calculation equals a given letter
            other = []
            lets = [c for c in ex if c in L]
            for _ in range(60):
                perm = R.sample(L, len(lets))
                ex2 = ex
                for c, d in zip(lets, perm):
                    ex2 = ex2.replace(c, d.lower())
                ex2 = ex2.upper()
                w2 = ex2
                for k2 in L:
                    w2 = w2.replace(k2, str(val[k2]))
                try:
                    v2 = eval(w2.replace("×", "*").replace("÷", "/").replace("−", "-"))
                except ZeroDivisionError:
                    continue
                if v2 != v and ex2 not in other and ex2 != ex:
                    other.append(ex2)
            if len(other) < 3:
                return None
            R.shuffle(other)
            return mcq("%s.<br>Which calculation is equal to <b>%s</b>?" % (key, a), ex, other[:3],
                       "%s = %d = %s, so the answer is <b>%s</b>." % (work, v, a, ex))
        if fq < 0.4:                                    # a letter has an unknown value
            hide = R.choice([k for k in L if k in ex and ex.count(k) == 1 and k != a])
            key2 = ", ".join("%s = %d" % (k, val[k]) for k in L if k != hide)
            q2 = "%s.<br><b>%s = %s</b>. What number is <b>%s</b>?" % (key2, ex, a, hide)
            wr2 = [val[hide] + 1, val[hide] - 1, val[hide] + 2, val[hide] * 2, v]
            return mcq(q2, val[hide], [w for w in wr2 if w > 0 and w != val[hide]],
                       "%s = %d, so %s must be <b>%d</b>: %s = %d." % (a, v, hide, val[hide], work, v))
        return mcq(q, a, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Swap each letter for its number, work out the sum (brackets first, then × and ÷, then + and −), "
        "and finally turn the number back into a letter.</p>",
        [("A = 3, B = 5, C = 8, D = 15, E = 24. What is A × B?", ["3 × 5 = 15.", "15 is D."], "D"),
         ("A = 2, B = 4, C = 6, D = 9, E = 12. What is (C + E) ÷ D?", ["(6 + 12) ÷ 9 = 18 ÷ 9 = 2.", "2 is A."], "A")],
        ["Giving the number as the answer instead of the letter.",
         "Doing + or − before × or ÷.",
         "Swapping a letter for the wrong number: write the numbers above the letters first."])
    return dict(short="Letters for Numbers", title="Letters for Numbers: Work Out the Sum",
                meta="11+ verbal reasoning 'letters for numbers' practice: 1000 questions where letters stand for numbers. Work out each sum and give the letter, with answers.",
                kb="Swap letters for numbers, then swap back",
                ks="Put in the numbers, do the sum in the right order, then find which letter has that value.",
                std="Letters for numbers: letters stand for numbers; work out a calculation and give the answer as a letter",
                body=body, sets=sets,
                faq=[("Why is the answer a letter?", "The question uses letters for numbers, so the answer is the letter whose number matches your result."),
                     ("What order do I work in?", "Brackets first, then multiply and divide, then add and subtract."),
                     ("What if my answer is not one of the numbers?", "Check each step again. The answer is always one of the given letters.")])


# ------------------------------------------------------------ 8. complete the sum
def complete_sum(G):
    def one(R, lv):
        for _ in range(40):
            if lv < 0.3:
                a, b = R.randint(2, 20), R.randint(2, 20)
                left, v = "%d + %d" % (a, b), a + b
            elif lv < 0.65:
                a, b, c = R.randint(2, 9), R.randint(2, 9), R.randint(1, 15)
                op = R.choice("+−")
                v = a * b + c if op == "+" else a * b - c
                left = "%d × %d %s %d" % (a, b, op, c)
            else:
                b, k = R.randint(2, 9), R.randint(2, 12)
                a, c = b * k, R.randint(2, 9)
                v = k * c
                left = "%d ÷ %d × %d" % (a, b, c)
            if v <= 0:
                continue
            kind = R.choice(("+", "−", "×", "÷"))
            if kind == "+":
                p = R.randint(1, max(1, v - 1))
                x, right = v - p, "%d + ?" % p
            elif kind == "−":
                p = R.randint(1, 30)
                x, right = v + p, "? − %d" % p
            elif kind == "×":
                ds = [d for d in range(2, 13) if v % d == 0 and v // d > 1]
                if not ds:
                    continue
                p = R.choice(ds)
                x, right = v // p, "%d × ?" % p
            else:
                p = R.randint(2, 6)
                x, right = v * p, "? ÷ %d" % p
            if x <= 0:
                continue
            break
        else:
            return None
        q = "Find the number that completes the sum.<br><b>%s = %s</b>" % (left, right)
        e = "%s = %d, so %s must also equal %d. The missing number is <b>%d</b>." % (left, v, right, v, x)
        fq = R.random()
        if fq < 0.2:                                   # which sign
            sign = right.replace("?", str(x))
            opts = []
            for op in ("+", "−", "×", "÷"):
                cand = sign.replace(kind, op, 1) if kind in sign else sign
                opts.append(cand)
            num = right.replace("?", str(x)).replace(kind, " ").split()
            if len(num) != 2:
                return None
            p1, p2 = int(num[0]), int(num[1])
            vals = {"+": p1 + p2, "−": p1 - p2, "×": p1 * p2, "÷": p1 / p2}
            if sum(1 for o in vals if vals[o] == v) != 1:
                return None
            return mcq("Which sign makes this correct?<br><b>%s = %d ▢ %d</b>" % (left, p1, p2), kind, [o for o in "+−×÷" if o != kind],
                       "%s = %d, and %d %s %d = %d. The sign is <b>%s</b>." % (left, v, p1, kind, p2, v, kind))
        if fq < 0.35:                                  # true or false
            wrongv = x + R.choice((1, -1, 2))
            if wrongv <= 0:
                return None
            good = "%s = %s" % (left, right.replace("?", str(x)))
            bads = ["%s = %s" % (left, right.replace("?", str(wrongv)))]
            for d in (2, 3, -2, 5):
                if x + d > 0 and x + d != wrongv:
                    bads.append("%s = %s" % (left, right.replace("?", str(x + d))))
            return mcq("Which of these is correct?", good, bads[:3], "%s = %d, and only <b>%s</b> balances." % (left, v, good))
        wr = [v, x + 1, x - 1, x + 2, x * 2]
        R.shuffle(wr)
        return mcq(q, x, [w for w in wr if w > 0], e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Work out the left-hand side completely first. Both sides of the = sign must have the same value, "
        "so then ask: what number makes the right-hand side equal to it?</p>",
        [("6 × 4 − 3 = 7 × ?", ["6 × 4 − 3 = 21.", "7 × ? = 21, so ? = 3."], "3"),
         ("48 ÷ 8 × 3 = ? − 5", ["48 ÷ 8 = 6, 6 × 3 = 18.", "? − 5 = 18, so ? = 23."], "23")],
        ["Giving the value of the left-hand side as the answer.",
         "Taking away when the missing number needs adding (? − 5 = 18 means ? = 23).",
         "Working out × before ÷ when they should be done from left to right."])
    return dict(short="Complete the Sum", title="Complete the Sum: Balance Both Sides",
                meta="11+ verbal reasoning 'complete the sum' practice: 1000 questions where both sides of the equals sign must match, from easy to exam level.",
                kb="Work out one side, then balance the other",
                ks="Find the value of the complete side first. The missing number makes the other side equal to it.",
                std="Complete the sum: find the number that makes both sides of an equation equal",
                body=body, sets=sets,
                faq=[("What does the = sign mean here?", "Both sides have the same value. It does not mean 'the answer comes next'."),
                     ("How do I find the missing number?", "Use the opposite operation: if ? − 5 = 18, then ? = 18 + 5."),
                     ("What order do I use for × and ÷?", "Multiply and divide from left to right, before any adding or taking away.")])


# ------------------------------------------------------------ 9. alphabet positions
ORD = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth", "eleventh", "twelfth"]


def alphabet_positions(G):
    def one(R, lv):
        k = R.random()
        if lv < 0.3 and k < 0.5 or k < 0.2:
            c, n = R.choice(A[:20]), R.randint(2, 6)
            if R.random() < 0.5 and A.index(c) + n < 26:
                ans, q = sh(c, n), "Which letter is <b>%d letters after %s</b> in the alphabet?" % (n, c)
                e = "Count on %d from %s: <b>%s</b>." % (n, c, sh(c, n))
                wr = [sh(c, n - 1), sh(c, n + 1), sh(c, -n), sh(c, n + 2)]
            else:
                c = R.choice(A[n:])
                ans, q = sh(c, -n), "Which letter is <b>%d letters before %s</b> in the alphabet?" % (n, c)
                e = "Count back %d from %s: <b>%s</b>." % (n, c, ans)
                wr = [sh(c, -n + 1), sh(c, -n - 1), sh(c, n) if A.index(c) + n < 26 else sh(c, -n - 2), sh(c, -n + 2)]
        elif k < 0.45:
            i, j = sorted(R.sample(range(26), 2))
            if (j - i) % 2 or j - i < 4:
                return None
            ans = A[(i + j) // 2]
            q = "Which letter is <b>exactly halfway</b> between <b>%s</b> and <b>%s</b> in the alphabet?" % (A[i], A[j])
            e = "%s is letter %d and %s is letter %d. Halfway is letter %d: <b>%s</b>." % (A[i], i + 1, A[j], j + 1, (i + j) // 2 + 1, ans)
            wr = [A[(i + j) // 2 + 1], A[(i + j) // 2 - 1], A[min(25, (i + j) // 2 + 2)], A[i + 1]]
        elif k < 0.65:
            n = R.randint(2, 12)
            ans = A[26 - n]
            q = "Which letter is the <b>%s letter from the end</b> of the alphabet?" % ORD[n - 1]
            e = "Count back from Z (Z is the first from the end): the %s is <b>%s</b>." % (ORD[n - 1], ans)
            wr = [A[25 - n], A[27 - n], A[n - 1], A[min(25, 28 - n)]]
        elif k < 0.85:
            n = R.randint(2, 12)
            ans = A[26 - n]
            q = "If the alphabet were written <b>backwards</b> (Z Y X …), which letter would be in the <b>%s</b> place?" % ORD[n - 1]
            e = "Backwards the alphabet starts Z Y X W … The %s letter is <b>%s</b>." % (ORD[n - 1], ans)
            wr = [A[n - 1], A[25 - n], A[27 - n], A[n]]
        else:
            w = R.choice([x for x in WORDS if 4 <= len(x) <= 6]).upper()
            p = R.randint(1, len(w) - 1)
            ans = sorted(w)[p - 1]
            q = "If the letters of <b>%s</b> were put in alphabetical order, which letter would be %s?" % (w, ORD[p - 1])
            e = "In alphabetical order: %s. The %s letter is <b>%s</b>." % (" ".join(sorted(w)), ORD[p - 1], ans)
            wr = [x for x in w if x != ans] + [w[p - 1]]
            R.shuffle(wr)
        return mcq(q, ans, wr, e)

    sets = G.sets([(1, one)])
    body = lesson(
        "<p>Know where each letter is. These anchors help: <b>E = 5, J = 10, O = 15, T = 20, Z = 26</b>. "
        "Count from the nearest anchor instead of from A.</p>" + ABC,
        [("Which letter is 4 letters after M?", ["M is 13. 13 + 4 = 17.", "The 17th letter is Q."], "Q"),
         ("Which letter is halfway between D and L?", ["D is 4 and L is 12.", "Halfway is 8: H."], "H")],
        ["Counting the starting letter as the first step.",
         "Mixing up 'from the end' and 'from the start'.",
         "Forgetting that alphabetical order goes A to Z, not the order in the word."])
    return dict(short="Alphabet Positions", title="Alphabet Positions: Know Your Letters",
                meta="11+ verbal reasoning alphabet practice: 1000 questions on letters before and after, halfway letters, the alphabet backwards and alphabetical order.",
                kb="E = 5, J = 10, O = 15, T = 20",
                ks="Learn the position of each letter. Count from the nearest anchor letter instead of from A.",
                std="Alphabet positions: letters before and after, halfway letters, positions from the end and alphabetical order",
                body=body, sets=sets,
                faq=[("Why practise the alphabet for the 11+?", "Codes, letter series and analogies all depend on counting through the alphabet quickly and accurately."),
                     ("What are anchor letters?", "Easy-to-remember positions: E=5, J=10, O=15, T=20. Count on or back from the nearest one."),
                     ("How do I find the halfway letter?", "Add the two positions and halve: D (4) and L (12) → 16 ÷ 2 = 8 → H.")])


UNITS = [("letter-series", 1, letter_series), ("number-series", 2, number_series), ("letter-codes", 3, letter_codes),
         ("number-codes", 4, number_codes), ("letter-analogies", 5, letter_analogies), ("number-connections", 6, number_connections),
         ("letters-for-numbers", 7, letters_numbers), ("complete-the-sum", 8, complete_sum), ("alphabet-positions", 9, alphabet_positions)]
