# -*- coding: utf-8 -*-
"""Extra makers for the A level practice (uk/a-level): f(R, lv) -> item. Registered in uk_gcse_own.MAKERS by uk_alevel_exam (not uk_alevel_own, which is the A level units’ own problems)."""
import in_exam_chem as C
import cbse_org as O


def it(q, a, ws, e, R):
    ws = [w for w in dict.fromkeys(ws) if w != a][:3]
    if len(ws) < 3:
        return None
    c = [a] + ws
    R.shuffle(c)
    return {"q": q, "c": c, "a": c.index(a), "e": e}


HAL = ["fluorine", "chlorine", "bromine", "iodine"]
HX = {"chlorine": ("Cl₂", "Cl⁻", "chloride", "pale green", "white", "dissolves in dilute ammonia"),
      "bromine": ("Br₂", "Br⁻", "bromide", "orange", "cream", "dissolves in concentrated ammonia"),
      "iodine": ("I₂", "I⁻", "iodide", "brown (purple in hexane)", "yellow", "is insoluble in concentrated ammonia")}
METALS = ["sodium", "potassium", "lithium", "magnesium", "calcium"]
G2 = ["Be", "Mg", "Ca", "Sr", "Ba"]
G2N = {"Be": "beryllium", "Mg": "magnesium", "Ca": "calcium", "Sr": "strontium", "Ba": "barium"}


def halogen(R, lv):
    k = R.randrange(4)
    if k == 0:
        x, y = R.sample(["chlorine", "bromine", "iodine"], 2)
        m = R.choice(METALS[:3])
        X, Y = HX[x], HX[y]
        react = HAL.index(x) < HAL.index(y)
        q = "Aqueous %s is added to %s %s solution. What is observed?" % (x, m, Y[2])
        if react:
            a = "The solution turns %s as %s forms" % (Y[3].split(" (")[0], Y[0])
            e = "%s is more reactive (a stronger oxidising agent) than %s, so it displaces it: %s + 2%s → 2%s + %s." % (x.capitalize(), y, X[0], Y[1], X[1], Y[0])
        else:
            a = "No reaction: the colour of the %s water stays" % x
            e = "%s is less reactive than %s, so it cannot oxidise %s ions." % (x.capitalize(), y, Y[2])
        ws = ["The solution turns %s as %s forms" % (HX[z][3].split(" (")[0], HX[z][0]) for z in HX] + ["No reaction: the colour of the %s water stays" % x,
              "A white precipitate of %s %s forms" % (m, Y[2])]
        return it(q, a, ws, e, R)
    if k == 1:
        x = R.choice(list(HX))
        X = HX[x]
        m = R.choice(METALS[:3])
        q = "Acidified silver nitrate solution is added to %s %s solution. What colour is the precipitate?" % (m, X[2])
        return it(q, X[4], ["white", "cream", "yellow", "black", "green"], "Silver %s, Ag%s, is %s; it %s." % (X[2], X[1][:-1] if len(X[1]) > 2 else X[1], X[4], X[5]), R)
    if k == 2:
        rows = [("atomic radius", "increases"), ("first ionisation energy", "decreases"), ("melting point of the metal", "generally decreases"),
                ("reactivity with water", "increases"), ("solubility of the hydroxide", "increases"), ("solubility of the sulfate", "decreases")]
        p, a = R.choice(rows)
        return it("How does the %s change down Group 2 from magnesium to barium?" % p, a, ["increases", "decreases", "stays the same", "generally decreases", "generally increases"],
                  "Down Group 2 the %s %s." % (p, a), R)
    if k == 3:
        rows = [("electronegativity", "decreases"), ("boiling point", "increases"), ("oxidising ability", "decreases"),
                ("reducing ability of the halide ion", "increases"), ("atomic radius", "increases")]
        p, a = R.choice(rows)
        return it("How does the %s change down Group 7 from chlorine to iodine?" % p, a, ["increases", "decreases", "stays the same", "increases then decreases"],
                  "Down Group 7 the %s %s." % (p, a), R)
    m = R.choice(G2[1:])
    v = R.choice([1.2, 2.4, 0.6, 3.0, 4.8]) * (R.randrange(1, 4))
    Ar = {"Mg": 24.3, "Ca": 40.1, "Sr": 87.6, "Ba": 137.3}[m]
    n = v / Ar
    vol = n * 24.0
    q = "%.1f g of %s reacts completely with excess water (or steam). What volume of hydrogen forms at room temperature and pressure? (Molar volume 24.0 dm³, Aᵣ of %s = %.1f)" % (v, G2N[m], m, Ar)
    a = "%.3g dm³" % vol
    return it(q, a, ["%.3g dm³" % (vol * 2), "%.3g dm³" % (vol / 2), "%.3g dm³" % (n * 22.4), "%.3g dm³" % (v / 24.0)],
              "%s + 2H₂O → %s(OH)₂ + H₂, so mol H₂ = mol metal = %.1f ÷ %.1f = %.4f; volume = %.4f × 24.0 = %.3g dm³." % (m, m, v, Ar, n, n, vol), R)


TMCOL = [("[Cu(H₂O)₆]²⁺", "blue"), ("[Fe(H₂O)₆]²⁺", "pale green"), ("[Fe(H₂O)₆]³⁺", "yellow-brown (violet when pure)"), ("[Co(H₂O)₆]²⁺", "pink"),
         ("[CuCl₄]²⁻", "yellow-green"), ("[Cu(NH₃)₄(H₂O)₂]²⁺", "deep blue"), ("[CoCl₄]²⁻", "blue"), ("[Cr(H₂O)₆]³⁺", "violet (green with other ligands)")]
PPT = [("Cu²⁺", "a blue precipitate of Cu(OH)₂"), ("Fe²⁺", "a green precipitate of Fe(OH)₂ that turns brown in air"),
       ("Fe³⁺", "an orange-brown precipitate of Fe(OH)₃"), ("Al³⁺", "a white precipitate that dissolves in excess"),
       ("Co²⁺", "a blue-green precipitate"), ("Mg²⁺", "a white precipitate that does not dissolve in excess")]


def tm(R, lv):
    k = R.randrange(4)
    if k == 0:
        ion, col = R.choice(TMCOL)
        return it("What colour is the complex ion %s in aqueous solution?" % ion, col, [c for _, c in TMCOL],
                  "%s is %s. The colour comes from d-electrons absorbing some frequencies of visible light; the rest is seen." % (ion, col), R)
    if k == 1:
        ion, p = R.choice(PPT)
        return it("Sodium hydroxide solution is added drop by drop to a solution containing %s ions. What is seen?" % ion, p, [x for _, x in PPT],
                  "%s with OH⁻ gives %s." % (ion, p), R)
    if k == 2:
        mn = R.choice([0.0200, 0.0150, 0.0100, 0.0250])
        vt = R.choice([18.4, 21.6, 24.0, 22.8, 19.2, 25.6, 20.8, 23.2])
        vfe = 25.0
        c = mn * vt / 1000 * 5 / (vfe / 1000)
        q = ("%.2f cm³ of %.4f mol dm⁻³ KMnO₄ reacts with 25.0 cm³ of acidified Fe²⁺ solution. "
             "What is the concentration of Fe²⁺? (MnO₄⁻ + 8H⁺ + 5Fe²⁺ → Mn²⁺ + 4H₂O + 5Fe³⁺)") % (vt, mn)
        a = "%.3g mol dm⁻³" % c
        return it(q, a, ["%.3g mol dm⁻³" % (c / 5), "%.3g mol dm⁻³" % (c / 25), "%.3g mol dm⁻³" % (c * 2), "%.3g mol dm⁻³" % (c / 2.5)],
                  "mol MnO₄⁻ = %.4f × %.2f ÷ 1000; mol Fe²⁺ = 5 × that = %.3e; ÷ 0.0250 dm³ = %.3g mol dm⁻³." % (mn, vt, mn * vt / 1000 * 5, c), R)
    rows = [("[Cu(H₂O)₆]²⁺", "octahedral", 6), ("[CuCl₄]²⁻", "tetrahedral", 4), ("[Ag(NH₃)₂]⁺", "linear", 2), ("cisplatin, [Pt(NH₃)₂Cl₂]", "square planar", 4),
            ("[Fe(H₂O)₆]³⁺", "octahedral", 6), ("[CoCl₄]²⁻", "tetrahedral", 4), ("[Ni(CN)₄]²⁻", "square planar", 4), ("[Co(NH₃)₆]³⁺", "octahedral", 6)]
    ion, sh, cn = R.choice(rows)
    if R.random() < 0.5:
        return it("What is the shape of %s?" % ion, sh, ["octahedral", "tetrahedral", "square planar", "linear", "trigonal planar"],
                  "%s has coordination number %d, so it is %s." % (ion, cn, sh), R)
    return it("What is the coordination number of the metal in %s?" % ion, str(cn), ["2", "4", "6", "3", "8"],
              "Count the co-ordinate bonds from the ligands: %s has %d." % (ion, cn), R)


NMR = [("ethanol, CH₃CH₂OH", 3, "a triplet, a quartet and a singlet"), ("ethanal, CH₃CHO", 2, "a doublet and a quartet"),
       ("propanone, CH₃COCH₃", 1, "a singlet"), ("methyl propanoate, CH₃CH₂COOCH₃", 3, "a triplet, a quartet and a singlet"),
       ("propan-2-ol, (CH₃)₂CHOH", 3, "a doublet, a septet and a singlet"), ("chloroethane, CH₃CH₂Cl", 2, "a triplet and a quartet"),
       ("1-chloropropane, CH₃CH₂CH₂Cl", 3, "two triplets and a sextet"), ("2-methylpropane, (CH₃)₃CH", 2, "a doublet and a decet"),
       ("ethyl ethanoate, CH₃COOCH₂CH₃", 3, "a singlet, a quartet and a triplet"), ("butanone, CH₃COCH₂CH₃", 3, "a singlet, a quartet and a triplet")]
TESTS = [("Tollens’ reagent", "a silver mirror", "an aldehyde"), ("Fehling’s solution", "a brick-red precipitate", "an aldehyde"),
         ("acidified potassium dichromate(VI), warmed", "orange to green", "a primary or secondary alcohol (or an aldehyde)"),
         ("bromine water", "orange to colourless", "an alkene"), ("sodium carbonate solution", "effervescence of CO₂", "a carboxylic acid"),
         ("2,4-dinitrophenylhydrazine (Brady’s reagent)", "an orange precipitate", "an aldehyde or ketone"),
         ("acidified silver nitrate after warming with NaOH(aq)", "a cream precipitate", "a bromoalkane")]
CHIRAL = [("butan-2-ol", True), ("2-chlorobutane", True), ("lactic acid, CH₃CH(OH)COOH", True), ("alanine, CH₃CH(NH₂)COOH", True),
          ("propan-2-ol", False), ("glycine, H₂NCH₂COOH", False), ("2-methylpropan-2-ol", False), ("3-methylhexane", True),
          ("1-chloropropane", False), ("butan-1-ol", False)]


def organic2(R, lv):
    k = R.randrange(5)
    if k == 0:
        m, n, s = R.choice(NMR)
        if R.random() < 0.5:
            return it("How many peaks are in the ¹H NMR spectrum of %s?" % m, str(n), ["1", "2", "3", "4", "5"],
                      "%s has %d different hydrogen environments, so %d peaks." % (m.split(",")[0].capitalize(), n, n), R)
        return it("Which splitting pattern is seen in the ¹H NMR spectrum of %s?" % m, s, [x for _, _, x in NMR],
                  "Use the n + 1 rule: a peak is split by the n hydrogens on the neighbouring carbon atoms. %s gives %s." % (m.split(",")[0].capitalize(), s), R)
    if k == 1:
        r, obs, g = R.choice(TESTS)
        if R.random() < 0.5:
            return it("A compound gives %s with %s. Which functional group does this show?" % (obs, r), g, [x for _, _, x in TESTS],
                      "%s with %s shows %s." % (obs.capitalize(), r, g), R)
        return it("What is seen when %s is tested with %s?" % (g, r), obs, [x for _, x, _ in TESTS], "%s gives %s with %s." % (g.capitalize(), obs, r), R)
    if k == 2:
        good = [m for m, c in CHIRAL if c]
        bad = [m for m, c in CHIRAL if not c]
        if R.random() < 0.5:
            a = R.choice(good)
            return it("Which of these compounds shows optical isomerism?", a, R.sample(bad, 3),
                      "%s has a chiral carbon: a carbon atom bonded to four different groups." % a.split(",")[0].capitalize(), R)
        a = R.choice(bad)
        return it("Which of these compounds does NOT show optical isomerism?", a, R.sample(good, 3),
                  "%s has no carbon atom with four different groups, so it has no chiral centre." % a.split(",")[0].capitalize(), R)
    f = R.choice([C.ch_org, C.ch_names, O.iupac])
    return f(R, lv)


def chem_ox(R, lv):
    return R.choice([C.ch_ox, C.ch_period, C.ch_coord, C.ch_dblock, O.dblock, O.complex_q])(R, lv)


MAKERS = {
    "inorganic": [(4, halogen), (2, C.ch_ox), (2, C.ch_period)],
    "tm": [(4, tm), (2, C.ch_coord), (2, C.ch_dblock), (1, O.dblock), (1, O.complex_q)],
    "organic2": [(5, organic2), (2, C.ch_org), (1, C.ch_names), (1, O.iupac)],
}
