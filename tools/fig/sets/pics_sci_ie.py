"""Pictures, food webs and graphs for science in Ireland (Primary STEM Education 2025, Junior Cycle Science, Leaving Certificate): a raised bog, Newgrange, a rocky shore, the Burren,
a hedgerow, a potato plant, a cow, a wind turbine, Turlough Hill, the rocks of Ireland, the Birr telescope, Callan's induction coil, Cockcroft and Walton's accelerator."""
import json, math, os
from pics_sci import P, E, R, T, HIT, K, cv
B, G, O, RD, SKY = "#7fb8e6", "#7dbb62", "#f0894a", "#c0392b", "#eaf4fb"
def ar(x1, y1, x2, y2, c, w=7):
    a = math.atan2(y2 - y1, x2 - x1); h = 6 + w * 1.2
    return P("M%g,%gL%.1f,%.1f" % (x1, y1, x2 - h * .6 * math.cos(a), y2 - h * .6 * math.sin(a)), "none", w, c) + P("M%.1f,%.1fL%g,%gL%.1f,%.1fZ" % (x2 - h * math.cos(a - .55), y2 - h * math.sin(a - .55), x2, y2, x2 - h * math.cos(a + .55), y2 - h * math.sin(a + .55)), c, 2, c)
PIC = {}
PIC["ie-bog"] = ("Inside a raised bog", R(0, 0, 360, 240, SKY, 0), [
 ("live", "living surface", "is a wet carpet of growing Sphagnum moss", P("M22,112Q96,48 180,46T338,112L330,122Q260,64 180,62T30,122Z", "#8fc36a"), 262, 44),
 ("moss", "moss peat", "is dead moss that has piled up about 1 mm a year", P("M30,122Q100,64 180,62T330,122L336,152Q180,132 24,152Z", "#a8743f"), 118, 108),
 ("oak", "bog wood", "is an old tree kept from rotting because there is no air", P("M196,132L256,112M216,125l8,-20M236,118l16,10", "none", 9, "#4a2f1c") + HIT(226, 118, 36, 14), 286, 106),
 ("fen", "fen peat", "is older and darker, made from reeds and sedges", P("M24,152Q180,132 336,152L330,178Q180,164 30,178Z", "#6b4529"), 106, 164),
 ("mud", "lake mud", "settled in the shallow lake left after the Ice Age", P("M30,178Q180,164 330,178L312,196Q180,190 48,196Z", "#b9b39c"), 258, 184),
 ("clay", "clay and stones", "were dropped by melting ice and hold the water in", P("M0,166L30,178L48,196Q180,190 312,196L330,178L360,166V240H0Z", "#c9a878", 2) + "".join(E(x, 214 + x % 7, 7, 5, "#a8adb0", 1.4) for x in range(20, 356, 34)), 176, 224)])
PIC["ie-newgrange"] = ("Sunrise at Newgrange in December", R(0, 0, 360, 240, "#dfeaf5", 0) + P("M0,186H360V240H0Z", "#c9a878", 0), [
 ("sun", "low winter Sun", "rises in the south-east at its lowest point of the year", E(26, 152, 19, 19, "#f7c948") + P("M0,168Q30,158 62,176V188H0Z", "#9cc97a", 2), 40, 118),
 ("ray", "beam of light", "travels in a straight line to the back of the tomb", P("M44,152L262,172", "none", 7, "#f2b632"), 82, 138),
 ("mound", "grass-covered mound", "is made of layers of stones and turf", P("M116,186L122,120Q206,38 316,96Q350,118 352,186Z", "#7dbb62"), 232, 84),
 ("quartz", "white quartz wall", "reflects a lot of light", P("M110,186L118,118H136L132,186Z", "#fff"), 74, 224),
 ("box", "roof box", "is a small opening above the door that lets the light in", R(130, 144, 26, 13, "#4a5a66") + HIT(143, 150, 20, 11), 160, 122),
 ("pass", "stone passage", "is 19 metres long and slopes gently upwards", P("M134,186V164L232,166V178L134,186Z", "#8b9194"), 186, 204),
 ("cham", "chamber", "is lit for about 17 minutes if the sky is clear", P("M232,182V140Q256,108 284,140V182Z", "#4a4038") + P("M236,171L280,174", "none", 6, "#f2b632"), 284, 220)])
PIC["ie-shore"] = ("A rocky shore at low tide", R(0, 0, 360, 240, SKY, 0) + P("M0,190H360V240H0Z", B, 0), [
 ("lich", "lichens", "live above the waves, where only spray reaches", P("M250,46Q300,26 360,30V76H262Z", "#d8b640"), 306, 52),
 ("chan", "channel wrack", "curls up to hold water and can stay dry for days", P("M204,92Q246,58 262,76H360V104H214Z", "#a3a04a"), 300, 90),
 ("barn", "barnacles and limpets", "clamp shut or cling tight when the tide is out", P("M150,128Q190,86 214,104H360V138H160Z", "#a8adb0") + "".join(P("M%d,132l7,-12l7,12Z" % x, "#fff", 1.6) for x in range(178, 350, 24)), 262, 113),
 ("blad", "bladder wrack", "has air pockets that lift it to the light", P("M96,164Q130,122 160,138H360V172H104Z", "#6f8a3e") + "".join(E(x, 154, 4.5, 3.5, "#c9d08a", 1.2) for x in range(130, 350, 22)), 250, 164),
 ("pool", "rock pool", "gets warmer and saltier on a sunny day", E(64, 178, 46, 13, "#8cd0dc"), 58, 150),
 ("kelp", "kelp", "needs to be under water nearly all the time", P("M36,238Q30,214 44,198M66,238Q74,214 60,200M96,238Q90,214 108,202M130,238Q140,216 126,202", "none", 9, "#7a5a2a") + HIT(84, 220, 60, 18), 190, 212)])
PIC["ie-burren"] = ("Water in the Burren", R(0, 0, 360, 240, SKY, 0) + P("M0,86H236L262,118H360V240H0Z", "#c4cbce", 2) + P("M0,128H250M0,168H330M0,206H360", "none", 1.6, "#98a2a7"), [
 ("rain", "rain", "picks up carbon dioxide and becomes a weak acid", P("M40,22q16,-20 34,-4q22,-10 26,10q-4,12 -18,10H48q-20,-2 -8,-16Z", "#c9d2d8") + P("M50,46l-5,14M68,46l-5,14M86,46l-5,14", "none", 3.4, "#2f7fc1") + HIT(68, 34, 34, 28), 128, 28),
 ("clint", "clints", "are the flat blocks of limestone left between the cracks", "".join(R(x, 78, 40, 13, "#dfe5e8", 2.2) for x in (8, 62, 116, 170)), 138, 62),
 ("grike", "grikes", "are cracks widened by rainwater, where ferns and gentians grow", "".join(P("M%d,82V120" % x, "none", 6, "#5a6469") for x in (55, 109, 163)) + HIT(109, 106, 60, 12), 206, 108),
 ("cave", "cave", "was dissolved by an underground stream", P("M66,196Q70,146 122,146Q172,146 178,196Z", "#4a5a66") + "".join(P("M%d,150v%d" % (x, h), "none", 4, "#dfe5e8") for x, h in ((96, 14), (118, 20), (142, 12))), 122, 178),
 ("riv", "underground river", "carries the water away, so there are few rivers on top", P("M55,122L70,150V196H262L304,178", "none", 7, "#2f7fc1"), 214, 212),
 ("tur", "turlough", "is a lake that fills in winter and empties through the ground in summer", P("M272,132Q312,176 352,132Z", B), 312, 116)])
PIC["ie-hedge"] = ("An Irish hedgerow", R(0, 0, 360, 240, SKY, 0) + P("M0,204H360V240H0Z", "#9cc97a", 0), [
 ("ash", "ash tree", "gives a perch for birds and holes for bats", R(56, 78, 13, 130, "#8b6a45") + E(62, 58, 46, 36, G), 62, 58),
 ("haw", "hawthorn", "has thorns that keep nests safe and berries (haws) for winter", P("M120,204Q112,120 164,106Q214,92 252,120Q276,146 266,204Z", "#5d9a4a") + "".join(E(x, y, 4, 4, RD, 1) for x, y in ((146, 136), (170, 124), (196, 130), (222, 124), (240, 144), (160, 158), (212, 152))), 190, 88),
 ("ivy", "ivy", "flowers in autumn, when bees find little other nectar", "".join(P("M%d,%dq8,-8 12,0q0,8 -8,10Z" % (x, y), "#2e6b3a", 1.4) for x, y in ((52, 120), (62, 132), (52, 146), (62, 160), (52, 174), (62, 186))) + HIT(62, 152, 16, 40), 26, 152),
 ("bram", "bramble", "gives blackberries and thick cover", P("M250,204Q278,140 318,176M264,204Q300,160 338,196", "none", 5, "#7a4a6a") + "".join(E(x, y, 6, 6, "#3a2350", 1.4) for x, y in ((290, 160), (308, 168), (322, 180), (300, 182))), 306, 136),
 ("bank", "earth bank", "is where wrens, wood mice and bees make homes", P("M92,206Q188,168 288,206L298,222H82Z", "#a5805a"), 178, 196),
 ("mar", "field edge left uncut", "lets wild flowers grow for insects", "".join(P("M%d,234v-20" % x, "none", 2.4, "#4f7f3a") + E(x, 212, 5, 5, c, 1.4) for x, c in ((18, "#f7c948"), (36, "#fff"), (54, "#e08ab8"), (308, "#f7c948"), (326, "#fff"), (344, "#e08ab8"))) + HIT(330, 222, 28, 16) + HIT(36, 222, 28, 16), 196, 230)])
PIC["ie-potato"] = ("A potato plant", R(0, 0, 360, 112, SKY, 0) + R(0, 112, 360, 128, "#b98f5f", 0), [
 ("flow", "flowers", "can make seeds after insects visit", "".join(P("M%d,%dl4,-9l4,9l9,0l-7,6l3,9l-9,-5l-9,5l3,-9l-7,-6Z" % (x, y), "#fff", 1.6) + E(x + 4, y + 4, 2.6, 2.6, "#f2b632", 1) for x, y in ((166, 20), (190, 14))) + HIT(180, 20, 28, 16), 240, 16),
 ("leaf", "leaves", "use sunlight to make sugar", "".join(E(x, y, 26, 13, "#5d9a4a", 2.2, K, r) for x, y, r in ((116, 58, 20), (248, 58, -20), (132, 88, 8), (232, 88, -8))), 296, 66),
 ("stem", "stem", "holds the leaves up and carries water and sugar", P("M180,146V34M180,92L128,60M180,92L236,60M180,108L146,90M180,108L218,90", "none", 7, "#7dbb62"), 180, 74),
 ("root", "roots", "take in water and minerals", "".join(P("M180,146q%d,%d %d,%d" % (a, 26, b, 78), "none", 2.6, "#f3e2c0") for a, b in ((-8, -26), (0, 0), (8, 24))) + HIT(180, 214, 30, 16), 236, 222),
 ("tub", "new potatoes (tubers)", "swell up under the ground and store food", "".join(E(x, y, a, b, "#e0b064", 2.4, K, r) for x, y, a, b, r in ((92, 162, 26, 18, -12), (270, 164, 28, 19, 10), (64, 202, 20, 14, 6), (300, 206, 20, 14, -8))) + P("M176,146Q140,146 114,158M184,146Q220,146 246,160M118,176L84,196M254,180L284,200", "none", 3, "#e8d6ac"), 84, 128),
 ("old", "old seed potato", "was planted in spring and is now used up", E(180, 154, 19, 13, "#8b6a45"), 236, 136)])
PIC["ie-cow"] = ("A Friesian cow", R(0, 0, 360, 240, SKY, 0) + P("M0,196H360V240H0Z", G, 0), [
 ("tail", "tail", "swishes the flies away", P("M296,82Q326,96 318,150", "none", 7, "#fff") + P("M296,82Q326,96 318,150M318,150l-7,18h14Z", "#3b4048", 2.4), 334, 176),
 ("body", "big belly", "holds a stomach with four parts for grass", P("M112,82Q200,56 292,78Q306,110 292,142Q206,164 118,144Q96,112 112,82Z", "#fff") + P("M150,74q38,-10 46,12q-6,30 -34,28q-26,-14 -12,-40ZM236,72q40,-4 56,10q6,34 -20,40q-40,-10 -36,-50Z", "#3b4048", 0), 212, 124),
 ("leg", "legs", "carry her out to the field", "".join(R(x, 136, 14, 62, "#fff") for x in (124, 154, 244, 274)), 92, 176),
 ("hoof", "hooves", "are hard feet, split in two", "".join(P("M%d,196h20v12h-20ZM%d,196v12" % (x, x + 10), "#4a4038") for x in (121, 151, 241, 271)), 96, 218),
 ("udd", "udder", "makes milk for the calf", P("M214,148Q230,176 250,148Z", "#f2b8b0"), 214, 176),
 ("head", "head", "has a rough tongue that pulls the grass", P("M112,86L78,62Q48,64 38,104Q34,124 52,126Q74,124 88,112L116,110Z", "#3b4048") + E(47, 114, 14, 11, "#f2b8b0") + E(66, 84, 4.5, 4.5, "#fff", 2), 54, 146),
 ("ear", "ear", "turns to catch sounds", P("M82,66q26,-24 36,-10q-6,20 -30,20Z", "#3b4048"), 112, 30)])
PIC["ie-turbine"] = ("Inside a wind turbine", R(0, 0, 360, 240, SKY, 0) + P("M0,222Q180,196 360,222V240H0Z", G, 2), [
 ("blade", "blades", "are pushed round by the moving air", P("M74,92Q52,40 68,4Q90,46 82,92ZM74,96Q40,146 22,196Q62,166 86,104Z", "#fff"), 42, 118),
 ("hub", "hub", "joins the blades to the shaft", E(80, 96, 16, 18, "#c0c7cb"), 112, 58),
 ("gear", "gearbox", "makes a fast turn out of a slow one", R(128, 74, 48, 44, "#f0894a", 2.4, 4) + E(144, 96, 13, 13, "#fff", 2) + E(164, 96, 7, 7, "#fff", 2), 152, 136),
 ("shaft", "shafts", "pass the turning movement along", P("M96,96H128M176,96H208", "none", 9, "#5a6469") + HIT(192, 96, 16, 12), 196, 58),
 ("gen", "generator", "changes kinetic energy into electrical energy", R(208, 68, 66, 56, "#f2b632", 2.4, 5) + T(241, 97, "G", 26), 246, 50),
 ("tow", "tower", "lifts the blades to where the wind is stronger and steadier", P("M224,128H258L268,224H214Z", "#dfe5e8"), 172, 190),
 ("cab", "cable to the grid", "carries the electricity to homes", P("M241,124V228H356", "none", 5, RD), 318, 214)])
PIC["ie-hydro"] = ("Turlough Hill: storing energy with water", R(0, 0, 360, 240, SKY, 0) + P("M0,212L28,66H132L176,120L232,178H360V240H0Z", "#b9a58c", 2), [
 ("up", "upper lake", "stores gravitational potential energy on top of the mountain", P("M38,62H124L112,86H50Z", B), 82, 44),
 ("tun", "tunnel", "lets water fall when people need electricity", P("M84,86V150L170,186", "none", 13, "#4f9fd5"), 56, 130),
 ("tur", "pump-turbine", "spins one way to make electricity and the other way to pump water up", E(184, 190, 21, 21, "#dfe5e8") + "".join(P("M184,190L%.0f,%.0f" % (184 + 17 * math.cos(a), 190 + 17 * math.sin(a)), "none", 4) for a in [i * math.pi / 3 for i in range(6)]), 178, 226),
 ("gen", "generator", "turns movement into electricity", P("M184,168V156", "none", 7) + R(162, 118, 44, 38, "#f2b632", 2.4, 5) + T(184, 138, "G", 20), 184, 104),
 ("low", "lower lake", "holds the water until night, when it is pumped back up", P("M232,182H352L340,206H246Z", B) + P("M204,192H244", "none", 9, "#4f9fd5"), 296, 220),
 ("line", "power lines", "join the station to the national grid", P("M206,130L300,60M286,178L300,40L314,178M276,60H324M282,80H318", "none", 4), 300, 24)])
_u = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../map_data/uk.json")))
def _at(lon, lat): return 0, 6 + (55.45 - lat) * 56
def _x(lon): return 66 + (lon + 10.6) * 56 * .6
def _land():
    o = ""
    for n in ("Ireland", "Northern Ireland"):
        for r in _u[n]:
            if len(r) > 12: o += "M" + "L".join("%.1f,%.1f" % (_x(p[0]), _at(*p)[1]) for p in r) + "Z"
    return o
def _r(lon, lat, a, b, c): return E(round(_x(lon), 1), round(_at(lon, lat)[1], 1), a, b, c, 2)
PIC["ie-rocks"] = ("Rocks of Ireland", R(0, 0, 360, 240, "#cfe6f5", 0) + P(_land(), "#dcebc6", 1.4, "#6d8a5a"), [
 ("bas", "basalt of Antrim", "cooled quickly from lava, into columns at the Giant’s Causeway", _r(-6.35, 54.98, 13, 12, "#5a6469"), 266, 22),
 ("mar", "Connemara marble", "is limestone changed by heat and pressure", _r(-9.75, 53.48, 11, 8, "#6fb08a"), 52, 108),
 ("lim", "limestone of the Burren", "is made of shells from a warm, shallow sea", _r(-9.0, 53.02, 11, 9, "#c4cbce"), 58, 142),
 ("gra", "granite of Wicklow", "cooled slowly deep underground, so its crystals are big", _r(-6.45, 53.0, 9, 14, "#e39a8a"), 278, 146),
 ("san", "sandstone of Kerry", "is desert and river sand pressed into rock", _r(-9.75, 52.02, 14, 8, RD), 58, 206),
 ("coal", "shale and coal of Kilkenny", "are mud and swamp plants buried long ago", _r(-7.2, 52.78, 8, 7, "#4a4038"), 266, 184)])
PIC["ie-birr"] = ("The great telescope at Birr", R(0, 0, 360, 240, "#26365a", 0) + "".join(E(x, y, 1.8, 1.8, "#fff", 0) for x, y in ((30, 30), (80, 56), (130, 22), (300, 90), (330, 60), (210, 20))) + P("M0,206H360V240H0Z", "#5d8a4a", 0), [
 ("gal", "spiral galaxy", "sends light that has travelled for millions of years", P("M314,30q-8,-12 -20,-4q-10,10 4,18q20,4 26,-12q2,-22 -20,-24", "none", 4, "#f7e3b0") + HIT(308, 32, 26, 22), 300, 62),
 ("wall", "stone walls", "hold the tube, so it can only turn a little east or west", P("M52,206V92H78V206ZM250,206V92H276V206Z", "#a8adb0") + P("M52,120H78M52,150H78M52,180H78M250,120H276M250,150H276M250,180H276", "none", 1.6), 308, 150),
 ("tube", "wooden tube", "keeps stray light out", P("M92,166L212,62L238,92L118,196Z", "#8b5a34"), 128, 124),
 ("mir", "big curved mirror", "collects the light and brings it to a focus", P("M92,166L118,196Q96,206 88,190Q82,176 92,166Z", "#dfe5e8"), 104, 220),
 ("eye", "eyepiece", "magnifies the image at the side of the tube", R(196, 88, 24, 13, "#f2b632", 2.4, 3) + HIT(206, 94, 20, 14), 178, 64),
 ("ray", "path of the light", "comes in, bounces off the mirror and meets at the focus", P("M288,44L224,80", "none", 5, "#f7e06a"), 204, 40)])
PIC["ie-callan"] = ("Callan’s induction coil", R(0, 0, 360, 240, "#f4f6f8", 0), [
 ("bat", "battery", "pushes a direct current through the first coil", R(16, 178, 70, 38, "#c9d2d8", 2.4, 4) + T(36, 197, "+", 22) + T(68, 196, "−", 22), 50, 228),
 ("sw", "breaker", "switches the current on and off again and again", P("M50,178V132H74M104,132H120", "none", 4) + P("M74,132L104,116", "none", 5, O) + HIT(88, 124, 22, 16), 72, 100),
 ("core", "iron core", "makes the magnetic field much stronger", R(112, 118, 180, 14, "#8b9194", 2.4, 3), 322, 126),
 ("pri", "primary coil (few turns)", "makes a changing magnetic field", "".join(P("M%d,104q12,21 0,42" % x, "none", 7, RD) for x in (130, 146, 162)), 110, 164),
 ("sec", "secondary coil (many turns)", "has a very high voltage induced in it", "".join(P("M%g,96q14,29 0,58" % x, "none", 2.6, "#2f7fc1") for x in [190 + i * 5 for i in range(17)]) + HIT(232, 125, 46, 32), 250, 184),
 ("spk", "spark gap", "shows the high voltage by making sparks in air", P("M192,96V52H222M274,96V52H252", "none", 3.4) + P("M224,52l8,-7l3,12l6,-11l3,10l7,-4", "none", 3.4, "#f0a51e") + E(222, 52, 5, 5, "#5a6469") + E(254, 52, 5, 5, "#5a6469") + HIT(238, 52, 24, 14), 238, 26)])
PIC["ie-walton"] = ("Splitting the atom: Cockcroft and Walton", R(0, 0, 360, 240, "#f4f6f8", 0), [
 ("src", "source of protons", "makes protons from hydrogen gas", R(126, 10, 56, 34, "#f2b632", 2.4, 6) + T(154, 27, "H⁺", 17), 252, 26),
 ("hv", "high-voltage supply", "gives up to about 700 000 V using capacitors and diodes", R(14, 58, 62, 122, "#c9d2d8", 2.4, 5) + P("M24,82H66M24,92H66M24,116H66M24,126H66M24,150H66M24,160H66", "none", 3.6, "#2f7fc1") + P("M76,70H128", "none", 4), 58, 196),
 ("tube", "accelerating tube", "has no air in it, so the protons don’t hit anything", R(130, 44, 48, 122, "#dff0fb", 2.4, 3) + P("M130,84H178M130,124H178", "none", 4, "#8b9194"), 240, 64),
 ("beam", "beam of protons", "speeds up as it passes each gap", P("M154,48V184", "none", 6, RD) + P("M146,150L154,166L162,150Z", RD, 1, RD), 232, 112),
 ("li", "lithium target", "is hit by a proton and splits into two alpha particles", P("M134,206L172,184L178,194L140,216Z", "#a8adb0"), 176, 228),
 ("alp", "alpha particles", "fly off in opposite directions", ar(166, 194, 232, 172, "#2e8b57", 5) + E(238, 170, 7, 7, "#2e8b57") + ar(146, 206, 92, 226, "#2e8b57", 5), 226, 150),
 ("scr", "zinc sulfide screen", "gives a tiny flash for each alpha particle", R(258, 134, 13, 68, "#bfe3c0", 2.4, 2) + P("M252,168l-7,-6M252,174l-8,4", "none", 2.6, "#f0a51e"), 304, 216)])
PIC["ie-swan"] = ("A mute swan", R(0, 0, 360, 240, SKY, 0) + P("M0,150H360V240H0Z", B, 0), [
 ("neck", "long neck", "reaches down to the water plants", P("M112,142Q64,108 82,58Q92,28 116,38Q104,52 106,72Q104,100 146,118Z", "#fff"), 56, 116),
 ("beak", "orange beak", "tears up plants", P("M92,42L56,58L92,60Z", O) + P("M94,40q8,-8 12,2l-10,8Z", K, 1), 42, 38),
 ("wing", "wing", "is big enough to lift a heavy bird", P("M150,112Q210,70 296,92Q268,136 196,146Q160,140 150,112Z", "#eef1f3"), 232, 78),
 ("body", "body with waterproof feathers", "floats and stays warm", P("M112,142Q130,112 160,112Q196,146 268,130L306,112Q306,160 246,170H156Q122,166 112,142Z", "#fff"), 214, 158),
 ("foot", "webbed feet", "push the water back like paddles", P("M176,170V200l-20,12h34l6,-8M224,170V200l-20,12h34l6,-8", "#4a4038", 3), 276, 206)])
WEB = {
 "ie-hedgerow": (["hawthorn@plant; blackberry@plant", "caterpillar@caterpillar; wood mouse@mouse; snail@snail", "wren@bird; badger; hedgehog@hedgehog", "long-eared owl@owl"],
                 "hawthorn>caterpillar hawthorn>woodmouse blackberry>woodmouse blackberry>snail caterpillar>wren caterpillar>hedgehog snail>hedgehog snail>badger woodmouse>long-earedowl wren>long-earedowl"),
 "ie-bog": (["heather@plant; bog cotton@grass", "red grouse@bird; Irish hare@rabbit; moth@butterfly", "common frog@frog; fox@fox; lizard", "hen harrier@hawk"],
            "heather>redgrouse heather>Irishhare bogcotton>Irishhare heather>moth moth>commonfrog moth>lizard Irishhare>fox redgrouse>fox redgrouse>henharrier commonfrog>henharrier lizard>henharrier"),
 "ie-shore": (["seaweed@kelp; plankton@plankton", "periwinkle@snail; limpet@snail; mussel", "dog whelk@snail; shore crab@crab", "otter; herring gull@bird"],
              "seaweed>periwinkle seaweed>limpet plankton>mussel limpet>dogwhelk mussel>dogwhelk periwinkle>shorecrab mussel>shorecrab shorecrab>otter shorecrab>herringgull dogwhelk>herringgull"),
 "ie-lough": (["algae@plankton; pondweed@plant", "mayfly nymph@bug; freshwater shrimp@shrimp; water snail@snail", "brown trout@fish; perch@fish", "pike@fish; heron@bird"],
              "algae>mayflynymph algae>watersnail pondweed>watersnail pondweed>freshwatershrimp mayflynymph>browntrout freshwatershrimp>browntrout mayflynymph>perch freshwatershrimp>perch watersnail>browntrout browntrout>pike perch>pike browntrout>heron perch>heron"),
}
CV = {
 "ie-day": cv("January → December", "hours of daylight in Dublin", [[0, 8], [22, 45], [47, 95], [72, 45], [97, 6], [100, 7]], [["Move the ball to the <b>longest day</b> in Ireland.", 42, 52, "The summer solstice is about 21 June: around 17 hours of daylight in Dublin."], ["Move the ball to the time of <b>the sunrise at Newgrange</b>, the shortest day.", 92, 100, "The winter solstice is about 21 December: only about 7½ hours of daylight in Dublin."], ["Move the ball to a time in <b>spring</b> when day and night are about equal.", 18, 27, "The spring equinox is about 20 March. The other one is about 22 September."]], sm=1),
 "ie-kettle": cv("time →", "temperature of the water", [[0, 10], [48, 88], [62, 88], [80, 56], [100, 34]], [["A kettle is filled and switched on. Move the ball to where the water is <b>boiling</b>.", 49, 62, "The line is flat at 100 °C: the energy now turns water into steam."], ["Move the ball to where the tea is <b>cooling down</b> in the kitchen.", 64, 100, "Heat moves from the hot water to the cooler room. It cools fastest at the start."]], sm=1),
 "ie-demand": cv("midnight → midnight", "electricity used in Ireland", [[0, 38], [17, 20], [35, 66], [52, 70], [75, 95], [88, 72], [100, 42]], [["A winter weekday. Move the ball to the time when we use the <b>most electricity</b>.", 69, 81, "Around 5 p.m. to 7 p.m. people cook, switch on lights and heat their homes."], ["Move the ball to the best time to <b>pump water back up</b> Turlough Hill.", 8, 26, "At night little electricity is used, so spare power can lift the water to the upper lake."]], sm=1),
}
IC = {"badger": E(0, 0, 26, 21, "#fff", 2.2) + P("M-16,-16Q-8,0 -14,14Q-24,8 -25,-4ZM16,-16Q8,0 14,14Q24,8 25,-4Z", K, 1) + E(0, 16, 6, 4.5, K, 0) + E(-15, -1, 2, 2, "#fff", 0) + E(15, -1, 2, 2, "#fff", 0),
 "potato": E(0, 2, 27, 19, "#e0b064", 2.2, K, -10) + "".join(E(x, y, 1.8, 1.2, "#8b6a45", 0) for x, y in ((-12, -2), (2, 8), (10, -6))),
 "sliotar": E(0, 0, 21, 21, "#fff", 2.2) + P("M-15,-14Q0,2 -14,15M15,-14Q0,2 14,15", "none", 2.6), "hurley": P("M-4,-32H4L6,4Q22,12 14,26Q-4,32 -10,16Q-6,4 -4,-32Z", "#e8c98a", 2.2) + P("M-8,14Q4,10 15,16", "none", 2.4, "#8b9194"),
 "gate": P("M-32,-18V22M32,-18V22M-32,-14H32M-32,-2H32M-32,10H32M-32,18L32,-14", "none", 3.4, "#8b9194"), "swan": P("M-20,8Q-34,-6 -26,-22Q-18,-28 -14,-20Q-22,-10 -10,0Q10,-12 32,-6Q28,18 4,18Q-14,18 -20,8Z", "#fff", 2.2) + P("M-26,-20l-10,4l10,3Z", O, 1.6),
 "bogcotton": P("M-12,28L-10,-6M4,28L6,-14M18,28L14,-2", "none", 2.6, "#5d9a4a") + "".join(E(x, y, 9, 8, "#fff", 2) for x, y in ((-10, -12), (6, -20), (15, -8))), "shamrock": E(-10, -4, 11, 10, "#4f9a4a", 2) + E(10, -4, 11, 10, "#4f9a4a", 2) + E(0, -18, 11, 10, "#4f9a4a", 2) + P("M0,0Q2,16 10,26", "none", 4, "#4f9a4a"),
 "turf": R(-30, 4, 28, 14, "#6b4529", 2.2, 3) + R(2, 4, 28, 14, "#6b4529", 2.2, 3) + R(-14, -12, 28, 14, "#7a5030", 2.2, 3), "otter": P("M-34,12Q-14,-10 12,-6Q18,-20 30,-14Q38,-6 28,2Q18,16 -10,14Z", "#8a5f3a", 2.2) + E(28, -8, 2, 2, K, 0), "salmon": P("M-30,0Q-8,-20 18,-4L32,-14V14L18,4Q-8,20 -30,0Z", "#f0a08a", 2.2) + E(-18, -2, 2.4, 2.4, K, 0) + "".join(E(x, -7, 1.6, 1.6, K, 0) for x in (-6, 2, 10))}
for _k, (_t, _b, _p) in PIC.items():
    PIC[_k] = (_t, _b, [q[:4] + (max(len(q[1]) * 3.8 + 4, min(356 - len(q[1]) * 3.8, q[4])), q[5]) for q in _p])
