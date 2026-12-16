# -*- coding: utf-8 -*-
"""Year 8 geography (KS3): coasts, glaciation, plate tectonics, population and urbanisation, Asia."""
from tx_own import it
from uk_ss_common import TERM, FEATURE, unit


def UNITS():
    return [u() for u in (coasts, glaciation, tectonics, population, asia)]


def coasts():
    return unit("Y", "understand key processes in physical geography relating to coasts", "coasts", "Coasts", "Coasts",
                "How waves shape the coast through erosion, transportation and deposition, landforms such as cliffs, caves, arches, stacks, beaches and spits, and how coasts are managed.",
                "constructive and destructive waves, coastal erosion, longshore drift, headlands and bays, caves, arches and stacks, spits and coastal management",
                "Where the land meets the sea", "Waves wear away some coasts and build up others. People protect coasts with sea walls, groynes and beach nourishment.",
                "<p>Waves are made by wind blowing over the sea. Destructive waves are tall and frequent and erode the coast; constructive waves are low and gentle and build up beaches. Waves erode cliffs by hydraulic action and abrasion. Where hard and soft rocks alternate, the soft rock wears away into bays, leaving hard rock as headlands.</p>"
                "<p>On a headland, waves widen cracks into caves, caves become arches, and when an arch collapses a stack is left, which wears down to a stump. Longshore drift moves sand along the coast in a zigzag. Where the coast changes direction, sand can build out into a spit. Coasts can be protected by hard engineering, such as sea walls and groynes, or soft engineering, such as beach nourishment and managed retreat.</p>",
                [("How does a cave become a stack?", ["Waves erode a crack into a cave, then through the headland to make an arch.", "The arch roof collapses, leaving a pillar of rock: a stack."], "Cave, then arch, then stack"),
                 ("Why are groynes built on beaches?", ["Longshore drift carries sand along the beach.", "Groynes trap the sand, keeping the beach wide to protect the cliffs."], "To trap sand moved by longshore drift")],
                ["Mixing up constructive and destructive waves. Constructive waves build beaches; destructive waves erode them.",
                 "Thinking hard engineering has no side effects. Groynes can starve beaches further along of sand.",
                 "Thinking stacks form from soft rock. They form on headlands of harder rock."],
                [("What is longshore drift?", "The movement of sand and shingle along a coast. Waves push material up the beach at an angle (swash) and it rolls straight back down (backwash)."),
                 ("What is managed retreat?", "Letting the sea flood low-value land in a controlled way, creating salt marsh that protects land behind it."),
                 ("Why is the Holderness coast eroding so fast?", "Its cliffs are made of soft boulder clay that is easily worn away by strong North Sea waves.")],
                [FEATURE("Landforms", [
                    ("a headland", "hard rock sticking out into the sea"), ("a bay", "a curved inlet worn into softer rock"),
                    ("a cave", "a hollow worn into a crack in a headland"), ("an arch", "a hole worn right through a headland"),
                    ("a stack", "a pillar of rock left when an arch collapses"), ("a stump", "the worn-down base of a stack"),
                    ("a wave-cut platform", "a flat rocky area left as a cliff retreats"), ("a beach", "a build-up of sand or shingle"),
                    ("a spit", "a ridge of sand growing out into the sea"), ("a bar", "a ridge of sand across the mouth of a bay")]),
                 TERM("Words", [
                     ("fetch", "the distance of sea that wind blows over"), ("destructive wave", "a tall wave that erodes the coast"),
                     ("constructive wave", "a low wave that builds beaches"), ("swash", "water rushing up a beach"),
                     ("backwash", "water flowing back down a beach"), ("longshore drift", "sand moving along the coast"),
                     ("groyne", "a wooden fence built out across a beach"), ("sea wall", "a concrete barrier against waves"),
                     ("rock armour", "large boulders piled at the foot of a cliff"), ("beach nourishment", "adding sand to a beach"),
                     ("managed retreat", "letting low land flood in a planned way"), ("salt marsh", "low muddy land flooded by the tide")]),
                 FEATURE("UK coastal places", [
                     ("Old Harry Rocks", "chalk stacks on the Dorset coast"), ("Durdle Door", "a limestone arch in Dorset"),
                     ("Spurn Head", "a long spit at the mouth of the Humber"), ("the Holderness coast", "one of the fastest-eroding coasts in Europe"),
                     ("Chesil Beach", "a long shingle beach in Dorset"), ("the Jurassic Coast", "a world heritage coast with fossils"),
                     ("Happisburgh", "a Norfolk village losing homes to erosion"), ("the Needles", "chalk stacks off the Isle of Wight")])],
                ["Destructive waves erode the coast.",
                 "Constructive waves build up beaches.",
                 "Headlands are made of harder rock.",
                 "An arch can collapse to leave a stack.",
                 "Longshore drift moves sand along a beach.",
                 "Groynes trap sand on a beach.",
                 "A spit is a ridge of sand growing into the sea.",
                 "Sea walls are a type of hard engineering.",
                 "Beach nourishment means adding sand to a beach."],
                [("Constructive waves erode cliffs quickly.", "Constructive waves build beaches; destructive waves erode."),
                 ("Bays form in hard rock.", "Bays form in softer rock."),
                 ("A stack forms before a cave.", "The order is cave, arch, stack, stump."),
                 ("Longshore drift moves sand straight up the beach only.", "It moves sand along the coast in a zigzag."),
                 ("Groynes are made of sand.", "Groynes are fences, often wooden, across a beach."),
                 ("Managed retreat means building higher sea walls.", "It means letting low land flood in a planned way."),
                 ("Swash is water flowing back down the beach.", "Swash goes up the beach; backwash comes back down."),
                 ("The Holderness coast is made of very hard granite.", "It is soft boulder clay, which erodes fast.")],
                "coasts", "physical-geography")


def glaciation():
    return unit("Y", "understand key processes in physical geography relating to glaciation", "glaciation", "Glaciation", "Glaciation",
                "How glaciers form, move, erode and deposit, the landforms they leave behind such as corries, arêtes and U-shaped valleys, and the UK in the last ice age.",
                "ice ages, how glaciers form and move, plucking and abrasion, corries, arêtes, U-shaped valleys, moraines, drumlins and glaciated UK landscapes",
                "Shaped by ice", "During ice ages, glaciers carved deep valleys and sharp ridges in upland Britain and dropped huge amounts of rock.",
                "<p>A glacier is a large mass of ice that moves slowly downhill. In the last ice age, which ended about 12,000 years ago, ice covered much of the UK as far south as the Midlands. Glaciers erode by plucking, pulling out pieces of rock, and abrasion, scraping the rock with stones frozen in the ice.</p>"
                "<p>Glacial erosion creates corries (armchair-shaped hollows), arêtes (knife-edge ridges between corries), pyramidal peaks and U-shaped valleys. When the ice melts, it drops rock and clay called till, forming moraines and drumlins. These landforms are found in the Lake District, Snowdonia and the Scottish Highlands.</p>",
                [("How is a U-shaped valley formed?", ["A glacier flows down a V-shaped river valley.", "It erodes the sides and floor, making the valley wide, deep and steep-sided."], "Glacial erosion widens and deepens a river valley"),
                 ("What is the difference between plucking and abrasion?", ["Plucking pulls loose rock away as ice freezes onto it.", "Abrasion scrapes the rock like sandpaper."], "Plucking pulls; abrasion scrapes")],
                ["Thinking glaciers move fast. Most move only a few metres a year.",
                 "Thinking U-shaped valleys are made by rivers. Rivers make V-shaped valleys; glaciers make U-shaped ones.",
                 "Thinking ice ages ended millions of years ago. The last one ended only about 12,000 years ago."],
                [("What is a tarn?", "A small lake that fills a corrie after the ice has melted, such as Red Tarn in the Lake District."),
                 ("What is a ribbon lake?", "A long, narrow lake in the floor of a U-shaped valley, such as Windermere."),
                 ("What is an erratic?", "A boulder carried by a glacier and dropped far from where it came from, often a different rock from the land around it.")],
                [FEATURE("Landforms", [
                    ("a corrie", "an armchair-shaped hollow high on a mountain"), ("an arête", "a knife-edge ridge between two corries"),
                    ("a pyramidal peak", "a sharp peak where three corries meet"), ("a U-shaped valley", "a wide, steep-sided valley carved by ice"),
                    ("a hanging valley", "a side valley left high above the main valley"), ("a ribbon lake", "a long, narrow lake in a valley floor"),
                    ("a tarn", "a small lake in a corrie"), ("a truncated spur", "a cliff left where ice cut off a ridge"),
                    ("a moraine", "a ridge of rock and clay dropped by ice"), ("a drumlin", "an egg-shaped hill of glacial till"),
                    ("an erratic", "a boulder dropped far from its source"), ("a roche moutonnée", "a rock smooth on one side and jagged on the other")]),
                 TERM("Words", [
                     ("glacier", "a large mass of moving ice"), ("ice age", "a long cold period when ice spreads"),
                     ("plucking", "ice pulling away pieces of rock"), ("abrasion", "rocks in ice scraping the ground"),
                     ("freeze-thaw", "water freezing in cracks and breaking rock"), ("till", "unsorted rock and clay dropped by ice"),
                     ("terminal moraine", "a ridge marking the furthest point of a glacier"), ("lateral moraine", "a ridge along the side of a glacier"),
                     ("snout", "the end of a glacier"), ("crevasse", "a deep crack in a glacier"),
                     ("meltwater", "water from melting ice"), ("ice sheet", "ice covering a huge area of land")]),
                 FEATURE("Glaciated places", [
                     ("Striding Edge", "an arête on Helvellyn in the Lake District"), ("Red Tarn", "a corrie lake below Helvellyn"),
                     ("Windermere", "the largest ribbon lake in England"), ("Glen Coe", "a famous glaciated valley in Scotland"),
                     ("Cwm Idwal", "a corrie in Snowdonia"), ("the Matterhorn", "a pyramidal peak in the Alps"),
                     ("Antarctica", "a continent covered by an ice sheet"), ("Greenland", "an island with a huge ice sheet")])],
                ["A glacier is a large mass of moving ice.",
                 "The last ice age ended about 12,000 years ago.",
                 "Glaciers erode by plucking and abrasion.",
                 "A corrie is an armchair-shaped hollow.",
                 "An arête is a knife-edge ridge.",
                 "Glaciers carve U-shaped valleys.",
                 "Moraines are made of material dropped by ice.",
                 "Windermere is a ribbon lake.",
                 "Striding Edge is an arête."],
                [("Rivers carve U-shaped valleys.", "Glaciers carve U-shaped valleys; rivers carve V-shaped ones."),
                 ("Glaciers move very fast, at many kilometres a day.", "Most move only a few metres a year."),
                 ("The last ice age ended a million years ago.", "It ended about 12,000 years ago."),
                 ("A drumlin is a knife-edge ridge.", "A drumlin is an egg-shaped hill; an arête is a ridge."),
                 ("A tarn is a mountain peak.", "A tarn is a small lake in a corrie."),
                 ("Plucking is ice scraping rock like sandpaper.", "That is abrasion; plucking pulls rock away."),
                 ("Ice never covered any of the UK.", "Ice covered much of the UK in the last ice age."),
                 ("A terminal moraine forms along the side of a glacier.", "That is a lateral moraine; terminal moraine marks the end.")],
                "glaciation", "physical-geography")


def tectonics():
    return unit("Y", "understand key processes in physical geography relating to geological timescales and plate tectonics", "plate-tectonics", "Plate Tectonics", "Plate tectonics",
                "The structure of the Earth, why plates move, the types of plate boundary, how volcanoes and earthquakes happen, why people live in danger zones, and how risks are reduced.",
                "the Earth's structure, convection currents, constructive, destructive and conservative boundaries, hazards, and prediction, protection and planning",
                "Plates on the move", "The Earth's plates move a few centimetres a year. Where they meet, earthquakes and volcanoes create hazards.",
                "<p>The Earth's crust is broken into tectonic plates that float on the mantle. Heat from the core causes convection currents in the mantle, and gravity pulls plates down at subduction zones, moving them a few centimetres a year. Oceanic crust is thinner and denser; continental crust is thicker and lighter.</p>"
                "<p>At constructive boundaries, plates move apart and magma rises, forming gentle shield volcanoes. At destructive boundaries, an oceanic plate sinks under another plate, causing explosive volcanoes and strong earthquakes. At conservative boundaries, plates slide past each other, causing earthquakes but no volcanoes. People reduce risk by monitoring, building earthquake-proof buildings and planning evacuations.</p>",
                [("Why are there no volcanoes at conservative boundaries?", ["Plates slide past each other, so no crust is destroyed or created.", "No magma is produced to rise to the surface."], "No magma is formed there"),
                 ("Why do people live near volcanoes?", ["Volcanic soil is very fertile for farming.", "Volcanoes bring tourism and geothermal energy."], "Fertile soil, jobs and energy")],
                ["Thinking plates float on a sea of liquid lava. The mantle is mostly solid but flows very slowly.",
                 "Thinking earthquakes can be predicted exactly. Scientists can say where they are likely, but not exactly when.",
                 "Thinking the strongest earthquakes always cause the most deaths. Building quality, wealth and preparation matter a lot."],
                [("What is subduction?", "When a denser oceanic plate sinks beneath another plate into the mantle, where it melts."),
                 ("What is the Mid-Atlantic Ridge?", "A constructive boundary under the Atlantic Ocean, where the North American and Eurasian plates move apart. Iceland sits on it."),
                 ("How can buildings resist earthquakes?", "With deep foundations, steel frames, cross-bracing and rubber shock absorbers that let the building sway without collapsing.")],
                [FEATURE("Plate boundaries", [
                    ("a constructive boundary", "where two plates move apart"), ("a destructive boundary", "where an oceanic plate sinks under another"),
                    ("a conservative boundary", "where two plates slide past each other"), ("a collision zone", "where two continental plates push together"),
                    ("the Mid-Atlantic Ridge", "a boundary where the Atlantic is widening"), ("the San Andreas Fault", "a boundary in California where plates slide past"),
                    ("the Himalayas", "mountains formed where India meets Asia"), ("the Andes", "mountains above a subduction zone in South America"),
                    ("Iceland", "an island on a constructive boundary"), ("Japan", "a country above several destructive boundaries")]),
                 TERM("Words", [
                     ("tectonic plate", "a large slab of the Earth's crust"), ("convection current", "the slow circulation of heat in the mantle"),
                     ("oceanic crust", "thin, dense crust under the oceans"), ("continental crust", "thick, lighter crust under land"),
                     ("subduction", "one plate sinking under another"), ("shield volcano", "a wide, gentle volcano with runny lava"),
                     ("composite volcano", "a steep, explosive volcano of ash and lava layers"), ("pyroclastic flow", "a fast cloud of hot gas and ash"),
                     ("hazard", "a natural event that threatens people"), ("magnitude", "the strength of an earthquake"),
                     ("monitoring", "watching for signs of a coming eruption"), ("evacuation", "moving people away from danger")]),
                 FEATURE("Events", [
                     ("Nepal, 2015", "an earthquake in a collision zone that killed about 9,000"), ("Japan, 2011", "an earthquake and tsunami that hit a nuclear plant"),
                     ("Haiti, 2010", "an earthquake that destroyed much of Port-au-Prince"), ("Indian Ocean, 2004", "a tsunami that struck many countries"),
                     ("Iceland, 2010", "an eruption whose ash closed European airspace"), ("Mount St Helens, 1980", "a sideways blast in the USA"),
                     ("Christchurch, 2011", "an earthquake that damaged a New Zealand city"), ("Montserrat, 1997", "an eruption that buried a Caribbean island's capital")])],
                ["Tectonic plates move a few centimetres a year.",
                 "Oceanic crust is denser than continental crust.",
                 "Plates move apart at constructive boundaries.",
                 "Subduction happens at destructive boundaries.",
                 "Conservative boundaries cause earthquakes but not volcanoes.",
                 "Iceland lies on the Mid-Atlantic Ridge.",
                 "Volcanic soil is often fertile.",
                 "Earthquake-proof buildings can save lives.",
                 "The Himalayas formed where two continental plates meet."],
                [("Plates move several kilometres a year.", "They move a few centimetres a year."),
                 ("Continental crust is denser than oceanic crust.", "Oceanic crust is denser."),
                 ("Conservative boundaries create many volcanoes.", "They cause earthquakes but no volcanoes."),
                 ("Scientists can predict the exact time of earthquakes.", "They cannot predict the exact time."),
                 ("Shield volcanoes are steep and very explosive.", "Shield volcanoes are gentle; composite volcanoes are explosive."),
                 ("Iceland is on a destructive boundary.", "Iceland is on a constructive boundary."),
                 ("The mantle is a thin rocky skin.", "The crust is thin; the mantle is thick."),
                 ("People never choose to live near volcanoes.", "Many do, for fertile soil, jobs and energy.")],
                "plate tectonics", "physical-geography")


def pop_calc(R):
    k = R.randint(0, 2)
    if k == 0:
        b, d = R.randint(8, 40), R.randint(5, 20)
        if b == d:
            return None
        n = b - d
        return it("A country has a birth rate of %d per 1,000 and a death rate of %d per 1,000. What is its natural increase?" % (b, d), "%d per 1,000" % n,
                  ["%d per 1,000" % x for x in (b + d, d - b, n + 10)], "Natural increase = birth rate − death rate = %d − %d = %d per 1,000." % (b, d, n))
    if k == 1:
        p, a = R.choice([(500000, 250), (1200000, 400), (2000000, 500), (90000, 30), (300000, 600), (4500000, 900)])
        dd = p // a
        return it("A region has %s people living in %s km². What is its population density?" % ("{:,}".format(p), "{:,}".format(a)), "{:,} people per km²".format(dd),
                  ["{:,} people per km²".format(x) for x in (dd * 10, max(dd // 10, 1), p * a // 1000000)], "Density = population ÷ area = %s ÷ %s = %s people per km²." % ("{:,}".format(p), "{:,}".format(a), "{:,}".format(dd)))
    pairs = [("war or persecution", "a push factor"), ("better-paid jobs abroad", "a pull factor"), ("drought and crop failure", "a push factor"),
             ("good schools and hospitals", "a pull factor"), ("unemployment at home", "a push factor"), ("family already living there", "a pull factor"),
             ("a safe, peaceful country", "a pull factor"), ("natural disasters", "a push factor")]
    x, a = R.choice(pairs)
    w = ["a push factor", "a pull factor", "a natural increase", "a birth rate"]
    w.remove(a)
    return it("For a migrant, is %s a push factor or a pull factor?" % x, a, w, "%s is %s: it %s." % (x[:1].upper() + x[1:], a, "makes people want to leave" if "push" in a else "attracts people to a new place"))


def population():
    return unit("U", "understand how human and physical processes interact: population and urbanisation", "population-and-urbanisation", "Population and Urbanisation", "Population",
                "How the world's population has grown, birth and death rates, population density, migration and its push and pull factors, and the growth of cities and megacities.",
                "population growth, birth and death rates, the demographic transition, population density, migration, urbanisation and megacities",
                "More people, more cities", "The world's population passed 8 billion in 2022, and over half of all people now live in towns and cities.",
                "<p>The world's population grew slowly for thousands of years, then very fast after about 1800 as death rates fell thanks to better food, clean water and medicine. It passed 8 billion in 2022. Population change depends on births, deaths and migration. Population density is the number of people per square kilometre.</p>"
                "<p>Migration is moving to live somewhere else. Push factors make people leave, such as war or poverty; pull factors attract them, such as jobs or safety. Urbanisation is the growth in the share of people living in towns and cities. In 1950, under a third of people lived in urban areas; now over half do. Cities with over 10 million people are called megacities.</p>",
                [("Why did the world's population grow so fast after 1800?", ["Better food, clean water and medicine meant fewer people died young.", "Birth rates stayed high for a while, so the population grew quickly."], "Death rates fell while birth rates stayed high"),
                 ("Why do people move from the countryside to cities?", ["Cities have more jobs, schools and hospitals (pull).", "In rural areas there may be few jobs or poor harvests (push)."], "For better opportunities in cities")],
                ["Mixing up population size and density. Density is people per square kilometre.",
                 "Thinking all migrants are refugees. Most people migrate for work, study or family.",
                 "Thinking urbanisation means cities are built in the countryside. It means a growing share of people live in urban areas."],
                [("What is natural increase?", "The birth rate minus the death rate. It does not include migration."),
                 ("What is a population pyramid?", "A bar chart showing the numbers of males and females in each age group. Its shape tells us about birth rates and life expectancy."),
                 ("What is the largest city in the world?", "By most measures, Tokyo is the largest urban area, with around 37 million people.")],
                [TERM("Words", [
                    ("birth rate", "the number of births per 1,000 people per year"), ("death rate", "the number of deaths per 1,000 people per year"),
                    ("natural increase", "birth rate minus death rate"), ("population density", "the number of people per square kilometre"),
                    ("migration", "moving to live in another place"), ("emigrant", "a person who leaves a country to live elsewhere"),
                    ("immigrant", "a person who moves into a country to live"), ("refugee", "a person forced to flee danger"),
                    ("urbanisation", "a growing share of people living in towns"), ("megacity", "a city with over 10 million people"),
                    ("life expectancy", "how long people are expected to live on average"), ("population pyramid", "a chart of population by age and sex")]),
                 FEATURE("Places", [
                     ("Tokyo", "the largest urban area in the world"), ("Delhi", "a megacity that is growing very fast in India"),
                     ("Lagos", "a fast-growing megacity in Nigeria"), ("São Paulo", "the largest city in South America"),
                     ("Mumbai", "an Indian megacity with a famous informal settlement"), ("Shanghai", "China's largest city by population"),
                     ("Monaco", "the most densely populated country in the world"), ("Mongolia", "one of the least densely populated countries"),
                     ("Japan", "a country with an ageing, shrinking population"), ("Niger", "a country with one of the highest birth rates")]),
                 TERM("Inside cities", [
                     ("CBD", "the central business district of offices and shops"), ("inner city", "older housing and industry near the centre"),
                     ("suburbs", "newer housing areas on the edge of a city"), ("rural-urban fringe", "the zone where city meets countryside"),
                     ("brownfield site", "land that has been built on before"), ("greenfield site", "land that has never been built on"),
                     ("regeneration", "improving a run-down urban area"), ("gentrification", "richer people moving into a poorer area"),
                     ("counter-urbanisation", "people moving from cities to the countryside"), ("commuter", "a person who travels to work each day"),
                     ("informal settlement", "homes built without planning permission"), ("suburbanisation", "cities spreading outwards into suburbs")])],
                ["The world's population passed 8 billion in 2022.",
                 "Death rates fell because of better food, water and medicine.",
                 "Natural increase is birth rate minus death rate.",
                 "Population density is people per square kilometre.",
                 "War is a push factor for migrants.",
                 "Jobs can be a pull factor for migrants.",
                 "Over half the world's people live in urban areas.",
                 "A megacity has over 10 million people.",
                 "Japan has an ageing population."],
                [("The world's population has always grown quickly.", "It grew slowly until about 1800."),
                 ("Natural increase includes migration.", "It is only birth rate minus death rate."),
                 ("Population density is the total number of people.", "It is people per square kilometre."),
                 ("Good jobs abroad are a push factor.", "Good jobs abroad are a pull factor."),
                 ("Most people in the world live in villages.", "Over half live in towns and cities."),
                 ("A megacity has over 1,000 people.", "A megacity has over 10 million people."),
                 ("All migrants are refugees.", "Most migrate for work, study or family."),
                 ("An emigrant moves into a country.", "An emigrant leaves; an immigrant moves in.")],
                "population and urbanisation", "human-geography", calc=pop_calc)


def asia():
    return unit("P", "understand geographical similarities, differences and links between places through the study of human and physical geography of a region within Asia", "the-geography-of-asia",
                "The Geography of Asia", "Asia",
                "The physical and human geography of Asia: its size and regions, the Himalayas, great rivers and monsoon climate, its giant countries China and India, and its fast-changing economies.",
                "Asia's regions and countries, the Himalayas, the Ganges and Yangtze, the monsoon, China and India, megacities and economic growth",
                "The largest continent", "Asia is the largest continent, with about 60% of the world's people, the highest mountains and some of the fastest-growing economies.",
                "<p>Asia is the largest continent by area and population. It stretches from Turkey and the Middle East to Japan, and from the Arctic coast of Russia to the islands of Indonesia. It has the Himalayas, with Mount Everest, the world's highest point, and the Dead Sea, its lowest point on land. Great rivers include the Yangtze, the Ganges and the Mekong.</p>"
                "<p>South Asia has a monsoon climate: a long dry season, then heavy rains from about June to September brought by winds from the Indian Ocean. China and India each have over 1.4 billion people. Many Asian countries, such as China, South Korea and India, have grown rapidly through manufacturing, technology and services, and cities such as Shanghai and Mumbai have grown into megacities.</p>",
                [("Why is the monsoon so important in India?", ["Most of India's rain falls in the monsoon months.", "Farmers depend on it to grow crops such as rice."], "It brings the rain farmers need"),
                 ("Why are many of Asia's people found along rivers and coasts?", ["Rivers give water and fertile soil for farming.", "Coasts and rivers are good for trade and transport."], "Water, fertile land and trade")],
                ["Thinking Asia is one region. It has very different regions, from Siberia to the tropics.",
                 "Thinking the monsoon means rain all year. It is a seasonal change in wind and rain.",
                 "Thinking China and India are both small economies. They are among the largest in the world."],
                [("Which two countries have the most people?", "India and China, each with over 1.4 billion people. India overtook China in 2023."),
                 ("What is the Three Gorges Dam?", "The world's largest hydroelectric power station, on the Yangtze River in China. It also controls floods but forced over a million people to move."),
                 ("Which is the largest country in Asia?", "Russia, most of whose land is in Asia. China is the largest country entirely in Asia.")],
                [FEATURE("Physical features", [
                    ("the Himalayas", "the highest mountain range in the world"), ("Mount Everest", "the world's highest point"),
                    ("the Dead Sea", "the lowest point on land"), ("the Yangtze", "the longest river in Asia"),
                    ("the Ganges", "a holy river flowing into the Bay of Bengal"), ("the Gobi", "a cold desert in Mongolia and China"),
                    ("Siberia", "a huge, cold region of Russia"), ("Lake Baikal", "the deepest lake in the world"),
                    ("the Mekong", "a river that flows through six countries"), ("the Tibetan Plateau", "a high, flat area called the roof of the world")]),
                 FEATURE("Countries and cities", [
                     ("China", "the country with Beijing as its capital"), ("India", "the country with the most people"),
                     ("Japan", "an island country with Tokyo as its capital"), ("Indonesia", "a country of over 17,000 islands"),
                     ("Bangladesh", "a low-lying country on the Ganges delta"), ("South Korea", "a country famous for electronics and cars"),
                     ("Saudi Arabia", "a desert country rich in oil"), ("Singapore", "a small, wealthy city-state"),
                     ("Shanghai", "China's busiest port and biggest city"), ("Mumbai", "India's financial capital")]),
                 TERM("Words", [
                     ("monsoon", "a seasonal wind bringing heavy rain"), ("delta", "low land where a river splits before the sea"),
                     ("plateau", "a high, flat area of land"), ("terraces", "steps cut into hillsides for farming"),
                     ("paddy field", "a flooded field for growing rice"), ("cyclone", "a powerful tropical storm"),
                     ("industrialisation", "growth of factories and industry"), ("newly industrialised country", "a country whose industry has grown fast recently"),
                     ("special economic zone", "an area with special rules to attract business"), ("rural-urban migration", "moving from countryside to city"),
                     ("hydroelectric power", "electricity made by flowing water"), ("Silk Road", "ancient trade routes across Asia")])],
                ["Asia is the largest continent.",
                 "Mount Everest is in the Himalayas.",
                 "The Yangtze is the longest river in Asia.",
                 "The monsoon brings heavy seasonal rain to South Asia.",
                 "India and China each have over 1.4 billion people.",
                 "The Dead Sea is the lowest point on land.",
                 "Rice is often grown in paddy fields.",
                 "Lake Baikal is the deepest lake in the world.",
                 "Indonesia is made up of thousands of islands."],
                [("Asia is the smallest continent.", "Asia is the largest continent."),
                 ("The monsoon brings rain every day of the year.", "It is a seasonal change, with a wet and dry season."),
                 ("The Ganges is the longest river in Asia.", "The Yangtze is the longest."),
                 ("Mount Everest is in the Alps.", "Mount Everest is in the Himalayas."),
                 ("China and India have small populations.", "Each has over 1.4 billion people."),
                 ("The Gobi is a hot rainforest.", "The Gobi is a cold desert."),
                 ("Japan is a landlocked country.", "Japan is made up of islands."),
                 ("The Dead Sea is the highest lake in the world.", "It is the lowest point on land.")],
                "Asia", "locational-knowledge")
