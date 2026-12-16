# -*- coding: utf-8 -*-
"""Year 5 geography (KS2): the Americas, biomes and climate zones, mountains, latitude, longitude and time zones."""
from tx_own import it
from uk_ss_common import TERM, FEATURE, unit


def UNITS():
    return [u() for u in (americas, biomes, mountains, latlong)]


def americas():
    return unit("L", "locate the world's countries, using maps to focus on North and South America", "north-and-south-america", "North and South America", "The Americas",
                "The countries and capitals of North and South America, great physical features such as the Rockies, the Andes and the Amazon, and some facts about the two continents.",
                "countries and capitals of the Americas, the Rockies, the Andes, the Amazon, the Great Lakes, deserts and record-breaking features",
                "Two continents, from ice to rainforest", "North and South America stretch from the Arctic to near Antarctica, with mountains, rainforests, deserts and great rivers.",
                "<p>North America includes Canada, the United States, Mexico, the countries of Central America and the islands of the Caribbean. South America has 12 independent countries, the largest of which is Brazil. The two continents are joined by the narrow Isthmus of Panama, cut by the Panama Canal.</p>"
                "<p>The Rocky Mountains run down western North America, and the Andes, the longest mountain range on land, run down the west of South America. The Amazon rainforest covers much of northern South America. The Great Lakes lie between Canada and the USA, and the Atacama in Chile is one of the driest places on Earth.</p>",
                [("Which ocean is to the west of South America?", ["The Andes run along the west coast of South America.", "Beyond that coast is the largest ocean."], "The Pacific Ocean"),
                 ("Why does Brazil have so much rainforest?", ["Much of Brazil is near the equator.", "It is hot and wet all year, perfect for rainforest."], "It lies near the equator")],
                ["Thinking the capital of the USA is New York. It is Washington, D.C.",
                 "Thinking the capital of Brazil is Rio de Janeiro. It is Brasília.",
                 "Thinking Central America is a separate continent. It is part of North America."],
                [("What is the highest mountain in the Americas?", "Aconcagua in Argentina, at about 6,960 m. The highest in North America is Denali in Alaska."),
                 ("What is the largest of the Great Lakes?", "Lake Superior, the largest freshwater lake in the world by area."),
                 ("Why was the Panama Canal built?", "To let ships sail between the Atlantic and Pacific Oceans without going all the way around South America. It opened in 1914.")],
                [FEATURE("Countries and capitals", [
                    ("Ottawa", "the capital of Canada"), ("Washington, D.C", "the capital of the United States"),
                    ("Mexico City", "the capital of Mexico"), ("Brasília", "the capital of Brazil"),
                    ("Buenos Aires", "the capital of Argentina"), ("Lima", "the capital of Peru"),
                    ("Santiago", "the capital of Chile"), ("Bogotá", "the capital of Colombia"),
                    ("Havana", "the capital of Cuba"), ("Kingston", "the capital of Jamaica"),
                    ("Caracas", "the capital of Venezuela"), ("Quito", "the capital of Ecuador")]),
                 FEATURE("Physical features", [
                     ("the Rocky Mountains", "a long mountain range in western North America"), ("the Andes", "the longest mountain range on land"),
                     ("the Amazon rainforest", "the largest tropical rainforest in the world"), ("the Great Lakes", "five huge lakes between Canada and the USA"),
                     ("the Grand Canyon", "a deep gorge cut by the Colorado River"), ("the Atacama Desert", "one of the driest places on Earth"),
                     ("the Panama Canal", "a waterway joining the Atlantic and Pacific"), ("Lake Titicaca", "a high lake between Peru and Bolivia"),
                     ("Niagara Falls", "waterfalls on the border of Canada and the USA"), ("Patagonia", "a windy region in the far south of South America")]),
                 TERM("Words", [
                     ("North America", "the continent with Canada, the USA and Mexico"), ("South America", "the continent with Brazil and Argentina"),
                     ("Central America", "the narrow land between Mexico and Colombia"), ("the Caribbean", "the sea and islands east of Central America"),
                     ("isthmus", "a narrow strip of land joining two larger areas"), ("rainforest", "a thick forest with heavy rain all year"),
                     ("desert", "a place with very little rain"), ("canyon", "a deep valley with steep sides"),
                     ("prairie", "a wide area of flat grassland"), ("glacier", "a slow-moving river of ice"),
                     ("hemisphere", "half of the Earth"), ("tropics", "the hot area around the equator")])],
                ["Ottawa is the capital of Canada.",
                 "Brasília is the capital of Brazil.",
                 "The Andes run down the west of South America.",
                 "The Amazon rainforest is in South America.",
                 "The Great Lakes are between Canada and the USA.",
                 "The Panama Canal joins the Atlantic and Pacific Oceans.",
                 "The Grand Canyon was cut by the Colorado River.",
                 "The Atacama is one of the driest places on Earth.",
                 "Central America is part of North America."],
                [("New York is the capital of the USA.", "Washington, D.C. is the capital."),
                 ("Rio de Janeiro is the capital of Brazil.", "Brasília is the capital."),
                 ("The Andes are in North America.", "The Andes are in South America."),
                 ("The Amazon rainforest is in Canada.", "It is mainly in Brazil, in South America."),
                 ("The Atacama is one of the wettest places on Earth.", "It is one of the driest."),
                 ("Toronto is the capital of Canada.", "Ottawa is the capital of Canada."),
                 ("The Panama Canal joins the Atlantic and Indian Oceans.", "It joins the Atlantic and Pacific."),
                 ("Mexico is in South America.", "Mexico is in North America.")],
                "North and South America", "locational-knowledge")


def biomes():
    return unit("Y", "describe and understand key aspects of physical geography, including climate zones, biomes and vegetation belts", "biomes-and-climate-zones", "Biomes and Climate Zones", "Biomes",
                "The world's climate zones and biomes, from tropical rainforest and desert to tundra, where they are found, and how plants and animals are adapted to them.",
                "climate zones, the equator and tropics, rainforest, desert, savanna, grassland, temperate forest, taiga, tundra and polar regions",
                "Climate shapes life", "A biome is a large area with a similar climate, plants and animals. Climate depends a lot on distance from the equator.",
                "<p>Places near the equator get strong sunlight all year, so they are hot. Places near the poles get weak sunlight, so they are cold. This helps to create the world's climate zones. Other things matter too, such as height, distance from the sea and winds.</p>"
                "<p>A biome is a large region with a similar climate, plants and animals. Tropical rainforests grow near the equator, where it is hot and wet all year. Deserts get very little rain. Savannas are hot grasslands with a wet and a dry season. Further from the equator are temperate forests, then the cold taiga forests and the treeless tundra.</p>",
                [("Why is it hot at the equator?", ["The Sun is high in the sky there all year.", "Its rays are concentrated on a smaller area."], "The sunlight is most direct"),
                 ("Why do cacti have spines instead of leaves?", ["Spines lose much less water than leaves.", "Spines also protect the cactus from animals."], "To save water in the dry desert")],
                ["Thinking all deserts are hot. Antarctica and the Gobi have cold deserts.",
                 "Mixing up weather and climate. Weather is day to day; climate is the average over many years.",
                 "Thinking the UK has a tropical climate. The UK has a temperate climate."],
                [("What is the difference between weather and climate?", "Weather is the conditions on a particular day. Climate is the usual pattern of weather in a place over at least 30 years."),
                 ("What climate does the UK have?", "A temperate maritime climate: mild, wet winters and warm summers, with rain all year."),
                 ("What is the tundra?", "A cold, treeless biome near the Arctic, where the ground below the surface stays frozen all year (permafrost).")],
                [FEATURE("Biomes", [
                    ("tropical rainforest", "a hot, wet biome with tall trees all year"), ("hot desert", "a biome with very little rain and hot days"),
                    ("savanna", "a hot grassland with a wet and dry season"), ("temperate grassland", "a grassland with warm summers and cold winters"),
                    ("temperate deciduous forest", "a forest where trees drop their leaves in autumn"), ("taiga", "a cold forest of conifer trees"),
                    ("tundra", "a cold treeless biome with frozen ground"), ("polar", "the icy biome at the North and South Poles"),
                    ("Mediterranean", "a biome with hot, dry summers and mild, wet winters"), ("coral reef", "a warm shallow-sea biome built by tiny animals")]),
                 FEATURE("Lines of latitude", [
                     ("the equator", "the imaginary line around the middle of the Earth"), ("the Tropic of Cancer", "the line of latitude about 23° north"),
                     ("the Tropic of Capricorn", "the line of latitude about 23° south"), ("the Arctic Circle", "the line of latitude about 66° north"),
                     ("the Antarctic Circle", "the line of latitude about 66° south"), ("the North Pole", "the point at 90° north"),
                     ("the South Pole", "the point at 90° south"), ("the tropics", "the zone between the two tropic lines")]),
                 FEATURE("Adaptations", [
                     ("a cactus", "stores water in a thick, swollen stem"), ("a camel", "can go for days without drinking"),
                     ("a polar bear", "has thick fur and fat to stay warm"), ("an Arctic fox", "has white fur in winter for camouflage"),
                     ("a fir tree", "has thin needles that shed snow"), ("a sloth", "hangs in rainforest trees and moves slowly"),
                     ("a giraffe", "reaches leaves high on savanna trees"), ("a rainforest leaf", "has a drip tip so rain runs off"),
                     ("a fennec fox", "loses heat through its very large ears"), ("a penguin", "huddles in groups to keep warm")])],
                ["It is hot at the equator because the sunlight is most direct.",
                 "Tropical rainforests are hot and wet all year.",
                 "Deserts get very little rain.",
                 "Some deserts are cold.",
                 "Savannas have a wet season and a dry season.",
                 "The taiga is a forest of conifer trees.",
                 "The tundra has frozen ground.",
                 "The UK has a temperate climate.",
                 "Climate is the usual weather over many years."],
                [("All deserts are hot.", "Some deserts, such as Antarctica, are cold."),
                 ("Tropical rainforests grow near the poles.", "They grow near the equator."),
                 ("Weather and climate mean exactly the same thing.", "Weather is day to day; climate is the long-term pattern."),
                 ("The tundra is covered in tall trees.", "The tundra is treeless."),
                 ("The UK has a tropical climate.", "The UK has a temperate climate."),
                 ("The equator runs through the North Pole.", "The equator runs around the middle of the Earth."),
                 ("Savannas are cold forests.", "Savannas are hot grasslands."),
                 ("The Tropic of Cancer is south of the equator.", "It is about 23° north of the equator.")],
                "biomes and climate zones", "physical-geography")


def mountains():
    return unit("Y", "describe and understand key aspects of physical geography, including mountains", "mountains", "Mountains", "Mountains",
                "How mountains form, the highest mountains on each continent, how the climate changes as you climb, and how people live and work in mountain areas.",
                "fold, block and volcanic mountains, famous peaks, the tree line and snow line, mountain weather and people in mountains",
                "Higher means colder", "Mountains form when plates push together or volcanoes erupt. The higher you go, the colder it gets.",
                "<p>A mountain is land that rises steeply to a peak, usually over 600 m high. Most great mountain ranges, such as the Himalayas, the Alps and the Andes, are fold mountains, pushed up where tectonic plates collide. Others are volcanic mountains, built up by eruptions, such as Mount Fuji and Kilimanjaro.</p>"
                "<p>The air gets colder as you climb, by about 6 °C for every 1,000 m. So high mountains can have snow even near the equator. Above the tree line it is too cold for trees, and above the snow line there is snow all year. People use mountains for farming, tourism, mining and to make electricity from fast rivers.</p>",
                [("How were the Himalayas formed?", ["The plate carrying India pushed into the plate carrying Asia.", "The rock was squeezed and folded upwards."], "By two plates colliding: they are fold mountains"),
                 ("Why is there snow on Kilimanjaro, near the equator?", ["Kilimanjaro is nearly 6,000 m high.", "The air gets colder the higher you go."], "Its summit is very high, so it is very cold")],
                ["Thinking mountains are hotter at the top because they are nearer the Sun. The air gets colder as you climb.",
                 "Thinking Ben Nevis is very high by world standards. It is 1,345 m, much lower than great peaks such as Everest.",
                 "Thinking mountains never change. They are slowly pushed up and worn down over millions of years."],
                [("What is the highest mountain in the world?", "Mount Everest in the Himalayas, on the border of Nepal and China, at about 8,849 m above sea level."),
                 ("What is the tree line?", "The height on a mountain above which it is too cold and windy for trees to grow."),
                 ("Why do people visit mountains?", "For walking, climbing, skiing and the views. Tourism brings jobs but can also cause erosion and litter.")],
                [FEATURE("Famous mountains", [
                    ("Mount Everest", "the highest mountain in the world"), ("K2", "the second highest mountain in the world"),
                    ("Kilimanjaro", "the highest mountain in Africa"), ("Aconcagua", "the highest mountain in South America"),
                    ("Denali", "the highest mountain in North America"), ("Mont Blanc", "the highest mountain in the Alps"),
                    ("Mount Kosciuszko", "the highest mountain in mainland Australia"), ("Ben Nevis", "the highest mountain in the UK"),
                    ("Mount Fuji", "a volcanic mountain that is a symbol of Japan"), ("Vinson Massif", "the highest mountain in Antarctica")]),
                 FEATURE("Mountain ranges", [
                     ("the Himalayas", "the range with the world's highest peaks"), ("the Alps", "a range across France, Switzerland, Italy and Austria"),
                     ("the Andes", "the longest range on land, in South America"), ("the Rockies", "a range in western North America"),
                     ("the Atlas Mountains", "a range in north-west Africa"), ("the Pennines", "a range called the backbone of England"),
                     ("the Cairngorms", "a range in the Scottish Highlands"), ("the Urals", "a range often used as Europe's eastern edge"),
                     ("the Pyrenees", "a range between France and Spain"), ("the Great Dividing Range", "a range along eastern Australia")]),
                 TERM("Words", [
                     ("summit", "the highest point of a mountain"), ("peak", "the pointed top of a mountain"),
                     ("range", "a line of mountains"), ("fold mountain", "a mountain pushed up where plates collide"),
                     ("volcanic mountain", "a mountain built up by eruptions"), ("tree line", "the height above which trees cannot grow"),
                     ("snow line", "the height above which snow lies all year"), ("altitude", "height above sea level"),
                     ("avalanche", "a sudden fall of snow down a slope"), ("ridge", "a long, narrow line of high ground"),
                     ("glacier", "a slow-moving river of ice"), ("pass", "a low route through mountains")])],
                ["Mount Everest is the highest mountain in the world.",
                 "The Himalayas are fold mountains.",
                 "Kilimanjaro is the highest mountain in Africa.",
                 "It gets colder as you climb a mountain.",
                 "Above the tree line it is too cold for trees.",
                 "Ben Nevis is the highest mountain in the UK.",
                 "The Andes are in South America.",
                 "Mount Fuji is a volcanic mountain.",
                 "Avalanches are sudden falls of snow."],
                [("It gets warmer as you climb a mountain.", "It gets colder, by about 6 °C every 1,000 m."),
                 ("K2 is the highest mountain in the world.", "Everest is the highest; K2 is second."),
                 ("Ben Nevis is higher than Mount Everest.", "Everest is far higher."),
                 ("The Himalayas are in South America.", "The Himalayas are in Asia."),
                 ("The Pennines are in Scotland.", "The Pennines are in northern England."),
                 ("Fold mountains are built by volcanoes.", "Fold mountains form where plates collide."),
                 ("Trees grow best at the very top of high mountains.", "Above the tree line it is too cold for trees."),
                 ("The summit is the bottom of a mountain.", "The summit is the highest point.")],
                "mountains", "physical-geography")


CITIES = [("London", 0), ("Paris", 1), ("Cairo", 2), ("Moscow", 3), ("Dubai", 4), ("Karachi", 5), ("Dhaka", 6), ("Bangkok", 7),
          ("Beijing", 8), ("Tokyo", 9), ("Brisbane", 10), ("New York", -5), ("Chicago", -6), ("Denver", -7), ("Los Angeles", -8), ("Buenos Aires", -3), ("Reykjavík", 0)]


def hm(x):
    return "%02d:00" % (x % 24)


def off(c):
    n = abs(c[1])
    return "%d hour%s %s London" % (n, "" if n == 1 else "s", "ahead of" if c[1] > 0 else "behind")


def zone_q(R):
    b = R.choice([c for c in CITIES if c[1]])
    h = R.randint(8, 14)
    if R.random() < 0.5:
        t = h + b[1]
        q = "Ignoring summer time, %s is %s. When it is %s in London, what time is it in %s?" % (b[0], off(b), hm(h), b[0])
        w = [hm(h - b[1]), hm(t + 1), hm(t - 1)]
        e = "%s is %s, so %s %s %d hours = %s." % (b[0], off(b), hm(h), "+" if b[1] > 0 else "−", abs(b[1]), hm(t))
    else:
        a = R.choice([c for c in CITIES if c[1] and c[1] != b[1]])
        d = b[1] - a[1]
        t = h + d
        q = "Ignoring summer time, %s is %s and %s is %s. When it is %s in %s, what time is it in %s?" % (a[0], off(a), b[0], off(b), hm(h), a[0], b[0])
        w = [hm(h - d), hm(t + 1), hm(t - 1)]
        e = "The difference between them is %d hour%s, so %s %s %d = %s." % (abs(d), "" if abs(d) == 1 else "s", hm(h), "+" if d > 0 else "−", abs(d), hm(t))
    if len({hm(t)} | set(w)) < 4:
        return None
    return it(q, hm(t), w, e)


def latlong_calc(R):
    k = R.randint(0, 2)
    if k == 0:
        return zone_q(R)
    if k == 1:
        h = R.choice([1, 2, 3, 4, 5, 6, 8, 9, 10, 12])
        a = h * 15
        return it("The Earth turns 360° in 24 hours. How many degrees of longitude make a time difference of %d hour%s?" % (h, "" if h == 1 else "s"), "%d°" % a,
                  ["%d°" % x for x in (h * 10, h * 24, a + 15)], "360 ÷ 24 = 15° per hour, so %d × 15 = %d°." % (h, a))
    lat = R.choice([10, 20, 35, 40, 51, 55, 60, 70])
    ns = R.choice(["north", "south"])
    a = "the %s Hemisphere" % ("Northern" if ns == "north" else "Southern")
    w = ["the %s Hemisphere" % ("Southern" if ns == "north" else "Northern"), "exactly on the equator", "at the %s Pole" % ("South" if ns == "north" else "North")]
    return it("A place is at latitude %d° %s. Where is it?" % (lat, ns), a, w, "Latitude north of the equator is in the Northern Hemisphere; south is in the Southern Hemisphere.")


def latlong():
    return unit("S", "identify the position and significance of latitude, longitude, the equator, hemispheres, the tropics, the Prime Meridian and time zones", "latitude-longitude-and-time-zones",
                "Latitude, Longitude and Time Zones", "Latitude and longitude",
                "How lines of latitude and longitude pinpoint places on Earth, the equator, hemispheres, the Prime Meridian at Greenwich, and why different places have different times.",
                "latitude and longitude, the equator and Prime Meridian, hemispheres, the tropics, time zones and working out time differences",
                "An address for every place", "Latitude says how far north or south a place is; longitude says how far east or west. Together they pinpoint any place.",
                "<p>Lines of latitude run around the Earth from east to west. They measure how far north or south a place is from the equator, which is 0°. The North Pole is 90° north. Lines of longitude run from pole to pole. They measure how far east or west a place is from the Prime Meridian, 0°, which runs through Greenwich in London.</p>"
                "<p>The equator splits the Earth into the Northern and Southern Hemispheres, and the Prime Meridian splits it into the Eastern and Western Hemispheres. Because the Earth turns, the Sun is overhead at different times in different places. The world is split into time zones, roughly one hour for every 15° of longitude.</p>",
                [("What time is it in Tokyo when it is 10:00 in London, ignoring summer time?", ["Tokyo is 9 hours ahead of London.", "10:00 + 9 hours = 19:00."], "19:00"),
                 ("Why are time zones about 15° wide?", ["The Earth turns 360° in 24 hours.", "360 ÷ 24 = 15."], "The Earth turns 15° each hour")],
                ["Mixing up latitude and longitude. Latitude lines run across (like rungs of a ladder); longitude lines run from pole to pole.",
                 "Thinking places east of London are behind London's time. Places to the east are ahead.",
                 "Forgetting that latitude needs north or south, and longitude needs east or west."],
                [("Why does the Prime Meridian go through Greenwich?", "In 1884, countries agreed to use the line through the Royal Observatory at Greenwich as 0° longitude."),
                 ("What is the International Date Line?", "A line roughly along 180° longitude. Crossing it westwards, the date moves forward one day."),
                 ("Why does the UK change its clocks?", "In summer the clocks go forward one hour, to British Summer Time, giving lighter evenings.")],
                [FEATURE("Lines and places", [
                    ("the equator", "the line of latitude at 0°"), ("the Prime Meridian", "the line of longitude at 0°"),
                    ("Greenwich", "the place in London where 0° longitude runs"), ("the North Pole", "the point at latitude 90° north"),
                    ("the Tropic of Cancer", "a line of latitude about 23° north"), ("the Antarctic Circle", "a line of latitude about 66° south"),
                    ("the International Date Line", "a line near 180° where the date changes"), ("the Northern Hemisphere", "the half of the Earth north of the equator"),
                    ("the Western Hemisphere", "the half of the Earth west of the Prime Meridian"), ("the Southern Hemisphere", "the half of the Earth south of the equator")]),
                 TERM("Words", [
                     ("latitude", "how far north or south a place is"), ("longitude", "how far east or west a place is"),
                     ("hemisphere", "half of the Earth"), ("coordinates", "the latitude and longitude of a place"),
                     ("time zone", "an area that uses the same time"), ("GMT", "the time at Greenwich, used as a base"),
                     ("British Summer Time", "UK time one hour ahead of GMT in summer"), ("degree", "the unit used to measure latitude and longitude"),
                     ("axis", "the imaginary line the Earth spins around"), ("parallel", "another name for a line of latitude"),
                     ("meridian", "another name for a line of longitude"), ("globe", "a model of the Earth")]),
                 FEATURE("Where in the world", [
                     ("Quito", "a capital city very close to the equator"), ("Svalbard", "Norwegian islands far north of the Arctic Circle"),
                     ("Singapore", "a city-state just north of the equator"), ("New Zealand", "a country among the first to see each new day"),
                     ("Fiji", "islands close to the International Date Line"), ("Accra", "a capital close to where 0° meets the equator"),
                     ("the UK", "the country where the Prime Meridian runs"), ("Australia", "a whole continent in the Southern Hemisphere")])],
                ["The equator is at 0° latitude.",
                 "The Prime Meridian runs through Greenwich.",
                 "The North Pole is at 90° north.",
                 "Lines of longitude run from pole to pole.",
                 "The equator splits the Earth into two hemispheres.",
                 "The Earth turns 15° each hour.",
                 "Places east of London are ahead of London's time.",
                 "The International Date Line is near 180° longitude.",
                 "UK clocks go forward one hour in summer."],
                [("The equator is at 90° latitude.", "The equator is at 0°; the poles are at 90°."),
                 ("The Prime Meridian runs through Paris.", "It runs through Greenwich in London."),
                 ("Lines of latitude run from pole to pole.", "Lines of longitude run from pole to pole."),
                 ("Places east of London are behind London's time.", "Places to the east are ahead."),
                 ("Each time zone is about 50° wide.", "Each is about 15° wide."),
                 ("Australia is in the Northern Hemisphere.", "Australia is in the Southern Hemisphere."),
                 ("Longitude tells you how far north a place is.", "Latitude tells you north or south; longitude east or west."),
                 ("The Earth takes a week to turn once.", "It turns once in about 24 hours.")],
                "latitude and longitude", "map-skills", calc=latlong_calc)
