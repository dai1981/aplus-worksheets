# -*- coding: utf-8 -*-
"""Units of the Tennessee TCAP practice (tools/us_tn.py), subject `tcap`:
ELA, Mathematics and Science Grades 3–8, Social Studies Grades 6–8, and the end-of-course tests
Algebra I, Geometry, Algebra II, English I, English II, Biology and U.S. History.
Units are the CAASPP / FAST / Regents / STAAR units with the Tennessee Academic Standards reporting categories."""
import us_caaspp_units as C
import fl_fast_units as F
import ny_regents_units as N
import tx_staar_units as T
from tx_staar_units import S, SS
from ca_eqao_units import U
from us_caaspp_units import _d

URL = "https://www.tn.gov/education/districts/lsi/assessment.html"
TS = "the Tennessee Academic Standards"
SECT = {}
for _g in range(3, 9):
    SECT["grade-%d-ela" % _g] = ("Grade %d ELA" % _g, URL, "Tennessee Comprehensive Assessment Program (TCAP), Grade %d English Language Arts, based on %s for English Language Arts" % (_g, TS))
for _g in range(3, 9):
    SECT["grade-%d-math" % _g] = ("Grade %d Math" % _g, URL, "Tennessee Comprehensive Assessment Program (TCAP), Grade %d Mathematics, based on %s for Mathematics" % (_g, TS))
for _g in range(3, 9):
    SECT["grade-%d-science" % _g] = ("Grade %d Science" % _g, URL, "Tennessee Comprehensive Assessment Program (TCAP), Grade %d Science, based on %s for Science" % (_g, TS))
for _g in range(6, 9):
    SECT["grade-%d-social-studies" % _g] = ("Grade %d Social Studies" % _g, URL, "Tennessee Comprehensive Assessment Program (TCAP), Grade %d Social Studies, based on %s for Social Studies" % (_g, TS))
for _k, _n, _s in (("algebra-i", "Algebra I", "Mathematics"), ("geometry", "Geometry", "Mathematics"), ("algebra-ii", "Algebra II", "Mathematics"),
                   ("english-i", "English I", "English Language Arts"), ("english-ii", "English II", "English Language Arts"),
                   ("biology", "Biology", "Science"), ("us-history", "U.S. History", "Social Studies")):
    SECT[_k] = (_n, URL, "Tennessee Comprehensive Assessment Program (TCAP), %s end-of-course test, based on %s for %s" % (_n, TS, _s))
ORDER = list(SECT)


def label(sect):
    return "TCAP " + SECT[sect][0]


def subject(sect):
    return "tcap"


def _math(g):
    return [_d(u, u["dom"]) for u in C._math(g)]


for _g in range(3, 9):
    globals()["grade_%d_math" % _g] = (lambda g: lambda: _math(g))(_g)

RL, RI, VO, LG = "Reading: Literature", "Reading: Informational Text", "Vocabulary", "Language and Conventions"
ED = {"Reading Literary Texts": RL, "Reading Informational Texts": RI, "Reading: Vocabulary": VO, "Writing: Revise and Edit": LG,
      "Reading Literary and Informational Texts": "Reading: Literature and Informational Text"}


def _ela(g):
    return [_d(u, ED[u["dom"]]) for u in C._ela(g)]


for _g in range(3, 9):
    globals()["grade_%d_ela" % _g] = (lambda g: lambda: _ela(g))(_g)


def _eng(key, extra):
    out = [_d(u, LG if u["slug"].startswith("revising") else (RL if "literary" in u["slug"] else RI)) for u in F._reading(key)]
    for u in N.english_language_arts():
        if u["slug"] in extra:
            out.append(_d(u, {"literary-texts": RL, "informational-texts": RI}.get(u["slug"], VO if "vocab" in u["slug"] else LG)))
    return out


def english_i():
    return _eng("english-i", ("literary-texts", "vocabulary-in-context"))


def english_ii():
    return _eng("english-ii", ("informational-texts", "language-conventions"))


def algebra_i():
    return [_d(u, u["dom"]) for u in N.algebra_i()]


def geometry():
    return [_d(u, u["dom"]) for u in N.geometry()]


def algebra_ii():
    return [_d(u, u["dom"]) for u in N.algebra_ii()]


# ---------------- science ----------------
PS, LS, ES, ET = "Physical Sciences", "Life Sciences", "Earth and Space Sciences", "Engineering, Technology and Applications of Science"


def _s(rows):
    return [U(slug, dom, title, kb, ks, std, [x for g, ss in src for x in S(g, *ss)]) for slug, dom, title, kb, ks, std, src in rows]


def grade_3_science():
    return _s([
        ("forces-motion-and-magnets", PS, "Forces, Motion and Magnets", "Unbalanced forces change motion.",
         "Describe balanced and unbalanced forces, patterns of motion, magnets and static electricity.",
         "describe the effects of balanced and unbalanced forces on motion and the forces between magnets and charged objects",
         [(3, ("balanced-and-unbalanced-forces", "patterns-of-motion", "magnets-and-static-electricity", "designing-with-magnets")), (4, ("gravity",))]),
        ("matter-and-energy", PS, "Matter and Energy", "Heating and cooling can change the state of matter.",
         "Describe solids, liquids and gases, changes of state and forms of energy.",
         "describe the properties and states of matter and forms of energy",
         [(3, ("solids-liquids-gases-and-changes-of-state", "forms-of-energy", "energy-and-speed")), (4, ("classifying-matter-by-properties", "mixtures-and-solutions"))]),
        ("life-cycles-and-traits", LS, "Life Cycles and Traits", "Offspring inherit traits from their parents.",
         "Compare life cycles of plants and animals and explain inherited traits and traits affected by the environment.",
         "compare life cycles and explain inherited traits and the influence of the environment",
         [(3, ("life-cycles", "animal-structures")), (4, ("inherited-traits", "traits-and-the-environment", "plant-structures"))]),
        ("habitats-and-survival", LS, "Habitats and Survival", "Living things survive where their needs are met.",
         "Explain animal groups, habitats, food chains, migration and how environmental change affects organisms.",
         "explain how organisms depend on their habitats and how changes in the environment affect survival",
         [(3, ("animal-groups", "habitats-and-survival", "environmental-change", "energy-in-food-chains", "migration-hibernation-and-dormancy"))]),
        ("weather-and-climate", ES, "Weather and Climate", "Climate is the usual weather of a place over many years.",
         "Read weather data, compare climates and describe ways to reduce damage from weather hazards.",
         "use weather data, compare climates and evaluate solutions to weather hazards",
         [(3, ("weather-data", "weather-hazards", "natural-hazards")), (4, ("climates-of-the-world", "water-on-earth"))]),
        ("sun-moon-soil-and-resources", ES, "The Sun, Moon, Soil and Resources", "The Sun is the star at the center of our solar system.",
         "Describe the Sun, Earth and Moon, how soil forms, fossils and how to conserve natural resources.",
         "describe objects in the sky, soil, fossils and the conservation of natural resources",
         [(3, ("sun-earth-moon-and-the-planets", "how-soil-forms", "using-and-conserving-natural-resources", "fossils-and-past-environments")),
          (4, ("patterns-in-the-night-sky", "energy-resources")), (5, ("shadows-day-and-night", "protecting-earths-resources"))]),
    ])


def grade_4_science():
    return _s([
        ("energy-and-circuits", PS, "Energy and Electric Circuits", "Energy moves from place to place.",
         "Explain energy transfer, electric circuits, energy conversions and energy resources.",
         "explain how energy is transferred and converted, including in electric circuits",
         [(4, ("energy-transfer", "electric-circuits", "energy-resources")), (3, ("forms-of-energy", "energy-and-speed")), (5, ("energy-conversions",))]),
        ("waves-and-light", PS, "Waves and Light", "We see objects when light reflects into our eyes.",
         "Describe waves, light, reflection and how we see.",
         "describe patterns of waves and how light reflects so we can see objects",
         [(4, ("waves",)), (5, ("light-and-how-we-see", "shadows-day-and-night"))]),
        ("plant-and-animal-structures", LS, "Plant and Animal Structures", "Structures help living things survive.",
         "Explain how plant and animal structures help them grow, survive and reproduce.",
         "explain how internal and external structures support survival, growth and reproduction",
         [(4, ("plant-structures", "what-plants-need-to-grow", "inherited-traits")), (3, ("animal-structures",)), (5, ("structures-and-behaviors-for-survival",))]),
        ("food-webs-and-ecosystems", LS, "Food Webs and Ecosystems", "Producers make food; consumers eat it.",
         "Describe food webs, energy flow and how organisms depend on each other.",
         "describe how energy flows through food webs and how organisms interact in ecosystems",
         [(4, ("food-webs",)), (3, ("energy-in-food-chains", "habitats-and-survival")), (5, ("energy-in-food", "healthy-ecosystems"))]),
        ("earths-changing-surface", ES, "Earth’s Changing Surface", "Weathering breaks rock; erosion moves it.",
         "Explain weathering, erosion and deposition, rock layers and fossils, and natural hazards.",
         "explain how weathering, erosion and natural hazards change Earth’s surface and what rock layers show",
         [(4, ("weathering-and-erosion", "rock-layers-and-fossils", "water-on-earth")), (3, ("natural-hazards", "how-soil-forms"))]),
        ("sun-moon-and-stars", ES, "The Sun, Moon and Stars", "Earth’s rotation causes day and night.",
         "Explain patterns in the sky, day and night, the Moon and climates around the world.",
         "explain patterns of the Sun, Moon and stars caused by Earth’s rotation and orbit",
         [(4, ("patterns-in-the-night-sky", "climates-of-the-world")), (3, ("sun-earth-moon-and-the-planets",)), (5, ("shadows-day-and-night",))]),
    ])


def grade_5_science():
    return C.grade_5_science()


def grade_6_science():
    return _s([
        ("ecosystems-and-interactions", LS, "Ecosystems and Interactions", "Organisms compete for limited resources.",
         "Explain competition, predation and symbiosis, limiting resources and how populations change.",
         "explain interactions among organisms and how resources affect populations",
         [(6, ("interactions-in-ecosystems", "resources-and-populations", "variation-and-survival")), (7, ("cycling-of-matter-and-energy-flow",)), (8, ("ecosystem-changes",))]),
        ("earth-moon-and-sun", ES, "Earth, Moon and Sun", "Earth’s tilt causes the seasons.",
         "Explain seasons, tides, Moon phases and eclipses, gravity in the solar system and its scale.",
         "explain the motions of Earth, the Moon and the Sun and the role of gravity in the solar system",
         [(6, ("earth-moon-sun-system", "seasons-and-tides")), (7, ("gravity-in-the-solar-system", "scale-of-the-solar-system"))]),
        ("weather-climate-and-the-atmosphere", ES, "Weather, Climate and the Atmosphere", "Air masses meet at fronts.",
         "Explain air masses, ocean and atmosphere circulation and how climate is changing.",
         "explain how the Sun, air masses and ocean currents shape weather and climate",
         [(6, ("earths-systems",)), (8, ("air-masses-and-weather", "ocean-and-atmosphere-circulation", "global-temperature-and-climate-change"))]),
        ("energy-and-heat-transfer", PS, "Energy and Heat Transfer", "Heat moves from warmer to cooler objects.",
         "Explain kinetic and potential energy, thermal energy and how heat moves by conduction, convection and radiation.",
         "explain kinetic and potential energy and the transfer of thermal energy",
         [(6, ("kinetic-energy", "potential-energy")), (7, ("thermal-energy-and-temperature", "designing-to-control-heat-transfer"))]),
        ("natural-resources-and-human-impact", ET, "Natural Resources and Human Impact", "Some resources cannot be replaced.",
         "Compare renewable and nonrenewable resources and explain how people affect the environment.",
         "compare renewable and nonrenewable resources and evaluate human impact on the environment",
         [(6, ("natural-resources",)), (7, ("human-impact-on-the-environment",)), (8, ("protecting-biodiversity",))]),
    ])


def grade_7_science():
    return _s([
        ("atoms-elements-and-compounds", PS, "Atoms, Elements and Compounds", "Atoms join to form molecules.",
         "Describe atoms and molecules, the periodic table, pure substances and mixtures, and density.",
         "describe the structure of matter and classify pure substances and mixtures",
         [(7, ("atoms-and-molecules",)), (6, ("metals-nonmetals-and-metalloids", "pure-substances-and-mixtures", "particles-and-states-of-matter", "density"))]),
        ("chemical-reactions", PS, "Physical and Chemical Changes", "A new substance forms in a chemical change.",
         "Tell physical from chemical changes, explain solutions and show that atoms are conserved in reactions.",
         "distinguish physical and chemical changes and explain conservation of mass in reactions",
         [(7, ("properties-and-chemical-reactions", "solutions-and-dissolving")), (6, ("physical-and-chemical-changes",)), (8, ("conservation-of-atoms",))]),
        ("cells-and-body-systems", LS, "Cells and Body Systems", "Cells are the basic unit of life.",
         "Explain cell theory, cell parts, levels of organization and how body systems work together.",
         "explain the structure and function of cells and how body systems interact",
         [(6, ("cells-and-cell-theory", "levels-of-organization-and-cell-types")), (7, ("body-systems",)), (8, ("parts-of-a-cell",))]),
        ("photosynthesis-and-respiration", LS, "Photosynthesis and Respiration", "Plants turn light energy into food.",
         "Explain photosynthesis, cellular respiration and how matter cycles and energy flows.",
         "explain photosynthesis and cellular respiration and the cycling of matter and flow of energy",
         [(8, ("photosynthesis",)), (7, ("cycling-of-matter-and-energy-flow",))]),
        ("reproduction-and-heredity", LS, "Reproduction and Heredity", "Sexual reproduction mixes genes from two parents.",
         "Compare asexual and sexual reproduction, explain genes and mutations and selective breeding.",
         "compare asexual and sexual reproduction and explain how genes pass traits to offspring",
         [(7, ("asexual-and-sexual-reproduction", "artificial-selection-and-genetic-engineering")), (8, ("genes-and-mutations",))]),
    ])


def grade_8_science():
    return C.grade_8_science()


BI = {"biomolecules-cells-and-viruses": "Cells", "cell-transport-enzymes-and-homeostasis": "Cells",
      "photosynthesis-respiration-and-plants": "Matter and Energy", "cell-cycle-and-cell-division": "Heredity",
      "dna-and-genetics": "Heredity", "evolution": "Evolution", "ecological-relationships-and-populations": "Ecosystems",
      "ecosystems-energy-and-cycles": "Ecosystems"}


def biology():
    return [_d(u, BI[u["slug"]]) for u in F.T.units("biology")]


# ---------------- social studies ----------------
AW, MW, UH = "Ancient Civilizations", "World History and Geography", "United States History and Geography"


def _ss(rows):
    return [U(slug, dom, title, kb, ks, std, list(src)) for slug, dom, title, kb, ks, std, src in rows]


def grade_6_social_studies():
    return _ss([
        ("early-humans-and-river-civilizations", AW, "Early Humans and River Civilizations", "Farming let people settle in one place.",
         "Explain early humans, the rise of farming and the river civilizations of Mesopotamia, Egypt and India.",
         "explain how early humans developed agriculture and how the civilizations of Mesopotamia, Egypt and India formed",
         SS("grade-6", "early-humans-and-mesopotamia", "ancient-egypt", "ancient-india")),
        ("ancient-china-greece-and-rome", AW, "Ancient China, Greece and Rome", "Athens developed an early democracy.",
         "Describe ancient China, the city-states of Greece, the Roman Republic and Empire, and their lasting ideas.",
         "describe the governments, cultures and legacies of ancient China, Greece and Rome",
         SS("grade-6", "ancient-china", "ancient-greece", "ancient-rome")),
    ])


def grade_7_social_studies():
    return _ss([
        ("the-islamic-world-africa-and-the-americas", MW, "The Islamic World, Africa and the Americas", "Trade spread goods and ideas.",
         "Describe the rise of Islam, the trading kingdoms of West Africa and the Maya, Aztec and Inca civilizations.",
         "describe the rise and spread of Islam, the kingdoms of medieval Africa and the civilizations of Mesoamerica and the Andes",
         SS("grade-7", "the-islamic-world", "medieval-africa", "mesoamerica-and-the-andes") + [("content", "us/ap/world-history", "the-global-tapestry")]),
        ("asia-and-europe", MW, "Medieval Asia and Europe", "Feudalism traded land for loyalty.",
         "Describe medieval China and Japan, feudal Europe, the Renaissance and the Reformation.",
         "describe medieval China and Japan, feudal Europe, the Renaissance and the Reformation",
         SS("grade-7", "medieval-china-and-japan", "medieval-europe", "renaissance-and-reformation")
         + [("content", "us/ap/world-history", "networks-of-exchange"), ("content", "us/ap/world-history", "land-based-empires")]),
    ])


def grade_8_social_studies():
    return [_d(u, UH) for u in T.grade_8_social_studies()]


US = {"civil-war-and-reconstruction": "Reconstruction and the Gilded Age", "industrialization-and-the-progressive-era": "Industrialization and the Progressive Era",
      "imperialism-and-world-war-i": "Imperialism and World War I", "depression-new-deal-and-world-war-ii": "The Great Depression and World War II",
      "cold-war-and-civil-rights": "The Cold War and Civil Rights", "modern-america": "Modern America"}


def us_history():
    return [_d(u, US[u["slug"]]) for u in F.units("us-history")]


def units(sect):
    return globals()[sect.replace("-", "_")]()
