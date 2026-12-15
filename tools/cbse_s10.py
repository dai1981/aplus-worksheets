# -*- coding: utf-8 -*-
"""
CBSE Class 10 Science board-exam data for cbse_exam (per NCERT chapter):
AR = assertion–reason rows (A true, A false, R true, R false; R explains A), TF = (true, false) statements,
ROWS = two-column tables (Match the columns, which pair is (not) matched), GROUPS = {label: [members]},
OWN = calculation and reasoning makers with many different questions.
"""
from fractions import Fraction as F
from sci_common import item


def nm(x, d=2):
    """number with at most d decimals, no trailing zeros"""
    x = round(float(x), d)
    s = ("%." + str(d) + "f") % x
    s = s.rstrip("0").rstrip(".") if "." in s else s
    if s.startswith("-"):
        s = "−" + s[1:]
    return s


def NQ(q, ans, wrongs, e, unit="", d=2):
    a = nm(ans, d) + unit
    ws = []
    for w in list(wrongs) + [ans * 2, ans / 2, ans * 10, ans + 1, ans * 1.5]:
        t = nm(w, d) + unit
        if w > 0 and t != a and t not in ws:
            ws.append(t)
    if len(ws) < 3:
        return None
    return item(q, a, ws[:3], e)


# ------------------------------------------------------------------ chemical reactions
EQS = [  # unbalanced skeleton with blanks, balanced coefficients
    (["Fe", "H₂O"], ["Fe₃O₄", "H₂"], (3, 4, 1, 4)),
    (["H₂", "O₂"], ["H₂O"], (2, 1, 2)),
    (["Mg", "O₂"], ["MgO"], (2, 1, 2)),
    (["Na", "H₂O"], ["NaOH", "H₂"], (2, 2, 2, 1)),
    (["N₂", "H₂"], ["NH₃"], (1, 3, 2)),
    (["CH₄", "O₂"], ["CO₂", "H₂O"], (1, 2, 1, 2)),
    (["Al", "O₂"], ["Al₂O₃"], (4, 3, 2)),
    (["KClO₃"], ["KCl", "O₂"], (2, 2, 3)),
    (["H₂O₂"], ["H₂O", "O₂"], (2, 2, 1)),
    (["Pb(NO₃)₂"], ["PbO", "NO₂", "O₂"], (2, 2, 4, 1)),
    (["FeSO₄"], ["Fe₂O₃", "SO₂", "SO₃"], (2, 1, 1, 1)),
    (["AgCl"], ["Ag", "Cl₂"], (2, 2, 1)),
    (["Zn", "HCl"], ["ZnCl₂", "H₂"], (1, 2, 1, 1)),
    (["Cu", "O₂"], ["CuO"], (2, 1, 2)),
    (["CaO", "H₂O"], ["Ca(OH)₂"], (1, 1, 1)),
    (["BaCl₂", "Na₂SO₄"], ["BaSO₄", "NaCl"], (1, 1, 1, 2)),
    (["Al", "HCl"], ["AlCl₃", "H₂"], (2, 6, 2, 3)),
    (["C₂H₆", "O₂"], ["CO₂", "H₂O"], (2, 7, 4, 6)),
    (["Fe", "O₂"], ["Fe₂O₃"], (4, 3, 2)),
    (["NaHCO₃"], ["Na₂CO₃", "H₂O", "CO₂"], (2, 1, 1, 1)),
    (["Fe₂O₃", "Al"], ["Al₂O₃", "Fe"], (1, 2, 1, 2)),
    (["MnO₂", "HCl"], ["MnCl₂", "H₂O", "Cl₂"], (1, 4, 1, 2, 1)),
    (["Na", "Cl₂"], ["NaCl"], (2, 1, 2)),
    (["C₃H₈", "O₂"], ["CO₂", "H₂O"], (1, 5, 3, 4)),
    (["Ca(OH)₂", "CO₂"], ["CaCO₃", "H₂O"], (1, 1, 1, 1)),
    (["NaOH", "H₂SO₄"], ["Na₂SO₄", "H₂O"], (2, 1, 1, 2)),
    (["Cu", "AgNO₃"], ["Cu(NO₃)₂", "Ag"], (1, 2, 1, 2)),
    (["Fe", "Cl₂"], ["FeCl₃"], (2, 3, 2)),
]


def _eqs(rs, ps, co):
    lhs = " + ".join(("" if c == 1 else str(c)) + f for c, f in zip(co, rs))
    rhs = " + ".join(("" if c == 1 else str(c)) + f for c, f in zip(co[len(rs):], ps))
    return lhs + " → " + rhs


def balance_q(R, lv):
    rs, ps, co = R.choice(EQS)
    skel = " + ".join(rs) + " → " + " + ".join(ps)
    ws = set()
    tries = 0
    while len(ws) < 3 and tries < 60:
        tries += 1
        c = list(co)
        i = R.randrange(len(c))
        c[i] = max(1, c[i] + R.choice([-1, 1, 2]))
        if R.random() < 0.4:
            j = R.randrange(len(c))
            c[j] = max(1, c[j] + R.choice([-1, 1]))
        if tuple(c) != co:
            ws.add(_eqs(rs, ps, c))
    if len(ws) < 3:
        return None
    if R.random() < 0.5:
        return item("Which is the balanced form of the equation %s?" % skel, _eqs(rs, ps, co), sorted(ws)[:3],
                    "Count the atoms of each element on both sides: %s is balanced." % _eqs(rs, ps, co))
    k = R.randrange(len(co))
    sp = (rs + ps)[k]
    good = co[k]
    w = sorted({good + 1, good * 2, max(1, good - 1), good + 2, 3 if good != 3 else 4} - {good})[:3]
    return item("When %s is balanced with the smallest whole numbers, what is the coefficient of %s?" % (skel, sp), str(good), [str(x) for x in w],
                "Balanced equation: %s. The coefficient of %s is %d." % (_eqs(rs, ps, co), sp, good))


REACT_TYPE = [
    ("CaO + H₂O → Ca(OH)₂", "combination reaction"), ("2Mg + O₂ → 2MgO", "combination reaction"), ("C + O₂ → CO₂", "combination reaction"),
    ("2H₂ + O₂ → 2H₂O", "combination reaction"), ("NH₃ + HCl → NH₄Cl", "combination reaction"),
    ("CaCO₃ → CaO + CO₂ (on heating)", "thermal decomposition"), ("2FeSO₄ → Fe₂O₃ + SO₂ + SO₃", "thermal decomposition"),
    ("2Pb(NO₃)₂ → 2PbO + 4NO₂ + O₂", "thermal decomposition"), ("2KClO₃ → 2KCl + 3O₂ (on heating)", "thermal decomposition"),
    ("2H₂O → 2H₂ + O₂ (passing current)", "electrolytic decomposition"), ("2NaCl (molten) → 2Na + Cl₂", "electrolytic decomposition"),
    ("2AgCl → 2Ag + Cl₂ (in sunlight)", "photolytic decomposition"), ("2AgBr → 2Ag + Br₂ (in sunlight)", "photolytic decomposition"),
    ("Fe + CuSO₄ → FeSO₄ + Cu", "displacement reaction"), ("Zn + CuSO₄ → ZnSO₄ + Cu", "displacement reaction"),
    ("Zn + H₂SO₄ → ZnSO₄ + H₂", "displacement reaction"), ("Cu + 2AgNO₃ → Cu(NO₃)₂ + 2Ag", "displacement reaction"),
    ("Na₂SO₄ + BaCl₂ → BaSO₄ + 2NaCl", "double displacement reaction"), ("AgNO₃ + NaCl → AgCl + NaNO₃", "double displacement reaction"),
    ("Pb(NO₃)₂ + 2KI → PbI₂ + 2KNO₃", "double displacement reaction"), ("NaOH + HCl → NaCl + H₂O", "double displacement reaction"),
]
COLOUR = [("lead iodide precipitate", "yellow"), ("barium sulphate precipitate", "white"), ("silver chloride precipitate", "white"),
          ("copper sulphate solution", "blue"), ("iron sulphate (ferrous sulphate) crystals", "green"), ("rust (hydrated iron(III) oxide)", "reddish brown"),
          ("copper oxide formed on heating copper", "black"), ("NO₂ gas from heating lead nitrate", "brown"), ("silver formed when AgCl lies in sunlight", "grey")]

# ------------------------------------------------------------------ acids, bases and salts
def neutral_q(R, lv):
    a = R.choice([5, 8, 10, 12, 15, 20, 25])
    b = R.choice([4, 6, 8, 10, 12, 15, 16, 20])
    k = R.choice([2, 3, 4, F(3, 2), F(5, 2)])
    acid = R.choice(["hydrochloric acid", "dilute nitric acid", "dilute sulphuric acid"])
    base = R.choice(["sodium hydroxide solution", "potassium hydroxide solution"])
    ans = b * k
    if ans != int(ans):
        return None
    return NQ("%d mL of a %s is completely neutralised by %d mL of a given %s. How much of the same %s will be needed to neutralise %s mL of the same %s?"
              % (b, base, a, acid, acid, nm(b * k), base), a * k,
              [a * k + 2, b, a + b * k - b, a / k], "The volume needed is proportional: %d × %s = %s mL." % (a, nm(k), nm(a * k)), " mL")


PH = [("pure water", "7"), ("blood", "about 7.4"), ("lemon juice", "about 2.5"), ("gastric juice in the stomach", "about 1.2"),
      ("milk of magnesia", "about 10"), ("1 M sodium hydroxide", "about 14"), ("vinegar", "about 3"), ("soap solution", "about 9 to 10"),
      ("household ammonia solution", "about 11.5")]
INDIC = [("blue litmus in acid", "turns red"), ("red litmus in base", "turns blue"), ("phenolphthalein in base", "turns pink"),
         ("phenolphthalein in acid", "stays colourless"), ("methyl orange in acid", "turns red"), ("methyl orange in base", "turns yellow"),
         ("turmeric in base", "turns reddish brown"), ("onion smell in base", "disappears")]
SALT = [("sodium chloride (NaCl)", "HCl and NaOH"), ("sodium carbonate (Na₂CO₃)", "H₂CO₃ and NaOH"), ("ammonium chloride (NH₄Cl)", "HCl and NH₄OH"),
        ("copper sulphate (CuSO₄)", "H₂SO₄ and Cu(OH)₂"), ("potassium nitrate (KNO₃)", "HNO₃ and KOH"), ("calcium sulphate (CaSO₄)", "H₂SO₄ and Ca(OH)₂"),
        ("sodium acetate (CH₃COONa)", "CH₃COOH and NaOH"), ("ammonium nitrate (NH₄NO₃)", "HNO₃ and NH₄OH")]
COMMON = [("baking soda", "NaHCO₃"), ("washing soda", "Na₂CO₃·10H₂O"), ("bleaching powder", "CaOCl₂"), ("plaster of Paris", "CaSO₄·½H₂O"),
          ("gypsum", "CaSO₄·2H₂O"), ("common salt", "NaCl"), ("blue vitriol", "CuSO₄·5H₂O"), ("quicklime", "CaO"),
          ("slaked lime", "Ca(OH)₂"), ("caustic soda", "NaOH")]

# ------------------------------------------------------------------ metals: reactivity series
SERIES = ["potassium", "sodium", "calcium", "magnesium", "aluminium", "zinc", "iron", "lead", "copper", "mercury", "silver", "gold"]
SYM = {"potassium": "K", "sodium": "Na", "calcium": "Ca", "magnesium": "Mg", "aluminium": "Al", "zinc": "Zn", "iron": "Fe", "lead": "Pb",
       "copper": "Cu", "mercury": "Hg", "silver": "Ag", "gold": "Au"}
SALTS = {"zinc": "zinc sulphate", "iron": "iron(II) sulphate", "copper": "copper sulphate", "silver": "silver nitrate", "lead": "lead nitrate",
         "aluminium": "aluminium sulphate", "magnesium": "magnesium sulphate"}


def displace_q(R, lv):
    a = R.choice(SERIES[3:11])
    b = R.choice([m for m in SALTS if m != a])
    yes = SERIES.index(a) < SERIES.index(b)
    k = R.random()
    if k < 0.5:
        ans = "Yes, because %s is more reactive than %s." % (a, b) if yes else "No, because %s is less reactive than %s." % (a, b)
        ws = ["No, because %s is less reactive than %s." % (a, b) if yes else "Yes, because %s is more reactive than %s." % (a, b),
              "Yes, because all metals displace other metals.", "No, because metals never react with salt solutions."]
        return item("A strip of %s is placed in %s solution. Will %s be displaced?" % (a, SALTS[b], b), ans, ws,
                    "In the reactivity series %s is %s %s, so %s." % (a, "above" if yes else "below", b, "it displaces it" if yes else "no reaction happens"))
    trio = R.sample(SERIES[:11], 4)
    order = sorted(trio, key=SERIES.index)
    if R.random() < 0.5:
        return item("Which of these metals is the most reactive: %s?" % ", ".join(trio), order[0], order[1:],
                    "In the reactivity series %s." % " > ".join(order))
    return item("Which of these metals is the least reactive: %s?" % ", ".join(trio), order[-1], order[:-1],
                "In the reactivity series %s." % " > ".join(order))


EXTRACT = [("sodium", "electrolysis of the molten chloride"), ("potassium", "electrolysis of the molten chloride"), ("aluminium", "electrolysis of molten alumina"),
           ("magnesium", "electrolysis of the molten chloride"), ("calcium", "electrolysis of the molten chloride"), ("zinc", "roasting, then reduction with carbon"),
           ("iron", "reduction of the oxide with carbon"), ("mercury", "heating the sulphide ore in air"), ("copper", "heating the sulphide ore in air (self-reduction)"),
           ("gold", "found free in nature")]
ORE = [("bauxite", "aluminium"), ("haematite", "iron"), ("cinnabar", "mercury"), ("zinc blende", "zinc"), ("copper glance", "copper"),
       ("rock salt", "sodium"), ("magnetite", "iron"), ("galena", "lead")]
PROP = [("the metal that is liquid at room temperature", "mercury"), ("the non-metal that is liquid at room temperature", "bromine"),
        ("the best conductor of heat", "silver"), ("a non-metal that conducts electricity", "graphite"), ("the hardest natural substance", "diamond"),
        ("a metal soft enough to cut with a knife", "sodium"), ("a metal that melts in the palm of the hand", "gallium"), ("a non-metal that is lustrous", "iodine"),
        ("the metal stored in kerosene", "sodium"), ("the non-metal stored in water", "white phosphorus")]

# ------------------------------------------------------------------ carbon compounds
PREF = ["meth", "eth", "prop", "but", "pent", "hex", "hept", "oct", "non", "dec"]


def sub(n):
    return "".join("₀₁₂₃₄₅₆₇₈₉"[int(c)] for c in str(n)) if n != 1 else ""


def carbon_q(R, lv):
    k = R.choice(["ane", "ene", "yne", "ol", "al", "oic", "one"])
    nmin = {"ane": 1, "ene": 2, "yne": 2, "ol": 1, "al": 1, "oic": 1, "one": 3}[k]
    n = R.randint(nmin, 6 if k in ("al", "oic", "one", "ol") else 8)
    if k == "ane":
        f = "C%sH%s" % (sub(n), sub(2 * n + 2))
    elif k == "ene":
        f = "C%sH%s" % (sub(n), sub(2 * n))
    elif k == "yne":
        f = "C%sH%s" % (sub(n), sub(2 * n - 2))
    elif k == "ol":
        f = "C%sH%sOH" % (sub(n), sub(2 * n + 1))
    elif k == "al":
        f = "C%sH%sCHO" % (sub(n - 1), sub(2 * n - 1)) if n > 1 else "HCHO"
    elif k == "oic":
        f = "C%sH%sCOOH" % (sub(n - 1), sub(2 * n - 1)) if n > 1 else "HCOOH"
    else:
        f = "C%sH%sCOC%sH%s" % ("", sub(3), "", sub(3)) if n == 3 else None
        if not f:
            return None
    name = PREF[n - 1] + {"ane": "ane", "ene": "ene", "yne": "yne", "ol": "anol", "al": "anal", "oic": "anoic acid", "one": "anone"}[k]
    others = []
    for kk in ["ane", "ene", "yne", "ol", "al", "oic"]:
        if kk != k:
            others.append(PREF[n - 1] + {"ane": "ane", "ene": "ene", "yne": "yne", "ol": "anol", "al": "anal", "oic": "anoic acid"}[kk])
    others += [PREF[min(n, 9)] + name[len(PREF[n - 1]):], PREF[max(n - 2, 0)] + name[len(PREF[n - 1]):]]
    others = [o for o in dict.fromkeys(others) if o != name]
    R.shuffle(others)
    if R.random() < 0.6:
        return item("What is the IUPAC name of %s?" % f, name, others[:3],
                    "%d carbon atom%s gives the stem ‘%s’ and the ending tells the group: %s." % (n, "" if n == 1 else "s", PREF[n - 1], name))
    if k in ("ane", "ene", "yne"):
        ws = []
        for kk in ("ane", "ene", "yne"):
            if kk != k:
                ws.append("C%sH%s" % (sub(n), sub({"ane": 2 * n + 2, "ene": 2 * n, "yne": 2 * n - 2}[kk])))
        ws.append("C%sH%s" % (sub(n + 1), sub({"ane": 2 * n + 4, "ene": 2 * n + 2, "yne": 2 * n}[k])))
        if n == 2 and k == "yne":
            ws = [w for w in ws if w != "C₂H₂"]
        if len(set(ws)) < 3:
            return None
        return item("What is the molecular formula of %s?" % name, f, ws[:3],
                    "%s: Cₙ%s with n = %d gives %s." % ({"ane": "Alkane", "ene": "Alkene", "yne": "Alkyne"}[k], {"ane": "H₂ₙ₊₂", "ene": "H₂ₙ", "yne": "H₂ₙ₋₂"}[k], n, f))
    return None


def homolog_q(R, lv):
    n = R.randint(1, 8)
    m = R.randint(1, 3)
    kind = R.choice(["alkane", "alcohol", "alkene"])
    if kind == "alkene" and n < 2:
        return None
    mass = 14 * m
    return item("Two members of a homologous series differ by %d carbon atom%s. By how much do their molecular masses differ?" % (m, "" if m == 1 else "s"),
                "%d u" % mass, ["%d u" % x for x in (12 * m, 16 * m, 14 * m + 2)],
                "Successive members differ by CH₂ (12 + 2 = 14 u), so %d × 14 = %d u." % (m, mass))


FG = [("–OH", "alcohol"), ("–CHO", "aldehyde"), ("–COOH", "carboxylic acid"), ("C=O inside the chain", "ketone"), ("–Cl, –Br", "haloalkane"),
      ("C=C", "alkene"), ("C≡C", "alkyne")]
CARB_USE = [("ethanol", "a solvent and a fuel"), ("ethanoic acid (5–8% solution)", "vinegar"), ("ethyne with oxygen", "welding flame"),
            ("hydrogenated oil", "vanaspati ghee"), ("soap", "removing oily dirt in soft water"), ("detergent", "cleaning in hard water"),
            ("ester", "perfumes and flavours")]

# ------------------------------------------------------------------ life processes
LIFE = [("salivary amylase", "breaks starch into sugar"), ("pepsin", "digests proteins in the stomach"), ("trypsin", "digests proteins in the small intestine"),
        ("lipase", "breaks down emulsified fats"), ("bile", "emulsifies fats"), ("villi", "increase the surface area for absorption"),
        ("hydrochloric acid in the stomach", "makes the medium acidic for pepsin"), ("mucus in the stomach", "protects the inner lining from the acid"),
        ("alveoli", "the site of gas exchange in the lungs"), ("haemoglobin", "carries oxygen in red blood cells"), ("platelets", "help the blood to clot"),
        ("valves in the heart", "stop the blood from flowing backwards"), ("xylem", "carries water and minerals"), ("phloem", "carries food"),
        ("stomata", "exchange gases and lose water vapour"), ("guard cells", "open and close the stomata"), ("nephron", "the filtering unit of the kidney"),
        ("glomerulus", "filters the blood in Bowman's capsule"), ("ureter", "carries urine from the kidney to the bladder"), ("lymph", "carries digested fat and drains tissue fluid")]
NUTRI = {"autotrophic": ["green plants", "algae", "some bacteria such as cyanobacteria"],
         "heterotrophic – holozoic": ["human beings", "Amoeba", "dogs", "cows"],
         "heterotrophic – parasitic": ["Cuscuta (amarbel)", "ticks", "lice", "tapeworms"],
         "heterotrophic – saprophytic": ["mushrooms", "bread mould", "yeast"]}

# ------------------------------------------------------------------ control and coordination
HORM = [("insulin", "lowers the blood sugar level"), ("thyroxin", "controls carbohydrate, protein and fat metabolism"), ("growth hormone", "controls growth of the body"),
        ("adrenaline", "prepares the body for emergencies"), ("testosterone", "male changes at puberty"), ("oestrogen", "female changes at puberty"),
        ("auxin", "makes plant cells grow longer"), ("gibberellins", "help the stem to grow"), ("cytokinins", "promote cell division"),
        ("abscisic acid", "inhibits growth and wilts leaves")]
GLAND = [("insulin", "pancreas"), ("thyroxin", "thyroid"), ("growth hormone", "pituitary"), ("adrenaline", "adrenal gland"),
         ("testosterone", "testes"), ("oestrogen", "ovaries"), ("releasing hormones", "hypothalamus"), ("melatonin", "pineal gland")]
BRAIN = [("cerebrum", "thinking, memory and voluntary actions"), ("cerebellum", "balance and posture"), ("medulla", "blood pressure, salivation and vomiting"),
         ("pons", "regulates breathing"), ("hypothalamus", "hunger, thirst and body temperature"), ("spinal cord", "reflex actions")]
TROP = {"phototropism": ["shoot bending towards light", "sunflower turning to the Sun"], "geotropism": ["roots growing downward", "shoot growing upward against gravity"],
        "hydrotropism": ["roots growing towards water"], "chemotropism": ["pollen tube growing towards the ovule"],
        "thigmonasty (touch)": ["leaves of the touch-me-not plant folding", "tendrils coiling round a support"]}

# ------------------------------------------------------------------ reproduction
REPRO = {"binary fission": ["Amoeba", "Leishmania", "Paramecium"], "multiple fission": ["Plasmodium"], "budding": ["Hydra", "yeast"],
         "fragmentation": ["Spirogyra"], "regeneration": ["Planaria"], "spore formation": ["Rhizopus (bread mould)"],
         "vegetative propagation": ["sugarcane cuttings", "Bryophyllum leaf buds", "potato tubers", "rose layering"]}
FLOWER = [("stamen", "male part that makes pollen"), ("anther", "contains the pollen grains"), ("pistil (carpel)", "female part of the flower"),
          ("stigma", "receives the pollen"), ("style", "the tube through which the pollen tube grows"), ("ovary", "contains the ovules and becomes the fruit"),
          ("ovule", "becomes the seed"), ("zygote", "grows into the embryo"), ("plumule", "becomes the shoot"), ("radicle", "becomes the root")]
HUMAN = [("testes", "make sperms and testosterone"), ("scrotum", "keeps the testes cooler than the body"), ("vas deferens", "carries sperms from the testes"),
         ("prostate and seminal vesicles", "add fluid to the sperms"), ("ovaries", "make eggs and oestrogen"), ("oviduct (fallopian tube)", "the site of fertilisation"),
         ("uterus", "where the embryo grows"), ("placenta", "passes food and oxygen from mother to embryo")]

# ------------------------------------------------------------------ heredity


def cross_q(R, lv):
    trait = R.choice([("tall", "short", "T", "t", "height"), ("round", "wrinkled", "R", "r", "seed shape"), ("yellow", "green", "Y", "y", "seed colour"),
                      ("violet", "white", "V", "v", "flower colour")])
    dom, rec, A, a = trait[:4]
    tot = R.choice([400, 800, 1200, 1600, 2000, 240, 360, 1000])
    k = R.random()
    if k < 0.4:
        ask = R.choice(["dom", "rec", "het", "homdom"])
        val = {"dom": tot * 3 // 4, "rec": tot // 4, "het": tot // 2, "homdom": tot // 4}[ask]
        txt = {"dom": "%s plants" % dom, "rec": "%s plants" % rec, "het": "plants with genotype %s%s" % (A, a), "homdom": "plants with genotype %s%s" % (A, A)}[ask]
        ws = sorted({tot * 3 // 4, tot // 4, tot // 2, tot, tot // 3} - {val})[:3]
        return item("A pure %s pea plant (%s%s) is crossed with a pure %s plant (%s%s). The F₁ plants are self-pollinated and %d F₂ plants are obtained. About how many are %s?"
                    % (dom, A, A, rec, a, a, tot, txt), str(val), [str(w) for w in ws],
                    "F₂ genotypes are %s%s : %s%s : %s%s = 1 : 2 : 1 and phenotypes %s : %s = 3 : 1. So %s ≈ %d." % (A, A, A, a, a, a, dom, rec, txt, val))
    if k < 0.7:
        cross = R.choice([("%s%s × %s%s" % (A, a, a, a), "1 %s : 1 %s" % (dom, rec)), ("%s%s × %s%s" % (A, A, a, a), "all %s" % dom),
                          ("%s%s × %s%s" % (A, a, A, a), "3 %s : 1 %s" % (dom, rec)), ("%s%s × %s%s" % (A, A, A, a), "all %s" % dom),
                          ("%s%s × %s%s" % (a, a, a, a), "all %s" % rec)])
        opts = ["3 %s : 1 %s" % (dom, rec), "1 %s : 1 %s" % (dom, rec), "all %s" % dom, "all %s" % rec, "1 %s : 3 %s" % (dom, rec)]
        ws = [o for o in opts if o != cross[1]]
        R.shuffle(ws)
        return item("In pea plants %s (%s) is dominant over %s (%s). What is the ratio of phenotypes in the offspring of %s?" % (dom, A, rec, a, cross[0]),
                    cross[1], ws[:3], "Work out the gametes and combine them: %s gives %s." % (cross[0], cross[1]))
    tot = R.choice([160, 320, 480, 640, 800, 1600])
    cls = R.choice([(9, "round yellow"), (3, "round green"), (3, "wrinkled yellow"), (1, "wrinkled green")])
    val = tot * cls[0] // 16
    ws = sorted({tot * 9 // 16, tot * 3 // 16, tot // 16, tot // 4, tot * 3 // 4} - {val})[:3]
    return item("A plant with round yellow seeds (RRYY) is crossed with one with wrinkled green seeds (rryy). In the F₂ generation of %d plants, about how many have %s seeds?" % (tot, cls[1]),
                str(val), [str(w) for w in ws], "The dihybrid F₂ ratio is 9 : 3 : 3 : 1, so %s = %d/16 × %d = %d." % (cls[1], cls[0], tot, val))


def sex_q(R, lv):
    k = R.random()
    if k < 0.5:
        return item("What is the chance that a child of a couple will be a boy?", "50%", ["25%", "75%", "100%"],
                    "The mother gives an X; the father gives X or Y with equal chance, so a boy (XY) has a 50% chance.")
    n = R.choice([2, 3])
    if n == 2:
        return item("A couple has a son. What is the chance that their next child is a daughter?", "50%", ["25%", "0%", "100%"],
                    "Each child is a separate event; the chance of XX is always 1/2.")
    return item("Which parent decides the sex of the child in human beings?", "the father, by giving an X or a Y chromosome",
                ["the mother, by giving an X or a Y chromosome", "both parents equally, by giving a Y chromosome", "the temperature at which the egg develops"],
                "The mother always gives X; the father’s sperm carries X or Y.")


GENES = [("genes", "units of inheritance on chromosomes"), ("allele", "an alternative form of a gene"), ("genotype", "the genetic make-up, e.g. Tt"),
         ("phenotype", "the visible trait, e.g. tall"), ("homozygous", "both alleles the same, e.g. TT"), ("heterozygous", "two different alleles, e.g. Tt"),
         ("dominant trait", "shows up even when only one allele is present"), ("recessive trait", "shows up only when both alleles are the same"),
         ("XY", "male human sex chromosomes"), ("XX", "female human sex chromosomes")]

# ------------------------------------------------------------------ our environment


def energy_q(R, lv):
    e0 = R.choice([1000, 2000, 5000, 10000, 20000, 50000, 100000, 25000])
    lvl = R.randint(2, 4)
    names = ["producers", "primary consumers", "secondary consumers", "tertiary consumers"]
    val = e0 / (10 ** (lvl - 1))
    ws = [e0 / (10 ** lvl), e0 / (10 ** (lvl - 2)) if lvl > 2 else e0 / 2, e0 * 0.9 ** (lvl - 1)]
    return NQ("The producers in a food chain trap %s kJ of energy. Using the 10 per cent law, how much energy reaches the %s?" % ("{:,}".format(e0), names[lvl - 1]),
              val, ws, "Only about 10% passes to each next level: %s ÷ 10%s = %s kJ." % ("{:,}".format(e0), "" if lvl == 2 else " ÷ 10" * (lvl - 2), nm(val)), " kJ")


CHAIN = [("grass → grasshopper → frog → snake → eagle", "eagle"), ("phytoplankton → zooplankton → small fish → big fish", "big fish"),
         ("grass → deer → lion", "lion"), ("plants → insects → frog → snake", "snake"), ("grass → rabbit → fox", "fox"),
         ("algae → small fish → kingfisher", "kingfisher")]
ENV = {"biodegradable": ["vegetable peels", "paper", "cotton cloth", "leaves", "cow dung", "wood"],
       "non-biodegradable": ["plastic bags", "glass bottles", "DDT", "aluminium cans", "polythene", "styrofoam"]}
ROLE = [("green plants", "producers"), ("deer", "herbivores (primary consumers)"), ("tiger", "carnivores"), ("bacteria and fungi", "decomposers"),
        ("human beings", "omnivores"), ("CFCs", "deplete the ozone layer"), ("ozone (O₃)", "absorbs harmful UV rays"), ("UNEP agreement of 1987", "freeze CFC production at 1986 levels")]

# ------------------------------------------------------------------ light


def mirror_q(R, lv):
    kind = R.choice(["concave", "concave", "convex", "lens+", "lens+", "lens-", "power", "mag"])
    if kind in ("concave", "convex"):
        f = R.choice([10, 12, 15, 20, 24, 30])
        u = R.choice([15, 20, 25, 30, 36, 40, 45, 60])
        F_ = -f if kind == "concave" else f
        U = -u
        if U == F_:
            return None
        v = 1 / (1 / F_ - 1 / U)
        if abs(v - round(v, 1)) > 1e-9 or abs(v) > 500:
            return None
        m = -v / U
        ws = [-v, 1 / (1 / F_ + 1 / U), v * 2]
        a = nm(v, 1) + " cm"
        wl = [nm(w, 1) + " cm" for w in ws if nm(w, 1) + " cm" != a]
        if len(set(wl)) < 3:
            return None
        return item("An object is placed %d cm in front of a %s mirror of focal length %d cm. Find the image distance v (New Cartesian sign convention)." % (u, kind, f),
                    a, list(dict.fromkeys(wl))[:3], "1/v + 1/u = 1/f with u = −%d cm and f = %s cm gives v = %s cm (m = %s)." % (u, nm(F_), nm(v, 1), nm(m, 2)))
    if kind in ("lens+", "lens-"):
        f = R.choice([10, 12, 15, 20, 24, 30])
        u = R.choice([15, 20, 25, 30, 36, 40, 60])
        F_ = f if kind == "lens+" else -f
        U = -u
        if 1 / F_ + 1 / U == 0:
            return None
        v = 1 / (1 / F_ + 1 / U)
        if abs(v - round(v, 1)) > 1e-9 or abs(v) > 500:
            return None
        ws = [-v, 1 / (1 / F_ - 1 / U), v / 2]
        a = nm(v, 1) + " cm"
        wl = [nm(w, 1) + " cm" for w in ws if nm(w, 1) + " cm" != a]
        if len(set(wl)) < 3:
            return None
        return item("An object is placed %d cm from a %s lens of focal length %d cm. Find the image distance v (New Cartesian sign convention)." % (u, "convex" if F_ > 0 else "concave", f),
                    a, list(dict.fromkeys(wl))[:3], "1/v − 1/u = 1/f with u = −%d cm and f = %s cm gives v = %s cm." % (u, nm(F_), nm(v, 1)))
    if kind == "power":
        f = R.choice([10, 20, 25, 40, 50, 80, 100, 200, -10, -20, -25, -40, -50, -100])
        p = 100 / f
        return NQ("Find the power of a lens of focal length %s cm." % nm(f), p, [1 / f, f / 100, -p] if p > 0 else [-p, -1 / f, -f / 100],
                  "P = 1/f (in metres) = 100/%s = %s D. A convex lens has positive power, a concave lens negative power." % (nm(f), nm(p)), " D") if p > 0 else \
            item("Find the power of a lens of focal length %s cm." % nm(f), nm(p) + " D", [nm(-p) + " D", nm(1 / f, 3) + " D", nm(-f / 100) + " D"],
                 "P = 1/f (in metres) = 100/(%s) = %s D; a concave lens has negative power." % (nm(f), nm(p)))
    h = R.choice([2, 3, 4, 5, 6])
    m = R.choice([-2, -3, F(-1, 2), 2, 3])
    hi = h * m
    return item("An object %d cm tall gives an image with magnification %s. What is the height of the image, and is it real or virtual?" % (h, nm(m)),
                "%s cm, %s" % (nm(hi), "real and inverted" if m < 0 else "virtual and erect"),
                ["%s cm, %s" % (nm(hi), "virtual and erect" if m < 0 else "real and inverted"), "%s cm, %s" % (nm(-hi), "real and inverted" if m < 0 else "virtual and erect"),
                 "%s cm, %s" % (nm(h / abs(m)), "real and inverted" if m < 0 else "virtual and erect")],
                "h′ = m × h = %s cm; a negative m means real and inverted, a positive m means virtual and erect." % nm(hi))


def refr_q(R, lv):
    med = R.choice([("water", 1.33, 2.25), ("glass", 1.5, 2.0), ("diamond", 2.42, 1.24), ("kerosene", 1.44, 2.08), ("crown glass", 1.52, 1.97)])
    k = R.random()
    if k < 0.5:
        v = 3 / med[1]
        return NQ("The refractive index of %s is %s. Find the speed of light in %s (speed in vacuum = 3 × 10⁸ m/s)." % (med[0], nm(med[1]), med[0]), v,
                  [3 * med[1], v / 2 + 0.5, 3 - med[1] + 1], "v = c/n = 3 × 10⁸ ÷ %s = %s × 10⁸ m/s." % (nm(med[1]), nm(v)), " × 10⁸ m/s")
    n_ = 3 / med[2]
    return NQ("Light travels at %s × 10⁸ m/s in %s. Find its refractive index." % (nm(med[2]), med[0]), n_, [med[2] / 3, 3 * med[2], n_ + 1],
              "n = c/v = 3 ÷ %s = %s." % (nm(med[2]), nm(n_)))


MIRROR_IMG = [("object beyond C (concave mirror)", "real, inverted, diminished, between F and C"), ("object at C (concave mirror)", "real, inverted, same size, at C"),
              ("object between C and F (concave mirror)", "real, inverted, enlarged, beyond C"), ("object at F (concave mirror)", "image at infinity"),
              ("object between F and P (concave mirror)", "virtual, erect, enlarged, behind the mirror"), ("any object (convex mirror)", "virtual, erect, diminished, behind the mirror")]
USES = [("concave mirror", "shaving mirror and torch reflector"), ("convex mirror", "rear-view mirror of vehicles"), ("plane mirror", "image of the same size and laterally inverted"),
        ("convex lens", "magnifying glass"), ("concave lens", "correcting myopia")]

# ------------------------------------------------------------------ human eye


def eye_q(R, lv):
    if R.random() < 0.5:
        fp = R.choice([0.5, 1, 1.25, 2, 2.5, 4, 5, 0.8, 1.6])
        p = -1 / fp
        return item("A person with myopia cannot see beyond %s m. What lens is needed to correct it?" % nm(fp),
                    "concave, power %s D" % nm(p), ["convex, power %s D" % nm(-p), "concave, power %s D" % nm(-p * fp * fp if fp != 1 else 2 * p), "convex, power %s D" % nm(fp)],
                    "The lens must make distant objects appear at the far point: f = −%s m, so P = 1/f = %s D (concave)." % (nm(fp), nm(p)))
    np_ = R.choice([0.5, 1, 0.75, 1.25, 1.5, 2])
    p = 1 / 0.25 - 1 / np_
    return item("The near point of a hypermetropic eye is %s m. What lens is needed so that the person can read at 25 cm?" % nm(np_),
                "convex, power %s D" % nm(p), ["concave, power %s D" % nm(-p), "convex, power %s D" % nm(1 / np_), "convex, power %s D" % nm(p + 4)],
                "Using 1/v − 1/u = 1/f with u = −0.25 m and v = −%s m: P = 4 − %s = %s D (convex)." % (nm(np_), nm(1 / np_), nm(p)))


EYE = [("cornea", "most of the bending of light"), ("iris", "controls the size of the pupil"), ("pupil", "lets light into the eye"),
       ("ciliary muscles", "change the focal length of the eye lens"), ("retina", "the light-sensitive screen"), ("optic nerve", "carries signals to the brain"),
       ("rods", "respond to the intensity of light"), ("cones", "respond to colour")]
PHEN = [("blue colour of the clear sky", "scattering of light by fine particles"), ("twinkling of stars", "atmospheric refraction"),
        ("advanced sunrise and delayed sunset", "atmospheric refraction"), ("rainbow", "dispersion, refraction and internal reflection in droplets"),
        ("red colour of the Sun at sunrise", "scattering: blue light is removed over the long path"), ("splitting of white light by a prism", "dispersion"),
        ("Tyndall effect in a forest canopy", "scattering of light by colloidal particles"), ("danger signals in red", "red is scattered the least")]
DEFECT = [("myopia", "concave lens"), ("hypermetropia", "convex lens"), ("presbyopia", "bifocal lens"), ("cataract", "surgery to replace the lens")]

# ------------------------------------------------------------------ magnetic effects


def fuse_q(R, lv):
    P = R.choice([100, 200, 500, 750, 1000, 1100, 1500, 2000, 2200, 3000])
    V = 220
    I = P / V
    if R.random() < 0.5:
        return NQ("An electric appliance is rated %d W, 220 V. What current does it draw?" % P, I, [P * V / 1000, V / P, I * 2],
                  "I = P/V = %d ÷ 220 = %s A." % (P, nm(I)), " A")
    fuses = [1, 2, 3, 5, 10, 15]
    best = next((f for f in fuses if f >= I * 1.0), None)
    if best is None:
        return None
    ws = [f for f in fuses if f != best][:5]
    R.shuffle(ws)
    bad_low = [f for f in fuses if f < I]
    pick = (bad_low[-1:] + [f for f in ws if f not in bad_low])[:3]
    if len(pick) < 3:
        return None
    return item("A %d W, 220 V heater is used in a circuit. Which is the most suitable fuse rating?" % P, "%d A" % best, ["%d A" % f for f in pick],
                "Current = P/V = %s A. The fuse should be just above this current: %d A." % (nm(I), best))


MAG = [("Fleming’s left-hand rule", "direction of the force on a current-carrying conductor"), ("right-hand thumb rule", "direction of the field around a straight wire"),
       ("Fleming’s right-hand rule", "direction of the induced current"), ("electric motor", "changes electrical energy into mechanical energy"),
       ("electric generator", "changes mechanical energy into electrical energy"), ("solenoid", "field like a bar magnet"), ("earth wire", "safety: leaks current to the ground"),
       ("fuse", "melts when the current is too large"), ("split ring (commutator)", "reverses the current in a motor coil every half turn"),
       ("galvanometer", "detects a small current")]
WIRE = [("live wire", "red insulation"), ("neutral wire", "black insulation"), ("earth wire", "green insulation")]


DATA = {
    "chemical-reactions-and-equations": {
        "AR": [("A chemical equation must be balanced.", "A chemical equation need not be balanced.", "Mass is neither created nor destroyed in a chemical reaction.", "Atoms are destroyed in a chemical reaction."),
               ("Decomposition of calcium carbonate on heating is endothermic.", "Decomposition of calcium carbonate is exothermic.", "Heat must be supplied to break it into CaO and CO₂.", "Heat is given out when it breaks into CaO and CO₂."),
               ("Iron nails become brownish when placed in copper sulphate solution.", "Iron nails turn white in copper sulphate solution.", "Iron is more reactive than copper and displaces it.", "Copper is more reactive than iron and displaces it."),
               ("Silver chloride is kept in dark bottles.", "Silver chloride is kept in clear glass bottles.", "Silver chloride decomposes in sunlight.", "Silver chloride decomposes only on heating to 1000 °C."),
               ("Respiration is an exothermic reaction.", "Respiration is an endothermic reaction.", "Glucose combines with oxygen and energy is released.", "Glucose absorbs energy to combine with oxygen."),
               ("Food containing fats and oils is flushed with nitrogen in packets.", "Chips packets are filled with oxygen.", "Nitrogen prevents the oxidation of fats and oils (rancidity).", "Oxygen stops the fats in food from going rancid."),
               ("CuO + H₂ → Cu + H₂O is a redox reaction.", "CuO + H₂ → Cu + H₂O is a decomposition reaction.", "CuO loses oxygen (reduced) and H₂ gains oxygen (oxidised).", "Both CuO and H₂ gain oxygen."),
               ("Quicklime reacts vigorously with water.", "Quicklime does not react with water.", "CaO + H₂O → Ca(OH)₂ releases a lot of heat.", "CaO + H₂O → Ca(OH)₂ absorbs a lot of heat."),
               ("A yellow precipitate forms when lead nitrate and potassium iodide solutions are mixed.", "A blue precipitate forms when lead nitrate and potassium iodide are mixed.", "Insoluble lead iodide is formed by double displacement.", "Insoluble potassium nitrate is formed."),
               ("Magnesium ribbon is cleaned before burning.", "Magnesium ribbon is oiled before burning.", "A layer of magnesium oxide on the surface prevents burning.", "Clean magnesium does not burn in air."),
               ("Electrolysis of water gives hydrogen and oxygen in the volume ratio 2 : 1.", "Electrolysis of water gives hydrogen and oxygen in the ratio 1 : 2.", "Each water molecule H₂O has two hydrogen atoms for one oxygen atom.", "Each water molecule has two oxygen atoms for one hydrogen atom.")],
        "TF": [("Corrosion of iron is called rusting.", "Corrosion of silver is called rusting."),
               ("A precipitate is an insoluble solid formed in a reaction.", "A precipitate is a gas formed in a reaction."),
               ("Oxidation is the gain of oxygen or the loss of hydrogen.", "Oxidation is the loss of oxygen or the gain of hydrogen."),
               ("Silver articles turn black due to silver sulphide.", "Silver articles turn black due to silver oxide."),
               ("Copper develops a green coat of basic copper carbonate.", "Copper develops a red coat of copper sulphate."),
               ("Hydrogen gas burns with a pop sound.", "Hydrogen gas puts out a burning splint with a pop."),
               ("Lime water turns milky with carbon dioxide.", "Lime water turns milky with oxygen.")],
        "ROWS": [REACT_TYPE, COLOUR],
        "OWN": [(3.0, balance_q)], "SHARE": 0.5,
    },
    "acids-bases-and-salts": {
        "AR": [("A solution of pH 2 is more acidic than one of pH 5.", "A solution of pH 5 is more acidic than one of pH 2.", "A lower pH means a higher concentration of H⁺ ions.", "A lower pH means fewer H⁺ ions."),
               ("Acids conduct electricity in aqueous solution.", "Acids do not conduct electricity in water.", "Acids give H⁺ (H₃O⁺) ions in water.", "Acids give OH⁻ ions in water."),
               ("Dry HCl gas does not change the colour of dry litmus paper.", "Dry HCl gas turns dry blue litmus red.", "H⁺ ions are produced only in the presence of water.", "Litmus reacts only with gases."),
               ("Water should not be added to concentrated acid.", "Water should always be added to concentrated acid.", "Mixing is highly exothermic and the acid can splash.", "Mixing absorbs a lot of heat and freezes."),
               ("Baking soda is used in antacids.", "Baking soda is used as an acid in antacids.", "Sodium hydrogen carbonate is a mild base that neutralises excess acid.", "Sodium hydrogen carbonate is a strong acid."),
               ("Plaster of Paris is stored in moisture-proof containers.", "Plaster of Paris is stored in water.", "It sets into hard gypsum when it absorbs water.", "It dissolves completely in water."),
               ("Tooth decay starts when the pH in the mouth falls below 5.5.", "Tooth decay starts when the pH in the mouth rises above 8.", "Acids made by bacteria dissolve tooth enamel.", "Bases dissolve tooth enamel."),
               ("A bee sting can be treated with baking soda.", "A bee sting is treated with vinegar.", "The sting injects methanoic acid, which a mild base neutralises.", "The sting injects a base that an acid neutralises."),
               ("Metals react with dilute acids to give hydrogen gas.", "Metals react with dilute acids to give oxygen gas.", "The metal displaces hydrogen from the acid.", "The metal displaces oxygen from the acid."),
               ("An aqueous solution of sodium carbonate is basic.", "An aqueous solution of sodium carbonate is acidic.", "It is a salt of a strong base and a weak acid.", "It is a salt of a strong acid and a weak base.")],
        "TF": [("Bases that dissolve in water are called alkalis.", "All bases dissolve in water."),
               ("The reaction of an acid with a base is neutralisation.", "The reaction of an acid with a base is decomposition."),
               ("Bleaching powder is made from chlorine and dry slaked lime.", "Bleaching powder is made from chlorine and quicklime in water."),
               ("Washing soda is used to remove the permanent hardness of water.", "Washing soda is used as an antacid."),
               ("Copper sulphate crystals turn white on heating.", "Copper sulphate crystals turn red on heating."),
               ("Strong acids give more H⁺ ions than weak acids at the same concentration.", "Weak acids give more H⁺ ions than strong acids.")],
        "ROWS": [PH, INDIC, SALT, COMMON],
        "OWN": [(1.5, neutral_q)], "SHARE": 0.55,
    },
    "metals-and-non-metals": {
        "AR": [("Sodium is stored under kerosene.", "Sodium is stored under water.", "It reacts vigorously with oxygen and water.", "It does not react with air."),
               ("Aluminium oxide is an amphoteric oxide.", "Aluminium oxide is a basic oxide only.", "It reacts with both acids and bases to form salts and water.", "It reacts only with acids."),
               ("Ionic compounds have high melting points.", "Ionic compounds have low melting points.", "A lot of energy is needed to break the strong forces between the ions.", "There are weak forces between the molecules."),
               ("Ionic compounds conduct electricity in the molten state.", "Ionic compounds conduct electricity in the solid state.", "In the molten state the ions are free to move.", "In the solid state the ions are free to move."),
               ("Copper does not give hydrogen with dilute hydrochloric acid.", "Copper gives hydrogen with dilute hydrochloric acid.", "Copper is below hydrogen in the reactivity series.", "Copper is above hydrogen in the reactivity series."),
               ("Highly reactive metals are extracted by electrolysis.", "Highly reactive metals are extracted by heating with carbon.", "Carbon cannot reduce their oxides because they hold oxygen strongly.", "Their oxides decompose on gentle heating."),
               ("Galvanised iron does not rust easily.", "Galvanised iron rusts faster than ordinary iron.", "It is coated with a layer of zinc.", "It is coated with a layer of copper."),
               ("Alloys are used to make articles stronger.", "Pure metals are always stronger than alloys.", "Mixing metals changes their properties, e.g. steel is harder than iron.", "Alloys are pure elements."),
               ("Metals are good conductors of electricity.", "Metals are poor conductors of electricity.", "Metals have free electrons that can move.", "Metals have no electrons in their atoms."),
               ("Gold and platinum are found free in nature.", "Gold is always found as gold oxide.", "They are very unreactive metals.", "They are the most reactive metals.")],
        "TF": [("An alloy of mercury is called an amalgam.", "An alloy of copper and zinc is called an amalgam."),
               ("Brass is an alloy of copper and zinc.", "Brass is an alloy of copper and tin."),
               ("Bronze is an alloy of copper and tin.", "Bronze is an alloy of iron and carbon."),
               ("Solder is an alloy of lead and tin.", "Solder is an alloy of iron and nickel."),
               ("Metals are malleable and ductile.", "Non-metals are malleable and ductile."),
               ("Metal oxides are generally basic.", "Metal oxides are generally acidic.")],
        "ROWS": [EXTRACT, ORE, PROP],
        "OWN": [(2.5, displace_q)], "SHARE": 0.55,
    },
    "carbon-and-its-compounds": {
        "AR": [("Carbon forms covalent bonds.", "Carbon forms ionic bonds.", "It cannot easily gain or lose four electrons, so it shares electrons.", "It easily loses four electrons."),
               ("Carbon forms a very large number of compounds.", "Carbon forms only a few compounds.", "It shows catenation and tetravalency.", "It has a valency of one."),
               ("Diamond is very hard.", "Diamond is soft and slippery.", "Each carbon atom is bonded to four others in a rigid 3-D structure.", "Each carbon atom is bonded to three others in layers."),
               ("Graphite conducts electricity.", "Graphite is an electrical insulator.", "Each carbon atom uses three electrons in bonds, leaving free electrons.", "All its electrons are used in bonding."),
               ("Saturated hydrocarbons burn with a clean blue flame.", "Saturated hydrocarbons burn with a sooty yellow flame.", "They burn completely in a good supply of air.", "They have many double bonds."),
               ("Soaps do not form lather well in hard water.", "Soaps form lather well in hard water.", "Soap reacts with calcium and magnesium salts to form scum.", "Hard water has no dissolved salts."),
               ("Ethanoic acid turns blue litmus red.", "Ethanoic acid turns red litmus blue.", "It is a carboxylic acid that gives H⁺ ions.", "It is a base."),
               ("Addition of hydrogen converts vegetable oils into fats.", "Addition of hydrogen converts fats into oils.", "Hydrogenation adds hydrogen across C=C double bonds.", "Hydrogenation removes hydrogen."),
               ("Alkenes decolourise bromine water.", "Alkanes decolourise bromine water quickly.", "Bromine adds across the C=C double bond.", "Alkenes have only single bonds."),
               ("Ethanol and ethanoic acid react to form a sweet-smelling ester.", "Ethanol and ethanoic acid react to form soap.", "This esterification needs an acid catalyst.", "This reaction needs an alkali."),
               ("Methane, ethane and propane belong to the same homologous series.", "Methane and ethene belong to the same homologous series.", "They have the same general formula CₙH₂ₙ₊₂.", "They have different general formulas.")],
        "TF": [("A soap molecule has a hydrophilic head and a hydrophobic tail.", "A soap molecule has two hydrophobic ends."),
               ("Micelles trap oily dirt in the centre.", "Micelles trap oily dirt on the outside."),
               ("Methane has four single covalent bonds.", "Methane has two double bonds."),
               ("Ethyne has a triple bond between the carbon atoms.", "Ethyne has a double bond between the carbon atoms."),
               ("Isomers have the same molecular formula but different structures.", "Isomers have different molecular formulas."),
               ("Alkaline KMnO₄ oxidises ethanol to ethanoic acid.", "Alkaline KMnO₄ reduces ethanol to ethane.")],
        "ROWS": [FG, CARB_USE],
        "OWN": [(3.0, carbon_q), (0.6, homolog_q)], "SHARE": 0.5,
    },
    "life-processes": {
        "AR": [("The small intestine has finger-like villi.", "The small intestine has a smooth inner wall.", "Villi increase the surface area for absorption.", "Villi make the walls thicker."),
               ("Arteries have thick, elastic walls.", "Veins have the thickest walls.", "Arteries carry blood away from the heart under high pressure.", "Arteries carry blood at very low pressure."),
               ("The left ventricle has a thicker wall than the right ventricle.", "The right ventricle has the thicker wall.", "The left ventricle pumps blood to the whole body.", "The left ventricle pumps blood only to the lungs."),
               ("Mammals and birds have a four-chambered heart.", "Fish have a four-chambered heart.", "It keeps oxygenated and deoxygenated blood separate.", "It mixes oxygenated and deoxygenated blood."),
               ("Aquatic animals breathe faster than land animals.", "Aquatic animals breathe more slowly than land animals.", "Water holds much less dissolved oxygen than air.", "Water has more oxygen than air."),
               ("Muscle cramps happen after heavy exercise.", "Muscle cramps happen after a long rest.", "Lactic acid builds up when muscles respire without enough oxygen.", "Ethanol builds up in the muscles."),
               ("Bile is important for digesting fats.", "Bile digests proteins.", "Bile emulsifies fats into small droplets.", "Bile contains the enzyme pepsin."),
               ("Stomata close at night in most plants.", "Stomata stay wide open all night.", "There is no photosynthesis in the dark, so less CO₂ is needed.", "Plants need most CO₂ at night."),
               ("Transpiration helps water move up in tall trees.", "Transpiration stops water from moving up.", "Loss of water from leaves creates a suction pull.", "Roots push water down."),
               ("Haemoglobin is important for respiration.", "Haemoglobin carries food.", "It carries oxygen from the lungs to the tissues.", "It digests proteins in the blood.")],
        "TF": [("Photosynthesis needs chlorophyll, sunlight, CO₂ and water.", "Photosynthesis needs oxygen and darkness."),
               ("Yeast respires anaerobically to give ethanol and CO₂.", "Yeast respires anaerobically to give lactic acid only."),
               ("Aerobic respiration takes place in the mitochondria.", "Aerobic respiration takes place in the chloroplasts."),
               ("Urine is stored in the urinary bladder.", "Urine is stored in the ureters."),
               ("Blood pressure is measured with a sphygmomanometer.", "Blood pressure is measured with a stethoscope only."),
               ("Pulmonary veins carry oxygenated blood.", "Pulmonary veins carry deoxygenated blood.")],
        "ROWS": [LIFE], "GROUPS": [NUTRI], "SHARE": 0.75,
    },
    "control-and-coordination": {
        "AR": [("Reflex actions are quick.", "Reflex actions are slow.", "They are controlled by the spinal cord without waiting for the brain.", "They are controlled only by the cerebrum."),
               ("Iodised salt is advised in our diet.", "Iodised salt causes goitre.", "Iodine is needed to make thyroxin.", "Iodine is needed to make insulin."),
               ("A person with diabetes may need insulin injections.", "A person with diabetes needs adrenaline injections.", "Insulin lowers the blood sugar level.", "Insulin raises the blood sugar level."),
               ("Plant shoots bend towards light.", "Plant shoots bend away from light.", "Auxin collects on the shaded side and makes those cells grow longer.", "Auxin collects on the lit side and stops growth."),
               ("The brain is protected by the skull.", "The brain has no protection.", "The skull is a bony box and the brain floats in a fluid.", "The skull is made of cartilage only."),
               ("Hormones act slowly but for a long time.", "Hormones act in a fraction of a second.", "They travel in the blood to their target organs.", "They travel along nerves."),
               ("The touch-me-not plant folds its leaves when touched.", "The touch-me-not plant leaves grow towards touch.", "Its cells change shape by changing the amount of water in them.", "Its cells grow longer very quickly."),
               ("Adrenaline makes the heart beat faster.", "Adrenaline slows the heart.", "It prepares the body to deal with an emergency.", "It helps the body sleep.")],
        "TF": [("A synapse is the gap between two neurons.", "A synapse is the cell body of a neuron."),
               ("Dendrites receive information.", "Dendrites carry information away from the cell body."),
               ("The cerebellum keeps the balance of the body.", "The cerebellum controls hunger."),
               ("Growth hormone deficiency in childhood causes dwarfism.", "Too much growth hormone causes dwarfism."),
               ("The pituitary is called the master gland.", "The thyroid is called the master gland.")],
        "ROWS": [HORM, GLAND, BRAIN], "GROUPS": [TROP], "SHARE": 0.75,
    },
    "how-do-organisms-reproduce": {
        "AR": [("Variation is useful for the survival of a species.", "Variation harms the survival of a species.", "Some variants may survive when the environment changes.", "All individuals die when the environment changes."),
               ("Sexual reproduction gives more variation than asexual reproduction.", "Asexual reproduction gives more variation.", "It combines DNA from two parents.", "It copies one parent exactly."),
               ("Gametes have half the number of chromosomes.", "Gametes have double the number of chromosomes.", "Fertilisation restores the normal number in the zygote.", "Fertilisation halves the chromosome number."),
               ("Vegetative propagation is used for bananas and oranges.", "Bananas are grown only from seeds.", "These plants have lost the ability to make viable seeds.", "These plants make too many seeds."),
               ("Planaria can regrow a whole body from a piece.", "Planaria cannot regenerate.", "It has specialised cells that can form all tissues.", "It has no cells that can divide."),
               ("Using condoms helps prevent sexually transmitted diseases.", "Condoms increase the spread of STDs.", "They stop contact between body fluids.", "They kill the sperms with chemicals."),
               ("The testes lie outside the abdominal cavity.", "The testes lie inside the abdomen.", "Sperm formation needs a lower temperature than body temperature.", "Sperm formation needs a higher temperature."),
               ("The ovary develops into a fruit after fertilisation.", "The stigma develops into a fruit.", "The ovules in it become seeds.", "The petals turn into the seeds.")],
        "TF": [("Pollination is the transfer of pollen to the stigma.", "Pollination is the fusion of the gametes."),
               ("Self-pollination is pollen reaching the stigma of the same flower.", "Self-pollination needs two different plants."),
               ("A bisexual flower has both stamens and pistil.", "A bisexual flower has only stamens."),
               ("The placenta supplies the embryo with food and oxygen.", "The placenta makes the eggs."),
               ("Copper-T prevents implantation of the embryo.", "Copper-T prevents ovulation."),
               ("Menstruation happens when the egg is not fertilised.", "Menstruation happens after fertilisation.")],
        "ROWS": [FLOWER, HUMAN], "GROUPS": [REPRO], "SHARE": 0.75,
    },
    "heredity": {
        "AR": [("A cross between TT and tt pea plants gives only tall plants.", "A cross between TT and tt gives tall and short plants 1 : 1.", "Tall is dominant over short.", "Short is dominant over tall."),
               ("Short plants reappear in the F₂ generation.", "Short plants never reappear in F₂.", "The recessive allele is not lost in F₁; it is only hidden.", "The recessive allele is destroyed in F₁."),
               ("The sex of a human child is decided by the father.", "The sex of a human child is decided by the mother.", "Sperms carry either an X or a Y chromosome.", "Eggs carry either an X or a Y chromosome."),
               ("Traits are passed on to the next generation by genes.", "Traits are passed on through the blood.", "Genes are sections of DNA on chromosomes.", "Genes are made of protein in the blood."),
               ("Mendel chose pea plants for his experiments.", "Mendel chose mango trees for his experiments.", "Peas have clear contrasting traits and a short life cycle.", "Peas cannot self-pollinate."),
               ("In a dihybrid cross the F₂ ratio is 9 : 3 : 3 : 1.", "In a dihybrid cross the F₂ ratio is 3 : 1.", "The two traits are inherited independently.", "The two traits are always inherited together.")],
        "TF": [("Genotype Tt shows the tall phenotype.", "Genotype Tt shows the short phenotype."),
               ("A monohybrid F₂ phenotypic ratio is 3 : 1.", "A monohybrid F₂ phenotypic ratio is 1 : 2 : 1."),
               ("A monohybrid F₂ genotypic ratio is 1 : 2 : 1.", "A monohybrid F₂ genotypic ratio is 9 : 3 : 3 : 1."),
               ("Human beings have 23 pairs of chromosomes.", "Human beings have 23 chromosomes in each body cell."),
               ("Women have two X chromosomes.", "Men have two X chromosomes.")],
        "ROWS": [GENES],
        "OWN": [(3.0, cross_q), (0.4, sex_q)], "SHARE": 0.45,
    },
    "our-environment": {
        "AR": [("Food chains usually have only three or four steps.", "Food chains usually have ten or more steps.", "Only about 10% of the energy passes to the next level.", "All the energy passes to the next level."),
               ("Decomposers are important in an ecosystem.", "Decomposers harm every ecosystem.", "They break down dead matter and return nutrients to the soil.", "They make food by photosynthesis."),
               ("DDT is found in the highest amount in top predators.", "DDT is highest in producers.", "Biological magnification: it builds up at each trophic level.", "It breaks down at each trophic level."),
               ("The ozone layer protects life on Earth.", "The ozone layer harms life on Earth.", "It absorbs harmful ultraviolet radiation from the Sun.", "It absorbs all visible light."),
               ("CFCs are harmful to the environment.", "CFCs protect the ozone layer.", "They break down ozone molecules.", "They form new ozone molecules."),
               ("Plastic bags should not be thrown in drains.", "Plastic bags dissolve in drains.", "They are non-biodegradable and block the drains.", "They are eaten by decomposers in a day."),
               ("Green plants are called producers.", "Green plants are called consumers.", "They make food from simple substances using sunlight.", "They eat other organisms."),
               ("Using a cloth bag is better than a plastic bag.", "Plastic bags are better for the soil.", "Cloth is biodegradable and reusable.", "Cloth is non-biodegradable.")],
        "TF": [("An ecosystem has biotic and abiotic components.", "An ecosystem has only living components."),
               ("A food web is a network of food chains.", "A food web is a single straight food chain."),
               ("Herbivores are primary consumers.", "Herbivores are producers."),
               ("Energy flow in an ecosystem is one-way.", "Energy flows in a cycle back to the Sun.")],
        "ROWS": [ROLE, CHAIN], "GROUPS": [ENV],
        "OWN": [(1.5, energy_q)], "SHARE": 0.75,
    },
    "light-reflection-and-refraction": {
        "AR": [("A convex mirror is used as a rear-view mirror.", "A concave mirror is used as a rear-view mirror.", "It always gives an erect, diminished image and a wide field of view.", "It always gives an enlarged, inverted image."),
               ("A concave mirror is used as a shaving mirror.", "A convex mirror is used as a shaving mirror.", "It gives an enlarged, erect image when the face is between P and F.", "It gives a diminished image."),
               ("A pencil in water appears bent.", "A pencil in water appears straight.", "Light bends when it passes from water to air.", "Light travels in a curve inside water."),
               ("The power of a concave lens is negative.", "The power of a concave lens is positive.", "Its focal length is negative by the sign convention.", "Its focal length is positive by the sign convention."),
               ("Light slows down when it enters glass from air.", "Light speeds up when it enters glass from air.", "Glass is optically denser than air.", "Glass is optically rarer than air."),
               ("A ray through the centre of curvature of a mirror retraces its path.", "A ray through C is reflected parallel to the axis.", "It falls along the normal to the mirror.", "It falls along the principal axis only."),
               ("A convex lens can form a real image.", "A convex lens can never form a real image.", "It converges parallel rays to a point.", "It spreads light rays apart."),
               ("The radius of curvature is twice the focal length for spherical mirrors.", "The focal length is twice the radius of curvature.", "R = 2f for mirrors of small aperture.", "f = 2R for mirrors.")],
        "TF": [("The angle of incidence equals the angle of reflection.", "The angle of incidence is always twice the angle of reflection."),
               ("A plane mirror forms a virtual, erect image.", "A plane mirror forms a real, inverted image."),
               ("1 dioptre is the power of a lens of focal length 1 m.", "1 dioptre is the power of a lens of focal length 1 cm."),
               ("Refractive index has no unit.", "Refractive index is measured in m/s."),
               ("Magnification of a real image is negative.", "Magnification of a real image is positive.")],
        "ROWS": [MIRROR_IMG, USES],
        "OWN": [(2.5, mirror_q), (1.0, refr_q)], "SHARE": 0.35,
    },
    "the-human-eye-and-the-colourful-world": {
        "AR": [("The sky appears blue on a clear day.", "The sky appears red on a clear day.", "Fine particles in the air scatter blue light more than red.", "Air scatters red light the most."),
               ("Stars twinkle but planets do not.", "Planets twinkle but stars do not.", "Stars are point sources; planets are extended sources.", "Planets give their own light."),
               ("The Sun is visible about two minutes before actual sunrise.", "The Sun is visible two minutes after actual sunrise.", "Atmospheric refraction bends its light towards us.", "Light travels faster in the atmosphere."),
               ("A prism splits white light into seven colours.", "A prism turns white light into one colour.", "Different colours bend by different amounts.", "All colours bend by the same amount."),
               ("Danger signals are red.", "Danger signals are blue.", "Red light is scattered the least and is seen from far away.", "Red light is scattered the most."),
               ("A myopic eye is corrected with a concave lens.", "A myopic eye is corrected with a convex lens.", "The image forms in front of the retina.", "The image forms behind the retina."),
               ("A hypermetropic eye is corrected with a convex lens.", "A hypermetropic eye is corrected with a concave lens.", "The image of a near object forms behind the retina.", "The image forms in front of the retina."),
               ("The eye can see objects at different distances.", "The eye can see only objects at 25 cm.", "Ciliary muscles change the focal length of the eye lens (accommodation).", "The retina moves forward and backward.")],
        "TF": [("The least distance of distinct vision is about 25 cm.", "The least distance of distinct vision is about 2.5 m."),
               ("The far point of a normal eye is at infinity.", "The far point of a normal eye is 25 cm."),
               ("The rainbow forms opposite to the Sun.", "The rainbow forms in the direction of the Sun."),
               ("Violet bends the most in a prism.", "Red bends the most in a prism.")],
        "ROWS": [EYE, PHEN, DEFECT],
        "OWN": [(1.8, eye_q)], "SHARE": 0.75,
    },
    "electricity": {
        "AR": [("Alloys are used in heating elements.", "Pure copper is used in heating elements.", "Alloys have high resistivity and do not oxidise easily when hot.", "Alloys have very low resistivity."),
               ("Appliances in houses are connected in parallel.", "Appliances in houses are connected in series.", "Each gets the full voltage and can be switched separately.", "The same current passes through all of them."),
               ("A thick wire has less resistance than a thin wire of the same material and length.", "A thick wire has more resistance than a thin one.", "Resistance is inversely proportional to the area of cross-section.", "Resistance is proportional to the area of cross-section."),
               ("Tungsten is used for filaments of bulbs.", "Copper is used for filaments of bulbs.", "It has a very high melting point.", "It has a very low melting point."),
               ("The voltmeter is connected in parallel.", "The voltmeter is connected in series.", "It measures the potential difference across two points.", "It measures the current through a component."),
               ("The ammeter has very low resistance.", "The ammeter has very high resistance.", "It is connected in series and must not change the current.", "It is connected in parallel."),
               ("Doubling the length of a wire doubles its resistance.", "Doubling the length of a wire halves its resistance.", "Resistance is directly proportional to length.", "Resistance is inversely proportional to length."),
               ("Copper and aluminium are used for transmission wires.", "Nichrome is used for transmission wires.", "They have low resistivity.", "They have high resistivity.")],
        "TF": [("1 kWh = 3.6 × 10⁶ J.", "1 kWh = 1000 J."),
               ("The SI unit of resistance is the ohm.", "The SI unit of resistance is the volt."),
               ("Current flows from the positive to the negative terminal outside the cell.", "Electrons flow from the positive to the negative terminal outside the cell."),
               ("Heat produced H = I²Rt.", "Heat produced H = IR²t."),
               ("In series the total resistance is the sum of the resistances.", "In parallel the total resistance is the sum of the resistances.")],
        "SHARE": 0.2,
    },
    "magnetic-effects-of-electric-current": {
        "AR": [("Magnetic field lines never cross each other.", "Magnetic field lines can cross each other.", "Two lines crossing would mean two directions of the field at one point.", "Field lines are always closed circles."),
               ("The field inside a long solenoid is uniform.", "The field inside a solenoid is zero.", "The field lines inside are parallel straight lines.", "The field lines inside are circles."),
               ("A fuse protects a circuit.", "A fuse increases the current.", "It melts and breaks the circuit when the current is too large.", "It stores extra charge."),
               ("Metal appliances are earthed.", "Metal appliances should never be earthed.", "Any leaked current flows to the ground, so the user does not get a shock.", "Earthing increases the voltage."),
               ("Field lines are closer near the poles of a magnet.", "Field lines are farther apart near the poles.", "The field is strongest near the poles.", "The field is weakest near the poles."),
               ("A current-carrying wire in a magnetic field feels a force.", "A current-carrying wire in a magnetic field feels no force.", "The field of the current interacts with the magnet’s field.", "The current destroys the magnetic field."),
               ("A short circuit can cause a fire.", "A short circuit reduces the current.", "The resistance falls and a very large current flows.", "The resistance becomes very large."),
               ("The compass needle is deflected near a current-carrying wire.", "A compass needle is not affected by current.", "A current produces a magnetic field around the wire.", "A current produces an electric field only.")],
        "TF": [("Field lines go from the north pole to the south pole outside a magnet.", "Field lines go from the south pole to the north pole outside a magnet."),
               ("The strength of the field around a wire decreases with distance.", "The strength of the field around a wire increases with distance."),
               ("The domestic supply in India is 220 V AC at 50 Hz.", "The domestic supply in India is 110 V DC."),
               ("An electromagnet is a temporary magnet.", "An electromagnet is a permanent magnet.")],
        "ROWS": [MAG, WIRE],
        "OWN": [(1.5, fuse_q)], "SHARE": 0.3,
    },
}


# ------------------------------------------------------------------ hand-written MCQs and case-based questions
def case(p, q):
    return "<span class='pas'>%s</span>%s" % (p, q)


P_DIG = "A student ate a slice of bread and chewed it for a long time. It began to taste sweet. Later, in the stomach, proteins were digested in an acidic medium, and in the small intestine fats were broken into tiny droplets before they were digested."
P_HEART = "In the human heart, blood from the body enters the right atrium and passes to the right ventricle, which pumps it to the lungs. Oxygenated blood returns to the left atrium and is pumped by the left ventricle to the whole body."
P_KID = "Each kidney has about a million nephrons. In each nephron, blood is filtered in the glomerulus inside Bowman’s capsule. Useful substances such as glucose and some water are taken back as the filtrate flows along the tubule."
P_REFLEX = "Rahul touched a hot pan and pulled his hand back at once, even before he felt the pain. The message from the skin travelled to the spinal cord and straight back to the muscles of the arm."
P_PLANT = "A potted plant was kept near a window. After a few days its shoot bent towards the light. When the pot was laid on its side, the root curved downwards and the shoot curved upwards."
P_REPRO = "In a flower, pollen grains from the anther reach the stigma. A pollen tube grows down the style to the ovule, where a male germ cell fuses with the female germ cell. After this the ovary grows into a fruit."
P_MENDEL = "Mendel crossed pure tall pea plants with pure short pea plants. All the F₁ plants were tall. When the F₁ plants were self-pollinated, both tall and short plants appeared in the F₂ generation."
P_FOOD = "In a grassland, grass is eaten by grasshoppers, grasshoppers by frogs, frogs by snakes and snakes by hawks. A pesticide sprayed on the grass was later found in the hawks in a much higher concentration than in the grass."
P_EYE = "Meera can read her book clearly but cannot read the words on the board at the back of the classroom. Her doctor says the image of distant objects is formed in front of her retina."
P_SKY = "On a clear afternoon the sky looks blue, but at sunrise and sunset the Sun looks reddish. Astronauts flying high above the atmosphere see a dark sky."

BANK = {
    "life-processes": [
        (case(P_DIG, "Why did the bread begin to taste sweet?"), "salivary amylase turned starch into sugar", ["pepsin turned protein into sugar", "bile turned fat into sugar", "the bread absorbed sugar from saliva"], "Salivary amylase in saliva breaks starch into simple sugar."),
        (case(P_DIG, "Which substance makes the stomach acidic?"), "hydrochloric acid", ["sodium bicarbonate", "bile juice", "salivary amylase"], "The gastric glands release hydrochloric acid, which activates pepsin."),
        (case(P_DIG, "What breaks fats into tiny droplets?"), "bile salts from the liver", ["pepsin from the stomach", "amylase from saliva", "hydrochloric acid"], "Bile salts emulsify fats, so lipase can act on them."),
        (case(P_DIG, "Where is most of the digested food absorbed?"), "the small intestine", ["the large intestine", "the stomach", "the oesophagus"], "The villi of the small intestine absorb digested food."),
        (case(P_HEART, "Which chamber pumps blood to the lungs?"), "the right ventricle", ["the left ventricle", "the right atrium", "the left atrium"], "The right ventricle sends deoxygenated blood to the lungs."),
        (case(P_HEART, "Which chamber has the thickest wall?"), "the left ventricle", ["the right ventricle", "the right atrium", "the left atrium"], "It pumps blood to the whole body, so it needs the most muscle."),
        (case(P_HEART, "Which blood vessel brings oxygenated blood to the heart?"), "the pulmonary vein", ["the pulmonary artery", "the vena cava", "the aorta"], "Pulmonary veins bring oxygen-rich blood from the lungs."),
        (case(P_HEART, "This type of circulation is called:"), "double circulation", ["single circulation", "open circulation", "lymphatic circulation"], "Blood passes through the heart twice in one complete round."),
        (case(P_KID, "Where is blood filtered in a nephron?"), "in the glomerulus", ["in the collecting duct", "in the ureter", "in the urinary bladder"], "Filtration happens in the glomerulus inside Bowman’s capsule."),
        (case(P_KID, "Which substance is normally reabsorbed completely?"), "glucose", ["urea", "uric acid", "excess salts"], "Glucose is useful and is taken back into the blood."),
        (case(P_KID, "If the kidneys fail, a patient is treated with:"), "haemodialysis (an artificial kidney)", ["a heart–lung machine", "insulin injections", "a blood transfusion only"], "Dialysis removes nitrogenous wastes from the blood."),
        ("Which of these is the correct path of air into the lungs?", "nostrils → pharynx → trachea → bronchi → alveoli", ["nostrils → trachea → pharynx → alveoli → bronchi", "mouth → oesophagus → trachea → bronchi", "nostrils → bronchi → trachea → alveoli"], "Air goes through the nostrils, pharynx, trachea, bronchi and bronchioles to the alveoli."),
        ("What is the end product of anaerobic respiration in yeast?", "ethanol, carbon dioxide and energy", ["lactic acid and energy", "carbon dioxide, water and energy", "glucose and oxygen"], "Yeast ferments glucose to ethanol and CO₂."),
        ("What is formed in our muscles during a lack of oxygen?", "lactic acid", ["ethanol", "carbon dioxide only", "pyruvate only"], "Without enough oxygen, pyruvate becomes lactic acid."),
        ("Which of these is an event of photosynthesis?", "splitting of water into hydrogen and oxygen", ["breaking of glucose into pyruvate", "release of CO₂ from the leaves", "making of urea from ammonia"], "Light energy splits water; hydrogen is used to reduce CO₂."),
        ("In which form is food stored in plants?", "starch", ["glycogen", "protein only", "glucose only"], "Plants store carbohydrate as starch."),
        ("Which tissue carries food in plants?", "phloem", ["xylem", "epidermis", "cortex"], "Phloem translocates food from the leaves."),
        ("What is the role of the epiglottis?", "it stops food from entering the windpipe", ["it filters air in the nose", "it digests food", "it moves air into the lungs"], "It covers the trachea when we swallow."),
        ("Which organ makes bile?", "the liver", ["the gall bladder", "the pancreas", "the stomach"], "The liver makes bile; the gall bladder stores it."),
        ("Where is the pancreatic juice poured?", "into the small intestine (duodenum)", ["into the stomach", "into the large intestine", "into the mouth"], "It reaches the duodenum with trypsin and lipase."),
        ("Which component of blood fights infection?", "white blood cells", ["red blood cells", "platelets", "plasma proteins only"], "White blood cells destroy germs."),
        ("What is the main nitrogenous waste in human urine?", "urea", ["ammonia gas", "glucose", "carbon dioxide"], "The liver turns ammonia into urea, which the kidneys remove."),
    ],
    "control-and-coordination": [
        (case(P_REFLEX, "What is this kind of action called?"), "a reflex action", ["a voluntary action", "a hormonal response", "a tropic movement"], "A quick, automatic response is a reflex action."),
        (case(P_REFLEX, "Which part decides the response?"), "the spinal cord", ["the cerebrum", "the cerebellum", "the medulla"], "Reflex arcs pass through the spinal cord."),
        (case(P_REFLEX, "Which neuron carries the message from the skin?"), "the sensory neuron", ["the motor neuron", "the relay neuron of the brain", "the optic nerve"], "Sensory neurons carry messages from receptors."),
        (case(P_REFLEX, "Which organ responds by pulling the hand back?"), "the muscles of the arm (effector)", ["the receptors in the skin", "the brain", "the spinal cord"], "Effectors are the muscles that act."),
        (case(P_PLANT, "Which hormone makes the shoot bend towards light?"), "auxin", ["abscisic acid", "insulin", "thyroxin"], "Auxin moves to the shaded side and makes those cells grow longer."),
        (case(P_PLANT, "The root curving downward is an example of:"), "positive geotropism", ["negative geotropism", "positive phototropism", "hydrotropism only"], "Roots grow towards gravity."),
        (case(P_PLANT, "The shoot curving upward is an example of:"), "negative geotropism", ["positive geotropism", "chemotropism", "thigmotropism"], "Shoots grow away from gravity."),
        ("Which part of the brain controls involuntary actions such as blood pressure?", "the medulla", ["the cerebrum", "the cerebellum", "the hypothalamus"], "The medulla in the hindbrain controls them."),
        ("Which part of a neuron carries the impulse away from the cell body?", "the axon", ["the dendrite", "the synapse", "the nucleus"], "The axon carries the impulse to the next neuron."),
        ("What crosses the synapse to pass on a nerve impulse?", "chemicals released by the nerve ending", ["electrons", "blood cells", "hormones from the pituitary"], "The electrical impulse makes the ending release chemicals."),
        ("Which gland is both endocrine and exocrine?", "the pancreas", ["the thyroid", "the pituitary", "the adrenal gland"], "It makes insulin and also digestive juice."),
        ("Which hormone regulates the blood sugar level?", "insulin", ["thyroxin", "adrenaline", "growth hormone"], "Insulin lowers blood sugar."),
        ("Which plant hormone helps fruit ripening? (from the given list)", "None of these: it is ethylene", ["auxin", "cytokinin", "gibberellin"], "Ethylene ripens fruits; the others promote growth."),
        ("Which is a feedback mechanism?", "a rise in blood sugar makes the pancreas release more insulin", ["a rise in blood sugar stops all insulin", "hormones are made all the time in the same amount", "nerves release insulin into blood"], "The level of the substance controls the amount of hormone."),
        ("Which of these protects the spinal cord?", "the vertebral column", ["the skull", "the rib cage", "the pelvic girdle"], "The backbone encloses the spinal cord."),
        ("Which of these is a voluntary action?", "writing a letter", ["sneezing", "the heartbeat", "the knee jerk"], "Voluntary actions are controlled by the cerebrum."),
        ("Which of these is an involuntary action?", "salivation when you see food", ["walking", "talking", "picking up a pen"], "It happens without our will."),
        ("What does the thyroid need iodine for?", "to make thyroxin", ["to make insulin", "to make adrenaline", "to make growth hormone"], "Thyroxin contains iodine; lack of it can cause goitre."),
    ],
    "how-do-organisms-reproduce": [
        (case(P_REPRO, "The transfer of pollen from the anther to the stigma is called:"), "pollination", ["fertilisation", "germination", "regeneration"], "Pollination is the transfer of pollen."),
        (case(P_REPRO, "Where does fertilisation take place?"), "in the ovule inside the ovary", ["on the stigma", "in the anther", "in the petals"], "The male germ cell reaches the female germ cell in the ovule."),
        (case(P_REPRO, "What does the ovule become?"), "the seed", ["the fruit", "the flower", "the leaf"], "After fertilisation the ovule becomes the seed."),
        (case(P_REPRO, "What is formed when the two germ cells fuse?"), "a zygote", ["a spore", "a bud", "a gamete"], "Fusion of gametes forms a zygote."),
        ("Which of these reproduces by budding?", "Hydra", ["Amoeba", "Planaria", "Spirogyra"], "A bud grows out of Hydra and separates."),
        ("Which of these breaks into pieces that each grow into a new individual?", "Spirogyra", ["Plasmodium", "Leishmania", "yeast"], "This is fragmentation."),
        ("Which organism divides into many daughter cells at once?", "Plasmodium", ["Amoeba", "Hydra", "Planaria"], "This is multiple fission."),
        ("What is the advantage of vegetative propagation?", "plants grow faster and are exact copies of the parent", ["more variation in the offspring", "seeds are made in large numbers", "no parent plant is needed"], "It needs no seeds and keeps good traits."),
        ("Which part of the human female reproductive system releases the egg?", "the ovary", ["the uterus", "the oviduct", "the vagina"], "An ovary releases one egg each month."),
        ("Where does the embryo get implanted?", "in the wall of the uterus", ["in the oviduct", "in the ovary", "in the cervix"], "The embryo attaches to the uterine wall."),
        ("Which method blocks the meeting of sperm and egg?", "condoms", ["oral pills", "Copper-T", "surgery that removes the uterus"], "Condoms are a barrier method."),
        ("Which method changes the hormonal balance so that eggs are not released?", "oral contraceptive pills", ["condoms", "Copper-T", "vasectomy"], "Pills change hormone levels."),
        ("Which of these is a sexually transmitted disease?", "syphilis", ["malaria", "tuberculosis", "typhoid"], "Syphilis and gonorrhoea are bacterial STDs; AIDS is viral."),
        ("At puberty, which of these happens in boys?", "the voice cracks and facial hair grows", ["breasts develop and menstruation starts", "the height stops increasing", "the testes stop making sperms"], "Testosterone causes these changes."),
        ("Why does DNA copying need to be accurate?", "the body design depends on the DNA blueprint", ["DNA gives energy to the cell", "DNA is a food store", "DNA makes the cell wall"], "Errors in DNA copying give variations."),
        ("Which part of the seed becomes the future shoot?", "the plumule", ["the radicle", "the cotyledon", "the seed coat"], "The plumule becomes the shoot; the radicle the root."),
    ],
    "heredity": [
        (case(P_MENDEL, "Which trait is dominant?"), "tallness", ["shortness", "neither trait", "both traits equally"], "All F₁ plants were tall."),
        (case(P_MENDEL, "What is the genotype of the F₁ plants?"), "Tt", ["TT", "tt", "TT and tt"], "Each F₁ plant gets T from one parent and t from the other."),
        (case(P_MENDEL, "In what ratio did tall and short plants appear in F₂?"), "3 : 1", ["1 : 1", "1 : 2 : 1", "9 : 3 : 3 : 1"], "The F₂ phenotypic ratio of a monohybrid cross is 3 : 1."),
        (case(P_MENDEL, "What fraction of the F₂ tall plants are pure (TT)?"), "one-third", ["one-fourth", "one-half", "all of them"], "Tall F₂ plants are TT : Tt = 1 : 2."),
        ("Which of these is a recessive trait in Mendel’s peas?", "wrinkled seeds", ["round seeds", "tall plants", "yellow seeds"], "Round, tall and yellow are dominant."),
        ("How many types of gametes does an RrYy plant make?", "four", ["two", "one", "eight"], "RY, Ry, rY and ry."),
        ("What is the chance of a recessive phenotype from Tt × tt?", "1/2", ["1/4", "3/4", "0"], "Half the offspring are tt."),
        ("Which pair of chromosomes is different in males?", "XY", ["XX", "YY", "none"], "Males have one X and one Y."),
        ("In some reptiles, what decides the sex of the young?", "the temperature at which eggs are kept", ["the father’s Y chromosome", "the mother’s X chromosome", "the amount of food eaten"], "Sex determination in some reptiles depends on temperature."),
        ("Why do offspring of sexual reproduction show variation?", "they get half their genes from each parent", ["they are exact copies of one parent", "they have no genes", "their genes come only from the mother"], "Mixing of genes from two parents gives variation."),
        ("Which plant gives a 1 : 1 ratio of tall and short when crossed with a short plant?", "Tt", ["TT", "tt", "TT or Tt"], "Tt × tt gives Tt : tt = 1 : 1."),
        ("A cross between two tall plants gives some short plants. What are the parents?", "both Tt", ["both TT", "TT and tt", "TT and Tt"], "Short (tt) needs a t from each parent."),
    ],
    "our-environment": [
        (case(P_FOOD, "How many trophic levels are there in this food chain?"), "five", ["four", "three", "six"], "grass, grasshopper, frog, snake and hawk."),
        (case(P_FOOD, "Which organism is the producer?"), "grass", ["grasshopper", "frog", "hawk"], "Green plants make food and are producers."),
        (case(P_FOOD, "Why was the pesticide most concentrated in the hawks?"), "biological magnification along the food chain", ["hawks eat grass directly", "the pesticide breaks down in grass", "hawks make the pesticide in their bodies"], "Non-biodegradable chemicals build up at each level."),
        (case(P_FOOD, "Which organism is a secondary consumer?"), "the frog", ["the grasshopper", "the grass", "the hawk"], "The frog eats a herbivore."),
        (case(P_FOOD, "If the grass trapped 10,000 J, about how much reaches the frog?"), "100 J", ["1,000 J", "10 J", "1 J"], "10,000 → 1,000 (grasshopper) → 100 (frog)."),
        ("Which of these is an artificial ecosystem?", "a crop field", ["a forest", "a pond", "a lake"], "Crop fields, gardens and aquariums are made by humans."),
        ("Which gas forms the ozone layer?", "O₃", ["O₂", "CO₂", "N₂"], "Ozone has three oxygen atoms."),
        ("Ozone in the upper atmosphere is formed when:", "UV light splits O₂ and the free atoms join O₂", ["CO₂ reacts with water", "nitrogen reacts with oxygen", "CFCs react with water"], "O₂ → O + O; O + O₂ → O₃."),
        ("Which practice reduces the waste we make?", "reusing glass jars", ["burning plastic", "using disposable cups", "throwing waste in drains"], "Reduce, reuse and recycle cut waste."),
        ("Who breaks down the dead remains of plants and animals?", "bacteria and fungi", ["herbivores", "carnivores", "green plants"], "Decomposers break down complex organic matter."),
        ("Which of these is a biotic component?", "earthworms in the soil", ["sunlight", "temperature", "minerals in the soil"], "Living things are biotic components."),
        ("Why are kulhads (clay cups) not a perfect solution?", "making them uses fertile topsoil", ["they are non-biodegradable", "they are made of plastic", "they cannot be thrown away"], "Large-scale making of kulhads removes fertile topsoil."),
    ],
    "the-human-eye-and-the-colourful-world": [
        (case(P_EYE, "Which defect does Meera have?"), "myopia (short-sightedness)", ["hypermetropia (long-sightedness)", "presbyopia", "cataract"], "She cannot see far objects clearly."),
        (case(P_EYE, "Which lens will correct her vision?"), "a concave lens of suitable power", ["a convex lens of suitable power", "a bifocal lens", "a cylindrical lens"], "A concave lens diverges the rays so the image moves back to the retina."),
        (case(P_EYE, "One cause of this defect is:"), "an elongated eyeball", ["a very short eyeball", "a weak optic nerve", "too few rods in the retina"], "An elongated eyeball or too much curvature of the lens."),
        (case(P_SKY, "Why does the sky look blue?"), "fine particles scatter blue light more than red", ["blue light is absorbed by the air", "the oceans reflect blue light", "the Sun gives out only blue light"], "Shorter wavelengths are scattered more."),
        (case(P_SKY, "Why does the Sun look red at sunrise?"), "its light passes through more air and blue is scattered away", ["the Sun is cooler in the morning", "red light is scattered the most", "the air absorbs red light"], "Over a long path most blue light is scattered out."),
        (case(P_SKY, "Why do astronauts see a dark sky?"), "there is almost no air to scatter sunlight", ["the Sun does not shine in space", "their visors block blue light", "space absorbs red light"], "No scattering means no bright sky."),
        ("Which colour of white light deviates the most in a prism?", "violet", ["red", "yellow", "green"], "Violet has the shortest wavelength and bends the most."),
        ("What is the range of vision of a normal eye?", "from 25 cm to infinity", ["from 0 to 25 cm", "from 25 cm to 1 m", "from 1 m to infinity"], "Near point 25 cm, far point infinity."),
        ("What controls the amount of light entering the eye?", "the iris", ["the retina", "the cornea", "the optic nerve"], "The iris changes the size of the pupil."),
        ("Why do we have two eyes instead of one?", "for a wider field of view and depth perception", ["to see in the dark", "to see colours", "to make the image bigger"], "Two eyes give a three-dimensional view."),
        ("What kind of image is formed on the retina?", "real and inverted", ["virtual and erect", "real and erect", "virtual and inverted"], "The eye lens is convex and forms a real, inverted image."),
        ("Which of these shows the Tyndall effect?", "sunlight through gaps in a forest canopy", ["light from a laser in vacuum", "a rainbow in a fountain only", "light through clean water"], "Colloidal particles scatter the beam."),
    ],
}

for _k, _rows in BANK.items():
    DATA[_k]["BANK"] = _rows
    DATA[_k].setdefault("W", {})["bank"] = 2.0

MORE_TF = {
    "life-processes": [
        ("Amoeba takes in food by forming pseudopodia.", "Amoeba takes in food through a mouth and teeth."), ("Saliva moistens food and starts the digestion of starch.", "Saliva starts the digestion of proteins."),
        ("Peristalsis pushes food along the alimentary canal.", "Food moves down the alimentary canal only by gravity."), ("The large intestine absorbs extra water.", "The large intestine digests most of the proteins."),
        ("Fishes take in oxygen dissolved in water through gills.", "Fishes take in oxygen from the air through lungs."), ("The diaphragm flattens when we breathe in.", "The diaphragm becomes dome-shaped when we breathe in."),
        ("Capillaries have walls one cell thick.", "Capillaries have thick muscular walls."), ("Root pressure helps water rise in plants at night.", "Plants move water up only by root pressure in the afternoon."),
        ("Plants get rid of some wastes as resins and gums.", "Plants have kidneys to remove wastes."), ("Human beings have two kidneys.", "Human beings have one kidney on each side of the heart."),
        ("Oxygen is carried mainly by haemoglobin.", "Oxygen is carried mainly by the plasma."), ("Platelets plug leaks in blood vessels.", "White blood cells plug leaks in blood vessels."),
    ],
    "control-and-coordination": [
        ("The brain and the spinal cord form the central nervous system.", "The brain and the nerves of the arms form the central nervous system."), ("Information travels along a neuron as an electrical impulse.", "Information travels along a neuron as a hormone."),
        ("The fore-brain is the main thinking part of the brain.", "The hind-brain is the main thinking part of the brain."), ("Tendrils coil around supports because of touch.", "Tendrils coil around supports because of gravity."),
        ("Pollen tubes grow towards ovules by chemotropism.", "Pollen tubes grow towards ovules by geotropism."), ("Adrenaline is secreted directly into the blood.", "Adrenaline is carried to the heart through nerves."),
        ("Gibberellins help in the growth of the stem.", "Gibberellins stop the growth of the stem."), ("Abscisic acid causes wilting of leaves.", "Abscisic acid makes leaves grow bigger."),
        ("Muscle cells contract because special proteins change their shape.", "Muscle cells contract because they lose all their water."), ("Plants have no nervous system.", "Plants have a brain and nerves like animals."),
    ],
    "how-do-organisms-reproduce": [
        ("Spores are covered by thick walls that protect them.", "Spores are covered by petals that protect them."), ("Leishmania divides in a definite plane.", "Leishmania divides into many cells at once."),
        ("The male germ cell is small and motile.", "The female germ cell is small and motile."), ("Unisexual flowers have either stamens or a pistil.", "Unisexual flowers have both stamens and a pistil."),
        ("Papaya and watermelon have unisexual flowers.", "Hibiscus and mustard have unisexual flowers."), ("Cross-pollination is the transfer of pollen to another flower.", "Cross-pollination is the transfer of pollen within the same flower."),
        ("The uterine lining breaks down if the egg is not fertilised.", "The uterine lining breaks down after fertilisation."), ("Sperms are made in the testes.", "Sperms are made in the prostate gland."),
        ("Fertilisation in humans takes place in the oviduct.", "Fertilisation in humans takes place in the ovary."), ("Tissue culture grows new plants from a few cells.", "Tissue culture needs seeds from the parent plant."),
        ("Female foeticide reduces the female-to-male sex ratio.", "Female foeticide raises the female-to-male sex ratio."), ("Vasectomy blocks the vas deferens.", "Vasectomy blocks the fallopian tubes."),
    ],
    "heredity": [
        ("Each gene in a body cell is present in two copies.", "Each gene in a body cell is present in one copy only."), ("Gametes carry one copy of each gene.", "Gametes carry two copies of each gene."),
        ("The trait that is expressed in F₁ is called dominant.", "The trait that is expressed in F₁ is called recessive."), ("Variations are passed on through reproduction.", "Variations can never be inherited."),
        ("Genes control traits by making proteins.", "Genes control traits by making carbohydrates."), ("A child with XX chromosomes is a girl.", "A child with XY chromosomes is a girl."),
    ],
    "our-environment": [
        ("A food chain always starts with a producer.", "A food chain always starts with a carnivore."), ("The first trophic level is formed by producers.", "The first trophic level is formed by herbivores."),
        ("Producers make food using light energy.", "Producers get energy by eating herbivores."), ("Pesticides can enter food chains.", "Pesticides never enter food chains."),
        ("Ozone near the ground is a poisonous gas.", "Ozone near the ground protects us from UV rays."), ("Garbage should be separated into biodegradable and non-biodegradable.", "All garbage should be burnt together in the open."),
        ("Recycling paper saves trees.", "Recycling paper uses more trees."), ("Fewer organisms are found at the higher trophic levels.", "More organisms are found at the higher trophic levels."),
    ],
    "the-human-eye-and-the-colourful-world": [
        ("Presbyopia is common in old age.", "Presbyopia is common in babies."), ("A cataract makes the lens of the eye cloudy.", "A cataract makes the retina transparent."),
        ("The pupil becomes smaller in bright light.", "The pupil becomes larger in bright light."), ("Rods help us see in dim light.", "Cones help us see in dim light."),
        ("A rainbow is always seen opposite the Sun.", "A rainbow is always seen towards the Sun."), ("White light is made of seven colours.", "White light is a single colour."),
        ("A second prism can recombine the colours into white light.", "A second prism always splits the colours again."), ("Hot air above a fire makes objects behind it appear to flicker.", "Cold air makes objects appear to flicker."),
    ],
}
for _k, _rows in MORE_TF.items():
    DATA[_k]["TF"] = DATA[_k]["TF"] + _rows
for _k in ("life-processes", "control-and-coordination", "how-do-organisms-reproduce", "the-human-eye-and-the-colourful-world", "our-environment"):
    DATA[_k]["TABLES"] = 0.36
    DATA[_k].setdefault("W", {})["st"] = 1.2
