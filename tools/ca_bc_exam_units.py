# -*- coding: utf-8 -*-
"""Units of the BC provincial assessments practice (tools/ca_bc_exam.py)."""
from ca_eqao_units import U

FSA = "https://www2.gov.bc.ca/gov/content/education-training/k-12/administration/program-management/assessment/foundation-skills-assessment"
GRAD = "https://www2.gov.bc.ca/gov/content/education-training/k-12/administration/program-management/assessment/graduation"
F4 = "BC Foundation Skills Assessment (FSA), Grade 4, based on BC's Curriculum: %s"
F7 = "BC Foundation Skills Assessment (FSA), Grade 7, based on BC's Curriculum: %s"
SECT = {
    "grade-4-reading": ("Grade 4 Reading", FSA, F4 % "English Language Arts"),
    "grade-4-writing": ("Grade 4 Writing", FSA, F4 % "English Language Arts"),
    "grade-4-numeracy": ("Grade 4 Numeracy", FSA, F4 % "Mathematics"),
    "grade-7-reading": ("Grade 7 Reading", FSA, F7 % "English Language Arts"),
    "grade-7-writing": ("Grade 7 Writing", FSA, F7 % "English Language Arts"),
    "grade-7-numeracy": ("Grade 7 Numeracy", FSA, F7 % "Mathematics"),
    "numeracy-10": ("Graduation Numeracy Assessment", GRAD + "/numeracy",
                    "BC Graduation Numeracy Assessment (Grade 10), a graduation requirement: planning and designing, reasoning and modelling, "
                    "estimating and calculating, and interpreting data, in real-life contexts"),
    "literacy-10": ("Graduation Literacy Assessment 10", GRAD + "/literacy",
                    "BC Graduation Literacy Assessment 10, a graduation requirement: reading and analyzing texts, thinking critically and communicating"),
    "literacy-12": ("Graduation Literacy Assessment 12", GRAD + "/literacy",
                    "BC Graduation Literacy Assessment 12, a graduation requirement: critical analysis of texts, language and argument"),
}
ORDER = list(SECT)


def label(sect):
    return ("FSA " if sect.startswith("grade-") else "BC ") + SECT[sect][0]


def subject(sect):
    return "fsa" if sect.startswith("grade-") else "graduation-assessments"


def _x(path, *s):
    import ca_eqao
    return ca_eqao.X(path, *s)


def B(g, *s):
    return _x("ca-bc/math/grade-%d" % g, *s)


def BH(grade, *s):                  # BC high-school math courses (cabc_hsm.py)
    return [x for slug in s for x in (("content", "ca-bc/math/" + grade, slug), ("cabc-hsm", grade, slug))]


def O(g, *s):
    return _x("ca-on/math/grade-%d" % g, *s)


def OH(*s):
    return [x for slug in s for x in (("content", "ca-on/math/grade-9", slug), ("caon-hsm", "grade-9", slug))]


def US(g, *s):
    return _x("us/math/grade-%d" % g, *s)


def A(y, *s):
    return _x("au/maths/year-%d" % y, *s)


def L(g, *s):                       # BC English Language Arts (variants)
    return [("cabc-lang", "grade-%d" % g, x) for x in s]


FPC10, FM11, FM12 = "foundations-and-pre-calculus-10", "foundations-of-mathematics-11", "foundations-of-mathematics-12"
R_, W_ = "Reading", "Writing"


def grade_4_numeracy():
    N, P, M, G_, D, F = "Number", "Patterns and Relations", "Measurement", "Geometry", "Data and Probability", "Financial Literacy"
    return [
        U("numbers-to-10000", N, "Numbers to 10 000", "Each place is ten times the place to its right.",
          "Read, write, compare, order and round whole numbers to 10 000.",
          "Number concepts to 10 000: place value, comparing, ordering and rounding.",
          B(4, "numbers-to-10000") + B(3, "numbers-to-1000") + O(4, "numbers-to-10000", "rounding-and-estimating") + US(4, "place-value-rounding")),
        U("addition-and-subtraction", N, "Addition and Subtraction", "Estimate first, then check your answer.",
          "Add and subtract whole numbers to 10 000 with mental math and the standard method.",
          "Addition and subtraction to 10 000, estimation and word problems.",
          B(4, "adding-and-subtracting-to-10000") + O(4, "adding-and-subtracting-to-10000") + US(4, "add-subtract-multi-digit") + A(4, "adding-and-subtracting-large-numbers")),
        U("multiplication-and-division", N, "Multiplication and Division", "Division undoes multiplication.",
          "Know facts to 100 and multiply and divide by one-digit numbers.",
          "Multiplication and division facts to 100 and multiplying and dividing by one-digit numbers.",
          B(4, "multiplication-and-division-facts-to-100", "multiplying-and-dividing-by-one-digit-numbers")
          + O(4, "multiplication-facts-to-10-x-10", "multiplying-by-one-digit-numbers", "dividing-by-one-digit-numbers")
          + US(4, "multi-digit-multiplication", "long-division") + A(4, "multiplication-facts-to-10-x-10")),
        U("fractions-and-decimals", N, "Fractions and Decimals", "Tenths and hundredths are fractions too.",
          "Compare and order fractions, and read, write and add decimals to hundredths.",
          "Fractions, decimals to hundredths and adding and subtracting decimals.",
          B(4, "comparing-and-ordering-fractions", "decimals-to-hundredths", "adding-and-subtracting-decimals") + O(4, "fractions", "decimal-tenths")
          + US(4, "equivalent-fractions", "compare-fractions", "decimals-tenths-hundredths") + A(4, "decimals-tenths-and-hundredths", "equivalent-fractions")),
        U("patterns-and-equations", P, "Patterns and Equations", "Find the rule, then test it on every term.",
          "Describe increasing and decreasing patterns and solve one-step equations.",
          "Increasing and decreasing patterns and one-step equations with an unknown.",
          B(4, "increasing-and-decreasing-patterns", "one-step-equations") + O(4, "patterns", "equations-and-inequalities")
          + US(4, "number-shape-patterns") + A(4, "number-sentences-addition-and-subtraction")),
        U("time-and-measurement", M, "Time, Perimeter and Area", "Perimeter goes around; area covers.",
          "Tell 12- and 24-hour time, find elapsed time, and measure perimeter, area, mass and capacity.",
          "Time, perimeter, area and metric units.",
          B(4, "12-and-24-hour-time", "perimeter") + O(4, "elapsed-time", "area-of-rectangles", "mass-capacity-and-metric-units")
          + US(4, "area-perimeter-formulas") + A(4, "time-am-pm-and-duration", "perimeter-and-area")),
        U("shapes-and-symmetry", G_, "Polygons, Angles and Symmetry", "A line of symmetry makes two matching halves.",
          "Sort regular and irregular polygons, describe angles and find lines of symmetry.",
          "Regular and irregular polygons, angles, symmetry and transformations.",
          B(4, "regular-and-irregular-polygons", "line-symmetry") + O(4, "angles-and-rectangles", "coordinates-and-transformations")
          + US(4, "lines-angles-shapes", "line-symmetry") + A(4, "symmetry", "shapes-and-composite-objects")),
        U("data-and-probability", D, "Data and Probability", "Read the key before you count symbols.",
          "Read bar graphs and pictographs and predict the results of probability experiments.",
          "Bar graphs, pictographs, one-to-one correspondence and probability experiments.",
          B(4, "bar-graphs-and-pictographs", "probability-experiments") + O(4, "data-and-graphs", "probability") + A(4, "data-and-graphs", "chance")),
        U("money", F, "Money and Making Change", "Count up from the price to make change.",
          "Add amounts of money, make change and plan simple purchases.",
          "Financial literacy: monetary calculations, making change and simple financial plans.",
          B(4, "money-and-making-change") + B(3, "money-to-100-dollars") + B(5, "money-and-financial-plans") + O(4, "money-and-financial-literacy")),
    ]


def grade_7_numeracy():
    N, P, M, G_, D, F = "Number", "Patterns and Relations", "Measurement", "Geometry", "Data and Probability", "Financial Literacy"
    return [
        U("integers", N, "Integers and Order of Operations", "Two negatives multiplied make a positive.",
          "Add, subtract, multiply and divide integers and follow the order of operations.",
          "Operations with integers and the order of operations.",
          B(7, "adding-and-subtracting-integers", "multiplying-and-dividing-integers", "order-of-operations") + O(7, "adding-and-subtracting-integers")
          + US(7, "adding-and-subtracting-integers", "multiplying-and-dividing-integers") + A(7, "adding-and-subtracting-integers")),
        U("decimals-fractions-and-percents", N, "Decimals, Fractions and Percents", "Move between forms to compare numbers.",
          "Calculate with decimals and convert between fractions, decimals and percents.",
          "Operations with decimals and equivalence of fractions, decimals and percents.",
          B(7, "adding-and-subtracting-decimals", "multiplying-and-dividing-decimals", "fractions-decimals-and-percents")
          + O(7, "fractions-decimals-and-percents", "multiplying-and-dividing-decimals") + US(7, "converting-fractions-to-decimals")
          + A(7, "fractions-decimals-and-percentages")),
        U("ratios-and-percents", N, "Ratios, Rates and Percents", "Find the unit rate to compare.",
          "Write ratios, find unit rates and solve percent problems.",
          "Ratios, rates and percents in problems.",
          B(7, "ratios") + O(7, "proportional-reasoning") + US(7, "percent-problems", "unit-rates-with-fractions") + A(7, "ratios", "percentages-and-discounts")),
        U("equations", P, "Expressions and Two-Step Equations", "Undo the operations in reverse order.",
          "Write and evaluate expressions and solve one- and two-step equations.",
          "Expressions and one- and two-step equations.",
          B(7, "two-step-equations") + O(7, "equations-and-inequalities", "algebraic-expressions") + US(7, "two-step-equations") + A(7, "solving-linear-equations")),
        U("linear-relations", P, "Linear Relations and Graphs", "Each step in x changes y by the same amount.",
          "Describe patterns with tables, graphs and expressions and plot points on the Cartesian plane.",
          "Linear relations in tables and graphs and the Cartesian plane.",
          B(7, "linear-relations", "cartesian-coordinates-and-graphing") + O(7, "linear-growing-patterns") + A(7, "formulas-and-substitution")),
        U("circles-and-volume", M, "Circles, Prisms and Cylinders", "Circumference is π times the diameter.",
          "Find the circumference and area of circles and the volume of prisms and cylinders.",
          "Circumference and area of circles and volume of rectangular prisms and cylinders.",
          B(7, "circumference-and-area-of-circles", "volume-of-prisms-and-cylinders") + O(7, "circles", "surface-area-and-volume")
          + US(7, "circles-area-and-circumference") + A(7, "circumference-and-pi", "volume-of-prisms")),
        U("transformations", G_, "Transformations and Angles", "A rotation turns a shape about a point.",
          "Describe translations, reflections and rotations and use angle facts.",
          "Combinations of transformations on the Cartesian plane, and angles.",
          B(7, "combinations-of-transformations") + O(7, "transformations-and-dilations")
          + A(7, "transformations-on-the-cartesian-plane", "angles-and-parallel-lines") + US(8, "transformations")),
        U("data-and-probability", D, "Circle Graphs and Probability", "Probabilities of independent events multiply.",
          "Read circle graphs and find the probability of independent events.",
          "Circle graphs, measures of centre and probability of two independent events.",
          B(7, "circle-graphs", "probability-of-two-independent-events") + O(7, "circle-graphs-and-data", "probability-of-independent-and-dependent-events")
          + US(7, "probability", "compound-probability") + A(7, "mean-median-mode-and-range", "probability")),
        U("financial-literacy", F, "Financial Percentages and Budgets", "Add GST and PST to the price before tax.",
          "Find sales tax, discounts and interest, and compare prices and budgets.",
          "Financial literacy: financial percentages, sales tax (GST and PST), discounts, interest and budgets.",
          B(7, "financial-percentages") + B(6, "budgeting-and-consumer-math", "percents-and-discounts") + B(8, "best-buys") + O(7, "exchange-rates-and-interest")),
    ]


def numeracy_10():
    F, P, M, D, R = "Financial Literacy", "Proportional Reasoning", "Measurement", "Data and Statistics", "Reasoning and Modelling"
    return [
        U("budgets-and-interest", F, "Budgets, Interest and Financial Decisions", "Compound interest grows faster than simple interest.",
          "Make budgets, compare costs and calculate simple and compound interest.",
          "Estimating and calculating with money: budgets, transactions, taxes, simple and compound interest.",
          B(9, "budgets-and-transactions") + BH(FM11, "compound-interest") + BH(FM12, "compound-interest-growth-and-decay")
          + B(8, "best-buys") + B(7, "financial-percentages") + OH("simple-and-compound-interest")),
        U("proportional-reasoning-and-scale", P, "Proportional Reasoning and Scale", "Set up equal ratios and solve for the unknown.",
          "Use ratios, rates, percents and scale factors to solve real problems.",
          "Proportional reasoning: rates, percents, scale diagrams and similar figures.",
          B(9, "similar-shapes-and-scale-diagrams") + BH(FM11, "scale-models-and-similarity") + B(8, "proportional-reasoning", "percents-less-than-1-and-greater-than-100")
          + O(8, "scale-drawings") + US(7, "proportional-relationships")),
        U("measurement-and-geometry", M, "Measurement, Volume and Right Triangles", "Check the units before you calculate.",
          "Find surface area and volume and use the Pythagorean theorem and trigonometric ratios.",
          "Measurement: surface area and volume, the Pythagorean theorem and primary trigonometric ratios.",
          B(8, "surface-area-and-volume", "pythagorean-theorem") + BH(FPC10, "primary-trigonometric-ratios") + OH("volume-of-prisms-cylinders-cones-and-spheres")
          + O(8, "composite-area-and-volume") + US(8, "volume-of-cylinders-cones-spheres")),
        U("data-and-statistics", D, "Data, Statistics and Probability", "A sample must represent the population.",
          "Interpret graphs and statistics, judge samples and claims, and find probabilities.",
          "Interpreting data: statistics in society, measures of centre, scatter plots, probability and margin of error.",
          B(9, "statistics-in-society") + B(8, "central-tendency", "probability-of-two-independent-events") + BH(FM11, "confidence-intervals-and-margin-of-error")
          + OH("scatter-plots-and-lines-of-best-fit") + US(8, "scatter-plots", "two-way-tables")),
        U("linear-relations-and-rates", R, "Linear Relations and Rates of Change", "Slope is the rate of change.",
          "Model real situations with linear relations, graphs and rates of change.",
          "Modelling: linear relations, slope and rate of change in context.",
          BH(FPC10, "slope-and-linear-functions", "relations-and-functions") + B(9, "linear-relations-and-graphs") + OH("slope-and-rate-of-change", "linear-relations")),
        U("planning-and-problem-solving", R, "Planning, Reasoning and Problem Solving", "Make a plan before you calculate.",
          "Reason logically, find patterns and rearrange formulas to solve multi-step problems.",
          "Planning and designing: logical reasoning, sequences, formulas and multi-step problems.",
          BH(FM11, "logical-reasoning") + BH(FPC10, "arithmetic-sequences") + OH("rearranging-formulas") + BH(FM12, "probability-and-odds")),
    ]


def grade_4_reading():
    return [
        U("main-idea-and-text-structure", R_, "Main Idea and Text Structure", "Headings and signal words show how a text is built.",
          "Find the main idea and key details and see how a text is organized.",
          "Reading for meaning: main idea, details, text features and text structure.",
          L(4, "text-structure") + L(3, "main-idea-and-details", "text-features") + L(5, "summarizing")),
        U("characters-and-theme", R_, "Characters and Theme", "A theme is the lesson the story teaches.",
          "Describe characters and find the theme of stories, poems and plays.",
          "Reading literary texts: characters, theme, and stories, poems and drama.",
          L(4, "theme", "poems-drama-and-prose") + L(3, "character-traits-and-feelings", "fables-folktales-and-central-message")),
        U("point-of-view-and-evidence", R_, "Point of View, Order and Evidence", "Ask who is telling and how they know.",
          "Compare firsthand and secondhand accounts, follow events and find reasons and evidence.",
          "Reading for meaning: point of view, sequence, cause and effect, and reasons and evidence.",
          L(4, "firsthand-and-secondhand-accounts", "reasons-and-evidence") + L(3, "point-of-view", "cause-and-effect", "sequence")),
        U("figurative-language", R_, "Figurative Language", "Figurative words do not mean exactly what they say.",
          "Understand similes, metaphors, idioms and other non-literal language.",
          "Reading for meaning: figurative and non-literal language.",
          L(4, "similes-and-metaphors", "idioms-adages-and-proverbs") + L(3, "literal-and-nonliteral-language") + L(5, "figurative-language") + L(6, "personification-and-figurative-language") + L(7, "sound-devices-in-poetry", "allusions") + L(8, "verbal-irony-and-puns")),
        U("vocabulary", R_, "Vocabulary and Word Parts", "Roots, prefixes and context unlock new words.",
          "Use context, synonyms, antonyms and word parts to understand words.",
          "Vocabulary: context clues, synonyms and antonyms, prefixes, suffixes and roots.",
          L(4, "synonyms-and-antonyms", "greek-and-latin-roots") + L(3, "context-clues", "shades-of-meaning", "prefixes-and-suffixes", "root-words")),
    ]


def grade_4_writing():
    return [
        U("capitalization-and-punctuation", W_, "Capitalization and Punctuation", "Commas and quotation marks follow clear rules.",
          "Use capital letters, commas, quotation marks and apostrophes correctly.",
          "Conventions: capitalization, commas, quotation marks and possessives.",
          L(4, "capitalization", "commas-and-quotation-marks") + L(3, "capitalization", "commas-and-quotation-marks", "possessive-nouns")),
        U("grammar-and-usage", W_, "Grammar and Usage", "Choose the verb form that fits the time.",
          "Use pronouns, verb tenses, modal verbs, adjectives and prepositional phrases correctly.",
          "Conventions: relative pronouns, progressive tenses, modal auxiliaries, adjective order and agreement.",
          L(4, "relative-pronouns-and-adverbs", "progressive-verb-tenses", "modal-auxiliaries", "order-of-adjectives", "prepositional-phrases")
          + L(3, "subject-verb-agreement", "irregular-verbs")),
        U("sentences-and-word-choice", W_, "Sentences and Word Choice", "A sentence needs a subject and a verb.",
          "Write complete sentences, fix fragments and run-ons and choose the right word.",
          "Sentence structure and word choice: fragments, run-ons, conjunctions and confused words.",
          L(4, "fragments-and-run-ons", "commonly-confused-words") + L(3, "conjunctions") + L(5, "correlative-conjunctions")),
        U("spelling", W_, "Spelling and Word Endings", "Some words change before an ending.",
          "Spell plurals, word endings and tricky nouns correctly.",
          "Spelling: plurals, suffixes, and abstract and collective nouns.",
          L(3, "spelling-with-suffixes", "plural-nouns", "abstract-nouns") + L(2, "irregular-plural-nouns", "collective-nouns")),
    ]


def grade_7_reading():
    return [
        U("central-idea-and-summary", R_, "Central Idea and Summary", "A summary keeps only the key ideas.",
          "Find the central idea, summarize and compare information from texts.",
          "Reading for meaning: central idea, summarizing, text structure and conflicting information.",
          L(6, "central-idea") + L(5, "summarizing") + L(4, "text-structure") + L(8, "conflicting-information")),
        U("inferences-and-theme", R_, "Inferences and Theme", "Combine clues with what you know.",
          "Make inferences and find the themes of stories, poems and plays.",
          "Reading literary texts: inferences, theme and character.",
          L(7, "theme") + L(5, "making-inferences") + L(4, "theme", "poems-drama-and-prose") + L(8, "dialogue-and-character") + L(3, "fables-folktales-and-central-message")),
        U("point-of-view", R_, "Point of View and Perspective", "Readers may know more than the characters.",
          "Identify narrators, the author's point of view and dramatic irony.",
          "Reading for meaning: narrator, perspective, the author's point of view and dramatic irony.",
          L(7, "authors-point-of-view") + L(6, "narrators-point-of-view") + L(8, "dramatic-irony") + L(4, "firsthand-and-secondhand-accounts") + L(3, "point-of-view") + L(9, "tone-and-word-choice", "story-structure")),
        U("figurative-language", R_, "Figurative Language and Sound", "Writers choose words for sound and image.",
          "Understand figurative language, allusions, irony and sound devices in poetry.",
          "Elements of style: figurative language, allusions, verbal irony and sound devices.",
          L(7, "sound-devices-in-poetry", "allusions") + L(6, "personification-and-figurative-language") + L(5, "figurative-language")
          + L(8, "verbal-irony-and-puns") + L(4, "similes-and-metaphors", "idioms-adages-and-proverbs") + L(9, "euphemism-and-oxymoron") + L(3, "literal-and-nonliteral-language")),
        U("vocabulary", R_, "Vocabulary and Word Relationships", "Connotation is the feeling a word carries.",
          "Use roots, affixes, connotation and analogies to understand words.",
          "Vocabulary: Greek and Latin roots and affixes, connotation, analogies and homographs.",
          L(6, "connotation-and-denotation", "word-relationships-and-analogies", "greek-and-latin-affixes") + L(7, "greek-and-latin-roots")
          + L(8, "shades-of-connotation") + L(5, "homographs")),
        U("arguments-and-evidence", R_, "Arguments and Evidence", "Strong evidence is relevant and sufficient.",
          "Find claims and evidence and judge how well an argument is supported.",
          "Critical thinking: claims, reasons, relevant evidence and evaluating arguments.",
          L(7, "evaluating-arguments") + L(6, "claims-and-evidence") + L(8, "relevant-and-irrelevant-evidence") + L(4, "reasons-and-evidence") + L(9, "logical-fallacies", "rhetorical-appeals")),
    ]


def grade_7_writing():
    return [
        U("punctuation", W_, "Commas, Dashes and Quotation Marks", "Punctuation shows how ideas connect.",
          "Use commas, parentheses, dashes, ellipses and quotation marks correctly.",
          "Conventions: commas, parentheses, dashes, ellipses and punctuating titles and quotations.",
          L(6, "commas-parentheses-and-dashes") + L(5, "commas-in-a-series-and-after-introductions", "commas-with-yes-no-tag-questions-and-names", "punctuating-titles")
          + L(8, "ellipses-and-dashes") + L(4, "commas-and-quotation-marks")),
        U("sentence-structure", W_, "Phrases, Clauses and Sentences", "Put a modifier next to the word it describes.",
          "Use phrases and clauses, combine sentences and place modifiers correctly.",
          "Sentence structure: phrases and clauses, sentence types, modifiers, fragments and run-ons.",
          L(7, "phrases-and-clauses", "simple-compound-and-complex-sentences", "misplaced-and-dangling-modifiers") + L(6, "combining-sentences") + L(4, "fragments-and-run-ons")),
        U("grammar-and-usage", W_, "Pronouns, Verbs and Voice", "Keep tense and voice consistent.",
          "Choose correct pronouns, verb tenses, moods and voice.",
          "Conventions: pronoun case and reference, verb tenses and shifts, mood and voice.",
          L(6, "pronoun-case", "intensive-pronouns", "pronoun-shifts-and-vague-pronouns") + L(5, "perfect-verb-tenses", "verb-tense-shifts")
          + L(8, "verb-moods", "active-and-passive-voice")),
        U("word-choice-and-spelling", W_, "Word Choice and Spelling", "Say it clearly in fewer words.",
          "Choose precise words, cut wordiness, order adjectives and spell tricky words.",
          "Word choice and spelling: concise language, coordinate adjectives, confused and misspelled words.",
          L(7, "commonly-misspelled-words", "concise-language", "coordinate-adjectives") + L(4, "commonly-confused-words", "order-of-adjectives") + L(9, "word-forms-and-suffixes") + L(3, "spelling-with-suffixes")),
    ]


def literacy_10():
    RI, RL, V, C, W = "Reading Information", "Reading Literature", "Vocabulary", "Conventions", "Communicating"
    return [
        U("reading-informational-texts", RI, "Reading and Analyzing Information", "Check the claim against the evidence.",
          "Find claims, evidence and persuasive techniques and judge arguments and sources.",
          "Critical thinking and analysis: arguments, evidence, rhetorical appeals and logical fallacies.",
          L(9, "rhetorical-appeals", "logical-fallacies") + L(8, "relevant-and-irrelevant-evidence", "conflicting-information") + L(7, "evaluating-arguments") + L(6, "claims-and-evidence", "central-idea") + L(12, "evaluating-sources")),
        U("reading-literary-texts", RL, "Reading and Analyzing Literature", "Tone shows the writer's attitude.",
          "Analyze structure, tone, theme, character and irony in stories and poems.",
          "Critical analysis of literary texts: structure, tone, theme, character and irony.",
          L(9, "story-structure", "tone-and-word-choice") + L(8, "dramatic-irony", "dialogue-and-character") + L(7, "theme", "sound-devices-in-poetry") + L(6, "narrators-point-of-view") + L(4, "theme", "poems-drama-and-prose") + L(5, "making-inferences")),
        U("vocabulary-in-context", V, "Vocabulary in Context", "Context and word parts reveal meaning.",
          "Use context, word forms, roots and connotation to understand words.",
          "Vocabulary: nuance, connotation, euphemism, word forms, roots and allusions.",
          L(9, "nuances-in-word-meaning", "euphemism-and-oxymoron", "word-forms-and-suffixes") + L(8, "shades-of-connotation", "greek-and-latin-roots") + L(7, "allusions")),
        U("conventions", C, "Grammar and Punctuation", "Keep parallel ideas in the same form.",
          "Use correct sentence structure, phrases, clauses, voice and punctuation.",
          "Communicating clearly: sentence structure, parallelism, modifiers, voice and punctuation.",
          L(9, "parallel-structure", "colons", "semicolons-and-conjunctive-adverbs", "types-of-phrases", "noun-relative-and-adverbial-clauses")
          + L(8, "ellipses-and-dashes", "active-and-passive-voice") + L(7, "misplaced-and-dangling-modifiers")),
        U("communicating-ideas", W, "Communicating Ideas", "Know your purpose and your audience.",
          "Compare writers' views, follow shifts in a text and edit writing to be clear and correct.",
          "Communicating: writers' attitudes, structural shifts, comparing texts, spoken language and editing.",
          L(10, "writers-attitude-and-tone", "structural-shifts", "comparing-writers", "proofreading-and-accuracy", "spoken-language-features") + L(7, "concise-language")),
    ]


def literacy_12():
    RI, RL, S, V = "Analyzing Arguments", "Analyzing Literature", "Language and Style", "Vocabulary"
    return [
        U("analyzing-arguments", RI, "Analyzing Arguments and Sources", "Judge the source before you trust the claim.",
          "Analyze the structure of arguments, rhetorical devices and the reliability of sources.",
          "Critical analysis: argument structure, rhetorical devices, appeals, fallacies and evaluating sources.",
          L(12, "argument-structure", "evaluating-sources", "advanced-rhetorical-devices") + L(9, "rhetorical-appeals", "logical-fallacies") + L(8, "relevant-and-irrelevant-evidence", "conflicting-information") + L(7, "evaluating-arguments") + L(6, "claims-and-evidence")),
        U("analyzing-literature", RL, "Analyzing Literature", "An unreliable narrator cannot be fully trusted.",
          "Analyze satire, irony, narrative point of view, structure and tone.",
          "Critical analysis of literary texts: satire, irony, narrators, structure and tone.",
          L(12, "satire-and-irony", "narrative-point-of-view-and-unreliable-narrators") + L(11, "hyperbole-paradox-and-understatement")
          + L(9, "story-structure", "tone-and-word-choice") + L(8, "dramatic-irony")),
        U("language-and-style", S, "Language, Syntax and Style", "Vary sentences to control emphasis.",
          "Use varied syntax, correct hyphenation and usage, and parallel structure.",
          "Language and style: sentence variety, syntax, hyphenation, usage and confused words.",
          L(11, "sentence-variety-and-syntax", "contested-usage", "hyphenation", "commonly-confused-words") + L(9, "parallel-structure")),
        U("academic-vocabulary", V, "Academic and Precise Vocabulary", "Precise words make precise arguments.",
          "Understand academic words, Latin and foreign phrases, older vocabulary and nuance.",
          "Vocabulary: academic words, Latin and foreign phrases, nineteenth-century vocabulary, nuance and connotation.",
          L(12, "academic-vocabulary") + L(11, "latin-and-foreign-phrases") + L(10, "nineteenth-century-vocabulary") + L(9, "nuances-in-word-meaning", "word-forms-and-suffixes", "euphemism-and-oxymoron") + L(8, "shades-of-connotation")),
    ]


def units(sect):
    return globals()[sect.replace("-", "_")]()
