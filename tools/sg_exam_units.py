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
    "o-level": {
        "mathematics": ("Mathematics", SEAB + "o-level/syllabuses", "practice in the style of the GCE O-Level Mathematics (4052) papers"),
        "additional-mathematics": ("Additional Mathematics", SEAB + "o-level/syllabuses", "practice in the style of the GCE O-Level Additional Mathematics (4049) papers"),
        "physics": ("Physics", SEAB + "o-level/syllabuses", "practice in the style of the GCE O-Level Physics (6091) multiple-choice paper"),
        "chemistry": ("Chemistry", SEAB + "o-level/syllabuses", "practice in the style of the GCE O-Level Chemistry (6092) multiple-choice paper"),
        "biology": ("Biology", SEAB + "o-level/syllabuses", "practice in the style of the GCE O-Level Biology (6093) multiple-choice paper"),
        "english-language": ("English Language", SEAB + "o-level/syllabuses", "practice in the style of the GCE O-Level English Language (1184) papers"),
        "computing": ("Computing", SEAB + "o-level/syllabuses", "practice in the style of the GCE O-Level Computing (7155) written paper"),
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


def SM(s, *x):
    return S("maths", "secondary-%d" % s, *x)


def JC(j, *x):
    return S("maths", "jc-%d" % j, *x)


def UKAL(*x):
    return S("ukal", "year-12", *x)


def SC(s, *x):
    return S("science", "secondary-%d" % s, *x)


def UKS(y, *x):
    return S("uk-science", "year-%d" % y, *x)


def UKC(y, *x):
    return S("uk-computing", "year-%d" % y, *x)


def SE(s, *x):
    return S("english", "secondary-%d" % s, *x)


def CS(s, *x):
    return S("computer-science", "secondary-%d" % s, *x)


GM, SPR = "Geometry and Measurement", "Statistics and Probability"
ALG, GT, CAL = "Algebra", "Geometry and Trigonometry", "Calculus"


def ol_mathematics():
    return [
        U("numbers-and-percentages", NA, "Numbers and Percentages", "Round only at the end of the working", "Primes, HCF and LCM, integers, approximation and significant figures, and percentage increase and decrease.",
          "Numbers and their operations, approximation and estimation, percentage.",
          SM(1, "primes-hcf-and-lcm", "integers-and-the-number-line", "approximation-and-estimation", "percentage")),
        U("indices-and-standard-form", NA, "Indices and Standard Form", "Same base: add the powers when you multiply", "Laws of indices with zero, negative and fractional indices, and calculations in standard form.",
          "Numbers and their operations: indices and standard form.",
          SM(3, "indices", "standard-form")),
        U("ratio-rate-and-proportion", NA, "Ratio, Rate and Proportion", "Direct: y = kx. Inverse: y = k/x", "Ratio, rate and speed, direct and inverse proportion and map scales.",
          "Ratio and proportion, rate and speed, map scales.",
          SM(1, "ratio", "rate-and-speed") + SM(2, "direct-and-inverse-proportion", "map-scales")),
        U("algebraic-expressions-and-formulae", NA, "Algebraic Expressions and Formulae", "Factorise fully: take out the HCF first", "Substitution, simplifying, expansion and factorisation, algebraic fractions, changing the subject and number patterns.",
          "Algebraic expressions and formulae, number patterns.",
          SM(1, "algebraic-expressions-and-substitution", "simplifying-linear-expressions", "number-patterns") + SM(2, "expansion-and-factorisation", "algebraic-fractions", "changing-the-subject-of-a-formula")),
        U("equations-and-inequalities", NA, "Equations and Inequalities", "Flip the sign when you divide by a negative", "Linear and fractional equations, simultaneous equations, and linear and simultaneous inequalities.",
          "Equations and inequalities: linear, fractional and simultaneous.",
          SM(1, "linear-equations") + SM(2, "simultaneous-equations", "linear-inequalities") + SM(3, "fractional-equations", "simultaneous-linear-inequalities")),
        U("quadratic-equations", NA, "Quadratic Equations", "Make one side zero before you factorise", "Solving quadratic equations by factorisation, completing the square and the formula, and word problems.",
          "Equations and inequalities: quadratic equations.",
          SM(2, "quadratic-equations") + SM(3, "quadratic-formula-and-completing-the-square", "quadratic-equation-word-problems")),
        U("functions-and-graphs", NA, "Functions and Graphs", "The turning point is halfway between the roots", "Quadratic graphs and their turning points, and graphs of power and exponential functions.",
          "Functions and graphs: quadratic, power and exponential graphs.",
          SM(2, "quadratic-graphs") + SM(3, "sketching-quadratic-graphs", "power-and-exponential-graphs")),
        U("coordinate-geometry", GM, "Coordinate Geometry", "Gradient = rise ÷ run", "Gradient, length and midpoint of a line segment, and the equation of a straight line.",
          "Coordinate geometry: gradient, length and equation of a line.",
          SM(1, "linear-graphs-and-gradient") + SM(3, "coordinate-geometry")),
        U("angles-and-polygons", GM, "Angles, Triangles and Polygons", "Interior angles sum to (n − 2) × 180°", "Angles on parallel lines, properties of triangles and quadrilaterals, and angle sums of polygons.",
          "Geometry: angles, triangles, quadrilaterals and polygons.",
          SM(1, "angles-triangles-and-quadrilaterals", "parallel-lines-and-polygons")),
        U("congruence-and-similarity", GM, "Congruence and Similarity", "Area scales by k², volume by k³", "Tests for congruent and similar triangles, and ratios of lengths, areas and volumes of similar figures.",
          "Congruence and similarity.",
          SM(2, "congruence-and-similarity") + SM(3, "congruent-and-similar-triangles", "area-and-volume-of-similar-figures")),
        U("pythagoras-and-trigonometry", GM, "Pythagoras and Trigonometry", "SOH CAH TOA for right-angled triangles", "Pythagoras’ theorem, trigonometric ratios, sine and cosine rules, bearings, angles of elevation and problems in 3D.",
          "Pythagoras’ theorem and trigonometry.",
          SM(2, "pythagoras-theorem", "trigonometric-ratios") + SM(3, "sine-and-cosine-rules", "bearings-and-angles-of-elevation") + SM(4, "problems-in-three-dimensions")),
        U("circles", GM, "Circles", "Angle at centre = 2 × angle at circumference", "Symmetry and angle properties of circles, arc length, sector area and radians.",
          "Properties of circles, arc length and sector area.",
          SM(3, "symmetry-properties-of-circles", "angle-properties-of-circles", "arc-length-sector-area-and-radians")),
        U("mensuration", GM, "Mensuration", "Volume of a cone is one third of the cylinder", "Perimeter and area, and volume and surface area of prisms, cylinders, cones, pyramids and spheres.",
          "Mensuration: area, volume and surface area.",
          SM(1, "perimeter-and-area", "volume-and-surface-area-of-prisms-and-cylinders") + SM(2, "volume-of-cones-and-spheres")),
        U("vectors", GM, "Vectors in Two Dimensions", "AB = OB − OA", "Column vectors, magnitude, addition and scalar multiples, and vector geometry.",
          "Vectors in two dimensions.",
          SM(4, "vectors", "vector-geometry")),
        U("sets-and-venn-diagrams", NA, "Sets and Venn Diagrams", "Count the intersection only once", "Set notation, union, intersection and complement, and Venn diagram problems.",
          "Set language and notation, Venn diagrams.",
          SM(4, "sets-and-venn-diagrams")),
        U("data-analysis", SPR, "Data Analysis", "The median is the middle value in order", "Mean, median and mode, stem-and-leaf diagrams, grouped data, cumulative frequency, box plots and standard deviation.",
          "Data handling and analysis.",
          SM(2, "mean-median-and-mode", "stem-and-leaf-diagrams", "frequency-tables-and-grouped-data") + SM(4, "cumulative-frequency-and-box-plots", "standard-deviation")),
        U("probability", SPR, "Probability", "And: multiply. Or: add", "Probability of single and combined events, possibility diagrams and tree diagrams.",
          "Probability of single and combined events.",
          SM(2, "probability") + SM(4, "probability-of-combined-events")),
    ]


def ol_additional_mathematics():
    return [
        U("quadratic-functions", ALG, "Quadratic Functions", "Complete the square to find the turning point", "Completing the square, maximum and minimum values, the discriminant and conditions for a quadratic to be always positive.",
          "Quadratic functions: completing the square, maximum and minimum, nature of roots.",
          UKAL("quadratics") + SM(3, "sketching-quadratic-graphs", "quadratic-formula-and-completing-the-square")),
        U("equations-and-inequalities", ALG, "Equations and Inequalities", "Sketch the curve to solve a quadratic inequality", "Simultaneous linear and non-linear equations, quadratic inequalities and the discriminant of a line meeting a curve.",
          "Equations and inequalities: simultaneous equations and quadratic inequalities.",
          UKAL("equations-and-inequalities") + JC(1, "equations-and-inequalities")),
        U("surds", ALG, "Indices and Surds", "Rationalise by multiplying by the conjugate", "Laws of indices, simplifying surds, rationalising the denominator and equations with surds.",
          "Indices and surds.",
          UKAL("indices-and-surds") + SM(3, "indices")),
        U("polynomials-and-partial-fractions", ALG, "Polynomials and Partial Fractions", "f(a) = 0 means (x − a) is a factor", "The remainder and factor theorems, factorising cubics, and partial fractions.",
          "Polynomials and partial fractions.",
          UKAL("polynomials-and-the-factor-theorem") + JC(2, "partial-fractions")),
        U("binomial-expansions", ALG, "Binomial Expansions", "The general term is nCr a^(n−r) b^r", "The binomial theorem for positive integer n, the general term and the term independent of x.",
          "Binomial expansions.",
          UKAL("binomial-expansion") + JC(1, "binomial-expansion"), own="binomial:400"),
        U("exponential-and-logarithmic-functions", ALG, "Exponential and Logarithmic Functions", "log(ab) = log a + log b", "Laws of logarithms, change of base, exponential and logarithmic equations and their graphs.",
          "Exponential and logarithmic functions.",
          UKAL("exponentials-and-logarithms") + SM(3, "power-and-exponential-graphs")),
        U("coordinate-geometry", GT, "Coordinate Geometry", "Perpendicular gradients multiply to −1", "Parallel and perpendicular lines, midpoints, areas of polygons and the equation of a circle.",
          "Coordinate geometry in two dimensions: lines and circles.",
          UKAL("straight-lines-and-circles") + SM(3, "coordinate-geometry")),
        U("trigonometric-functions-and-identities", GT, "Trigonometric Functions and Identities", "sin²x + cos²x = 1", "Graphs of trigonometric functions, identities, addition and double angle formulae and trigonometric equations.",
          "Trigonometric functions, identities and equations.",
          UKAL("trigonometry") + JC(1, "trigonometric-functions-and-formulae")),
        U("differentiation", CAL, "Differentiation", "dy/dx = 0 at a stationary point", "Derivatives of powers, products, quotients and composite functions, gradients, tangents and normals, and stationary points.",
          "Differentiation and its applications.",
          UKAL("differentiation") + JC(1, "differentiation", "differentiation-techniques")),
        U("integration", CAL, "Integration", "Add + c to every indefinite integral", "Integration as the reverse of differentiation, definite integrals and the area under a curve.",
          "Integration and its applications.",
          UKAL("integration") + JC(2, "integration")),
    ]


MEC, THE, WAV, ELE, NUC = "Measurement and Motion", "Thermal Physics", "Waves", "Electricity and Magnetism", "Radioactivity"


def ol_physics():
    return [
        U("measurement-and-kinematics", MEC, "Measurement and Kinematics", "Gradient of a velocity–time graph = acceleration", "Physical quantities and units, speed, velocity and acceleration, and distance–time and velocity–time graphs.",
          "Physical quantities, units and measurement; kinematics.",
          SC(3, "physical-quantities-units-and-measurement", "kinematics")),
        U("dynamics-and-forces", MEC, "Dynamics, Moments and Pressure", "Resultant force = mass × acceleration", "Newton’s laws, friction, mass and weight, moments, centre of gravity and pressure.",
          "Dynamics, turning effect of forces, pressure.",
          SC(3, "dynamics", "turning-effect-of-forces", "pressure") + SC(2, "forces-and-pressure")),
        U("energy-work-and-power", MEC, "Energy, Work and Power", "Energy is never created or destroyed", "Kinetic and potential energy, conservation of energy, work done, power and efficiency.",
          "Energy, work and power.",
          SC(3, "energy") + SC(2, "energy-and-work-done")),
        U("thermal-physics", THE, "Thermal Physics", "Heat flows from hotter to colder", "The kinetic particle model, conduction, convection and radiation, and specific heat capacity and latent heat.",
          "Kinetic particle model of matter, thermal processes, thermal properties of matter.",
          SC(3, "kinetic-particle-model-of-matter", "thermal-processes", "thermal-properties-of-matter") + SC(2, "heat-transfer-and-its-effects")),
        U("waves-and-light", WAV, "Waves, Light and the EM Spectrum", "v = fλ for every wave", "Wave properties, sound, reflection and refraction of light, lenses and the electromagnetic spectrum.",
          "General wave properties, electromagnetic spectrum, light.",
          SC(3, "general-wave-properties", "light", "electromagnetic-spectrum") + SC(1, "ray-model-of-light")),
        U("electricity", ELE, "Electricity", "V = IR: current is the same everywhere in series", "Static electricity, current, potential difference, resistance, series and parallel circuits and practical electricity.",
          "Static electricity, current of electricity, D.C. circuits, practical electricity.",
          SC(4, "static-electricity", "current-of-electricity", "dc-circuits", "practical-electricity") + SC(2, "electrical-systems")),
        U("magnetism-and-electromagnetism", ELE, "Magnetism and Electromagnetism", "A changing magnetic field induces a voltage", "Magnets and magnetic fields, the magnetic effect of a current, the motor effect and electromagnetic induction.",
          "Magnetism, electromagnetism, electromagnetic induction.",
          SC(4, "magnetism", "electromagnetism", "electromagnetic-induction")),
        U("radioactivity", NUC, "Radioactivity", "After one half-life, half the nuclei are left", "Structure of the atom, alpha, beta and gamma radiation, half-life and safety.",
          "Radioactivity.",
          SC(4, "radioactivity")),
    ]


def ol_chemistry():
    MA, CR, PE, OC = "Matter: Structures and Properties", "Chemical Reactions", "Patterns in the Periodic Table", "Chemistry in a Sustainable World"
    return [
        U("experimental-chemistry-and-separation", MA, "Experimental Chemistry and Separation", "A pure substance has a sharp melting point", "Apparatus, methods of separation and purification, tests for purity, and qualitative analysis of ions and gases.",
          "Experimental chemistry and qualitative analysis.",
          SC(3, "experimental-chemistry", "qualitative-analysis") + SC(1, "separation-techniques")),
        U("atomic-structure-and-bonding", MA, "Atomic Structure and Bonding", "Ionic bonds form between metals and non-metals", "Atoms, isotopes and electron arrangement, ionic, covalent and metallic bonding, and the properties of their structures.",
          "Particulate nature of matter, chemical bonding and structure.",
          SC(3, "particulate-nature-of-matter", "chemical-bonding-and-structure") + SC(1, "atoms-and-molecules", "elements-compounds-and-mixtures")),
        U("chemical-calculations", CR, "Chemical Calculations", "Moles = mass ÷ molar mass", "Relative masses, the mole, concentration, reacting masses, gas volumes, percentage yield and purity.",
          "Chemical calculations.",
          SC(3, "chemical-calculations")),
        U("acids-bases-and-salts", CR, "Acids, Bases and Salts", "Acid + base → salt + water", "Properties of acids and bases, pH, neutralisation, types of oxides and preparation of salts.",
          "Acid–base chemistry.",
          SC(3, "acid-base-chemistry") + SC(2, "acids-and-alkalis")),
        U("redox-chemistry", CR, "Redox Chemistry", "Oxidation is loss of electrons", "Oxidation states, oxidising and reducing agents, the reactivity series, extraction of metals and electrolysis.",
          "Redox chemistry.",
          SC(4, "redox-chemistry") + SC(2, "chemical-changes") + UKS(9, "reactivity-and-extraction") + UKS(10, "chemical-changes") + UKS(12, "redox-and-inorganic-chemistry") + [("uk-science", "year-8", "chemical-reactions", r"oxid|reduc|rust|displac|electron|reactiv|metal"),
                                                                       ("uk-science", "year-10", "energy-changes", r"cell|batter|electrode|oxid|reduc|electron"),
                                                                       ("uk-science", "year-11", "using-resources", r"extract|ore\b|oxid|reduc|rust|corros|metal|blast furnace")]),
        U("periodic-table", PE, "Patterns in the Periodic Table", "Group number = electrons in the outer shell", "Trends across periods and down groups, Group 1, Group 17, the noble gases and transition elements.",
          "Patterns in the Periodic Table.",
          SC(4, "patterns-in-the-periodic-table") + UKS(8, "periodic-table", "metals-and-non-metals") + UKS(10, "atomic-structure-and-the-periodic-table")),
        U("energetics-and-rates", CR, "Energetics and Rates of Reaction", "Higher temperature means more effective collisions", "Exothermic and endothermic reactions, energy profiles, bond energies and factors affecting the rate of reaction.",
          "Chemical energetics, rate of reactions.",
          SC(4, "chemical-energetics", "rate-of-reactions")),
        U("organic-chemistry", OC, "Organic Chemistry", "Alkenes decolourise bromine water", "Fuels and crude oil, alkanes, alkenes, alcohols, carboxylic acids, esters and polymers.",
          "Organic chemistry.",
          SC(4, "organic-chemistry") + UKS(11, "organic-chemistry", "using-resources") + UKS(12, "organic-chemistry-alkanes-alkenes-and-alcohols")),
        U("maintaining-air-quality", OC, "Maintaining Air Quality", "Catalytic converters remove CO and NO", "Composition of air, air pollutants and their sources, the greenhouse effect and climate change.",
          "Maintaining air quality.",
          SC(4, "maintaining-air-quality")),
    ]


def ol_biology():
    CL, HU, PL, CO, GE, EC = "Cell Biology", "Human Physiology", "Plant Physiology", "Coordination and Disease", "Genetics and Reproduction", "Ecology"
    return [
        U("cells-and-movement-of-substances", CL, "Cells and Movement of Substances", "Water moves from dilute to concentrated solution", "Cell structure and organisation, diffusion, osmosis and active transport.",
          "Cell structure and organisation, movement of substances.",
          SC(3, "cell-structure-and-organisation", "movement-of-substances") + SC(1, "cells")),
        U("biological-molecules-and-nutrition", HU, "Biological Molecules and Nutrition", "Enzymes are specific to their substrate", "Carbohydrates, fats and proteins, food tests, enzymes, and digestion and absorption in humans.",
          "Biological molecules, nutrition in humans.",
          SC(3, "biological-molecules", "nutrition-in-humans") + SC(2, "human-digestive-system")),
        U("plant-nutrition-and-transport", PL, "Plant Nutrition and Transport", "Xylem carries water; phloem carries sugars", "Photosynthesis, leaf structure, limiting factors, transpiration and transport in flowering plants.",
          "Nutrition and transport in flowering plants.",
          SC(3, "nutrition-and-transport-in-flowering-plants") + SC(2, "transport-systems-in-living-things")),
        U("transport-and-respiration-in-humans", HU, "Transport and Respiration in Humans", "Arteries carry blood away from the heart", "The heart, blood vessels and blood, gas exchange, and aerobic and anaerobic respiration.",
          "Transport in humans, respiration in humans.",
          SC(3, "transport-in-humans", "respiration-in-humans") + UKS(8, "breathing-and-gas-exchange", "respiration") + UKS(10, "organisation-and-enzymes")),
        U("excretion-homeostasis-and-coordination", CO, "Excretion, Homeostasis and Coordination", "Negative feedback restores the set point", "The kidneys, homeostasis, blood glucose and temperature control, the nervous system and the eye.",
          "Excretion in humans, homeostasis, coordination and response.",
          SC(4, "excretion-in-humans", "homeostasis-coordination-and-response") + UKS(11, "homeostasis-and-hormones")),
        U("infectious-diseases", CO, "Infectious Diseases", "Antibiotics kill bacteria, not viruses", "Pathogens, transmission, the immune response, vaccination and antibiotic resistance.",
          "Infectious diseases in humans.",
          SC(4, "infectious-diseases") + UKS(10, "infection-and-response") + UKS(9, "health-and-drugs")),
        U("molecular-genetics-and-inheritance", GE, "Molecular Genetics and Inheritance", "Aa × Aa gives a 3 : 1 ratio", "DNA, genes and protein synthesis, monohybrid crosses, codominance, sex determination and variation.",
          "Molecular genetics, inheritance.",
          SC(4, "molecular-genetics", "inheritance")),
        U("reproduction", GE, "Reproduction", "Pollination comes before fertilisation", "Asexual and sexual reproduction, reproduction in flowering plants and in humans, and the menstrual cycle.",
          "Reproduction.",
          SC(4, "reproduction") + SC(2, "human-sexual-reproductive-system") + UKS(7, "human-reproduction", "plant-reproduction") + UKS(10, "cell-division")),
        U("organisms-and-their-environment", EC, "Organisms and their Environment", "About 10% of energy passes to the next level", "Food chains and webs, energy flow, the carbon cycle, and the effects of people on ecosystems.",
          "Organisms and their environment.",
          SC(4, "organisms-and-their-environment") + SC(2, "interactions-within-ecosystems")),
    ]


def ol_english():
    WR, RD, LU = "Writing and Representing", "Reading and Viewing", "Language Use"
    return [
        U("editing-for-grammar-and-spelling", LU, "Editing for Grammar and Spelling", "Read the whole sentence before you correct a word", "Spot and correct errors in spelling, confused words and grammar, as in the editing section.",
          "Editing: grammar, spelling and word choice.",
          SE(4, "proofreading-and-accuracy") + SE(3, "commonly-misspelt-words") + SE(1, "commonly-confused-words") + SE(2, "commonly-misused-words") + E(5, "homophones-and-tricky-spellings") + E(3, "homophones")),
        U("sentence-structure-and-punctuation", LU, "Sentence Structure and Punctuation", "A semi-colon joins two complete sentences", "Phrases and clauses, sentence functions and openers, and punctuation for clarity and effect.",
          "Grammar: sentence structure and punctuation.",
          SE(2, "phrases-and-clauses", "punctuation-for-effect") + SE(1, "sentence-functions", "sentence-openers")),
        U("vocabulary-and-tone", RD, "Vocabulary, Tone and Attitude", "Connotation is the feeling a word carries", "Meanings of words in context, connotation, tone and mood, and the writer’s attitude.",
          "Comprehension: vocabulary in context, tone and attitude.",
          SE(3, "connotations") + SE(4, "nineteenth-century-vocabulary", "writers-attitude-and-tone") + SE(1, "tone-and-mood")),
        U("language-for-effect", RD, "Language for Effect", "Say what the device does, not only its name", "Imagery, figurative language, sound devices and rhetorical and persuasive techniques.",
          "Comprehension: language used for effect.",
          SE(2, "rhetorical-devices", "poetic-devices", "advanced-literary-devices") + SE(1, "persuasive-techniques")),
        U("narrative-and-descriptive-writing", WR, "Narrative and Descriptive Writing", "Show, don’t tell", "Narrative structure, characterisation, sensory description and structural devices and shifts.",
          "Continuous writing: narrative and descriptive.",
          SE(3, "narrative-structure", "sensory-description") + SE(1, "structural-devices", "characterisation") + SE(4, "structural-shifts")),
        U("argumentative-and-situational-writing", WR, "Argumentative and Situational Writing", "Purpose, audience and context decide the register", "Argument structure, text types and conventions, non-fiction forms, spoken language and comparing writers.",
          "Situational and argumentative writing.",
          SE(2, "argument-structure", "genre-conventions") + SE(3, "forms-of-non-fiction-writing") + SE(4, "spoken-language-features", "comparing-writers")),
    ]


def ol_computing():
    D, SY, AL, PR = "Data and Information", "Systems and Communications", "Abstraction and Algorithms", "Programming"
    return [
        U("number-systems", D, "Number Systems", "Each place is worth twice the place to its right", "Binary, denary and hexadecimal, conversions between them, and units of storage.",
          "Number systems.",
          CS(3, "units-binary-and-hexadecimal")),
        U("data-representation-and-error-detection", D, "Data Representation and Error Detection", "A check digit catches typing mistakes", "Characters, images and sound as data, parity, checksums and check digits.",
          "Data representation, data validation and verification.",
          CS(3, "characters-images-and-sound") + CS(4, "error-detection-and-check-digits")),
        U("spreadsheets", D, "Spreadsheets", "$A$1 does not change when you copy the formula", "Formulas and functions, relative and absolute references, IF, COUNTIF and lookups.",
          "Spreadsheets.",
          CS(3, "spreadsheets-and-functions", "spreadsheet-lookups-and-what-if-analysis")),
        U("computer-architecture-and-logic-gates", SY, "Computer Architecture and Logic Gates", "AND gives 1 only when both inputs are 1", "The processor, buses, memory and storage, AND, OR and NOT gates, truth tables and logic circuits.",
          "Computer architecture and logic gates.",
          CS(3, "computer-architecture", "boolean-logic") + CS(4, "memory-and-storage") + UKC(10, "systems-architecture", "memory-and-storage", "systems-software") + UKC(12, "processors-and-architecture")),
        U("networks-security-and-ethics", SY, "Networks, Security and Ethics", "Encryption makes data unreadable without the key", "Network types and topologies, protocols, threats and defences, the PDPA, the Computer Misuse Act and intellectual property.",
          "Networking and security; impact of computing on society.",
          CS(4, "networks-and-topologies", "network-security") + CS(3, "ethics-law-and-society")),
        U("algorithms-and-trace-tables", AL, "Algorithms and Trace Tables", "Follow the code one line at a time", "Problem decomposition, flowcharts and pseudocode, trace tables, and searching and sorting.",
          "Problem analysis and algorithm design.",
          CS(3, "computational-thinking-and-algorithms", "trace-tables") + CS(4, "searching-and-sorting-algorithms")),
        U("programming-in-python", PR, "Programming in Python", "Indexing starts at 0", "Data types, strings, selection, iteration, functions, lists and files in Python.",
          "Programming.",
          CS(3, "programming-fundamentals", "data-types-and-string-handling") + CS(4, "functions-and-random-numbers", "lists-and-file-handling")),
        U("testing-and-robust-programs", AL, "Testing and Robust Programs", "Test normal, boundary and invalid data", "Validation, test data, syntax, logic and run-time errors, and programming languages and IDEs.",
          "Software engineering: testing and debugging.",
          CS(4, "producing-robust-programs", "programming-languages-and-ides")),
    ]


def units(exam, sect):
    return {("psle", "mathematics"): psle_mathematics, ("psle", "science"): psle_science,
            ("psle", "english-language"): psle_english,
            ("o-level", "mathematics"): ol_mathematics, ("o-level", "additional-mathematics"): ol_additional_mathematics,
            ("o-level", "physics"): ol_physics, ("o-level", "chemistry"): ol_chemistry, ("o-level", "biology"): ol_biology,
            ("o-level", "english-language"): ol_english, ("o-level", "computing"): ol_computing}[(exam, sect)]()
