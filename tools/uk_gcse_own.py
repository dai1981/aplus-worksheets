# -*- coding: utf-8 -*-
"""Own GCSE questions for uk_gcse_exam (where the site's England units have too few questions).
Each maker is fn(R, lv) -> item dict {q, c, a, e} or None; lv is 0..1 (easy -> exam level)."""

STEM = ["meth", "eth", "prop", "but", "pent", "hex", "hept", "oct"]
SUB = "₀₁₂₃₄₅₆₇₈₉"


def sub(n):
    return "".join(SUB[int(d)] for d in str(n))


def fml(c, h, o=0):
    s = "C" + (sub(c) if c > 1 else "") + "H" + (sub(h) if h > 1 else "")
    if o:
        s += "O" + (sub(o) if o > 1 else "")
    return s


def it(R, q, ans, wrong, e):
    ws = []
    for w in wrong:
        if w != ans and w not in ws:
            ws.append(w)
    if len(ws) < 3:
        return None
    c = [ans] + ws[:3]
    R.shuffle(c)
    return {"q": q, "c": c, "a": c.index(ans), "e": e}


SERIES = {
    "alkane": (lambda n: fml(n, 2 * n + 2), "ane", "CₙH₂ₙ₊₂", 1),
    "alkene": (lambda n: fml(n, 2 * n), "ene", "CₙH₂ₙ", 2),
    "alcohol": (lambda n: fml(n, 2 * n + 1) + "OH", "anol", "CₙH₂ₙ₊₁OH", 1),
    "carboxylic acid": (lambda n: (fml(n - 1, 2 * n - 1) if n > 1 else "H") + "COOH", "anoic acid", "Cₙ₋₁H₂ₙ₋₁COOH", 1),
}


def name(series, n):
    return STEM[n - 1] + SERIES[series][1]


def org_formula(R, lv):
    sr = R.choice(list(SERIES))
    f, _, gen, lo = SERIES[sr]
    n = R.randint(lo, 4 if lv < 0.4 else 8)
    other = [s for s in SERIES if s != sr]
    wrong = [f(n + d) for d in (1, -1, 2) if n + d >= SERIES[sr][3]] + [SERIES[o][0](n) for o in other if n >= SERIES[o][3]]
    R.shuffle(wrong)
    if R.random() < 0.5:
        return it(R, "What is the formula of <b>%s</b>?" % name(sr, n), f(n), wrong,
                  "%s is an %s with %d carbon atom%s. The general formula is %s, so the formula is %s." % (name(sr, n).capitalize(), sr, n, "" if n == 1 else "s", gen, f(n)))
    wn = [name(sr, n + d) for d in (1, -1, 2) if 1 <= n + d <= 8 and n + d >= SERIES[sr][3]] + [name(o, n) for o in other if n >= SERIES[o][3]]
    R.shuffle(wn)
    return it(R, "What is the name of the compound with the formula <b>%s</b>?" % f(n), name(sr, n), wn,
              "%s fits the general formula %s of the %ss with %d carbon atom%s, so it is %s." % (f(n), gen, sr, n, "" if n == 1 else "s", name(sr, n)))


def org_series(R, lv):
    sr = R.choice(list(SERIES))
    n = R.randint(SERIES[sr][3], 6)
    q = "Which homologous series does <b>%s</b> (%s) belong to?" % (name(sr, n), SERIES[sr][0](n))
    return it(R, q, "the %ss" % sr, ["the %ss" % s for s in SERIES if s != sr],
              "The name ends in -%s, so it is one of the %ss (general formula %s)." % (SERIES[sr][1].split()[0], sr, SERIES[sr][2]))


MR = {"C": 12, "H": 1, "O": 16}


def org_mr(R, lv):
    sr = R.choice(list(SERIES))
    n = R.randint(SERIES[sr][3], 8)
    c, h, o = {"alkane": (n, 2 * n + 2, 0), "alkene": (n, 2 * n, 0), "alcohol": (n, 2 * n + 2, 1), "carboxylic acid": (n, 2 * n, 2)}[sr]
    mr = 12 * c + h + 16 * o
    wrong = [mr + 2, mr - 2, 12 * c + h, mr + 14, mr - 14, 6 * c + h + 8 * o]
    wrong = [str(w) for w in wrong if w > 0 and w != mr]
    R.shuffle(wrong)
    return it(R, "What is the relative formula mass (M<sub>r</sub>) of %s, %s? (A<sub>r</sub>: C = 12, H = 1, O = 16)" % (name(sr, n), SERIES[sr][0](n)),
              str(mr), wrong, "There are %d C, %d H%s: %d × 12 + %d × 1%s = %d." % (c, h, ", %d O" % o if o else "", c, h, " + %d × 16" % o if o else "", mr))


def org_cracking(R, lv):
    n = R.randint(8, 18)
    m = R.randint(2, 4)
    k = n - m
    big, small = fml(n, 2 * n + 2), fml(m, 2 * m)
    ans = fml(k, 2 * k + 2)
    wrong = [fml(k, 2 * k), fml(k + 1, 2 * k + 4), fml(k - 1, 2 * k), fml(k, 2 * k + 4)]
    R.shuffle(wrong)
    if R.random() < 0.5:
        return it(R, "Complete the cracking equation: %s → ____ + %s" % (big, small), ans, wrong,
                  "Atoms are conserved: %d − %d = %d carbons and %d − %d = %d hydrogens, so the alkane is %s." % (n, m, k, 2 * n + 2, 2 * m, 2 * k + 2, ans))
    wr = [fml(m, 2 * m + 2), fml(m + 1, 2 * m + 2), fml(m - 1, 2 * m), fml(m, 2 * m - 2)]
    wr = [w for w in wr if "C" in w]
    R.shuffle(wr)
    return it(R, "Complete the cracking equation: %s → %s + ____" % (big, ans), small, wr,
              "Carbons: %d − %d = %d; hydrogens: %d − %d = %d. %s is an alkene, which is why cracking is useful." % (n, k, m, 2 * n + 2, 2 * k + 2, 2 * m, small))


def org_combustion(R, lv):
    n = R.randint(1, 8)
    h = 2 * n + 2
    o2 = n + h / 4
    o2s = ("%d" % o2) if o2 == int(o2) else "%d½" % int(o2)
    kind = R.choice(["o2", "co2", "h2o"])
    nm = name("alkane", n)
    if kind == "co2":
        ans, wrong = str(n), [str(x) for x in (h // 2, n + 1, 2 * n, n - 1) if x > 0 and x != n]
        q = "How many molecules of carbon dioxide are made when one molecule of %s (%s) burns completely?" % (nm, fml(n, h))
        e = "Each carbon atom ends up in one CO₂, so %d CO₂." % n
    elif kind == "h2o":
        ans, wrong = str(h // 2), [str(x) for x in (h, n, h // 2 + 1, h // 2 - 1) if x > 0 and x != h // 2]
        q = "How many molecules of water are made when one molecule of %s (%s) burns completely?" % (nm, fml(n, h))
        e = "%d hydrogen atoms make %d ÷ 2 = %d H₂O." % (h, h, h // 2)
    else:
        def fs(x):
            return ("%d" % x) if x == int(x) else "%d½" % int(x)
        ans = o2s
        wrong = [fs(x) for x in (n + h / 2, o2 + 1, o2 - 1, n + h / 4 + 0.5, 2 * o2) if x > 0 and fs(x) != ans]
        q = "How many molecules of oxygen are needed to burn one molecule of %s (%s) completely?" % (nm, fml(n, h))
        e = "%s makes %d CO₂ and %d H₂O. Oxygen atoms needed: %d × 2 + %d = %d, which is %s O₂ molecules." % (fml(n, h), n, h // 2, n, h // 2, 2 * n + h // 2, o2s)
    R.shuffle(wrong)
    return it(R, q, ans, wrong, e)


PROPS = [("boiling point", "higher", "lower", "the forces between the longer molecules are stronger"),
         ("viscosity", "more viscous", "less viscous", "longer molecules tangle and do not flow easily"),
         ("flammability", "less flammable", "more flammable", "longer molecules are harder to ignite"),
         ("volatility", "less volatile", "more volatile", "longer molecules evaporate less easily")]


def org_chains(R, lv):
    a, b = sorted(R.sample(range(1, 41), 2))
    p, big, small, why = R.choice(PROPS)
    x, y = (a, b) if R.random() < 0.5 else (b, a)
    longer = x > y
    ans = "%s has the %s" % (fml(x, 2 * x + 2), big if longer else small)
    opp = "%s has the %s" % (fml(x, 2 * x + 2), small if longer else big)
    q = "Compare two alkanes from crude oil: %s and %s. Which statement about %s is correct?" % (fml(x, 2 * x + 2), fml(y, 2 * y + 2), p)
    ans = "%s is %s" % (fml(x, 2 * x + 2), (big if longer else small) if p != "boiling point" else ("higher" if longer else "lower"))
    if p == "boiling point":
        ans = "%s has the %s boiling point" % (fml(x, 2 * x + 2), "higher" if longer else "lower")
        wrong = ["%s has the %s boiling point" % (fml(x, 2 * x + 2), "lower" if longer else "higher"),
                 "They have the same boiling point", "%s has the %s boiling point" % (fml(y, 2 * y + 2), "higher" if longer else "lower")]
    else:
        wrong = ["%s is %s" % (fml(x, 2 * x + 2), small if longer else big), "They have the same %s" % p,
                 "%s is %s" % (fml(y, 2 * y + 2), big if longer else small)]
    return it(R, q, ans, wrong, "%s has the longer chain%s; %s." % (fml(max(x, y), 2 * max(x, y) + 2), "", why))


ALC = ["methyl", "ethyl", "propyl", "butyl"]
ACI = ["methanoate", "ethanoate", "propanoate", "butanoate"]


def org_ester(R, lv):
    i, j = R.randrange(4), R.randrange(4)
    alc, acid = STEM[i] + "anol", STEM[j] + "anoic acid"
    ans = "%s %s" % (ALC[i], ACI[j])
    wrong = ["%s %s" % (ALC[j], ACI[i]), "%s %s" % (ALC[i], ACI[(j + 1) % 4]), "%s %s" % (ALC[(i + 1) % 4], ACI[j]), "%s %s" % (ALC[(i + 2) % 4], ACI[(j + 2) % 4])]
    if R.random() < 0.5:
        return it(R, "An acid catalyst is added to %s and %s. Which ester forms?" % (alc, acid), ans, wrong,
                  "The alcohol gives the first part (%s) and the acid gives the second part (%s): %s." % (ALC[i], ACI[j], ans))
    pairs = [(STEM[i] + "anol and " + STEM[j] + "anoic acid"), (STEM[j] + "anol and " + STEM[i] + "anoic acid"),
             (STEM[i] + "ane and " + STEM[j] + "anoic acid"), (STEM[i] + "anol and " + STEM[j] + "ene")]
    return it(R, "Which pair of compounds reacts to make the ester <b>%s</b>?" % ans, pairs[0], pairs[1:],
              "%s comes from %s; %s comes from %s." % (ALC[i].capitalize(), alc, ACI[j], acid))


MONO = [("ethene", "poly(ethene)"), ("propene", "poly(propene)"), ("chloroethene", "poly(chloroethene)"), ("tetrafluoroethene", "poly(tetrafluoroethene)"),
        ("butene", "poly(butene)"), ("styrene", "poly(styrene)")]


def org_polymer(R, lv):
    m, p = R.choice(MONO)
    others = [x for x in MONO if x[0] != m]
    R.shuffle(others)
    if R.random() < 0.5:
        return it(R, "Which polymer is made by addition polymerisation of <b>%s</b>?" % m, p, [o[1] for o in others],
                  "In addition polymerisation the C=C bonds open and many %s molecules join, so the polymer is %s." % (m, p))
    return it(R, "Which monomer is used to make <b>%s</b>?" % p, m, [o[0] for o in others], "%s is made from many %s molecules." % (p.capitalize(), m))


FACTS = [("Which test shows that a hydrocarbon is an alkene?", "Bromine water turns from orange to colourless",
          ["Limewater turns milky", "A lighted splint gives a squeaky pop", "Damp blue litmus paper turns red"],
          "Alkenes have a C=C bond, which reacts with bromine and decolourises bromine water."),
         ("What is made when ethanol is oxidised?", "Ethanoic acid", ["Ethene", "Ethane", "Ethyl ethanoate"], "Oxidising an alcohol gives a carboxylic acid; ethanol gives ethanoic acid (vinegar)."),
         ("Which conditions are used for fermentation of sugar to ethanol?", "Yeast, about 30 °C, no air", ["A catalyst at 300 °C and 60 atm", "Steam and a phosphoric acid catalyst", "Bromine water at room temperature"],
          "Yeast enzymes work best at about 30 °C, and air must be kept out so that ethanol, not ethanoic acid, forms."),
         ("Which gas is made when sodium reacts with ethanol?", "Hydrogen", ["Carbon dioxide", "Oxygen", "Ethene"], "Alcohols react with sodium to give hydrogen gas, like water does but more slowly."),
         ("Which gas is made when a carboxylic acid reacts with a carbonate?", "Carbon dioxide", ["Hydrogen", "Oxygen", "Methane"], "Acid + carbonate → salt + water + carbon dioxide."),
         ("Why is ethanoic acid a weak acid?", "It only partly ionises in water", ["It does not dissolve in water", "It has a low concentration", "It has no hydrogen atoms"],
          "A weak acid only partially ionises, so fewer H⁺ ions are made than with a strong acid of the same concentration."),
         ("What is the functional group of the alcohols?", "–OH", ["–COOH", "C=C", "–COO–"], "Alcohols contain the hydroxyl group –OH."),
         ("What is the functional group of the carboxylic acids?", "–COOH", ["–OH", "C=C", "–COO–"], "Carboxylic acids contain the carboxyl group –COOH."),
         ("What is the functional group of the alkenes?", "C=C", ["–OH", "–COOH", "C–C"], "Alkenes contain a carbon–carbon double bond, C=C."),
         ("What are the conditions for catalytic cracking?", "A hot catalyst, about 550 °C", ["Yeast at 30 °C", "Room temperature with water", "UV light"],
          "Catalytic cracking passes hot vapour over a hot powdered catalyst (zeolite)."),
         ("What are the conditions for steam cracking?", "Mixing the vapour with steam at a very high temperature", ["Adding yeast and keeping air out", "Using bromine water", "Cooling with ice"],
          "Steam cracking mixes the hydrocarbon vapour with steam at a very high temperature."),
         ("Why are alkanes described as saturated?", "They have only single C–C bonds", ["They contain a lot of water", "They have a C=C bond", "They contain oxygen"],
          "Saturated means every carbon has single bonds only, holding as many hydrogen atoms as possible."),
         ("Which product of incomplete combustion is a toxic gas?", "Carbon monoxide", ["Carbon dioxide", "Water vapour", "Nitrogen"], "Too little oxygen gives carbon monoxide (and soot) instead of carbon dioxide."),
         ("What separates crude oil into fractions?", "Fractional distillation", ["Filtration", "Chromatography", "Cracking"], "The column is hot at the bottom and cool at the top; fractions condense at their boiling points."),
         ("Where do the fractions with the lowest boiling points leave the column?", "At the top", ["At the bottom", "In the middle", "They stay in the furnace"], "The top of the column is coolest, so only small molecules with low boiling points reach it."),
         ("What type of polymer is made from a diol and a dicarboxylic acid?", "A polyester (condensation polymer)", ["Poly(ethene) (addition polymer)", "A protein", "Starch"],
          "Each ester link forms with a small molecule of water, so this is condensation polymerisation."),
         ("Which small molecule is lost in condensation polymerisation?", "Water", ["Hydrogen", "Oxygen", "Carbon dioxide"], "Each new link releases a small molecule, usually water."),
         ("Which monomers join to make proteins?", "Amino acids", ["Glucose", "Nucleotides", "Ethene"], "Amino acids join by condensation polymerisation to make proteins."),
         ("Which monomers join to make DNA?", "Nucleotides", ["Amino acids", "Glucose", "Ethene"], "DNA is a polymer of four different nucleotides."),
         ("What are esters often used for?", "Flavourings and perfumes", ["Fuels for cars", "Making bromine water", "Fertilisers"], "Esters are volatile and have fruity smells."),
         ]


def org_fact(R, lv):
    q, a, w, e = R.choice(FACTS)
    w = list(w)
    R.shuffle(w)
    return it(R, q, a, w, e)


def org_isomer(R, lv):
    n = R.randint(2, 8)
    ws = [fml(n, 2 * n + 2), fml(n + 1, 2 * n), fml(n - 1, 2 * n - 2) if n > 2 else fml(n + 2, 2 * n + 2), fml(n, 2 * n - 2)]
    return it(R, "Which of these is an alkene?", fml(n, 2 * n), ws, "Alkenes fit CₙH₂ₙ: %s has %d carbons and %d hydrogens." % (fml(n, 2 * n), n, 2 * n))


ORGANIC = [(1.4, org_formula), (0.5, org_series), (1.0, org_mr), (1.0, org_cracking), (1.0, org_combustion), (1.2, org_chains),
           (0.8, org_ester), (0.5, org_polymer), (0.5, org_fact), (0.4, org_isomer)]
MAKERS = {"organic": ORGANIC}


# ------------------------------------------------------------------ computer science: systems architecture and storage
UNITS_B = [("KB", 10 ** 3), ("MB", 10 ** 6), ("GB", 10 ** 9), ("TB", 10 ** 12)]


def num(x):
    return "{:,}".format(x)


def cs_capacity(R, lv):
    big = R.choice([("GB", 1, 64), ("TB", 1, 4)])
    u, lo, hi = big
    cap = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 500]) if u == "GB" else R.randint(1, 4)
    fu = "MB" if u == "GB" else "GB"
    size = R.choice([2, 4, 5, 8, 10, 20, 25, 40, 50, 100, 200, 250, 400, 500])
    tot = cap * 1000
    n = tot // size
    if n < 2:
        return None
    wrong = [num(cap * 1024 // size), num(n * 10), num(max(1, n // 10)), num(n + 1), num(cap // size if cap // size else n * 2)]
    wrong = [w for w in wrong if w != num(n)]
    return it(R, "A storage device holds <b>%d %s</b>. Each file is <b>%d %s</b>. How many whole files fit? (1 %s = 1000 %s)" % (cap, u, size, fu, u, fu),
              num(n), wrong, "%d %s = %s %s; %s ÷ %d = %s files." % (cap, u, num(tot), fu, num(tot), size, num(n)))


def cs_transfer(R, lv):
    size = R.choice([20, 40, 50, 60, 100, 120, 200, 240, 300, 400, 500, 600, 800, 900])
    rate = R.choice([2, 4, 5, 10, 20, 25, 40, 50, 100])
    bits = R.random() < min(0.8, lv + 0.2)
    if bits:
        t = size * 8 / rate
        if t != int(t):
            return None
        t = int(t)
        wrong = [size // rate if size % rate == 0 else t * 2, t * 8, t // 2 if t % 2 == 0 else t + 8, t * 2]
        wrong = [str(w) for w in wrong if w != t]
        return it(R, "A <b>%d MB</b> file is sent over a link at <b>%d Mbps</b> (megabits per second). How many seconds does it take?" % (size, rate),
                  str(t), wrong, "%d MB × 8 = %d megabits; %d ÷ %d = %d seconds. Remember 1 byte = 8 bits." % (size, size * 8, size * 8, rate, t))
    if size % rate:
        return None
    t = size // rate
    wrong = [str(w) for w in (t * 8, t * 10, t + rate, t * 2) if w != t]
    return it(R, "A <b>%d MB</b> file is copied at <b>%d MB per second</b>. How many seconds does it take?" % (size, rate), str(t), wrong, "%d ÷ %d = %d seconds." % (size, rate, t))


def cs_clock(R, lv):
    g = R.choice([1.2, 1.6, 1.8, 2.0, 2.4, 2.8, 3.0, 3.2, 3.6, 4.0, 4.2, 4.8])
    cyc = int(round(g * 10 ** 9))
    if R.random() < 0.5:
        wrong = [num(int(round(g * 10 ** 6))), num(int(round(g * 10 ** 12))), num(int(round(g * 10 ** 8))), num(int(round(g * 1024 ** 3)))]
        return it(R, "How many clock cycles per second does a <b>%s GHz</b> processor carry out?" % g, num(cyc), wrong,
                  "1 GHz = 1,000,000,000 cycles per second, so %s GHz = %s cycles per second." % (g, num(cyc)))
    a, b = R.sample([1, 2, 4, 6, 8, 12, 16], 2)
    ga, gb = R.sample([2.0, 2.4, 3.0, 3.2, 3.6, 4.0], 2)
    A, B = a * ga, b * gb
    if abs(A - B) < 0.5:
        return None
    best = "Processor A" if A > B else "Processor B"
    q = ("Processor A has <b>%d core%s at %s GHz</b>; processor B has <b>%d core%s at %s GHz</b>. Both run software that uses every core. "
         "Which can process more instructions per second?" % (a, "" if a == 1 else "s", ga, b, "" if b == 1 else "s", gb))
    return it(R, q, best, ["Processor B" if best == "Processor A" else "Processor A", "They are exactly the same", "It cannot depend on cores"],
              "Roughly cores × clock speed: A = %d × %s = %s, B = %d × %s = %s, so %s." % (a, ga, round(A, 1), b, gb, round(B, 1), best))


ARCH = [("Program Counter (PC)", "holds the address of the next instruction"), ("Memory Address Register (MAR)", "holds the address being read from or written to"),
        ("Memory Data Register (MDR)", "holds the data just fetched or about to be written"), ("Accumulator", "holds the result of the ALU’s calculation"),
        ("Arithmetic Logic Unit (ALU)", "does calculations and logical comparisons"), ("Control Unit (CU)", "decodes instructions and sends control signals"),
        ("Cache", "small, fast memory on the CPU for frequently used data"), ("RAM", "volatile main memory for running programs and data"),
        ("ROM", "non-volatile memory holding the boot-up instructions"), ("Virtual memory", "part of secondary storage used as extra RAM"),
        ("Clock", "sends regular pulses that set the speed of the fetch-execute cycle"), ("Embedded system", "a computer built into a larger device for one task")]
STORE = [("a laptop that must be light and survive being dropped", "Solid state (SSD)"), ("a cheap backup of 20 TB of video in a data centre", "Magnetic hard disk"),
         ("long-term archive of records kept off-site on a shelf", "Magnetic tape"), ("selling a film to customers in shops", "Optical disc"),
         ("a digital camera that needs small, robust storage", "Solid state (SSD)"), ("a desktop PC that needs lots of storage cheaply", "Magnetic hard disk"),
         ("a phone that needs fast, low-power storage", "Solid state (SSD)"), ("posting a music album to fans", "Optical disc")]


def cs_arch(R, lv):
    k, v = R.choice(ARCH)
    others = [x for x in ARCH if x[0] != k]
    R.shuffle(others)
    if R.random() < 0.5:
        return it(R, "Which part of a computer %s?" % v, k, [o[0] for o in others], "The %s %s." % (k, v))
    return it(R, "What does the <b>%s</b> do?" % k, v[0].upper() + v[1:], [o[1][0].upper() + o[1][1:] for o in others], "The %s %s." % (k, v))


def cs_store(R, lv):
    s, a = R.choice(STORE)
    allk = ["Solid state (SSD)", "Magnetic hard disk", "Optical disc", "Magnetic tape"]
    return it(R, "Which type of secondary storage is most suitable for %s?" % s, a, [x for x in allk if x != a],
              "Think about capacity, speed, portability, durability and cost: %s fits best." % a.lower())


MAKERS["architecture"] = [(1.2, cs_capacity), (1.2, cs_transfer), (1.0, cs_clock), (0.6, cs_arch), (0.3, cs_store)]
