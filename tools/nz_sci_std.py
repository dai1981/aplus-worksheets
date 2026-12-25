# -*- coding: utf-8 -*-
"""Where the Years 1-10 science units sit in the 2026 science learning area (Science Years 0-10, required from 2027): two strands, Physical Science and
Biological Science, and four practices (investigate, evaluate, communicate, apply). Summaries in our own words. Used by nz_sci_own.py."""
import glob, json, os
URL = "https://newzealandcurriculum.tahurangi.education.govt.nz/new-zealand-curriculum-online/nzc---science-phases-1-4-years-0-10/5637290855.p"
P, B, S = "Physical Science", "Biological Science", "Science practices"
STD = {
 "year-1/features-of-plants-and-animals": (B, "Name and look closely at local plants and animals, use their English and te reo Māori names, and say which parts they have"),
 "year-1/grouping-living-things": (B, "Notice what living things have in common, sort them into groups such as plants, birds, insects and fish, and give a reason"),
 "year-1/how-objects-move": (P, "Watch how objects roll, slide and bounce, and see how shape and surface change the movement"),
 "year-1/materials-and-their-properties": (P, "Describe what objects are made of and compare materials with words such as flexible, rigid, brittle, absorbent and waterproof"),
 "year-2/daily-and-seasonal-changes": (P, "Notice patterns in the day, the weather and the seasons, and how plants, animals and people respond to them"),
 "year-2/habitats": (B, "Describe habitats such as streams, beaches and forests and how each one gives plants and animals what they need"),
 "year-2/needs-of-living-things": (B, "Identify what plants and animals, including people, need to live, grow and stay healthy"),
 "year-2/pushes-and-pulls": (P, "Describe forces as pushes and pulls that can start, stop, speed up, slow down, turn or change the shape of an object"),
 "year-3/breaking-and-building-with-materials": (P, "Test and compare materials, change them by cutting, tearing and joining, and choose a material that suits the job"),
 "year-3/changing-the-shape-of-materials": (P, "Bend, stretch, twist and squash materials, measure the change, and tell elastic, flexible, rigid and brittle materials apart"),
 "year-3/earth-and-the-sky": (P, "Observe the Sun, the Moon and the stars and describe the patterns in where and when they are seen"),
 "year-3/sound": (P, "Show that sounds are made by vibrations and change their loudness and pitch, for example with traditional Māori instruments"),
 "year-4/heat-sources-and-heat-transfer": (P, "Measure temperature, name sources of heat and describe how heat moves from warmer to cooler things"),
 "year-4/life-cycles": (B, "Compare the life cycles of plants and animals, including insects, frogs, birds and mammals"),
 "year-4/living-and-non-living-things": (B, "Use the features that living things share to decide whether something is living, once living or never living"),
 "year-4/soils-rocks-and-minerals": (P, "Compare rocks, minerals and soils by what can be seen and tested, and link their properties to how they are used"),
 "year-4/solids-liquids-and-changes-of-state": (P, "Describe solids, liquids and gases and how heating and cooling makes a material melt, freeze, evaporate or condense"),
 "year-4/working-scientifically": (S, "Ask questions that can be tested, plan a fair test, measure with care and share what was found"),
 "year-5/food-chains-and-food-webs": (B, "Show with food chains and food webs how living things in a habitat depend on each other for energy"),
 "year-5/friction-and-contact-forces": (P, "Compare friction on different surfaces, include air resistance, and show the size and direction of forces with arrows"),
 "year-5/gravity-and-magnetism": (P, "Describe gravity and magnetism as forces that act without touching and test which materials a magnet attracts"),
 "year-5/natural-and-made-materials": (P, "Compare natural and manufactured materials and explain why their properties suit particular uses"),
 "year-5/producers-consumers-and-decomposers": (B, "Describe the jobs of producers, consumers and decomposers in a habitat and what happens when one of them is lost"),
 "year-5/the-water-cycle": (P, "Explain how water moves between sea, sky, land and aquifers by evaporation, condensation, rain and flow"),
 "year-5/working-scientifically": (S, "Plan fair tests with one changed variable, record data in tables and graphs, and explain what the results show"),
 "year-6/behavioural-adaptations": (B, "Explain how what an animal does, such as being active at night or migrating, helps it to survive and breed"),
 "year-6/light-sources-and-how-light-travels": (P, "Explain that light travels in straight lines from a source and that we see things when light reaches our eyes"),
 "year-6/shadows-reflection-and-refraction": (P, "Investigate how light is blocked, reflected and bent, and use ray diagrams to explain it"),
 "year-6/slow-and-rapid-changes-to-earths-surface": (P, "Compare slow changes to the land with rapid ones such as earthquakes, eruptions, slips and floods"),
 "year-6/solids-liquids-and-gases": (P, "Use the idea of tiny particles to explain why solids, liquids and gases behave differently"),
 "year-6/structural-adaptations": (B, "Explain how body parts and plant parts suit a living thing to its habitat, using plants and animals of Aotearoa New Zealand"),
 "year-6/weathering-erosion-and-deposition": (P, "Explain how water, wind and ice break rock, carry it away and drop it in a new place"),
 "year-6/working-scientifically": (S, "Identify variables, choose equipment, repeat measurements and judge how far the evidence supports a claim"),
 "year-7/conductors-insulators-and-energy": (P, "Test conductors and insulators and describe how electrical energy is carried and changed into light, heat, sound or movement"),
 "year-7/electric-circuits": (P, "Build and draw circuits with the standard symbols and explain what happens when parts are added or removed"),
 "year-7/physical-conditions-of-habitats": (B, "Measure conditions such as light, temperature, moisture and salt, and explain where plants and animals can live"),
 "year-7/reversible-and-irreversible-changes": (P, "Tell physical changes from chemical changes and look for evidence that a new substance has formed"),
 "year-7/the-solar-system": (P, "Describe the planets and explain day and night, the year and the seasons by the movement and tilt of the Earth"),
 "year-7/working-scientifically": (S, "Write a hypothesis, control variables, collect reliable data and draw a conclusion that fits the evidence"),
 "year-8/balanced-and-unbalanced-forces": (P, "Use force diagrams to explain balanced and unbalanced forces, turning effects such as a seesaw, and changes in speed"),
 "year-8/classification-and-dichotomous-keys": (B, "Classify living things by shared features, use scientific names and make and use a key"),
 "year-8/earth-sun-and-moon": (P, "Model the 29.5-day cycle of the Moon, eclipses and tides, and connect the cycle with the maramataka"),
 "year-8/food-webs-and-ecosystems": (B, "Explain relationships in an ecosystem, such as competition, predation and mutualism, and how a change to one population affects others"),
 "year-8/mixtures-and-separation": (P, "Tell pure substances from mixtures and choose a way to separate a mixture: sieving, settling, filtering, evaporating or chromatography"),
 "year-8/particle-theory": (P, "Use the particle model to explain states of matter, changes of state, density and expansion"),
 "year-8/working-scientifically": (S, "Plan a valid investigation, deal with anomalies and errors, and evaluate the method and the conclusion"),
 "year-9/body-systems": (B, "Explain how cells, tissues and organs work together in the digestive, circulatory and gas exchange systems"),
 "year-9/cells": (B, "Compare prokaryotic and eukaryotic cells, and plant and animal cells, and link the parts of a cell to their jobs"),
 "year-9/elements-compounds-and-mixtures": (P, "Use symbols, formulae and particle diagrams for elements, compounds and mixtures"),
 "year-9/energy-transfers-and-transformations": (P, "Follow energy as it is transferred and transformed, and compare ways of generating electricity in New Zealand"),
 "year-9/physical-and-chemical-change": (P, "Recognise chemical reactions, write word equations and explain why mass is conserved"),
 "year-9/plate-tectonics": (P, "Use evidence for moving plates to explain earthquakes, volcanoes and mountains around the Pacific Ring of Fire"),
 "year-9/rock-cycle": (P, "Explain how igneous, sedimentary and metamorphic rocks form and change over geological time"),
 "year-9/working-scientifically": (S, "Design an investigation, analyse data with graphs and averages, and evaluate claims made by others"),
 "year-10/atomic-structure-and-radioactivity": (P, "Describe how the model of the atom developed, including the work of Ernest Rutherford, and explain isotopes and radioactive decay"),
 "year-10/chemical-reactions-and-equations": (P, "Describe combination, decomposition, combustion and neutralisation reactions and write balanced equations"),
 "year-10/conservation-of-energy-and-efficiency": (P, "Use the conservation of energy to work out useful output, wasted energy and efficiency"),
 "year-10/nervous-and-endocrine-systems": (B, "Explain how nerves and hormones coordinate the body and keep conditions such as body temperature steady"),
 "year-10/reproduction": (B, "Compare sexual and asexual reproduction in plants and animals and describe human reproduction"),
 "year-10/the-carbon-cycle": (B, "Explain how photosynthesis, respiration, decomposition and burning move carbon between living things, air, sea and rock"),
 "year-10/waves-sound-and-light": (P, "Use wavelength, frequency, amplitude and speed to describe waves, and describe the electromagnetic spectrum and its uses"),
 "year-10/working-scientifically": (S, "Plan and carry out a safe, ethical and valid investigation, process the data and evaluate the evidence"),
}
def phase(n): return 1 if n <= 3 else 2 if n <= 6 else 3 if n <= 8 else 4
def apply(root):
    n = 0
    for f in glob.glob(os.path.join(root, "content/nz/science/year-*/*.json")):
        k = "/".join(f.split("/")[-2:])[:-5]; y = int(k[5:].split("/")[0])
        if y > 10: continue
        dom, t = STD[k]; u = json.load(open(f, encoding="utf-8")); s = json.dumps(u, ensure_ascii=False, indent=1)
        u.update(domain=dom, standard_code="NZ Curriculum Science (2026) · Phase %d · %s" % (phase(y), dom), standard_url=URL,
                 standard_text="%s (our summary of the New Zealand Curriculum, Science Years 0–10, 2026: %s)." % (t, dom))
        r = json.dumps(u, ensure_ascii=False, indent=1)
        if r != s: open(f, "w", encoding="utf-8").write(r); n += 1
    print("standards:", n, "files")
