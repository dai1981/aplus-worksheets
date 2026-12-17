# -*- coding: utf-8 -*-
"""Units of the HSC practice (au/hsc): groups of this site's senior units (Australia first, then UK, India, Singapore,
Canada and the US) as sources, one unit per NESA syllabus topic or module."""

NESA = "https://educationstandards.nsw.edu.au/wps/portal/nesa/11-12/stage-6-learning-areas/"
SECT = {
    "mathematics-standard-2": ("Mathematics Standard 2", NESA + "stage-6-mathematics/mathematics-standard-2017",
                               "practice in the style of the HSC Mathematics Standard 2 exam, NESA Mathematics Standard Stage 6 syllabus"),
    "mathematics-advanced": ("Mathematics Advanced", NESA + "stage-6-mathematics/mathematics-advanced-2017",
                             "practice in the style of the HSC Mathematics Advanced exam, NESA Mathematics Advanced Stage 6 syllabus"),
    "mathematics-extension-1": ("Mathematics Extension 1", NESA + "stage-6-mathematics/mathematics-extension-1-2017",
                                "practice in the style of the HSC Mathematics Extension 1 exam, NESA Mathematics Extension 1 Stage 6 syllabus"),
    "mathematics-extension-2": ("Mathematics Extension 2", NESA + "stage-6-mathematics/mathematics-extension-2-2017",
                                "practice in the style of the HSC Mathematics Extension 2 exam, NESA Mathematics Extension 2 Stage 6 syllabus"),
    "biology": ("Biology", NESA + "stage-6-science/biology-2017", "practice in the style of the HSC Biology exam, NESA Biology Stage 6 syllabus"),
    "chemistry": ("Chemistry", NESA + "stage-6-science/chemistry-2017", "practice in the style of the HSC Chemistry exam, NESA Chemistry Stage 6 syllabus"),
    "physics": ("Physics", NESA + "stage-6-science/physics-2017", "practice in the style of the HSC Physics exam, NESA Physics Stage 6 syllabus"),
    "earth-and-environmental-science": ("Earth and Environmental Science", NESA + "stage-6-science/earth-and-environmental-science-2017",
                                        "practice in the style of the HSC Earth and Environmental Science exam, NESA Stage 6 syllabus"),
}
ORDER = list(SECT)


def U(slug, dom, title, kb, ks, std, src, short=None, own=None):
    return dict(slug=slug, dom=dom, title=title, short=short or title, kb=kb, ks=ks, std=std, src=src, own=own)


def S(subj, y, *slugs):
    return [(subj, "year-%d" % y, s) for s in slugs]


def UM(y, *s):            # UK maths Year 12–13 and earlier
    return S("maths", y, *s)


def UC(y, *s):            # UK science
    return S("science", y, *s)


def AS(y, *s):            # AU senior science
    return S("au-science", y, *s)


def AM(y, *s):            # AU senior maths (au_senior.py)
    return S("au-maths", y, *s)


def SJ(y, *s):
    return [("sg-maths", "jc-%d" % y, x) for x in s]


def IM(c, *s):
    return [("in-maths", "class-%d" % c, x) for x in s]


def IS(c, *s):
    return [("in-science", "class-%d" % c, x) for x in s]


def GEN(script, out):
    """any generator: ("gen", "script.py [args]", "country/subject/grade/slug")"""
    return [("gen", script, out)]


def A910(y, *s):          # AU Years 9–10 maths (au_y910.py slug)
    return sum([GEN("au_y910.py " + x, "au/maths/year-%d/%s" % (y, x)) for x in s], [])


def A78(y, *s):           # AU Years 7–8 maths generators
    return sum([GEN("gen_au_maths_y%d_%s.py" % (y, x.replace("-", "_")), "au/maths/year-%d/%s" % (y, x)) for x in s], [])


def ASC(y, *s):           # AU Years 7–10 science generators
    return sum([GEN("gen_au_science_y%d_%s.py" % (y, x.replace("-", "_")), "au/science/year-%d/%s" % (y, x)) for x in s], [])


def USP(*s):              # US Precalculus
    return sum([GEN("gen_us_math_pc_%s.py" % x.replace("-", "_"), "us/math/precalculus/%s" % x) for x in s], [])


def USA2(*s):             # US Algebra 2
    return sum([GEN("gen_us_math_a2_%s.py" % x.replace("-", "_"), "us/math/algebra-2/%s" % x) for x in s], [])


def BC(g, *s):            # BC Grade 11–12 science
    return sum([GEN("gen_cabc_science_g%d_%s.py" % (g, x.replace("-", "_")), "ca-bc/science/grade-%d/%s" % (g, x)) for x in s], [])


def ZA(g, *s):
    return sum([GEN("gen_za_science_g%d_%s.py" % (g, x.replace("-", "_")), "za/science/grade-%d/%s" % (g, x)) for x in s], [])


# ---------------------------------------------------------------- Mathematics Standard 2
def mathematics_standard_2():
    AL, ME, FI, ST, NE = "Algebra", "Measurement", "Financial Mathematics", "Statistical Analysis", "Networks"
    return [
        U("formulas-and-equations", AL, "Formulas and Equations", "Do the same thing to both sides", "Substitute into formulas, rearrange them and solve linear equations, including those from practical contexts.",
          "MS-A1 Formulae and equations, MS-A2 Linear relationships.",
          A78(8, "linear-equations") + A78(7, "formulas-and-substitution", "solving-linear-equations") + UM(8, "changing-the-subject-of-a-formula", "equations-with-unknowns-on-both-sides")),
        U("linear-relationships", AL, "Linear Relationships", "y = mx + c: m is the rate, c the start", "Graph and interpret linear models, find gradients and intercepts, and solve simultaneous linear equations graphically.",
          "MS-A2 Linear relationships, MS-A4 Types of relationships (simultaneous linear equations).",
          A78(8, "graphing-linear-relations") + A910(9, "gradient-midpoint-and-distance", "real-life-graphs") + A910(10, "simultaneous-equations") + UM(8, "linear-graphs")),
        U("non-linear-relationships", AL, "Non-linear Relationships", "Exponential growth multiplies by the same factor", "Use quadratic, exponential and reciprocal models, direct and inverse variation, and read their graphs.",
          "MS-A3 Types of relationships: non-linear relationships, exponential and reciprocal models, variation.",
          A910(9, "quadratic-graphs") + A910(10, "exponential-and-other-non-linear-graphs", "growth-and-decay") + UM(8, "direct-and-inverse-proportion")),
        U("trigonometry", ME, "Right-angled and Non-right-angled Trigonometry", "SOH CAH TOA; sine rule for a side–angle pair", "Use Pythagoras, trig ratios, bearings, angles of elevation, the sine and cosine rules and the area formula.",
          "MS-M3 Right-angled triangles, MS-M6 Non-right-angled trigonometry.",
          A910(9, "trigonometric-ratios") + A910(10, "bearings-and-angles-of-elevation", "sine-and-cosine-rules") + A78(8, "pythagoras-theorem")),
        U("rates-ratios-and-scale", ME, "Rates, Ratios and Scale Drawings", "Rate = quantity ÷ time, with units", "Use rates (energy, fuel, heart rate), ratios, scale factors, maps and plans, and convert between units.",
          "MS-M4 Rates, MS-M5 Scale drawings.",
          A78(8, "rates") + A910(9, "ratio-rates-and-best-buys") + UM(9, "ratio-problems-and-best-buys")),
        U("area-volume-and-measurement", ME, "Area, Volume and Measurement Error", "Absolute error = half the smallest unit", "Find areas, surface areas and volumes of composite shapes and solids, and use absolute and percentage error.",
          "MS-M1 Applications of measurement: errors, areas, surface areas and volumes.",
          A910(10, "volume-and-surface-area-of-composite-objects") + A910(9, "surface-area-and-volume-of-prisms-and-cylinders") + A78(8, "area-and-perimeter-of-composite-shapes") + UM(9, "rounding-and-error-intervals")),
        U("time-and-time-zones", ME, "Working with Time", "Each 15° of longitude is 1 hour", "Calculate durations, convert between time zones and use longitude to compare times around the world.",
          "MS-M2 Working with time: time zones and longitude.",
          A78(8, "time-zones-and-duration") + A910(9, "real-life-graphs")),
        U("financial-mathematics", FI, "Financial Mathematics", "FV = PV(1 + r)ⁿ", "Simple and compound interest, depreciation, annuities, loans, credit cards, shares and inflation.",
          "MS-F1 Money matters, MS-F2 Investment, MS-F4 Investments and loans, MS-F5 Annuities.",
          A78(8, "percentages-profit-and-loss") + A910(10, "growth-and-decay") + UM(9, "compound-interest-and-growth"), own="finance:900"),
        U("data-analysis", ST, "Data Analysis and Bivariate Data", "IQR = Q₃ − Q₁", "Summarise data with measures of centre and spread, box plots, scatterplots, correlation and lines of best fit.",
          "MS-S1 Data analysis, MS-S4 Bivariate data analysis.",
          A910(10, "box-plots", "scatterplots-and-correlation") + A910(9, "comparing-data-sets") + UM(9, "scatter-graphs-and-correlation")),
        U("probability-and-the-normal-distribution", ST, "Probability and the Normal Distribution", "About 68% lie within 1 standard deviation", "Use relative frequency, tree diagrams and two-way tables, expected value, z-scores and the normal distribution.",
          "MS-S2 Relative frequency and probability, MS-S5 The normal distribution.",
          A910(10, "venn-diagrams-and-conditional-probability") + A910(9, "compound-events-and-tree-diagrams") + AM(12, "normal-distribution") + A78(8, "probability-of-two-events")),
        U("networks-and-critical-path-analysis", NE, "Networks and Critical Path Analysis", "Critical activities have zero float", "Degrees, Euler trails, shortest paths, minimum spanning trees and critical path analysis of projects.",
          "MS-N2 Network concepts, MS-N3 Critical path analysis.",
          [], own="networks:1150") | NET_TEXT,
    ]


NET_TEXT = dict(
    body="<h2>How to think</h2><p>A network is a set of vertices joined by edges. The numbers on the edges (weights) can be distances, times or costs.</p>"
         "<ul><li><b>Degree</b>: the number of edges at a vertex. The sum of all degrees is twice the number of edges.</li>"
         "<li><b>Euler trail and circuit</b>: count the vertices of odd degree. None: an Euler circuit. Exactly two: an Euler trail that starts and ends at them. More than two: neither.</li>"
         "<li><b>Shortest path</b>: use Dijkstra’s algorithm, fixing the smallest total distance to one vertex at a time.</li>"
         "<li><b>Minimum spanning tree</b>: use Kruskal’s or Prim’s algorithm. A spanning tree on n vertices has n − 1 edges and no cycles.</li>"
         "<li><b>Critical path analysis</b>: a forward scan gives the earliest start times, a backward scan the latest start times. "
         "Float = latest start − earliest start. Activities with zero float are on the critical path, and the project takes as long as the critical path.</li></ul>"
         "<h2>Example</h2><p>Activities: A (4 days), B (3 days, after A), C (6 days, after A), D (2 days, after B and C). "
         "Earliest starts: A 0, B 4, C 4, D 10. The project takes 12 days. The critical path is A, C, D. B has a float of 10 − 7 = 3 days.</p>"
         "<h2>Common mistakes</h2><ul><li>Adding all the durations instead of finding the longest path.</li>"
         "<li>Adding the n − 1 smallest weights even when they make a cycle.</li>"
         "<li>Taking the direct edge as the shortest path without checking routes through other vertices.</li></ul>",
    faq=[{"q": "How do I know if a network has an Euler circuit?", "a": "Every vertex must have an even degree and the network must be connected. If exactly two vertices have an odd degree, there is an Euler trail between them but no circuit."},
         {"q": "What is the difference between Prim’s and Kruskal’s algorithm?", "a": "Kruskal’s takes the smallest edges in order, skipping any that make a cycle. Prim’s grows one tree from a starting vertex, always adding the smallest edge to a new vertex. Both give a minimum spanning tree."},
         {"q": "What is float time?", "a": "Float is how long a non-critical activity can be delayed without delaying the whole project: latest start time minus earliest start time."},
         {"q": "Why is the critical path the longest path?", "a": "Every activity on a path must be finished before the project ends, so the project can only finish when the longest chain of dependent activities is done."}])


# ---------------------------------------------------------------- Mathematics Advanced
def mathematics_advanced():
    FU, TR, CA, EX, FM, SA = "Functions", "Trigonometric Functions", "Calculus", "Exponential and Logarithmic Functions", "Financial Mathematics", "Statistical Analysis"
    return [
        U("working-with-functions", FU, "Working with Functions", "f(a) = 0 means (x − a) is a factor", "Use function notation, domain and range, quadratics and the discriminant, polynomials, inequalities and absolute value.",
          "MA-F1 Working with functions.",
          AM(11, "quadratics", "equations-and-inequalities", "polynomials-and-the-factor-theorem") + AM(12, "functions-and-modulus") + UM(12, "quadratics")),
        U("graphing-techniques", FU, "Graphing Techniques", "y = kf(a(x + b)) + c", "Transform graphs by dilations, reflections and translations, and graph lines, circles, parabolas and hyperbolas.",
          "MA-F2 Graphing techniques.",
          AM(11, "graphs-and-transformations", "straight-lines-and-circles") + UM(12, "graphs-and-transformations", "straight-lines-and-circles")),
        U("trigonometry-and-radians", TR, "Trigonometry and Measure of Angles", "l = rθ and A = ½r²θ", "Use exact values, the sine and cosine rules, bearings, radian measure, arcs and sectors.",
          "MA-T1 Trigonometry and measure of angles.",
          AM(11, "trigonometry", "radians-arcs-and-sectors") + UM(12, "trigonometry") + UM(13, "radians-arcs-and-sectors")),
        U("trigonometric-functions-and-identities", TR, "Trigonometric Functions and Identities", "sin²x + cos²x = 1", "Use the unit circle, reciprocal functions, identities, trigonometric equations and the graphs of y = k sin a(x + b) + c.",
          "MA-T2 Trigonometric functions and identities, MA-T3 Trigonometric functions and graphs.",
          AM(12, "trigonometric-functions-and-formulae") + UM(13, "trigonometric-functions-and-formulae") + USP("six-trigonometric-functions", "trigonometric-identities", "solving-trigonometric-equations")),
        U("introduction-to-differentiation", CA, "Introduction to Differentiation", "d/dx (xⁿ) = nxⁿ⁻¹", "Find gradients from first principles, differentiate polynomials, and find tangents, normals and rates of change.",
          "MA-C1 Introduction to differentiation.",
          AM(11, "differentiation") + UM(12, "differentiation")),
        U("differential-calculus", CA, "Differential Calculus", "Chain rule: dy/dx = dy/du × du/dx", "Use the chain, product and quotient rules, and differentiate eˣ, ln x and trigonometric functions.",
          "MA-C2 Differential calculus.",
          AM(12, "differentiation-techniques") + UM(13, "differentiation-techniques", "product-and-quotient-rules")),
        U("applications-of-differentiation", CA, "Applications of Differentiation", "f′(x) = 0 at a stationary point", "Find stationary points and their nature, points of inflection, curve sketching and optimisation.",
          "MA-C3 Applications of differentiation.",
          AM(11, "differentiation") + AM(12, "differentiation-techniques") + IM(12, "application-of-derivatives")),
        U("integral-calculus", CA, "Integral Calculus", "∫xⁿ dx = xⁿ⁺¹ ÷ (n + 1) + C", "Find primitives, evaluate definite integrals, use the trapezoidal rule and find areas under and between curves.",
          "MA-C4 Integral calculus.",
          AM(12, "integration") + UM(12, "integration") + IM(12, "integrals", "application-of-integrals")),
        U("exponential-and-logarithmic-functions", EX, "Exponential and Logarithmic Functions", "logₐ x = y means aʸ = x", "Use index laws, the laws of logarithms, eˣ and ln x, and solve exponential equations and growth models.",
          "MA-E1 Logarithms and exponentials.",
          AM(11, "exponentials-and-logarithms") + UM(12, "exponentials-and-logarithms") + UM(11, "exponential-growth-and-decay")),
        U("sequences-series-and-financial-mathematics", FM, "Sequences, Series and Financial Mathematics", "Geometric series: Sₙ = a(rⁿ − 1) ÷ (r − 1)", "Use arithmetic and geometric sequences and series, limiting sums, compound interest, annuities and loans.",
          "MA-M1 Modelling financial situations.",
          AM(11, "sequences-and-series") + UM(13, "sequences-and-series"), own="finance:600"),
        U("probability-and-discrete-distributions", SA, "Probability and Discrete Distributions", "E(X) = Σx P(X = x)", "Use Venn diagrams, conditional probability, independent events, and discrete random variables with mean and variance.",
          "MA-S1 Probability and discrete probability distributions.",
          AM(11, "probability") + AM(12, "conditional-probability") + UM(12, "probability") + UM(13, "conditional-probability") + USP("expected-value")),
        U("descriptive-statistics-and-bivariate-data", SA, "Descriptive Statistics and Bivariate Data", "r near ±1 means a strong linear link", "Summarise data with measures of centre and spread, and use correlation and the least-squares regression line.",
          "MA-S2 Descriptive statistics and bivariate data analysis.",
          UM(12, "statistical-sampling-and-data") + A910(10, "scatterplots-and-correlation", "box-plots")),
        U("continuous-random-variables-and-the-normal-distribution", SA, "Continuous Random Variables and the Normal Distribution", "z = (x − μ) ÷ σ", "Use probability density functions, cumulative distribution functions, z-scores and the normal distribution.",
          "MA-S3 Random variables.",
          AM(12, "normal-distribution") + UM(13, "normal-distribution")),
    ]


# ---------------------------------------------------------------- Mathematics Extension 1
def mathematics_extension_1():
    FU, TR, CA, PR, VE, CO, ST = "Functions", "Trigonometric Functions", "Calculus", "Proof", "Vectors", "Combinatorics", "Statistical Analysis"
    return [
        U("further-work-with-functions", FU, "Further Work with Functions", "The inverse reflects the graph in y = x", "Use inverse functions, inequalities with absolute values and rational expressions, and parametric forms.",
          "ME-F1 Further work with functions.",
          UM(13, "functions-and-modulus") + AM(12, "functions-and-modulus") + IM(12, "relations-and-functions") + IM(11, "linear-inequalities")),
        U("polynomials", FU, "Polynomials", "Sum of roots = −b ÷ a", "Use the remainder and factor theorems, the sums and products of roots, and graphs of polynomials.",
          "ME-F2 Polynomials.",
          AM(11, "polynomials-and-the-factor-theorem") + UM(12, "polynomials-and-the-factor-theorem") + IM(11, "complex-numbers-and-quadratic-equations")),
        U("inverse-trigonometric-functions", TR, "Inverse Trigonometric Functions", "sin⁻¹ x has range [−π/2, π/2]", "Find exact values, domains and ranges of sin⁻¹ x, cos⁻¹ x and tan⁻¹ x, and sketch their graphs.",
          "ME-T1 Inverse trigonometric functions.",
          IM(12, "inverse-trigonometric-functions") + USP("inverse-trigonometric-functions")),
        U("further-trigonometric-identities-and-equations", TR, "Further Trigonometric Identities and Equations", "sin(A + B) = sin A cos B + cos A sin B", "Use compound and double angle formulas, the t-formulas, the auxiliary angle form and general solutions.",
          "ME-T2 Further trigonometric identities, ME-T3 Trigonometric equations.",
          UM(13, "trigonometric-functions-and-formulae") + AM(12, "trigonometric-functions-and-formulae") + SJ(1, "trigonometric-functions-and-formulae") + USP("sum-and-difference-formulas", "solving-trigonometric-equations", "trigonometric-identities"),
          own="trigid:700"),
        U("rates-of-change", CA, "Rates of Change", "dV/dt = dV/dr × dr/dt", "Use related rates, exponential growth and decay with N = P + Ae^(kt), and the chain rule for rates.",
          "ME-C1 Rates of change.",
          IM(12, "application-of-derivatives") + UM(13, "differentiation-techniques") + UM(11, "exponential-growth-and-decay")),
        U("further-calculus-skills", CA, "Further Calculus Skills", "d/dx sin⁻¹ x = 1 ÷ √(1 − x²)", "Differentiate inverse trig functions, integrate by substitution, and integrate sin²x and cos²x.",
          "ME-C2 Further calculus skills.",
          UM(13, "integration-techniques") + AM(12, "integration-techniques") + IM(12, "integrals")),
        U("applications-of-calculus", CA, "Applications of Calculus", "V = π∫y² dx", "Find volumes of solids of revolution, and solve and interpret first-order differential equations and slope fields.",
          "ME-C3 Applications of calculus.",
          UM(13, "parametric-and-differential-equations") + AM(12, "parametric-and-differential-equations") + IM(12, "differential-equations", "application-of-integrals")),
        U("vectors-and-projectile-motion", VE, "Vectors and Projectile Motion", "a · b = |a||b| cos θ", "Use vectors in two dimensions, the scalar product and projections, and model projectile motion.",
          "ME-V1 Introduction to vectors.",
          AM(11, "vectors") + UM(12, "vectors") + UM(13, "projectiles-and-variable-acceleration") + USP("vectors", "vector-operations")),
        U("combinatorics-and-the-binomial-theorem", CO, "Combinatorics and the Binomial Theorem", "ⁿCᵣ = n! ÷ (r!(n − r)!)", "Count with permutations, combinations and the pigeonhole principle, and expand (a + b)ⁿ.",
          "ME-A1 Working with combinatorics.",
          AM(11, "binomial-expansion") + UM(12, "binomial-expansion") + IM(11, "permutations-and-combinations", "binomial-theorem") + USP("permutations-and-combinations", "binomial-theorem")),
        U("the-binomial-distribution", ST, "The Binomial Distribution", "X ~ Bin(n, p): E(X) = np", "Use Bernoulli trials and the binomial distribution, its mean and variance, and normal approximations.",
          "ME-S1 The binomial distribution.",
          UM(12, "binomial-distribution-and-hypothesis-testing") + IM(12, "probability")),
    ]


# ---------------------------------------------------------------- Mathematics Extension 2
def mathematics_extension_2():
    PR, VE, CN, CA, ME = "Proof", "Vectors", "Complex Numbers", "Calculus", "Mechanics"
    return [
        U("the-nature-of-proof", PR, "The Nature of Proof", "To disprove, one counter-example is enough", "Use implication, converse and contrapositive, proof by contradiction and counter-example, and inequalities.",
          "MEX-P1 The nature of proof, MEX-P2 Further proof by mathematical induction.",
          UM(12, "proof") + UM(11, "algebraic-proof") + AM(11, "proof")),
        U("introduction-to-complex-numbers", CN, "Introduction to Complex Numbers", "i² = −1 and |z|² = z z̄", "Add, multiply and divide complex numbers, use conjugates and the Argand diagram, and find modulus and argument.",
          "MEX-N1 Introduction to complex numbers.",
          SJ(2, "complex-numbers") + IM(11, "complex-numbers-and-quadratic-equations") + USA2("complex-numbers")),
        U("using-complex-numbers", CN, "Using Complex Numbers", "De Moivre: (cos θ + i sin θ)ⁿ = cos nθ + i sin nθ", "Use polar and exponential forms, De Moivre’s theorem, roots of unity and complex roots of polynomials.",
          "MEX-N2 Using complex numbers.",
          SJ(2, "complex-numbers-in-polar-form") + USP("complex-numbers-in-polar-form", "polar-coordinates")),
        U("further-work-with-vectors", VE, "Further Work with Vectors", "r = a + λb is a line in space", "Use vectors in three dimensions, vector equations of lines, and the scalar product for angles and proofs.",
          "MEX-V1 Further work with vectors.",
          AM(12, "vectors-in-3d") + UM(13, "vectors-in-3d") + IM(12, "three-dimensional-geometry", "vector-algebra")),
        U("further-integration", CA, "Further Integration", "∫u dv = uv − ∫v du", "Integrate by parts, by substitution, with partial fractions and with trigonometric substitutions.",
          "MEX-C1 Further integration.",
          UM(13, "integration-techniques", "partial-fractions") + AM(12, "integration-techniques") + IM(12, "integrals")),
        U("mechanics", ME, "Mechanics", "a = d/dx (½v²)", "Model motion with calculus, simple harmonic motion, projectiles and motion with resistance.",
          "MEX-M1 Applications of calculus to mechanics.",
          AM(12, "kinematics") + UM(12, "kinematics", "forces-and-newtons-laws") + UM(13, "projectiles-and-variable-acceleration")),
    ]


# ---------------------------------------------------------------- Biology
def biology():
    Y11, Y12 = "Year 11 modules", "Year 12 modules"
    return [
        U("cells-as-the-basis-of-life", Y11, "Module 1: Cells as the Basis of Life", "Diffusion moves particles down a gradient", "Cell structure, microscopy, membranes and transport, enzymes, photosynthesis and cellular respiration.",
          "Module 1: Cells as the basis of life.",
          AS(11, "cells-and-membranes", "enzymes-photosynthesis-and-respiration") + UC(12, "biological-molecules") + IS(11, "cell-the-unit-of-life", "biomolecules") + UC(10, "cell-structure-and-transport")),
        U("organisation-of-living-things", Y11, "Module 2: Organisation of Living Things", "Large organisms need transport systems", "Unicellular and multicellular organisation, nutrient and gas requirements, and transport in plants and animals.",
          "Module 2: Organisation of living things.",
          AS(11, "multicellular-organisms") + UC(12, "exchange-and-transport") + IS(11, "breathing-and-exchange-of-gases", "body-fluids-and-circulation") + UC(10, "organisation-and-enzymes")),
        U("biological-diversity", Y11, "Module 3: Biological Diversity", "Natural selection acts on variation", "Adaptations, natural selection, evolution and the evidence for it, and the classification of living things.",
          "Module 3: Biological diversity.",
          AS(11, "biodiversity-and-classification") + AS(12, "evolution-and-population-genetics") + IS(12, "evolution") + IS(11, "biological-classification")),
        U("ecosystem-dynamics", Y11, "Module 4: Ecosystem Dynamics", "Only about 10% of energy passes up a level", "Population dynamics, abiotic and biotic factors, food webs, past ecosystems and human impact on ecosystems.",
          "Module 4: Ecosystem dynamics.",
          AS(11, "ecosystem-dynamics") + IS(12, "ecosystem", "organisms-and-populations", "biodiversity-and-conservation") + UC(11, "ecology")),
        U("heredity", Y12, "Module 5: Heredity", "DNA → mRNA → protein", "Reproduction, cell replication, DNA and protein synthesis, inheritance patterns and population genetics.",
          "Module 5: Heredity.",
          AS(12, "cell-division-and-inheritance", "dna-genes-and-protein-synthesis") + UC(13, "genetics-populations-and-evolution") + IS(12, "principles-of-inheritance-and-variation", "molecular-basis-of-inheritance", "human-reproduction")),
        U("genetic-change", Y12, "Module 6: Genetic Change", "A mutation is a change in the DNA sequence", "Mutations and their causes, biotechnology, genetic technologies and their uses and effects.",
          "Module 6: Genetic change.",
          AS(12, "mutations-and-biotechnology") + UC(13, "gene-expression-and-biotechnology") + IS(12, "biotechnology-principles-and-processes", "biotechnology-and-its-applications")),
        U("infectious-disease", Y12, "Module 7: Infectious Disease", "Antibodies are specific to one antigen", "Pathogens and their transmission, the immune response, vaccination, epidemics and the control of disease.",
          "Module 7: Infectious disease.",
          AS(12, "infectious-disease-and-immunity") + UC(12, "cells-and-the-immune-system") + IS(12, "human-health-and-disease", "microbes-in-human-welfare") + UC(10, "infection-and-response")),
        U("non-infectious-disease-and-disorders", Y12, "Module 8: Non-infectious Disease and Disorders", "Negative feedback keeps conditions stable", "Homeostasis, causes and effects of non-infectious disease, epidemiology, and technologies for disorders.",
          "Module 8: Non-infectious disease and disorders.",
          AS(12, "homeostasis") + UC(13, "response-and-homeostasis") + IS(11, "neural-control-and-coordination", "chemical-coordination-and-integration", "excretory-products-and-their-elimination") + UC(11, "homeostasis-and-hormones")),
    ]


# ---------------------------------------------------------------- Chemistry
def chemistry():
    Y11, Y12 = "Year 11 modules", "Year 12 modules"
    return [
        U("properties-and-structure-of-matter", Y11, "Module 1: Properties and Structure of Matter", "Protons fix the element; electrons fix its chemistry", "Atomic structure, electron configuration, the periodic table and its trends, and bonding and properties.",
          "Module 1: Properties and structure of matter.",
          AS(11, "atomic-structure-and-the-periodic-table", "bonding-and-properties-of-materials") + IS(11, "structure-of-atom", "classification-of-elements-and-periodicity-in-properties") + UC(10, "atomic-structure-and-the-periodic-table", "bonding-and-structure")),
        U("introduction-to-quantitative-chemistry", Y11, "Module 2: Introduction to Quantitative Chemistry", "n = m ÷ MM and c = n ÷ V", "The mole, molar mass, stoichiometry, limiting reagents, concentration and the gas laws.",
          "Module 2: Introduction to quantitative chemistry.",
          AS(11, "moles-and-chemical-reactions", "intermolecular-forces-and-gases") + IS(11, "some-basic-concepts-of-chemistry") + UC(10, "quantitative-chemistry")),
        U("reactive-chemistry", Y11, "Module 3: Reactive Chemistry", "OIL RIG: oxidation is loss of electrons", "Types of reactions, the activity series, redox and galvanic cells, and rates of reaction.",
          "Module 3: Reactive chemistry.",
          AS(12, "oxidation-and-reduction") + AS(11, "rates-of-reaction") + IS(11, "redox-reactions") + UC(10, "chemical-changes") + UC(9, "reactivity-and-extraction"), own="inorganic:400"),
        U("drivers-of-reactions", Y11, "Module 4: Drivers of Reactions", "ΔG = ΔH − TΔS", "Energy changes, enthalpy and Hess’s law, bond energies, entropy and Gibbs free energy.",
          "Module 4: Drivers of reactions.",
          UC(12, "bonding-and-energetics") + UC(13, "thermodynamics-and-rate-equations") + IS(11, "chemical-thermodynamics") + UC(10, "energy-changes")),
        U("equilibrium-and-acid-reactions", Y12, "Module 5: Equilibrium and Acid Reactions", "K = [products] ÷ [reactants]", "Static and dynamic equilibrium, Le Chatelier’s principle, the equilibrium constant and solubility.",
          "Module 5: Equilibrium and acid reactions.",
          AS(12, "chemical-equilibrium") + UC(12, "kinetics-and-equilibria") + IS(11, "equilibrium") + UC(11, "rates-and-equilibrium")),
        U("acid-base-reactions", Y12, "Module 6: Acid/Base Reactions", "pH = −log₁₀[H₃O⁺]", "Properties of acids and bases, Brønsted–Lowry theory, pH, titrations, buffers and indicators.",
          "Module 6: Acid/base reactions.",
          AS(12, "acids-bases-and-ph") + AS(11, "aqueous-solutions-and-acidity") + UC(13, "acids-bases-and-electrode-potentials")),
        U("organic-chemistry", Y12, "Module 7: Organic Chemistry", "Alkenes add across the double bond", "Naming, isomers, hydrocarbons, alcohols, carboxylic acids, esters, amines and polymers.",
          "Module 7: Organic chemistry.",
          AS(12, "organic-chemistry") + UC(12, "organic-chemistry-alkanes-alkenes-and-alcohols") + IS(11, "hydrocarbons") + IS(12, "alcohols-phenols-and-ethers", "aldehydes-ketones-and-carboxylic-acids", "haloalkanes-and-haloarenes", "amines") + UC(11, "organic-chemistry"),
          own="organic:700"),
        U("applying-chemical-ideas", Y12, "Module 8: Applying Chemical Ideas", "Each set of equivalent H gives one NMR signal", "Tests for ions, gravimetric and volumetric analysis, spectroscopy (MS, IR, NMR) and chemical synthesis.",
          "Module 8: Applying chemical ideas.",
          AS(12, "chemical-synthesis-and-analysis") + UC(13, "further-organic-chemistry-and-analysis", "transition-metals") + UC(11, "chemical-analysis"), own="organic2:500"),
    ]


# ---------------------------------------------------------------- Physics
def physics():
    Y11, Y12 = "Year 11 modules", "Year 12 modules"
    return [
        U("kinematics", Y11, "Module 1: Kinematics", "v = u + at and s = ut + ½at²", "Displacement, velocity and acceleration, motion graphs, the equations of motion and relative velocity.",
          "Module 1: Kinematics.",
          AS(11, "linear-motion-and-force") + IS(11, "motion-in-a-straight-line", "motion-in-a-plane") + BC(11, "kinematics")),
        U("dynamics", Y11, "Module 2: Dynamics", "ΣF = ma", "Newton’s laws, forces and friction, work, energy and power, and momentum and impulse.",
          "Module 2: Dynamics.",
          UC(12, "mechanics-and-materials") + IS(11, "laws-of-motion", "work-energy-and-power") + BC(11, "forces-and-newtons-laws", "energy-work-and-power")),
        U("waves-and-thermodynamics", Y11, "Module 3: Waves and Thermodynamics", "v = fλ and Q = mcΔT", "Wave properties, sound, light and ray models, specific heat capacity, latent heat and thermal conduction.",
          "Module 3: Waves and thermodynamics.",
          AS(11, "waves", "heating-processes") + UC(12, "waves-and-optics") + IS(11, "waves", "thermal-properties-of-matter")),
        U("electricity-and-magnetism", Y11, "Module 4: Electricity and Magnetism", "V = IR and P = VI", "Electrostatics, electric fields, current, resistance, circuits and magnetic fields of currents.",
          "Module 4: Electricity and magnetism.",
          AS(11, "electrical-circuits") + UC(12, "electricity") + IS(12, "current-electricity", "electric-charges-and-fields") + BC(11, "dc-circuits")),
        U("advanced-mechanics", Y12, "Module 5: Advanced Mechanics", "a = v² ÷ r and F = GMm ÷ r²", "Projectile motion, uniform circular motion, banked tracks, gravitational fields, orbits and Kepler’s laws.",
          "Module 5: Advanced mechanics.",
          AS(12, "projectile-and-circular-motion", "gravitational-fields-and-orbits") + UC(13, "gravitational-and-electric-fields") + IS(11, "gravitation")),
        U("electromagnetism", Y12, "Module 6: Electromagnetism", "F = qvB sin θ and ε = −NΔΦ ÷ Δt", "Charged particles in fields, the motor effect, electromagnetic induction, generators, motors and transformers.",
          "Module 6: Electromagnetism.",
          AS(12, "electromagnetism") + UC(13, "capacitors-and-magnetic-fields") + IS(12, "moving-charges-and-magnetism", "electromagnetic-induction", "alternating-current")),
        U("the-nature-of-light", Y12, "Module 7: The Nature of Light", "E = hf and t = t₀ ÷ √(1 − v²/c²)", "Electromagnetic spectrum, interference and diffraction, polarisation, the photoelectric effect and special relativity.",
          "Module 7: The nature of light.",
          AS(12, "special-relativity", "quantum-theory") + IS(12, "wave-optics", "dual-nature-of-radiation-and-matter", "electromagnetic-waves") + UC(12, "particles-and-quantum-phenomena")),
        U("from-the-universe-to-the-atom", Y12, "Module 8: From the Universe to the Atom", "E = mc² links mass and energy", "The Big Bang, stars and spectra, the Bohr model, the nucleus, radioactive decay, fission, fusion and the Standard Model.",
          "Module 8: From the universe to the atom.",
          AS(12, "the-standard-model") + AS(11, "ionising-radiation-and-nuclear-reactions") + UC(13, "nuclear-physics") + IS(12, "atoms", "nuclei") + ASC(10, "the-big-bang-and-the-universe")),
    ]


# ---------------------------------------------------------------- Earth and Environmental Science
def earth_and_environmental_science():
    Y11, Y12 = "Year 11 modules", "Year 12 modules"
    return [
        U("earths-resources", Y11, "Module 1: Earth’s Resources", "Igneous, sedimentary, metamorphic", "Minerals and rocks, the rock cycle, Earth’s spheres, and how resources are found and used.",
          "Module 1: Earth’s resources.",
          AS(11, "earth-systems-and-the-geosphere") + BC(11, "earth-materials-and-the-rock-cycle") + BC(12, "minerals-and-rocks") + UC(8, "rocks-and-the-rock-cycle")),
        U("plate-tectonics", Y11, "Module 2: Plate Tectonics", "Plates diverge, converge or slide past", "The evidence for plate tectonics, plate boundaries and their landforms, and the energy driving plate motion.",
          "Module 2: Plate tectonics.",
          BC(11, "plate-tectonics") + BC(12, "plate-tectonics-and-volcanoes") + ASC(8, "plate-tectonics")
          + GEN("gen_us_science_ess_plate_tectonics_and_crust_age.py", "us/science/earth-and-space-science/plate-tectonics-and-crust-age")
          + GEN("gen_ph_science_g9_plate_boundaries_and_continental_drift.py", "ph/science/grade-9/plate-boundaries-and-continental-drift")
          + GEN("gen_ph_science_g10_plate_tectonics_and_mountain_formation.py", "ph/science/grade-10/plate-tectonics-and-mountain-formation")),
        U("energy-transformations", Y11, "Module 3: Energy Transformations", "Most incoming energy is re-radiated as infrared", "Earth’s energy budget, atmospheric and ocean circulation, the water cycle and energy in Earth systems.",
          "Module 3: Energy transformations.",
          AS(11, "energy-for-earth-processes", "atmospheric-and-ocean-circulation") + BC(11, "energy-budget-and-climate-change", "the-atmosphere-and-weather", "water-and-the-oceans")),
        U("human-impacts", Y11, "Module 4: Human Impacts", "Humans can change every Earth sphere", "Water, soil and air pollution, biogeochemical cycles, land use and biodiversity, and managing human impacts.",
          "Module 4: Human impacts.",
          AS(11, "atmosphere-hydrosphere-and-biosphere", "biogeochemical-cycles") + AS(12, "managing-environmental-impacts") + UC(11, "using-resources")),
        U("earths-processes", Y12, "Module 5: Earth’s Processes", "Lower layers are older (superposition)", "Geological time, relative and absolute dating, fossils, weathering, erosion and landscape change.",
          "Module 5: Earth’s processes.",
          BC(12, "geologic-time-and-dating", "surface-processes") + UC(8, "rocks-and-the-rock-cycle") + ASC(8, "rock-cycle")),
        U("hazards", Y12, "Module 6: Hazards", "Magnitude measures energy released", "Earthquakes, volcanoes, tsunamis, storms, floods and bushfires: their causes, effects, prediction and management.",
          "Module 6: Hazards.",
          AS(12, "geological-hazards", "climate-change-and-weather-hazards") + BC(12, "earthquakes-and-seismic-waves")),
        U("climate-science", Y12, "Module 7: Climate Science", "More greenhouse gas traps more heat", "The greenhouse effect, past climates and their evidence, climate models and the effects of climate change.",
          "Module 7: Climate science.",
          AS(12, "climate-change-and-weather-hazards") + UC(11, "chemistry-of-the-atmosphere") + ASC(10, "global-systems-and-climate-change") + BC(11, "energy-budget-and-climate-change")),
        U("resource-management", Y12, "Module 8: Resource Management", "Renewable resources can be replaced", "Mineral and energy resources, water and soil management, renewable energy and sustainable use.",
          "Module 8: Resource management.",
          AS(12, "mineral-and-energy-resources", "water-soil-and-renewable-resources") + ZA(11, "the-lithosphere-and-mining") + UC(11, "using-resources")),
    ]


def units(sect):
    return {"mathematics-standard-2": mathematics_standard_2, "mathematics-advanced": mathematics_advanced,
            "mathematics-extension-1": mathematics_extension_1, "mathematics-extension-2": mathematics_extension_2,
            "biology": biology, "chemistry": chemistry, "physics": physics,
            "earth-and-environmental-science": earth_and_environmental_science}[sect]()
