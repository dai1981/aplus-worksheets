# -*- coding: utf-8 -*-
"""Year 3 geography (KS2): the UK, compass points and maps, volcanoes and earthquakes, rivers."""
from tx_own import it
from uk_ss_common import TERM, WHO, FEATURE, unit

PTS = ["north", "north-east", "east", "south-east", "south", "south-west", "west", "north-west"]


def UNITS():
    return [u() for u in (uk, compass, volcanoes)]


def uk():
    return unit("L", "name and locate the countries, cities and physical features of the United Kingdom", "countries-and-cities-of-the-uk", "Countries and Cities of the UK", "The UK",
                "The four countries of the United Kingdom, their capital cities, the seas around them, and the UK's highest mountains, longest rivers and biggest lakes.",
                "the four countries and capitals, the seas around the UK, big cities, and the highest mountains, longest rivers and largest lakes",
                "Four countries in one kingdom", "The United Kingdom is made up of England, Scotland, Wales and Northern Ireland, each with its own capital city.",
                "<p>The United Kingdom (UK) is made up of four countries: England, Scotland, Wales and Northern Ireland. England, Scotland and Wales are on the island of Great Britain. Northern Ireland is on the island of Ireland. The capital of the UK is London, which is also the capital of England.</p>"
                "<p>The UK is surrounded by water: the North Sea to the east, the Atlantic Ocean to the west, the Irish Sea between Great Britain and Ireland, and the English Channel to the south. The highest mountain is Ben Nevis in Scotland, and the longest river is the River Severn.</p>",
                [("Is Great Britain the same as the UK?", ["Great Britain is the island with England, Scotland and Wales.", "The UK also includes Northern Ireland."], "No: the UK is Great Britain plus Northern Ireland"),
                 ("Which sea would you cross to sail from Liverpool to Belfast?", ["Liverpool is on the west coast of England.", "Belfast is across the water to the west, on the island of Ireland."], "The Irish Sea")],
                ["Thinking Great Britain and the UK mean the same. The UK includes Northern Ireland as well.",
                 "Thinking the Republic of Ireland is part of the UK. Only Northern Ireland is.",
                 "Mixing up capitals: the capital of Scotland is Edinburgh, not Glasgow, even though Glasgow is bigger."],
                [("What is the capital of Wales?", "Cardiff, in the south of Wales."),
                 ("What is the highest mountain in each country?", "Ben Nevis in Scotland, Snowdon (Yr Wyddfa) in Wales, Scafell Pike in England and Slieve Donard in Northern Ireland."),
                 ("What is the largest lake in the UK?", "Lough Neagh in Northern Ireland has the largest area. Loch Ness in Scotland holds the most water.")],
                [FEATURE("Countries and capitals", [
                    ("London", "the capital of England and the UK"), ("Edinburgh", "the capital of Scotland"),
                    ("Cardiff", "the capital of Wales"), ("Belfast", "the capital of Northern Ireland"),
                    ("Glasgow", "the largest city in Scotland"), ("Birmingham", "the second largest city in the UK"),
                    ("Swansea", "a coastal city in south Wales"), ("Aberdeen", "a north-east Scottish city known for oil"),
                    ("Manchester", "a large city in north-west England"), ("Derry", "a walled city in Northern Ireland")]),
                 FEATURE("Mountains, rivers, lakes and seas", [
                     ("Ben Nevis", "the highest mountain in the UK"), ("Snowdon", "the highest mountain in Wales"),
                     ("Scafell Pike", "the highest mountain in England"), ("the River Severn", "the longest river in the UK"),
                     ("the River Thames", "the river that flows through London"), ("Lough Neagh", "the largest lake in the UK by area"),
                     ("Loch Ness", "a deep Scottish lake famous for a monster story"), ("the North Sea", "the sea to the east of Great Britain"),
                     ("the Irish Sea", "the sea between Great Britain and Ireland"), ("the English Channel", "the sea between England and France")]),
                 TERM("Words", [
                     ("United Kingdom", "England, Scotland, Wales and Northern Ireland"), ("Great Britain", "the island of England, Scotland and Wales"),
                     ("capital city", "the city where a country's government meets"), ("island", "land with water all around it"),
                     ("coast", "where the land meets the sea"), ("border", "a line between two countries"),
                     ("county", "an area of a country with its own council"), ("city", "a large and important town"),
                     ("peninsula", "land almost surrounded by water"), ("ocean", "a very large area of salt water"),
                     ("continent", "one of the seven large areas of land"), ("British Isles", "Great Britain, Ireland and the small islands nearby")])],
                ["The UK is made up of four countries.",
                 "Edinburgh is the capital of Scotland.",
                 "Cardiff is the capital of Wales.",
                 "Belfast is the capital of Northern Ireland.",
                 "Ben Nevis is the highest mountain in the UK.",
                 "The River Severn is the longest river in the UK.",
                 "The North Sea is to the east of Great Britain.",
                 "Northern Ireland is on the island of Ireland.",
                 "London is the capital of the UK."],
                [("Great Britain includes Northern Ireland.", "Great Britain is England, Scotland and Wales; the UK adds Northern Ireland."),
                 ("Glasgow is the capital of Scotland.", "Edinburgh is the capital; Glasgow is the largest city."),
                 ("Snowdon is the highest mountain in the UK.", "Ben Nevis is the highest; Snowdon is the highest in Wales."),
                 ("The River Thames is the longest river in the UK.", "The River Severn is the longest."),
                 ("The Republic of Ireland is part of the UK.", "Only Northern Ireland is part of the UK."),
                 ("The English Channel is between Scotland and Norway.", "It is between England and France."),
                 ("Cardiff is the capital of Northern Ireland.", "Cardiff is the capital of Wales; Belfast is the capital of Northern Ireland."),
                 ("The UK is made up of six countries.", "It is made up of four countries.")],
                "the United Kingdom", "locational-knowledge")


def compass_calc(R):
    k = R.randint(0, 3)
    if k == 0:
        i = R.randrange(8)
        a = PTS[(i + 4) % 8]
        w = [PTS[(i + d) % 8] for d in (2, 6, 3)]
        return it("What is the opposite direction to %s?" % PTS[i], a, w, "The opposite of %s is %s, halfway round the compass." % (PTS[i], a))
    if k == 1:
        i = R.randrange(8)
        turn = R.choice([(2, "a quarter turn clockwise"), (6, "a quarter turn anticlockwise"), (4, "a half turn"), (1, "an eighth of a turn clockwise"), (7, "an eighth of a turn anticlockwise")])
        a = PTS[(i + turn[0]) % 8]
        w = [PTS[(i + d) % 8] for d in {2, 6, 4, 1, 7} - {turn[0]}]
        w = [x for x in w if x != a][:3]
        return it("You are facing %s. You make %s. Which way are you facing now?" % (PTS[i], turn[1]), a, w,
                  "From %s, %s takes you to %s." % (PTS[i], turn[1], a))
    if k == 2:
        e, n = R.randint(10, 48), R.randint(10, 48)
        a = "%02d%02d" % (e, n)
        w = ["%02d%02d" % (n, e), "%02d%02d" % (e + 1, n), "%02d%02d" % (e, n + 1)]
        if n == e:
            return None
        return it("A square on a map has %d as its easting and %d as its northing. What is its four-figure grid reference?" % (e, n), a, w,
                  "Write the easting (along) first, then the northing (up): %s. Remember: along the corridor, then up the stairs." % a)
    cm, m = R.choice([(1, 100), (1, 1000), (2, 100), (3, 1000), (5, 100), (4, 50)])
    d = cm * m
    w = [d * 10, d // 2 if d % 2 == 0 else d + m, cm + m]
    w = [x for x in w if x != d]
    return it("On a map, 1 cm stands for %s m. How far is %d cm on the map in real life?" % ("{:,}".format(m), cm), "{:,} m".format(d), ["{:,} m".format(x) for x in w][:3],
              "%d × %s m = %s m." % (cm, "{:,}".format(m), "{:,}".format(d)))


def compass():
    return unit("S", "use the eight points of a compass, four-figure grid references, symbols and keys", "compass-points-and-map-symbols", "Compass Points and Map Symbols", "Compass and maps",
                "How to use the eight points of a compass, read four-figure grid references, use a key and symbols, and understand map scale and plan views.",
                "the eight compass points, four-figure grid references, map keys and symbols, scale and plan views",
                "Finding your way with maps", "A compass tells you direction, a key explains symbols, and grid references give the exact square on a map.",
                "<p>A compass has four main points: north, east, south and west. Between them are north-east, south-east, south-west and north-west, making eight points. A useful way to remember the order clockwise is Never Eat Shredded Wheat.</p>"
                "<p>Maps are drawn as if looking straight down from above, called a plan view. Symbols stand for real things, and the key tells you what each symbol means. The scale tells you how far real distances are. Grid lines help you find places: a four-figure grid reference gives the easting (the number along) first and then the northing (the number up).</p>",
                [("What is the grid reference of a square with easting 34 and northing 61?", ["Read the easting first: along the corridor.", "Then the northing: up the stairs."], "3461"),
                 ("You face north and make a quarter turn clockwise. Which way do you face?", ["Clockwise from north goes to north-east, then east.", "A quarter turn is two of the eight points."], "East")],
                ["Reading the northing before the easting. Always go along first, then up.",
                 "Thinking north is always straight ahead. North is shown by the north arrow on the map.",
                 "Mixing up east and west. On most maps east is to the right and west to the left."],
                [("Why do maps have a key?", "To explain what each symbol, colour and line on the map stands for."),
                 ("What does a scale of 1 cm to 1 km mean?", "Every centimetre on the map stands for one kilometre on the ground."),
                 ("What is a plan view?", "A view from directly above, like a bird looking down. Maps are drawn in plan view.")],
                [TERM("Map words", [
                    ("compass", "a tool with a needle that points north"), ("key", "the list that explains map symbols"),
                    ("symbol", "a small picture or sign that stands for something"), ("scale", "how map distance compares to real distance"),
                    ("plan view", "a view from directly above"), ("grid reference", "numbers that give a square on a map"),
                    ("easting", "a grid line number read along the map"), ("northing", "a grid line number read up the map"),
                    ("north arrow", "an arrow showing which way is north"), ("aerial photo", "a photo taken from the air"),
                    ("route", "the way you go from one place to another"), ("atlas", "a book of maps")]),
                 FEATURE("Directions", [
                     ("north-east", "the direction halfway between north and east"), ("south-west", "the direction halfway between south and west"),
                     ("north-west", "the direction halfway between north and west"), ("south-east", "the direction halfway between south and east"),
                     ("east", "the direction where the Sun rises"), ("west", "the direction where the Sun sets"),
                     ("north", "the direction a compass needle points"), ("south", "the direction opposite north"),
                     ("clockwise", "turning the same way as clock hands"), ("anticlockwise", "turning the opposite way to clock hands")]),
                 FEATURE("Map colours and lines", [
                     ("blue", "the usual map colour for water"), ("green", "the usual map colour for woods and parks"),
                     ("a dashed line", "often a path or footpath"), ("a thick red line", "often a main road"),
                     ("a black line with cross ticks", "often a railway"), ("a brown wiggly line", "a contour line showing height"),
                     ("a small blue P", "a symbol for parking"), ("a cross on a building", "a symbol for a place of worship")])],
                ["A compass has eight main points.",
                 "North-east is between north and east.",
                 "The opposite of north is south.",
                 "A map key explains the symbols.",
                 "A grid reference gives the easting first.",
                 "Maps are drawn in plan view.",
                 "The scale shows how far real distances are.",
                 "Blue is often used for water on maps.",
                 "Clockwise is the same way as clock hands turn."],
                [("North-west is between south and east.", "North-west is between north and west."),
                 ("The opposite of east is north.", "The opposite of east is west."),
                 ("A grid reference gives the northing first.", "The easting (along) comes first."),
                 ("Maps are drawn from the side.", "Maps are drawn from directly above."),
                 ("The key shows how far apart places are.", "The scale shows distance; the key explains symbols."),
                 ("A compass needle points south.", "A compass needle points north."),
                 ("The Sun rises in the west.", "The Sun rises in the east."),
                 ("Anticlockwise is the same way as clock hands turn.", "Clockwise is the same way as clock hands.")],
                "compasses and maps", "map-skills", calc=compass_calc)


def volcanoes():
    return unit("Y", "describe and understand key aspects of physical geography, including volcanoes and earthquakes", "volcanoes-and-earthquakes", "Volcanoes and Earthquakes", "Volcanoes and earthquakes",
                "The layers of the Earth, tectonic plates, how volcanoes erupt, active, dormant and extinct volcanoes, what causes earthquakes and tsunamis, and famous examples.",
                "the Earth's layers, tectonic plates, magma and lava, types of volcano, earthquakes, tsunamis and famous examples",
                "The restless Earth", "The Earth's crust is broken into plates. Volcanoes and earthquakes happen mostly where plates meet.",
                "<p>The Earth has layers: a thin rocky crust, a hot mantle, and a core in the middle. The crust is broken into huge pieces called tectonic plates, which move very slowly. Where plates pull apart, push together or slide past each other, volcanoes and earthquakes are most likely.</p>"
                "<p>Inside the Earth, melted rock is called magma. When it erupts from a volcano, it is called lava. Volcanoes can be active, dormant (sleeping) or extinct. Earthquakes happen when plates suddenly slip, sending shaking waves through the ground. An earthquake under the sea can cause a giant wave called a tsunami.</p>",
                [("What is the difference between magma and lava?", ["Magma is melted rock under the ground.", "When it comes out of a volcano it is called lava."], "Lava is magma that has erupted"),
                 ("Why are there many volcanoes around the Pacific Ocean?", ["The Pacific is ringed by plate edges.", "Volcanoes and earthquakes happen often at plate edges."], "It is ringed by plate boundaries: the Ring of Fire")],
                ["Thinking dormant means dead. A dormant volcano is sleeping and could erupt again; an extinct one is not expected to.",
                 "Thinking the whole inside of the Earth is liquid. The mantle is mostly solid rock that flows very slowly.",
                 "Thinking earthquakes only happen in faraway places. Small earthquakes happen in the UK too."],
                [("What is the Ring of Fire?", "A horseshoe-shaped area around the Pacific Ocean where many of the world's volcanoes and earthquakes happen."),
                 ("How are earthquakes measured?", "With a seismometer. Their strength is given on a magnitude scale."),
                 ("Are there volcanoes in the UK?", "There are no active ones, but Arthur's Seat in Edinburgh is an old extinct volcano.")],
                [TERM("Words", [
                    ("crust", "the thin, rocky outer layer of the Earth"), ("mantle", "the thick, hot layer under the crust"),
                    ("core", "the centre of the Earth"), ("tectonic plate", "a huge moving piece of the crust"),
                    ("magma", "melted rock under the ground"), ("lava", "melted rock that has erupted"),
                    ("crater", "the bowl-shaped opening at the top of a volcano"), ("active", "a volcano that has erupted recently"),
                    ("dormant", "a volcano that is sleeping but could erupt"), ("extinct", "a volcano not expected to erupt again"),
                    ("tsunami", "a giant wave caused by an undersea earthquake"), ("seismometer", "a machine that measures earthquakes")]),
                 FEATURE("Famous volcanoes and events", [
                     ("Vesuvius", "the Italian volcano that buried Pompeii"), ("Mount Etna", "a very active volcano in Sicily"),
                     ("Mount Fuji", "a cone-shaped volcano in Japan"), ("Mauna Loa", "a huge volcano in Hawaii"),
                     ("Mount St Helens", "a volcano in the USA that blew apart in 1980"), ("Krakatoa", "an Indonesian volcano with a huge blast in 1883"),
                     ("Eyjafjallajökull", "an Icelandic volcano whose ash stopped flights in 2010"), ("Arthur's Seat", "an extinct volcano in Edinburgh"),
                     ("Kilimanjaro", "a volcano and Africa's highest mountain"), ("the Ring of Fire", "a ring of volcanoes around the Pacific Ocean")]),
                 FEATURE("Earthquake words", [
                     ("the focus", "the point underground where an earthquake starts"), ("the epicentre", "the point on the surface above the start"),
                     ("a fault", "a crack in the crust where rocks move"), ("an aftershock", "a smaller quake after the main one"),
                     ("magnitude", "a measure of how strong a quake is"), ("a plate boundary", "a place where two plates meet"),
                     ("an earthquake drill", "practice for what to do in a quake"), ("seismic waves", "waves of energy that shake the ground")])],
                ["The Earth's crust is broken into tectonic plates.",
                 "Magma is melted rock under the ground.",
                 "Lava is magma that has erupted.",
                 "A dormant volcano could erupt again.",
                 "Vesuvius buried the town of Pompeii.",
                 "An undersea earthquake can cause a tsunami.",
                 "Many volcanoes are around the Pacific Ocean.",
                 "Arthur's Seat is an extinct volcano.",
                 "A seismometer measures earthquakes."],
                [("Lava is melted rock deep under the ground.", "That is magma; lava has erupted onto the surface."),
                 ("A dormant volcano can never erupt again.", "A dormant volcano is sleeping and could erupt."),
                 ("The core is the outer layer of the Earth.", "The crust is the outer layer; the core is the centre."),
                 ("Earthquakes are measured with a thermometer.", "They are measured with a seismometer."),
                 ("The Ring of Fire is around the Atlantic Ocean.", "It is around the Pacific Ocean."),
                 ("Mount Etna is in Scotland.", "Mount Etna is in Sicily, Italy."),
                 ("Tectonic plates never move.", "They move very slowly."),
                 ("A tsunami is a type of volcano.", "A tsunami is a giant wave.")],
                "volcanoes and earthquakes", "physical-geography")
