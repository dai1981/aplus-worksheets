# -*- coding: utf-8 -*-
"""
Ontario / Math / Grades 9-12 (secondary). Grade 9: MTH1W (2021). Grade 10: MPM2D (2005).
Grade 11: MCR3U Functions. Grade 12: MHF4U Advanced Functions, MCV4U Calculus and Vectors (vectors), MDM4U Data Management (2007).
The units are ported (xport) from the US high school, US Grade 7-8 and UK generators with a new seed, Ontario names,
$ and ¢, Canadian spelling and number style (4536, 12 345).
  python3 caon_hsm.py [grade-9|...|slug ...]     seed: 230000 + 1000 * grade + sort
"""
import re
import sys
import xport as X
import ca_cs
from uk_sci import uk_text

GIRLS = ["Olivia", "Emma", "Maya", "Zoe", "Amira", "Mei", "Chloe", "Priya", "Leah", "Hana", "Ava", "Sofia"]
BOYS = ["Liam", "Noah", "Aiden", "Lucas", "Owen", "Arjun", "Ethan", "Jayden", "Benjamin", "Mateo", "Nathan", "Kai"]
PLACES = ["Toronto", "Ottawa", "Hamilton", "Kingston", "Sudbury", "Waterloo", "Barrie", "Guelph"]


def cad(v):
    from fractions import Fraction as F
    v = F(v)
    if 0 < v < 1:
        return "%d¢" % int(v * 100)
    if v.denominator == 1:
        return "$" + X.comma_space(v)
    return "$" + X.comma_space(int(v)) + "." + ("%02d" % int(round((v - int(v)) * 100)))


def fix(s):
    s = uk_text(s)
    s = s.replace("m∠", "∠")
    s = re.sub(r"\b(milli|centi|kilo)?liter(s?)\b", lambda m: (m.group(1) or "") + "litre" + m.group(2), s)
    s = re.sub(r"\b(milli|centi|kilo)?meter(s?)\b", lambda m: (m.group(1) or "") + "metre" + m.group(2), s)
    for a, b in ca_cs.FIX:
        s = re.sub(a, b, s)
    return s


WORDS = [("Algebra 1", "Grade 9"), ("Algebra 2", "Grade 11"), ("Precalculus", "Grade 12"), ("O-Level", "Grade 10"), ("GCSE", "Grade 10"),
         ("pupils", "students"), ("Pupils", "Students"), ("pence", "cents"), ("pounds", "dollars")]
LEAKS = (r"£|\bpence\b|\bVAT\b|\bGST\b|\bHST\b|GCSE|\bKS[34]\b|\bUK\b|Britain|British|England|Singapore|\bS\$|\d\s?(?:feet|foot|ft)\b|\binch(?:es)?\b|"
         r"\bmiles?\b|\bmph\b|°F|\bgallons?\b|\blb\b|\bounces?\b|\byards?\b|\bU\.S\.|\bUSA\b|America|Common Core|CCSS|\bSAT\b|\bACT\b|Algebra [12]\b|"
         r"Precalculus|Texas|California|Florida|Chicago|New York|\bstate\b")
METRIC = [(" ft³", " m³"), (" ft²", " m²"), (" ft/s", " m/s"), ("square feet", "square metres"), ("cubic feet", "cubic metres"), ("nearest foot", "nearest metre"),
          (" feet", " metres"), (" foot", " metre"), (" ft", " m"), ("a mile", "a kilometre"), ("per mile", "per kilometre"), (" miles", " km"), (" mile", " km"),
          (" mph", " km/h"), ("per pound", "per kilogram"), (" lb", " kg"), ("-gallon", "-litre"), (" gallons", " litres"), (" gallon", " litre"),
          (" inches", " cm"), (" inch", " cm")]
T2 = "<i>t</i><sup>2</sup>"
IREP = [
    ("−16%s + 32<i>t</i>. Which is the factored form" % T2, [("16", "5"), ("32", "10")]),
    ("−16%s + 64<i>t</i> + 4 feet. When does it reach" % T2, [("−16", "−5"), ("+ 64<i>t</i>", "+ 20<i>t</i>"), ("feet", "metres"), ("After 64 seconds", "After 20 seconds"), ("−64 ÷ (−32)", "−20 ÷ (−10)")]),
    ("What is the maximum height of the ball in <i>h</i> = −16", [("−16", "−5"), ("+ 64<i>t</i>", "+ 20<i>t</i>"), ("68 ft", "24 m"), ("64 ft", "20 m"), ("4 ft", "4 m"), ("132 ft", "44 m"), ("−64 + 128 + 4", "−20 + 40 + 4")]),
    ("−16%s + 40<i>t</i> + 5. When does it hit the ground" % T2, [("−16%s + 40<i>t</i> + 5" % T2, "−5%s + 12<i>t</i> + 4" % T2), ("2.6 s", "2.7 s"), ("0.1 s", "0.3 s"), ("2.5 s", "2.4 s"), ("5.0 s", "5.4 s"),
                                                               ("(−40 − √(1600 + 320)) ÷ (−32) = (40 + 43.8) ÷ 32", "(−12 − √(144 + 80)) ÷ (−10) = (12 + 15.0) ÷ 10")]),
    ("−16%s + 64<i>t</i>. When does it land" % T2, [("−16", "−5"), ("64<i>t</i>", "20<i>t</i>"), ("After 16 seconds", "After 5 seconds"), ("After 64 seconds", "After 20 seconds")]),
    ("A rock is dropped from 144 ft", [("144 ft", "45 m"), ("144 − 16", "45 − 5"), ("16<i>t</i><sup>2</sup> = 144", "5<i>t</i><sup>2</sup> = 45"), ("After 12 seconds", "After 15 seconds")]),
    ("−16%s + 48<i>t</i>. At what times" % T2, [("−16", "−5"), ("48<i>t</i>", "15<i>t</i>"), ("32 ft", "10 m"), ("− 32 = 0", "− 10 = 0")]),
    ("A thermostat is set to 68 °F", [("68 °F", "20 °C"), ("3 °F", "2 °C"), ("− 68|", "− 20|"), ("&gt; 3", "&gt; 2"), ("&lt; 3", "&lt; 2"), ("− 3| &gt; 68", "− 2| &gt; 20"),
                                      ("“More than 3 away from 68”", "“More than 2 away from 20”"), ("− 68 &gt;", "− 20 &gt;")]),
    ("The temperature goes from 50°F", [("50°F", "10°C"), ("62°F", "22°C"), ("°F", "°C"), ("(62 − 50)", "(22 − 10)")]),
    ("A ball is dropped from a 64 ft tower", [("64 ft", "20 m"), ("≤ 64", "≤ 20"), ("≥ 64", "≥ 20"), ("in feet", "in metres"), ("0 ft", "0 m")]),
]
CFG = X.Country("ca-on", GIRLS, BOYS, PLACES, cad, X.comma_space, WORDS, LEAKS, fix)

URL9 = "https://www.dcp.edu.gov.on.ca/en/curriculum/secondary-mathematics/courses/mth1w"
URL10 = "https://www.edu.gov.on.ca/eng/curriculum/secondary/math910curr.pdf"
URL1112 = "https://www.edu.gov.on.ca/eng/curriculum/secondary/math1112currb.pdf"
COURSE = {9: ("MTH1W", "Mathematics, Grade 9"), 10: ("MPM2D", "Principles of Mathematics, Grade 10, Academic"), 11: ("MCR3U", "Functions, Grade 11, University Preparation"),
          "MHF4U": ("MHF4U", "Advanced Functions, Grade 12, University Preparation"), "MCV4U": ("MCV4U", "Calculus and Vectors, Grade 12, University Preparation"),
          "MDM4U": ("MDM4U", "Mathematics of Data Management, Grade 12, University Preparation")}

# (grade, sort, slug, source, course key, strand, std, title, short, meta topics, extra)
UNITS = [
    (9, 1, "exponent-laws", "gen_us_math_g8_exponent_rules", 9, "B: Number",
     "Use the exponent laws with integer bases and exponents, including zero and negative exponents, to simplify numerical and algebraic expressions.",
     "Exponent Laws", "Exponent laws", "the product, quotient and power laws, zero and negative exponents", {}),
    (9, 2, "simplifying-algebraic-expressions", "gen_us_math_g7_simplifying_expressions", 9, "C: Algebra",
     "Simplify algebraic expressions by collecting like terms and applying the distributive property.",
     "Simplifying Algebraic Expressions", "Algebraic expressions", "like terms, the distributive property and equivalent expressions", {}),
    (9, 3, "solving-linear-equations", "gen_us_math_a1_multi_step_equations", 9, "C: Algebra",
     "Create and solve equations with variables on both sides, brackets and fractions, and check solutions.",
     "Solving Linear Equations", "Linear equations", "multi-step equations, variables on both sides, brackets and fractions", {}),
    (9, 4, "rearranging-formulas", "gen_us_math_a1_literal_equations", 9, "C: Algebra",
     "Rearrange formulas to isolate a variable and use them to solve problems.",
     "Rearranging Formulas", "Rearranging formulas", "isolating a variable in a formula and using formulas", {}),
    (9, 5, "slope-and-rate-of-change", "gen_us_math_g8_slope", 9, "C: Algebra",
     "Determine the slope of a line from a graph, two points, a table of values and an equation, and interpret it as a rate of change.",
     "Slope and Rate of Change", "Slope", "rise over run, slope from two points and tables, and rate of change", {}),
    (9, 6, "linear-relations", "gen_us_math_a1_forms_of_linear_equations", 9, "C: Algebra",
     "Represent linear relations with equations of the form y = mx + b and other forms, and identify the slope and y-intercept.",
     "Linear Relations and Their Equations", "Linear relations", "y = mx + b, standard form, slope and y-intercept", {}),
    (9, 7, "scatter-plots-and-lines-of-best-fit", "gen_uk_maths_y9_scatter_graphs_and_correlation", 9, "D: Data",
     "Collect and analyse two-variable data with scatter plots, describe the correlation and use a line of best fit to make predictions.",
     "Scatter Plots and Lines of Best Fit", "Scatter plots", "correlation, outliers and lines of best fit",
     dict(rep=[("scatter graphs", "scatter plots"), ("scatter graph", "scatter plot"), ("Scatter graphs", "Scatter plots"), ("Scatter graph", "Scatter plot")])),
    (9, 8, "volume-of-prisms-cylinders-cones-and-spheres", "gen_us_math_g8_volume_of_cylinders_cones_spheres", 9, "E: Geometry and Measurement",
     "Solve problems involving the volume of prisms, pyramids, cylinders, cones and spheres.",
     "Volume of Cylinders, Cones and Spheres", "Volume", "the volume of cylinders, cones and spheres", {}),
    (9, 9, "angle-properties", "gen_us_math_g8_angle_relationships_parallel_lines", 9, "E: Geometry and Measurement",
     "Solve problems involving angle properties of intersecting and parallel lines and of triangles.",
     "Angle Properties and Parallel Lines", "Angle properties", "angles on parallel lines, triangles and exterior angles", {}),
    (9, 10, "simple-and-compound-interest", "gen_uk_maths_y9_compound_interest_and_growth", 9, "F: Financial Literacy",
     "Compare simple and compound interest, and solve problems involving percentages, interest, growth and depreciation.",
     "Simple and Compound Interest", "Interest", "percent multipliers, simple and compound interest and depreciation", {}),
    (10, 1, "solving-linear-systems", "gen_us_math_a1_systems_of_linear_equations", 10, "Analytic Geometry",
     "Solve systems of two linear equations by graphing, substitution and elimination, and solve problems.",
     "Solving Linear Systems", "Linear systems", "graphing, substitution, elimination and word problems", {}),
    (10, 2, "midpoint-and-length-of-a-line-segment", "gen_us_math_ge_distance_and_midpoint_formulas", 10, "Analytic Geometry",
     "Determine the midpoint and length of a line segment and solve problems using analytic geometry.",
     "Midpoint and Length of a Line Segment", "Midpoint and length", "the midpoint formula, the length of a line segment and problems", {}),
    (10, 3, "equations-of-circles", "gen_us_math_ge_equations_of_circles", 10, "Analytic Geometry",
     "Develop and use the equation of a circle centred at the origin and solve related problems.",
     "Equations of Circles", "Circles", "x² + y² = r², centre and radius, and points on a circle", {}),
    (10, 4, "multiplying-polynomials", "gen_us_math_a1_polynomial_operations", 10, "Quadratic Relations of the Form y = ax² + bx + c",
     "Expand and simplify second-degree polynomial expressions, including binomial products.",
     "Multiplying Polynomials", "Multiplying polynomials", "adding, subtracting and multiplying polynomials and binomial products", {}),
    (10, 5, "factoring-polynomials", "gen_us_math_a1_factoring_polynomials", 10, "Quadratic Relations of the Form y = ax² + bx + c",
     "Factor polynomial expressions: common factors, trinomials and the difference of squares.",
     "Factoring Polynomials", "Factoring", "common factors, trinomials and the difference of squares", {}),
    (10, 6, "solving-quadratic-equations-by-factoring", "gen_us_math_a1_solving_quadratics_by_factoring", 10, "Quadratic Relations of the Form y = ax² + bx + c",
     "Solve quadratic equations by factoring and interpret the roots as the zeros of a quadratic relation.",
     "Solving Quadratic Equations by Factoring", "Quadratic equations", "factoring, zeros and word problems", {}),
    (10, 7, "quadratic-formula-and-completing-the-square", "gen_us_math_a1_quadratic_formula_and_completing_the_square", 10, "Quadratic Relations of the Form y = ax² + bx + c",
     "Complete the square to find the vertex form, and solve quadratic equations using the quadratic formula.",
     "The Quadratic Formula and Completing the Square", "Quadratic formula", "completing the square, vertex form and the quadratic formula", {}),
    (10, 8, "graphing-quadratic-relations", "gen_us_math_a1_graphing_quadratic_functions", 10, "Quadratic Relations of the Form y = ax² + bx + c",
     "Sketch and interpret graphs of quadratic relations: vertex, axis of symmetry, intercepts and maximum or minimum values.",
     "Graphing Quadratic Relations", "Quadratic graphs", "the vertex, axis of symmetry, intercepts and maximum or minimum values", {}),
    (10, 9, "similar-triangles", "gen_us_math_ge_similar_triangles", 10, "Trigonometry",
     "Solve problems using the properties of similar triangles.",
     "Similar Triangles", "Similar triangles", "scale factors, corresponding sides and indirect measurement", {}),
    (10, 10, "primary-trigonometric-ratios", "gen_us_math_ge_right_triangle_trigonometry", 10, "Trigonometry",
     "Use the primary trigonometric ratios to solve problems involving right triangles.",
     "Primary Trigonometric Ratios", "Trigonometric ratios", "sine, cosine and tangent, missing sides and angles", {}),
    (10, 11, "sine-law-and-cosine-law", "gen_us_math_ge_law_of_sines_and_cosines", 10, "Trigonometry",
     "Solve problems involving acute triangles using the sine law and the cosine law.",
     "The Sine Law and the Cosine Law", "Sine and cosine laws", "the sine law, the cosine law and acute triangles",
     dict(rep=[("Law of Sines", "sine law"), ("law of sines", "sine law"), ("Law of Cosines", "cosine law"), ("law of cosines", "cosine law"),
               ("Laws of Sines and Cosines", "Sine Law and Cosine Law")])),
    (11, 1, "functions-and-function-notation", "gen_us_math_a1_function_notation", 11, "Characteristics of Functions",
     "Represent functions with function notation and evaluate functions.",
     "Functions and Function Notation", "Function notation", "the definition of a function and evaluating f(x)", {}),
    (11, 2, "domain-and-range", "gen_us_math_a1_domain_and_range", 11, "Characteristics of Functions",
     "Determine the domain and range of functions from graphs, tables and equations.",
     "Domain and Range", "Domain and range", "domain and range from graphs, tables, equations and contexts", {}),
    (11, 3, "inverse-functions", "gen_us_math_a2_composition_and_inverse_functions", 11, "Characteristics of Functions",
     "Determine the inverse of a function and its properties.",
     "Inverse Functions", "Inverse functions", "finding inverses, composition and graphs of inverses", {}),
    (11, 4, "transformations-of-functions", "gen_us_math_a2_transformations_of_functions", 11, "Characteristics of Functions",
     "Apply transformations to parent functions: vertical and horizontal translations, stretches, compressions and reflections.",
     "Transformations of Functions", "Transformations", "translations, stretches, compressions and reflections of functions", {}),
    (11, 5, "rational-expressions", "gen_us_math_a2_rational_expressions", 11, "Characteristics of Functions",
     "Simplify rational expressions, and state restrictions on the variable.",
     "Rational Expressions", "Rational expressions", "simplifying, multiplying, dividing, adding and subtracting rational expressions", {}),
    (11, 6, "exponent-laws-and-rational-exponents", "gen_us_math_a1_rational_exponents", 11, "Exponential Functions",
     "Evaluate powers with rational exponents and simplify expressions using the exponent laws.",
     "Rational Exponents", "Rational exponents", "radicals and rational exponents and the exponent laws", {}),
    (11, 7, "exponential-functions", "gen_us_math_a1_exponential_growth_and_decay", 11, "Exponential Functions",
     "Identify and represent exponential functions, and solve problems involving exponential growth and decay.",
     "Exponential Functions: Growth and Decay", "Exponential functions", "growth and decay, growth factors and exponential models", {}),
    (11, 8, "trigonometric-identities", "gen_us_math_pc_trigonometric_identities", 11, "Trigonometric Functions",
     "Prove simple trigonometric identities using the Pythagorean identity and the quotient identity.",
     "Trigonometric Identities", "Trig identities", "the Pythagorean and quotient identities and simplifying", {}),
    (11, 9, "sequences-and-series", "gen_us_math_a2_sequences_and_series", 11, "Discrete Functions",
     "Determine terms of arithmetic and geometric sequences and the sums of arithmetic and geometric series.",
     "Sequences and Series", "Sequences and series", "arithmetic and geometric sequences and series", {}),
    (12, 1, "polynomial-functions", "gen_us_math_a2_polynomial_functions_and_zeros", "MHF4U", "Polynomial and Rational Functions",
     "Identify and describe key features of polynomial functions: degree, end behaviour, zeros and multiplicity.",
     "Polynomial Functions", "Polynomial functions", "degree, end behaviour, zeros and multiplicity", {}),
    (12, 2, "dividing-polynomials-and-the-factor-theorem", "gen_us_math_a2_polynomial_division_and_remainder_theorem", "MHF4U", "Polynomial and Rational Functions",
     "Divide polynomials and use the remainder and factor theorems to factor polynomials.",
     "Dividing Polynomials and the Factor Theorem", "Factor theorem", "long and synthetic division, the remainder theorem and the factor theorem", {}),
    (12, 3, "rational-functions", "gen_us_math_pc_rational_functions_and_asymptotes", "MHF4U", "Polynomial and Rational Functions",
     "Determine key features of rational functions: vertical and horizontal asymptotes, holes and intercepts.",
     "Rational Functions and Asymptotes", "Rational functions", "vertical and horizontal asymptotes, holes and intercepts", {}),
    (12, 4, "logarithms", "gen_us_math_a2_logarithms_and_their_properties", "MHF4U", "Exponential and Logarithmic Functions",
     "Evaluate logarithms and use the laws of logarithms to simplify expressions.",
     "Logarithms and Their Laws", "Logarithms", "evaluating logarithms and the laws of logarithms", {}),
    (12, 5, "exponential-and-logarithmic-equations", "gen_us_math_a2_exponential_and_logarithmic_equations", "MHF4U", "Exponential and Logarithmic Functions",
     "Solve exponential and logarithmic equations, and solve problems arising from real-world applications.",
     "Exponential and Logarithmic Equations", "Log equations", "solving exponential and logarithmic equations and applications", {}),
    (12, 6, "radian-measure-and-the-unit-circle", "gen_us_math_a2_unit_circle_and_radians", "MHF4U", "Trigonometric Functions",
     "Understand radian measure, convert between degrees and radians, and determine exact trigonometric ratios on the unit circle.",
     "Radian Measure and the Unit Circle", "Radians", "radians and degrees, arc length and exact values on the unit circle", {}),
    (12, 7, "graphs-of-sinusoidal-functions", "gen_us_math_a2_graphs_of_sine_and_cosine", "MHF4U", "Trigonometric Functions",
     "Graph sinusoidal functions in radians and determine amplitude, period, phase shift and vertical translation.",
     "Graphs of Sinusoidal Functions", "Sinusoidal graphs", "amplitude, period, phase shift and midline", {}),
    (12, 8, "compound-angle-formulas", "gen_us_math_pc_sum_and_difference_formulas", "MHF4U", "Trigonometric Functions",
     "Use the compound angle formulas to determine exact values and to prove identities.",
     "Compound Angle Formulas", "Compound angles", "sum and difference formulas and exact values", dict(swap={"one_app": "APP"})),
    (12, 9, "solving-trigonometric-equations", "gen_us_math_pc_solving_trigonometric_equations", "MHF4U", "Trigonometric Functions",
     "Solve linear and quadratic trigonometric equations in a given interval.",
     "Solving Trigonometric Equations", "Trig equations", "linear and quadratic trigonometric equations in an interval", {}),
    (12, 10, "introduction-to-vectors", "gen_us_math_pc_vectors", "MCV4U", "Geometry and Algebra of Vectors",
     "Represent vectors geometrically and algebraically, and determine their magnitude and direction.",
     "Introduction to Vectors", "Vectors", "magnitude and direction, components and unit vectors", {}),
    (12, 11, "vector-operations", "gen_us_math_pc_vector_operations", "MCV4U", "Geometry and Algebra of Vectors",
     "Perform operations on vectors: addition, subtraction, scalar multiplication and the dot product.",
     "Vector Operations and the Dot Product", "Vector operations", "addition, scalar multiplication and the dot product", dict(rep=[(" lb", " N")])),
    (12, 12, "permutations-and-combinations", "gen_us_math_pc_permutations_and_combinations", "MDM4U", "Counting and Probability",
     "Solve counting problems using the fundamental counting principle, permutations and combinations.",
     "Permutations and Combinations", "Counting", "the counting principle, factorials, permutations and combinations", {}),
    (12, 13, "pascals-triangle-and-the-binomial-theorem", "gen_us_math_pc_binomial_theorem", "MDM4U", "Counting and Probability",
     "Use Pascal’s triangle and the binomial theorem to expand binomials and solve counting problems.",
     "Pascal’s Triangle and the Binomial Theorem", "Binomial theorem", "Pascal’s triangle, binomial coefficients and expansions", {}),
    (12, 14, "expected-value-and-probability-distributions", "gen_us_math_pc_expected_value", "MDM4U", "Probability Distributions",
     "Determine expected values of discrete probability distributions and solve problems.",
     "Probability Distributions and Expected Value", "Expected value", "discrete probability distributions and expected value", {}),
    (12, 15, "the-normal-distribution", "gen_us_math_a2_normal_distribution", "MDM4U", "Statistical Analysis",
     "Recognise and describe normal distributions, and use z-scores to solve problems.",
     "The Normal Distribution", "Normal distribution", "the empirical rule, z-scores and percentiles", {}),
]


def _app_metric(r):
    """the AP projectile item in metres: R = v² sin 2θ / 9.8"""
    import math
    import gen_us_math_pc_sum_and_difference_formulas as M
    if r.random() < 0.6:
        it = ORIG_APP.setdefault("f", M.one_app)(r)
        if it is not None and "ft/s" not in it["q"] + it["e"]:
            return it
    v = r.choice([10, 12, 14, 15, 18, 20, 25])
    ang = r.choice([15, 20, 30, 35, 40, 50, 60, 75])
    rng = v * v * math.sin(math.radians(2 * ang)) / 9.8
    right = "%d m" % round(rng)
    wr = ["%d m" % round(v * v * math.sin(math.radians(ang)) / 9.8), "%d m" % round(2 * v * v * math.sin(math.radians(ang)) / 9.8), "%d m" % round(v * v / 9.8)]
    if len(set(wr + [right])) < 4:
        return None
    q = ("A ball is kicked at %d m/s at an angle of %d° above the ground. Its range is <i>R</i> = <i>v</i>² sin 2θ / 9.8 metres. "
         "To the nearest metre, how far does it travel?" % (v, ang))
    return M.T(q, right, wr, "<i>R</i> = %d² × sin %d° ÷ 9.8 = %d × %.4f ÷ 9.8 ≈ <b>%s</b>. Use sin 2θ, not 2 sin θ." % (v, 2 * ang, v * v, math.sin(math.radians(2 * ang)), right))


ORIG_APP = {}


def code_of(g, course, strand):
    c, name = COURSE[course]
    if g == 9:
        return "MTH1W, Strand %s" % strand
    return "%s: %s" % (c, strand)


def domain_of(g, course, strand):
    if g == 9:
        return strand.split(": ", 1)[1]
    if g == 12:
        return "%s: %s" % (COURSE[course][0], {"MHF4U": "Advanced Functions", "MCV4U": "Calculus and Vectors", "MDM4U": "Data Management"}[course])
    return strand


def build(slug, grade=None):
    for (g, sort, s, src, course, strand, std, title, short, topics, extra) in UNITS:
        if s != slug or (grade and g != grade):
            continue
        c, cname = COURSE[course]
        url = URL9 if g == 9 else URL10 if g == 10 else URL1112
        seo = "Grade %d Math (%s): %s Worksheets (Ontario)" % (g, c, title)
        if len(seo) > 95:
            seo = "Grade %d Math (%s): %s Worksheets (Ontario)" % (g, c, short)
        meta = "Free Ontario Grade %d math worksheets (%s) on %s: %s. 100 practice questions with answers and a printable worksheet." % (g, c, short[:1].lower() + short[1:], topics)
        extra = dict(extra)
        if extra.get("swap", {}).get("one_app") == "APP":
            import gen_us_math_pc_sum_and_difference_formulas as M
            ORIG_APP["f"] = M.one_app
            extra["swap"] = {"one_app": _app_metric}
        rep = list(extra.pop("rep", ())) + METRIC
        X.port(CFG, src, 230000 + 1000 * g + sort, "grade-%d" % g, s, sort, code_of(g, course, strand), domain_of(g, course, strand),
               std + " (summary of the Ontario curriculum, %s %s)" % (c, cname), title, seo, short, meta, url, rep=rep, irep=IREP, **extra)
        return
    raise KeyError(slug)


if __name__ == "__main__":
    for u in UNITS:
        if len(sys.argv) < 2 or "grade-%d" % u[0] in sys.argv[1:] or u[2] in sys.argv[1:]:
            build(u[2], u[0])
