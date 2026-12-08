# -*- coding: utf-8 -*-
"""
B.C. / Math / Grades 10-12: Foundations of Mathematics and Pre-calculus 10, Pre-calculus 11, Pre-calculus 12 (BC's Curriculum).
grade slugs: foundations-and-pre-calculus-10, pre-calculus-11, pre-calculus-12.
The units are ported (xport) from the US high school and US Grade 8 generators with a new seed, B.C. names and places,
$ and ¢, Canadian spelling and metric units (the same conversions as caon_hsm).
  python3 cabc_hsm.py [grade|slug ...]     seed: 240000 + 1000 * n + sort  (n: 10, 11, 12)
"""
import sys
import xport as X
import caon_hsm as ON

GIRLS = ["Olivia", "Ava", "Chloe", "Simran", "Jasleen", "Mei", "Ji-woo", "Hana", "Sofia", "Emma", "Leah", "Nadia"]
BOYS = ["Liam", "Ethan", "Noah", "Arjun", "Harjot", "Wei", "Mateo", "Lucas", "Kai", "Owen", "Ryan", "Ben"]
PLACES = ["Vancouver", "Victoria", "Kelowna", "Kamloops", "Nanaimo", "Prince George", "Surrey", "Burnaby"]
CFG = X.Country("ca-bc", GIRLS, BOYS, PLACES, ON.cad, X.comma_space, ON.WORDS, ON.LEAKS + r"|Ontario|\bHST\b", ON.fix)

GRADE = {10: "foundations-and-pre-calculus-10", 11: "pre-calculus-11", 12: "pre-calculus-12",
         31: "foundations-of-mathematics-11", 32: "foundations-of-mathematics-12"}
NAME = {10: "Foundations of Mathematics and Pre-calculus 10", 11: "Pre-calculus 11", 12: "Pre-calculus 12",
        31: "Foundations of Mathematics 11", 32: "Foundations of Mathematics 12"}
URL = {10: "https://curriculum.gov.bc.ca/curriculum/mathematics/10/foundations-of-mathematics-and-pre-calculus",
       11: "https://curriculum.gov.bc.ca/curriculum/mathematics/11/pre-calculus", 12: "https://curriculum.gov.bc.ca/curriculum/mathematics/12/pre-calculus",
       31: "https://curriculum.gov.bc.ca/curriculum/mathematics/11/foundations-of-mathematics",
       32: "https://curriculum.gov.bc.ca/curriculum/mathematics/12/foundations-of-mathematics"}

# (n, sort, slug, source, domain, std, title, short, meta topics, extra)
UNITS = [
    (10, 1, "primary-trigonometric-ratios", "gen_us_math_ge_right_triangle_trigonometry", "Trigonometry",
     "Use the primary trigonometric ratios to solve right triangles, including angles of elevation and depression.",
     "Primary Trigonometric Ratios", "Trigonometry", "sine, cosine and tangent, missing sides and angles, and elevation and depression", {}),
    (10, 2, "exponent-laws-and-rational-exponents", "gen_us_math_a1_rational_exponents", "Number",
     "Use the exponent laws with integral and rational exponents and convert between powers and radicals.",
     "Exponent Laws and Rational Exponents", "Exponents", "integral and rational exponents and radicals", {}),
    (10, 3, "multiplying-polynomials", "gen_us_math_a1_polynomial_operations", "Algebra",
     "Multiply polynomial expressions, including binomial products and special products.",
     "Multiplying Polynomials", "Multiplying polynomials", "adding, subtracting and multiplying polynomials", {}),
    (10, 4, "factoring-polynomials", "gen_us_math_a1_factoring_polynomials", "Algebra",
     "Factor polynomial expressions: greatest common factor, trinomials and the difference of squares.",
     "Factoring Polynomials", "Factoring", "common factors, trinomials and the difference of squares", {}),
    (10, 5, "relations-and-functions", "gen_us_math_a1_function_notation", "Relations and Functions",
     "Represent relations and functions with words, tables, graphs and function notation, and evaluate functions.",
     "Relations and Functions", "Functions", "the definition of a function and function notation", {}),
    (10, 6, "domain-and-range", "gen_us_math_a1_domain_and_range", "Relations and Functions",
     "Determine the domain and range of relations and functions from graphs, tables, equations and contexts.",
     "Domain and Range", "Domain and range", "domain and range from graphs, tables, equations and contexts", {}),
    (10, 7, "slope-and-linear-functions", "gen_us_math_a1_forms_of_linear_equations", "Linear Functions",
     "Determine the slope of a line and write linear functions in slope-intercept, point-slope and general form.",
     "Slope and Linear Functions", "Linear functions", "slope, slope-intercept form, point-slope form and general form", {}),
    (10, 8, "systems-of-linear-equations", "gen_us_math_a1_systems_of_linear_equations", "Linear Functions",
     "Solve systems of linear equations graphically and algebraically, and solve problems.",
     "Systems of Linear Equations", "Linear systems", "graphing, substitution, elimination and word problems", {}),
    (10, 9, "arithmetic-sequences", "gen_us_math_a1_arithmetic_and_geometric_sequences", "Arithmetic Sequences",
     "Identify arithmetic sequences, determine the common difference and the general term, and solve problems.",
     "Arithmetic and Geometric Sequences", "Sequences", "common differences, the general term and geometric sequences", {}),
    (11, 1, "simplifying-radicals", "gen_us_math_a1_simplifying_radicals", "Real Numbers",
     "Simplify radical expressions, add, subtract and multiply radicals, and rationalize denominators.",
     "Simplifying Radicals", "Radicals", "simplifying, adding, multiplying radicals and rationalizing denominators", {}),
    (11, 2, "absolute-value", "gen_us_math_a1_absolute_value_equations_and_inequalities", "Real Numbers",
     "Use absolute value to solve equations and inequalities.",
     "Absolute Value Equations and Inequalities", "Absolute value", "absolute value equations and inequalities", {}),
    (11, 3, "rational-expressions", "gen_us_math_a2_rational_expressions", "Rational Expressions",
     "Simplify, multiply, divide, add and subtract rational expressions, stating non-permissible values.",
     "Rational Expressions", "Rational expressions", "simplifying and the four operations with rational expressions", {}),
    (11, 4, "rational-and-radical-equations", "gen_us_math_a2_rational_and_radical_equations", "Rational Expressions",
     "Solve rational and radical equations and check for extraneous roots.",
     "Rational and Radical Equations", "Rational equations", "solving rational and radical equations and extraneous roots", {}),
    (11, 5, "quadratic-functions", "gen_us_math_a1_graphing_quadratic_functions", "Quadratic Functions",
     "Graph quadratic functions and determine the vertex, axis of symmetry, intercepts and maximum or minimum values.",
     "Quadratic Functions", "Quadratic functions", "the vertex, axis of symmetry, intercepts and maximum or minimum values", {}),
    (11, 6, "solving-quadratic-equations", "gen_us_math_a1_quadratic_formula_and_completing_the_square", "Quadratic Functions",
     "Solve quadratic equations by completing the square and the quadratic formula, and use the discriminant.",
     "Solving Quadratic Equations", "Quadratic equations", "completing the square, the quadratic formula and the discriminant", {}),
    (11, 7, "linear-and-quadratic-inequalities", "gen_us_math_a1_systems_of_linear_inequalities", "Inequalities",
     "Graph and solve linear inequalities in two variables and systems of inequalities.",
     "Linear Inequalities in Two Variables", "Inequalities", "graphing linear inequalities and systems of inequalities", {}),
    (11, 8, "sine-law-and-cosine-law", "gen_us_math_ge_law_of_sines_and_cosines", "Trigonometry",
     "Solve problems involving non-right triangles using the sine law and the cosine law.",
     "The Sine Law and the Cosine Law", "Sine and cosine laws", "the sine law, the cosine law and non-right triangles",
     dict(rep=[("Law of Sines", "sine law"), ("law of sines", "sine law"), ("Law of Cosines", "cosine law"), ("law of cosines", "cosine law"),
               ("Laws of Sines and Cosines", "Sine Law and Cosine Law")])),
    (11, 9, "geometric-sequences-and-series", "gen_us_math_a2_sequences_and_series", "Sequences and Series",
     "Determine terms of arithmetic and geometric sequences and the sums of arithmetic and geometric series.",
     "Arithmetic and Geometric Series", "Series", "arithmetic and geometric sequences and series", {}),
    (12, 1, "transformations-of-functions", "gen_us_math_a2_transformations_of_functions", "Transformations",
     "Apply translations, stretches and reflections to graphs and equations of functions.",
     "Transformations of Functions", "Transformations", "translations, stretches and reflections of functions", {}),
    (12, 2, "inverse-functions", "gen_us_math_a2_composition_and_inverse_functions", "Transformations",
     "Determine inverses of functions and compose functions.",
     "Inverse and Composite Functions", "Inverse functions", "inverses and composition of functions", {}),
    (12, 3, "exponential-functions", "gen_us_math_a2_exponential_functions_and_e", "Exponential and Logarithmic Functions",
     "Graph and analyse exponential functions, including those with base e, and solve problems involving growth and decay.",
     "Exponential Functions", "Exponential functions", "growth and decay, base e and graphs of exponential functions", {}),
    (12, 4, "logarithms", "gen_us_math_a2_logarithms_and_their_properties", "Exponential and Logarithmic Functions",
     "Evaluate logarithms and use the laws of logarithms.",
     "Logarithms and Their Laws", "Logarithms", "evaluating logarithms and the laws of logarithms", {}),
    (12, 5, "exponential-and-logarithmic-equations", "gen_us_math_a2_exponential_and_logarithmic_equations", "Exponential and Logarithmic Functions",
     "Solve exponential and logarithmic equations and solve problems.",
     "Exponential and Logarithmic Equations", "Log equations", "solving exponential and logarithmic equations and applications", {}),
    (12, 6, "polynomial-functions", "gen_us_math_a2_polynomial_functions_and_zeros", "Polynomial and Rational Functions",
     "Identify features of polynomial functions: degree, end behaviour, zeros and multiplicity.",
     "Polynomial Functions", "Polynomial functions", "degree, end behaviour, zeros and multiplicity", {}),
    (12, 7, "the-factor-theorem", "gen_us_math_a2_polynomial_division_and_remainder_theorem", "Polynomial and Rational Functions",
     "Divide polynomials and use the remainder and factor theorems.",
     "Polynomial Division and the Factor Theorem", "Factor theorem", "long and synthetic division, the remainder theorem and the factor theorem", {}),
    (12, 8, "rational-functions", "gen_us_math_pc_rational_functions_and_asymptotes", "Polynomial and Rational Functions",
     "Graph rational functions and determine asymptotes, points of discontinuity and intercepts.",
     "Rational Functions", "Rational functions", "asymptotes, points of discontinuity and intercepts", {}),
    (12, 9, "radians-and-the-unit-circle", "gen_us_math_a2_unit_circle_and_radians", "Trigonometry",
     "Use radian measure and the unit circle to determine exact trigonometric ratios.",
     "Radians and the Unit Circle", "Unit circle", "radians and degrees, arc length and exact values", {}),
    (12, 10, "graphs-of-trigonometric-functions", "gen_us_math_a2_graphs_of_sine_and_cosine", "Trigonometry",
     "Graph sinusoidal functions and determine amplitude, period, phase shift and vertical displacement.",
     "Graphs of Trigonometric Functions", "Trig graphs", "amplitude, period, phase shift and vertical displacement", {}),
    (12, 11, "trigonometric-identities", "gen_us_math_pc_trigonometric_identities", "Trigonometry",
     "Prove and use trigonometric identities.",
     "Trigonometric Identities", "Trig identities", "reciprocal, quotient and Pythagorean identities", {}),
    (12, 12, "solving-trigonometric-equations", "gen_us_math_pc_solving_trigonometric_equations", "Trigonometry",
     "Solve trigonometric equations algebraically and graphically.",
     "Solving Trigonometric Equations", "Trig equations", "linear and quadratic trigonometric equations in an interval", {}),
    (12, 13, "permutations-and-combinations", "gen_us_math_pc_permutations_and_combinations", "Combinatorics",
     "Solve counting problems using the fundamental counting principle, permutations and combinations.",
     "Permutations and Combinations", "Counting", "the counting principle, permutations and combinations", {}),
    (12, 14, "the-binomial-theorem", "gen_us_math_pc_binomial_theorem", "Combinatorics",
     "Expand binomials using the binomial theorem and Pascal’s triangle.",
     "The Binomial Theorem", "Binomial theorem", "Pascal’s triangle and binomial expansions", {}),
]

# Foundations of Mathematics 11 and 12 (n 31, 32: seed 271000 + sort, 272000 + sort)
UNITS += [
    (31, 1, "logical-reasoning", "gen_us_math_ge_conditional_statements_and_proof", "Logical Reasoning",
     "Use inductive and deductive reasoning, conditional statements and counterexamples to solve problems.",
     "Logical Reasoning", "Logical reasoning", "conditional statements, converses, counterexamples and deductive reasoning",
     {"rep": [("Chicago", "Kelowna"), ("Illinois", "Canada"), ("below 32°F", "below 0°C")]}),
    (31, 2, "angles-and-parallel-lines", "gen_us_math_ge_parallel_lines_and_transversals", "Geometry",
     "Use the properties of angles formed by parallel lines and a transversal to find angles and prove that lines are parallel.",
     "Angles and Parallel Lines", "Parallel lines", "corresponding, alternate and co-interior angles", {}),
    (31, 3, "angles-in-triangles-and-polygons", "gen_us_math_ge_triangle_angle_theorems", "Geometry",
     "Use the angle sum of a triangle, exterior angles and the properties of polygons to find unknown angles.",
     "Angles in Triangles and Polygons", "Angles in triangles", "the angle sum of a triangle, exterior angles and isosceles triangles", {}),
    (31, 4, "scale-models-and-similarity", "gen_us_math_ge_dilations_and_similarity", "Geometry",
     "Solve problems with scale factors, scale diagrams and similar figures.",
     "Scale Models and Similarity", "Scale and similarity", "scale factors, dilations and similar figures",
     {"rep": [("-inch pizza", "-cm cookie"), ("much pizza", "much cookie")]}),
    (31, 5, "quadratic-functions", "gen_us_math_a1_graphing_quadratic_functions", "Relations and Functions",
     "Graph quadratic functions and interpret the vertex, axis of symmetry, intercepts and maximum or minimum values in context.",
     "Quadratic Functions", "Quadratic functions", "the vertex, intercepts and maximum or minimum values", {}),
    (31, 6, "systems-of-inequalities-and-optimization", "gen_us_math_a1_systems_of_linear_inequalities", "Relations and Functions",
     "Graph linear inequalities and systems of inequalities in two variables and use them to solve optimization problems.",
     "Systems of Linear Inequalities and Optimization", "Inequalities and optimization", "graphing linear inequalities and feasible regions", {}),
    (31, 7, "normal-distribution", "gen_us_math_a2_normal_distribution", "Statistics",
     "Use the normal distribution, z-scores and the empirical rule to solve problems.",
     "The Normal Distribution", "Normal distribution", "the 68-95-99.7 rule, z-scores and percentages of data", {}),
    (31, 8, "confidence-intervals-and-margin-of-error", "gen_us_math_a2_statistical_studies_and_margin_of_error", "Statistics",
     "Interpret statistical studies, samples, confidence intervals and the margin of error.",
     "Confidence Intervals and Margin of Error", "Margin of error", "samples, surveys, experiments, confidence intervals and margin of error", {}),
    (31, 9, "compound-interest", "gen_uk_maths_y9_compound_interest_and_growth", "Financial Literacy",
     "Compare simple and compound interest and solve problems about investments, growth and depreciation.",
     "Simple and Compound Interest", "Compound interest", "simple and compound interest, growth and depreciation", {}),
    (32, 1, "compound-interest-growth-and-decay", "gen_us_math_a1_exponential_growth_and_decay", "Financial Literacy",
     "Solve problems about compound interest, investments, appreciation and depreciation using exponential growth and decay.",
     "Compound Interest, Growth and Decay", "Growth and decay", "growth and decay factors, compound interest and depreciation", {}),
    (32, 2, "set-theory-and-venn-diagrams", "gen_sg_maths_s4_sets_and_venn_diagrams", "Set Theory and Logic",
     "Use set notation, Venn diagrams, unions, intersections and complements to solve problems.",
     "Set Theory and Venn Diagrams", "Set theory", "set notation, Venn diagrams, unions, intersections and complements",
     {"rep": [("ξ", "U")]}),
    (32, 3, "probability-and-odds", "gen_us_math_ge_conditional_probability", "Probability",
     "Solve probability problems with independent, dependent and mutually exclusive events and conditional probability.",
     "Probability and Conditional Probability", "Probability", "independent and dependent events, two-way tables and conditional probability", {}),
    (32, 4, "permutations-and-combinations", "gen_us_math_pc_permutations_and_combinations", "Probability",
     "Use the fundamental counting principle, permutations and combinations to count outcomes and find probabilities.",
     "Permutations and Combinations", "Permutations and combinations", "the counting principle, factorials, permutations and combinations", {}),
    (32, 5, "polynomial-functions", "gen_us_math_a2_polynomial_functions_and_zeros", "Relations and Functions",
     "Analyze polynomial functions: degree, end behaviour, zeros and turning points.",
     "Polynomial Functions", "Polynomial functions", "degree, end behaviour, zeros and their multiplicities", {}),
    (32, 6, "exponential-functions", "gen_us_math_a2_exponential_functions_and_e", "Relations and Functions",
     "Graph and interpret exponential functions and use them to model growth and decay.",
     "Exponential Functions", "Exponential functions", "growth and decay, graphs and the number e", {}),
    (32, 7, "logarithms", "gen_us_math_a2_logarithms_and_their_properties", "Relations and Functions",
     "Use logarithms and the laws of logarithms to solve problems.",
     "Logarithms", "Logarithms", "converting between exponential and logarithmic form and the laws of logarithms", {}),
    (32, 8, "sinusoidal-functions", "gen_us_math_a2_graphs_of_sine_and_cosine", "Relations and Functions",
     "Graph sinusoidal functions and interpret amplitude, period, midline and phase shift in context.",
     "Sinusoidal Functions", "Sinusoidal functions", "amplitude, period, midline and phase shift", {}),
    (32, 9, "conic-sections", "gen_us_math_pc_conic_sections", "Geometric Explorations",
     "Explore conic sections: circles, parabolas, ellipses and hyperbolas and their equations.",
     "Conic Sections", "Conics", "circles, parabolas, ellipses and hyperbolas", {}),
]


def build(slug, n=None):
    for (g, sort, s, src, dom, std, title, short, topics, extra) in UNITS:
        if s != slug or (n and g != n):
            continue
        name = NAME[g]
        seo = "%s: %s Worksheets (BC Curriculum)" % (name, title)
        if len(seo) > 95:
            seo = "%s: %s Worksheets (BC Curriculum)" % (name, short)
        meta = "Free B.C. %s worksheets on %s: %s. 100 practice questions with answers and a printable worksheet." % (name, short[:1].lower() + short[1:], topics)
        extra = dict(extra)
        rep = list(extra.pop("rep", ())) + ON.METRIC
        X.port(CFG, src, 240000 + 1000 * g + sort, GRADE[g], s, sort, "%s: %s" % (name, dom), dom,
               std + " (summary of BC’s Curriculum, %s)" % name, title, seo, short, meta, URL[g], rep=rep, irep=ON.IREP, **extra)
        return
    raise KeyError(slug)


if __name__ == "__main__":
    for u in UNITS:
        if len(sys.argv) < 2 or GRADE[u[0]] in sys.argv[1:] or u[2] in sys.argv[1:]:
            build(u[2], u[0])
