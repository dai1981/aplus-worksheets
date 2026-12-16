# -*- coding: utf-8 -*-
"""Units of the AP practice (us/ap): College Board CED units, sources = this site's content paths
(country/subject/grade/slug, generators found by us_ap.script)."""

CB = "https://apcentral.collegeboard.org/courses/"
SECT = {
    "biology": ("Biology", CB + "ap-biology", "practice in the style of the AP Biology exam, College Board Course and Exam Description"),
    "chemistry": ("Chemistry", CB + "ap-chemistry", "practice in the style of the AP Chemistry exam, College Board Course and Exam Description"),
    "physics-1": ("Physics 1", CB + "ap-physics-1", "practice in the style of the AP Physics 1 exam, College Board Course and Exam Description"),
    "environmental-science": ("Environmental Science", CB + "ap-environmental-science",
                              "practice in the style of the AP Environmental Science exam, College Board Course and Exam Description"),
    "calculus-ab": ("Calculus AB", CB + "ap-calculus-ab", "practice in the style of the AP Calculus AB exam, College Board Course and Exam Description"),
    "precalculus": ("Precalculus", CB + "ap-precalculus", "practice in the style of the AP Precalculus exam, College Board Course and Exam Description"),
    "statistics": ("Statistics", CB + "ap-statistics", "practice in the style of the AP Statistics exam, College Board Course and Exam Description"),
}
ORDER = ["biology", "chemistry", "physics-1", "environmental-science", "calculus-ab", "precalculus", "statistics"]
BODY_FIX = [(r"\b(?:Grade (?:9|1[0-2])|high school) (?:biology|chemistry|physics)\b", "AP")]


def U(slug, n, dom, title, kb, ks, std, src, short=None, own=None, text=None, drop=None):
    if text:
        import us_ap_own
        b, f = us_ap_own.TEXT[text]
        return dict(slug=slug, code="Unit %d: %s" % (n, dom), dom=dom, title=title, short=short or title[:60],
                    kb=kb, ks=ks, std=std, src=src, own=own, body=b, faq=f, drop=drop)
    return dict(slug=slug, code="Unit %d: %s" % (n, dom), dom=dom, title=title, short=short or title[:60],
                kb=kb, ks=ks, std=std, src=src, own=own, drop=drop)


def P(prefix, *slugs):
    return ["%s/%s" % (prefix, s) for s in slugs]


USB, USC, USP, USE = "us/science/biology", "us/science/chemistry", "us/science/physics", "us/science/earth-and-space-science"
UK12S, UK13S, UK12M, UK13M = "uk/science/year-12", "uk/science/year-13", "uk/maths/year-12", "uk/maths/year-13"
IN11S, IN12S, IN11M, IN12M = "in/science/class-11", "in/science/class-12", "in/maths/class-11", "in/maths/class-12"
ON12, AU12, AU11 = "ca-on/science/grade-12", "au/science/year-12", "au/science/year-11"
A1, A2, PC = "us/math/algebra-1", "us/math/algebra-2", "us/math/precalculus"


def biology():
    return [
        U("chemistry-of-life", 1, "Chemistry of Life", "Chemistry of Life",
          "Structure decides function", "Water, carbon and the four macromolecules: how monomers join and what each polymer does.",
          "Water, elements of life, and the structure and function of carbohydrates, lipids, proteins and nucleic acids",
          P(USB, "carbon-and-macromolecules") + P(UK12S, "biological-molecules") + P(IN11S, "biomolecules") + P(ON12, "biochemistry")),
        U("cell-structure-and-function", 2, "Cell Structure and Function", "Cell Structure and Function",
          "Membranes control what moves", "Organelles, cell size, the plasma membrane, diffusion, osmosis and active transport.",
          "Cell structures and their functions, surface area to volume, membrane structure, transport and compartmentalization",
          P(USB, "levels-of-organization") + P(IN11S, "cell-the-unit-of-life") + P(UK12S, "exchange-and-transport", "cells-and-the-immune-system")),
        U("cellular-energetics", 3, "Cellular Energetics", "Cellular Energetics",
          "Enzymes and ATP run the cell", "Enzymes, photosynthesis and cellular respiration: where energy is captured and released.",
          "Enzyme structure and catalysis, environmental effects on enzymes, photosynthesis, cellular respiration and fitness",
          P(USB, "photosynthesis", "cellular-respiration") + P(UK13S, "photosynthesis-respiration-and-energy-transfer")
          + P(IN11S, "photosynthesis-in-higher-plants", "respiration-in-plants") + P(ON12, "metabolic-processes")),
        U("cell-communication-and-cell-cycle", 4, "Cell Communication and Cell Cycle", "Cell Communication and Cell Cycle",
          "Signals are received, passed on, answered", "Cell signaling, feedback, and the cell cycle with its checkpoints.",
          "Cell communication, signal transduction, feedback, the cell cycle and its regulation",
          P(USB, "homeostasis-and-feedback", "cell-division-and-differentiation") + P(IN11S, "cell-cycle-and-cell-division", "chemical-coordination-and-integration")
          + P(UK13S, "response-and-homeostasis")),
        U("heredity", 5, "Heredity", "Heredity",
          "Meiosis shuffles, Mendel predicts", "Meiosis, Mendelian genetics, non-Mendelian inheritance and the environment.",
          "Meiosis and genetic diversity, Mendelian genetics, non-Mendelian genetics, environmental effects on phenotype, chromosomal inheritance",
          P(USB, "meiosis-and-genetic-variation", "punnett-squares-and-heredity") + P(IN12S, "principles-of-inheritance-and-variation")
          + P(UK13S, "genetics-populations-and-evolution")),
        U("gene-expression-and-regulation", 6, "Gene Expression and Regulation", "Gene Expression and Regulation",
          "DNA to RNA to protein", "DNA structure and replication, transcription, translation, gene regulation, mutations and biotechnology.",
          "DNA and RNA structure, replication, transcription, translation, regulation of gene expression, mutations and biotechnology",
          P(USB, "dna-and-protein-synthesis") + P(IN12S, "molecular-basis-of-inheritance", "biotechnology-principles-and-processes")
          + P(UK13S, "gene-expression-and-biotechnology") + P(ON12, "molecular-genetics")),
        U("natural-selection", 7, "Natural Selection", "Natural Selection",
          "Variation plus selection gives evolution", "Natural selection, Hardy-Weinberg, evidence of evolution, speciation and extinction.",
          "Natural and artificial selection, population genetics and Hardy-Weinberg, evidence of evolution, phylogeny, speciation and extinction",
          P(USB, "natural-selection-and-adaptation", "changes-in-trait-frequency", "evidence-for-evolution", "speciation-extinction-and-biodiversity")
          + P(IN12S, "evolution")),
        U("ecology", 8, "Ecology", "Ecology",
          "Energy flows, matter cycles", "Behavior, energy flow, populations, communities, biodiversity and disruptions to ecosystems.",
          "Responses to the environment, energy flow, population and community ecology, biodiversity and disruptions to ecosystems",
          P(USB, "energy-flow-and-matter-cycling", "populations-and-carrying-capacity", "ecosystem-stability-and-biodiversity", "group-behavior", "carbon-cycle")
          + P(IN12S, "organisms-and-populations", "ecosystem") + P(ON12, "population-dynamics")),
    ]


UK11S, AU11S = "uk/science/year-11", "au/science/year-11"
BC12 = "ca-bc/math/calculus-12"
ON12M = "ca-on/math/grade-12"


def BC(*slugs):
    return ["%s/%s@cabc_calc.py" % (BC12, x) for x in slugs]


def ONC(*slugs):
    return ["%s/%s@caon_calc.py" % (ON12M, x) for x in slugs]


def ONH(*slugs):
    return ["%s/%s@caon_hsm.py" % (ON12M, x) for x in slugs]


def chemistry():
    return [
        U("atomic-structure-and-properties", 1, "Atomic Structure and Properties", "Atomic Structure and Properties",
          "Electrons decide the trends", "Moles and molar mass, mass spectra, composition, electron configuration, photoelectron spectra and periodic trends.",
          "Moles, mass spectroscopy, composition of mixtures, atomic structure, electron configuration, photoelectron spectroscopy and periodic trends",
          P(USC, "atomic-structure-and-isotopes", "the-mole-and-molar-mass", "periodic-table-and-trends")
          + P(UK12S, "atomic-structure-and-amount-of-substance") + P(IN11S, "structure-of-atom", "classification-of-elements-and-periodicity-in-properties")),
        U("compound-structure-and-properties", 2, "Compound Structure and Properties", "Compound Structure and Properties",
          "Bonds and shapes explain properties", "Ionic, covalent and metallic bonding, Lewis structures, VSEPR shapes, polarity and hybridization.",
          "Types of chemical bonds, intramolecular force and potential energy, structure of ionic and metallic solids, Lewis diagrams, resonance, formal charge and VSEPR",
          P(USC, "chemical-bonding", "molecular-structure-and-materials") + P(IN11S, "chemical-bonding-and-molecular-structure")
          + P(UK12S, "bonding-and-energetics")),
        U("properties-of-substances-and-mixtures", 3, "Properties of Substances and Mixtures", "Properties of Substances and Mixtures",
          "Forces between particles set properties", "Intermolecular forces, solids and liquids, gas laws, solutions, molarity and separation.",
          "Intermolecular forces, properties of solids, liquids and gases, ideal gas law, kinetic molecular theory, solutions and mixtures, spectroscopy",
          P(USC, "intermolecular-forces-and-properties") + P(IN12S, "solutions") + P(UK13S, "thermal-physics-and-ideal-gases")
          + P(ON12, "structure-and-properties-of-matter") + P(IN11S, "kinetic-theory")),
        U("chemical-reactions", 4, "Chemical Reactions", "Chemical Reactions",
          "Atoms are conserved", "Balanced and net ionic equations, stoichiometry, titration, and types of reactions.",
          "Physical and chemical change, net ionic equations, stoichiometry, titration, types of chemical reactions, acid-base and redox reactions",
          P(USC, "balancing-chemical-equations", "types-of-chemical-reactions", "stoichiometry") + P(IN11S, "redox-reactions", "some-basic-concepts-of-chemistry")),
        U("kinetics", 5, "Kinetics", "Kinetics",
          "Rate depends on collisions", "Reaction rates, rate laws, half-life, collision theory, mechanisms and catalysts.",
          "Reaction rates, introduction to rate law, concentration changes over time, elementary reactions, collision model, reaction mechanisms, catalysis",
          P(USC, "reaction-rates") + P(IN12S, "chemical-kinetics") + P(UK13S, "thermodynamics-and-rate-equations") + P(UK12S, "kinetics-and-equilibria")),
        U("thermochemistry", 6, "Thermochemistry", "Thermochemistry",
          "Energy is conserved in reactions", "Endothermic and exothermic changes, calorimetry, bond enthalpies, enthalpy of formation and Hess’s law.",
          "Endothermic and exothermic processes, energy diagrams, heat transfer, calorimetry, energy of phase changes, bond enthalpies, enthalpy of formation, Hess’s law",
          P(USC, "energy-in-chemical-reactions", "thermal-energy-and-specific-heat") + P(IN11S, "chemical-thermodynamics") + P(UK12S, "bonding-and-energetics")
          + P(ON12, "energy-changes-and-rates-of-reaction")),
        U("equilibrium", 7, "Equilibrium", "Equilibrium",
          "Forward and reverse rates are equal", "Equilibrium constants K, Q, calculating concentrations, Le Châtelier’s principle and solubility.",
          "Reversible reactions, the equilibrium constant and reaction quotient, calculating equilibrium concentrations, Le Châtelier’s principle, solubility equilibria",
          P(USC, "chemical-equilibrium") + P(IN11S, "equilibrium") + P(ON12, "chemical-systems-and-equilibrium") + P(AU12, "chemical-equilibrium")),
        U("acids-and-bases", 8, "Acids and Bases", "Acids and Bases",
          "pH is the log of hydrogen ions", "pH and pOH, strong and weak acids and bases, Ka and Kb, titration curves and buffers.",
          "pH and pOH, strong and weak acids and bases, acid-base reactions and titration, molecular structure of acids, pH and pKa, buffers",
          P(UK13S, "acids-bases-and-electrode-potentials") + P(AU12, "acids-bases-and-ph") + P(IN11S, "equilibrium")),
        U("thermodynamics-and-electrochemistry", 9, "Thermodynamics and Electrochemistry", "Thermodynamics and Electrochemistry",
          "Entropy and free energy decide", "Entropy, Gibbs free energy, galvanic and electrolytic cells, cell potential and Faraday’s law.",
          "Entropy, Gibbs free energy and thermodynamic favorability, free energy and equilibrium, galvanic and electrolytic cells, cell potential, electrolysis and Faraday’s law",
          P(IN12S, "electrochemistry") + P(ON12, "electrochemistry") + P(AU12, "electrochemical-cells", "oxidation-and-reduction")
          + P(UK13S, "thermodynamics-and-rate-equations")),
    ]


def physics1():
    return [
        U("kinematics", 1, "Kinematics", "Kinematics",
          "Displacement, velocity, acceleration", "Motion graphs, constant-acceleration equations, free fall and projectiles.",
          "Scalars and vectors, displacement, velocity and acceleration, representing motion, reference frames and relative motion, motion in two dimensions",
          P(USP, "motion-and-kinematics") + P(IN11S, "motion-in-a-straight-line", "motion-in-a-plane") + P(UK12M, "kinematics")
          + P(AU12, "projectile-and-circular-motion")),
        U("force-and-translational-dynamics", 2, "Force and Translational Dynamics", "Force and Translational Dynamics",
          "Net force equals mass times acceleration", "Free-body diagrams, Newton’s three laws, friction, springs, gravitation and circular motion.",
          "Systems and center of mass, forces and free-body diagrams, Newton’s laws, gravitational force, kinetic and static friction, spring forces, circular motion",
          P(USP, "newtons-laws-and-net-force", "gravitational-force") + P(IN11S, "laws-of-motion", "gravitation") + P(UK12M, "forces-and-newtons-laws")
          + P(ON12, "dynamics")),
        U("work-energy-and-power", 3, "Work, Energy, and Power", "Work, Energy, and Power",
          "Work changes energy", "Kinetic and potential energy, work done, conservation of energy and power.",
          "Translational kinetic energy, work, potential energy, conservation of energy, power",
          P(USP, "kinetic-and-potential-energy", "conservation-of-energy", "energy-conversion-and-efficiency") + P(IN11S, "work-energy-and-power")),
        U("linear-momentum", 4, "Linear Momentum", "Linear Momentum",
          "Momentum is conserved", "Momentum, impulse, conservation of momentum, and elastic and inelastic collisions.",
          "Linear momentum, change in momentum and impulse, conservation of linear momentum, elastic and inelastic collisions",
          P(USP, "momentum-and-collisions", "impulse-and-collision-safety") + P(ON12, "energy-and-momentum")),
        U("torque-and-rotational-dynamics", 5, "Torque and Rotational Dynamics", "Torque and Rotational Dynamics",
          "Torque causes angular acceleration", "Rotational kinematics, torque, rotational inertia and rotational equilibrium.",
          "Rotational kinematics, connecting linear and rotational motion, torque, rotational inertia, rotational equilibrium and Newton’s first and second laws in rotational form",
          P(IN11S, "system-of-particles-and-rotational-motion") + P(UK13M, "moments-and-friction"), own=[(450, "rot_kin"), (350, "torque")]),
        U("energy-and-momentum-of-rotating-systems", 6, "Energy and Momentum of Rotating Systems", "Energy and Momentum of Rotating Systems",
          "Angular momentum is conserved", "Rotational kinetic energy, angular momentum, rolling and orbits.",
          "Rotational kinetic energy, torque and work, angular momentum and angular impulse, conservation of angular momentum, rolling, motion of orbiting satellites",
          P(IN11S, "system-of-particles-and-rotational-motion") + P(AU12, "gravitational-fields-and-orbits") + P(UK13S, "circular-motion-and-oscillations"),
          own=[(500, "rot_energy"), (300, "ang_mom")]),
        U("oscillations", 7, "Oscillations", "Oscillations",
          "Restoring force gives simple harmonic motion", "Springs and pendulums: period, frequency, amplitude and energy in SHM.",
          "Defining simple harmonic motion, frequency and period of SHM, representing and analyzing SHM, energy of simple harmonic oscillators",
          P(IN11S, "oscillations") + P(UK13S, "circular-motion-and-oscillations"), own=[(300, "shm"), (850, "shm2")]),
        U("fluids", 8, "Fluids", "Fluids",
          "Pressure and buoyancy", "Density, pressure, Pascal’s principle, buoyant force and the continuity and Bernoulli equations.",
          "Internal structure and density, pressure, fluids and Newton’s laws, fluids and conservation laws (continuity and Bernoulli)",
          P(IN11S, "mechanical-properties-of-fluids"), own=[(250, "fluids"), (700, "fluids2")], text="fluids"),
    ]


def envsci():
    return [
        U("the-living-world-ecosystems", 1, "The Living World: Ecosystems", "Ecosystems",
          "Energy flows, matter cycles", "Biomes, the carbon, nitrogen, phosphorus and water cycles, primary productivity and trophic levels.",
          "Introduction to ecosystems, terrestrial and aquatic biomes, biogeochemical cycles, primary productivity, trophic levels, the 10% rule, food chains and webs",
          P(USB, "energy-flow-and-matter-cycling", "carbon-cycle") + P(IN12S, "ecosystem") + P(USE, "carbon-cycle-and-earth-systems")
          + P(AU11S, "biogeochemical-cycles")),
        U("the-living-world-biodiversity", 2, "The Living World: Biodiversity", "Biodiversity",
          "Diversity makes ecosystems resilient", "Genetic, species and ecosystem diversity, ecosystem services, island biogeography and ecological succession.",
          "Introduction to biodiversity, ecosystem services, island biogeography, ecological tolerance, natural disruptions, adaptations, ecological succession",
          P(USB, "ecosystem-stability-and-biodiversity", "speciation-extinction-and-biodiversity") + P(IN12S, "biodiversity-and-conservation")),
        U("populations", 3, "Populations", "Populations",
          "Growth meets carrying capacity", "r- and K-selected species, survivorship curves, population growth, and human population dynamics.",
          "Generalist and specialist species, K- and r-selected species, survivorship curves, carrying capacity, population growth and resource availability, human population dynamics",
          P(USB, "populations-and-carrying-capacity") + P(IN12S, "organisms-and-populations") + P(ON12, "population-dynamics")),
        U("earth-systems-and-resources", 4, "Earth Systems and Resources", "Earth Systems and Resources",
          "Earth’s spheres interact", "Plate tectonics, soil, the atmosphere, global wind patterns, watersheds, solar radiation, climate and El Niño.",
          "Plate tectonics, soil formation and erosion, soil composition, Earth’s atmosphere, global wind patterns, watersheds, solar radiation and seasons, Earth’s geography and climate, El Niño and La Niña",
          P(USE, "plate-tectonics-and-crust-age", "landforms-and-earth-processes", "water-and-earth-materials", "climate-and-energy-flow")
          + P(AU11S, "earth-systems-and-the-geosphere", "atmospheric-and-ocean-circulation")),
        U("land-and-water-use", 5, "Land and Water Use", "Land and Water Use",
          "Use resources sustainably", "Agriculture, irrigation, forestry, mining, urbanization, fishing and sustainable practices.",
          "Tragedy of the commons, clearcutting, the Green Revolution, agricultural practices, irrigation, pest control, meat production, aquaculture, mining, urban land use, sustainability",
          P(AU12, "water-soil-and-renewable-resources", "managing-environmental-impacts") + P(USE, "sustainability-and-human-impact")
          + P(UK11S, "using-resources")),
        U("energy-resources-and-consumption", 6, "Energy Resources and Consumption", "Energy Resources and Consumption",
          "Every energy source has costs", "Fossil fuels, nuclear power, renewable energy, energy efficiency and conservation.",
          "Renewable and nonrenewable resources, global energy consumption, fuel types and uses, fossil fuels, nuclear power, energy from biomass, solar, hydroelectric, geothermal, hydrogen fuel cells and wind, energy conservation",
          P(USE, "natural-resources-and-hazards") + P(AU12, "mineral-and-energy-resources") + P(USP, "energy-conversion-and-efficiency")),
        U("atmospheric-pollution", 7, "Atmospheric Pollution", "Atmospheric Pollution",
          "Primary and secondary pollutants", "Air pollutants, photochemical smog, thermal inversion, acid rain, noise pollution and reducing emissions.",
          "Introduction to air pollution, photochemical smog, thermal inversion, atmospheric CO2 and particulates, indoor air pollutants, reduction of air pollutants, acid rain, noise pollution",
          P(UK11S, "chemistry-of-the-atmosphere") + P(AU11S, "atmosphere-hydrosphere-and-biosphere") + P("uk/science/year-8", "the-atmosphere-and-climate")
          + P("ca-on/science/grade-10", "climate-change"), own=[(150, "air"), (300, "air2")]),
        U("aquatic-and-terrestrial-pollution", 8, "Aquatic and Terrestrial Pollution", "Aquatic and Terrestrial Pollution",
          "Pollution moves through food chains", "Point and nonpoint sources, eutrophication, thermal pollution, bioaccumulation, solid waste and sewage.",
          "Sources of pollution, human impacts on ecosystems, endocrine disruptors, wetlands, eutrophication, thermal pollution, persistent organic pollutants, bioaccumulation and biomagnification, solid waste, sewage treatment, LD50",
          P(AU12, "managing-environmental-impacts") + P(UK11S, "using-resources"), own=[(150, "water_poll"), (950, "water2")]),
        U("global-change", 9, "Global Change", "Global Change",
          "Greenhouse gases warm the Earth", "Ozone depletion, the greenhouse effect, climate change, ocean warming and acidification, invasive species and endangered species.",
          "Stratospheric ozone depletion, the greenhouse effect, increases in greenhouse gases, global climate change, ocean warming and acidification, invasive species, endangered species, human impacts on biodiversity",
          P(USE, "climate-change-data-and-models", "feedbacks-in-earth-systems") + P(AU12, "climate-change-and-weather-hazards")
          + P(UK11S, "chemistry-of-the-atmosphere")),
    ]


def calculus():
    return [
        U("limits-and-continuity", 1, "Limits and Continuity", "Limits and Continuity",
          "A limit is the value approached", "Limits from graphs, tables and algebra, one-sided limits, the squeeze theorem, continuity and asymptotes.",
          "Defining limits and notation, estimating limits from graphs and tables, determining limits algebraically, squeeze theorem, continuity, removing discontinuities, infinite limits, the intermediate value theorem",
          P(IN11M, "limits-and-derivatives") + BC("limits-and-the-derivative", "continuity-and-differentiability") + ONC("rates-of-change-and-limits"),
          own=[(500, "limits")], drop=r"d/d|dy/dx|[Dd]erivative|[Dd]ifferentiat|tangent|f ?′|slope of the curve"),
        U("differentiation-definition-and-fundamental-properties", 2, "Differentiation: Definition and Fundamental Properties",
          "Differentiation: Definition and Basic Rules", "The derivative is the slope", "Average and instantaneous rate of change, the limit definition, the power rule, and product and quotient rules.",
          "Average and instantaneous rates of change, the definition of the derivative, differentiability and continuity, the power rule, derivatives of sine, cosine, exponential and logarithmic functions, the product and quotient rules",
          P(UK12M, "differentiation") + ONC("the-derivative-and-the-power-rule", "derivatives-of-exponential-and-trigonometric-functions")
          + BC("product-and-quotient-rules") + P(UK13M, "product-and-quotient-rules"), short="Differentiation Basics"),
        U("composite-implicit-and-inverse-functions", 3, "Differentiation: Composite, Implicit, and Inverse Functions",
          "Composite, Implicit, and Inverse Functions", "Chain rule: outside times inside", "The chain rule, implicit differentiation, derivatives of inverse and inverse trig functions, and higher-order derivatives.",
          "The chain rule, implicit differentiation, differentiating inverse functions and inverse trigonometric functions, selecting procedures for derivatives, higher-order derivatives",
          P(UK13M, "differentiation-techniques") + BC("chain-rule-and-implicit-differentiation") + P(IN12M, "continuity-and-differentiability")
          + ONC("product-quotient-and-chain-rules")),
        U("contextual-applications-of-differentiation", 4, "Contextual Applications of Differentiation", "Contextual Applications of Differentiation",
          "Derivatives describe change", "Rates of change in context, motion along a line, related rates, local linearity and L’Hôpital’s rule.",
          "Interpreting the derivative in context, straight-line motion, rates of change in applied contexts, related rates, approximating values using local linearity, L’Hôpital’s rule",
          P(IN12M, "application-of-derivatives") + P(UK13M, "projectiles-and-variable-acceleration") + BC("derivatives-tangents-and-critical-points"),
          own=[(450, "related_rates")]),
        U("analytical-applications-of-differentiation", 5, "Analytical Applications of Differentiation", "Analytical Applications of Differentiation",
          "Sign of the derivative shows behavior", "The mean value theorem, extreme values, increasing and decreasing intervals, concavity, curve sketching and optimization.",
          "The mean value theorem, extreme value theorem, critical points, increasing and decreasing intervals, first and second derivative tests, concavity, sketching graphs, optimization",
          BC("applications-of-derivatives") + ONC("curve-sketching-and-optimization") + P(UK12M, "differentiation") + P(IN12M, "application-of-derivatives")),
        U("integration-and-accumulation-of-change", 6, "Integration and Accumulation of Change", "Integration and Accumulation of Change",
          "The integral adds up change", "Riemann sums, the definite integral, the fundamental theorem of calculus, antiderivatives and u-substitution.",
          "Accumulation of change, Riemann sums, the definite integral, the fundamental theorem of calculus, properties of integrals, antiderivatives, integrating with substitution",
          P(UK12M, "integration") + BC("antiderivatives-and-definite-integrals", "integration-techniques") + P(IN12M, "integrals")
          + P(UK13M, "integration-techniques", "numerical-methods")),
        U("differential-equations", 7, "Differential Equations", "Differential Equations",
          "Separate the variables", "Modeling with differential equations, slope fields, separation of variables and exponential growth and decay.",
          "Modeling situations with differential equations, verifying solutions, slope fields, separation of variables, particular solutions, exponential models",
          P(UK13M, "parametric-and-differential-equations") + P(IN12M, "differential-equations") + BC("differential-equations"),
          own=[(250, "diffeq"), (750, "diffeq2")], drop=r"Cartesian|[Pp]arametric|x = [^,]*t\b"),
        U("applications-of-integration", 8, "Applications of Integration", "Applications of Integration",
          "Area and volume by integration", "Average value, motion and accumulation, area between curves, and volumes by cross sections and the disc and washer methods.",
          "Average value of a function, position, velocity and acceleration with integrals, accumulation in applied contexts, area between curves, volumes with cross sections, disc and washer methods",
          P(IN12M, "application-of-integrals") + BC("areas-between-curves") + P(UK13M, "integration-techniques"), own=[(450, "int_app")]),
    ]


def precalc():
    return [
        U("polynomial-functions", 1, "Polynomial and Rational Functions", "Polynomial Functions",
          "Degree and zeros shape the graph", "Rates of change, polynomial functions, zeros and end behavior, the remainder and factor theorems.",
          "Change in tandem, rates of change, polynomial functions and rates of change, polynomial zeros, end behavior, polynomial division",
          P(A2, "polynomial-functions-and-zeros", "polynomial-division-and-remainder-theorem", "polynomial-identities-and-factoring")
          + ONH("polynomial-functions", "dividing-polynomials-and-the-factor-theorem")),
        U("rational-functions-and-transformations", 1, "Polynomial and Rational Functions", "Rational Functions and Transformations",
          "Asymptotes and holes", "Rational functions, asymptotes and holes, transformations of functions and function models.",
          "Rational functions and end behavior, zeros, vertical asymptotes and holes, equivalent representations, transformations of functions, function model selection",
          P(PC, "rational-functions-and-asymptotes") + P(A2, "transformations-of-functions", "rational-expressions") + ONH("rational-functions")),
        U("exponential-functions-and-sequences", 2, "Exponential and Logarithmic Functions", "Exponential Functions and Sequences",
          "Exponential means constant ratio", "Arithmetic and geometric sequences, exponential functions, exponential models and composition.",
          "Change in arithmetic and geometric sequences, change in linear and exponential functions, exponential functions, exponential function manipulation and context, competing function model validation, composition and inverse functions",
          P(A2, "sequences-and-series", "exponential-functions-and-e", "composition-and-inverse-functions")),
        U("logarithmic-functions", 2, "Exponential and Logarithmic Functions", "Logarithmic Functions",
          "Logarithms undo exponents", "Logarithmic expressions, properties of logarithms, logarithmic functions and equations, and semi-log plots.",
          "Logarithmic expressions, inverses of exponential functions, logarithmic functions, logarithmic function manipulation, exponential and logarithmic equations and inequalities, logarithmic function context, semi-log plots",
          P(A2, "logarithms-and-their-properties", "exponential-and-logarithmic-equations") + ONH("logarithms", "exponential-and-logarithmic-equations")),
        U("sine-and-cosine-functions", 3, "Trigonometric and Polar Functions", "Sine and Cosine Functions",
          "The unit circle gives sine and cosine", "Periodic phenomena, radians and the unit circle, sine and cosine graphs, and sinusoidal transformations.",
          "Periodic phenomena, sine, cosine and tangent, sine and cosine function values, graphs and transformations of sine and cosine, sinusoidal function context and data modeling",
          P(A2, "unit-circle-and-radians", "graphs-of-sine-and-cosine") + ONH("radian-measure-and-the-unit-circle", "graphs-of-sinusoidal-functions")),
        U("trigonometric-functions-and-equations", 3, "Trigonometric and Polar Functions", "Trigonometric Functions and Equations",
          "Identities and inverses solve equations", "The tangent function, inverse trig functions, trig equations and inequalities, secant, cosecant, cotangent and identities.",
          "The tangent function, inverse trigonometric functions, trigonometric equations and inequalities, the secant, cosecant and cotangent functions, equivalent representations of trigonometric functions",
          P(PC, "six-trigonometric-functions", "inverse-trigonometric-functions", "trigonometric-identities", "sum-and-difference-formulas", "solving-trigonometric-equations")),
        U("polar-functions", 3, "Trigonometric and Polar Functions", "Polar Functions",
          "Polar points are (r, θ)", "Polar coordinates, complex numbers in polar form, graphs of polar functions and rates of change in polar functions.",
          "Trigonometry and polar coordinates, polar function graphs, rates of change in polar functions",
          P(PC, "polar-coordinates", "complex-numbers-in-polar-form")),
        U("parameters-vectors-and-matrices", 4, "Functions Involving Parameters, Vectors, and Matrices", "Parameters, Vectors, and Matrices",
          "Matrices transform vectors", "Parametric functions, conic sections, vectors, matrices, inverse matrices and linear transformations.",
          "Parametric functions, implicitly defined functions, conic sections, vectors, vector-valued functions, matrices, the inverse and determinant of a matrix, linear transformations",
          P(PC, "vectors", "vector-operations", "matrix-operations", "determinants-and-inverse-matrices", "conic-sections")),
    ]


GE = "us/math/geometry"


def statistics():
    return [
        U("exploring-one-variable-data", 1, "Exploring One-Variable Data", "Exploring One-Variable Data",
          "Describe shape, center, spread", "Graphs of one variable, measures of center and spread, outliers, z-scores, percentiles and the normal distribution.",
          "Representing a variable with graphs, describing distributions, summary statistics, outliers, comparing distributions, the normal distribution",
          P(A1, "box-plots-and-standard-deviation") + ["us/math/grade-6/mean-median-mode-range@gen_us_math_g6_mean_median.py"] + P("us/math/grade-7", "comparing-data-distributions")
          + P(IN11M, "statistics") + P(UK12M, "statistical-sampling-and-data"), own=[(500, "stat_one")]),
        U("exploring-two-variable-data", 2, "Exploring Two-Variable Data", "Exploring Two-Variable Data",
          "Correlation is not causation", "Two-way tables, scatterplots, correlation, least-squares regression, residuals and r².",
          "Two categorical variables, scatterplots, correlation, linear regression models, residuals, the least-squares regression line, departures from linearity",
          P(A1, "correlation-and-residuals") + P("us/math/grade-8", "scatter-plots", "two-way-tables"), own=[(1000, "stat_two")]),
        U("collecting-data", 3, "Collecting Data", "Collecting Data",
          "Random sampling and random assignment", "Sampling methods, bias, observational studies and experiments, and experimental design.",
          "Planning a study, random sampling and data collection, potential problems with sampling, introduction to experimental design, selecting an experimental design, inference and experiments",
          P(A2, "statistical-studies-and-margin-of-error") + P("us/math/grade-7", "random-sampling") + P(UK12M, "statistical-sampling-and-data"),
          own=[(100, "stat_collect"), (1050, "collect2")]),
        U("probability-random-variables-and-distributions", 4, "Probability, Random Variables, and Probability Distributions",
          "Probability and Random Variables", "Expected value is the long-run mean", "Probability rules, conditional probability, independence, random variables, and the binomial and geometric distributions.",
          "Simulation, probability rules, conditional probability, independence, discrete random variables, combining random variables, binomial and geometric distributions",
          P(PC, "expected-value", "permutations-and-combinations") + P(GE, "conditional-probability") + P(UK12M, "probability", "binomial-distribution-and-hypothesis-testing")
          + P(UK13M, "conditional-probability") + P(IN12M, "probability"), own=[(300, "stat_prob")]),
        U("sampling-distributions", 5, "Sampling Distributions", "Sampling Distributions",
          "Larger samples vary less", "Sampling variability, the sampling distributions of p̂ and x̄, the central limit theorem and biased and unbiased estimators.",
          "Normal distribution revisited, the central limit theorem, biased and unbiased point estimates, sampling distributions for sample proportions, differences, means",
          P(A2, "normal-distribution") + P(UK13M, "normal-distribution") + ONH("the-normal-distribution"), own=[(700, "stat_samp")]),
        U("inference-for-categorical-data-proportions", 6, "Inference for Categorical Data: Proportions", "Inference for Proportions",
          "Interval estimate ± margin of error", "Confidence intervals and significance tests for one proportion and for a difference in proportions, and Type I and II errors.",
          "Confidence intervals for a population proportion, significance tests for a proportion, errors and power, confidence intervals and tests for the difference of two proportions",
          P(A2, "statistical-studies-and-margin-of-error"), own=[(1100, "stat_prop")], text="props"),
        U("inference-for-quantitative-data-means", 7, "Inference for Quantitative Data: Means", "Inference for Means",
          "Use t when σ is unknown", "The t distribution, t intervals and t tests for one mean, matched pairs and two means.",
          "Constructing and interpreting confidence intervals and significance tests for a population mean, matched pairs, and the difference of two means",
          [], own=[(800, "stat_mean"), (500, "mean2")], text="means"),
        U("inference-for-categorical-data-chi-square", 8, "Inference for Categorical Data: Chi-Square", "Chi-Square Tests",
          "Compare observed with expected counts", "Chi-square goodness-of-fit, homogeneity and independence tests, expected counts and degrees of freedom.",
          "Chi-square tests for goodness of fit, expected counts, chi-square tests for homogeneity and independence, selecting an appropriate chi-square test",
          [], own=[(600, "stat_chi"), (650, "chi2")], text="chi"),
        U("inference-for-quantitative-data-slopes", 9, "Inference for Quantitative Data: Slopes", "Inference for Slopes",
          "Is the slope really zero?", "Confidence intervals and t tests for the slope of a regression line and the conditions for inference.",
          "Introducing statistics: do those points align? Confidence intervals and significance tests for the slope of a regression model",
          P(A1, "correlation-and-residuals"), own=[(850, "stat_slope"), (600, "slope2")], text="slope"),
    ]


def units(sect):
    return {"biology": biology, "chemistry": chemistry, "physics-1": physics1, "environmental-science": envsci,
            "calculus-ab": calculus, "precalculus": precalc, "statistics": statistics}[sect]()
