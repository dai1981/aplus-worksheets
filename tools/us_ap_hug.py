# -*- coding: utf-8 -*-
"""Makers for AP Human Geography (us_ap.py): terms from us_ap_hug_data and data questions
(map scale, densities, demographic rates, pyramids, rank-size, von Thünen, Weber, sectors and development)."""
from us_ap_own import item
import us_ap_psych as P
import us_ap_hug_data as D

CO = ["Country A", "Country B", "Country C", "Country D"]
PLACES = ["Arvenia", "Belmora", "Calandra", "Doravia", "Esterland", "Fernhold", "Galvania", "Halvoria", "Istrella", "Jarovia", "Kelmont", "Lorvane"]


def c(n):
    return "{:,}".format(n)


def nq(R, ans, wrong, e, q, unit=""):
    w = []
    for x in wrong:
        if x != ans and x not in w and (not isinstance(x, (int, float)) or x > 0):
            w.append(x)
    if len(w) < 3:
        return None
    f = (lambda v: c(v) + unit) if isinstance(ans, int) else (lambda v: ("%g" % v) + unit)
    return item(q, f(ans), [f(x) for x in w[:3]], e)


def scale(R, lv):
    k = R.randrange(3)
    s = R.choice([10000, 20000, 24000, 25000, 50000, 100000, 250000, 500000])
    cm = R.choice([2, 3, 4, 5, 6, 8, 12])
    place = R.choice(PLACES)
    if k == 0:
        km = cm * s / 100000
        return nq(R, km, [cm * s / 1000, cm * s / 10000, km * 10, km / 10, cm * s / 1000000],
                  "%d cm × %s = %s cm = %g km." % (cm, c(s), c(cm * s), km),
                  "On a map of %s with a scale of 1:%s, two towns are %d cm apart. How far apart are they on the ground?" % (place, c(s), cm), " km")
    if k == 1:
        a, b = R.sample([10000, 25000, 50000, 100000, 250000, 1000000], 2)
        big = min(a, b)
        return item("Which map of %s shows a smaller area in greater detail?" % place, "the 1:%s map (a larger scale)" % c(big),
                    ["the 1:%s map (a larger scale)" % c(max(a, b)), "the 1:%s map (a smaller scale)" % c(big), "Both show the same amount of detail"],
                    "A larger scale has a smaller denominator, such as 1:%s, so it shows a smaller area in more detail." % c(big))
    km = cm * s / 100000
    return nq(R, cm, [cm * 10, cm / 10 if cm % 10 == 0 else cm + 2, cm * 2, cm + 1],
              "%g km = %s cm; %s ÷ %s = %d cm." % (km, c(int(km * 100000)), c(int(km * 100000)), c(s), cm),
              "On a 1:%s map of %s, how many centimeters represent %g km on the ground?" % (c(s), place, km), " cm")


def density(R, lv):
    pop = R.randrange(4, 160) * 1000000
    area = R.randrange(20, 600) * 1000
    arable = area * R.choice([5, 8, 10, 12, 20, 25, 40]) // 100
    farmers = pop * R.choice([5, 10, 20, 30, 40, 60]) // 100
    place = R.choice(PLACES)
    data = "%s has %s people, %s km² of land, %s km² of arable land and %s farmers. " % (place, c(pop), c(area), c(arable), c(farmers))
    ar, ph, ag = round(pop / area), round(pop / arable), round(farmers / arable)
    k = R.randrange(4)
    if k == 0:
        return nq(R, ar, [ph, ag, round(farmers / area), round(area / pop * 1000)], "Arithmetic density = people ÷ total land = %s ÷ %s ≈ %s per km²." % (c(pop), c(area), c(ar)),
                  data + "What is its arithmetic density?", " per km²")
    if k == 1:
        return nq(R, ph, [ar, ag, round(farmers / area)], "Physiological density = people ÷ arable land = %s ÷ %s ≈ %s per km²." % (c(pop), c(arable), c(ph)),
                  data + "What is its physiological density?", " per km²")
    if k == 2:
        return nq(R, ag, [ar, ph, round(farmers / area)], "Agricultural density = farmers ÷ arable land = %s ÷ %s ≈ %s per km²." % (c(farmers), c(arable), c(ag)),
                  data + "What is its agricultural density?", " per km²")
    return item(data + "Which measure best shows the pressure of population on food-producing land?", "physiological density",
                ["arithmetic density", "agricultural density", "the dependency ratio"],
                "Physiological density compares all people with the land that can grow food.")


def rates(R, lv):
    place = R.choice(PLACES)
    cbr = R.randint(8, 45)
    cdr = R.randint(5, min(cbr, 18))
    k = R.randrange(4)
    rni = (cbr - cdr) / 10
    if k == 0:
        return nq(R, rni, [cbr - cdr, (cbr + cdr) / 10, rni * 10 if rni * 10 != cbr - cdr else rni + 1, cbr / 10],
                  "RNI = (CBR − CDR) ÷ 10 = (%d − %d) ÷ 10 = %g%%." % (cbr, cdr, rni),
                  "%s has a crude birth rate of %d and a crude death rate of %d per 1,000. What is its rate of natural increase?" % (place, cbr, cdr), "%")
    if k == 1:
        r = R.choice([0.5, 0.7, 1, 1.4, 2, 2.5, 3.5])
        dt = round(70 / r)
        return nq(R, dt, [round(r * 70), round(100 / r), round(35 / r), round(dt * 1.5)], "Doubling time ≈ 70 ÷ growth rate = 70 ÷ %g ≈ %d years." % (r, dt),
                  "The population of %s grows %g%% a year. About how many years will it take to double?" % (place, r), " years")
    if k == 2:
        pop = R.randrange(4, 400) * 50000
        births = pop * cbr // 1000
        return nq(R, cbr, [round(births / pop * 100), cbr * 10, round(cbr / 2), cbr + 7],
                  "CBR = births ÷ population × 1,000 = %s ÷ %s × 1,000 ≈ %d." % (c(births), c(pop), cbr),
                  "%s has %s people and recorded %s births last year. What is its crude birth rate?" % (place, c(pop), c(births)), " per 1,000")
    stage = 2 if cbr >= 30 and cdr <= 12 else (1 if cbr >= 35 and cdr >= 16 else (4 if cbr <= 12 else 3))
    names = {1: "Stage 1 (high birth and death rates)", 2: "Stage 2 (high birth rate, falling death rate)", 3: "Stage 3 (falling birth rate, low death rate)",
             4: "Stage 4 (low birth and death rates)"}
    if stage == 1:
        return None
    return item("%s has a crude birth rate of %d and a crude death rate of %d per 1,000. In which stage of the demographic transition is it most likely?" % (place, cbr, cdr),
                names[stage], [names[s] for s in (1, 2, 3, 4) if s != stage], "Birth rate %d and death rate %d fit %s." % (cbr, cdr, names[stage]))


def dependency(R, lv):
    place = R.choice(PLACES)
    young = R.randint(12, 45)
    old = R.randint(3, 28)
    work = 100 - young - old
    if work < 40:
        return None
    d = round((young + old) / work * 100)
    tbl = "<table class='sn-table'><tr><th>Age group in %s</th><th>%% of population</th></tr><tr><td>0–14</td><td>%d</td></tr><tr><td>15–64</td><td>%d</td></tr><tr><td>65 and over</td><td>%d</td></tr></table>" % (place, young, work, old)
    k = R.randrange(2)
    if k == 0:
        return nq(R, d, [round(young / work * 100), round(old / work * 100), young + old, round(work / (young + old) * 100)],
                  "Dependency ratio = (0–14 + 65+) ÷ 15–64 × 100 = (%d + %d) ÷ %d × 100 ≈ %d." % (young, old, work, d),
                  "What is the dependency ratio of %s?" % place + tbl)
    if young >= 30 and old <= 10:
        ans = "Building schools and creating jobs for a young population"
    elif old >= 18 and young <= 20:
        ans = "Paying for pensions and health care for an aging population"
    else:
        return None
    w = [x for x in ["Building schools and creating jobs for a young population", "Paying for pensions and health care for an aging population",
                     "Housing a large number of new immigrants", "Replacing farmers who move to cities"] if x != ans]
    return item("Which challenge is %s most likely to face, based on the table?" % place + tbl, ans, w,
                "%d%% of the population is under 15 and %d%% is 65 or older." % (young, old))


def ranksize(R, lv):
    big = R.choice([2400000, 3600000, 4800000, 6000000, 7200000, 8400000, 9600000, 12000000])
    n = R.choice([2, 3, 4, 5, 6, 8])
    ans = big // n
    place = R.choice(PLACES)
    return nq(R, ans, [big // (n + 1), big // (n - 1) if n > 2 else big, big - big // n, big * n],
              "Under the rank-size rule, the city ranked %d has 1/%d of the largest city’s population: %s ÷ %d = %s." % (n, n, c(big), n, c(ans)),
              "The largest city in %s has %s people. Under the rank-size rule, about how many people live in the city ranked %d?" % (place, c(big), n), " people")


def vonthunen(R, lv):
    rows = [("dairy and market gardening", 1, "perishable goods must reach the market quickly"),
            ("forest for firewood and lumber", 2, "wood is heavy and costly to transport"),
            ("grains and field crops", 3, "grains keep well and are cheaper to transport"),
            ("ranching and livestock grazing", 4, "animals can walk to market and need lots of land")]
    p, ring, why = R.choice(rows)
    k = R.randrange(2)
    if k == 0:
        return item("In the von Thünen model, which land use lies in ring %d from the central market?" % ring, p, [r[0] for r in rows if r[0] != p],
                    "Ring %d is %s, because %s." % (ring, p, why))
    others = [r[2] for r in rows if r[2] != why]
    return item("In the von Thünen model, why is %s found in ring %d?" % (p, ring), "Because " + why, ["Because " + o for o in others],
                "Land use depends on transportation cost and land rent: %s." % why)


def weber(R, lv):
    rows = [("copper smelting", "bulk-reducing", "near the source of raw materials"), ("steel production", "bulk-reducing", "near the source of raw materials"),
            ("lumber milling", "bulk-reducing", "near the source of raw materials"), ("paper making", "bulk-reducing", "near the source of raw materials"),
            ("soft-drink bottling", "bulk-gaining", "near the market"), ("beer brewing", "bulk-gaining", "near the market"),
            ("car assembly", "bulk-gaining", "near the market"), ("furniture assembly", "bulk-gaining", "near the market"),
            ("fresh bread baking", "perishable", "near the market"), ("newspaper printing", "perishable", "near the market")]
    ind, kind, loc = R.choice(rows)
    k = R.randrange(2)
    if k == 0:
        return item("According to Weber’s least cost theory, where would %s most likely locate?" % ind, loc[0].upper() + loc[1:],
                    ["Near the source of raw materials" if loc != "near the source of raw materials" else "Near the market", "Wherever land is cheapest",
                     "At a point far from both materials and markets"],
                    "%s is a %s industry, so it locates %s." % (ind[0].upper() + ind[1:], kind, loc))
    return item("Which type of industry is %s, in Weber’s model?" % ind, kind, [x for x in ["bulk-reducing", "bulk-gaining", "perishable", "footloose"] if x != kind],
                "%s locates %s because it is %s." % (ind[0].upper() + ind[1:], loc, kind))


def sectors(R, lv):
    sets = []
    for _ in range(4):
        p = R.randint(2, 70)
        s = R.randint(10, 35)
        t = 100 - p - s
        if t < 10:
            return None
        sets.append((p, s, t))
    if len({x[0] for x in sets}) < 4:
        return None
    rows = "".join("<tr><td>%s</td><td>%d</td><td>%d</td><td>%d</td></tr>" % (CO[i], a, b, d) for i, (a, b, d) in enumerate(sets))
    tbl = "<table class='sn-table'><tr><th></th><th>Primary %</th><th>Secondary %</th><th>Tertiary %</th></tr>" + rows + "</table>"
    k = R.randrange(2)
    if k == 0:
        i = min(range(4), key=lambda j: sets[j][0])
        return item("Which country is most likely the most economically developed?" + tbl, CO[i], [CO[j] for j in range(4) if j != i],
                    "%s has the smallest share of primary jobs (%d%%) and a large service sector." % (CO[i], sets[i][0]))
    i = max(range(4), key=lambda j: sets[j][0])
    return item("Which country most likely relies most on subsistence farming?" + tbl, CO[i], [CO[j] for j in range(4) if j != i],
                "%s has the largest share of primary jobs (%d%%)." % (CO[i], sets[i][0]))


def hdi(R, lv):
    vals = []
    for i in range(4):
        vals.append((CO[i], R.randint(48, 84), R.randint(3, 15), R.choice([1500, 4200, 9800, 18500, 31000, 46000, 62000])))
    k = 0
    rows = "".join("<tr><td>%s</td><td>%d</td><td>%d</td><td>$%s</td></tr>" % (a, b, d, c(e)) for a, b, d, e in vals)
    tbl = "<table class='sn-table'><tr><th></th><th>Life expectancy</th><th>Mean years of school</th><th>GNI per capita</th></tr>" + rows + "</table>"
    score = [(v[1] - 20) / 65 + v[2] / 15 + v[3] / 75000 for v in vals]
    if k == 0:
        i = max(range(4), key=lambda j: score[j])
        if sorted(score)[-1] - sorted(score)[-2] < 0.25:
            return None
        return item("Which country most likely has the highest Human Development Index?" + tbl, CO[i], [CO[j] for j in range(4) if j != i],
                    "The HDI combines life expectancy, schooling and income; %s is strongest overall." % CO[i])
    return item("Which measure in the table is NOT one of the three parts of the Human Development Index?" + tbl.replace("<th>GNI per capita</th>", "<th>GNI per capita</th>"),
                "the share of women in parliament", ["life expectancy", "mean years of school", "GNI per capita"],
                "The HDI uses health, education and income; women in parliament is part of the Gender Inequality Index.")


MAKERS = {"hug_scale": scale, "hug_density": density, "hug_rates": rates, "hug_dependency": dependency, "hug_ranksize": ranksize,
          "hug_vonthunen": vonthunen, "hug_weber": weber, "hug_sectors": sectors, "hug_hdi": hdi}
for _u in range(1, 8):
    MAKERS["hug_terms%d" % _u] = P.term_maker(_u, D.ROWS[_u], (lambda g: D.GN[g]), D.REL)


from us_ap_econ import _body, _f


def _t(think, ex, mist, faq):
    return (_body(think, ex, mist), _f(*faq))


TEXT = {
    "h1": _t(["Geographers ask <b>where</b> things are and <b>why there</b>. Maps, GIS, GPS and remote sensing turn data into spatial patterns.",
              "Every map projection distorts something, and the <b>scale of analysis</b> (local, national, global) can change what a pattern seems to show.",
              "Key ideas include location, place, region, distance decay, time-space compression and the human–environment relationship."],
             [("A map’s scale is 1:50,000. Two towns are 4 cm apart. How far apart are they?", ["4 × 50,000 = 200,000 cm", "200,000 cm = 2 km"], "2 km")],
             ["Calling a 1:1,000,000 map large scale; a small denominator means a large scale.", "Mixing up site (physical setting) and situation (connections to other places).",
              "Treating environmental determinism as accepted; geographers today favor possibilism."],
             [("What topics are in Thinking Geographically?", "Maps, geographic data, spatial concepts, the human–environment relationship, scales of analysis and regions."),
              ("What is the difference between a formal and a functional region?", "A formal region shares a trait, such as a language; a functional region is organized around a central node, such as a city’s commuting area.")]),
    "h2": _t(["Population is spread unevenly. Arithmetic, <b>physiological</b> and agricultural density each measure crowding differently.",
              "The <b>demographic transition model</b> links falling death and birth rates to development; population pyramids show the result.",
              "Migration is driven by push and pull factors, limited by intervening obstacles, and can be voluntary or forced."],
             [("A country has a CBR of 30 and a CDR of 10. What is its rate of natural increase?", ["(30 − 10) ÷ 10", "per 1,000 becomes percent"], "2%")],
             ["Confusing physiological density (people per arable land) with agricultural density (farmers per arable land).",
              "Forgetting to divide by 10 when turning births and deaths per 1,000 into a percentage.", "Calling every displaced person a refugee; refugees have crossed a border."],
             [("What topics are in Population and Migration Patterns and Processes?", "Population distribution and density, composition, growth and decline, the demographic and epidemiological transitions, population policies, and causes, types and effects of migration."),
              ("How do I estimate doubling time?", "Divide 70 by the growth rate in percent. A population growing 2% a year doubles in about 35 years.")]),
    "h3": _t(["Culture spreads by <b>relocation</b> (people move) and <b>expansion</b> diffusion (contagious, hierarchical, stimulus).",
              "Language families and universalizing or ethnic religions have distinct hearths and patterns of spread.",
              "Globalization spreads popular culture, while some groups resist and keep folk traditions; acculturation, assimilation and syncretism describe the results."],
             [("A burger chain sells vegetarian burgers in India. Which type of diffusion is this?", ["The idea spreads", "It changes to fit local culture"], "Stimulus diffusion")],
             ["Mixing up hierarchical diffusion (from powerful places) and contagious diffusion (person to person).",
              "Calling Hinduism universalizing; it is an ethnic religion.", "Confusing acculturation (keeping your culture) with assimilation (losing it)."],
             [("What topics are in Cultural Patterns and Processes?", "Culture, cultural landscapes, diffusion, language and religion, and the effects of globalization on culture."),
              ("What is the difference between a universalizing and an ethnic religion?", "A universalizing religion such as Christianity, Islam or Buddhism seeks converts worldwide; an ethnic religion such as Hinduism or Judaism is tied to one group or place.")]),
    "h4": _t(["A <b>state</b> is a sovereign political unit; a <b>nation</b> is a people with a shared identity. They do not always match.",
              "Boundaries can be antecedent, subsequent, superimposed, consequent, geometric or relic, and they lead to disputes over definition, location, operation and resources.",
              "Devolution and supranationalism challenge state sovereignty from below and above."],
             [("Europeans drew straight borders across Africa in 1884. What kind of boundaries are they?", ["Drawn by outside powers", "Ignoring local cultures"], "Superimposed boundaries")],
             ["Calling Kurds a nation-state; they are a stateless nation.", "Confusing federal states (shared power) with unitary states (central power).",
              "Treating the exclusive economic zone (200 nautical miles) as full territorial control (12 nautical miles)."],
             [("What topics are in Political Patterns and Processes?", "States, nations, sovereignty, colonialism, boundaries, forms of government, devolution and supranationalism."),
              ("What is the difference between an enclave and an exclave?", "An enclave is surrounded by another state; an exclave is a piece of a state cut off from the main territory.")]),
    "h5": _t(["Agriculture began in several <b>hearths</b> and changed through three agricultural revolutions and the Columbian Exchange.",
              "Intensive farming uses much labor or capital on little land; extensive farming uses little on much land. The <b>von Thünen model</b> explains land use by distance to market.",
              "Modern agribusiness, the Green Revolution and GMOs raise output but bring environmental and social challenges."],
             [("In the von Thünen model, why is dairy farming closest to the market?", ["Milk spoils quickly", "Transport costs rise with distance"], "It is perishable")],
             ["Confusing intensive (high input per area) with extensive (low input per area) farming.", "Placing ranching near the market in the von Thünen model.",
              "Thinking the Green Revolution helped every region equally; it helped Asia and Latin America more than sub-Saharan Africa."],
             [("What topics are in Agriculture and Rural Land-Use?", "Agricultural origins, revolutions, farming types, rural settlement and survey patterns, the von Thünen model, agribusiness and sustainability."),
              ("What are the three agricultural revolutions?", "The Neolithic (first farming), the Second (improvements with the Industrial Revolution) and the Third (mechanization, chemicals and the Green Revolution).")]),
    "h6": _t(["Cities grow from site and situation. <b>Central place theory</b>, the rank-size rule and primate cities describe urban systems.",
              "Urban models (concentric zone, sector, multiple nuclei, galactic, and Latin American, African and Southeast Asian models) explain land use inside cities.",
              "Suburbanization, gentrification, redlining and zoning shape who lives where; smart growth and new urbanism try to make cities more sustainable."],
             [("The largest city has 6 million people. How large is the 3rd largest under the rank-size rule?", ["Rank 3 is 1/3 of the largest", "6,000,000 ÷ 3"], "2,000,000 people")],
             ["Confusing threshold (minimum customers) with range (distance people will travel).", "Mixing up the sector model (wedges) and the concentric zone model (rings).",
              "Calling every city in a poor country a primate city."],
             [("What topics are in Cities and Urban Land-Use?", "Origins and growth of cities, urban systems, urban models, housing and infrastructure, urban change and sustainability."),
              ("What is a primate city?", "The largest city in a country, much bigger than the second-largest, such as Bangkok or Paris.")]),
    "h7": _t(["The Industrial Revolution spread from Britain. Economic activity divides into primary, secondary, tertiary, quaternary and quinary sectors.",
              "<b>Weber’s least cost theory</b> explains factory location; globalization moves production to places with low labor costs.",
              "Development is measured by GNI per capita, the HDI and the GII and explained by Rostow’s stages and Wallerstein’s world-systems theory."],
             [("A soft-drink company bottles drinks near its customers. Why?", ["Adding water makes the product heavier", "Heavier goods cost more to ship"], "It is bulk-gaining")],
             ["Confusing bulk-reducing (locate near materials) with bulk-gaining (locate near markets).", "Treating GDP and GNI as the same; GNI includes income earned abroad.",
              "Thinking a semi-periphery country is the poorest; it is between the core and the periphery."],
             [("What topics are in Industrial and Economic Development?", "Industrialization, economic sectors, measures of development, women and development, theories of development, trade, the changing global economy and sustainable development."),
              ("What are the three parts of the Human Development Index?", "Life expectancy, education (years of schooling) and income (GNI per capita).")]),
}


FARM = [
    ("shifting cultivation", ["Farmers in a tropical rain forest clear a small plot, farm it for three years and then let the forest grow back.",
                              "A village moves its fields every few years after the thin rain-forest soil loses its nutrients.",
                              "Farmers in the Amazon burn a patch of forest, plant cassava and move on when yields fall."]),
    ("pastoral nomadism", ["Herders in a dry grassland move camels and goats from one water source to another.",
                           "Families in Mongolia live in portable tents and follow their herds to fresh pasture.",
                           "Herders in the Sahel move cattle north in the wet season and south in the dry season."]),
    ("intensive subsistence (wet rice)", ["Families in a crowded river delta plant rice by hand in small flooded fields.",
                                          "Farmers in southern China grow two rice crops a year on tiny, carefully irrigated plots.",
                                          "Villagers in Vietnam transplant rice seedlings into flooded paddies."]),
    ("plantation agriculture", ["A foreign company grows sugarcane on a huge estate in a tropical country for export.",
                                "Hired workers harvest tea on a large estate in Sri Lanka for sale abroad.",
                                "A large estate in Central America grows only bananas for shipment to North America."]),
    ("Mediterranean agriculture", ["Farmers in a region with hot, dry summers and mild, wet winters grow grapes and olives.",
                                   "Growers in coastal California and southern Spain produce citrus, grapes and olives.",
                                   "Farms around the Mediterranean Sea produce wine and olive oil for sale."]),
    ("market gardening (truck farming)", ["Farms near a large city grow lettuce, tomatoes and strawberries for nearby stores.",
                                          "Growers on the outskirts of a city sell fresh vegetables at its markets every morning.",
                                          "Farms along the U.S. East Coast truck fresh produce to big cities overnight."]),
    ("commercial grain farming", ["Huge mechanized farms on the Great Plains grow wheat for sale around the world.",
                                  "A few workers with combines harvest thousands of acres of wheat in Kansas.",
                                  "Farms on the Canadian prairies grow spring wheat for export."]),
    ("livestock ranching", ["Cattle graze over thousands of acres of dry land in the American West.",
                            "Large estates in the Argentine Pampas raise beef cattle for export.",
                            "Sheep graze on huge stations in the dry interior of Australia."]),
    ("mixed crop and livestock farming", ["A farm in Iowa grows corn and soybeans and feeds most of the corn to its own hogs.",
                                          "Farms in the U.S. Corn Belt grow feed crops and raise cattle on the same land.",
                                          "A European farm rotates crops and uses them to feed its dairy herd."]),
    ("dairy farming", ["Farms close to a large city raise cows for fresh milk sold daily.",
                       "Farms in Wisconsin produce milk and cheese for regional markets.",
                       "Farms in New Zealand raise cows on pasture for milk powder exports."]),
    ("aquaculture", ["A coastal company raises shrimp in ponds for export.",
                     "Fish are raised in netted pens in a Norwegian fjord.",
                     "Farmers in Bangladesh raise fish in flooded rice fields."]),
]
HEARTH = [("wheat", "the Fertile Crescent"), ("barley", "the Fertile Crescent"), ("corn (maize)", "Mesoamerica"), ("beans and squash", "Mesoamerica"),
          ("potatoes", "the Andes of South America"), ("rice", "East and Southeast Asia"), ("millet", "the Yellow River valley of China"),
          ("sorghum", "West and East Africa"), ("yams", "West Africa"), ("taro", "Southeast Asia"), ("coffee", "Ethiopia")]
HEARTHS = sorted({h for _, h in HEARTH})
CROPS = [("wheat", 3, 9), ("corn", 5, 12), ("rice", 3, 8), ("soybeans", 2, 4), ("potatoes", 20, 45), ("barley", 2, 7), ("cotton", 1, 3)]


def farmtype(R, lv):
    t, sc = R.choice(FARM)
    s = R.choice(sc)
    w = [x for x, _ in FARM if x != t]
    R.shuffle(w)
    return item(s + " Which type of agriculture is this?", t, w, "This describes %s." % t)


def hearth(R, lv):
    c, h = R.choice(HEARTH)
    if R.random() < .5:
        return item("Where was %s first domesticated?" % c, h, [x for x in HEARTHS if x != h], "%s was first domesticated in %s." % (c[0].upper() + c[1:], h))
    w = [x for x, y in HEARTH if y != h]
    R.shuffle(w)
    return item("Which crop was first domesticated in %s?" % h, c, w, "%s was first domesticated in %s." % (c[0].upper() + c[1:], h))


def yieldq(R, lv):
    crop, lo, hi = R.choice(CROPS)
    y = float(R.randint(lo, hi) + R.choice([0, 0.5]))
    ha = R.choice([40, 80, 120, 150, 200, 250, 400, 600, 1200])
    t = int(y * ha) if (y * ha) == int(y * ha) else None
    if t is None:
        return None
    place = R.choice(PLACES)
    k = R.randrange(2)
    if k == 0:
        return nq(R, y, [ha / t if t else 1, round(t / ha * 10, 1), y * 2, round(y / 2, 1)],
                  "Yield = harvest ÷ area = %s ÷ %s = %g metric tons per hectare." % (c(t), c(ha), y),
                  "A %s farm in %s harvests %s metric tons from %s hectares. What is the yield?" % (crop, place, c(t), c(ha)), " metric tons per hectare")
    return nq(R, t, [int(y * ha * 2), int(y + ha), int(ha / y) if y else 1, int(y * ha / 10)],
              "Harvest = yield × area = %g × %s = %s metric tons." % (y, c(ha), c(t)),
              "A %s farm in %s averages %g metric tons per hectare on %s hectares. How many metric tons does it harvest?" % (crop, place, y, c(ha)), " metric tons")


MAKERS.update({"hug_farmtype": farmtype, "hug_hearth": hearth, "hug_yield": yieldq})


JOBS = [("a coal miner", "primary"), ("a fisher", "primary"), ("a wheat farmer", "primary"), ("a logger", "primary"), ("an oil driller", "primary"),
        ("a copper miner", "primary"), ("a rancher", "primary"), ("a shrimp farmer", "primary"),
        ("a steelworker", "secondary"), ("an auto assembly worker", "secondary"), ("a textile mill worker", "secondary"), ("a cement plant worker", "secondary"),
        ("a construction worker building houses", "secondary"), ("a worker in a food-processing plant", "secondary"), ("a shipbuilder", "secondary"),
        ("a furniture maker in a factory", "secondary"),
        ("a grocery store cashier", "tertiary"), ("a truck driver", "tertiary"), ("a nurse", "tertiary"), ("a hotel clerk", "tertiary"),
        ("a restaurant server", "tertiary"), ("a hairdresser", "tertiary"), ("a bus driver", "tertiary"), ("a retail salesperson", "tertiary"),
        ("a software developer", "quaternary"), ("a university researcher", "quaternary"), ("a financial analyst", "quaternary"), ("a data scientist", "quaternary"),
        ("an engineer designing new products", "quaternary"), ("a consultant who studies markets", "quaternary"),
        ("the chief executive of a global company", "quinary"), ("a top government official setting national policy", "quinary"),
        ("the president of a large university", "quinary"), ("a central bank governor", "quinary")]
SECT = ["primary", "secondary", "tertiary", "quaternary", "quinary"]


def jobs(R, lv):
    j, s = R.choice(JOBS)
    if R.random() < .6:
        return item("In which economic sector does %s work?" % j, s, [x for x in SECT if x != s], "%s works in the %s sector." % (j[0].upper() + j[1:], s))
    w = [x for x, y in JOBS if y != s]
    R.shuffle(w)
    return item("Which of these people works in the %s sector?" % s, j[0].upper() + j[1:], [x[0].upper() + x[1:] for x in w],
                "%s works in the %s sector." % (j[0].upper() + j[1:], s))


MAKERS["hug_jobs"] = jobs
