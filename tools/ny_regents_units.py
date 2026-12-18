# -*- coding: utf-8 -*-
"""Units of the New York State Regents practice (tools/ny_regents.py): Algebra I, Geometry, Algebra II, Life Science: Biology,
Earth and Space Sciences, Chemistry, Physics, U.S. History and Government, Global History and Geography II and English Language Arts."""
import os
from ca_eqao_units import U
import tx_staar_units as T

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
URL = "https://www.nysed.gov/state-assessment/high-school-regents-examinations"
STD = "New York State Regents Examination in %s, based on the New York State Learning Standards"
SECT = {
    "algebra-i": ("Algebra I", URL, STD % "Algebra I (Next Generation Mathematics Learning Standards)"),
    "geometry": ("Geometry", URL, STD % "Geometry (Next Generation Mathematics Learning Standards)"),
    "algebra-ii": ("Algebra II", URL, STD % "Algebra II (Next Generation Mathematics Learning Standards)"),
    "life-science-biology": ("Life Science: Biology", URL, STD % "Life Science: Biology (P-12 Science Learning Standards)"),
    "earth-and-space-sciences": ("Earth and Space Sciences", URL, STD % "Earth and Space Sciences (P-12 Science Learning Standards)"),
    "chemistry": ("Chemistry", URL, STD % "Chemistry"),
    "physics": ("Physics", URL, STD % "Physics"),
    "us-history-and-government": ("U.S. History and Government", URL, STD % "United States History and Government (Framework)"),
    "global-history-and-geography-ii": ("Global History and Geography II", URL, STD % "Global History and Geography II (Framework)"),
    "english-language-arts": ("English Language Arts", URL, STD % "English Language Arts (Next Generation ELA Learning Standards)"),
}
ORDER = list(SECT)


def label(sect):
    return "Regents " + SECT[sect][0]


def subject(sect):
    return "regents"


def _x(path, *s):
    import ca_eqao
    return ca_eqao.X(path, *s)


def UM(g, *s):
    return _x("us/math/" + g, *s)


def TM(g, *s):
    return _x("us-tx/math/" + g, *s)


_PRE = {"biology": "bio", "chemistry": "chem", "physics": "phys", "earth-and-space-science": "ess"}


def US(g, *s):
    """US NGSS science unit and new variants of it"""
    out = []
    for x in s:
        assert os.path.exists(os.path.join(ROOT, "content", "us/science", g, x + ".json")), (g, x)
        out.append(("content", "us/science/" + g, x))
        f = "gen_us_science_%s_%s.py" % (_PRE[g], x.replace("-", "_"))
        if os.path.exists(os.path.join(HERE, f)):
            out.append(("gen", f, "us/science/%s/%s" % (g, x)))
    return out


def C(*paths):
    """other units as they are: "country/subject/grade/slug" """
    out = []
    for x in paths:
        assert os.path.exists(os.path.join(ROOT, "content", x + ".json")), x
        out.append(("content",) + tuple(x.rsplit("/", 1)))
    return out


def USG(g, *s):
    """US middle-school NGSS unit and new variants of it"""
    out = []
    for x in s:
        assert os.path.exists(os.path.join(ROOT, "content", "us/science", g, x + ".json")), (g, x)
        out.append(("content", "us/science/" + g, x))
        f = "gen_us_science_g%s_%s.py" % (g.split("-")[1], x.replace("-", "_"))
        if os.path.exists(os.path.join(HERE, f)):
            out.append(("gen", f, "us/science/%s/%s" % (g, x)))
    return out


def AP(course, *s):
    return [("content", "us/ap/" + course, x) for x in s]


def _m(rows):
    return [U(slug, dom, title, kb, ks, std, src) for slug, dom, title, kb, ks, std, src in rows]


NQ, AL, FN, SP = "Number and Quantity", "Algebra", "Functions", "Statistics and Probability"


def algebra_i():
    return _m([
        ("exponents-and-radicals", NQ, "Exponents, Radicals and Real Numbers", "A rational exponent is a root: x^(1/2) = √x.",
         "Simplify expressions with integer and rational exponents and radicals, and tell rational and irrational numbers apart.",
         "use properties of exponents and radicals and of rational and irrational numbers (AI-N.RN.1–3)",
         UM("algebra-1", "rational-exponents", "simplifying-radicals") + TM("algebra-1", "exponents-and-radicals")),
        ("linear-equations-and-inequalities", AL, "Linear Equations and Inequalities", "Flip the sign when you multiply by a negative.",
         "Solve multi-step and literal equations, compound inequalities and absolute value equations.",
         "create and solve linear equations and inequalities in one variable and rearrange formulas (AI-A.CED.1, AI-A.CED.4, AI-A.REI.3)",
         UM("algebra-1", "multi-step-equations", "literal-equations", "multi-step-and-compound-inequalities", "absolute-value-equations-and-inequalities")
         + TM("algebra-1", "solving-linear-equations", "linear-inequalities", "literal-equations-and-formulas")),
        ("functions-domain-and-range", FN, "Functions, Domain and Range", "Each input has exactly one output.",
         "Decide whether a relation is a function, use function notation and find domain and range from graphs and tables.",
         "understand functions and function notation and find domain and range (AI-F.IF.1, AI-F.IF.2, AI-F.IF.5)",
         UM("algebra-1", "function-notation", "domain-and-range") + TM("algebra-1", "functions-and-function-notation", "domain-and-range")),
        ("linear-functions-and-graphs", FN, "Linear Functions and Their Graphs", "In y = mx + b, m is the slope.",
         "Find slope and rate of change, graph lines and write their equations, including parallel and perpendicular lines.",
         "interpret rate of change, graph linear functions and write linear equations (AI-F.IF.6, AI-F.IF.7, AI-F.LE.2)",
         UM("algebra-1", "forms-of-linear-equations") + TM("algebra-1", "slope-and-rate-of-change", "graphing-linear-functions", "writing-linear-equations",
                                                       "parallel-and-perpendicular-lines", "transformations-of-linear-functions")),
        ("systems-of-equations-and-inequalities", AL, "Systems of Equations and Inequalities", "The solution is where the graphs meet.",
         "Solve systems of linear equations by graphing, substitution and elimination, and graph systems of inequalities.",
         "solve systems of linear equations and graph systems of linear inequalities (AI-A.REI.6, AI-A.REI.12)",
         UM("algebra-1", "systems-of-linear-equations", "systems-of-linear-inequalities") + TM("algebra-1", "systems-of-linear-equations", "systems-of-linear-inequalities")),
        ("polynomials-and-factoring", AL, "Polynomials and Factoring", "Factor out the greatest common factor first.",
         "Add, subtract and multiply polynomials and factor trinomials and differences of squares.",
         "perform arithmetic on polynomials and factor quadratic expressions (AI-A.SSE.2, AI-A.APR.1)",
         UM("algebra-1", "polynomial-operations", "factoring-polynomials") + TM("algebra-1", "polynomial-operations", "factoring", "dividing-polynomials")),
        ("quadratic-equations", AL, "Solving Quadratic Equations", "Set the equation equal to 0 before factoring.",
         "Solve quadratic equations by factoring, square roots, completing the square and the quadratic formula.",
         "solve quadratic equations in one variable (AI-A.REI.4)",
         UM("algebra-1", "solving-quadratics-by-factoring", "quadratic-formula-and-completing-the-square") + TM("algebra-1", "solving-quadratic-equations")),
        ("quadratic-functions", FN, "Quadratic Functions and Their Graphs", "The vertex is the turning point of the parabola.",
         "Graph quadratic functions, find the vertex, axis of symmetry and zeros, and describe transformations.",
         "graph quadratic functions and identify key features and transformations (AI-F.IF.4, AI-F.IF.8a, AI-F.BF.3)",
         UM("algebra-1", "graphing-quadratic-functions") + TM("algebra-1", "graphing-quadratic-functions", "writing-quadratic-functions",
                                                          "transformations-of-quadratic-functions")),
        ("exponential-functions-and-sequences", FN, "Exponential Functions and Sequences", "Growth multiplies; linear change adds.",
         "Model exponential growth and decay and find terms of arithmetic and geometric sequences.",
         "distinguish linear and exponential models and write arithmetic and geometric sequences (AI-F.LE.1, AI-F.IF.3, AI-F.BF.2)",
         UM("algebra-1", "exponential-growth-and-decay", "arithmetic-and-geometric-sequences") + TM("algebra-1", "exponential-functions", "arithmetic-and-geometric-sequences")),
        ("statistics-and-data", SP, "Statistics and Data", "Correlation does not prove causation.",
         "Compare data with box plots and standard deviation, and use scatter plots, lines of best fit and residuals.",
         "summarize and interpret one- and two-variable data, including correlation and residuals (AI-S.ID.1–9)",
         UM("algebra-1", "box-plots-and-standard-deviation", "correlation-and-residuals") + TM("algebra-1", "correlation-and-lines-of-fit")),
    ])


CO, SRT, CI, GPE, GMD = ("Congruence", "Similarity, Right Triangles and Trigonometry", "Circles", "Expressing Geometric Properties with Equations",
                         "Geometric Measurement and Dimension")


def geometry():
    return _m([
        ("geometric-definitions-and-proof", CO, "Geometric Definitions and Proof", "A counterexample shows a statement is false.",
         "Use points, lines, planes, segments and angle pairs, and reason with conditional statements and proofs.",
         "know precise definitions and prove theorems about lines and angles (G-CO.1, G-CO.9)",
         UM("geometry", "points-lines-and-planes", "segment-addition-and-midpoints", "angle-pairs", "conditional-statements-and-proof")
         + TM("geometry", "points-lines-planes-and-definitions", "conditional-statements-and-counterexamples", "segments-midpoints-and-partitions")),
        ("rigid-motions-and-transformations", CO, "Rigid Motions and Transformations", "Rigid motions keep length and angle measure.",
         "Translate, reflect and rotate figures, describe sequences of transformations and find lines of symmetry.",
         "represent and describe transformations and symmetry in the plane (G-CO.2–6)",
         UM("geometry", "rigid-transformations") + TM("geometry", "transformations", "reflectional-and-rotational-symmetry")),
        ("parallel-lines-and-triangles", CO, "Parallel Lines and Triangle Theorems", "The angles of a triangle add up to 180°.",
         "Use angles formed by parallel lines, triangle angle sums, the triangle inequality, midsegments and centers.",
         "prove theorems about parallel lines and triangles (G-CO.9, G-CO.10)",
         UM("geometry", "parallel-lines-and-transversals", "triangle-angle-theorems", "midsegments-and-triangle-centers")
         + TM("geometry", "angles-and-parallel-lines", "triangle-angle-theorems", "triangle-inequality-theorem", "midsegments-bisectors-and-medians")),
        ("congruent-triangles-and-quadrilaterals", CO, "Congruent Triangles and Quadrilaterals", "SSA does not prove triangles congruent.",
         "Prove triangles congruent with SSS, SAS, ASA, AAS and HL, and use properties of parallelograms and other quadrilaterals.",
         "use congruence criteria for triangles and prove theorems about parallelograms (G-CO.7, G-CO.8, G-CO.11, G-SRT.5)",
         UM("geometry", "congruent-triangles", "polygons-and-quadrilaterals") + TM("geometry", "proving-triangles-congruent", "quadrilaterals-and-polygon-angles")),
        ("similarity-and-dilations", SRT, "Similarity and Dilations", "A dilation multiplies every length by the scale factor.",
         "Dilate figures, prove triangles similar and use proportions, the side-splitter theorem and the geometric mean.",
         "understand similarity in terms of dilations and prove theorems involving similarity (G-SRT.1–5)",
         UM("geometry", "dilations-and-similarity", "similar-triangles")
         + TM("geometry", "dilations-and-similar-figures", "similar-triangles-and-proportionality", "right-triangle-similarity-and-geometric-mean")),
        ("right-triangles-and-trigonometry", SRT, "Right Triangles and Trigonometry", "SOH-CAH-TOA.",
         "Use the Pythagorean theorem, special right triangles and sine, cosine and tangent to find sides and angles.",
         "define trigonometric ratios and solve problems involving right triangles (G-SRT.6–8)",
         UM("geometry", "pythagorean-theorem-and-special-right-triangles", "right-triangle-trigonometry")
         + TM("geometry", "pythagorean-theorem-and-special-right-triangles", "trigonometric-ratios")),
        ("coordinate-geometry", GPE, "Coordinate Geometry", "Perpendicular slopes are negative reciprocals.",
         "Use the distance and midpoint formulas, partition segments, write parallel and perpendicular lines and equations of circles.",
         "use coordinates to prove theorems, write equations of lines and circles (G-GPE.1, G-GPE.4–7)",
         UM("geometry", "distance-and-midpoint-formulas", "slopes-of-parallel-and-perpendicular-lines", "equations-of-circles")
         + TM("geometry", "distance-slope-and-midpoint-formulas", "equations-of-parallel-and-perpendicular-lines", "equations-of-circles")),
        ("circles", CI, "Circles: Angles, Arcs and Sectors", "An inscribed angle is half its intercepted arc.",
         "Find central and inscribed angles, chord, tangent and secant relationships, arc length and sector area.",
         "understand and apply theorems about circles and find arc lengths and areas of sectors (G-C.2, G-C.5)",
         UM("geometry", "circle-angles-and-arcs", "arc-length-and-sector-area") + TM("geometry", "circle-angles-chords-tangents-and-secants", "arc-length-sector-area-and-radians")),
        ("volume-and-modeling", GMD, "Volume, Cross Sections and Modeling", "Volume of a cone is one third of a cylinder.",
         "Find volumes of prisms, cylinders, pyramids, cones and spheres, cross sections, solids of revolution and density.",
         "use volume formulas, identify cross sections and apply geometric concepts in modeling (G-GMD.3, G-GMD.4, G-MG.1–3)",
         UM("geometry", "volume-of-solids", "cross-sections-and-solids-of-revolution")
         + TM("geometry", "volume", "surface-area", "cross-sections-and-solids-of-revolution", "dimensional-change", "area-of-regular-polygons-and-composite-figures")),
    ])


def algebra_ii():
    return _m([
        ("complex-numbers-and-radicals", NQ, "Complex Numbers, Radicals and Rational Exponents", "i² = −1.",
         "Add, subtract, multiply and divide complex numbers, and rewrite expressions with radicals and rational exponents.",
         "perform arithmetic with complex numbers and rewrite expressions with rational exponents (AII-N.CN.1–2, AII-N.RN.1–2)",
         UM("algebra-2", "complex-numbers") + TM("algebra-2", "complex-numbers", "radicals-and-rational-exponents")),
        ("polynomial-functions", AL, "Polynomial Functions", "If p(a) = 0, then (x − a) is a factor.",
         "Divide polynomials, use the remainder theorem, factor, find zeros and sketch polynomial graphs.",
         "understand the relationship between zeros and factors of polynomials and use polynomial identities (AII-A.APR.2–4)",
         UM("algebra-2", "polynomial-division-and-remainder-theorem", "polynomial-functions-and-zeros", "polynomial-identities-and-factoring")
         + TM("algebra-2", "polynomial-operations-and-division", "factoring-polynomials", "cubic-and-cube-root-functions")),
        ("rational-and-radical-equations", AL, "Rational and Radical Expressions and Equations", "Check for extraneous solutions.",
         "Simplify rational expressions, solve rational and radical equations and use inverse variation.",
         "rewrite rational expressions and solve rational and radical equations in one variable (AII-A.APR.6, AII-A.REI.2)",
         UM("algebra-2", "rational-expressions", "rational-and-radical-equations")
         + TM("algebra-2", "rational-expressions", "rational-functions", "rational-equations-and-inverse-variation", "square-root-functions-and-equations")),
        ("functions-and-transformations", FN, "Functions, Inverses and Transformations", "f(x − h) moves the graph h units right.",
         "Compose functions, find inverses and describe how f(x) + k, f(x + k) and k·f(x) change a graph.",
         "build new functions from existing functions and find inverse functions (AII-F.BF.1b, AII-F.BF.3, AII-F.BF.4a)",
         UM("algebra-2", "composition-and-inverse-functions", "transformations-of-functions")
         + TM("algebra-2", "parent-functions", "inverse-functions", "domain-and-range-notation", "absolute-value-functions-equations-and-inequalities")),
        ("quadratics-and-systems", AL, "Quadratics, Parabolas and Systems", "Completing the square gives vertex form.",
         "Complete the square, solve quadratic equations with complex solutions, and solve linear-quadratic and three-variable systems.",
         "solve quadratic equations and systems of equations, including a linear and a quadratic equation (AII-A.REI.4b, AII-A.REI.6–7)",
         TM("algebra-2", "completing-the-square-and-vertex-form", "quadratic-equations-and-inequalities", "linear-quadratic-systems", "systems-of-three-equations",
            "parabolas-focus-and-directrix", "quadratic-through-three-points")),
        ("exponential-and-logarithmic-functions", FN, "Exponential and Logarithmic Functions", "log_b x = y means b^y = x.",
         "Use e and exponential models, the properties of logarithms, and solve exponential and logarithmic equations.",
         "construct and compare exponential models and solve exponential equations with logarithms (AII-F.LE.4, AII-F.IF.8b)",
         UM("algebra-2", "exponential-functions-and-e", "logarithms-and-their-properties", "exponential-and-logarithmic-equations")
         + TM("algebra-2", "exponential-and-logarithmic-functions", "logarithms", "exponential-and-logarithmic-equations")),
        ("sequences-and-series", FN, "Sequences and Series", "A geometric series multiplies by the same ratio.",
         "Write arithmetic and geometric sequences recursively and explicitly and find the sum of a finite geometric series.",
         "write sequences with explicit and recursive formulas and derive the sum of a finite geometric series (AII-F.BF.2, AII-A.SSE.4)",
         UM("algebra-2", "sequences-and-series") + TM("precalculus", "sequences-series-and-sigma-notation") + UM("algebra-1", "arithmetic-and-geometric-sequences")
         + TM("algebra-1", "arithmetic-and-geometric-sequences")),
        ("trigonometric-functions", FN, "Trigonometric Functions", "One full turn is 2π radians.",
         "Use radians and the unit circle, graph sine and cosine, find amplitude, period and midline and use the Pythagorean identity.",
         "extend the domain of trigonometric functions using the unit circle and model periodic phenomena (AII-F.TF.1–2, AII-F.TF.5, AII-F.TF.8)",
         UM("algebra-2", "unit-circle-and-radians", "graphs-of-sine-and-cosine")
         + TM("precalculus", "degrees-radians-and-reference-angles", "trigonometric-values-of-special-angles", "graphs-of-trigonometric-functions", "sinusoidal-models")),
        ("statistics-and-probability", SP, "Statistics and Probability", "About 68% of data lie within one standard deviation.",
         "Use the normal distribution, sampling and margin of error, and find conditional and independent probabilities.",
         "use the normal distribution, make inferences from samples and apply rules of probability (AII-S.ID.4, AII-S.IC.1–6, AII-S.CP.1–7)",
         UM("algebra-2", "normal-distribution", "statistical-studies-and-margin-of-error") + TM("algebra-2", "data-and-regression")
         + UM("geometry", "conditional-probability") + TM("geometry", "independent-and-conditional-probability")),
    ])


def _s(rows):
    return [U(slug, dom, title, kb, ks, std, src) for slug, dom, title, kb, ks, std, src in rows]


def TS(*s):
    return T.S("biology", *s)


def life_science_biology():
    return _s([
        ("biomolecules-and-cell-structure", "Structure and Function", "Biomolecules and Cell Structure", "Enzymes speed up reactions without being used up.",
         "Describe carbohydrates, lipids, proteins and nucleic acids, cell organelles, prokaryotes, eukaryotes and viruses, and enzymes.",
         "construct explanations of how the structures of biomolecules and cells relate to their functions (LS1-1, LS1-6)",
         US("biology", "carbon-and-macromolecules", "levels-of-organization") + TS("prokaryotes-eukaryotes-and-viruses", "enzymes")
         + AP("biology", "chemistry-of-life", "cell-structure-and-function")),
        ("homeostasis-and-cell-transport", "Structure and Function", "Homeostasis and Cell Transport", "Negative feedback brings a value back to normal.",
         "Explain diffusion, osmosis and active transport, feedback mechanisms and how body systems keep homeostasis.",
         "investigate how feedback mechanisms maintain homeostasis and how materials move across membranes (LS1-2, LS1-3)",
         US("biology", "homeostasis-and-feedback") + TS("cell-membrane-transport", "homeostasis-and-feedback", "plant-systems")),
        ("cell-division-and-differentiation", "Growth and Development", "Mitosis, Meiosis and Differentiation", "Mitosis makes identical cells; meiosis makes gametes.",
         "Describe the cell cycle, mitosis, meiosis, cell differentiation and what happens when the cell cycle goes wrong.",
         "use models to explain cell division and differentiation in complex organisms (LS1-4, LS3-2)",
         US("biology", "cell-division-and-differentiation", "meiosis-and-genetic-variation") + TS("cell-cycle-regulation-and-cancer")
         + AP("biology", "cell-communication-and-cell-cycle")),
        ("dna-genes-and-protein-synthesis", "Inheritance and Variation", "DNA, Genes and Protein Synthesis", "DNA → RNA → protein.",
         "Explain DNA structure and replication, transcription and translation, mutations and genetic technology.",
         "explain how DNA codes for proteins and how mutations and genetic engineering change traits (LS1-1, LS3-1, LS3-2)",
         US("biology", "dna-and-protein-synthesis") + TS("dna-and-protein-synthesis", "mutations-and-molecular-technologies")
         + AP("biology", "gene-expression-and-regulation")),
        ("heredity-and-genetics", "Inheritance and Variation", "Heredity and Genetics", "Each parent passes on one allele for each gene.",
         "Solve Punnett squares, explain dominant, recessive, incomplete and sex-linked traits and the sources of variation.",
         "apply statistics and probability to explain the variation and distribution of traits (LS3-1–3)",
         US("biology", "punnett-squares-and-heredity") + TS("punnett-squares-and-heredity") + AP("biology", "heredity")),
        ("photosynthesis-and-cellular-respiration", "Matter and Energy", "Photosynthesis and Cellular Respiration", "Photosynthesis stores energy; respiration releases it.",
         "Compare the inputs and outputs of photosynthesis and aerobic and anaerobic respiration and how ATP carries energy.",
         "use models to show how photosynthesis and cellular respiration transform matter and energy (LS1-5, LS1-7)",
         US("biology", "photosynthesis", "cellular-respiration") + TS("photosynthesis", "cellular-respiration") + AP("biology", "cellular-energetics")),
        ("ecosystems-energy-and-cycles", "Interdependent Relationships", "Ecosystems, Energy Flow and Cycles", "Only about 10% of energy passes up each level.",
         "Explain food webs, energy pyramids, the carbon and nitrogen cycles, carrying capacity and how ecosystems respond to change.",
         "explain energy flow and matter cycling, carrying capacity and ecosystem stability (LS2-1–7)",
         US("biology", "energy-flow-and-matter-cycling", "carbon-cycle", "populations-and-carrying-capacity", "ecosystem-stability-and-biodiversity", "group-behavior")
         + TS("ecological-relationships-and-the-nitrogen-cycle") + AP("biology", "ecology")),
        ("evolution-and-natural-selection", "Biological Evolution", "Evolution and Natural Selection", "Natural selection acts on variation that already exists.",
         "Analyze fossil, anatomical and molecular evidence, natural selection, adaptation, speciation and extinction.",
         "communicate evidence of common ancestry and explain how natural selection leads to adaptation (LS4-1–6)",
         US("biology", "evidence-for-evolution", "natural-selection-and-adaptation", "changes-in-trait-frequency", "speciation-extinction-and-biodiversity")
         + AP("biology", "natural-selection")),
    ])


def ES(*s):
    return T.S("earth-systems-science", *s)


def earth_and_space_sciences():
    return _s([
        ("the-sun-stars-and-the-universe", "Earth's Place in the Universe", "The Sun, Stars and the Universe", "The Sun shines by nuclear fusion.",
         "Explain fusion in the Sun, the life cycle of stars, the origin of the elements and the evidence for the Big Bang.",
         "explain the life span of the Sun, the origin of elements and the Big Bang theory (ESS1-1–3)",
         US("earth-and-space-science", "the-sun-and-nuclear-fusion", "stars-and-the-origin-of-elements", "the-big-bang")),
        ("orbits-and-the-solar-system", "Earth's Place in the Universe", "Orbits and the Solar System", "Planets move fastest when closest to the Sun.",
         "Use Kepler's laws, gravity and the formation of the solar system and the Moon to explain orbital motion.",
         "use mathematical models to predict the motion of orbiting objects in the solar system (ESS1-4)",
         US("earth-and-space-science", "keplers-laws-and-orbits") + ES("keplers-laws-and-orbits", "formation-of-the-solar-system-and-moon")
         + USG("grade-8", "earth-moon-sun-system", "gravity-in-the-solar-system", "scale-of-the-solar-system")),
        ("earths-history-and-dating", "Earth's Place in the Universe", "Earth's History and Rock Dating", "Lower layers are usually older.",
         "Apply superposition and cross-cutting relationships, radioactive half-life and the evidence for Earth's early history.",
         "apply radiometric dating and the rock record to determine the history of Earth (ESS1-5, ESS1-6)",
         US("earth-and-space-science", "earths-early-history", "coevolution-of-life-and-earth") + ES("relative-and-radiometric-dating", "earths-early-history")
         + USG("grade-8", "geologic-time-scale", "fossil-record") + USG("grade-7", "the-rock-cycle")),
        ("plate-tectonics-and-earths-interior", "Earth's Systems", "Plate Tectonics and Earth's Interior", "Plates move because the mantle convects.",
         "Describe Earth's layers, mantle convection, plate boundaries, sea-floor age and the landforms they create.",
         "develop models of Earth's interior and explain plate tectonics and continental and ocean-floor features (ESS2-1, ESS2-3)",
         US("earth-and-space-science", "earths-interior-and-mantle-convection", "plate-tectonics-and-crust-age", "landforms-and-earth-processes")
         + ES("plate-boundaries", "earths-interior-and-mantle-convection", "reading-topographic-and-geologic-maps")),
        ("water-rocks-and-surface-processes", "Earth's Systems", "Water, Rocks and Surface Processes", "Running water is the main agent of erosion.",
         "Explain the properties of water, weathering, erosion, deposition, the rock cycle and how Earth's systems interact.",
         "plan investigations of the properties of water and its effects on Earth materials and surface processes (ESS2-2, ESS2-5)",
         US("earth-and-space-science", "water-and-earth-materials", "feedbacks-in-earth-systems") + ES("water-and-earth-materials", "landforms-and-earth-processes")),
        ("weather-and-climate", "Earth's Systems", "Weather, Climate and Energy Flow", "Air moves from high pressure to low pressure.",
         "Explain the atmosphere, the greenhouse effect, ocean currents, weather systems, fronts and El Niño.",
         "use models of energy flow to describe weather and climate (ESS2-4, ESS2-6)",
         US("earth-and-space-science", "climate-and-energy-flow", "carbon-cycle-and-earth-systems")
         + ES("atmosphere-layers-and-the-greenhouse-effect", "ocean-circulation", "weather-systems-and-el-nino", "extreme-weather-and-its-impacts")),
        ("resources-hazards-and-climate-change", "Earth and Human Activity", "Resources, Hazards and Climate Change", "More CO₂ traps more heat.",
         "Analyze natural resources and hazards, sustainability, human impact and climate change data and models.",
         "evaluate natural resources and hazards and analyze climate change data and models (ESS3-1–6)",
         US("earth-and-space-science", "natural-resources-and-hazards", "sustainability-and-human-impact", "climate-change-data-and-models")
         + ES("natural-resources-and-hazards", "climate-change-data-and-models")),
    ])


def CS(*s):
    return T.S("chemistry", *s)


def chemistry():
    return _s([
        ("atomic-structure", "Atomic Concepts", "Atomic Structure", "Protons decide the element; neutrons decide the isotope.",
         "Use protons, neutrons and electrons, isotopes and average atomic mass, electron configurations and emission spectra.",
         "explain the structure of the atom, isotopes and electron configurations (Atomic Concepts)",
         US("chemistry", "atomic-structure-and-isotopes") + CS("atomic-structure-and-isotopes", "electron-configurations-and-lewis-structures", "light-and-emission-spectra")
         + AP("chemistry", "atomic-structure-and-properties")),
        ("periodic-table", "Periodic Table", "The Periodic Table and Its Trends", "Atomic radius grows down a group.",
         "Use groups and periods, metals, nonmetals and metalloids, and trends in radius, ionization energy and electronegativity.",
         "explain the arrangement of the Periodic Table and periodic trends (Periodic Table)",
         US("chemistry", "periodic-table-and-trends") + CS("periodic-table-and-trends") + AP("chemistry", "atomic-structure-and-properties")
         + C("au/science/year-10/the-periodic-table", "ca-bc/science/grade-9/atoms-and-the-periodic-table", "ca-on/science/grade-9/atoms-and-the-periodic-table",
             "ie/science/first-year/periodic-table", "in/science/class-11/classification-of-elements-and-periodicity-in-properties",
             "za/science/grade-10/the-periodic-table", "ng/science/sss-1/the-periodic-table")),
        ("chemical-bonding", "Chemical Bonding", "Chemical Bonding and Molecular Shape", "Metals give electrons; nonmetals take or share them.",
         "Describe ionic, covalent and metallic bonds, Lewis structures, polarity, intermolecular forces and properties of substances.",
         "explain how atoms bond and how bonding and intermolecular forces determine properties (Chemical Bonding)",
         US("chemistry", "chemical-bonding", "intermolecular-forces-and-properties", "molecular-structure-and-materials")
         + CS("chemical-bonding", "intermolecular-forces-and-properties") + AP("chemistry", "compound-structure-and-properties")),
        ("moles-formulas-and-stoichiometry", "Math of Chemistry", "Moles, Formulas and Stoichiometry", "Coefficients give mole ratios.",
         "Name compounds and write formulas, find molar mass and percent composition, balance equations and do mole calculations.",
         "use formulas, the mole and balanced equations to calculate quantities in reactions (Math of Chemistry)",
         US("chemistry", "the-mole-and-molar-mass", "balancing-chemical-equations", "stoichiometry")
         + CS("naming-compounds-and-writing-formulas", "percent-composition-and-empirical-formulas", "the-mole-and-molar-mass", "stoichiometry")),
        ("physical-behavior-of-matter", "Physical Behavior of Matter", "Matter, Gases, Heat and Solutions", "Heat flows from warm to cool.",
         "Classify matter, use phase changes and heat calculations, the gas laws, solubility and molarity.",
         "explain phases of matter, heat, the behavior of gases and solutions (Physical Behavior of Matter)",
         US("chemistry", "thermal-energy-and-specific-heat") + CS("thermal-energy-and-specific-heat", "gas-laws", "solutions-and-molarity")
         + AP("chemistry", "properties-of-substances-and-mixtures")),
        ("kinetics-and-equilibrium", "Kinetics and Equilibrium", "Reaction Rates, Energy and Equilibrium", "A catalyst lowers the activation energy.",
         "Explain collision theory, factors that change reaction rate, potential energy diagrams and Le Châtelier's principle.",
         "explain reaction rates, energy changes and equilibrium (Kinetics and Equilibrium)",
         US("chemistry", "reaction-rates", "energy-in-chemical-reactions", "chemical-equilibrium") + CS("energy-in-chemical-reactions") + AP("chemistry", "kinetics", "equilibrium")),
        ("acids-bases-and-reactions", "Acids, Bases and Salts", "Acids, Bases and Types of Reactions", "pH below 7 is acidic.",
         "Classify reactions, use pH, acids and bases, neutralization and titration, and oxidation and reduction.",
         "classify chemical reactions and explain acids, bases, pH and redox (Acids, Bases and Salts; Oxidation-Reduction)",
         US("chemistry", "types-of-chemical-reactions") + CS("types-of-chemical-reactions", "acids-bases-and-ph") + AP("chemistry", "acids-and-bases", "chemical-reactions")),
        ("nuclear-chemistry", "Nuclear Chemistry", "Nuclear Chemistry", "Half-life is the time for half the nuclei to decay.",
         "Write alpha, beta and gamma decay equations, use half-life and compare fission and fusion.",
         "explain radioactive decay, half-life, fission and fusion (Nuclear Chemistry)",
         US("chemistry", "nuclear-chemistry") + CS("nuclear-chemistry")),
    ])


def PS(*s):
    return T.S("physics", *s)


def physics():
    return _s([
        ("kinematics", "Mechanics", "Motion and Kinematics", "Acceleration is the change in velocity per second.",
         "Use displacement, velocity and acceleration, motion graphs, vectors and scalars, and free fall.",
         "describe and calculate motion in one and two dimensions (Mechanics: kinematics)",
         US("physics", "motion-and-kinematics") + PS("motion-and-kinematics", "vectors-and-scalars") + AP("physics-1", "kinematics")),
        ("forces-and-newtons-laws", "Mechanics", "Forces and Newton's Laws", "Net force equals mass times acceleration.",
         "Use Newton's three laws, free-body diagrams, friction and net force.",
         "apply Newton's laws of motion to objects at rest and in motion (Mechanics: dynamics)",
         US("physics", "newtons-laws-and-net-force") + PS("newtons-laws-and-net-force") + AP("physics-1", "force-and-translational-dynamics")),
        ("projectiles-circular-motion-and-gravity", "Mechanics", "Projectiles, Circular Motion and Gravity", "Gravity gets 4 times weaker at double the distance.",
         "Solve projectile and circular motion problems and use Newton's law of universal gravitation.",
         "analyze projectile motion, uniform circular motion and gravitational force (Mechanics)",
         US("physics", "gravitational-force") + PS("projectile-and-circular-motion", "gravitational-force")
         + USG("grade-8", "gravity-and-mass", "gravity-in-the-solar-system")),
        ("momentum-and-impulse", "Mechanics", "Momentum and Impulse", "Momentum is conserved in a closed system.",
         "Use momentum, impulse and the conservation of momentum in collisions.",
         "apply impulse and the conservation of momentum to collisions (Mechanics: momentum)",
         US("physics", "momentum-and-collisions", "impulse-and-collision-safety") + PS("momentum-and-collisions") + AP("physics-1", "linear-momentum")),
        ("work-energy-and-power", "Energy", "Work, Energy and Power", "Energy is never created or destroyed.",
         "Calculate work, power, kinetic and potential energy, spring energy and efficiency.",
         "apply work, energy and the conservation of energy (Energy)",
         US("physics", "kinetic-and-potential-energy", "conservation-of-energy", "energy-conversion-and-efficiency")
         + PS("work-and-power", "simple-harmonic-motion") + AP("physics-1", "work-energy-and-power")),
        ("electricity-and-circuits", "Electricity and Magnetism", "Electricity and Circuits", "V = IR.",
         "Use charge and Coulomb's law, electric fields, Ohm's law, series and parallel circuits and electric power.",
         "analyze electric charge, fields and circuits (Electricity)",
         US("physics", "electric-force-and-coulombs-law") + PS("charge-and-electric-circuits", "electric-force-and-coulombs-law")
         + AP("physics-2", "electric-circuits", "electric-force-field-and-potential")),
        ("magnetism-and-induction", "Electricity and Magnetism", "Magnetism and Induction", "A changing magnetic field induces a current.",
         "Describe magnetic fields, electromagnets, motors, generators and electromagnetic induction.",
         "explain magnetic fields and electromagnetic induction (Magnetism)",
         US("physics", "electric-and-magnetic-fields", "electromagnetism-and-induction") + PS("electromagnetism-and-induction", "electric-and-magnetic-fields")
         + USG("grade-8", "electric-and-magnetic-forces") + AP("physics-2", "magnetism-and-electromagnetism")),
        ("waves-sound-and-light", "Waves", "Waves, Sound and Light", "v = fλ.",
         "Use wave speed, frequency and wavelength, sound, reflection, refraction, interference and the electromagnetic spectrum.",
         "describe the properties of mechanical and electromagnetic waves (Waves)",
         US("physics", "wave-properties", "wave-technologies", "electromagnetic-radiation-and-matter") + PS("wave-behavior-mirrors-and-lenses", "wave-properties")),
        ("modern-physics", "Modern Physics", "Modern Physics", "Light comes in packets called photons.",
         "Use photon energy, the photoelectric effect, wave-particle duality, energy levels and mass-energy equivalence.",
         "explain the quantum nature of light and matter (Modern Physics)",
         US("physics", "wave-particle-duality", "digital-and-analog-signals") + PS("polarization-and-quantum-applications", "wave-particle-duality", "electromagnetic-radiation-and-matter")
         + AP("physics-2", "modern-physics")),
    ])


def SS(path, *s):
    return T.SS(path, *s)


def OWN_WH(periods, n=500):
    import uk_gcse_own, us_ap_wh
    name = "regents_wh" + "".join(map(str, periods))
    mk = []
    for p in periods:
        mk += [(5, us_ap_wh.MAKERS["wh_terms%d" % p]), (3, us_ap_wh.MAKERS["wh_events%d" % p]), (2, us_ap_wh.MAKERS["wh_cause%d" % p]),
               (2, us_ap_wh.MAKERS["wh_people%d" % p]), (1, us_ap_wh.MAKERS["wh_period%d" % p])]
    uk_gcse_own.MAKERS[name] = mk
    return "%s:%d" % (name, n)


def _h(rows, own_fn):
    out = []
    for slug, dom, title, kb, ks, std, src, own in rows:
        u = U(slug, dom, title, kb, ks, std, list(src))
        if own:
            u["own"] = own_fn(own)
        out.append(u)
    return out


def us_history_and_government():
    return _h([
        ("colonial-foundations-and-the-revolution", "11.1", "Colonial Foundations and the Revolution", "No taxation without representation.",
         "Explain the colonies, the causes of the Revolution and the ideas of the Declaration of Independence.",
         "explain colonial development and the causes and ideas of the American Revolution (11.1)",
         SS("us-history", "colonial-america-and-the-revolution") + SS("grade-5", "thirteen-colonies", "road-to-revolution", "american-revolution")
         + AP("us-history", "period-2-1607-1754", "period-3-1754-1800"), (2, 3)),
        ("constitutional-foundations", "11.2", "Constitutional Foundations", "Checks and balances limit each branch.",
         "Explain the Articles of Confederation, the Constitution, federalism, the Bill of Rights and the early republic.",
         "explain the principles of the Constitution and the development of the early republic (11.2)",
         SS("us-history", "the-constitution-and-the-early-republic") + SS("us-government", "foundations-of-american-government", "principles-of-the-constitution",
                                                                         "federalism", "the-bill-of-rights-and-amendments")
         + AP("us-government-and-politics", "foundations-of-american-democracy"), (3, 4)),
        ("expansion-sectionalism-and-civil-war", "11.3", "Expansion, Sectionalism and the Civil War", "Manifest Destiny drove settlers west.",
         "Explain westward expansion, reform movements, the conflict over slavery, the Civil War and Reconstruction.",
         "explain territorial expansion, sectionalism, the Civil War and Reconstruction (11.3)",
         SS("us-history", "westward-expansion-and-reform", "civil-war-and-reconstruction") + SS("grade-8", "westward-expansion", "sectionalism-and-slavery",
                                                                                               "the-civil-war", "reconstruction")
         + AP("us-history", "period-4-1800-1848", "period-5-1844-1877"), (4, 5)),
        ("industrialization-and-the-progressive-era", "11.4–11.5", "Industrialization, Immigration and Reform", "Muckrakers exposed problems to spur reform.",
         "Explain industrialization, big business and labor, immigration and the Progressive Era reforms.",
         "explain the effects of industrialization and urbanization and the Progressive Era reforms (11.4, 11.5)",
         SS("us-history", "industrialization-and-immigration", "progressive-era-and-imperialism") + AP("us-history", "period-6-1865-1898"), (6,)),
        ("imperialism-and-world-war-i", "11.6", "Imperialism and World War I", "The U.S. gained Pacific and Caribbean territories in 1898.",
         "Explain American imperialism, the Spanish-American War, World War I and the 1920s.",
         "explain the expansion of U.S. power abroad, World War I and the 1920s (11.6)",
         SS("us-history", "world-war-i-and-the-1920s") + AP("us-history", "period-7-1890-1945"), (7,)),
        ("depression-new-deal-and-world-war-ii", "11.7", "The Great Depression, the New Deal and World War II", "The New Deal expanded the federal government's role.",
         "Explain the causes of the Great Depression, the New Deal, U.S. entry into World War II and the home front.",
         "explain the Great Depression, the New Deal and World War II (11.7)",
         SS("us-history", "great-depression-and-the-new-deal", "world-war-ii"), (7,)),
        ("cold-war-and-civil-rights", "11.8–11.9", "The Cold War and the Civil Rights Movement", "Containment aimed to stop the spread of communism.",
         "Explain containment, the Korean and Vietnam Wars, the civil rights movement and other rights movements.",
         "explain Cold War policies and the struggle for civil rights (11.8, 11.9)",
         SS("us-history", "the-cold-war", "the-civil-rights-movement") + AP("us-history", "period-8-1945-1980"), (8,)),
        ("modern-america", "11.10", "Social and Economic Change since 1980", "Globalization and technology reshaped the economy.",
         "Explain the end of the Cold War, globalization, technology, terrorism and recent debates over rights and the economy.",
         "explain domestic and foreign changes in the United States since the 1980s (11.10)",
         SS("us-history", "modern-america") + AP("us-history", "period-9-1980-present"), (9,)),
        ("civic-literacy-and-government", "Civics", "Civic Literacy and Government", "The Supreme Court can declare laws unconstitutional.",
         "Explain the three branches, civil liberties and civil rights, landmark Supreme Court cases, elections and citizenship.",
         "explain the structure of government, constitutional rights, landmark cases and civic participation (Civic Literacy)",
         SS("us-government", "congress-and-the-legislative-branch", "the-presidency-and-the-executive-branch", "the-courts-and-the-judicial-branch",
            "civil-liberties-and-civil-rights", "elections-parties-and-voting", "citizenship-and-civic-participation")
         + AP("us-government-and-politics", "civil-liberties-and-civil-rights", "interactions-among-branches-of-government", "political-participation"), None),
    ], T.OWN)


def global_history_and_geography_ii():
    return _h([
        ("the-world-in-1750", "10.1", "The World in 1750", "Land-based empires and sea trade linked the world.",
         "Describe major empires, trade networks and the Columbian exchange around 1750.",
         "describe the political, economic and social conditions of the world around 1750 (10.1)",
         SS("world-history", "exploration-and-empires") + AP("world-history", "land-based-empires", "transoceanic-interconnections"), (3, 4)),
        ("enlightenment-revolution-and-nationalism", "10.2", "Enlightenment, Revolution and Nationalism", "Locke wrote that people have natural rights.",
         "Explain Enlightenment ideas, the French, Haitian and Latin American revolutions and nationalism in Italy and Germany.",
         "explain how Enlightenment ideas led to revolutions and nationalism (10.2)",
         SS("world-history", "enlightenment-and-revolutions") + AP("world-history", "revolutions"), (5,)),
        ("industrial-revolution-and-imperialism", "10.3–10.4", "The Industrial Revolution and Imperialism", "Factories needed raw materials and markets.",
         "Explain the Industrial Revolution, its social effects, new ideologies, and European and Japanese imperialism and resistance.",
         "explain the causes and effects of industrialization and imperialism (10.3, 10.4)",
         SS("world-history", "industrial-revolution-and-imperialism") + AP("world-history", "consequences-of-industrialization"), (5, 6)),
        ("unresolved-global-conflict", "10.5", "World War I, World War II and the Holocaust", "The Treaty of Versailles blamed Germany for World War I.",
         "Explain the causes and effects of the world wars, the rise of totalitarian states and the Holocaust.",
         "explain the causes and consequences of World War I, World War II and genocide (10.5)",
         SS("world-history", "the-world-wars") + AP("world-history", "global-conflict"), (7,)),
        ("cold-war-and-decolonization", "10.6–10.7", "The Cold War, Decolonization and Nationalism", "India won independence in 1947.",
         "Explain the Cold War, the United Nations, decolonization in Africa and Asia and nationalist movements.",
         "explain the Cold War balance of power and decolonization and nationalism (10.6, 10.7)",
         SS("world-history", "the-cold-war-and-the-modern-world") + AP("world-history", "cold-war-and-decolonization"), (8,)),
        ("tensions-globalization-and-human-rights", "10.8–10.10", "Globalization and Human Rights", "The UN adopted the Declaration of Human Rights in 1948.",
         "Explain tensions between tradition and modernity, globalization, technology, the environment and human rights.",
         "explain globalization, the tensions it creates and the protection of human rights (10.8, 10.9, 10.10)",
         AP("world-history", "globalization") + SS("world-geography", "culture-and-political-geography", "population-and-migration",
                                                   "resources-and-economic-geography"), (9,)),
    ], OWN_WH)


def L(g, *s):
    return T.L(g, *s)


RL, RI, LA, WR = "Reading Comprehension: Literary Texts", "Reading Comprehension: Informational Texts", "Language", "Writing: Argument and Text Analysis"


def english_language_arts():
    out = [U(slug, dom, title, kb, ks, std, [x for g, ss in src for x in L(g, *ss)]) for slug, dom, title, kb, ks, std, src in [
        ("literary-texts", RL, "Reading Literary Texts", "Tone is the author's attitude.",
         "Analyze story structure, point of view, tone, irony, figurative language and theme in literary texts.",
         "analyze how authors develop theme, characters and meaning in literary texts (11-12R1–R6)",
         [("english-3", ("hyperbole-paradox-and-understatement",)), ("english-4", ("narrative-point-of-view-and-unreliable-narrators", "satire-and-irony")),
          ("english-2", ("story-structure", "tone-and-word-choice")), (8, ("dramatic-irony", "dialogue-and-character")), (7, ("sound-devices-in-poetry", "allusions", "theme"))]),
        ("informational-texts", RI, "Reading Informational Texts", "A claim needs relevant evidence.",
         "Find central ideas, evaluate claims, evidence and sources, and analyze how authors structure arguments.",
         "determine central ideas and evaluate arguments, evidence and sources in informational texts (11-12R1–R9)",
         [("english-4", ("argument-structure", "evaluating-sources")), (8, ("conflicting-information", "relevant-and-irrelevant-evidence")),
          (7, ("evaluating-arguments", "authors-point-of-view")), (6, ("claims-and-evidence", "central-idea"))]),
        ("rhetoric-and-writing-strategies", WR, "Rhetoric and Writing Strategies", "Ethos, pathos and logos persuade in different ways.",
         "Identify rhetorical appeals and devices, logical fallacies and the writing strategies authors use to develop ideas.",
         "analyze an author's use of rhetoric and writing strategies to develop a central idea (11-12R6, 11-12W1–W2)",
         [("english-4", ("advanced-rhetorical-devices",)), ("english-2", ("rhetorical-appeals", "logical-fallacies")), (8, ("verbal-irony-and-puns",)),
          (6, ("personification-and-figurative-language",)), (5, ("figurative-language",))]),
        ("vocabulary-in-context", LA, "Vocabulary in Context", "Context clues reveal a word's meaning.",
         "Determine word meanings from context, connotation and nuance, roots and affixes, and academic and foreign words.",
         "determine the meanings of words and phrases and analyze connotation and nuance (11-12L4–L6)",
         [("english-4", ("academic-vocabulary",)), ("english-3", ("latin-and-foreign-phrases",)), ("english-2", ("nuances-in-word-meaning", "euphemism-and-oxymoron")),
          (8, ("shades-of-connotation", "greek-and-latin-roots")), (7, ("greek-and-latin-roots",)), (6, ("greek-and-latin-affixes", "word-relationships-and-analogies"))]),
        ("language-conventions", LA, "Language Conventions", "Parallel items share the same form.",
         "Use parallel structure, phrases and clauses, semicolons and colons, hyphens, sentence variety and correct usage.",
         "demonstrate command of standard English grammar, usage, capitalization and punctuation (11-12L1–L3)",
         [("english-3", ("sentence-variety-and-syntax", "hyphenation", "commonly-confused-words", "contested-usage")),
          ("english-1", ("parallel-structure", "types-of-phrases", "noun-relative-and-adverbial-clauses", "semicolons-and-conjunctive-adverbs", "colons",
                         "word-forms-and-suffixes"))]),
    ]]
    out[2]["src"] += AP("english-language", "rhetorical-situation", "style", "reasoning-and-organization")
    return out


def units(sect):
    return globals()[sect.replace("-", "_")]()
