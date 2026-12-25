# -*- coding: utf-8 -*-
"""Pictures for science in India (NCERT Our Wondrous World, Curiosity, Exploration): a matka, a thali, a river from glacier to delta, a hand pump,
a solar cooker, the northern night sky, a compost pit."""
from pics_sci import P, E, R, T, HIT, K
from pics_mth_sg import L
B, G, O, RD, SKY, WD, CLAY = "#7fb8e6", "#7dbb62", "#f0894a", "#c0392b", "#eaf4fb", "#a5805a", "#c9703f"
PIC, WEB, CV, IC = {}, {}, {}, {}
PIC["in-matka"] = ("Drinking water in a matka", R(0, 0, 360, 240, "#f7f1e4", 0) + R(0, 206, 360, 34, "#d9c7a0", 0), [
    ("pot", "clay pot", "has tiny holes that let a little water through", P("M118 100Q74 128 92 170Q108 200 160 200Q212 200 228 170Q246 128 202 100Z", CLAY, 2.6) + P("M130 100Q124 84 132 78H188Q196 84 190 100Z", CLAY, 2.6), 66, 118),
    ("lid", "lid", "keeps dust and insects out", E(160, 74, 44, 9, "#8a4a26", 2.4) + E(160, 64, 7, 6, "#8a4a26", 2.2), 160, 46),
    ("wet", "wet outside", "is where water evaporates and takes heat away", "".join(P("M%d %dq-6 10 0 14q6 -4 0 -14Z" % (x, y), B, 1.4) for x, y in ((112, 138), (126, 160), (148, 172), (176, 172), (198, 158), (210, 136))) + HIT(160, 166, 50, 18), 160, 150),
    ("tap", "ladle", "has a long handle, so no hand touches the water", P("M276 36V132", "none", 6, "#8b9194") + P("M262 130H292Q292 156 277 156Q262 156 262 130Z", "#b9c5cc", 2.4), 304, 178),
    ("stand", "stand", "keeps the pot off the floor so that air moves round it", P("M112 192H208M124 192L112 232M196 192L208 232", "none", 7, "#5a4632"), 254, 218)])
PIC["in-thali"] = ("Lunch on a thali", R(0, 0, 360, 240, "#efe3cf", 0) + E(180, 120, 160, 108, "#d7dde0", 3) + E(180, 120, 144, 95, "#e8edef", 1.6), [
    ("rice", "rice", "gives energy (carbohydrate)", P("M96 128Q110 92 144 100Q176 104 172 132Q164 152 132 150Q100 150 96 128Z", "#fffdf4", 2.2) + "".join(E(x, y, 3.4, 1.6, "#eadfbe", 0) for x, y in ((118, 122), (132, 112), (146, 124), (128, 136), (150, 138))), 132, 128),
    ("roti", "roti", "gives energy (carbohydrate) and fibre", E(204, 172, 46, 28, "#e6bd7c", 2.4) + "".join(E(x, y, 5, 3, "#b5813c", 0) for x, y in ((190, 164), (214, 172), (200, 182), (226, 164))), 204, 176),
    ("dal", "dal", "helps the body to grow (protein)", E(232, 92, 30, 22, "#b9c5cc", 2.4) + E(232, 92, 23, 15, "#f2b632", 1.6), 232, 97),
    ("sabzi", "green sabzi", "protects the body (vitamins and minerals)", E(164, 58, 30, 21, "#b9c5cc", 2.4) + E(164, 58, 23, 14, "#4f9a4a", 1.6), 164, 34),
    ("dahi", "dahi (curd)", "has calcium for bones and teeth", E(96, 78, 28, 20, "#b9c5cc", 2.4) + E(96, 78, 21, 13, "#fff", 1.6), 96, 54),
    ("salad", "slices of cucumber and tomato", "bring water, vitamins and fibre", E(280, 140, 13, 13, "#cfe8b5", 2) + E(280, 140, 7, 7, "#eef7e0", 0) + E(262, 128, 12, 12, "#e2574c", 2) + E(296, 126, 12, 12, "#e2574c", 2) + HIT(280, 134, 32, 24), 276, 168)])
PIC["in-river"] = ("From the mountains to the Bay of Bengal", R(0, 0, 360, 240, SKY, 0) + P("M0 110L34 40L70 92L108 24L156 118H360V196H0Z", "#9fb88a", 0) + P("M0 196V240H360V150Q320 176 300 196Q150 200 0 196Z", "#c9d9a0", 0), [
    ("gla", "glacier", "is a river of ice; its melting water starts the river", P("M88 56L108 24L130 66Q118 84 104 78Q94 70 88 56Z", "#fff", 2.4), 176, 34),
    ("src", "fast young river", "runs steeply and cuts a deep valley", P("M108 78Q100 102 122 116Q132 126 128 142", "none", 7, "#2f7fc1") + HIT(116, 110, 20, 30), 62, 128),
    ("tri", "tributary", "is a smaller river that joins the main one", P("M214 118Q206 138 192 152Q184 160 176 164", "none", 6, "#2f7fc1") + HIT(200, 140, 24, 24), 262, 126),
    ("pla", "river in the plains", "is wide and slow and leaves fertile soil", P("M128 142Q130 162 176 164Q222 164 222 184Q222 198 262 198", "none", 12, "#2f7fc1") + HIT(214, 184, 34, 18), 142, 188),
    ("del", "delta", "is flat land where the river splits into many branches", P("M258 190L322 158L334 226Z", "#8fc47a", 2) + P("M260 198L320 172M260 198H326M260 198L322 218", "none", 5, "#2f7fc1"), 262, 228),
    ("sea", "sea", "is where the river ends (its mouth)", P("M322 150H360V240H330Z", "#2f7fc1", 2), 328, 138)])
PIC["in-pump"] = ("A hand pump in a village", R(0, 0, 360, 130, SKY, 0) + R(0, 130, 360, 110, "#c9a878", 0) + R(0, 186, 360, 54, "#8fb7d6", 0), [
    ("han", "handle", "is a lever: a small push lifts the water", P("M166 60L282 34", "none", 9, "#4a5a66") + E(166, 60, 6, 6, "#c9d2d8", 2), 286, 60),
    ("spo", "spout", "lets the water flow into the bucket", P("M150 82H104V96H150Z", "#7f8c99", 2.4), 78, 84),
    ("bod", "pump body", "holds the piston that pulls the water up", R(148, 50, 34, 78, "#7f8c99", 2.6, 4), 214, 100),
    ("pipe", "long pipe", "goes down through soil and rock", P("M160 128H170V210H160Z", "#b9c5cc", 2.2), 210, 156),
    ("gw", "groundwater", "is rain that soaked into the ground", HIT(280, 214, 70, 20) + "".join(P("M%d %dq8 -6 16 0t16 0" % (x, y), "none", 2, "#2f7fc1") for x, y in ((230, 204), (286, 214), (60, 206), (110, 222), (30, 226))), 286, 234),
    ("buc", "bucket", "catches the water", P("M92 106H128L122 134H98Z", O, 2.4) + P("M92 106Q110 90 128 106", "none", 2), 50, 124)])
PIC["in-cooker"] = ("A solar cooker", R(0, 0, 360, 240, SKY, 0) + R(0, 206, 360, 34, "#d9c7a0", 0), [
    ("sun", "Sun", "sends light and heat", E(50, 44, 24, 24, "#f7c948", 2.4) + "".join(L(50 + a * 30, 44 + b * 30, 50 + a * 40, 44 + b * 40, "#f0a93c", 4) for a, b in ((1, 0), (0, 1), (.7, .7), (-.7, .7), (.7, -.7))), 50, 104),
    ("mir", "mirror on the lid", "sends extra sunlight into the box", P("M250 118L292 26L304 32L264 122Z", "#cfe5f5", 2.6), 322, 72),
    ("gl", "glass sheet", "lets light in but keeps the heat inside", P("M112 118H258V127H112Z", "#a9d6ee", 2.2), 180, 98),
    ("box", "black inside", "takes in the most heat", P("M104 127H266V204H104Z", "#c9a06a", 2.6) + P("M116 132H254V192H116Z", "#23272b", 2), 236, 182 + 38),
    ("pot", "cooking pot", "holds the dal and rice", P("M152 156H214V178Q214 186 206 186H160Q152 186 152 178Z", "#8b9194", 2.4) + P("M146 154H220", "none", 5, "#5c666e"), 88, 172)])
PIC["in-sky"] = ("The night sky, looking north", R(0, 0, 360, 240, "#16233f", 0) + "".join(E(x, y, 1.3, 1.3, "#cfd8ea", 0) for x, y in ((30, 30), (80, 90), (140, 20), (200, 60), (330, 150), (300, 90), (20, 130), (240, 140))), [
    ("moon", "Moon", "shines because sunlight falls on it", P("M62 34A26 26 0 1 0 62 86A20 26 0 1 1 62 34Z", "#f4ecc4", 1.6), 40, 112),
    ("sap", "Saptarishi (seven stars)", "is a pattern of stars in the shape of a big spoon", P("M112 84L146 76L172 88L200 98L204 128L252 130L262 100L200 98", "none", 1.6, "#8fa8d0") + "".join(E(x, y, 4.6, 4.6, "#fff6c9", 1) for x, y in ((112, 84), (146, 76), (172, 88), (200, 98), (204, 128), (252, 130), (262, 100))), 156, 152),
    ("pol", "Pole Star (Dhruv Tara)", "stays in the same place and shows the north", P("M292 14l4 10l10 2l-8 7l3 11l-9 -6l-9 6l3 -11l-8 -7l10 -2Z", "#ffe27a", 1.4), 244, 34),
    ("hill", "hills on the horizon", "is where the land seems to meet the sky", P("M0 206L60 178L120 204L190 172L260 204L320 182L360 200V240H0Z", "#0b1220", 1.6), 180, 226)])
PIC["in-compost"] = ("Inside a compost pit", R(0, 0, 360, 70, SKY, 0) + R(0, 70, 360, 170, "#a9845a", 0) + P("M80 70H280V226H80Z", "#8a6844", 2.4), [
    ("cov", "layer of soil on top", "keeps flies and smell away", R(82, 72, 196, 24, "#c39a6b", 2), 324, 88),
    ("kit", "kitchen waste", "is wet: peels, tea leaves, leftover vegetables", R(82, 96, 196, 36, "#7dbb62", 2) + "".join(P("M%d 104q8 10 0 20" % x, "none", 4, c) for x, c in ((104, "#f2b632"), (140, "#e58a70"), (176, "#f2b632"), (212, "#4f7a3a"), (250, "#e58a70"))), 42, 118),
    ("dry", "dry leaves", "lets air into the pit", R(82, 132, 196, 28, "#d9a441", 2) + "".join(P("M%d 146q8 -8 16 0q-8 8 -16 0Z" % x, "#b5731f", 1.2) for x in (96, 126, 156, 186, 216, 246)), 320, 148),
    ("wor", "earthworm", "eats the waste and mixes it", P("M150 176q12 -12 24 0t24 0t20 -2", "none", 8, "#d98a8a") + HIT(184, 176, 40, 12), 240, 182),
    ("com", "ready compost", "is dark and crumbly and feeds the plants", R(82, 190, 196, 34, "#4a3526", 2) + "".join(E(x, y, 3, 2.4, "#7a5a40", 0) for x, y in ((100, 200), (130, 212), (200, 202), (240, 214), (262, 200))), 42, 208)])
from pics_sci import cv
from pics_sci_sg import ar
PIC["in-soopa"] = ("Winnowing wheat on a windy day", R(0, 0, 360, 240, SKY, 0) + R(0, 200, 360, 40, "#e3cf9f", 0), [
    ("tray", "soopa (winnowing tray)", "is shaken high up so that the mixture falls slowly", P("M44 62L112 44L124 62L56 84Z", "#d9a441", 2.4) + P("M60 66L112 52", "none", 1.6), 92, 28),
    ("arm", "farmer", "stands with the wind from behind", E(24, 92, 13, 14, "#a9693f", 2) + P("M12 108H38V170H12Z", "#c8452f", 2.2) + P("M30 114L58 78", "none", 8, "#a9693f") + P("M18 170V204M32 170V204", "none", 7, "#5a4632"), 44, 222),
    ("grain", "grains", "are heavy and fall straight down", "".join(E(x, y, 4, 2.6, "#b5731f", 1) for x, y in ((92, 96), (100, 118), (88, 134), (98, 152), (92, 172))) + P("M58 204Q94 168 130 204Z", "#d9a441", 2.2), 128, 222),
    ("husk", "husk", "is light and is blown away", "".join(P("M%d %dq7 -4 12 1" % (x, y), "none", 2, "#c9a24a") for x, y in ((130, 82), (156, 92), (184, 104), (212, 120), (240, 140), (262, 160), (200, 134))) + P("M232 204Q276 180 320 204Z", "#f0dfae", 2.2), 280, 222),
    ("wind", "wind", "does the work of separating", ar(180, 40, 300, 40, "#7fa8c4", 5) + ar(200, 62, 320, 62, "#7fa8c4", 5), 320, 88)])
PIC["in-breeze"] = ("The beach at Puri by day", R(0, 0, 360, 240, SKY, 0) + E(180, 30, 18, 18, "#f7c948", 2), [
    ("land", "land", "gets hot fast", P("M0 176Q90 156 190 190V240H0Z", "#e0c184", 2.4) + P("M40 170V120", "none", 6, WD) + "".join(P("M40 120Q%d %d %d %d" % q, "none", 5, "#4f9a4a") for q in ((14, 104, 6, 128), (60, 100, 76, 124), (30, 94, 22, 104), (54, 92, 62, 104))), 90, 220),
    ("sea", "sea", "warms up slowly", P("M186 190Q240 184 360 186V240H186Z", "#2f7fc1", 2.4), 286, 220),
    ("up", "rising air", "is warm and light", ar(100, 158, 100, 64, "#d9402f", 8), 150, 74),
    ("bre", "sea breeze", "is cool air that blows in from the sea", ar(300, 166, 146, 166, "#2f7fc1", 8), 228, 144),
    ("top", "air high up", "moves out over the sea and sinks there", ar(130, 52, 296, 52, "#8aa3b5", 6) + ar(318, 62, 318, 150, "#8aa3b5", 6), 258, 32)])
PIC["in-cyclone"] = ("A cyclone in the Bay of Bengal, seen from above", R(0, 0, 360, 240, "#4a86b8", 0), [
    ("band", "rain bands", "bring heavy rain and strong wind far from the centre", P("M206 28C120 20 60 80 74 140C88 206 170 222 222 194C188 204 128 196 116 144C106 92 150 52 206 28Z", "#dfe8ee", 2) + P("M176 214C262 222 322 162 308 102C294 36 212 20 160 48C194 38 254 46 266 98C276 150 232 190 176 214Z", "#dfe8ee", 2), 60, 40),
    ("wall", "wall of clouds", "has the strongest winds of all", E(191, 121, 58, 54, "#aebcc6", 2.4), 262, 214),
    ("eye", "eye", "is calm, with very low pressure", E(191, 121, 19, 18, "#4a86b8", 2.4), 191, 92),
    ("coast", "coast of Odisha", "is where the sea may rise and flood the land", P("M0 0H70Q40 60 24 110Q10 170 0 200Z", "#9cc97a", 2.4), 46, 20 + 180)])
PIC["in-lander"] = ("Chandrayaan-3 near the south pole of the Moon", R(0, 0, 360, 240, "#0b1220", 0) + "".join(E(x, y, 1.4, 1.4, "#cfd8ea", 0) for x, y in ((30, 30), (90, 60), (300, 24), (330, 80), (180, 20))) + P("M0 188Q90 170 190 184T360 180V240H0Z", "#a8a9a6", 2) + E(300, 216, 24, 6, "#8b8c89", 1.4), [
    ("lan", "lander Vikram", "brought the instruments down softly in August 2023", P("M82 92H176L188 150H70Z", "#d9a441", 2.4) + HIT(130, 120, 44, 26), 130, 76),
    ("leg", "legs", "take up the shock of landing", P("M78 150L56 192M180 150L202 192M110 150L102 192M150 150L158 192M46 193H66M192 193H212", "none", 5, "#c9d2d8"), 34, 212),
    ("rov", "rover Pragyan", "rolled about 100 m and studied the soil", R(262, 164, 48, 20, "#d9a441", 2.2, 3) + "".join(E(x, 190, 7, 7, "#5c666e", 2) for x in (268, 286, 304)), 286, 212),
    ("pan", "solar panel", "makes electricity from sunlight", P("M272 164V140L306 128V152Z", "#2f5fa8", 2.2), 318, 116),
    ("ramp", "ramp", "is the slope that the rover used", P("M186 148L236 190L228 194L180 152Z", "#c9d2d8", 2.2), 236, 142),
    ("ear", "Earth", "gets the signals after about 1.3 seconds", E(44, 44, 18, 18, "#4a86b8", 2) + P("M34 38q8 -8 14 0q6 6 -4 12q-10 2 -10 -12Z", "#7dbb62", 0), 44, 78)])
PIC["in-emag"] = ("A nail becomes an electromagnet", R(0, 0, 360, 240, "#f8f5ee", 0), [
    ("nail", "iron nail", "is the core and makes the magnet stronger", P("M86 74V106H98V96H262L280 90L262 84H98V74Z", "#8b9194", 2.4) + HIT(272, 90, 14, 12), 304, 68),
    ("coil", "coil of insulated wire", "is magnetic only while current flows", "".join(P("M%d 78Q%d 90 %d 102" % (x, x + 8, x), "none", 5, "#c9772b") for x in range(112, 246, 10)) + HIT(180, 90, 70, 16), 180, 60),
    ("clip", "paper clips", "are pulled to the end of the nail", "".join(P("M%d %dv14q4 5 8 0v-10q-3 -4 -5 0v8" % (x, y), "none", 2.4, "#4a5a66") for x, y in ((262, 98), (274, 98), (268, 118), (280, 120))) + HIT(274, 116, 18, 22), 320, 124),
    ("bat", "battery", "drives the current; more cells make the magnet stronger", P("M112 102V186H148M242 102V186H212", "none", 3, "#c9772b") + R(148, 170, 64, 32, G, 2.4, 4) + T(160, 188, "+", 18, "#fff") + T(200, 188, "−", 18, "#fff"), 180, 222),
    ("sw", "switch", "turns the magnet on and off", R(226, 146, 32, 28, "#fff", 2.2, 4) + P("M234 166L250 150", "none", 5, "#8b9194"), 296, 170)])
PIC["in-pinhole"] = ("A pinhole camera", R(0, 0, 360, 240, "#f7f1e4", 0) + P("M0 206H360", "none", 2, "#c9a878"), [
    ("can", "candle", "is the bright object", P("M46 206V146H66V206Z", "#f3ead9", 2.2) + P("M56 146Q42 126 56 102Q70 126 56 146Z", "#f0a93c", 2.2), 56, 224),
    ("ray", "rays of light", "travel in straight lines and cross at the hole", P("M56 104L322 190M56 204L322 70", "none", 2.4, "#d9402f") + HIT(120, 140, 30, 20), 128, 90),
    ("box", "closed box", "keeps other light out", P("M180 50H330V206H180Z", "none", 5, "#5a4632") + HIT(250, 52, 60, 8), 250, 34),
    ("hole", "pinhole", "is so small that each point makes one tiny spot", E(180, 142, 6, 6, "#fff", 2.2), 166, 176),
    ("img", "image", "is upside down on the tracing paper", P("M312 72V152H326V72Z", "#f3ead9", 1.8) + P("M319 152Q309 170 319 190Q329 170 319 152Z", "#f0a93c", 1.8), 290, 118)])
PIC["in-eclipse"] = ("Two kinds of eclipse", R(0, 0, 360, 240, "#16233f", 0) + P("M218 158L360 166V198L218 206Z", "#05080f", 1.2) + T(292, 22, "solar eclipse", 13, "#fff") + T(292, 138, "lunar eclipse", 13, "#fff"), [
    ("sun", "Sun", "is the only one that gives out light", E(40, 66, 32, 32, "#f7c948", 2) + E(40, 182, 32, 32, "#f7c948", 2), 40, 122),
    ("m1", "new moon", "stands between the Sun and the Earth", E(200, 66, 10, 10, "#c9c9c4", 2), 200, 38),
    ("um", "shadow of the Moon", "falls on a small part of the Earth", P("M200 56L288 63V69L200 76Z", "#05080f", 1.2) + HIT(246, 66, 28, 8), 238, 94),
    ("e", "Earth", "carries us through the shadow", E(312, 66, 24, 24, "#4a86b8", 2) + E(218, 182, 24, 24, "#4a86b8", 2), 218, 224),
    ("m2", "full moon", "turns dim and coppery in the Earth’s shadow", E(316, 182, 10, 10, "#b5613a", 2) + HIT(316, 182, 16, 14), 316, 216)])
WEB["in-sal"] = (["sal leaves@leaf; grass@grass", "chital@deer; langur; termites@ant", "sloth bear@bear; dhole@dog", "tiger"],
    "salleaves>chital grass>chital salleaves>langur grass>termites termites>slothbear chital>dhole langur>tiger chital>tiger")
WEB["in-paddy"] = (["paddy@grass; algae@plankton", "grasshopper; small fish@fish; rat@mouse", "frog@frog; rat snake@snake", "pond heron@bird; shikra@hawk"],
    "paddy>grasshopper paddy>rat algae>smallfish grasshopper>frog rat>ratsnake frog>ratsnake smallfish>pondheron frog>pondheron ratsnake>shikra rat>shikra")
CV["in-sol"] = cv("temperature →", "grams that dissolve in 100 mL", [[0, 10], [30, 24], [60, 52], [85, 82], [100, 100]], [["Alum (phitkari) dissolves in water. Move the ball to where <b>the most</b> can dissolve.", 90, 100, "The hotter the water, the more alum it can hold."], ["Hot alum solution cools and crystals grow. Move the ball to where the water holds <b>the least</b> alum.", 0, 10, "In cold water little stays dissolved. The rest comes out as crystals."]], sm=1)
CV["in-day"] = cv("6 a.m. → 6 p.m.", "length of the shadow", [[0, 100], [22, 44], [50, 12], [78, 44], [100, 100]], [["A stick stands in the sun. Move the ball to <b>noon</b>.", 44, 56, "The shadow is shortest when the Sun is highest. Old Indian astronomers used such a stick, the shanku."], ["Move the ball to a time in the <b>afternoon</b> when the shadow is long.", 80, 100, "The Sun is low again, now in the west."]], sm=1)
for _k, (_t, _b, _p) in PIC.items():
    PIC[_k] = (_t, _b, [q[:4] + (max(len(q[1]) * 3.8 + 4, min(356 - len(q[1]) * 3.8, q[4])), q[5]) for q in _p])
CV["in-stress"] = cv("strain →", "stress", [[0, 0], [30, 60], [40, 70], [55, 76], [80, 92], [100, 80]], [["A metal wire is pulled. Move the ball to where <b>Hooke’s law</b> holds.", 0, 30, "The first part is a straight line: stress is proportional to strain."], ["Move the ball to the <b>ultimate tensile strength</b>.", 75, 85, "This is the highest stress that the wire can bear."], ["Move the ball to where the wire <b>breaks</b> (fracture point).", 95, 100, "After the highest point the wire gets a neck and breaks at the end of the curve."]], sm=1)
CV["in-shm"] = cv("one full oscillation →", "displacement", [[0, 50], [12.5, 81], [25, 94], [37.5, 81], [50, 50], [62.5, 19], [75, 6], [87.5, 19], [100, 50]], [["Move the ball to where the <b>kinetic energy is highest</b> on the way back.", 46, 54, "The mass is fastest when it goes through the mean position."], ["Move the ball to where the <b>speed is zero</b> and x is most negative.", 71, 79, "At the end of the swing it stops for a moment. The acceleration is largest there."], ["Move the ball to where x is <b>most positive</b>.", 21, 29, "x = +A, the amplitude."]], sm=1)
CV["in-hb"] = cv("partial pressure of O₂ (mm Hg)", "% of haemoglobin with O₂", [[0, 0], [15, 14], [27, 50], [40, 75], [60, 89], [80, 95], [100, 97]], [["Move the ball to the blood in the <b>alveoli</b> (about 100 mm Hg).", 94, 100, "In the lungs almost all the haemoglobin is loaded."], ["Move the ball to the blood in <b>resting tissue</b> (about 40 mm Hg).", 36, 44, "About a quarter of the oxygen is unloaded there, about 5 mL from every 100 mL of blood."]], sm=1, xt=[[0, "0"], [40, "40"], [100, "100"]])
import math as _m
_ring = [(180 + 78 * _m.cos(_a * _m.pi / 5), 120 + 78 * _m.sin(_a * _m.pi / 5)) for _a in range(10)]
N2 = {}
N2["in-dicot"] = ("Cross-section of a young dicot stem (sunflower)", R(0, 0, 360, 240, "#f8f5ee", 0), [
    ("epi", "epidermis", "protects the stem and is covered by a cuticle", E(180, 120, 112, 112, "#7dbb62", 4, "#2f6d33"), 40, 30),
    ("cor", "cortex", "stores food and gives some support", E(180, 120, 104, 104, "#cfe3a8", 1.5), 306, 214),
    ("pith", "pith", "is parenchyma in the middle of the stem", E(180, 120, 58, 58, "#f3ead0", 1.4), 180, 120),
    ("phl", "phloem", "carries sucrose; it lies on the outside", "".join(E(180 + 90 * _m.cos(a * _m.pi / 5), 120 + 90 * _m.sin(a * _m.pi / 5), 12, 9, "#e8a13a", 1.6) for a in range(10)), 40, 120),
    ("cam", "cambium", "divides, so the stem can grow thicker", E(180, 120, 78, 78, "none", 5, "#5a8f3d") + HIT(180, 42, 12, 7), 322, 60),
    ("xyl", "xylem", "carries water; it lies on the inside", "".join(E(180 + 64 * _m.cos(a * _m.pi / 5), 120 + 64 * _m.sin(a * _m.pi / 5), 11, 9, "#c9543c", 1.6) for a in range(10)), 324, 130)])
N2["in-chloro"] = ("Inside a chloroplast", R(0, 0, 360, 240, "#f0f6e8", 0), [
    ("env", "double membrane", "separates the chloroplast from the cytoplasm", E(180, 122, 162, 100, "#5a9b4a", 3) + E(180, 122, 152, 90, "#9ccf7c", 2), 62, 26),
    ("str", "stroma", "is where the Calvin cycle fixes CO₂", E(180, 122, 146, 84, "#b9dd9b", 0) + HIT(180, 188, 60, 14), 180, 194),
    ("lam", "stroma lamella", "joins one granum to the next", R(118, 106, 40, 7, "#3f7d3a", 1.4) + R(202, 130, 40, 7, "#3f7d3a", 1.4), 180, 160),
    ("gra", "granum", "is a stack of thylakoids where light splits water", "".join(R(x, y, 46, 9, "#3f7d3a", 1.6, 4) for x, y0 in ((74, 90), (157, 76), (240, 90)) for y in range(y0, y0 + 60, 11)), 180, 58),
    ("sta", "starch grain", "stores the food that was made", E(270, 172, 18, 11, "#fff", 2), 322, 208),
    ("dna", "circular DNA", "carries the chloroplast’s own genes", P("M88 172Q104 158 118 172Q106 188 88 172Z", "none", 3, "#8e4ba8") + HIT(103, 172, 18, 12), 72, 208)])
N2["in-ovule"] = ("The embryo sac of an angiosperm: 7 cells, 8 nuclei", R(0, 0, 360, 240, "#f7f3e4", 0) + E(180, 122, 92, 108, "#e6efc4", 2.4), [
    ("anti", "antipodals", "are three cells at the chalazal end", "".join(E(x, y, 13, 11, "#c9b6e4", 2) + E(x, y, 4, 4, "#6b4d9a", 0) for x, y in ((160, 44), (186, 36), (208, 50))), 290, 40),
    ("cen", "polar nuclei", "fuse with one male gamete and make the triploid endosperm", E(170, 118, 10, 10, "#f2a65a", 2) + E(192, 118, 10, 10, "#f2a65a", 2), 58, 110),
    ("egg", "egg cell", "fuses with one male gamete and becomes the zygote", E(180, 176, 17, 22, "#f9d2c2", 2.2) + E(180, 184, 6, 6, "#c0392b", 0), 58, 164),
    ("syn", "synergids", "guide the pollen tube with their filiform apparatus", E(148, 190, 13, 19, "#bfe0f5", 2) + E(212, 190, 13, 19, "#bfe0f5", 2), 306, 172),
    ("tube", "pollen tube", "brings two male gametes through the micropyle", P("M180 238V214Q180 206 194 204", "none", 9, "#e8c84a") + HIT(180, 226, 12, 14), 250, 226)])
N2["in-lacop"] = ("The lac operon of E. coli", R(0, 0, 360, 240, "#f8f5ee", 0) + P("M8 120H352", "none", 5, "#8a9aa5"), [
    ("i", "i gene", "codes for the repressor", R(16, 104, 44, 32, "#c9b6e4", 2, 4) + T(38, 120, "i", 16), 38, 156),
    ("p", "promoter", "is where RNA polymerase binds", R(92, 104, 40, 32, "#bfe0f5", 2, 4) + T(112, 120, "p", 16), 112, 156),
    ("o", "operator", "is the switch; the repressor sits here when there is no lactose", R(132, 104, 36, 32, "#f6c1b5", 2, 4) + T(150, 120, "o", 16), 158, 178),
    ("rep", "repressor", "changes shape when allolactose binds and lets go", P("M36 96Q60 50 118 58", "none", 2, "#6b4d9a", "stroke-dasharray='5 4'") + P("M130 98V74Q130 52 150 52Q170 52 170 74V98H160V82H140V98Z", "#8e6bbf", 2.2), 212, 60),
    ("z", "z gene", "codes for β-galactosidase", R(182, 104, 58, 32, "#7dbb62", 2, 4) + T(211, 120, "z", 16), 212, 90),
    ("y", "y gene", "codes for permease, which lets lactose in", R(242, 104, 50, 32, "#a8d08d", 2, 4) + T(267, 120, "y", 16), 264, 156),
    ("a", "a gene", "codes for transacetylase", R(294, 104, 50, 32, "#cfe3a8", 2, 4) + T(319, 120, "a", 16), 322, 90)])
N2["in-pbr"] = ("The cloning vector pBR322", R(0, 0, 360, 240, "#f8f5ee", 0) + E(180, 122, 84, 84, "none", 10, "#9aa5ab"), [
    ("ori", "ori", "is where copying starts; it sets the copy number", P("M224 194A84 84 0 0 1 180 206", "none", 16, "#8e4ba8"), 238, 222),
    ("amp", "amp R gene", "gives resistance to ampicillin", P("M106 82A84 84 0 0 0 128 188", "none", 16, "#3f7dbf"), 46, 130),
    ("tet", "tet R gene", "gives resistance to tetracycline; BamHI and SalI cut here", P("M196 40A84 84 0 0 1 263 136", "none", 16, "#d9743a"), 312, 80),
    ("eco", "EcoRI site", "is cut by EcoRI at G↓AATTC", P("M168 22V56", "none", 4, "#263238") + HIT(168, 40, 10, 18), 120, 24),
    ("rop", "rop", "codes for proteins that help to copy the plasmid", P("M262 146A84 84 0 0 1 234 186", "none", 16, "#7dbb62"), 312, 176)])
N2["in-antib"] = ("An antibody (H₂L₂)", R(0, 0, 360, 240, "#f0f4f8", 0), [
    ("hvy", "heavy chain", "is one of the two long chains", P("M174 216V116L116 44M186 216V116L244 44", "none", 13, "#3f7dbf"), 246, 200),
    ("lgt", "light chain", "is one of the two short chains", P("M144 116L98 60M216 116L262 60", "none", 11, "#7dbb62"), 306, 116),
    ("bind", "antigen-binding site", "fits only one kind of antigen", E(106, 48, 20, 15, "none", 3, "#d9402f") + E(254, 48, 20, 15, "none", 3, "#d9402f") + HIT(106, 48, 20, 15) + HIT(254, 48, 20, 15), 180, 26),
    ("ss", "disulphide bond", "holds two chains together", P("M172 140H188M172 152H188", "none", 4, "#e8b84a") + HIT(180, 146, 14, 12), 82, 150),
    ("ag", "antigen", "is a molecule from the germ", P("M60 20L84 14L94 32L72 42Z", "#f2a65a", 2.2), 38, 56)])
N2["in-pn"] = ("A p-n junction diode in forward bias", R(0, 0, 360, 240, "#f8f5ee", 0), [
    ("p", "p-side", "has many holes; boron or indium was added", R(56, 60, 104, 76, "#f9d2c2", 2.2) + "".join(E(x, y, 5, 5, "#fff", 2, "#c0392b") for x in (74, 98, 122) for y in (78, 98, 118)), 100, 42),
    ("n", "n-side", "has many free electrons; arsenic or phosphorus was added", R(200, 60, 104, 76, "#cfe3f7", 2.2) + "".join(E(x, y, 5, 5, "#2f7fc1", 0) for x in (238, 262, 286) for y in (78, 98, 118)), 258, 42),
    ("dep", "depletion region", "has no free charges; it gets thinner in forward bias", R(160, 60, 40, 76, "#eceff1", 2.2) + T(170, 98, "−", 20) + T(190, 98, "+", 20), 180, 152),
    ("bat", "battery", "has its + pole joined to the p-side", P("M56 98H26V206H156M304 98H334V206H204", "none", 3) + R(156, 190, 48, 32, G, 2.4, 4) + T(166, 206, "+", 18, "#fff") + T(194, 206, "−", 18, "#fff"), 180, 178),
    ("res", "resistor", "keeps the current from getting too large", R(250, 196, 46, 20, "#fff", 2.4), 274, 226)])
N2["in-biogas"] = ("A gobar gas plant (KVIC / IARI type)", R(0, 0, 360, 120, SKY, 0) + R(0, 100, 360, 140, "#c9a878", 0), [
    ("mix", "slurry inlet", "takes the mixture of dung and water", P("M22 66H84V100H70L122 200H106L52 100H22Z", "#9aa5ab", 2.2) + R(28, 72, 50, 22, "#7a5a3a", 1), 54, 50),
    ("tank", "digester", "is a closed pit where methanogens work without air", P("M118 104V226H250V104Z", "#6b4a2f", 3) + HIT(184, 200, 50, 20), 184, 206),
    ("dome", "floating gas holder", "rises when gas collects", P("M128 156V84Q184 60 240 84V156Z", "#c0563c", 2.4), 292, 60),
    ("gas", "gas pipe", "takes methane to the kitchen stove", P("M184 72V28H300", "none", 5, "#4a5a66") + HIT(240, 28, 60, 8), 250, 14),
    ("out", "spent slurry", "comes out and is a good manure", P("M250 116H330V146H266L250 190Z", "#7a5a3a", 2.2), 310, 166)])
N2["in-ydse"] = ("Young’s double-slit experiment", R(0, 0, 360, 240, "#1d2530", 0), [
    ("src", "single slit S", "makes the two slits coherent", P("M34 20V112M34 128V220", "none", 7, "#c9d2d8") + HIT(34, 120, 14, 24), 46, 234),
    ("two", "double slit S₁ and S₂", "is only a small distance d apart", P("M130 20V92M130 104V136M130 148V220", "none", 7, "#c9d2d8") + HIT(130, 120, 14, 34), 130, 234),
    ("wav", "overlapping waves", "add up or cancel", "".join(P("M%d %dA%d %d 0 0 1 %d %d" % (136, y - q, q, q, 136, y + q), "none", 1.8, "#7fb8e8") for y in (98, 142) for q in (20, 40, 60, 80)) + HIT(190, 120, 46, 50), 210, 26),
    ("scr", "screen", "is far away, at the distance D", R(318, 18, 14, 204, "#0b0f14", 2, 0, "#c9d2d8"), 330, 234),
    ("br", "bright fringe", "is where the path difference is nλ", "".join(R(318, y - 6, 14, 12, "#f7c948", 0) for y in (40, 80, 120, 160, 200)), 272, 120),
    ("dk", "dark fringe", "is where the path difference is (n + ½)λ", "".join(HIT(325, y, 9, 8) for y in (60, 100, 140, 180)), 272, 60)])
for _k, (_t, _b, _p) in N2.items():
    PIC[_k] = (_t, _b, [q[:4] + (max(len(q[1]) * 3.8 + 4, min(356 - len(q[1]) * 3.8, q[4])), q[5]) for q in _p])
CV["in-grow"] = cv("time (days) →", "size of the plant organ", [[0, 4], [20, 9], [40, 30], [55, 55], [70, 78], [85, 88], [100, 90]], [["A root grows in a dish. Move the ball to the <b>lag phase</b>.", 0, 18, "At first growth is slow: few cells divide."], ["Move the ball to the <b>log (exponential) phase</b>.", 30, 72, "Cells divide and get longer fast. The curve is steepest here."], ["Move the ball to the <b>stationary phase</b>.", 84, 100, "Food runs short or the organ is mature. The size hardly changes."]], sm=1)
CV["in-glyc"] = cv("time →", "speed", [[0, 0], [12, 38], [25, 58], [40, 69], [55, 73], [75, 74], [100, 74]], [["A steel ball is dropped into a tall jar of glycerine. Move the ball to where its <b>speed is constant</b>.", 58, 100, "Terminal velocity: weight = buoyant force + viscous drag. Then η can be found with Stokes’ law."], ["Move the ball to where its <b>acceleration is largest</b>.", 0, 8, "At the start there is almost no drag yet. The curve is steepest."]], sm=1)
