# -*- coding: utf-8 -*-
"""Pictures for science in the Philippines (MATATAG Science): bahay kubo, a rice plant, a coconut, the Ifugao rice terraces, a coast from mangrove to reef,
a typhoon cut open, the Manila Trench, a geothermal plant, a fault that slips, a parol circuit, a go bag."""
from pics_sci import P, E, R, T, HIT, K, cv
from pics_mth_sg import L
B, G, O, RD, SKY, WD, SOIL = "#7fb8e6", "#7dbb62", "#f0894a", "#c0392b", "#eaf4fb", "#a5805a", "#a9845a"
PIC, WEB, CV, IC = {}, {}, {}, {}
PIC["ph-kubo"] = ("A bahay kubo and its materials", R(0, 0, 360, 240, SKY, 0) + R(0, 208, 360, 32, "#cfe0b0", 0), [
    ("roof", "steep nipa roof", "lets heavy rain run off quickly", P("M60 104L180 24L300 104Z", "#c79a4e", 2.6) + "".join(P("M%d 100L%d 40" % (90 + i * 30, 156 + i * 8), "none", 1.6, "#8a6a2f") for i in range(7)), 54, 52),
    ("wall", "walls of woven bamboo (sawali)", "are light and let some air pass", R(88, 104, 184, 60, "#e6c98a", 2.4) + "".join(P("M%d 104V164" % x, "none", 1.4, "#b08c4a") for x in range(104, 270, 14)), 258, 190),
    ("win", "large window", "lets the breeze in", R(150, 112, 60, 40, "#4a5b63", 2.4, 3) + P("M150 112L140 98H220L210 112", "#d7b46c", 2), 180, 132),
    ("floor", "floor of bamboo slats", "has gaps, so air rises through it", R(80, 164, 200, 9, "#b98d45", 2.2), 46, 158),
    ("post", "tall posts", "keep the house above water and animals", "".join(R(x, 173, 9, 42, "#8a5a2b", 2.2) for x in (92, 176, 258)), 318, 202)])
PIC["ph-rice"] = ("A rice plant in the field", R(0, 0, 360, 150, SKY, 0) + R(0, 164, 360, 76, "#8a6844", 0), [
    ("grain", "head of grain (panicle)", "carries the seeds: our palay", P("M182 60Q196 14 250 30Q270 38 278 62", "none", 3.4, "#b58a2c") + "".join(E(x, y, 6, 10, "#f0c94f", 1.8) for x, y in ((206, 36), (222, 40), (238, 42), (252, 48), (264, 58), (274, 72), (228, 24), (246, 28))), 306, 32),
    ("leaf", "long leaves", "make food with sunlight", P("M178 120Q120 60 60 70Q120 76 172 140ZM186 116Q240 80 306 100Q246 98 190 138Z", G, 2.2), 66, 50),
    ("stem", "hollow stem", "carries water up and holds the plant", P("M178 170Q182 110 182 60", "none", 9, "#8fc47a"), 214, 72),
    ("water", "shallow water", "keeps many weeds away", R(0, 146, 360, 20, "#8cc4ea", 0), 56, 156),
    ("root", "many thin roots", "take in water and minerals from the mud", P("M180 168Q150 184 130 214M180 168Q170 200 162 228M180 168Q186 200 188 230M180 168Q206 188 230 212M180 168Q220 176 252 188", "none", 3.4, "#f4ecd8"), 286, 212)])
PIC["ph-niyog"] = ("A coconut cut open", R(0, 0, 360, 240, "#f7f1e4", 0), [
    ("husk", "thick husk with fibers", "holds air, so the fruit floats on the sea", E(180, 124, 132, 100, "#a5713a", 3) + "".join(P("M%d %dl%d %d" % a, "none", 2, "#7c5227") for a in ((70, 100, 24, 6), (66, 130, 26, 0), (76, 164, 24, -8), (264, 92, 24, -8), (268, 128, 26, 0), (260, 162, 24, 10), (150, 40, 4, 18), (204, 38, -2, 18), (180, 208, 0, -18))), 60, 204),
    ("shell", "hard shell (bao)", "protects the young plant", E(180, 124, 84, 70, "#4a3022", 3), 304, 34),
    ("meat", "white meat", "is stored food for the young plant", E(180, 124, 74, 60, "#ffffff", 2.4), 180, 72),
    ("wat", "coconut water", "keeps the young plant moist", E(180, 130, 54, 38, "#d6ecf7", 2.2), 170, 134),
    ("emb", "embryo", "grows into the new palm", E(240, 104, 9, 7, "#f2d35e", 2.2), 306, 98)])
PIC["ph-terrace"] = ("Rice terraces in Ifugao", R(0, 0, 360, 240, SKY, 0) + P("M0 240V96L90 30L200 60L360 200V240Z", "#a9845a", 2), [
    ("muy", "forest on top (muyong)", "soaks up rain and lets it out slowly", P("M8 92L90 30L196 60L180 84Q100 52 20 104Z", "#4f8f4a", 2.4) + "".join(E(x, y, 14, 12, "#6aa85a", 1.8) for x, y in ((44, 66), (72, 44), (100, 38), (130, 46), (160, 58))), 236, 34),
    ("canal", "stream and canals", "bring water from terrace to terrace", P("M176 78Q190 110 214 122T250 160T300 190T340 226", "none", 6, "#4a90c9"), 316, 160),
    ("field", "flooded rice fields", "hold the water on level steps", "".join(P("M%d %dH%dV%dH%dZ" % (20 + i * 10, 116 + i * 28, 176 + i * 34, 126 + i * 28, 20 + i * 10), "#8fce74" if i % 2 else "#9fd3ee", 2) for i in range(4)), 96, 148),
    ("wall", "walls of stone and mud", "stop the soil from sliding down", "".join(R(20 + i * 10, 126 + i * 28, 156 + i * 24, 14, "#8c8378", 1.8) for i in range(4)), 54, 222)])
PIC["ph-coast"] = ("From mangrove to coral reef", R(0, 0, 360, 84, SKY, 0) + P("M0 84H360V240H0Z", "#9ed0ee", 0) + P("M0 104Q60 108 110 142Q200 168 262 176Q320 184 360 238V240H0Z", "#e0c890", 2.2), [
    ("man", "mangrove trees", "break the waves and shelter young fish", "".join(E(x, 44, 26, 20, "#4f8f4a", 2.2) + P("M%d 60V96M%d 78L%d 112M%d 78L%d 112M%d 88L%d 114" % (x, x, x - 16, x, x + 16, x, x + 6), "none", 3.4, "#7a5230") for x in (30, 78)), 60, 16),
    ("sea", "seagrass bed", "is food for the dugong and holds the sand", "".join(P("M%d %dq-6 -14 2 -28M%d %dq6 -12 0 -26" % (x, y, x + 5, y), "none", 3, "#3f8f55") for x, y in ((130, 152), (146, 156), (162, 160), (178, 163), (194, 166))), 158, 204),
    ("cor", "coral reef", "is home to more kinds of fish than any other part of the sea", P("M226 174q-6 -24 6 -36q4 12 10 14q0 -22 14 -28q0 18 8 26q8 -14 20 -12q-6 16 0 38Z", "#ef8a8a", 2.4) + P("M280 180q0 -18 14 -20q16 0 16 22Z", "#f2b632", 2.2), 262, 116),
    ("deep", "deep blue water", "is where tuna swim", R(330, 100, 28, 60, HIT, 0), 334, 132)])
PIC["ph-bagyo"] = ("A typhoon cut through the middle", R(0, 0, 360, 240, "#dbe9f3", 0), [
    ("band", "rain bands", "bring heavy rain and gusts far from the center", "".join(P("M%d 190V120Q%d 84 %d 120V190Z" % (x, x + 18, x + 36), "#9fb1be", 2) for x in (14, 62, 262, 310)), 56, 72),
    ("wall", "eyewall", "has the strongest winds", P("M112 190V60Q134 30 158 62V190ZM202 190V62Q226 30 248 60V190Z", "#66788a", 2.4), 286, 62),
    ("eye", "eye", "is calm for a short time: stay inside!", R(158, 40, 44, 150, "#ffffff", 0) + P("M158 60V190M202 60V190", "none", 1.6), 180, 26),
    ("up", "rising warm air", "turns into cloud and feeds the storm", P("M136 176V96M136 90l-8 12h16ZM226 176V96M226 90l-8 12h16Z", RD, 3, RD), 100, 118),
    ("sea", "warm sea (about 27 °C or more)", "gives water vapor, the fuel of the storm", R(0, 190, 360, 50, "#3f8fc9", 0) + P("M0 192q15 -8 30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0t30 0", "none", 2.4, "#fff"), 180, 220)])
PIC["ph-trench"] = ("West of Luzon: the Manila Trench", R(0, 0, 360, 70, SKY, 0) + R(0, 70, 360, 170, "#e8a36b", 0), [
    ("sea", "sea floor plate", "is heavy and dives under Luzon", P("M0 104H100Q140 108 170 150L238 236H196L142 166Q124 136 96 132H0Z", "#6b7f8c", 2.6), 48, 120),
    ("tre", "trench", "is the deep valley where one plate dives", P("M0 70H176L126 112Q112 116 100 104H0Z", "#6fb3dc", 2) + P("M118 82V106M118 112l-7 -10h14Z", RD, 3, RD), 84, 86),
    ("land", "plate with Luzon on it", "is lighter and stays on top", P("M126 112L176 70H360V130H170Q146 128 126 112Z", "#b58b62", 2.6), 316, 104),
    ("mag", "magma", "forms where the diving plate gets deep and hot", P("M206 178Q214 160 226 168Q236 178 226 190Q210 192 206 178Z", "#f0562a", 2.2) + P("M226 164Q240 120 236 78", "none", 5, "#f0562a"), 286, 172),
    ("vol", "volcano", "is fed by the magma, like Pinatubo", P("M196 70L228 26H244L278 70Z", "#7d6a5a", 2.6) + P("M228 26q-10 -14 4 -18q12 -8 20 4q10 6 -8 14Z", "#d9dfe2", 1.8), 306, 34)])
PIC["ph-geo"] = ("Electricity from the heat of the Earth", R(0, 0, 360, 104, SKY, 0) + R(0, 104, 360, 70, "#c9a77c", 0) + R(0, 174, 360, 66, "#d9773f", 0), [
    ("hot", "hot rock with water", "turns the water into steam", E(120, 208, 90, 18, "#f0a04a", 2.2) + "".join(E(x, y, 3, 4, "#8cc4ea", 1.2) for x, y in ((80, 204), (104, 212), (130, 206), (156, 212))), 262, 212),
    ("up", "steam well", "brings the steam up", R(92, 60, 12, 142, "#eef1f3", 2.2) + P("M98 190V80M98 74l-6 10h12Z", RD, 2.4, RD), 48, 140),
    ("turb", "turbine", "is turned by the steam", P("M104 66H142", "none", 6, "#cfd9df") + E(164, 66, 24, 24, "#cfd9df", 2.6) + P("M164 44V88M142 66H186M148 50L180 82M180 50L148 82", "none", 3), 164, 28),
    ("gen", "generator", "changes the turning into electricity", R(196, 44, 44, 44, "#7d97c9", 2.6, 6) + T(218, 66, "G", 20, "#fff"), 262, 30),
    ("back", "return well", "puts the used water back into the ground", R(280, 80, 12, 110, "#8cc4ea", 2.2) + P("M286 94V176M286 184l-6 -10h12Z", "#1f5f8b", 2.4, "#1f5f8b"), 318, 140)])
PIC["ph-lindol"] = ("Inside an earthquake", R(0, 0, 360, 70, SKY, 0) + P("M0 70H150L230 240H0Z", "#c9a77c", 2.4) + P("M150 70H360V240H230Z", "#b58b62", 2.4), [
    ("fault", "fault", "is the crack along which the rock slips", P("M150 70L230 240", "none", 6, "#3f3733"), 256, 226),
    ("foc", "focus", "is the place inside the Earth where the slip begins", E(190, 156, 11, 11, RD, 2.6), 222, 156),
    ("epi", "epicenter", "is the place on the ground right above the focus", E(190, 70, 9, 9, "#f2b632", 2.6) + P("M190 82V142", "none", 2, "#3f3733"), 190, 44),
    ("wave", "seismic waves", "carry the energy in all directions", "".join(P("M%d 156A%d %d 0 0 1 190 %dM190 %dA%d %d 0 0 1 %d 156" % (190 - r, r, r, 156 - r, 156 - r, r, r, 190 + r), "none", 2.4, RD) for r in (30, 48, 66)), 106, 132),
    ("house", "houses near by", "shake; how strongly is called intensity", "".join(R(x, 46, 26, 24, "#fff6e0", 2.2) + P("M%d 46l17 -16l17 16Z" % (x - 4), O, 2.2) for x in (270, 312)), 306, 92)])
PIC["ph-parol"] = ("A parol with a circuit", R(0, 0, 360, 240, "#22304f", 0), [
    ("bat", "battery", "is the source of energy", R(28, 176, 62, 32, "#f2b632", 2.6, 4) + R(90, 185, 7, 14, "#cfd9df", 2) + T(58, 193, "+  −", 15), 58, 222),
    ("wire", "wires", "are the path for the current", P("M97 192H200V160M28 192H14V26H200V48", "none", 4, "#e2574c"), 52, 60),
    ("sw", "switch", "opens and closes the circuit", R(118, 184, 50, 16, "#22304f", 0) + E(122, 192, 5, 5, "#fff", 2) + E(164, 192, 5, 5, "#fff", 2) + P("M124 190L156 172", "none", 5, "#fff"), 146, 152),
    ("star", "colored paper", "lets part of the light through", P("M200 40L216 84H262L226 112L240 156L200 130L160 156L174 112L138 84H184Z", "#ef5d7a", 3), 300, 84),
    ("bulb", "bulb", "changes electrical energy into light and heat", E(200, 104, 14, 16, "#ffe98a", 2.6), 300, 136)])
PIC["ph-bag"] = ("What is in a go bag?", R(0, 0, 360, 240, "#f7f1e4", 0) + P("M60 70Q60 30 180 30T300 70V214Q300 228 286 228H74Q60 228 60 214Z", "#e2574c", 3) + R(78, 74, 204, 138, "#fbe3dd", 2.4, 8), [
    ("wat", "drinking water", "for the time when the tap does not work", R(94, 96, 30, 60, "#8cc4ea", 2.4, 6) + R(102, 86, 14, 12, "#1f5f8b", 2), 110, 176),
    ("rad", "radio with batteries", "gives PAGASA and local news without electricity", R(140, 104, 58, 38, "#5a6b74", 2.4, 5) + E(156, 123, 10, 10, "#cfd9df", 2) + P("M190 104L204 80", "none", 3), 170, 158),
    ("lamp", "flashlight", "is safer than a candle", P("M214 112H240L256 100V140L240 128H214Z", "#f2b632", 2.4), 240, 88),
    ("doc", "papers in plastic", "keeps birth certificates and IDs dry", R(216, 152, 44, 52, "#ffffff", 2.4, 3) + P("M224 166H252M224 176H252M224 186H244", "none", 2), 304, 178),
    ("aid", "first aid kit and medicine", "for small wounds and daily medicine", R(136, 174, 56, 32, "#ffffff", 2.4, 5) + P("M164 180V200M154 190H174", "none", 5, RD), 164, 222)])
PIC["ph-panahon"] = ("Two monsoons", R(0, 0, 360, 240, "#cfe8f6", 0) + P("M0 0H130Q150 40 96 74Q60 96 40 60L0 70Z", "#e6d3a3", 2) + P("M176 64q18 -10 26 8q-2 26 4 40q14 6 6 20q-18 2 -24 -14q-14 -26 -12 -54ZM204 148q14 -2 18 8q-6 10 -16 6ZM186 158q10 -2 12 6l-8 6ZM214 176q22 -8 34 8q0 26 -18 26q-24 -8 -16 -34ZM150 170l22 -26l4 4l-20 28Z", "#8fc47a", 2.2), [
    ("ph", "the Philippines", "lies between Asia and the Pacific", HIT and R(174, 62, 78, 150, HIT, 0), 226, 224),
    ("ami", "amihan (northeast monsoon)", "blows cool and drier, about November to February", P("M322 26L262 86M256 92l4 -18l14 14Z", "#2f77b8", 6, "#2f77b8") + P("M346 60L286 120M280 126l4 -18l14 14Z", "#2f77b8", 6, "#2f77b8"), 276, 28),
    ("hab", "habagat (southwest monsoon)", "blows warm and wet, about June to September", P("M30 226L90 166M96 160l-4 18l-14 -14Z", RD, 6, RD) + P("M74 236L134 176M140 170l-4 18l-14 -14Z", RD, 6, RD), 66, 146),
    ("asia", "Asia", "gets colder than the sea in January and warmer in July", R(0, 0, 120, 60, HIT, 0), 58, 34)])
WEB.update({
    "ph-palayan": (["rice plant@grass; algae@plankton", "grasshopper; golden snail@snail; mosquito larva@worm", "field frog@frog; ducks@duck", "rat snake@snake; egret@bird"], "riceplant>grasshopper riceplant>goldensnail algae>goldensnail algae>mosquitolarva grasshopper>fieldfrog mosquitolarva>fieldfrog goldensnail>ducks fieldfrog>ratsnake fieldfrog>egret grasshopper>egret"),
    "ph-bakawan": (["mangrove leaves@leaf; algae@plankton", "crab@crab; shrimp@shrimp; snail@snail", "mudskipper@fish; young grouper@fish", "monitor lizard@gecko; kingfisher@bird"], "mangroveleaves>crab mangroveleaves>shrimp algae>snail algae>shrimp shrimp>mudskipper crab>monitorlizard shrimp>younggrouper crab>younggrouper mudskipper>kingfisher mudskipper>monitorlizard"),
    "ph-bahura": (["plankton@plankton; seagrass@grass", "sardine@fish; dugong; sea urchin", "tuna@fish; triggerfish@fish", "reef shark@shark"], "plankton>sardine seagrass>dugong seagrass>seaurchin sardine>tuna seaurchin>triggerfish tuna>reefshark triggerfish>reefshark"),
    "ph-gubat": (["fig tree@tree; forest grass@grass", "flying lemur; fruit bat; deer@deer", "palm civet; python@snake", "Philippine eagle@hawk"], "figtree>flyinglemur figtree>fruitbat figtree>palmcivet forestgrass>deer fruitbat>python deer>python flyinglemur>Philippineeagle palmcivet>Philippineeagle")})
CV.update({
    "ph-ulan": cv("January → December (Manila)", "rain in a month", [[0, 8], [18, 6], [36, 14], [46, 45], [58, 86], [66, 92], [76, 74], [88, 36], [100, 16]], [["Move the ball to the <b>wettest</b> part of the year.", 58, 74, "In July and August the habagat brings warm, wet air to the west of Luzon."], ["Move the ball to the <b>driest</b> months.", 6, 30, "From about February to April little rain falls in Manila."]], sm=1),
    "ph-tide": cv("time →", "height of the sea", [[0, 50], [12, 88], [37, 12], [62, 88], [87, 12], [100, 50]], [["Move the ball to a time when you can walk on the <b>reef flat</b>.", 32, 42, "At low tide the water is far out. Come back before it rises."], ["Move the ball to <b>high tide</b>.", 7, 17, "The sea stands highest about twice a day on many coasts."]], sm=1),
    "ph-hangin": cv("from the edge, through the center, to the other edge", "wind speed", [[0, 18], [24, 40], [42, 96], [47, 40], [50, 6], [53, 40], [58, 96], [76, 40], [100, 18]], [["Move the ball to the <b>eye</b> of the typhoon.", 48, 52, "In the eye it is calm. The second half of the storm follows: stay inside."], ["Move the ball to the <b>eyewall</b>.", 38, 45, "The strongest winds are in the ring around the eye."]], sm=1),
    "ph-anino": cv("6 a.m. → 6 p.m.", "length of a flagpole’s shadow", [[0, 100], [22, 42], [50, 6], [78, 42], [100, 100]], [["Move the ball to <b>noon</b>.", 44, 56, "The Sun is almost overhead in our country, so the shadow is very short."], ["Move the ball to a <b>morning</b> time with a long shadow.", 0, 18, "The Sun is low in the east, so the shadow is long and points west."]], sm=1),
    "ph-pugo": cv("time after the rice is put in the pot", "temperature of the water", [[0, 12], [40, 88], [48, 92], [80, 92], [90, 92], [100, 96]], [["Move the ball to where the water is <b>boiling</b>.", 47, 90, "While water boils, its temperature stays at 100 °C. A bigger flame only makes steam faster."], ["Move the ball to where the water is <b>warming up</b>.", 2, 38, "Here the heat makes the particles move faster, and the temperature rises."]], sm=1)})
for _k, (_t, _b, _p) in PIC.items():
    PIC[_k] = (_t, _b, [q[:4] + (max(len(q[1]) * 3.8 + 4, min(356 - len(q[1]) * 3.8, q[4])), q[5]) for q in _p])
