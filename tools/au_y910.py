# -*- coding: utf-8 -*-
"""
AU / Maths / Year 9 and Year 10 (Australian Curriculum v9.0). The units are ported (au_port) from the UK Year 9 generators,
the UK GCSE generators' Singapore and US sources, and Singapore Secondary generators, with a new seed, Australian names,
$ and number style. gen_au_maths_y9_*.py and gen_au_maths_y10_*.py call build(slug).
  seed: 99000 + 100 * year + sort
"""
import sys
from fractions import Fraction as F
import au_port as A

AU_CONV = [("money", "Australian dollars ($)", "Euros (€)", 10, 10, F(3, 5), lambda v: "$%s" % A.au_hs.num(v), lambda v: "€%s" % A.au_hs.num(v)),
           ("yen", "Australian dollars ($)", "Japanese yen (¥)", 10, 1000, F(100), lambda v: "$%s" % A.au_hs.num(v), lambda v: "¥%s" % A.au_hs.comma(v))]

# (year, sort, slug, kind, source, code, std_text, title, short, meta, extra)
UNITS = [
    (9, 1, "real-numbers-and-surds", "ukport", "gen_uk_maths_y10_surds", "AC9M9N01",
     "Recognise that the real number system includes the rational numbers and the irrational numbers, and solve problems involving real numbers using digital tools.",
     "Real Numbers and Surds", "Surds",
     "Free Year 9 maths worksheets on irrational numbers and surds: simplifying surds, multiplying and adding surds and rationalising the denominator. 100 questions with answers.", {}),
    (9, 2, "index-laws-with-integer-exponents", "ukport", "gen_uk_maths_y10_indices", "AC9M9A01",
     "Apply the exponent laws to numerical expressions with integer exponents and extend to variables.",
     "Index Laws with Integer Exponents", "Index laws",
     "Free Year 9 maths worksheets on index laws: multiplying and dividing powers, powers of powers, zero and negative indices. 100 questions with answers.", {}),
    (9, 3, "expanding-and-factorising-quadratics", "uk", "gen_uk_maths_y9_expanding_and_factorising_quadratics", "AC9M9A02",
     "Simplify algebraic expressions, expand binomial products and factorise monic quadratic expressions.",
     "Expanding and Factorising Quadratics", "Quadratics",
     "Free Year 9 maths worksheets on binomial products: expand double brackets and perfect squares, the difference of two squares and factorise monic quadratics x² + bx + c. 100 questions with answers.", {}),
    (9, 4, "gradient-midpoint-and-distance", "ukport", "gen_uk_maths_y10_coordinate_geometry", "AC9M9A03",
     "Find the gradient of a line segment, the midpoint of the line interval and the distance between 2 points on the Cartesian plane.",
     "Gradient, Midpoint and Distance", "Coordinate geometry",
     "Free Year 9 maths worksheets on coordinate geometry: the gradient of a line segment, the midpoint and the distance between two points, and equations of straight lines. 100 questions with answers.", {}),
    (9, 5, "quadratic-graphs", "uk", "gen_uk_maths_y9_quadratic_graphs", "AC9M9A04",
     "Identify and graph quadratic functions, solve quadratic equations graphically and numerically, and solve monic quadratic equations with integer roots algebraically.",
     "Quadratic Graphs", "Quadratic graphs",
     "Free Year 9 maths worksheets on quadratic graphs: tables of values, parabolas, turning points, axes of symmetry, intercepts and solving quadratic equations from a graph. 100 questions with answers.", {}),
    (9, 6, "real-life-graphs", "uk", "gen_uk_maths_y9_real_life_graphs", "AC9M9A05",
     "Use mathematical modelling to solve practical problems involving change in quantities, including financial contexts, choosing linear or quadratic functions.",
     "Real-life Graphs and Modelling", "Real-life graphs",
     "Free Year 9 maths worksheets on real-life graphs: distance–time and conversion graphs, rates of change, linear models and filling containers. 100 questions with answers.",
     dict(swap={"CONV": AU_CONV}, rep=[("Pounds against euros", "Australian dollars against euros"), ("pounds against euros", "Australian dollars against euros"), ("0 pounds is 0 euros", "0 dollars is 0 euros"), ("(miles)", "(km)"), (" miles", " km"), ("per mile", "per km")])),
    (9, 7, "surface-area-and-volume-of-prisms-and-cylinders", "port", "gen_sg_maths_s1_volume_and_surface_area_of_prisms_and_cylinders", "AC9M9M01",
     "Solve problems involving the volume and surface area of right prisms and cylinders using appropriate units.",
     "Surface Area and Volume of Prisms and Cylinders", "Prisms and cylinders",
     "Free Year 9 maths worksheets on right prisms and cylinders: volume, surface area, nets, capacity in litres and composite problems. 100 questions with answers.", {}),
    (9, 8, "scientific-notation", "ukport", "gen_uk_maths_y10_standard_form", "AC9M9M02",
     "Solve problems involving very small and very large measurements, time scales and intervals expressed in scientific notation.",
     "Scientific Notation", "Scientific notation",
     "Free Year 9 maths worksheets on scientific notation: writing very large and very small numbers, converting to ordinary numbers, and multiplying and dividing in scientific notation. 100 questions with answers.", {}),
    (9, 9, "similarity-and-enlargement", "uk", "gen_uk_maths_y9_similarity_and_congruence", "AC9M9SP02",
     "Apply the enlargement transformation to shapes and objects; use the properties of similar figures and scale factors to solve spatial problems.",
     "Similarity and Enlargement", "Similarity",
     "Free Year 9 maths worksheets on similar figures and enlargement: scale factors, finding missing sides, similar triangles and congruence tests. 100 questions with answers.", {}),
    (9, 10, "trigonometric-ratios", "uk", "gen_uk_maths_y9_trigonometry", "AC9M9SP01",
     "Recognise the constancy of the sine, cosine and tangent ratios for a given angle in right-angled triangles, and use them with Pythagoras’ theorem to solve right-angled triangle problems.",
     "Trigonometric Ratios: SOH CAH TOA", "Trigonometry",
     "Free Year 9 maths worksheets on right-angled triangle trigonometry: sine, cosine and tangent, finding sides and angles, and angles of elevation. 100 questions with answers.", {}),
    (9, 11, "ratio-rates-and-best-buys", "uk", "gen_uk_maths_y9_ratio_problems_and_best_buys", "AC9M9M05",
     "Use mathematical modelling to solve practical problems involving direct proportion, rates, ratio and scale, including financial contexts.",
     "Ratio, Rates and Best Buys", "Ratio and rates",
     "Free Year 9 maths worksheets on ratio and rates: sharing in a ratio, ratio problems, unit prices, best buys and direct proportion. 100 questions with answers.", {}),
    (9, 12, "comparing-data-sets", "port", "gen_sg_maths_s2_stem_and_leaf_diagrams", "AC9M9ST03",
     "Represent the distribution of multiple numerical data sets using comparative displays, including back-to-back stem-and-leaf plots, and compare centre, spread and outliers.",
     "Comparing Data Sets: Stem-and-leaf Plots", "Comparing data",
     "Free Year 9 maths worksheets on comparing data sets: stem-and-leaf and back-to-back plots, median, mode, range and comparing distributions. 100 questions with answers.",
     dict(rep=[("in Singapore", "in Darwin"), ("stem-and-leaf diagrams", "stem-and-leaf plots"), ("stem-and-leaf diagram", "stem-and-leaf plot"), ("Stem-and-leaf diagrams", "Stem-and-leaf plots"), ("Stem-and-leaf diagram", "Stem-and-leaf plot")])),
    (9, 13, "compound-events-and-tree-diagrams", "ukport", "gen_uk_maths_y10_probability_tree_diagrams", "AC9M9P01",
     "List all outcomes for compound events both with and without replacement, using lists, tables or tree diagrams, and assign probabilities to outcomes.",
     "Compound Events and Tree Diagrams", "Tree diagrams",
     "Free Year 9 maths worksheets on compound events: tree diagrams, two-step experiments with and without replacement, and probabilities of ‘and’ and ‘or’ events. 100 questions with answers.", {}),
    (10, 1, "algebraic-fractions", "ukport", "gen_uk_maths_y10_algebraic_fractions", "AC9M10A01",
     "Expand, factorise and simplify expressions, and solve equations algebraically, applying exponent laws involving variables and the distributive property.",
     "Algebraic Fractions", "Algebraic fractions",
     "Free Year 10 maths worksheets on algebraic fractions: simplifying by factorising, multiplying, dividing, adding and subtracting algebraic fractions. 100 questions with answers.", {}),
    (10, 2, "simultaneous-equations", "uk", "gen_uk_maths_y9_simultaneous_equations", "AC9M10A02",
     "Solve simultaneous linear equations in 2 variables algebraically and graphically, and interpret solutions in context.",
     "Simultaneous Equations", "Simultaneous equations",
     "Free Year 10 maths worksheets on simultaneous linear equations: elimination, substitution, solving graphically and word problems. 100 questions with answers.",
     dict(rep=[(" miles", " km"), ("per mile", "per km")])),
    (10, 3, "inequalities", "ukport", "gen_uk_maths_y10_inequalities", "AC9M10A02",
     "Solve linear inequalities and represent the solutions on a number line and graphically.",
     "Inequalities", "Inequalities",
     "Free Year 10 maths worksheets on inequalities: solving linear inequalities, number lines, integer solutions and regions on graphs. 100 questions with answers.", {}),
    (10, 4, "exponential-and-other-non-linear-graphs", "ukport", "gen_uk_maths_y10_cubic_reciprocal_and_exponential_graphs", "AC9M10A03",
     "Recognise the connection between algebraic and graphical representations of exponential relations, and compare them with other non-linear graphs.",
     "Exponential and Other Non-linear Graphs", "Non-linear graphs",
     "Free Year 10 maths worksheets on non-linear graphs: exponential, cubic and reciprocal graphs, recognising graph shapes and reading values. 100 questions with answers.", {}),
    (10, 5, "growth-and-decay", "uk", "gen_uk_maths_y9_compound_interest_and_growth", "AC9M10A04",
     "Use mathematical modelling to solve applied problems involving growth and decay, including financial contexts such as compound interest.",
     "Compound Interest, Growth and Decay", "Growth and decay",
     "Free Year 10 maths worksheets on growth and decay: compound interest, multipliers, depreciation and population growth. 100 questions with answers.", {}),
    (10, 6, "volume-and-surface-area-of-composite-objects", "uk", "gen_uk_maths_y9_volume_of_cylinders_cones_and_spheres", "AC9M10M01",
     "Solve problems involving the surface area and volume of composite objects using appropriate units, including cylinders, cones and spheres.",
     "Volume of Cylinders, Cones, Spheres and Composite Objects", "Composite objects",
     "Free Year 10 maths worksheets on volume and surface area: cylinders, cones, spheres, pyramids and composite objects. 100 questions with answers.", {}),
    (10, 7, "bearings-and-angles-of-elevation", "ukport", "gen_uk_maths_y10_bearings_and_angles_of_elevation", "AC9M10M03",
     "Solve practical problems applying Pythagoras’ theorem and trigonometry of right-angled triangles, including direction and angles of elevation and depression.",
     "Bearings and Angles of Elevation", "Bearings and elevation",
     "Free Year 10 maths worksheets on applied trigonometry: three-figure bearings, angles of elevation and depression, and heights and distances. 100 questions with answers.", {}),
    (10, 8, "congruence-and-similarity-proofs", "ukport", "gen_uk_maths_y10_congruent_and_similar_triangles", "AC9M10SP01",
     "Apply deductive reasoning to proofs involving shapes in the plane and use theorems to solve spatial problems, including congruence and similarity tests.",
     "Congruence and Similarity Proofs", "Congruence proofs",
     "Free Year 10 maths worksheets on congruent and similar triangles: the congruence tests SSS, SAS, AAS and RHS, similarity tests and reasoning in proofs. 100 questions with answers.", {}),
    (10, 9, "circle-geometry", "ukport", "gen_uk_maths_y11_circle_theorems", "AC9M10SP01",
     "Apply deductive reasoning and the circle theorems to find unknown angles and solve spatial problems.",
     "Circle Geometry", "Circle geometry",
     "Free Year 10 maths worksheets on circle geometry: angles at the centre and circumference, angles in a semicircle, cyclic quadrilaterals, tangents and the alternate segment theorem. 100 questions with answers.", {}),
    (10, 10, "box-plots", "ukport", "gen_uk_maths_y11_cumulative_frequency_and_box_plots", "AC9M10ST02",
     "Compare data distributions for continuous numerical variables using appropriate data displays including boxplots; discuss the shapes, centre, spread and outliers.",
     "Box Plots and Comparing Distributions", "Box plots",
     "Free Year 10 maths worksheets on box plots: five-number summary, quartiles and interquartile range, cumulative frequency and comparing distributions. 100 questions with answers.", {}),
    (10, 11, "scatterplots-and-correlation", "uk", "gen_uk_maths_y9_scatter_graphs_and_correlation", "AC9M10ST03",
     "Construct scatterplots and comment on the association between the 2 numerical variables in terms of strength, direction and linearity.",
     "Scatterplots and Correlation", "Scatterplots",
     "Free Year 10 maths worksheets on bivariate data: scatterplots, positive and negative correlation, lines of best fit, outliers and interpolation. 100 questions with answers.",
     dict(rep=[("the miles it can go per litre", "the kilometres it can go per litre"), ("scatter graphs", "scatterplots"), ("scatter graph", "scatterplot"), ("Scatter graphs", "Scatterplots"), ("Scatter graph", "Scatterplot")])),
    (10, 12, "venn-diagrams-and-conditional-probability", "ukport", "gen_uk_maths_y11_venn_diagrams_and_set_notation", "AC9M10P01",
     "Use the language of ‘if … then’, ‘given’, ‘of’ and ‘knowing that’ to describe and interpret situations involving conditional probability, using Venn diagrams and two-way tables.",
     "Venn Diagrams and Conditional Probability", "Venn diagrams",
     "Free Year 10 maths worksheets on Venn diagrams and set notation: union, intersection, complement and conditional probability from Venn diagrams. 100 questions with answers.", {}),
    (10, 13, "solving-quadratic-equations", "ukport", "gen_uk_maths_y10_solving_quadratic_equations", "AC9M10A01",
     "Solve equations algebraically, including quadratic equations by factorising, completing the square and the quadratic formula.",
     "Solving Quadratic Equations", "Quadratic equations",
     "Free Year 10 maths worksheets on quadratic equations: solving by factorising, completing the square and the quadratic formula. 100 questions with answers.", {}),
    (10, 14, "sine-and-cosine-rules", "ukport", "gen_uk_maths_y10_sine_and_cosine_rules", "AC9M10M03",
     "Solve problems in non-right-angled triangles using the sine rule, the cosine rule and the area formula ½ab sin C.",
     "The Sine Rule and the Cosine Rule", "Sine and cosine rules",
     "Free Year 10 maths worksheets on non-right-angled triangles: the sine rule, the cosine rule and the area of a triangle using ½ab sin C. 100 questions with answers.", {}),
]


def build(slug, year=None):
    for (y, sort, s, kind, src, code, std, title, short, meta, extra) in UNITS:
        if s != slug or (year and y != year):
            continue
        seed = 99000 + 100 * y + sort
        if kind == "ukport":
            A.ukport(src, seed, y, s, sort, code, std, title, short, meta, **extra)
        else:
            A.port(src, seed, y, s, sort, code, std, title, short, meta, **extra)
        return
    raise KeyError(slug)


if __name__ == "__main__":
    for u in UNITS:
        if len(sys.argv) < 2 or str(u[0]) in sys.argv[1:] or u[2] in sys.argv[1:]:
            build(u[2], u[0])
