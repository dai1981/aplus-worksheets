#!/usr/bin/env python3
"""Irish facts and the Irish curriculum for the science (and some English and computing) units in content/ie. Run after ie_port.py build and ie_local.py; safe to run again.
Primary: STEM Education Specification (NCCA, 2025), strands Nature of STEM, Living Things, Materials, Energy and Forces, Technology, Engineering, stages 1-4.
Junior Cycle Science (NCCA, 2015): learning outcomes by strand. Leaving Certificate Biology, Chemistry, Physics: specifications for 5th Year from September 2025.
python3 tools/ie_sci_local.py [--dry]"""
import base64, glob, gzip, json, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = [("Portugal mains:", "Irish mains:"), ("in Portugal homes", "in Irish homes"), ("On a Portugal traffic-light label", "On a traffic-light food label"), ("a Portugal plug", "an Irish plug"), ("Average Portugal temperatures", "Average temperatures in Ireland"),
 ("to make Portugal fresh water potable", "to make fresh water potable"), ("New Killarney", "New York"), ("found in Dublin clay", "found in a cave in Cork"), ("peppered moths near Cork", "peppered moths near Manchester"),
 ("Dublin Underground map", "Luas map"), ("The Shard", "Liberty Hall"), ("1s, 2s, 2c, 3s, 3c, 4s", "1s, 2s, 2p, 3s, 3p, 4s"), ("1s 2s 2c 3s 3c 4s", "1s 2s 2p 3s 3p 4s"), ("Higher tier explanation.", "This is the extra step in the explanation."), ("Higher tier: the", "The")]
RX = [(r"\b([23])c (sub-shell|electron|orbital)", r"\1p \2"), (r"(sub-shell[^.]{0,40}?)\b([23])c\b", r"\1\2p"), (r" \(higher tier\)", ""), (r" Higher tier\.", ""), (r"\bHigher tier\.", "This goes a step further than the basics."), (r"Higher tier: ", ""),
 (r"\bJunior Cycle Combined Science\b", "Junior Cycle Science"), (r"\b(Combined Science) ", "Science ")]
ONE = {"third-class/food-chains": [("tawny owl", "long-eared owl"), ("field vole", "bank vole")], "third-year/ecology": [("chipmunk", "wood mouse"), ("weasel", "stoat"), ("crayfish", "minnows"), ("raccoons", "otters"), ("raccoon", "otter"), ("English oak trees", "pedunculate oak trees"), ("snakes", "kestrels")],
 "first-year/ecosystems-and-food-webs": [("prairie dogs", "rabbits"), ("prairie dog", "rabbit"), ("snake", "stoat") ],
 "third-year/electricity": [("National Grid", "national grid")], "fifth-class/adaptation-and-evolution": [("as Britain's air", "as the air in English factory towns")], "third-class/grouping-living-things": [("find a woodpecker", "find a treecreeper")],
 "fifth-class/fossils": [("Britain was once", "Ireland was once")], "second-class/how-fossils-are-formed": [("Britain was once", "Ireland was once")], "fifth-class/classifying-living-things": [("slow worm", "common lizard")]}
U = ("https://www.curriculumonline.ie/primary/curriculum-areas/updated-science-technology-engineering-and-mathematics-(stem)-education/", "https://www.curriculumonline.ie/junior-cycle/junior-cycle-subjects/science/", "https://www.curriculumonline.ie/senior-cycle/senior-cycle-subjects/%s/")
STAGE = {"senior-infants": 1, "first-class": 2, "second-class": 2, "third-class": 3, "fourth-class": 3, "fifth-class": 4, "sixth-class": 4}
P = {   # stage + strand -> what children do, in our own words
 "1L": ("Living Things", "Get to know the parts of the body, look closely at plants and animals near home and school, sort them, and use the senses to ask questions"),
 "1M": ("Materials", "Explore everyday materials indoors and outdoors: what they are like, what they are used for and how they can change"),
 "1E": ("Energy and Forces", "Notice where energy comes from and what it makes happen, such as the Sun warming and lighting our day"),
 "2L": ("Living Things", "Tell living from non-living, find out what people, animals and plants need, and follow how plants grow and animals develop"),
 "2M": ("Materials", "Compare natural and synthetic materials, ask questions that can be tested, and see how weather, heat and time change materials"),
 "2E": ("Energy and Forces", "Look at energy in daily life and investigate how forces, light and magnets affect things"),
 "2N": ("Nature of STEM", "Look at home, school and the yard with STEM eyes: ask, predict, test, record and talk about what was found"),
 "3L": ("Living Things", "Locate the main organs and learn how they work, group plants and animals, and explore how living things depend on each other in a habitat"),
 "3M": ("Materials", "Group materials by property and state, and carry out open-ended investigations of heating, cooling, mixing and permanent and reversible change"),
 "3E": ("Energy and Forces", "Investigate how energy is stored and changed, and use fair tests to see how forces, simple machines, sound and light behave"),
 "3S": ("Energy and Forces", "Explore the Earth, Sun and Moon and the light and seasons they give us"),
 "3N": ("Nature of STEM", "Plan a fair test, collect results and see how ideas in science have grown over time"),
 "4L": ("Living Things", "Investigate how body systems work together, the role of good food, and how biology helps us to protect biodiversity in Ireland"),
 "4M": ("Materials", "Link everyday materials to chemistry, and use fair tests to combine, separate and change them"),
 "4E": ("Energy and Forces", "Investigate circuits, light, sound, friction, gravity and moving water, and discuss energy for society"),
 "4S": ("Energy and Forces", "Use models to explore the Earth in space, gravity and light"),
 "4N": ("Nature of STEM", "Identify what makes an investigation scientific and discuss STEM issues in Ireland and in the world")}
PU = {"senior-infants": "L L L L L L L L M M E E", "first-class": "L L L L L L L L L M M N", "second-class": "L L L L L L M M E E E E E N", "third-class": "L L L L L M M M E E E E N", "fourth-class": "L L L M M M M S S E E E E N",
 "fifth-class": "L L L L L L L L L E E E E E E N", "sixth-class": "L L L L L M M M M E E E S"}
J = {"NS3": "design, plan and carry out investigations", "ES1": "describe the relationships between bodies in space", "ES2": "use a model to explore how the universe began", "ES3": "interpret data that compares Earth with other bodies in the solar system", "ES4": "model the Earth, Sun and Moon to explain day length, seasons, phases and eclipses",
 "ES5": "describe how matter such as carbon and water is cycled", "ES6": "research energy sources and weigh up how we can meet our needs", "ES7": "show how natural factors and people influence the climate",
 "CW1": "test whether mass is unchanged when substances change", "CW2": "use particle models to explain changes of state and the separation of mixtures", "CW3": "describe and model the structure of the atom", "CW4": "sort substances into elements, compounds, mixtures, metals, non-metals and solutions", "CW5": "use the Periodic Table to predict the ratio of atoms in compounds",
 "CW6": "investigate the properties of materials", "CW7": "investigate what changes the rate of a chemical reaction", "CW8": "investigate reactions between acids and bases, with indicators and the pH scale", "CW9": "describe the energy changes in chemical reactions with energy profile diagrams", "CW10": "evaluate how people extract, use, dispose of and recycle materials",
 "PW1": "choose and use suitable measuring instruments", "PW2": "identify and measure or calculate length, mass, time, temperature, area, volume, density, speed, acceleration, force, potential difference, current, resistance and electrical power", "PW3": "investigate patterns and relationships between physical quantities", "PW4": "research how physics is used and its effect on society", "PW5": "design and build simple electronic circuits",
 "PW6": "explain the conservation of energy and follow energy as it changes and spreads out", "PW7": "design, build and test a device that changes energy from one form to another", "PW8": "research the ethical and sustainability issues of making and using electricity",
 "BW1": "investigate the structure of plant and animal cells and relate it to what they do", "BW2": "describe asexual and sexual reproduction, inheritance and variation", "BW3": "outline evolution by natural selection", "BW4": "describe the digestive, circulatory and respiratory systems and how they work together", "BW5": "carry out a habitat study and look for adaptation, competition and interdependence",
 "BW6": "evaluate how health is affected by inherited factors, environment, lifestyle and micro-organisms", "BW7": "describe respiration and photosynthesis and investigate what affects them", "BW8": "explain how matter and energy flow through ecosystems", "BW9": "explain human sexual reproduction and discuss the issues around it", "BW10": "evaluate how we can conserve biodiversity and use ecosystems responsibly"}
JN = {"NS": "Nature of Science", "ES": "Earth and Space", "CW": "Chemical World", "PW": "Physical World", "BW": "Biological World"}
JU = {"first-year": "BW4 BW4 BW7 BW7 BW5+BW8 CW4+CW5 CW4+CW6 CW1+CW2 CW10 ES7+ES5 PW2+PW5 PW3+PW4 PW6+PW8", "second-year": "BW2 BW2+BW3 BW6 CW10+CW4 CW6 PW2+PW3 PW2+PW3 PW2+PW6 PW3 PW6+PW3 ES1+ES3",
 "third-year": "BW1 BW1+BW2 BW4+BW1 BW6 CW5+CW3 CW1 CW8 CW9 PW6+PW8 PW2+PW5 PW2+CW2 CW3 BW7 BW6 BW2+BW3 BW5+BW10 CW7 CW10 CW4+CW6 ES7 CW10+ES6 PW2+PW3 PW3+PW4 PW3+PW4"}
S = {"fifth-year": ["Biology|1.2 Biomolecules|carbohydrates, lipids, proteins, nucleic acids, water and the carrier molecules of the cell", "Biology|1.3 Cells and 2.4 Response|cells seen with the microscope, organelles, and how the immune system answers an infection", "Biology|2.6 Transport and transfer|osmosis, breathing, circulation and transport in plants", "Biology|2.3 Cell division, DNA replication and protein synthesis|the genetic code, meiosis, mutation and where variation comes from",
  "Chemistry|1.2 Atomic structure and 1.4 Quantifying matter|electronic configurations, isotopes, the mole and concentration", "Chemistry|2.1 Chemical bonding, 2.2 Intermolecular forces and molecular shapes and 3.1 Thermochemistry|the kinds of bond, the shapes of molecules and enthalpy changes", "Chemistry|3.2 Rates of reaction and 3.3 Chemical equilibrium|collision theory, catalysts, Le Châtelier’s principle and Kc", "Chemistry|1.3 The periodic table and 3.5 Electrochemistry|trends in the groups, oxidation numbers and redox", "Chemistry|2.4 Hydrocarbons and 4.2 Reactivity of organic compounds|alkanes, alkenes, alcohols and how they react",
  "Physics|4.2 Photoelectric emission and 4.5 Mass–energy equivalence|photons, energy levels and the particles of the Standard Model", "Physics|2.3 Wave behaviour, 2.6 Superposition and 2.7 Wave effects|refraction, stationary waves, interference and diffraction", "Physics|1.1 to 1.4 Motion, forces, stretching and energy|the equations of motion, Newton’s laws, Hooke’s law, work and energy", "Physics|3.3 Electric circuits|current, potential difference, resistance, resistivity, power and domestic circuits"],
 "sixth-year": ["Biology|2.2 Photosynthesis and respiration and 3.1 Ecology|the stages of photosynthesis and respiration and the flow of energy", "Biology|2.4 Response and 2.6 Transport and transfer|nerves, hormones, muscles and excretion", "Biology|1.4 Genetic inheritance, 1.5 Evolution and 3.1 Ecology|Mendel’s laws, linkage, sex linkage, natural selection and populations", "Biology|2.3 Protein synthesis and 3.3 Genetic engineering|how genes are switched on and off, PCR, gel electrophoresis, DNA profiling and the ethics of using them",
  "Chemistry|3.1 Thermochemistry and 3.2 Rates of reaction|Hess’s law and rates from graphs, with entropy and rate equations as an extension", "Chemistry|3.4 Acid–base systems and 3.5 Electrochemistry|pH, Kw, Ka, titration curves and electrochemical cells", "Chemistry|1.3 The periodic table|the d-block metals: ions, colours, oxidation states and catalysts", "Chemistry|4.2 Reactivity of organic compounds|aldehydes, ketones, acids, esters and aromatics, their mechanisms and how they are identified",
  "Physics|1.6 Uniform circular motion and 1.5 Forces in a gravitational field|centripetal force, simple harmonic motion and the pendulum", "Physics|2.1 Transfer of heat energy and temperature change|specific heat capacity and latent heat, with ideal gases as an extension", "Physics|1.5 Forces in a gravitational field and 3.2 Modelling electric fields|the two inverse square laws, field strength and potential", "Physics|3.4 to 3.6 Magnetic fields, forces on currents and induction|the force on a current, flux, Faraday’s law and transformers", "Physics|4.4 Radioactivity to 4.6 Harnessing nuclear energy|half-life, binding energy, fission and fusion"]}
PYRS = [(r"\boils and spreads, dairy and other fatty foods\b", "fats, spreads and oils, such as butter and rapeseed oil"), (r"\boils and spreads\b", "fats, spreads and oils"), (r"\bbeans, pulses, fish, eggs, meat and other proteins\b", "meat, poultry, fish, eggs, beans and nuts"),
 (r"\bpotatoes, bread, rice, pasta and other starchy foods\b", "wholemeal cereals and breads, potatoes, pasta and rice"), (r"\bdairy and alternatives\b", "milk, yogurt and cheese"), (r"\bfruit and vegetables, such as carrots, peas and apples\b", "vegetables, salad and fruit, such as carrots and apples")]
def PYR(s):            # the Irish Food Pyramid (Healthy Ireland, HSE) in place of the English Eatwell Guide
    s = re.sub(r"In the Eatwell Guide, which food group does (.+?) belong to\?", r"On which shelf of the Irish Food Pyramid do we find \1?", s)
    if "Eatwell" in s:
        s = s.replace("The Eatwell Guide shows five main food groups.", "The Food Pyramid has five shelves we need every day, and a top shelf that we do not.")
        s = re.sub(r"The Eatwell Guide has fruit and vegetables;.*", "The Irish Food Pyramid has shelves for vegetables, salad and fruit; wholemeal cereals and breads, potatoes, pasta and rice; milk, yogurt and cheese; meat, fish, eggs, beans and nuts; and fats, spreads and oils. Sweets, crisps and fizzy drinks are on the top shelf: not needed every day.", s)
        s = re.sub(r"\bEatwell Guide\b", "Food Pyramid", s)
    s = re.sub(r"^([A-Z][\w ]+?) are rich in (fat|protein|carbohydrates|vitamins and minerals)\.$", r"\1: a food rich in \2.", s)
    for a, b in PYRS: s = re.sub(a, b, s)
    for a, b in (("Which is the smallest part of the Food Pyramid?", "On the Food Pyramid, which of these do we need the fewest servings of?"), ("According to the Food Pyramid, about how much of what we eat should be fruit and vegetables?", "According to the Irish Food Pyramid, how many servings of vegetables, salad and fruit should we eat a day?"),
                 ("At least 5 portions a day.", "They are on the biggest shelf, at the bottom of the pyramid."), ("about a third fruit and vegetables, about a third starchy foods, smaller amounts of protein, dairy, and oils", "most of all vegetables, salad and fruit (5 to 7 servings a day), then wholemeal cereals and potatoes, then milk foods, then meat, fish and beans, and very little fat and oil")): s = s.replace(a, b)
    s = s.replace("potatoes, bread, rice, pasta</p>", "wholemeal cereals, breads, potatoes and pasta</p>").replace("potatoes, bread, rice, pasta<", "wholemeal cereals, breads, potatoes and pasta<")
    return "vegetables, salad and fruit" if s == "fruit and vegetables" else s
def words(s, key):
    if key == "senior-infants/four-seasons":       # two calendars are used in Ireland: Met Éireann's and the old one (spring starts on St Brigid's Day)
        s = s.replace("In Ireland, which season is", "Met Éireann keeps the weather records. In its calendar, which season is")
        s = re.sub(r"^(Spring: March–May\. .*December–February\.)$", r"\1 (In the old Irish calendar each season starts a month earlier.)", s)
        s = re.sub(r"^(Spring: March, April, May\. .*January, February\.)$", r"For weather records, Met Éireann uses this: \1 In the old Irish calendar, spring starts on St Brigid’s Day (1 February), summer on 1 May, autumn on 1 August and winter on 1 November. Your school may teach either one.", s)
    if "ortugal" in s or "ombined" in s or "tier" in s or "New Killarney" in s or "Dublin" in s or "Cork" in s or "c" in s:
        for a, b in R: s = s.replace(a, b)
        for a, b in RX: s = re.sub(a, b, s)
    s = PYR(s)
    for a, b in ONE.get(key, []):
        if b == "wood mouse": s = s.replace("chipmunks", "wood mice")
        s = re.sub(r"(?<![\w])%s" % re.escape(a), b, s); s = re.sub(r"(?<![\w])%s" % re.escape(a.capitalize()), b.capitalize(), s)
    return s
def walk(o, key, k=None):
    if isinstance(o, dict) and "how many servings of vegetables, salad and fruit" in PYR(str(o.get("q", ""))) and "about a third" in o.get("c", []):
        o = dict(o, c=[{"about a third": "5 to 7", "about a tenth": "1", "all of it": "20 or more", "almost none": "none, if we drink milk"}[x] for x in o["c"]])
    if isinstance(o, str): return o if k in ("slug", "standard_url", "updated", "pdf_url", "country", "grade", "subject", "more", "seo_title") else words(o, key)
    if isinstance(o, list): return [walk(x, key) for x in o]
    if isinstance(o, dict): return {a: walk(b, key, a) for a, b in o.items()}
    return o
def standard(d, i):
    g = d["grade"]; t = d["short_title"]
    if g in STAGE:
        n = STAGE[g]; c = PU[g].split()[i]; a, b = P["%d%s" % (n, c)]
        return a, "Primary STEM Education Specification · Stage %d · %s" % (n, a), "%s. %s (in our own words; Science, Technology and Engineering Education Specification for Primary and Special Schools, NCCA 2025, Stage %d, %s)." % (t, b, n, a), U[0]
    if g in JU:
        L = JU[g].split()[i].split("+"); a = JN[re.sub(r"\d", "", L[0])]
        return a, "Junior Cycle Science · " + ", ".join("%s %s" % (JN[re.sub(r"\d", "", x)], re.sub(r"\D", "", x)) for x in L), "%s. Students should be able to %s (in our own words; Junior Cycle Science specification, NCCA, learning outcome%s %s)." % (t, "; ".join(J[x] for x in L), "s" if len(L) > 1 else "", ", ".join("%s %s" % (JN[re.sub(r"\d", "", x)], re.sub(r"\D", "", x)) for x in L)), U[1]
    a, b, c = S[g][i].split("|")
    return a, "Leaving Certificate %s · %s" % (a, b), "%s: %s (in our own words; Leaving Certificate %s specification, NCCA, for 5th Year from September 2025, %s)." % (t, c, a, b), U[2] % a.lower()
if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob(ROOT + "/content/ie/*/")):
        if os.path.basename(f[:-1]) not in ("science", "english", "computing"): continue
        for gd in sorted(glob.glob(f + "*/")):
            ps = [(json.loads(open(p, encoding="utf-8").read()), p) for p in glob.glob(gd + "*.json")]; ps.sort(key=lambda x: x[0]["sort"])
            for i, (d, p) in enumerate(ps):
                raw = open(p, encoding="utf-8").read(); key = d["grade"] + "/" + d["slug"]; e = walk(d, key)
                if isinstance(d.get("more"), str):
                    m = json.loads(gzip.decompress(base64.b64decode(d["more"]))); w = walk(m, key)
                    if w != m: e["more"] = base64.b64encode(gzip.compress(json.dumps(w, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), 9, mtime=0)).decode()
                if d["subject"] == "science":
                    e["domain"], e["standard_code"], e["standard_text"], e["standard_url"] = standard(e, i)
                if e != d:
                    n += 1
                    if "--dry" not in sys.argv: open(p, "w", encoding="utf-8").write(json.dumps(e, ensure_ascii=False, indent=1 if "\n " in raw[:200] else None) + ("\n" if raw.endswith("\n") else ""))
    print(n, "units changed")
