# -*- coding: utf-8 -*-
"""Units of the Alberta provincial assessments practice (tools/ca_ab_exam.py): PAT (Grades 6 and 9) and Diploma Exams."""
import os
from ca_eqao_units import U

HERE = os.path.dirname(os.path.abspath(__file__))
PAT = "https://www.alberta.ca/provincial-achievement-tests"
DIP = "https://www.alberta.ca/diploma-exams"
P6 = "Alberta Provincial Achievement Test (PAT), Grade 6, based on the Alberta curriculum: %s"
P9 = "Alberta Provincial Achievement Test (PAT), Grade 9, based on the Alberta Program of Studies: %s"
DX = "Alberta Diploma Examination, %s, based on the Alberta Program of Studies"
SECT = {
    "grade-6-mathematics": ("Grade 6 Mathematics", PAT, P6 % "Mathematics"),
    "grade-6-english-language-arts": ("Grade 6 English Language Arts", PAT, P6 % "English Language Arts and Literature"),
    "grade-6-science": ("Grade 6 Science", PAT, P6 % "Science"),
    "grade-9-mathematics": ("Grade 9 Mathematics", PAT, P9 % "Mathematics"),
    "grade-9-english-language-arts": ("Grade 9 English Language Arts", PAT, P9 % "English Language Arts"),
    "grade-9-science": ("Grade 9 Science", PAT, P9 % "Science"),
    "mathematics-30-1": ("Mathematics 30-1", DIP, DX % "Mathematics 30-1"),
    "mathematics-30-2": ("Mathematics 30-2", DIP, DX % "Mathematics 30-2"),
    "english-30-1": ("English Language Arts 30-1", DIP, DX % "English Language Arts 30-1 (Part B: Reading)"),
    "english-30-2": ("English Language Arts 30-2", DIP, DX % "English Language Arts 30-2 (Part B: Reading)"),
    "biology-30": ("Biology 30", DIP, DX % "Biology 30"),
    "chemistry-30": ("Chemistry 30", DIP, DX % "Chemistry 30"),
    "physics-30": ("Physics 30", DIP, DX % "Physics 30"),
    "science-30": ("Science 30", DIP, DX % "Science 30"),
    "grade-6-social-studies": ("Grade 6 Social Studies", PAT, P6 % "Social Studies"),
    "grade-9-social-studies": ("Grade 9 Social Studies", PAT, P9 % "Social Studies"),
    "social-studies-30-1": ("Social Studies 30-1", DIP, DX % "Social Studies 30-1"),
    "social-studies-30-2": ("Social Studies 30-2", DIP, DX % "Social Studies 30-2"),
}
ORDER = list(SECT)


def label(sect):
    return ("PAT " if sect.startswith("grade-") else "") + SECT[sect][0] + ("" if sect.startswith("grade-") else " Diploma Exam")


def subject(sect):
    return "pat" if sect.startswith("grade-") else "diploma-exams"


def _x(path, *s):
    import ca_eqao
    return ca_eqao.X(path, *s)


BC_OF = {"mathematics-10c": "foundations-and-pre-calculus-10", "mathematics-20-1": "pre-calculus-11", "mathematics-30-1": "pre-calculus-12",
         "mathematics-31": "calculus-12", "mathematics-20-2": "foundations-of-mathematics-11", "mathematics-30-2": "foundations-of-mathematics-12"}


def AB(g, *s):
    """this site's Alberta unit and new variants of the BC unit it was made from"""
    out = []
    for slug in s:
        out += _x("ca-ab/math/" + g, slug)
        if g in BC_OF:
            bg = BC_OF[g]
            if not os.path.exists(os.path.join(HERE, "..", "content", "ca-bc", "math", bg, slug + ".json")):
                bg = {"mathematics-20-1": "foundations-and-pre-calculus-10"}.get(g, bg)
            out.append(("cabc-hsm", bg, slug))
        else:
            out += [x for x in _x("ca-bc/math/" + g, slug) if x[0] == "gen"]
    return out


def O(g, *s):
    return _x("ca-on/math/grade-%d" % g, *s)


def OHS(g, *s):                      # Ontario high-school math (caon_hsm.py)
    return [x for slug in s for x in (("content", "ca-on/math/" + g, slug), ("caon-hsm", g, slug))]


def A(y, *s):
    return _x("au/maths/year-%d" % y, *s)


def US(g, *s):
    return _x("us/math/" + (g if isinstance(g, str) else "grade-%d" % g), *s)


def _find(base, grades, slug):
    for g in grades:
        if os.path.exists(os.path.join(HERE, "..", "content", base, g, slug + ".json")):
            return g
    return None


def L(g, *s):
    """BC English Language Arts variants, plus the same skill from Ontario Language/English and Texas ELAR (all from US ELA)"""
    out = []
    for x in s:
        out.append(("cabc-lang", "grade-%d" % g, x))
        if g <= 8:
            on, tx = _find("ca-on/language", ["grade-%d" % g], x), _find("us-tx/ela", ["grade-%d" % g], x)
            on_ = ("ca-on/language", on)
        else:
            on = _find("ca-on/english", ["grade-9", "grade-10"] if g <= 10 else ["grade-11", "grade-12"], x)
            tx = _find("us-tx/ela", ["english-1", "english-2"] if g <= 10 else ["english-3", "english-4"], x)
            on_ = ("ca-on/english", on)
        if on:
            out.append(("caon-lang", on, x))
        if tx:
            out.append(("gen", "tx_ela.py %s %s" % (tx, x), "us-tx/ela/%s/%s" % (tx, x)))
    return out


def UKE(y, *s):                     # UK English (Key Stage 3 and GCSE skills), Canadian spelling in ca_ab_exam.ok_item
    return [("gen", "uk_eng.py year-%d %s" % (y, x), "uk/english/year-%d/%s" % (y, x)) for x in s]


def USPC(*s):                         # US Precalculus (generator gen_us_math_pc_*)
    out = []
    for slug in s:
        out.append(("content", "us/math/precalculus", slug))
        f = "gen_us_math_pc_%s.py" % slug.replace("-", "_")
        if os.path.exists(os.path.join(HERE, f)):
            out.append(("gen", f, "us/math/precalculus/" + slug))
    return out


SCI = {"ca-bc": ("gen_cabc_science_", "g"), "ca-on": ("gen_caon_science_", "g"), "au": ("gen_au_science_", "y"),
       "in": ("gen_in_science_", "c"), "uk": ("gen_uk_science_", "y")}


def S(cc, g, *s):
    """a science unit (as it is) and new variants from its generator"""
    out = []
    for slug in s:
        path = "%s/science/%s" % (cc, g)
        assert os.path.exists(os.path.join(HERE, "..", "content", path, slug + ".json")), (path, slug)
        out.append(("content", path, slug))
        pre, c = SCI[cc]
        f = "%s%s%s_%s.py" % (pre, c, g.split("-")[1], slug.replace("-", "_"))
        if os.path.exists(os.path.join(HERE, f)):
            out.append(("gen", f, path + "/" + slug))
    return out


def BC(g, *s):
    return S("ca-bc", "grade-%d" % g, *s)


def ON(g, *s):
    return S("ca-on", "grade-%d" % g, *s)


def AU(y, *s):
    return S("au", "year-%d" % y, *s)


def IN(c, *s):
    return S("in", "class-%d" % c, *s)


# ---------------------------------------------------------------- PAT Grade 6

def grade_6_mathematics():
    N, AL, G_, M, ST, F = "Number", "Algebra", "Geometry", "Measurement", "Statistics and Probability", "Financial Literacy"
    return [
        U("whole-numbers-and-decimals", N, "Whole Numbers and Decimals", "Each place is ten times the place to its right.",
          "Read, compare and round large numbers and decimals, and multiply and divide decimals.",
          "Number: place value from thousandths to billions and operations with decimals.",
          AB("grade-6", "thousandths-to-billions", "multiplying-and-dividing-decimals") + O(6, "large-numbers-and-decimals", "multiplying-and-dividing-decimals")
          + A(6, "multiplying-and-dividing-decimals-by-powers-of-10", "multiplying-and-dividing-larger-numbers")),
        U("factors-and-order-of-operations", N, "Factors, Multiples and Order of Operations", "Brackets first, then multiply and divide.",
          "Find factors, multiples, primes, the GCF and LCM, and follow the order of operations.",
          "Number: factors, multiples, prime and composite numbers, and the order of operations.",
          AB("grade-6", "gcf-and-lcm", "order-of-operations") + O(6, "factors-primes-and-divisibility") + A(6, "prime-composite-and-square-numbers", "order-of-operations-and-equations")),
        U("fractions-and-percents", N, "Fractions, Ratios and Percents", "A percent is a part of 100.",
          "Work with improper fractions and mixed numbers, ratios and percents.",
          "Number: fractions, mixed numbers, ratios and percents.",
          AB("grade-6", "improper-fractions-and-mixed-numbers", "ratios", "percents-and-discounts") + O(6, "fractions-decimals-and-percents", "ratios-rates-and-percents")
          + A(6, "comparing-and-ordering-fractions", "percentages-of-quantities")),
        U("patterns-and-equations", AL, "Patterns, Tables and Equations", "Undo the operation to find the unknown.",
          "Describe patterns with tables and graphs and solve one-step equations.",
          "Algebra and patterns: tables of values, pattern rules and one-step equations.",
          AB("grade-6", "patterns-tables-and-graphs", "one-step-equations") + O(6, "patterns-and-expressions", "equations-and-inequalities") + A(6, "number-patterns")),
        U("angles-and-triangles", G_, "Angles and Triangles", "The angles of a triangle add to 180°.",
          "Measure and classify angles and triangles.",
          "Geometry: measuring angles and classifying triangles by sides and angles.",
          AB("grade-6", "angles", "triangles") + O(6, "measuring-angles", "quadrilaterals-and-congruence") + A(6, "angles-on-a-line-and-at-a-point")
          + O(5, "measuring-angles", "triangles-and-congruence") + US(4, "measuring-angles") + A(5, "measuring-angles")),
        U("perimeter-area-and-volume", M, "Perimeter, Area and Volume", "Area of a triangle is half base times height.",
          "Find perimeter, the area of triangles and parallelograms, and volume and capacity.",
          "Measurement: perimeter of composite shapes, area of polygons, volume and capacity.",
          AB("grade-6", "perimeter-of-complex-shapes", "area-of-triangles-parallelograms-and-trapezoids", "volume-and-capacity") + O(6, "area-of-polygons", "metric-units-and-time")
          + A(6, "area-of-rectangles", "converting-metric-units")),
        U("transformations-and-the-cartesian-plane", G_, "Transformations and the Cartesian Plane", "Count squares to describe a translation.",
          "Plot points and describe translations, reflections and rotations.",
          "Geometry: combinations of transformations and the Cartesian plane.",
          AB("grade-6", "combinations-of-transformations") + AB("grade-7", "combinations-of-transformations", "cartesian-coordinates-and-graphing") + AB("grade-5", "single-transformations")
          + O(5, "coordinates-and-transformations") + O(6, "cartesian-plane-and-transformations") + A(6, "cartesian-plane-four-quadrants", "transformations-and-tessellations")),
        U("data-and-probability", ST, "Line Graphs, Data and Probability", "Probability is favourable outcomes over all outcomes.",
          "Read line graphs and data displays and find theoretical and experimental probability.",
          "Statistics and probability: line graphs, data displays and probability.",
          AB("grade-6", "line-graphs", "probability") + AB("grade-5", "double-bar-graphs", "probability-experiments") + AB("grade-7", "circle-graphs")
          + O(5, "data-and-graphs", "probability") + US(6, "mean-median-mode-range") + O(6, "data-and-graphs", "probability") + A(6, "interpreting-data", "probability")),
        U("financial-literacy", F, "Budgets and Consumer Math", "Compare unit prices to find the best buy.",
          "Plan budgets, compare prices, find discounts and add GST.",
          "Financial literacy: budgets, best buys, discounts and sales tax (GST).",
          AB("grade-6", "budgeting-and-consumer-math", "percents-and-discounts") + AB("grade-5", "money-and-financial-plans") + AB("grade-8", "best-buys")
          + A(6, "estimation-and-financial-problems")),
    ]


def grade_6_english_language_arts():
    R, W = "Reading", "Writing Conventions"
    return [
        U("main-idea-and-summary", R, "Main Idea and Summary", "A summary keeps only the key ideas.",
          "Find the main idea and key details, follow text structure and summarize.",
          "Reading for meaning: main idea, details, text structure and summarizing.",
          L(6, "central-idea") + L(5, "summarizing") + L(4, "text-structure") + L(3, "main-idea-and-details", "text-features")),
        U("characters-and-theme", R, "Characters, Theme and Inference", "Combine clues with what you know.",
          "Describe characters, find the theme and make inferences in stories, poems and plays.",
          "Reading literary texts: characters, theme, inferences, and stories, poems and drama.",
          L(5, "making-inferences") + L(4, "theme", "poems-drama-and-prose") + L(3, "character-traits-and-feelings", "fables-folktales-and-central-message") + L(7, "theme")),
        U("point-of-view-and-evidence", R, "Point of View and Evidence", "Ask who is telling and how they know.",
          "Identify the narrator, compare accounts and find claims and evidence.",
          "Reading for meaning: narrator, point of view, claims, reasons and evidence.",
          L(6, "narrators-point-of-view", "claims-and-evidence") + L(4, "firsthand-and-secondhand-accounts", "reasons-and-evidence") + L(3, "point-of-view", "cause-and-effect")),
        U("figurative-language", R, "Figurative Language", "Figurative words do not mean exactly what they say.",
          "Understand similes, metaphors, personification, idioms and sound devices.",
          "Reading for meaning: figurative and non-literal language in literature.",
          L(6, "personification-and-figurative-language") + L(5, "figurative-language") + L(4, "similes-and-metaphors", "idioms-adages-and-proverbs") + L(3, "literal-and-nonliteral-language")
          + L(7, "sound-devices-in-poetry", "allusions") + L(8, "verbal-irony-and-puns") + L(9, "euphemism-and-oxymoron")),
        U("vocabulary", R, "Vocabulary and Word Meaning", "Roots, prefixes and context unlock new words.",
          "Use context, word parts, connotation and analogies to understand words.",
          "Vocabulary: context clues, roots and affixes, connotation and word relationships.",
          L(6, "connotation-and-denotation", "word-relationships-and-analogies", "greek-and-latin-affixes") + L(5, "greek-and-latin-roots", "homographs") + L(3, "context-clues")),
        U("editing-and-conventions", W, "Editing, Grammar and Punctuation", "Read each sentence aloud to catch errors.",
          "Use correct pronouns, verb tenses, punctuation and complete sentences.",
          "Conventions: pronouns, verb tenses, punctuation, and fragments and run-ons.",
          L(6, "pronoun-case", "commas-parentheses-and-dashes", "combining-sentences") + L(5, "verb-tense-shifts", "commas-in-a-series-and-after-introductions", "punctuating-titles")
          + L(4, "fragments-and-run-ons", "commonly-confused-words")),
    ]


def grade_6_science():
    SM, MA, EN, ES, LS = "Scientific Methods", "Matter", "Energy", "Earth Systems", "Living Systems"
    return [
        U("evidence-and-investigation", SM, "Evidence and Investigation", "Change one variable and keep the others the same.",
          "Plan fair tests, identify variables and draw conclusions from evidence.",
          "Scientific methods: questions, variables, fair tests, observations and conclusions.",
          AU(6, "working-scientifically") + AU(5, "working-scientifically") + AU(7, "working-scientifically") + S("uk", "year-6", "working-scientifically")),
        U("air-and-flight", MA, "Air and Flight", "Lift must be greater than weight for a plane to rise.",
          "Describe the properties of air and the forces of lift, weight, thrust and drag.",
          "Matter and energy: properties of air and the forces of flight in nature and technology.",
          ON(6, "forces-of-flight", "flight-in-nature-and-technology") + BC(6, "newtons-laws-and-gravity")),
        U("electricity", EN, "Static and Current Electricity", "A circuit needs a closed path for current.",
          "Explain static electricity and build and describe series and parallel circuits.",
          "Energy: static electricity, circuits, conductors and insulators.",
          ON(6, "electric-circuits", "static-electricity") + AU(6, "electric-circuits", "conductors-insulators-and-energy") + BC(7, "electromagnetism-and-electricity")),
        U("sky-science", ES, "Sun, Moon and Solar System", "Earth's tilt causes the seasons.",
          "Explain day and night, seasons, phases of the Moon and the planets.",
          "Earth systems: the Sun, Earth and Moon, the solar system and space exploration.",
          ON(6, "the-solar-system", "earth-moon-and-sun", "space-exploration") + BC(6, "the-solar-system-and-galaxy", "space-exploration-and-extreme-environments")
          + AU(6, "the-solar-system", "day-night-and-seasons")),
        U("biodiversity-and-classification", LS, "Biodiversity and Classification", "Living things are sorted by shared features.",
          "Classify living things and explain biodiversity and habitats.",
          "Living systems: classification, biodiversity, habitats and protecting species.",
          ON(6, "classifying-living-things", "protecting-biodiversity") + AU(6, "physical-conditions-of-habitats") + BC(4, "biomes")),
        U("the-human-body", LS, "Human Body Systems", "Organ systems work together to keep you alive.",
          "Describe the nervous, endocrine, excretory and other body systems.",
          "Living systems: human body systems and how they work together.",
          BC(6, "nervous-and-endocrine-systems", "excretory-and-reproductive-systems") + BC(5, "body-systems")),
        U("mixtures-and-changes", MA, "Mixtures and Changes of Matter", "A physical change makes no new substance.",
          "Separate mixtures and tell physical changes from chemical changes.",
          "Matter: mixtures, solutions, separation and reversible and irreversible changes.",
          BC(6, "mixtures-and-separation") + BC(5, "solutions-and-solubility") + AU(6, "reversible-and-irreversible-changes")),
    ]


# ---------------------------------------------------------------- PAT Grade 9

def grade_9_mathematics():
    N, PR, SS, SP = "Number", "Patterns and Relations", "Shape and Space", "Statistics and Probability"
    return [
        U("powers-and-exponent-laws", N, "Powers and Exponent Laws", "Add exponents when you multiply powers of the same base.",
          "Use powers, the exponent laws and square roots.",
          "Number: powers with integral bases, exponent laws and square roots of rational numbers.",
          AB("grade-9", "exponent-laws") + AB("grade-8", "squares-cubes-and-roots") + OHS("grade-9", "exponent-laws") + US(8, "exponent-rules")
          + A(8, "index-laws") + A(9, "index-laws-with-integer-exponents") + [("gen", "au_y910.py index-laws-with-integer-exponents", "au/maths/year-9/index-laws-with-integer-exponents")]
          + US(8, "square-and-cube-roots")),
        U("rational-numbers", N, "Rational Numbers", "Signs follow the same rules as integers.",
          "Compare, order and calculate with rational numbers.",
          "Number: ordering rational numbers and operations with fractions and decimals.",
          AB("grade-9", "operations-with-rational-numbers") + AB("grade-8", "multiplying-and-dividing-fractions", "adding-and-subtracting-fractions")
          + US(7, "rational-number-word-problems")),
        U("polynomials", PR, "Polynomials", "Only like terms can be combined.",
          "Add, subtract, multiply and divide polynomials.",
          "Patterns and relations: polynomials of degree two or less.",
          AB("grade-9", "adding-and-subtracting-polynomials", "multiplying-and-dividing-polynomials") + OHS("grade-9", "simplifying-algebraic-expressions")
          + AB("mathematics-10c", "multiplying-polynomials") + AB("grade-8", "expressions-and-substitution") + US("algebra-1", "polynomial-operations") + A(8, "expanding-and-factorising")),
        U("linear-equations-and-inequalities", PR, "Linear Equations and Inequalities", "Flip the inequality when you divide by a negative.",
          "Solve linear equations and inequalities and model problems with them.",
          "Patterns and relations: linear equations and single-variable linear inequalities.",
          AB("grade-9", "linear-equations") + OHS("grade-9", "solving-linear-equations") + US(7, "two-step-inequalities") + A(10, "inequalities")),
        U("linear-relations", PR, "Linear Relations and Graphs", "Each step in x changes y by the same amount.",
          "Describe linear relations with tables, graphs and equations and interpolate.",
          "Patterns and relations: graphs and tables of linear relations.",
          AB("grade-9", "linear-relations-and-graphs") + AB("grade-8", "linear-relations") + OHS("grade-9", "linear-relations", "slope-and-rate-of-change")),
        U("similarity-and-scale", SS, "Similarity and Scale Diagrams", "Corresponding sides of similar shapes are in proportion.",
          "Use scale factors and similar polygons and triangles.",
          "Shape and space: scale diagrams and similar polygons.",
          AB("grade-9", "similar-shapes-and-scale-diagrams") + AB("mathematics-20-2", "scale-models-and-similarity") + O(8, "scale-drawings")),
        U("surface-area-and-3d-objects", SS, "Surface Area and 3-D Objects", "Add the areas of every face you can see.",
          "Find the surface area of 3-D objects and draw views and nets.",
          "Shape and space: surface area of composite 3-D objects, views and nets.",
          AB("grade-8", "surface-area-and-volume", "views-and-nets") + OHS("grade-9", "volume-of-prisms-cylinders-cones-and-spheres") + A(10, "volume-and-surface-area-of-composite-objects")),
        U("circle-geometry", SS, "Circle Geometry", "An inscribed angle is half the central angle.",
          "Use the properties of chords, tangents and angles in circles.",
          "Shape and space: circle properties of chords, tangents, inscribed and central angles.",
          A(10, "circle-geometry") + [("gen", "au_y910.py circle-geometry", "au/maths/year-10/circle-geometry")] + US("geometry", "circle-angles-and-arcs")),
        U("statistics-and-probability", SP, "Statistics, Data and Probability", "A sample must represent the population.",
          "Judge data collection, bias and samples, and find probabilities.",
          "Statistics and probability: data collection, bias, sampling and probability in society.",
          AB("grade-9", "statistics-in-society") + AB("grade-8", "central-tendency", "probability-of-two-independent-events") + US(7, "random-sampling")),
    ]


def grade_9_english_language_arts():
    R, W = "Reading", "Writing Conventions"
    return [
        U("central-idea-and-structure", R, "Central Idea and Structure", "Writers order ideas on purpose.",
          "Find the central idea, follow structure and compare information in texts.",
          "Reading for meaning: central idea, story structure and conflicting information.",
          L(9, "story-structure") + L(8, "conflicting-information") + L(7, "theme") + L(6, "central-idea")),
        U("character-tone-and-irony", R, "Character, Tone and Irony", "Tone is the writer's attitude.",
          "Analyze character, dialogue, tone and dramatic and verbal irony.",
          "Reading literary texts: character, dialogue, tone and irony.",
          L(9, "tone-and-word-choice") + L(8, "dialogue-and-character", "dramatic-irony", "verbal-irony-and-puns") + L(7, "authors-point-of-view")
          + UKE(8, "tone-and-mood", "characterisation", "drama-terms")),
        U("arguments-and-persuasion", R, "Arguments and Persuasion", "Strong evidence is relevant and sufficient.",
          "Judge claims, evidence, rhetorical appeals and logical fallacies.",
          "Reading for meaning: arguments, evidence, rhetorical appeals and fallacies.",
          L(9, "rhetorical-appeals", "logical-fallacies") + L(8, "relevant-and-irrelevant-evidence") + L(7, "evaluating-arguments")
          + UKE(8, "persuasive-techniques") + UKE(9, "rhetorical-devices", "argument-structure")),
        U("figurative-language-and-poetry", R, "Figurative Language and Poetry", "Writers choose words for sound and image.",
          "Understand figurative language, allusion and sound devices in poetry.",
          "Reading literary texts: figurative language, allusions and sound devices.",
          L(7, "sound-devices-in-poetry", "allusions") + L(9, "euphemism-and-oxymoron") + L(6, "personification-and-figurative-language") + L(5, "figurative-language")
          + UKE(7, "figurative-language", "poetic-forms") + UKE(9, "poetic-devices")),
        U("vocabulary", R, "Vocabulary and Connotation", "Connotation is the feeling a word carries.",
          "Use roots, word forms, nuance and connotation to understand words.",
          "Vocabulary: nuance, connotation, word forms and Greek and Latin roots.",
          L(9, "nuances-in-word-meaning", "word-forms-and-suffixes") + L(8, "shades-of-connotation", "greek-and-latin-roots") + L(7, "greek-and-latin-roots")),
        U("editing-and-conventions", W, "Editing, Grammar and Punctuation", "Keep parallel ideas in the same form.",
          "Use correct phrases, clauses, voice, parallel structure and punctuation.",
          "Conventions: phrases and clauses, voice and mood, parallelism and punctuation.",
          L(9, "parallel-structure", "colons", "semicolons-and-conjunctive-adverbs") + L(8, "active-and-passive-voice", "verb-moods", "ellipses-and-dashes")
          + L(7, "misplaced-and-dangling-modifiers", "phrases-and-clauses")),
    ]


def grade_9_science():
    A_, B_, C_, D_, E_ = "Unit A: Biological Diversity", "Unit B: Matter and Chemical Change", "Unit C: Environmental Chemistry", \
        "Unit D: Electrical Principles and Technologies", "Unit E: Space Exploration"
    return [
        U("biological-diversity", A_, "Biological Diversity and Reproduction", "Sexual reproduction mixes the genes of two parents.",
          "Explain biodiversity, asexual and sexual reproduction, and inheritance.",
          "Biological diversity: variation, reproduction, DNA and inheritance, and protecting species.",
          BC(9, "asexual-and-sexual-reproduction") + BC(10, "dna-and-inheritance", "mutations-and-selection") + ON(9, "ecosystems-and-sustainability")),
        U("matter-and-chemical-change", B_, "Atoms, Elements and Compounds", "Group numbers tell you the outer electrons.",
          "Use the periodic table, atomic structure and ionic and molecular compounds.",
          "Matter and chemical change: atomic theory, the periodic table and compounds.",
          BC(9, "atoms-and-the-periodic-table", "ionic-and-covalent-compounds") + ON(9, "atoms-and-the-periodic-table", "elements-and-compounds")),
        U("chemical-reactions", B_, "Chemical Reactions", "Mass is conserved in a chemical reaction.",
          "Recognize chemical change, balance equations and identify reaction types.",
          "Matter and chemical change: evidence of chemical change, reactions and conservation of mass.",
          BC(10, "chemical-reactions") + ON(10, "chemical-reactions-and-equations") + BC(7, "elements-and-compounds")),
        U("environmental-chemistry", C_, "Environmental Chemistry", "pH below 7 is acidic.",
          "Explain acids and bases, pollutants and the cycling of matter in the environment.",
          "Environmental chemistry: acids and bases, substances in the environment and their effects.",
          BC(9, "matter-cycles-and-earths-spheres", "sustainability-and-human-impact") + BC(10, "acids-and-bases") + ON(10, "acids-and-bases")),
        U("electrical-principles", D_, "Electrical Principles and Technologies", "Voltage equals current times resistance.",
          "Use Ohm's law, compare series and parallel circuits and calculate energy and efficiency.",
          "Electrical principles: circuits, Ohm's law, energy, power and efficiency.",
          BC(9, "electric-circuits-and-ohms-law") + ON(9, "static-and-current-electricity", "circuits-ohms-law-and-energy") + BC(10, "energy-transformations")),
        U("space-exploration", E_, "Space Exploration", "Light from far stars left them long ago.",
          "Describe the solar system, stars, the universe and space technology.",
          "Space exploration: the solar system, stars and galaxies, and technologies for space.",
          ON(9, "the-sun-and-the-solar-system", "the-universe-and-space-exploration") + BC(10, "the-big-bang-and-the-universe") + BC(6, "space-exploration-and-extreme-environments")),
    ]


# ---------------------------------------------------------------- Diploma Exams

def mathematics_30_1():
    RF, T, PC = "Relations and Functions", "Trigonometry", "Permutations, Combinations and Binomial Theorem"
    return [
        U("transformations-and-inverses", RF, "Transformations and Inverse Functions", "Changes inside the brackets act on x.",
          "Describe translations, stretches and reflections of graphs and find inverses.",
          "Relations and functions: transformations of graphs and inverses of relations.",
          AB("mathematics-30-1", "transformations-of-functions", "inverse-functions") + OHS("grade-11", "transformations-of-functions", "inverse-functions")),
        U("exponential-and-logarithmic-functions", RF, "Exponential and Logarithmic Functions", "A logarithm is an exponent.",
          "Graph exponential and logarithmic functions and solve their equations.",
          "Relations and functions: exponential and logarithmic functions, the laws of logarithms and equations.",
          AB("mathematics-30-1", "exponential-functions", "logarithms", "exponential-and-logarithmic-equations")
          + OHS("grade-12", "logarithms", "exponential-and-logarithmic-equations") + OHS("grade-11", "exponential-functions")),
        U("polynomial-functions", RF, "Polynomial Functions", "If P(a) = 0, then x − a is a factor.",
          "Divide polynomials, use the factor theorem and sketch polynomial graphs.",
          "Relations and functions: polynomial functions, the remainder and factor theorems.",
          AB("mathematics-30-1", "polynomial-functions", "the-factor-theorem") + OHS("grade-12", "polynomial-functions", "dividing-polynomials-and-the-factor-theorem")),
        U("radical-and-rational-functions", RF, "Radical and Rational Functions", "A vertical asymptote comes from a zero in the denominator.",
          "Graph rational functions, find asymptotes and analyze square-root functions.",
          "Relations and functions: radical and rational functions, asymptotes and points of discontinuity.",
          AB("mathematics-30-1", "rational-functions") + OHS("grade-12", "rational-functions") + AB("mathematics-20-1", "rational-and-radical-equations")),
        U("unit-circle-and-trigonometric-graphs", T, "Unit Circle and Trigonometric Graphs", "The period of sin(bx) is 2π ÷ b.",
          "Use radians and the unit circle and graph sinusoidal functions.",
          "Trigonometry: radians, the unit circle and graphs of trigonometric functions.",
          AB("mathematics-30-1", "radians-and-the-unit-circle", "graphs-of-trigonometric-functions")
          + OHS("grade-12", "radian-measure-and-the-unit-circle", "graphs-of-sinusoidal-functions")),
        U("trigonometric-identities-and-equations", T, "Trigonometric Identities and Equations", "Check every solution in the given domain.",
          "Prove identities and solve trigonometric equations.",
          "Trigonometry: identities, sum, difference and double-angle formulas, and trigonometric equations.",
          AB("mathematics-30-1", "trigonometric-identities", "solving-trigonometric-equations")
          + OHS("grade-12", "compound-angle-formulas", "solving-trigonometric-equations") + OHS("grade-11", "trigonometric-identities")
          + USPC("trigonometric-identities", "sum-and-difference-formulas", "solving-trigonometric-equations")
          + [("content", "us-tx/math/precalculus", x) for x in ("trigonometric-identities", "trigonometric-equations")]
          + [("gen", f, "us-tx/math/precalculus/" + x) for f, x in (("gen_ustx_math_pc_trig_identities.py", "trigonometric-identities"), ("gen_ustx_math_pc_trig_equations.py", "trigonometric-equations"))]),
        U("permutations-combinations-and-binomial-theorem", PC, "Permutations, Combinations and the Binomial Theorem", "Order matters in a permutation.",
          "Count with the fundamental counting principle, permutations and combinations and expand binomials.",
          "Permutations, combinations and the binomial theorem.",
          AB("mathematics-30-1", "permutations-and-combinations", "the-binomial-theorem")
          + OHS("grade-12", "permutations-and-combinations", "pascals-triangle-and-the-binomial-theorem")),
    ]


def mathematics_30_2():
    LR, P, RF = "Logical Reasoning", "Probability", "Relations and Functions"
    return [
        U("set-theory-and-logical-reasoning", LR, "Set Theory and Logical Reasoning", "The union holds every element of both sets.",
          "Use sets, Venn diagrams and conditional statements to reason logically.",
          "Logical reasoning: set theory, Venn diagrams, conditional statements and puzzles.",
          AB("mathematics-30-2", "set-theory-and-venn-diagrams") + AB("mathematics-20-2", "logical-reasoning")),
        U("probability-and-odds", P, "Probability and Odds", "Odds compare favourable to unfavourable outcomes.",
          "Find probabilities and odds of single, mutually exclusive and dependent events.",
          "Probability: odds, probability, mutually exclusive and dependent events.",
          AB("mathematics-30-2", "probability-and-odds") + A(10, "venn-diagrams-and-conditional-probability") + OHS("grade-12", "expected-value-and-probability-distributions")),
        U("permutations-and-combinations", P, "Permutations and Combinations", "Order matters in a permutation.",
          "Count arrangements and selections and use them to find probabilities.",
          "Probability: the fundamental counting principle, permutations and combinations.",
          AB("mathematics-30-2", "permutations-and-combinations") + OHS("grade-12", "permutations-and-combinations")),
        U("rational-expressions-and-equations", RF, "Rational Expressions and Equations", "State the restrictions before you simplify.",
          "Simplify rational expressions and solve rational equations.",
          "Relations and functions: rational expressions, operations and rational equations.",
          AB("mathematics-20-1", "rational-expressions", "rational-and-radical-equations") + OHS("grade-11", "rational-expressions")),
        U("polynomial-functions", RF, "Polynomial Functions", "The degree sets the end behaviour.",
          "Describe and model with polynomial functions of degree up to 3.",
          "Relations and functions: polynomial functions and regression in context.",
          AB("mathematics-30-2", "polynomial-functions") + OHS("grade-12", "polynomial-functions")),
        U("exponential-and-logarithmic-functions", RF, "Exponential and Logarithmic Functions", "Growth by the same factor each step is exponential.",
          "Model growth and decay and use logarithms to solve exponential equations.",
          "Relations and functions: exponential and logarithmic functions in context.",
          AB("mathematics-30-2", "exponential-functions", "logarithms") + OHS("grade-11", "exponential-functions") + A(10, "growth-and-decay")),
        U("sinusoidal-functions", RF, "Sinusoidal Functions", "Amplitude is half the distance from max to min.",
          "Find the amplitude, period and midline of sinusoidal graphs and models.",
          "Relations and functions: sinusoidal functions and their characteristics.",
          AB("mathematics-30-2", "sinusoidal-functions") + OHS("grade-12", "graphs-of-sinusoidal-functions")),
    ]


def english_30_1():
    RL, RI, V = "Literary Texts", "Informational and Persuasive Texts", "Language and Style"
    return [
        U("narrative-and-point-of-view", RL, "Narrative and Point of View", "An unreliable narrator cannot be fully trusted.",
          "Analyze narrators, structure, tone and theme in fiction.",
          "Reading fiction: narrative point of view, structure, tone and theme.",
          L(12, "narrative-point-of-view-and-unreliable-narrators") + L(10, "structural-shifts", "writers-attitude-and-tone") + L(9, "story-structure", "tone-and-word-choice")),
        U("irony-satire-and-drama", RL, "Irony, Satire and Drama", "Satire mocks a target to criticize it.",
          "Analyze satire, verbal, situational and dramatic irony and character.",
          "Reading literature and drama: satire, irony, paradox and character.",
          L(12, "satire-and-irony") + L(11, "hyperbole-paradox-and-understatement") + L(8, "dramatic-irony", "dialogue-and-character", "verbal-irony-and-puns")
          + L(9, "tone-and-word-choice")
          + UKE(8, "drama-terms", "tone-and-mood") + UKE(9, "advanced-literary-devices")),
        U("poetry", RL, "Poetry and Figurative Language", "Ask what the image makes you feel.",
          "Analyze imagery, figurative language and sound in poetry.",
          "Reading poetry: figurative language, imagery, allusion and sound devices.",
          L(7, "sound-devices-in-poetry", "allusions") + L(9, "euphemism-and-oxymoron") + L(11, "hyperbole-paradox-and-understatement") + L(10, "comparing-writers")
          + UKE(9, "poetic-devices") + UKE(7, "poetic-forms", "figurative-language")),
        U("argument-and-rhetoric", RI, "Argument and Rhetoric", "Judge the evidence before you accept the claim.",
          "Analyze arguments, rhetorical devices and appeals, and evaluate sources.",
          "Reading persuasive and informational texts: argument, rhetoric and source evaluation.",
          L(12, "argument-structure", "advanced-rhetorical-devices", "evaluating-sources") + L(9, "rhetorical-appeals", "logical-fallacies")
          + UKE(9, "rhetorical-devices", "argument-structure") + UKE(8, "persuasive-techniques")),
        U("diction-and-syntax", V, "Diction, Syntax and Vocabulary", "Precise words make precise meaning.",
          "Interpret word choice, sentence structure and academic vocabulary in context.",
          "Language and style: diction, syntax, nuance and academic vocabulary.",
          L(12, "academic-vocabulary") + L(11, "sentence-variety-and-syntax", "latin-and-foreign-phrases") + L(10, "nineteenth-century-vocabulary") + L(9, "nuances-in-word-meaning")
          + UKE(10, "connotations") + UKE(9, "phrases-and-clauses")),
    ]


def english_30_2():
    RL, RI, V = "Literary Texts", "Informational and Persuasive Texts", "Language and Style"
    return [
        U("story-and-character", RL, "Story, Character and Theme", "Characters show who they are through actions.",
          "Analyze plot, character, dialogue and theme in stories.",
          "Reading fiction: plot structure, character and theme.",
          L(9, "story-structure") + L(8, "dialogue-and-character") + L(7, "theme") + L(6, "narrators-point-of-view")
          + L(5, "making-inferences") + L(4, "theme") + L(3, "character-traits-and-feelings")),
        U("tone-irony-and-figurative-language", RL, "Tone, Irony and Figurative Language", "Tone is the writer's attitude.",
          "Recognize tone, irony and figurative language in stories and poems.",
          "Reading literature: tone, irony and figurative language.",
          L(9, "tone-and-word-choice") + L(8, "dramatic-irony", "verbal-irony-and-puns") + L(7, "sound-devices-in-poetry") + L(6, "personification-and-figurative-language")
          + UKE(8, "tone-and-mood") + UKE(7, "figurative-language")),
        U("informational-and-persuasive-texts", RI, "Informational and Persuasive Texts", "Ask what the writer wants you to believe.",
          "Find claims, evidence and persuasive techniques in practical texts.",
          "Reading informational and persuasive texts: claims, evidence and persuasion.",
          L(9, "rhetorical-appeals", "logical-fallacies") + L(8, "relevant-and-irrelevant-evidence", "conflicting-information") + L(7, "evaluating-arguments") + L(10, "spoken-language-features")),
        U("vocabulary-and-word-choice", V, "Vocabulary and Word Choice", "Context and word parts reveal meaning.",
          "Use context, connotation and word forms to understand words.",
          "Language and style: vocabulary in context, connotation and word choice.",
          L(9, "nuances-in-word-meaning", "word-forms-and-suffixes") + L(8, "shades-of-connotation") + L(11, "commonly-confused-words") + L(10, "proofreading-and-accuracy")
          + UKE(10, "connotations") + UKE(7, "greek-and-latin-roots")),
    ]


def biology_30():
    A_, B_, C_, D_ = "Unit A: Nervous and Endocrine Systems", "Unit B: Reproduction and Development", \
        "Unit C: Cell Division, Genetics and Molecular Biology", "Unit D: Population and Community Dynamics"
    return [
        U("nervous-and-endocrine-systems", A_, "Nervous and Endocrine Systems", "Hormones travel in the blood; nerves send signals.",
          "Explain neurons, reflexes, the senses, hormones and homeostasis.",
          "Nervous and endocrine systems: neurons, the brain, senses, hormones and homeostasis.",
          BC(12, "homeostasis-and-the-nervous-and-endocrine-systems") + ON(12, "homeostasis") + AU(12, "homeostasis") + BC(6, "nervous-and-endocrine-systems")),
        U("reproduction-and-development", B_, "Reproduction and Development", "Fertilization joins two haploid gametes.",
          "Describe the reproductive systems, hormones, fertilization and embryonic development.",
          "Reproduction and development: reproductive systems, hormonal control and development.",
          IN(12, "human-reproduction", "reproductive-health") + BC(9, "asexual-and-sexual-reproduction") + BC(6, "excretory-and-reproductive-systems")),
        U("cell-division-and-genetics", C_, "Cell Division and Genetics", "Meiosis halves the chromosome number.",
          "Compare mitosis and meiosis and solve Mendelian and sex-linked crosses.",
          "Cell division and genetics: mitosis, meiosis, Mendelian inheritance and pedigrees.",
          AU(12, "cell-division-and-inheritance") + IN(12, "principles-of-inheritance-and-variation") + ON(11, "genetic-processes") + BC(10, "dna-and-inheritance")),
        U("molecular-genetics", C_, "Molecular Genetics and Biotechnology", "DNA is copied, then read into RNA, then protein.",
          "Explain DNA replication, protein synthesis, mutations and biotechnology.",
          "Molecular biology: DNA structure, replication, protein synthesis, mutation and biotechnology.",
          BC(12, "dna-and-protein-synthesis", "genomics-and-biotechnology") + ON(12, "molecular-genetics") + AU(12, "dna-genes-and-protein-synthesis", "mutations-and-biotechnology")
          + IN(12, "molecular-basis-of-inheritance")),
        U("population-and-community-dynamics", D_, "Population and Community Dynamics", "p² + 2pq + q² = 1.",
          "Use Hardy–Weinberg, population growth and community interactions.",
          "Population and community dynamics: population genetics, growth, interactions and succession.",
          ON(12, "population-dynamics") + AU(12, "evolution-and-population-genetics") + IN(12, "organisms-and-populations", "ecosystem")),
    ]


def chemistry_30():
    A_, B_, C_, D_ = "Unit A: Thermochemical Changes", "Unit B: Electrochemical Changes", "Unit C: Chemical Changes of Organic Compounds", \
        "Unit D: Chemical Equilibrium Focusing on Acid–Base Systems"
    return [
        U("thermochemical-changes", A_, "Thermochemical Changes", "Exothermic reactions release energy.",
          "Calculate enthalpy changes with calorimetry, Hess's law and energy diagrams.",
          "Thermochemical changes: enthalpy, calorimetry, Hess's law and activation energy.",
          BC(11, "reactions-and-energy-changes") + ON(12, "energy-changes-and-rates-of-reaction") + IN(11, "chemical-thermodynamics")),
        U("oxidation-and-reduction", B_, "Oxidation and Reduction", "Oxidation is loss of electrons.",
          "Find oxidation numbers, identify agents and balance redox reactions.",
          "Electrochemical changes: oxidation, reduction, redox tables and balancing.",
          BC(12, "oxidation-and-reduction") + AU(12, "oxidation-and-reduction") + ON(12, "electrochemistry")),
        U("electrochemical-cells", B_, "Electrochemical Cells", "Electrons flow from anode to cathode.",
          "Predict cell potentials and describe voltaic and electrolytic cells.",
          "Electrochemical changes: voltaic and electrolytic cells and standard cell potentials.",
          BC(12, "electrochemical-cells") + AU(12, "electrochemical-cells") + IN(12, "electrochemistry")),
        U("organic-chemistry", C_, "Organic Compounds and Reactions", "The longest carbon chain sets the name.",
          "Name organic compounds and classify addition, substitution and polymer reactions.",
          "Chemical changes of organic compounds: naming, functional groups and organic reactions.",
          BC(11, "organic-chemistry") + ON(12, "organic-chemistry") + AU(12, "organic-chemistry")
          + IN(12, "haloalkanes-and-haloarenes", "alcohols-phenols-and-ethers", "aldehydes-ketones-and-carboxylic-acids") + IN(11, "hydrocarbons")
          + IN(12, "amines")),
        U("chemical-equilibrium", D_, "Chemical Equilibrium", "Le Châtelier: the system shifts to oppose the change.",
          "Write equilibrium expressions, find K and predict shifts.",
          "Chemical equilibrium: equilibrium constants and Le Châtelier's principle.",
          BC(12, "chemical-equilibrium", "solubility-equilibrium") + ON(12, "chemical-systems-and-equilibrium") + AU(12, "chemical-equilibrium")),
        U("acid-base-equilibrium", D_, "Acid–Base Equilibrium", "pH = −log[H₃O⁺].",
          "Calculate pH and pOH, use Ka and Kb and interpret titrations and buffers.",
          "Chemical equilibrium focusing on acid–base systems: Brønsted–Lowry, pH, Ka, titration and buffers.",
          BC(12, "acids-bases-and-ph") + AU(12, "acids-bases-and-ph") + IN(11, "equilibrium") + BC(10, "acids-and-bases") + ON(10, "acids-and-bases")),
    ]


def physics_30():
    A_, B_, C_, D_ = "Unit A: Momentum and Impulse", "Unit B: Forces and Fields", "Unit C: Electromagnetic Radiation", "Unit D: Atomic Physics"
    return [
        U("momentum-and-impulse", A_, "Momentum and Impulse", "Momentum is conserved in a collision.",
          "Use p = mv, impulse and conservation of momentum in one and two dimensions.",
          "Momentum and impulse: momentum, impulse and collisions.",
          BC(12, "momentum-and-impulse") + ON(12, "energy-and-momentum") + IN(11, "laws-of-motion")),
        U("electric-forces-and-fields", B_, "Electric Forces and Fields", "Like charges repel.",
          "Use Coulomb's law, electric fields and potential difference.",
          "Forces and fields: electric charge, Coulomb's law, electric fields and potential.",
          BC(12, "electric-forces-and-fields") + ON(12, "gravitational-electric-and-magnetic-fields") + IN(12, "electric-charges-and-fields", "electrostatic-potential-and-capacitance")),
        U("magnetic-forces-and-induction", B_, "Magnetic Forces and Induction", "A changing magnetic field induces a current.",
          "Find magnetic forces on charges and currents and explain motors and generators.",
          "Forces and fields: magnetic fields, magnetic forces and electromagnetic induction.",
          BC(12, "magnetic-forces-and-induction") + AU(12, "electromagnetism") + IN(12, "moving-charges-and-magnetism", "electromagnetic-induction")),
        U("electromagnetic-radiation", C_, "Electromagnetic Radiation", "All EM waves travel at the speed of light.",
          "Describe the EM spectrum, reflection, refraction, diffraction and the photoelectric effect.",
          "Electromagnetic radiation: the spectrum, optics, interference and the photoelectric effect.",
          ON(12, "the-wave-nature-of-light") + IN(12, "electromagnetic-waves", "wave-optics", "dual-nature-of-radiation-and-matter")),
        U("atomic-and-nuclear-physics", D_, "Atomic and Nuclear Physics", "Half-life is the time for half the nuclei to decay.",
          "Explain atomic models, spectra, radioactive decay and the standard model.",
          "Atomic physics: the atom, spectra, quantum ideas, radioactive decay and the standard model.",
          ON(12, "revolutions-in-modern-physics") + AU(12, "quantum-theory", "the-standard-model") + IN(12, "atoms", "nuclei") + BC(10, "nuclear-energy-and-radiation")),
    ]


def science_30():
    A_, B_, C_, D_ = "Unit A: Living Systems Respond to Their Environment", "Unit B: Chemistry and the Environment", \
        "Unit C: Electromagnetic Energy", "Unit D: Energy and the Environment"
    return [
        U("circulation-and-immunity", A_, "Circulation and Immunity", "Antibodies match specific antigens.",
          "Describe the circulatory system, blood and the immune response.",
          "Living systems: circulatory system, blood, defence against disease and immunity.",
          BC(12, "digestive-respiratory-and-circulatory-systems", "health-disease-and-immunity") + AU(12, "infectious-disease-and-immunity")),
        U("genetics", A_, "Genetics and Inheritance", "Each parent gives one allele.",
          "Solve inheritance problems and explain DNA and mutations.",
          "Living systems: inheritance, DNA, mutations and genetic technologies.",
          BC(10, "dna-and-inheritance", "mutations-and-selection") + AU(12, "cell-division-and-inheritance")),
        U("chemistry-and-the-environment", B_, "Chemistry and the Environment", "Acid deposition forms from SO₂ and NOₓ.",
          "Explain acids and bases, acid deposition and organic pollutants.",
          "Chemistry and the environment: acids, bases, acid deposition and organic compounds.",
          BC(10, "acids-and-bases") + ON(10, "acids-and-bases") + ON(11, "gases-and-atmospheric-chemistry") + BC(11, "organic-chemistry")),
        U("electromagnetic-energy", C_, "Electromagnetic Energy", "Moving charges make magnetic fields.",
          "Explain motors, generators, transformers and the EM spectrum.",
          "Electromagnetic energy: fields, motors, generators, transformers and EM radiation.",
          ON(11, "electricity-and-magnetism") + BC(8, "light-and-electromagnetic-radiation") + BC(12, "magnetic-forces-and-induction")),
        U("energy-and-the-environment", D_, "Energy and the Environment", "Efficiency is useful energy out over energy in.",
          "Compare energy sources, efficiency and the effects of energy use on climate.",
          "Energy and the environment: energy sources, efficiency, climate change and sustainability.",
          ON(11, "energy-and-society") + BC(11, "energy-budget-and-climate-change") + ON(10, "climate-change") + BC(10, "energy-transformations")),
    ]


def USS(path, *s):                   # US social studies units (as they are; tables only, no new variants)
    return [("content", "us/social-studies/" + path, x) for x in s]


def SSU(key, row, src=(), drop=None, n=1200):
    """a Social Studies unit from tools/ab_ss_*.py data (own questions) plus optional US social studies units"""
    import ab_ss
    slug, dom, title, short, kb, ks, std, D = row
    u = U(slug, dom, title, kb, ks, std, list(src), short=short)
    u.update(own="abss_%s:%d" % (key, n), data=D, body=ab_ss.lesson(D), faq=D["faq"], drop=drop, kmax=8)
    return u


def grade_6_social_studies():
    import ab_ss_g6 as M
    R = {r[0]: r for r in M.UNITS}
    return [SSU("g6_rights", R["democracy-rights-and-the-charter"]),
            SSU("g6_gov", R["government-in-alberta"]),
            SSU("g6_hist", R["athens-and-the-iroquois-confederacy"], USS("grade-6", "ancient-greece"),
                drop=r"\bRom(e|an|ans)\b|Caesar|Augustus|Julius|Republic|Senate|consul|patrician|plebeian|Colosseum|Carthage|Byzant")]


def grade_9_social_studies():
    import ab_ss_g9 as M
    R = {r[0]: r for r in M.UNITS}
    return [SSU("g9_fed", R["canadas-federal-political-system"]),
            SSU("g9_just", R["the-charter-and-the-justice-system"]),
            SSU("g9_coll", R["collective-rights-and-immigration"]),
            SSU("g9_econ", R["market-and-mixed-economies"],
                USS("economics", "economic-systems", "scarcity-and-economic-choices", "supply-and-demand", "market-structures"),
                drop=r"AFL|CIO|NLRB|Wagner|Taft|Sherman|Clayton|antitrust|IRS|Social Security|Medicare|401|Roth|Federal|\bstates?\b")]


WH_DROP = r"\bIndia\b|Napoleon's|Haiti|Bolívar|Latin America|Meiji|Opium|Boxer|Scramble for Africa|Berlin Conference|Sepoy|Raj\b"


def _s30(which):
    import ab_ss_30 as M
    return {r[0]: r for r in (M.UNITS_301 if which == 1 else M.UNITS_302)}


def social_studies_30_1():
    R = _s30(1)
    return [SSU("s301_id", R["identity-ideology-and-citizenship"], USS("us-history", "the-civil-rights-movement")),
            SSU("s301_lib", R["classical-liberalism-and-its-challenges"],
                USS("world-history", "enlightenment-and-revolutions", "industrial-revolution-and-imperialism", "the-world-wars"), drop=WH_DROP),
            SSU("s301_via", R["the-viability-of-liberalism"], USS("us-history", "great-depression-and-the-new-deal") + USS("economics", "gdp-inflation-and-fiscal-policy")),
            SSU("s301_cw", R["the-cold-war-and-international-relations"], USS("world-history", "the-cold-war-and-the-modern-world") + USS("us-history", "the-cold-war"))]


def social_studies_30_2():
    R = _s30(2)
    return [SSU("s302_id", R["ideologies-and-identity"], USS("us-history", "the-civil-rights-movement")),
            SSU("s302_lib", R["liberalism-and-its-alternatives"],
                USS("world-history", "enlightenment-and-revolutions", "industrial-revolution-and-imperialism", "the-world-wars"), drop=WH_DROP),
            SSU("s302_prac", R["liberalism-in-practice"], USS("world-history", "the-cold-war-and-the-modern-world") + USS("us-history", "the-cold-war", "great-depression-and-the-new-deal"))]


def units(sect):
    return globals()[sect.replace("-", "_")]()
