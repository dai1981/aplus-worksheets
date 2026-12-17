# -*- coding: utf-8 -*-
"""Units of the A level practice (uk/a-level): groups of this site's Year 12–13 units (with some Year 10–11 units) as sources."""

GOV = "https://www.gov.uk/government/publications/"
SECT = {
    "mathematics": ("Mathematics", GOV + "gce-as-and-a-level-mathematics",
                    "practice in the style of A level Mathematics papers (pure mathematics, statistics and mechanics), DfE subject content"),
    "biology": ("Biology", GOV + "gce-as-and-a-level-for-biology-chemistry-physics-and-psychology",
                "practice in the style of A level Biology papers, DfE subject content"),
    "chemistry": ("Chemistry", GOV + "gce-as-and-a-level-for-biology-chemistry-physics-and-psychology",
                  "practice in the style of A level Chemistry papers, DfE subject content"),
    "physics": ("Physics", GOV + "gce-as-and-a-level-for-biology-chemistry-physics-and-psychology",
                "practice in the style of A level Physics papers, DfE subject content"),
    "computer-science": ("Computer Science", GOV + "gce-as-and-a-level-computer-science",
                         "practice in the style of A level Computer Science papers, DfE subject content"),
}
ORDER = ["mathematics", "biology", "chemistry", "physics", "computer-science"]


def U(slug, dom, title, kb, ks, std, src, short=None, own=None):
    return dict(slug=slug, dom=dom, title=title, short=short or title, kb=kb, ks=ks, std=std, src=src, own=own)


def S(subj, y, *slugs):
    return [(subj, "year-%d" % y, s) for s in slugs]


def M(y, *s):
    return S("maths", y, *s)


def C(y, *s):
    return S("science", y, *s)


def P(y, *s):
    return S("computing", y, *s)


def A(y, *s):
    return S("au-science", y, *s)


def AM(y, *s):
    return S("au-maths", y, *s)


def SJ(y, *s):
    return [("sg-maths", "jc-%d" % y, x) for x in s]


def IM(c, *s):
    return [("in-maths", "class-%d" % c, x) for x in s]


def I(c, *s):
    return [("in-science", "class-%d" % c, x) for x in s]


PURE, STAT, MECH = "Pure mathematics", "Statistics", "Mechanics"


def mathematics():
    return [
        U("proof", PURE, "Proof", "Deduction, exhaustion and counter-example", "Prove by deduction, by exhaustion and by contradiction, and disprove a statement with one counter-example.",
          "Proof: deduction, exhaustion, counter-example and proof by contradiction.",
          M(12, "proof") + M(11, "algebraic-proof")),
        U("indices-surds-and-quadratics", PURE, "Indices, Surds and Quadratics", "b² − 4ac decides the number of roots", "Use the laws of indices, rationalise surds, complete the square and use the discriminant.",
          "Algebra: laws of indices, surds, quadratic functions, the discriminant and completing the square.",
          M(12, "indices-and-surds", "quadratics")),
        U("equations-inequalities-and-polynomials", PURE, "Equations, Inequalities and Polynomials", "f(a) = 0 means (x − a) is a factor", "Solve simultaneous equations and inequalities, and use the factor theorem to factorise polynomials.",
          "Algebra: simultaneous equations, linear and quadratic inequalities, polynomials and the factor theorem.",
          M(12, "equations-and-inequalities", "polynomials-and-the-factor-theorem")),
        U("functions-and-graphs", PURE, "Functions and Graphs", "y = af(x) stretches, y = f(x) + a translates", "Use domain and range, composite and inverse functions, the modulus function and graph transformations.",
          "Functions: domain and range, composite and inverse functions, the modulus function and transformations of graphs.",
          M(12, "graphs-and-transformations") + M(13, "functions-and-modulus")),
        U("partial-fractions", PURE, "Partial Fractions", "Cover up the factor to find each numerator", "Split rational expressions into partial fractions, including repeated factors, and use them in expansions and integrals.",
          "Algebra: simplifying rational expressions and decomposing them into partial fractions.",
          M(13, "partial-fractions")),
        U("coordinate-geometry", PURE, "Coordinate Geometry", "Circle: (x − a)² + (y − b)² = r²", "Find equations of straight lines and circles, and work with parametric equations of curves.",
          "Coordinate geometry: straight lines, circles, and parametric equations of curves.",
          M(12, "straight-lines-and-circles")),
        U("sequences-and-series", PURE, "Sequences and Series", "Sₙ = n(2a + (n − 1)d) ÷ 2", "Work with arithmetic and geometric sequences and series, sigma notation, sums to infinity and recurrence relations.",
          "Sequences and series: arithmetic and geometric series, sums to infinity and recurrence relations.",
          M(13, "sequences-and-series")),
        U("binomial-expansion", PURE, "Binomial Expansion", "(1 + x)ⁿ = 1 + nx + n(n − 1)x²/2! + …", "Expand (a + b)ⁿ with nCr, and use the general binomial expansion with its range of validity.",
          "Binomial expansion for positive integer n and for any rational n, with the range of validity.",
          M(12, "binomial-expansion") + AM(11, "binomial-expansion") + SJ(1, "binomial-expansion") + IM(11, "binomial-theorem")),
        U("trigonometry", PURE, "Trigonometry and Radians", "s = rθ and A = ½r²θ with θ in radians", "Use the sine and cosine rules, radian measure, arcs and sectors, and solve trigonometric equations.",
          "Trigonometry: sine and cosine rules, radians, arc length and sector area, and trigonometric equations.",
          M(12, "trigonometry") + M(13, "radians-arcs-and-sectors")),
        U("trigonometric-identities", PURE, "Trigonometric Functions and Identities", "sin 2A = 2 sin A cos A", "Use sec, cosec and cot, inverse trig functions, compound and double angle formulae and R cos(θ − α).",
          "Trigonometry: reciprocal and inverse functions, identities, compound and double angle formulae.",
          M(13, "trigonometric-functions-and-formulae") + AM(12, "trigonometric-functions-and-formulae") + SJ(1, "trigonometric-functions-and-formulae") + IM(11, "trigonometric-functions")),
        U("exponentials-and-logarithms", PURE, "Exponentials and Logarithms", "log a + log b = log ab", "Use the laws of logarithms, solve aˣ = b, use eˣ and ln x, and model growth and decay.",
          "Exponentials and logarithms: the laws of logarithms, eˣ and ln x, and exponential models.",
          M(12, "exponentials-and-logarithms") + M(11, "exponential-growth-and-decay")),
        U("differentiation", PURE, "Differentiation", "d/dx (xⁿ) = nxⁿ⁻¹", "Differentiate from first principles and with the rules, and find gradients, tangents, normals and stationary points.",
          "Differentiation: first principles, xⁿ, tangents and normals, and stationary points.",
          M(12, "differentiation")),
        U("differentiation-techniques", PURE, "Differentiation Techniques", "Chain rule: dy/dx = dy/du × du/dx", "Use the chain, product and quotient rules, differentiate trig, eˣ and ln x, and use implicit differentiation.",
          "Differentiation: the chain, product and quotient rules, implicit and parametric differentiation.",
          M(13, "differentiation-techniques", "product-and-quotient-rules")),
        U("integration", PURE, "Integration", "∫xⁿ dx = xⁿ⁺¹ ÷ (n + 1) + c", "Integrate xⁿ, evaluate definite integrals and find areas between curves and axes.",
          "Integration: indefinite and definite integrals of xⁿ, and areas under curves.",
          M(12, "integration")),
        U("integration-techniques", PURE, "Integration Techniques", "∫u dv = uv − ∫v du", "Integrate by substitution, by parts and with partial fractions, and integrate trig and exponential functions.",
          "Integration: standard functions, substitution, integration by parts and partial fractions.",
          M(13, "integration-techniques")),
        U("parametric-and-differential-equations", PURE, "Parametric and Differential Equations", "Separate the variables, then integrate both sides", "Work with parametric equations and solve first-order differential equations by separating variables.",
          "Parametric equations and first-order differential equations with separable variables.",
          M(13, "parametric-and-differential-equations")),
        U("numerical-methods", PURE, "Numerical Methods", "xₙ₊₁ = xₙ − f(xₙ) ÷ f′(xₙ)", "Locate roots by a change of sign, and use iteration, Newton–Raphson and the trapezium rule.",
          "Numerical methods: change of sign, fixed-point iteration, Newton–Raphson and the trapezium rule.",
          M(13, "numerical-methods") + M(11, "iteration")),
        U("vectors", PURE, "Vectors", "|a| = √(x² + y² + z²)", "Use vectors in two and three dimensions: magnitude, direction, position vectors and geometric problems.",
          "Vectors in two and three dimensions: magnitude, direction, position vectors and geometry.",
          M(12, "vectors") + M(13, "vectors-in-3d")),
        U("statistical-sampling-and-data", STAT, "Statistical Sampling and Data", "Standard deviation = √(Σx²/n − x̄²)", "Choose a sampling method, and summarise and interpret data with measures of location, spread and diagrams.",
          "Statistical sampling, data presentation and interpretation, measures of location and spread.",
          M(12, "statistical-sampling-and-data")),
        U("probability", STAT, "Probability", "P(A | B) = P(A ∩ B) ÷ P(B)", "Use Venn diagrams, tree diagrams and two-way tables, mutually exclusive and independent events, and conditional probability.",
          "Probability: mutually exclusive and independent events, and conditional probability.",
          M(12, "probability") + M(13, "conditional-probability")),
        U("binomial-and-normal-distributions", STAT, "Binomial and Normal Distributions", "X ~ B(n, p) has mean np", "Use the binomial and normal distributions, standardise with z = (x − μ) ÷ σ, and choose a suitable model.",
          "Statistical distributions: the binomial distribution and the normal distribution.",
          M(12, "binomial-distribution-and-hypothesis-testing") + M(13, "normal-distribution")),
        U("hypothesis-testing", STAT, "Hypothesis Testing", "Reject H₀ if the p-value is below the significance level", "Test a binomial proportion, a normal mean and a correlation coefficient, with critical regions and p-values.",
          "Statistical hypothesis testing: binomial, normal mean and correlation tests.",
          M(12, "binomial-distribution-and-hypothesis-testing") + M(13, "hypothesis-testing-normal-and-correlation")),
        U("kinematics", MECH, "Kinematics", "v = u + at and s = ut + ½at²", "Use the suvat equations, velocity–time graphs, variable acceleration with calculus, and projectiles.",
          "Kinematics: constant acceleration, velocity–time graphs, variable acceleration and projectiles.",
          M(12, "kinematics") + M(13, "projectiles-and-variable-acceleration")),
        U("forces-and-moments", MECH, "Forces, Moments and Friction", "F = ma and F ≤ μR", "Use Newton’s laws, resolve forces, model friction with F ≤ μR, and take moments for equilibrium.",
          "Forces and Newton’s laws, friction, and moments.",
          M(12, "forces-and-newtons-laws") + M(13, "moments-and-friction")),
    ]


def biology():
    D1, D2, D3, D4 = "Biological molecules and cells", "Exchange and transport", "Genetics and evolution", "Energy, response and homeostasis"
    return [
        U("biological-molecules", D1, "Biological Molecules", "Condensation joins, hydrolysis splits", "Carbohydrates, lipids, proteins, nucleic acids, ATP and water: structures, bonds, tests and enzyme action.",
          "Biological molecules: carbohydrates, lipids, proteins, enzymes, nucleic acids, ATP, water and inorganic ions.",
          C(12, "biological-molecules") + I(11, "biomolecules")),
        U("cells-and-the-immune-system", D1, "Cells and the Immune System", "Magnification = image size ÷ real size", "Cell structure, microscopy, mitosis, membranes and transport, and the immune response to pathogens.",
          "Cells: structure, division, transport across membranes and the immune system.",
          C(12, "cells-and-the-immune-system") + A(11, "cells-and-membranes") + A(12, "infectious-disease-and-immunity") + I(11, "cell-the-unit-of-life", "cell-cycle-and-cell-division")),
        U("exchange-and-transport", D2, "Exchange and Transport", "Large animals need a large surface area", "Gas exchange in insects, fish, leaves and lungs, digestion, haemoglobin, circulation and transport in plants.",
          "Organisms exchange substances with their environment: gas exchange, digestion, mass transport.",
          C(12, "exchange-and-transport") + A(11, "multicellular-organisms") + I(11, "breathing-and-exchange-of-gases", "body-fluids-and-circulation")),
        U("genetic-information-and-variation", D3, "Genetic Information and Variation", "A codon is three bases for one amino acid", "DNA, genes and protein synthesis, meiosis, mutation, genetic diversity, natural selection and classification.",
          "Genetic information, variation and relationships between organisms.",
          C(12, "genetic-information-and-variation") + A(11, "biodiversity-and-classification") + A(12, "dna-genes-and-protein-synthesis") + I(11, "biological-classification")),
        U("energy-transfers", D4, "Photosynthesis, Respiration and Energy Transfer", "NPP = GPP − respiratory losses", "Light-dependent and light-independent reactions, glycolysis, Krebs cycle, oxidative phosphorylation and ecosystems.",
          "Energy transfers in and between organisms: photosynthesis, respiration, energy and nutrient cycles.",
          C(13, "photosynthesis-respiration-and-energy-transfer") + A(11, "enzymes-photosynthesis-and-respiration", "ecosystem-dynamics") + I(11, "photosynthesis-in-higher-plants", "respiration-in-plants") + I(12, "ecosystem")),
        U("response-and-homeostasis", D4, "Response and Homeostasis", "Negative feedback returns a value to normal", "Receptors, nerve impulses, synapses, muscle contraction, blood glucose, osmoregulation and plant responses.",
          "Organisms respond to changes in their environments: nervous coordination, muscles and homeostasis.",
          C(13, "response-and-homeostasis") + A(12, "homeostasis") + I(11, "neural-control-and-coordination", "chemical-coordination-and-integration", "locomotion-and-movement", "excretory-products-and-their-elimination", "plant-growth-and-development")),
        U("genetics-populations-and-evolution", D3, "Genetics, Populations and Evolution", "Hardy–Weinberg: p² + 2pq + q² = 1", "Inheritance, linkage and epistasis, chi-squared, Hardy–Weinberg, speciation, populations and succession.",
          "Genetics, populations, evolution and ecosystems.",
          C(13, "genetics-populations-and-evolution") + A(12, "cell-division-and-inheritance", "evolution-and-population-genetics") + I(12, "principles-of-inheritance-and-variation", "evolution", "organisms-and-populations")),
        U("gene-expression-and-biotechnology", D3, "Gene Expression and Biotechnology", "Transcription factors switch genes on and off", "Mutations, stem cells, regulation of transcription and translation, epigenetics, genome projects and gene technology.",
          "The control of gene expression, recombinant DNA technology and genetic fingerprinting.",
          C(13, "gene-expression-and-biotechnology") + A(12, "mutations-and-biotechnology") + I(12, "molecular-basis-of-inheritance", "biotechnology-principles-and-processes", "biotechnology-and-its-applications")),
    ]


def chemistry():
    PH, IN, OR = "Physical chemistry", "Inorganic chemistry", "Organic chemistry"
    return [
        U("atomic-structure-and-amount-of-substance", PH, "Atomic Structure and Amount of Substance", "n = m ÷ Mr and pV = nRT", "Isotopes, mass spectra, electron configuration, ionisation energy, moles, equations, yields and titrations.",
          "Atomic structure and amount of substance.",
          C(12, "atomic-structure-and-amount-of-substance") + A(11, "atomic-structure-and-the-periodic-table", "moles-and-chemical-reactions") + I(11, "structure-of-atom", "some-basic-concepts-of-chemistry")),
        U("bonding-and-energetics", PH, "Bonding and Energetics", "ΔH = bonds broken − bonds made", "Ionic, covalent and metallic bonding, shapes of molecules, intermolecular forces, enthalpy and Hess’s law.",
          "Bonding, shapes of molecules, intermolecular forces and energetics.",
          C(12, "bonding-and-energetics") + A(11, "bonding-and-properties-of-materials", "intermolecular-forces-and-gases") + I(11, "chemical-bonding-and-molecular-structure", "chemical-thermodynamics")),
        U("kinetics-and-equilibria", PH, "Kinetics and Equilibria", "Kc = [products] ÷ [reactants]", "Collision theory, Maxwell–Boltzmann distributions, catalysts, Le Chatelier’s principle and Kc.",
          "Kinetics, chemical equilibria, Le Chatelier’s principle and Kc.",
          C(12, "kinetics-and-equilibria") + A(11, "rates-of-reaction") + A(12, "chemical-equilibrium") + I(11, "equilibrium")),
        U("thermodynamics-and-rate-equations", PH, "Thermodynamics and Rate Equations", "ΔG = ΔH − TΔS", "Born–Haber cycles, entropy, Gibbs free energy, rate equations, orders, rate constants and Kp.",
          "Thermodynamics, rate equations and the equilibrium constant Kp.",
          C(13, "thermodynamics-and-rate-equations") + I(12, "chemical-kinetics") + I(11, "chemical-thermodynamics")),
        U("acids-bases-and-electrode-potentials", PH, "Acids, Bases and Electrode Potentials", "pH = −log[H⁺]", "Strong and weak acids, Ka, buffers, titration curves, electrode potentials and electrochemical cells.",
          "Acids and bases, pH, buffers, electrode potentials and electrochemical cells.",
          C(13, "acids-bases-and-electrode-potentials") + A(11, "aqueous-solutions-and-acidity") + A(12, "acids-bases-and-ph", "electrochemical-cells") + I(12, "electrochemistry")),
        U("redox-and-inorganic-chemistry", IN, "Redox and Inorganic Chemistry", "OIL RIG: oxidation is loss of electrons", "Oxidation states, half-equations, periodicity, Group 2 and the halogens.",
          "Oxidation, reduction and redox equations, periodicity, Group 2 and Group 7.",
          C(12, "redox-and-inorganic-chemistry") + A(12, "oxidation-and-reduction") + I(11, "redox-reactions", "classification-of-elements-and-periodicity-in-properties"), own="inorganic:600"),
        U("transition-metals", IN, "Transition Metals", "Colour comes from d-electrons absorbing light", "Complex ions, ligands, shapes, colour, variable oxidation states, catalysts and reactions of ions in solution.",
          "Transition metals and reactions of ions in aqueous solution.",
          C(13, "transition-metals") + I(12, "the-d-and-f-block-elements", "coordination-compounds"), own="tm:800"),
        U("organic-chemistry", OR, "Organic Chemistry: Alkanes, Alkenes and Alcohols", "Alkenes undergo electrophilic addition", "Naming, isomerism, alkanes, halogenoalkanes, alkenes, alcohols and organic analysis.",
          "Introduction to organic chemistry, alkanes, halogenoalkanes, alkenes, alcohols and organic analysis.",
          C(12, "organic-chemistry-alkanes-alkenes-and-alcohols") + A(12, "organic-chemistry") + I(11, "hydrocarbons", "organic-chemistry-some-basic-principles-and-techniques") + I(12, "alcohols-phenols-and-ethers", "haloalkanes-and-haloarenes")),
        U("further-organic-chemistry-and-analysis", OR, "Further Organic Chemistry and Analysis", "Nucleophiles attack the δ+ carbon", "Optical isomerism, carbonyls, aromatics, amines, polymers, amino acids, synthesis, NMR and chromatography.",
          "Further organic chemistry, organic synthesis, NMR spectroscopy and chromatography.",
          C(13, "further-organic-chemistry-and-analysis") + A(12, "chemical-synthesis-and-analysis") + I(12, "aldehydes-ketones-and-carboxylic-acids", "amines", "biomolecules"), own="organic2:600"),
    ]


def physics():
    D1, D2, D3 = "Particles, waves and quantum phenomena", "Mechanics and materials", "Fields, thermal and nuclear physics"
    return [
        U("particles-and-quantum-phenomena", D1, "Particles and Quantum Phenomena", "E = hf and hf = φ + Eₖ(max)", "Particles and antiparticles, the four forces, quarks, conservation laws, the photoelectric effect and energy levels.",
          "Particles and radiation, and quantum phenomena.",
          C(12, "particles-and-quantum-phenomena") + A(12, "the-standard-model", "quantum-theory") + I(12, "dual-nature-of-radiation-and-matter", "atoms")),
        U("waves-and-optics", D1, "Waves and Optics", "nλ = d sin θ", "Progressive and stationary waves, polarisation, interference, diffraction gratings and refraction.",
          "Progressive and stationary waves, refraction, diffraction and interference.",
          C(12, "waves-and-optics") + A(11, "waves") + I(11, "waves") + I(12, "wave-optics")),
        U("mechanics-and-materials", D2, "Mechanics and Materials", "Young modulus = stress ÷ strain", "Vectors, moments, suvat, Newton’s laws, momentum, work and power, density, Hooke’s law and Young modulus.",
          "Mechanics: forces, motion, momentum, energy; materials: density, Hooke’s law and Young modulus.",
          C(12, "mechanics-and-materials") + A(11, "linear-motion-and-force") + I(11, "motion-in-a-straight-line", "laws-of-motion", "work-energy-and-power", "mechanical-properties-of-solids")),
        U("electricity", D2, "Electricity", "V = IR and ε = I(R + r)", "Current, potential difference, resistivity, series and parallel circuits, potential dividers and internal resistance.",
          "Current electricity: charge, resistance, resistivity, circuits, potential dividers and emf.",
          C(12, "electricity") + A(11, "electrical-circuits") + I(12, "current-electricity")),
        U("circular-motion-and-oscillations", D2, "Circular Motion and Oscillations", "a = ω²r and T = 2π√(m ÷ k)", "Angular speed, centripetal force, simple harmonic motion, springs and pendulums, resonance and damping.",
          "Circular motion and simple harmonic motion.",
          C(13, "circular-motion-and-oscillations") + A(12, "projectile-and-circular-motion") + I(11, "oscillations", "system-of-particles-and-rotational-motion")),
        U("thermal-physics-and-ideal-gases", D3, "Thermal Physics and Ideal Gases", "pV = nRT with T in kelvin", "Specific heat and latent heat, the gas laws, the ideal gas equation and kinetic theory.",
          "Thermal energy transfer, ideal gases and the molecular kinetic theory model.",
          C(13, "thermal-physics-and-ideal-gases") + A(11, "heating-processes") + I(11, "kinetic-theory", "thermal-properties-of-matter", "thermodynamics")),
        U("gravitational-and-electric-fields", D3, "Gravitational and Electric Fields", "F = GMm ÷ r² and F = kQq ÷ r²", "Field strength, potential, orbits and escape velocity, Coulomb’s law and uniform electric fields.",
          "Gravitational fields and electric fields.",
          C(13, "gravitational-and-electric-fields") + A(12, "gravitational-fields-and-orbits") + I(11, "gravitation") + I(12, "electric-charges-and-fields", "electrostatic-potential-and-capacitance")),
        U("capacitors-and-magnetic-fields", D3, "Capacitors and Magnetic Fields", "Q = CV and τ = RC", "Capacitance and energy stored, charging and discharging, F = BIl and F = BQv, induction and transformers.",
          "Capacitance and magnetic fields, electromagnetic induction and transformers.",
          C(13, "capacitors-and-magnetic-fields") + A(12, "electromagnetism") + I(12, "moving-charges-and-magnetism", "electromagnetic-induction", "alternating-current")),
        U("nuclear-physics", D3, "Nuclear Physics", "A = λN and T½ = ln 2 ÷ λ", "Rutherford scattering, radiation, inverse square law, decay constant, nuclear radius, mass defect, fission and fusion.",
          "Radioactivity, nuclear instability, nuclear radius, mass and energy, fission and fusion.",
          C(13, "nuclear-physics") + A(11, "ionising-radiation-and-nuclear-reactions") + I(12, "nuclei")),
    ]


def computer_science():
    D1, D2, D3, D4 = "Programming and algorithms", "Data structures and theory of computation", "Data representation and computer systems", "Communication, databases and society"
    return [
        U("programming-and-paradigms", D1, "Programming and Paradigms", "A class is a template; an object is an instance", "Object-oriented programming, procedural and functional paradigms, software development and testing.",
          "Fundamentals of programming, object-oriented and functional programming, and systematic problem solving.",
          P(12, "object-oriented-programming", "software-development-and-paradigms") + P(13, "functional-programming")),
        U("algorithms-and-complexity", D1, "Algorithms and Complexity", "Binary search is O(log n)", "Searching and sorting algorithms, recursion, Big O notation and computational methods.",
          "Fundamentals of algorithms: searching, sorting, recursion and the efficiency of algorithms.",
          P(13, "sorting-algorithms", "algorithm-complexity-and-big-o", "recursion", "computational-methods")),
        U("data-structures", D2, "Data Structures", "A stack is last in, first out", "Arrays, stacks, queues, linked lists, hash tables, trees, binary search trees and graphs.",
          "Fundamentals of data structures: queues, stacks, lists, hash tables, trees and graphs.",
          P(12, "stacks-queues-and-data-structures") + P(13, "linked-lists-and-hash-tables", "trees-and-binary-search-trees", "graphs-and-shortest-paths")),
        U("theory-of-computation", D2, "Theory of Computation", "A finite state machine has no memory beyond its state", "Regular expressions, finite state machines, Reverse Polish notation and the limits of computation.",
          "Theory of computation: regular languages, finite state machines and Reverse Polish notation.",
          P(13, "regular-expressions-and-finite-state-machines", "reverse-polish-notation")),
        U("data-representation", D3, "Data Representation", "Two’s complement: invert the bits and add 1", "Binary, hex, two’s complement, floating point, bitwise operations, encryption, compression and hashing.",
          "Fundamentals of data representation: number bases, binary arithmetic, floating point, encryption and compression.",
          P(12, "number-systems-and-twos-complement", "floating-point-and-bitwise-operations", "encryption-compression-and-hashing")),
        U("boolean-algebra-and-architecture", D3, "Boolean Algebra and Computer Architecture", "De Morgan: NOT(A AND B) = NOT A OR NOT B", "Logic gates and Boolean algebra, the processor and fetch–execute cycle, operating systems and translators.",
          "Fundamentals of computer systems and organisation and architecture.",
          P(12, "boolean-algebra", "processors-and-architecture", "operating-systems", "translators-and-assembly-language")),
        U("networks-security-and-the-law", D4, "Networks, Security and the Law", "TCP/IP: application, transport, network, link", "TCP/IP, IP addressing, the web and search engines, network security, and the legal, moral and ethical issues of computing.",
          "Fundamentals of communication and networking, and the consequences of uses of computing: legal, moral, ethical and cultural issues.",
          P(12, "networks-and-protocols", "web-technologies-and-search-engines", "legal-moral-and-ethical-issues") + P(10, "network-security", "ethical-legal-and-environmental-impacts")),
        U("databases-and-sql", D4, "Databases and SQL", "A primary key identifies each record", "Relational databases, entity relationships, normalisation to third normal form and SQL queries.",
          "Fundamentals of databases: relational databases, normalisation and SQL.",
          P(12, "databases-and-normalisation") + P(11, "sql-and-records") + P(9, "databases-and-sql")),
    ]


def units(sect):
    return {"mathematics": mathematics, "biology": biology, "chemistry": chemistry, "physics": physics,
            "computer-science": computer_science}[sect]()
