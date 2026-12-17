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
    "physics-2": ("Physics 2", CB + "ap-physics-2", "practice in the style of the AP Physics 2 exam, College Board Course and Exam Description"),
    "calculus-bc": ("Calculus BC", CB + "ap-calculus-bc", "practice in the style of the AP Calculus BC exam, College Board Course and Exam Description"),
    "macroeconomics": ("Macroeconomics", CB + "ap-macroeconomics", "practice in the style of the AP Macroeconomics exam, College Board Course and Exam Description"),
    "microeconomics": ("Microeconomics", CB + "ap-microeconomics", "practice in the style of the AP Microeconomics exam, College Board Course and Exam Description"),
    "psychology": ("Psychology", CB + "ap-psychology", "practice in the style of the AP Psychology exam, College Board Course and Exam Description (2024)"),
    "us-government-and-politics": ("U.S. Government and Politics", CB + "ap-united-states-government-and-politics",
                                   "practice in the style of the AP U.S. Government and Politics exam, College Board Course and Exam Description (2023)"),
    "human-geography": ("Human Geography", CB + "ap-human-geography", "practice in the style of the AP Human Geography exam, College Board Course and Exam Description"),
    "world-history": ("World History: Modern", CB + "ap-world-history-modern", "practice in the style of the AP World History: Modern exam, College Board Course and Exam Description"),
    "us-history": ("U.S. History", CB + "ap-united-states-history", "practice in the style of the AP U.S. History exam, College Board Course and Exam Description"),
    "computer-science-principles": ("Computer Science Principles", CB + "ap-computer-science-principles",
                                    "practice in the style of the AP Computer Science Principles exam, College Board Course and Exam Description"),
    "computer-science-a": ("Computer Science A", CB + "ap-computer-science-a", "practice in the style of the AP Computer Science A exam, College Board Course and Exam Description (2025)"),
    "physics-c-mechanics": ("Physics C: Mechanics", CB + "ap-physics-c-mechanics", "practice in the style of the AP Physics C: Mechanics exam, College Board Course and Exam Description (2024)"),
    "physics-c-electricity-and-magnetism": ("Physics C: E&M", CB + "ap-physics-c-electricity-and-magnetism",
                                            "practice in the style of the AP Physics C: Electricity and Magnetism exam, College Board Course and Exam Description (2024)"),
    "english-language": ("English Language and Composition", CB + "ap-english-language-and-composition",
                         "practice in the style of the AP English Language and Composition exam, College Board Course and Exam Description"),
    "english-literature": ("English Literature and Composition", CB + "ap-english-literature-and-composition",
                           "practice in the style of the AP English Literature and Composition exam, College Board Course and Exam Description"),
    "spanish-language": ("Spanish Language and Culture", CB + "ap-spanish-language-and-culture",
                         "practice in the style of the AP Spanish Language and Culture exam, College Board Course and Exam Description"),
    "french-language": ("French Language and Culture", CB + "ap-french-language-and-culture",
                        "practice in the style of the AP French Language and Culture exam, College Board Course and Exam Description"),
    "german-language": ("German Language and Culture", CB + "ap-german-language-and-culture",
                        "practice in the style of the AP German Language and Culture exam, College Board Course and Exam Description"),
    "comparative-government-and-politics": ("Comparative Government and Politics", CB + "ap-comparative-government-and-politics",
                                            "practice in the style of the AP Comparative Government and Politics exam, College Board Course and Exam Description"),
    "european-history": ("European History", CB + "ap-european-history", "practice in the style of the AP European History exam, College Board Course and Exam Description"),
    "african-american-studies": ("African American Studies", CB + "ap-african-american-studies", "practice in the style of the AP African American Studies exam, College Board Course and Exam Description"),
    "art-history": ("Art History", CB + "ap-art-history", "practice in the style of the AP Art History exam, College Board Course and Exam Description"),
    "music-theory": ("Music Theory", CB + "ap-music-theory", "practice in the style of the AP Music Theory exam, College Board Course and Exam Description"),
    "statistics": ("Statistics", CB + "ap-statistics", "practice in the style of the AP Statistics exam, College Board Course and Exam Description"),
}
ORDER = ["biology", "chemistry", "physics-1", "environmental-science", "calculus-ab", "precalculus", "statistics", "physics-2", "calculus-bc", "macroeconomics", "microeconomics", "psychology", "us-government-and-politics", "human-geography", "us-history", "world-history", "computer-science-principles", "computer-science-a", "physics-c-mechanics", "physics-c-electricity-and-magnetism", "english-language", "english-literature", "spanish-language", "french-language", "german-language", "comparative-government-and-politics", "european-history", "music-theory", "art-history", "african-american-studies"]
BODY_FIX = [(r"\b(?:Grade (?:9|1[0-2])|high school) (?:biology|chemistry|physics)\b", "AP")]


TEXT_MODS = ["us_ap_own", "us_ap_econ", "us_ap_psych", "us_ap_gov", "us_ap_hug", "us_ap_ush", "us_ap_wh", "us_ap_physc", "us_ap_lang", "us_ap_lit", "us_ap_cogo", "us_ap_euro", "us_ap_music", "us_ap_arth", "us_ap_aas"]


def U(slug, n, dom, title, kb, ks, std, src, short=None, own=None, text=None, drop=None):
    if text:
        b, f = next(m.TEXT[text] for m in map(__import__, TEXT_MODS) if text in getattr(m, "TEXT", {}))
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


BCS11, BCS12 = "ca-bc/science/grade-11", "ca-bc/science/grade-12"


def physics2():
    return [
        U("thermodynamics", 9, "Thermodynamics", "Thermodynamics",
          "Heat and work change internal energy", "Ideal gases, kinetic theory, heat transfer, the first law, PV diagrams, heat engines and entropy.",
          "Kinetic theory of temperature and pressure, the ideal gas law, thermal energy transfer and equilibrium, internal energy, the first law of thermodynamics, PV diagrams, heat engines, entropy and the second law",
          P(IN11S, "thermodynamics", "kinetic-theory", "thermal-properties-of-matter") + P(UK13S, "thermal-physics-and-ideal-gases")
          + P(AU11, "heating-processes")),
        U("electric-force-field-and-potential", 10, "Electric Force, Field, and Potential", "Electric Force, Field, and Potential",
          "Field is force per charge", "Coulomb’s law, electric fields, electric potential energy, potential difference, equipotentials and capacitors.",
          "Electric charge, Coulomb’s law, electric fields and field lines, electric potential energy, electric potential and equipotential lines, capacitors and dielectrics, conservation of charge",
          P(IN12S, "electric-charges-and-fields", "electrostatic-potential-and-capacitance") + P(UK13S, "gravitational-and-electric-fields", "capacitors-and-magnetic-fields")
          + P(USP, "electric-force-and-coulombs-law") + P(BCS12, "electric-forces-and-fields")),
        U("electric-circuits", 11, "Electric Circuits", "Electric Circuits",
          "Current, voltage and resistance", "Ohm’s law, resistivity, series and parallel circuits, Kirchhoff’s rules, power and RC circuits.",
          "Electric current, simple circuits, resistance and resistivity, Ohm’s law, electric power, compound direct current circuits, Kirchhoff’s loop and junction rules, resistor-capacitor circuits",
          P(IN12S, "current-electricity") + P(UK12S, "electricity") + P(AU11, "electrical-circuits") + P(BCS11, "dc-circuits"), own=[(450, "circuits2")]),
        U("magnetism-and-electromagnetism", 12, "Magnetism and Electromagnetism", "Magnetism and Electromagnetism",
          "Changing flux induces an emf", "Magnetic fields, forces on moving charges and currents, magnetic flux, Faraday’s and Lenz’s laws.",
          "Magnetic systems and fields, magnetic force on moving charges and current-carrying wires, magnetic fields of currents, magnetic flux, electromagnetic induction (Faraday’s and Lenz’s laws)",
          P(IN12S, "moving-charges-and-magnetism", "magnetism-and-matter", "electromagnetic-induction") + P(USP, "electromagnetism-and-induction", "electric-and-magnetic-fields")
          + P(AU12, "electromagnetism") + P(BCS12, "magnetic-forces-and-induction")),
        U("geometric-optics", 13, "Geometric Optics", "Geometric Optics",
          "Light bends at a boundary", "Reflection, refraction and Snell’s law, total internal reflection, images in mirrors and thin lenses.",
          "Reflection, images formed by mirrors, refraction and Snell’s law, total internal reflection, images formed by lenses, the thin lens and mirror equations, magnification",
          P(IN12S, "ray-optics-and-optical-instruments") + P(UK12S, "waves-and-optics") + P("ca-on/science/grade-10", "light-and-reflection", "refraction-and-lenses"),
          own=[(600, "optics2")], drop=r"New Cartesian|\bu = [−-]"),
        U("waves-sound-and-physical-optics", 14, "Waves, Sound, and Physical Optics", "Waves, Sound, and Physical Optics",
          "Waves interfere and diffract", "Wave properties, sound, standing waves, the Doppler effect, interference, double slits, diffraction and thin films.",
          "Properties of waves, periodic waves, sound, the Doppler effect, wave interference and standing waves, refraction, reflection and absorption, double-slit interference and diffraction gratings, thin-film interference",
          P(IN12S, "wave-optics") + P(IN11S, "waves") + P(ON12, "the-wave-nature-of-light") + P(USP, "wave-properties") + P(AU11, "waves")
          + P(BCS11, "waves-and-sound")),
        U("modern-physics", 15, "Modern Physics", "Modern Physics",
          "Light comes in photons", "Photons and the photoelectric effect, energy levels and spectra, matter waves, nuclear decay, half-life and mass–energy.",
          "Quantum theory and wave-particle duality, the photoelectric effect, energy levels and atomic spectra, blackbody radiation, de Broglie wavelength, mass-energy equivalence, properties of the nucleus, nuclear decay and half-life",
          P(IN12S, "dual-nature-of-radiation-and-matter", "atoms", "nuclei") + P(UK12S, "particles-and-quantum-phenomena") + P(UK13S, "nuclear-physics")
          + P(AU12, "quantum-theory") + P(ON12, "revolutions-in-modern-physics") + P(USP, "wave-particle-duality")),
    ]


SG1, SG2 = "sg/maths/jc-1", "sg/maths/jc-2"


def SGJ(base, *slugs):
    return ["%s/%s@sg_jc.py" % (base, x) for x in slugs]


def calculus_bc():
    return [
        U("integration-by-parts-partial-fractions-and-improper-integrals", 6, "Integration and Accumulation of Change",
          "Integration by Parts, Partial Fractions, and Improper Integrals", "Choose the technique by the integrand",
          "Integration by parts, linear partial fractions and improper integrals with infinite limits or unbounded integrands.",
          "Integrating using integration by parts, using linear partial fractions, evaluating improper integrals, selecting techniques for antidifferentiation (BC topics 6.11 to 6.14)",
          P(UK13M, "integration-techniques", "partial-fractions") + BC("integration-techniques") + SGJ(SG2, "integration-techniques", "partial-fractions"),
          short="Integration Techniques and Improper Integrals", own=[(350, "improper"), (40, "by_parts"), (250, "partial")]),
        U("eulers-method-and-logistic-models", 7, "Differential Equations", "Euler’s Method and Logistic Models",
          "Small steps along the slope field", "Approximating solutions with Euler’s method, and logistic growth, carrying capacity and the fastest growth rate.",
          "Approximating solutions using Euler’s method, exponential models, logistic models with differential equations (BC topics 7.5 and 7.9)",
          P(IN12M, "differential-equations"), short="Euler’s Method and Logistic Models", own=[(650, "euler"), (600, "logistic"), (120, "diffeq2")],
          drop=r"Cartesian|[Pp]arametric|x = [^,]*t\b"),
        U("parametric-equations-vectors-and-arc-length", 9, "Parametric Equations, Polar Coordinates, and Vector-Valued Functions",
          "Parametric Equations, Vectors, and Arc Length", "Divide dy/dt by dx/dt",
          "Derivatives of parametric curves, second derivatives, arc length, and the velocity, speed and acceleration of particles moving in the plane.",
          "Defining and differentiating parametric equations, second derivatives of parametric equations, arc lengths of curves given by parametric equations and y = f(x), defining and differentiating vector-valued functions, motion in the plane",
          P(UK13M, "parametric-and-differential-equations") + SGJ(SG2, "parametric-and-differential-equations") + P(PC, "vectors"),
          short="Parametric Equations and Vectors", own=[(850, "parametric")], drop=r"d[yP]/d[xt] = [^?]*[yP]\b|differential equation|separat"),
        U("polar-coordinates-and-area", 9, "Parametric Equations, Polar Coordinates, and Vector-Valued Functions",
          "Polar Coordinates and Polar Area", "Polar area is ½∫r² dθ",
          "Converting between polar and rectangular form, graphs of polar curves, slopes of polar curves and areas inside and between polar curves.",
          "Defining polar coordinates and differentiating in polar form, finding the area of a polar region or the area bounded by a single polar curve, finding the area of the region bounded by two polar curves",
          P(PC, "polar-coordinates", "complex-numbers-in-polar-form") + SGJ(SG2, "complex-numbers-in-polar-form"), short="Polar Coordinates", own=[(300, "polar")]),
        U("convergence-tests-for-infinite-series", 10, "Infinite Sequences and Series", "Convergence Tests for Infinite Series",
          "Pick the test that fits the terms", "Geometric and p-series, the nth-term, integral, comparison, ratio and alternating series tests, and error bounds.",
          "Defining convergent and divergent series, geometric series, the nth term test, integral test, harmonic series and p-series, comparison tests, alternating series test, ratio test, absolute and conditional convergence, alternating series error bound",
          P(UK13M, "sequences-and-series") + SGJ(SG1, "sequences-and-series") + P(A2, "sequences-and-series") + P(IN11M, "sequences-and-series"),
          short="Convergence Tests", own=[(500, "series")]),
        U("taylor-and-power-series", 10, "Infinite Sequences and Series", "Taylor and Power Series",
          "A power series is an infinite polynomial", "Taylor and Maclaurin polynomials, the Lagrange error bound, radius and interval of convergence and standard series.",
          "Finding Taylor polynomial approximations of functions, Lagrange error bound, radius and interval of convergence of power series, finding Taylor or Maclaurin series for a function, representing functions as power series",
          SGJ(SG1, "maclaurin-series", "binomial-expansion") + P(UK12M, "binomial-expansion"), short="Taylor and Power Series", own=[(600, "taylor")]),
    ]


def macro():
    return [
        U("basic-economic-concepts", 1, "Basic Economic Concepts", "Basic Economic Concepts", "Every choice has an opportunity cost",
          "Scarcity, opportunity cost, the production possibilities curve, comparative advantage and supply and demand.",
          "Scarcity, opportunity cost and the production possibilities curve, comparative advantage and gains from trade, demand, supply, market equilibrium, disequilibrium and changes in equilibrium",
          [], own=[(450, "opp_cost"), (18, "ppc"), (400, "sd_shift"), (300, "sd_price"), (20, "concepts")], text="e_basic"),
        U("economic-indicators-and-the-business-cycle", 2, "Economic Indicators and the Business Cycle", "Economic Indicators and the Business Cycle",
          "GDP measures final output", "GDP, real and nominal values, the CPI and inflation, unemployment and the business cycle.",
          "The circular flow and GDP, limitations of GDP, unemployment, price indices and inflation, costs of inflation, real versus nominal GDP, the business cycle",
          [], own=[(1250, "gdp")], text="e_indicators", short="Economic Indicators"),
        U("national-income-and-price-determination", 3, "National Income and Price Determination", "National Income and Price Determination",
          "AD and AS set output and prices", "Multipliers, aggregate demand, short- and long-run aggregate supply, equilibrium and fiscal policy.",
          "Aggregate demand, multipliers, short-run and long-run aggregate supply, equilibrium in the AD-AS model, changes in the AD-AS model, recessionary and inflationary gaps, fiscal policy, automatic stabilizers",
          [], own=[(850, "multiplier"), (367, "adas")], text="e_adas", short="National Income and Price Determination"),
        U("financial-sector", 4, "Financial Sector", "Financial Sector", "Banks create money by lending",
          "Money and its functions, banking and the money multiplier, the money market, monetary policy and the loanable funds market.",
          "Financial assets, nominal versus real interest rates, definition, measurement and functions of money, banking and the expansion of the money supply, the money market, monetary policy, the loanable funds market",
          [], own=[(800, "banking"), (450, "money2")], text="e_money"),
        U("long-run-consequences-of-stabilization-policies", 5, "Long-Run Consequences of Stabilization Policies",
          "Long-Run Consequences of Stabilization Policies", "No long-run trade-off",
          "Fiscal and monetary policy together, the Phillips curve, money growth and inflation, deficits and debt, crowding out and economic growth.",
          "Fiscal and monetary policy actions in the short run, the Phillips curve, money growth and inflation, government deficits and the national debt, crowding out, economic growth, public policy and economic growth",
          [], own=[(900, "longrun"), (250, "adas")], text="e_long", short="Long-Run Consequences of Policy"),
        U("open-economy-international-trade-and-finance", 6, "Open Economy—International Trade and Finance", "Open Economy: International Trade and Finance",
          "Exchange rates link economies", "The balance of payments, exchange rates, the foreign exchange market and the effects of policy on net exports and capital flows.",
          "Balance of payments accounts, exchange rates, the foreign exchange market, effect of changes in policies and economic conditions on the foreign exchange market, changes in the foreign exchange market and net exports, real interest rates and international capital flows",
          [], own=[(600, "openecon"), (600, "open3")], text="e_open", short="Open Economy"),
    ]


def micro():
    return [
        U("basic-economic-concepts", 1, "Basic Economic Concepts", "Basic Economic Concepts", "Decide at the margin",
          "Scarcity and opportunity cost, the production possibilities curve, comparative advantage, marginal analysis and consumer choice.",
          "Scarcity, resource allocation and economic systems, the production possibilities curve, comparative advantage and trade, cost-benefit analysis, marginal analysis and consumer choice",
          [], own=[(450, "opp_cost"), (550, "utility"), (20, "concepts"), (18, "ppc"), (150, "sd_shift")], text="u_basic"),
        U("supply-and-demand", 2, "Supply and Demand", "Supply and Demand", "Elasticity decides who pays",
          "Demand and supply, price elasticity, income and cross-price elasticity, consumer and producer surplus, taxes and price controls.",
          "Demand, supply, price elasticity of demand and supply, other elasticities, market equilibrium and consumer and producer surplus, market disequilibrium and changes in equilibrium, the effects of government intervention in markets, international trade and public policy",
          [], own=[(550, "elasticity"), (500, "surplus"), (8, "controls"), (150, "sd_price")], text="u_sd"),
        U("production-cost-and-the-perfect-competition-model", 3, "Production, Cost, and the Perfect Competition Model",
          "Production, Cost, and the Perfect Competition Model", "Produce where MR = MC",
          "Production and diminishing returns, short- and long-run costs, profit maximization, shutdown and long-run equilibrium in perfect competition.",
          "The production function, short-run production costs, long-run production costs, types of profit, profit maximization, firms’ short-run decisions to produce and long-run decisions to enter or exit a market, perfect competition",
          [], own=[(700, "costs"), (500, "competition")], text="u_cost", short="Production, Cost, and Perfect Competition"),
        U("imperfect-competition", 4, "Imperfect Competition", "Imperfect Competition", "Market power raises price",
          "Monopoly pricing and output, price discrimination, monopolistic competition, oligopoly and game theory.",
          "Introduction to imperfectly competitive markets, monopoly, price discrimination, monopolistic competition, oligopoly and game theory",
          [], own=[(600, "game"), (600, "monopoly")], text="u_imp"),
        U("factor-markets", 5, "Factor Markets", "Factor Markets", "Hire until MRP = MRC",
          "Derived demand, marginal revenue product, hiring decisions, the least-cost rule and monopsony.",
          "Introduction to factor markets, changes in factor demand and factor supply, profit-maximizing behavior in perfectly competitive factor markets, monopsonistic markets",
          [], own=[(1250, "factors")], text="u_factor"),
        U("market-failure-and-the-role-of-government", 6, "Market Failure and the Role of Government", "Market Failure and the Role of Government",
          "Externalities make markets miss", "Externalities and Pigouvian taxes, public goods, the effects of taxes, and income inequality.",
          "Socially efficient and inefficient market outcomes, externalities, public and private goods, the effects of government intervention in different market structures, inequality",
          [], own=[(650, "failure"), (550, "failure3")], text="u_fail", short="Market Failure and Government"),
    ]



def psych():
    def P(u):
        return [(900, "psy_terms%d" % u), (60, "psy_res%d" % u), (108, "psy_meth%d" % u), (340, "psy_stats%d" % u)]
    return [
        U("biological-bases-of-behavior", 1, "Biological Bases of Behavior", "Biological Bases of Behavior", "Behavior has biological roots",
          "Heredity, the nervous and endocrine systems, neurons, drugs, the brain, sleep and sensation.",
          "Interaction of heredity and environment, the nervous system and the endocrine system, the neuron and neural firing, the brain, sleep, sensation",
          [], own=P(1), text="p1"),
        U("cognition", 2, "Cognition", "Cognition", "Memory is rebuilt, not replayed",
          "Perception, thinking, problem solving and decision making, memory and intelligence.",
          "Perception, thinking, problem-solving, judgments and decision-making, introduction to memory, encoding, storing and retrieving memories, forgetting and other memory challenges, intelligence and achievement",
          [], own=P(2), text="p2"),
        U("development-and-learning", 3, "Development and Learning", "Development and Learning", "Consequences shape behavior",
          "Lifespan development, classical conditioning, operant conditioning and social learning.",
          "Themes and methods in developmental psychology, physical development across the lifespan, gender and sexual orientation, cognitive development, communication and language, social-emotional development, classical conditioning, operant conditioning, social, cognitive and neurological factors in learning",
          [], own=P(3), text="p3"),
        U("social-psychology-and-personality", 4, "Social Psychology and Personality", "Social Psychology and Personality", "Situations shape behavior",
          "Attribution, attitudes, conformity and obedience, group behavior, personality theories, motivation and emotion.",
          "Attribution theory and person perception, attitude formation and change, psychology of social situations, psychodynamic and humanistic theories of personality, social-cognitive and trait theories of personality, motivation, emotion",
          [], own=P(4), text="p4", short="Social Psychology and Personality"),
        U("mental-and-physical-health", 5, "Mental and Physical Health", "Mental and Physical Health", "Stress, disorders and treatment",
          "Health psychology, positive psychology, psychological disorders and their treatment.",
          "Introduction to health psychology, positive psychology, explaining and classifying psychological disorders, selection of categories of psychological disorders, treatment of psychological disorders",
          [], own=P(5), text="p5"),
    ]


def gov():
    def S(*sl):
        return ["us/social-studies/us-government/%s@us_ss.py us-government" % x for x in sl]

    def E(*sl):
        return ["us/social-studies/economics/%s@us_ss.py economics" % x for x in sl]
    return [
        U("foundations-of-american-democracy", 1, "Foundations of American Democracy", "Foundations of American Democracy", "Power is divided and checked",
          "Democratic ideals, the Articles and the Constitution, separation of powers, checks and balances and federalism.",
          "Ideals of democracy, types of democracy, government power and individual rights, challenges of the Articles of Confederation, ratification of the U.S. Constitution, principles of American government, relationship between the states and the federal government, constitutional interpretations of federalism, federalism in action",
          S("foundations-of-american-government", "principles-of-the-constitution", "federalism"),
          own=[(900, "gov_terms1"), (36, "gov_docs1"), (20, "gov_scen1"), (30, "gov_quotes"), (44, "gov_powers"), (90, "ss_docs"), (90, "ss_powers")], text="g1"),
        U("interactions-among-branches-of-government", 2, "Interactions Among Branches of Government", "Interactions Among Branches of Government",
          "Each branch checks the others", "Congress, the presidency, the courts and the bureaucracy, and how each branch checks the others.",
          "Congress: the Senate and the House, structures, powers and functions of Congress, congressional behavior, roles and powers of the president, checks on the presidency, expansion of presidential power, the judicial branch, legitimacy of the judicial branch, checks on the judicial branch, the bureaucracy, discretionary and rule-making authority, holding the bureaucracy accountable",
          S("congress-and-the-legislative-branch", "the-presidency-and-the-executive-branch", "the-courts-and-the-judicial-branch"),
          own=[(900, "gov_terms2"), (32, "gov_docs2"), (15, "gov_scen2"), (44, "gov_powers"), (56, "gov_budget")], text="g2", short="Interactions Among Branches"),
        U("civil-liberties-and-civil-rights", 3, "Civil Liberties and Civil Rights", "Civil Liberties and Civil Rights", "Rights protect people from government",
          "The Bill of Rights, the First Amendment, selective incorporation, the rights of the accused and equal protection.",
          "The Bill of Rights, First Amendment freedom of religion, speech and press, Second Amendment, amendments balancing individual freedom with public order and safety, selective incorporation, due process and the rights of the accused, due process and the right to privacy, social movements and equal protection, government responses to social movements, balancing minority and majority rights, affirmative action",
          S("civil-liberties-and-civil-rights", "the-bill-of-rights-and-amendments"),
          own=[(900, "gov_terms3"), (52, "gov_docs3"), (40, "gov_scen3"), (150, "ss_amend"), (120, "ss_cases")], text="g3"),
        U("american-political-ideologies-and-beliefs", 4, "American Political Ideologies and Beliefs", "American Political Ideologies and Beliefs",
          "Polls measure public opinion", "Political socialization, public opinion polls, ideologies and their effect on economic and social policy.",
          "American attitudes about government and politics, political socialization, changes in ideology, influence of political events on ideology, measuring public opinion, evaluating public opinion data, ideologies of political parties, ideology and policymaking, ideology and economic policy, ideology and social policy",
          S("citizenship-and-civic-participation") + E("gdp-inflation-and-fiscal-policy", "money-banking-and-the-federal-reserve", "economic-systems"),
          own=[(900, "gov_terms4"), (260, "gov_poll"), (56, "gov_budget")], text="g4", short="Political Ideologies and Beliefs"),
        U("political-participation", 5, "Political Participation", "Political Participation", "Linkage institutions connect people",
          "Voting and turnout, parties, interest groups, elections, campaign finance and the media.",
          "Voting rights and models of voting behavior, voter turnout, political parties, how and why political parties change and adapt, third-party politics, interest groups influencing policymaking, groups influencing policy outcomes, electing a president, congressional elections, modern campaigns, campaign finance, the media, changing media",
          S("elections-parties-and-voting", "citizenship-and-civic-participation"),
          own=[(900, "gov_terms5"), (12, "gov_docs5"), (10, "gov_scen5"), (150, "gov_poll"), (200, "gov_turnout"), (120, "gov_ec")], text="g5"),
    ]


def hug():
    def W(*sl):
        return ["us/social-studies/world-geography/%s@us_ss.py world-geography" % x for x in sl]

    def E(*sl):
        return ["us/social-studies/economics/%s@us_ss.py economics" % x for x in sl]
    T = lambda u: (900, "hug_terms%d" % u)
    return [
        U("thinking-geographically", 1, "Thinking Geographically", "Thinking Geographically", "Every map distorts something",
          "Maps, scale, geographic data, spatial concepts and regions.",
          "Introduction to maps, geographic data, the power of geographic data, spatial concepts, human–environmental interaction, scales of analysis, regional analysis",
          W("maps-and-geographic-tools", "the-americas", "europe-and-russia"), own=[T(1), (420, "hug_scale")], text="h1"),
        U("population-and-migration-patterns-and-processes", 2, "Population and Migration Patterns and Processes", "Population and Migration",
          "Development changes birth and death rates", "Density, population composition and growth, the demographic transition, population policies and migration.",
          "Population distribution, consequences of population distribution, population composition, population dynamics, the demographic transition model, Malthusian theory, population policies, women and demographic change, aging populations, causes of migration, forced and voluntary migration, effects of migration",
          W("population-and-migration"), own=[T(2), (230, "hug_density"), (260, "hug_rates"), (150, "hug_dependency")], text="h2",
          short="Population and Migration"),
        U("cultural-patterns-and-processes", 3, "Cultural Patterns and Processes", "Cultural Patterns and Processes", "Culture spreads in different ways",
          "Culture, cultural landscapes, diffusion, language, religion and globalization.",
          "Introduction to culture, cultural landscapes, cultural patterns, types of diffusion, historical causes of diffusion, contemporary causes of diffusion, diffusion of religion and language, effects of diffusion",
          W("culture-and-political-geography", "africa-and-southwest-asia", "asia-and-oceania"), own=[T(3)], text="h3"),
        U("political-patterns-and-processes", 4, "Political Patterns and Processes", "Political Patterns and Processes", "States and nations do not always match",
          "States and nations, sovereignty, colonialism, boundaries, forms of government, devolution and supranationalism.",
          "Introduction to political geography, political processes, political power and territoriality, defining political boundaries, the function of political boundaries, internal boundaries, forms of governance, defining devolutionary factors, challenges to sovereignty, consequences of centrifugal and centripetal forces",
          W("culture-and-political-geography", "europe-and-russia", "africa-and-southwest-asia", "asia-and-oceania"), own=[T(4)], text="h4", short="Political Patterns"),
        U("agriculture-and-rural-land-use", 5, "Agriculture and Rural Land-Use Patterns and Processes", "Agriculture and Rural Land-Use",
          "Distance to market shapes land use", "Agricultural hearths and revolutions, farming types, rural settlement, von Thünen, agribusiness and sustainability.",
          "Introduction to agriculture, settlement patterns and survey methods, agricultural origins and diffusions, the Second Agricultural Revolution, the Green Revolution, agricultural production regions, spatial organization of agriculture, von Thünen model, the global system of agriculture, consequences of agricultural practices, challenges of contemporary agriculture, women in agriculture",
          W("resources-and-economic-geography", "climate-and-biomes"), own=[T(5), (8, "hug_vonthunen"), (100, "hug_density"), (33, "hug_farmtype"), (22, "hug_hearth"), (200, "hug_yield")], text="h5", short="Agriculture and Rural Land-Use"),
        U("cities-and-urban-land-use", 6, "Cities and Urban Land-Use Patterns and Processes", "Cities and Urban Land-Use",
          "Cities grow from site and situation", "Urban growth, urban systems, rank-size and primate cities, urban models, housing and sustainability.",
          "The origin and influences of urbanization, cities across the world, cities and globalization, the size and distribution of cities, the internal structure of cities, density and land use, infrastructure, urban sustainability, urban data, challenges of urban changes, challenges of urban sustainability",
          W("the-americas", "asia-and-oceania", "population-and-migration"), own=[T(6), (230, "hug_ranksize"), (100, "hug_density")], text="h6", short="Cities and Urban Land-Use"),
        U("industrial-and-economic-development", 7, "Industrial and Economic Development Patterns and Processes", "Industrial and Economic Development",
          "Development is measured many ways", "Industrialization, economic sectors, Weber’s model, measures and theories of development, trade and sustainability.",
          "The Industrial Revolution, economic sectors and patterns, measures of development, women and economic development, theories of development, trade and the world economy, changes as a result of the world economy, sustainable development",
          W("resources-and-economic-geography") + E("business-and-labor", "economic-systems"),
          own=[T(7), (20, "hug_weber"), (56, "hug_sectors"), (56, "hug_hdi"), (64, "hug_jobs"), (120, "opp_cost")], text="h7", short="Industrial and Economic Development"),
    ]

def ush():
    def H(*sl):
        return ["us/social-studies/us-history/%s@us_ss.py us-history" % x for x in sl]

    def O(p, ev=300, extra=()):
        return [(900, "ush_terms%d" % p), (ev, "ush_events%d" % p), (80, "ush_cause%d" % p), (60, "ush_people%d" % p),
                (40, "ush_period%d" % p)] + ([(20, "ush_quotes%d" % p)] if p > 1 else []) + list(extra)
    return [
        U("period-1-1491-1607", 1, "Period 1: 1491–1607", "Period 1: 1491–1607", "Contact changed both hemispheres",
          "Native societies, European exploration, the Columbian Exchange and Spanish colonization.",
          "Native American societies before European contact, European exploration in the Americas, the Columbian Exchange, labor, slavery and caste in the Spanish colonial system, cultural interactions between Europeans, Native Americans and Africans",
          [], own=O(1, 420), text="u1", short="Period 1: 1491–1607"),
        U("period-2-1607-1754", 2, "Period 2: 1607–1754", "Period 2: 1607–1754", "Colonies grew in different ways",
          "Colonial regions, labor and slavery, Native relations, religion and British imperial policy.",
          "European colonization, the regions of British colonies, transatlantic trade, interactions between American Indians and Europeans, slavery in the British colonies, colonial society and culture",
          H("colonial-america-and-the-revolution"), own=O(2, 360), text="u2", short="Period 2: 1607–1754"),
        U("period-3-1754-1800", 3, "Period 3: 1754–1800", "Period 3: 1754–1800", "Taxes led to independence",
          "The French and Indian War, the Revolution, the Articles, the Constitution and the early republic.",
          "The Seven Years’ War, taxation without representation, philosophical foundations of the American Revolution, the American Revolution, the influence of revolutionary ideals, the Articles of Confederation, the Constitutional Convention and debates over ratification, the Constitution, shaping a new republic, developing an American identity, movement in the early republic",
          H("colonial-america-and-the-revolution", "the-constitution-and-the-early-republic"), own=O(3, 260), text="u3", short="Period 3: 1754–1800"),
        U("period-4-1800-1848", 4, "Period 4: 1800–1848", "Period 4: 1800–1848", "Markets and democracy expanded",
          "Jeffersonian and Jacksonian politics, the market revolution, reform, westward expansion and slavery.",
          "The rise of political parties and the era of Jefferson, politics and regional interests, America on the world stage, market revolution, expanding democracy, Jackson and federal power, the development of an American culture, the Second Great Awakening, reform movements, African Americans in the early republic, the society of the South in the early republic",
          H("the-constitution-and-the-early-republic", "westward-expansion-and-reform"), own=O(4, 260), text="u4", short="Period 4: 1800–1848"),
        U("period-5-1844-1877", 5, "Period 5: 1844–1877", "Period 5: 1844–1877", "Expansion split the nation",
          "Manifest Destiny, the sectional crisis, the Civil War and Reconstruction.",
          "Manifest Destiny, the Mexican–American War, the Compromise of 1850, sectional conflict, failure of compromise, election of 1860 and secession, military conflict in the Civil War, government policies during the Civil War, Reconstruction, failure of Reconstruction",
          H("westward-expansion-and-reform", "civil-war-and-reconstruction"), own=O(5, 260), text="u5", short="Period 5: 1844–1877"),
        U("period-6-1865-1898", 6, "Period 6: 1865–1898", "Period 6: 1865–1898", "Industry remade the nation",
          "Industry and big business, labor, immigration and cities, the West and Native Americans, the Gilded Age and Populism.",
          "Westward expansion: economic development, social and cultural development, the New South, technological innovation, the rise of industrial capitalism, labor in the Gilded Age, immigration and migration, responses to immigration, development of the middle class, reform in the Gilded Age, controversies over the role of government, politics in the Gilded Age",
          H("industrialization-and-immigration", "civil-war-and-reconstruction"), own=O(6, 260), text="u6", short="Period 6: 1865–1898"),
        U("period-7-1890-1945", 7, "Period 7: 1890–1945", "Period 7: 1890–1945", "Government grew to meet crises",
          "The Progressive Era, imperialism, World War I, the 1920s, the Depression, the New Deal and World War II.",
          "Imperialism, the Spanish–American War, the Progressives, World War I, the 1920s: innovations, cultures and migration, the Great Depression, the New Deal, interwar foreign policy, World War II: mobilization and military, postwar diplomacy",
          H("progressive-era-and-imperialism", "world-war-i-and-the-1920s", "great-depression-and-the-new-deal", "world-war-ii"), own=O(7, 180), text="u7", short="Period 7: 1890–1945"),
        U("period-8-1945-1980", 8, "Period 8: 1945–1980", "Period 8: 1945–1980", "Containment and civil rights",
          "The Cold War, civil rights movements, postwar society, the Great Society, Vietnam and the 1970s.",
          "The Cold War from 1945 to 1980, the Red Scare, economy after 1945, culture after 1945, early steps in the civil rights movement, America as a world power, the Vietnam War, the Great Society, the African American civil rights movement, the civil rights movement expands, youth culture of the 1960s, the environment and natural resources, society in transition",
          H("the-cold-war", "the-civil-rights-movement", "modern-america"), own=O(8, 220), text="u8", short="Period 8: 1945–1980"),
        U("period-9-1980-present", 9, "Period 9: 1980–Present", "Period 9: 1980–Present", "Conservatism and globalization",
          "The conservative resurgence, the end of the Cold War, the War on Terror, globalization and demographic change.",
          "Reagan and conservatism, the end of the Cold War, a changing economy, migration and immigration in the 1990s and 2000s, challenges of the twenty-first century",
          H("modern-america", "the-cold-war"), own=O(9, 360), text="u9", short="Period 9: 1980–Present"),
    ]


def wh():
    def W(*sl):
        return ["us/social-studies/world-history/%s@us_ss.py world-history" % x for x in sl]

    def O(p, ev=300):
        return [(900, "wh_terms%d" % p), (ev, "wh_events%d" % p), (80, "wh_cause%d" % p), (60, "wh_people%d" % p),
                (40, "wh_period%d" % p)] + ([(20, "wh_quotes%d" % p)] if p in (5, 6, 7, 8, 9) else [])
    return [
        U("the-global-tapestry", 1, "The Global Tapestry (c. 1200–1450)", "The Global Tapestry", "States grew in every region",
          "Song China, Dar al-Islam, South and Southeast Asia, the Americas, Africa and Europe from 1200 to 1450.",
          "Developments in East Asia, Dar al-Islam, South and Southeast Asia, state building in the Americas, state building in Africa, developments in Europe, comparison in the period from c. 1200 to c. 1450",
          W("the-middle-ages", "classical-asia-and-world-religions"), own=O(1, 300), text="w1"),
        U("networks-of-exchange", 2, "Networks of Exchange (c. 1200–1450)", "Networks of Exchange", "Trade carried goods and ideas",
          "The Silk Roads, the Mongol Empire, Indian Ocean and trans-Saharan trade and the effects of exchange.",
          "The Silk Roads, the Mongol Empire and the making of the modern world, exchange in the Indian Ocean, trans-Saharan trade routes, cultural consequences of connectivity, environmental consequences of connectivity, comparison of economic exchange",
          W("the-middle-ages", "classical-asia-and-world-religions"), own=O(2, 420), text="w2"),
        U("land-based-empires", 3, "Land-Based Empires (c. 1450–1750)", "Land-Based Empires", "Gunpowder built empires",
          "The Ottoman, Safavid and Mughal empires, Qing China, Tokugawa Japan and Russia and how rulers held power.",
          "Empires expand, empires: administration, empires: belief systems, comparison in land-based empires",
          W("renaissance-and-reformation", "exploration-and-empires"), own=O(3, 420), text="w3"),
        U("transoceanic-interconnections", 4, "Transoceanic Interconnections (c. 1450–1750)", "Transoceanic Interconnections", "Oceans linked the world",
          "Maritime exploration, the Columbian Exchange, maritime empires, the Atlantic slave trade and resistance.",
          "Technological innovations, exploration: causes and events, the Columbian Exchange, maritime empires established, maritime empires maintained and developed, internal and external challenges to state power, changing social hierarchies, continuity and change",
          W("exploration-and-empires", "renaissance-and-reformation"), own=O(4, 380), text="w4"),
        U("revolutions", 5, "Revolutions (c. 1750–1900)", "Revolutions", "New ideas sparked revolutions",
          "The Enlightenment, the Atlantic revolutions, nationalism and the Industrial Revolution and its effects.",
          "The Enlightenment, nationalism and revolutions, industrial revolution begins, industrialization spreads, technology of the industrial age, industrialization: government’s role, economic developments and innovations, reactions to the industrial economy, society and the industrial age, continuity and change",
          W("enlightenment-and-revolutions", "industrial-revolution-and-imperialism"), own=O(5, 360), text="w5"),
        U("consequences-of-industrialization", 6, "Consequences of Industrialization (c. 1750–1900)", "Consequences of Industrialization", "Industry drove empire",
          "Imperialism, resistance, export economies and global migration.",
          "Rationales for imperialism, state expansion, indigenous responses to state expansion, global economic development, economic imperialism, causes of migration, effects of migration, causation in the imperial age",
          W("industrial-revolution-and-imperialism"), own=O(6, 300), text="w6", short="Consequences of Industrialization"),
        U("global-conflict", 7, "Global Conflict (c. 1900–present)", "Global Conflict", "Total war reshaped the world",
          "World War I, revolutions, the Depression, the interwar years, World War II and mass atrocities.",
          "Shifting power after 1900, causes of World War I, conducting World War I, economy in the interwar period, unresolved tensions after World War I, causes of World War II, conducting World War II, mass atrocities, causation in global conflict",
          W("the-world-wars"), own=O(7, 380), text="w7"),
        U("cold-war-and-decolonization", 8, "Cold War and Decolonization (c. 1900–present)", "Cold War and Decolonization", "Superpowers and new nations",
          "The Cold War, decolonization, newly independent states, communist China and the end of the Cold War.",
          "Setting the stage for the Cold War and decolonization, the Cold War, effects of the Cold War, spread of communism after 1900, decolonization after 1900, newly independent states, global resistance to established power structures, end of the Cold War",
          W("the-cold-war-and-the-modern-world", "the-world-wars"), own=O(8, 400), text="w8", short="Cold War and Decolonization"),
        U("globalization", 9, "Globalization (c. 1900–present)", "Globalization", "The world grew more connected",
          "Science and the environment, economic globalization, global institutions, rights movements and culture.",
          "Advances in technology and exchange after 1900, technological advances and limitations after 1900: disease, technology and the environment, economics in the global age, calls for reform and responses after 1900, globalized culture after 1900, resistance to globalization after 1900, institutions developing in a globalized world",
          W("the-cold-war-and-the-modern-world"), own=O(9, 400), text="w9"),
    ]


def CSP(*sl):
    return ["us/computer-science/ap-computer-science-principles/%s@us_cs.py ap-computer-science-principles" % x for x in sl]


def CSA(*sl):
    return ["us/computer-science/ap-computer-science-a/%s@us_cs.py ap-computer-science-a" % x for x in sl]


def INTRO(*sl):
    return ["us/computer-science/intro-to-computer-science/%s@us_cs.py intro-to-computer-science" % x for x in sl]


def UB(slug, n, dom, title, kb, ks, std, src, short=None, own=None, drop=None):
    u = U(slug, n, dom, title, kb, ks, std, src, short=short, own=own, drop=drop)
    u["code"] = "Big Idea %d: %s" % (n, dom)
    return u


def csp():
    return [
        UB("creative-development", 1, "Creative Development", "Creative Development", "Programs are built, tested and fixed",
           "Collaboration, program purpose and function, the design process, and finding and fixing errors.",
           "Collaboration, program function and purpose, program design and development, identifying and correcting errors (syntax, logic, run-time and overflow errors, testing)",
           CSP("collaboration-and-program-design", "identifying-and-correcting-errors")),
        UB("data", 2, "Data", "Data", "Bits can represent anything",
           "Binary numbers and overflow, lossless and lossy compression, and extracting information from data.",
           "Binary numbers, data compression, extracting information from data, using programs with data",
           CSP("binary-numbers-and-overflow", "data-compression", "extracting-information-from-data")),
        UB("variables-conditionals-and-iteration", 3, "Algorithms and Programming", "Variables, Conditionals and Iteration", "Trace the code line by line",
           "Variables and assignment, expressions, strings, Boolean expressions, conditionals, nested conditionals and loops.",
           "Variables and assignments, data abstraction, mathematical expressions, strings, Boolean expressions, conditionals, nested conditionals, iteration, developing algorithms",
           CSP("variables-and-expressions", "boolean-expressions-and-conditionals", "iteration", "developing-algorithms"),
           short="Variables, Conditionals and Iteration"),
        UB("lists-procedures-and-algorithms", 3, "Algorithms and Programming", "Lists, Procedures and Algorithms", "Lists start at index 1",
           "Lists and list traversal, procedures and parameters, libraries, searching, efficiency, simulations and random values.",
           "Lists, binary search, calling procedures, developing procedures, libraries, random values, simulations, algorithmic efficiency, undecidable problems",
           CSP("lists", "procedures-and-libraries", "searching-and-algorithmic-efficiency", "simulations-and-random-values"),
           short="Lists, Procedures and Algorithms"),
        UB("computer-systems-and-networks", 4, "Computer Systems and Networks", "Computer Systems and Networks", "Redundancy keeps the Internet working",
           "The Internet and its protocols, fault tolerance, and parallel and distributed computing with speedup.",
           "The Internet, fault tolerance, parallel and distributed computing",
           CSP("the-internet", "fault-tolerance", "parallel-and-distributed-computing") + INTRO("networks-and-topologies", "protocols-and-layers")),
        UB("impact-of-computing", 5, "Impact of Computing", "Impact of Computing", "Every innovation has trade-offs",
           "Beneficial and harmful effects, the digital divide, bias, crowdsourcing, legal and ethical concerns, and safe computing.",
           "Beneficial and harmful effects, digital divide, computing bias, crowdsourcing, legal and ethical concerns, safe computing",
           CSP("beneficial-and-harmful-effects", "computing-bias-and-crowdsourcing", "legal-and-ethical-concerns", "safe-computing") + INTRO("ethics-law-and-the-environment", "network-security")
           + ["us/computer-science/grade-7/cyber-security@us_cs.py grade-7", "us/computer-science/grade-8/encryption@us_cs.py grade-8", "us/computer-science/grade-6/online-safety-and-digital-citizenship@us_cs.py grade-6"]),
    ]


def csa():
    return [
        U("using-objects-and-methods", 1, "Using Objects and Methods", "Using Objects and Methods", "Types decide what an expression does",
          "Primitive types, casting, the Math class, objects and references, and String methods.",
          "Algorithms and Java, variables and primitive data types, expressions and output, assignment and input, casting and range of variables, compound assignment operators, application program interface and libraries, documentation with comments, method signatures, calling class methods, Math class, objects: instances of classes, object creation and storage, calling instance methods, String manipulation, String methods",
          CSA("variables-and-primitive-types", "casting-and-ranges", "the-math-class", "objects-and-references", "string-methods")),
        U("selection-and-iteration", 2, "Selection and Iteration", "Selection and Iteration", "Trace the loop one pass at a time",
          "Boolean expressions, if statements, comparing objects, while and for loops, String algorithms and nested loops.",
          "Algorithms with selection and repetition, Boolean expressions, if statements, nested if statements, compound Boolean expressions, comparing Boolean expressions, while loops, for loops, implementing selection and iteration algorithms, implementing String algorithms, nested iteration, informal run-time analysis",
          CSA("boolean-expressions-and-if-statements", "equivalent-boolean-expressions-and-comparing-objects", "while-and-for-loops", "string-algorithms-and-nested-loops")),
        U("class-creation", 3, "Class Creation", "Class Creation", "A class bundles data with behavior",
          "Writing classes with constructors and methods, encapsulation, scope, static variables and this.",
          "Abstraction and program design, impact of program design, anatomy of a class, constructors, methods: how to write them, methods: passing and returning references of an object, class variables and methods, scope and access, this keyword",
          CSA("writing-classes", "methods-scope-and-static", "objects-and-references")),
        U("arrays-arraylists-and-text-files", 4, "Data Collections", "Arrays, ArrayLists and Text Files", "Indexes run from 0 to length − 1",
          "Arrays and array algorithms, ArrayList methods and traversals, wrapper classes and reading text files.",
          "Ethical and social issues around data collection, introduction to using data sets, array creation and access, array traversals, implementing array algorithms, using text files, wrapper classes, ArrayList methods, ArrayList traversals, implementing ArrayList algorithms",
          CSA("arrays", "arraylist", "text-files-wrappers-and-data"), short="Arrays, ArrayLists and Text Files"),
        U("2d-arrays-searching-sorting-and-recursion", 4, "Data Collections", "2D Arrays, Searching, Sorting and Recursion", "Row first, then column",
          "2D array traversal, linear and binary search, selection and insertion sort, merge sort and recursion.",
          "2D array creation and access, 2D array traversals, implementing 2D array algorithms, searching algorithms, sorting algorithms, recursion, recursive searching and sorting",
          CSA("2d-arrays", "searching-and-sorting", "recursion"), short="2D Arrays, Searching, Sorting and Recursion"),
    ]


def physc_mech():
    p1 = {u["slug"]: u for u in physics1()}

    def C(slug, n, title, kb, ks, own, extra=()):
        u = p1[slug]
        v = U(slug, n, u["dom"], title, kb, ks, u["std"] + ", using calculus where needed", list(u["src"]) + list(extra), short=u["short"], own=own, text="c%d" % n)
        v["k0"] = 100
        return v
    return [
        C("kinematics", 1, "Kinematics", "Velocity is dx/dt, acceleration dv/dt", "Motion in one and two dimensions with derivatives and integrals, drag, projectiles and relative motion.",
          [(650, "pc_kin")]),
        C("force-and-translational-dynamics", 2, "Force and Translational Dynamics", "Net force equals ma", "Newton’s laws, friction, inclines, Atwood machines, circular motion, drag and time-varying forces.",
          [(650, "pc_dyn")]),
        C("work-energy-and-power", 3, "Work, Energy, and Power", "Work is the integral of F dx", "Work by variable forces, springs, potential energy curves and F = −dU/dx, conservation of energy and power.",
          [(650, "pc_work")]),
        C("linear-momentum", 4, "Linear Momentum", "Impulse is the area under F(t)", "Impulse integrals, center of mass of particles and rods, elastic and inelastic collisions and the ballistic pendulum.",
          [(650, "pc_mom")]),
        C("torque-and-rotational-dynamics", 5, "Torque and Rotational Dynamics", "Torque equals Iα", "Moment of inertia, the parallel-axis theorem, torque, rotational kinematics and massive pulleys.",
          [(650, "pc_rot"), (150, "rot_kin"), (120, "torque")]),
        C("energy-and-momentum-of-rotating-systems", 6, "Energy and Momentum of Rotating Systems", "Rolling adds rotational energy", "Rolling without slipping, rotational kinetic energy, angular momentum and its conservation.",
          [(600, "pc_rot2"), (200, "rot_energy"), (150, "ang_mom")]),
        C("oscillations", 7, "Oscillations", "x(t) = A cos(ωt + φ)", "Simple harmonic motion from x(t), springs, physical pendulums, maximum speed and acceleration, and energy.",
          [(550, "pc_osc"), (200, "shm"), (300, "shm2")]),
    ]


def physc_em():
    p2 = {u["slug"]: u for u in physics2()}

    def C(n, slug, dom, kb, ks, std, src, own):
        v = U(slug, n, dom, dom, kb, ks, std, src, own=own, text="c%d" % n)
        v["k0"] = 100
        return v
    return [
        C(8, "electric-charges-fields-and-gausss-law", "Electric Charges, Fields, and Gauss’s Law", "Flux equals enclosed charge over ε₀",
          "Coulomb’s law, electric fields of point and continuous charges, flux and Gauss’s law for spheres, lines and planes.",
          "Charge and electric force, electric fields, electric fields of continuous charge distributions, electric flux, Gauss’s law",
          p2["electric-force-field-and-potential"]["src"], [(700, "pc_gauss")]),
        C(9, "electric-potential", "Electric Potential", "E is −dV/dx", "Electric potential of point charges, potential difference, potential energy and finding E from V.",
          "Electric potential energy, electric potential, electric potential from continuous charges, conservation of electric energy",
          p2["electric-force-field-and-potential"]["src"], [(700, "pc_pot")]),
        C(10, "conductors-and-capacitors", "Conductors and Capacitors", "C = ε₀A/d, U = ½CV²",
          "Conductors in equilibrium, capacitance, series and parallel capacitors, energy storage and dielectrics.",
          "Electrostatics with conductors, redistribution of charge between conductors, capacitors, dielectrics",
          P(IN12S, "electrostatic-potential-and-capacitance") + P(UK13S, "capacitors-and-magnetic-fields"), [(680, "pc_cap")]),
        C(11, "electric-circuits", "Electric Circuits", "τ = RC sets the timing",
          "Current, resistance, Ohm’s law, Kirchhoff’s rules, power and RC circuits that charge and discharge.",
          "Electric current, simple circuits, resistance and resistivity, electric power, compound direct current circuits, Kirchhoff’s loop rule, Kirchhoff’s junction rule, resistor-capacitor (RC) circuits",
          p2["electric-circuits"]["src"], [(450, "pc_rc"), (300, "circuits2")]),
        C(12, "magnetic-fields-and-electromagnetism", "Magnetic Fields and Electromagnetism", "Ampère’s law gives B = μ₀I/(2πr)",
          "Forces on moving charges and wires, Biot–Savart and Ampère’s law for wires, loops and solenoids.",
          "Magnetism and moving charges, magnetic fields of current-carrying wires and the Biot–Savart law, Ampère’s law",
          P(IN12S, "moving-charges-and-magnetism", "magnetism-and-matter") + P(USP, "electric-and-magnetic-fields") + P(BCS12, "magnetic-forces-and-induction"), [(700, "pc_mag")]),
        C(13, "electromagnetic-induction", "Electromagnetic Induction", "emf equals −dΦ/dt",
          "Magnetic flux, Faraday’s and Lenz’s laws, motional emf, inductance, RL and LC circuits.",
          "Magnetic flux, electromagnetic induction, induced currents and magnetic forces, inductance, magnetic energy, resistor-inductor (LR) circuits, LC circuits",
          P(IN12S, "electromagnetic-induction", "alternating-current") + P(USP, "electromagnetism-and-induction") + P(AU12, "electromagnetism"), [(600, "pc_ind")]),
    ]


def ELA(g, *sl):
    return ["us/ela/%s/%s@ela_run.py %s" % (g, x, g) for x in sl]


def UKE(y, *sl):
    return ["uk/english/year-%d/%s@uk_eng.py year-%d" % (y, x, y) for x in sl]


def SAT(*sl):
    return ["us/sat/reading-and-writing/%s@us_sat.py reading-and-writing" % x for x in sl]


def ACT(*sl):
    return ["us/act/english/%s@us_act.py english" % x for x in sl]


def US(slug, n, dom, title, kb, ks, std, src, own, text):
    u = U(slug, n, dom, title, kb, ks, std, src, own=own, text=text)
    u["code"] = dom
    return u


def eng_lang():
    return [
        US("rhetorical-situation", 1, "Rhetorical Situation", "Rhetorical Situation", "Who speaks, to whom, why now?",
           "Exigence, audience, purpose, context and the speaker’s choices, and the appeals to ethos, pathos and logos.",
           "Explain how writers’ choices reflect the components of the rhetorical situation: exigence, audience, writer, purpose, context and message",
           ELA("grade-7", "authors-point-of-view") + ELA("grades-9-10", "rhetorical-appeals") + SAT("text-structure-and-purpose") + UKE(7, "purpose-and-text-types", "formal-and-informal-language"),
           [(450, "lang_situation"), (80, "lang_sit"), (100, "lang_excerpt")], "l1"),
        US("claims-and-evidence", 2, "Claims and Evidence", "Claims and Evidence", "Evidence must fit the claim",
           "Kinds of claims, kinds of evidence, commentary, qualifiers, counterarguments, concessions and rebuttals.",
           "Identify and describe the claims and evidence of an argument; analyze how writers use evidence to support claims and address counterarguments",
           ELA("grade-6", "claims-and-evidence") + ELA("grade-8", "relevant-and-irrelevant-evidence", "conflicting-information") + ELA("grades-11-12", "argument-structure", "evaluating-sources")
           + SAT("command-of-evidence-textual"), [(26, "lang_claimtype"), (24, "lang_evidence"), (140, "lang_clm")], "l2"),
        US("reasoning-and-organization", 3, "Reasoning and Organization", "Reasoning and Organization", "Transitions show the line of reasoning",
           "The line of reasoning, methods of development, transitions, inductive and deductive reasoning, and logical fallacies.",
           "Describe the line of reasoning and explain whether it supports the argument’s thesis; explain how the organization of a text creates unity and coherence",
           ELA("grades-9-10", "logical-fallacies") + ELA("grade-7", "evaluating-arguments") + SAT("transitions", "rhetorical-synthesis") + ACT("organization-and-development")
           + UKE(7, "discourse-markers"), [(27, "lang_fallacy"), (12, "lang_mode"), (48, "lang_transition"), (160, "lang_org")], "l3"),
        US("style", 4, "Style", "Style: Diction, Syntax and Devices", "Every choice creates an effect",
           "Diction, connotation, syntax, tone and rhetorical devices such as anaphora, antithesis and chiasmus, and their effects.",
           "Explain how word choice, comparisons, syntax and other stylistic choices contribute to the writer’s purpose and tone",
           ELA("grades-11-12", "advanced-rhetorical-devices", "sentence-variety-and-syntax", "hyperbole-paradox-and-understatement", "satire-and-irony")
           + ELA("grades-9-10", "tone-and-word-choice", "nuances-in-word-meaning", "parallel-structure", "euphemism-and-oxymoron") + ELA("grade-8", "shades-of-connotation")
           + UKE(9, "rhetorical-devices") + UKE(8, "persuasive-techniques"), [(200, "lang_dev"), (100, "lang_excerpt")], "l4"),
        US("revision-and-conventions", 5, "Revision and Conventions", "Revision and Conventions", "Revise for the reader",
           "Choosing revisions that keep the line of reasoning clear, concise wording, and punctuation of sentence boundaries.",
           "Explain how the writer’s choices in organization, evidence and language affect a draft; apply the conventions of Standard English in revising writing",
           SAT("boundaries", "form-structure-and-sense") + ACT("concision-and-word-choice", "punctuation", "usage", "sentence-structure")
           + ELA("grades-11-12", "contested-usage", "commonly-confused-words") + ELA("grades-9-10", "semicolons-and-conjunctive-adverbs", "colons")
           + ELA("grade-7", "concise-language"), [], "l5"),
    ]


def eng_lit():
    return [
        US("character-and-setting", 1, "Character and Setting", "Character and Setting", "Actions reveal character",
           "Direct and indirect characterization, motivation, foils, round, flat, static and dynamic characters, and how setting shapes a story.",
           "Identify and describe what specific textual details reveal about a character, that character’s perspective and motives, and the function of setting",
           ELA("grade-8", "dialogue-and-character") + UKE(8, "characterisation") + ELA("grade-7", "theme") + ELA("grade-6", "narrators-point-of-view")
           + UKE(9, "genre-conventions") + UKE(10, "sensory-description") + ELA("grade-3", "character-traits-and-feelings"),
           [(100, "lit_char"), (60, "lit_excerpt"), (200, "lit_all")], "t1"),
        US("poetry-structure-and-sound", 2, "Structure", "Poetry: Structure, Meter and Sound", "Name the foot, then count the feet",
           "Lines and stanzas, meter, rhyme schemes, sound devices and forms such as the sonnet, villanelle, ode and blank verse.",
           "Explain the function of structure in a text, including line, stanza, meter, rhyme and the forms of poetry",
           ELA("grade-7", "sound-devices-in-poetry") + UKE(7, "poetic-forms") + UKE(9, "poetic-devices", "advanced-literary-devices") + ELA("grade-4", "poems-drama-and-prose")
           + ELA("grade-5", "figurative-language"),
           [(58, "lit_meter"), (10, "lit_rhyme"), (140, "lit_poem"), (250, "lit_all")], "t2"),
        US("figurative-language", 3, "Figurative Language", "Figurative Language", "Explain what the comparison suggests",
           "Metaphor, simile, personification, symbol, imagery, conceit, apostrophe, paradox and allusion, and their effects.",
           "Explain the function of specific words and phrases, comparisons, metaphors, symbols and imagery in a text",
           ELA("grade-6", "personification-and-figurative-language") + ELA("grade-5", "figurative-language") + ELA("grade-7", "allusions") + UKE(7, "figurative-language")
           + UKE(9, "advanced-literary-devices") + ELA("grades-11-12", "hyperbole-paradox-and-understatement"), [(90, "lit_fig"), (100, "lit_excerpt")], "t3"),
        US("narration-and-point-of-view", 4, "Narration", "Narration and Point of View", "The narrator is not the author",
           "First, second and third-person narration, limited and omniscient narrators, unreliable narrators and stream of consciousness.",
           "Identify and describe the narrator or speaker of a text, explain how point of view and narrative distance shape the reader’s understanding",
           ELA("grades-11-12", "narrative-point-of-view-and-unreliable-narrators") + ELA("grade-6", "narrators-point-of-view") + UKE(7, "narrative-perspective"),
           [(13, "lit_narration"), (130, "lit_narr")], "t4"),
        US("plot-structure-and-drama", 5, "Structure", "Plot, Structure and Drama", "Irony depends on who knows what",
           "Exposition to resolution, foreshadowing, flashback, frame narratives, soliloquies, asides, tragic heroes and dramatic irony.",
           "Explain the function of plot and structure, including contrasts, juxtapositions and shifts, and the conventions of drama",
           ELA("grades-9-10", "story-structure") + ELA("grade-8", "dramatic-irony") + UKE(8, "drama-terms", "structural-devices", "shakespeares-language")
           + UKE(10, "narrative-structure") + ELA("grades-11-12", "satire-and-irony"), [(130, "lit_plot")], "t5"),
        US("theme-tone-and-interpretation", 6, "Literary Argumentation", "Theme, Tone and Interpretation", "A theme is a claim, not a topic",
           "Stating themes, describing tone and shifts, and choosing interpretations that the details of a passage support.",
           "Develop an interpretation of a literary text that is supported by textual evidence, explaining how details contribute to theme and tone",
           ELA("grade-7", "theme") + ELA("grades-9-10", "tone-and-word-choice") + UKE(8, "tone-and-mood") + UKE(11, "writers-attitude-and-tone", "comparing-writers"),
           [(100, "lit_excerpt"), (300, "lit_all")], "t6"),
    ]


FLC = {"spanish-language": ("es", "spanish"), "french-language": ("fr", "french"), "german-language": ("de", "german")}
FL_UNITS = {
    "es": [("verb-tenses-in-the-present-and-past", "Verb Tenses in the Present and Past", "Preterite for events, imperfect for background",
            "Stem-changing and irregular verbs, the present progressive, the preterite and imperfect, the present perfect and the pluperfect.",
            {2: ["stem-changing-verbs", "irregular-yo-verbs", "present-progressive", "preterite-regular-verbs", "preterite-irregular-verbs", "the-imperfect", "preterite-or-imperfect"],
             3: ["the-present-perfect", "the-pluperfect"]}),
           ("future-conditional-and-subjunctive", "The Future, the Conditional and the Subjunctive", "Wishes and doubts take the subjunctive",
            "The future and conditional, present and imperfect subjunctive forms, triggers for the subjunctive and si clauses.",
            {3: ["the-future-tense", "the-conditional", "present-subjunctive-forms", "subjunctive-wishes-and-emotions", "the-imperfect-subjunctive", "si-clauses"]}),
           ("pronouns-commands-and-structure", "Pronouns, Commands and Sentence Structure", "Pronouns attach to commands",
            "Direct, indirect and double object pronouns, reflexive verbs, commands, por and para, saber and conocer, and comparisons.",
            {2: ["direct-object-pronouns", "indirect-object-pronouns", "reflexive-verbs-and-daily-routine", "affirmative-commands", "negative-commands", "por-and-para",
                 "saber-and-conocer", "comparatives-and-superlatives"], 3: ["double-object-pronouns"]}),
           ("vocabulary-for-the-ap-themes", "Vocabulary for the AP Themes", "Learn words in themes",
            "Words for families and communities, personal identity, science and technology, contemporary life and global challenges.",
            {2: ["house-and-home", "holidays-and-travel", "the-body-and-health", "clothes-and-shopping", "town-and-directions"],
             3: ["jobs-and-future-plans", "technology-and-media", "the-environment", "false-friends"]}),
           ("reading-and-translation", "Reading and Translation", "Read for the main idea first",
            "Reading short texts for main ideas and details, translating sentences and avoiding false friends.",
            {3: ["reading-comprehension", "translation-practice", "false-friends", "the-environment", "technology-and-media"]})],
    "fr": [("verb-tenses-in-the-present-and-past", "Verb Tenses in the Present and Past", "Passé composé for events, imparfait for background",
            "Present-tense verbs, the passé composé with avoir and être, the imperfect, the pluperfect, and venir de and depuis.",
            {2: ["regular-ir-and-re-verbs-present", "spelling-change-er-verbs", "passe-compose-with-avoir", "passe-compose-with-etre", "the-imperfect", "passe-compose-or-imperfect",
                 "venir-de-and-depuis"], 3: ["the-pluperfect"]}),
           ("future-conditional-and-subjunctive", "The Future, the Conditional and the Subjunctive", "Il faut que takes the subjunctive",
            "The future and conditional, present subjunctive forms, subjunctive triggers and si clauses.",
            {3: ["the-future-tense", "the-conditional", "present-subjunctive-forms", "subjunctive-triggers", "si-clauses"]}),
           ("pronouns-and-sentence-structure", "Pronouns and Sentence Structure", "Y replaces places, en replaces quantities",
            "Direct and indirect object pronouns, y and en, pronouns in compound tenses, relative pronouns, the imperative and comparisons.",
            {2: ["direct-object-pronouns", "indirect-object-pronouns", "the-imperative", "comparatives-and-superlatives", "modal-verbs", "partitive-articles"],
             3: ["y-and-en", "object-pronouns-in-compound-tenses", "relative-pronouns", "savoir-and-connaitre"]}),
           ("vocabulary-for-the-ap-themes", "Vocabulary for the AP Themes", "Learn words in themes",
            "Words for families and communities, personal identity, science and technology, contemporary life and global challenges.",
            {2: ["house-and-home", "holidays-and-travel", "the-body-and-health", "clothes-and-shopping", "town-and-directions"],
             3: ["jobs-and-future-plans", "technology-and-media", "the-environment", "false-friends"]}),
           ("reading-and-translation", "Reading and Translation", "Read for the main idea first",
            "Reading short texts for main ideas and details, translating sentences and avoiding false friends.",
            {3: ["reading-comprehension", "translation-practice", "false-friends", "the-environment", "technology-and-media"]})],
    "de": [("verb-tenses-in-the-present-and-past", "Verb Tenses in the Present and Past", "Haben or sein in the perfect",
            "Separable and modal verbs, the perfect with haben and sein, the simple past, the pluperfect and the future.",
            {2: ["separable-verbs", "modal-verbs", "the-perfect-tense-with-haben", "the-perfect-tense-with-sein", "simple-past-of-sein-haben-and-modals"],
             3: ["the-simple-past", "the-pluperfect", "the-future-tense"]}),
           ("cases-and-adjective-endings", "Cases, Prepositions and Adjective Endings", "The case decides the ending",
            "The accusative, dative and genitive, prepositions with each case, two-way prepositions and adjective endings.",
            {2: ["dative-case", "accusative-prepositions", "dative-prepositions", "two-way-prepositions", "personal-pronouns-accusative-and-dative", "possessive-determiners"],
             3: ["the-genitive-case", "adjective-endings"]}),
           ("clauses-passive-and-konjunktiv-ii", "Clauses, the Passive and Konjunktiv II", "The verb goes to the end",
            "Subordinate and relative clauses, wenn, als and wann, zu with the infinitive, verbs with prepositions, the passive and Konjunktiv II.",
            {2: ["subordinate-clauses-weil-dass-wenn"], 3: ["relative-pronouns", "wenn-als-and-wann", "infinitive-with-zu", "verbs-with-prepositions-and-da-compounds",
                                                          "the-passive-voice", "konjunktiv-ii-and-wenn-clauses"]}),
           ("vocabulary-for-the-ap-themes", "Vocabulary for the AP Themes", "Learn words in themes",
            "Words for families and communities, personal identity, science and technology, contemporary life and global challenges.",
            {2: ["house-and-home", "holidays-and-travel", "the-body-and-health", "clothes-and-shopping", "town-and-directions"],
             3: ["jobs-and-future-plans", "technology-and-media", "the-environment", "false-friends"]}),
           ("reading-and-translation", "Reading and Translation", "Read for the main idea first",
            "Reading short texts for main ideas and details, translating sentences and avoiding false friends.",
            {3: ["reading-comprehension", "translation-practice", "false-friends", "the-environment", "technology-and-media"]})],
}


def fl_lang(sect):
    lang, subj = FLC[sect]
    out = []
    for i, (slug, title, kb, ks, srcs) in enumerate(FL_UNITS[lang], 1):
        src = ["us/%s/%s-%d/%s@fl_run.py %s us %s-%d" % (subj, subj, lv, x, lang, subj, lv) for lv, xs in sorted(srcs.items()) for x in xs]
        dom = "Interpretive Communication" if slug == "reading-and-translation" else ("Vocabulary" if slug.startswith("vocabulary") else "Language Structures")
        u = U(slug, i, dom, title, kb, ks, ks.rstrip("."), src)
        u["code"] = dom
        out.append(u)
    return out


def cogo():
    def S(*sl):
        return ["us/social-studies/us-government/%s@us_ss.py us-government" % x for x in sl]

    def W(*sl):
        return ["us/social-studies/world-geography/%s@us_ss.py world-geography" % x for x in sl]

    def E(*sl):
        return ["us/social-studies/economics/%s@us_ss.py economics" % x for x in sl]

    def O(n, *extra):
        return [(220, "cg_terms%d" % n), (170, "cg_country%d" % n), (260, "cg_near%d" % n)] + list(extra)
    return [
        U("political-systems-regimes-and-governments", 1, "Political Systems, Regimes, and Governments", "Political Systems and Regimes",
          "A regime outlasts any government", "States, nations, regimes and governments, legitimacy, democracy and authoritarianism, and federal and unitary systems.",
          "Political systems, regimes and governments, power and authority, legitimacy and stability, democratization, internal and external forces, federal and unitary systems",
          S("foundations-of-american-government", "federalism") + W("culture-and-political-geography"), own=O(1, (300, "hug_terms4")), text="cg1",
          short="Political Systems, Regimes, and Governments"),
        U("political-institutions", 2, "Political Institutions", "Political Institutions", "Who checks the executive?",
          "Parliamentary, presidential and semi-presidential systems, legislatures, courts and bureaucracies in the six course countries.",
          "Parliamentary, presidential and semi-presidential systems, executive systems, removal of executives, legislative systems, independence of the judiciary",
          S("congress-and-the-legislative-branch", "the-presidency-and-the-executive-branch", "the-courts-and-the-judicial-branch", "principles-of-the-constitution"),
          own=O(2), text="cg2"),
        U("political-culture-and-participation", 3, "Political Culture and Participation", "Political Culture and Participation", "Civil society acts outside the state",
          "Political culture, socialization, ideologies, civil liberties and civil rights, civil society, social movements and cleavages.",
          "Civil society, political culture, political socialization, political ideologies, political beliefs and values, nature and role of political participation, forms of participation, civil liberties and civil rights, social cleavages",
          S("citizenship-and-civic-participation", "civil-liberties-and-civil-rights") + E("economic-systems"), own=O(3, (300, "gov_terms4")), text="cg3"),
        U("party-and-electoral-systems-and-citizen-organizations", 4, "Party and Electoral Systems and Citizen Organizations", "Party and Electoral Systems",
          "Rules shape how many parties win", "Single-member districts, proportional representation, mixed systems, party systems, interest groups, pluralism and corporatism.",
          "Electoral systems, party systems, interest groups, pluralist and corporatist interests, social movements, election rules and types of elections",
          S("elections-parties-and-voting"), own=O(4, (28, "cg_seats"), (300, "gov_terms5")), text="cg4", short="Party and Electoral Systems"),
        U("political-and-economic-changes-and-development", 5, "Political and Economic Changes and Development", "Political and Economic Change",
          "Oil wealth can weaken a state", "Globalization, privatization and nationalization, development strategies, social policy and the resource curse.",
          "Impact of global economic forces, economic liberalization, policy and economic changes, social policy and welfare, resource curse, globalization",
          E("economic-systems", "gdp-inflation-and-fiscal-policy") + W("resources-and-economic-geography", "population-and-migration"),
          own=O(5, (200, "hug_terms7"), (56, "hug_hdi")), text="cg5", short="Political and Economic Change"),
    ]


def aas():
    def H(*sl):
        return ["us/social-studies/%s@us_ss.py %s" % (x, x.split("/")[0]) for x in sl]

    def K(y, *sl):
        return ["uk/history/year-%d/%s@uk_ss.py history year-%d" % (y, x, y) for x in sl]

    def O(p, ev=440):
        return [(220, "aa_terms%d" % p), (ev, "aa_events%d" % p), (36, "aa_cause%d" % p), (54, "aa_people%d" % p), (26, "aa_period%d" % p),
                (15, "aa_quotes%d" % p)]
    return [
        U("origins-of-the-african-diaspora", 1, "Origins of the African Diaspora", "Origins of the African Diaspora", "Africa had empires long before 1500",
          "Aksum, Ghana, Mali, Songhai, Benin, Kongo and Great Zimbabwe, trade and learning, and the first Africans in Iberia and the Americas.",
          "Strength and sovereignty of African empires, cultures and trade networks, the role of African states in the slave trade, and Africans in early Atlantic societies",
          H("grade-7/medieval-africa", "world-history/exploration-and-empires") + K(6, "the-kingdom-of-benin") + K(8, "the-transatlantic-slave-trade-and-abolition"),
          own=O(1, 600), text="aa1", short="Origins of the African Diaspora"),
        U("freedom-enslavement-and-resistance", 2, "Freedom, Enslavement, and Resistance", "Freedom, Enslavement, and Resistance", "Resistance took many forms",
          "The Middle Passage and chattel slavery, everyday resistance and revolts, free Black communities, abolition and emancipation.",
          "The Middle Passage, slavery and the law, resistance and revolt, Black abolitionists, free Black communities and the end of slavery",
          H("grade-8/sectionalism-and-slavery", "grade-8/the-civil-war", "us-history/civil-war-and-reconstruction") + K(8, "the-transatlantic-slave-trade-and-abolition"),
          own=O(2), text="aa2", short="Freedom, Enslavement, and Resistance"),
        U("the-practice-of-freedom", 3, "The Practice of Freedom", "The Practice of Freedom", "Freedom had to be defended",
          "Reconstruction and its end, Jim Crow and disenfranchisement, Black institutions and leaders, the Great Migration and the Harlem Renaissance.",
          "Reconstruction, Jim Crow, racial violence, Black institutions and debates over strategy, the Great Migration and the Harlem Renaissance",
          H("grade-8/reconstruction", "us-history/civil-war-and-reconstruction", "us-history/world-war-i-and-the-1920s", "us-history/progressive-era-and-imperialism"),
          own=O(3), text="aa3", short="The Practice of Freedom"),
        U("movements-and-debates", 4, "Movements and Debates", "Movements and Debates", "Courts, boycotts and marches changed the law",
          "World War II and the civil rights movement, Black Power, Black feminism and Black studies, and debates from the 1970s to the present.",
          "The civil rights movement, Black Power and the Black Arts Movement, Black feminism, Black studies, and contemporary debates",
          H("us-history/the-civil-rights-movement", "us-history/modern-america", "us-history/world-war-ii"), own=O(4), text="aa4", short="Movements and Debates"),
    ]


def arth():
    def O(u, w=420, area=0):
        sp = [(w, "ah_work%d" % u), (260, "ah_stmt%d" % u), (150, "ah_after%d" % u), (110, "ah_before%d" % u), (130, "ah_order%d" % u),
              (140, "ah_terms%d" % u)]
        return sp + ([(area, "ah_area%d" % u)] if area else [])
    return [
        U("global-prehistory-and-ancient-mediterranean", 1, "Global Prehistory and Ancient Mediterranean", "Prehistory and the Ancient Mediterranean",
          "Hierarchy and order shape early art", "Cave paintings and early ceramics, Mesopotamia, Egypt, Greece, Etruria and Rome: makers, dates, materials and functions.",
          "Content areas 1 and 2: global prehistory (c. 30,000–500 BCE) and the ancient Mediterranean (c. 3500 BCE–300 CE)",
          [], own=O(1, 420, 45), text="ah1", short="Prehistory and Ancient Mediterranean"),
        U("early-europe-and-colonial-americas", 2, "Early Europe and Colonial Americas", "Early Europe and Colonial Americas",
          "From mosaic icons to Baroque drama", "Late Antique, Byzantine, Islamic Spain, Romanesque, Gothic, Renaissance, Baroque and colonial American works.",
          "Content area 3: early Europe and colonial Americas (c. 200–1750 CE)", [], own=O(2, 440), text="ah2", short="Early Europe and Colonial Americas"),
        U("later-europe-and-americas", 3, "Later Europe and Americas", "Later Europe and Americas",
          "Each style answers the last one", "Rococo to Postmodernism: Neoclassicism, Romanticism, Realism, Impressionism, Cubism, photography and modern architecture.",
          "Content area 4: later Europe and Americas (c. 1750–1980 CE)", [], own=O(3, 440), text="ah3", short="Later Europe and Americas"),
        U("indigenous-americas-and-africa", 4, "Indigenous Americas and Africa", "Indigenous Americas and Africa",
          "Art that is used, worn and danced", "Chavín, Maya, Mexica, Inka, Puebloan and Northwest Coast works, and African architecture, masks and figures.",
          "Content areas 5 and 6: Indigenous Americas (c. 1000 BCE–1980 CE) and Africa (c. 1100–1980 CE)", [], own=O(4, 255, 28),
          text="ah4", short="Indigenous Americas and Africa"),
        U("west-central-south-east-and-southeast-asia", 5, "West and Central Asia; South, East, and Southeast Asia", "West, Central, South, East and Southeast Asia",
          "Sacred space and the painted page", "Petra, Islamic shrines and books, Buddhist and Hindu monuments, Chinese and Japanese painting, porcelain and prints.",
          "Content areas 7 and 8: West and Central Asia (c. 500 BCE–1980 CE) and South, East and Southeast Asia (c. 300 BCE–1980 CE)",
          [], own=O(5, 297, 32), text="ah5", short="Asia"),
        U("the-pacific-and-global-contemporary", 6, "The Pacific and Global Contemporary", "The Pacific and Global Contemporary",
          "Mana, memory and the global present", "Pacific monuments, feathers and tapa, and global contemporary installation, video, photography and architecture since 1980.",
          "Content areas 9 and 10: the Pacific (c. 700–1980 CE) and global contemporary (1980 CE to present)", [], own=O(6, 367, 38),
          text="ah6", short="Pacific and Global Contemporary"),
    ]


def music():
    def O(u, *spec):
        return [(n, "%s@%d" % (m, u)) for n, m in spec]
    return [
        U("pitch-scales-and-meter", 1, "Music Fundamentals I", "Pitch, Major Scales, Keys and Meter", "Sharps go F C G D A E B",
          "Pitch and note names, major scales and key signatures, the circle of fifths, note values, simple and compound meter, and tempo and dynamics.",
          "Pitch and pitch notation, half steps and whole steps, major scales and key signatures, rhythm, meter and time signatures, tempo, dynamics and articulation",
          [], own=O(1, (90, "mt_keysig"), (300, "mt_degree"), (30, "mt_meter"), (19, "mt_duration"), (430, "mt_measure"), (18, "mt_fifths"), (190, "mt_terms1"), (100, "mt_interval")),
          text="mt1", short="Pitch, Scales, Keys and Meter"),
        U("minor-scales-and-intervals", 2, "Music Fundamentals II", "Minor Scales, Intervals and Transposition", "Count letters, then half steps",
          "Relative and parallel minor, natural, harmonic and melodic minor, interval size and quality, inversion, consonance and transposition.",
          "Minor scales and key signatures, scale degrees, intervals and interval inversion, consonance and dissonance, transposing instruments and transposition",
          [], own=O(2, (520, "mt_interval"), (168, "mt_build"), (22, "mt_invert"), (7, "mt_semis"), (52, "mt_relative"), (30, "mt_minorform"),
                    (98, "mt_transpose"), (14, "mt_cons"), (200, "mt_degree"), (70, "mt_terms2")),
          text="mt2", short="Minor Scales and Intervals"),
        U("triads-and-seventh-chords", 3, "Music Fundamentals III", "Triads and Seventh Chords", "Stack thirds to find the root",
          "Triad qualities, the five seventh-chord qualities, chord members, inversions and figured bass, and diatonic chords in major and minor keys.",
          "Triads and seventh chords, chord quality, inversions and figured-bass symbols, diatonic chords and Roman numerals",
          [], own=O(3, (90, "mt_triad"), (126, "mt_seventh"), (420, "mt_inversion"), (349, "mt_member"), (14, "mt_qinkey"), (160, "mt_roman")),
          text="mt3", short="Triads and Seventh Chords"),
        U("chord-function-and-cadences", 4, "Harmony and Voice Leading I", "Chord Function, Cadences and Voice Leading", "Tonic, predominant, dominant",
          "Tonic, predominant and dominant function, the four cadence types, four-part voice leading, voice ranges and common errors.",
          "Chord function, cadence types, four-part writing, voice ranges, doubling, parallel fifths and octaves, and melodic features",
          [], own=O(4, (66, "mt_cadence"), (150, "mt_roman"), (106, "mt_terms4"), (128, "mt_terms3"), (84, "mt_figured"), (14, "mt_qinkey"),
                    (220, "mt_inversion"), (150, "mt_degree"), (130, "mt_member"), (130, "mt_interval"), (14, "mt_cons")),
          text="mt4", short="Chord Function and Cadences"),
        U("chord-progressions-and-predominants", 5, "Harmony and Voice Leading II", "Chord Progressions and Predominant Function", "IV and ii lead to V",
          "Progressions by falling fifths, predominant chords, inversions and figured bass, the cadential six-four and deceptive motion.",
          "Chord progressions, predominant function, the cadential six-four, harmonic rhythm, and figured-bass realization",
          [], own=O(5, (294, "mt_roman"), (84, "mt_figured"), (66, "mt_cadence"), (106, "mt_terms4"), (14, "mt_qinkey"), (220, "mt_inversion"),
                    (200, "mt_member"), (100, "mt_degree"), (90, "mt_seventh")),
          text="mt5", short="Chord Progressions and Predominants"),
        U("embellishments-and-motives", 6, "Harmony and Voice Leading III", "Embellishments, Motives and Melodic Devices", "Steps decorate, leaps surprise",
          "Passing and neighbor tones, suspensions and other nonchord tones, motivic transformation, rhythm and texture.",
          "Embellishing tones, motive and motivic transformation, melodic and rhythmic devices, texture, and phrase structure",
          [], own=O(6, (120, "mt_terms5"), (84, "mt_terms6"), (70, "mt_terms2"), (300, "mt_measure"), (30, "mt_meter"), (19, "mt_duration"),
                    (260, "mt_interval"), (98, "mt_transpose"), (14, "mt_cons"), (120, "mt_build"), (66, "mt_degree")),
          text="mt6", short="Embellishments and Motives"),
        U("secondary-function", 7, "Harmony and Voice Leading IV", "Secondary Dominants and Modulation", "V/V borrows a new leading tone",
          "Secondary dominants and leading-tone chords, tonicization, closely related keys, pivot chords and modulation.",
          "Secondary dominant and secondary leading-tone chords, tonicization, modulation, and closely related keys",
          [], own=O(7, (274, "mt_secondary"), (70, "mt_terms7"), (220, "mt_roman"), (84, "mt_figured"), (18, "mt_fifths"), (52, "mt_relative"),
                    (76, "mt_keysig"), (150, "mt_member"), (126, "mt_seventh"), (40, "mt_cadence"), (100, "mt_inversion")),
          text="mt7", short="Secondary Function"),
        U("modes-and-form", 8, "Modes and Form", "Modes, Other Scales and Musical Form", "Rotate the major scale",
          "The church modes, pentatonic, whole-tone, chromatic and blues scales, and binary, ternary, rondo, strophic and other forms.",
          "Modes, other scale types, phrase relationships and common musical forms",
          [], own=O(8, (59, "mt_mode"), (120, "mt_terms8"), (380, "mt_all"), (70, "mt_terms2"), (76, "mt_keysig"), (30, "mt_minorform"),
                    (200, "mt_degree"), (52, "mt_relative"), (150, "mt_interval"), (84, "mt_terms6")),
          text="mt8", short="Modes and Form"),
    ]


def euro():
    def H(*sl):
        return ["us/social-studies/world-history/%s@us_ss.py world-history" % x for x in sl]

    def K(y, *sl):
        return ["uk/history/year-%d/%s@uk_ss.py history year-%d" % (y, x, y) for x in sl]

    def O(p, ev=380):
        return [(260, "eu_terms%d" % p), (ev, "eu_events%d" % p), (40, "eu_cause%d" % p), (50, "eu_people%d" % p), (30, "eu_period%d" % p), (20, "eu_quotes%d" % p), (300, "eu_upto%d" % p)]
    return [
        U("renaissance-and-exploration", 1, "Renaissance and Exploration", "Renaissance and Exploration (c. 1450–1648)", "Humanism looked back to Greece and Rome",
          "Italian and Northern Renaissance, humanism, the printing press, new monarchs, exploration, the Columbian Exchange and mercantilism.",
          "Contextualizing Renaissance and discovery, Italian Renaissance, Northern Renaissance, printing, new monarchs, technological advances and the age of exploration, rivals on the world stage, colonial expansion and Columbian Exchange, the slave trade, the commercial revolution",
          H("renaissance-and-reformation", "exploration-and-empires") + K(8, "elizabeth-i"), own=O(1), text="e1", short="Renaissance and Exploration"),
        U("age-of-reformation", 2, "Age of Reformation", "Age of Reformation (c. 1450–1648)", "Faith alone, scripture alone",
          "Luther, Calvin and the English Reformation, the Catholic Reformation, the wars of religion, the Thirty Years’ War and the Peace of Westphalia.",
          "Luther and the Protestant Reformation, Protestant reform continues, wars of religion, the Catholic Reformation, 16th-century society and politics, art of the 16th century",
          H("renaissance-and-reformation") + K(8, "the-tudors-and-the-reformation", "elizabeth-i"), own=O(2), text="e2", short="Age of Reformation"),
        U("absolutism-and-constitutionalism", 3, "Absolutism and Constitutionalism", "Absolutism and Constitutionalism (c. 1648–1815)", "Parliament limited the English crown",
          "Louis XIV and absolutism, Prussia, Austria and Russia, the English Civil War, the Glorious Revolution, the Dutch Republic and the balance of power.",
          "Contextualizing state building, the English Civil War and the Glorious Revolution, continuities and changes to economic practice, the Dutch Golden Age, balance of power, absolutist approaches to power, comparison in the 17th-century state building",
          K(8, "the-english-civil-war", "restoration-revolution-and-union") + H("enlightenment-and-revolutions"), own=O(3), text="e3", short="Absolutism and Constitutionalism"),
        U("scientific-philosophical-and-political-developments", 4, "Scientific, Philosophical, and Political Developments",
          "Science, Philosophy and Politics (c. 1648–1815)", "Reason applied to nature and society",
          "The Scientific Revolution, the Enlightenment and its thinkers, salons and the public sphere, enlightened absolutism and new art styles.",
          "Contextualizing the Scientific Revolution, the Scientific Revolution, the Enlightenment, 18th-century society and demographics, 18th-century culture and arts, enlightened and other approaches to power",
          H("enlightenment-and-revolutions"), own=O(4), text="e4", short="Science, Philosophy and Politics"),
        U("conflict-crisis-and-reaction-in-the-late-18th-century", 5, "Conflict, Crisis, and Reaction in the Late 18th Century",
          "Conflict, Crisis, and Reaction (c. 1648–1815)", "From the Bastille to Waterloo",
          "The French Revolution and the Terror, Napoleon and his empire, the Congress of Vienna, conservatism and Romanticism.",
          "Contextualizing 18th-century states, rise of global markets, Britain’s ascendency, the French Revolution, the French Revolution’s effects, Napoleon’s rise, dominance and defeat, the Congress of Vienna, Romanticism",
          H("enlightenment-and-revolutions"), own=O(5, 420), text="e5", short="Conflict, Crisis, and Reaction"),
        U("industrialization-and-its-effects", 6, "Industrialization and Its Effects", "Industrialization and Its Effects (c. 1815–1914)", "Steam, cities and new classes",
          "The spread of industry, social effects in cities and factories, reforms, and liberalism, socialism and Marxism.",
          "Contextualizing industrialization, the spread of industry throughout Europe, second wave industrialization, social effects of industrialization, the concert of Europe and European conservatism, reactions and revolutions, ideologies of change and reform movements, 19th-century social reform, institutional responses and reform",
          H("industrial-revolution-and-imperialism") + K(8, "the-industrial-revolution", "victorian-britain-and-reform"), own=O(6), text="e6", short="Industrialization and Its Effects"),
        U("19th-century-perspectives-and-political-developments", 7, "19th-Century Perspectives and Political Developments",
          "19th-Century Perspectives and Politics (c. 1815–1914)", "Nationalism remade the map",
          "The Revolutions of 1848, Italian and German unification, reform in Russia, the New Imperialism, Darwin, Freud and modern art.",
          "Contextualizing 19th-century perspectives, nationalism, national unification and diplomatic tensions, Darwinism, social Darwinism, the age of progress and modernity, New Imperialism, imperialism’s global effects, 19th-century culture and arts",
          H("industrial-revolution-and-imperialism") + K(8, "the-british-empire") + K(9, "votes-for-women"), own=O(7), text="e7", short="19th-Century Perspectives"),
        U("20th-century-global-conflicts", 8, "20th-Century Global Conflicts", "20th-Century Global Conflicts (c. 1914–present)", "Total war mobilized whole societies",
          "World War I, the Russian Revolution, the interwar years and fascism, World War II and the Holocaust.",
          "Contextualizing 20th-century global conflicts, World War I, the Russian Revolution and its effects, Versailles conference and peace settlement, global economic crisis, fascism and totalitarianism, Europe during the interwar period, World War II, the Holocaust, 20th-century cultural, intellectual and artistic developments",
          H("the-world-wars") + K(9, "the-first-world-war", "the-rise-of-the-dictators", "the-second-world-war", "the-holocaust"), own=O(8), text="e8", short="20th-Century Global Conflicts"),
        U("cold-war-and-contemporary-europe", 9, "Cold War and Contemporary Europe", "Cold War and Contemporary Europe (c. 1914–present)", "A divided continent drew together",
          "The Cold War, decolonization, the welfare state, European integration, the Revolutions of 1989 and Europe since 1991.",
          "Contextualizing Cold War and contemporary Europe, rebuilding Europe, the Cold War, two super powers emerge, postwar nationalism, ethnic conflict and atrocities, contemporary Western democracies, the fall of communism, 20th-century feminism, decolonization, European unification, migration and immigration, technology, globalization",
          H("the-cold-war-and-the-modern-world") + K(9, "the-cold-war", "britain-since-1945", "the-end-of-empire"), own=O(9), text="e9", short="Cold War and Contemporary Europe"),
    ]


def units(sect):
    return {"biology": biology, "chemistry": chemistry, "physics-1": physics1, "environmental-science": envsci,
            "calculus-ab": calculus, "precalculus": precalc, "statistics": statistics,
            "physics-2": physics2, "calculus-bc": calculus_bc, "macroeconomics": macro, "microeconomics": micro, "psychology": psych, "us-government-and-politics": gov, "human-geography": hug, "us-history": ush, "world-history": wh, "computer-science-principles": csp, "computer-science-a": csa, "physics-c-mechanics": physc_mech, "physics-c-electricity-and-magnetism": physc_em, "english-language": eng_lang, "english-literature": eng_lit, "spanish-language": lambda: fl_lang("spanish-language"), "french-language": lambda: fl_lang("french-language"), "german-language": lambda: fl_lang("german-language"), "comparative-government-and-politics": cogo, "european-history": euro, "music-theory": music, "art-history": arth, "african-american-studies": aas}[sect]()
