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
PIC["in-eclipse"] = ("Two kinds of eclipse", R(0, 0, 360, 240, "#16233f", 0) + T(292, 22, "solar eclipse", 13, "#fff") + T(292, 138, "lunar eclipse", 13, "#fff"), [
    ("sun", "Sun", "is the only one that gives out light", E(40, 66, 32, 32, "#f7c948", 2) + E(40, 182, 32, 32, "#f7c948", 2), 40, 122),
    ("m1", "new moon", "stands between the Sun and the Earth", E(200, 66, 10, 10, "#c9c9c4", 2), 200, 38),
    ("um", "shadow of the Moon", "falls on a small part of the Earth", P("M200 56L288 63V69L200 76Z", "#05080f", 1.2) + HIT(246, 66, 28, 8), 238, 94),
    ("e", "Earth", "carries us through the shadow", E(312, 66, 24, 24, "#4a86b8", 2) + E(218, 182, 24, 24, "#4a86b8", 2), 218, 224),
    ("m2", "full moon", "turns dim and coppery in the Earth’s shadow", P("M218 158L360 166V198L218 206Z", "#05080f", 1.2) + E(218, 182, 24, 24, "#4a86b8", 2) + E(316, 182, 10, 10, "#b5613a", 2) + HIT(316, 182, 16, 14), 316, 216)])
WEB["in-sal"] = (["sal and bamboo leaves@leaf; grass@grass", "chital@deer; langur; termites@ant", "sloth bear@bear; dhole (wild dog)@dog", "tiger"],
    "salandbambooleaves>chital grass>chital salandbambooleaves>langur grass>termites termites>slothbear chital>dhole(wilddog) langur>tiger chital>tiger")
WEB["in-paddy"] = (["paddy@grass; algae@plankton", "grasshopper; small fish@fish; rat@mouse", "frog@frog; rat snake@snake", "pond heron@bird; shikra@hawk"],
    "paddy>grasshopper paddy>rat algae>smallfish grasshopper>frog rat>ratsnake frog>ratsnake smallfish>pondheron frog>pondheron ratsnake>shikra rat>shikra")
CV["in-sol"] = cv("temperature →", "grams that dissolve in 100 mL", [[0, 10], [30, 24], [60, 52], [85, 82], [100, 100]], [["Alum (phitkari) dissolves in water. Move the ball to where <b>the most</b> can dissolve.", 90, 100, "The hotter the water, the more alum it can hold."], ["Hot alum solution cools and crystals grow. Move the ball to where the water holds <b>the least</b> alum.", 0, 10, "In cold water little stays dissolved. The rest comes out as crystals."]], sm=1)
CV["in-day"] = cv("6 a.m. → 6 p.m.", "length of the shadow", [[0, 100], [22, 44], [50, 12], [78, 44], [100, 100]], [["A stick stands in the sun. Move the ball to <b>noon</b>.", 44, 56, "The shadow is shortest when the Sun is highest. Old Indian astronomers used such a stick, the shanku."], ["Move the ball to a time in the <b>afternoon</b> when the shadow is long.", 80, 100, "The Sun is low again, now in the west."]], sm=1)
for _k, (_t, _b, _p) in PIC.items():
    PIC[_k] = (_t, _b, [q[:4] + (max(len(q[1]) * 3.8 + 4, min(356 - len(q[1]) * 3.8, q[4])), q[5]) for q in _p])
