# -*- coding: utf-8 -*-
"""Units of the Florida state assessment practice (tools/fl_fast.py).
subject `fast`: FAST Grades 3–8 Mathematics, Grades 3–10 ELA Reading and the Statewide Science Assessment (Grades 5 and 8);
subject `florida-eoc`: the B.E.S.T. and NGSSS end-of-course assessments Algebra 1, Geometry, Biology 1, Civics and U.S. History.
Most units are the STAAR (tx_staar_units) and Regents (ny_regents_units) units with Florida strands and US-only reading sources."""
import os, re
from ca_eqao_units import U
import tx_staar_units as T
import ny_regents_units as N

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
URL = "https://www.fldoe.org/accountability/assessments/k-12-student-assessment/"
BEST = "Florida's B.E.S.T. Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Florida Assessment of Student Thinking (FAST), Grade %d Mathematics, based on %s" % (_g, BEST))
for _g in range(3, 11):
    SECT["grade-%d-ela-reading" % _g] = ("Grade %d ELA Reading" % _g, URL,
                                         "Florida Assessment of Student Thinking (FAST), Grade %d ELA Reading, based on %s" % (_g, BEST))
SECT.update({
    "grade-5-science": ("Grade 5 Science", URL, "Florida Statewide Science Assessment, Grade 5, based on the Next Generation Sunshine State Standards"),
    "grade-8-science": ("Grade 8 Science", URL, "Florida Statewide Science Assessment, Grade 8, based on the Next Generation Sunshine State Standards"),
    "algebra-1": ("Algebra 1", URL, "Florida B.E.S.T. Algebra 1 end-of-course assessment, based on %s" % BEST),
    "geometry": ("Geometry", URL, "Florida B.E.S.T. Geometry end-of-course assessment, based on %s" % BEST),
    "biology-1": ("Biology 1", URL, "Florida Biology 1 end-of-course assessment, based on the Next Generation Sunshine State Standards"),
    "civics": ("Civics", URL, "Florida Civics end-of-course assessment, based on the Next Generation Sunshine State Standards for Social Studies"),
    "us-history": ("U.S. History", URL, "Florida U.S. History end-of-course assessment, based on the Next Generation Sunshine State Standards for Social Studies"),
})
ORDER = list(SECT)
EOC = ("algebra-1", "geometry", "biology-1", "civics", "us-history")


def label(sect):
    if sect in EOC:
        return "Florida %s EOC" % SECT[sect][0]
    if sect.endswith("science"):
        return "Florida %s" % SECT[sect][0]
    return "FAST " + SECT[sect][0]


def subject(sect):
    return "florida-eoc" if sect in EOC else "fast"


CODE = re.compile(r"\s*\((?:\d|AI-|AII-|G-|LS|ESS|Atomic|Math|Civic)[^()]*\)\s*$")


def _std(s):
    return CODE.sub("", s)


def _first_us(src):
    """the body of a unit comes from its first source: put the US units before the Texas ones"""
    us = [s for s in src if not any("us-tx/" in str(x) for x in s)]
    tx = [s for s in src if s not in us]
    return us + tx


def _fix(u, dom, **kw):
    u = dict(u)
    u["dom"] = dom
    u["std"] = _std(u["std"])
    u.update(kw)
    u["src"] = _first_us(u["src"])
    return u


FIN = re.compile(r"financial|sales-tax|interest-net|cost-of-credit|paying-for-college|payment-methods|saving-and-investing|coins-and-bills")


def _x(path, *s):
    import ca_eqao
    return ca_eqao.X(path, *s)


def USM(g, *s):
    return _x("us/math/grade-%d" % g, *s)


# ---------------- math ----------------
NSO, FR, AR, ME, GR, DP = ("Number Sense and Operations", "Fractions", "Algebraic Reasoning", "Measurement", "Geometric Reasoning",
                           "Data Analysis and Probability")
MDOM = {
    3: {"place-value-and-comparing-numbers": NSO, "fractions": FR, "addition-and-subtraction": NSO, "multiplication-and-division": NSO,
        "word-problems-and-input-output-tables": AR, "figures-area-and-perimeter": GR, "time-liquid-volume-and-weight": ME},
    4: {"whole-numbers-place-value-and-rounding": NSO, "decimals": NSO, "fractions": FR, "addition-subtraction-and-multi-step-problems": NSO,
        "multiplication": NSO, "division-word-problems-and-patterns": AR, "lines-angles-and-symmetry": GR, "measurement-area-and-perimeter": ME},
    5: {"decimals-and-number-properties": NSO, "whole-number-operations": NSO, "decimal-operations": NSO, "fraction-operations": FR,
        "expressions-equations-and-patterns": AR, "geometry-and-volume": GR, "coordinate-plane-and-measurement": ME},
    6: {"integers-and-rational-numbers": NSO, "operations-with-integers": NSO, "fractions-and-decimals": NSO, "ratios-rates-and-percents": AR,
        "expressions-and-relationships": AR, "equations-and-inequalities": AR, "geometry-and-measurement": GR},
    7: {"rational-numbers": NSO, "proportional-relationships": AR, "similarity-scale-and-conversions": GR, "circles-area-and-volume": GR,
        "equations-and-inequalities": AR, "probability": DP, "data-and-sampling": DP},
    8: {"real-numbers-and-scientific-notation": NSO, "proportional-and-linear-relationships": AR, "equations-and-systems": AR,
        "transformations-and-angles": GR, "pythagorean-theorem-and-distance": GR, "volume-and-surface-area": GR, "data-and-statistics": DP},
}
DATA = {
    3: ("Data Analysis", "Read the scale before you read the bar.", "Read frequency tables, line plots, pictographs and bar graphs and answer questions about the data.",
        "collect, represent and interpret numerical and categorical data in tables, line plots, pictographs and bar graphs"),
    4: ("Data Analysis", "A line plot shows each value with a mark.", "Read line plots, frequency tables and stem-and-leaf plots, and find the mode, median and range.",
        "collect, represent and interpret data and determine the mode, median and range"),
    5: ("Data Analysis", "The mean is the sum divided by the count.", "Read line plots and tables of fractions and decimals and find the mean, median, mode and range.",
        "collect, represent and interpret data, including fractional and decimal data, and determine the mean, median, mode and range"),
    6: ("Data Analysis", "An outlier pulls the mean, not the median.", "Use dot plots, histograms and box plots, and find mean, median, range and interquartile range.",
        "represent and summarize numerical data in dot plots, histograms and box plots and interpret measures of center and variation"),
}


def _math(g):
    out = []
    for u in T.units("grade-%d-math" % g):
        if "financial" in u["slug"] and g >= 7:
            if g == 7:
                u = dict(u, slug="percents", title="Percents", kb="A percent is a rate per 100.",
                         ks="Find a percent of a number, percent increase and decrease, markups, discounts and simple interest.",
                         std="solve mathematical and real-world problems involving percentages, including percent increase and decrease",
                         src=USM(7, "percent-problems") + _x("us-tx/math/grade-7", "percent-increase-and-decrease") + USM(6, "percents")
                         + _x("us-tx/math/grade-6", "percent-problems", "fractions-decimals-and-percents") + _x("au/maths/year-7", "percentages-and-discounts")
                         + _x("uk/maths/year-8", "percentage-change-and-interest") + _x("ca-on/math/grade-8", "percents") + _x("uk/maths/year-7", "percentages-of-amounts"))
                out.append(_fix(u, AR))
            continue
        src = [s for s in u["src"] if not FIN.search(" ".join(map(str, s)))]
        if "financial" in u["slug"]:
            t, kb, ks, std = DATA[g]
            u = dict(u, slug="data-analysis", title=t, kb=kb, ks=ks, std=std, src=src)
            out.append(_fix(u, DP))
            continue
        out.append(_fix(dict(u, src=src), MDOM[g][u["slug"]]))
    return out


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)


# ---------------- ELA reading ----------------
_US_ELA = {"english-1": "grades-9-10", "english-2": "grades-9-10", "english-3": "grades-11-12", "english-4": "grades-11-12"}


def _us_ela(src):
    """the Texas ELAR sources replaced by the US ELA unit and its new variants"""
    out, seen = [], set()
    for s in src:
        if s[0] != "content":
            continue
        g, slug = s[1].split("/")[-1], s[2]
        usg = _US_ELA.get(g, g)
        if (usg, slug) in seen or not os.path.exists(os.path.join(ROOT, "content/us/ela", usg, slug + ".json")):
            continue
        seen.add((usg, slug))
        out += [("content", "us/ela/" + usg, slug), ("gen", "ela_run.py %s %s" % (usg, slug), "us/ela/%s/%s" % (usg, slug))]
    return out


def _rdom(u):
    s = u["slug"]
    if "revis" in s or "edit" in s:
        return "Communication: Conventions"
    if "vocabulary" in s and "literary" not in s:
        return "Vocabulary"
    if "literary-and-informational" in s:
        return "Reading Across Genres"
    if "literary" in s:
        return "Reading Prose and Poetry"
    return "Reading Informational Text"


def _reading(sect):
    return [_fix(dict(u, src=_us_ela(u["src"])), _rdom(u)) for u in T.units(sect)]


for _g in range(3, 9):
    globals()["grade_%d_ela_reading" % _g] = (lambda g: lambda: _reading("grade-%d-reading" % g))(_g)


def grade_9_ela_reading():
    return _reading("english-i")


def grade_10_ela_reading():
    return _reading("english-ii")


# ---------------- science ----------------
SDOM = {"Matter and Energy": "Physical Science", "Force, Motion, and Energy": "Physical Science", "Earth and Space": "Earth and Space Science",
        "Organisms and Environments": "Life Science"}


def _sci(sect):
    return [_fix(u, SDOM[u["dom"]]) for u in T.units(sect)]


def grade_5_science():
    return _sci("grade-5-science")


def grade_8_science():
    return _sci("grade-8-science")


# ---------------- end-of-course ----------------
EF, LR, NL = "Expressions, Functions and Data Analysis", "Linear Relationships", "Non-Linear Relationships"
A1 = {"exponents-and-radicals": EF, "linear-equations-and-inequalities": LR, "functions-domain-and-range": EF, "linear-functions-and-graphs": LR,
      "systems-of-equations-and-inequalities": LR, "polynomials-and-factoring": EF, "quadratic-equations": NL, "quadratic-functions": NL,
      "exponential-functions-and-sequences": NL, "statistics-and-data": EF}


def algebra_1():
    return [_fix(u, A1[u["slug"]]) for u in N.algebra_i()]


LT, CS, MC = "Logic, Relationships and Theorems", "Congruence, Similarity and Constructions", "Measurement and Coordinate Geometry"
GE = {"geometric-definitions-and-proof": LT, "rigid-motions-and-transformations": CS, "parallel-lines-and-triangles": LT,
      "congruent-triangles-and-quadrilaterals": CS, "similarity-and-dilations": CS, "right-triangles-and-trigonometry": MC,
      "coordinate-geometry": MC, "circles": LT, "volume-and-modeling": MC}


def geometry():
    return [_fix(u, GE[u["slug"]]) for u in N.geometry()]


MCB, CHE, OPE = "Molecular and Cellular Biology", "Classification, Heredity and Evolution", "Organisms, Populations and Ecosystems"
BI = {"biomolecules-cells-and-viruses": MCB, "cell-transport-enzymes-and-homeostasis": MCB, "cell-cycle-and-cell-division": MCB,
      "dna-and-genetics": CHE, "evolution": CHE, "photosynthesis-respiration-and-plants": OPE, "ecological-relationships-and-populations": OPE,
      "ecosystems-energy-and-cycles": OPE}


def biology_1():
    out = [_fix(u, BI[u["slug"]]) for u in T.units("biology")]
    # classification is tested in Florida but not in STAAR Biology
    out.insert(5, U("classification-and-biodiversity", CHE, "Classification and Biodiversity", "Scientific names give the genus, then the species.",
                    "Classify organisms into domains and kingdoms, use binomial nomenclature, dichotomous keys and cladograms.",
                    "classify organisms with modern classification systems, binomial nomenclature, dichotomous keys and cladograms",
                    T.S(7, "classifying-living-things")
                    + T.S("biology", "prokaryotes-eukaryotes-and-viruses")
                    + N.C("au/science/year-7/classification-and-dichotomous-keys", "ca-on/science/grade-11/diversity-of-living-things",
                          "in/science/class-11/biological-classification", "za/science/grade-10/biodiversity-and-classification",
                          "ng/science/sss-1/biodiversity-and-classification", "uk/science/year-6/classification-keys",
                          "ca-bc/science/grade-11/classification-of-living-things", "uk/science/year-6/classifying-living-things")))
    return out


def C(*p):
    return N.C(*p)


def SS(path, *s):
    return T.SS(path, *s)


def OWNM(name, makers, n=500):
    """own questions from the AP Government, GED and citizenship test makers"""
    import uk_gcse_own, us_ap_gov, us_adult_own, us_civics
    allm = {}
    for m in (us_ap_gov.MAKERS, us_adult_own.MAKERS, us_civics.MAKERS):
        allm.update(m)
    uk_gcse_own.MAKERS[name] = [(w, allm[k]) for w, k in makers]
    return "%s:%d" % (name, n)


OPL, RRC, GPP, OFG = ("Origins and Purposes of Law and Government", "Roles, Rights and Responsibilities of Citizens",
                      "Government Policies and Political Processes", "Organization and Function of Government")


def civics():
    rows = [
        ("origins-and-purposes-of-government", OPL, "Origins and Purposes of Government", "Locke said people have natural rights.",
         "Explain Enlightenment ideas, the Magna Carta and English Bill of Rights, the Declaration of Independence and the Articles of Confederation.",
         "analyze the influences of Enlightenment ideas and founding documents on the American system of government",
         SS("us-government", "foundations-of-american-government") + SS("grade-5", "road-to-revolution", "the-constitution")
         + C("us/citizenship-test/civics/colonial-period-and-independence", "us/ap/us-government-and-politics/foundations-of-american-democracy",
             "us/ged/social-studies/foundations-of-american-democracy"),
         [(6, "gov_terms1"), (2, "gov_docs1"), (2, "gov_quotes"), (2, "ss_docs"), (3, "civ_found")]),
        ("the-constitution-and-federalism", OPL, "The Constitution and Federalism", "Federalism divides power between the nation and the states.",
         "Explain the Preamble, separation of powers, checks and balances, federalism and how the Constitution is amended.",
         "explain the principles of the Constitution, including separation of powers, checks and balances and federalism",
         SS("us-government", "principles-of-the-constitution", "federalism") + C("us/citizenship-test/civics/principles-of-american-democracy")
         + SS("grade-8", "the-early-republic"),
         [(4, "civ_principles"), (3, "gov_powers"), (3, "ss_powers"), (3, "gov_terms1")]),
        ("rights-and-responsibilities-of-citizens", RRC, "Rights and Responsibilities of Citizens", "The First Amendment protects free speech.",
         "Explain citizenship, the Bill of Rights and later amendments, civic duties and responsibilities and how rights are protected.",
         "evaluate the rights in the Bill of Rights and later amendments and the obligations and responsibilities of citizens",
         SS("us-government", "the-bill-of-rights-and-amendments", "civil-liberties-and-civil-rights", "citizenship-and-civic-participation")
         + C("us/citizenship-test/civics/rights-and-responsibilities", "us/ap/us-government-and-politics/civil-liberties-and-civil-rights",
             "us/ged/social-studies/rights-and-civic-participation"),
         [(4, "ss_amend"), (3, "gov_terms3"), (2, "gov_scen3"), (3, "civ_rights")]),
        ("landmark-supreme-court-cases", RRC, "Landmark Supreme Court Cases", "Marbury v. Madison set up judicial review.",
         "Know the facts and rulings of Marbury, Plessy, Brown, Gideon, Miranda, Tinker, In re Gault, Hazelwood, U.S. v. Nixon and Bush v. Gore.",
         "evaluate the significance and outcomes of landmark Supreme Court cases",
         SS("us-government", "the-courts-and-the-judicial-branch") + C("us/ap/us-government-and-politics/interactions-among-branches-of-government"),
         [(6, "ss_cases"), (3, "gov_scen3"), (3, "gov_scen2"), (1, "gov_terms2")]),
        ("the-three-branches-of-government", OFG, "The Three Branches of Government", "Congress makes laws; the president enforces them.",
         "Explain the powers of Congress, the president and the courts, how a bill becomes a law and the federal, state and local levels of government.",
         "analyze the structure, functions and processes of the legislative, executive and judicial branches",
         SS("us-government", "congress-and-the-legislative-branch", "the-presidency-and-the-executive-branch", "the-courts-and-the-judicial-branch")
         + C("us/citizenship-test/civics/system-of-government", "us/ged/social-studies/structure-of-american-government",
             "us/ap/us-government-and-politics/interactions-among-branches-of-government"),
         [(4, "gov_terms2"), (2, "gov_scen2"), (3, "civ_system"), (2, "gov_powers")]),
        ("elections-parties-and-public-policy", GPP, "Elections, Parties and Public Policy", "Interest groups try to influence public policy.",
         "Explain political parties, elections and the Electoral College, interest groups, the media, public opinion and foreign policy.",
         "explain the role of political parties, interest groups, media and elections in public policy and how the United States conducts foreign policy",
         SS("us-government", "elections-parties-and-voting")
         + C("us/ap/us-government-and-politics/political-participation", "us/ap/us-government-and-politics/american-political-ideologies-and-beliefs"),
         [(4, "gov_terms5"), (2, "gov_scen5"), (2, "gov_ec"), (2, "gov_poll"), (2, "gov_turnout"), (1, "gov_budget"), (2, "gov_terms4")]),
    ]
    out = []
    for slug, dom, title, kb, ks, std, src, own in rows:
        u = U(slug, dom, title, kb, ks, std, list(src))
        u["own"] = OWNM("fl_civ_" + slug.replace("-", "_"), own)
        out.append(u)
    return out


LN, GM, DP2 = ("Late Nineteenth and Early Twentieth Century", "Global Military, Political and Economic Challenges",
               "The United States and the Defense of the International Peace")
UH = {"expansion-sectionalism-and-civil-war": LN, "industrialization-and-the-progressive-era": LN, "imperialism-and-world-war-i": GM,
      "depression-new-deal-and-world-war-ii": GM, "cold-war-and-civil-rights": DP2, "modern-america": DP2}


def us_history():
    out = []
    for u in N.us_history_and_government():
        if u["slug"] not in UH:
            continue
        if u["slug"] == "expansion-sectionalism-and-civil-war":
            u = dict(u, slug="civil-war-and-reconstruction", title="The Civil War and Reconstruction",
                     kb="The 13th Amendment ended slavery.", ks="Explain the causes and results of the Civil War, Reconstruction, its amendments and its end.",
                     std="analyze the causes and consequences of the Civil War and the successes and failures of Reconstruction")
        out.append(_fix(u, UH[u["slug"]] if u["slug"] in UH else LN))
    return out


def units(sect):
    return globals()[sect.replace("-", "_")]()
