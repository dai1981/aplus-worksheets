"""Pictures, food webs and graphs for science in Singapore (MOE Primary Science 2023, Lower Secondary Science 2021, O-Level): a mangrove at Sungei Buloh, a hibiscus cut open, a shadow set-up, the Four National Taps,
a bird's nest fern, lungs and heart working together, a circuit, a spring balance, a wok in a hawker stall."""
import math
from pics_sci import P, E, R, T, HIT, K, cv, PIC as _B
B, G, O, RD, SKY, WD = "#7fb8e6", "#7dbb62", "#f0894a", "#c0392b", "#eaf4fb", "#a5805a"
def ar(x1, y1, x2, y2, c, w=6):
    a = math.atan2(y2 - y1, x2 - x1); h = 6 + w * 1.2
    return P("M%g,%gL%.1f,%.1f" % (x1, y1, x2 - h * .6 * math.cos(a), y2 - h * .6 * math.sin(a)), "none", w, c) + P("M%.1f,%.1fL%g,%gL%.1f,%.1fZ" % (x2 - h * math.cos(a - .55), y2 - h * math.sin(a - .55), x2, y2, x2 - h * math.cos(a + .55), y2 - h * math.sin(a + .55)), c, 2, c)
PIC = {}
for _k, (_t, _b, _p) in PIC.items():
    PIC[_k] = (_t, _b, [q[:4] + (max(len(q[1]) * 3.8 + 4, min(356 - len(q[1]) * 3.8, q[4])), q[5]) for q in _p])
PIC["sg-mangrove"] = ("A mangrove swamp at low tide", R(0, 0, 360, 240, SKY, 0) + P("M0,176H360V240H0Z", "#a08a6c", 0), [
 ("leaf", "leaves", "make food for the tree with light", E(96, 44, 74, 34, "#4f9a4a") + E(52, 62, 36, 22, "#4f9a4a") + E(146, 64, 36, 22, "#4f9a4a"), 96, 44),
 ("prop", "prop roots", "hold the tree up in soft mud", P("M96,82V128M96,110Q58,120 42,182M96,118Q74,134 70,184M96,118Q118,134 124,184M96,110Q136,120 154,182", "none", 8, "#8b6a45") + HIT(96, 146, 58, 36), 96, 204),
 ("breath", "breathing roots", "stick out of the mud to take in air", "".join(P("M%d,190V%d" % (x, y), "none", 7, "#8b6a45") for x, y in ((188, 158), (204, 150), (220, 160), (236, 152), (252, 162))) + HIT(220, 170, 44, 22), 222, 134),
 ("skip", "mudskipper", "is a fish that can breathe through wet skin and hop on mud", P("M268,206Q276,190 300,192Q318,190 324,200Q322,212 304,212Q284,214 268,206L254,198V214Z", "#7a7a4a") + E(314, 190, 5, 5, "#fff", 2) + P("M288,194l6,-12l8,10", "#c9a878", 2), 304, 230),
 ("heron", "heron", "wades on long legs and catches fish with its long beak", P("M290,96Q284,62 298,52L288,58L262,64L286,48Q306,38 306,66Q306,82 324,92Q348,104 340,122Q308,130 290,96Z", "#b9c5cc") + P("M314,122V176M326,122V176", "none", 3.4, "#4a5a66"), 320, 28),
 ("mud", "mud", "has very little oxygen in it", P("M0,214H238Q250,226 360,220V240H0Z", "#7d684e", 2), 120, 228)])
PIC["sg-hibiscus"] = ("A hibiscus cut open", P("M180,238V214", "none", 10, "#5d9a4a"), [
 ("petal", "petals", "are bright and attract insects and sunbirds", P("M172,190Q58,170 34,70Q96,30 146,92Q170,130 176,186Z", "#e8556a") + P("M188,190Q302,170 326,70Q264,30 214,92Q190,130 184,186Z", "#e8556a"), 64, 184),
 ("sepal", "sepals", "covered the bud before it opened", P("M180,216Q146,214 134,182Q160,186 176,202ZM180,216Q214,214 226,182Q200,186 184,202Z", "#8cc36f"), 252, 208),
 ("ovary", "ovary", "holds the ovules and becomes the fruit", E(180, 196, 17, 19, "#a9d18a") + "".join(E(x, y, 3.6, 4.4, "#fff6d8", 1.4) for x, y in ((174, 192), (186, 192), (174, 203), (186, 203))), 118, 224),
 ("style", "style", "is the long tube between stigma and ovary", P("M174,178V42H186V178Z", "#f6d9a8"), 230, 150),
 ("anther", "anthers", "make the pollen", "".join(P("M%d,%dl%d,-8" % (180 + 6 * s, y, 14 * s), "none", 2.4, "#c0392b") + E(180 + 23 * s, y - 10, 5, 5, "#f2b632", 1.8) for y in (74, 92, 110, 128) for s in (1, -1)), 250, 96),
 ("stigma", "stigma", "is sticky and catches the pollen", "".join(P("M180,42L%d,%d" % (x, y), "none", 3.4, "#c0392b") + E(x, y, 5.4, 5.4, "#8e2540", 1.8) for x, y in ((156, 26), (168, 18), (180, 14), (192, 18), (204, 26))), 236, 18)])
PIC["sg-torch"] = ("Making a shadow", R(0, 0, 360, 240, "#40464f", 0) + P("M0,204H360V240H0Z", "#6b4a35", 0), [
 ("ray", "light", "travels in straight lines", P("M70,112L318,20V204H318L70,132Z", "#fdf0b0", 0) + HIT(110, 122, 30, 22), 112, 92),
 ("scr", "screen", "is where the shadow falls", P("M314,16H334V212H314Z", "#fff"), 334, 226),
 ("torch", "torch", "is the source of light", R(14, 108, 40, 28, "#c0392b", 2.4, 5) + P("M54,108L74,100V144L54,136Z", "#e8a33a") + P("M26,136V204", "none", 5, "#8b9194"), 44, 90),
 ("obj", "object", "blocks the light", P("M170,90H196V160H170Z", "#4f9a4a") + P("M183,160V204", "none", 5, "#8b9194"), 184, 76),
 ("sh", "shadow", "is the dark place that no light reaches", P("M196,90L314,72V176L196,160Z", "#40464f", 0) + P("M314,72H334V176H314Z", "#20242a"), 256, 124)])
PIC["sg-taps"] = ("The Four National Taps", R(0, 0, 360, 240, SKY, 0) + P("M0,190H360V240H0Z", "#9cc97a", 0), [
 ("res", "local catchment (reservoir)", "collects the rain that falls on Singapore", P("M14,150Q90,132 162,152Q150,190 88,190Q26,190 14,150Z", B) + "".join(P("M%d,96l-5,14" % x, "none", 3, "#2f7fc1") for x in (54, 74, 94, 114)) + P("M44,84q4,-22 30,-18q12,-20 34,-6q26,-4 22,24Z", "#c9d2d8"), 88, 170),
 ("imp", "imported water", "comes from Johor through big pipes", P("M0,206H120V222H0Z", "#4a7fb0") + P("M36,202V226M78,202V226", "none", 4, K) + HIT(60, 214, 60, 14), 184, 214),
 ("new", "NEWater", "is used water that is cleaned again with membranes and UV light", R(182, 104, 74, 60, "#8e6bbf", 2.4, 4) + "".join(R(x, 114, 10, 40, "#e6ddf3", 1.8, 4) for x in (192, 208, 224, 240)), 206, 90),
 ("des", "desalinated water", "is sea water with the salt taken out", P("M284,176Q296,168 308,176T332,176T360,176V200H284Z", "#2f7fc1") + R(288, 126, 62, 42, "#e8a33a", 2.4, 4) + T(319, 148, "salt", 15), 300, 216)])
PIC["sg-fern"] = ("A bird’s nest fern on a rain tree", R(0, 0, 360, 240, SKY, 0), [
 ("tree", "rain tree", "holds the fern up high, nearer to the light", P("M46,240V96Q20,70 0,64V30Q44,44 70,72Q120,60 190,66L190,92Q124,88 110,110V240Z", WD), 78, 214),
 ("frond", "leaves (fronds)", "make food and catch falling leaves", "".join(P("M196,176Q%d,%d %d,%dQ%d,%d 204,176Z" % (a, b, c, d, e, f), "#5fae4e") for a, b, c, d, e, f in ((130, 130, 122, 76, 172, 116), (160, 90, 178, 30, 204, 100), (214, 80, 240, 28, 232, 110), (252, 116, 300, 72, 262, 146), (268, 160, 330, 138, 254, 178))), 300, 48),
 ("spore", "spore bags", "are brown lines under the leaves; they hold the spores", "".join(P("M%d,%dl%d,%d" % q, "none", 3, "#8b4a20") for q in ((262, 118, 14, 8), (270, 108, 14, 8), (278, 98, 12, 8), (254, 128, 14, 8), (276, 156, 6, 12), (288, 152, 6, 12), (300, 148, 6, 11))) + HIT(276, 124, 24, 34), 330, 108),
 ("root", "roots", "cling to the bark and take in water", "".join(P("M200,176q%d,14 %d,30" % (a, b), "none", 4, "#6b4529") for a, b in ((-34, -70), (-24, -46), (-12, -24), (4, 0), (16, 20))) + HIT(174, 196, 40, 16), 214, 222)])
PIC["sg-body"] = ("Breathing and blood", P("M136,56Q132,14 180,12Q228,14 224,56Q222,74 206,82V98Q262,104 282,140V240H78V140Q98,104 154,98V82Q138,74 136,56Z", "#fdebdc"), [
 ("ves", "blood vessels", "are tubes that carry blood to all parts of the body", P("M180,168V236M180,200Q130,204 110,236M180,200Q230,204 250,236M188,140Q250,118 268,160M172,140Q110,118 92,160", "none", 6, RD) + HIT(180, 218, 74, 18), 300, 218),
 ("lung", "lungs", "take oxygen from the air into the blood", P("M168,112Q122,108 116,178Q142,192 168,176ZM192,112Q238,108 244,178Q218,192 192,176Z", "#f2a7a7"), 312, 140),
 ("wind", "windpipe", "carries air down to the lungs", P("M174,72H186V112L208,130M180,112L152,130", "none", 7, "#7fb8e6") + HIT(180, 92, 12, 24), 252, 86),
 ("nose", "nose", "takes in air, warms it and filters the dust", P("M180,34Q194,50 188,56H172", "#fff") + HIT(181, 47, 16, 16), 250, 40),
 ("heart", "heart", "pumps the blood", P("M182,176Q154,156 162,142Q172,132 182,144Q194,132 204,142Q210,158 182,176Z", "#c0392b"), 52, 172)])
PIC["sg-circuit"] = ("A simple circuit", P("M70,196V76H166M194,76H290V196H232M128,196H70", "none", 5, "#4a5a66"), [
 ("wire", "wire", "is metal inside, so current can flow through it", P("M70,196V76H164", "none", 8, "#c0392b") + HIT(74, 130, 18, 56), 34, 120),
 ("bulb", "bulb", "lights up when current flows through it", E(180, 44, 27, 27, "#fdeccb") + P("M166,66H194V84H166Z", "#a8adb0") + P("M170,60L174,40L180,50L186,40L190,60", "none", 2.4), 240, 32),
 ("sw", "switch", "opens and closes the circuit", R(272, 106, 36, 48, "#fff", 2.4, 5) + P("M290,146L306,112", "none", 6, "#8b9194") + E(290, 146, 5, 5, K), 334, 130),
 ("bat", "battery", "gives the electrical energy", R(128, 178, 100, 36, "#4f9a4a", 2.4, 5) + R(228, 188, 9, 16, "#a8adb0") + T(146, 197, "−", 20, "#fff") + T(212, 197, "+", 20, "#fff"), 180, 228)])
PIC["sg-spring"] = ("A spring balance", R(0, 0, 360, 240, "#f7f5ee", 0), [
 ("spr", "spring", "stretches more when the load is heavier", P("M180,34" + "".join("L%d,%d" % (180 + (16 if i % 2 else -16), 40 + i * 8) for i in range(11)) + "L180,128", "none", 4, "#8b9194") + HIT(180, 80, 22, 46), 112, 78),
 ("ptr", "pointer", "shows the reading", P("M172,124H234L246,130L234,136H172Z", RD), 134, 146),
 ("sca", "scale", "tells you how big the force is in newtons", R(246, 26, 50, 146, "#fff", 2.4, 4) + "".join(P("M248,%dh%d" % (40 + 15 * i, 16 if i % 2 == 0 else 9), "none", 2.4) for i in range(9)) + "".join(T(279, 40 + 30 * i, "%d N" % (2 * i), 13) for i in range(5)), 326, 96),
 ("hook", "hook", "is where you hang the object", P("M180,136V162Q196,164 194,176Q180,188 170,174", "none", 5, "#4a5a66") + HIT(181, 168, 17, 14), 222, 186),
 ("load", "load", "is pulled down by gravity", P("M180,184V194M158,194H202L212,232H148Z", O), 116, 214)])
PIC["sg-wok"] = ("Frying in a wok", R(0, 0, 360, 240, "#f7f5ee", 0), [
 ("handle", "wooden handle", "is a poor conductor, so the cook can hold it", P("M44,86L104,102L100,116L38,100Z", WD), 60, 70),
 ("wok", "metal wok", "is a good conductor, so the food gets hot fast", P("M100,104H280Q266,168 190,170Q114,168 100,104Z", "#6a7278"), 300, 144),
 ("food", "noodles", "gain heat from the wok", P("M128,106Q142,86 160,100Q176,80 194,98Q212,82 226,98Q246,88 254,106Z", "#f2c14e"), 192, 70),
 ("fire", "flame", "is the source of heat", "".join(P("M%d,214Q%d,196 %d,180Q%d,196 %d,214Z" % (x - 10, x - 12, x, x + 14, x + 10), O) for x in (150, 180, 210, 236)), 280, 200),
 ("stove", "gas stove", "burns gas to give heat", R(110, 214, 160, 22, "#4a5a66", 2.4, 4), 76, 226)])
def swap(a, b, w):   # the same picture with the words of the Singapore syllabus
    t, bg, q = _B[a]; PIC[b] = (t, bg, [(p[0],) + w.get(p[0], (p[1], p[2])) + tuple(p[3:]) for p in q])
swap("digest", "sg-digest", {"oes": ("gullet", "pushes food down to the stomach"), "rect": ("rectum", "stores undigested food until it leaves the body"), "stom": ("stomach", "churns food and mixes it with digestive juices"), "small": ("small intestine", "finishes digestion and lets digested food pass into the blood"), "mouth": ("mouth", "is where digestion starts")})
WEB = {
 "sg-mangrove": (["mangrove leaves@leaf; algae@plankton", "tree-climbing crab@crab; mangrove snail@snail", "mudskipper@fish; monitor lizard@gecko", "heron@bird; estuarine crocodile"],
  "mangroveleaves>tree-climbingcrab algae>mangrovesnail algae>tree-climbingcrab mangrovesnail>mudskipper tree-climbingcrab>monitorlizard mudskipper>heron mudskipper>estuarinecrocodile monitorlizard>estuarinecrocodile"),
 "sg-garden": (["hibiscus@flower; cow grass@grass", "caterpillar@caterpillar; grasshopper; aphid@bug", "mynah@bird; changeable lizard@gecko; ladybird@bug", "paradise tree snake@snake"],
  "hibiscus>caterpillar hibiscus>aphid cowgrass>grasshopper caterpillar>mynah grasshopper>mynah grasshopper>changeablelizard caterpillar>changeablelizard aphid>ladybird ladybird>changeablelizard changeablelizard>paradisetreesnake"),
 "sg-pond": (["hydrilla@plant; algae@plankton", "water snail@snail; guppy@fish; tadpole", "dragonfly nymph; toman@fish", "kingfisher@bird"],
  "hydrilla>watersnail algae>watersnail algae>guppy algae>tadpole tadpole>dragonflynymph guppy>toman tadpole>toman guppy>kingfisher dragonflynymph>toman"),
 "sg-reef": (["seaweed@kelp; tiny algae@plankton", "sea urchin; parrotfish@fish; tiny shrimps@shrimp", "octopus; small fish@fish", "blacktip reef shark@shark"],
  "seaweed>seaurchin seaweed>parrotfish tinyalgae>tinyshrimps tinyalgae>parrotfish tinyshrimps>smallfish parrotfish>blacktipreefshark smallfish>octopus octopus>blacktipreefshark smallfish>blacktipreefshark"),
}
PIC["sg-distil"] = ("Getting pure water from salt water", R(0, 0, 360, 240, "#f8f5ee", 0), [
 ("flask", "distillation flask", "holds the salt water while it boils", P("M54,60V104Q26,118 26,146Q26,178 62,178Q98,178 98,146Q98,118 70,104V60Z", "#fff") + P("M28,140H96Q98,176 62,176Q28,176 28,140Z", "#9fd0f7", 0) + "".join(E(x, y, 3.4, 3.4, "#fff", 1.4) for x, y in ((50, 160), (66, 154), (78, 164))), 176, 172),
 ("ther", "thermometer", "shows the boiling point of the vapour", P("M62,14V84", "none", 7, "#fff") + P("M62,40V84", "none", 3, "#d9402f") + P("M58,14V82M66,14V82", "none", 1.6), 118, 22),
 ("cond", "condenser", "cools the vapour so that it turns to liquid", P("M70,72L300,150", "none", 10, "#dfeaf0") + P("M126,74L262,120L256,146L116,100Z", "#bfe0f5") + P("M70,72L300,150", "none", 3, "#5a88a8"), 206, 72),
 ("rec", "receiver", "collects the pure distillate", P("M280,160V206H330V160", "#fff") + P("M281,184H329V205H281Z", "#9fd0f7", 0), 306, 224),
 ("heat", "Bunsen burner", "heats the salt water", P("M62,184Q50,198 56,206H68Q74,198 62,184Z", "#f0894a") + R(55, 206, 14, 26, "#6b757c"), 124, 226)])
PIC["sg-chroma"] = ("Paper chromatography of three inks", R(0, 0, 360, 240, "#f8f5ee", 0) + P("M90,20V226H270V20", "#fff"), [
 ("paper", "chromatography paper", "soaks up the solvent and lets it climb", R(118, 18, 124, 196, "#fffdf6", 2) , 40, 40),
 ("solv", "solvent", "carries the dyes up the paper", P("M91,206H269V225H91Z", "#bfe0f5", 1.6), 306, 216),
 ("start", "start line in pencil", "marks where the inks began; pencil does not dissolve", P("M120,190H240", "none", 2.6, "#6b757c") + HIT(180, 190, 62, 7), 56, 190),
 ("front", "solvent front", "is how far the solvent has climbed", P("M120,40H240", "none", 2, "#5a88a8", "stroke-dasharray='5 4'") + HIT(180, 40, 62, 8), 306, 40),
 ("one", "ink with one dye", "gives only one spot", E(142, 110, 8, 7, "#3b7fd1"), 62, 110),
 ("mix", "ink with three dyes", "gives three separate spots", E(214, 66, 8, 7, "#f2b632") + E(214, 110, 8, 7, "#3b7fd1") + E(214, 158, 8, 7, "#d9402f"), 310, 110)])
PIC["sg-female"] = ("The female reproductive system, from the front", R(0, 0, 360, 240, "#fdeee4", 0), [
 ("duct", "oviduct", "is the tube where fertilisation takes place", P("M158,74Q104,40 74,76Q62,92 74,104M202,74Q256,40 286,76Q298,92 286,104", "none", 13, "#e79a8b"), 88, 40),
 ("ov", "ovary", "makes and releases eggs", E(92, 122, 20, 14, "#f6d9a8") + E(268, 122, 20, 14, "#f6d9a8") + "".join(E(x, y, 3.4, 3.4, "#fff", 1.4) for x, y in ((86, 120), (98, 124), (262, 120), (274, 124))), 52, 150),
 ("ut", "uterus (womb)", "is where the foetus develops", P("M150,62H210Q236,70 226,110Q214,146 194,160H166Q146,146 134,110Q124,70 150,62Z", "#d9707f") + P("M160,80H200Q204,112 184,146H176Q156,112 160,80Z", "#f7c7c0", 1.8), 180, 30),
 ("cer", "cervix", "is the narrow opening of the uterus", R(166, 160, 28, 16, "#c25a6c", 2.4, 4), 244, 168),
 ("vag", "vagina", "receives the sperm; it is also the birth canal", P("M168,176H192L198,238H162Z", "#e79a8b"), 118, 210)])
PIC["sg-vessel"] = ("Blood on its way past the cells", R(0, 0, 360, 240, "#fdeee4", 0), [
 ("art", "artery", "carries blood away from the heart at high pressure", P("M0,58H92V100H0Z", "#d9402f") + P("M8,79H70M58,70l12,9l-12,9", "none", 4, "#fff"), 46, 40),
 ("cap", "capillaries", "have walls one cell thick, so substances pass through easily", "".join(P("M90,%dC130,%d 150,%d 180,%dS230,%d 270,%d" % (a, a, b, b, b, a), "none", 9, "#b0557a") for a, b in ((70, 34), (79, 79), (88, 124))) + HIT(180, 79, 80, 12), 180, 18),
 ("vein", "vein", "carries blood back to the heart at low pressure", P("M268,58H360V100H268Z", "#4a6fb5") + P("M282,79H346M334,70l12,9l-12,9", "none", 4, "#fff"), 314, 40),
 ("cell", "body cells", "need oxygen and food, and make carbon dioxide", "".join(R(x, 154, 58, 50, "#f6d9a8", 2.4, 10) + E(x + 29, 180, 9, 9, "#8e6bbf", 1.8) for x in (88, 151, 214)), 180, 222),
 ("dif", "diffusion", "moves oxygen out to the cells and carbon dioxide into the blood", ar(162, 128, 162, 152, "#2f7fc1", 4) + ar(200, 152, 200, 128, "#7a7a7a", 4) + HIT(181, 140, 32, 12), 262, 138)])
PIC["sg-jack"] = ("A hydraulic lift in a car workshop", R(0, 0, 360, 240, "#f8f5ee", 0), [
 ("oil", "oil", "passes the pressure on equally in all directions", P("M44,118H84V186H216V126H316V222H44Z", "#e8b84a") + HIT(150, 204, 60, 16), 150, 204),
 ("sp", "small piston", "turns a small force into a high pressure", R(45, 104, 38, 14, "#8b9194"), 116, 110),
 ("lp", "large piston", "gets a large force, because its area is large", R(217, 112, 98, 14, "#8b9194"), 156, 140),
 ("eff", "small force", "is what you push with", ar(64, 46, 64, 100, "#c93c37", 7) + HIT(64, 74, 14, 28), 64, 32),
 ("car", "load", "is lifted a short way", P("M222,96V78Q224,72 236,70L250,48H284L298,70Q310,72 312,80V96Z", "#4a7fb0") + E(242, 98, 11, 11, "#333b42") + E(292, 98, 11, 11, "#333b42"), 268, 30)])
PIC["sg-lens"] = ("A converging lens makes a real image", R(0, 0, 360, 240, "#f8f5ee", 0) + P("M10,120H350", "none", 1.6, "#6b757c"), [
 ("ax", "principal axis", "goes through the middle of the lens at right angles to it", HIT(40, 120, 26, 8), 58, 142),
 ("obj", "object", "is further from the lens than the focal point", ar(80, 120, 80, 66, "#2f7fc1", 6) + HIT(80, 92, 10, 28), 66, 50),
 ("lens", "converging lens", "is thicker in the middle and bends rays together", E(180, 120, 13, 82, "#bfe0f5"), 180, 24),
 ("ray", "parallel ray", "leaves the lens through the focal point", P("M80,68H180L307,186", "none", 3, "#d98a1f") + P("M80,68L307,186", "none", 3, "#7dbb62") + HIT(130, 68, 40, 7), 132, 56),
 ("f", "focal point F", "is where rays parallel to the axis meet", E(236, 120, 6, 6, "#c0392b"), 246, 98),
 ("img", "real image", "is upside down and can be caught on a screen", ar(307, 120, 307, 186, "#c0392b", 6) + HIT(307, 152, 10, 30), 290, 206)])
PIC["sg-villus"] = ("One villus in the ileum", R(0, 0, 360, 240, "#fdeee4", 0) + P("M0,214H360V240H0Z", "#e58296"), [
 ("epi", "thin wall", "is one cell thick, so food molecules cross quickly", P("M122,216V84Q122,22 180,22Q238,22 238,84V216", "#f7c7c0", 9, "#e58296") + HIT(122, 130, 10, 60), 58, 120),
 ("mic", "microvilli", "are tiny folds that make the surface even larger", "".join(P("M%d,%dh%d" % (117 if q < 0 else 243, y, 9 * q), "none", 2.2, "#c25a6c") for y in range(76, 210, 9) for q in (-1, 1)) + HIT(248, 180, 10, 26), 300, 180),
 ("cap", "blood capillaries", "carry away glucose and amino acids", P("M142,214V90Q142,46 180,46Q218,46 218,90V214", "none", 7, "#d9402f") + P("M142,150L164,130M218,150L196,130M142,110L164,92M218,110L196,92", "none", 3, "#d9402f"), 292, 60),
 ("lac", "lacteal", "carries away the fat", P("M171,214V96Q171,82 180,82Q189,82 189,96V214Z", "#f6e08a"), 180, 170)])
PIC["sg-motor"] = ("A simple d.c. motor", R(0, 0, 360, 240, "#f8f5ee", 0), [
 ("n", "north pole", "is one end of the magnetic field, which points towards the south pole", R(14, 46, 62, 92, "#d9402f") + T(45, 98, "N", 24, "#fff"), 60, 30),
 ("s", "south pole", "is where the field lines go to", R(284, 46, 62, 92, "#2f7fc1") + T(315, 98, "S", 24, "#fff"), 300, 30),
 ("coil", "coil", "turns, because one side is pushed up and the other side down", P("M166,164V130H104V56H256V130H194V164", "none", 6, "#c9772b") + HIT(180, 56, 74, 10), 180, 40),
 ("com", "split-ring commutator", "swaps the current in the coil every half turn", P("M160,176A20,20 0 0 1 178,164V190A20,20 0 0 1 160,176Z", "#e8b84a", 2.5) + P("M200,176A20,20 0 0 0 182,164V190A20,20 0 0 0 200,176Z", "#e8b84a", 2.5), 100, 158),
 ("br", "carbon brushes", "keep touching the turning ring and let the current in", R(136, 168, 22, 16, "#4b5358") + R(202, 168, 22, 16, "#4b5358"), 292, 176),
 ("bat", "battery", "drives the current", P("M136,176H96V222H160M224,176H264V222H200", "none", 3) + R(160, 208, 40, 26, "#7dbb62") + T(180, 221, "+  −", 14, "#263238"), 180, 200)])
PIC["sg-trans"] = ("A step-down transformer", R(0, 0, 360, 240, "#f8f5ee", 0), [
 ("core", "soft iron core", "links the changing magnetic field to the other coil", P("M96,40H264V204H96ZM138,82V162H222V82Z", "#9aa5ab"), 180, 30),
 ("pri", "primary coil", "has the a.c. supply across it", "".join(P("M90,%dH144" % y, "none", 5, "#c9772b") for y in range(88, 162, 9)) + HIT(117, 122, 28, 42), 62, 176),
 ("sec", "secondary coil", "has an e.m.f. induced in it", "".join(P("M216,%dH270" % y, "none", 5, "#2f7fc1") for y in (100, 122, 144)) + HIT(243, 122, 28, 34), 296, 170),
 ("in", "a.c. input", "keeps changing direction, so the field keeps changing", P("M90,88H34V112M90,160H34V136", "none", 3) + E(34, 124, 12, 12, "#fff") + P("M27,124Q30.5,116 34,124T41,124", "none", 2), 40, 66),
 ("load", "phone charger", "gets the lower voltage", P("M270,100H318V110M270,144H318V134", "none", 3) + R(306, 108, 24, 28, "#7dbb62"), 314, 78)])
PIC["sg-cellz"] = ("Electroplating a spoon with copper", R(0, 0, 360, 240, "#f8f5ee", 0), [
 ("sol", "copper(II) sulfate solution", "contains the Cu²⁺ ions that move", P("M84,112H276V222H84Z", "#8cc5ea", 0, "none") + P("M84,86V222H276V86", "none", 4), 180, 206),
 ("an", "copper anode (+)", "slowly dissolves and gives Cu²⁺ ions", R(112, 74, 20, 104, "#c9772b"), 70, 74),
 ("cat", "spoon, the cathode (−)", "is slowly covered with copper", P("M238,60V128", "none", 6, "#8b9194") + E(238, 150, 14, 24, "#c7ced2"), 276, 74),
 ("bat", "battery", "pulls electrons from the anode and pushes them to the cathode", P("M122,74V32H160M238,60V32H200", "none", 3) + R(160, 20, 40, 24, "#7dbb62") + T(180, 32, "+  −", 14), 180, 58),
 ("ion", "Cu²⁺ ions moving", "carry the current through the liquid", ar(146, 148, 212, 148, "#c0392b", 4) + E(152, 148, 7, 7, "#c9772b") + E(178, 148, 7, 7, "#c9772b") + HIT(180, 148, 34, 10), 180, 128)])
PIC["sg-frac"] = ("A fractionating column at Jurong Island", R(0, 0, 360, 240, "#f8f5ee", 0) + R(110, 20, 90, 206, "#e6eaec", 0) + "".join(P("M110,%dH200" % y, "none", 2, "#9aa5ab") for y in (56, 92, 128, 164, 198)), [
 ("gas", "petroleum gas", "is the fuel in cooking cylinders; it has the smallest molecules", P("M200,34H232", "none", 6, "#d98a1f") + HIT(216, 34, 18, 12), 290, 34),
 ("pet", "petrol", "is the fuel for cars", P("M200,70H232", "none", 6, "#d98a1f") + HIT(216, 70, 18, 12), 290, 70),
 ("ker", "kerosene", "is the fuel for aircraft at Changi", P("M200,106H232", "none", 6, "#d98a1f") + HIT(216, 106, 18, 12), 290, 106),
 ("die", "diesel oil", "is the fuel for buses and lorries", P("M200,142H232", "none", 6, "#d98a1f") + HIT(216, 142, 18, 12), 290, 142),
 ("lub", "lubricating oil", "makes machines and engines run smoothly", P("M200,178H232", "none", 6, "#d98a1f") + HIT(216, 178, 18, 12), 290, 178),
 ("bit", "bitumen", "is for road surfaces; it has the largest molecules", P("M200,212H232", "none", 6, "#d98a1f") + HIT(216, 212, 18, 12), 290, 212),
 ("cru", "hot crude oil", "goes in here as vapour", ar(36, 184, 106, 184, "#c0392b", 8) + HIT(70, 184, 40, 14), 56, 160)])
PIC["sg-urin"] = ("The urinary system", R(0, 0, 360, 240, "#fdeee4", 0), [
 ("ven", "renal vein", "carries cleaned blood away from the kidney", P("M168,20V150M168,74H118M168,74", "none", 10, "#4a7fb0"), 70, 30),
 ("art", "renal artery", "brings blood with urea to the kidney", P("M192,20V150M192,86H242", "none", 10, "#d9402f"), 282, 44),
 ("kid", "kidney", "filters the blood and makes urine", P("M120,50C80,36 66,70 74,100C82,128 116,128 116,104Q104,88 118,76Q128,58 120,50Z", "#a5463e") + P("M240,50C280,36 294,70 286,100C278,128 244,128 244,104Q256,88 242,76Q232,58 240,50Z", "#a5463e"), 44, 118),
 ("ure", "ureter", "carries urine from the kidney down to the bladder", P("M114,104Q124,150 164,172M246,104Q236,150 196,172", "none", 6, "#e8b84a"), 278, 148),
 ("bla", "bladder", "stores the urine", P("M150,168Q180,154 210,168Q220,204 188,212H172Q140,204 150,168Z", "#f3c98b"), 110, 196),
 ("uret", "urethra", "carries urine out of the body", P("M180,212V236", "none", 8, "#e8b84a") + HIT(180, 226, 12, 12), 226, 226)])
PIC["sg-plac"] = ("A baby in the uterus", R(0, 0, 360, 240, "#fdeee4", 0), [
 ("ute", "uterus wall", "is thick muscle that contracts at birth", E(180, 118, 150, 110, "#e58296"), 50, 24),
 ("sac", "amniotic sac", "surrounds the baby and holds the fluid", E(192, 122, 118, 88, "#fbe3dc", 4, "#c25a6c"), 316, 46),
 ("flu", "amniotic fluid", "cushions the baby against knocks", E(192, 122, 108, 78, "#cfe8f5", 1.5, "#8fb9d2"), 268, 186),
 ("pla", "placenta", "lets oxygen, food and wastes cross between the two bloods", P("M66,76Q40,120 66,166Q92,164 96,120Q92,80 66,76Z", "#a5463e"), 60, 196),
 ("cord", "umbilical cord", "joins the baby to the placenta", P("M94,122Q116,166 148,140T182,146", "none", 8, "#c9772b"), 128, 184),
 ("bab", "fetus", "grows from the embryo", P("M184,150C166,112 200,92 226,112C262,128 244,170 210,168C196,168 190,162 184,150Z", "#f2c09c") + E(214, 86, 27, 24, "#f2c09c") + P("M206,132Q190,128 196,112", "none", 7, "#dba47f"), 214, 60)])
CV = {
 "sg-cool": cv("time →", "temperature", [[0, 92], [25, 60], [50, 42], [75, 33], [100, 30]], [["A cup of kopi is left on the table. Move the ball to where it <b>loses heat fastest</b>.", 0, 22, "At the start it is much hotter than the air, so heat flows out fast."], ["Move the ball to where the kopi is <b>almost at room temperature</b>.", 78, 100, "Now it is about 30 °C, like the air. No more heat flows out."]], sm=1),
 "sg-ice": cv("time →", "temperature", [[0, 8], [18, 30], [46, 30], [82, 92], [100, 92]], [["Ice is heated. Move the ball to where the ice is <b>melting</b>.", 19, 45, "The line is flat at 0 °C. Ice and water are there together."], ["Move the ball to where the water is <b>boiling</b>.", 83, 100, "The line is flat again, at 100 °C. The water gains heat but does not get hotter."], ["Move the ball to where there is <b>only liquid water</b> getting hotter.", 48, 80, "All the ice has melted, and the water is not boiling yet."]], sm=1),
 "sg-photo": cv("7 a.m. → 7 p.m.", "bubbles in one minute", [[0, 5], [25, 62], [50, 95], [75, 66], [100, 5]], [["Move the ball to the time when Hydrilla makes food <b>fastest</b>.", 42, 58, "Around 1 p.m. the light is brightest."], ["Move the ball to a time when there are <b>hardly any bubbles</b>.", 0, 9, "At sunrise the light is weak, so there is little photosynthesis."]], sm=1),
}
IC = {}
for _k, (_t, _b, _p) in PIC.items():
    PIC[_k] = (_t, _b, [q[:4] + (max(len(q[1]) * 3.8 + 4, min(356 - len(q[1]) * 3.8, q[4])), q[5]) for q in _p])
