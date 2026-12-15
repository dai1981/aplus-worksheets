# -*- coding: utf-8 -*-
"""Own CBSE Class 12 chemistry makers: IUPAC names from condensed formulae, molar masses, d-block magnetic moments,
oxidation state and coordination number of complexes."""
import math
from sci_common import item

SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
STEM = {1: "meth", 2: "eth", 3: "prop", 4: "but", 5: "pent", 6: "hex", 7: "hept", 8: "oct"}
HAL = {"F": "fluoro", "Cl": "chloro", "Br": "bromo", "I": "iodo"}


def _it(q, a, ws, e):
    try:
        return item(q, a, ws, e)
    except AssertionError:
        return None


def chain(n, pos, grp):
    """condensed formula with one group at carbon pos (1-based)"""
    out = []
    for i in range(1, n + 1):
        h = 3 if i in (1, n) else 2
        if n == 1:
            h = 4
        if i == pos:
            if grp == "=O":
                if i in (1, n):
                    out.append("CHO")
                    continue
                out.append("CO")
                continue
            if grp == "COOH":
                out.append("COOH")
                continue
            h -= 1
            out.append(("CH%d" % h if h > 1 else "CH" if h == 1 else "C") + "(" + grp + ")" if h != 2 else "CH₂" + grp)
            continue
        out.append("CH%d" % h if h > 1 else "CH")
    s = "–".join(out)
    return s.translate(SUB).replace("CH₁", "CH")


def name(n, pos, kind, x=None):
    p = min(pos, n + 1 - pos)
    st = STEM[n]
    if kind == "hal":
        return ("%d-%s%sane" % (p, HAL[x], st)) if n > 2 else "%s%sane" % (HAL[x], st)
    if kind == "ol":
        return "%san-%d-ol" % (st, p) if n > 2 else "%sanol" % st
    if kind == "amine":
        return "%san-%d-amine" % (st, p) if n > 2 else "%sanamine" % st
    if kind == "one":
        return "%san-%d-one" % (st, p) if n > 4 else "%sanone" % st
    if kind == "al":
        return "%sanal" % st
    if kind == "acid":
        return "%sanoic acid" % st


def iupac(R, lv):
    kind = R.choice(["hal", "hal", "ol", "amine", "one", "al", "acid"])
    n = R.randint(2, 7)
    x = R.choice(list(HAL))
    if kind in ("al", "acid"):
        pos = n
    elif kind == "one":
        if n < 3:
            return None
        pos = R.randint(2, n - 1)
    else:
        pos = R.randint(1, n)
    grp = {"hal": x, "ol": "OH", "amine": "NH₂", "one": "=O", "al": "=O", "acid": "COOH"}[kind]
    if pos < (n + 1) / 2:
        pos = n + 1 - pos
    f = chain(n, pos, grp)
    good = name(n, pos, kind, x)
    ws = set()
    st = STEM[n]
    p = min(pos, n + 1 - pos)
    q = max(pos, n + 1 - pos)
    if kind == "hal":
        ws |= {"%d-%s%sane" % (q, HAL[x], st) if q != p else "%d-%s%sane" % (p + 1, HAL[x], st), "%d-%s%sane" % (p, HAL[x], STEM[n + 1]),
               "%d-%s%sane" % (p, HAL[R.choice([h for h in HAL if h != x])], st), "%s%sane" % (HAL[x], st)}
    elif kind == "ol":
        ws |= {"%san-%d-ol" % (st, q if q != p else p + 1), "%san-%d-ol" % (STEM[n + 1], p), "%san-%d-al" % (st, p) if n > 2 else "%sanal" % st, "%sanol" % st if n > 2 else "%sanol" % STEM[n + 1]}
    elif kind == "amine":
        ws |= {"%san-%d-amine" % (st, q if q != p else p + 1), "%san-%d-amine" % (STEM[n + 1], p), "%san-%d-ol" % (st, p) if n > 2 else "%sanol" % st, "%sanamide" % st}
    elif kind == "one":
        ws |= {"%san-%d-one" % (st, q if q != p else p + 1), "%sanal" % st, "%san-%d-ol" % (st, p), "%sanone" % STEM[n + 1]}
    elif kind == "al":
        ws |= {"%sanone" % st if n > 2 else "%sanol" % st, "%sanol" % st, "%sanal" % STEM[n + 1], "%sanoic acid" % st}
    else:
        ws |= {"%sanal" % st, "%sanoic acid" % STEM[n + 1], "%sanol" % st, "%sanoic acid" % STEM[n - 1] if n > 2 else "methanoic acid"}
    ws = sorted(w for w in ws if w != good)
    R.shuffle(ws)
    if len(ws) < 3:
        return None
    if R.random() < 0.6:
        return _it("What is the IUPAC name of %s?" % f, good, ws[:3], "Number the chain of %d carbons from the end nearer the group: %s." % (n, good))
    fw = set()
    for pp in range(1, n + 1):
        if kind in ("al", "acid"):
            break
        if min(pp, n + 1 - pp) != p and not (kind == "one" and pp in (1, n)) and pp >= (n + 1) / 2:
            fw.add(chain(n, pp, grp))
    if kind != "acid" and kind != "al":
        fw.add(chain(n + 1 if n < 7 else n - 1, pos, grp))
        fw.add(chain(n, n, "OH" if grp != "OH" else "NH₂"))
    if kind in ("al", "acid") or len(fw) < 3:
        for m in (n - 1, n + 1):
            if 2 <= m <= 7:
                fw.add(chain(m, m, grp))
        fw.add(chain(n, n, "OH"))
    fw = sorted(w for w in fw if w != f)
    R.shuffle(fw)
    if len(fw) < 3:
        return None
    return _it("Which condensed formula is %s?" % good, f, fw[:3], "%s has %d carbons with the group at carbon %d: %s." % (good, n, p, f))


AM = {"C": 12, "H": 1, "O": 16, "N": 14, "Cl": 35.5, "Br": 80, "F": 19, "I": 127}


def molar(R, lv):
    n = R.randint(1, 8)
    kind = R.choice(["alkane", "ol", "acid", "hal", "amine", "al"])
    x = R.choice(["Cl", "Br", "F", "I"])
    if kind == "alkane":
        f, m = "C%dH%d" % (n, 2 * n + 2), 12 * n + 2 * n + 2
        nm = STEM[n] + "ane"
    elif kind == "ol":
        f, m = "C%dH%dOH" % (n, 2 * n + 1), 12 * n + 2 * n + 1 + 17
        nm = "an alcohol"
    elif kind == "acid":
        f, m = "C%dH%dCOOH" % (n - 1, 2 * n - 1) if n > 1 else "HCOOH", 12 * n + 2 * n + 32
        nm = STEM[n] + "anoic acid"
    elif kind == "hal":
        f, m = "C%dH%d%s" % (n, 2 * n + 1, x), 12 * n + 2 * n + 1 + AM[x]
        nm = "a haloalkane"
    elif kind == "amine":
        f, m = "C%dH%dNH₂" % (n, 2 * n + 1), 12 * n + 2 * n + 1 + 16
        nm = "an amine"
    else:
        f, m = "C%dH%dCHO" % (n - 1, 2 * n - 1) if n > 1 else "HCHO", 12 * n + 2 * n + 16
        nm = STEM[n] + "anal"
    import re as _re
    f = _re.sub(r"C1(?=H)", "C", f)
    f = _re.sub(r"H1(?!\d)", "H", f).translate(SUB)
    ms = lambda v: ("%g" % v) + " g mol⁻¹"
    ws = [ms(v) for v in dict.fromkeys([m + 14, m - 14, m + 2, m + 16 if m % 2 else m - 2]) if v != m and v > 0]
    return _it("What is the molar mass of %s (%s)? (C = 12, H = 1, O = 16, N = 14, F = 19, Cl = 35.5, Br = 80, I = 127)" % (f, nm), ms(m), ws[:3],
               "Add the atomic masses: %s = %s." % (f, ms(m)))


D = {"Sc": 3, "Ti": 4, "V": 5, "Cr": 6, "Mn": 7, "Fe": 8, "Co": 9, "Ni": 10, "Cu": 11, "Zn": 12}
SUP = str.maketrans("0123456789+", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺")


def unpaired(d):
    return d if d <= 5 else 10 - d


def dblock(R, lv):
    m = R.choice(list(D))
    q = R.choice([2, 3] + ([1] if m == "Cu" else []) + ([4] if m in ("Ti", "V", "Mn") else []))
    d = D[m] + 2 - q - (1 if m in ("Cr", "Cu") and False else 0)
    d = (D[m] + 2) - q if True else d
    # 3d count of M^q+ : group number - q
    d = {"Sc": 3, "Ti": 4, "V": 5, "Cr": 6, "Mn": 7, "Fe": 8, "Co": 9, "Ni": 10, "Cu": 11, "Zn": 12}[m] - q
    if d < 0 or d > 10:
        return None
    ion = m + ("%d+" % q).translate(SUP)
    n = unpaired(d)
    k = R.choice(["conf", "n", "mu"])
    if k == "conf":
        ws = ["[Ar] 3d%s" % str(x).translate(SUP[:0] if False else SUP) for x in dict.fromkeys([d + 1, d - 1 if d > 0 else d + 2, d + 2, (d - 2) if d >= 2 else d + 3]) if x != d and 0 <= x <= 10]
        return _it("What is the outer electronic configuration of %s?" % ion, "[Ar] 3d%s" % str(d).translate(SUP), ws[:3],
                   "%s has lost its 4s electrons first and then %s 3d electron(s): [Ar] 3d%s." % (ion, "no" if q == 2 else q - 2, str(d).translate(SUP)))
    if k == "n":
        ws = [str(x) for x in dict.fromkeys([d if d != n else n + 1, 10 - n if 10 - n != n else n + 2, max(0, n - 1), n + 1]) if x != n]
        return _it("How many unpaired electrons does %s have? (3d%s)" % (ion, str(d).translate(SUP)), str(n), ws[:3],
                   "3d%s by Hund’s rule has %d unpaired electron(s)." % (str(d).translate(SUP), n))
    mu = math.sqrt(n * (n + 2))
    fm = lambda v: ("%.2f" % v).rstrip("0").rstrip(".") + " BM"
    ws = [fm(v) for v in dict.fromkeys([math.sqrt((n + 1) * (n + 3)), math.sqrt(max(n - 1, 0) * (n + 1)), n * (n + 2), math.sqrt(n) if n else 1.73]) if fm(v) != fm(mu)]
    return _it("What is the spin-only magnetic moment of %s? (3d%s)" % (ion, str(d).translate(SUP)), fm(mu), ws[:3],
               "%d unpaired electron(s): μ = √(n(n + 2)) = √%d = %s." % (n, n * (n + 2), fm(mu)))


LIG = [("NH₃", 0, 1, "ammine"), ("H₂O", 0, 1, "aqua"), ("Cl", -1, 1, "chlorido"), ("CN", -1, 1, "cyanido"), ("en", 0, 2, "ethane-1,2-diamine"),
       ("C₂O₄", -2, 2, "oxalato"), ("NO₂", -1, 1, "nitrito-N"), ("Br", -1, 1, "bromido"), ("py", 0, 1, "pyridine")]
MET = [("Co", [2, 3]), ("Cr", [3]), ("Fe", [2, 3]), ("Ni", [2]), ("Cu", [2]), ("Pt", [2, 4]), ("Mn", [2]), ("Zn", [2]), ("Ru", [2, 3]), ("Rh", [3])]
ROM = {0: "0", 1: "I", 2: "II", 3: "III", 4: "IV"}


def complex_q(R, lv):
    m, oss = R.choice(MET)
    ox = R.choice(oss)
    cn = R.choice([4, 6]) if m in ("Ni", "Cu", "Pt", "Zn", "Fe", "Co") else 6
    ligs = []
    left = cn
    pool = R.sample(LIG, 3)
    for L in pool:
        if left <= 0:
            break
        k = R.randint(1, max(1, left // L[2]))
        if L == pool[-1] or R.random() < 0.3:
            k = left // L[2]
        k = min(k, left // L[2])
        if k:
            ligs.append((L, k))
            left -= k * L[2]
    if left != 0 or not ligs:
        return None
    charge = ox + sum(L[1] * k for L, k in ligs)
    def lt(L, k):
        sub = str(k).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")) if k > 1 else ""
        if L[0] in ("Cl", "Br"):
            return L[0] + sub
        return "(%s)%s" % (L[0], sub) if (k > 1 or len(L[0]) > 2) else L[0]
    body = "[%s%s]" % (m, "".join(lt(L, k) for L, k in ligs))
    if charge > 0:
        f = body + ("Cl" + (str(charge).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")) if charge > 1 else ""))
    elif charge < 0:
        f = "K" + (str(-charge).translate(str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")) if charge < -1 else "") + body
    else:
        f = body
    k = R.choice(["ox", "cn"])
    if k == "ox":
        ws = ["+%d" % x if x > 0 else str(x).replace("-", "−") for x in dict.fromkeys([ox + 1, ox - 1, charge, ox + 2, -ox]) if x != ox]
        a = "+%d" % ox if ox > 0 else "0"
        ws = [w for w in ws if w != a and w != "+0"]
        return _it("What is the oxidation state of %s in %s?" % (m, f), a, ws[:3],
                   "Charge of the complex ion = %+d; ligands contribute %+d, so %s is %s." % (charge, sum(L[1] * k for L, k in ligs), m, a))
    nl = sum(k for L, k in ligs)
    ws = [str(x) for x in dict.fromkeys([nl, cn + 2, cn - 2, ox, nl + 1]) if x != cn]
    return _it("What is the coordination number of %s in %s?" % (m, f), str(cn), ws[:3],
               "Count the donor atoms: %s; the coordination number is %d." % (", ".join("%d × %s (%s)" % (k, L[0], "bidentate" if L[2] == 2 else "monodentate") for L, k in ligs), cn))


COMP = {"A": "T", "T": "A", "G": "C", "C": "G"}


def biomol(R, lv):
    k = R.choice(["comp", "rna", "chargaff", "peptide", "water"])
    if k in ("comp", "rna"):
        n = R.randint(6, 9)
        s = "".join(R.choice("ATGC") for _ in range(n))
        good = "".join(COMP[c] for c in s)
        if k == "rna":
            good = good.replace("T", "U")
        ws = {s, good[::-1], "".join(COMP[c] for c in s[::-1]) if k == "comp" else s.replace("T", "U"),
              good.replace("U", "T") if k == "rna" else good.replace("T", "U"), good[1:] + good[0]}
        ws = sorted(w for w in ws if w != good)
        R.shuffle(ws)
        q = ("A DNA strand reads 5′-%s-3′. What is the sequence of its complementary DNA strand (written 3′ to 5′)?" if k == "comp"
             else "A DNA template strand reads 3′-%s-5′. What is the sequence of the mRNA made from it (written 5′ to 3′)?") % s
        return _it(q, good, ws[:3], "Pair A with %s and G with C: %s." % ("T" if k == "comp" else "U (RNA has uracil)", good))
    if k == "chargaff":
        g = R.randint(10, 40)
        a = 50 - g
        what = R.choice(["A", "T", "C"])
        val = {"A": a, "T": a, "C": g}[what]
        ws = ["%d%%" % v for v in dict.fromkeys([100 - g, 2 * g, g if what != "C" else a, 100 - 2 * g, a + 10]) if v != val and v > 0]
        return _it("A double-stranded DNA sample contains %d%% guanine. What percentage of %s does it contain?" % (g, {"A": "adenine", "T": "thymine", "C": "cytosine"}[what]),
                   "%d%%" % val, ws[:3], "G = C = %d%%, so A + T = %d%% and A = T = %d%%." % (g, 100 - 2 * g, a))
    n = R.randint(3, 60)
    if k == "peptide":
        return _it("How many peptide bonds are there in a polypeptide chain of %d amino acids?" % n, str(n - 1), [str(n), str(n + 1), str(n // 2 if n // 2 != n - 1 else n - 2)],
                   "A chain of n amino acids has n − 1 peptide bonds: %d − 1 = %d." % (n, n - 1))
    return _it("How many water molecules are released when %d amino acids join to form one polypeptide chain?" % n, str(n - 1), [str(n), str(2 * n), str(n + 1)],
               "One water molecule is lost for each peptide bond: %d − 1 = %d." % (n, n - 1))


def genetics(R, lv):
    k = R.choice(["mono", "di", "test", "blood", "xlink", "codon"])
    if k == "mono":
        tr = R.choice([("tall", "dwarf", "T", "t"), ("round", "wrinkled", "R", "r"), ("yellow", "green", "Y", "y"), ("violet", "white", "V", "v")])
        p = R.choice(["FF", "Ff"])
        if p == "FF":
            return _it("In a monohybrid cross between two heterozygous %s pea plants (%s%s × %s%s), what is the phenotypic ratio of the F₂ generation?" % (tr[0], tr[2], tr[3], tr[2], tr[3]),
                       "3 %s : 1 %s" % (tr[0], tr[1]), ["1 %s : 1 %s" % (tr[0], tr[1]), "1 %s : 2 %s" % (tr[0], tr[1]), "9 %s : 7 %s" % (tr[0], tr[1])],
                       "%s%s × %s%s gives 1 %s%s : 2 %s%s : 1 %s%s, that is 3 %s : 1 %s." % (tr[2], tr[3], tr[2], tr[3], tr[2], tr[2], tr[2], tr[3], tr[3], tr[3], tr[0], tr[1]))
        return _it("What is the genotypic ratio of the F₂ generation of a monohybrid cross (%s%s × %s%s)?" % (tr[2], tr[3], tr[2], tr[3]), "1 : 2 : 1", ["3 : 1", "1 : 1", "9 : 3 : 3 : 1"],
                   "The genotypes are %s%s, %s%s and %s%s in the ratio 1 : 2 : 1." % (tr[2], tr[2], tr[2], tr[3], tr[3], tr[3]))
    if k == "di":
        n = R.choice([16, 32, 64, 160, 320, 480, 800, 1600])
        cls = R.choice([("both dominant", 9), ("one dominant and one recessive (each class)", 3), ("both recessive", 1)])
        v = n * cls[1] // 16
        return _it("In a dihybrid cross (RrYy × RrYy), %d offspring are produced. About how many show %s traits?" % (n, cls[0]), str(v),
                   [str(x) for x in dict.fromkeys([n * 3 // 16 if cls[1] != 3 else n * 9 // 16, n // 4, n * 1 // 16 if cls[1] != 1 else n * 3 // 16, n // 2]) if x != v][:3],
                   "The ratio is 9 : 3 : 3 : 1, so %d/16 × %d = %d." % (cls[1], n, v))
    if k == "test":
        g = R.choice(["Tt", "TT"])
        good = "all tall" if g == "TT" else "1 tall : 1 dwarf"
        return _it("A tall pea plant (%s) is crossed with a dwarf plant (tt). What is the result of this test cross?" % g, good,
                   [x for x in ["all tall", "1 tall : 1 dwarf", "3 tall : 1 dwarf", "all dwarf"] if x != good][:3], "%s × tt gives %s." % (g, good))
    if k == "blood":
        rows = [("I^A I^A × I^B I^B", "AB only"), ("I^A i × I^B i", "A, B, AB and O"), ("ii × ii", "O only"), ("I^A I^B × ii", "A and B only"), ("I^A I^A × ii", "A only")]
        x, a = R.choice(rows)
        return _it("Which blood groups can the children of parents with genotypes %s have?" % x.replace("^A", "ᴬ").replace("^B", "ᴮ"), a,
                   R.sample([r[1] for r in rows if r[1] != a], 3), "Combine one allele from each parent: %s." % a)
    if k == "xlink":
        return _it("A colour-blind man marries a woman who is homozygous for normal vision. What is the chance that their son is colour-blind?", "0%",
                   ["25%", "50%", "100%"], "Sons get their X chromosome from the mother, who has only normal alleles.") if R.random() < 0.5 else \
            _it("A carrier woman (XᶜX) marries a man with normal vision. What fraction of their sons is expected to be colour-blind?", "50%",
                ["0%", "25%", "100%"], "Each son gets one of the mother’s two X chromosomes, so half get Xᶜ.")
    n = R.randint(30, 600) * 3
    return _it("A gene coding region (without stop codon) has %d nucleotides. How many amino acids does it code for?" % n, str(n // 3),
               [str(n), str(n // 2), str(n // 3 - 1)], "Each codon has three nucleotides: %d ÷ 3 = %d." % (n, n // 3))


def ecology(R, lv):
    k = R.choice(["ten", "growth", "density", "pyramid"])
    if k == "ten":
        e = R.choice([1000, 2000, 5000, 10000, 20000, 50000, 100000])
        lv2 = R.choice([2, 3, 4])
        v = e / 10 ** (lv2 - 1)
        name = {2: "primary consumers", 3: "secondary consumers", 4: "tertiary consumers"}[lv2]
        fm = lambda x: ("%g" % x) + " J"
        return _it("Producers in an ecosystem fix %d J of energy. By the 10%% law, how much energy reaches the %s?" % (e, name), fm(v),
                   [fm(x) for x in dict.fromkeys([e / 10 ** lv2, e / 10 ** (lv2 - 2), e * 0.9, e / 2]) if x != v][:3], "Only about 10%% passes to each next level: %d × (1/10)^%d = %s." % (e, lv2 - 1, fm(v)))
    if k == "growth":
        N = R.choice([100, 200, 250, 400, 500, 800, 1000])
        b = R.randint(5, 60)
        d = R.randint(1, b - 1)
        r = (b - d) / N
        fm = lambda x: ("%.3f" % x).rstrip("0").rstrip(".")
        return _it("A population of %d has %d births and %d deaths in a year. What is the per capita growth rate (r)?" % (N, b, d), fm(r),
                   [fm(x) for x in dict.fromkeys([(b + d) / N, b / N, d / N, (b - d) / 100]) if fm(x) != fm(r)][:3], "r = (b − d)/N = (%d − %d)/%d = %s." % (b, d, N, fm(r)))
    if k == "density":
        n = R.randint(20, 400)
        a = R.choice([2, 4, 5, 8, 10, 20])
        fm = lambda x: ("%.2f" % x).rstrip("0").rstrip(".")
        return _it("%d plants of a species are counted in an area of %d m². What is the population density?" % (n, a), fm(n / a) + " per m²",
                   [fm(x) + " per m²" for x in dict.fromkeys([a / n, n * a, n / (a * 2), n / a + 1]) if fm(x) != fm(n / a)][:3], "Density = number ÷ area = %d ÷ %d = %s per m²." % (n, a, fm(n / a)))
    rows = [("pyramid of numbers in a tree ecosystem", "spindle-shaped"), ("pyramid of biomass in the sea", "inverted"), ("pyramid of energy", "upright")]
    x, a = R.choice(rows)
    return _it("What is the usual shape of the %s?" % x, a, [o for o in ["spindle-shaped", "inverted", "upright", "circular"] if o != a], "The %s is %s." % (x, a))
