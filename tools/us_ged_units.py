# -*- coding: utf-8 -*-
"""Units of the GED practice (us/ged): the GED test's content areas (GED Testing Service Assessment Guide),
sources = this site's US content paths (country/subject/grade/slug)."""

NAME = "GED"
GT = "https://ged.com/about_test/test_subjects/"
SECT = {
    "math": ("Math", GT, "practice in the style of the GED Mathematical Reasoning test, GED Testing Service assessment targets"),
    "reasoning-through-language-arts": ("RLA", GT, "practice in the style of the GED Reasoning Through Language Arts test, GED Testing Service assessment targets"),
    "science": ("Science", GT, "practice in the style of the GED Science test, GED Testing Service assessment targets"),
    "social-studies": ("Social Studies", GT, "practice in the style of the GED Social Studies test, GED Testing Service assessment targets"),
}
ORDER = ["math", "reasoning-through-language-arts", "science", "social-studies"]
BODY_FIX = [(r"\b(?:Grade [1-8]|grades? [1-8]|seventh|eighth|sixth)( |-)graders?\b", "GED test takers"),
            (r"\bIn (?:Grade|grade) [1-8], ", ""), (r"\b(?:Grade|grade) [1-8] ", "")]


def U(slug, dom, title, kb, ks, std, src, short=None, own=None, drop=None, code=None):
    return dict(slug=slug, code=code or dom, dom=dom, title=title, short=short or title[:60],
                kb=kb, ks=ks, std=std, src=src, own=own, drop=drop)


def P(prefix, *slugs):
    return ["%s/%s" % (prefix, s) for s in slugs]


M6, M7, M8, A1, GE = "us/math/grade-6", "us/math/grade-7", "us/math/grade-8", "us/math/algebra-1", "us/math/geometry"


def math():
    Q, AL, GM = "Quantitative Problem Solving", "Algebraic Problem Solving", "Geometry and Measurement"
    return [
        U("number-operations-and-fractions", Q, "Number Operations and Fractions",
          "Order of operations first", "Fractions, decimals, negative numbers, factors and multiples, and multi-step word problems.",
          "Compute with whole numbers, fractions, decimals and integers; order of operations; factors, multiples and absolute value",
          P(M6, "decimal-operations", "divide-fractions-by-fractions", "negative-numbers", "gcf-and-lcm", "exponents-order-of-operations", "absolute-value-and-ordering")
          + P(M7, "adding-and-subtracting-integers", "multiplying-and-dividing-integers", "rational-number-word-problems", "converting-fractions-to-decimals")),
        U("ratios-rates-and-percents", Q, "Ratios, Rates and Percents",
          "Set up the proportion", "Ratios, unit rates, proportions, scale drawings, percent of a number, percent change, tax and interest.",
          "Ratios, rates and unit rates; proportions and scale; percents, percent change, simple interest",
          P(M6, "ratios", "unit-rates", "ratio-tables", "percents", "converting-units-with-ratios")
          + P(M7, "percent-problems", "proportional-relationships", "unit-rates-with-fractions", "scale-drawings")),
        U("exponents-roots-and-scientific-notation", Q, "Exponents, Roots and Scientific Notation",
          "Same base: add exponents", "Exponent rules, square and cube roots, radicals, rational exponents and scientific notation.",
          "Laws of exponents, square and cube roots, simplifying radicals, rational exponents and scientific notation",
          P(M8, "exponent-rules", "scientific-notation", "square-and-cube-roots", "rational-and-irrational-numbers")
          + P(A1, "rational-exponents", "simplifying-radicals")),
        U("expressions-and-polynomials", AL, "Expressions and Polynomials",
          "Combine only like terms", "Writing and evaluating expressions, equivalent expressions, adding and multiplying polynomials, factoring.",
          "Write, evaluate and simplify expressions; add, subtract and multiply polynomials; factor",
          P(M6, "writing-evaluating-expressions", "equivalent-expressions") + P(M7, "simplifying-expressions")
          + P(A1, "polynomial-operations", "factoring-polynomials")),
        U("linear-equations-and-inequalities", AL, "Linear Equations and Inequalities",
          "Do the same to both sides", "One-step, two-step and multi-step equations, inequalities and solving formulas for a variable.",
          "Solve linear equations and inequalities in one variable, compound inequalities and literal equations",
          P(M6, "one-step-equations", "inequalities") + P(M7, "two-step-equations", "two-step-inequalities") + P(M8, "linear-equations")
          + P(A1, "multi-step-equations", "multi-step-and-compound-inequalities", "literal-equations", "absolute-value-equations-and-inequalities")),
        U("slope-and-linear-graphs", AL, "Slope and Linear Graphs",
          "Slope is rise over run", "Slope, slope-intercept and point-slope form, parallel and perpendicular lines and graphs of lines.",
          "Slope as a rate of change; equations of lines in slope-intercept and point-slope form; parallel and perpendicular lines",
          P(M8, "slope", "linear-functions") + P(A1, "forms-of-linear-equations") + P(GE, "slopes-of-parallel-and-perpendicular-lines")),
        U("systems-of-equations", AL, "Systems of Equations",
          "Where the lines meet", "Solving pairs of linear equations by graphing, substitution and elimination, and word problems.",
          "Solve systems of two linear equations and linear inequalities; write systems from word problems",
          P(M8, "systems-of-equations") + P(A1, "systems-of-linear-equations", "systems-of-linear-inequalities")),
        U("quadratic-equations", AL, "Quadratic Equations",
          "Set it equal to zero", "Factoring, the quadratic formula and graphs of quadratic functions with their vertex and zeros.",
          "Solve quadratic equations by factoring and the quadratic formula; graph quadratic functions",
          P(A1, "solving-quadratics-by-factoring", "quadratic-formula-and-completing-the-square", "graphing-quadratic-functions", "factoring-polynomials")),
        U("functions", AL, "Functions",
          "One input, one output", "Function notation, tables and graphs, domain and range, and linear and exponential models.",
          "Identify and evaluate functions; function notation; domain and range; compare linear and exponential functions",
          P(M8, "functions", "linear-functions") + P(A1, "function-notation", "domain-and-range", "exponential-growth-and-decay", "arithmetic-and-geometric-sequences")),
        U("area-and-perimeter", GM, "Area, Perimeter and Circles",
          "Area is square units", "Perimeter and area of rectangles, triangles, polygons and composite shapes, and circles.",
          "Perimeter, circumference and area of polygons, circles and composite figures; using the formula sheet",
          P(M6, "area-of-polygons") + P(M7, "circles-area-and-circumference", "area-surface-area-volume", "scale-drawings")
          + P(GE, "polygons-and-quadrilaterals", "arc-length-and-sector-area")),
        U("volume-and-surface-area", GM, "Volume and Surface Area",
          "Volume is cubic units", "Volume and surface area of prisms, cylinders, pyramids, cones and spheres.",
          "Volume and surface area of rectangular prisms, cylinders, pyramids, cones and spheres",
          P(M6, "surface-area-nets", "volume-fractional-edges") + P(M7, "area-surface-area-volume") + P(M8, "volume-of-cylinders-cones-spheres")
          + P(GE, "volume-of-solids", "cross-sections-and-solids-of-revolution")),
        U("pythagorean-theorem-and-angles", GM, "Pythagorean Theorem and Angles",
          "a² + b² = c²", "The Pythagorean theorem, distance on a grid, angle relationships, similar triangles and transformations.",
          "Pythagorean theorem, distance between points, angles and parallel lines, similar figures and transformations",
          P(M8, "pythagorean-theorem", "distance-on-coordinate-plane", "angle-relationships-parallel-lines", "congruence-and-similarity", "transformations")
          + P(GE, "pythagorean-theorem-and-special-right-triangles", "distance-and-midpoint-formulas", "similar-triangles")),
        U("data-statistics-and-probability", Q, "Data, Statistics and Probability",
          "Mean is the balance point", "Mean, median, mode and range, graphs and tables, scatter plots, and probability of one or more events.",
          "Measures of center and spread; interpret graphs, tables and scatter plots; probability of simple and compound events",
          P(M6, "mean-median-mode-range") + P(M7, "probability", "compound-probability", "comparing-data-distributions", "random-sampling")
          + P(M8, "scatter-plots", "two-way-tables") + P(A1, "box-plots-and-standard-deviation")),
    ]


E4, E5, E6, E7, E8, E9, E11 = ("us/ela/grade-4", "us/ela/grade-5", "us/ela/grade-6", "us/ela/grade-7", "us/ela/grade-8",
                               "us/ela/grades-9-10", "us/ela/grades-11-12")


def reasoning_through_language_arts():
    LC, RD = "Language Conventions", "Reading for Meaning"
    return [
        U("sentence-structure", LC, "Sentence Structure",
          "Every sentence needs a subject and a verb", "Fragments and run-ons, combining sentences, modifiers, parallel structure and clauses.",
          "Edit to correct sentence fragments, run-ons, comma splices, misplaced modifiers and faulty parallelism; combine sentences",
          P(E4, "fragments-and-run-ons") + P(E6, "combining-sentences") + P(E7, "misplaced-and-dangling-modifiers", "simple-compound-and-complex-sentences", "phrases-and-clauses")
          + P(E9, "parallel-structure", "noun-relative-and-adverbial-clauses", "types-of-phrases") + P(E11, "sentence-variety-and-syntax")),
        U("grammar-and-usage", LC, "Grammar and Usage",
          "Keep the verb and pronoun consistent", "Verb tense and mood, subject-verb agreement, pronoun case and reference, and active and passive voice.",
          "Edit to correct subject-verb agreement, pronoun use, verb tense and mood, and shifts in voice",
          P(E5, "verb-tense-shifts", "perfect-verb-tenses") + P(E6, "pronoun-case", "pronoun-shifts-and-vague-pronouns")
          + P(E8, "active-and-passive-voice", "verb-moods", "shifts-in-voice-and-mood", "verbals") + P(E4, "progressive-verb-tenses", "modal-auxiliaries")),
        U("punctuation-and-capitalization", LC, "Punctuation and Capitalization",
          "Commas, semicolons, apostrophes", "Commas, semicolons and colons, apostrophes, quotation marks, dashes, titles and capital letters.",
          "Edit to correct punctuation (commas, semicolons, colons, apostrophes, quotation marks) and capitalization",
          P(E4, "capitalization", "commas-and-quotation-marks") + P(E5, "commas-in-a-series-and-after-introductions", "punctuating-titles")
          + P(E6, "commas-parentheses-and-dashes") + P(E7, "coordinate-adjectives") + P(E8, "ellipses-and-dashes")
          + P(E9, "semicolons-and-conjunctive-adverbs", "colons") + P(E11, "hyphenation")),
        U("word-choice-and-usage", LC, "Word Choice and Usage",
          "Pick the word the sentence needs", "Commonly confused words, spelling, concise and formal language, and words in context.",
          "Edit to correct commonly confused words, spelling and usage; choose precise and concise language",
          P(E4, "commonly-confused-words") + P(E7, "commonly-misspelled-words", "concise-language") + P(E11, "commonly-confused-words", "contested-usage", "academic-vocabulary")
          + P(E9, "word-forms-and-suffixes")),
        U("vocabulary-and-tone", RD, "Vocabulary, Tone and Figurative Language",
          "Context tells you the meaning", "Meaning in context, connotation, tone, figurative language, irony and roots.",
          "Determine the meaning of words in context; analyze connotation, tone and figurative language",
          P(E6, "connotation-and-denotation", "word-relationships-and-analogies") + P(E8, "shades-of-connotation", "verbal-irony-and-puns", "greek-and-latin-roots")
          + P(E9, "tone-and-word-choice", "nuances-in-word-meaning", "euphemism-and-oxymoron") + P(E11, "hyperbole-paradox-and-understatement")),
        U("main-idea-and-details", RD, "Main Idea, Details and Inferences",
          "The main idea is what the details share", "Central idea, supporting details, summaries, inferences and text structure.",
          "Determine central ideas, summarize, draw inferences and analyze how details and structure support the main idea",
          P(E6, "central-idea") + P(E5, "summarizing", "making-inferences") + P(E4, "text-structure", "firsthand-and-secondhand-accounts")
          + P(E8, "conflicting-information")),
        U("arguments-and-evidence", RD, "Arguments and Evidence",
          "A claim needs relevant evidence", "Claims and evidence, relevant and irrelevant support, rhetorical appeals, fallacies and evaluating sources.",
          "Analyze arguments: identify claims and evidence, judge relevance and sufficiency, recognize appeals and faulty reasoning",
          P(E6, "claims-and-evidence") + P(E7, "evaluating-arguments", "authors-point-of-view") + P(E8, "relevant-and-irrelevant-evidence")
          + P(E9, "rhetorical-appeals", "logical-fallacies") + P(E11, "argument-structure", "evaluating-sources", "advanced-rhetorical-devices")),
        U("literary-texts", RD, "Reading Literary Texts",
          "Character, conflict, theme", "Theme, character and dialogue, point of view, irony and story structure in fiction.",
          "Analyze theme, characters, point of view, irony and plot structure in literary texts",
          P(E7, "theme") + P(E6, "narrators-point-of-view") + P(E8, "dialogue-and-character", "dramatic-irony") + P(E9, "story-structure")
          + P(E11, "narrative-point-of-view-and-unreliable-narrators", "satire-and-irony") + P(E4, "theme")),
    ]


S6, S7, S8 = "us/science/grade-6", "us/science/grade-7", "us/science/grade-8"
SB, SC, SP, SE = "us/science/biology", "us/science/chemistry", "us/science/physics", "us/science/earth-and-space-science"


def science():
    L, PH, ES = "Life Science", "Physical Science", "Earth and Space Science"
    return [
        U("human-body-and-health", L, "Human Body and Health",
          "Body systems work together", "Body systems, homeostasis, the nervous system, nutrition and disease.",
          "Human body systems, homeostasis, nutrition and health, disease and pathogens",
          P(S6, "body-systems", "senses-and-the-nervous-system") + P(SB, "homeostasis-and-feedback", "levels-of-organization")),
        U("cells-and-energy-in-living-things", L, "Cells and Energy in Living Things",
          "Plants make food, all cells use it", "Cell structure, photosynthesis and cellular respiration, and how cells divide.",
          "Cell structures and functions, photosynthesis, cellular respiration, cell division",
          P(S6, "cells-and-cell-theory", "parts-of-a-cell") + P(S7, "photosynthesis", "cellular-respiration")
          + P(SB, "photosynthesis", "cellular-respiration", "cell-division-and-differentiation", "carbon-and-macromolecules")),
        U("heredity-and-genetics", L, "Heredity and Genetics",
          "Genes come in pairs", "DNA and genes, Punnett squares, dominant and recessive traits, mutations and meiosis.",
          "DNA, genes and chromosomes; Punnett squares and probability; mutations; meiosis",
          P(S8, "genes-and-mutations", "asexual-and-sexual-reproduction") + P(SB, "dna-and-protein-synthesis", "punnett-squares-and-heredity", "meiosis-and-genetic-variation")),
        U("ecosystems-and-evolution", L, "Ecosystems and Evolution",
          "Energy flows, matter cycles", "Food webs, energy pyramids, populations, natural selection and evidence for evolution.",
          "Ecosystems, food webs and energy flow, carrying capacity, natural selection, adaptation and common ancestry",
          P(S7, "interactions-in-ecosystems", "cycling-of-matter-and-energy-flow", "ecosystem-changes", "resources-and-populations")
          + P(S8, "natural-selection", "fossil-record") + P(SB, "energy-flow-and-matter-cycling", "populations-and-carrying-capacity", "natural-selection-and-adaptation")),
        U("chemical-interactions", PH, "Chemical Interactions",
          "Atoms are rearranged, not lost", "Atoms and molecules, states of matter, chemical reactions, balancing equations and solutions.",
          "Structure of matter, physical and chemical properties and changes, chemical equations, solutions",
          P(S6, "particles-and-states-of-matter") + P(S7, "atoms-and-molecules", "properties-and-chemical-reactions", "conservation-of-atoms")
          + P(SC, "types-of-chemical-reactions", "balancing-chemical-equations", "periodic-table-and-trends")),
        U("energy-and-waves", PH, "Energy and Waves",
          "Energy changes form", "Kinetic and potential energy, heat transfer, energy conversion and waves.",
          "Types of energy, conservation of energy, heat transfer, waves and the electromagnetic spectrum",
          P(S6, "thermal-energy-and-temperature") + P(S8, "kinetic-energy", "potential-energy", "energy-transfer-and-motion", "wave-properties", "light-and-sound-waves")
          + P(SP, "conservation-of-energy", "energy-conversion-and-efficiency", "wave-properties")),
        U("forces-and-motion", PH, "Forces and Motion",
          "Net force changes motion", "Speed and acceleration, Newton’s laws, momentum, gravity and work.",
          "Speed, velocity and acceleration; Newton’s laws; momentum; gravity; work and simple machines",
          P(S8, "forces-and-motion", "newtons-third-law", "gravity-and-mass") + P(SP, "motion-and-kinematics", "newtons-laws-and-net-force", "momentum-and-collisions")),
        U("earth-and-space-systems", ES, "Earth and Space Systems",
          "Earth’s systems interact", "Plate tectonics, the rock and water cycles, weather and climate, natural hazards and the solar system.",
          "Earth’s interior and plate tectonics, cycles, weather and climate, natural hazards and resources, Earth and the solar system",
          P(S6, "the-water-cycle", "air-masses-and-weather") + P(S7, "plate-tectonics", "the-rock-cycle", "natural-resources")
          + P(S8, "earth-moon-sun-system", "forecasting-natural-hazards", "scale-of-the-solar-system") + P(SE, "plate-tectonics-and-crust-age")),
    ]


SG, SH, SW, SY, SE5, S8H = ("us/social-studies/us-government", "us/social-studies/us-history", "us/social-studies/world-geography",
                            "us/social-studies/economics", "us/social-studies/grade-5", "us/social-studies/grade-8")


def _own():
    import us_adult_own, us_civics
    d = dict(us_adult_own.MAKERS)
    d.update(us_civics.MAKERS)
    return d


OWN = _own()


def social_studies():
    C, H, EC, GW = "Civics and Government", "United States History", "Economics", "Geography and the World"
    return [
        U("foundations-of-american-democracy", C, "Foundations of American Democracy",
          "Power comes from the people", "Types of government, the ideas behind the Constitution, and its key principles.",
          "Types of modern and historic governments; principles of American constitutional democracy",
          P(SG, "foundations-of-american-government", "principles-of-the-constitution", "federalism") + P(SE5, "the-constitution"),
          own=[(260, "civ_principles"), (60, "ss_docs"), (60, "ss_powers"), (40, "civ_found"), (40, "ss_reason"), (40, "ss_chrono"), (70, "ss_amend"), (80, "ss_cases")]),
        U("structure-of-american-government", C, "Structure of American Government",
          "Three branches check each other", "Congress, the president and the courts, checks and balances, and federal and state powers.",
          "Structure and design of the federal government; the legislative, executive and judicial branches; federalism",
          P(SG, "congress-and-the-legislative-branch", "the-presidency-and-the-executive-branch", "the-courts-and-the-judicial-branch", "federalism")
          + ["us/social-studies/grade-4/three-branches-of-government"],
          own=[(60, "civ_system"), (60, "ss_powers"), (250, "civ_principles"), (200, "ss_data"), (40, "ss_docs"), (40, "ss_reason")]),
        U("rights-and-civic-participation", C, "Rights and Civic Participation",
          "Rights come with responsibilities", "The Bill of Rights and later amendments, civil rights, elections and political parties.",
          "Individual rights and civic responsibilities; amendments; political parties, campaigns and elections",
          P(SG, "the-bill-of-rights-and-amendments", "civil-liberties-and-civil-rights", "elections-parties-and-voting", "citizenship-and-civic-participation"),
          own=[(70, "ss_amend"), (280, "ss_cases"), (40, "civ_rights"), (150, "civ_principles"), (100, "ss_data"), (40, "ss_reason")]),
        U("us-history-to-1877", H, "U.S. History to 1877",
          "Revolution, Constitution, Union", "Colonial America, the Revolution, the early republic, westward expansion and the Civil War.",
          "Key historical documents; Revolutionary and early republic periods; the Civil War and Reconstruction",
          P(SH, "colonial-america-and-the-revolution", "the-constitution-and-the-early-republic", "westward-expansion-and-reform", "civil-war-and-reconstruction")
          + P(S8H, "the-early-republic", "sectionalism-and-slavery", "the-civil-war") + P(SE5, "road-to-revolution", "american-revolution"),
          own=[(80, "ss_chrono"), (40, "ss_docs"), (40, "civ_history")]),
        U("us-history-since-1877", H, "U.S. History since 1877",
          "Industry, world wars, civil rights", "Industrialization, the Progressive Era, the world wars, the Depression, the Cold War and civil rights.",
          "Industrialization and reform; World War I and II; the Great Depression; the Cold War; the civil rights movement",
          P(SH, "industrialization-and-immigration", "progressive-era-and-imperialism", "world-war-i-and-the-1920s", "great-depression-and-the-new-deal",
            "world-war-ii", "the-cold-war", "the-civil-rights-movement", "modern-america"),
          own=[(80, "ss_chrono"), (40, "ss_reason"), (40, "civ_history")]),
        U("economics", EC, "Economics",
          "Every choice has a cost", "Supply and demand, markets, money and the Federal Reserve, GDP, inflation and personal finance.",
          "Key economic events; scarcity and choice; markets, supply and demand; money, banking and fiscal policy",
          P(SY, "scarcity-and-economic-choices", "supply-and-demand", "market-structures", "money-banking-and-the-federal-reserve",
            "gdp-inflation-and-fiscal-policy", "economic-systems", "business-and-labor", "personal-finance")),
        U("geography-and-the-world", GW, "Geography and the World",
          "Place shapes how people live", "Maps and geographic tools, landforms and climate, population and migration, and world regions.",
          "Development of classical civilizations; relationships between environment and societal development; borders; human migration",
          P(SW, "maps-and-geographic-tools", "physical-geography-and-landforms", "climate-and-biomes", "population-and-migration",
            "resources-and-economic-geography", "culture-and-political-geography"),
          own=[(200, "ss_data"), (40, "civ_symbols")]),
    ]


def units(area):
    return {"math": math, "reasoning-through-language-arts": reasoning_through_language_arts,
            "science": science, "social-studies": social_studies}[area]()
