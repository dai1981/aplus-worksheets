# Drawn pictures and curves of the UK history and geography units (run inside pics_soc.py)
GR, WA, ST, BR = "#bcd79a", "#6fb3df", "#c9c4b8", "#8b6a45"
def sk(h=130, f="#d9ecf8"): return R(0, 0, 360, h, f, 0)
def sheep(x, y): return E(x, y, 7, 4.6, "#fff", 1.4) + E(x + 7, y - 2, 2.6, 2.4, "#444", 0)
def pal(x, y, n, g=7, h=20): return "".join(P("M%s,%sv-%sl3,-4l3,4v%sZ" % (x + i * g, y, h, h), "#b98a55", 1.3) for i in range(n))
# ---- history
PIC["kmotte"] = ("A motte-and-bailey castle", sk(180) + R(0, 160, 360, 80, GR, 0), [
 ("mot", "the motte", "the steep mound of earth", P("M10,186C40,170 52,112 66,96H112C126,112 138,170 168,186Z", "#a9c77f"), 48, 150),
 ("kee", "the keep", "the strong wooden tower, the last place of safety", R(72, 40, 34, 54, "#b98a55") + P("M68,40L89,22L110,40Z", "#8b6a45") + R(84, 72, 10, 22, "#5d4127", 1.2) + R(78, 50, 6, 9, "#5d4127", 0) + R(94, 50, 6, 9, "#5d4127", 0), 89, 14),
 ("bai", "the bailey", "the courtyard where people, animals and workshops were", E(252, 184, 88, 26, "#d8c79a"), 252, 200),
 ("hal", "the hall", "the building where the lord ate with his men", R(216, 142, 52, 28, "#e8d3a4") + P("M210,142L242,120L274,142Z", "#c9a35c") + R(236, 154, 11, 16, "#5d4127", 1), 242, 112),
 ("pal", "the palisade", "the fence of sharp wooden stakes", pal(170, 172, 6) + pal(290, 172, 8), 316, 134),
 ("dit", "the ditch", "the deep hollow that slowed attackers", P("M8,194C60,214 130,212 170,204C200,222 300,224 350,196V212C300,236 200,238 168,222C120,232 50,228 8,212Z", "#7fa9c4"), 90, 214)])
PIC["kship"] = ("A Viking longship", sk(170) + R(0, 168, 360, 72, WA, 0), [
 ("sai", "the sail", "the big square of wool that caught the wind", P("M110,40H250C258,70 258,100 250,126H110C120,100 120,70 110,40Z", "#f1e4c8") + "".join(P("M%s,41C%s,70 %s,100 %s,125" % (x, x + 8, x + 8, x), "none", 9, "#c0573e") for x in (130, 166, 202, 236)), 180, 84),
 ("mas", "the mast", "the tall pole that could be taken down", R(176, 22, 7, 20, BR) + R(176, 126, 7, 26, BR), 200, 18),
 ("pro", "the prow", "the carved front of the ship, often a dragon’s head", P("M296,160C322,150 330,120 326,92C324,78 340,74 350,82L342,90C350,96 340,102 336,100C340,130 330,158 306,174Z", "#8b6a45") + E(337, 84, 2, 2, "#fff", 1), 316, 72),
 ("shi", "the shields", "the round boards hung along the side", "".join(E(92 + i * 27, 158, 12, 12, ("#c0573e", "#f0c95a", "#3f7fb5")[i % 3], 2) + E(92 + i * 27, 158, 3.4, 3.4, "#eee", 1.2) for i in range(8)), 180, 142),
 ("hul", "the hull", "the long, low body that could sail up shallow rivers", P("M44,150C60,164 70,170 90,172H290C304,172 316,164 322,156C314,192 290,204 260,206H110C76,204 52,186 44,150Z", "#a9774a") + P("M66,182H306M80,194H290", "none", 1.4), 180, 190),
 ("oar", "the oars", "the poles used when there was no wind", "".join(P("M%s,186L%s,222" % (x, x - 16), "none", 4, "#6b4a2c") + E(x - 18, 225, 4, 8, "#6b4a2c", 1, r=24) for x in (120, 160, 200, 240)), 100, 226)])
PIC["klegion"] = ("A Roman legionary", R(0, 0, 360, 240, "#f7f1e3", 0) + E(180, 226, 70, 8, "#ddd2b8", 0) + E(180, 62, 17, 19, "#e9bf98") + P("M160,196V216M200,196V216", "none", 13, "#e9bf98"), [
 ("hel", "the helmet", "the metal hat with guards for the cheeks and neck", P("M158,60C156,26 204,26 202,60L206,72H196L192,54H168L164,72H154Z", "#d9b24a") + P("M180,34V16", "none", 7, "#c0392b"), 226, 34),
 ("arm", "the body armour", "the overlapping strips of iron on the chest", R(152, 84, 56, 54, "#b9c0c6", 2.4, 6) + P("M152,96H208M152,108H208M152,120H208M180,84V138", "none", 1.8), 180, 76),
 ("shi", "the shield (scutum)", "the big curved board used to make a ‘tortoise’", R(212, 86, 58, 104, "#c0392b", 2.6, 10) + E(241, 138, 11, 13, "#d9b24a") + P("M241,96V122M241,154V180M222,138H228M254,138H260", "none", 3, "#f0c95a"), 241, 204),
 ("jav", "the javelin (pilum)", "the throwing spear that bent when it hit", P("M122,30V214", "none", 5, "#8b6a45") + P("M122,60V20L118,28M122,20L126,28", "none", 3, "#6b7278"), 100, 40),
 ("swo", "the short sword (gladius)", "the weapon for stabbing at close range", R(138, 136, 8, 42, "#d7dce0", 1.8, 2) + R(133, 130, 18, 6, "#8b6a45", 1.6, 2) + R(139, 118, 6, 12, "#8b6a45", 1.6), 86, 156),
 ("tun", "the tunic", "the red woollen garment under the armour", P("M150,138H210L216,178H144Z", "#c94f3d"), 180, 162),
 ("san", "the hobnailed sandals", "the footwear for marching 30 km a day", R(150, 206, 20, 14, "#7a5230", 2, 3) + R(190, 206, 20, 14, "#7a5230", 2, 3), 180, 226)])
PIC["kmanor"] = ("A medieval manor", sk(70) + R(0, 60, 360, 180, "#cfe0a8", 0), [
 ("man", "the manor house", "the home of the lord", R(20, 40, 70, 42, "#e8dcc0") + P("M14,40L55,16L96,40Z", "#8d5a3c") + R(48, 60, 14, 22, "#5d4127", 1.4) + win(28, 50, 2, 1, 50, 9, 10, 12, "#bcdcf2"), 55, 94),
 ("chu", "the church", "the building the villagers paid a tithe to", R(148, 42, 48, 36, "#d9d4c8") + R(196, 22, 22, 56, "#d9d4c8") + P("M194,22L207,4L220,22Z", "#7b8790") + P("M144,42L172,26L198,42Z", "#7b8790"), 176, 92),
 ("fie", "the strips in the open fields", "the long, thin plots farmed by the villagers", "".join(R(16 + i * 20, 150, 18, 78, ("#e3c56a", "#a9c77f", "#c9a35c")[i % 3], 1) for i in range(8)), 96, 190),
 ("com", "the common", "the land where everyone could graze their animals", E(272, 194, 74, 34, "#9ccb7a") + sheep(240, 186) + sheep(272, 200) + sheep(300, 184), 272, 220),
 ("mil", "the watermill", "the place where the lord made people grind their corn", R(292, 96, 40, 34, "#e6c48f") + P("M288,96L312,78L336,96Z", "#8d5a3c") + E(286, 120, 15, 15, "none", 3, "#6b4a2c") + P("M286,105V135M271,120H301", "none", 2.4, "#6b4a2c"), 318, 142),
 ("riv", "the river", "the water that turned the wheel and gave fish", P("M360,40C310,60 262,80 262,116C262,146 330,150 360,150V160C320,162 246,158 246,116C246,72 300,52 360,30Z", WA, 1.6), 270, 72),
 ("cot", "the villagers’ cottages", "the small homes of mud, wood and thatch", "".join(house(x, 112, "#e9d9b0", "#c9a35c") for x in (30, 88, 146, 200)), 126, 144)])
PIC["ktrench"] = ("A British trench, 1916", sk(240, "#dfe5e6") + P("M0,90H140V214H262V90H360V240H0Z", "#a5825a") + P("M0,90H140M262,90H360", "none", 3, "#6f8a4a"), [
 ("noo", "no man’s land", "the empty ground between the two sides", P("M264,88C280,80 292,98 306,88C320,82 340,92 358,86V96H264Z", "#8f7350") + E(330, 90, 14, 4, "#6d563a", 1), 318, 112),
 ("wir", "the barbed wire", "the sharp barrier in front of the trench", P("M284,84V56M310,84V56M336,84V56M278,62C290,52 300,76 312,62S334,74 346,60M278,74C290,66 300,84 312,74S334,82 346,72", "none", 2, "#444"), 312, 44),
 ("par", "the parapet of sandbags", "the bags that stopped bullets at the front", "".join(E(x, y, 12, 6, "#d8c79a", 1.6) for x, y in ((246, 84), (268, 84), (257, 74), (246, 64), (268, 64))), 226, 58),
 ("fir", "the fire step", "the ledge soldiers stood on to shoot", R(226, 150, 36, 64, "#b98a55") + P("M226,160H262", "none", 1.6), 244, 180),
 ("duc", "the duckboards", "the wooden slats that kept feet out of the mud", R(144, 202, 80, 8, "#c79a62") + P("M152,202V210M164,202V210M176,202V210M188,202V210M200,202V210M212,202V210", "none", 1.6), 184, 224),
 ("dug", "the dugout", "the shelter cut into the wall", R(64, 130, 76, 62, "#4d3a26") + P("M64,130H140M72,130V192M132,130V192", "none", 5, "#b98a55") + R(82, 170, 40, 8, "#8b6a45", 1.4), 100, 118),
 ("lad", "the ladder", "the way ‘over the top’", P("M196,200L222,74M208,202L234,76", "none", 3.4, "#7a5230") + "".join(P("M%s,%sl12,2" % (199 + i * 4.1, 184 - i * 20), "none", 3, "#7a5230") for i in range(6)), 190, 90)])
PIC["kfactory"] = ("An industrial town about 1850", sk(150, "#e2e0d8") + R(0, 140, 360, 100, "#cbbf9f", 0), [
 ("mil", "the cotton mill", "the factory full of spinning machines", R(16, 56, 104, 92, "#c0694e") + win(26, 66, 6, 4, 15, 19, 9, 11, "#f3e6b0"), 68, 48),
 ("chi", "the chimney", "the tall stack of the steam engine", P("M128,148L132,30H146L150,148Z", "#b05b42") + P("M139,28C130,14 154,12 146,2C166,2 186,8 206,4", "none", 7, "#9b9b98"), 172, 24),
 ("can", "the canal", "the slow, cheap way to move coal", R(0, 196, 360, 30, "#7fb0cf", 1.6) + P("M196,204H276L268,218H204Z", "#7a4a2b", 1.8) + R(214, 194, 40, 10, "#333", 1), 236, 227),
 ("rai", "the railway", "the fast way to move people and goods", P("M160,140H360M160,146H360", "none", 2.4, "#555") + R(196, 114, 34, 22, "#2f6f4a", 2, 3) + R(214, 104, 16, 12, "#2f6f4a", 2) + R(200, 104, 6, 10, "#333", 1.4) + "".join(E(x, 137, 5, 5, "#ddd", 2) for x in (202, 214, 226, 246, 266)) + R(238, 114, 36, 20, "#b08a4a", 2), 236, 92),
 ("bac", "the back-to-back houses", "the crowded homes of the workers", "".join(R(288 + i * 22, 88, 22, 44, "#b5785c", 1.8) + P("M%s,88l11,-12l11,12Z" % (288 + i * 22), "#6d6d73", 1.8) + R(295 + i * 22, 114, 8, 18, "#4a3526", 1) + R(294 + i * 22, 96, 9, 9, "#f3e6b0", 1) for i in range(3)), 320, 66),
 ("pum", "the street pump", "the water tap that could spread cholera", R(172, 158, 9, 28, "#4b6b7d", 2) + P("M181,164h9v7M172,162l-10,12", "none", 3.4, "#4b6b7d"), 176, 192)])
PIC["kroman"] = ("A Roman road, cut open", sk(70) + P("M0,70H360V240H0Z", "#a5825a") , [
 ("sur", "the paving stones", "the hard top that carts drove on", P("M50,82C120,62 240,62 310,82V98C240,78 120,78 50,98Z", "#b9b4a8") + "".join(P("M%s,%sv15" % (x, y), "none", 1.6) for x, y in ((90, 74), (130, 69), (170, 67), (210, 68), (250, 71))), 180, 60),
 ("cam", "the camber", "the curve that made rain run off", P("M96,50C140,32 220,32 264,50M96,50l12,-1M96,50l5,-10M264,50l-12,-1M264,50l-5,-10", "none", 4, "#2f7fc1"), 180, 24),
 ("gra", "the gravel layer", "the small stones packed under the top", P("M50,98C120,78 240,78 310,98V126C240,110 120,110 50,126Z", "#d9c49a") + "".join(E(70 + i * 17, 108 - (0 if i in (0, 13) else 6), 3, 2.4, "#9c8a62", .8) for i in range(14)), 180, 100),
 ("lar", "the large stones", "the heavy base at the bottom", P("M50,126C120,110 240,110 310,126V162H50Z", "#8f8a80") + "".join(E(70 + i * 24, 146, 11, 9, "#aaa598", 1.6) for i in range(10)), 180, 172),
 ("dit", "the ditch", "the channel at each side that carried water away", P("M8,70C14,110 38,110 44,78L50,82V70Z", WA) + P("M352,70C346,110 322,110 316,78L310,82V70Z", WA), 28, 122)])
# ---- geography
PIC["kriver"] = ("A river from source to mouth", sk(110) + P("M0,96C30,40 50,20 84,30C110,38 120,70 160,76L360,96V240H0Z", "#b9d596") + P("M20,72C40,34 60,26 84,30C104,36 110,58 128,68C96,84 50,84 20,72Z", "#a89b7c", 0), [
 ("sou", "the source", "the place high in the hills where the river begins", E(74, 46, 13, 9, WA), 74, 24),
 ("wat", "the waterfall", "the drop where hard rock lies over soft rock", R(96, 78, 26, 30, "#7d766c") + P("M102,78V108M109,78V108M116,78V108", "none", 5, "#e8f6ff"), 138, 88),
 ("tri", "the tributary", "the smaller river that joins the main one", P("M262,88C250,106 226,112 206,136", "none", 8, WA), 272, 104),
 ("con", "the confluence", "the point where two rivers meet", E(200, 142, 13, 11, "#ffd98a", 2.6), 176, 126),
 ("mea", "the meander", "the bend, with a river cliff outside and a slip-off slope inside", P("M206,150C236,160 246,176 220,184C188,192 150,176 140,196", "none", 15, WA), 246, 176),
 ("oxb", "the ox-bow lake", "the curved lake cut off from the river", P("M92,164C62,150 48,186 80,196", "none", 11, WA), 62, 214),
 ("flo", "the floodplain", "the flat land covered when the river overflows", P("M262,196C280,180 330,186 346,206C330,220 280,220 262,196Z", "#dfe6a0"), 304, 232 - 28),
 ("mou", "the mouth", "the place where the river meets the sea", P("M132,190C140,208 150,220 140,240H222C196,222 180,214 158,198Z", "#3f86c0"), 178, 226)])
PIC["kriver"][2][0:0] = [("cha", "the river channel", "the bed and banks that hold the water", P("M80,52C92,62 100,68 104,80M112,108C120,128 170,120 196,140", "none", 9, WA), 150, 110)]
PIC["kcoast"] = ("A coast shaped by the sea", R(0, 0, 360, 240, "#d9ecf8", 0) + R(0, 120, 360, 120, WA, 0), [
 ("hea", "the headland", "the hard rock that sticks out into the sea", P("M0,64H150V150C120,160 60,152 0,160Z", "#e9dcc0") + P("M0,56H152V68H0Z", GR), 70, 48),
 ("cav", "the cave", "the hollow made where waves open a crack", P("M46,156V128C46,112 70,112 70,128V155Z", "#4d4436"), 58, 104),
 ("arc", "the arch", "the hole worn right through the rock", P("M150,64H214V152H198V112C198,92 168,92 168,112V152H150Z", "#e9dcc0") + P("M150,56H216V68H150Z", GR), 184, 82),
 ("sta", "the stack", "the pillar left when the roof falls in", P("M238,74H266L270,154H234Z", "#e9dcc0") + P("M236,68H268V78H236Z", GR), 252, 58),
 ("stu", "the stump", "the last low piece, covered at high tide", P("M288,142H316L320,156H284Z", "#d9caa8"), 302, 132),
 ("bay", "the bay with a beach", "the curve where soft rock has worn back and sand collects", P("M0,240V186C60,176 100,196 110,240Z", "#f0dca0"), 46, 214),
 ("spi", "the spit", "the long finger of sand made by longshore drift", P("M110,240C150,210 230,204 296,196C306,196 306,206 296,208C240,216 180,226 160,240Z", "#f0dca0"), 224, 224)])
PIC["kice2"] = ("A valley shaped by ice", R(0, 0, 360, 240, "#d9ecf8", 0) + P("M0,122L44,112L92,66L142,78L176,10L212,78L262,44L300,92L360,86V200H0Z", "#c3bbab", 1.6) + P("M0,150C60,150 80,200 180,200S300,150 360,150V240H0Z", GR), [
 ("pyr", "the pyramidal peak", "the pointed top where three corries meet", P("M142,78L176,10L212,78Z", "#9a9184") + P("M176,10L163,36L172,32L180,40L189,34Z", "#fff", 1.4), 206, 22),
 ("are", "the arête", "the knife-edge ridge between two corries", P("M176,78L212,78L262,44L300,92L240,130Z", "#aca294") + P("M212,76L262,44L300,90", "none", 4, "#5e574c"), 274, 38),
 ("cor", "the corrie", "the armchair-shaped hollow where a glacier began", P("M44,120C46,66 98,44 142,78C146,100 124,124 92,126Z", "#857c6e") + P("M66,112C72,84 104,74 124,92C120,110 94,118 66,112Z", "#6a6256", 1.4), 58, 60),
 ("tar", "the tarn", "the round lake in the bottom of the corrie", E(96, 104, 21, 9, "#4f93c4", 1.8), 96, 132),
 ("uva", "the U-shaped valley", "the wide, flat trough with steep sides", P("M0,120C40,130 66,190 130,196H232C292,190 314,130 360,120V152C320,160 300,206 232,210H130C62,206 40,160 0,152Z", "#a9cf8a"), 34, 176),
 ("rib", "the ribbon lake", "the long, thin lake on the valley floor", P("M136,196C150,182 214,182 226,196C236,212 218,232 182,232S122,212 136,196Z", "#4f93c4"), 182, 212),
 ("han", "the hanging valley", "the side valley left high up, often with a waterfall", P("M300,92L360,86V122C340,126 324,130 312,146L292,120Z", "#c3d99c") + P("M308,130V170", "none", 6, "#eaf7ff"), 334, 104)])
def osb(x, y, o): return "<g transform='translate(%d %d)'>%s%s</g>" % (x, y, R(-54, -34, 108, 68, "#fff", 1.6, 9, "#c9c2b4"), o)
PU = "#7d2a7d"; BL = "#1f6fb5"
PIC["kos"] = ("Ordnance Survey symbols", R(0, 0, 360, 240, "#f2eee2", 0), [
 ("cht", "a church with a tower", "a church with a square top", osb(62, 40, R(-8, 2, 16, 16, "#222", 0) + P("M0,2V-20M-8,-12H8", "none", 3.4, "#222")), 62, 64),
 ("chs", "a church with a spire", "a church with a pointed top", osb(180, 40, E(0, 10, 9, 9, "#222", 0) + P("M0,2V-20M-8,-12H8", "none", 3.4, "#222")), 180, 64),
 ("par", "parking", "a place to leave your car", osb(298, 40, R(-13, -14, 26, 28, BL, 0, 3) + T(0, 1, "P", 20, "#fff")), 298, 64),
 ("vie", "a viewpoint", "a place with a great view", osb(62, 120, "".join(P("M%s,%sL%s,%s" % (7 * c, 7 * s_, 17 * c, 17 * s_), "none", 3, BL) for c, s_ in ((1, 0), (.71, .71), (0, 1), (-.71, .71), (-1, 0), (-.71, -.71), (0, -1), (.71, -.71)))), 62, 144),
 ("cam", "a campsite", "a place to put up a tent", osb(180, 120, P("M-17,14L0,-14L17,14Z", BL, 0) + P("M0,-14V14", "none", 2, "#fff")), 180, 144),
 ("pic", "a picnic site", "a place to eat outdoors", osb(298, 120, P("M-14,-6H14M-18,4H18M-6,-6L-12,14M6,-6L12,14", "none", 3.6, BL)), 298, 144),
 ("inf", "an information centre", "a place to ask for help and leaflets", osb(62, 200, R(-13, -15, 26, 30, BL, 0, 3) + T(0, 1, "i", 22, "#fff")), 62, 224),
 ("sta", "a railway station", "a red dot on a black line", osb(180, 200, P("M-40,0H40", "none", 4, "#222") + E(0, 0, 9, 9, "#d0332b", 2.4)), 180, 224),
 ("bus", "a public house (PH)", "a place to buy a meal and a drink", osb(298, 200, T(0, 1, "PH", 20, BL)), 298, 224)])
PIC["kinst"] = ("A school weather station", sk(180) + R(0, 178, 360, 62, GR, 0), [
 ("the", "the thermometer", "the instrument for temperature, in °C", R(30, 60, 15, 84, "#fff", 2.4, 7) + E(37.5, 146, 12, 12, "#d0332b") + R(34.5, 92, 6, 50, "#d0332b", 0) + "".join(P("M47,%sh7" % y, "none", 1.6) for y in range(72, 134, 12)), 40, 172),
 ("rai", "the rain gauge", "the instrument for rainfall, in millimetres", P("M84,96H124L114,112V170H94V112Z", "#eef6fb") + R(96, 142, 16, 27, WA, 0), 104, 184),
 ("ane", "the anemometer", "the instrument for wind speed", P("M170,172V72M148,72H192M170,72V56", "none", 4, "#555") + "".join(E(x, y, 8, 8, "#e07b00") for x, y in ((146, 72), (194, 72), (170, 52))), 170, 36),
 ("van", "the wind vane", "the instrument for wind direction", P("M242,172V66M222,92H262", "none", 4, "#555") + P("M214,60H264V52L278,64L264,76V68H214L206,76V52Z", "#3f7fb5") + T(222, 104, "W", 13) + T(262, 104, "E", 13), 242, 40),
 ("bar", "the barometer", "the instrument for air pressure, in millibars", E(318, 92, 28, 28, "#fff") + E(318, 92, 28, 28, "none", 5, "#8b6a45") + P("M318,92L332,76", "none", 3.4, "#d0332b") + P("M300,84l4,2M306,74l3,4M318,70v5M336,86l-4,2", "none", 2), 318, 136),
 ("scr", "the Stevenson screen", "the white box with slats that keeps the sun off", R(290, 156, 58, 40, "#fff") + P("M294,164H344M294,172H344M294,180H344M294,188H344", "none", 2, "#aaa") + P("M296,196V222M342,196V222", "none", 4, "#ccc"), 318, 230)])
PIC["krelief"] = ("Relief rainfall", R(0, 0, 360, 240, "#d9ecf8", 0) + P("M0,200H60L170,70L196,70L300,200H360V240H0Z", "#a9c77f"), [
 ("sea", "the Atlantic Ocean", "the water that evaporates", P("M0,196H64L40,240H0Z", "#3f86c0"), 26, 224),
 ("ris", "warm, moist air rising", "the air pushed up by the hills", P("M24,176C60,170 92,136 118,100M118,100l-15,5M118,100l-1,16", "none", 7, "#e07b00"), 50, 138),
 ("clo", "condensation", "the cloud that forms when rising air cools", P("M96,52C84,30 116,18 126,30C134,10 170,12 172,32C194,28 200,56 180,60H108C98,60 94,58 96,52Z", "#fff"), 138, 42),
 ("rai", "heavy rain", "the drops that fall on the windward side", P("M112,66l-6,14M128,66l-6,14M144,66l-6,14M120,84l-6,14M136,84l-6,14M160,64l-5,12", "none", 3.6, "#2f7fc1"), 88, 82),
 ("sin", "dry air sinking", "the air that warms on the way down", P("M206,58C240,76 262,112 284,150M284,150l-14,-8M284,150l1,-16", "none", 7, "#c0392b"), 268, 92),
 ("sha", "the rain shadow", "the drier land in the east", P("M226,108L300,200H360V240H226Z", "#e6d58a"), 312, 218)])
PIC["ksub"] = ("A destructive plate boundary", R(0, 0, 360, 240, "#d9ecf8", 0) + R(0, 118, 360, 122, "#e58a5a", 0), [
 ("sea", "the sea", "the water above the thin plate", P("M0,72H150L164,92H0Z", WA), 40, 82),
 ("oce", "the oceanic plate", "the thin, dense plate that sinks", P("M0,92H150L262,204L236,222L136,124H0Z", "#7c8791"), 60, 108),
 ("con", "the continental plate", "the thick, light plate that stays on top", P("M166,92L180,76L214,66L232,40L252,34L272,64L360,72V140H214Z", "#c9b287"), 318, 104),
 ("tre", "the ocean trench", "the deep valley where the plate starts to go down", P("M140,88L156,112L172,86", "none", 5, "#1f4f7a"), 146, 62),
 ("vol", "the volcano", "the mountain built by rising magma", P("M214,68L240,28L254,28L280,70C258,64 236,62 214,68Z", "#8f7350") + P("M238,30L247,14L256,30", "#e0532f", 1.6), 296, 40),
 ("mag", "the rising magma", "the melted rock moving up through the crust", P("M250,196C236,170 256,150 246,120C242,96 250,70 247,40", "none", 9, "#d0332b"), 276, 158),
 ("man", "the mantle", "the hot rock that moves slowly under the plates", P("M20,196C40,176 90,176 110,196C90,216 40,216 20,196M20,196l3,-14M20,196l13,-4", "none", 5, "#a33a16"), 64, 226)])
PIC["kfocus"] = ("Inside an earthquake", sk(90) + R(0, 88, 360, 152, "#c9a877", 0) + P("M0,120H360M0,160H360M0,200H360", "none", 1, "#a5825a"), [
 ("epi", "the epicentre", "the point on the surface right above the start", E(170, 88, 9, 9, "#ffd98a", 3), 170, 68),
 ("foc", "the focus", "the point deep in the crust where the rock slips", P("M170,168l5,12l13,1l-10,8l4,13l-12,-7l-12,7l4,-13l-10,-8l13,-1Z", "#d0332b"), 206, 190),
 ("wav", "the seismic waves", "the shaking that spreads out in circles", E(170, 184, 38, 38, "none", 3.4, "#7a4fb0") + E(170, 184, 62, 54, "none", 3, "#7a4fb0") + P("M88,206C70,170 74,130 110,104M252,206C270,170 266,130 230,104", "none", 2.8, "#7a4fb0"), 268, 146),
 ("fau", "the fault", "the crack between two blocks of rock", P("M112,238L136,210M200,150L250,90", "none", 6, "#4d3a26"), 262, 108),
 ("bui", "the damaged buildings", "the homes shaken most, close to the centre", house(120, 62) + "<g transform='rotate(14 210 80)'>" + house(200, 60) + "</g>", 236, 40)])
PIC["kcity"] = ("A city from the centre to the edge", R(0, 0, 360, 240, GR, 0), [
 ("fri", "the rural–urban fringe", "the edge, with golf courses and retail parks", E(180, 122, 172, 112, "#d3e2a6"), 44, 60),
 ("sub", "the outer suburbs", "the area of semi-detached homes with gardens", E(180, 122, 134, 88, "#f3dca2"), 78, 122),
 ("inn", "the inner city", "the area of old terraces and former factories", E(180, 122, 88, 58, "#e6a27f"), 180, 160),
 ("cbd", "the CBD", "the centre, with offices, shops and high rents", E(180, 122, 44, 30, "#9fb9d8") + "".join(R(152 + i * 12, 132 - h, 10, h, "#5f7fa3", 1.2) for i, h in enumerate((16, 28, 36, 24, 14))), 180, 84)])
PIC["krain"] = ("Layers of the rainforest", R(0, 0, 360, 240, "#d9ecf8", 0), [
 ("eme", "the emergent layer", "the tallest trees, over 40 metres, in full sun and wind", R(96, 40, 8, 180, BR, 1.6) + R(254, 46, 8, 174, BR, 1.6) + E(100, 32, 46, 20, "#3f8f4b") + E(258, 38, 46, 20, "#3f8f4b"), 180, 30),
 ("can", "the canopy", "the thick roof of leaves where most animals live", "".join(E(x, 86, 36, 20, "#5aa85c") for x in (30, 84, 140, 196, 250, 304, 346)), 180, 86),
 ("und", "the understorey", "the shady layer of young trees", "".join(R(x - 2, 140, 5, 60, BR, 1) + E(x, 136, 20, 13, "#7cbf6d") for x in (40, 136, 182, 228, 320)), 182, 136),
 ("shr", "the shrub layer", "the dark layer of bushes and large leaves", "".join(E(x, 192, 22, 10, "#97cc80") for x in (24, 74, 124, 176, 226, 288, 338)), 74, 178),
 ("flo", "the forest floor", "the ground where leaves rot very fast", R(0, 206, 360, 34, "#8a6a44"), 180, 224)])
PIC["kquarry"] = ("A chalk hill cut open", sk(240) + P("M0,170C60,90 120,60 180,60S300,90 360,170V240H0Z", "#fff"), [
 ("soi", "the topsoil", "the dark layer with roots and humus", P("M0,170C60,90 120,60 180,60S300,90 360,170V182C300,102 240,72 180,72S60,102 0,182Z", "#6b4a2c"), 292, 90),
 ("sub", "the subsoil", "the paler layer with less humus", P("M0,182C60,102 120,72 180,72S300,102 360,182V194C300,116 240,86 180,86S60,116 0,194Z", "#b98a55"), 66, 90),
 ("cha", "the chalk", "the permeable rock that lets water through", P("M0,194C60,116 120,86 180,86S300,116 360,194V206H0Z", "#f6f3e8") + P("M110,130h16M200,120h18M160,160h20M240,170h16M80,176h14", "none", 2, "#c9c4b8"), 180, 140),
 ("cla", "the clay", "the impermeable rock that stops water", R(0, 206, 360, 34, "#8f9aa5"), 180, 226),
 ("spr", "the spring", "the place where water comes out at the foot of the hill", P("M330,204C340,196 350,200 358,204V214H326Z", WA), 318, 186)])
# ---- curves
def C1(n, x, y, p, c, **o): return dict(o, n=n, x=x, y=y, p=p, c=c)
def yx(a, b): return lambda q: round((q - a) / (b - a) * 100, 1)
f = yx(1050, 1550)
CV["kpeople"] = C1("People of England", "Year", "Millions", [[f(a), b * 15] for a, b in ((1050, 1.8), (1150, 2.8), (1220, 4), (1300, 4.75), (1347, 4.8), (1351, 2.6), (1377, 2.5), (1450, 1.9), (1500, 2.2), (1550, 3))], [["Drag the ball to the year the <b>Black Death</b> cut the population.", f(1346), f(1353), "Between 1348 and 1350 a third to a half of the people died."], ["Drag the ball to the <b>largest</b> population before the plague.", f(1296), f(1347.5), "By 1300 nearly five million people were short of land and food."], ["Drag the ball to the <b>lowest</b> point after the plague.", f(1425), f(1480), "The plague kept coming back, so the number stayed low for a hundred years."]], xt=[[f(q), str(q)] for q in (1100, 1200, 1300, 1400, 1500)], yt=[[15 * k, str(k)] for k in (1, 2, 3, 4, 5)])
f = yx(1800, 2020)
CV["kcoal"] = C1("Coal dug in Britain", "Year", "Million tonnes", [[f(a), b / 3.1] for a, b in ((1800, 15), (1830, 31), (1850, 65), (1875, 135), (1900, 229), (1913, 292), (1926, 128), (1928, 241), (1938, 231), (1950, 220), (1970, 147), (1983, 119), (1984, 51), (1988, 104), (2000, 31), (2020, 2))], [["Drag the ball to the year Britain dug the <b>most</b> coal.", f(1909), f(1917), "In 1913 over a million miners dug 292 million tonnes."], ["Drag the ball to the <b>General Strike</b> of 1926, when the pits stood still.", f(1924), f(1927.4), "Miners were locked out for months, so output fell by half."], ["Drag the ball to the <b>miners’ strike</b> of 1984.", f(1983.3), f(1986), "The strike lasted a year. Most pits closed soon after."], ["Drag the ball to the time when <b>almost no</b> coal was dug.", f(2008), 100, "The last deep mine closed in 2015."]], xt=[[f(q), str(q)] for q in (1800, 1850, 1900, 1950, 2000)], yt=[[100 / 3.1, "100"], [200 / 3.1, "200"], [300 / 3.1, "300"]])
f = yx(1801, 1911)
CV["ktowns"] = C1("People living in towns", "Year", "% of people", [[f(a), b] for a, b in ((1801, 20), (1821, 27), (1841, 40), (1851, 51), (1871, 65), (1891, 75), (1911, 79))], [["Drag the ball to the year when <b>half</b> of the people lived in towns.", f(1846), f(1854), "The census of 1851 was the first with more people in towns than in the countryside."], ["Drag the ball to the time when only about <b>1 in 5</b> lived in towns.", 0, f(1807), "In 1801 most people still worked on the land."], ["Drag the ball to the time when <b>3 in 4</b> people lived in towns.", f(1887), f(1897), "By 1891 the towns had grown far faster than the villages."]], sm=1, xt=[[f(q), str(q)] for q in (1801, 1831, 1861, 1891)], yt=[[25, "25"], [50, "50"], [75, "75"]])
f = yx(1927, 1937)
CV["kjobless"] = C1("Unemployment in Germany", "Year", "Millions out of work", [[f(a), b * 15] for a, b in ((1927, 1.3), (1928, 1.4), (1929, 1.9), (1930, 3.1), (1931, 4.5), (1932, 5.6), (1933, 4.8), (1934, 2.7), (1935, 2.2), (1936, 1.6), (1937, .9))], [["Drag the ball to the year with the <b>most</b> people out of work.", f(1931.6), f(1932.5), "In 1932 the Nazis became the largest party in the Reichstag."], ["Drag the ball to the years <b>before</b> the Wall Street Crash.", 0, f(1929), "In the late 1920s most Germans had work and few voted for Hitler."], ["Drag the ball to the time when unemployment was <b>rising fastest</b>.", f(1929.8), f(1931.3), "American loans were called back after the crash of October 1929."]], xt=[[f(q), str(q)] for q in (1928, 1930, 1932, 1934, 1936)], yt=[[30, "2"], [60, "4"], [90, "6"]])
CV["khydro"] = C1("A storm hydrograph", "Hours after the storm began", "Discharge (cumecs)", [[0, 14], [16, 14], [26, 20], [36, 44], [46, 78], [52, 84], [60, 74], [72, 46], [84, 26], [100, 16]], [["Drag the ball to the <b>peak discharge</b>.", 48, 56, "This is the moment the river carries the most water, and the risk of a flood is greatest."], ["Drag the ball to the <b>rising limb</b>.", 27, 46, "Water runs off the land and reaches the river quickly."], ["Drag the ball to the <b>falling limb</b>.", 57, 92, "The river goes down again as less water arrives."], ["Drag the ball to the <b>base flow</b> before the storm.", 0, 17, "Groundwater keeps the river going between storms."]], sm=1, t=[[20, 92, "heaviest rain", 90, "#1a5ca3"]], bands=[[12, 28, "#d5e8f7", ""]], xt=[[0, "0"], [20, "6"], [40, "12"], [60, "18"], [80, "24"], [100, "30"]])
f = yx(1880, 2024)
CV["kwarm"] = C1("Global temperature", "Year", "°C above 1850–1900", [[f(a), 10 + b * 52] for a, b in ((1880, .2), (1895, .1), (1910, 0), (1925, .15), (1940, .4), (1955, .2), (1970, .3), (1980, .55), (1990, .7), (2000, .8), (2010, 1.0), (2016, 1.3), (2021, 1.2), (2024, 1.55))], [["Drag the ball to the time when the world had warmed by about <b>1°C</b>.", f(2005), f(2013.5), "It took over a century to reach 1°C."], ["Drag the ball to the years with the <b>fastest</b> warming.", f(1978), 100, "Since the 1970s the world has warmed by about 0.2°C every ten years."], ["Drag the ball to the <b>coolest</b> years on the graph.", f(1902), f(1918), "Temperatures were lowest around 1910."]], xt=[[f(q), str(q)] for q in (1880, 1920, 1960, 2000)], yt=[[10, "0"], [36, "0.5"], [62, "1"], [88, "1.5"]])
f = yx(1800, 2100)
CV["kworld"] = C1("World population", "Year", "Billions", [[f(a), b * 9] for a, b in ((1800, 1), (1850, 1.26), (1900, 1.65), (1927, 2), (1950, 2.5), (1960, 3), (1974, 4), (1987, 5), (1999, 6), (2011, 7), (2022, 8), (2050, 9.6), (2084, 10.3), (2100, 10.2))], [["Drag the ball to the time when the world had <b>4 billion</b> people.", f(1969), f(1979), "It reached 4 billion in 1974, twice as many as in 1927."], ["Drag the ball to the years of the <b>fastest</b> growth.", f(1955), f(2022), "Better health care cut the death rate while families were still large."], ["Drag the ball to the time when the UN expects the population to <b>stop growing</b>.", f(2070), 100, "The UN expects a peak of about 10 billion in the 2080s."]], sm=1, xt=[[f(q), str(q)] for q in (1800, 1900, 2000, 2100)], yt=[[18, "2"], [36, "4"], [54, "6"], [72, "8"], [90, "10"]])
f = yx(1700, 1810)
CV["kships"] = C1("Africans carried on British ships", "Year", "Thousands each ten years", [[f(a), b / 4.2] for a, b in ((1700, 140), (1720, 190), (1740, 220), (1760, 340), (1775, 230), (1790, 330), (1800, 390), (1807, 260), (1808, 2), (1810, 2))], [["Drag the ball to the year of the <b>Abolition Act</b>.", f(1805.5), f(1809), "Parliament made the trade illegal in British ships in 1807. Slavery itself went on until the 1830s."], ["Drag the ball to the time with the <b>most</b> captives.", f(1794), f(1804), "The trade was near its largest just before it was banned."]], xt=[[f(q), str(q)] for q in (1700, 1730, 1760, 1790)], yt=[[100 / 4.2, "100"], [200 / 4.2, "200"], [300 / 4.2, "300"]])
# the science pictures with the words of the geography lessons ("Tap …"): new key -> (science picture, {part: (name, words)}), see packs.py
REWORD = {
 "kvolcano": ("volcano", {"ash": ("the ash cloud", "the cloud of tiny pieces of rock and glass"), "cone": ("the cone", "the mountain built by old lava and ash"), "lava": ("the lava", "the melted rock running down the side"), "vent": ("the main vent", "the pipe that magma rises through"), "cham": ("the magma chamber", "the store of melted rock deep below"), "crat": ("the crater", "the bowl-shaped opening at the top")}),
 "kearth": ("earth", {"crust": ("the crust", "the thin, broken layer that the plates are part of"), "man": ("the mantle", "the thickest layer: hot rock that flows very slowly"), "out": ("the outer core", "the layer of liquid iron and nickel"), "in": ("the inner core", "the solid centre, about as hot as the Sun’s surface")}),
 "kcycle": ("water", {"sea": ("the sea", "the largest store of water on Earth"), "gw": ("the groundwater", "the water held in the rocks below us"), "run": ("the river (surface run-off)", "the water that flows downhill to the sea"), "eva": ("evaporation", "the place where the Sun’s heat turns water into vapour"), "con": ("condensation", "the place where vapour cools into droplets"), "pre": ("precipitation", "the water that falls back to the ground")}),
}
