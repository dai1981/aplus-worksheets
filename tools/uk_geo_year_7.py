# -*- coding: utf-8 -*-
"""Year 7 geography (KS3): map skills, weather and climate, rocks and soils, rivers and flooding, Africa."""
from tx_own import it
from uk_ss_common import TERM, FEATURE, unit


def UNITS():
    return [u() for u in (os_maps, weather, rocks, flooding, africa)]


def os_calc(R):
    k = R.randint(0, 3)
    if k == 0:
        e, n = R.randint(10, 89), R.randint(10, 89)
        de, dn = R.randint(1, 9), R.randint(1, 9)
        a = "%02d%d%02d%d" % (e, de, n, dn)
        w = ["%02d%d%02d%d" % (n, dn, e, de), "%02d%d%02d%d" % (e, dn, n, de), "%02d%02d%d%d" % (e, n, de, dn)]
        if len({a} | set(w)) < 4:
            return None
        return it("A church is %d tenths of the way across square %02d%02d and %d tenths of the way up. What is its six-figure grid reference?" % (de, e, n, dn), a, w,
                  "Easting first: %02d, then %d tenths across; northing next: %02d, then %d tenths up. So %s." % (e, de, n, dn, a))
    if k == 1:
        sc, cm = R.choice([(25000, 4), (25000, 8), (50000, 2), (50000, 3), (50000, 5), (50000, 7), (25000, 6), (50000, 9)])
        m = sc * cm // 100
        a = "%s km" % (("%g" % (m / 1000)))
        w = ["%g km" % (m / 100), "%g km" % (m / 10000), "%g km" % (cm * sc / 1000)]
        if len({a} | set(w)) < 4:
            return None
        return it("On a 1:%s map, two places are %d cm apart. How far apart are they on the ground?" % ("{:,}".format(sc), cm), a, w,
                  "1 cm on the map = %s cm on the ground = %g km. %d × %g = %g km." % ("{:,}".format(sc), sc / 100000, cm, sc / 100000, m / 1000))
    if k == 2:
        h1, h2 = sorted(R.sample(range(50, 400, 10), 2))
        d = h2 - h1
        return it("Point A is on the %d m contour line and point B is on the %d m contour line. How much higher is B than A?" % (h1, h2), "%d m" % d,
                  ["%d m" % x for x in (h1 + h2, d + 10, d * 10)], "%d − %d = %d m." % (h2, h1, d))
    p = R.choice([("close together", "the slope is steep"), ("far apart", "the slope is gentle"), ("in rings getting higher towards the middle", "there is a hill"), ("in a V pointing uphill", "there is a valley")])
    opts = ["the slope is steep", "the slope is gentle", "there is a hill", "there is a valley", "the land is flat"]
    w = [x for x in opts if x != p[1]]
    R.shuffle(w)
    return it("On an OS map, the contour lines are %s. What does this tell you?" % p[0], p[1], w[:3], "Contour lines that are %s show that %s." % (p[0], p[1]))


def os_maps():
    return unit("S", "build on knowledge of globes, maps and atlases and apply and develop this knowledge routinely: Ordnance Survey maps, grid references and scale", "ordnance-survey-map-skills",
                "Ordnance Survey Map Skills", "OS map skills",
                "How to use Ordnance Survey maps: four- and six-figure grid references, scale and distance, contour lines and spot heights, and common map symbols.",
                "six-figure grid references, map scales such as 1:25,000 and 1:50,000, distances, contour lines, spot heights and OS symbols",
                "Reading the land from a map", "Six-figure grid references pinpoint a spot. Scale gives distance, and contour lines show the shape and height of the land.",
                "<p>Ordnance Survey (OS) maps cover the whole of Great Britain. They are covered by a grid of squares. A four-figure grid reference gives a square; a six-figure grid reference gives an exact point, by imagining each square split into ten parts across and ten parts up. Always give the easting before the northing.</p>"
                "<p>The scale tells you how much the real land has been shrunk. On a 1:50,000 map, 2 cm stands for 1 km; on a 1:25,000 map, 4 cm stands for 1 km. Height is shown by contour lines, which join places at the same height. Contours close together show a steep slope; far apart, a gentle slope.</p>",
                [("On a 1:50,000 map, two places are 6 cm apart. How far is that?", ["1 cm stands for 50,000 cm, which is 0.5 km.", "6 × 0.5 km = 3 km."], "3 km"),
                 ("A shop is 4 tenths across and 7 tenths up square 3852. What is its six-figure grid reference?", ["Easting 38, then 4 tenths: 384.", "Northing 52, then 7 tenths: 527."], "384527")],
                ["Giving the northing before the easting. Always go along the corridor before up the stairs.",
                 "Thinking contour lines close together mean flat land. Close contours mean a steep slope.",
                 "Forgetting to convert centimetres to kilometres: 100,000 cm make 1 km."],
                [("What is a spot height?", "A dot on the map with a number showing the exact height of that point in metres above sea level."),
                 ("What is a trig point?", "A concrete pillar, shown on OS maps by a blue triangle, used long ago to survey the land. Many are on hilltops."),
                 ("Which is more detailed, 1:25,000 or 1:50,000?", "1:25,000 is more detailed, because the land is shrunk less, so more features can be shown.")],
                [TERM("Map words", [
                    ("Ordnance Survey", "the national mapping agency of Great Britain"), ("easting", "a grid line number read from left to right"),
                    ("northing", "a grid line number read from bottom to top"), ("six-figure grid reference", "numbers that give an exact point on a map"),
                    ("contour line", "a line joining places at the same height"), ("spot height", "a dot showing the exact height of a point"),
                    ("trig point", "a survey pillar shown by a blue triangle"), ("scale", "how much smaller the map is than real life"),
                    ("relief", "the height and shape of the land"), ("gradient", "how steep a slope is"),
                    ("legend", "another word for a map key"), ("cross-section", "a side view showing the shape of the land")]),
                 FEATURE("Common OS symbols", [
                     ("a blue triangle", "a trig point"), ("a black square with a cross", "a church with a tower"),
                     ("a black circle with a cross", "a church with a spire"), ("a blue P", "a car park"),
                     ("a blue tent shape", "a campsite"), ("PH", "a public house"),
                     ("a green dashed line", "a public footpath on 1:25,000 maps"), ("a blue star", "a viewpoint"),
                     ("Sch", "a school"), ("a blue telephone", "a public telephone")]),
                 FEATURE("Scales", [
                     ("1:25,000", "a scale where 4 cm is 1 km"), ("1:50,000", "a scale where 2 cm is 1 km"),
                     ("1:10,000", "a scale where 10 cm is 1 km"), ("1:100,000", "a scale where 1 cm is 1 km"),
                     ("1:250,000", "a scale where 1 cm is 2.5 km"), ("1:1,250", "a very large scale for building plans")])],
                ["Six-figure grid references give an exact point.",
                 "The easting comes before the northing.",
                 "Contour lines join places at the same height.",
                 "Close contour lines show a steep slope.",
                 "On a 1:50,000 map, 2 cm stands for 1 km.",
                 "On a 1:25,000 map, 4 cm stands for 1 km.",
                 "A blue triangle shows a trig point.",
                 "A spot height gives the height of a point.",
                 "1:25,000 maps show more detail than 1:50,000 maps."],
                [("Contour lines far apart show a steep slope.", "Far apart means gentle; close together means steep."),
                 ("The northing is given before the easting.", "The easting comes first."),
                 ("On a 1:50,000 map, 1 cm stands for 1 km.", "1 cm stands for 0.5 km; 2 cm for 1 km."),
                 ("A four-figure grid reference gives an exact point.", "It gives a whole square; six figures give a point."),
                 ("1:50,000 maps are more detailed than 1:25,000 maps.", "1:25,000 maps are more detailed."),
                 ("Contour lines show where roads are.", "Contour lines show height."),
                 ("A trig point is shown by a red circle.", "It is shown by a blue triangle."),
                 ("A spot height shows the depth of the sea.", "It shows the height of land.")],
                "OS maps", "map-skills", calc=os_calc)


def weather():
    return unit("Y", "understand key processes in physical geography relating to weather and climate", "weather-and-climate", "Weather and Climate", "Weather and climate",
                "What controls weather and climate, the UK's climate and the air masses that reach it, types of rainfall, high and low pressure, and how weather is measured.",
                "weather and climate, air masses, high and low pressure, relief, frontal and convectional rain, the UK climate and weather instruments",
                "Why the UK's weather changes", "The UK's weather changes often because different air masses bring warm, cold, wet or dry air from different directions.",
                "<p>Weather is the condition of the air from day to day; climate is the average weather over at least 30 years. Climate depends on latitude, height, distance from the sea, prevailing winds and ocean currents. The UK has a temperate maritime climate, warmed in winter by the North Atlantic Drift, a warm ocean current.</p>"
                "<p>Air masses bring different weather to the UK. The tropical maritime air mass from the south-west brings mild, wet weather. Rain forms when air rises and cools: over mountains (relief rain), where warm and cold air meet (frontal rain) or when the ground heats air on hot days (convectional rain). Low pressure brings cloud and rain; high pressure brings settled weather.</p>",
                [("Why is western Britain wetter than the east?", ["Prevailing winds blow from the south-west, off the Atlantic.", "The air rises over western mountains, cools and drops rain."], "Relief rain from moist westerly winds"),
                 ("Why are UK winters milder than places at the same latitude in Canada?", ["A warm ocean current, the North Atlantic Drift, flows past the UK.", "The sea keeps the air milder in winter."], "The North Atlantic Drift warms the UK")],
                ["Mixing up weather and climate. Weather is daily; climate is the long-term average.",
                 "Thinking high pressure always means hot weather. In winter it can bring cold, frosty days.",
                 "Mixing up relief rain and convectional rain. Relief rain forms over hills; convectional rain forms on hot days."],
                [("What is the prevailing wind in the UK?", "A south-westerly wind, blowing from the Atlantic Ocean."),
                 ("What is a rain shadow?", "A drier area on the side of mountains away from the wind, because the air has already dropped its rain."),
                 ("What do isobars show?", "Lines on a weather map joining places of equal air pressure. Close isobars mean strong winds.")],
                [TERM("Words", [
                    ("weather", "the condition of the air from day to day"), ("climate", "the average weather over at least 30 years"),
                    ("air mass", "a large body of air with similar temperature and moisture"), ("prevailing wind", "the most common wind direction"),
                    ("relief rain", "rain caused by air rising over mountains"), ("frontal rain", "rain where warm and cold air meet"),
                    ("convectional rain", "rain caused by air heated by the ground"), ("rain shadow", "a dry area beyond mountains"),
                    ("low pressure", "rising air that brings cloud and rain"), ("high pressure", "sinking air that brings settled weather"),
                    ("isobar", "a line joining places of equal pressure"), ("anticyclone", "an area of high pressure")]),
                 FEATURE("Air masses", [
                     ("tropical maritime", "the air mass that brings mild, wet weather from the south-west"), ("polar maritime", "the air mass that brings cool, showery weather from the north-west"),
                     ("arctic maritime", "the air mass that brings snow from the north"), ("polar continental", "the air mass that brings bitter cold from the east in winter"),
                     ("tropical continental", "the air mass that brings hot, dry weather from the south"), ("returning polar maritime", "the air mass that comes from the west after looping south")]),
                 FEATURE("Weather instruments", [
                     ("a thermometer", "measures air temperature"), ("a rain gauge", "measures rainfall"),
                     ("a barometer", "measures air pressure"), ("an anemometer", "measures wind speed"),
                     ("a wind vane", "shows wind direction"), ("a hygrometer", "measures humidity"),
                     ("a Stevenson screen", "a white box that shelters instruments"), ("a sunshine recorder", "measures hours of sunshine"),
                     ("a satellite", "takes pictures of clouds from space"), ("weather radar", "detects rain falling across an area")])],
                ["Climate is the average weather over many years.",
                 "The UK has a temperate maritime climate.",
                 "The North Atlantic Drift keeps UK winters mild.",
                 "The prevailing wind in the UK is south-westerly.",
                 "Relief rain forms when air rises over mountains.",
                 "Low pressure usually brings cloud and rain.",
                 "A barometer measures air pressure.",
                 "An anemometer measures wind speed.",
                 "Western Britain is usually wetter than the east."],
                [("Weather is the average over 30 years.", "That is climate; weather is day to day."),
                 ("The prevailing wind in the UK is from the north-east.", "It is from the south-west."),
                 ("A rain gauge measures wind speed.", "A rain gauge measures rainfall; an anemometer measures wind speed."),
                 ("High pressure usually brings storms.", "High pressure usually brings settled weather."),
                 ("The east of England is the wettest part of the UK.", "The west is usually wetter."),
                 ("The North Atlantic Drift is a cold current.", "It is a warm current."),
                 ("Convectional rain forms over mountains.", "Relief rain forms over mountains; convectional rain on hot days."),
                 ("Isobars join places of equal temperature.", "Isobars join places of equal pressure.")],
                "weather and climate", "physical-geography")


def rocks():
    return unit("Y", "understand key processes in physical geography relating to geological timescales and plate tectonics; rocks, weathering and soils", "rocks-weathering-and-soils",
                "Rocks, Weathering and Soils", "Rocks and soils",
                "The three types of rock and how they form, the rock cycle, physical, chemical and biological weathering, and how soils form and are used.",
                "igneous, sedimentary and metamorphic rocks, the rock cycle, weathering, erosion, soil formation and UK landscapes",
                "Rocks change over time", "Rocks form in three ways and are slowly broken down by weathering. Over time this makes soil and shapes the landscape.",
                "<p>Igneous rocks, such as granite and basalt, form when melted rock cools. Sedimentary rocks, such as limestone, sandstone and chalk, form from layers of sediment pressed together. Metamorphic rocks, such as marble and slate, form when other rocks are changed by heat and pressure. Over millions of years, rocks change from one type to another in the rock cycle.</p>"
                "<p>Weathering breaks down rocks where they are. Physical weathering, such as freeze-thaw, breaks rock into pieces. Chemical weathering, such as rain dissolving limestone, changes the rock. Biological weathering is caused by plants and animals. Soil forms from weathered rock mixed with humus, water and air, and is vital for farming.</p>",
                [("How does freeze-thaw weathering break rock?", ["Water gets into cracks and freezes, expanding.", "Repeated freezing and thawing widens the cracks until the rock breaks."], "Ice expands in cracks again and again"),
                 ("Why does limestone dissolve in rain?", ["Rainwater is a weak acid.", "The acid reacts with the calcium carbonate in limestone."], "Rain is slightly acidic")],
                ["Mixing up weathering and erosion. Weathering breaks rock where it is; erosion wears it away and moves it.",
                 "Thinking marble is igneous. Marble is metamorphic, formed from limestone.",
                 "Thinking soil is just rock. Soil also contains humus, water, air and living things."],
                [("What is the rock cycle?", "The slow process by which rocks are formed, broken down and changed from one type into another over millions of years."),
                 ("Which rocks are found in the UK's uplands and lowlands?", "Hard rocks such as granite form many uplands in the north and west; softer rocks such as chalk and clay form lowlands in the south and east."),
                 ("What is humus?", "Dark, rotting plant and animal material in the soil that adds nutrients.")],
                [FEATURE("Rocks", [
                    ("granite", "a hard igneous rock with large crystals"), ("basalt", "a dark igneous rock from lava"),
                    ("limestone", "a sedimentary rock that dissolves in rain"), ("sandstone", "a sedimentary rock made of sand grains"),
                    ("chalk", "a soft white sedimentary rock"), ("clay", "a soft rock that holds water"),
                    ("marble", "a metamorphic rock formed from limestone"), ("slate", "a metamorphic rock that splits into sheets"),
                    ("shale", "a sedimentary rock made from mud"), ("pumice", "a light igneous rock full of holes")]),
                 TERM("Words", [
                     ("igneous rock", "rock formed from cooled melted rock"), ("sedimentary rock", "rock formed from layers of sediment"),
                     ("metamorphic rock", "rock changed by heat and pressure"), ("rock cycle", "rocks changing type over millions of years"),
                     ("weathering", "breaking down rock where it is"), ("erosion", "wearing rock away and moving it"),
                     ("freeze-thaw", "water freezing in cracks and breaking rock"), ("chemical weathering", "rock broken down by reactions with water"),
                     ("biological weathering", "rock broken down by plants and animals"), ("humus", "rotting plant and animal matter in soil"),
                     ("scree", "loose broken rock at the foot of a slope"), ("permeable", "lets water pass through")]),
                 FEATURE("UK landscapes", [
                     ("Dartmoor", "a granite upland in Devon"), ("the Giant's Causeway", "basalt columns in Northern Ireland"),
                     ("the White Cliffs of Dover", "chalk cliffs on the Kent coast"), ("Malham Cove", "a limestone cliff in the Yorkshire Dales"),
                     ("Cheddar Gorge", "a limestone gorge in Somerset"), ("Snowdonia", "a mountain area once famous for slate quarries"),
                     ("the South Downs", "chalk hills in southern England"), ("Fingal's Cave", "a sea cave of basalt columns in Scotland")])],
                ["Granite is an igneous rock.",
                 "Limestone is a sedimentary rock.",
                 "Marble is a metamorphic rock.",
                 "Freeze-thaw is a type of physical weathering.",
                 "Rainwater can dissolve limestone.",
                 "Soil contains humus.",
                 "Weathering breaks down rock where it is.",
                 "The Giant's Causeway is made of basalt.",
                 "Rocks change type over time in the rock cycle."],
                [("Marble is an igneous rock.", "Marble is metamorphic."),
                 ("Weathering and erosion mean exactly the same.", "Weathering breaks rock in place; erosion moves it."),
                 ("Chalk is a hard igneous rock.", "Chalk is a soft sedimentary rock."),
                 ("Soil is made only of tiny rocks.", "Soil also contains humus, water, air and living things."),
                 ("Freeze-thaw happens in hot deserts with no water.", "It needs water and temperatures around freezing."),
                 ("Granite forms from layers of sand.", "Granite forms from cooled magma."),
                 ("The White Cliffs of Dover are made of granite.", "They are made of chalk."),
                 ("Slate is a sedimentary rock.", "Slate is metamorphic, formed from shale or mudstone.")],
                "rocks and soils", "physical-geography")


def flooding():
    return unit("Y", "understand key processes in physical geography relating to hydrology and rivers, and how human and physical processes interact", "rivers-and-flooding", "Rivers and Flooding",
                "Rivers and flooding",
                "River processes and landforms, drainage basins, what causes floods, the effects of flooding, and hard and soft engineering ways to manage flood risk.",
                "erosion, transportation and deposition, landforms, drainage basins, causes and effects of flooding, hydrographs and flood management",
                "Why rivers flood", "Rivers flood when more water reaches them than the channel can hold. People can reduce the risk with hard and soft engineering.",
                "<p>A drainage basin is the area of land drained by a river and its tributaries. Rivers erode their beds and banks by hydraulic action, abrasion, attrition and solution, carry material downstream and deposit it when they slow down. These processes create landforms such as waterfalls, meanders, oxbow lakes and floodplains.</p>"
                "<p>A flood happens when a river bursts its banks. Heavy or long rainfall, steep slopes, saturated or frozen ground, impermeable rock and urban areas all make flooding more likely. Floods damage homes and businesses but can also leave fertile silt. Rivers can be managed with hard engineering, such as dams and flood walls, or soft engineering, such as planting trees and letting floodplains flood.</p>",
                [("Why do towns increase flood risk?", ["Roads and roofs are impermeable, so rain cannot soak in.", "Drains carry water quickly to the river."], "Water reaches the river faster"),
                 ("Why might soft engineering be chosen over a dam?", ["It costs less and works with nature.", "It looks natural and helps wildlife, though it may protect less."], "It is cheaper and more natural")],
                ["Thinking deposition happens where the river is fastest. Rivers deposit when they slow down.",
                 "Thinking hard engineering is always best. It is expensive and can move the flood problem downstream.",
                 "Thinking floods only have bad effects. They can also leave fertile silt on farmland."],
                [("What is a flood hydrograph?", "A graph showing how a river's discharge changes after a storm. The lag time is the gap between peak rainfall and peak discharge."),
                 ("What are the four ways rivers erode?", "Hydraulic action (the force of water), abrasion (rocks scraping the bed), attrition (rocks hitting each other) and solution (rock dissolving)."),
                 ("What is a floodplain?", "The flat land on either side of a river that floods when the river bursts its banks.")],
                [TERM("Words", [
                    ("drainage basin", "the area drained by a river and its tributaries"), ("watershed", "the edge of high land between two basins"),
                    ("discharge", "the amount of water flowing in a river"), ("lag time", "the gap between peak rain and peak discharge"),
                    ("hydraulic action", "the force of water breaking rock"), ("abrasion", "rocks scraping against the bed and banks"),
                    ("attrition", "rocks knocking together and getting smaller"), ("solution", "rock dissolving in river water"),
                    ("saturated", "so full of water no more can soak in"), ("impermeable", "not letting water pass through"),
                    ("hard engineering", "building structures to control a river"), ("soft engineering", "working with nature to manage a river")]),
                 FEATURE("Flood management", [
                     ("a dam", "a wall across a valley that holds back water"), ("a flood wall", "a concrete barrier along a river bank"),
                     ("an embankment", "a raised earth bank to keep water in the channel"), ("channel straightening", "making the river straighter so water flows away faster"),
                     ("afforestation", "planting trees to slow water reaching the river"), ("floodplain zoning", "stopping building on land that floods"),
                     ("river restoration", "returning a river to its natural course"), ("flood warnings", "alerts that let people prepare"),
                     ("the Thames Barrier", "moving gates that protect London from surges"), ("a relief channel", "an extra channel that takes overflow water")]),
                 FEATURE("Landforms", [
                     ("a waterfall", "a step in the river where hard rock lies over soft rock"), ("a gorge", "a steep valley left as a waterfall retreats"),
                     ("an interlocking spur", "a ridge of high land a young river winds around"), ("a meander", "a large bend in the middle or lower course"),
                     ("an oxbow lake", "a horseshoe lake left when a meander is cut off"), ("a levee", "a natural raised bank built by floods"),
                     ("a delta", "an area of deposits where a river enters the sea"), ("an estuary", "a tidal river mouth with mudflats")])],
                ["A drainage basin is the area drained by a river.",
                 "Rivers deposit material when they slow down.",
                 "Heavy rain can make a river burst its banks.",
                 "Towns increase flood risk.",
                 "Impermeable rock makes flooding more likely.",
                 "A dam is a type of hard engineering.",
                 "Planting trees is a type of soft engineering.",
                 "The Thames Barrier protects London.",
                 "Floods can leave fertile silt on land."],
                [("Rivers deposit material where they flow fastest.", "They deposit when they slow down."),
                 ("Planting trees makes floods worse.", "Trees slow water and reduce flooding."),
                 ("A flood wall is a type of soft engineering.", "It is hard engineering."),
                 ("Towns reduce flood risk because rain soaks into roads.", "Roads are impermeable, so water runs off fast."),
                 ("A drainage basin is a type of sink.", "It is the area drained by a river."),
                 ("Attrition is rock dissolving in water.", "That is solution; attrition is rocks knocking together."),
                 ("Floods never have any good effects.", "They can leave fertile silt on farmland."),
                 ("Lag time is the length of the river.", "It is the gap between peak rainfall and peak discharge.")],
                "rivers and flooding", "physical-geography")


def africa():
    return unit("P", "understand geographical similarities, differences and links between places through the study of human and physical geography of a region within Africa", "the-geography-of-africa",
                "The Geography of Africa", "Africa",
                "The physical geography of Africa, its biomes, rivers, deserts and mountains, its countries and cities, its people and economy, and the myths and realities about the continent.",
                "Africa's location, countries and cities, the Sahara, savanna and rainforest, the Nile and the Great Rift Valley, population, economy and development",
                "A continent of 54 countries", "Africa is a huge and varied continent of 54 countries, with deserts, rainforests, savannas, mountains and fast-growing cities.",
                "<p>Africa is the second largest continent, with 54 countries and over 1.4 billion people. The equator runs through the middle. The Sahara, the largest hot desert in the world, covers much of the north. Around the equator are tropical rainforests, such as in the Congo Basin, and between them lie vast savanna grasslands.</p>"
                "<p>The Nile, the world's longest river, flows north to the Mediterranean. The Great Rift Valley runs through East Africa, and Kilimanjaro is the highest mountain. Africa has fast-growing cities such as Lagos, Cairo and Kinshasa, and many young people. Its economies range from farming and mining to technology and tourism.</p>",
                [("Why is it wrong to talk about Africa as if it were one country?", ["Africa has 54 countries with different languages, cultures and economies.", "Its landscapes range from desert to rainforest."], "It is a huge, varied continent"),
                 ("Why is the Sahara so dry?", ["Sinking air near the Tropic of Cancer stops clouds forming.", "Little rain falls, so it is a desert."], "Sinking air brings very little rain")],
                ["Thinking Africa is a country. It is a continent of 54 countries.",
                 "Thinking Africa is all desert or all jungle. It has many biomes, including savanna, mountains and Mediterranean coasts.",
                 "Thinking all African countries are poor. Some have growing economies and large cities."],
                [("What is the Great Rift Valley?", "A long valley formed where tectonic plates are pulling apart, running through East Africa, with deep lakes and volcanoes."),
                 ("Which is Africa's largest country by area?", "Algeria. Nigeria has the largest population."),
                 ("What is the Sahel?", "A semi-arid strip of land south of the Sahara, between the desert and the savanna.")],
                [FEATURE("Physical features", [
                    ("the Sahara", "the largest hot desert in the world"), ("the Nile", "the river that flows north to the Mediterranean"),
                    ("the Congo", "a great river flowing through central rainforest"), ("Kilimanjaro", "the highest mountain in Africa"),
                    ("the Great Rift Valley", "a valley where plates pull apart in East Africa"), ("Lake Victoria", "the largest lake in Africa"),
                    ("Victoria Falls", "a huge waterfall on the Zambezi"), ("the Kalahari", "a dry sandy region in southern Africa"),
                    ("the Sahel", "a dry strip south of the Sahara"), ("Madagascar", "a large island off the south-east coast")]),
                 FEATURE("Countries and cities", [
                     ("Nigeria", "the African country with the most people"), ("Algeria", "the largest African country by area"),
                     ("Egypt", "a country whose capital is Cairo"), ("Kenya", "an East African country with Nairobi as its capital"),
                     ("South Africa", "a country with three capital cities"), ("Ethiopia", "a country whose capital is Addis Ababa"),
                     ("Ghana", "a West African country with Accra as its capital"), ("Morocco", "a country close to Spain across a narrow strait"),
                     ("Lagos", "the largest city in Nigeria"), ("Kinshasa", "the capital of the Democratic Republic of the Congo")]),
                 TERM("Words", [
                     ("continent", "one of the seven great land masses"), ("savanna", "tropical grassland with scattered trees"),
                     ("desertification", "land turning into desert"), ("semi-arid", "having a little rain, but not much"),
                     ("rift valley", "a valley formed where plates pull apart"), ("megacity", "a city with over 10 million people"),
                     ("informal settlement", "homes built without permission, often unplanned"), ("mineral", "a natural resource dug from the ground"),
                     ("development", "how far a country's people have a good quality of life"), ("drought", "a long period with too little rain"),
                     ("subsistence farming", "growing food for your own family"), ("tourism", "travel for holidays and sightseeing")])],
                ["Africa has 54 countries.",
                 "The equator runs through Africa.",
                 "The Sahara is the largest hot desert in the world.",
                 "The Nile flows north to the Mediterranean.",
                 "Kilimanjaro is the highest mountain in Africa.",
                 "Nigeria has the largest population in Africa.",
                 "The Great Rift Valley is in East Africa.",
                 "Savanna is a tropical grassland.",
                 "Lagos is a fast-growing city."],
                [("Africa is a single country.", "Africa is a continent of 54 countries."),
                 ("Africa is covered entirely by desert.", "It has rainforests, savannas, mountains and more."),
                 ("The Nile flows south into the Indian Ocean.", "It flows north to the Mediterranean."),
                 ("The Sahara is in southern Africa.", "The Sahara covers much of northern Africa."),
                 ("Egypt has the largest population in Africa.", "Nigeria has the largest population."),
                 ("Kilimanjaro is in Morocco.", "Kilimanjaro is in Tanzania, in East Africa."),
                 ("The Great Rift Valley formed where plates crash together.", "It formed where plates pull apart."),
                 ("Savanna is a frozen treeless plain.", "Savanna is tropical grassland.")],
                "Africa", "locational-knowledge")
