# -*- coding: utf-8 -*-
"""World Geography (high school course), 10 units."""
from us_ss_common import TERM, PLACE
from tx_own import nq, it


def G(code, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, calc=None):
    from us_ss import H
    return H("G", code, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, "geography", calc=calc)


def CAP(name, rows):
    return (name, rows, "What is the capital of {k}?", "{v} is the capital of which country?")


def WHERE(name, rows):
    return (name, rows, "Where is {k}?", "Which of these is {v}?")


def UNITS():
    return [u() for u in (maps, physical, climate, population, culture, resources, americas, europe, africa_swa, asia)]


def maps():
    def calc(R):
        k = R.choice(["scale", "tz", "hemi", "deg"])
        if k == "scale":
            cm, s = R.choice([2, 3, 4, 5, 6, 7, 8]), R.choice([10, 25, 50, 100])
            return nq("On a map, 1 cm stands for %d km. Two cities are %d cm apart on the map. How far apart are they?" % (s, cm), cm * s,
                      [cm + s, s, cm * s * 10], "km", "Distance = %d cm × %d km per cm = %d km." % (cm, s, cm * s))
        if k == "tz":
            d = R.choice([2, 3, 4, 5, 6, 7, 8, 9])
            h = R.choice([8, 9, 10, 11])
            e = R.choice(["east", "west"])
            t = h + d if e == "east" else h - d
            lab = lambda x: "%d:00 %s" % ((x - 1) % 12 + 1, "a.m." if x % 24 < 12 else "p.m.")
            return it("It is %s in a city. What time is it in a city %d time zones to the %s?" % (lab(h), d, e), lab(t),
                      [lab(h - d if e == "east" else h + d), lab(h + d + 1 if e == "east" else h - d - 1), lab(h)],
                      "Each time zone is 1 hour. Going %s %s %d hours, so it is %s" % (e, "adds" if e == "east" else "subtracts", d, lab(t)))
        if k == "hemi":
            la, lo = R.choice([10, 25, 35, 40, 50, 60]), R.choice([20, 45, 75, 100, 120, 150])
            ns, ew = R.choice(["N", "S"]), R.choice(["E", "W"])
            ans = "the %s and %s hemispheres" % ({"N": "Northern", "S": "Southern"}[ns], {"E": "Eastern", "W": "Western"}[ew])
            o = [("Northern", "Eastern"), ("Northern", "Western"), ("Southern", "Eastern"), ("Southern", "Western")]
            w = ["the %s and %s hemispheres" % x for x in o if "the %s and %s hemispheres" % x != ans]
            return it("A place is at %d°%s, %d°%s. Which hemispheres is it in?" % (la, ns, lo, ew), ans, w,
                      "%s latitude is %s of the equator; %s longitude is %s of the prime meridian." % (ns, "north" if ns == "N" else "south", ew, "east" if ew == "E" else "west"))
        a = R.choice([15, 30, 45, 60, 75, 90, 105, 120])
        return nq("Earth turns 15 degrees of longitude each hour. How many hours ahead is a place %d degrees east of you?" % a, a // 15,
                  [a // 15 + 1, a // 10, 24 - a // 15], "hours", "%d ÷ 15 = %d hours." % (a, a // 15))
    return G("D2.Geo.1.9-12", "maps-and-geographic-tools", "Maps, Globes and Geographic Tools", "Maps and Tools",
             "Latitude and longitude, hemispheres, map projections, scale, time zones, kinds of maps and modern tools such as GIS and GPS.",
             "latitude and longitude, hemispheres, map projections, scale, time zones, types of maps, GIS and GPS",
             "Finding places with a grid", "Lines of latitude and longitude form a grid that gives every place an exact location. Every flat map distorts Earth in some way.",
             "<p>Latitude lines run east-west and measure distance north or south of the equator (0° to 90°). Longitude lines run north-south and measure distance east or west of the prime meridian (0° to 180°). The equator divides Earth into Northern and Southern hemispheres; the prime meridian and the 180° line divide it into Eastern and Western hemispheres.</p>"
             "<p>Because Earth is round, every flat map distorts shape, area, distance or direction. The Mercator projection keeps shapes and directions but enlarges areas near the poles. A map's scale relates map distance to real distance. Earth turns 15° an hour, so there are 24 time zones. GPS uses satellites to find locations, and GIS layers data on digital maps.</p>",
             [("Is 35°S, 150°E north or south of the equator?", ["S means south of the equator.", "E means east of the prime meridian."], "South of the equator, in the Eastern Hemisphere"),
              ("Why does Greenland look as big as Africa on a Mercator map?", ["The Mercator projection stretches areas far from the equator.", "Africa is actually about 14 times larger than Greenland."], "The projection enlarges areas near the poles")],
             ["Mixing up latitude (north-south position) with longitude (east-west position).",
              "Writing longitude first. Coordinates give latitude first, then longitude.",
              "Trusting sizes on a Mercator map. Areas near the poles look far too large."],
             [("What is the difference between absolute and relative location?", "Absolute location is an exact position, such as coordinates; relative location describes a place by what is near it."),
              ("Why are there 24 time zones?", "Earth turns 360 degrees in 24 hours, or 15 degrees each hour, so each 15-degree band is about one hour apart."),
              ("What is GIS?", "A geographic information system stores and displays layers of data, such as roads, population and land use, on digital maps.")],
             [TERM("Map and globe terms", [
                 ("latitude", "distance north or south of the equator"), ("longitude", "distance east or west of the prime meridian"),
                 ("equator", "the 0° line of latitude"), ("prime meridian", "the 0° line of longitude"),
                 ("hemisphere", "half of Earth"), ("absolute location", "an exact position on Earth"),
                 ("relative location", "a position described by nearby places"), ("map projection", "a way to show the round Earth on a flat map"),
                 ("scale", "how map distance compares with real distance"), ("compass rose", "a symbol that shows directions"),
                 ("legend", "a key that explains map symbols"), ("International Date Line", "where the calendar date changes"),
                 ("Tropic of Cancer", "the line of latitude at about 23.5° north")]),
              ("Kinds of maps and tools", [
                  ("physical map", "shows landforms and bodies of water"), ("political map", "shows countries, borders and capitals"),
                  ("thematic map", "shows one topic, such as rainfall"), ("topographic map", "shows elevation with contour lines"),
                  ("choropleth map", "uses shading to show data by area"), ("dot density map", "uses dots to show how things are spread"),
                  ("Mercator projection", "keeps shapes but enlarges areas near the poles"), ("Robinson projection", "balances distortions for a world map"),
                  ("GPS", "uses satellites to find an exact location"), ("GIS", "layers data on digital maps"),
                  ("remote sensing", "gathering data from satellites or aircraft"), ("globe", "a round model of Earth with little distortion")],
               "Which description fits this: {k}?", "Which map or tool matches this: {v}?"),
              PLACE("Lines and zones", [
                  ("the Arctic Circle", "the line of latitude at about 66.5° north"), ("the Antarctic Circle", "the line of latitude at about 66.5° south"),
                  ("the Tropic of Capricorn", "the line of latitude at about 23.5° south"), ("the tropics", "the zone between 23.5° north and south"),
                  ("the North Pole", "the point at 90° north"), ("the South Pole", "the point at 90° south"),
                  ("the Greenwich meridian", "the 0° longitude line through England"), ("the 180° meridian", "the line mostly followed by the Date Line"),
                  ("the low latitudes", "the warm zone near the equator"), ("the high latitudes", "the zones from the polar circles to the poles"),
                  ("the middle latitudes", "the temperate zones between tropics and polar circles")])],
             ["Latitude measures distance north or south of the equator.",
              "Longitude measures distance east or west of the prime meridian.",
              "The equator is at 0° latitude.",
              "The prime meridian passes through Greenwich, England.",
              "Every flat map distorts Earth in some way.",
              "The Mercator projection makes Greenland look too large.",
              "Earth turns about 15 degrees of longitude each hour.",
              "GPS uses signals from satellites.",
              "A map legend explains the symbols on a map."],
             [("Lines of latitude run north and south.", "Latitude lines run east-west; they measure north-south position."),
              ("The prime meridian is at 0° latitude.", "The prime meridian is 0° longitude; the equator is 0° latitude."),
              ("The Mercator projection shows areas accurately.", "It enlarges areas far from the equator."),
              ("Coordinates list longitude before latitude.", "Coordinates list latitude first."),
              ("A political map mainly shows mountains and rivers.", "A political map shows borders and capitals; a physical map shows landforms."),
              ("The Tropic of Cancer is south of the equator.", "The Tropic of Cancer is at about 23.5° north."),
              ("There are 12 standard time zones on Earth.", "There are 24 standard time zones."),
              ("Relative location gives exact coordinates.", "Absolute location gives coordinates; relative location uses nearby places.")],
             "maps and globes", calc)


def physical():
    return G("D2.Geo.4.9-12", "physical-geography-and-landforms", "Physical Geography and Landforms", "Physical Geography",
             "Earth's structure, plate tectonics, earthquakes and volcanoes, weathering and erosion, landforms, and the world's major mountains, rivers and deserts.",
             "Earth's layers, plate tectonics, earthquakes and volcanoes, erosion, landforms and the largest physical features",
             "Forces that shape the land", "Plates moving inside Earth build mountains and cause earthquakes; water, wind and ice wear the land down.",
             "<p>Earth has a crust, mantle, outer core and inner core. The crust is broken into plates that move slowly. Where plates collide, mountains such as the Himalayas form; where they pull apart, new crust forms; where they slide past each other, earthquakes strike, as on the San Andreas Fault. The Ring of Fire around the Pacific has many volcanoes and earthquakes.</p>"
             "<p>Weathering breaks rock down and erosion carries it away by water, wind and ice. Rivers build deltas, glaciers carve valleys and waves shape coasts. Major landforms include mountains, plateaus, plains, valleys, peninsulas and islands.</p>",
             [("Why are there tall mountains where India meets Asia?", ["The Indian Plate pushes into the Eurasian Plate.", "The crust crumples upward into the Himalayas."], "Two plates are colliding"),
              ("How is a river delta formed?", ["A river slows as it enters the sea.", "It drops sediment that builds up new land."], "A river deposits sediment at its mouth")],
             ["Mixing up weathering (breaking rock) with erosion (moving it away).",
              "Mixing up a peninsula (water on three sides) with an island (water on all sides).",
              "Thinking the Amazon is the longest river. The Nile is usually listed as the longest; the Amazon carries the most water."],
             [("What is plate tectonics?", "The theory that Earth's outer shell is broken into plates that move, causing earthquakes, volcanoes and mountain building."),
              ("What is the Ring of Fire?", "A horseshoe-shaped zone around the Pacific Ocean where many earthquakes and volcanoes occur at plate boundaries."),
              ("What is the difference between a plateau and a plain?", "Both are fairly flat, but a plateau is raised high above the land around it, while a plain is low.")],
             [TERM("Landforms and processes", [
                 ("plate tectonics", "the movement of plates of Earth's crust"), ("fault", "a crack where rocks move"),
                 ("weathering", "breaking down rock into smaller pieces"), ("erosion", "moving soil and rock by water, wind or ice"),
                 ("delta", "land built by sediment at a river's mouth"), ("plateau", "a high, flat area of land"),
                 ("plain", "a broad, flat lowland"), ("peninsula", "land with water on three sides"),
                 ("isthmus", "a narrow strip of land joining two larger areas"), ("archipelago", "a group of islands"),
                 ("glacier", "a large mass of moving ice"), ("tributary", "a stream that flows into a larger river"),
                 ("strait", "a narrow channel joining two bodies of water")]),
              PLACE("Major physical features", [
                  ("Mount Everest", "the highest mountain above sea level"), ("the Nile", "usually called the longest river"),
                  ("the Amazon", "the river carrying the most water"), ("the Sahara", "the largest hot desert"),
                  ("the Pacific Ocean", "the largest and deepest ocean"), ("the Himalayas", "mountains formed by India pushing into Asia"),
                  ("the Andes", "the longest mountain chain on land"), ("Lake Baikal", "the deepest freshwater lake"),
                  ("the Caspian Sea", "the largest inland body of water"), ("Greenland", "the largest island"),
                  ("the Great Rift Valley", "a valley where Africa is pulling apart"), ("the Mariana Trench", "the deepest point in the ocean"),
                  ("the Dead Sea", "the lowest land surface on Earth")]),
              ("Earth's layers and plates", [
                  ("crust", "the thin, rocky outer layer"), ("mantle", "the thick layer of hot rock below the crust"),
                  ("outer core", "the liquid metal layer"), ("inner core", "the solid metal center"),
                  ("convergent boundary", "plates move toward each other"), ("divergent boundary", "plates move apart"),
                  ("transform boundary", "plates slide past each other"), ("magma", "melted rock below the surface"),
                  ("lava", "melted rock that reaches the surface"), ("tsunami", "a huge wave caused by an undersea earthquake"),
                  ("epicenter", "the point on the surface above an earthquake"), ("Ring of Fire", "a zone of volcanoes around the Pacific")],
               "Which description fits {k}?", "Which term matches this: {v}?")],
             ["Earth's crust is broken into moving plates.",
              "The Himalayas formed where two plates collide.",
              "The Ring of Fire surrounds the Pacific Ocean.",
              "Erosion moves soil and rock from one place to another.",
              "A delta forms where a river deposits sediment.",
              "A peninsula has water on three sides.",
              "Mount Everest is the highest mountain above sea level.",
              "The Sahara is the largest hot desert.",
              "The Pacific is the largest ocean."],
             [("Weathering means carrying rock away by water or wind.", "Weathering breaks rock down; erosion carries it away."),
              ("An island has water on three sides.", "An island is surrounded by water; a peninsula has water on three sides."),
              ("Earth's inner core is liquid.", "The inner core is solid; the outer core is liquid."),
              ("Plates move apart at a convergent boundary.", "Plates move apart at a divergent boundary."),
              ("The Atlantic is the largest ocean.", "The Pacific is the largest ocean."),
              ("The Andes are in Africa.", "The Andes run along western South America."),
              ("A plateau is a low, flat area near sea level.", "A plateau is a high, flat area."),
              ("Lava is melted rock still below the surface.", "Magma is below the surface; lava has reached it.")],
             "physical geography")


def climate():
    return G("D2.Geo.5.9-12", "climate-and-biomes", "Weather, Climate and Biomes", "Climate and Biomes",
             "What causes climate, climate zones, ocean currents and winds, the world's biomes, and climate change.",
             "weather and climate, latitude and elevation, ocean currents, climate regions, biomes and climate change",
             "Latitude, water and height shape climate", "Climate is the long-term pattern of weather. It depends mainly on latitude, elevation, distance from the sea, winds and ocean currents.",
             "<p>Weather is the condition of the air at one time; climate is the average over many years. Places near the equator get direct sunlight and are warm; higher latitudes are cooler. Temperature falls with elevation. Oceans heat and cool slowly, so coasts have milder climates than inland areas. Warm currents such as the Gulf Stream warm nearby land.</p>"
             "<p>Major climate types include tropical wet, desert, Mediterranean, humid continental and polar. Biomes are large areas with similar climate, plants and animals: tropical rain forest, savanna, desert, grassland, deciduous forest, taiga and tundra. Human activity is adding greenhouse gases that warm the climate.</p>",
             [("Why is Quito, near the equator, cool all year?", ["It is near the equator, which usually means heat.", "But it sits high in the Andes, and temperature falls with elevation."], "Its high elevation"),
              ("Why is London milder in winter than places at the same latitude in Canada?", ["The warm North Atlantic Current flows near Britain.", "Westerly winds carry the mild ocean air over the land."], "A warm ocean current and westerly winds")],
             ["Mixing up weather (day to day) with climate (long-term average).",
              "Thinking all deserts are hot. Antarctica and the Gobi are cold deserts.",
              "Mixing up the taiga (cold evergreen forest) with the tundra (treeless and frozen)."],
             [("What are the main factors that affect climate?", "Latitude, elevation, nearness to large bodies of water, ocean currents, prevailing winds and mountain barriers."),
              ("What is a rain shadow?", "A dry area on the side of a mountain range away from the wind, because air loses its moisture as it rises over the mountains."),
              ("What is a biome?", "A large region with a similar climate and similar kinds of plants and animals, such as a desert or tundra.")],
             [TERM("Climate terms", [
                 ("weather", "the condition of the air at a given time"), ("climate", "the average weather over many years"),
                 ("elevation", "height above sea level"), ("prevailing winds", "winds that usually blow from one direction"),
                 ("ocean current", "a stream of water moving through the ocean"), ("Gulf Stream", "a warm current in the North Atlantic"),
                 ("rain shadow", "a dry area behind a mountain range"), ("monsoon", "a seasonal wind that brings heavy rain"),
                 ("El Niño", "a warming of the eastern Pacific that shifts weather"), ("greenhouse effect", "gases trapping heat in the atmosphere"),
                 ("climate change", "long-term shifts in temperature and weather"), ("humidity", "the amount of water vapor in the air"),
                 ("precipitation", "water falling as rain, snow, sleet or hail")]),
              ("Biomes", [
                  ("tropical rain forest", "hot and wet all year with very many species"), ("savanna", "tropical grassland with scattered trees"),
                  ("desert", "less than about 25 cm of rain a year"), ("temperate grassland", "prairies and steppes with rich soil"),
                  ("deciduous forest", "trees that drop their leaves in fall"), ("taiga", "a cold forest of evergreen conifers"),
                  ("tundra", "a treeless plain with frozen subsoil"), ("chaparral", "dry shrubland with hot summers and mild winters"),
                  ("permafrost", "ground that stays frozen all year"), ("coral reef", "a warm, shallow ocean habitat built by corals")],
               "Which description fits this: {k}?", "Which biome or feature matches this: {v}?"),
              ("Climate regions", [
                  ("tropical wet", "hot and rainy all year"), ("tropical wet and dry", "hot all year with a long dry season"),
                  ("arid", "very dry, with little rain"), ("semiarid", "dry, with short grasses"),
                  ("Mediterranean", "hot, dry summers and mild, rainy winters"), ("marine west coast", "mild and rainy, cooled by the ocean"),
                  ("humid subtropical", "hot, humid summers and mild winters"), ("humid continental", "warm summers and cold, snowy winters"),
                  ("subarctic", "long, very cold winters and short summers"), ("polar", "cold all year with little precipitation"),
                  ("highland", "climate that changes with elevation")],
               "Which description fits the {k} climate?", "Which climate region matches this: {v}?")],
             ["Climate is the average weather of a place over many years.",
              "Temperatures generally fall as elevation rises.",
              "Coastal areas usually have milder climates than inland areas.",
              "The Gulf Stream carries warm water across the Atlantic.",
              "A rain shadow forms on the side of mountains away from the wind.",
              "Monsoons bring heavy seasonal rain to South Asia.",
              "The taiga is a cold forest of evergreen trees.",
              "Antarctica is a desert because it gets very little precipitation.",
              "Greenhouse gases trap heat in the atmosphere."],
             [("Climate describes the weather on a single day.", "Weather is day to day; climate is the long-term average."),
              ("Temperatures usually rise as elevation increases.", "Temperatures usually fall as elevation increases."),
              ("All deserts are hot all year.", "Some deserts, such as Antarctica and the Gobi, are cold."),
              ("The tundra is covered with tall evergreen forests.", "The tundra is treeless; the taiga has evergreen forests."),
              ("A Mediterranean climate has wet summers and dry winters.", "It has dry summers and wet winters."),
              ("Rain shadows are wet areas on the windward side.", "Rain shadows are dry areas on the side away from the wind."),
              ("Places near the poles get the most direct sunlight.", "The tropics near the equator get the most direct sunlight."),
              ("The savanna is a cold grassland near the Arctic.", "The savanna is a tropical grassland.")],
             "climate and biomes")


def population():
    def calc(R):
        k = R.choice(["density", "growth", "double"])
        if k == "density":
            p, a = R.choice([(500000, 1000), (1200000, 400), (80000, 2000), (3000000, 1500), (240000, 800)])
            return nq("A region has %s people and an area of %s square kilometers. What is its population density?" % ("{:,}".format(p), "{:,}".format(a)), p / a,
                      [a / p * 1000, p / a / 10, p / a * 2], "people per km²", "Density = population ÷ area = %s ÷ %s = %s people per km²." % ("{:,}".format(p), "{:,}".format(a), "{:,}".format(int(p / a))))
        if k == "growth":
            b, d = R.choice([(30, 10), (25, 8), (18, 9), (40, 12), (12, 10), (22, 7)])
            return nq("A country has a birth rate of %d per 1,000 people and a death rate of %d per 1,000. What is its rate of natural increase?" % (b, d), (b - d) / 10,
                      [b - d, (b + d) / 10, b / d], "%", "Natural increase = (%d − %d) ÷ 10 = %s%%." % (b, d, "{:g}".format((b - d) / 10)))
        r = R.choice([1, 2, 3, 4, 7])
        return nq("Using the rule of 70, about how many years will it take a population growing %d%% a year to double?" % r, 70 // r,
                  [70 * r, 100 // r, 70 // r * 2], "years", "Doubling time ≈ 70 ÷ %d = %d years." % (r, 70 // r))
    return G("D2.Geo.7.9-12", "population-and-migration", "Population and Migration", "Population and Migration",
             "Where people live and why, population growth and density, the demographic transition, urbanization and the push and pull factors of migration.",
             "population distribution and density, birth and death rates, population pyramids, the demographic transition, urbanization and migration",
             "Where people live and why they move", "People cluster where land, water and jobs are good. They migrate when push factors drive them out and pull factors draw them in.",
             "<p>About 8 billion people live on Earth, but unevenly: most live in East Asia, South Asia, Europe and coastal areas. Population density is the number of people per unit of area. The rate of natural increase is the birth rate minus the death rate. A population pyramid shows the age and sex of a population.</p>"
             "<p>In the demographic transition, death rates fall first and birth rates later, so growth slows. Urbanization is the growth of cities; more than half the world now lives in urban areas. People migrate because of push factors (war, poverty, disaster) and pull factors (jobs, safety, family).</p>",
             [("A war breaks out and families flee to a safer country. What kind of factor is the war?", ["The war drives people away from their home.", "Reasons to leave are push factors."], "A push factor"),
              ("What does a population pyramid with a wide base show?", ["Many people are in the youngest age groups.", "Birth rates are high, so the population is growing fast."], "A young, fast-growing population")],
             ["Mixing up population density (people per area) with total population.",
              "Mixing up push factors (reasons to leave) with pull factors (reasons to come).",
              "Mixing up emigration (leaving a country) with immigration (moving into one)."],
             [("What is the demographic transition?", "A model of how populations change as countries develop: death rates fall first, then birth rates, so growth slows over time."),
              ("What is the difference between a refugee and other migrants?", "A refugee is forced to flee to another country because of war, persecution or disaster; other migrants often choose to move for work or family."),
              ("Which countries have the largest populations?", "India and China have the largest populations, each with more than 1.4 billion people, followed by the United States.")],
             [TERM("Key terms", [
                 ("population density", "the number of people per unit of area"), ("birth rate", "births per 1,000 people in a year"),
                 ("death rate", "deaths per 1,000 people in a year"), ("rate of natural increase", "the birth rate minus the death rate"),
                 ("population pyramid", "a graph of a population by age and sex"), ("demographic transition", "a model of falling death and birth rates"),
                 ("urbanization", "the growth of cities"), ("megacity", "a city with more than 10 million people"),
                 ("emigration", "leaving one's country to live elsewhere"), ("immigration", "moving into a new country to live"),
                 ("refugee", "a person forced to flee their country"), ("life expectancy", "how long a person is expected to live"),
                 ("carrying capacity", "the most people an area can support")]),
              ("Push or pull factor?", [
                  ("war in the home country", "a push factor"), ("drought that ruins crops", "a push factor"), ("lack of jobs at home", "a push factor"),
                  ("religious persecution", "a push factor"), ("a natural disaster", "a push factor"), ("political unrest", "a push factor"),
                  ("well-paid jobs abroad", "a pull factor"), ("family already living in a new country", "a pull factor"), ("good schools and universities", "a pull factor"),
                  ("political freedom", "a pull factor"), ("safety from violence", "a pull factor"), ("cheap fertile land", "a pull factor")],
               "For migrants, is this a push factor or a pull factor: {k}?", None, ("a barrier to entry", "a natural increase")),
              PLACE("Population facts", [
                  ("India", "the country with the largest population"), ("China", "the country with the second-largest population"),
                  ("Bangladesh", "a large country with very high population density"),
                  ("Monaco", "a tiny country with the highest population density"), ("Mongolia", "a country with very low population density"),
                  ("Japan", "a country with one of the oldest populations"), ("Niger", "a country with one of the highest birth rates"),
                  ("Canada", "a country where most people live near its southern border"), ("Egypt", "a country where most people live along one river"),
                  ("Lagos", "the largest city in Africa's most populous country"), ("Australia", "a country where most people live on the coasts")])],
             ["Most of the world's people live in Asia.",
              "Population density measures people per unit of area.",
              "The rate of natural increase equals the birth rate minus the death rate.",
              "In the demographic transition, death rates usually fall before birth rates.",
              "More than half of the world's people now live in urban areas.",
              "War is a push factor that drives people to migrate.",
              "Most Egyptians live in the Nile Valley and Delta.",
              "Japan has one of the oldest populations in the world.",
              "A refugee is forced to flee their country."],
             [("Population density is the total number of people in a country.", "Density is people per unit of area."),
              ("Emigration means moving into a new country.", "Emigration means leaving one's country; immigration is moving in."),
              ("Good jobs in a new country are a push factor.", "Jobs that draw people in are a pull factor."),
              ("In the demographic transition, birth rates fall first.", "Death rates usually fall first, then birth rates."),
              ("Most Canadians live in the far north.", "Most Canadians live near the southern border."),
              ("A narrow base on a population pyramid shows many young people.", "A narrow base shows few young people and low birth rates."),
              ("Mongolia is one of the most densely populated countries.", "Mongolia has one of the lowest population densities."),
              ("Most people in the world live in rural areas today.", "More than half now live in urban areas.")],
             "population and migration", calc)


def culture():
    return G("D2.Geo.6.9-12", "culture-and-political-geography", "Culture and Political Geography", "Culture and Political Geography",
             "Elements of culture, cultural diffusion, world languages and religions, and how states, borders and international organizations work.",
             "elements of culture, diffusion, language families, world religions, states and nations, borders and international organizations",
             "How cultures spread and countries form", "Culture spreads through trade, migration and media. Political geography studies countries, borders and the groups nations form.",
             "<p>Culture includes language, religion, customs, food, arts and government. Cultural diffusion spreads ideas and practices from one place to another through trade, migration, conquest and media. Language families, such as Indo-European and Sino-Tibetan, group related languages.</p>"
             "<p>A state is a political unit with territory, people, a government and sovereignty; a nation is a group that shares a culture and identity. Borders can follow physical features or be drawn as straight lines. Countries work together in international organizations such as the United Nations, NATO and the African Union.</p>",
             [("How did Buddhism reach Japan from India?", ["Monks and traders carried it through China and Korea.", "Spreading ideas from place to place is cultural diffusion."], "Through cultural diffusion along trade routes"),
              ("Why do many African borders run in straight lines?", ["European powers drew many borders in the 1800s.", "They often used lines of latitude and longitude, not rivers or ethnic areas."], "They were drawn by colonial powers")],
             ["Mixing up a state (a country with a government) with a nation (a people who share an identity).",
              "Thinking English is the most spoken native language. Mandarin Chinese has the most native speakers.",
              "Mixing up NATO (a military alliance) with the UN (a world organization for peace and cooperation)."],
             [("What is cultural diffusion?", "The spread of ideas, beliefs, inventions and customs from one culture to another, through trade, migration, conquest or media."),
              ("What is the difference between a state and a nation?", "A state is a political unit with territory, a government and sovereignty; a nation is a people who share a culture and identity, who may or may not have their own state."),
              ("Which religions have the most followers?", "Christianity has the most followers, followed by Islam, then Hinduism and Buddhism.")],
             [TERM("Culture terms", [
                 ("culture", "the shared way of life of a group"), ("cultural diffusion", "the spread of culture from place to place"),
                 ("ethnic group", "people who share language, customs and heritage"), ("language family", "a group of related languages"),
                 ("lingua franca", "a shared language for trade between groups"), ("dialect", "a regional form of a language"),
                 ("assimilation", "adopting the culture of a larger group"), ("globalization", "growing links among the world's peoples"),
                 ("cultural hearth", "a place where a culture first developed"), ("ethnocentrism", "judging other cultures by one's own"),
                 ("pidgin", "a simple mixed language used for contact"), ("artifact", "an object made by people of a culture")]),
              TERM("Political geography terms", [
                  ("state", "a country with territory, people and a government"), ("nation", "a people who share an identity"),
                  ("sovereignty", "a state's supreme power over its land"), ("nation-state", "a state made up mainly of one nation"),
                  ("enclave", "a territory completely surrounded by another country"), ("landlocked country", "a country with no seacoast"),
                  ("physical boundary", "a border along a river or mountains"), ("geometric boundary", "a border drawn as a straight line"),
                  ("devolution", "passing power from a central to a regional government"), ("United Nations", "a world body for peace and cooperation"),
                  ("NATO", "a military alliance of North America and Europe"), ("European Union", "an economic and political union in Europe"),
                  ("African Union", "a union of nearly all African countries")]),
              ("Languages and religions", [
                  ("Mandarin Chinese", "the language with the most native speakers"), ("Spanish", "the main language of most of Latin America"),
                  ("Portuguese", "the main language of Brazil"), ("Arabic", "the main language of North Africa and Southwest Asia"),
                  ("Hindi", "the most widely spoken language of India"), ("Swahili", "a lingua franca of East Africa"),
                  ("Christianity", "the religion with the most followers"), ("Islam", "the religion with the second-most followers"),
                  ("Hinduism", "the main religion of India"), ("Buddhism", "a major religion of East and Southeast Asia"),
                  ("Judaism", "the main religion of Israel"), ("Shinto", "a traditional religion of Japan")],
               "Which description fits {k}?", "Which language or religion matches this: {v}?")],
             ["Cultural diffusion spreads ideas from one place to another.",
              "Mandarin Chinese has the most native speakers of any language.",
              "Portuguese is the main language of Brazil.",
              "Christianity has the most followers of any religion.",
              "A landlocked country has no seacoast.",
              "Many African borders were drawn by European colonial powers.",
              "Sovereignty means a state controls its own territory.",
              "The United Nations works for international peace and cooperation.",
              "Swahili is widely used as a common language in East Africa."],
             [("Spanish is the main language of Brazil.", "Portuguese is the main language of Brazil."),
              ("A nation always has its own state.", "Some nations, such as the Kurds, have no state of their own."),
              ("NATO is an economic union of Asian countries.", "NATO is a military alliance of North America and Europe."),
              ("English has the most native speakers in the world.", "Mandarin Chinese has the most native speakers."),
              ("A geometric boundary follows a river or mountain range.", "A geometric boundary is a straight line; physical boundaries follow features."),
              ("Hinduism is the main religion of Japan.", "Hinduism is the main religion of India; Shinto and Buddhism are common in Japan."),
              ("Ethnocentrism means respecting all cultures equally.", "Ethnocentrism means judging other cultures by one's own."),
              ("An enclave is a country with a long coastline.", "An enclave is surrounded by another country.")],
             "culture and political geography")


def resources():
    return G("D2.Geo.11.9-12", "resources-and-economic-geography", "Resources and Economic Geography", "Resources and Economy",
             "Renewable and nonrenewable resources, economic activities, levels of development, trade and the environmental effects of using resources.",
             "renewable and nonrenewable resources, energy, primary to quaternary activities, development, trade and environmental change",
             "Resources, work and trade", "Where resources are found shapes what people do for a living and how countries trade. Using them also changes the environment.",
             "<p>Renewable resources, such as sunlight, wind, water and forests, can be replaced; nonrenewable resources, such as oil, coal, natural gas and minerals, cannot in a human lifetime. Fossil fuels supply most of the world's energy but release greenhouse gases.</p>"
             "<p>Primary activities take resources from nature (farming, mining, fishing); secondary activities make products (manufacturing); tertiary activities provide services; quaternary activities handle information. Developed countries have high incomes and mostly service jobs; developing countries have more farming. Countries trade to get what they lack, and human activity causes problems such as deforestation and pollution.</p>",
             [("Is a coal miner's job primary, secondary or tertiary?", ["Mining takes a resource directly from the earth.", "Taking resources from nature is a primary activity."], "Primary"),
              ("Why is oil called a nonrenewable resource?", ["Oil formed over millions of years.", "Once used, it cannot be replaced in a human lifetime."], "It cannot be replaced quickly")],
             ["Thinking forests are nonrenewable. They are renewable if they are replanted and managed.",
              "Mixing up secondary (manufacturing) with tertiary (services) activities.",
              "Judging development by size alone. It is measured by income, health, education and jobs."],
             [("What is the difference between renewable and nonrenewable resources?", "Renewable resources can be replaced by nature in a short time, such as wind and forests; nonrenewable resources, such as oil and coal, cannot."),
              ("How is development measured?", "With measures such as GDP per person, life expectancy, literacy and the Human Development Index (HDI)."),
              ("What is sustainable development?", "Meeting today's needs without harming the ability of future generations to meet theirs.")],
             [("Renewable or nonrenewable?", [
                 ("sunlight", "renewable"), ("wind", "renewable"), ("flowing river water", "renewable"), ("forests that are replanted", "renewable"),
                 ("geothermal heat", "renewable"), ("fish that are fished sustainably", "renewable"), ("coal", "nonrenewable"), ("crude oil", "nonrenewable"),
                 ("natural gas", "nonrenewable"), ("iron ore", "nonrenewable"), ("uranium", "nonrenewable"), ("copper", "nonrenewable")],
               "Is this resource renewable or nonrenewable: {k}?", None, ("a service", "a capital good")),
              ("Economic activities", [
                  ("a wheat farmer", "primary"), ("a fisher on a trawler", "primary"), ("a copper miner", "primary"), ("a logger cutting timber", "primary"),
                  ("a worker in a car factory", "secondary"), ("a steel mill worker", "secondary"), ("a baker making bread to sell", "secondary"), ("a textile worker", "secondary"),
                  ("a nurse", "tertiary"), ("a store clerk", "tertiary"), ("a bus driver", "tertiary"), ("a software researcher", "quaternary"),
                  ("a data analyst", "quaternary"), ("a university scientist", "quaternary")],
               "What kind of economic activity is the work of {k}?", None),
              TERM("Key terms", [
                  ("renewable resource", "a resource nature can replace"), ("nonrenewable resource", "a resource that cannot be replaced quickly"),
                  ("fossil fuel", "coal, oil or gas formed from ancient life"), ("developed country", "a country with high income and industry"),
                  ("developing country", "a country with lower income still industrializing"), ("GDP per capita", "a country's output divided by its people"),
                  ("Human Development Index", "a measure of income, health and education"), ("export", "a good sold to another country"),
                  ("import", "a good bought from another country"), ("deforestation", "the clearing of forests"),
                  ("desertification", "fertile land turning into desert"), ("sustainable development", "meeting needs without harming the future"),
                  ("subsistence farming", "growing food mainly to feed one's family")])],
             ["Wind and sunlight are renewable resources.",
              "Coal, oil and natural gas are fossil fuels.",
              "Farming and mining are primary activities.",
              "Manufacturing is a secondary activity.",
              "Services such as teaching and nursing are tertiary activities.",
              "The Human Development Index measures income, health and education.",
              "Deforestation is a major problem in the Amazon rain forest.",
              "Desertification is happening along the edge of the Sahara.",
              "Countries trade to obtain goods they cannot easily produce."],
             [("Oil is a renewable resource.", "Oil is nonrenewable; it took millions of years to form."),
              ("Manufacturing cars is a primary activity.", "Manufacturing is a secondary activity."),
              ("Teaching is a secondary activity.", "Teaching is a service, a tertiary activity."),
              ("Forests can never be renewed once cut.", "Forests are renewable if they are replanted."),
              ("An import is a good sold to another country.", "An export is sold abroad; an import is bought from abroad."),
              ("Subsistence farmers grow crops mainly to sell abroad.", "Subsistence farmers grow food mainly for their own families."),
              ("Developed countries depend mostly on farming jobs.", "Most jobs in developed countries are in services."),
              ("Uranium is a renewable energy source.", "Uranium is a nonrenewable mineral.")],
             "resources and economic geography")


def americas():
    return G("D2.Geo.2.9-12", "the-americas", "The Americas", "The Americas",
             "The physical and human geography of the United States, Canada, Mexico, Central America, the Caribbean and South America.",
             "landforms, rivers and climates of the Americas, countries and capitals, people, cultures and economies",
             "Two continents of contrast", "North and South America stretch from the Arctic to Antarctica, with great mountain chains in the west and large river basins in the middle.",
             "<p>North America includes Canada, the United States and Mexico, with the Rocky Mountains in the west, the Appalachians in the east and the Great Plains and Mississippi River between. Central America is an isthmus linking the two continents; the Panama Canal crosses it. The Caribbean islands lie to the east.</p>"
             "<p>South America has the Andes, the longest mountain chain on land, along its west coast and the Amazon, the world's largest rain forest, in the north. Brazil is the largest country. Spanish and Portuguese are the main languages, a legacy of colonial rule.</p>",
             [("Why does most of Brazil speak Portuguese while its neighbors speak Spanish?", ["The Treaty of Tordesillas gave the eastern part of South America to Portugal.", "Spain colonized most of the rest."], "Brazil was a Portuguese colony"),
              ("What landform links North and South America?", ["Central America is a narrow strip of land.", "A narrow strip joining two larger areas is an isthmus."], "The Isthmus of Panama (Central America)")],
             ["Thinking Rio de Janeiro is Brazil's capital. The capital is Brasília.",
              "Placing the Andes in North America. They run along western South America.",
              "Thinking Mexico is part of Central America. Geographers place it in North America."],
             [("What is the largest country in South America?", "Brazil, which covers almost half of the continent and has the largest population."),
              ("What are the Great Lakes?", "Five large freshwater lakes on the U.S.-Canada border: Superior, Michigan, Huron, Erie and Ontario."),
              ("Why is the Amazon rain forest important?", "It holds a huge share of the world's species, stores large amounts of carbon and influences rainfall and climate.")],
             [CAP("Countries and capitals", [
                 ("Canada", "Ottawa"), ("the United States", "Washington, D.C."), ("Mexico", "Mexico City"), ("Cuba", "Havana"),
                 ("Guatemala", "Guatemala City"), ("Panama", "Panama City"), ("Brazil", "Brasília"), ("Argentina", "Buenos Aires"),
                 ("Chile", "Santiago"), ("Peru", "Lima"), ("Colombia", "Bogotá"), ("Venezuela", "Caracas"),
                 ("Ecuador", "Quito"), ("Jamaica", "Kingston")]),
              PLACE("Physical features", [
                  ("the Rocky Mountains", "a mountain range in western North America"), ("the Appalachian Mountains", "old, worn-down mountains in the eastern U.S."),
                  ("the Mississippi River", "the main river of the central United States"), ("the Great Plains", "flat grassland in the middle of North America"),
                  ("the Great Lakes", "five large lakes on the U.S.-Canada border"), ("the Andes", "mountains along western South America"),
                  ("the Amazon River", "the river that drains the largest rain forest"), ("the Atacama Desert", "one of the driest places on Earth, in Chile"),
                  ("the Pampas", "grasslands of Argentina used for cattle"), ("Hudson Bay", "a large bay in northern Canada"),
                  ("the Panama Canal", "a waterway linking the Atlantic and Pacific"), ("Lake Titicaca", "a high lake between Peru and Bolivia"),
                  ("the Canadian Shield", "ancient rock around Hudson Bay")]),
              ("People and economies", [
                  ("Brazil", "the largest country in South America"), ("Canada", "the second-largest country in the world by area"),
                  ("Mexico", "the most populous Spanish-speaking country"), ("Haiti", "the first independent nation in Latin America"),
                  ("Venezuela", "a country with large oil reserves"), ("Chile", "a leading producer of copper"),
                  ("Argentina", "a country known for beef from the Pampas"), ("Colombia", "a leading exporter of coffee"),
                  ("Bolivia", "a landlocked country high in the Andes"), ("Peru", "home of the ancient city of Machu Picchu"),
                  ("Cuba", "a communist island nation in the Caribbean"), ("Panama", "a country cut by a canal between two oceans")],
               "Which description fits {k}?", "Which country matches this: {v}?")],
             ["Brasília is the capital of Brazil.",
              "Ottawa is the capital of Canada.",
              "The Andes run along the western side of South America.",
              "The Panama Canal links the Atlantic and Pacific oceans.",
              "Portuguese is the main language of Brazil.",
              "The Mississippi River flows into the Gulf of Mexico.",
              "Canada is the second-largest country in the world by area.",
              "The Atacama Desert is one of the driest places on Earth.",
              "The Great Lakes lie along the border of the United States and Canada."],
             [("Rio de Janeiro is the capital of Brazil.", "Brasília has been the capital since 1960."),
              ("Toronto is the capital of Canada.", "Ottawa is the capital; Toronto is the largest city."),
              ("The Rocky Mountains run along eastern North America.", "The Rockies are in the west; the Appalachians are in the east."),
              ("Spanish is the official language of Brazil.", "Portuguese is Brazil's official language."),
              ("The Amazon flows mainly through Argentina.", "The Amazon flows mainly through Brazil."),
              ("Bolivia has a long Pacific coastline.", "Bolivia is landlocked."),
              ("The Pampas are rain forests in Brazil.", "The Pampas are grasslands in Argentina."),
              ("Montevideo is the capital of Argentina.", "Buenos Aires is Argentina's capital; Montevideo is Uruguay's.")],
             "the Americas")


def europe():
    return G("D2.Geo.2.9-12", "europe-and-russia", "Europe and Russia", "Europe and Russia",
             "The physical and human geography of Europe and Russia: peninsulas, rivers and plains, climates, countries and capitals, the European Union and Russia's vast lands.",
             "landforms and rivers of Europe and Russia, climates, countries and capitals, languages, the European Union and Russia",
             "Peninsulas, plains and a union", "Europe is a peninsula of peninsulas with a mild western climate. Russia, the largest country, spans Europe and Asia.",
             "<p>Europe has many peninsulas, such as the Iberian, Italian and Scandinavian, and long coastlines. The Alps and Pyrenees divide it, while the North European Plain holds rich farmland. Major rivers such as the Rhine and Danube carry trade. The North Atlantic Current gives western Europe a milder climate than its latitude suggests.</p>"
             "<p>Most EU members share a single market, and many use the euro. Russia is the largest country in the world, stretching across eleven time zones; the Ural Mountains divide its European and Asian parts. Siberia has huge reserves of oil, gas, timber and minerals but a harsh climate.</p>",
             [("Why is western Europe warmer than Canada at the same latitude?", ["The North Atlantic Current carries warm water toward Europe.", "Westerly winds bring the mild ocean air over the land."], "A warm ocean current and westerly winds"),
              ("Where is the boundary between Europe and Asia in Russia?", ["Geographers use the Ural Mountains and the Ural River.", "The lands west of them are European Russia."], "The Ural Mountains")],
             ["Thinking every EU country uses the euro. Several members, such as Poland and Sweden, keep their own currency.",
              "Mixing up the Rhine (flows to the North Sea) with the Danube (flows to the Black Sea).",
              "Thinking Moscow is in Asia. Moscow is in European Russia, west of the Urals."],
             [("What is the European Union?", "An economic and political union of European countries with a single market; many members use the euro."),
              ("Why is Russia so large but thinly populated in the east?", "Siberia has long, very cold winters and permafrost, so most Russians live in the west, in European Russia."),
              ("What is the North European Plain?", "A broad lowland stretching from France to Russia with fertile farmland, many large cities and easy routes for travel.")],
             [CAP("Countries and capitals", [
                 ("the United Kingdom", "London"), ("France", "Paris"), ("Germany", "Berlin"), ("Italy", "Rome"), ("Spain", "Madrid"),
                 ("Portugal", "Lisbon"), ("the Netherlands", "Amsterdam"), ("Poland", "Warsaw"), ("Sweden", "Stockholm"), ("Norway", "Oslo"),
                 ("Greece", "Athens"), ("Russia", "Moscow"), ("Ukraine", "Kyiv"), ("Austria", "Vienna")]),
              PLACE("Physical features", [
                  ("the Alps", "the highest mountains in central Europe"), ("the Pyrenees", "mountains between France and Spain"),
                  ("the Ural Mountains", "the boundary between Europe and Asia"), ("the Rhine River", "a busy river that flows into the North Sea"),
                  ("the Danube River", "a river that flows east into the Black Sea"), ("the Volga River", "the longest river in Europe"),
                  ("the North European Plain", "rich farmland from France to Russia"), ("the Iberian Peninsula", "the land of Spain and Portugal"),
                  ("the Scandinavian Peninsula", "the land of Norway and Sweden"), ("the Mediterranean Sea", "the sea south of Europe"),
                  ("Siberia", "the vast cold region of Asian Russia"), ("the English Channel", "the strait between Britain and France"),
                  ("the Caucasus Mountains", "mountains between the Black and Caspian seas")]),
              TERM("Key terms", [
                  ("European Union", "a union of European countries with a single market"), ("euro", "the currency shared by many EU countries"),
                  ("North Atlantic Current", "warm water that keeps western Europe mild"), ("fjord", "a narrow sea inlet carved by glaciers"),
                  ("polder", "land reclaimed from the sea in the Netherlands"), ("tundra", "the treeless far north of Russia"),
                  ("taiga", "the vast evergreen forest of Russia"), ("steppe", "the dry grasslands of southern Russia"),
                  ("Trans-Siberian Railway", "the long railroad across Russia"), ("Schengen Area", "European countries without border checks"),
                  ("Mediterranean climate", "dry summers and mild, wet winters"), ("Chernobyl", "the site of a 1986 nuclear disaster")])],
             ["Russia is the largest country in the world by area.",
              "The Ural Mountains are seen as a boundary between Europe and Asia.",
              "The Volga is the longest river in Europe.",
              "The North Atlantic Current keeps western Europe mild.",
              "Norway's coast has many fjords carved by glaciers.",
              "The Netherlands has reclaimed land from the sea.",
              "The Danube flows into the Black Sea.",
              "Many European Union countries share the euro.",
              "Kyiv is the capital of Ukraine."],
             [("Every member of the European Union uses the euro.", "Several members, such as Poland and Sweden, keep their own currencies."),
              ("The Alps separate France from Spain.", "The Pyrenees separate France and Spain."),
              ("Moscow is located in Asian Russia.", "Moscow is in European Russia, west of the Urals."),
              ("The Rhine flows into the Black Sea.", "The Rhine flows into the North Sea; the Danube reaches the Black Sea."),
              ("Most Russians live in Siberia.", "Most Russians live in European Russia."),
              ("The Iberian Peninsula holds Norway and Sweden.", "Spain and Portugal are on the Iberian Peninsula."),
              ("Madrid is the capital of Portugal.", "Lisbon is Portugal's capital; Madrid is Spain's."),
              ("Western Europe has a colder climate than central Canada.", "Western Europe is milder because of the North Atlantic Current.")],
             "Europe and Russia")


def africa_swa():
    return G("D2.Geo.2.9-12", "africa-and-southwest-asia", "Africa and Southwest Asia", "Africa and Southwest Asia",
             "The physical and human geography of Africa and Southwest Asia: deserts, rivers and the Rift Valley, oil, water, countries and capitals, and people and religions.",
             "the Sahara and Sahel, the Nile and Rift Valley, savannas and rain forests, oil and water in Southwest Asia, countries and capitals",
             "Deserts, rivers and resources", "Africa is a plateau continent with deserts, savannas and rain forests. Southwest Asia is dry, with oil wealth and scarce water.",
             "<p>Much of Africa is a high plateau. The Sahara covers the north; the Sahel south of it suffers from drought and desertification. Savannas surround a central rain forest in the Congo Basin. The Nile, the longest river, flows north through Egypt, and the Great Rift Valley runs through East Africa. Africa has 54 countries and is rich in minerals.</p>"
             "<p>Southwest Asia, often called the Middle East, is mostly arid. The Tigris and Euphrates rivers water Iraq. The Persian Gulf region holds a large share of the world's oil. It is the birthplace of Judaism, Christianity and Islam, and Arabic, Persian, Turkish and Hebrew are major languages.</p>",
             [("Why do most Egyptians live near the Nile?", ["Egypt is mostly desert.", "The Nile provides water, farmland and transport."], "The river gives water and farmland in a desert"),
              ("Why is the Persian Gulf region important to the world economy?", ["It holds a large share of the world's proven oil reserves.", "Oil from the region is shipped around the world."], "Its oil")],
             ["Thinking Africa is one country. It has 54 countries.",
              "Thinking the Nile flows south. It flows north into the Mediterranean.",
              "Thinking all of Southwest Asia speaks Arabic. Iran speaks Persian, Turkey Turkish and Israel Hebrew."],
             [("What is the Sahel?", "A semiarid strip south of the Sahara where drought and overgrazing are spreading the desert."),
              ("What is the Great Rift Valley?", "A long series of valleys in East Africa where the continent is slowly pulling apart, lined by lakes and volcanoes."),
              ("Why is water an issue in Southwest Asia?", "The region is mostly desert, so countries compete for river water and some depend on desalination plants.")],
             [CAP("Countries and capitals", [
                 ("Egypt", "Cairo"), ("Nigeria", "Abuja"), ("Kenya", "Nairobi"), ("Tanzania", "Dodoma"), ("Ethiopia", "Addis Ababa"),
                 ("Morocco", "Rabat"), ("Ghana", "Accra"), ("the Democratic Republic of the Congo", "Kinshasa"), ("Saudi Arabia", "Riyadh"),
                 ("Iran", "Tehran"), ("Iraq", "Baghdad"), ("Turkey", "Ankara"), ("Senegal", "Dakar"), ("Jordan", "Amman")]),
              PLACE("Physical features", [
                  ("the Sahara", "the largest hot desert"), ("the Sahel", "a dry strip south of the Sahara"),
                  ("the Nile River", "a river that flows north to the Mediterranean"), ("the Congo River", "a river that drains a huge rain forest basin"),
                  ("the Great Rift Valley", "a valley where Africa is pulling apart"), ("Mount Kilimanjaro", "Africa's highest mountain"),
                  ("Lake Victoria", "Africa's largest lake"), ("the Kalahari Desert", "a desert in southern Africa"),
                  ("the Tigris and Euphrates", "two rivers that water Iraq"), ("the Persian Gulf", "a gulf ringed by oil-rich countries"),
                  ("the Arabian Peninsula", "the large peninsula of Saudi Arabia"), ("the Suez Canal", "a canal linking the Mediterranean and Red Sea"),
                  ("the Dead Sea", "a salty lake at the lowest point on land")]),
              TERM("Key terms", [
                  ("desertification", "fertile land turning into desert"), ("savanna", "a tropical grassland with scattered trees"),
                  ("oasis", "a fertile spot in a desert with water"), ("nomad", "a person who moves from place to place with herds"),
                  ("apartheid", "South Africa's former system of racial separation"), ("OPEC", "a group of oil-exporting countries"),
                  ("desalination", "removing salt from seawater"), ("wadi", "a dry riverbed that fills after rain"),
                  ("Swahili", "a common language of East Africa"), ("Bantu", "a large family of African languages"),
                  ("cash crop", "a crop grown to sell, such as cocoa"), ("Pan-Africanism", "the idea of unity among African peoples"),
                  ("qanat", "an underground channel that carries water")])],
             ["The Sahara is the largest hot desert in the world.",
              "The Nile flows north into the Mediterranean Sea.",
              "Mount Kilimanjaro is the highest mountain in Africa.",
              "The Great Rift Valley runs through East Africa.",
              "Africa has 54 countries.",
              "Abuja is the capital of Nigeria.",
              "The Suez Canal links the Mediterranean Sea and the Red Sea.",
              "The Persian Gulf region holds a large share of the world's oil.",
              "Desertification is a serious problem in the Sahel."],
             [("The Nile flows south into the Indian Ocean.", "The Nile flows north into the Mediterranean Sea."),
              ("Lagos is the capital of Nigeria.", "Abuja is the capital; Lagos is the largest city."),
              ("Mount Kenya is Africa's highest mountain.", "Kilimanjaro, in Tanzania, is the highest."),
              ("Persian is the main language of Saudi Arabia.", "Arabic is spoken in Saudi Arabia; Persian is the language of Iran."),
              ("The Kalahari Desert is in North Africa.", "The Kalahari is in southern Africa."),
              ("The Sahel is a tropical rain forest.", "The Sahel is a semiarid strip south of the Sahara."),
              ("Istanbul is the capital of Turkey.", "Ankara is the capital; Istanbul is the largest city."),
              ("Africa is mostly low plains below sea level.", "Much of Africa is a high plateau.")],
             "Africa and Southwest Asia")


def asia():
    return G("D2.Geo.2.9-12", "asia-and-oceania", "South, East and Southeast Asia and Oceania", "Asia and Oceania",
             "The physical and human geography of South Asia, East Asia, Southeast Asia, Australia, New Zealand and the Pacific islands.",
             "the Himalayas and great rivers of Asia, monsoons, large populations, countries and capitals, Australia, New Zealand and the Pacific",
             "Mountains, monsoons and many people", "Asia has the highest mountains and the most people. Monsoons bring the rain that feeds rice farming across the south and east.",
             "<p>The Himalayas, with Mount Everest, separate South Asia from the rest of Asia. The Ganges, Indus, Yangtze and Huang He support huge farming populations. Monsoons bring heavy summer rain. India and China are the world's most populous countries, and Japan and South Korea are high-tech economies. Southeast Asia includes peninsulas and many islands, such as Indonesia and the Philippines.</p>"
             "<p>Australia is both a country and a continent, mostly dry, with most people living along the coasts. New Zealand has two main islands with mountains and volcanoes. The Pacific islands are grouped into Melanesia, Micronesia and Polynesia.</p>",
             [("Why is the summer monsoon important in India?", ["Most of India's rain falls during the summer monsoon.", "Farmers depend on it for crops such as rice."], "It brings the rain farmers need"),
              ("Why do most Australians live on the coasts?", ["The interior, the Outback, is very dry.", "The coasts have more rain and the main cities."], "The interior is too dry")],
             ["Thinking Sydney is Australia's capital. The capital is Canberra.",
              "Mixing up the Yangtze (China's longest river) with the Huang He (Yellow River).",
              "Thinking Indonesia is on the mainland. It is a nation of thousands of islands."],
             [("What are monsoons?", "Seasonal winds that blow from the ocean in summer, bringing heavy rain, and from the land in winter, bringing dry weather."),
              ("Which Asian countries have the largest populations?", "India and China, each with more than 1.4 billion people, followed by Indonesia and Pakistan."),
              ("What is the Outback?", "The dry, thinly populated interior of Australia.")],
             [CAP("Countries and capitals", [
                 ("China", "Beijing"), ("India", "New Delhi"), ("Japan", "Tokyo"), ("South Korea", "Seoul"), ("Indonesia", "Jakarta"),
                 ("Vietnam", "Hanoi"), ("Thailand", "Bangkok"), ("the Philippines", "Manila"), ("Pakistan", "Islamabad"), ("Bangladesh", "Dhaka"),
                 ("Australia", "Canberra"), ("New Zealand", "Wellington"), ("Malaysia", "Kuala Lumpur"), ("North Korea", "Pyongyang")]),
              PLACE("Physical features", [
                  ("the Himalayas", "the highest mountain range on Earth"), ("the Ganges River", "a sacred river of northern India"),
                  ("the Yangtze River", "the longest river in China"), ("the Huang He", "the Yellow River of northern China"),
                  ("the Mekong River", "a river that flows through Southeast Asia"), ("the Gobi Desert", "a cold desert in Mongolia and China"),
                  ("the Tibetan Plateau", "the highest large plateau in the world"), ("the Great Barrier Reef", "the largest coral reef system"),
                  ("the Outback", "the dry interior of Australia"), ("the Deccan Plateau", "a plateau covering much of southern India"),
                  ("the Indus River", "the main river of Pakistan"), ("Mount Fuji", "a volcano and the highest peak in Japan"),
                  ("the Strait of Malacca", "a busy shipping lane near Singapore")]),
              TERM("Key terms", [
                  ("monsoon", "a seasonal wind that brings heavy rain"), ("subcontinent", "a large distinct part of a continent, like South Asia"),
                  ("archipelago", "a chain or group of islands"), ("typhoon", "a tropical storm in the western Pacific"),
                  ("terrace farming", "farming on steps cut into hillsides"), ("paddy", "a flooded field for growing rice"),
                  ("Three Gorges Dam", "a huge dam on the Yangtze River"), ("Aboriginal Australians", "the first peoples of Australia"),
                  ("Maori", "the Polynesian people of New Zealand"), ("Polynesia", "Pacific islands in a large triangle"),
                  ("ASEAN", "an association of Southeast Asian nations"), ("Ring of Fire", "a zone of volcanoes around the Pacific")])],
             ["The Himalayas contain Mount Everest.",
              "The Yangtze is the longest river in China.",
              "Monsoons bring most of South Asia's rain.",
              "Indonesia is made up of thousands of islands.",
              "Canberra is the capital of Australia.",
              "The Great Barrier Reef is off the coast of Australia.",
              "The Maori are the Polynesian people of New Zealand.",
              "Rice is often grown in flooded fields called paddies.",
              "The Three Gorges Dam is on the Yangtze River."],
             [("Sydney is the capital of Australia.", "Canberra is the capital; Sydney is the largest city."),
              ("The Gobi is a hot rain forest in India.", "The Gobi is a cold desert in Mongolia and China."),
              ("The Huang He is the longest river in China.", "The Yangtze is the longest; the Huang He is the Yellow River."),
              ("Most Australians live in the dry interior.", "Most Australians live on the coasts."),
              ("Karachi is the capital of Pakistan.", "Islamabad is the capital; Karachi is the largest city."),
              ("A typhoon is a dry desert wind.", "A typhoon is a tropical storm in the western Pacific."),
              ("The Mekong flows mainly through India.", "The Mekong flows through Southeast Asia."),
              ("Auckland is the capital of New Zealand.", "Wellington is the capital; Auckland is the largest city.")],
             "Asia and Oceania")
