# -*- coding: utf-8 -*-
"""Units of the ASVAB practice (us/asvab): the ASVAB subtests (official-asvab.com), sources = this site's US content
paths plus own makers (us_asvab_own.MAKERS)."""

NAME = "ASVAB"
OA = "https://www.officialasvab.com/applicants/whats-on-the-test/"
SECT = {
    "arithmetic-reasoning": ("Arithmetic Reasoning", OA, "practice in the style of the ASVAB Arithmetic Reasoning (AR) subtest"),
    "mathematics-knowledge": ("Mathematics Knowledge", OA, "practice in the style of the ASVAB Mathematics Knowledge (MK) subtest"),
    "word-knowledge": ("Word Knowledge", OA, "practice in the style of the ASVAB Word Knowledge (WK) subtest"),
    "paragraph-comprehension": ("Paragraph Comprehension", OA, "practice in the style of the ASVAB Paragraph Comprehension (PC) subtest"),
    "general-science": ("General Science", OA, "practice in the style of the ASVAB General Science (GS) subtest"),
    "electronics-information": ("Electronics Information", OA, "practice in the style of the ASVAB Electronics Information (EI) subtest"),
    "auto-and-shop-information": ("Auto and Shop Information", OA, "practice in the style of the ASVAB Auto Information (AI) and Shop Information (SI) subtests"),
    "mechanical-comprehension": ("Mechanical Comprehension", OA, "practice in the style of the ASVAB Mechanical Comprehension (MC) subtest"),
}
ORDER = ["arithmetic-reasoning", "mathematics-knowledge", "word-knowledge", "paragraph-comprehension", "general-science",
         "electronics-information", "auto-and-shop-information", "mechanical-comprehension"]
BODY_FIX = [(r"\b(?:Grade [1-8]|grades? [1-8]|seventh|eighth|sixth)( |-)graders?\b", "test takers"),
            (r"\bIn (?:Grade|grade) [1-8], ", ""), (r"\b(?:Grade|grade) [1-8] ", ""), (r"\bon the (?:SAT|ACT)\b", "on the ASVAB"),
            (r"\b(?:SAT|ACT) (?:questions?|passages?)\b", "test questions")]

import us_asvab_own
OWN = {k: v for k, v in us_asvab_own.MAKERS.items()}
T = us_asvab_own.TEXT


def U(slug, dom, title, kb, ks, std, src, short=None, own=None, drop=None, code=None, cap=None, body=None, faq=None):
    d = dict(slug=slug, code=code or dom, dom=dom, title=title, short=short or title[:60], kb=kb, ks=ks, std=std, src=src, own=own, drop=drop, cap=cap)
    if body:
        d["body"], d["faq"] = body, faq or []
    return d


def P(prefix, *slugs):
    return ["%s/%s" % (prefix, s) for s in slugs]


M6, M7, M8, A1, GE = "us/math/grade-6", "us/math/grade-7", "us/math/grade-8", "us/math/algebra-1", "us/math/geometry"
SM, AM, SRW, AR_ = "us/sat/math", "us/act/math", "us/sat/reading-and-writing", "us/act/reading"
E4, E6, E8, E9, E11 = "us/ela/grade-4", "us/ela/grade-6", "us/ela/grade-8", "us/ela/grades-9-10", "us/ela/grades-11-12"
S6, S7, S8 = "us/science/grade-6", "us/science/grade-7", "us/science/grade-8"
SB, SC, SP, SE = "us/science/biology", "us/science/chemistry", "us/science/physics", "us/science/earth-and-space-science"


def arithmetic_reasoning():
    D = "Arithmetic Reasoning"
    return [
        U("percents-and-money", D, "Percents and Money",
          "Percent means per hundred", "Discounts, sales tax, tips, commission, percent change and simple interest in everyday problems.",
          "Word problems with percents, discounts, tax, commission, percent change and simple interest",
          P(M7, "percent-problems") + P(M6, "percents") + P(SM, "percentages"),
          own=[(420, "ar_percent"), (120, "ar_number")], cap=60),
        U("ratios-rates-and-proportions", D, "Ratios, Rates and Proportions",
          "Set up the proportion", "Ratios, sharing in a ratio, unit rates, proportions, scale and unit conversions.",
          "Word problems with ratios, rates, proportions, scale and unit conversions",
          P(M6, "ratios", "unit-rates", "ratio-tables", "converting-units-with-ratios") + P(M7, "proportional-relationships", "unit-rates-with-fractions", "scale-drawings")
          + P(SM, "ratios-rates-proportions-and-units"), own=[(200, "ar_measure"), (120, "ar_number")], cap=60),
        U("distance-time-and-work", D, "Distance, Time and Work",
          "Distance = rate × time", "Distance, speed and time, travel in opposite directions, average speed and work-rate problems.",
          "Word problems with distance, rate and time, average speed and combined work",
          P(AM, "ratios-percentages-and-rates") + P(M7, "rational-number-word-problems"), own=[(520, "ar_motion"), (120, "ar_measure")], cap=80),
        U("averages-and-number-problems", D, "Averages and Number Problems",
          "Average = total ÷ count", "Averages, needed scores, consecutive integers, ages, making change and interest.",
          "Word problems with averages, number relationships, money and interest",
          P(M6, "mean-median-mode-range") + P(M7, "rational-number-word-problems") + P(SM, "one-variable-data"),
          own=[(480, "ar_number"), (120, "ar_percent")], cap=80),
    ]


def mathematics_knowledge():
    D = "Mathematics Knowledge"
    return [
        U("number-properties-and-operations", D, "Number Properties and Operations",
          "Know your factors and primes", "Factors and multiples, primes, fractions and decimals, order of operations, exponents and roots.",
          "Number theory, fractions, decimals, order of operations, exponents, roots and scientific notation",
          P(M6, "gcf-and-lcm", "exponents-order-of-operations", "divide-fractions-by-fractions", "decimal-operations", "absolute-value-and-ordering")
          + P(M8, "exponent-rules", "square-and-cube-roots", "scientific-notation", "rational-and-irrational-numbers") + P(AM, "number-and-quantity")),
        U("algebra", D, "Algebra",
          "Isolate the variable", "Expressions, linear equations and inequalities, systems, factoring and quadratic equations.",
          "Algebraic expressions, linear equations and inequalities, systems of equations, polynomials, factoring and quadratics",
          P(A1, "multi-step-equations", "multi-step-and-compound-inequalities", "polynomial-operations", "factoring-polynomials", "solving-quadratics-by-factoring", "systems-of-linear-equations")
          + P(M7, "simplifying-expressions") + P(SM, "linear-equations-in-one-variable", "equivalent-expressions")),
        U("geometry-and-measurement", D, "Geometry and Measurement",
          "Know the area and volume formulas", "Angles, triangles, the Pythagorean theorem, circles, area, perimeter and volume.",
          "Angles and lines, triangles, quadrilaterals, circles, area, perimeter, volume and the coordinate plane",
          P(M7, "angle-relationships", "circles-area-and-circumference", "area-surface-area-volume") + P(M8, "pythagorean-theorem", "volume-of-cylinders-cones-spheres", "angle-relationships-parallel-lines")
          + P(GE, "triangle-angle-theorems", "polygons-and-quadrilaterals") + P(SM, "lines-angles-and-triangles", "area-and-volume", "circles")),
    ]


def word_knowledge():
    D = "Word Knowledge"
    return [
        U("synonyms", D, "Synonyms",
          "Find the word closest in meaning", "Choose the word that most nearly means the same as the given word.",
          "Vocabulary: choose the word closest in meaning to a given word",
          ["uk/11-plus/verbal-reasoning/synonyms"] + P(E6, "word-relationships-and-analogies") + ["us/ela/grade-4/synonyms-and-antonyms"]
          + P(E11, "academic-vocabulary") + P(E9, "nuances-in-word-meaning"), drop=r"one from each group|same relationship|relationship between"),
        U("words-in-context", D, "Words in Context",
          "Let the sentence define the word", "Use the sentence around a word to find its meaning, including words with more than one meaning.",
          "Vocabulary in context: determine the meaning of a word as it is used in a sentence",
          P(SRW, "words-in-context") + P(E8, "shades-of-connotation") + P(E6, "connotation-and-denotation") + P(E9, "nuances-in-word-meaning")),
    ]


def paragraph_comprehension():
    D = "Paragraph Comprehension"
    return [
        U("main-idea-and-details", D, "Main Idea and Details",
          "The main idea is what the details share", "Find the main idea, locate stated details and choose the best summary of a short passage.",
          "Read short passages to identify the main idea and find stated details",
          P(AR_, "key-ideas-and-details") + P(SRW, "central-ideas-and-details") + P(E6, "central-idea")),
        U("inferences-and-purpose", D, "Inferences and Author’s Purpose",
          "Read between the lines", "Draw conclusions, find the author’s purpose and tone, and tell what a passage suggests.",
          "Read short passages to draw inferences and determine the author’s purpose and tone",
          P(AR_, "inferences-and-authors-view", "craft-and-structure") + P(SRW, "inferences", "text-structure-and-purpose")),
    ]


def general_science():
    D = "General Science"
    return [
        U("life-science", D, "Life Science",
          "Cells, systems, ecosystems", "Cells, human body systems, nutrition and health, genetics, ecology and classification.",
          "Life science: cells, the human body, health, heredity, ecosystems and the classification of living things",
          P(S6, "cells-and-cell-theory", "body-systems") + P(S7, "photosynthesis", "interactions-in-ecosystems") + P(S8, "genes-and-mutations")
          + P(SB, "homeostasis-and-feedback", "punnett-squares-and-heredity", "energy-flow-and-matter-cycling")),
        U("physical-science", D, "Physical Science",
          "Matter and energy follow laws", "Atoms and the periodic table, chemical reactions, motion and force, energy, heat, light and sound.",
          "Physical science: matter, chemistry, motion, forces, energy, heat, waves and electricity",
          P(S7, "atoms-and-molecules", "properties-and-chemical-reactions") + P(SC, "periodic-table-and-trends", "types-of-chemical-reactions")
          + P(S8, "forces-and-motion", "kinetic-energy", "wave-properties") + P(SP, "newtons-laws-and-net-force", "wave-properties")),
        U("earth-and-space-science", D, "Earth and Space Science",
          "Earth’s systems and the sky", "Rocks and plate tectonics, weather and climate, the water cycle, the solar system and the universe.",
          "Earth and space science: geology, weather, climate, oceans, the solar system and stars",
          P(S6, "the-water-cycle", "air-masses-and-weather") + P(S7, "plate-tectonics", "the-rock-cycle") + P(S8, "earth-moon-sun-system", "scale-of-the-solar-system")
          + P(SE, "the-sun-and-nuclear-fusion", "plate-tectonics-and-crust-age", "stars-and-the-origin-of-elements")),
    ]


def electronics_information():
    D = "Electronics Information"
    return [
        U("circuits-and-components", D, "Circuits and Components",
          "V = I × R", "Ohm’s law, power, series and parallel circuits, resistor color codes, components, meters and electrical safety.",
          "Electrical circuits, current, voltage, resistance and power; electronic components; measuring instruments; AC and DC; wiring and safety",
          P(SP, "electric-and-magnetic-fields", "electromagnetism-and-induction") + P(S8, "electric-and-magnetic-forces"),
          own=[(560, "ei_ohm"), (300, "ei_color"), (60, "ei_facts")], cap=90, body=T["circuits"][0], faq=T["circuits"][1] + T["components"][1]),
    ]


def auto_and_shop_information():
    D = "Auto and Shop Information"
    return [
        U("automotive-systems", D, "Automotive Systems",
          "Know the part and its system", "Engine, cooling, fuel, ignition, electrical, drivetrain, brakes and suspension, with common problems.",
          "Automotive systems and parts, the four-stroke cycle, troubleshooting, tires and fuel economy",
          [], own=[(700, "auto"), (820, "auto_calc")], cap=150, body=T["auto"][0], faq=T["auto"][1]),
        U("shop-tools-and-fasteners", D, "Shop Tools and Fasteners",
          "The right tool for the job", "Saws, chisels, planes, wrenches, pliers, measuring tools, fasteners, nail sizes and board feet.",
          "Hand and power tools, measuring and layout tools, fasteners, nail sizes, lumber and board feet",
          [], own=[(700, "shop"), (800, "shop_calc")], cap=150, body=T["shop"][0], faq=T["shop"][1]),
    ]


def mechanical_comprehension():
    D = "Mechanical Comprehension"
    return [
        U("levers-pulleys-and-gears", D, "Levers, Pulleys and Gears",
          "Trade force for distance", "Levers and balance, pulleys and block and tackle, gears and belts, inclined planes and work.",
          "Simple machines and mechanical advantage: levers, pulleys, gears, inclined planes, work",
          P(SP, "energy-conversion-and-efficiency") + P(S8, "potential-energy"),
          own=[(800, "mc_lever"), (40, "mc_facts")], cap=150, body=T["machines"][0], faq=T["machines"][1]),
        U("forces-motion-and-fluids", D, "Forces, Motion and Fluids",
          "Pressure = force ÷ area", "Forces and motion, springs, pressure, hydraulics, and how structures stay stable.",
          "Forces, motion, springs, pressure, hydraulics and structural stability",
          P(SP, "motion-and-kinematics", "newtons-laws-and-net-force", "momentum-and-collisions") + P(S8, "forces-and-motion", "gravity-and-mass"),
          own=[(500, "mc_fluid"), (40, "mc_facts"), (200, "mc_lever")], cap=120, body=T["fluids"][0], faq=T["fluids"][1]),
    ]


def units(area):
    return globals()[area.replace("-", "_")]()
