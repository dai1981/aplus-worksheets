# -*- coding: utf-8 -*-
"""Units of the WAEC (WASSCE) and JAMB (UTME) practice: groups of the NG SSS units (sources) or live makers (English)."""

SECT = {"waec": {"mathematics": "Mathematics", "english-language": "English Language", "biology": "Biology", "chemistry": "Chemistry", "physics": "Physics"},
        "jamb": {"use-of-english": "Use of English", "mathematics": "Mathematics", "physics": "Physics", "chemistry": "Chemistry", "biology": "Biology"}}
ORDER = {"waec": ["mathematics", "english-language", "biology", "chemistry", "physics"],
         "jamb": ["use-of-english", "mathematics", "physics", "chemistry", "biology"]}


def U(slug, dom, title, kb, ks, std, src, short=None, **kw):
    d = dict(slug=slug, dom=dom, title=title, short=short or title, kb=kb, ks=ks, std=std, src=src)
    d.update(kw)
    return d


def m(g, *sorts):
    return [("m", "sss-%d" % g, s) for s in sorts]


def s(g, *slugs):
    return [("s", g if isinstance(g, str) else "sss-%d" % g, x) for x in slugs]


NUM, ALG, GEO, MEN, TRI, STA, CAL, VEC = ("Number and Numeration", "Algebraic Processes", "Geometry", "Mensuration", "Trigonometry",
                                         "Statistics and Probability", "Introductory Calculus", "Vectors and Transformation")


def maths(exam):
    if exam == "waec":
        return [
            U("number-bases-and-modular-arithmetic", NUM, "Number Bases and Modular Arithmetic", "Convert through base ten", "Change to base ten first, then to the new base; in modular arithmetic keep the remainder.",
              "Number bases: conversion and operations; modular arithmetic.", m(1, 1, 2)),
            U("indices-logarithms-and-surds", NUM, "Indices, Logarithms and Surds", "Same base: add or subtract the powers", "Use the laws of indices and logarithms; simplify surds by taking out square factors and rationalise denominators.",
              "Indices, standard form, logarithms and surds.", m(1, 3, 4) + m(3, 1)),
            U("sets-and-logical-reasoning", NUM, "Sets and Logical Reasoning", "Fill a Venn diagram from the middle", "Start with the intersection, then fill each set; for logic, check every case of the statement.",
              "Sets, Venn diagrams and logical reasoning.", m(1, 5, 6)),
            U("approximation-and-sequences", NUM, "Approximation and Sequences", "Tₙ = a + (n − 1)d or arⁿ⁻¹", "Round correctly to decimal places or significant figures; use the AP and GP formulas for terms and sums.",
              "Approximation, percentage error, arithmetic and geometric progressions.", m(2, 1, 2)),
            U("quadratic-equations", ALG, "Quadratic Equations", "Factorise, complete the square or use the formula", "x = (−b ± √(b² − 4ac)) ÷ 2a; solve simultaneous linear and quadratic equations by substitution.",
              "Quadratic equations, completing the square, the quadratic formula and simultaneous equations.", m(1, 7) + m(2, 3, 4)),
            U("inequalities-and-algebraic-fractions", ALG, "Inequalities and Algebraic Fractions", "Dividing by a negative flips the sign", "Solve inequalities like equations but reverse the sign when you multiply or divide by a negative; factorise before simplifying fractions.",
              "Linear inequalities and algebraic fractions.", m(2, 5, 6)),
            U("graphs-and-coordinate-geometry", ALG, "Graphs and Coordinate Geometry", "Gradient = rise ÷ run", "Read roots and turning points from graphs; use the distance, midpoint and gradient formulas.",
              "Graphs of quadratic functions and coordinate geometry of straight lines.", m(2, 7) + m(3, 3)),
            U("mensuration", MEN, "Mensuration", "Area in square units, volume in cubic units", "Use the right formula for each plane shape and solid; arcs and sectors use θ/360 of the circle.",
              "Lengths and areas of plane shapes, surface areas and volumes of solids.", m(1, 8, 9)),
            U("trigonometry", TRI, "Trigonometry", "SOH CAH TOA, then the sine and cosine rules", "Use right-angled triangle ratios for heights and distances, and the sine or cosine rule for other triangles.",
              "Trigonometric ratios, angles of elevation and depression, the sine and cosine rules and trigonometric graphs.", m(1, 10, 11) + m(2, 10, 11)),
            U("bearings-and-longitude-and-latitude", MEN, "Bearings, Longitude and Latitude", "Bearings: clockwise from north, three figures", "Draw a sketch with a north line at each point; on the earth use arcs of circles of latitude and longitude.",
              "Bearings, distances and longitude and latitude.", m(1, 12) + m(2, 12) + m(3, 7)),
            U("circle-geometry", GEO, "Circle Geometry", "Angle at the centre = 2 × angle at the circumference", "Use the circle theorems for angles, chords and tangents; a tangent is perpendicular to the radius.",
              "Circle theorems, chords and tangents.", m(2, 8, 9)),
            U("statistics", STA, "Statistics", "Mean, median, mode, then the spread", "Find averages from tables and grouped data; use cumulative frequency for quartiles and the standard deviation for spread.",
              "Data presentation, measures of central tendency, cumulative frequency and measures of dispersion.", m(1, 13, 14) + m(2, 13, 14)),
            U("probability", STA, "Probability", "P = favourable ÷ total outcomes", "Multiply for ‘and’ (independent events), add for ‘or’ (mutually exclusive events); count with permutations and combinations.",
              "Probability, combined events, permutations and combinations.", m(1, 15) + m(2, 15) + m(3, 11)),
            U("vectors-and-transformations", VEC, "Vectors and Transformations", "Add vectors component by component", "Use column vectors for translations; know how reflections, rotations and enlargements move points.",
              "Vectors in a plane and transformations.", m(3, 8, 9)),
            U("commercial-arithmetic-and-matrices", NUM, "Commercial Arithmetic and Matrices", "Interest, profit and loss as percentages", "Work out simple and compound interest, profit, loss and discount; multiply and find determinants of 2 × 2 matrices.",
              "Commercial arithmetic, matrices and determinants.", m(3, 10, 2)),
        ]
    return [
        U("number-bases-sets-and-logic", NUM, "Number Bases, Sets and Logic", "Convert through base ten", "Change to base ten first; fill Venn diagrams from the intersection outwards.",
          "Number bases, modular arithmetic, sets and logical reasoning.", m(1, 1, 2, 5, 6)),
        U("indices-logarithms-and-surds", NUM, "Indices, Logarithms and Surds", "Same base: add or subtract the powers", "Use the laws of indices and logarithms; rationalise denominators of surds.",
          "Indices, standard form, logarithms and surds.", m(1, 3, 4) + m(3, 1)),
        U("sequences-and-approximation", NUM, "Sequences and Approximation", "Tₙ = a + (n − 1)d or arⁿ⁻¹", "Use AP and GP formulas for terms and sums; round correctly and find percentage error.",
          "Approximation, percentage error, arithmetic and geometric progressions.", m(2, 1, 2)),
        U("equations-and-inequalities", ALG, "Equations and Inequalities", "Solve, then check in the original", "Solve quadratic and simultaneous equations; reverse an inequality when multiplying by a negative.",
          "Quadratic and simultaneous equations, inequalities and algebraic fractions.", m(1, 7) + m(2, 3, 4, 5, 6)),
        U("matrices-and-determinants", ALG, "Matrices and Determinants", "Row × column for matrix products", "Multiply matrices row by column; for [a b; c d] the determinant is ad − bc.",
          "Matrices and determinants.", m(3, 2) + m(3, 10)),
        U("coordinate-geometry-and-graphs", ALG, "Coordinate Geometry and Graphs", "Gradient = rise ÷ run", "Use the distance, midpoint and gradient formulas; read roots and turning points from graphs.",
          "Coordinate geometry and graphs of quadratic functions.", m(3, 3) + m(2, 7)),
        U("mensuration", MEN, "Mensuration", "Area in square units, volume in cubic units", "Use the right formula for each plane shape and solid; arcs and sectors use θ/360 of the circle.",
          "Lengths, areas, surface areas and volumes.", m(1, 8, 9)),
        U("trigonometry-and-bearings", TRI, "Trigonometry and Bearings", "SOH CAH TOA and three-figure bearings", "Use trigonometric ratios, the sine and cosine rules and bearings measured clockwise from north.",
          "Trigonometric ratios, angles of elevation, the sine and cosine rules, trigonometric graphs and bearings.", m(1, 10, 11, 12) + m(2, 10, 11, 12)),
        U("circle-geometry", GEO, "Circle Geometry", "Angle at the centre = 2 × angle at the circumference", "Use the circle theorems for angles, chords and tangents.",
          "Circle theorems, chords and tangents.", m(2, 8, 9)),
        U("differentiation", CAL, "Differentiation", "d/dx(xⁿ) = nxⁿ⁻¹", "Differentiate term by term; set dy/dx = 0 for turning points and use the second derivative to classify them.",
          "Differentiation and its applications.", m(3, 4, 5)),
        U("integration", CAL, "Integration", "∫xⁿ dx = xⁿ⁺¹/(n + 1) + c", "Integrate term by term; use limits for definite integrals and areas under curves.",
          "Integration and definite integrals.", m(3, 6) + m(3, 5)),
        U("statistics", STA, "Statistics", "Mean, median, mode, then the spread", "Find averages from tables and grouped data; use cumulative frequency and the standard deviation.",
          "Data presentation, averages, cumulative frequency and dispersion.", m(1, 13, 14) + m(2, 13, 14)),
        U("probability-permutations-and-combinations", STA, "Probability, Permutations and Combinations", "ⁿPᵣ for order, ⁿCᵣ for choice", "Multiply for ‘and’, add for ‘or’; use permutations when order matters and combinations when it does not.",
          "Probability, permutations and combinations.", m(1, 15) + m(2, 15) + m(3, 11)),
        U("vectors-transformations-and-longitude", VEC, "Vectors, Transformations and Longitude", "Add vectors component by component", "Use column vectors, the effect of transformations, and arcs on the earth for longitude and latitude.",
          "Vectors, transformations, longitude and latitude.", m(3, 8, 9, 7)),
    ]


BIO, CHE, PHY = "Biology", "Chemistry", "Physics"


def biology(exam):
    return [
        U("classification-and-the-cell", "Variety of Organisms", "Classification and the Cell", "Cell → tissue → organ → system", "Know the kingdoms and their features, and the parts of plant and animal cells and their jobs.",
          "Classification of living things, the cell and its organelles.", s(1, "biodiversity-and-classification", "cells-the-basic-units-of-life")),
        U("nutrition-and-photosynthesis", "Nutrition", "Nutrition and Photosynthesis", "Light + CO₂ + water → glucose + oxygen", "Know what plants need for photosynthesis, the food classes and the human digestive system.",
          "Photosynthesis, food classes and animal nutrition.", s(1, "photosynthesis", "animal-nutrition")),
        U("transport-respiration-and-excretion", "Organisation of Life", "Transport, Respiration and Excretion", "Blood carries, lungs exchange, kidneys clean", "Know the heart and blood vessels, gaseous exchange, aerobic and anaerobic respiration and the kidney.",
          "Transport systems, gaseous exchange, cellular respiration and excretion.", s(2, "transport-systems-in-mammals", "gaseous-exchange", "cellular-respiration", "excretion-in-humans")),
        U("coordination-and-homeostasis", "Organisation of Life", "Coordination and Homeostasis", "Nerves are fast; hormones are slow", "Know the nervous system, the sense organs, the endocrine glands and how the body keeps its internal conditions steady.",
          "The nervous system, sense organs, endocrine system, homeostasis, organ systems and human reproduction.", s(3, "nervous-system-and-senses", "endocrine-system-and-homeostasis") + s("jss-2", "organ-systems-working-together") + s("jss-3", "human-reproduction")),
        U("ecology", "Ecology", "Ecology", "Energy flows; nutrients cycle", "Know food chains and webs, population growth, and how people affect the environment.",
          "Ecosystems, population ecology and human impact on the environment.", s(1, "biosphere-to-ecosystems") + s(2, "population-ecology") + s(3, "human-impact-on-the-environment")),
        U("genetics-and-evolution", "Heredity and Evolution", "Genetics and Evolution", "Mendel: 3 : 1 in a monohybrid cross", "Work out crosses with Punnett squares; know the evidence for evolution and natural selection.",
          "Genetics, inheritance and evolution.", s(3, "genetics-and-inheritance", "evolution")),
    ]


def chemistry(exam):
    return [
        U("matter-and-the-kinetic-theory", "Matter", "Matter and the Kinetic Theory", "Particles move faster when heated", "Know elements, compounds and mixtures, separation methods, the states of matter and the gas laws.",
          "Classification of matter, the kinetic theory and the gas laws.", s(1, "classification-of-matter", "states-of-matter-and-the-kinetic-molecular-theory") + s(2, "ideal-gases-and-thermal-properties")),
        U("atomic-structure-and-bonding", "Atomic Structure", "Atomic Structure, the Periodic Table and Bonding", "Protons decide the element", "Know protons, neutrons and electrons, electron configuration, periodic trends and ionic and covalent bonding.",
          "Atomic structure, the periodic table and chemical bonding.", s(1, "the-atom", "the-periodic-table", "chemical-bonding")),
        U("stoichiometry-and-energy-changes", "Chemical Reactions", "Stoichiometry and Energy Changes", "Moles = mass ÷ molar mass", "Use the mole to work out masses and volumes in reactions, and know exothermic and endothermic changes.",
          "The mole concept, chemical equations and energy changes.", s(2, "quantitative-aspects-of-chemical-change", "energy-and-chemical-change")),
        U("acids-bases-redox-and-electrochemistry", "Chemical Reactions", "Acids, Bases, Redox and Electrochemistry", "Oxidation is loss of electrons", "Know acids, bases, salts and pH, oxidation and reduction, cells and electrolysis.",
          "Acids, bases and salts, redox reactions and electrochemistry.", s(2, "acids-and-bases", "redox-reactions") + s(3, "electrochemical-reactions")),
        U("rates-equilibrium-and-organic-chemistry", "Chemical Reactions", "Rates, Equilibrium and Organic Chemistry", "Heat, concentration and catalysts speed up reactions", "Know what changes reaction rates, Le Chatelier’s principle, homologous series and functional groups.",
          "Rates of reaction, chemical equilibrium and organic chemistry.", s(3, "rate-and-extent-of-reaction", "chemical-equilibrium", "organic-molecules")),
        U("metals-and-the-environment", "Chemistry and Industry", "Metals, Mining and the Environment", "More reactive metals need electrolysis", "Know how metals are extracted, the uses of minerals, and how industry affects air, water and land.",
          "Extraction of metals, the lithosphere and mining, and chemistry and the environment.", s(3, "the-lithosphere-and-mining") + s(1, "classification-of-matter")),
    ]


def physics(exam):
    return [
        U("measurement-and-motion", "Mechanics", "Measurement and Motion", "Speed = distance ÷ time", "Use SI units and significant figures; apply the equations of motion and the rules for projectiles.",
          "Measurement, scalars and vectors, motion in a straight line and projectile motion.", s(1, "scientific-measurement", "vectors-scalars-and-motion-in-one-dimension") + s(2, "projectile-motion")),
        U("forces-energy-and-momentum", "Mechanics", "Forces, Energy and Momentum", "F = ma; momentum = mv", "Apply Newton’s laws, work, energy and power, and the conservation of momentum.",
          "Newton’s laws, work, energy, power, momentum and impulse.", s(1, "forces-and-newtons-laws", "energy-work-and-power") + s(2, "momentum-and-impulse")),
        U("heat-and-gases", "Thermal Physics", "Heat and Gases", "Q = mcΔθ", "Use specific heat capacity and latent heat, the gas laws and the kinetic theory.",
          "Heat, temperature, thermal properties and the gas laws.", s(1, "heat-and-thermodynamics") + s(2, "ideal-gases-and-thermal-properties")),
        U("waves-sound-and-light", "Waves", "Waves, Sound and Light", "v = fλ", "Know wave properties, sound, reflection and refraction, lenses and mirrors.",
          "Waves, sound and geometrical optics.", s(2, "transverse-pulses-and-waves", "sound", "geometrical-optics") + s(3, "optical-phenomena-and-properties-of-materials")),
        U("electricity", "Electricity and Magnetism", "Electricity", "V = IR", "Use Coulomb’s law and electric fields, Ohm’s law, series and parallel circuits and electrical power.",
          "Electrostatics, electric fields, current electricity and power.", s(3, "electrostatics-coulombs-law-and-electric-fields", "electric-circuits-ohms-law-and-power") + s("jss-3", "electric-circuits")),
        U("magnetism-and-electromagnetism", "Electricity and Magnetism", "Magnetism and Electromagnetism", "A changing magnetic field makes a current", "Know magnetic fields of currents, motors, generators, transformers and electromagnetic induction.",
          "Electromagnetism and electrodynamics.", s(3, "electromagnetism", "electrodynamics")),
    ]


def units(exam, sect):
    if sect == "mathematics":
        return maths(exam)
    if sect == "biology":
        return biology(exam)
    if sect == "chemistry":
        return chemistry(exam)
    if sect == "physics":
        return physics(exam)
    import ng_exam_en
    return ng_exam_en.units(exam, sect)
