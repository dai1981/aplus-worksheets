# -*- coding: utf-8 -*-
"""Units of the Ontario EQAO practice (tools/ca_eqao.py)."""
EQ = "https://www.eqao.com/the-assessments/"
SECT = {
    "grade-3-reading": ("Grade 3 Reading", EQ + "primary-division/",
                        "EQAO Assessment of Reading, Writing and Mathematics, Primary Division (Grade 3), based on The Ontario Curriculum, Grades 1–8: Language, 2023"),
    "grade-3-writing": ("Grade 3 Writing", EQ + "primary-division/",
                        "EQAO Assessment of Reading, Writing and Mathematics, Primary Division (Grade 3), based on The Ontario Curriculum, Grades 1–8: Language, 2023"),
    "grade-3-mathematics": ("Grade 3 Mathematics", EQ + "primary-division/",
                            "EQAO Assessment of Reading, Writing and Mathematics, Primary Division (Grade 3), based on The Ontario Curriculum, Grades 1–8: Mathematics, 2020"),
    "grade-6-reading": ("Grade 6 Reading", EQ + "junior-division/",
                        "EQAO Assessment of Reading, Writing and Mathematics, Junior Division (Grade 6), based on The Ontario Curriculum, Grades 1–8: Language, 2023"),
    "grade-6-writing": ("Grade 6 Writing", EQ + "junior-division/",
                        "EQAO Assessment of Reading, Writing and Mathematics, Junior Division (Grade 6), based on The Ontario Curriculum, Grades 1–8: Language, 2023"),
    "grade-6-mathematics": ("Grade 6 Mathematics", EQ + "junior-division/",
                            "EQAO Assessment of Reading, Writing and Mathematics, Junior Division (Grade 6), based on The Ontario Curriculum, Grades 1–8: Mathematics, 2020"),
    "grade-9-mathematics": ("Grade 9 Mathematics", EQ + "grade-9-math/",
                            "EQAO Grade 9 Assessment of Mathematics, based on The Ontario Curriculum: Mathematics, Grade 9 (MTH1W), 2021"),
    "osslt": ("OSSLT", EQ + "osslt/",
              "Ontario Secondary School Literacy Test (OSSLT), administered by EQAO in Grade 10, based on the reading and writing expectations of the Ontario curriculum up to Grade 9"),
}
ORDER = list(SECT)


def label(sect):
    return "OSSLT" if sect == "osslt" else "EQAO " + SECT[sect][0]


def subject(sect):
    return "eqao"


def U(slug, dom, title, kb, ks, std, src, short=None):
    return dict(slug=slug, dom=dom, title=title, short=short or title, kb=kb, ks=ks, std=std, src=src)


def _x(path, *s):
    import ca_eqao
    return ca_eqao.X(path, *s)


def M(g, *s):                       # Ontario math (the unit and new variants)
    return _x("ca-on/math/grade-%d" % g, *s)


def B(g, *s):                       # BC math
    return _x("ca-bc/math/grade-%d" % g, *s)


def US(g, *s):                      # US math (grade number or "algebra-1")
    return _x("us/math/" + (g if isinstance(g, str) else "grade-%d" % g), *s)


def A(y, *s):                       # Australian maths
    return _x("au/maths/year-%d" % y, *s)


def H(*s):                          # Ontario Grade 9 (caon_hsm.py)
    return [x for slug in s for x in (("content", "ca-on/math/grade-9", slug), ("caon-hsm", "grade-9", slug))]


def L(g, *s):
    return [("caon-lang", "grade-%d" % g, x) for x in s]


def grade_3_mathematics():
    N, A_, D, S, F = "Number", "Algebra", "Data", "Spatial Sense", "Financial Literacy"
    return [
        U("numbers-to-1000", N, "Numbers to 1000", "Each digit's value depends on its place.",
          "Read, write, compare and order numbers to 1000 and round them to the nearest 10 or 100.",
          "Number sense: whole numbers to 1000, place value, comparing, ordering and rounding.",
          M(3, "numbers-to-1000", "rounding-and-estimating") + M(2, "numbers-to-200", "counting-to-200", "odd-and-even-numbers") + B(3, "numbers-to-1000")
          + US(3, "rounding") + US(2, "place-value", "compare-three-digit-numbers", "skip-counting", "odd-and-even") + A(2, "place-value-to-1000")),
        U("addition-and-subtraction", N, "Addition and Subtraction", "Line up the places, then regroup when you need to.",
          "Add and subtract whole numbers to 1000 with mental math, number lines and the standard method.",
          "Operations: adding and subtracting whole numbers up to 1000 and solving word problems.",
          M(3, "adding-and-subtracting-to-1000") + M(2, "adding-and-subtracting-to-100", "addition-and-subtraction-facts-to-20") + B(3, "adding-and-subtracting-to-1000")
          + US(3, "add-subtract-within-1000", "two-step-word-problems") + US(2, "add-subtract-within-1000", "add-subtract-within-100", "word-problems-within-100")
          + A(3, "adding-and-subtracting", "mental-strategies-and-number-sentences")),
        U("multiplication-and-division", N, "Multiplication and Division", "Multiplication is equal groups; division shares them out.",
          "Use equal groups, arrays and multiplication facts to multiply and divide.",
          "Operations: the meaning of multiplication and division, facts and word problems.",
          M(3, "multiplication-facts-for-2-5-and-10", "multiplication-and-division") + M(2, "equal-groups-and-sharing") + B(3, "multiplication-and-division")
          + US(3, "multiplication-facts", "division-facts", "properties-of-multiplication", "multiply-by-multiples-of-10") + US(2, "arrays-repeated-addition")
          + A(3, "multiplication-facts-3-4-5-and-10", "multiplying-and-dividing")),
        U("fractions", N, "Fractions and Fair Shares", "A fraction names equal parts of one whole.",
          "Name halves, thirds, fourths and more, and share things fairly into equal parts.",
          "Fractions: fair shares, unit fractions and comparing fractions of a whole or a set.",
          M(3, "fractions-and-fair-shares") + M(2, "fractions-and-fair-shares") + B(3, "fractions") + US(3, "fractions", "partition-shapes")
          + US(2, "halves-thirds-fourths") + A(3, "fractions")),
        U("patterns-and-equations", A_, "Patterns and Equations", "Find the rule, then use it to find what comes next.",
          "Extend growing and repeating patterns and find missing numbers in equations.",
          "Algebra: patterns, equality and finding the unknown in simple equations.",
          M(3, "patterns", "equations-and-equivalence") + M(2, "patterns", "equality-and-missing-numbers") + B(3, "one-step-equations", "increasing-and-decreasing-patterns")
          + A(2, "number-patterns")),
        U("data-and-probability", D, "Data and Probability", "Read the scale before you read the graph.",
          "Read and make bar graphs, pictographs and tables, and describe how likely an event is.",
          "Data: collecting, organizing and reading data, and describing likelihood.",
          M(3, "data-and-graphs", "probability") + M(2, "data-and-graphs", "probability") + B(3, "bar-graphs-and-pictographs", "likelihood-of-simulated-events")
          + US(3, "picture-and-bar-graphs") + A(3, "data-and-graphs", "chance")),
        U("shapes-and-location", S, "Shapes, Objects and Location", "Count sides, faces and vertices to name a shape.",
          "Sort 2D shapes and 3D objects by their properties and describe position and movement on grids.",
          "Spatial sense: geometric properties of shapes and objects, location and movement.",
          M(3, "2d-shapes-and-3d-objects", "location-and-movement") + M(2, "2d-shapes-and-symmetry", "maps-and-directions") + B(3, "3d-objects")
          + US(3, "quadrilaterals") + US(2, "shapes-and-attributes") + A(3, "3d-objects", "maps-and-locations", "angles-as-turns")),
        U("measurement", S, "Length, Mass, Capacity, Area and Time", "Choose the unit that fits what you measure.",
          "Measure length, perimeter, mass, capacity and area, and tell time and elapsed time.",
          "Spatial sense: measuring length, perimeter, mass, capacity, area and time.",
          M(3, "length-and-perimeter", "mass-and-capacity", "area", "telling-time") + M(2, "measuring-length", "time") + B(3, "measuring-length-mass-and-capacity", "time")
          + US(3, "area", "perimeter", "telling-time") + A(3, "measuring-length-mass-and-capacity", "telling-the-time")),
        U("money", F, "Money and Making Change", "Count the largest coins and bills first.",
          "Count Canadian coins and bills, add amounts and make change.",
          "Financial literacy: the value of Canadian coins and bills, adding amounts and making change.",
          M(3, "money-and-making-change") + M(2, "money") + M(4, "money-and-financial-literacy") + B(3, "money-to-100-dollars")),
    ]


def grade_6_mathematics():
    N, A_, D, S, F = "Number", "Algebra", "Data", "Spatial Sense", "Financial Literacy"
    return [
        U("whole-numbers-and-decimals", N, "Whole Numbers and Decimals", "Each place is ten times the place to its right.",
          "Read, compare, order and round whole numbers to one million and decimals to thousandths.",
          "Number sense: whole numbers and decimals, place value, comparing, ordering and rounding.",
          M(6, "large-numbers-and-decimals") + M(5, "numbers-to-100000", "decimals-to-hundredths") + B(6, "thousandths-to-billions")
          + B(5, "numbers-to-1000000", "decimals-to-thousandths") + US(5, "decimal-place-value-rounding")),
        U("fractions-decimals-and-percents", N, "Fractions, Decimals and Percents", "Fractions, decimals and percents can name the same amount.",
          "Convert between fractions, decimals and percents, and compare and order them.",
          "Number sense: equivalent fractions, mixed numbers, decimals and percents.",
          M(6, "fractions-decimals-and-percents") + M(5, "fractions-decimals-and-percents", "equivalent-fractions-and-mixed-numbers")
          + M(7, "comparing-fractions-and-decimals") + B(6, "improper-fractions-and-mixed-numbers") + B(5, "equivalent-fractions") + A(6, "comparing-and-ordering-fractions")),
        U("operations-with-fractions", N, "Operations with Fractions", "Use a common denominator to add or subtract fractions.",
          "Add, subtract, multiply and divide fractions and solve word problems with them.",
          "Operations: adding and subtracting fractions, and multiplying and dividing with fractions.",
          M(6, "adding-and-subtracting-fractions", "multiplying-and-dividing-with-fractions") + M(5, "multiplying-and-dividing-with-unit-fractions")
          + US(5, "add-subtract-fractions-unlike", "multiply-fractions", "divide-fractions") + US(6, "divide-fractions-by-fractions") + A(6, "adding-and-subtracting-fractions")),
        U("operations-with-decimals", N, "Operations with Decimals", "Line up the decimal points to add or subtract.",
          "Add, subtract, multiply and divide decimal numbers and estimate to check answers.",
          "Operations: the four operations with whole numbers and decimals.",
          M(6, "adding-and-subtracting-decimals", "multiplying-and-dividing-decimals") + M(5, "adding-and-subtracting-whole-numbers-and-decimals")
          + B(6, "multiplying-and-dividing-decimals") + US(5, "add-subtract-decimals", "multiply-divide-decimals") + US(6, "decimal-operations")
          + A(6, "adding-and-subtracting-decimals", "multiplying-and-dividing-decimals-by-powers-of-10")),
        U("integers-factors-and-primes", N, "Integers, Factors and Primes", "A prime number has exactly two factors.",
          "Compare and order integers, and find factors, multiples, primes and divisibility rules.",
          "Number sense: integers on a number line, factors, prime and composite numbers.",
          M(6, "integers", "factors-primes-and-divisibility") + B(6, "gcf-and-lcm") + US(6, "gcf-and-lcm", "negative-numbers", "absolute-value-and-ordering")
          + A(6, "integers-and-negative-numbers", "prime-composite-and-square-numbers")),
        U("ratios-rates-and-percents", N, "Ratios, Rates and Percents", "A rate compares two quantities with different units.",
          "Write ratios and rates, find unit rates and solve percent problems.",
          "Proportional reasoning: ratios, rates, unit rates and percents.",
          M(6, "ratios-rates-and-percents") + M(5, "ratios-and-rates") + B(6, "ratios") + US(6, "ratios", "unit-rates", "ratio-tables", "percents") + A(6, "percentages-of-quantities")),
        U("patterns-expressions-and-equations", A_, "Patterns, Expressions and Equations", "Whatever you do to one side, do to the other.",
          "Describe patterns with rules, evaluate expressions and solve equations and inequalities.",
          "Algebra: patterns, variables, expressions, equations and inequalities.",
          M(6, "patterns-and-expressions", "equations-and-inequalities") + M(5, "patterns", "expressions-equations-and-inequalities")
          + B(6, "one-step-equations", "patterns-tables-and-graphs", "order-of-operations") + US(6, "one-step-equations", "writing-evaluating-expressions", "inequalities")
          + A(6, "number-patterns", "order-of-operations-and-equations")),
        U("data-and-probability", D, "Data and Probability", "Mean, median and mode describe the centre of data.",
          "Read and make graphs, find mean, median and mode, and find probabilities.",
          "Data: collecting and displaying data, measures of central tendency and probability.",
          M(6, "data-and-graphs", "probability") + M(5, "data-and-graphs", "probability") + B(6, "line-graphs", "probability")
          + US(6, "mean-median-mode-range") + A(6, "interpreting-data", "probability")),
        U("geometry-and-transformations", S, "Geometry and Transformations", "A translation slides; a reflection flips; a rotation turns.",
          "Use the Cartesian plane, transformations, angles and the properties of quadrilaterals.",
          "Spatial sense: angles, quadrilaterals, congruence, the Cartesian plane and transformations.",
          M(6, "cartesian-plane-and-transformations", "quadrilaterals-and-congruence", "measuring-angles") + M(5, "coordinates-and-transformations", "triangles-and-congruence")
          + B(6, "angles", "triangles", "combinations-of-transformations") + US(6, "coordinate-plane-four-quadrants")
          + A(6, "angles-on-a-line-and-at-a-point", "cartesian-plane-four-quadrants", "transformations-and-tessellations")),
        U("measurement", S, "Area, Volume, Metric Units and Time", "Area of a triangle is half of base times height.",
          "Find area and volume, convert metric units and work with time.",
          "Spatial sense: area of polygons, volume, metric conversions and time.",
          M(6, "area-of-polygons", "metric-units-and-time") + M(5, "area-of-parallelograms-and-triangles", "metric-conversions")
          + B(6, "area-of-triangles-parallelograms-and-trapezoids", "perimeter-of-complex-shapes")
          + US(6, "area-of-polygons", "volume-fractional-edges", "surface-area-nets") + A(6, "converting-metric-units", "area-of-rectangles", "prisms-and-cross-sections")),
        U("financial-literacy", F, "Financial Literacy", "Compare unit prices to find the better buy.",
          "Plan budgets, compare prices, and calculate tax, discounts and simple interest.",
          "Financial literacy: budgets, best buys, sales tax (HST 13%), discounts and simple interest.",
          M(6, "financial-literacy") + M(5, "financial-literacy") + M(7, "exchange-rates-and-interest") + M(4, "money-and-financial-literacy")
          + B(6, "budgeting-and-consumer-math", "percents-and-discounts") + A(6, "estimation-and-financial-problems")),
    ]


def grade_9_mathematics():
    N, A_, D, G, F = "Number", "Algebra", "Data", "Geometry and Measurement", "Financial Literacy"
    return [
        U("exponents-and-real-numbers", N, "Exponents and Real Numbers", "Multiply powers with the same base: add the exponents.",
          "Use exponent laws, square roots, scientific notation and the order of operations.",
          "Number: powers and exponent laws, square roots, scientific notation and rational numbers.",
          H("exponent-laws") + M(8, "scientific-notation", "square-roots-and-real-numbers", "order-of-operations-with-rational-numbers")
          + B(9, "exponent-laws", "operations-with-rational-numbers") + B(8, "squares-cubes-and-roots") + US(8, "exponent-rules", "scientific-notation", "square-and-cube-roots")),
        U("algebraic-expressions", A_, "Algebraic Expressions", "Only like terms can be combined.",
          "Simplify, expand and evaluate algebraic expressions.",
          "Algebra: like terms, the distributive property and evaluating expressions.",
          H("simplifying-algebraic-expressions") + M(8, "expressions-and-binomials") + B(9, "adding-and-subtracting-polynomials", "multiplying-and-dividing-polynomials")
          + B(8, "expressions-and-substitution") + US(7, "simplifying-expressions") + US("algebra-1", "polynomial-operations")),
        U("linear-equations-and-formulas", A_, "Linear Equations and Formulas", "Undo the operations in reverse order.",
          "Solve linear equations and inequalities and rearrange formulas for a variable.",
          "Algebra: solving linear equations and inequalities and rearranging formulas.",
          H("solving-linear-equations", "rearranging-formulas") + M(8, "equations-and-inequalities") + B(9, "linear-equations") + B(8, "two-step-equations")
          + US(8, "linear-equations") + US(7, "two-step-equations", "two-step-inequalities") + US("algebra-1", "multi-step-equations", "literal-equations")),
        U("linear-relations-and-slope", A_, "Linear Relations and Slope", "Slope is the rise over the run.",
          "Find slope and rate of change, and write, graph and compare linear relations.",
          "Algebra: linear relations, slope, rate of change and their graphs and equations.",
          H("linear-relations", "slope-and-rate-of-change") + M(8, "linear-relations") + B(9, "linear-relations-and-graphs") + B(8, "linear-relations")
          + US(8, "slope", "linear-functions") + US("algebra-1", "forms-of-linear-equations")),
        U("proportional-reasoning", N, "Proportional Reasoning and Percents", "A proportion says two ratios are equal.",
          "Solve problems with ratios, rates, proportions, scale and percents.",
          "Number: proportional relationships, scale drawings and percents.",
          M(8, "proportional-relationships", "scale-drawings", "percents") + B(8, "proportional-reasoning", "percents-less-than-1-and-greater-than-100")
          + US(7, "proportional-relationships", "percent-problems", "scale-drawings")),
        U("data-and-lines-of-best-fit", D, "Data and Lines of Best Fit", "A line of best fit shows the trend, not every point.",
          "Read scatter plots, describe correlation and use lines of best fit to predict.",
          "Data: scatter plots, correlation, lines of best fit and probability.",
          H("scatter-plots-and-lines-of-best-fit") + M(8, "scatter-plots-and-data", "probability-venn-and-tree-diagrams") + B(8, "central-tendency", "probability-of-two-independent-events")
          + US(8, "scatter-plots", "two-way-tables") + US(7, "compound-probability")),
        U("angles-and-triangles", G, "Angles and Triangles", "Angles in a triangle add to 180°.",
          "Use angle properties of lines, triangles and polygons and the Pythagorean theorem.",
          "Geometry: angle relationships, polygons and the Pythagorean theorem.",
          H("angle-properties") + M(8, "angle-properties", "pythagorean-theorem") + B(8, "pythagorean-theorem") + US(8, "pythagorean-theorem", "angle-relationships-parallel-lines")
          + US(7, "angle-relationships")),
        U("area-and-volume", G, "Area, Surface Area and Volume", "Volume of a prism is base area times height.",
          "Find the area of composite shapes and the volume of prisms, cylinders, cones and spheres.",
          "Measurement: composite area, surface area and volume.",
          H("volume-of-prisms-cylinders-cones-and-spheres") + M(8, "composite-area-and-volume") + B(8, "surface-area-and-volume")
          + US(8, "volume-of-cylinders-cones-spheres") + US(7, "area-surface-area-volume", "circles-area-and-circumference")),
        U("interest-and-credit", F, "Interest, Credit and Budgets", "Compound interest earns interest on interest.",
          "Calculate simple and compound interest and compare credit, saving and spending options.",
          "Financial literacy: simple and compound interest, credit, and making financial decisions.",
          H("simple-and-compound-interest") + M(8, "interest-and-credit") + M(7, "exchange-rates-and-interest") + B(9, "budgets-and-transactions") + B(8, "best-buys")),
    ]


R_, W_ = "Reading", "Writing"


def grade_3_reading():
    return [
        U("main-idea-and-details", R_, "Main Idea, Details and Text Features", "The main idea is what most of the text is about.",
          "Find the main idea and key details, and use headings, captions and diagrams.",
          "Reading for meaning: main idea, supporting details and text features in informational texts.",
          L(3, "main-idea-and-details", "text-features") + L(2, "main-topic")),
        U("characters-and-lessons", R_, "Characters, Lessons and Point of View", "Use what a character says and does to understand them.",
          "Describe characters' traits and feelings, find the lesson of a story and tell who is telling it.",
          "Reading for meaning: characters, the central message of fables and folktales, and point of view.",
          L(3, "character-traits-and-feelings", "fables-folktales-and-central-message", "point-of-view") + L(2, "fables-and-lessons")),
        U("sequence-and-cause-and-effect", R_, "Sequence and Cause and Effect", "Signal words show how ideas connect.",
          "Put events in order and find what happened and why.",
          "Reading for meaning: order of events and cause-and-effect relationships.",
          L(3, "sequence", "cause-and-effect")),
        U("vocabulary-in-context", R_, "Vocabulary in Context", "Clues around a word help you find its meaning.",
          "Use context clues, shades of meaning and figurative phrases to understand words.",
          "Vocabulary: context clues, shades of meaning, literal and non-literal language and compound words.",
          L(3, "context-clues", "shades-of-meaning", "literal-and-nonliteral-language") + L(2, "context-clues", "compound-words", "shades-of-meaning") + L(4, "synonyms-and-antonyms") + L(1, "word-categories")),
        U("word-parts", R_, "Prefixes, Suffixes and Root Words", "A prefix or suffix changes a root word's meaning.",
          "Use prefixes, suffixes and root words to work out new words.",
          "Word study: prefixes, suffixes and root words.",
          L(3, "prefixes-and-suffixes", "root-words") + L(2, "prefixes-and-root-words") + L(4, "greek-and-latin-roots") + L(1, "word-endings")),
    ]


def grade_3_writing():
    return [
        U("capitalization-and-punctuation", W_, "Capitalization and Punctuation", "Names, places and sentence starts take capitals.",
          "Use capital letters, commas, quotation marks and apostrophes correctly.",
          "Conventions: capitalization, commas, quotation marks, apostrophes and possessives.",
          L(3, "capitalization", "commas-and-quotation-marks", "possessive-nouns") + L(2, "capitalization", "commas-in-letters", "contractions-and-possessives")),
        U("grammar-and-usage", W_, "Grammar and Usage", "The verb must agree with its subject.",
          "Choose the right nouns, verbs, adjectives and adverbs in a sentence.",
          "Conventions: parts of speech, subject-verb agreement, verb tenses and comparatives.",
          L(3, "parts-of-speech", "subject-verb-agreement", "verb-tenses", "irregular-verbs", "comparative-and-superlative") + L(2, "irregular-past-tense-verbs", "adjectives-and-adverbs", "reflexive-pronouns")),
        U("sentences", W_, "Sentences and Joining Words", "A complete sentence has a subject and a verb.",
          "Write complete sentences and join ideas with conjunctions.",
          "Sentence structure: complete sentences, compound sentences, conjunctions, fragments and run-ons.",
          L(3, "conjunctions") + L(2, "compound-sentences") + L(4, "fragments-and-run-ons")),
        U("spelling", W_, "Spelling, Plurals and Word Endings", "Some words change their spelling when you add an ending.",
          "Spell plurals, word endings and tricky nouns correctly.",
          "Spelling: plural nouns, collective and abstract nouns, and adding suffixes.",
          L(3, "spelling-with-suffixes", "plural-nouns", "abstract-nouns") + L(2, "irregular-plural-nouns", "collective-nouns")),
    ]


def grade_6_reading():
    return [
        U("main-idea-and-summarizing", R_, "Main Idea, Summaries and Text Structure", "A summary keeps only the most important ideas.",
          "Find the central idea, write a short summary and see how a text is organized.",
          "Reading for meaning: central idea, summarizing and text structure.",
          L(6, "central-idea") + L(5, "summarizing") + L(4, "text-structure")),
        U("inferences-and-theme", R_, "Inferences and Theme", "Combine clues from the text with what you already know.",
          "Make inferences from the text and find the theme of a story.",
          "Reading for meaning: making inferences, drawing conclusions and theme.",
          L(5, "making-inferences") + L(4, "theme") + L(7, "theme") + L(3, "fables-folktales-and-central-message") + L(4, "poems-drama-and-prose") + L(8, "dialogue-and-character")),
        U("point-of-view", R_, "Point of View", "Ask who is telling the story and what they know.",
          "Identify narrators, firsthand and secondhand accounts and an author's point of view.",
          "Reading for meaning: narrator, perspective and the author's point of view.",
          L(6, "narrators-point-of-view") + L(4, "firsthand-and-secondhand-accounts") + L(7, "authors-point-of-view") + L(3, "point-of-view") + L(8, "dramatic-irony") + L(10, "tone-and-word-choice")),
        U("figurative-language", R_, "Figurative Language", "A simile uses like or as; a metaphor does not.",
          "Understand similes, metaphors, personification, idioms and other figures of speech.",
          "Elements of style: figurative language and idioms.",
          L(6, "personification-and-figurative-language") + L(5, "figurative-language") + L(4, "similes-and-metaphors", "idioms-adages-and-proverbs") + L(3, "literal-and-nonliteral-language") + L(7, "sound-devices-in-poetry", "allusions") + L(8, "verbal-irony-and-puns")),
        U("vocabulary", R_, "Vocabulary and Word Relationships", "Roots and affixes unlock long words.",
          "Use roots, affixes, connotation, analogies and synonyms to understand words.",
          "Vocabulary: Greek and Latin roots and affixes, connotation, analogies, homographs and synonyms.",
          L(6, "connotation-and-denotation", "word-relationships-and-analogies", "greek-and-latin-affixes") + L(5, "greek-and-latin-roots", "homographs") + L(4, "synonyms-and-antonyms")),
        U("claims-and-evidence", R_, "Claims, Reasons and Evidence", "Strong evidence supports the claim directly.",
          "Find an author's claims, reasons and evidence and judge how well they support each other.",
          "Critical literacy: claims, reasons, evidence and evaluating arguments.",
          L(6, "claims-and-evidence") + L(4, "reasons-and-evidence") + L(7, "evaluating-arguments") + L(8, "relevant-and-irrelevant-evidence", "conflicting-information") + L(10, "rhetorical-appeals", "logical-fallacies")),
    ]


def grade_6_writing():
    return [
        U("punctuation", W_, "Commas, Dashes and Titles", "Commas separate items and set off introductions.",
          "Use commas, parentheses, dashes and title punctuation correctly.",
          "Conventions: commas, parentheses, dashes and punctuating titles.",
          L(6, "commas-parentheses-and-dashes") + L(5, "commas-in-a-series-and-after-introductions", "commas-with-yes-no-tag-questions-and-names", "punctuating-titles") + L(4, "commas-and-quotation-marks", "capitalization") + L(8, "ellipses-and-dashes")),
        U("pronouns", W_, "Pronouns", "A pronoun must clearly point to one noun.",
          "Choose the correct pronoun case and avoid vague or shifting pronouns.",
          "Conventions: pronoun case, intensive pronouns and clear pronoun references.",
          L(6, "pronoun-case", "intensive-pronouns", "pronoun-shifts-and-vague-pronouns") + L(4, "relative-pronouns-and-adverbs")),
        U("verbs", W_, "Verb Tenses and Forms", "Keep the same tense unless the time changes.",
          "Use perfect and progressive tenses and modal verbs, and avoid unwanted tense shifts.",
          "Conventions: perfect and progressive verb tenses, modal auxiliaries and consistent tense.",
          L(5, "perfect-verb-tenses", "verb-tense-shifts") + L(4, "progressive-verb-tenses", "modal-auxiliaries")),
        U("sentence-structure", W_, "Sentence Structure", "Combine short sentences to make writing flow.",
          "Combine sentences, fix fragments and run-ons, and use conjunctions and prepositions.",
          "Sentence structure: combining sentences, fragments and run-ons, conjunctions and prepositional phrases.",
          L(6, "combining-sentences") + L(4, "fragments-and-run-ons", "prepositional-phrases") + L(5, "correlative-conjunctions", "conjunctions-prepositions-and-interjections")),
        U("word-choice-and-spelling", W_, "Word Choice and Spelling", "Choose the exact word and spell it correctly.",
          "Choose between confused words, order adjectives, cut wordiness and spell tricky words.",
          "Word choice and spelling: commonly confused and misspelled words, concise language and adjective order.",
          L(4, "commonly-confused-words", "order-of-adjectives") + L(7, "commonly-misspelled-words", "concise-language")),
    ]


def osslt():
    RI, RN, V, G, P, O = "Reading: Information", "Reading: Narrative", "Reading: Vocabulary", "Writing: Grammar", "Writing: Punctuation", "Writing: Organization"
    return [
        U("reading-informational-texts", RI, "Reading Informational Texts", "Find the claim, then check the evidence.",
          "Find main ideas, claims and evidence in articles and judge arguments and sources.",
          "Reading: understanding directly and indirectly stated ideas in informational texts, and evaluating arguments.",
          L(10, "rhetorical-appeals", "logical-fallacies") + L(7, "evaluating-arguments") + L(6, "claims-and-evidence", "central-idea") + L(8, "relevant-and-irrelevant-evidence", "conflicting-information")),
        U("reading-narrative-texts", RN, "Reading Narrative Texts", "Tone shows the writer's attitude.",
          "Understand plot, theme, tone, irony and point of view in stories.",
          "Reading: understanding stories, their structure, theme, tone and point of view.",
          L(10, "story-structure", "tone-and-word-choice") + L(7, "theme") + L(8, "dramatic-irony", "dialogue-and-character") + L(6, "narrators-point-of-view") + L(4, "theme", "poems-drama-and-prose") + L(7, "sound-devices-in-poetry") + L(5, "making-inferences")),
        U("vocabulary-and-word-meaning", V, "Vocabulary and Word Meaning", "Context and word parts reveal meaning.",
          "Use context, roots, word forms and connotation to understand words.",
          "Reading: vocabulary in context, word forms, connotation, euphemism and nuance.",
          L(10, "nuances-in-word-meaning", "euphemism-and-oxymoron") + L(9, "word-forms-and-suffixes") + L(8, "shades-of-connotation", "greek-and-latin-roots") + L(7, "allusions")),
        U("grammar-and-sentence-structure", G, "Grammar and Sentence Structure", "Keep parallel ideas in the same form.",
          "Write complete, clear sentences with correct phrases, clauses and modifiers.",
          "Writing: sentence structure, phrases and clauses, parallel structure and modifiers.",
          L(9, "parallel-structure", "types-of-phrases", "noun-relative-and-adverbial-clauses") + L(7, "misplaced-and-dangling-modifiers", "phrases-and-clauses", "simple-compound-and-complex-sentences")),
        U("punctuation-and-usage", P, "Punctuation and Usage", "A semicolon joins two complete sentences.",
          "Use commas, semicolons, colons, dashes and ellipses, and choose correct verb forms.",
          "Writing: punctuation and usage conventions.",
          L(9, "colons", "semicolons-and-conjunctive-adverbs") + L(8, "ellipses-and-dashes", "active-and-passive-voice", "verb-moods") + L(6, "commas-parentheses-and-dashes")),
        U("organization-and-word-choice", O, "Organization and Word Choice", "Clear, concise writing says more with fewer words.",
          "Connect ideas, combine sentences, cut wordiness and choose the right word.",
          "Writing: organizing ideas, combining sentences, concise language and correct word choice.",
          L(7, "concise-language", "commonly-misspelled-words") + L(6, "combining-sentences") + L(4, "commonly-confused-words", "fragments-and-run-ons") + L(8, "shifts-in-voice-and-mood") + L(5, "verb-tense-shifts") + L(6, "pronoun-shifts-and-vague-pronouns")),
    ]


def units(sect):
    return globals()[sect.replace("-", "_")]()
