# -*- coding: utf-8 -*-
"""Pictures for science in South Africa (CAPS and the 2026 ATP): a bean seed, a traditional frame house, an uhadi bow, a balloon rocket,
a coal power station, layers in the Karoo, the telescope SALT, a rain tank, a wetland, a Mars rover."""
from pics_sci import P, E, R, T, HIT, K, cv
from pics_mth_sg import L
B, G, O, RD, SKY, WD, SOIL = "#7fb8e6", "#7dbb62", "#f0894a", "#c0392b", "#eaf4fb", "#a5805a", "#a9845a"
PIC, WEB, CV, IC = {}, {}, {}, {}
PIC["za-hut"] = ("Building a grass house on a frame", R(0, 0, 360, 240, SKY, 0) + R(0, 206, 360, 34, "#d9c7a0", 0), [
    ("strut", "bent sticks (struts)", "make the strong frame", "".join(P("M%d 206Q190 -90 %d 206" % (60 + i * 34, 320 - i * 34), "none", 5, "#8a5a2b") for i in range(3)), 190, 100),
    ("ring", "rings of sticks", "tie the struts together so that they cannot slide apart", P("M88 150Q190 138 292 150M116 106Q190 94 264 106", "none", 4, "#b5813c"), 52, 116),
    ("grass", "grass mats", "keep out rain and wind", P("M190 58Q255 58 320 206H222Q222 110 190 58Z", "#e2c069", 2.4) + "".join(P("M%d %dq6 14 2 30" % (x, y), "none", 1.6, "#a5803a") for x, y in ((220, 90), (246, 96), (236, 130), (262, 136), (248, 166), (284, 166))), 316, 78),
    ("door", "low doorway", "lets people in but not much cold air", P("M108 206V176Q124 158 140 176V206Z", "#4a3728", 2.2), 124, 222),
    ("rope", "knots of grass rope", "hold the joints", "".join(E(x, y, 5, 5, "#f7e4b0", 2) for x, y in ((88, 150), (114, 147), (116, 106), (136, 103))), 76, 72)])
PIC["za-bean"] = ("A bean seed after ten days", R(0, 0, 360, 96, SKY, 0) + R(0, 96, 360, 144, SOIL, 0), [
    ("leaf", "first green leaves", "make food in the light", P("M180 46Q140 10 112 30Q122 60 180 52Z", G) + P("M180 46Q220 10 248 30Q238 60 180 52Z", G), 288, 22),
    ("stem", "young stem", "grows up towards the light", P("M178 48Q184 80 178 122", "none", 8, "#8fc47a"), 214, 84),
    ("seed", "seed with stored food", "feeds the plant until it has leaves", P("M178 118Q146 106 142 128Q146 150 176 146Q204 144 200 126Q194 114 178 118Z", "#e8d3a4", 2.6), 252, 128),
    ("root", "main root", "holds the plant and grows down first", P("M176 144Q182 180 174 214", "none", 6, "#f4ecd8"), 118, 186),
    ("hair", "side roots", "take in water", P("M178 164Q206 170 222 188M176 180Q150 184 138 200M178 196Q204 202 212 218", "none", 3.4, "#f4ecd8"), 262, 196)])
PIC["za-bow"] = ("The uhadi, a musical bow", R(0, 0, 360, 240, "#f7f1e4", 0), [
    ("bow", "wooden bow", "holds the string tight", P("M70 214Q20 100 142 22", "none", 9, "#8a5a2b"), 38, 74),
    ("str", "string", "vibrates when it is hit", L(70, 214, 142, 22, "#5a6b74", 3), 146, 118),
    ("gou", "hollow gourd (calabash)", "makes the sound louder", P("M70 128Q100 96 136 118Q170 148 140 180Q104 200 78 172Q62 152 70 128Z", "#d99a4a", 2.6) + E(120, 148, 10, 22, "#4a3728", 2), 214, 172),
    ("stick", "thin beater", "gives the input: a movement", L(214, 40, 116, 74, "#a5803a", 5), 268, 44),
    ("air", "moving air", "carries the sound to your ear", "".join(P("M%d %dQ%d 130 %d %d" % (232 + i * 22, 100 - i * 6, 246 + i * 26, 232 + i * 22, 160 + i * 6), "none", 3, "#7fb8e6") for i in range(4)), 300, 196)])
PIC["za-rocket"] = ("A balloon rocket", R(0, 0, 360, 240, SKY, 0) + L(40, 60, 40, 236, "#8a5a2b", 7) + L(320, 60, 320, 236, "#8a5a2b", 7), [
    ("line", "string", "guides the rocket", L(40, 84, 320, 84, "#5a6b74", 3), 82, 66),
    ("straw", "drinking straw", "slides along the string", R(136, 78, 84, 11, "#f2b632", 2, 4), 178, 56),
    ("tape", "sticky tape", "joins the balloon to the straw", P("M160 88V112M196 88V112", "none", 8, "#c9d2d8"), 248, 104),
    ("ball", "balloon full of air", "stores energy in the stretched rubber", P("M110 146Q120 106 184 108Q250 112 250 146Q250 180 184 184Q120 186 110 146Z", "#e2574c", 2.6) + P("M110 140L92 132V160L110 152Z", "#c0392b", 2.2), 200, 204),
    ("air", "air rushing out", "pushes the balloon the other way", "".join(P("M84 %dH44M52 %dl-10 6l10 6" % (y, y - 6), "none", 3.4, "#4a90c9") for y in (136, 154)), 66, 186)])
PIC["za-power"] = ("From coal to your plug", R(0, 0, 360, 176, SKY, 0) + R(0, 176, 360, 64, "#d9c7a0", 0), [
    ("coal", "coal", "is burnt; it stores energy from plants of long ago", P("M8 176Q16 146 34 148Q56 146 62 176Z", "#2f3438", 2.4), 36, 192),
    ("boil", "boiler", "heats water until it is steam", R(74, 92, 56, 84, "#e0a15a", 2.6, 6) + P("M84 170q6 -18 0 -30M100 170q8 -20 0 -36M116 170q6 -18 0 -30", "none", 4, RD), 100, 206),
    ("turb", "turbine", "is turned by the steam", E(166, 126, 24, 24, "#cfd9df", 2.6) + P("M166 104V148M144 126H188M150 110L182 142M182 110L150 142", "none", 3), 166, 164),
    ("gen", "generator", "changes the turning into electricity", R(200, 104, 44, 44, "#7d97c9", 2.6, 6) + T(222, 126, "G", 20, "#fff"), 222, 192),
    ("pyl", "pylons", "carry the electricity over long distances", P("M284 176L294 84L304 176M276 100H312M272 120H316M288 146H300", "none", 3.4, "#5a6b74") + P("M244 112Q262 116 276 100M312 100Q336 116 356 104", "none", 2), 294, 66),
    ("tow", "cooling tower", "cools the steam back to water", P("M18 92Q30 62 22 28H66Q58 62 70 92Z", "#eef1f3", 2.4) + P("M26 20q8 -14 18 -4q12 -10 18 4", "#fff", 1.8), 92, 34)])
PIC["za-karoo"] = ("Layers of rock in the Karoo", R(0, 0, 360, 60, SKY, 0), [
    ("soil", "thin topsoil", "is the youngest layer; plants grow here", P("M0 60H360V78H0Z", "#8a6844", 2) + "".join(P("M%d 60q4 -12 8 0" % x, "none", 2.4, "#6f9a4a") for x in (20, 76, 130, 210, 268, 330)), 316, 46),
    ("sand", "sandstone", "was once sand in a river", P("M0 78H360V118Q180 128 0 116Z", "#e0b878", 2), 64, 98),
    ("shale", "shale (mudstone)", "was once fine mud in still water", P("M0 116Q180 128 360 118V178Q180 188 0 176Z", "#8c93a0", 2), 72, 136),
    ("fos", "body fossil", "is the skeleton of an animal that lived before the dinosaurs", P("M168 152q14 -16 32 -10l54 4q14 4 24 -4", "none", 5, "#fff6e0") + E(160, 152, 13, 9, "#fff6e0", 2) + P("M190 146v18M206 146v20M222 148v18M238 148v16", "none", 3.4, "#fff6e0"), 292, 160),
    ("old", "oldest layer", "lies at the bottom", P("M0 176Q180 188 360 178V240H0Z", "#6b5f58", 2), 62, 216),
    ("foot", "trace fossil (footprints)", "shows how an animal walked", "".join(E(150 + i * 34, 206 + (i % 2) * 12, 9, 6, "#3f3733", 1.6) for i in range(5)), 256, 230)])
PIC["za-salt"] = ("The telescope SALT near Sutherland", R(0, 0, 360, 240, "#16233f", 0) + "".join(E(x, y, 1.4, 1.4, "#cfd8ea", 0) for x, y in ((30, 30), (80, 60), (120, 20), (300, 26), (340, 70), (260, 14), (50, 100))) + P("M0 206Q90 186 180 200T360 196V240H0Z", "#5a4632", 0), [
    ("star", "distant stars", "send light that left them long ago", P("M196 22l5 12l13 1l-10 8l3 13l-11 -7l-11 7l3 -13l-10 -8l13 -1Z", "#ffe27a", 1.4), 268, 48),
    ("ray", "light", "falls into the open dome", P("M190 60L166 128M202 60L196 128", "none", 3, "#ffe27a"), 132, 86),
    ("dome", "dome", "protects the telescope from wind and dust", P("M108 160Q112 104 148 96L150 150M252 160Q248 104 214 96L212 150", "#e8edef", 2.6), 292, 116),
    ("mir", "big mirror made of 91 pieces", "collects the light", "".join(P("M%d %dl9 -5l9 5v10l-9 5l-9 -5Z" % (152 + i * 18 - (j % 2) * 9, 150 + j * 14), "#a9d6ee", 1.4) for j in range(2) for i in range(3 + j % 2)), 180, 192),
    ("base", "round building", "stands on a dry, dark hill far from city lights", P("M104 160H146M216 160H256V204H104V160", "none", 3) + R(104, 180, 42, 24, "#c9b28f", 2.4) + R(216, 180, 40, 24, "#c9b28f", 2.4), 312, 184)])
PIC["za-jojo"] = ("Water from the roof", R(0, 0, 360, 240, SKY, 0) + R(0, 212, 360, 28, "#c9b28f", 0) + R(20, 104, 130, 108, "#f3e2b8", 2.4) + R(66, 152, 34, 60, "#8a5a2b", 2.2), [
    ("rain", "rain", "is clean water that falls for free", "".join(P("M%d %dl-6 16" % (x, y), "none", 3, "#4a90c9") for x, y in ((40, 20), (80, 30), (120, 16), (160, 34), (60, 52), (110, 52))), 206, 26),
    ("roof", "zinc roof", "catches the rain", P("M8 106L26 72H156L172 106Z", "#8b9aa5", 2.6) + P("M50 74L36 104M80 74L70 104M110 74L104 104M138 74L140 104", "none", 1.8), 84, 128),
    ("gut", "gutter and pipe", "lead the water into the tank", P("M6 110H190V96H232", "none", 7, "#5a6b74"), 208, 78),
    ("mesh", "mesh over the opening", "keeps out leaves and mosquitoes", R(226, 98, 52, 9, "#cfd9df", 2) + P("M234 98v9M243 98v9M252 98v9M261 98v9M270 98v9", "none", 1.4), 312, 88),
    ("tank", "tank", "stores the water for dry weeks", R(210, 108, 92, 104, "#4f9a4a", 2.8, 10) + P("M212 130H300M212 152H300M212 174H300", "none", 1.8, "#2f6b34"), 256, 164),
    ("tap", "tap", "lets you use only what you need", P("M302 192H320V202", "none", 7, "#8b9194") + P("M320 208q-5 8 0 11q5 -3 0 -11Z", B, 1.4), 334, 176)])
PIC["za-wetland"] = ("A wetland cleans the river", R(0, 0, 360, 96, SKY, 0) + P("M0 96H360V240H0Z", "#c9a878", 0) + P("M0 108Q90 122 180 120T360 112V170Q270 188 180 184T0 168Z", "#8fc3df", 0), [
    ("dirty", "dirty water flows in", "brings mud, litter and germs", P("M0 108Q50 118 96 120V180Q50 178 0 168Z", "#a98a5c", 0) + P("M10 140H70M58 130l14 10l-14 10", "none", 5, "#5a4632"), 50, 92),
    ("reed", "reeds", "slow the water down", "".join(P("M%d %dV%d" % (x, y, y - 74), "none", 4, "#4f9a4a") + E(x, y - 66, 4, 12, "#8a5a2b", 1.4) for x, y in ((130, 140), (150, 158), (170, 138), (190, 160), (210, 140), (228, 156))), 180, 52),
    ("root", "roots and tiny living things", "take up and break down pollution", "".join(P("M%d %dq-8 14 -4 26M%d %dq8 12 4 26" % (x, y, x, y), "none", 2.4, "#f4ecd8") for x, y in ((130, 164), (170, 164), (210, 164))), 176, 212),
    ("mud", "mud at the bottom", "is the dirt that has settled", P("M96 178Q180 190 262 182V194Q180 202 96 192Z", "#6b4d34", 1.6), 60, 202),
    ("clean", "cleaner water flows out", "goes on to the people downstream", P("M262 118Q310 118 360 112V170Q310 180 262 182Z", "#5fb0e0", 0) + P("M280 146H340M328 136l14 10l-14 10", "none", 5, "#fff"), 306, 92)])
PIC["za-rover"] = ("A rover on Mars", R(0, 0, 360, 240, "#f3cfae", 0) + P("M0 190Q90 176 180 188T360 182V240H0Z", "#c9703f", 0), [
    ("pan", "camera mast", "takes pictures of the way ahead", L(220, 120, 220, 58, "#5a6b74", 6) + R(200, 38, 42, 20, "#cfd9df", 2.4, 5) + E(212, 48, 5, 5, "#23272b", 1.6) + E(230, 48, 5, 5, "#23272b", 1.6), 276, 40),
    ("ant", "antenna", "sends messages to the Earth", P("M126 92Q108 66 138 58Q152 72 126 92Z", "#eef1f3", 2.4) + L(130, 92, 138, 118, "#5a6b74", 4), 86, 62),
    ("bat", "power supply", "gives energy to all systems", R(70, 104, 36, 34, "#4a5a66", 2.4, 4) + P("M90 108L80 122H90L84 134", "none", 2.6, "#ffe27a"), 38, 104),
    ("arm", "robot arm with a drill", "takes samples of rock", P("M262 132L304 112L322 160", "none", 7, "#8b9194") + P("M316 160H328L322 182Z", "#23272b", 1.6), 326, 94),
    ("body", "body", "carries and protects the computers", R(104, 116, 158, 34, "#e8d9b8", 2.8, 6), 184, 100),
    ("whe", "six wheels", "roll over sand and stones", "".join(E(x, 186, 21, 21, "#6b7780", 3) + E(x, 186, 7, 7, "#cfd9df", 2) for x in (116, 180, 246)) + P("M116 186L148 150L180 186M218 150L246 186", "none", 4), 180, 226)])
WEB.update({
    "za-savanna": (["grass@grass; thorn tree@tree", "impala@deer; giraffe; termites@ant", "aardvark; cheetah", "lion"], "grass>impala thorntree>giraffe thorntree>impala grass>termites termites>aardvark impala>cheetah impala>lion giraffe>lion"),
    "za-fynbos": (["protea@flower; restio grass@grass", "sugarbird@bird; striped mouse@mouse; beetle@bug", "Cape cobra@snake; caracal", "black eagle@hawk"], "protea>sugarbird protea>beetle restiograss>stripedmouse beetle>stripedmouse stripedmouse>Capecobra stripedmouse>caracal sugarbird>caracal Capecobra>blackeagle"),
    "za-shore": (["kelp@kelp; tiny algae@plankton", "limpet@snail; mussel; sea urchin", "rock lobster@crab; oystercatcher@bird", "octopus; clawless otter@otter"], "kelp>seaurchin tinyalgae>limpet tinyalgae>mussel limpet>oystercatcher mussel>oystercatcher mussel>rocklobster seaurchin>rocklobster rocklobster>octopus rocklobster>clawlessotter"),
    "za-dam": (["water weed@plant; algae@plankton", "tadpole; mosquito larva@worm; snail@snail", "platanna (frog)@frog; tilapia@fish", "hamerkop@bird; fish eagle@hawk"], "waterweed>snail algae>tadpole algae>mosquitolarva tadpole>platanna(frog) mosquitolarva>platanna(frog) mosquitolarva>tilapia snail>tilapia platanna(frog)>hamerkop tilapia>hamerkop tilapia>fisheagle")})
CV.update({
    "za-candle": cv("size of the jar over the candle →", "how long it burns", [[0, 2], [50, 46], [100, 90]], [["Move the ball to where the candle burns <b>longest</b>.", 88, 100, "The biggest jar holds the most air, and so the most oxygen."], ["Move the ball to where the flame goes out <b>almost at once</b>.", 0, 10, "Hardly any air is left under the jar. Without oxygen nothing burns."]], sm=1),
    "za-shadow": cv("6 a.m. → 6 p.m.", "length of a goalpost’s shadow", [[0, 100], [22, 44], [50, 14], [78, 44], [100, 100]], [["Move the ball to <b>midday</b>.", 44, 56, "The Sun is highest, so the shadow is shortest. In South Africa it then points south."], ["Move the ball to an <b>afternoon</b> time with a long shadow.", 82, 100, "The Sun is low in the west, so the shadow is long and points east."]], sm=1),
    "za-load": cv("midnight → midnight", "electricity used", [[0, 42], [16, 34], [28, 74], [50, 60], [66, 62], [79, 98], [90, 70], [100, 44]], [["Move the ball to the <b>evening peak</b>.", 72, 85, "Between about 5 and 9 p.m. everybody cooks, washes and switches on lights."], ["When is the best time to run a <b>geyser or a washing machine</b>?", 0, 22, "At night the least electricity is used."]], sm=1)})
for _k, (_t, _b, _p) in PIC.items():
    PIC[_k] = (_t, _b, [q[:4] + (max(len(q[1]) * 3.8 + 4, min(356 - len(q[1]) * 3.8, q[4])), q[5]) for q in _p])
