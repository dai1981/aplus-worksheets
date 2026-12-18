# -*- coding: utf-8 -*-
"""Units of the QCE (Queensland) and WACE (Western Australia) practice. Each unit reuses the sources of a VCE or HSC unit
(au_vce_exam_units, au_hsc_exam_units), renamed and placed in the unit of the state's syllabus."""
import au_hsc_exam_units as HU
import au_vce_exam_units as VU

_CACHE = {}


def base(where, course, slug):
    k = (where, course)
    if k not in _CACHE:
        _CACHE[k] = {u["slug"]: u for u in (HU if where == "h" else VU).units(course)}
    return _CACHE[k][slug]


def X(where, course, slug, new, dom, title, std, kb=None, ks=None, add=None, own=None):
    """a unit with the sources of another; add = more sources"""
    u = dict(base(where, course, slug))
    u.update(slug=new, dom=dom, title=title, short=title, std=std)
    if kb:
        u["kb"] = kb
    if ks:
        u["ks"] = ks
    if add:
        u["src"] = u["src"] + add
    if own is not None:
        u["own"] = own
    return u


QCAA = "https://www.qcaa.qld.edu.au/senior/senior-subjects/%s"
SCSA = "https://senior-secondary.scsa.wa.edu.au/syllabus-and-support-materials/%s"
SECT = {
    "qce": {
        "general-mathematics": ("General Mathematics", QCAA % "mathematics/general-mathematics", "practice in the style of the QCE General Mathematics external assessment, QCAA General Mathematics syllabus"),
        "mathematical-methods": ("Mathematical Methods", QCAA % "mathematics/mathematical-methods", "practice in the style of the QCE Mathematical Methods external assessment, QCAA Mathematical Methods syllabus"),
        "specialist-mathematics": ("Specialist Mathematics", QCAA % "mathematics/specialist-mathematics", "practice in the style of the QCE Specialist Mathematics external assessment, QCAA Specialist Mathematics syllabus"),
        "biology": ("Biology", QCAA % "sciences/biology", "practice in the style of the QCE Biology external assessment, QCAA Biology syllabus"),
        "chemistry": ("Chemistry", QCAA % "sciences/chemistry", "practice in the style of the QCE Chemistry external assessment, QCAA Chemistry syllabus"),
        "physics": ("Physics", QCAA % "sciences/physics", "practice in the style of the QCE Physics external assessment, QCAA Physics syllabus"),
        "earth-and-environmental-science": ("Earth and Environmental Science", QCAA % "sciences/earth-environmental-science",
                                            "practice in the style of the QCE Earth and Environmental Science external assessment, QCAA syllabus"),
    },
    "wace": {
        "mathematics-applications": ("Mathematics Applications", SCSA % "mathematics/mathematics-applications", "practice in the style of the WACE Mathematics Applications ATAR exam, SCSA syllabus"),
        "mathematics-methods": ("Mathematics Methods", SCSA % "mathematics/mathematics-methods", "practice in the style of the WACE Mathematics Methods ATAR exam, SCSA syllabus"),
        "mathematics-specialist": ("Mathematics Specialist", SCSA % "mathematics/mathematics-specialist", "practice in the style of the WACE Mathematics Specialist ATAR exam, SCSA syllabus"),
        "biology": ("Biology", SCSA % "science/biology", "practice in the style of the WACE Biology ATAR exam, SCSA syllabus"),
        "chemistry": ("Chemistry", SCSA % "science/chemistry", "practice in the style of the WACE Chemistry ATAR exam, SCSA syllabus"),
        "physics": ("Physics", SCSA % "science/physics", "practice in the style of the WACE Physics ATAR exam, SCSA syllabus"),
        "earth-and-environmental-science": ("Earth and Environmental Science", SCSA % "science/earth-and-environmental-science",
                                            "practice in the style of the WACE Earth and Environmental Science ATAR exam, SCSA syllabus"),
    },
}


# ================================================================ QCE (Queensland)
def qce_general_mathematics():
    U1, U2, U3, U4 = ("Unit 1: Money, measurement, algebra and linear equations", "Unit 2: Applications of linear equations and trigonometry, matrices and univariate data analysis",
                      "Unit 3: Bivariate data and time series analysis, sequences and Earth geometry", "Unit 4: Investing and networking")
    return [
        X("v", "general-mathematics", "financial-modelling", "consumer-arithmetic", U1, "Consumer Arithmetic", "Unit 1 Topic 1: Consumer arithmetic.",
          kb="Percentage change = change ÷ original × 100%", ks="Earnings, tax, GST, simple and compound interest, discounts, percentage change and best buys.",
          add=HU.A78(8, "percentages-profit-and-loss") + HU.A910(9, "ratio-rates-and-best-buys")),
        X("h", "mathematics-standard-2", "area-volume-and-measurement", "shape-and-measurement", U1, "Shape and Measurement", "Unit 1 Topic 2: Shape and measurement."),
        X("h", "mathematics-standard-2", "linear-relationships", "linear-equations-and-their-graphs", U1, "Linear Equations and Their Graphs", "Unit 1 Topics 3 and 4: Algebra; linear equations and their graphs.",
          add=HU.A78(7, "formulas-and-substitution", "solving-linear-equations")),
        X("h", "mathematics-standard-2", "trigonometry", "applications-of-trigonometry", U2, "Applications of Trigonometry", "Unit 2 Topic 2: Applications of trigonometry."),
        X("v", "general-mathematics", "matrices", "matrices", U2, "Matrices", "Unit 2 Topic 3: Matrices."),
        X("v", "general-mathematics", "investigating-data-distributions", "univariate-data-analysis", U2, "Univariate Data Analysis", "Unit 2 Topic 4: Univariate data analysis."),
        X("v", "general-mathematics", "associations-between-two-variables", "bivariate-data-analysis", U3, "Bivariate Data Analysis", "Unit 3 Topic 1: Bivariate data analysis."),
        X("v", "general-mathematics", "time-series", "time-series-analysis", U3, "Time Series Analysis", "Unit 3 Topic 2: Time series analysis."),
        X("v", "general-mathematics", "recursion-and-financial-modelling", "growth-and-decay-in-sequences", U3, "Growth and Decay in Sequences", "Unit 3 Topic 3: Growth and decay in sequences."),
        X("h", "mathematics-standard-2", "time-and-time-zones", "earth-geometry-and-time-zones", U3, "Earth Geometry and Time Zones", "Unit 3 Topic 4: Earth geometry and time zones.",
          kb="15° of longitude is 1 hour", ks="Use latitude and longitude, great circle and small circle distances, and time differences between places on the Earth.", own="earthgeo:700"),
        X("v", "general-mathematics", "financial-modelling", "loans-investments-and-annuities", U4, "Loans, Investments and Annuities", "Unit 4 Topic 1: Loans, investments and annuities."),
        X("v", "general-mathematics", "networks-and-decision-mathematics", "graphs-and-networks", U4, "Graphs, Networks and Critical Path Analysis", "Unit 4 Topics 2 and 3: Graphs and networks; networks and decision mathematics."),
    ]


def qce_mathematical_methods():
    U1, U2, U3, U4 = ("Unit 1: Surds, algebra, functions and probability", "Unit 2: Calculus and further functions",
                      "Unit 3: Further calculus and introduction to statistics", "Unit 4: Further calculus, trigonometry and statistics")
    return [
        X("v", "mathematical-methods", "polynomials-and-equations", "surds-and-quadratic-functions", U1, "Surds, Algebra and Quadratic Functions", "Unit 1 Topics 1 and 2: Surds and quadratic functions; binomial expansion and cubic functions.",
          kb="Δ = b² − 4ac tells you how many roots", ks="Simplify surds, solve and graph quadratics and cubics, use the discriminant and expand (a + b)ⁿ.",
          add=HU.UM(12, "indices-and-surds", "binomial-expansion") + HU.AM(11, "binomial-expansion")),
        X("v", "mathematical-methods", "functions-and-graphs", "functions-and-relations", U1, "Functions and Relations", "Unit 1 Topic 3: Functions and relations."),
        X("h", "mathematics-advanced", "probability-and-discrete-distributions", "probability", U1, "Probability", "Unit 1 Topic 5: Probability.",
          kb="P(A | B) = P(A ∩ B) ÷ P(B)", ks="Use sample spaces, Venn diagrams, conditional probability and independence."),
        X("v", "mathematical-methods", "exponential-and-logarithmic-functions", "exponential-and-logarithmic-functions", U2, "Exponential and Logarithmic Functions", "Unit 2 Topics 1 and 2: Exponential functions; logarithms and logarithmic functions."),
        X("h", "mathematics-advanced", "introduction-to-differentiation", "introduction-to-differential-calculus", U2, "Introduction to Differential Calculus", "Unit 2 Topic 3: Introduction to differential calculus."),
        X("v", "mathematical-methods", "differentiation", "further-differentiation", U3, "Further Differentiation", "Unit 3 Topic 1: Further differentiation."),
        X("v", "mathematical-methods", "applications-of-differentiation", "applications-of-differentiation", U3, "Applications of Differentiation", "Unit 2 Topic 4 and Unit 3: Applications of differentiation."),
        X("v", "mathematical-methods", "integration", "integrals", U3, "Integrals", "Unit 3 Topic 2: Integrals."),
        X("v", "mathematical-methods", "discrete-random-variables-and-the-binomial-distribution", "discrete-random-variables", U3, "Discrete Random Variables and the Binomial Distribution", "Unit 3 Topics 3 and 4: Discrete random variables; the binomial distribution."),
        X("v", "mathematical-methods", "circular-functions", "trigonometric-functions", U4, "Trigonometric Functions", "Unit 4 Topic 1 and Unit 2: Trigonometric functions, the sine and cosine rules."),
        X("v", "mathematical-methods", "continuous-random-variables-and-the-normal-distribution", "continuous-random-variables-and-the-normal-distribution", U4,
          "Continuous Random Variables and the Normal Distribution", "Unit 4 Topic 2: Continuous random variables and the normal distribution."),
        X("v", "mathematical-methods", "sample-proportions-and-confidence-intervals", "sampling-and-proportions", U4, "Sampling and Proportions", "Unit 4 Topic 3: Sampling and proportions."),
    ]


def qce_specialist_mathematics():
    U1, U2, U3, U4 = ("Unit 1: Combinatorics, proof, vectors and matrices", "Unit 2: Complex numbers, further proof, trigonometry, functions and transformations",
                      "Unit 3: Further complex numbers, proof, vectors and matrices", "Unit 4: Further calculus and statistical inference")
    return [
        X("h", "mathematics-extension-1", "combinatorics-and-the-binomial-theorem", "combinatorics", U1, "Combinatorics", "Unit 1 Topic 1: Combinatorics."),
        X("v", "specialist-mathematics", "logic-and-proof", "introduction-to-proof", U1, "Introduction to Proof and Mathematical Induction", "Unit 1 Topic 2 and Unit 3 Topic 2: Introduction to proof; mathematical induction."),
        X("h", "mathematics-extension-1", "vectors-and-projectile-motion", "vectors-in-the-plane", U1, "Vectors in the Plane", "Unit 1 Topic 3: Vectors in the plane."),
        X("v", "general-mathematics", "matrices", "matrices-and-transformations", U2, "Matrices and Transformations", "Unit 2 Topic 4 and Unit 3 Topic 4: Matrices and transformations.",
          kb="det(AB) = det A × det B", ks="Use matrix arithmetic, determinants and inverses, solve systems of equations and describe transformations of the plane."),
        X("v", "specialist-mathematics", "complex-numbers", "complex-numbers", U2, "Complex Numbers", "Unit 2 Topic 1: Complex numbers."),
        X("v", "specialist-mathematics", "functions-and-graphs", "trigonometry-and-functions", U2, "Trigonometry and Functions", "Unit 2 Topic 3: Trigonometry and functions."),
        X("v", "specialist-mathematics", "complex-numbers-in-polar-form", "further-complex-numbers", U3, "Further Complex Numbers", "Unit 3 Topic 1: Further complex numbers."),
        X("v", "specialist-mathematics", "vectors-lines-and-planes", "vectors-in-three-dimensions", U3, "Vectors in Three Dimensions", "Unit 3 Topic 3: Vectors in two and three dimensions."),
        X("v", "specialist-mathematics", "integration-techniques", "integration-and-applications-of-integration", U4, "Integration and Applications of Integration", "Unit 4 Topic 1: Integration and applications of integration."),
        X("v", "specialist-mathematics", "differential-equations", "rates-of-change-and-differential-equations", U4, "Rates of Change and Differential Equations", "Unit 4 Topic 2: Rates of change and differential equations."),
        X("v", "specialist-mathematics", "statistical-inference", "statistical-inference", U4, "Statistical Inference", "Unit 4 Topic 3: Statistical inference."),
    ]


def qce_biology():
    U1, U2, U3, U4 = ("Unit 1: Cells and multicellular organisms", "Unit 2: Maintaining the internal environment",
                      "Unit 3: Biodiversity and the interconnectedness of life", "Unit 4: Heredity and continuity of life")
    return [
        X("v", "biology", "cells-and-membranes", "cells-as-the-basis-of-life", U1, "Cells as the Basis of Life", "Unit 1 Topic 1: Cells as the basis of life."),
        X("h", "biology", "organisation-of-living-things", "multicellular-organisms", U1, "Multicellular Organisms", "Unit 1 Topic 2: Multicellular organisms."),
        X("v", "biology", "cell-cycle-and-homeostasis", "homeostasis", U2, "Homeostasis", "Unit 2 Topic 1: Homeostasis."),
        X("v", "biology", "immunity-and-disease", "infectious-disease", U2, "Infectious Disease", "Unit 2 Topic 2: Infectious disease."),
        X("h", "biology", "biological-diversity", "describing-biodiversity", U3, "Describing Biodiversity", "Unit 3 Topic 1: Describing biodiversity."),
        X("h", "biology", "ecosystem-dynamics", "ecosystem-dynamics", U3, "Ecosystem Dynamics", "Unit 3 Topic 2: Ecosystem dynamics."),
        X("v", "biology", "nucleic-acids-and-proteins", "dna-genes-and-the-continuity-of-life", U4, "DNA, Genes and the Continuity of Life", "Unit 4 Topic 1: DNA, genes and the continuity of life."),
        X("v", "biology", "genetics-and-inheritance", "inheritance", U4, "Inheritance", "Unit 4 Topic 1: Inheritance and genetic crosses."),
        X("v", "biology", "evolution-and-human-change", "continuity-of-life-on-earth", U4, "Continuity of Life on Earth", "Unit 4 Topic 2: Continuity of life on Earth."),
    ]


def qce_chemistry():
    U1, U2, U3, U4 = ("Unit 1: Chemical fundamentals — structure, properties and reactions", "Unit 2: Molecular interactions and reactions",
                      "Unit 3: Equilibrium, acids and redox reactions", "Unit 4: Structure, synthesis and design")
    return [
        X("v", "chemistry", "atomic-structure-and-the-periodic-table", "properties-and-structure-of-atoms", U1, "Properties and Structure of Atoms", "Unit 1 Topic 1: Properties and structure of atoms."),
        X("v", "chemistry", "bonding-and-materials", "properties-and-structure-of-materials", U1, "Properties and Structure of Materials", "Unit 1 Topic 2: Properties and structure of materials."),
        X("h", "chemistry", "introduction-to-quantitative-chemistry", "chemical-reactions-and-the-mole", U1, "Chemical Reactions and the Mole", "Unit 1 Topic 3: Chemical reactions — reactants, products and energy change."),
        X("v", "chemistry", "water-and-solutions", "aqueous-solutions-and-acidity", U2, "Aqueous Solutions and Acidity", "Unit 2 Topic 2: Aqueous solutions and acidity."),
        X("v", "chemistry", "fuels-and-thermochemistry", "intermolecular-forces-and-gases", U2, "Intermolecular Forces, Gases and Energy", "Unit 2 Topic 1: Intermolecular forces and gases.",
          kb="pV = nRT", ks="Intermolecular forces, the properties of gases, the gas laws, and energy changes in reactions."),
        X("v", "chemistry", "rates-and-equilibrium", "rates-of-chemical-reactions-and-equilibrium", U3, "Rates of Reactions and Chemical Equilibrium", "Unit 2 Topic 3 and Unit 3 Topic 1: Rates of chemical reactions; chemical equilibrium systems."),
        X("h", "chemistry", "acid-base-reactions", "acids-and-bases", U3, "Acids, Bases and Titration", "Unit 3 Topic 1: Chemical equilibrium systems (acids and bases)."),
        X("v", "chemistry", "galvanic-cells-fuel-cells-and-electrolysis", "oxidation-and-reduction", U3, "Oxidation and Reduction", "Unit 3 Topic 2: Oxidation and reduction."),
        X("v", "chemistry", "organic-compounds-and-reactions", "properties-and-structure-of-organic-materials", U4, "Properties and Structure of Organic Materials", "Unit 4 Topic 1: Properties and structure of organic materials."),
        X("v", "chemistry", "analysis-of-organic-compounds", "chemical-synthesis-and-design", U4, "Chemical Synthesis and Design", "Unit 4 Topic 2: Chemical synthesis and design."),
    ]


def qce_physics():
    U1, U2, U3, U4 = ("Unit 1: Thermal, nuclear and electrical physics", "Unit 2: Linear motion and waves", "Unit 3: Gravity and electromagnetism", "Unit 4: Revolutions in modern physics")
    return [
        X("v", "physics", "thermodynamics-and-climate", "heating-processes", U1, "Heating Processes", "Unit 1 Topic 1: Heating processes."),
        X("v", "physics", "nuclear-radiation", "ionising-radiation-and-nuclear-reactions", U1, "Ionising Radiation and Nuclear Reactions", "Unit 1 Topic 2: Ionising radiation and nuclear reactions."),
        X("v", "physics", "electrical-circuits", "electrical-circuits", U1, "Electrical Circuits", "Unit 1 Topic 3: Electrical circuits."),
        X("v", "physics", "motion-and-forces", "linear-motion-and-force", U2, "Linear Motion and Force", "Unit 2 Topic 1: Linear motion and force."),
        X("h", "physics", "waves-and-thermodynamics", "waves", U2, "Waves", "Unit 2 Topic 2: Waves.", kb="v = fλ", ks="Wave properties, sound, resonance, reflection, refraction, interference and the electromagnetic spectrum."),
        X("v", "physics", "gravitational-fields-and-motion", "gravity-and-motion", U3, "Gravity and Motion", "Unit 3 Topic 1: Gravity and motion."),
        X("v", "physics", "electric-and-magnetic-fields", "electromagnetism", U3, "Electromagnetism", "Unit 3 Topic 2: Electromagnetism.", add=VU.physics()[6]["src"]),
        X("v", "physics", "special-relativity", "special-relativity", U4, "Special Relativity", "Unit 4 Topic 1: Special relativity."),
        X("v", "physics", "light-and-matter", "quantum-theory", U4, "Quantum Theory", "Unit 4 Topic 2: Quantum theory."),
        X("h", "physics", "from-the-universe-to-the-atom", "the-standard-model", U4, "The Standard Model", "Unit 4 Topic 3: The Standard Model."),
    ]


def _ees(u_names):
    hs = HU.units("earth-and-environmental-science")
    out = []
    for u, (dom, std) in zip(hs, u_names):
        v = dict(u)
        v.update(dom=dom, std=std, title=v["title"].split(": ", 1)[-1], short=v["short"].split(": ", 1)[-1])
        out.append(v)
    return out


def qce_earth_and_environmental_science():
    U1, U2, U3, U4 = ("Unit 1: Introduction to Earth systems", "Unit 2: Earth processes — energy transfers and transformations",
                      "Unit 3: Living on Earth — extracting, using and managing Earth resources", "Unit 4: The changing Earth — the cause and impact of Earth hazards")
    return _ees([(U1, "Unit 1 Topic 1: Earth’s resources and systems."), (U1, "Unit 1 Topic 2: Plate tectonics and the dynamic Earth."),
                 (U2, "Unit 2: Energy transfers and transformations."), (U3, "Unit 3: Human impacts on Earth systems."),
                 (U2, "Unit 2: Earth processes and the rock cycle."), (U4, "Unit 4 Topic 1: Earth hazards."),
                 (U4, "Unit 4 Topic 2: Climate change and its impacts."), (U3, "Unit 3: Managing Earth resources.")])


# ================================================================ WACE (Western Australia)
def wace_mathematics_applications():
    U1, U2, U3, U4 = "Unit 1", "Unit 2", "Unit 3", "Unit 4"
    q = {u["slug"]: u for u in qce_general_mathematics()}

    def W(slug, new, dom, title, std):
        u = dict(q[slug])
        u.update(slug=new, dom=dom, title=title, short=title, std=std)
        return u
    return [
        W("consumer-arithmetic", "consumer-arithmetic", U1, "Consumer Arithmetic", "Unit 1 Topic 1.1: Consumer arithmetic."),
        W("linear-equations-and-their-graphs", "algebra-and-linear-equations", U1, "Algebra and Linear Equations", "Unit 1 Topic 1.2: Algebra and matrices; Unit 2 Topic 2.2: Linear equations and their graphs."),
        W("matrices", "matrices", U1, "Matrices", "Unit 1 Topic 1.2: Algebra and matrices."),
        W("shape-and-measurement", "shape-and-measurement", U1, "Shape and Measurement", "Unit 1 Topic 1.3: Shape and measurement."),
        W("univariate-data-analysis", "univariate-data-analysis", U2, "Univariate Data Analysis", "Unit 2 Topic 2.1: Univariate data analysis and the statistical investigation process."),
        W("applications-of-trigonometry", "applications-of-trigonometry", U2, "Applications of Trigonometry", "Unit 2 Topic 2.3: Applications of trigonometry."),
        W("bivariate-data-analysis", "bivariate-data-analysis", U3, "Bivariate Data Analysis", "Unit 3 Topic 3.1: Bivariate data analysis."),
        W("growth-and-decay-in-sequences", "growth-and-decay-in-sequences", U3, "Growth and Decay in Sequences", "Unit 3 Topic 3.2: Growth and decay in sequences."),
        W("graphs-and-networks", "graphs-and-networks", U3, "Graphs, Networks and Critical Path Analysis", "Unit 3 Topic 3.3: Graphs and networks; Unit 4 Topic 4.3: Networks and decision mathematics."),
        W("time-series-analysis", "time-series-analysis", U4, "Time Series Analysis", "Unit 4 Topic 4.1: Time series analysis."),
        W("loans-investments-and-annuities", "loans-investments-and-annuities", U4, "Loans, Investments and Annuities", "Unit 4 Topic 4.2: Loans, investments and annuities."),
    ]


def wace_mathematics_methods():
    U1, U2, U3, U4 = "Unit 1", "Unit 2", "Unit 3", "Unit 4"
    q = {u["slug"]: u for u in qce_mathematical_methods()}

    def W(slug, new, dom, title, std, **kw):
        u = dict(q[slug])
        u.update(slug=new, dom=dom, title=title, short=title, std=std, **kw)
        return u
    return [
        W("functions-and-relations", "functions-and-graphs", U1, "Functions and Graphs", "Unit 1 Topic 1.1: Functions and graphs."),
        W("trigonometric-functions", "trigonometric-functions", U1, "Trigonometric Functions", "Unit 1 Topic 1.2: Trigonometric functions."),
        W("probability", "counting-and-probability", U1, "Counting and Probability", "Unit 1 Topic 1.3: Counting and probability.",
          src=q["probability"]["src"] + HU.IM(11, "permutations-and-combinations")),
        W("exponential-and-logarithmic-functions", "exponential-functions", U2, "Exponential and Logarithmic Functions", "Unit 2 Topic 2.1 and Unit 4 Topic 4.1: Exponential functions; the logarithmic function."),
        X("h", "mathematics-advanced", "sequences-series-and-financial-mathematics", "arithmetic-and-geometric-sequences-and-series", U2, "Arithmetic and Geometric Sequences and Series",
          "Unit 2 Topic 2.2: Arithmetic and geometric sequences and series.", kb="Tₙ = a + (n − 1)d and Tₙ = arⁿ⁻¹", own="vfinance:250"),
        W("introduction-to-differential-calculus", "introduction-to-differential-calculus", U2, "Introduction to Differential Calculus", "Unit 2 Topic 2.3: Introduction to differential calculus."),
        W("further-differentiation", "further-differentiation-and-applications", U3, "Further Differentiation and Applications", "Unit 3 Topic 3.1: Further differentiation and applications.",
          src=q["further-differentiation"]["src"] + q["applications-of-differentiation"]["src"][:2]),
        W("integrals", "integrals", U3, "Integrals", "Unit 3 Topic 3.2: Integrals."),
        W("discrete-random-variables", "discrete-random-variables", U3, "Discrete Random Variables", "Unit 3 Topic 3.3: Discrete random variables."),
        W("continuous-random-variables-and-the-normal-distribution", "continuous-probability-distributions", U4, "Continuous Probability Distributions", "Unit 4 Topic 4.2: Continuous probability distributions."),
        W("sampling-and-proportions", "interval-estimates-for-proportions", U4, "Interval Estimates for Proportions", "Unit 4 Topic 4.3: Interval estimates for proportions."),
    ]


def wace_mathematics_specialist():
    U1, U2, U3, U4 = "Unit 1", "Unit 2", "Unit 3", "Unit 4"
    q = {u["slug"]: u for u in qce_specialist_mathematics()}

    def W(slug, new, dom, title, std):
        u = dict(q[slug])
        u.update(slug=new, dom=dom, title=title, short=title, std=std)
        return u
    return [
        W("combinatorics", "combinatorics", U1, "Combinatorics", "Unit 1 Topic 1.1: Combinatorics."),
        W("vectors-in-the-plane", "vectors-in-the-plane", U1, "Vectors in the Plane", "Unit 1 Topic 1.2: Vectors in the plane."),
        X("h", "mathematics-extension-2", "the-nature-of-proof", "geometry-and-proof", U1, "Geometry and Proof", "Unit 1 Topic 1.3 and Unit 2 Topic 2.4: Geometry; mathematical induction.",
          kb="One counter-example disproves a statement", add=HU.UM(11, "circle-theorems", "vector-proof")),
        W("trigonometry-and-functions", "trigonometry", U2, "Trigonometry", "Unit 2 Topic 2.1: Trigonometry."),
        W("matrices-and-transformations", "matrices", U2, "Matrices", "Unit 2 Topic 2.2: Matrices."),
        W("complex-numbers", "real-and-complex-numbers", U2, "Real and Complex Numbers", "Unit 2 Topic 2.3: Real and complex numbers."),
        W("further-complex-numbers", "complex-numbers", U3, "Complex Numbers in Polar Form", "Unit 3 Topic 3.1: Complex numbers."),
        X("v", "mathematical-methods", "transformations-and-inverse-functions", "functions-and-sketching-graphs", U3, "Functions and Sketching Graphs", "Unit 3 Topic 3.2: Functions and sketching graphs.",
          add=HU.USP("rational-functions-and-asymptotes")),
        W("vectors-in-three-dimensions", "vectors-in-three-dimensions", U3, "Vectors in Three Dimensions", "Unit 3 Topic 3.3: Vectors in three dimensions."),
        W("integration-and-applications-of-integration", "integration-and-applications-of-integration", U4, "Integration and Applications of Integration", "Unit 4 Topic 4.1: Integration and applications of integration."),
        X("v", "specialist-mathematics", "kinematics-and-dynamics", "rates-of-change-and-differential-equations", U4, "Rates of Change, Differential Equations and Kinematics",
          "Unit 4 Topic 4.2: Rates of change and differential equations.", add=VU.specialist_mathematics()[6]["src"]),
        W("statistical-inference", "statistical-inference", U4, "Statistical Inference", "Unit 4 Topic 4.3: Statistical inference."),
    ]


def wace_biology():
    U1, U2, U3, U4 = ("Unit 1: Ecosystems and biodiversity", "Unit 2: From single cells to multicellular organisms", "Unit 3: Continuity of species", "Unit 4: Surviving in a changing environment")
    return [
        X("h", "biology", "ecosystem-dynamics", "ecosystems", U1, "Ecosystems", "Unit 1: Ecosystems and the flow of energy and matter."),
        X("h", "biology", "biological-diversity", "biodiversity-and-classification", U1, "Biodiversity and Classification", "Unit 1: Biodiversity and classification."),
        X("v", "biology", "cells-and-membranes", "cells-and-membranes", U2, "Cells and Membranes", "Unit 2: Cells as the basis of life."),
        X("v", "biology", "photosynthesis-and-cellular-respiration", "photosynthesis-and-cellular-respiration", U2, "Photosynthesis and Cellular Respiration", "Unit 2: Biochemical processes in cells."),
        X("h", "biology", "organisation-of-living-things", "multicellular-organisms", U2, "Multicellular Organisms", "Unit 2: Multicellular organisms."),
        X("v", "biology", "nucleic-acids-and-proteins", "dna-and-protein-synthesis", U3, "DNA and Protein Synthesis", "Unit 3: DNA, genes and gene expression."),
        X("v", "biology", "genetics-and-inheritance", "inheritance", U3, "Inheritance", "Unit 3: Inheritance."),
        X("v", "biology", "dna-manipulation-and-biotechnology", "biotechnology", U3, "Biotechnology", "Unit 3: Biotechnology."),
        X("v", "biology", "cell-cycle-and-homeostasis", "homeostasis", U4, "Homeostasis", "Unit 4: Homeostasis."),
        X("v", "biology", "immunity-and-disease", "infectious-disease", U4, "Infectious Disease", "Unit 4: Infectious disease and the immune response."),
        X("v", "biology", "evolution-and-human-change", "evolution", U4, "Evolution", "Unit 4: Evolution and natural selection."),
    ]


def wace_chemistry():
    U1, U2, U3, U4 = ("Unit 1: Chemical fundamentals — structure, properties and reactions", "Unit 2: Molecular interactions and reactions",
                      "Unit 3: Equilibrium, acids and bases, and redox reactions", "Unit 4: Organic chemistry and chemical synthesis")
    q = {u["slug"]: u for u in qce_chemistry()}

    def W(slug, new, dom, title, std):
        u = dict(q[slug])
        u.update(slug=new, dom=dom, title=title, short=title, std=std)
        return u
    return [
        W("properties-and-structure-of-atoms", "atomic-structure", U1, "Atomic Structure", "Unit 1: Properties and structure of atoms."),
        W("properties-and-structure-of-materials", "bonding-and-materials", U1, "Bonding and Materials", "Unit 1: Properties and structure of materials."),
        W("chemical-reactions-and-the-mole", "chemical-reactions-and-the-mole", U1, "Chemical Reactions and the Mole", "Unit 1: Chemical reactions."),
        W("intermolecular-forces-and-gases", "intermolecular-forces-and-gases", U2, "Intermolecular Forces and Gases", "Unit 2: Intermolecular forces and gases."),
        W("aqueous-solutions-and-acidity", "aqueous-solutions", U2, "Aqueous Solutions", "Unit 2: Aqueous solutions and acidity."),
        W("rates-of-chemical-reactions-and-equilibrium", "chemical-equilibrium", U3, "Rates and Chemical Equilibrium", "Unit 2: Rates of chemical reactions; Unit 3: Chemical equilibrium."),
        W("acids-and-bases", "acids-and-bases", U3, "Acids and Bases", "Unit 3: Acids and bases."),
        W("oxidation-and-reduction", "oxidation-and-reduction", U3, "Oxidation and Reduction", "Unit 3: Oxidation and reduction."),
        W("properties-and-structure-of-organic-materials", "organic-chemistry", U4, "Organic Chemistry", "Unit 4: Properties and structure of organic materials."),
        W("chemical-synthesis-and-design", "chemical-synthesis", U4, "Chemical Synthesis and Analysis", "Unit 4: Chemical synthesis."),
    ]


def wace_physics():
    U1, U2, U3, U4 = ("Unit 1: Thermal, nuclear and electrical physics", "Unit 2: Linear motion and waves", "Unit 3: Gravity and electromagnetism",
                      "Unit 4: Revolutions in modern physics")
    q = {u["slug"]: u for u in qce_physics()}

    def W(slug, new, dom, title, std):
        u = dict(q[slug])
        u.update(slug=new, dom=dom, title=title, short=title, std=std)
        return u
    return [
        W("heating-processes", "heating-processes", U1, "Heating Processes", "Unit 1: Heating processes."),
        W("ionising-radiation-and-nuclear-reactions", "ionising-radiation-and-nuclear-reactions", U1, "Ionising Radiation and Nuclear Reactions", "Unit 1: Ionising radiation and nuclear reactions."),
        W("electrical-circuits", "electrical-circuits", U1, "Electrical Circuits", "Unit 1: Electrical circuits."),
        W("linear-motion-and-force", "linear-motion-and-force", U2, "Linear Motion and Force", "Unit 2: Linear motion and force."),
        W("waves", "waves", U2, "Waves", "Unit 2: Waves."),
        W("gravity-and-motion", "gravity-and-motion", U3, "Gravity and Motion", "Unit 3: Gravity and motion."),
        W("electromagnetism", "electromagnetism", U3, "Electromagnetism", "Unit 3: Electromagnetism."),
        W("special-relativity", "special-relativity", U4, "Special Relativity", "Unit 4: Special relativity."),
        W("quantum-theory", "wave-particle-duality-and-the-quantum-theory", U4, "Wave–Particle Duality and Quantum Theory", "Unit 4: Wave–particle duality and the quantum theory."),
        W("the-standard-model", "the-standard-model", U4, "The Standard Model", "Unit 4: The Standard Model."),
    ]


def wace_earth_and_environmental_science():
    U1, U2, U3, U4 = ("Unit 1: Introduction to Earth systems", "Unit 2: Earth processes — energy transfers and transformations",
                      "Unit 3: Living on Earth — extracting, using and managing Earth resources", "Unit 4: The changing Earth — the cause and impact of Earth hazards")
    return _ees([(U1, "Unit 1: Earth materials and resources."), (U1, "Unit 1: Plate tectonics."), (U2, "Unit 2: Energy for Earth processes."),
                 (U3, "Unit 3: Human impacts on Earth systems."), (U2, "Unit 2: Earth processes and the rock cycle."), (U4, "Unit 4: Earth hazards."),
                 (U4, "Unit 4: Climate change."), (U3, "Unit 3: Resource management.")])


def units(state, sect):
    return globals()[state + "_" + sect.replace("-", "_")]()
