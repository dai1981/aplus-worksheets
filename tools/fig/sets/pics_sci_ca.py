"""Pictures and food webs for science in Ontario (The Ontario Curriculum: Science and Technology 1-8, SNC1W, SNC2D, SBI/SCH/SPH): soil layers, the Great Lakes, flight,
structures and mechanisms, water treatment, Canadarm2, the greenhouse effect, mitosis, a nephron, a galvanic cell. Same form as pics_sci.PIC and WEB."""
import math
from pics_sci import P, E, R, T, HIT, K
B, G, O, RD = "#7fb8e6", "#7dbb62", "#f0894a", "#c0392b"
def ar(x1, y1, x2, y2, c, w=9):
    a = math.atan2(y2 - y1, x2 - x1); h = 17
    return P("M%g,%gL%g,%g" % (x1, y1, x2 - 10 * math.cos(a), y2 - 10 * math.sin(a)), "none", w, c) + P("M%.1f,%.1fL%g,%gL%.1f,%.1fZ" % (x2 - h * math.cos(a - .55), y2 - h * math.sin(a - .55), x2, y2, x2 - h * math.cos(a + .55), y2 - h * math.sin(a + .55)), c, 2, c)
PIC = {}
PIC["ca-soil"] = ("A cut through the soil", R(0, 0, 360, 44, "#e4f2fc", 0), [
 ("lit", "leaf litter", "is made of dead leaves that decomposers will break down", R(0, 44, 360, 16, "#c98a3b", 2) + "".join(E(x, 44 + (x // 20) % 2 * 5, 11, 4, "#d9702e", 1.4, K, x % 50 - 25) for x in range(12, 360, 23)) + HIT(180, 48, 180, 12), 60, 24),
 ("top", "topsoil", "is dark, full of humus and the best layer for growing crops", R(0, 60, 360, 58, "#5e4630", 2), 300, 90),
 ("worm", "earthworm", "makes tunnels that let air and water into the soil", P("M96,88q12,-18 24,0t24,0t24,0", "none", 9, "#e79a9a") + HIT(132, 88, 46, 15), 130, 108),
 ("sub", "subsoil", "is lighter and holds clay and minerals washed down from above", R(0, 118, 360, 48, "#b5835a", 2), 180, 142),
 ("par", "broken rock", "is parent material that slowly turns into new soil", R(0, 166, 360, 34, "#cdb79a", 2) + "".join(E(x, 183 + (x // 30) % 2 * 6 - 3, 13, 8, "#a8adb0", 1.6) for x in range(18, 360, 33)), 180, 184),
 ("bed", "bedrock", "is solid rock, such as the granite of the Canadian Shield", R(0, 200, 360, 40, "#8b9194", 2), 180, 221)])
PIC["ca-lakes"] = ("The Great Lakes", R(0, 0, 360, 240, "#e6efd9", 0) + T(268, 40, "Ontario", 17, "#6d8a5a") + T(50, 206, "U.S.A.", 14, "#6d8a5a"), [
 ("sup", "Lake Superior", "is the largest and deepest of the five", P("M10,76L35,71L43,80L71,70L82,58L92,56L82,71L102,83L120,83L149,76L157,83L153,60L149,42L125,22L100,20L82,27L67,30L45,47L24,63Z", B, 2), 96, 50),
 ("mic", "Lake Michigan", "is the only one that lies entirely in the United States", P("M100,216L94,198L93,171L100,143L90,135L104,118L120,99L141,95L152,102L145,116L125,132L120,157L125,182L118,207L110,215Z", B, 2), 54, 170),
 ("hur", "Lake Huron", "holds Manitoulin Island and has Georgian Bay on its east side", P("M157,100L169,96L188,94L218,96L231,98L247,118L251,129L243,138L227,132L220,118L221,138L213,163L200,179L194,154L180,160L171,160L180,149L182,124L167,110Z", B, 2), 214, 84),
 ("eri", "Lake Erie", "is the shallowest and warmest of the five", P("M179,215L194,221L214,221L237,208L263,193L269,183L243,186L239,190L221,189L208,201L198,208L186,204Z", B, 2), 250, 226),
 ("ont", "Lake Ontario", "comes after Niagara Falls and has Toronto on its north shore", P("M251,172L265,171L296,172L321,164L319,149L302,154L282,153L259,161Z", B, 2), 300, 134),
 ("nia", "Niagara River", "carries the water over the Falls", P("M269,183L265,172", "none", 5, "#2f7fc1") + HIT(268, 178, 12, 12), 312, 186),
 ("stl", "St. Lawrence River", "takes the water on to the Atlantic Ocean", P("M318,149L335,131L357,113", "none", 5, "#2f7fc1") + HIT(334, 134, 14, 18), 290, 106)])
PIC["ca-plane"] = ("The four forces of flight", R(0, 0, 360, 240, "#e4f2fc", 0) + P("M96,122C104,106 126,104 150,104H226L250,78H264L256,112C262,118 262,126 254,132H120C104,132 96,130 96,122Z", "#fff") + P("M160,122L206,122L232,144H196Z", "#cfdbe2") + P("M92,98V146", "none", 4) + "".join(R(x, 110, 9, 8, "#9fd0f0", 1.4, 2) for x in (124, 142, 160, 178, 196)), [
 ("lift", "lift", "pushes the plane up and is made by air moving over the wings", ar(180, 100, 180, 22, "#2e8b57") + HIT(180, 58, 18, 40), 216, 40),
 ("wt", "weight", "is the pull of gravity", ar(180, 148, 180, 222, RD) + HIT(180, 190, 18, 36), 222, 200),
 ("thr", "thrust", "comes from the propeller and moves the plane forward", ar(84, 122, 14, 122, O) + HIT(48, 122, 38, 16), 48, 92),
 ("drag", "drag", "is air resistance that slows the plane down", ar(268, 122, 344, 122, "#7a5aa6") + HIT(306, 122, 40, 16), 310, 92)])
PIC["ca-bridge"] = ("A suspension bridge", R(0, 0, 360, 240, "#e4f2fc", 0) + R(0, 196, 360, 44, B, 0), [
 ("cab", "main cable", "is pulled tight: it is in tension", P("M6,132L86,44Q180,150 274,44L354,132", "none", 6, RD), 180, 74),
 ("han", "hangers", "carry the weight of the road up to the main cable", "".join(P("M%d,%.0fV146" % (x, 44 + 53 * (1 - ((x - 180) / 94) ** 2)), "none", 3, "#7a5aa6") for x in range(106, 262, 18)) + HIT(180, 124, 78, 18), 180, 118),
 ("tow", "towers", "are squeezed: they are in compression", R(78, 36, 16, 176, "#a8adb0") + R(266, 36, 16, 176, "#a8adb0"), 42, 52),
 ("dec", "deck", "is the road that carries the live load of cars and trucks", R(0, 146, 360, 13, "#5a6469"), 180, 176),
 ("fou", "foundations", "spread the load into the ground", R(62, 206, 48, 26, "#8b6a45") + R(250, 206, 48, 26, "#8b6a45"), 180, 220),
 ("anc", "anchorages", "hold the ends of the cable so that it can't slip", P("M0,128H18V160H0Z", "#6f7a7f") + P("M360,128H342V160H360Z", "#6f7a7f"), 324, 112)])
def gear(x, y, r, n, f): return "".join(P("M%.1f,%.1fL%.1f,%.1f" % (x + (r - 2) * math.cos(a), y + (r - 2) * math.sin(a), x + (r + 5) * math.cos(a), y + (r + 5) * math.sin(a)), "none", 5) for a in [2 * math.pi * i / n for i in range(n)]) + E(x, y, r, r, f) + E(x, y, 4, 4, K, 0)
PIC["ca-bike"] = ("Mechanisms on a bicycle", P("M92,164L138,96H226L176,164ZM138,96L176,164M226,96L268,164", "none", 7, "#3d7ab8"), [
 ("whe", "wheel and axle", "rolls, so there is much less friction than with sliding", E(92, 164, 54, 54, "none", 7) + E(268, 164, 54, 54, "none", 7) + E(92, 164, 5, 5, K, 0) + E(268, 164, 5, 5, K, 0), 296, 226),
 ("bra", "brake lever", "turns a small pull of your fingers into a strong squeeze", P("M226,96L220,72L248,66", "none", 7) + P("M232,80L254,86", "none", 6, RD) + HIT(240, 80, 22, 18), 296, 66),
 ("sea", "seat post bolt", "is a screw that clamps the seat", P("M138,96L132,68", "none", 7) + P("M108,64Q130,56 152,66L132,72Z", "#5a4334") + R(130, 84, 14, 10, "#f2b632", 2, 3) + HIT(136, 88, 15, 12), 84, 92),
 ("cha", "chain", "carries the motion from the front gear to the back gear", P("M92,152H176M92,176H176", "none", 4, "#6f7a7f") + HIT(136, 152, 24, 7) + HIT(136, 176, 24, 7), 136, 206),
 ("rea", "back gear", "is small, so it turns more often than the pedals", gear(92, 164, 11, 9, "#f2b632"), 50, 224),
 ("fro", "front gear", "is turned by the pedals and drives the chain", gear(176, 164, 18, 14, "#f2b632"), 208, 206)])
PIC["ca-treat"] = ("From the lake to the tap", R(0, 0, 360, 240, "#f4f8fb", 0) + P("M40,120H330", "none", 5, "#4f9fd5"), [
 ("int", "intake and screen", "keeps out fish, sticks and weeds", R(4, 84, 52, 72, B) + "".join(P("M%d,84V156" % x, "none", 2.4) for x in (38, 45, 52)), 64, 62),
 ("coa", "coagulation", "adds a chemical that makes tiny bits of dirt clump together", R(70, 84, 46, 72, "#d8c9a4") + "".join(E(x, y, 5, 4, "#8b6a45", 1) for x, y in ((82, 100), (98, 112), (86, 126), (104, 140), (80, 146))), 70, 176),
 ("set", "settling tank", "lets the heavy clumps sink to the bottom", R(130, 84, 58, 72, "#cfe3ee") + R(131, 140, 56, 15, "#8b6a45", 0), 172, 176),
 ("fil", "filter", "traps small particles in layers of sand and gravel", R(202, 84, 46, 72, "#cfe3ee") + R(203, 104, 44, 26, "#e8cf8f", 0) + R(203, 130, 44, 25, "#a8adb0", 0), 216, 62),
 ("dis", "disinfection", "kills germs with chlorine, ozone or UV light", R(262, 84, 40, 72, "#dff1fb") + T(282, 120, "Cl", 18, "#2e8b57"), 282, 62),
 ("tap", "clean water", "goes to a tower and then to our taps", E(334, 100, 22, 20, B) + P("M324,118L318,170M344,118L350,170", "none", 4) + HIT(334, 130, 20, 40), 312, 190)])
PIC["ca-arm"] = ("Canadarm2 at the space station", R(0, 0, 360, 240, "#16233a", 0) + "".join(E(x, y, 1.5, 1.5, "#fff", 0) for x, y in ((30, 30), (90, 60), (150, 20), (210, 70), (330, 26), (20, 120), (120, 130), (250, 20))), [
 ("sta", "space station", "is the base that the arm holds on to", R(0, 196, 360, 30, "#c9d2d8") + "".join(P("M%d,226L%d,196" % (x, x + 18), "none", 2) for x in range(0, 360, 18)), 290, 214),
 ("sho", "shoulder joints", "turn the whole arm at its base", R(56, 158, 34, 40, "#f2f4f5") + E(73, 152, 16, 16, "#f2b632"), 66, 120),
 ("boom", "booms", "are long, light tubes that reach far", P("M80,142L172,58", "none", 15, "#f2f4f5") + P("M188,58L278,120", "none", 15, "#f2f4f5") + T(126, 100, "", 10), 232, 72),
 ("elb", "elbow joint", "bends the arm in the middle", E(180, 52, 17, 17, "#f2b632"), 180, 22),
 ("wri", "wrist joints", "tilt and turn the hand", E(284, 126, 14, 14, "#f2b632"), 312, 98),
 ("han", "end effector", "is the hand that grips cargo ships and tools", R(271, 140, 26, 26, "#dfe5e8", 2.4, 4) + P("M275,166V178M293,166V178", "none", 5), 236, 158)])
PIC["ca-lift"] = ("A hydraulic lift in a garage", "", [
 ("fl", "liquid", "can't be squeezed and passes the pressure on everywhere", P("M40,130V214H320V118H200V170H88V130Z", "#8cc4ee"), 146, 192),
 ("sp", "small piston", "is pushed a long way with a small force", R(42, 116, 44, 14, "#6f7a7f") + P("M64,116V70", "none", 8, "#6f7a7f"), 116, 92),
 ("fo", "small force", "comes from your hand or a pump", ar(64, 14, 64, 66, RD) + HIT(64, 40, 16, 28), 110, 36),
 ("bp", "large piston", "moves a short way with a large force", R(202, 104, 116, 14, "#6f7a7f"), 260, 136),
 ("car", "car", "is the heavy load that is lifted", P("M210,92C210,74 226,72 234,70L250,50H286L302,72C314,74 314,84 312,92Z", "#e2574c") + E(234, 93, 11, 11, "#3a4348") + E(290, 93, 11, 11, "#3a4348"), 268, 34)])
PIC["ca-green"] = ("The greenhouse effect", R(0, 0, 360, 240, "#dcecf8", 0) + E(28, 28, 32, 32, "#ffd23f", 2, "#e0a100"), [
 ("gas", "greenhouse gases", "absorb infrared radiation and send part of it back", R(0, 82, 360, 34, "#f6d7b0", 0) + "".join(E(x, 99, 5, 5, O, 1) for x in range(20, 360, 34)), 290, 72),
 ("land", "land and water", "take in sunlight and warm up", P("M0,206Q90,192 180,204T360,202V240H0Z", "#8fbf74"), 120, 224),
 ("ice", "ice and snow", "reflect most of the sunlight that hits them", P("M268,204L292,170L312,190L328,176L352,204Z", "#fff"), 310, 224),
 ("sun", "sunlight", "comes in as mostly visible light and passes through the air", ar(56, 48, 132, 192, "#e0a100", 8) + HIT(98, 128, 20, 40), 62, 146),
 ("ir", "infrared radiation", "is heat given off by the warm ground", ar(176, 196, 176, 122, RD, 8) + HIT(176, 158, 16, 34), 206, 180),
 ("back", "heat sent back", "keeps the lower atmosphere warm", ar(222, 118, 246, 182, RD, 8) + HIT(234, 146, 16, 28), 282, 142),
 ("out", "heat to space", "lets the Earth cool down", ar(176, 80, 176, 14, "#a65a9c", 8) + HIT(176, 46, 16, 32), 230, 36)])
def cell(x, y, inner): return E(x, y, 62, 46, "#fdebdc", 2.6) + inner
def chs(L): return "".join(P("M%g,%gl%g,%g" % (x - a, y - b, 2 * a, 2 * b), "none", 6, c) for x, y, a, b, c in L)
c1, c2 = "#d1495b", "#2f7fc1"
PIC["ca-mitosis"] = ("Four phases of mitosis", "", [
 ("pro", "prophase", "is the phase when chromosomes become short, thick and visible", cell(92, 60, chs([(72, 48, 8, 8, c1), (72, 48, 8, -8, c1), (108, 52, 9, 5, c2), (108, 52, 5, -9, c2), (76, 78, 9, 4, c2), (76, 78, 4, -9, c2), (110, 80, 8, 7, c1), (110, 80, 7, -8, c1)])), 92, 14),
 ("met", "metaphase", "is the phase when chromosomes line up in the middle", cell(268, 60, "".join(P("M214,60Q268,%d 322,60" % y, "none", 1.2, "#8a9a92") for y in (18, 40, 80, 102)) + chs([(268, y, 6, 6, c) for y, c in ((28, c1), (48, c2), (70, c1), (92, c2))] + [(268, y, 6, -6, c) for y, c in ((28, c1), (48, c2), (70, c1), (92, c2))])), 268, 14),
 ("ana", "anaphase", "is the phase when sister chromatids are pulled apart", cell(92, 174, "".join(P("M%d,%dl%d,6l%d,6" % (x, y, d, -d), "none", 5, c) for x, d in ((66, -12), (118, 12)) for y, c in ((146, c1), (164, c2), (182, c1), (200, c2)))), 92, 228),
 ("tel", "telophase", "is the phase when two new nuclei form", P("M268,140C246,120 206,132 206,174S246,228 268,208C290,228 330,216 330,174S290,120 268,140Z", "#fdebdc", 2.6) + "".join(E(x, 174, 21, 24, "#ecd9f3") + chs([(x - 5, 166, 6, 3, c1), (x + 6, 178, 3, 7, c2), (x - 5, 184, 6, -3, c1)]) for x in (236, 300)), 268, 212)])
PIC["ca-scope"] = ("A light microscope", R(96, 214, 150, 18, "#4a5a63", 2.4, 6), [
 ("arm", "arm", "is what you hold when you carry the microscope", P("M200,214C262,190 262,104 196,72", "none", 18, "#5f7480"), 284, 142),
 ("eye", "eyepiece", "is what you look through and usually magnifies 10 times", R(132, 8, 34, 26, "#3a4348", 2.4, 3) + R(136, 34, 26, 52, "#dfe5e8"), 96, 22),
 ("obj", "objective lenses", "turn so you can choose 4×, 10× or 40×", R(126, 86, 46, 12, "#3a4348", 2.4, 4) + R(130, 98, 12, 24, "#f2b632", 2) + R(148, 98, 14, 34, "#7fb8e6", 2) + HIT(148, 112, 26, 26), 90, 104),
 ("foc", "focus knobs", "move the stage up and down to make the image sharp", E(228, 178, 17, 17, "#dfe5e8") + E(228, 178, 8, 8, "#3a4348", 1), 290, 194),
 ("sta", "stage", "holds the slide, with clips", R(92, 140, 126, 11, "#3a4348", 2.4, 2) + R(130, 135, 46, 5, "#cfe9f8", 1.4), 58, 146),
 ("lig", "light source", "shines up through the specimen", R(134, 192, 38, 22, "#ffe27a", 2.4, 4) + P("M144,188L138,158M153,188V158M162,188L168,158", "none", 2.4, "#e0a100"), 96, 194)])
PIC["ca-nephron"] = ("A nephron in the kidney", "", [
 ("glo", "glomerulus", "is a ball of capillaries where blood is filtered under pressure", P("M20,34C50,24 60,40 74,52M20,86C50,96 60,80 74,68", "none", 6, RD) + "".join(E(x, y, 11, 11, "none", 4.5, RD) for x, y in ((78, 54), (90, 64), (78, 70), (92, 52))), 44, 110),
 ("bow", "Bowman’s capsule", "collects the filtrate", P("M104,30C58,24 58,96 104,92", "none", 8, "#e0a100"), 96, 14),
 ("pct", "proximal tubule", "reabsorbs glucose, amino acids and most of the water", P("M104,60H124C128,40 142,40 142,58S158,78 162,58S176,40 178,64V96", "none", 11, "#e8b04b"), 136, 122),
 ("loh", "loop of Henle", "builds up the salt gradient in the medulla", P("M178,100V200C178,222 210,222 210,200V104", "none", 9, "#5b9bd5"), 146, 176),
 ("dct", "distal tubule", "makes the final adjustments of salt and pH", P("M210,100V72C212,48 226,48 230,66S246,84 250,64S266,56 274,66H292", "none", 11, "#7dbb62"), 250, 106),
 ("col", "collecting duct", "lets out more water when ADH is present", P("M298,48V226", "none", 15, "#a98cc4"), 250, 160)])
PIC["ca-galv"] = ("A zinc–copper galvanic cell", R(26, 112, 120, 108, "#fff", 2.6, 6) + R(214, 112, 120, 108, "#fff", 2.6, 6) + T(50, 208, "Zn²⁺", 13) + T(304, 208, "Cu²⁺", 13), [
 ("zns", "zinc solution", "gets more concentrated as the cell runs", R(28, 140, 116, 78, "#e8eef1", 0, 4), 118, 232),
 ("cus", "copper(II) solution", "gets paler as the cell runs", R(216, 140, 116, 78, "#7fc4ea", 0, 4), 250, 232),
 ("an", "zinc anode", "is where oxidation happens, and it slowly gets thinner", R(68, 72, 22, 122, "#a8b2b8"), 48, 62),
 ("cat", "copper cathode", "is where reduction happens, and it gains mass", R(270, 72, 22, 122, "#c8763c"), 300, 62),
 ("sb", "salt bridge", "lets ions move so that the charges stay balanced", P("M126,178V102Q126,92 136,92H224Q234,92 234,102V178", "none", 15, "#f0dfa8"), 180, 116),
 ("wir", "wire", "carries electrons from the zinc to the copper", P("M79,72V30H160M200,30H281V72", "none", 5) + E(180, 30, 20, 20, "#fff") + T(180, 30, "V", 17) + HIT(110, 30, 34, 10) + HIT(250, 30, 34, 10), 110, 14)])
PIC["ca-energy"] = ("Two power plants of the cell", "", [
 ("mout", "outer membrane", "surrounds the mitochondrion", E(92, 128, 84, 62, "#f7c19c"), 92, 50),
 ("min", "folded inner membrane", "holds the electron transport chain and ATP synthase", P("M22,128C22,82 60,80 60,106S84,140 84,104S110,82 110,112S134,140 136,108C160,112 162,128 160,142C150,184 128,168 124,150S100,140 98,164S72,178 70,152S40,150 36,164Q22,150 22,128Z", "#fdf0dd", 4, "#c96a2e"), 92, 206),
 ("mat", "matrix", "is where the Krebs cycle takes place", E(92, 140, 34, 13, "#ffd9a8", 1.6) + T(92, 140, "", 10), 92, 140),
 ("cout", "chloroplast membrane", "surrounds the chloroplast", E(270, 128, 84, 62, "#a9d18a"), 270, 50),
 ("str", "stroma", "is where the Calvin cycle builds sugar", E(270, 128, 74, 52, "#dff0cf", 2), 270, 206),
 ("gra", "thylakoids", "capture light and split water", "".join(R(x, y, 34, 8, "#4a8a34", 1.6, 4) for x in (216, 254, 292) for y in (108, 118, 128, 138)), 270, 92)])
WEB = {
 "ca-boreal": (["white spruce@tree; blueberry@plant; twinflower@flower", "red squirrel@squirrel; snowshoe hare@rabbit; moose@deer", "marten; Canada lynx@cat; great horned owl@owl", ], "whitespruce>redsquirrel blueberry>snowshoehare twinflower>snowshoehare blueberry>moose redsquirrel>marten snowshoehare>Canadalynx redsquirrel>greathornedowl snowshoehare>greathornedowl"),
 "ca-wetland": (["cattail@grass; algae@kelp; water lily@flower", "muskrat@mouse; tadpole; mosquito larva@bug", "leopard frog@frog; painted turtle; small perch@fish", "great blue heron@bird; mink"], "cattail>muskrat algae>tadpole algae>mosquitolarva waterlily>muskrat mosquitolarva>leopardfrog mosquitolarva>smallperch tadpole>paintedturtle leopardfrog>greatblueheron smallperch>greatblueheron muskrat>mink"),
 "ca-greatlakes": (["phytoplankton@plankton; algae@kelp", "zooplankton@shrimp; mayfly larva@bug", "yellow perch@fish; rainbow smelt@fish", "lake trout@fish; bald eagle@hawk"], "phytoplankton>zooplankton algae>mayflylarva zooplankton>yellowperch mayflylarva>yellowperch zooplankton>rainbowsmelt rainbowsmelt>laketrout yellowperch>laketrout yellowperch>baldeagle"),
 "ca-field": (["goldenrod@flower; milkweed@leaf; grass@grass", "meadow vole@mouse; monarch caterpillar@caterpillar; grasshopper@bug", "red fox@fox; bobolink@bird; red-tailed hawk@hawk"], "goldenrod>grasshopper milkweed>monarchcaterpillar grass>meadowvole grass>grasshopper meadowvole>redfox grasshopper>bobolink meadowvole>red-tailedhawk"),
}
