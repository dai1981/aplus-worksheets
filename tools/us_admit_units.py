# -*- coding: utf-8 -*-
"""Units of the US admission and scholarship tests (tools/us_admit.py): PSAT/NMSQT, ISEE, SSAT and HSPT.
Units are the SAT, ACT and 11+ units and the Grade 3–8 CAASPP units, mixed by section and level, plus own quantitative
comparison and verbal logic questions (us_admit_own). TEST picks the test (set by the driver)."""
import os
import us_caaspp_units as C
import us_admit_own  # noqa: F401  (registers the own makers)

TEST = os.environ.get("ADMIT_TEST", "psat")


def _src(kind, sec, slugs, script):
    out = []
    for s in slugs:
        out += [("content", "%s/%s" % (kind, sec), s), ("gen", "%s %s %s" % (script, sec, s), "%s/%s/%s" % (kind, sec, s))]
    return out


def SAT(sec, *s):
    return _src("us/sat", sec, s, "us_sat.py")


def ACT(sec, *s):
    return _src("us/act", sec, s, "us_act.py")


def P11(sec, *s):
    return _src("uk/11-plus", sec, s, "uk_11p.py")


def GR(subj, g, *slugs):
    """the sources of Grade g CAASPP units (math or ela)"""
    us = C._math(g) if subj == "math" else C._ela(g)
    alias = {"literary-texts": "literary-and-informational-texts", "informational-texts": "literary-and-informational-texts",
             "revising-grammar": "revising-and-editing", "editing-conventions": "revising-and-editing", "revising-sentences": "revising-and-editing"}
    want = set(slugs) | {alias.get(x, x) for x in slugs}
    out = []
    for u in us:
        if u["slug"] in want:
            out += u["src"]
    assert out, (subj, g, slugs)
    return out


def U(slug, dom, title, kb, ks, std, src, own=None, kmax=40):
    u = dict(slug=slug, dom=dom, title=title, short=title, kb=kb, ks=ks, std=std, src=src, kmax=kmax)
    if own:
        u["own"] = own
    return u


# ---------------- PSAT/NMSQT ----------------
def psat(sect):
    if sect == "math":
        return [
            U("linear-equations-and-inequalities", "Algebra", "Linear Equations and Inequalities", "Do the same thing to both sides.",
              "Solve linear equations and inequalities in one variable, including word problems.",
              "create and solve linear equations and inequalities in one variable", SAT("math", "linear-equations-in-one-variable", "linear-inequalities")),
            U("linear-functions-and-systems", "Algebra", "Linear Functions and Systems", "Slope is the change in y over the change in x.",
              "Read slope and intercept, write equations of lines and solve systems of two linear equations.",
              "interpret linear functions and equations in two variables and solve systems of linear equations",
              SAT("math", "linear-functions", "linear-equations-in-two-variables", "systems-of-two-linear-equations")),
            U("advanced-math", "Advanced Math", "Advanced Math", "Factor first, then set each factor to zero.",
              "Rewrite expressions, solve quadratic and other nonlinear equations, and read nonlinear functions.",
              "create and use equivalent expressions, solve nonlinear equations and interpret nonlinear functions",
              SAT("math", "equivalent-expressions", "nonlinear-equations-and-systems", "nonlinear-functions")),
            U("ratios-rates-and-percentages", "Problem-Solving and Data Analysis", "Ratios, Rates and Percentages", "Percent means per hundred.",
              "Use ratios, rates, unit conversions and percentages, including percent increase and decrease.",
              "solve problems with ratios, rates, proportional relationships, units and percentages",
              SAT("math", "ratios-rates-proportions-and-units", "percentages")),
            U("data-statistics-and-probability", "Problem-Solving and Data Analysis", "Data, Statistics and Probability", "The median is the middle value.",
              "Read data displays, compare center and spread, use scatterplots and find probabilities.",
              "analyze one- and two-variable data, compute probabilities and reason about samples and statistical claims",
              SAT("math", "one-variable-data", "two-variable-data-and-scatterplots", "probability-and-conditional-probability",
                  "inference-from-sample-statistics", "evaluating-statistical-claims")),
            U("geometry-and-trigonometry", "Geometry and Trigonometry", "Geometry and Trigonometry", "Angles in a triangle add up to 180°.",
              "Find area and volume, use angle facts, right triangles, trigonometric ratios and circles.",
              "solve problems with area and volume, lines, angles and triangles, right triangle trigonometry and circles",
              SAT("math", "area-and-volume", "lines-angles-and-triangles", "right-triangles-and-trigonometry", "circles")),
        ]
    return [
        U("information-and-ideas", "Information and Ideas", "Information and Ideas", "Find the main point, then the support.",
          "Find central ideas, use textual and quantitative evidence, and draw inferences from short passages.",
          "determine central ideas and details, use evidence and make inferences",
          SAT("reading-and-writing", "central-ideas-and-details", "command-of-evidence-textual", "command-of-evidence-quantitative", "inferences")),
        U("craft-and-structure", "Craft and Structure", "Craft and Structure", "Choose the word that fits the context.",
          "Find the best word for a context, the purpose and structure of a text, and how two texts connect.",
          "determine word meaning in context, analyze text structure and purpose, and connect two texts",
          SAT("reading-and-writing", "words-in-context", "text-structure-and-purpose", "cross-text-connections")),
        U("expression-of-ideas", "Expression of Ideas", "Expression of Ideas", "A transition shows how two ideas connect.",
          "Choose the transition that fits and use notes to meet a writing goal.",
          "revise texts to improve the effectiveness of transitions and to use information to meet a rhetorical goal",
          SAT("reading-and-writing", "rhetorical-synthesis", "transitions")),
        U("standard-english-conventions", "Standard English Conventions", "Standard English Conventions", "Join two sentences with a period or a semicolon.",
          "Use sentence boundaries, punctuation, agreement and verb forms correctly.",
          "edit text to conform to conventions of sentence structure, usage and punctuation",
          SAT("reading-and-writing", "boundaries", "form-structure-and-sense")),
    ]


# ---------------- ISEE ----------------
LEVELS = {"lower": (4, "Lower Level", "for entry to Grades 5–6"), "middle": (6, "Middle Level", "for entry to Grades 7–8"),
          "upper": (8, "Upper Level", "for entry to Grades 9–12")}


def verbal(level, test):
    g = LEVELS[level][0]
    syn = U("synonyms", "Verbal Reasoning", "Synonyms", "A synonym means the same thing.",
            "Choose the word closest in meaning to a given word, from everyday words to harder vocabulary.",
            "identify the word closest in meaning to a given word",
            P11("verbal-reasoning", "synonyms") + GR("ela", g, "vocabulary"))
    if test == "ssat":
        ana = U("analogies", "Verbal", "Analogies", "Say how the first pair is related.",
                "Complete word analogies by finding the relationship in the first pair.",
                "complete analogies by identifying the relationship between two words",
                P11("verbal-reasoning", "word-analogies", "odd-two-out") + GR("ela", g, "vocabulary"))
        syn["dom"] = "Verbal"
        return [syn, ana]
    sc = U("sentence-completion", "Verbal Reasoning", "Sentence Completion", "Read the whole sentence before you choose.",
           "Choose the word or phrase that best completes a sentence, using context clues.",
           "complete a sentence with the word or phrase that best fits its meaning",
           (SAT("reading-and-writing", "words-in-context") if level != "lower" else []) + GR("ela", g, "vocabulary") + GR("ela", max(3, g - 1), "vocabulary"))
    return [syn, sc]


def reading(level, test, dom):
    g = LEVELS[level][0]
    src = GR("ela", g, "literary-texts", "informational-texts")
    if level == "upper":
        src = ACT("reading", "key-ideas-and-details", "inferences-and-authors-view", "craft-and-structure") + src
    return [U("reading-comprehension", dom, "Reading Comprehension", "Go back to the passage for proof.",
              "Read short passages and answer questions on main idea, details, inference, vocabulary and the author's purpose.",
              "read and answer questions about main ideas, supporting details, inferences, vocabulary and organization", src)]


def math_ach(level, dom):
    g = LEVELS[level][0]
    if level == "lower":
        return [
            U("whole-numbers-and-operations", dom, "Whole Numbers and Operations", "Line up the places when you add.",
              "Place value, the four operations, factors and multiples, and word problems with whole numbers.",
              "compute with whole numbers and solve word problems",
              GR("math", 4, "whole-numbers-place-value-and-rounding", "multiplication", "division-word-problems-and-patterns") + P11("maths", "arithmetic")),
            U("fractions-and-decimals", dom, "Fractions and Decimals", "Find a common denominator to compare.",
              "Compare, add and subtract fractions and decimals, and use them in word problems.",
              "understand and compute with fractions and decimals",
              GR("math", 4, "fractions", "decimals") + GR("math", 5, "fraction-operations", "decimal-operations") + P11("maths", "fractions")),
            U("geometry-measurement-and-data", dom, "Geometry, Measurement and Data", "Perimeter goes around; area covers.",
              "Area and perimeter, angles, units of measure, and reading tables and graphs.",
              "solve problems with measurement, geometry and data",
              GR("math", 4, "measurement-area-and-perimeter", "lines-angles-and-symmetry", "data-analysis") + P11("maths", "measures-and-time")),
        ]
    if level == "middle":
        return [
            U("numbers-and-operations", dom, "Numbers and Operations", "Do multiplication before addition.",
              "Fractions, decimals, integers, exponents and the order of operations.",
              "compute with rational numbers and use the order of operations",
              GR("math", 6, "operations-with-integers", "fractions-and-decimals") + GR("math", 7, "rational-numbers") + P11("maths", "number-properties")),
            U("ratios-percents-and-proportions", dom, "Ratios, Percents and Proportions", "A ratio compares two amounts.",
              "Ratios, rates, percents and proportional relationships in word problems.",
              "solve ratio, rate and percent problems",
              GR("math", 6, "ratios-rates-and-percents") + GR("math", 7, "proportional-relationships", "percents") + P11("maths", "ratio-and-proportion")),
            U("algebra", dom, "Algebra", "Undo operations to find x.",
              "Expressions, one- and two-step equations and inequalities.",
              "write and solve expressions, equations and inequalities",
              GR("math", 6, "expressions-and-relationships", "equations-and-inequalities") + GR("math", 7, "equations-and-inequalities") + P11("maths", "algebra")),
            U("geometry-and-data", dom, "Geometry, Data and Probability", "The mean is the sum divided by the count.",
              "Area, volume, circles, angles, statistics and probability.",
              "solve problems with geometry, measurement, statistics and probability",
              GR("math", 6, "geometry-and-measurement", "data-analysis") + GR("math", 7, "circles-area-and-volume", "probability", "data-and-sampling")),
        ]
    return [
        U("numbers-and-operations", dom, "Numbers and Operations", "Know your exponent rules.",
          "Real numbers, exponents, roots, scientific notation, ratios and percents.",
          "compute with real numbers, exponents, roots and percents",
          GR("math", 8, "real-numbers-and-scientific-notation") + GR("math", 7, "percents") + SAT("math", "ratios-rates-proportions-and-units", "percentages")),
        U("algebra", dom, "Algebra", "Keep the equation balanced.",
          "Linear equations, systems, functions, quadratics and inequalities.",
          "solve equations, inequalities and systems and interpret functions",
          GR("math", 8, "equations-and-systems", "proportional-and-linear-relationships") + SAT("math", "linear-equations-in-one-variable", "systems-of-two-linear-equations", "nonlinear-equations-and-systems")),
        U("geometry-and-measurement", dom, "Geometry and Measurement", "a² + b² = c² in a right triangle.",
          "Angles, the Pythagorean theorem, transformations, area, volume and coordinate geometry.",
          "solve problems with angles, triangles, transformations, area, volume and coordinates",
          GR("math", 8, "transformations-and-angles", "pythagorean-theorem-and-distance", "volume-and-surface-area") + SAT("math", "lines-angles-and-triangles", "area-and-volume")),
        U("data-analysis-and-probability", dom, "Data Analysis and Probability", "Probability is favorable over total.",
          "Statistics, scatterplots, two-way tables and probability.",
          "interpret data and compute probabilities",
          GR("math", 8, "data-and-statistics") + SAT("math", "one-variable-data", "two-variable-data-and-scatterplots", "probability-and-conditional-probability")),
    ]


def quant(level, dom, qc=True, series=False):
    g = LEVELS[level][0]
    own = ("admit_qc_lower:500" if level == "lower" else "admit_qc:700") if qc else None
    src = P11("verbal-reasoning", "number-series", "number-connections") if series else []
    src += GR("math", g, *[u["slug"] for u in C._math(g)][:3]) + P11("maths", "word-problems", "sequences")
    title = "Quantitative Comparison and Reasoning" if qc else "Quantitative Reasoning"
    return [U("quantitative-reasoning", dom, title, "Work out each quantity before you compare.",
              "Compare quantities, find number patterns and solve problems with numbers, measurement and data.",
              "reason with numbers, compare quantities and solve word problems", src, own=own)]


def isee(sect):
    level, part = sect.split("-level-")
    if part == "verbal-reasoning":
        return verbal(level, "isee")
    if part == "reading-comprehension":
        return reading(level, "isee", "Reading Comprehension")
    if part == "mathematics-achievement":
        return math_ach(level, "Mathematics Achievement")
    return quant(level, "Quantitative Reasoning", qc=level != "lower", series=level == "lower")


SSAT_LV = {"elementary": "lower", "middle": "middle", "upper": "upper"}


def ssat(sect):
    lv, part = sect.split("-level-")
    level = SSAT_LV[lv]
    if part == "verbal":
        return verbal(level, "ssat")
    if part == "reading":
        return reading(level, "ssat", "Reading")
    return [dict(u, dom="Quantitative") for u in math_ach(level, "Quantitative")]


def hspt(sect):
    if sect == "verbal-skills":
        return [U("synonyms-and-antonyms", "Verbal Skills", "Synonyms and Antonyms", "Same meaning or opposite meaning?",
                  "Find the word that means the same or the opposite of a given word.",
                  "identify synonyms and antonyms", P11("verbal-reasoning", "synonyms", "antonyms")),
                U("analogies-and-classification", "Verbal Skills", "Analogies and Verbal Classification", "Find what the words have in common.",
                  "Complete analogies and find the word that does not belong.",
                  "complete analogies and classify words", P11("verbal-reasoning", "word-analogies", "odd-two-out")),
                U("verbal-logic", "Verbal Skills", "Verbal Logic", "Follow the facts step by step.",
                  "Decide which statement must be true from two given facts.",
                  "draw conclusions from given statements", P11("verbal-reasoning", "letter-analogies"), own="admit_logic:900")]
    if sect == "quantitative-skills":
        return [U("number-series", "Quantitative Skills", "Number Series", "Look at the change from one number to the next.",
                  "Find the next number or the missing number in a series.", "find the rule of a number series",
                  P11("verbal-reasoning", "number-series") + P11("maths", "sequences")),
                U("comparisons-and-computation", "Quantitative Skills", "Comparisons and Computation", "Work out each amount, then compare.",
                  "Compare quantities and solve number puzzles and short computations.", "compare quantities and compute",
                  P11("verbal-reasoning", "number-connections", "complete-the-sum"), own="admit_qc:600")]
    if sect == "reading":
        return [U("reading-comprehension", "Reading", "Reading Comprehension", "Go back to the passage for proof.",
                  "Main idea, details, inference and the author's purpose in short passages.",
                  "read and answer questions about main ideas, details, inferences and purpose",
                  GR("ela", 8, "literary-texts", "informational-texts") + GR("ela", 7, "literary-texts", "informational-texts")),
                U("vocabulary", "Reading", "Vocabulary in Context", "Use the words around it.",
                  "Find the meaning of a word as it is used in a sentence.", "determine the meaning of words in context",
                  GR("ela", 8, "vocabulary") + GR("ela", 7, "vocabulary") + SAT("reading-and-writing", "words-in-context"))]
    if sect == "mathematics":
        return [dict(u, dom="Mathematics") for u in math_ach("middle", "Mathematics")]
    return [U("punctuation-and-capitalization", "Language", "Punctuation and Capitalization", "Check every comma and capital.",
              "Find errors in punctuation and capitalization.", "identify errors in punctuation and capitalization",
              GR("ela", 4, "editing-conventions") + GR("ela", 7, "revising-and-editing") + ACT("english", "punctuation")),
            U("usage-and-grammar", "Language", "Usage and Grammar", "The verb must agree with its subject.",
              "Find errors in usage, verb forms, pronouns and agreement.", "identify errors in usage",
              GR("ela", 3, "revising-grammar") + GR("ela", 8, "revising-and-editing") + ACT("english", "usage")),
            U("composition", "Language", "Composition", "Choose the clearest way to say it.",
              "Choose the best transition, the clearest sentence and the right place for a sentence.",
              "improve the organization and clarity of writing", ACT("english", "transitions", "organization-and-development", "concision-and-word-choice"))]


SECTS = {
    "psat": ("psat", "PSAT/NMSQT", "https://satsuite.collegeboard.org/psat-nmsqt",
             [("math", "Math"), ("reading-and-writing", "Reading and Writing")]),
    "isee": ("isee", "ISEE", "https://www.erblearn.org/families/isee-by-level/",
             [("%s-level-%s" % (l, p), "%s %s" % (LEVELS[l][1], n)) for l in ("lower", "middle", "upper")
              for p, n in (("verbal-reasoning", "Verbal Reasoning"), ("quantitative-reasoning", "Quantitative Reasoning"),
                           ("reading-comprehension", "Reading Comprehension"), ("mathematics-achievement", "Mathematics Achievement"))]),
    "ssat": ("ssat", "SSAT", "https://www.ssat.org/",
             [("%s-level-%s" % (l, p), "%s Level %s" % (l.title(), n)) for l in ("elementary", "middle", "upper")
              for p, n in (("quantitative", "Quantitative"), ("verbal", "Verbal"), ("reading", "Reading"))]),
    "hspt": ("hspt", "HSPT", "https://ststesting.com/high-school-placement-test/",
             [("verbal-skills", "Verbal Skills"), ("quantitative-skills", "Quantitative Skills"), ("reading", "Reading"),
              ("mathematics", "Mathematics"), ("language", "Language")]),
}
SUBJ, NAME, URL, _S = SECTS[TEST]
SECT = {k: (n, URL, "%s %s, practice in the style of the test sections" % (NAME, n)) for k, n in _S}
ORDER = list(SECT)


def label(sect):
    return NAME + " " + SECT[sect][0]


def subject(sect):
    return SUBJ


def units(sect):
    us = {"psat": psat, "isee": isee, "ssat": ssat, "hspt": hspt}[TEST](sect)
    if TEST != "psat":
        for u in us:
            u["dom"] = u["title"]   # one section per grade page: the topic is the group heading and the standard code
    return us
