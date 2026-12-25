"""Pictures, food webs and graphs for science in New Zealand (New Zealand Curriculum science 2026, NCEA): kiwi, tree wētā, harakeke, the forest layers, the plate
boundary through the country, a hāngī, a braided river, geothermal and hydro power, Rutherford's foil experiment, tide and predator-trapping graphs."""
import json, math, os
from pics_sci import P, E, R, T, HIT, K, cv
B, G, O, RD, SEA = "#7fb8e6", "#7dbb62", "#f0894a", "#c0392b", "#cfe6f5"
def ar(x1, y1, x2, y2, c, w=9):
    a = math.atan2(y2 - y1, x2 - x1); h = 6 + w * 1.2
    return P("M%g,%gL%.1f,%.1f" % (x1, y1, x2 - h * .6 * math.cos(a), y2 - h * .6 * math.sin(a)), "none", w, c) + P("M%.1f,%.1fL%g,%gL%.1f,%.1fZ" % (x2 - h * math.cos(a - .55), y2 - h * math.sin(a - .55), x2, y2, x2 - h * math.cos(a + .55), y2 - h * math.sin(a + .55)), c, 2, c)
def land(x0, sc, y0=4):
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../map_data/world.json")))["New Zealand"]; o = ""
    for r in d:
        if len(r) < 25 or not all(166 < p[0] < 179 and -48 < p[1] < -34 for p in r): continue
        o += "M" + "L".join("%.1f,%.1f" % (x0 + (p[0] - 166.4) * .755 * sc, y0 + (-34.3 - p[1]) * sc) for p in r[::2]) + "Z"
    return o
def at(lon, lat, x0, sc, y0=4): return x0 + (lon - 166.4) * .755 * sc, y0 + (-34.3 - lat) * sc
PIC = {}
PIC["nz-kiwi"] = ("A kiwi", R(0, 0, 360, 240, "#eef4e4", 0) + P("M0,212H360V240H0Z", "#b98f5f", 0), [
 ("legs", "strong legs and claws", "dig burrows, run fast and kick to defend itself", P("M160,170L150,206M150,206l-20,6M150,206l2,10M150,206l18,8", "none", 9, "#8b6a45") + P("M206,168L214,204M214,204l-18,8M214,204l4,10M214,204l22,6", "none", 9, "#8b6a45"), 250, 196),
 ("body", "hair-like feathers", "keep it warm but are no use for flying", P("M96,120C100,60 170,36 224,52C268,64 288,110 270,146C254,180 190,190 150,178C116,168 94,150 96,120Z", "#8a5f3c") + "".join(P("M%d,%dq-6,14 -2,26" % (x, y), "none", 2, "#5e3f28") for x, y in ((150, 80), (176, 70), (204, 72), (230, 86), (246, 112), (190, 104), (216, 118), (164, 116), (180, 142), (228, 144), (206, 148))), 222, 34),
 ("wing", "tiny wing", "is only a few centimetres long and hides under the feathers", P("M178,108q22,-6 30,10q-10,10 -26,6Z", "#d9b98c"), 192, 136),
 ("head", "head with whiskers", "has long whiskers that feel the way in the dark", E(92, 92, 34, 29, "#9a6d47") + E(82, 84, 4.5, 4.5, K, 0) + "".join(P("M66,%dl-26,%d" % (96 + i * 5, i * 7 - 8), "none", 1.6) for i in range(3)), 94, 46),
 ("beak", "long beak", "pushes deep into the soil to reach worms and grubs", P("M64,98L20,186L74,112Z", "#efe0c4"), 72, 160),
 ("nose", "nostrils at the tip", "smell food under the ground", E(23, 180, 8, 8, RD, 2) + HIT(23, 180, 16, 16), 60, 200)])
PIC["nz-weta"] = ("A tree wētā", R(0, 0, 360, 240, "#eef4e4", 0) + P("M0,178C90,166 230,190 360,176V240H0Z", "#a5805a"), [
 ("ant", "long antennae", "feel and smell the way at night", P("M92,96Q50,30 8,40M96,90Q80,16 130,8", "none", 3.4) + HIT(52, 50, 40, 20) + HIT(100, 34, 18, 30), 60, 78),
 ("back", "spiky back legs", "are kicked into the air to scare an enemy", P("M212,130L262,42L306,176M222,140L290,70L338,178", "none", 9, "#9a5a2c") + "".join(P("M%g,%gl8,-6" % (262 + 44 * t, 42 + 134 * t), "none", 3) for t in (.2, .34, .48, .62, .76)), 318, 44),
 ("abd", "abdomen", "holds the gut and, in a female, the eggs", P("M168,96C214,84 268,104 284,134C262,164 206,166 170,150Z", "#c98a4b") + "".join(P("M%d,%dQ%d,126 %d,%d" % (x, 95 + (x - 190) // 6, x + 10, x, 157 - (x - 190) // 12), "none", 2) for x in (190, 210, 230, 250)), 226, 128),
 ("tho", "thorax", "has all six legs joined to it", P("M124,88C146,78 166,86 172,98V152C156,162 134,160 122,148Z", "#8a4f28"), 148, 118),
 ("leg", "front and middle legs", "grip the bark, and the front ones have ears just below the knee", P("M140,150L120,176L96,186M158,152L166,178L146,192", "none", 7, "#9a5a2c") + E(118, 178, 5, 5, "#f2b632", 2), 182, 206),
 ("head", "head and jaws", "bite and chew leaves, and the male's are huge for fighting", P("M124,86C92,74 58,92 54,128C52,154 76,166 124,150Z", "#4a2c1a") + P("M60,146l-14,22l26,-10Z", "#2b1a10") + E(98, 104, 5, 5, "#fff", 2), 44, 196)])
PIC["nz-harakeke"] = ("Harakeke (New Zealand flax)", R(0, 0, 360, 240, "#eaf4fb", 0) + P("M0,196H360V240H0Z", "#c9a878", 0), [
 ("root", "roots", "hold the plant and take in water", "".join(P("M%d,200q%d,14 %d,36" % (150 + i * 12, (i - 3) * 6, (i - 3) * 9), "none", 3, "#8b6a45") for i in range(7)) + HIT(186, 220, 60, 16), 274, 226),
 ("leaf", "long, tough leaves", "are full of strong fibre (muka) used for weaving", "".join(P("M%d,204Q%d,%d %d,%dQ%d,%d %d,204Z" % (a, b, c, d, e, b + 14, c + 8, a + 14), "#5d9a4a", 2) for a, b, c, d, e in ((140, 96, 120, 40, 104), (150, 120, 96, 82, 50), (204, 250, 120, 320, 110), (196, 236, 90, 282, 48))), 62, 160),
 ("mat", "parent leaves (awhi rito)", "stand on both sides of the young shoot and shelter it", P("M160,204Q148,110 142,64Q168,120 178,204Z", "#7dbb62") + P("M188,204Q202,110 212,66Q206,130 206,204Z", "#7dbb62"), 100, 26),
 ("rito", "young shoot (rito)", "is the newest leaf in the centre and is never cut", P("M174,204Q176,150 184,112Q194,150 194,204Z", "#cfe8a8"), 184, 96),
 ("stalk", "tall flower stalk", "lifts the flowers high, where birds can perch and reach them", P("M192,200L250,16", "none", 7, "#6b3b2a"), 296, 16),
 ("flow", "tube-shaped flowers", "hold nectar and dust the heads of tūī with pollen", "".join(P("M%d,%dq%d,-14 %d,-20q%d,12 %d,20Z" % (x, y, s * 6, s * 20, s * 2, -s * 8), RD, 2) for x, y, s in ((240, 48, 1), (232, 74, 1), (244, 34, -1), (236, 60, -1))) + HIT(244, 50, 28, 32), 290, 78)])
PIC["nz-bush"] = ("Layers of a lowland forest", R(0, 0, 360, 240, "#dff0fb", 0) + P("M0,214H360V240H0Z", "#8b6a45", 0), [
 ("em", "emergent rimu", "stands above all the others in full sunlight and wind", R(172, 70, 14, 146, "#8b6a45") + P("M179,8C142,18 132,46 142,70C160,84 200,84 216,70C226,44 214,18 179,8Z", "#4f7f3a") + "".join(P("M%d,44q-3,18 2,30" % x, "none", 2, "#35592a") for x in (156, 172, 188, 204)), 256, 26),
 ("can", "canopy of tawa", "makes a roof of leaves that catches most of the light", "".join(R(x - 5, 124, 10, 92, "#a5805a", 2) for x in (40, 106, 262, 324)) + "".join(E(x, 106, 40, 24, G) for x in (40, 106, 262, 324)), 304, 104),
 ("epi", "perching plants (epiphytes)", "live high on a branch to get light without harming the tree", P("M172,112q-20,-18 -26,-30M172,112q-26,-6 -36,-10M172,112q-10,-22 -8,-36", "none", 6, "#8fc36a") + HIT(156, 98, 20, 20), 132, 62),
 ("fern", "tree ferns (ponga)", "use the dim light under the canopy with wide fronds", R(76, 160, 9, 56, "#6b4a34", 2) + P("M80,160Q52,136 24,160M80,160Q108,136 136,160M80,160Q60,128 40,136M80,160Q100,128 120,136", "none", 7, "#5d9a4a") + R(290, 166, 9, 50, "#6b4a34", 2) + P("M294,166Q266,142 240,166M294,166Q322,142 348,166M294,166Q276,136 258,144M294,166Q312,136 330,144", "none", 7, "#5d9a4a"), 80, 186),
 ("flo", "forest floor", "is dark and damp, and decomposers break down the dead leaves", R(0, 208, 360, 12, "#b9793a", 2) + "".join(E(x, 210 + x % 3 * 3, 9, 3.4, "#d9702e", 1.2, K, x % 40 - 20) for x in range(12, 360, 27)), 222, 200)])
_L = (100, 17.6, 6)
_x = lambda *p: "L".join("%.0f,%.0f" % at(a, b, *_L) for a, b in p)
PIC["nz-land"] = ("Our land on the plate boundary", R(0, 0, 360, 240, SEA, 0) + P(land(*_L), "#dcebc6", 1.6, "#6d8a5a"), [
 ("aus", "Australian Plate", "carries the North Island and the land west of the Alpine Fault", HIT(60, 70, 58, 40) + T(56, 58, "Australian", 14, "#35607c") + T(56, 76, "Plate", 14, "#35607c"), 56, 96),
 ("pac", "Pacific Plate", "dives under the North Island and carries Christchurch and Dunedin", HIT(304, 178, 54, 34) + T(300, 170, "Pacific", 14, "#35607c") + T(300, 188, "Plate", 14, "#35607c"), 300, 208),
 ("hik", "Hikurangi subduction zone", "is where one plate dives under the other, east of the North Island", P("M" + _x((179.4, -37.2), (179.0, -38.8), (178.3, -40.2), (176.8, -41.6), (175.2, -42.3)), "none", 6, RD) + "".join(P("M%.0f,%.0fl-11,-2l6,10Z" % at(a, b, *_L), RD, 1, RD) for a, b in ((179.2, -38), (178.6, -39.6), (177.5, -40.9), (176, -42))), 306, 118),
 ("tvz", "Taupō Volcanic Zone", "is a line of volcanoes and hot springs from Ruapehu to Whakaari", P("M" + _x((175.5, -39.4), (176.0, -38.7), (176.4, -38.1), (177.2, -37.5)), "none", 11, O) + HIT(at(176.2, -38.4, *_L)[0], at(176.2, -38.4, *_L)[1], 14, 20), 276, 40),
 ("alp", "Alpine Fault", "is where the plates slide past each other and push up the Southern Alps", P("M" + _x((167.8, -44.7), (169.2, -43.9), (170.8, -43.1), (172.2, -42.4), (173.2, -41.9)), "none", 6, "#7a5aa6"), 78, 140),
 ("puy", "Puysegur subduction zone", "is south of Fiordland, where the Australian Plate dives under", P("M" + _x((165.6, -46.6), (164.8, -48.2)), "none", 6, RD) + HIT(*at(165.2, -47.4, *_L), 16, 18), 48, 214)])
PIC["nz-slab"] = ("A cut through the Hikurangi margin", R(0, 0, 360, 96, "#eaf4fb", 0) + R(0, 96, 360, 144, "#f0a878", 0), [
 ("sea", "ocean", "lies above the trough where the plates meet", P("M232,96H360V122L300,118L252,108Z", B, 2), 312, 74),
 ("pac", "Pacific Plate", "is cold and heavy, so it sinks", P("M360,122L300,118Q250,124 200,160L112,232H168L236,176Q276,146 360,150Z", "#8b9194"), 300, 160),
 ("aus", "Australian Plate", "rides on top and is squeezed and lifted", P("M0,96H72L96,60L120,96H214L252,108L268,120Q230,128 196,152L176,146H0Z", "#c9a878"), 38, 122),
 ("melt", "melting rock", "forms where water from the sinking plate lowers the melting point", E(128, 190, 26, 12, RD) + HIT(128, 190, 30, 16), 66, 192),
 ("mag", "magma", "rises because it is lighter than the rock around it", P("M122,178Q92,150 96,92", "none", 8, RD) + HIT(102, 136, 14, 34), 66, 160),
 ("vol", "volcano", "erupts ash and lava, like Ruapehu", P("M68,98L90,52H102L124,98Z", "#7a5a48") + P("M96,50q-16,-18 -2,-28q20,-12 14,10q14,8 -4,18Z", "#b9c0c3", 2), 96, 14),
 ("lock", "locked zone", "sticks, stores energy and slips in a great earthquake", P("M206,152Q230,136 262,125", "none", 9, "#f2b632"), 206, 112)])
PIC["nz-hangi"] = ("Heat in a hāngī", R(0, 0, 360, 80, "#eaf4fb", 0) + R(0, 80, 360, 160, "#a5805a", 0) + P("M66,80L104,226H256L294,80Z", "#d8b48c", 2), [
 ("soil", "layer of soil", "covers everything so that hot steam can't get out", P("M50,82Q180,26 310,82L300,98H60Z", "#7a5638"), 180, 36),
 ("cloth", "wet cloth", "make steam and keep the soil off the food", P("M74,100H286L282,122H78Z", "#f3ead6") + "".join(P("M%d,102l-6,18" % x, "none", 1.6, "#b8a888") for x in range(92, 284, 18)), 180, 112),
 ("food", "food", "are cooked by steam moving up through them", "".join(R(x, 130, 56, 40, "#c0c7cb", 2.4, 4) + "".join(E(x + 12 + i * 16, 146 + i % 2 * 6, 9, 8, c, 1.6) for i, c in enumerate(("#f0894a", "#f3d9a0", "#8fc36a"))) for x in (96, 154, 212)), 62, 152),
 ("steam", "steam", "carries heat upwards by convection", "".join(P("M%d,178q8,-10 0,-20q-8,-10 0,-18" % x, "none", 4, "#fff") for x in (152, 210)) + HIT(152, 158, 9, 22) + HIT(210, 158, 9, 22), 320, 146),
 ("stone", "hot stones", "store the heat of the fire and pass it on for hours", "".join(E(x, y, 19, 13, "#6f7a7f") for x, y in ((122, 194), (160, 190), (198, 192), (236, 194), (142, 210), (180, 212), (216, 210))), 316, 200)])
PIC["nz-river"] = ("From the Alps to the sea", R(0, 0, 360, 240, "#eaf4fb", 0) + P("M0,60L30,20L62,66L90,34L130,92L360,150V240H0Z", "#cfdca9", 2, "#7f9a62"), [
 ("gla", "snow and glacier", "store water and release it in spring and summer", P("M12,46L30,20L46,44L38,56L28,48L20,58ZM76,52L90,34L108,60L96,70L88,58Z", "#fff", 2), 134, 30),
 ("bra", "braided river", "splits and joins over wide gravel banks that move with each flood", P("M96,82C130,98 150,96 176,116C210,134 230,128 276,150M104,84C126,112 160,112 178,132C206,150 246,146 276,152M176,116C186,128 196,128 206,148", "none", 7, "#4f9fd5"), 206, 92),
 ("lake", "wetland", "slows the water, filters it and gives eels and birds a home", E(98, 156, 40, 14, "#6fb0b8") + "".join(P("M%d,150v-20" % x, "none", 3, "#5d9a4a") for x in (70, 82, 112, 124)), 66, 118),
 ("est", "river mouth (hāpua)", "is where fresh water meets salt water", P("M270,144Q300,144 304,168L286,170Q274,162 270,144Z", "#6aa9c4"), 296, 130),
 ("sea", "sea", "gets the gravel and mud that the river carries", P("M302,150Q296,190 310,240H360V150Z", "#4f8fc0"), 336, 200),
 ("aq", "aquifer", "is gravel full of water, where Christchurch gets its drinking water", P("M40,196Q160,184 290,200L294,226Q160,212 44,224Z", "#8cc4ee", 2) + "".join(E(x, 206 + x % 5, 5, 4, "#a8adb0", 1) for x in range(60, 286, 18)), 150, 180)])
PIC["nz-geo"] = ("A geothermal power station", R(0, 0, 360, 110, "#eaf4fb", 0) + R(0, 110, 360, 130, "#c9a878", 0), [
 ("rock", "hot rock", "is heated by magma deep below", R(0, 206, 360, 34, O, 2), 180, 224),
 ("res", "hot water in the rock", "is under pressure, far above 100 °C", P("M20,176Q180,158 340,176V200Q180,212 20,200Z", "#8cc4ee"), 180, 186),
 ("well", "production well", "brings hot water and steam up", P("M70,180V88H126", "none", 9, RD), 62, 152),
 ("turb", "turbine", "is spun by the steam", P("M126,62L186,48V126L126,112Z", "#c0c7cb") + P("M142,60V114M158,56V118M172,52V122", "none", 3), 154, 30),
 ("gen", "generator", "turns the movement into electricity", P("M186,87H206", "none", 8) + R(206, 62, 56, 48, "#f2b632", 2.4, 5) + T(234, 86, "G", 22), 234, 44),
 ("line", "power lines", "take the electricity to towns", P("M262,80H290M316,110L324,40L332,110M306,56H342M310,72H338M290,80Q300,66 308,56", "none", 4), 330, 24),
 ("inj", "injection well", "sends the cooled water back down so that the field lasts", P("M156,126V146H292V180", "none", 9, "#2f7fc1"), 330, 150)])
PIC["nz-hydro"] = ("A hydro power station", R(0, 0, 360, 240, "#eaf4fb", 0) + P("M130,70L196,200H360V240H0V200H110V70Z", "#c9a878", 0), [
 ("lake", "storage lake", "holds water high up, so it has gravitational potential energy", P("M0,62H112V200H0Z", B), 54, 120),
 ("dam", "dam", "is thicker at the bottom, where the water pressure is greatest", P("M112,44H134L200,206H112Z", "#a8adb0"), 158, 60),
 ("pen", "penstock", "is the pipe where falling water gains kinetic energy", P("M108,96L238,188", "none", 13, "#4f9fd5"), 176, 112),
 ("tur", "turbine", "is spun by the fast water", E(248, 194, 22, 22, "#dfe5e8") + "".join(P("M248,194L%.0f,%.0f" % (248 + 18 * math.cos(a), 194 + 18 * math.sin(a)), "none", 4) for a in [i * math.pi / 3 for i in range(6)]), 248, 228),
 ("gen", "generator", "turns kinetic energy into electrical energy", P("M248,172V160", "none", 7) + R(224, 112, 48, 48, "#f2b632", 2.4, 5) + T(248, 137, "G", 22), 248, 98),
 ("riv", "river", "carries the water on to the next power station", P("M270,196H360V216H270Z", B, 2), 320, 182)])
PIC["nz-foil"] = ("Rutherford’s gold foil", R(0, 0, 360, 240, "#f4f6f8", 0), [
 ("src", "radioactive source", "fires alpha particles in a narrow beam", R(6, 98, 54, 44, "#6f7a7f", 2.4, 4) + E(33, 120, 9, 9, "#f2b632"), 60, 160),
 ("foil", "gold foil", "is only a few hundred atoms thick", P("M176,58L186,54V186L176,182Z", "#f2c632"), 182, 206),
 ("st", "straight paths", "show that atoms are mostly empty space", ar(62, 120, 300, 120, "#2e8b57", 6), 128, 104),
 ("small", "slightly bent paths", "are pushed aside by something positive", ar(182, 118, 278, 80, "#2f7fc1", 5) + ar(182, 122, 278, 162, "#2f7fc1", 5), 238, 186),
 ("back", "paths that bounce back", "show that the nucleus is tiny, heavy and positive", ar(180, 116, 104, 58, RD, 5), 100, 40),
 ("scr", "glowing screen", "flashes where a particle hits it", P("M250,28A110,110 0 0 1 250,212L240,200A96,96 0 0 0 240,40Z", "#bfe3c0"), 306, 20)])
PIC["nz-lahar"] = ("Warning system on a volcano", R(0, 0, 360, 240, "#eaf4fb", 0) + P("M0,196L120,46H176L330,196V240H0Z", "#b9a58c", 2), [
 ("lake", "crater lake", "can burst out when the volcano erupts", E(148, 52, 30, 9, "#5fb6a8"), 148, 28),
 ("snow", "snow and ice", "melt in an eruption and add water", P("M108,62L92,82L104,96L116,82L128,98L140,64ZM170,62L186,96L198,82L190,64Z", "#fff", 2), 72, 62),
 ("lah", "lahar", "is a fast flow of water, mud and rocks down a valley", P("M176,60Q214,110 236,144T300,214", "none", 14, "#7a5638"), 258, 106),
 ("sen", "ground sensor", "feels the ground shake as the flow passes", P("M176,150V112", "none", 4) + E(176, 108, 9, 9, O) + HIT(176, 124, 14, 28), 116, 130),
 ("brd", "road barrier", "is closed by the alarm before the flow arrives", P("M250,206H350", "none", 9, "#5a6469") + P("M262,204V178H300", "none", 6, RD), 306, 162)])
PIC["nz-pou"] = ("Rock from deep under the Alps", R(0, 0, 360, 240, "#eaf4fb", 0) + P("M0,140L70,60L110,96L150,40L214,140H360V240H0Z", "#c9ab84", 2), [
 ("peak", "greywacke peaks", "are hardened sand and mud from an old sea floor", P("M40,94L70,60L110,96L150,40L186,96L150,112L92,120Z", "#a8adb0"), 200, 42),
 ("sch", "schist", "is greywacke changed by heat and pressure into shiny layers", P("M0,150Q90,126 190,142L196,170Q90,156 0,180Z", "#8b9194") + P("M6,164Q90,142 192,156", "none", 2, "#dfe5e8"), 40, 132),
 ("fau", "Alpine Fault", "lifts deep rock to the surface", P("M214,130L168,240", "none", 7, RD), 236, 222),
 ("poun", "pounamu", "is a hard, tough green stone formed deep underground", P("M122,188l22,-12l24,8l-4,20l-28,6Z", "#2e8b57"), 100, 222),
 ("riv", "West Coast river", "carries the stones down to the beach", P("M214,140Q262,160 290,178T360,196", "none", 10, "#4f9fd5"), 292, 154)])
PIC["nz-rays"] = ("Greenhouse gases in New Zealand", R(0, 0, 360, 240, "#dff0fb", 0) + P("M0,190Q180,176 360,190V240H0Z", G, 2), [
 ("sun", "sunlight", "passes through the air and warms the ground", E(34, 34, 22, 22, "#f7c948") + ar(56, 54, 130, 178, "#f2b632", 8), 74, 24),
 ("ir", "infrared from the ground", "is the heat that the warm Earth gives out", ar(176, 180, 206, 100, RD, 7), 214, 154),
 ("gas", "layer of greenhouse gases", "absorbs infrared and sends some of it back down", R(130, 62, 216, 30, "#c9d2d8", 2, 12), 238, 78),
 ("cow", "cattle", "burp methane, our biggest farm greenhouse gas", "<g transform='translate(236 170)'>" + E(20, 16, 24, 14, "#fff") + E(14, 12, 8, 6, K, 0) + E(-8, 6, 10, 8, "#fff") + P("M4,28V42M34,28V42", "none", 5) + "</g>", 236, 226),
 ("car", "cars", "burn petrol and diesel and give out carbon dioxide", R(306, 186, 44, 18, O, 2.4, 4) + P("M314,186l6,-12h18l6,12Z", "#cfe3ee") + E(316, 206, 7, 7, K, 0) + E(340, 206, 7, 7, K, 0), 328, 226),
 ("tree", "growing forests", "take carbon dioxide out of the air", "".join(R(x - 3, 184, 6, 22, "#8b6a45", 1.6) + P("M%d,140l16,46h-32Z" % x, "#4f7f3a", 2) for x in (28, 58, 88)), 60, 222)])
WEB = {
 "nz-forest": (["kawakawa@plant; tawa tree@tree", "looper caterpillar@caterpillar; tree wētā@weta; kererū@bird", "grey warbler@bird; ship rat@mouse", "ruru@owl; stoat"],
               "kawakawa>loopercaterpillar kawakawa>treewētā tawatree>kererū tawatree>shiprat loopercaterpillar>greywarbler treewētā>shiprat treewētā>ruru greywarbler>ruru shiprat>stoat kererū>stoat"),
 "nz-shore": (["plankton algae@plankton; seaweed@kelp", "mussel; kina; pāua@snail", "sea star; crayfish@shrimp; snapper@fish", "octopus; fur seal@seal"],
              "planktonalgae>mussel seaweed>kina seaweed>pāua mussel>seastar pāua>seastar kina>crayfish mussel>crayfish kina>snapper crayfish>octopus octopus>furseal"),
 "nz-stream": (["algae@plankton; waterweed@plant", "mayfly nymph@bug; water snail@snail", "whio@duck; bully@fish; kōura@shrimp", "longfin eel@eel"],
               "algae>mayflynymph algae>watersnail waterweed>watersnail waterweed>kōura mayflynymph>whio mayflynymph>bully watersnail>bully mayflynymph>kōura bully>longfineel kōura>longfineel"),
}
CV = {
 "nz-tide": cv("time over one day →", "sea level", [[0, 90], [25, 12], [50, 90], [75, 12], [100, 90]], [["The tide at a wharf. Move the ball to the <b>second high tide</b>.", 44, 56, "High tides are about 12 and a half hours apart, because the Moon also moves while the Earth turns."], ["Move the ball to the <b>last low tide</b> of the day, when the sand is bare.", 69, 81, "Low tide is the lowest point of the curve. It comes about halfway between two high tides."]], sm=1),
 "nz-trap": cv("years →", "rat tracks in the bush", [[0, 82], [30, 82], [48, 14], [72, 12], [86, 40], [100, 74]], [["Volunteers put out traps. Move the ball to where the <b>trapping starts to work</b>.", 31, 46, "The line drops steeply here: fewer and fewer rats leave tracks in the tunnels."], ["Move the ball to where the <b>trapping stopped</b> and rats came back.", 71, 86, "When trapping ends, rats breed and move in again, so the line climbs."]], sm=1),
 "nz-hangi": cv("time →", "temperature of the food", [[0, 14], [30, 58], [55, 84], [80, 88], [100, 62]], [["Food goes into a hāngī. Move the ball to where it is <b>heating up fastest</b>.", 2, 30, "At the start the food is much colder than the stones, so heat moves into it quickly."], ["Move the ball to where the hāngī has been <b>opened</b> and the food is cooling.", 82, 100, "Now heat moves from the hot food to the cooler air."]], sm=1),
}
IC = {"weta": P("M-14,-10C-22,-24 -34,-20 -36,-14M-12,-12C-14,-28 -4,-34 4,-32", "none", 2) + E(-14, 2, 9, 10, "#4a2a1a", 2.2) + E(8, 2, 18, 9, "#c98a45", 2.2) + P("M2,-7V11M12,-7V11", "none", 2) + P("M12,-2L20,-22L28,20M-8,10L-14,22M0,11L-4,22", "none", 3, "#7a4a24"),
 "kiwi": E(6, 0, 22, 17, "#8a5f3a", 2.2) + E(-16, -10, 9, 8, "#8a5f3a", 2.2) + P("M-22,-6L-36,16", "none", 3, "#d8c39a") + P("M2,16V28M14,16V28", "none", 3, "#8b6a45") + E(-18, -12, 1.8, 1.8, K, 0),
 "eel": P("M-34,6C-20,-14 -8,20 6,2S26,-8 32,4", "none", 9, "#4b5a50") + P("M-34,6C-20,-14 -8,20 6,2S26,-8 32,4", "none", 5, "#7d8f80") + E(29, 0, 1.8, 1.8, K, 0),
 "fern": P("M0,28C2,8 0,-10 -4,-28", "none", 3, "#5d9a4a") + "".join(P("M%d,%dq%d,-8 %d,-2" % (0 if y > 0 else -2, y, s * 8, s * (22 - abs(y) // 3)), "none", 4, "#5d9a4a") for y in (18, 6, -6, -16) for s in (1, -1))}
for _k, (_t, _b, _p) in PIC.items():      # keep every name inside the picture
    PIC[_k] = (_t, _b, [q[:4] + (max(len(q[1]) * 3.8 + 4, min(356 - len(q[1]) * 3.8, q[4])), q[5]) for q in _p])
