# -*- coding: utf-8 -*-
"""Units of the Singapore exam practice (sg/psle, sg/o-level): groups of this site's Singapore units as sources."""

SEAB = "https://www.seab.gov.sg/"
MOE_P = "https://www.moe.gov.sg/primary/curriculum/syllabus"
EXAM = {"psle": "PSLE", "o-level": "O-Level"}
SECT = {
    "psle": {
        "mathematics": ("Mathematics", MOE_P, "practice in the style of the PSLE Standard Mathematics paper, MOE 2021 Primary Mathematics Syllabus"),
        "science": ("Science", MOE_P, "practice in the style of the PSLE Science paper, MOE 2023 Primary Science Syllabus"),
        "english-language": ("English Language", MOE_P, "practice in the style of the PSLE English Language paper (Booklet A and B), MOE English Language Syllabus 2020"),
    },
}
BODY_FIX = [(r"\bPrimary [1-6]\b", "the PSLE"), (r"\bSecondary [1-4]\b", "the O-Level"), (r"\bthe the\b", "the")]


def U(slug, dom, title, kb, ks, std, src, short=None, own=None):
    return dict(slug=slug, dom=dom, title=title, short=short or title, kb=kb, ks=ks, std=std, src=src, own=own)


def S(subj, g, *slugs):
    return [(subj, g, s) for s in slugs]


def N(test, slug, keep=None):
    """an AU NAPLAN unit as a source, made Singaporean (sg_exam.sgify); keep: regex of items to keep, "!…" to drop"""
    return [("naplan", test, slug, keep)]


NEG = "!−|negative|minus|below zero|prime|square number|cube number|squared|cubed|index|indices|²|³"


def M(p, *s):
    return S("maths", "primary-%d" % p, *s)


def C(p, *s):
    return S("science", "primary-%d" % p, *s)


def E(p, *s):
    return S("english", "primary-%d" % p, *s)


NA, MG, SP = "Number and Algebra", "Measurement and Geometry", "Statistics"
DIV, CYC, SYS, ENE, INT = "Diversity", "Cycles", "Systems", "Energy", "Interactions"
GR, VO, CO = "Grammar", "Vocabulary", "Reading and Viewing"


def psle_mathematics():
    return [
        U("whole-numbers", NA, "Whole Numbers", "Place value, rounding and the order of operations", "Read and write numbers to 10 million, round, estimate, multiply and divide by 10, 100 and 1000, and work out brackets first.",
          "Whole numbers: place value, rounding and estimation, the four operations and the order of operations.",
          M(4, "numbers-to-100000", "rounding-and-estimation") + M(5, "numbers-to-10-million", "multiplying-and-dividing-by-10-100-1000", "order-of-operations") + N("numeracy", "place-value-rounding-and-negative-numbers", NEG + r"|\d\.\d|decimal") + N("numeracy", "multiplying-and-dividing-by-10-100-and-1000") + N("numeracy", "order-of-operations-squares-and-cubes", NEG)),
        U("factors-multiples-and-the-four-operations", NA, "Factors, Multiples and the Four Operations", "Factors divide exactly; multiples are in the times table", "Find factors, multiples, common factors and common multiples, and multiply and divide whole numbers in word problems.",
          "Factors and multiples, multiplication and division of whole numbers and word problems.",
          M(4, "factors-and-multiples", "multiplication", "division") + M(3, "multiplication-and-division", "addition-and-subtraction") + N("numeracy", "factors-multiples-and-primes", NEG) + N("numeracy", "long-multiplication") + N("numeracy", "long-division") + N("numeracy", "short-division")),
        U("fractions", NA, "Fractions", "Same denominator before you add or subtract", "Mixed numbers and improper fractions, fraction of a set, fractions and division, and the four operations on fractions.",
          "Fractions: equivalent fractions, mixed numbers, fraction of a set, fractions and division, the four operations.",
          M(4, "mixed-numbers-and-improper-fractions", "fraction-of-a-set", "adding-and-subtracting-fractions") + M(5, "fractions-and-division", "adding-and-subtracting-mixed-numbers", "multiplying-fractions") + M(6, "dividing-fractions") + N("numeracy", "adding-and-subtracting-fractions") + N("numeracy", "multiplying-and-dividing-fractions")),
        U("fraction-word-problems", NA, "Fraction Word Problems", "Draw a bar model: find one unit first", "Remainder problems, before-and-after problems and fraction of a remainder, solved with bar models and units.",
          "Word problems on fractions with bar models: fraction of a remainder, before and after, comparison.",
          M(6, "fraction-word-problems", "dividing-fractions") + M(5, "multiplying-fractions", "fractions-and-division") + N("numeracy", "fractions-and-percentages-of-amounts", "!%|per cent") + N("numeracy", "problem-solving", "fraction|half|third|quarter|fifth"), own="fractions:1000"),
        U("decimals", NA, "Decimals", "Line up the decimal points", "Place value of decimals, rounding, the four operations on decimals and decimals in measurement.",
          "Decimals: place value, rounding, the four operations and conversion of measurements.",
          M(4, "decimals", "adding-and-subtracting-decimals", "multiplying-and-dividing-decimals") + M(5, "decimals-and-measurement") + N("numeracy", "place-value-rounding-and-negative-numbers", r"\d\.\d|decimal") + N("numeracy", "decimal-calculations") + N("numeracy", "fractions-decimals-and-percentages", "!%|per cent")),
        U("percentage", NA, "Percentage", "Percentage = part ÷ whole × 100%", "Percentage of a quantity, percentage increase and decrease, discount, GST and interest, and finding the whole from a part.",
          "Percentage: part of a whole, percentage change, discount, GST and simple interest.",
          M(5, "percentage", "discount-gst-and-interest") + M(6, "percentage") + N("numeracy", "fractions-and-percentages-of-amounts", "%|per cent") + N("numeracy", "fractions-decimals-and-percentages", "%|per cent") + N("numeracy", "money-and-financial-maths", "%|per cent|interest|discount")),
        U("ratio", NA, "Ratio", "Equal ratios: multiply or divide every term", "Write ratios, simplify them, find missing terms and solve ratio word problems with units, including before-and-after changes.",
          "Ratio: simplest form, equivalent ratios, ratio and fraction, dividing in a ratio and word problems.",
          M(6, "ratio", "ratio-word-problems") + N("numeracy", "ratio-and-proportion")),
        U("rate-and-average", NA, "Rate and Average", "Average = total ÷ number of items", "Find rates such as cost per item, use them to find totals, and solve average problems, including a new average after a change.",
          "Rate and average: rate as a quantity per unit, average of a set of data and related word problems.",
          M(5, "rate") + M(6, "average") + N("numeracy", "statistics", "mean|average") + N("numeracy", "money-and-financial-maths", "!%|per cent|interest|discount")),
        U("algebra", NA, "Algebra", "A letter stands for an unknown number", "Write algebraic expressions in one variable, simplify them, substitute values and solve simple linear equations.",
          "Algebra: algebraic expressions in one variable, simplifying, evaluating and simple equations.",
          M(6, "algebra") + N("numeracy", "algebra", NEG), own="algebra"),
        U("measurement-time-and-money", MG, "Measurement, Time and Money", "1 km = 1000 m, 1 kg = 1000 g, 1 ℓ = 1000 ml", "Length, mass and volume, time and the 24-hour clock, and money, with conversions and word problems.",
          "Measurement: length, mass, volume of liquid, time and money, with conversion of units.",
          M(3, "length-mass-and-volume", "time", "money") + N("numeracy", "measures-and-conversions") + N("numeracy", "time-and-timetables")),
        U("area-and-perimeter", MG, "Area and Perimeter", "Area of a triangle = ½ × base × height", "Area and perimeter of rectangles, squares, triangles and composite figures.",
          "Area and perimeter: rectangles, squares, triangles and figures made of them.",
          M(3, "area-and-perimeter") + M(4, "area-and-perimeter", "rectangles-and-squares") + M(5, "area-of-triangles") + N("numeracy", "perimeter-area-and-volume", "!volume|cm³|m³|cuboid|prism|litre|ℓ")),
        U("circles", MG, "Circles", "Circumference = πd, area = πr²", "Radius, diameter, circumference and area of circles, semicircles and quarter circles, and figures made with them.",
          "Circles: radius, diameter, circumference and area, semicircles, quarter circles and composite figures.",
          M(6, "area-and-circumference-of-circles"), own="circles:1150"),
        U("volume", MG, "Volume of Cubes and Cuboids", "Volume = length × breadth × height", "Volume of cubes and cuboids in cm³ and ℓ, finding an unknown edge, and water-tank problems.",
          "Volume of cubes and cuboids, volume of liquid and finding an unknown dimension.",
          M(5, "volume-of-cubes-and-cuboids") + M(6, "volume-of-cubes-and-cuboids") + N("numeracy", "perimeter-area-and-volume", "volume|cm³|m³|cuboid|litre|ℓ"), own="volume"),
        U("angles-and-geometry", MG, "Angles and Geometry", "Angles in a triangle add up to 180°", "Angles on a straight line, at a point and vertically opposite; properties of triangles, parallelograms, rhombuses and trapeziums.",
          "Geometry: angles, triangles, special quadrilaterals and finding unknown angles in composite figures.",
          M(4, "angles") + M(5, "angles", "triangles", "parallelograms-rhombuses-and-trapeziums") + M(6, "angles-in-composite-figures") + N("numeracy", "angles")),
        U("symmetry-nets-and-lines", MG, "Symmetry, Nets and Lines", "A line of symmetry folds a figure onto itself", "Line symmetry, nets of solids, and perpendicular and parallel lines.",
          "Geometry: line symmetry, nets of cubes, cuboids, prisms and pyramids, perpendicular and parallel lines.",
          M(4, "line-symmetry", "nets", "rectangles-and-squares") + M(3, "perpendicular-and-parallel-lines", "angles") + N("numeracy", "properties-of-shapes")),
        U("data-analysis", SP, "Data Analysis", "Read the scale before you read a value", "Read and interpret tables, bar graphs, line graphs and pie charts, and solve problems using the data.",
          "Data analysis: tables, bar graphs, line graphs and pie charts.",
          M(4, "tables-line-graphs-and-pie-charts") + M(3, "bar-graphs") + N("numeracy", "statistics", "!mean|average|median|mode|range|probability|chance")),
    ]


def psle_science():
    return [
        U("diversity-of-living-things", DIV, "Diversity of Living Things", "Living things grow, reproduce and respond", "Characteristics of living things and classifying plants, animals, fungi and bacteria by their characteristics.",
          "Diversity of living and non-living things: characteristics of living things and classification.",
          C(3, "living-and-non-living-things", "classifying-living-things")),
        U("materials-and-magnets", DIV, "Materials and Magnets", "Choose a material by its properties", "Properties and uses of materials such as strength, flexibility and waterproofness, and magnets: attraction, repulsion and magnetic materials.",
          "Diversity of materials and their properties; magnets and their properties.",
          C(3, "diversity-of-materials", "magnets")),
        U("life-cycles", CYC, "Life Cycles", "Egg → larva → pupa → adult", "Life cycles of animals with three and four stages and of flowering plants.",
          "Cycles in plants and animals: life cycles.",
          C(3, "life-cycles-of-animals", "life-cycles-of-plants")),
        U("reproduction", CYC, "Reproduction in Plants and Humans", "Pollination → fertilisation → seed", "Pollination, fertilisation, seed dispersal and germination, and human reproduction.",
          "Cycles in plants and animals: reproduction in plants and humans.",
          C(5, "reproduction-in-plants", "reproduction-in-humans")),
        U("matter-and-water", CYC, "Matter and the Water Cycle", "Matter has mass and takes up space", "States of matter, melting, boiling, evaporation and condensation, and the water cycle.",
          "Cycles in matter and water: states of matter, changes of state and the water cycle.",
          C(4, "matter") + C(5, "water-and-changes-of-state", "the-water-cycle")),
        U("plant-systems", SYS, "Plant Systems", "Roots take in water; xylem carries it up", "Plant parts and their functions, the plant transport system and photosynthesis.",
          "Plant systems: parts and functions, transport of water and food, photosynthesis.",
          C(4, "plant-parts-and-functions") + C(5, "plant-transport-system") + C(6, "photosynthesis")),
        U("cells-and-human-body-systems", SYS, "Cells and Human Body Systems", "Cells → tissues → organs → systems", "Cell parts and their functions, and the digestive, respiratory and circulatory systems.",
          "Cell system and human systems: digestive, respiratory and circulatory systems.",
          C(5, "cells", "respiratory-and-circulatory-systems") + C(4, "digestive-system")),
        U("electrical-systems", SYS, "Electrical Systems", "Current flows only in a closed circuit", "Electric circuits, circuit diagrams, conductors and insulators, and series and parallel arrangements.",
          "Electrical system: circuits, circuit diagrams, conductors and insulators.",
          C(5, "electrical-circuits", "conductors-and-circuit-diagrams")),
        U("light-and-heat", ENE, "Light and Heat", "Heat flows from hotter to colder", "Light, reflection and shadows; heat and temperature, gain and loss of heat, and conductors and insulators of heat.",
          "Energy forms and uses: light and heat.",
          C(4, "light-and-shadows", "heat-and-temperature", "heat-conductors-and-insulators")),
        U("energy-and-photosynthesis", ENE, "Energy Forms and Conversion", "Energy changes from one form to another", "Forms of energy, energy conversion in everyday devices and the Sun as the source of energy, including photosynthesis.",
          "Energy forms and uses: energy conversion and photosynthesis.",
          C(6, "energy-forms-and-conversion", "photosynthesis")),
        U("forces", INT, "Forces", "A force is a push or a pull", "Effects of forces, friction, gravitational force and elastic spring force.",
          "Interaction of forces: frictional, gravitational and elastic spring forces.",
          C(6, "forces-and-their-effects", "frictional-force", "gravitational-and-elastic-spring-force")),
        U("interactions-within-the-environment", INT, "Interactions within the Environment", "Arrows show the flow of energy", "Food chains and food webs, habitats, populations and communities, adaptations and the impact of people on the environment.",
          "Interactions within the environment: food chains and webs, adaptations and man's impact.",
          C(6, "food-chains-and-food-webs", "habitats-populations-and-communities", "adaptations", "mans-impact-on-the-environment")),
    ]


def psle_english():
    return [
        U("verbs-and-tenses", GR, "Verbs and Tenses", "Match the tense to the time", "Simple, perfect and progressive tenses, subject–verb agreement, modal verbs and Standard English verb forms.",
          "Grammar: verbs, tenses, subject-verb agreement and modals.",
          E(5, "perfect-and-progressive-tenses", "modal-verbs-and-adverbs-of-possibility", "standard-english") + E(3, "standard-english-verb-forms") + E(4, "modal-verbs-and-possibility")),
        U("sentences-and-clauses", GR, "Sentences and Clauses", "A relative clause adds information about a noun", "Main and subordinate clauses, relative clauses, active and passive voice, and simple, compound and complex sentences.",
          "Grammar: clauses, relative clauses, voice and sentence types.",
          E(5, "main-and-subordinate-clauses", "relative-clauses", "active-and-passive-voice", "subject-and-object") + E(4, "relative-clauses") + E(6, "simple-compound-and-complex-sentences")),
        U("word-classes", GR, "Word Classes", "Nouns name, verbs act, adjectives describe", "Nouns, pronouns, determiners, adjectives, adverbs, prepositions and conjunctions, and expanded noun phrases.",
          "Grammar: word classes, determiners, pronouns and noun phrases.",
          E(5, "word-classes") + E(3, "determiners-and-pronouns", "expanded-noun-phrases", "pronouns-and-nouns-for-cohesion") + E(6, "types-of-noun")),
        U("punctuation", GR, "Punctuation", "Apostrophes show ownership or missing letters", "Apostrophes, quotation marks, commas, colons, semi-colons, dashes, brackets and hyphens.",
          "Grammar: punctuation.",
          E(5, "apostrophes", "quotation-marks", "colons-semi-colons-and-dashes", "parenthesis-and-commas", "hyphens-ellipsis-and-bullet-points") + E(4, "brackets-dashes-and-commas", "commas-to-clarify-meaning", "fronted-adverbials") + E(3, "direct-speech", "plural-and-possessive-s")),
        U("vocabulary", VO, "Vocabulary", "Use the sentence to find the meaning", "Synonyms and antonyms, prefixes and suffixes, word roots and figurative language.",
          "Vocabulary: meanings of words in context, word formation and figurative language.",
          E(5, "synonyms-antonyms-and-cohesion", "suffixes") + E(3, "prefixes", "suffixes") + E(4, "verb-prefixes", "verbs-with-suffixes") + E(6, "greek-and-latin-roots", "figurative-language")),
        U("spelling-and-editing", VO, "Spelling and Editing", "Check homophones and tricky spellings", "Homophones, spelling patterns, silent letters and words often misspelt, as in the editing section.",
          "Vocabulary: spelling, homophones and editing for spelling.",
          E(5, "homophones-and-tricky-spellings") + E(3, "homophones", "spelling-patterns") + E(4, "ie-ei-and-ough", "silent-letters")),
        U("formal-language-and-text-types", CO, "Formal Language and Text Types", "Formal writing avoids contractions and slang", "Formal and informal language, the subjunctive, purpose and audience, text types, discourse markers and narrative perspective.",
          "Reading and viewing, writing: register, text types and cohesion.",
          E(5, "the-subjunctive-and-formal-language") + E(6, "formal-and-informal-language", "purpose-and-text-types", "discourse-markers", "narrative-perspective", "poetic-forms")),
    ]


def units(exam, sect):
    return {("psle", "mathematics"): psle_mathematics, ("psle", "science"): psle_science,
            ("psle", "english-language"): psle_english}[(exam, sect)]()
