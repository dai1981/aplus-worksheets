# -*- coding: utf-8 -*-
"""Units of the GCSE practice (uk/gcse): groups of this site's England units (Years 7–12) as sources."""

GOV = "https://www.gov.uk/government/publications/"
SECT = {
    "mathematics": ("Mathematics", GOV + "gcse-mathematics-subject-content-and-assessment-objectives",
                    "practice in the style of GCSE Mathematics papers, Foundation and Higher tiers, DfE subject content"),
    "biology": ("Biology", GOV + "gcse-single-science",
                "practice in the style of GCSE Biology and Combined Science papers, DfE subject content"),
    "chemistry": ("Chemistry", GOV + "gcse-single-science",
                  "practice in the style of GCSE Chemistry and Combined Science papers, DfE subject content"),
    "physics": ("Physics", GOV + "gcse-single-science",
                "practice in the style of GCSE Physics and Combined Science papers, DfE subject content"),
    "english-language": ("English Language", GOV + "gcse-english-language-and-gcse-english-literature-new-content",
                         "practice in the style of GCSE English Language papers, DfE subject content and assessment objectives"),
    "computer-science": ("Computer Science", GOV + "gcse-computer-science",
                         "practice in the style of GCSE Computer Science papers, DfE subject content"),
}
ORDER = ["mathematics", "biology", "chemistry", "physics", "english-language", "computer-science"]
BODY_FIX = [(r"\bYear (?:7|8|9|1[0-3])\b", "GCSE"), (r"\b[Kk]ey [Ss]tage (?:3|4)\b", "GCSE"), (r"\bKS[34]\b", "GCSE"),
            (r"\bA level\b", "advanced")]


def U(slug, dom, title, kb, ks, std, src, short=None, own=None):
    return dict(slug=slug, dom=dom, title=title, short=short or title, kb=kb, ks=ks, std=std, src=src, own=own)


def S(subj, y, *slugs):
    return [(subj, "year-%d" % y, s) for s in slugs]


def M(y, *s):
    return S("maths", y, *s)


def C(y, *s):
    return S("science", y, *s)


def E(y, *s):
    return S("english", y, *s)


def P(y, *s):
    return S("computing", y, *s)


NUM, ALG, RAT, GEO, PRO, STA = "Number", "Algebra", "Ratio, proportion and rates of change", "Geometry and measures", "Probability", "Statistics"


def mathematics():
    return [
        U("number-and-calculation", NUM, "Number and Calculation", "BIDMAS: brackets and powers first", "Use the order of operations, negative numbers, factors, primes, HCF and LCM, powers and roots.",
          "Structure and calculation: order of operations, negative numbers, factors, multiples, primes, powers and roots.",
          M(7, "order-of-operations", "negative-numbers", "place-value-and-ordering", "factors-multiples-and-primes", "powers-and-roots")),
        U("fractions-decimals-and-percentages", NUM, "Fractions, Decimals and Percentages", "Multiplier = 1 ± percentage ÷ 100", "Convert between fractions, decimals and percentages; use multipliers for percentage change and reverse percentages.",
          "Fractions, decimals and percentages, percentage change and simple and compound interest.",
          M(7, "fractions-decimals-and-percentages", "adding-and-subtracting-fractions", "multiplying-and-dividing-fractions", "percentages-of-amounts") + M(8, "percentage-change-and-interest")),
        U("indices-standard-form-and-surds", NUM, "Indices, Standard Form and Surds", "a⁻ⁿ = 1 ÷ aⁿ and a^(1/n) = ⁿ√a", "Use the laws of indices, write numbers in standard form and simplify and rationalise surds.",
          "Indices (including negative and fractional), standard form and surds.",
          M(8, "indices", "standard-form") + M(10, "indices", "standard-form", "surds")),
        U("rounding-estimation-and-bounds", NUM, "Rounding, Estimation and Bounds", "Bounds: half a unit either side", "Round to decimal places and significant figures, estimate by rounding to 1 s.f., and use error intervals and bounds.",
          "Approximation, estimation, error intervals and upper and lower bounds.",
          M(7, "rounding-and-estimation") + M(9, "rounding-and-error-intervals")),
        U("expressions-and-formulae", ALG, "Expressions and Formulae", "Expand, then collect like terms", "Simplify, substitute, expand and factorise expressions, rearrange formulae and simplify algebraic fractions.",
          "Algebraic notation, substitution, expanding and factorising, changing the subject and algebraic fractions.",
          M(7, "simplifying-expressions", "algebraic-notation-and-substitution") + M(8, "expanding-and-factorising", "changing-the-subject-of-a-formula") + M(10, "algebraic-fractions")),
        U("linear-equations-and-inequalities", ALG, "Linear Equations and Inequalities", "Do the same to both sides", "Solve linear equations, including fractions and unknowns on both sides; reverse an inequality when you multiply or divide by a negative.",
          "Linear equations and inequalities, and equations with algebraic fractions.",
          M(7, "solving-equations") + M(8, "equations-with-unknowns-on-both-sides", "inequalities") + M(10, "inequalities", "equations-with-algebraic-fractions")),
        U("quadratics-and-simultaneous-equations", ALG, "Quadratics and Simultaneous Equations", "x = (−b ± √(b² − 4ac)) ÷ 2a", "Factorise and solve quadratics, complete the square, use the formula, and solve simultaneous equations by elimination or substitution.",
          "Quadratic expressions and equations, and simultaneous linear equations.",
          M(9, "expanding-and-factorising-quadratics", "simultaneous-equations") + M(10, "solving-quadratic-equations", "quadratic-equations-in-context")),
        U("straight-line-and-real-life-graphs", ALG, "Straight-Line and Real-Life Graphs", "y = mx + c: m is the gradient", "Find gradients and intercepts, parallel and perpendicular lines, and read distance–time, velocity–time and conversion graphs.",
          "Coordinates, straight-line graphs, real-life graphs and gradients as rates of change.",
          M(7, "coordinates-and-straight-line-graphs") + M(8, "linear-graphs") + M(9, "real-life-graphs") + M(10, "coordinate-geometry") + M(11, "velocity-time-graphs")),
        U("non-linear-graphs", ALG, "Quadratic, Cubic and Other Graphs", "Turning point from the completed square", "Recognise quadratic, cubic, reciprocal and exponential graphs, find roots and turning points, transform graphs and use the equation of a circle.",
          "Graphs of quadratic, cubic, reciprocal and exponential functions, transformations of graphs and the equation of a circle.",
          M(9, "quadratic-graphs") + M(10, "quadratic-graphs-and-turning-points", "cubic-reciprocal-and-exponential-graphs") + M(11, "transformations-of-graphs", "equation-of-a-circle")),
        U("sequences-functions-and-proof", ALG, "Sequences, Functions and Proof", "Linear nth term: difference × n + adjustment", "Find nth terms of linear, quadratic and geometric sequences, use composite and inverse functions, iteration and algebraic proof.",
          "Sequences, functions, iteration and algebraic proof.",
          M(7, "sequences") + M(9, "arithmetic-and-geometric-sequences") + M(11, "sequences", "composite-and-inverse-functions", "iteration", "algebraic-proof")),
        U("ratio-proportion-and-rates", RAT, "Ratio, Proportion and Rates", "Share in a ratio: find one part first", "Share in a ratio, compare best buys, use direct and inverse proportion, speed, density and growth and decay.",
          "Ratio, proportion, compound units, direct and inverse proportion, and growth and decay.",
          M(7, "ratio-and-proportion") + M(8, "direct-and-inverse-proportion", "speed-distance-and-time") + M(9, "ratio-problems-and-best-buys", "compound-interest-and-growth") + M(10, "direct-and-inverse-proportion") + M(11, "exponential-growth-and-decay")),
        U("angles-polygons-and-constructions", GEO, "Angles, Polygons, Bearings and Loci", "Exterior angles of a polygon add to 360°", "Use angle facts, parallel lines and polygon angle sums, three-figure bearings, scale drawings, loci, plans and elevations.",
          "Angles, polygons, bearings, scale drawings, constructions and loci, plans and elevations.",
          M(7, "angles") + M(8, "angles-in-parallel-lines-and-polygons", "units-and-scale-drawings") + M(9, "bearings-and-loci", "plans-and-elevations")),
        U("area-perimeter-and-volume", GEO, "Area, Perimeter and Volume", "Arc = θ/360 × 2πr, sector = θ/360 × πr²", "Find areas and perimeters, circles, arcs and sectors, and the volume and surface area of prisms, cylinders, cones and spheres.",
          "Perimeter, area, circles, arcs and sectors, surface area and volume.",
          M(7, "perimeter-and-area") + M(8, "circles", "volume-and-surface-area-of-prisms") + M(9, "arcs-and-sectors", "volume-of-cylinders-cones-and-spheres")),
        U("pythagoras-and-trigonometry", GEO, "Pythagoras and Trigonometry", "SOH CAH TOA, then the sine and cosine rules", "Use Pythagoras’ theorem and trigonometric ratios, the sine and cosine rules, ½ab sin C, angles of elevation and 3D problems.",
          "Pythagoras’ theorem, trigonometry in right-angled triangles, the sine and cosine rules and 3D trigonometry.",
          M(9, "pythagoras-theorem", "trigonometry") + M(10, "sine-and-cosine-rules", "bearings-and-angles-of-elevation") + M(11, "trigonometry-in-3d")),
        U("transformations-similarity-and-congruence", GEO, "Transformations, Similarity and Congruence", "Area scale factor = k², volume = k³", "Describe transformations fully, prove triangles congruent (SSS, SAS, ASA, RHS) and use similar shapes, lengths, areas and volumes.",
          "Transformations, congruence and similarity, and areas and volumes of similar shapes.",
          M(8, "transformations") + M(9, "similarity-and-congruence") + M(10, "congruent-and-similar-triangles", "area-and-volume-of-similar-shapes")),
        U("circle-theorems-and-vectors", GEO, "Circle Theorems and Vectors", "Angle at the centre = 2 × angle at the circumference", "Use the circle theorems, chords and tangents, add and subtract column vectors and use vectors to prove geometric results.",
          "Circle theorems, chords and tangents, vectors and vector proof.",
          M(11, "circle-theorems", "chords-and-tangents", "vectors", "vector-proof")),
        U("probability", PRO, "Probability", "And: multiply. Or (exclusive): add", "Find probabilities, relative frequency and expected results, use sample spaces, tree diagrams, Venn diagrams and set notation.",
          "Probability, combined events, tree diagrams, Venn diagrams and conditional probability.",
          M(7, "probability") + M(8, "probability-of-combined-events") + M(10, "probability-tree-diagrams") + M(11, "venn-diagrams-and-set-notation")),
        U("statistics", STA, "Statistics", "Frequency density = frequency ÷ class width", "Find averages from tables, draw and read charts, scatter graphs, cumulative frequency, box plots and histograms.",
          "Averages and spread, charts, scatter graphs and correlation, cumulative frequency, box plots and histograms.",
          M(7, "averages-and-range") + M(8, "frequency-tables-and-charts") + M(9, "scatter-graphs-and-correlation") + M(11, "cumulative-frequency-and-box-plots", "histograms")),
    ]


B1, B2, B3, B4, B5, B6, B7 = ("Cell biology", "Organisation", "Infection and response", "Bioenergetics", "Homeostasis and response",
                              "Inheritance, variation and evolution", "Ecology")


def biology():
    return [
        U("cell-biology", B1, "Cell Biology", "Diffusion, osmosis, active transport", "Know cell structures and their jobs, microscopy and magnification, mitosis, stem cells and how substances move in and out of cells.",
          "Cell structure, microscopy, cell division, stem cells and transport in cells.",
          C(10, "cell-structure-and-transport", "cell-division") + C(7, "cells", "specialised-cells-and-organisation")),
        U("organisation", B2, "Organisation", "Enzymes are specific: lock and key", "Know the digestive system and enzymes, the heart, blood and blood vessels, the lungs, and transport in plants.",
          "Principles of organisation, the human digestive system, the heart and blood vessels, and plant tissues and transport.",
          C(10, "organisation-and-enzymes") + C(8, "food-and-digestion", "breathing-and-gas-exchange") + C(12, "exchange-and-transport")),
        U("infection-and-response", B3, "Infection and Response", "Vaccines make memory cells", "Know how bacteria, viruses, fungi and protists cause disease, how the body defends itself, vaccines, antibiotics and drug testing.",
          "Communicable diseases, the human defence systems, vaccination, antibiotics and drug development.",
          C(10, "infection-and-response") + C(9, "health-and-drugs") + C(12, "cells-and-the-immune-system")),
        U("bioenergetics", B4, "Bioenergetics", "Photosynthesis is endothermic", "Know the equations for photosynthesis and respiration, limiting factors, aerobic and anaerobic respiration and metabolism.",
          "Photosynthesis, limiting factors, aerobic and anaerobic respiration and metabolism.",
          C(11, "photosynthesis-and-respiration") + C(8, "photosynthesis", "respiration")),
        U("homeostasis-and-response", B5, "Homeostasis and Response", "Receptor → coordinator → effector", "Know the nervous system and reflexes, hormones, blood glucose and diabetes, reproductive hormones and negative feedback.",
          "Homeostasis, the nervous system, the endocrine system, control of blood glucose and hormones in reproduction.",
          C(11, "homeostasis-and-hormones") + C(9, "health-and-drugs") + C(7, "human-reproduction") + S("science", 13, "response-and-homeostasis")),
        U("inheritance-variation-and-evolution", B6, "Inheritance, Variation and Evolution", "Punnett square: alleles from each parent", "Know DNA and genes, meiosis, genetic crosses and inheritance, variation, natural selection, evolution and classification.",
          "Reproduction, inheritance, variation, evolution, genetic engineering and classification.",
          C(11, "genetics-and-evolution") + C(9, "inheritance-and-dna", "variation-and-evolution") + C(12, "genetic-information-and-variation")),
        U("ecology", B7, "Ecology", "Only about 10% of energy passes up", "Know communities, abiotic and biotic factors, adaptations, food chains, the carbon and water cycles, biodiversity and sampling.",
          "Adaptations, interdependence and competition, organisation of an ecosystem, biodiversity and the effect of human activities.",
          C(11, "ecology") + C(8, "ecosystems-and-food-webs") + C(7, "plant-reproduction")),
    ]


C1, C2, C3, C4, C5, C6, C7, C8 = ("Atomic structure and the periodic table", "Bonding, structure and properties of matter", "Quantitative chemistry",
                                  "Chemical changes", "Energy changes", "The rate and extent of chemical change", "Organic chemistry",
                                  "Chemical analysis, the atmosphere and using resources")


def chemistry():
    return [
        U("atomic-structure-and-the-periodic-table", C1, "Atomic Structure and the Periodic Table", "Protons = atomic number", "Know protons, neutrons and electrons, isotopes, electron arrangement, the history of the atom and the groups of the periodic table.",
          "Atoms, elements and compounds, mixtures, the model of the atom, isotopes and the periodic table.",
          C(10, "atomic-structure-and-the-periodic-table") + C(8, "periodic-table") + C(7, "elements-atoms-and-compounds", "mixtures-and-separation")),
        U("bonding-structure-and-properties", C2, "Bonding, Structure and Properties", "Giant structures have high melting points", "Know ionic, covalent and metallic bonding, the properties of each structure, states of matter, polymers and carbon allotropes.",
          "Ionic, covalent and metallic bonding, how bonding and structure are related to properties, and structures of carbon.",
          C(10, "bonding-and-structure") + C(9, "materials") + C(7, "particles-and-states-of-matter")),
        U("quantitative-chemistry", C3, "Quantitative Chemistry", "Moles = mass ÷ Mr", "Find relative formula masses, moles, reacting masses, concentrations, limiting reactants, yield and atom economy.",
          "Conservation of mass, relative formula mass, moles, reacting masses, concentration, yield and atom economy.",
          C(10, "quantitative-chemistry") + C(12, "atomic-structure-and-amount-of-substance")),
        U("chemical-changes", C4, "Chemical Changes", "Oxidation is loss of electrons", "Know the reactivity series, extracting metals, acids and alkalis, salts, pH and neutralisation, and electrolysis.",
          "Reactivity of metals, reactions of acids, pH and neutralisation, strong and weak acids, and electrolysis.",
          C(10, "chemical-changes") + C(9, "reactivity-and-extraction") + C(7, "acids-and-alkalis") + C(8, "metals-and-non-metals")),
        U("energy-changes", C5, "Energy Changes", "Exothermic: the surroundings warm up", "Know exothermic and endothermic reactions, reaction profiles, bond energies, and chemical cells and fuel cells.",
          "Exothermic and endothermic reactions, reaction profiles, bond energies, chemical cells and fuel cells.",
          C(10, "energy-changes") + C(9, "exothermic-and-endothermic-reactions") + C(8, "chemical-reactions") + C(12, "bonding-and-energetics")),
        U("rates-and-equilibrium", C6, "Rates of Reaction and Equilibrium", "More collisions per second, faster reaction", "Calculate rates, explain the effect of temperature, concentration, surface area and catalysts, and use Le Chatelier’s principle.",
          "Rate of reaction, factors which affect the rate, collision theory, catalysts, reversible reactions and dynamic equilibrium.",
          C(11, "rates-and-equilibrium") + C(12, "kinetics-and-equilibria")),
        U("organic-chemistry", C7, "Organic Chemistry", "Alkanes CₙH₂ₙ₊₂, alkenes CₙH₂ₙ", "Know crude oil and fractional distillation, alkanes and alkenes, cracking, alcohols, carboxylic acids and polymers.",
          "Carbon compounds as fuels and feedstock, crude oil, hydrocarbons, cracking, alkenes, alcohols, carboxylic acids and polymers.",
          C(11, "organic-chemistry") + C(12, "organic-chemistry-alkanes-alkenes-and-alcohols"), own="organic"),
        U("chemical-analysis-atmosphere-and-resources", C8, "Analysis, the Atmosphere and Resources", "Rf = spot distance ÷ solvent distance", "Know pure substances and formulations, chromatography, gas and ion tests, the atmosphere, greenhouse gases, water treatment and life cycle assessment.",
          "Chemical analysis, the composition and evolution of the atmosphere, climate change, and using the earth’s resources.",
          C(11, "chemical-analysis", "chemistry-of-the-atmosphere", "using-resources") + C(8, "the-atmosphere-and-climate", "rocks-and-the-rock-cycle")),
    ]


P1, P2, P3, P4, P5, P6, P7, P8 = ("Energy", "Electricity", "Particle model of matter", "Atomic structure", "Forces", "Waves",
                                  "Magnetism and electromagnetism", "Space physics")


def physics():
    return [
        U("energy", P1, "Energy", "Eₖ = ½mv², Eₚ = mgh", "Calculate kinetic, gravitational and elastic energy, work, power and efficiency, and know energy stores, transfers and resources.",
          "Energy stores and systems, changes in energy, power, conservation and dissipation of energy, and national and global energy resources.",
          C(10, "energy") + C(8, "energy-and-power") + C(9, "thermal-energy")),
        U("electricity", P2, "Electricity", "V = IR and P = IV", "Use V = IR, P = IV, P = I²R, E = Pt and Q = It, series and parallel circuits, mains electricity and static.",
          "Current, potential difference and resistance, series and parallel circuits, domestic uses and safety, energy transfers and the National Grid.",
          C(10, "electricity") + C(8, "electricity") + C(12, "electricity")),
        U("particle-model-of-matter", P3, "Particle Model of Matter", "Density = mass ÷ volume", "Use density, specific heat capacity and specific latent heat, explain changes of state, internal energy and gas pressure.",
          "Changes of state and the particle model, internal energy, specific heat capacity, specific latent heat and particle model and pressure.",
          C(10, "particle-model-and-density") + C(7, "particles-and-states-of-matter") + C(9, "pressure", "thermal-energy")),
        U("atomic-structure-and-radioactivity", P4, "Atomic Structure and Radioactivity", "Half-life: the activity halves", "Know the model of the atom, isotopes, alpha, beta and gamma radiation, nuclear equations, half-life and fission and fusion.",
          "Atoms and isotopes, radioactive decay and nuclear radiation, half-lives, hazards and uses of radiation, nuclear fission and fusion.",
          C(10, "atomic-structure-and-radioactivity") + C(12, "particles-and-quantum-phenomena")),
        U("forces-and-motion", P5, "Forces and Motion", "F = ma and W = mg", "Use resultant forces, Newton’s laws, speed, velocity and acceleration, motion graphs, stopping distances, moments, pressure and momentum.",
          "Forces and their interactions, work done, moments, pressure, describing motion, Newton’s laws, stopping distance and momentum.",
          C(11, "forces-and-motion") + C(9, "speed-and-motion", "work-and-moments", "pressure") + C(7, "forces") + C(12, "mechanics-and-materials")),
        U("waves", P6, "Waves", "v = fλ", "Know transverse and longitudinal waves, wave speed, reflection and refraction, sound, the electromagnetic spectrum and lenses.",
          "Waves in air, fluids and solids, electromagnetic waves, lenses, black body radiation and the uses and dangers of radiation.",
          C(11, "waves-and-the-electromagnetic-spectrum") + C(9, "waves") + C(7, "sound", "light") + C(12, "waves-and-optics")),
        U("magnetism-and-electromagnetism", P7, "Magnetism and Electromagnetism", "F = BIl and Fleming’s left-hand rule", "Know magnetic fields, electromagnets, the motor effect, induced potential, generators and transformers.",
          "Permanent and induced magnetism, magnetic forces and fields, the motor effect, induced potential, transformers and the National Grid.",
          C(11, "magnetism-and-electromagnetism") + C(8, "magnetism-and-electromagnets") + C(10, "electricity")),
        U("space-physics", P8, "Space Physics", "Gravity provides the centripetal force", "Know the solar system, the life cycle of stars, orbital motion, satellites, red-shift and the Big Bang.",
          "Our solar system, the life cycle of a star, orbital motion, natural and artificial satellites, and red-shift.",
          C(9, "gravity-and-space") + C(7, "space") + C(11, "waves-and-the-electromagnetic-spectrum", "forces-and-motion")),
    ]


L1, L2, L3, L4, L5 = "Reading: language", "Reading: structure", "Reading: evaluation and comparison", "Writing: content and organisation", "Writing: technical accuracy"


def english():
    return [
        U("language-analysis", L1, "Language Analysis", "Name the method, quote it, explain its effect", "Identify similes, metaphors, personification, imagery and word classes, and explain the connotations and effect of words.",
          "Explain, comment on and analyse how writers use language to achieve effects (AO2).",
          E(7, "figurative-language", "types-of-noun") + E(9, "poetic-devices", "advanced-literary-devices") + E(10, "connotations", "sensory-description")),
        U("structure-analysis", L2, "Structure Analysis", "Beginning, shift, ending: why there?", "Explain how a writer orders a text: openings, shifts in focus, flashbacks, cyclical structures, perspective and endings.",
          "Analyse how writers use structure to achieve effects (AO2).",
          E(10, "narrative-structure") + E(11, "structural-shifts") + E(8, "structural-devices", "characterisation") + E(7, "narrative-perspective", "poetic-forms")),
        U("viewpoints-tone-and-comparison", L3, "Viewpoints, Tone and Comparison", "Tone shows the writer’s attitude", "Identify a writer’s attitude and tone, compare writers’ viewpoints and evaluate how persuasive techniques work.",
          "Evaluate texts critically (AO4) and compare writers’ ideas and perspectives (AO3).",
          E(11, "writers-attitude-and-tone", "comparing-writers") + E(8, "tone-and-mood", "persuasive-techniques") + E(9, "rhetorical-devices", "genre-conventions")),
        U("non-fiction-and-persuasive-writing", L4, "Non-Fiction and Persuasive Writing", "Audience, purpose, form", "Match form, purpose and audience in articles, letters, speeches and leaflets; structure an argument with discourse markers.",
          "Communicate clearly and effectively, selecting and adapting tone, style and register for different forms, purposes and audiences (AO5).",
          E(10, "forms-of-non-fiction-writing") + E(9, "argument-structure") + E(7, "purpose-and-text-types", "formal-and-informal-language", "discourse-markers") + E(11, "spoken-language-features")),
        U("vocabulary-and-nineteenth-century-texts", L1, "Vocabulary and 19th-Century Texts", "Work out a word from its root and context", "Understand older vocabulary, Greek and Latin roots, Shakespeare’s language and words that are commonly confused or misused.",
          "Read and understand a range of texts, including 19th-century texts; use a range of vocabulary (AO1, AO6).",
          E(11, "nineteenth-century-vocabulary") + E(7, "greek-and-latin-roots") + E(8, "shakespeares-language", "commonly-confused-words") + E(9, "commonly-misused-words")),
        U("sentences-and-punctuation", L5, "Sentences and Punctuation", "A semi-colon joins two full sentences", "Use simple, compound and complex sentences, clauses and phrases, varied openers, and colons, semi-colons, dashes and commas.",
          "Use a range of sentence structures for clarity, purpose and effect, with accurate punctuation (AO6).",
          E(7, "simple-compound-and-complex-sentences") + E(8, "sentence-functions", "sentence-openers") + E(9, "punctuation-for-effect", "phrases-and-clauses")),
        U("spelling-and-proofreading", L5, "Spelling and Proofreading", "Check homophones, apostrophes and tense", "Spell commonly misspelt words, choose the right homophone, and find and correct errors in a piece of writing.",
          "Use accurate spelling, punctuation and grammar (AO6).",
          E(10, "spelling-for-gcse", "assessment-objectives") + E(11, "proofreading-and-accuracy") + E(8, "commonly-confused-words") + E(6, "homophones-and-tricky-spellings", "apostrophes") + E(5, "statutory-spelling-words")),
    ]


K1, K2, K3, K4, K5 = "Computer systems", "Data representation", "Networks and security", "Algorithms", "Programming"


def computer_science():
    return [
        U("systems-architecture-and-memory", K1, "Systems Architecture, Memory and Storage", "Fetch → decode → execute", "Know the CPU and its registers, the fetch-execute cycle, factors affecting performance, RAM, ROM, virtual memory and storage.",
          "Systems architecture, memory and secondary storage.",
          P(10, "systems-architecture", "memory-and-storage") + P(9, "the-cpu-and-memory") + P(7, "hardware-and-software") + P(12, "processors-and-architecture"), own="architecture:450"),
        U("data-representation", K2, "Data Representation", "1 byte = 8 bits; 1 KB = 1000 bytes", "Convert between binary, denary and hexadecimal, add binary numbers and shift, and work out the size of text, images and sound files.",
          "Units, numbers, characters, images, sound and compression.",
          P(10, "units-binary-and-hexadecimal", "binary-addition-and-shifts", "characters-images-and-sound", "compression") + P(9, "text-units-and-compression")),
        U("networks-and-security", K3, "Networks, Protocols and Security", "TCP/IP: four layers", "Know LANs and WANs, topologies, wired and wireless, protocols and layers, threats such as malware and phishing and how to prevent them.",
          "Computer networks, connections and protocols, and network security.",
          P(10, "networks-and-topologies", "protocols-and-layers", "network-security") + P(8, "cyber-security") + P(9, "networks-and-protocols")),
        U("systems-software-and-impacts", K1, "Systems Software and Impacts of Technology", "The OS manages memory, users and files", "Know what an operating system and utility software do, and the ethical, legal, cultural and environmental impacts of technology.",
          "Systems software and the ethical, legal, cultural and environmental impacts of digital technology.",
          P(10, "systems-software", "ethical-legal-and-environmental-impacts") + P(9, "ethical-legal-and-environmental-issues", "encryption") + P(12, "operating-systems", "legal-moral-and-ethical-issues") + P(7, "online-safety-and-digital-citizenship"),
          short="Systems Software and Impacts"),
        U("algorithms", K4, "Algorithms", "Binary search needs a sorted list", "Use abstraction and decomposition, read flowcharts and pseudocode, and trace linear and binary search, bubble, merge and insertion sort.",
          "Computational thinking, designing, creating and refining algorithms, and searching and sorting algorithms.",
          P(11, "computational-thinking-and-algorithms", "searching-and-sorting-algorithms") + P(8, "searching-algorithms", "sorting-algorithms") + P(7, "algorithms-and-flowcharts")),
        U("programming-fundamentals", K5, "Programming Fundamentals", "Sequence, selection and iteration", "Use variables, data types, operators, selection, loops, string handling, arrays, files, records and SQL, subprograms and random numbers.",
          "Programming fundamentals, data types, additional programming techniques.",
          P(11, "programming-fundamentals", "data-types-and-string-handling", "arrays-and-file-handling", "subprograms-and-random-numbers", "sql-and-records")),
        U("robust-programs-and-boolean-logic", K5, "Robust Programs, Boolean Logic and Languages", "AND: both true. OR: at least one", "Validate inputs, test with normal, boundary and erroneous data, trace programs, draw truth tables and know translators and IDEs.",
          "Producing robust programs, Boolean logic, and programming languages and integrated development environments.",
          P(11, "producing-robust-programs", "trace-tables-and-pseudocode", "boolean-logic", "programming-languages-and-ides") + P(8, "boolean-logic-and-logic-gates")),
    ]


def units(sect):
    return {"mathematics": mathematics, "biology": biology, "chemistry": chemistry, "physics": physics,
            "english-language": english, "computer-science": computer_science}[sect]()
