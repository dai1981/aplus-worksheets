# -*- coding: utf-8 -*-
"""
Texas science (TEKS for Science, 19 TAC Chapter 112, adopted 2020-2021): country `us-tx`, subject `science`.
  Grades: kindergarten, grade-1 ... grade-8 (Subchapters A and B) and the high school courses
  biology, chemistry, physics, earth-systems-science (Subchapter C).
  Each unit runs one US NGSS generator (gen_us_science_*) again with a new seed and Texas names, then
  writes it under us-tx with the TEKS codes, a summary of the TEKS student expectations, the TEKS
  strand as the domain and the TEA Chapter 112 PDF as the standard URL.
  python3 tools/tx_sci.py                  every unit
  python3 tools/tx_sci.py grade-5 [n ...]  one grade (n = position in the grade, from 1)
Seed: 89000 + 100 * n + sort (n: kindergarten 0, grade-N N, biology 9, chemistry 10, physics 11, ESS 12);
if a unit cannot fill its sets with that seed, the next tries add 7.
"""
import importlib
import json
import re
import subprocess
import sys

TEA = "https://tea.texas.gov/about-tea/laws-and-rules/sboe-rules-tac/sboe-tac-currently-in-effect/"
URL = {"a": TEA + "ch112a.pdf", "b": TEA + "ch112b.pdf", "c": TEA + "ch112c.pdf"}
GN = {"kindergarten": 0, "grade-1": 1, "grade-2": 2, "grade-3": 3, "grade-4": 4, "grade-5": 5, "grade-6": 6, "grade-7": 7, "grade-8": 8,
      "biology": 9, "chemistry": 10, "physics": 11, "earth-systems-science": 12}
SEC = {0: "112.2", 1: "112.3", 2: "112.4", 3: "112.5", 4: "112.6", 5: "112.7", 6: "112.26", 7: "112.27", 8: "112.28",
       9: "112.42", 10: "112.43", 11: "112.45", 12: "112.49"}
LABEL = {0: "Kindergarten", 9: "Biology", 10: "Chemistry", 11: "Physics", 12: "Earth Systems Science"}
ME, FM, ES, OE, SP = "Matter and Energy", "Force, Motion, and Energy", "Earth and Space", "Organisms and Environments", "Scientific and Engineering Practices"

# ---------------- TEKS student expectations (summaries) ----------------
T = {
    "K.7": "Describe and predict how a magnet interacts with various materials and how magnets can be used to push or pull.",
    "K.8A": "Communicate that objects can only be seen when a light source is present and compare how the amount of light changes what we see.",
    "K.8B": "Demonstrate that light passes through some objects, is blocked by others and makes shadows.",
    "K.9A": "Identify, describe and predict the patterns of day and night and their observable characteristics.",
    "K.9B": "Observe, describe and illustrate the Sun, Moon, stars and objects in the sky such as clouds.",
    "K.10B": "Observe and describe weather changes from day to day and over seasons.",
    "K.12A": "Identify and describe how plants depend on air, sunlight, water, nutrients in the soil and space to grow.",
    "K.12B": "Identify and describe how animals depend on air, water, food, space and shelter.",
    "K.13A": "Identify the structures of plants, including roots, stems, leaves, flowers and fruits.",
    "K.13B": "Identify the structures of animals used for seeing, hearing, moving and grasping objects.",
    "K.13D": "Identify ways that young plants resemble their parent plants.",
    "1.6B": "Explain and predict changes in materials caused by heating and cooling.",
    "1.7A": "Explain how pushes and pulls can start, stop or change the speed or direction of an object's motion.",
    "1.7B": "Plan and conduct a descriptive investigation that predicts how pushes and pulls can start, stop or change the speed or direction of an object's motion.",
    "1.8B": "Distinguish between changes caused by heat that can be reversed (melting) and changes that cannot be reversed (baking).",
    "1.9": "Describe and predict the patterns of seasons of the year, such as their order and the changes in nature.",
    "1.10C": "Compare the characteristics of puddles, ponds, streams, rivers, lakes and oceans.",
    "1.12A": "Classify living and nonliving things based on whether they have basic needs and produce young.",
    "1.12B": "Describe and record examples of interactions and dependence between living and nonliving things.",
    "1.13C": "Gather evidence of how some young animals are similar to their parents, and how parents help offspring survive.",
    "2.6A": "Classify matter by observable physical properties, including texture, flexibility and relative temperature, and identify whether a material is a solid or liquid.",
    "2.6B": "Conduct a descriptive investigation to explain how physical properties can be changed through processes such as cutting, folding, sanding, melting or freezing.",
    "2.6C": "Demonstrate that small units such as building blocks can be combined to make new objects, and justify the choice of materials for a purpose.",
    "2.8A": "Demonstrate and explain that sound is made by vibrating matter and that vibrations can be caused by plucking, tapping or striking.",
    "2.8B": "Explain how different levels of sound are used in everyday life, such as a whisper or a fire alarm.",
    "2.8C": "Design and build a device using tools and materials that uses sound or light to solve the problem of communicating over a distance.",
    "2.10A": "Investigate and describe how wind and water move soil and rock particles across the Earth's surface, and how fast or slow the changes are.",
    "2.10C": "Investigate different types of severe weather events, such as hurricanes, tornadoes or floods, and explain that some events are more likely in some regions.",
    "2.11B": "Identify and create ways to conserve resources and limit human impact, such as reducing, reusing, recycling and disposing of waste properly.",
    "2.12A": "Describe how the physical characteristics of environments, including the amount of rainfall, support plants and animals within an ecosystem.",
    "2.12C": "Explain how plants depend on other living things, wind or water for pollination and to move their seeds around.",
    "2.13B": "Compare how the structures and behaviors of animals help them find and take in food, water and air in different habitats.",
    "2.13C": "Record and compare how living in groups helps some animals get food, defend themselves and survive.",
    "2.1": "Ask questions, define problems, plan and conduct investigations, and design and test solutions (scientific and engineering practices).",
    "3.6A": "Measure, test and record physical properties of matter, including temperature, mass, magnetism and the ability to sink or float.",
    "3.7A": "Demonstrate and describe forces acting on an object, such as magnetism, gravity, pushes and pulls, including contact and non-contact forces.",
    "3.7B": "Plan and conduct a descriptive investigation to demonstrate and explain how the position and motion of objects can be changed by pushing and pulling.",
    "3.8B": "Plan and conduct an investigation that demonstrates how the speed of an object is related to its mechanical energy.",
    "3.10A": "Compare and describe day-to-day weather in different locations at the same time, including air temperature, wind direction and precipitation.",
    "3.10C": "Use models to explain how rapid changes such as volcanic eruptions, earthquakes and landslides affect the surface of the Earth.",
    "3.12A": "Explain how temperature and precipitation affect animal growth and behavior through migration and hibernation, and plant responses through dormancy.",
    "3.12C": "Describe how natural changes to the environment, such as floods and droughts, cause some organisms to thrive and others to perish or move.",
    "3.12D": "Identify fossils as evidence of past living organisms and environments, including common Texas fossils.",
    "3.13A": "Explore and explain how external structures and functions of animals, such as the neck of a giraffe or the webbed feet of a duck, help them survive.",
    "3.13B": "Investigate and explore the complete and incomplete life cycles of insects and the life cycles of plants.",
    "4.6B": "Compare and contrast a variety of mixtures, including solutions that are composed of liquids in liquids and solids in liquids.",
    "4.6C": "Demonstrate that matter is conserved when mixtures such as soil and water or oil and water are formed.",
    "4.7": "Plan and conduct descriptive investigations to explore the patterns of forces such as gravity, friction or magnetism in contact or non-contact interactions.",
    "4.8A": "Investigate and identify the transfer of energy by objects in motion, waves in water and sound.",
    "4.8B": "Identify conductors and insulators of thermal and electrical energy.",
    "4.8C": "Demonstrate and describe how electrical energy travels in a closed path that can produce light and thermal energy.",
    "4.9A": "Collect and analyze data to identify sequences and predict patterns of change in seasons, such as air temperature and length of daylight.",
    "4.9B": "Collect and analyze data to identify sequences and predict patterns of change in the observable appearance of the Moon from Earth.",
    "4.10A": "Describe and illustrate the continuous movement of water above and on the surface of the Earth through the water cycle and the role of the Sun.",
    "4.10B": "Model and describe slow changes to the surface of the Earth caused by weathering, erosion and deposition from water, wind and ice.",
    "4.10C": "Differentiate between weather and climate.",
    "4.11A": "Identify and explain advantages and disadvantages of using Earth's renewable and nonrenewable natural resources such as wind, water, sunlight, plants, animals, coal, oil and natural gas.",
    "4.11B": "Explain the critical role of energy resources to modern life and how conservation, disposal and recycling of natural resources impact the environment.",
    "4.11C": "Determine the physical properties of rocks that allow Earth's natural resources to be stored there.",
    "4.12A": "Investigate and explain how most producers can make their own food using sunlight, water and carbon dioxide through the cycling of matter.",
    "4.12B": "Describe the cycling of matter and flow of energy through food webs, including the roles of the Sun, producers, consumers and decomposers.",
    "4.12C": "Identify and describe past environments based on fossil evidence, including common Texas fossils.",
    "4.13A": "Explore and explain how structures and functions of plants, such as waxy leaves and deep roots, enable them to survive in their environment.",
    "4.13B": "Differentiate between inherited and acquired physical traits of organisms.",
    "5.6A": "Compare and contrast matter based on measurable, testable or observable physical properties, including mass, magnetism, relative density, physical state, volume, solubility in water and the ability to conduct thermal or electrical energy.",
    "5.6C": "Compare the properties of substances before and after they are combined into a solution, and demonstrate that matter is conserved in solutions.",
    "5.6D": "Illustrate how matter is made up of particles that are too small to be seen, such as air in a balloon.",
    "5.7A": "Investigate and explain how equal and unequal forces acting on an object cause patterns of motion and transfer of energy.",
    "5.8A": "Investigate and describe the transformation of energy in systems, such as the energy transformations in a battery-powered flashlight.",
    "5.8C": "Demonstrate and explain how light travels in a straight line and can be reflected, refracted or absorbed.",
    "5.9": "Demonstrate that Earth rotates on its axis once approximately every 24 hours and explain how that causes the day/night cycle and the apparent movement of the Sun and the changes in shadows.",
    "5.10A": "Explain how the Sun and the ocean interact in the water cycle and affect weather.",
    "5.10C": "Model and identify how changes to Earth's surface by wind, water or ice result in the formation of landforms, including deltas, canyons and sand dunes.",
    "5.11": "Design and explain solutions such as conservation, recycling and proper disposal to minimize environmental impact of the use of natural resources.",
    "5.12B": "Predict how changes in the ecosystem affect the cycling of matter and flow of energy in a food web.",
    "5.1": "Ask questions, define problems, plan and conduct investigations, and design, build and test solutions to problems (scientific and engineering practices).",
    "6.6A": "Compare solids, liquids and gases in terms of their structure, shape, volume and kinetic energy of atoms and molecules.",
    "6.6E": "Identify the formation of a new substance by using the evidence of a possible chemical change, including production of a gas, change in thermal energy, production of a precipitate and color change.",
    "6.7C": "Identify simultaneous force pairs that are equal in magnitude and opposite in direction that result from the interactions between objects using Newton's third law of motion.",
    "6.8A": "Compare and contrast gravitational, elastic and chemical potential energies with kinetic energy.",
    "6.8C": "Explain how energy is conserved through transfers and transformations in systems such as electrical circuits, food webs, amusement park rides or photosynthesis.",
    "6.8D": "Explain how energy is transferred through transverse and longitudinal waves.",
    "6.9A": "Model and illustrate how the tilted Earth revolves around the Sun, causing changes in seasons.",
    "6.10A": "Differentiate between the biosphere, hydrosphere, atmosphere and geosphere and identify components of each system.",
    "6.10C": "Describe how metamorphic, igneous and sedimentary rocks form and change through geologic processes in the rock cycle.",
    "6.11B": "Explain the need for conservation, efficiency and technology in the management of air, water, soil and energy.",
    "6.12A": "Investigate how organisms and populations in an ecosystem depend on and may compete for biotic factors such as food and abiotic factors such as availability of light and water.",
    "6.12B": "Describe and give examples of predatory, competitive and symbiotic relationships between organisms, including mutualism, parasitism and commensalism.",
    "6.13A": "Describe the historical development of cell theory and explain how organisms are composed of one or more cells, which come from pre-existing cells and are the basic unit of structure and function.",
    "6.13C": "Describe how variations within a population can be an advantage or disadvantage to the survival of a population as environments change.",
    "7.6A": "Compare and contrast elements and compounds in terms of atoms and molecules, chemical symbols and chemical formulas.",
    "7.6B": "Use the periodic table to identify the atoms and the number of each kind within a chemical formula.",
    "7.6C": "Distinguish between physical and chemical changes in matter.",
    "7.8A": "Investigate methods of thermal energy transfer into and out of systems, including conduction, convection and radiation.",
    "7.8B": "Investigate how thermal energy moves in a predictable pattern from warmer to cooler until all substances within the system reach thermal equilibrium.",
    "7.8C": "Explain the relationship between temperature and the kinetic energy of the particles within a substance.",
    "7.9A": "Describe the physical properties, locations and movements of the Sun, planets, moons, meteors, asteroids, comets, Kuiper belt and Oort cloud.",
    "7.9B": "Describe how gravity governs motion within Earth's solar system.",
    "7.10A": "Describe the evidence that supports that Earth has changed over time, including fossil evidence, plate tectonics and superposition.",
    "7.10B": "Describe how plate tectonics causes the formation of ocean basins, earthquakes, mountain building and volcanic eruptions.",
    "7.11A": "Analyze the beneficial and harmful influences of human activity on groundwater and surface water in a watershed.",
    "7.12A": "Diagram the flow of energy within trophic levels and describe how the available energy decreases in successive trophic levels in energy pyramids.",
    "7.12B": "Describe how ecosystems are sustained by the continuous flow of energy and the recycling of matter and nutrients within the biosphere.",
    "7.13A": "Identify and model the main functions of the systems of the human organism, including the circulatory, respiratory, skeletal, muscular, digestive, urinary, reproductive, integumentary, nervous, immune and endocrine systems.",
    "7.13B": "Describe the hierarchical organization of cells, tissues, organs and organ systems within plants and animals.",
    "7.13C": "Compare the results of asexual and sexual reproduction of plants and animals in relation to the diversity of offspring and the changes in the population over time.",
    "7.13D": "Describe and give examples of how natural and artificial selection change the frequency of traits in a population over generations.",
    "8.6E": "Investigate how mass is conserved in chemical reactions and relate conservation of mass to the rearrangement of atoms using chemical equations, including photosynthesis.",
    "8.7A": "Calculate and analyze how the acceleration of an object is dependent upon the net force acting on the object and the mass of the object using Newton's second law of motion.",
    "8.8A": "Compare the characteristics of amplitude, frequency and wavelength in transverse waves, including the electromagnetic spectrum.",
    "8.8B": "Explain the use of electromagnetic waves in applications such as radiation therapy, wireless technologies, fiber optics, microwaves, ultraviolet sterilization, astronomical observations and X-rays.",
    "8.10A": "Describe how energy from the Sun, hydrosphere and atmosphere interact and influence weather and climate.",
    "8.10B": "Identify global patterns of atmospheric movement and how they influence local weather.",
    "8.10C": "Describe the interactions between ocean currents and air masses that produce tropical cyclones, including typhoons and hurricanes.",
    "8.11B": "Use scientific evidence to describe how human activities, including the release of greenhouse gases, deforestation and urbanization, can influence climate.",
    "8.12A": "Explain how disruptions such as population changes, natural disasters and human intervention impact the transfer of energy in food webs in ecosystems.",
    "8.12B": "Describe how primary and secondary ecological succession affect populations and species diversity after ecosystems are disrupted by natural events or human activity.",
    "8.12C": "Describe how biodiversity contributes to the stability and sustainability of an ecosystem and the health of the organisms within the ecosystem.",
    "8.13A": "Identify the function of the cell membrane, cell wall, nucleus, ribosomes, cytoplasm, mitochondria, chloroplasts and vacuoles in plant or animal cells.",
    "8.13B": "Describe the function of genes within chromosomes in determining inherited traits of offspring.",
    # Biology (112.42)
    "B.5A": "Relate the functions of different types of biomolecules, including carbohydrates, lipids, proteins and nucleic acids, to the structure and function of a cell.",
    "B.5C": "Investigate homeostasis through the cellular transport of molecules.",
    "B.6A": "Explain the importance of the cell cycle to the growth of organisms, including an overview of the stages of the cell cycle and DNA replication models.",
    "B.6B": "Explain the process of cell specialization through cell differentiation, including the role of environmental factors.",
    "B.7A": "Identify components of DNA, explain how the nucleotide sequence specifies some traits of an organism, and examine scientific explanations for the origin of DNA.",
    "B.7B": "Describe the significance of gene expression and explain the process of protein synthesis using models of DNA and RNA.",
    "B.8A": "Analyze the significance of chromosome reduction, independent assortment and crossing-over during meiosis in increasing diversity in populations of organisms that reproduce sexually.",
    "B.8B": "Predict possible outcomes of various genetic combinations using monohybrid and dihybrid crosses, including non-Mendelian traits of incomplete dominance, codominance, sex-linked traits and multiple alleles.",
    "B.9A": "Analyze and evaluate how evidence of common ancestry among groups is provided by the fossil record, biogeography and homologies, including anatomical, molecular and developmental.",
    "B.9B": "Examine scientific explanations for abrupt appearance and stasis in the fossil record.",
    "B.10A": "Analyze and evaluate how natural selection produces change in populations and not individuals.",
    "B.10B": "Analyze and evaluate how the elements of natural selection, including inherited variation, the potential of a population to produce more offspring than can survive and a finite supply of environmental resources, result in differential reproductive success.",
    "B.10C": "Analyze and evaluate how natural selection may lead to speciation.",
    "B.10D": "Analyze evolutionary mechanisms other than natural selection, including genetic drift, gene flow, mutation and genetic recombination, and their effect on the gene pool of a population.",
    "B.11A": "Explain how matter is conserved and energy is transferred during photosynthesis and cellular respiration using models, including the chemical equations for these processes.",
    "B.12A": "Analyze the interactions that occur among systems that perform the functions of regulation, nutrient absorption, reproduction and defense from injury or illness in animals.",
    "B.13A": "Investigate and evaluate how ecological relationships, including predation, parasitism, commensalism, mutualism and competition, influence ecosystem stability.",
    "B.13B": "Analyze how ecosystem stability is affected by disruptions to the cycling of matter and flow of energy through trophic levels using models.",
    "B.13C": "Explain the significance of the carbon and nitrogen cycles to ecosystem stability and analyze the consequences of disrupting these cycles.",
    "B.13D": "Explain how environmental change, including change due to human activity, affects biodiversity and analyze how changes in biodiversity impact ecosystem stability.",
    # Chemistry (112.43)
    "C.5B": "Predict the properties of elements in chemical families, including alkali metals, alkaline earth metals, halogens, noble gases and transition metals, based on valence electron patterns.",
    "C.5C": "Analyze and interpret elemental data, including atomic radius, atomic mass, electronegativity, ionization energy and reactivity, to identify periodic trends.",
    "C.6B": "Describe the structure of atoms and ions, including the masses, electrical charges and locations of protons and neutrons in the nucleus and electrons in the electron cloud.",
    "C.6D": "Calculate average atomic mass of an element using isotopic composition.",
    "C.7A": "Construct an argument to support how periodic trends such as electronegativity can predict bonding between elements.",
    "C.7B": "Name and write the chemical formulas for ionic and covalent compounds.",
    "C.7C": "Classify and draw electron dot structures for molecules with linear, bent, trigonal planar, trigonal pyramidal and tetrahedral molecular geometries as explained by VSEPR theory.",
    "C.7D": "Analyze the properties of ionic, covalent and metallic substances in terms of intramolecular and intermolecular forces.",
    "C.8A": "Define mole and apply the concept of molar mass to convert between moles and grams.",
    "C.8B": "Calculate the number of atoms or molecules in a sample of material using Avogadro's number.",
    "C.9A": "Interpret, write and balance chemical equations, including synthesis, decomposition, single replacement, double replacement and combustion reactions, using the law of conservation of mass.",
    "C.9B": "Differentiate among acid-base reactions, precipitation reactions and oxidation-reduction reactions.",
    "C.9C": "Perform stoichiometric calculations, including determination of mass and gas volume relationships between reactants and products and percent yield.",
    "C.9D": "Describe the concept of limiting reactants in a balanced chemical equation.",
    "C.11A": "Describe the unique role of water in solutions in terms of polarity.",
    "C.13B": "Investigate the process of heat transfer using calorimetry.",
    "C.13C": "Classify reactions as exothermic or endothermic and represent energy changes that occur in chemical reactions using thermochemical equations or graphical analysis.",
    "C.13D": "Perform calculations involving heat, mass, temperature change and specific heat.",
    "C.14A": "Describe the characteristics of alpha, beta and gamma radioactive decay processes in terms of balanced nuclear equations.",
    "C.14B": "Compare fission and fusion reactions.",
    # Physics (112.45)
    "P.5A": "Analyze different types of motion by generating and interpreting position versus time, velocity versus time and acceleration versus time graphs.",
    "P.5C": "Analyze and describe motion in one dimension using equations with the concepts of distance, displacement, speed, velocity, frames of reference and acceleration.",
    "P.5E": "Explain and apply the concepts of inertia and Newton's first law of motion.",
    "P.5F": "Calculate the effect of forces on objects, including tension, friction, normal, gravity, centripetal and applied forces, using free-body diagrams and Newton's second law of motion.",
    "P.5G": "Identify and describe forces as interactions between objects using Newton's third law of motion.",
    "P.5H": "Describe and calculate how the magnitude of the gravitational force between two objects depends on their masses and the distance between their centers, and predict the effects on objects in linear and orbital motion.",
    "P.6A": "Use scientific notation and predict how the magnitude of the electric force between two objects depends on their charges and the distance between their centers using Coulomb's law.",
    "P.6B": "Identify and explain examples of electric and magnetic forces in everyday life, such as generators, motors and transformers.",
    "P.7A": "Calculate and explain work and power in one dimension and identify when work is and is not being done by or on a system.",
    "P.7B": "Investigate and calculate mechanical, kinetic and potential energy of a system.",
    "P.7C": "Apply the concept of conservation of energy using the work-energy theorem, energy diagrams and energy transformation equations.",
    "P.7D": "Calculate and describe the impulse and momentum of objects in physical systems such as automobile safety features, athletics and rockets.",
    "P.7E": "Analyze the conservation of momentum qualitatively in inelastic and elastic collisions in one dimension.",
    "P.8B": "Compare the characteristics of transverse and longitudinal waves, including electromagnetic and sound waves.",
    "P.8C": "Investigate and analyze characteristics of waves, including velocity, frequency, amplitude and wavelength, and calculate using the relationships between wave speed, frequency and wavelength.",
    "P.8E": "Compare the different applications of the electromagnetic spectrum, including radio telescopes, microwaves and X-rays.",
    "P.8F": "Investigate the emission spectra produced by various atoms and explain the relationship to the electromagnetic spectrum.",
    "P.9A": "Describe the photoelectric effect and emission spectra produced by various atoms and how both are explained by the photon model for light.",
    "P.9C": "Compare and explain how superposition of quantum states is related to the wave-particle duality nature of light.",
    # Earth Systems Science (112.49)
    "ESS.5B": "Identify and analyze the objects of the solar system and their effects on Earth, including how gravity governs their motion.",
    "ESS.6B": "Evaluate the role of volcanic outgassing and comets in the formation of Earth's early atmosphere and oceans.",
    "ESS.6C": "Analyze evidence of changes in the chemistry of Earth's early atmosphere before free oxygen.",
    "ESS.6E": "Describe how the production of oxygen by photosynthesis changed the atmosphere, hydrosphere, biosphere and geosphere.",
    "ESS.8A": "Evaluate heat transfer through Earth's systems by convection and conduction and its role in plate tectonics.",
    "ESS.8B": "Develop a model of the composition of Earth's layers using evidence such as seismic waves and meteorites.",
    "ESS.8C": "Investigate how scientific data and technology contributed to the theory of plate tectonics.",
    "ESS.8E": "Explain how plate tectonics accounts for surface features and processes such as mountains, volcanoes and earthquakes.",
    "ESS.8F": "Calculate the motion history of tectonic plates using equations relating rate, time and distance and predict future plate positions.",
    "ESS.9B": "Model the processes by which water weathers rock and serves as a resource.",
    "ESS.9C": "Model how mass wasting, erosion and deposition shape Earth's surface.",
    "ESS.11A": "Analyze how energy transfer mechanisms, including Milankovitch cycles, affect climate.",
    "ESS.11D": "Evaluate how feedback loops in Earth's systems can change global climate.",
    "ESS.11E": "Analyze evidence of climate change throughout Earth's history.",
    "ESS.12A": "Evaluate the impact of earthquakes, tsunamis and volcanic eruptions on humans.",
    "ESS.12E": "Predict how human use of Earth's resources, including Texas resources, changes the cycling of matter and flow of energy.",
    "ESS.12F": "Explain the cycling of carbon through Earth's systems and its effects on organisms through Earth's history.",
    "ESS.13A": "Analyze policies regarding Earth's resources from discovery through use and disposal.",
}

# grade -> [(US generator, TEKS codes, domain)]; the position in the list is the sort order
G = {
    "kindergarten": [
        ("g1_light_and_seeing", "K.8A", ME), ("g1_light_and_materials", "K.8B", ME), ("g1_sun_moon_and_stars", "K.9A, K.9B", ES),
        ("gk_weather", "K.10B", ES), ("gk_what_plants_and_animals_need", "K.12A, K.12B", OE), ("g1_plant_and_animal_parts", "K.13A, K.13B", OE),
        ("g1_young_plants_and_animals", "K.13D", OE)],
    "grade-1": [
        ("gk_pushes_and_pulls", "1.7A", FM), ("gk_changing_speed_and_direction", "1.7B", FM), ("g2_heating_and_cooling", "1.6B, 1.8B", ME),
        ("g1_daylight_and_seasons", "1.9", ES), ("g2_maps_of_land_and_water", "1.10C", ES), ("gk_where_plants_and_animals_live", "1.12A", OE),
        ("gk_how_living_things_change_their_environment", "1.12B", OE), ("g1_parents_and_offspring", "1.13C", OE)],
    "grade-2": [
        ("g2_properties_of_materials", "2.6A", ME), ("g2_solid_and_liquid_water", "2.6A, 2.6B", ME), ("g2_choosing_materials", "2.6C", ME),
        ("g2_building_with_small_pieces", "2.6C", ME), ("g1_sound_and_vibrations", "2.8A, 2.8B", FM), ("g1_sending_signals_with_light_and_sound", "2.8C", FM),
        ("g2_fast_and_slow_earth_changes", "2.10A", ES), ("g2_stopping_wind_and_water_erosion", "2.10A", ES), ("gk_severe_weather", "2.10C", ES),
        ("gk_caring_for_earth", "2.11B", ES), ("g2_what_plants_need", "2.12A", OE), ("g2_pollination_and_seed_dispersal", "2.12C", OE),
        ("g2_habitats_and_biodiversity", "2.12A, 2.13B", OE), ("g2_solving_problems_like_an_engineer", "2.1", SP)],
    "grade-3": [
        ("g3_magnets_and_static_electricity", "3.6A, 3.7A", FM), ("g3_designing_with_magnets", "3.7A", FM), ("g3_balanced_and_unbalanced_forces", "3.7B", FM),
        ("g3_patterns_of_motion", "3.7B", FM), ("g4_energy_and_speed", "3.8B", FM), ("g3_weather_data", "3.10A", ES), ("g3_weather_hazards", "3.10A", ES),
        ("g4_natural_hazards", "3.10C", ES), ("g3_environmental_change", "3.12C", OE), ("g3_fossils_and_past_environments", "3.12D", OE),
        ("g3_animal_groups", "3.13A", OE), ("g4_animal_structures", "3.13A", OE), ("g3_habitats_and_survival", "3.12C, 3.13A", OE), ("g3_life_cycles", "3.13B", OE)],
    "grade-4": [
        ("g5_mixtures_and_solutions", "4.6B, 4.6C", ME), ("g5_gravity", "4.7", FM), ("g4_energy_transfer", "4.8A", FM), ("g4_waves", "4.8A", FM),
        ("g4_electric_circuits", "4.8B, 4.8C", FM), ("g5_patterns_in_the_night_sky", "4.9A, 4.9B", ES), ("g5_water_on_earth", "4.10A", ES),
        ("g4_weathering_and_erosion", "4.10B", ES), ("g3_climates_of_the_world", "4.10C", ES), ("g4_energy_resources", "4.11A, 4.11B", ES),
        ("g4_rock_layers_and_fossils", "4.11C, 4.12C", ES), ("g5_what_plants_need_to_grow", "4.12A", OE), ("g5_food_webs", "4.12B", OE),
        ("g4_plant_structures", "4.13A", OE), ("g3_inherited_traits", "4.13B", OE), ("g3_traits_and_the_environment", "4.13B", OE)],
    "grade-5": [
        ("g5_properties_of_materials", "5.6A", ME), ("g5_matter_is_made_of_particles", "5.6D", ME), ("g5_conservation_of_mass", "5.6C", ME),
        ("g4_collisions", "5.7A", FM), ("g4_energy_conversions", "5.8A", FM), ("g4_light_and_how_we_see", "5.8C", FM), ("g5_shadows_day_and_night", "5.9", ES),
        ("g6_the_water_cycle", "5.10A", ES), ("g4_earths_features_and_maps", "5.10C", ES), ("g5_protecting_earths_resources", "5.11", ES),
        ("g5_energy_in_food", "5.12B", OE), ("g5_decomposers_and_the_cycle_of_matter", "5.12B", OE), ("g5_engineering_design", "5.1", SP)],
    "grade-6": [
        ("g6_particles_and_states_of_matter", "6.6A", ME), ("g5_physical_and_chemical_changes", "6.6E", ME), ("g8_newtons_third_law", "6.7C", FM),
        ("g8_kinetic_energy", "6.8A", FM), ("g8_potential_energy", "6.8A, 6.8C", FM), ("g8_light_and_sound_waves", "6.8D", FM),
        ("g8_earth_moon_sun_system", "6.9A", ES), ("g5_earths_systems", "6.10A", ES), ("g7_the_rock_cycle", "6.10C", ES), ("g7_natural_resources", "6.11B", ES),
        ("g7_resources_and_populations", "6.12A", OE), ("g7_interactions_in_ecosystems", "6.12B", OE), ("g6_cells_and_cell_theory", "6.13A", OE),
        ("g3_variation_and_survival", "6.13C", OE)],
    "grade-7": [
        ("g7_atoms_and_molecules", "7.6A, 7.6B", ME), ("g7_properties_and_chemical_reactions", "7.6C", ME), ("g6_thermal_energy_and_temperature", "7.8B, 7.8C", FM),
        ("g6_designing_to_control_heat_transfer", "7.8A", FM), ("g8_scale_of_the_solar_system", "7.9A", ES), ("g8_gravity_in_the_solar_system", "7.9B", ES),
        ("g8_fossil_record", "7.10A", ES), ("g8_geologic_time_scale", "7.10A", ES), ("g7_plate_tectonics", "7.10B", ES), ("g7_shaping_earths_surface", "7.10A, 7.10B", ES),
        ("g7_human_impact_on_the_environment", "7.11A", ES), ("g7_cycling_of_matter_and_energy_flow", "7.12A, 7.12B", OE), ("g6_body_systems", "7.13A, 7.13B", OE),
        ("g8_asexual_and_sexual_reproduction", "7.13C", OE), ("g8_natural_selection", "7.13D", OE), ("g8_artificial_selection_and_genetic_engineering", "7.13D", OE)],
    "grade-8": [
        ("g7_conservation_of_atoms", "8.6E", ME), ("g7_photosynthesis", "8.6E", ME), ("g8_forces_and_motion", "8.7A", FM), ("g8_wave_properties", "8.8A", FM),
        ("g8_digital_signals", "8.8B", FM), ("g6_air_masses_and_weather", "8.10A, 8.10C", ES), ("g6_ocean_and_atmosphere_circulation", "8.10A, 8.10B", ES),
        ("g6_global_temperature_and_climate_change", "8.11B", ES), ("g7_ecosystem_changes", "8.12A, 8.12B", OE), ("g7_protecting_biodiversity", "8.12C", OE),
        ("g6_parts_of_a_cell", "8.13A", OE), ("g8_genes_and_mutations", "8.13B", OE)],
    "biology": [
        ("bio_carbon_and_macromolecules", "B.5A", "Cell Structure and Function"), ("bio_homeostasis_and_feedback", "B.5C, B.12A", "Cell Structure and Function"),
        ("bio_cell_division_and_differentiation", "B.6A, B.6B", "Cell Structure and Function"), ("bio_dna_and_protein_synthesis", "B.7A, B.7B", "Mechanisms of Genetics"),
        ("bio_meiosis_and_genetic_variation", "B.8A", "Mechanisms of Genetics"), ("bio_punnett_squares_and_heredity", "B.8B", "Mechanisms of Genetics"),
        ("bio_evidence_for_evolution", "B.9A", "Biological Evolution"), ("bio_natural_selection_and_adaptation", "B.10A, B.10B", "Biological Evolution"),
        ("bio_changes_in_trait_frequency", "B.10A, B.10D", "Biological Evolution"), ("bio_speciation_extinction_and_biodiversity", "B.9B, B.10C", "Biological Evolution"),
        ("bio_photosynthesis", "B.11A", "Biological Processes and Systems"), ("bio_cellular_respiration", "B.11A", "Biological Processes and Systems"),
        ("bio_levels_of_organization", "B.12A", "Biological Processes and Systems"), ("bio_populations_and_carrying_capacity", "B.13A", "Interdependence within Environmental Systems"),
        ("bio_group_behavior", "B.13A", "Interdependence within Environmental Systems"), ("bio_energy_flow_and_matter_cycling", "B.13B", "Interdependence within Environmental Systems"),
        ("bio_carbon_cycle", "B.13C", "Interdependence within Environmental Systems"), ("bio_ecosystem_stability_and_biodiversity", "B.13D", "Interdependence within Environmental Systems")],
    "chemistry": [
        ("chem_atomic_structure_and_isotopes", "C.6B, C.6D", "Atomic Theory and the Periodic Table"), ("chem_periodic_table_and_trends", "C.5B, C.5C", "Atomic Theory and the Periodic Table"),
        ("chem_chemical_bonding", "C.7A, C.7B", "Chemical Bonding"), ("chem_molecular_structure_and_materials", "C.7C", "Chemical Bonding"),
        ("chem_intermolecular_forces_and_properties", "C.7D, C.11A", "Chemical Bonding"), ("chem_the_mole_and_molar_mass", "C.8A, C.8B", "Moles and Chemical Reactions"),
        ("chem_balancing_chemical_equations", "C.9A", "Moles and Chemical Reactions"), ("chem_types_of_chemical_reactions", "C.9B", "Moles and Chemical Reactions"),
        ("chem_stoichiometry", "C.9C, C.9D", "Moles and Chemical Reactions"), ("chem_energy_in_chemical_reactions", "C.13C", "Energy and Nuclear Chemistry"),
        ("chem_thermal_energy_and_specific_heat", "C.13B, C.13D", "Energy and Nuclear Chemistry"), ("chem_nuclear_chemistry", "C.14A, C.14B", "Energy and Nuclear Chemistry")],
    "physics": [
        ("phys_motion_and_kinematics", "P.5A, P.5C", "Motion and Forces"), ("phys_newtons_laws_and_net_force", "P.5E, P.5F, P.5G", "Motion and Forces"),
        ("phys_gravitational_force", "P.5H", "Motion and Forces"), ("phys_electric_force_and_coulombs_law", "P.6A", "Electricity and Magnetism"),
        ("phys_electric_and_magnetic_fields", "P.6B", "Electricity and Magnetism"), ("phys_electromagnetism_and_induction", "P.6B", "Electricity and Magnetism"),
        ("phys_kinetic_and_potential_energy", "P.7B", "Energy and Momentum"), ("phys_conservation_of_energy", "P.7C", "Energy and Momentum"),
        ("phys_energy_conversion_and_efficiency", "P.7A, P.7C", "Energy and Momentum"), ("phys_impulse_and_collision_safety", "P.7D", "Energy and Momentum"),
        ("phys_momentum_and_collisions", "P.7E", "Energy and Momentum"), ("phys_wave_properties", "P.8B, P.8C", "Waves and Quantum Phenomena"),
        ("phys_wave_technologies", "P.8E", "Waves and Quantum Phenomena"), ("phys_electromagnetic_radiation_and_matter", "P.8E, P.8F", "Waves and Quantum Phenomena"),
        ("phys_wave_particle_duality", "P.9A, P.9C", "Waves and Quantum Phenomena")],
    "earth-systems-science": [
        ("ess_keplers_laws_and_orbits", "ESS.5B", "Earth in Space and Time"), ("ess_earths_early_history", "ESS.6B, ESS.6C", "Earth in Space and Time"),
        ("ess_coevolution_of_life_and_earth", "ESS.6E", "Earth in Space and Time"), ("ess_earths_interior_and_mantle_convection", "ESS.8A, ESS.8B", "Solid Earth"),
        ("ess_plate_tectonics_and_crust_age", "ESS.8C, ESS.8F", "Solid Earth"), ("ess_landforms_and_earth_processes", "ESS.8E, ESS.9C", "Solid Earth"),
        ("ess_water_and_earth_materials", "ESS.9B", "Solid Earth"), ("ess_climate_and_energy_flow", "ESS.11A", "Fluid Earth"),
        ("ess_feedbacks_in_earth_systems", "ESS.11D", "Fluid Earth"), ("ess_climate_change_data_and_models", "ESS.11E", "Fluid Earth"),
        ("ess_natural_resources_and_hazards", "ESS.12A, ESS.13A", "Earth and Human Activities"), ("ess_carbon_cycle_and_earth_systems", "ESS.12F", "Earth and Human Activities"),
        ("ess_sustainability_and_human_impact", "ESS.12E, ESS.13A", "Earth and Human Activities")],
}


def label(grade):
    n = GN[grade]
    return LABEL.get(n, "Grade %d" % n)


def seed_of(grade, sort):
    return 89000 + 100 * GN[grade] + sort


def std_text(grade, code):
    n = GN[grade]
    parts = [T[c.strip()] for c in code.split(",")]
    course = {9: "Biology", 10: "Chemistry", 11: "Physics", 12: "Earth Systems Science"}.get(n)
    tail = "(summary of the Texas Essential Knowledge and Skills for %s, 19 TAC §%s)" % (
        "Science, %s" % label(grade) if course is None else course, SEC[n])
    return " ".join(parts) + " " + tail


def run_one(grade, pos, attempt):
    """runs in its own process: one US generator, captured and written for Texas"""
    import sci_common
    import ws_common
    import tx_common
    src, code, dom = G[grade][pos - 1]
    sort = pos
    seed = seed_of(grade, sort) + 7 * attempt
    ws_common.GIRLS[:] = tx_common.GIRLS
    ws_common.BOYS[:] = tx_common.BOYS
    base = sci_common.Unit

    class TUnit(base):
        def __init__(self, s):
            base.__init__(self, seed)
    sci_common.Unit = TUnit
    real = sci_common.make
    got = {}

    def cap(g, slug, so, c, st, title, seo, short, meta, kb, ks, body, faq, sets, domain=None, country="us", url=None):
        if not got:
            got.update(slug=slug, title=title, seo=seo, short=short, meta=meta, kb=kb, ks=ks, body=body, faq=faq, sets=sets)
    sci_common.make = cap
    mod = importlib.import_module("gen_us_science_" + src)
    mod.main()
    assert got, src
    n = GN[grade]
    lab = label(grade)
    shown = code
    # meta: Texas, grade and TEKS codes instead of NGSS
    meta = re.sub(r"\(NGSS [^)]*\)", "(TEKS %s)" % shown, got["meta"])
    if n >= 9:
        meta = re.sub(r"^Free high school [^ ]+( and space science)? worksheets", "Free Texas %s worksheets" % lab, meta, flags=re.I)
    else:
        meta = re.sub(r"^Free (kindergarten|grade \d|middle school) science worksheets", "Free Texas %s science worksheets" % (lab if n else "kindergarten"), meta, flags=re.I)
    if "Texas" not in meta:
        meta = re.sub(r"^Free (grade \d+|kindergarten) ", "Free Texas %s " % lab, meta, flags=re.I)
    assert "Texas" in meta and "TEKS" in meta, (src, meta)
    seo = got["seo"]
    if n == 0:
        seo = re.sub(r"^Kindergarten ", "Kindergarten ", seo)
    elif n <= 8:
        seo = re.sub(r"^Grade \d ", "Grade %d " % n, seo)
    else:
        seo = re.sub(r" \((High School )?(Biology|Chemistry|Physics|Earth Science)\)$", "", seo)
        seo = "%s (%s)" % (seo, lab)
    seo2 = seo + " (TEKS)"
    if len(seo2) <= 95:
        seo = seo2
    elif len(seo) > 95:
        seo = ("%s %s Worksheets (TEKS)" % (lab, got["title"])) if n <= 8 else ("%s Worksheets (%s, TEKS)" % (got["title"], lab))
    blob = json.dumps([got["body"], got["faq"], got["sets"], got["kb"], got["ks"], got["title"], got["short"]], ensure_ascii=False)
    m = re.search(r"NGSS|\bGrade \d|[Kk]indergarten|[Mm]iddle school|[Hh]igh school", blob)
    assert not m, (src, blob[max(0, m.start() - 80):m.end() + 40])
    url = URL["a"] if n <= 5 else URL["b"] if n <= 8 else URL["c"]
    real(grade, got["slug"], sort, shown, std_text(grade, code), got["title"], seo, got["short"], meta, got["kb"], got["ks"],
         got["body"], got["faq"], got["sets"], domain=dom, country="us-tx", url=url)
    print("us-tx/science/%s/%s" % (grade, got["slug"]))


def main(argv):
    if argv and argv[0] == "--one":
        run_one(argv[1], int(argv[2]), int(argv[3]))
        return
    grades = [argv[0]] if argv else list(G)
    for g in grades:
        pos = [int(a) for a in argv[1:]] if argv[1:] else range(1, len(G[g]) + 1)
        for p in pos:
            for att in range(6):
                r = subprocess.run([sys.executable, __file__, "--one", g, str(p), str(att)], capture_output=True, text=True)
                if r.returncode == 0:
                    sys.stdout.write(r.stdout)
                    break
                err = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "?"
                if "not enough" not in err.lower():
                    print("FAIL", g, p, G[g][p - 1][0], err)
                    break
            else:
                print("FAIL", g, p, G[g][p - 1][0], "no seed worked")


if __name__ == "__main__":
    main(sys.argv[1:])
