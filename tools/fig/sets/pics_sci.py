"""Pictures with parts for the type "spot" (tap a part) and the free play "parts". 360 x 240.
name: (title, background svg, [(key, name, "what it does" after "Tap the part that ...", shape svg, label x, label y)]). Order = drawing order."""
K = "#2b3a33"
def P(d, f="none", w=2.4, s=K, x=""): return "<path d='%s' fill='%s' stroke='%s' stroke-width='%s' stroke-linejoin='round' stroke-linecap='round' %s/>" % (d, f, s, w, x)
def E(x, y, a, b, f, w=2.4, s=K, r=0): return "<ellipse cx='%s' cy='%s' rx='%s' ry='%s' fill='%s' stroke='%s' stroke-width='%s'%s/>" % (x, y, a, b, f, s, w, " transform='rotate(%s %s %s)'" % (r, x, y) if r else "")
def R(x, y, w, h, f, k=2.4, r=0, s=K): return "<rect x='%s' y='%s' width='%s' height='%s' rx='%s' fill='%s' stroke='%s' stroke-width='%s'/>" % (x, y, w, h, r, f, s, k)
def T(x, y, t, z=14, c=K, a="middle"): return "<text x='%s' y='%s' font-size='%s' font-weight='700' fill='%s' text-anchor='%s' dominant-baseline='central'>%s</text>" % (x, y, z, c, a, t)
def HIT(x, y, a, b): return "<ellipse cx='%s' cy='%s' rx='%s' ry='%s' fill='transparent'/>" % (x, y, a, b)
import math
PIC = {}
# ---- whole plant
leaf = lambda x, y, r: "<g transform='translate(%d %d) rotate(%d)'>%s</g>" % (x, y, r, P("M0,0C14,-20 40,-20 56,0C40,18 14,16 0,0Z", "#7dbb62") + P("M4,0H48", "none", 1.6))
PIC["plant"] = ("A flowering plant", R(0, 168, 360, 72, "#d9b98c", 0) + P("M0,168H360", "none", 3, "#a5805a"), [
 ("root", "roots", "holds the plant in the ground and takes in water", "".join(P(d, "none", 5, "#8b6a45") for d in ("M180,168C180,190 178,210 180,232", "M180,176C165,190 150,196 134,214", "M180,176C196,190 212,196 228,214", "M180,196C168,206 160,214 156,230", "M180,196C192,206 200,214 206,230")) + HIT(180, 202, 56, 34), 270, 210),
 ("stem", "stem", "holds the plant up and carries water to the leaves", P("M180,170C182,130 178,100 180,66", "none", 9, "#5d9a4a") + HIT(180, 120, 14, 48), 116, 84),
 ("leaf", "leaf", "uses sunlight to make food", leaf(182, 140, -18) + "<g transform='translate(360 0) scale(-1 1)'>%s</g>" % leaf(182, 120, -18), 290, 118),
 ("flower", "flower", "makes seeds", "".join(E(180 + 24 * math.cos(a * math.pi / 3), 44 + 24 * math.sin(a * math.pi / 3), 15, 15, "#f29bb4", 2) for a in range(6)) + E(180, 44, 13, 13, "#f7cf4d", 2), 258, 34)])
# ---- flower cut open
PIC["flower"] = ("Inside a flower", P("M180,238V176", "none", 10, "#5d9a4a"), [
 ("sepal", "sepal", "protects the flower while it is still a bud", P("M180,184C150,186 128,176 112,156C140,150 166,160 180,176Z", "#8cc36f") + P("M180,184C210,186 232,176 248,156C220,150 194,160 180,176Z", "#8cc36f"), 292, 190),
 ("petal", "petal", "attracts insects with its color", P("M168,170C90,150 54,96 72,34C116,48 156,100 170,160Z", "#f6a9c0") + P("M192,170C270,150 306,96 288,34C244,48 204,100 190,160Z", "#f6a9c0"), 318, 60),
 ("fil", "filament", "holds up the anther", P("M160,166C150,130 136,106 126,84", "none", 5, "#b9cf7a") + P("M200,166C210,130 224,106 234,84", "none", 5, "#b9cf7a") + HIT(142, 124, 12, 34) + HIT(218, 124, 12, 34), 72, 140),
 ("anther", "anther", "makes the pollen", E(124, 74, 9, 17, "#f2b632", 2.2, K, -16) + E(236, 74, 9, 17, "#f2b632", 2.2, K, 16), 66, 62),
 ("ovary", "ovary", "holds the ovules and becomes the fruit", P("M180,182C150,180 150,146 172,132H188C210,146 210,180 180,182Z", "#a9d18a"), 80, 206),
 ("ovule", "ovules", "become seeds after fertilization", E(172, 158, 7, 9, "#fff6d8", 2) + E(188, 158, 7, 9, "#fff6d8", 2), 288, 222),
 ("style", "style", "joins the stigma to the ovary", R(174, 72, 12, 62, "#bfe0a3", 2.2), 246, 128),
 ("stigma", "stigma", "catches the pollen", E(180, 64, 17, 9, "#e6c94a"), 180, 36)])
# ---- cells
def orgs(pl):
    o = [("cyto", "cytoplasm", "is the jelly where most chemical reactions happen", (R(34, 24, 292, 192, "#e8f4dc", 0, 20) if pl else E(180, 120, 150, 98, "#fdebdc", 0)), 274, 40 if pl else 196)]
    if pl: o = [("wall", "cell wall", "gives the plant cell its firm shape", R(18, 8, 324, 224, "#9cc97a", 2.6, 26) + R(28, 18, 304, 204, "#e8f4dc", 2, 21), 300, 225)] + o
    o.append(("mem", "cell membrane", "controls what goes in and out of the cell", (R(33, 23, 294, 194, "none", 6, 18, "#d07f3a") if pl else E(180, 120, 151, 99, "none", 7, "#d07f3a")), 92, 26 if pl else 214))
    if pl: o.append(("vac", "vacuole", "stores water and sap and keeps the cell firm", P("M130,70C180,52 250,60 262,110C268,160 220,176 170,170C120,166 104,90 130,70Z", "#bfe0f5"), 200, 116))
    n = (82, 84) if pl else (176, 112)
    o.append(("nuc", "nucleus", "holds the DNA and controls the cell", E(n[0], n[1], 34, 32, "#c9a7dc") + E(n[0] + 6, n[1] - 2, 10, 10, "#8a5fae", 1.5), n[0], n[1] + (43 if pl else -46)))
    mit = lambda x, y, r: "<g transform='translate(%d %d) rotate(%d)'>%s</g>" % (x, y, r, E(0, 0, 21, 11, "#f3a06b") + P("M-13,-3Q-9,7 -4,-3T4,-3T12,-3", "none", 1.8))
    o.append(("mit", "mitochondria", "release energy from food", mit(*((92, 180, 12) if pl else (92, 86, -28))) + mit(*((292, 70, 80) if pl else (262, 154, 20))), 96 if pl else 86, 200 if pl else 118))
    if pl:
        chl = lambda x, y, r: "<g transform='translate(%d %d) rotate(%d)'>%s</g>" % (x, y, r, E(0, 0, 21, 12, "#6fb04e") + "".join(R(q, -6, 6, 12, "#4a8a34", 0, 1) for q in (-13, -3, 7)))
        o.append(("chl", "chloroplasts", "make food with light", chl(150, 196, 0) + chl(290, 180, -40) + chl(232, 44, 8), 228, 200))
    o.append(("rib", "ribosomes", "build proteins", "".join(E(x, y, 4.5, 4.5, "#6b5a43", 1) for x, y in (((56, 140), (68, 150), (52, 158), (66, 134)) if pl else ((112, 160), (124, 168), (106, 172), (122, 152)))) + HIT(*((60, 146, 18, 20) if pl else (116, 163, 19, 18))), 74 if pl else 128, 162 if pl else 190))
    return o
PIC["animalcell"] = ("An animal cell", "", orgs(0))
PIC["plantcell"] = ("A plant cell", "", orgs(1))
PIC["plantcell-lo"] = ("A plant cell", "", [p for p in orgs(1) if p[0] not in ("mit", "rib")])
PIC["animalcell-lo"] = ("An animal cell", "", [p for p in orgs(0) if p[0] not in ("mit", "rib")])
PIC["bacteria"] = ("A bacterial cell", "", [
 ("flag", "flagellum", "turns to move the cell", P("M288,122C306,96 318,148 334,120S350,106 356,118", "none", 5, "#8b6a45") + HIT(326, 120, 34, 26), 316, 170),
 ("wall", "cell wall", "supports and protects the cell", R(40, 56, 250, 132, "#9cc97a", 2.6, 64), 90, 214),
 ("mem", "cell membrane", "controls what goes in and out of the cell", R(52, 68, 226, 108, "#eef6e2", 6, 52, "#d07f3a"), 246, 214),
 ("dna", "loop of DNA", "carries the main genetic information", P("M120,120C110,90 150,96 160,110S200,84 206,112S180,150 162,138S126,146 120,120Z", "none", 4, "#7a4fa3") + HIT(162, 120, 46, 30), 160, 40),
 ("plas", "plasmid", "is a small extra ring of DNA", E(240, 122, 13, 13, "none", 4, "#c0427a") + HIT(240, 122, 20, 20), 282, 34),
 ("rib", "ribosomes", "build proteins", "".join(E(x, y, 4.5, 4.5, "#6b5a43", 1) for x, y in ((78, 112), (88, 126), (76, 136), (92, 108))) + HIT(84, 122, 18, 22), 60, 34)])
# ---- heart (the right side of the body is on the left of the picture)
PIC["heart"] = ("Inside the heart", T(34, 230, "right side", 13, "#4a5a50") + T(326, 230, "left side", 13, "#4a5a50"), [
 ("vc", "vena cava", "brings blood from the body back to the heart", P("M108,10H134V74H108Z", "#9cc3e6"), 62, 28),
 ("ao", "aorta", "carries blood out to the whole body", P("M168,96C164,30 236,22 240,66L262,62C258,-6 146,-2 146,96Z", "#e98a7a"), 292, 30),
 ("pa", "pulmonary artery", "carries blood from the heart to the lungs", P("M176,104C176,66 200,58 238,84L226,102C206,88 198,90 198,110Z", "#9cc3e6"), 290, 74),
 ("ra", "right atrium", "receives blood from the body", P("M96,74C136,62 160,82 160,108L150,126H92C80,108 82,86 96,74Z", "#bcd9f2"), 52, 100),
 ("la", "left atrium", "receives blood from the lungs", P("M204,104C216,90 250,84 262,100C272,114 266,124 260,130H208Z", "#f2b3a7"), 310, 116),
 ("rv", "right ventricle", "pumps blood to the lungs", P("M94,132H168V212C124,204 90,172 94,132Z", "#9cc3e6"), 58, 170),
 ("lv", "left ventricle", "pumps blood to the whole body and has the thickest wall", P("M182,136H268C272,176 236,212 182,216Z", "#e98a7a", 6), 312, 176)])
# ---- digestive system
PIC["digest"] = ("The digestive system", P("M180,6C150,6 142,30 150,48C152,60 160,62 160,72L110,84C92,92 92,120 92,240H268C268,120 268,92 250,84L200,72C200,62 208,60 210,48C218,30 210,6 180,6Z", "#fbeadb", 2, "#cbb79f"), [
 ("mouth", "mouth", "chews food and mixes it with saliva", P("M164,42Q180,54 198,42Q180,36 164,42Z", "#e0607a") + HIT(181, 43, 20, 11), 262, 36),
 ("oes", "esophagus", "pushes food down to the stomach", P("M181,52V108", "none", 8, "#e79a8b") + HIT(181, 80, 11, 24), 92, 62),
 ("liver", "liver", "makes bile", P("M122,112C150,100 178,104 182,116C172,136 136,142 118,136C112,126 114,118 122,112Z", "#a85a48"), 60, 124),
 ("stom", "stomach", "mixes food with acid", P("M184,106C200,104 226,102 232,118C238,140 214,154 190,148C186,140 196,134 196,126C196,118 186,114 184,106Z", "#f0a898"), 304, 116),
 ("large", "large intestine", "takes back water", P("M136,214V162H226V218", "none", 17, "#c98a6b") + P("M136,214V162H226V218", "none", 13, "#e8b08f", ""), 312, 176),
 ("small", "small intestine", "absorbs digested food into the blood", P("M154,180H206C214,180 214,190 206,190H156C148,190 148,200 156,200H206C214,200 214,210 206,210H168", "none", 9, "#e58296") + HIT(180, 196, 32, 22), 62, 196),
 ("rect", "rectum", "stores waste until it leaves the body", P("M226,214C226,232 200,228 190,226V238", "none", 12, "#b9775a") + HIT(204, 230, 24, 9), 290, 226)])
# ---- breathing
PIC["lungs"] = ("The breathing system", P("M180,4C150,4 142,28 150,46C152,58 158,60 158,70L98,84C72,94 70,120 70,240H290C290,120 288,94 262,84L202,70C202,60 208,58 210,46C218,28 210,4 180,4Z", "#fbeadb", 2, "#cbb79f"), [
 ("nose", "nose", "warms and cleans the air", P("M180,20C174,30 170,36 176,40H186C190,36 186,30 180,20Z", "#f5cfa3") + HIT(180, 30, 16, 14), 248, 24),
 ("dia", "diaphragm", "moves down to pull air into the lungs", P("M84,206C120,176 240,176 276,206L276,216C240,190 120,190 84,216Z", "#c0705c"), 180, 224),
 ("lung", "lungs", "take oxygen into the blood", P("M166,98C130,86 96,122 94,188C120,184 150,176 168,180Z", "#f3b3ae") + P("M194,98C230,86 264,122 266,188C240,184 210,176 192,180Z", "#f3b3ae"), 46, 140),
 ("trach", "trachea", "carries air down to the chest", P("M180,50V106", "none", 11, "#9cc3e6") + "".join(P("M175,%dH185" % y, "none", 1.6) for y in range(56, 106, 8)) + HIT(180, 76, 13, 28), 262, 62),
 ("bron", "bronchi", "split the air between the two lungs", P("M180,106L148,132M180,106L212,132", "none", 9, "#7fb0dc") + HIT(180, 118, 40, 14), 316, 108),
 ("alv", "alveoli", "are tiny air sacs where gases are exchanged", "".join(E(x, y, 5, 5, "#fff", 1.6) for x, y in ((124, 156), (133, 151), (131, 162), (122, 166), (232, 156), (241, 151), (239, 162), (230, 166))) + HIT(128, 158, 17, 16) + HIT(236, 158, 17, 16), 316, 160)])
# ---- eye
PIC["eye"] = ("Inside the eye", E(186, 120, 104, 98, "#fff", 3), [
 ("vit", "vitreous (jelly)", "fills the eye and keeps it round", E(196, 120, 84, 84, "#eef7fb", 0), 200, 60),
 ("ret", "retina", "turns light into nerve signals", P("M214,34A90,88 0 1,1 214,206", "none", 9, "#e98a7a"), 240, 26),
 ("nerve", "optic nerve", "carries the signals to the brain", P("M272,136L346,170L338,196L262,160Z", "#f7cf6d"), 322, 218),
 ("cor", "cornea", "is the clear front layer that light enters first", P("M100,78C68,96 68,144 100,162C90,140 90,100 100,78Z", "#cfe5f7"), 44, 180),
 ("iris", "iris", "is the colored ring that changes the size of the pupil", R(108, 66, 12, 32, "#7a9ed0", 2.2, 3) + R(108, 142, 12, 32, "#7a9ed0", 2.2, 3), 50, 52),
 ("pup", "pupil", "is the hole that lets light in", R(110, 100, 9, 40, "#1d2330", 0) + HIT(112, 120, 13, 20), 38, 120),
 ("lens", "lens", "focuses the light", E(136, 120, 13, 32, "#d8c9ee"), 176, 120)])
# ---- ear
PIC["ear"] = ("Inside the ear", R(74, 104, 96, 28, "#fbeadb", 2, 2, "#cbb79f"), [
 ("outer", "outer ear", "collects sound", P("M74,60C40,30 14,64 18,112C22,156 46,190 66,176C80,166 62,150 78,134V104C60,96 88,84 74,60Z", "#f5cfa3"), 60, 208),
 ("canal", "ear canal", "leads sound to the eardrum", R(78, 106, 88, 24, "#fff4e6", 0) + HIT(122, 118, 40, 13), 122, 82),
 ("drum", "eardrum", "vibrates when sound hits it", P("M170,98L178,138", "none", 7, "#d9603f") + HIT(174, 118, 10, 24), 176, 160),
 ("bones", "small ear bones", "pass the vibrations on and make them stronger", P("M182,112L200,100L212,118L228,116", "none", 7, "#8d867a") + HIT(206, 110, 26, 14), 206, 70),
 ("coch", "cochlea", "turns vibrations into nerve signals", P("M262,118C262,102 286,98 294,114C302,136 276,152 256,142C232,130 240,92 270,86", "none", 11, "#b9a2dc") + HIT(268, 118, 34, 34), 268, 176),
 ("nerve", "hearing nerve", "carries the signals to the brain", P("M298,112C320,104 336,92 354,72", "none", 9, "#f0b45e") + HIT(330, 94, 28, 20), 316, 48)])
# ---- tooth
PIC["tooth"] = ("Inside a tooth", P("M20,132C70,116 110,140 130,128V238H20ZM340,132C290,116 250,140 230,128V238H340Z", "#f3b3ae", 2, "#c98a83"), [
 ("en", "enamel", "is the hard white outside of the tooth", P("M112,120C90,60 110,20 144,28C164,34 176,40 180,40C184,40 196,34 216,28C250,20 270,60 248,120Z", "#fff"), 300, 40),
 ("den", "dentine", "is the layer under the enamel", P("M126,120C116,76 124,48 148,50C168,54 176,58 180,58C184,58 192,54 212,50C236,48 244,76 234,120C230,170 228,216 212,222C198,216 200,170 180,150C160,170 162,216 148,222C132,216 130,170 126,120Z", "#f7e3a8"), 64, 72),
 ("pulp", "pulp", "contains the nerves and blood vessels", P("M150,112C146,86 156,76 180,80C204,76 214,86 210,112C210,150 212,180 208,204C204,170 198,136 180,130C162,136 156,170 152,204C148,180 150,150 150,112Z", "#e0607a"), 180, 104),
 ("gum", "gum", "holds the tooth and protects the root", P("M20,132C60,118 100,140 126,126L130,156H20ZM340,132C300,118 260,140 234,126L230,156H340Z", "#e98a90"), 58, 176)])
# ---- skeleton
B = "#fdf8ec"
PIC["skeleton"] = ("The skeleton", "", [
 ("skull", "skull", "protects the brain", P("M180,8C156,8 150,30 156,44C160,50 162,56 168,58H192C198,56 200,50 204,44C210,30 204,8 180,8Z", B) + E(171, 34, 5, 6, K, 0) + E(189, 34, 5, 6, K, 0), 256, 28),
 ("spine", "spine (backbone)", "holds the body upright", "".join(R(175, y, 10, 7, B, 1.6, 2) for y in range(60, 142, 9)) + HIT(180, 128, 10, 14), 286, 132),
 ("ribs", "ribs", "protect the heart and lungs", "".join(P("M176,%dC148,%d 142,%d 154,%dM184,%dC212,%d 218,%d 206,%d" % (y, y, y + 14, y + 18, y, y, y + 14, y + 18), "none", 4.4, "#b9ab8d") for y in (70, 82, 94)) + HIT(158, 92, 18, 24) + HIT(202, 92, 18, 24), 70, 88),
 ("arm", "arm bones", "help us lift and carry", P("M142,68L122,112L112,152M218,68L238,112L248,152", "none", 8, K) + P("M142,68L122,112L112,152M218,68L238,112L248,152", "none", 4.5, B) + HIT(124, 112, 12, 40) + HIT(236, 112, 12, 40), 56, 140),
 ("pel", "pelvis", "joins the legs to the spine", P("M150,140C160,134 172,146 180,146C188,146 200,134 210,140C214,156 200,166 190,162L180,156L170,162C160,166 146,156 150,140Z", B), 282, 162),
 ("fem", "femur (thigh bone)", "is the longest bone in the body", P("M166,160L160,196M194,160L200,196", "none", 10, K) + P("M166,160L160,196M194,160L200,196", "none", 6, B) + HIT(163, 178, 10, 18) + HIT(197, 178, 10, 18), 284, 190),
 ("shin", "shin bones", "are between the knee and the foot", P("M160,200L158,232M200,200L202,232", "none", 8, K) + P("M160,200L158,232M200,200L202,232", "none", 4.5, B) + HIT(159, 216, 11, 15) + HIT(201, 216, 11, 15), 74, 214)])
# ---- neuron
PIC["neuron"] = ("A nerve cell", "", [
 ("den", "dendrites", "pick up signals from other nerve cells", P("M70,110L36,80M36,80L16,84M36,80L30,56M74,92L64,50M64,50L44,34M64,50L82,28M98,92L112,54M66,134L30,150M30,150L12,140M30,150L34,176M78,146L70,190M70,190L52,204M70,190L86,210", "none", 5, "#5a8fc9") + HIT(40, 74, 32, 42) + HIT(48, 172, 32, 34), 60, 224),
 ("ax", "axon", "carries the signal along the cell", P("M118,120H292", "none", 7, "#5a8fc9") + HIT(206, 120, 88, 8), 206, 156),
 ("my", "myelin sheath", "insulates the axon so that signals travel faster", "".join(R(x, 106, 38, 28, "#f7da8a", 2.2, 12) for x in (132, 178, 224)), 206, 78),
 ("body", "cell body", "contains the nucleus", E(94, 118, 28, 30, "#9cc3e6") + E(94, 118, 10, 10, "#4f6fae", 1.5), 128, 170),
 ("end", "axon terminals", "pass the signal on to the next cell", P("M290,120L320,90M290,120L328,120M290,120L320,152", "none", 5, "#5a8fc9") + E(326, 86, 7, 7, "#f0894a") + E(336, 120, 7, 7, "#f0894a") + E(326, 156, 7, 7, "#f0894a") + HIT(322, 120, 24, 46), 312, 190)])
# ---- leaf in cross section
def row(n, x, y, w, h, f, g=3, r=2): return "".join(R(x + i * (w + g), y, w, h, f, 1.8, r) for i in range(n))
PIC["leaf"] = ("Inside a leaf", R(10, 20, 340, 200, "#f2f8ea", 0), [
 ("cut", "waxy cuticle", "stops the leaf from losing too much water", R(10, 20, 340, 9, "#f7e08a", 2), 300, 12),
 ("up", "upper epidermis", "is clear so that light can pass through", row(8, 11, 30, 39, 22, "#fff"), 60, 42),
 ("pal", "palisade cells", "do most of the photosynthesis", "".join(R(12 + i * 26, 56, 23, 62, "#a8d489", 1.8, 8) + "".join(E(12 + i * 26 + 11, 68 + j * 13, 5, 4, "#4a8a34", 0) for j in range(4)) for i in range(13)), 180, 86),
 ("sp", "spongy layer", "has air spaces where gases move", "".join(E(x, y, 17, 13, "#c6e3b0", 1.8) for x, y in ((30, 138), (74, 134), (112, 150), (40, 168), (84, 176), (250, 136), (292, 142), (330, 136), (262, 172), (314, 172))) + HIT(70, 156, 60, 32) + HIT(290, 156, 56, 32), 300, 156),
 ("vein", "vein (xylem and phloem)", "brings water and carries sugar away", E(182, 152, 40, 32, "#e3d2b0") + E(182, 142, 24, 11, "#7fb0dc", 1.8) + E(182, 164, 24, 10, "#f0b45e", 1.8), 182, 192),
 ("gu", "guard cells", "open and close the stoma", E(136, 210, 13, 9, "#6fb04e") + E(172, 210, 13, 9, "#6fb04e"), 84, 230),
 ("st", "stoma", "is the opening where carbon dioxide gets in", E(154, 210, 5, 8, "#2b3a33", 0) + HIT(154, 212, 9, 12), 214, 230)])
# ---- volcano
PIC["volcano"] = ("Inside a volcano", R(0, 0, 360, 150, "#e4f2fc", 0) + R(0, 150, 360, 90, "#c9ab84", 0) + P("M0,150H360", "none", 2, "#8b6a45"), [
 ("ash", "ash cloud", "is made of tiny pieces of rock and glass in the air", P("M150,44C120,46 118,18 146,20C150,2 186,0 192,14C216,4 236,24 220,38C214,50 192,48 188,42C178,52 160,52 150,44Z", "#b8bcc0"), 276, 22),
 ("cone", "layers of old lava and ash", "show earlier eruptions", P("M60,150L164,54H196L300,150Z", "#a98d73") + P("M90,150L166,66M120,150L170,78M270,150L194,66M240,150L190,78", "none", 3, "#6f5844"), 70, 96),
 ("lava", "lava", "is melted rock that has reached the surface", P("M196,54C214,72 224,96 246,112C240,120 226,112 216,100C206,86 194,72 188,58Z", "#f0672f"), 296, 96),
 ("vent", "main vent", "is the pipe that magma rises through", P("M172,196L174,58H186L188,196Z", "#e2492d", 2), 116, 172),
 ("cham", "magma chamber", "stores melted rock under the ground", E(180, 206, 78, 26, "#f0672f"), 302, 206),
 ("crat", "crater", "is the bowl-shaped opening at the top", P("M160,52C168,64 192,64 200,52L196,46C188,54 172,54 164,46Z", "#6f5844") + HIT(180, 54, 22, 9), 96, 46)])
# ---- inside the Earth
C = (120, 232)
PIC["earth"] = ("Inside the Earth", "", [
 ("crust", "crust", "is the thin rocky layer we live on", E(180, 236, 226, 226, "#8b6a45", 2), 308, 30),
 ("man", "mantle", "is hot rock that flows very slowly", E(180, 236, 214, 214, "#f0894a", 2), 180, 60),
 ("out", "outer core", "is liquid iron and nickel", E(180, 236, 122, 122, "#f7c948", 2), 180, 146),
 ("in", "inner core", "is solid iron and nickel", E(180, 236, 58, 58, "#fff3c4", 2), 180, 212)])
# ---- water cycle
PIC["water"] = ("The water cycle", R(0, 0, 360, 240, "#e4f2fc", 0) + P("M0,196L0,96L56,44L112,110L170,150L210,190V240H0Z", "#b7cf97", 2, "#7f9a62") + P("M34,64L56,44L78,70L64,66L56,74L46,66Z", "#fff", 1.5, "#9aa39c") + E(320, 34, 17, 17, "#ffd23f", 2, "#e0a100"), [
 ("sea", "ocean", "stores most of the water on Earth", P("M206,188C240,182 260,194 290,188S340,190 360,186V240H206Z", "#7fb8e6"), 312, 222),
 ("gw", "groundwater", "is water stored in the ground", P("M0,218C60,208 140,214 208,214V240H0Z", "#9cc3e6"), 74, 228),
 ("run", "runoff", "is water flowing downhill to the sea", P("M70,92C96,116 100,140 130,156S186,176 212,190", "none", 8, "#4f9fd5") + HIT(140, 158, 50, 14), 62, 170),
 ("eva", "evaporation", "is where water turns into vapor and rises", P("M268,178C258,160 278,152 268,132M292,178C282,160 302,152 292,132M316,178C306,160 326,152 316,132", "none", 5, "#f0894a") + HIT(292, 154, 38, 26), 300, 112),
 ("con", "condensation", "is where vapor cools and forms clouds", P("M156,74C132,76 130,48 154,48C158,28 192,26 200,42C222,32 244,52 228,68C222,78 206,76 200,72C186,82 168,82 156,74Z", "#fff"), 196, 20),
 ("pre", "precipitation", "is rain or snow falling to the ground", "".join(P("M%d,%dl-6,14" % (x, y), "none", 4, "#2f7fc6") for x, y in ((160, 92), (178, 98), (196, 92), (214, 98), (170, 116), (188, 122), (206, 116))) + HIT(188, 110, 34, 22), 122, 92)])
# ---- carbon cycle
PIC["carbon"] = ("The carbon cycle", R(0, 0, 360, 168, "#e4f2fc", 0) + R(0, 168, 250, 72, "#d9b98c", 0) + R(250, 168, 110, 72, "#8fc3e8", 0) + T(196, 14, "CO₂ in the air", 14, "#4a5a50"), [
 ("tree", "photosynthesis", "takes carbon dioxide out of the air", R(54, 118, 12, 50, "#8b6a45") + E(60, 92, 34, 34, "#7dbb62") + P("M40,30V52M40,52l-5,-8M40,52l5,-8", "none", 4, "#1d6b40"), 58, 60),
 ("cow", "respiration", "puts carbon dioxide back into the air when animals use food", E(140, 140, 24, 14, "#f6dfb8") + E(168, 130, 10, 9, "#f6dfb8") + P("M124,150V168M134,152V168M148,152V168M158,150V168", "none", 4) + P("M176,116V92M176,92l-5,8M176,92l5,8", "none", 4, "#c0392b"), 132, 108),
 ("fac", "burning fuels", "adds carbon dioxide from fossil fuels to the air", R(196, 124, 40, 44, "#b8bcc0") + R(204, 96, 10, 30, "#8d9297") + R(220, 102, 10, 24, "#8d9297") + P("M209,90C200,76 218,70 210,54", "none", 5, "#6b7378"), 232, 66),
 ("sea", "ocean", "dissolves carbon dioxide from the air", P("M250,176C270,168 290,184 310,176S350,172 360,178V240H250Z", "#4f9fd5"), 308, 208),
 ("dec", "decomposers", "break down dead plants and animals", P("M80,188c8,-10 14,8 22,-2s14,8 22,-2", "none", 6, "#c0705c") + E(142, 186, 10, 6, "#f0dcae", 2) + R(139, 188, 6, 10, "#fff", 1.6) + HIT(112, 188, 40, 13), 196, 188),
 ("coal", "fossil fuels", "store carbon from living things of long ago", P("M20,216L230,212V234H20Z", "#4b4f55"), 60, 206)])
# ---- rock cycle
def bx(x, y, t, f, w=96): return R(x - w / 2, y - 20, w, 40, f, 2.4, 10) + "".join(T(x, y + (i - (len(t.split("|")) - 1) / 2) * 14, l, 13) for i, l in enumerate(t.split("|")))
def aw(d, c="#8a4500"): return P(d, "none", 5, c)
PIC["body"] = ("The body", "", [
 ("head", "head", "", E(180, 30, 22, 24, "#f5cfa3") + E(172, 27, 2.5, 3, K, 0) + E(188, 27, 2.5, 3, K, 0) + P("M172,40Q180,46 188,40", "none", 2), 246, 22),
 ("neck", "neck", "", R(172, 52, 16, 14, "#f5cfa3", 2), 116, 56),
 ("arm", "arm", "", P("M148,74L112,120M212,74L248,120", "none", 17, K) + P("M148,74L112,120M212,74L248,120", "none", 12.5, "#f5cfa3"), 286, 88),
 ("shoulder", "shoulder", "", E(150, 74, 12, 11, "#8fb8dd") + E(210, 74, 12, 11, "#8fb8dd"), 90, 82),
 ("chest", "chest", "", P("M146,66H214V112H146Z", "#8fb8dd"), 180, 90),
 ("tummy", "tummy", "", P("M146,112H214V146H146Z", "#a9cdf0"), 180, 128),
 ("elbow", "elbow", "", E(122, 108, 10, 10, "#eebd85") + E(238, 108, 10, 10, "#eebd85"), 70, 116),
 ("hand", "hand", "", E(106, 130, 12, 13, "#f5cfa3") + E(254, 130, 12, 13, "#f5cfa3"), 306, 138),
 ("leg", "leg", "", P("M164,150V214M196,150V214", "none", 24, K) + P("M164,150V214M196,150V214", "none", 19, "#5b7fa8"), 262, 172),
 ("knee", "knee", "", E(164, 184, 10, 9, "#7ea0c6") + E(196, 184, 10, 9, "#7ea0c6"), 108, 184),
 ("foot", "foot", "", E(156, 224, 20, 9, "#c0705c") + E(204, 224, 20, 9, "#c0705c"), 268, 222)])

# ---- circuit symbols on a board
def cs(x, y, o): return "<g transform='translate(%d %d)'>%s%s</g>" % (x, y, R(-52, -46, 104, 92, "#fff", 1.6, 10, "#c9c2b4"), o)
W2 = lambda a, b: P("M-44,0H%g M%g,0H44" % (a, b), "none", 3)
dt = lambda x: E(x, 0, 4, 4, K, 0)
SY = [("cell", "cell", "pushes current around the circuit", W2(-5, 5) + P("M-5,-20V20", "none", 3) + P("M5,-10V10", "none", 7)),
 ("batt", "battery", "is two or more cells joined together", W2(-20, 20) + P("M-20,-20V20M10,-20V20", "none", 3) + P("M-10,-10V10M20,-10V10", "none", 7) + P("M-10,0H10", "none", 2.4, K, "stroke-dasharray='4 4' ")),
 ("lamp", "lamp", "lights up", W2(-18, 18) + E(0, 0, 18, 18, "#fff3a8", 3) + P("M-12.7,-12.7L12.7,12.7M-12.7,12.7L12.7,-12.7", "none", 2.6)),
 ("so", "open switch", "stops the current", W2(-20, 20) + dt(-20) + dt(20) + P("M-20,0L14,-20", "none", 3)),
 ("sc", "closed switch", "completes the circuit", W2(-20, 20) + dt(-20) + dt(20) + P("M-20,0H20", "none", 3)),
 ("motor", "motor", "turns", W2(-18, 18) + E(0, 0, 18, 18, "#fff", 3) + T(0, 1, "M", 18)),
 ("buz", "buzzer", "makes a sound", P("M-44,20H-10V4M44,20H10V4", "none", 3) + P("M-22,4A22,22 0 0,1 22,4Z", "#fff", 3)),
 ("res", "resistor", "makes it harder for current to flow", W2(-22, 22) + R(-22, -9, 44, 18, "#fff", 3)),
 ("am", "ammeter", "measures the current", W2(-18, 18) + E(0, 0, 18, 18, "#fff", 3) + T(0, 1, "A", 18)),
 ("vm", "voltmeter", "measures the potential difference", W2(-18, 18) + E(0, 0, 18, 18, "#fff", 3) + T(0, 1, "V", 18)),
 ("vr", "variable resistor", "lets you change the current", W2(-22, 22) + R(-22, -9, 44, 18, "#fff", 3) + P("M-20,20L20,-20M20,-20l-10,2M20,-20l-2,10", "none", 2.6)),
 ("ldr", "LDR", "has a lower resistance in bright light", W2(-22, 22) + R(-22, -9, 44, 18, "#fff", 3) + P("M-24,-36L-10,-20M-10,-20l-1,-8M-10,-20l-8,-1M-8,-38L6,-22M6,-22l-1,-8M6,-22l-8,-1", "none", 2.2)),
 ("di", "diode", "lets current flow in one direction only", W2(-14, 14) + P("M-14,-14V14L14,0Z", "#fff", 3) + P("M14,-14V14", "none", 3) + P("M-14,0H14", "none", 2))]
def board(t, ks):
    a = [x for x in SY if x[0] in ks]; p = []
    for i, x in enumerate(a): X, Y = 62 + i % 3 * 118, 62 + i // 3 * 116; p.append((x[0], x[1], x[2], cs(X, Y, x[3]), X, Y + 36))
    PIC[t] = ("Circuit symbols", "", p)
board("symbols", ("cell", "batt", "lamp", "so", "motor", "buz")); board("symbols2", ("res", "am", "vm", "vr", "ldr", "di"))
# ---- electromagnetic spectrum as a strip is a zone; atom model
PIC["atom"] = ("Inside an atom", E(180, 120, 104, 104, "none", 2, "#9aa39c"), [
 ("shell", "empty space", "makes up almost all of the atom", E(180, 120, 100, 100, "#f2f7fb", 0), 180, 46),
 ("nuc", "nucleus", "holds nearly all of the mass", E(180, 120, 36, 36, "#fbeccb", 2), 256, 160),
 ("pro", "protons", "have a positive charge", "".join(E(x, y, 11, 11, "#e4573d", 1.6) + P("M%d,%dh10M%d,%dv10" % (x - 5, y, x, y - 5), "none", 2, "#fff") for x, y in ((168, 108), (192, 132))), 104, 88),
 ("neu", "neutrons", "have no charge", E(192, 108, 11, 11, "#b8bcc0", 1.6) + E(168, 132, 11, 11, "#b8bcc0", 1.6), 262, 92),
 ("ele", "electrons", "have a negative charge", E(180, 16, 9, 9, "#2f7fc6", 1.6) + E(180, 224, 9, 9, "#2f7fc6", 1.6) + P("M175,16h10M175,224h10", "none", 2, "#fff") + HIT(180, 16, 18, 14) + HIT(180, 224, 18, 14), 250, 18)])
PIC["wave"] = ("Parts of a wave", P("M20,120H340", "none", 2, "#9aa39c", "stroke-dasharray='6 6' "), [
 ("wv", "", "", P("M20,120C45,30 65,30 90,120S135,210 160,120S205,30 230,120S275,210 300,120S325,40 340,76", "none", 5, "#2f7fc6")),
 ("cr", "crest", "is the highest point of a wave", E(55, 52, 10, 10, "#f0894a") + E(195, 52, 10, 10, "#f0894a"), 55, 26),
 ("tr", "trough", "is the lowest point of a wave", E(125, 188, 10, 10, "#7a4fa3") + E(265, 188, 10, 10, "#7a4fa3"), 265, 214),
 ("am", "amplitude", "is the distance from the middle line to a crest", P("M195,64V118M195,64l-6,9M195,64l6,9M195,118l-6,-9M195,118l6,-9", "none", 4, "#2f8f5b") + HIT(195, 92, 14, 26), 252, 92),
 ("wl", "wavelength", "is the distance from one crest to the next", P("M58,36H192M58,36l9,-6M58,36l9,6M192,36l-9,-6M192,36l-9,6", "none", 4, "#c0427a") + HIT(125, 36, 56, 14), 125, 16)])
PIC["wave"][2][0] = PIC["wave"][2][0] + (0, 0)
PIC["fish"] = ("A fish", R(0, 0, 360, 240, "#d9eefb", 0), [
 ("tail", "tail fin", "pushes the fish forward", P("M262,120L334,64C318,100 318,140 334,176Z", "#f0894a"), 318, 204),
 ("dor", "top fin", "keeps the fish from rolling over", P("M140,70C160,26 220,34 232,78Z", "#f0894a"), 246, 34),
 ("bod", "scales", "cover and protect the body", P("M40,120C70,56 190,44 270,120C190,196 70,184 40,120Z", "#f7c978") + "".join(P("M%d,%da10,10 0 0,1 0,16" % (x, y), "none", 2, "#c98a3b") for x in (150, 176, 202) for y in (92, 112, 132)), 190, 176),
 ("gill", "gills", "take oxygen out of the water", P("M112,84C132,100 132,140 112,156", "none", 7, "#c0392b") + HIT(118, 120, 16, 36), 112, 206),
 ("eye", "eye", "helps the fish see", E(76, 106, 10, 10, "#fff") + E(76, 106, 4, 4, K, 0), 52, 62),
 ("mo", "mouth", "takes in food and water", P("M40,122Q56,128 62,120", "none", 4) + HIT(50, 124, 16, 13), 34, 160)])
PIC["bird"] = ("A bird", "", [
 ("tail", "tail", "helps the bird steer", P("M250,132L336,104L330,140L262,162Z", "#4f86b8"), 310, 84),
 ("leg", "legs and claws", "hold on to branches", P("M170,176V222M170,222l-14,8M170,222l14,8M206,176V222M206,222l-14,8M206,222l14,8", "none", 5, "#c98a3b") + HIT(188, 206, 36, 28), 280, 214),
 ("bod", "feathers", "keep the bird warm and dry", P("M96,86C120,70 160,76 200,92S262,120 262,148C250,190 160,196 126,160C104,136 100,112 96,86Z", "#7db3dd"), 90, 172),
 ("wing", "wing", "lets the bird fly", P("M160,112C200,96 244,120 252,140C220,166 176,160 160,112Z", "#4f86b8"), 214, 74),
 ("head", "head", "", E(110, 70, 30, 28, "#7db3dd") + E(102, 64, 4, 4, K, 0), 156, 34),
 ("beak", "beak", "picks up food", P("M82,64L42,74L84,84Z", "#f2b632"), 40, 48)])
PIC["insect"] = ("An insect", "", [
 ("ant", "antennae", "help it smell and feel", P("M74,92C60,70 48,62 30,62M80,88C74,64 66,50 50,42", "none", 4) + HIT(54, 64, 26, 22), 96, 34),
 ("leg", "six legs", "let it walk", P("M132,140L110,176L100,214M156,144L156,182L148,218M180,142L204,178L214,214", "none", 5) + HIT(130, 184, 34, 34) + HIT(196, 180, 24, 34), 60, 214),
 ("abd", "abdomen", "holds the stomach", P("M188,96C250,76 330,104 338,122C326,148 246,160 188,140Z", "#f2c14e") + P("M224,90V148M256,88V148M288,94V142", "none", 7), 290, 172),
 ("tho", "thorax", "is the middle part, where legs and wings join", E(156, 118, 38, 30, "#8a5a2b"), 156, 118),
 ("head", "head", "has the eyes and mouth", E(92, 112, 28, 26, "#5b4636") + E(82, 106, 6, 6, "#fff", 1), 52, 144),
 ("wing", "wings", "let it fly", E(204, 60, 58, 20, "#dff0fb", 2.2, K, -18) + E(252, 70, 42, 15, "#dff0fb", 2.2, K, -8), 250, 28)])
PIC["tree"] = ("A tree", R(0, 186, 360, 54, "#d9b98c", 0) + P("M0,186H360", "none", 3, "#a5805a"), [
 ("ro", "roots", "take in water and hold the tree in the ground", P("M170,186C160,204 134,206 112,226M180,186V232M190,186C200,204 226,206 248,226", "none", 7, "#8b6a45") + HIT(180, 208, 66, 20), 296, 210),
 ("tr", "trunk", "is the thick stem that holds the tree up", P("M164,188L170,118H190L196,188Z", "#8b6a45"), 116, 150),
 ("br", "branches", "spread the leaves out to the light", P("M180,126L132,84M180,120L228,80M180,120V66M150,100L140,66M212,94L222,58", "none", 7, "#8b6a45") + HIT(180, 96, 44, 28), 286, 114),
 ("le", "leaves", "make food using sunlight", "".join(E(x, y, 21, 17, "#7dbb62", 2) for x, y in ((112, 74), (138, 48), (176, 38), (214, 42), (246, 68))), 286, 34)])
PIC["seed"] = ("Inside a bean seed", "", [
 ("coat", "seed coat", "protects the seed", P("M70,120C70,50 150,24 210,40C300,60 316,150 262,196C216,228 180,190 168,160C150,190 70,190 70,120Z", "#a5664a", 3), 60, 40),
 ("food", "food store", "feeds the new plant until it has leaves", P("M84,120C84,62 152,40 206,54C286,72 300,148 252,184C214,208 192,176 176,140C158,172 84,176 84,120Z", "#f7e3b0"), 236, 96),
 ("shoot", "young shoot", "grows up toward the light", P("M178,140C188,120 200,112 218,112C214,124 206,128 196,130", "#9cc97a"), 300, 200),
 ("root", "young root", "grows down first and takes in water", P("M178,142C166,150 156,150 146,142C152,132 166,132 178,142Z", "#fff"), 112, 214)])
def IK(d, f="none", w=2.4): return P(d, f, w)
IC = {
 "bacteria": R(-26, -13, 52, 26, "#a9d18a", 2.2, 13) + P("M26,2q8,-10 12,0", "none", 2.4), "virus": E(0, 0, 18, 18, "#e98a7a", 2.2) + P("M0,-18V-27M0,18V27M-18,0H-27M18,0H27M-13,-13L-19,-19M13,13L19,19M-13,13L-19,19M13,-13L19,-19", "none", 2.6),
 "fungus": P("M-28,-2C-26,-30 26,-30 28,-2Z", "#d9603f") + R(-8, -2, 16, 28, "#fff7e6", 2.2, 5), "bone": P("M-22,-8a7,7 0 1,0 -4,12a7,7 0 1,0 10,4L16,-4a7,7 0 1,0 10,-8a7,7 0 1,0 -14,-2Z", "#fdf8ec", 2),
 "magnet": P("M-24,-20V4A24,24 0 0,0 24,4V-20H10V4A10,10 0 0,1 -10,4V-20Z", "#e4573d", 2.2) + R(-24, -20, 14, 10, "#dfe3e6", 2) + R(10, -20, 14, 10, "#dfe3e6", 2),
 "bulb": E(0, -6, 17, 18, "#fff3a8", 2.2) + R(-8, 11, 16, 12, "#b8bcc0", 2, 3), "nail": P("M-26,-10l8,-8l4,4l32,30l4,8l-8,-4l-30,-32Z", "#b8bcc0", 2), "key": E(-14, 0, 12, 12, "#f2c14e", 2.2) + E(-14, 0, 4, 4, "#fff", 2) + P("M-2,-3H28V10H20V4H14V9H8V3H-2Z", "#f2c14e", 2),
 "brick": R(-28, -14, 56, 28, "#c86f52", 2.2, 3), "car": P("M-32,8V-4L-20,-6L-12,-18H12L22,-6L32,-2V8Z", "#7db3dd", 2.2) + E(-18, 10, 7, 7, "#3b4048", 2) + E(18, 10, 7, 7, "#3b4048", 2), "candle": R(-8, -8, 16, 34, "#fbe3b0", 2.2, 3) + P("M0,-28C10,-18 6,-10 0,-10S-10,-18 0,-28Z", "#f6a821", 2),
 "tooth": P("M-18,-20C-8,-26 -4,-18 0,-18S8,-26 18,-20C26,-6 14,2 12,24C6,26 6,8 0,6C-6,8 -6,26 -12,24C-14,2 -26,-6 -18,-20Z", "#fff", 2.2), "cow": R(-24, -12, 40, 22, "#fff", 2.2, 9) + E(20, -14, 10, 9, "#fff", 2.2) + E(-10, -4, 7, 6, "#5b4636", 0) + P("M-18,10V24M-8,10V24M6,10V24M14,8V24", "none", 3),
 "snake": P("M-28,18C-10,30 -4,8 8,10S30,2 14,-8S-8,-18 4,-24", "none", 7, "#6fb04e") + E(6, -24, 6, 5, "#6fb04e", 2), "whale": P("M-34,2C-30,-22 14,-24 26,-4L36,-14L36,10L26,4C16,20 -30,22 -34,2Z", "#7da2c6", 2.2) + E(-20, -2, 2.5, 2.5, K, 0),
 "shark": P("M-34,4C-20,-12 6,-14 24,-2L36,-14V14L24,4C6,16 -20,16 -34,4ZM-6,-9L2,-24L10,-7", "#9fb0bd", 2.2) + E(-22, 1, 2.4, 2.4, K, 0), "owl": E(0, 0, 20, 25, "#b98a5a", 2.2) + E(-8, -8, 8, 8, "#fff", 2) + E(8, -8, 8, 8, "#fff", 2) + E(-8, -8, 3, 3, K, 0) + E(8, -8, 3, 3, K, 0) + P("M-3,-1L0,5L3,-1Z", "#f2b632", 1.5),
 "fox": P("M-24,-18L-14,-10H14L24,-18L22,4L0,24L-22,4Z", "#e8893a", 2.2) + P("M-22,4L0,24L22,4L6,8L0,16L-6,8Z", "#fff", 1.6) + E(-8, -1, 2.4, 2.4, K, 0) + E(8, -1, 2.4, 2.4, K, 0), "mouse": E(2, 4, 22, 13, "#b8b0a8", 2.2) + E(-14, -8, 8, 8, "#e8c9c4", 2) + E(-16, 3, 2.2, 2.2, K, 0) + P("M24,6C36,10 34,-6 40,-6", "none", 2.4),
 "grass": P("M-22,24C-20,2 -26,-8 -30,-14M-10,24C-10,-2 -14,-14 -12,-24M2,24C2,-2 6,-14 12,-22M14,24C14,6 22,-4 30,-10", "none", 4.5, "#58a85a"), "slug": P("M-30,16C-26,0 6,-6 20,6C24,-2 24,-10 20,-16M20,6C28,8 30,14 28,16Z", "#a08a72", 2.2), "snail": P("M-30,18C-24,8 -6,12 18,12C22,2 22,-6 18,-14", "none", 8, "#c9a27a") + E(-6, -4, 16, 16, "#b9775a", 2.2) + P("M-6,-4a5,5 0 1,1 5,5", "none", 2),
 "hedgehog": P("M-28,14C-30,-16 8,-28 22,2L32,10L20,16Z", "#8b6a45", 2.2) + E(20, 5, 2.2, 2.2, K, 0) + P("M-20,-4l-6,-6M-10,-12l-4,-8M2,-13l0,-8M12,-8l5,-7", "none", 2.4), "deer": E(-2, 6, 20, 11, "#c98f5a", 2.2) + E(22, -8, 8, 7, "#c98f5a", 2.2) + P("M-14,14V28M-6,16V28M6,16V28M14,14V28M20,-14L14,-26M20,-14L28,-26M16,-20l-7,-2M24,-20l7,-2", "none", 2.6),
 "hawk": P("M0,-6C-14,-22 -30,-20 -38,-8C-26,-8 -14,2 -8,12L0,22L8,12C14,2 26,-8 38,-8C30,-20 14,-22 0,-6Z", "#8a5a2b", 2.2), "caterpillar": "".join(E(-24 + 11 * i, 6 - (i % 2) * 4, 8, 8, "#9cc97a", 2) for i in range(5)) + E(-27, 4, 1.8, 1.8, K, 0), "kelp": P("M0,28C-8,14 8,4 0,-26M0,14C-14,10 -18,2 -16,-6M0,2C12,-2 16,-10 14,-18", "none", 5, "#6f8a3e"),
 "seal": P("M-32,14C-20,-4 4,-2 14,-20C24,-26 32,-14 26,-8C24,8 8,20 -12,18L-24,24Z", "#8d99a6", 2.2) + E(22, -15, 2.2, 2.2, K, 0), "shrimp": P("M24,-10C4,-22 -22,-8 -20,10C-16,20 -6,16 -2,20C-10,2 6,-2 24,-10Z", "#f2a08a", 2.2), "plankton": E(-14, -8, 8, 8, "#a9d18a", 2) + E(10, 2, 10, 7, "#7dbb62", 2) + E(-6, 14, 6, 6, "#cfe6b8", 2) + E(20, -14, 5, 5, "#cfe6b8", 2),
 "solar": P("M-28,14L-16,-16H28L18,14Z", "#3f6fb5", 2.2) + P("M-22,-1H23M-1,-16L-6,14", "none", 2, "#fff"), "turbine": P("M0,-6V30", "none", 4) + P("M0,-6L0,-30M0,-6L20,8M0,-6L-20,8", "none", 6, "#8fb0c9") + E(0, -6, 4, 4, "#fff", 2), "coal": P("M-26,14L-20,-10L-2,-18L18,-12L28,10L10,20Z", "#4b4f55", 2.2), "oil": R(-16, -22, 32, 46, "#5b6470", 2.2, 5) + P("M-16,-8H16M-16,10H16", "none", 2),
 "dam": P("M-30,-14H10V22H-30Z", "#8fc3e8", 0) + P("M4,-20H14L24,22H4Z", "#b8bcc0", 2.2), "atom": E(0, 0, 28, 10, "none", 2.2) + E(0, 0, 28, 10, "none", 2.2, K, 60) + E(0, 0, 28, 10, "none", 2.2, K, 120) + E(0, 0, 5, 5, "#e4573d", 1.5), "volcano": P("M-30,22L-8,-12H8L30,22Z", "#a98d73", 2.2) + P("M-8,-12Q0,-4 8,-12C12,-26 -12,-28 -8,-12Z", "#f0672f", 2),
}
def web(n, icon):
    rows, e = WEB[n]; Y = {3: (206, 120, 34), 4: (213, 150, 87, 26)}[len(rows)]; o = {}
    for r, y in zip(rows, Y):
        k = len(r)
        for i, x in enumerate(r.split(";") if isinstance(r, str) else r):
            pass
        L = [x.strip() for x in r.split(";")]
        for i, x in enumerate(L):
            a, _, ic = x.partition("@"); X = {1: [180], 2: [104, 256], 3: [62, 180, 298], 4: [44, 134, 226, 316]}[len(L)][i]
            o[a.strip().replace(" ", "")] = [a.strip(), X, y] + ([icon(ic)] if ic else [])
    for l in e.split():
        for q in l.split(">"):
            if q not in o: raise SystemExit("web %s: %s" % (n, q))
    return {"n": o, "e": e}
WEB = {
 # United States
 "prairie": (["bluestem@grass; sunflower@flower", "grasshopper@bug; prairie dog@squirrel; mouse@mouse", "meadowlark@bird; rattlesnake@snake", "hawk@hawk"], "bluestem>grasshopper bluestem>prairiedog sunflower>mouse grasshopper>meadowlark mouse>rattlesnake meadowlark>hawk rattlesnake>hawk prairiedog>hawk"),
 "kelpforest": (["kelp@kelp; phytoplankton@plankton", "sea urchin; small fish@fish", "sea otter; sea lion@seal", "white shark@shark"], "kelp>seaurchin phytoplankton>smallfish seaurchin>seaotter smallfish>sealion sealion>whiteshark seaotter>whiteshark"),
 "forest-us": (["oak tree@tree; berry bush@plant", "caterpillar@caterpillar; squirrel@squirrel; deer@deer", "robin@bird; owl@owl; coyote@dog"], "oaktree>caterpillar oaktree>squirrel berrybush>deer berrybush>squirrel caterpillar>robin robin>owl squirrel>owl deer>coyote squirrel>coyote"),
 # United Kingdom
 "hedgerow": (["hawthorn@plant; grass@grass", "aphid@bug; slug@slug; vole@mouse", "blue tit@bird; hedgehog@hedgehog; barn owl@owl"], "hawthorn>aphid hawthorn>vole grass>slug grass>vole aphid>bluetit slug>hedgehog vole>barnowl bluetit>barnowl"),
 "rockpool": (["seaweed@kelp; plankton@plankton", "limpet@snail; barnacle; prawn@shrimp", "dog whelk@snail; crab@crab", "herring gull@bird"], "seaweed>limpet plankton>barnacle plankton>prawn limpet>dogwhelk barnacle>dogwhelk limpet>crab prawn>crab crab>herringgull"),
 "woodland-uk": (["oak@tree; bluebell@flower; bramble@plant", "caterpillar@caterpillar; wood mouse@mouse; rabbit@rabbit", "great tit@bird; weasel; fox@fox", "sparrowhawk@hawk"], "oak>caterpillar bramble>woodmouse oak>woodmouse bluebell>rabbit bramble>rabbit caterpillar>greattit woodmouse>weasel rabbit>fox rabbit>weasel woodmouse>fox greattit>sparrowhawk"),
 # Australia
 "bush": (["eucalypt@gumtree; native grass@grass", "ringtail possum@possum; kangaroo@kangaroo; grasshopper@bug", "powerful owl@owl; dingo@dog; magpie@magpie"], "eucalypt>ringtailpossum nativegrass>kangaroo nativegrass>grasshopper ringtailpossum>powerfulowl kangaroo>dingo grasshopper>magpie"),
 "reef": (["algae@kelp; plankton@plankton", "parrotfish@fish; coral; sea snail@snail", "crown-of-thorns starfish; reef octopus; coral trout@fish", "reef shark@shark"], "algae>parrotfish plankton>coral algae>seasnail coral>crown-of-thornsstarfish seasnail>reefoctopus parrotfish>coraltrout reefoctopus>reefshark coraltrout>reefshark"),
 "outback": (["spinifex grass@grass; saltbush@plant", "termite@ant; hopping mouse@mouse", "gecko@gecko; goanna@goanna", "wedge-tailed eagle@hawk"], "spinifexgrass>termite saltbush>hoppingmouse termite>gecko gecko>goanna hoppingmouse>goanna goanna>wedge-tailedeagle"),
}
def cv(x, y, p, c, **o): return dict(x=x, y=y, p=p, c=c, **o)
CV = {
 "heating": cv("time →", "temperature", [[0, 5], [14, 25], [38, 25], [60, 75], [88, 75], [100, 95]], [["Ice is heated steadily. Move the ball to where the ice is <b>melting</b>.", 15, 37, "The temperature stays at 0 °C while the ice melts. The energy goes into breaking the ice apart, not into warming it."], ["Ice is heated steadily. Move the ball to where the water is <b>boiling</b>.", 61, 87, "The temperature stays at 100 °C while the water boils. The energy goes into separating the particles."], ["Ice is heated steadily. Move the ball to where there is only <b>liquid water</b> and it is getting warmer.", 40, 58, "Between melting and boiling, all of the energy raises the temperature of the liquid."]], yt=[[25, "0°C"], [75, "100°"]], h="Flat parts mean that the temperature does not change. What is happening then?"),
 "cooling": cv("time →", "temperature", [[0, 95], [20, 62], [58, 62], [100, 12]], [["Liquid wax cools down. Move the ball to where it is <b>turning solid</b>.", 21, 57, "While it freezes, the temperature stays the same because the particles give out energy as they join together."], ["Liquid wax cools down. Move the ball to where <b>everything is solid</b>.", 60, 100, "After the flat part all the wax is solid, and the solid gets colder."]]),
 "logistic": cv("time →", "population", [[0, 6], [18, 10], [50, 50], [78, 84], [100, 88]], [["Move the ball to where the population <b>grows fastest</b>.", 38, 62, "The curve is steepest in the middle: many animals can breed and there is still enough food and space."], ["Move the ball to where the population has reached the <b>carrying capacity</b>.", 82, 100, "The curve is flat: about as many are born as die, because food and space are limited."]], sm=1),
 "exo": cv("reaction →", "energy", [[0, 55], [22, 55], [48, 92], [76, 16], [100, 16]], [["Move the ball to the <b>reactants</b>.", 0, 22, "The reactants are at the start, on the left."], ["Move the ball to where the particles have enough energy to react (the <b>top of the energy barrier</b>).", 42, 54, "The climb from the reactants to the top is the activation energy."], ["Move the ball to the <b>products</b>.", 78, 100, "The products are lower than the reactants, so energy was given out: the reaction is exothermic."]], sm=1),
 "endo": cv("reaction →", "energy", [[0, 20], [22, 20], [50, 92], [76, 62], [100, 62]], [["Move the ball to the <b>products</b>.", 78, 100, "The products are higher than the reactants, so energy was taken in: the reaction is endothermic."], ["Move the ball to the <b>top of the energy barrier</b>.", 43, 57, "The climb from the reactants to the top is the activation energy."]], sm=1),
 "enzyme": cv("temperature (°C)", "rate of reaction", [[0, 6], [25, 24], [50, 68], [62, 92], [72, 60], [84, 4], [100, 1]], [["Move the ball to the <b>optimum temperature</b> of this human enzyme.", 57, 66, "The rate is highest at the optimum, close to body temperature."], ["Move the ball to where the enzyme has been <b>denatured</b>.", 80, 100, "When it is too hot, the active site changes shape and the substrate no longer fits."], ["Move the ball to where the enzyme works slowly because it is <b>cold</b>.", 0, 28, "At low temperatures the particles move slowly and meet less often. The enzyme is not destroyed."]], sm=1, xt=[[0, "0"], [33, "20"], [62, "37"], [84, "50"]]),
 "lightrate": cv("light intensity →", "rate of photosynthesis", [[0, 2], [45, 74], [62, 84], [100, 85]], [["Move the ball to where <b>light</b> is the limiting factor.", 0, 42, "Here more light gives a faster rate, so light is what holds the plant back."], ["Move the ball to where <b>something other than light</b> limits the rate.", 64, 100, "More light no longer helps. Carbon dioxide or temperature is now the limiting factor."]]),
 "predprey": cv("time →", "numbers", [[0, 40], [20, 88], [45, 20], [70, 88], [95, 22], [100, 26]], [["Blue: prey. Red: predators. Move the ball along the blue line to where the <b>prey are most plentiful</b>.", 15, 25, "The first peak of the blue line. A little later the red line peaks too, because the predators have more to eat.", ], ["Blue: prey. Red: predators. Move the ball along the blue line to where the <b>prey are fewest</b>.", 40, 50, "The predators have eaten many of them. Soon after, the predators start to starve and their number falls."]], sm=1, p2=[[0, 14], [32, 60], [58, 12], [82, 60], [100, 34]]),
 "equil": cv("time →", "concentration", [[0, 92], [40, 46], [62, 40], [100, 40]], [["Blue: reactant. Red: product. Move the ball to where the reaction has reached <b>equilibrium</b>.", 64, 100, "Both lines are flat: the forward and reverse reactions go at the same rate, so the amounts stay the same."], ["Blue: reactant. Red: product. Move the ball to where the <b>forward reaction is fastest</b>.", 0, 12, "At the start there is the most reactant, so its line is steepest."]], sm=1, p2=[[0, 2], [40, 58], [62, 66], [100, 66]]),
 "rate": cv("time →", "volume of gas", [[0, 0], [16, 44], [34, 70], [55, 84], [70, 87], [100, 87]], [["Move the ball to where the reaction is <b>fastest</b>.", 0, 15, "The line is steepest at the start, when there are the most particles to react."], ["Move the ball to where the reaction has <b>finished</b>.", 71, 100, "The line is flat: no more gas is made because one reactant has been used up."]]),
 "terminal": cv("time →", "speed", [[0, 0], [16, 42], [34, 68], [52, 76], [66, 77], [68, 60], [74, 24], [82, 17], [100, 17]], [["A skydiver jumps. Move the ball to where she first falls at <b>terminal velocity</b>.", 54, 66, "The speed stops changing because air resistance has grown to balance her weight."], ["A skydiver jumps. Move the ball to where the <b>parachute opens</b>.", 67, 75, "The speed drops suddenly because the open parachute greatly increases air resistance."]]),
 "action": cv("time (ms)", "voltage (mV)", [[0, 22], [18, 22], [26, 34], [36, 92], [48, 40], [56, 12], [70, 22], [100, 22]], [["Move the ball to the <b>resting potential</b>.", 0, 18, "The inside of the cell is about −70 mV compared with the outside."], ["Move the ball to where sodium ions <b>rush into</b> the cell (depolarization).", 26, 35, "Sodium channels are open, so positive ions flow in and the voltage shoots up."], ["Move the ball to where potassium ions <b>flow out</b> (repolarization).", 38, 54, "Potassium channels open, positive ions leave, and the voltage falls again."]], yt=[[22, "−70"], [70, "0"]]),
 "glucose": cv("time →", "blood glucose", [[0, 40], [16, 40], [32, 84], [56, 44], [70, 36], [100, 40]], [["A person eats a meal. Move the ball to where <b>the most insulin</b> is needed.", 28, 37, "Glucose is at its highest after the meal. Insulin tells cells to take it in, and the level falls."], ["A person eats a meal. Move the ball to where the <b>level is back to normal</b>.", 52, 100, "Negative feedback brings the level back to where it started."]], sm=1),
 "keeling": cv("year", "CO₂ in the air (ppm)", [[0, 12], [15, 17], [31, 28], [46, 40], [62, 56], [77, 76], [92, 95], [100, 100]], [["Move the ball to where the CO₂ level first reaches about <b>400 ppm</b>.", 80, 88, "The Mauna Loa station measured about 400 ppm around 2014–2015."], ["Move the ball to where the CO₂ level was about <b>350 ppm</b>.", 42, 50, "That was in the late 1980s. In 1960 it was about 317 ppm."]], xt=[[0, "1960"], [46, "1990"], [92, "2020"]], yt=[[17, "320"], [42, "350"], [84, "400"]]),
 "bind": cv("number of nucleons →", "binding energy per nucleon", [[0, 4], [2, 55], [8, 70], [16, 84], [26, 90], [50, 86], [80, 80], [100, 76]], [["Move the ball to the <b>most stable</b> nuclei.", 20, 34, "The curve peaks near iron. Nuclei on both sides can give out energy by moving toward the peak."], ["Move the ball to the nuclei that can give out energy by <b>fusion</b>.", 0, 9, "Very light nuclei move up the steep part of the curve when they join."], ["Move the ball to the nuclei that can give out energy by <b>fission</b>.", 82, 100, "Very heavy nuclei move up the curve when they split into middle-sized ones."]], xt=[[26, "56"], [100, "235"]]),
 "titr": cv("volume of NaOH added →", "pH", [[0, 6], [30, 14], [46, 24], [50, 50], [54, 78], [70, 88], [100, 92]], [["A strong base is added to a strong acid. Move the ball to the <b>equivalence point</b>.", 47, 53, "In the middle of the steep part all of the acid has been neutralized. For a strong acid and strong base the pH is 7."], ["A strong base is added to a strong acid. Move the ball to where there is still <b>a lot of acid left</b>.", 0, 38, "Before the steep part the acid is in excess, so the pH is low."]], yt=[[6, "1"], [50, "7"], [92, "13"]]),
}
