# -*- coding: utf-8 -*-
"""Units of the VCE practice (au/vce): groups of this site's senior units as sources, one unit per area of study in the
VCAA study designs (Units 1–4). Source helpers come from au_hsc_exam_units."""
from au_hsc_exam_units import (NET_TEXT, U, UM, UC, AS, AM, SJ, IM, IS, GEN, A910, A78, ASC, USP, USA2, BC, ZA)

VCAA = "https://www.vcaa.vic.edu.au/curriculum/vce/vce-study-designs/%s/Pages/Index.aspx"
SECT = {
    "general-mathematics": ("General Mathematics", VCAA % "generalmathematics",
                            "practice in the style of the VCE General Mathematics exams, VCAA General Mathematics study design"),
    "mathematical-methods": ("Mathematical Methods", VCAA % "mathematicalmethods",
                             "practice in the style of the VCE Mathematical Methods exams, VCAA Mathematical Methods study design"),
    "specialist-mathematics": ("Specialist Mathematics", VCAA % "specialistmathematics",
                               "practice in the style of the VCE Specialist Mathematics exams, VCAA Specialist Mathematics study design"),
    "biology": ("Biology", VCAA % "biology", "practice in the style of the VCE Biology exam, VCAA Biology study design"),
    "chemistry": ("Chemistry", VCAA % "chemistry", "practice in the style of the VCE Chemistry exam, VCAA Chemistry study design"),
    "physics": ("Physics", VCAA % "physics", "practice in the style of the VCE Physics exam, VCAA Physics study design"),
}
ORDER = list(SECT)


def USA1(*s):
    return sum([GEN("gen_us_math_a1_%s.py" % x.replace("-", "_"), "us/math/algebra-1/%s" % x) for x in s], [])


def SG(lv, *s):
    return sum([GEN("gen_sg_maths_s%d_%s.py" % (lv, x.replace("-", "_")), "sg/maths/secondary-%d/%s" % (lv, x)) for x in s], [])


TS_TEXT = dict(
    body="<h2>How to think</h2><p>A time series is a set of values recorded at equal time intervals. Plot it first, then look for its features.</p>"
         "<ul><li><b>Trend</b>: a general increase or decrease over a long time.</li>"
         "<li><b>Seasonality</b>: a pattern that repeats at the same time each year (or week, or day).</li>"
         "<li><b>Cycles</b>: rises and falls over periods longer than a year.</li>"
         "<li><b>Irregular variation</b>: random ups and downs. An <b>outlier</b> is a single value far from the rest.</li></ul>"
         "<p><b>Smoothing</b>: a 3-point or 5-point moving mean replaces each value by the mean of the values around it, so the trend is easier to see.</p>"
         "<p><b>Seasonal indices</b> show how a season compares with the average season. They add to the number of seasons (4 for quarters, 12 for months). "
         "Deseasonalised value = actual value ÷ seasonal index. To forecast, predict the deseasonalised value with the trend line, then multiply by the seasonal index.</p>"
         "<h2>Example</h2><p>The seasonal index for summer is 1.25. Actual summer sales were 500, so the deseasonalised value is 500 ÷ 1.25 = 400. "
         "Summer sales are 25% above the seasonal average.</p>"
         "<h2>Common mistakes</h2><ul><li>Multiplying by the seasonal index to deseasonalise instead of dividing.</li>"
         "<li>Forgetting that the seasonal indices must add to the number of seasons.</li>"
         "<li>Averaging the wrong values for a moving mean: the values must be centred on the term asked for.</li></ul>",
    faq=[{"q": "What does a seasonal index of 0.8 mean?", "a": "Values in that season are 80% of the seasonal average, so 20% below it."},
         {"q": "How do I deseasonalise data?", "a": "Divide each actual value by the seasonal index for its season."},
         {"q": "Why smooth a time series?", "a": "A moving mean removes much of the irregular and seasonal variation, so the trend is easier to see."},
         {"q": "How do I forecast with seasonal data?", "a": "Use the trend line to predict the deseasonalised value, then multiply it by the seasonal index for that season."}])


# ---------------------------------------------------------------- General Mathematics
def general_mathematics():
    DA, RF, MA, NE = "Data analysis", "Recursion and financial modelling", "Matrices", "Networks and decision mathematics"
    return [
        U("investigating-data-distributions", DA, "Investigating Data Distributions", "Outliers lie beyond Q₁ − 1.5 × IQR or Q₃ + 1.5 × IQR",
          "Describe distributions with histograms and box plots, find the mean, median, IQR and standard deviation, and use the 68–95–99.7% rule and z-scores.",
          "Unit 3 Area of Study 1: Data analysis (investigating data distributions).",
          A910(10, "box-plots") + A910(9, "comparing-data-sets") + USA1("box-plots-and-standard-deviation") + UM(11, "cumulative-frequency-and-box-plots", "histograms") + AM(12, "normal-distribution")),
        U("associations-between-two-variables", DA, "Associations and Least Squares Regression", "Residual = actual − predicted",
          "Use two-way tables, scatterplots, Pearson’s r, the coefficient of determination, least squares lines, residuals and data transformations.",
          "Unit 3 Area of Study 1: Data analysis (investigating associations between two variables, modelling linear associations).",
          A910(10, "scatterplots-and-correlation") + USA1("correlation-and-residuals") + UM(9, "scatter-graphs-and-correlation")
          + GEN("gen_us_math_g8_two_way_tables.py", "us/math/grade-8/two-way-tables"), own="regression:600"),
        U("time-series", DA, "Time Series", "Deseasonalised = actual ÷ seasonal index",
          "Identify trends, seasonality and irregular variation, smooth with moving means, and use seasonal indices to deseasonalise and forecast.",
          "Unit 3 Area of Study 1: Data analysis (investigating and modelling time series data).",
          [], own="timeseries:1150") | TS_TEXT,
        U("recursion-and-financial-modelling", RF, "Recursion and Financial Modelling", "Compound growth: Vₙ₊₁ = RVₙ",
          "Model growth and decay with recurrence relations: simple and compound interest, depreciation, reducing-balance loans, annuities and perpetuities.",
          "Unit 3 Area of Study 2: Recursion and financial modelling.",
          A910(10, "growth-and-decay") + UM(9, "compound-interest-and-growth") + USA1("arithmetic-and-geometric-sequences"), own="recursion:500"),
        U("financial-modelling", RF, "Loans, Annuities and Investments", "Effective rate = (1 + r/(100k))ᵏ − 1",
          "Compare interest rates, use effective annual rates, and analyse loans, annuities, investments and depreciation of assets.",
          "Unit 3 Area of Study 2: Recursion and financial modelling (loans, annuities and investments).",
          A78(8, "percentages-profit-and-loss") + UM(8, "percentage-change-and-interest"), own="vfinance:900"),
        U("matrices", MA, "Matrices", "AB exists when the columns of A match the rows of B",
          "Use matrix order, arithmetic, multiplication, determinants and inverses, and model with communication, dominance and transition matrices.",
          "Unit 4 Area of Study 1: Matrices.",
          USP("matrix-operations", "determinants-and-inverse-matrices") + SG(4, "matrices") + IM(12, "matrices", "determinants"), own="matrices:500"),
        U("networks-and-decision-mathematics", NE, "Networks and Decision Mathematics", "Critical activities have zero float",
          "Use graphs and networks, Euler and Hamiltonian paths, shortest paths, minimum spanning trees and critical path analysis.",
          "Unit 4 Area of Study 2: Networks and decision mathematics.",
          [], own="vnetworks:1150") | NET_TEXT,
    ]


# ---------------------------------------------------------------- Mathematical Methods
def mathematical_methods():
    FR, AN, CA, DP = "Functions, relations and graphs", "Algebra, number and structure", "Calculus", "Data analysis, probability and statistics"
    return [
        U("functions-and-graphs", FR, "Functions, Relations and Graphs", "A function gives one y-value for each x-value",
          "Use domain and range, quadratic, cubic, power and rational functions, and read the key features of their graphs.",
          "Units 1–4: Functions, relations and graphs.",
          AM(11, "quadratics") + UM(12, "quadratics") + USA1("domain-and-range", "function-notation") + USA2("polynomial-functions-and-zeros")),
        U("transformations-and-inverse-functions", FR, "Transformations, Composite and Inverse Functions", "f⁻¹ exists only if f is one-to-one",
          "Apply dilations, reflections and translations, form composite functions, and find inverse functions and their domains.",
          "Units 3 and 4: Functions, relations and graphs (transformations, composite and inverse functions).",
          AM(11, "graphs-and-transformations") + AM(12, "functions-and-modulus") + UM(13, "functions-and-modulus") + UM(11, "composite-and-inverse-functions", "transformations-of-graphs")),
        U("polynomials-and-equations", AN, "Polynomials and Algebra", "If p(a) = 0 then (x − a) is a factor",
          "Use the remainder and factor theorems, solve polynomial, simultaneous and literal equations, and work with the discriminant.",
          "Units 1–4: Algebra, number and structure.",
          AM(11, "polynomials-and-the-factor-theorem", "equations-and-inequalities") + UM(12, "polynomials-and-the-factor-theorem", "equations-and-inequalities") + USA2("polynomial-division-and-remainder-theorem")),
        U("exponential-and-logarithmic-functions", FR, "Exponential and Logarithmic Functions", "logₐ x = y means aʸ = x",
          "Use index laws and logarithm laws, graph exponential and logarithmic functions, and solve exponential equations.",
          "Units 1–4: Functions, relations and graphs (exponential and logarithmic functions).",
          AM(11, "exponentials-and-logarithms") + UM(12, "exponentials-and-logarithms") + USA2("exponential-and-logarithmic-equations", "logarithms-and-their-properties")),
        U("circular-functions", FR, "Circular Functions", "Period of sin(nx) is 2π ÷ n",
          "Use radians, exact values, the unit circle, the graphs of sine, cosine and tangent, and solve trigonometric equations.",
          "Units 1–4: Functions, relations and graphs (circular functions).",
          AM(11, "trigonometry", "radians-arcs-and-sectors") + UM(13, "trigonometric-functions-and-formulae") + USA2("graphs-of-sine-and-cosine", "unit-circle-and-radians")
          + USP("solving-trigonometric-equations"), own="vtrigid:300"),
        U("differentiation", CA, "Differentiation", "Chain rule: dy/dx = dy/du × du/dx",
          "Find derivatives from first principles and with the chain, product and quotient rules, including eˣ, logₑ x, sin x and cos x.",
          "Units 3 and 4: Calculus (differentiation).",
          AM(11, "differentiation") + AM(12, "differentiation-techniques") + UM(12, "differentiation") + UM(13, "differentiation-techniques", "product-and-quotient-rules")),
        U("applications-of-differentiation", CA, "Applications of Differentiation", "f′(x) = 0 at a stationary point",
          "Find tangents and normals, stationary points and their nature, rates of change, maximum and minimum problems, and Newton’s method.",
          "Units 3 and 4: Calculus (applications of differentiation).",
          AM(12, "differentiation-techniques") + IM(12, "application-of-derivatives") + UM(13, "numerical-methods")),
        U("integration", CA, "Integration", "∫xⁿ dx = xⁿ⁺¹ ÷ (n + 1) + c",
          "Find antiderivatives, evaluate definite integrals, find areas under and between curves, and use the trapezium rule and average value.",
          "Units 3 and 4: Calculus (integration).",
          AM(12, "integration") + UM(12, "integration") + IM(12, "integrals", "application-of-integrals")),
        U("discrete-random-variables-and-the-binomial-distribution", DP, "Discrete Random Variables and the Binomial Distribution", "X ~ Bi(n, p): E(X) = np",
          "Use conditional probability, discrete probability distributions with mean and variance, and the binomial distribution.",
          "Units 3 and 4: Data analysis, probability and statistics (discrete random variables).",
          AM(11, "probability") + AM(12, "conditional-probability") + UM(12, "binomial-distribution-and-hypothesis-testing") + USP("expected-value") + IM(12, "probability")),
        U("continuous-random-variables-and-the-normal-distribution", DP, "Continuous Random Variables and the Normal Distribution", "z = (x − μ) ÷ σ",
          "Use probability density functions, their mean, median and variance, and the normal distribution.",
          "Units 3 and 4: Data analysis, probability and statistics (continuous random variables).",
          AM(12, "normal-distribution") + UM(13, "normal-distribution") + USA2("normal-distribution")),
        U("sample-proportions-and-confidence-intervals", DP, "Sample Proportions and Confidence Intervals", "Approximate 95% CI: p̂ ± 1.96√(p̂(1 − p̂)/n)",
          "Use the sample proportion and its distribution, the standard error and approximate confidence intervals for a population proportion.",
          "Units 3 and 4: Data analysis, probability and statistics (statistical inference).",
          USA2("statistical-studies-and-margin-of-error") + UM(12, "statistical-sampling-and-data")
          + GEN("cabc_hsm.py confidence-intervals-and-margin-of-error", "ca-bc/math/foundations-of-mathematics-11/confidence-intervals-and-margin-of-error"),
          own="proportion:700"),
    ]


# ---------------------------------------------------------------- Specialist Mathematics
def specialist_mathematics():
    DM, FR, AL, CA, VE, PS = ("Discrete mathematics", "Functions, relations and graphs", "Algebra, number and structure", "Calculus",
                             "Space and measurement", "Data analysis, probability and statistics")
    return [
        U("logic-and-proof", DM, "Logic and Proof", "One counter-example disproves a statement",
          "Use implication, converse and contrapositive, direct proof, proof by contradiction, counter-examples and proof by induction.",
          "Units 3 and 4: Discrete mathematics (logic and proof).",
          UM(12, "proof") + AM(11, "proof") + UM(11, "algebraic-proof")),
        U("complex-numbers", AL, "Complex Numbers", "i² = −1 and z z̄ = |z|²",
          "Add, multiply and divide complex numbers, use conjugates, the complex plane, and solve polynomial equations over C.",
          "Units 3 and 4: Algebra, number and structure (complex numbers).",
          SJ(2, "complex-numbers") + IM(11, "complex-numbers-and-quadratic-equations") + USA2("complex-numbers")),
        U("complex-numbers-in-polar-form", AL, "Complex Numbers in Polar Form", "De Moivre: (r cis θ)ⁿ = rⁿ cis nθ",
          "Use polar form r cis θ, multiply and divide in polar form, De Moivre’s theorem, nth roots and regions in the complex plane.",
          "Units 3 and 4: Algebra, number and structure (polar form and roots).",
          SJ(2, "complex-numbers-in-polar-form") + USP("complex-numbers-in-polar-form", "polar-coordinates")),
        U("functions-and-graphs", FR, "Rational and Reciprocal Circular Functions", "sec x = 1 ÷ cos x",
          "Graph rational functions and their asymptotes, reciprocal circular functions, inverse circular functions and compound angle identities.",
          "Units 3 and 4: Functions, relations and graphs.",
          USP("rational-functions-and-asymptotes", "six-trigonometric-functions", "inverse-trigonometric-functions", "sum-and-difference-formulas") + IM(12, "inverse-trigonometric-functions")),
        U("vectors-lines-and-planes", VE, "Vectors, Lines and Planes", "a · b = |a||b| cos θ",
          "Use vectors in three dimensions, scalar and vector products, vector equations of lines and planes, and vector proofs.",
          "Units 3 and 4: Space and measurement (vectors, lines and planes).",
          AM(12, "vectors-in-3d") + UM(13, "vectors-in-3d") + IM(12, "three-dimensional-geometry", "vector-algebra") + USP("vector-operations")),
        U("integration-techniques", CA, "Integration Techniques and Applications", "∫ f′(x)/f(x) dx = logₑ|f(x)| + c",
          "Integrate by substitution and partial fractions, use inverse circular functions, and find areas, volumes of revolution and arc lengths.",
          "Units 3 and 4: Calculus (integration techniques and applications).",
          UM(13, "integration-techniques", "partial-fractions") + AM(12, "integration-techniques") + IM(12, "integrals", "application-of-integrals")),
        U("differential-equations", CA, "Differential Equations", "Separate the variables, then integrate both sides",
          "Solve first-order differential equations, use logistic and growth models, slope fields, Euler’s method and related rates.",
          "Units 3 and 4: Calculus (differential equations).",
          UM(13, "parametric-and-differential-equations") + AM(12, "parametric-and-differential-equations") + IM(12, "differential-equations")),
        U("kinematics-and-dynamics", CA, "Kinematics and Dynamics", "a = v dv/dx = d/dx (½v²)",
          "Model motion in a straight line and in two dimensions with calculus, use Newton’s laws, resolve forces, and find momentum.",
          "Units 3 and 4: Calculus (kinematics) and dynamics.",
          AM(12, "kinematics") + UM(12, "kinematics", "forces-and-newtons-laws") + UM(13, "moments-and-friction", "projectiles-and-variable-acceleration")),
        U("statistical-inference", PS, "Sample Means and Statistical Inference", "SE of the mean = σ ÷ √n",
          "Use linear combinations of random variables, the distribution of sample means, confidence intervals for a mean and hypothesis tests.",
          "Units 3 and 4: Data analysis, probability and statistics (statistical inference).",
          UM(13, "hypothesis-testing-normal-and-correlation", "normal-distribution") + UM(12, "binomial-distribution-and-hypothesis-testing") + AM(12, "normal-distribution")),
    ]


# ---------------------------------------------------------------- Biology
def biology():
    U12, U34 = "Units 1 and 2", "Units 3 and 4"
    return [
        U("cells-and-membranes", U12, "Unit 1: Cells and Membranes", "Diffusion moves particles down a gradient",
          "Cell structure, prokaryotic and eukaryotic cells, the plasma membrane, and transport across membranes.",
          "Unit 1 Area of Study 1: How do cells function?",
          AS(11, "cells-and-membranes") + IS(11, "cell-the-unit-of-life") + UC(10, "cell-structure-and-transport") + UC(12, "exchange-and-transport")),
        U("cell-cycle-and-homeostasis", U12, "Unit 1: Cell Replication and Homeostasis", "Negative feedback keeps conditions stable",
          "The cell cycle, mitosis and apoptosis, stem cells, tissues and organ systems, and homeostasis through feedback.",
          "Unit 1 Area of Study 2: How do plant and animal systems function?",
          AS(11, "multicellular-organisms") + AS(12, "homeostasis") + IS(11, "cell-cycle-and-cell-division") + UC(10, "cell-division") + UC(11, "homeostasis-and-hormones")),
        U("genetics-and-inheritance", U12, "Unit 2: Genetics and Inheritance", "Genotype + environment → phenotype",
          "Genes, alleles and chromosomes, meiosis, Punnett squares, pedigrees, and patterns of inheritance.",
          "Unit 2 Area of Study 1: How is inheritance explained?",
          AS(12, "cell-division-and-inheritance") + IS(12, "principles-of-inheritance-and-variation") + UC(11, "genetics-and-evolution")),
        U("reproduction-and-adaptations", U12, "Unit 2: Reproduction and Adaptations", "Sexual reproduction makes genetic variation",
          "Asexual and sexual reproduction, adaptations of organisms, interdependence in ecosystems, and Aboriginal and Torres Strait Islander knowledge.",
          "Unit 2 Area of Study 2: How do inherited adaptations impact on diversity?",
          AS(11, "biodiversity-and-classification", "ecosystem-dynamics") + IS(12, "sexual-reproduction-in-flowering-plants", "organisms-and-populations") + UC(11, "ecology")),
        U("nucleic-acids-and-proteins", U34, "Unit 3: Nucleic Acids, Proteins and Gene Regulation", "DNA → mRNA → protein",
          "The structure of nucleic acids and proteins, transcription and translation, gene regulation and the trp operon.",
          "Unit 3 Area of Study 1: What is the role of nucleic acids and proteins in maintaining life?",
          AS(12, "dna-genes-and-protein-synthesis") + IS(12, "molecular-basis-of-inheritance") + IS(11, "biomolecules") + UC(12, "biological-molecules")),
        U("dna-manipulation-and-biotechnology", U34, "Unit 3: DNA Manipulation and Biotechnology", "Restriction enzymes cut DNA at specific sites",
          "Enzymes in DNA manipulation, PCR, gel electrophoresis, recombinant plasmids, CRISPR-Cas9 and genetically modified organisms.",
          "Unit 3 Area of Study 1: DNA manipulation techniques and applications.",
          AS(12, "mutations-and-biotechnology") + IS(12, "biotechnology-principles-and-processes", "biotechnology-and-its-applications") + UC(13, "gene-expression-and-biotechnology")),
        U("photosynthesis-and-cellular-respiration", U34, "Unit 3: Photosynthesis and Cellular Respiration", "Glucose + oxygen → carbon dioxide + water + ATP",
          "Enzymes and coenzymes, the stages of photosynthesis and cellular respiration, factors affecting their rates, and biotechnology uses.",
          "Unit 3 Area of Study 2: How are biochemical pathways regulated?",
          AS(11, "enzymes-photosynthesis-and-respiration") + UC(13, "photosynthesis-respiration-and-energy-transfer") + IS(11, "photosynthesis-in-higher-plants", "respiration-in-plants") + UC(11, "photosynthesis-and-respiration") + ZA(11, "photosynthesis", "cellular-respiration") + BC(12, "biological-molecules-and-enzymes")),
        U("immunity-and-disease", U34, "Unit 4: Immunity and Disease", "Antibodies are specific to one antigen",
          "Pathogens, innate and adaptive immunity, vaccination, emerging diseases and immunotherapy.",
          "Unit 4 Area of Study 1: How do organisms respond to pathogens?",
          AS(12, "infectious-disease-and-immunity") + UC(12, "cells-and-the-immune-system") + IS(12, "human-health-and-disease") + UC(10, "infection-and-response")),
        U("evolution-and-human-change", U34, "Unit 4: Evolution and Human Change", "Natural selection acts on variation",
          "Changes in allele frequencies, natural selection, speciation, evidence for evolution, phylogeny and human evolution.",
          "Unit 4 Area of Study 2: How are species related over time?",
          AS(12, "evolution-and-population-genetics") + IS(12, "evolution") + UC(13, "genetics-populations-and-evolution")),
    ]


# ---------------------------------------------------------------- Chemistry
def chemistry():
    U12, U34 = "Units 1 and 2", "Units 3 and 4"
    return [
        U("atomic-structure-and-the-periodic-table", U12, "Unit 1: Atomic Structure and the Periodic Table", "Protons fix the element; electrons fix its chemistry",
          "Atomic structure, electron configurations, the periodic table and its trends, and metallic and ionic bonding.",
          "Unit 1 Area of Study 1: How do the chemical structures of materials explain their properties and reactions?",
          AS(11, "atomic-structure-and-the-periodic-table") + IS(11, "structure-of-atom", "classification-of-elements-and-periodicity-in-properties") + UC(10, "atomic-structure-and-the-periodic-table")),
        U("bonding-and-materials", U12, "Unit 1: Bonding, Materials and Organic Compounds", "Shape and polarity decide the intermolecular forces",
          "Covalent bonding, molecular shape and polarity, intermolecular forces, the mole, and simple organic compounds and polymers.",
          "Unit 1 Areas of Study 1 and 2: chemical structures and how quantities of atoms and molecules are measured.",
          AS(11, "bonding-and-properties-of-materials", "intermolecular-forces-and-gases") + IS(11, "chemical-bonding-and-molecular-structure") + UC(10, "bonding-and-structure")),
        U("water-and-solutions", U12, "Unit 2: Water and Solutions", "c = n ÷ V",
          "Properties of water, solubility, concentration, precipitation reactions, stoichiometry and volumetric analysis.",
          "Unit 2 Area of Study 1: How do chemicals interact with water?",
          AS(11, "aqueous-solutions-and-acidity", "moles-and-chemical-reactions") + IS(11, "some-basic-concepts-of-chemistry") + IS(12, "solutions") + UC(10, "quantitative-chemistry")),
        U("acids-bases-and-redox", U12, "Unit 2: Acids, Bases and Redox", "pH = −log₁₀[H₃O⁺]",
          "Acids and bases, pH and strength, neutralisation, redox reactions, oxidation numbers and the reactivity series of metals.",
          "Unit 2 Area of Study 1: acid–base and redox reactions in water.",
          AS(12, "acids-bases-and-ph", "oxidation-and-reduction") + IS(11, "redox-reactions") + UC(10, "chemical-changes"), own="vinorganic:300"),
        U("fuels-and-thermochemistry", U34, "Unit 3: Fuels and Thermochemistry", "q = mcΔT",
          "Fossil fuels and biofuels, combustion, enthalpy changes, thermochemical equations, calorimetry and gas calculations.",
          "Unit 3 Area of Study 1: What are the current and future options for supplying energy?",
          UC(12, "bonding-and-energetics") + IS(11, "chemical-thermodynamics") + UC(10, "energy-changes") + AS(11, "intermolecular-forces-and-gases")),
        U("galvanic-cells-fuel-cells-and-electrolysis", U34, "Unit 3: Galvanic Cells, Fuel Cells and Electrolysis", "Oxidation at the anode, reduction at the cathode",
          "Galvanic and fuel cells, the electrochemical series, rechargeable batteries, electrolysis and Faraday’s laws.",
          "Unit 3 Areas of Study 1 and 2: primary cells, fuel cells and electrolysis.",
          AS(12, "electrochemical-cells") + UC(13, "acids-bases-and-electrode-potentials") + IS(12, "electrochemistry")),
        U("rates-and-equilibrium", U34, "Unit 3: Rates and Equilibrium", "Le Chatelier: a system opposes a change",
          "Collision theory and rates of reaction, catalysts, equilibrium constants, reaction quotients and Le Chatelier’s principle.",
          "Unit 3 Area of Study 2: How can the rate and yield of chemical reactions be optimised?",
          AS(12, "chemical-equilibrium") + AS(11, "rates-of-reaction") + UC(12, "kinetics-and-equilibria") + IS(11, "equilibrium") + IS(12, "chemical-kinetics")),
        U("organic-compounds-and-reactions", U34, "Unit 4: Organic Compounds and Reactions", "Name the longest chain, then the functional groups",
          "Structure and naming of organic compounds, isomers, functional groups, organic reaction pathways, yield and atom economy.",
          "Unit 4 Area of Study 1: How are organic compounds categorised and synthesised?",
          AS(12, "organic-chemistry") + UC(12, "organic-chemistry-alkanes-alkenes-and-alcohols") + IS(11, "hydrocarbons") + IS(12, "alcohols-phenols-and-ethers", "aldehydes-ketones-and-carboxylic-acids")
          + UC(11, "organic-chemistry"), own="vorganic:700"),
        U("analysis-of-organic-compounds", U34, "Unit 4: Analysis of Organic Compounds and Food Chemistry", "IR shows bonds; NMR shows hydrogen environments",
          "Mass spectrometry, infrared and NMR spectroscopy, chromatography, and the chemistry of carbohydrates, proteins, fats and vitamins.",
          "Unit 4 Areas of Study 1 and 2: analysis of organic compounds and the chemistry of food.",
          AS(12, "chemical-synthesis-and-analysis") + UC(13, "further-organic-chemistry-and-analysis") + IS(12, "biomolecules") + UC(11, "chemical-analysis"), own="vorganic2:500"),
    ]


# ---------------------------------------------------------------- Physics
def physics():
    U12, U34 = "Units 1 and 2", "Units 3 and 4"
    return [
        U("thermodynamics-and-climate", U12, "Unit 1: Thermal Physics and Climate", "Q = mcΔT",
          "Temperature and internal energy, specific heat and latent heat, conduction, convection and radiation, and the energy balance of the Earth.",
          "Unit 1 Area of Study 1: How are light and heat explained?",
          AS(11, "heating-processes") + IS(11, "thermal-properties-of-matter", "thermodynamics", "kinetic-theory") + UC(13, "thermal-physics-and-ideal-gases")),
        U("electrical-circuits", U12, "Unit 1: Electrical Circuits", "V = IR and P = VI",
          "Charge, current, voltage, resistance and power, series and parallel circuits, and electrical safety.",
          "Unit 1 Area of Study 3: How can electricity be used to transfer energy?",
          AS(11, "electrical-circuits") + UC(12, "electricity") + IS(12, "current-electricity") + BC(11, "dc-circuits")),
        U("nuclear-radiation", U12, "Unit 1: Nuclear and Particle Physics", "After one half-life, half the nuclei remain",
          "Isotopes, alpha, beta and gamma decay, half-life, fission and fusion, and the Standard Model of particles.",
          "Unit 1 Area of Study 2: How do the particles that make up matter behave?",
          AS(11, "ionising-radiation-and-nuclear-reactions") + AS(12, "the-standard-model") + UC(13, "nuclear-physics") + IS(12, "nuclei")),
        U("motion-and-forces", U12, "Unit 2: Motion and Forces", "F = ma",
          "Displacement, velocity and acceleration, equations of motion, Newton’s laws, momentum, work and energy.",
          "Unit 2 Area of Study 1: How is motion understood?",
          AS(11, "linear-motion-and-force") + IS(11, "motion-in-a-straight-line", "laws-of-motion", "work-energy-and-power") + BC(11, "kinematics", "forces-and-newtons-laws")),
        U("gravitational-fields-and-motion", U34, "Unit 3: Gravity, Projectiles and Circular Motion", "g = GM ÷ r²",
          "Newton’s law of gravitation, gravitational fields and orbits, projectile motion, circular motion and banked tracks.",
          "Unit 3 Areas of Study 1 and 2: How do things move without contact? How are fields used to move objects?",
          AS(12, "gravitational-fields-and-orbits", "projectile-and-circular-motion") + UC(13, "gravitational-and-electric-fields", "circular-motion-and-oscillations") + IS(11, "gravitation")),
        U("electric-and-magnetic-fields", U34, "Unit 3: Electric and Magnetic Fields", "F = qvB on a moving charge",
          "Electric fields and Coulomb’s law, magnetic fields, forces on charges and currents, and DC motors.",
          "Unit 3 Area of Study 1: How do things move without contact?",
          AS(12, "electromagnetism") + IS(12, "electric-charges-and-fields", "moving-charges-and-magnetism") + UC(13, "gravitational-and-electric-fields")),
        U("electromagnetic-induction", U34, "Unit 3: Electromagnetic Induction and Power Generation", "EMF = −N ΔΦ ÷ Δt",
          "Magnetic flux, Faraday’s and Lenz’s laws, generators, alternating current, transformers and power transmission.",
          "Unit 3 Area of Study 3: How does electricity generation and distribution work?",
          IS(12, "electromagnetic-induction", "alternating-current") + AS(12, "electromagnetism")),
        U("special-relativity", U34, "Unit 3: Special Relativity", "Moving clocks run slow",
          "Einstein’s postulates, time dilation, length contraction, mass–energy equivalence and evidence from muons and particle accelerators.",
          "Unit 3 Area of Study 2: special relativity.",
          AS(12, "special-relativity") + UC(12, "particles-and-quantum-phenomena")),
        U("light-and-matter", U34, "Unit 4: Light and Matter", "E = hf",
          "The wave model of light, interference and diffraction, the photoelectric effect, photons, matter waves and atomic spectra.",
          "Unit 4 Area of Study 1: How have creative ideas and investigation revolutionised thinking in physics?",
          AS(12, "quantum-theory") + AS(11, "waves") + IS(12, "wave-optics", "dual-nature-of-radiation-and-matter", "atoms") + UC(12, "waves-and-optics")),
    ]


def units(sect):
    return globals()[sect.replace("-", "_")]()
