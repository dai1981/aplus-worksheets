# -*- coding: utf-8 -*-
"""Pictures for maths in Türkiye (units without a number figure): a kilim corner, a room with a cat, a dolmuş queue, a paper-clip ruler and a balance, a grocery shelf of solids,
a neighbourhood plan, a cube, polygons, triangles by sides, lines and rays ([AB], [AB), a circle, quadrilaterals, 1 m² of dm², a central angle, perpendicular bisector, median-bisector-altitude,
views of cubes, litre cube, side against angle, congruent triangles, Öklid's right triangle, sin-cos-tan, triangle ABC with its circle, arrow diagram, breakfast tree, limit with a hole."""
from math import sin, cos, pi, atan2
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU, WO = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d", "#7c5cc4", "#8a5a32"
B2, G2, O2, R2, P2, PALE = "#a9cdec", "#9bcf9f", "#f7d9a8", "#f3b6a4", "#c9b1ea", "#eef5fb"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def D(x, y, r=5, c=K): return E(x, y, r, r, c, 0)
def pol(x, y, r, n, c, a=0, w=2.6): return P("M" + "L".join("%.1f %.1f" % (x + r * sin(2 * pi * i / n + a), y - r * cos(2 * pi * i / n + a)) for i in range(n)) + "Z", c, w)
def dash(x1, y1, x2, y2, c="#8a948d", w=2): return L(x1, y1, x2, y2, c, w, "6 5")
def arr(x1, y1, x2, y2, c=K, w=2.6):
    a = atan2(y2 - y1, x2 - x1); q = lambda t: "%.1f %.1f" % (x2 - 9 * cos(a + t), y2 - 9 * sin(a + t))
    return L(x1, y1, x2, y2, c, w) + P("M%sL%s %sL%s" % (q(.5), x2, y2, q(-.5)), "none", w, c)
# ---- okul öncesi: şekiller
PIC["tr_kilim"] = ("Oyun köşesindeki kilim", R(0, 0, 360, 240, "#f3e3c6", 0) + R(14, 12, 332, 216, "#b5402f", 3, 4) + R(28, 26, 304, 188, "#f7e9cf", 2) + "".join(L(14 + i * 14, 6, 14 + i * 14, 12, K, 1.6) + L(14 + i * 14, 228, 14 + i * 14, 234, K, 1.6) for i in range(24)), [
    ("daire", "daire", "kenarı ve köşesi yok, yuvarlak", E(84, 82, 34, 34, BLU, 3), 84, 132), ("ucgen", "üçgen", "3 kenarı, 3 köşesi var", P("M180 48L218 114H142Z", YE, 3), 180, 132),
    ("kare", "kare", "4 kenarı da aynı uzunlukta", R(244, 50, 64, 64, GR, 3), 276, 132), ("dik", "dikdörtgen", "4 kenarı var: ikisi uzun, ikisi kısa", R(54, 154, 124, 40, OR, 3), 116, 174),
    ("ters", "ters duran üçgen", "ters dursa da yine üçgendir", P("M212 150H296L254 204Z", PU, 3), 254, 168)])
# ---- okul öncesi: konum
PIC["tr_oda"] = ("Minik kedi nerede?", R(0, 0, 360, 178, "#eaf2fb", 0) + R(0, 178, 360, 62, "#dcc19a", 0) + R(110, 104, 130, 12, WO, 2.4, 3) + R(120, 116, 10, 78, WO, 2.2) + R(220, 116, 10, 78, WO, 2.2), [
    ("ust", "masanın üstünde: çaydanlık", "masaya yukarıdan değiyor", P("M152 104Q144 76 166 72H184Q206 76 198 104Z", "#cfd5da", 2.4) + P("M198 84L214 74M160 72Q175 58 190 72", "none", 4) , 175, 50),
    ("alt", "masanın altında: kedi", "masa kedinin üzerinde kalıyor", E(172, 176, 24, 15, OR, 2.4) + E(150, 164, 12, 11, OR, 2.4) + P("M142 156L141 146L149 154M152 154L159 146L160 157M196 174Q212 170 206 154", "none", 2.6) + D(146, 163, 1.8) + D(154, 163, 1.8), 175, 204),
    ("sag", "masanın sağında: saksı", "bakınca masadan sonra, sağ tarafta", P("M276 178H324L316 214H284Z", "#c96f45", 2.4) + P("M300 178V140M300 160Q276 156 280 136Q298 138 300 160Q324 156 320 136Q302 138 300 160", GR, 2.2), 276, 122),
    ("sol", "masanın solunda: top", "bakınca masadan önce, sol tarafta", E(54, 194, 22, 22, RD, 2.4) + P("M34 186Q54 200 74 186", "none", 2.4, "#fff"), 82, 162),
    ("ic", "sepetin içinde: elma", "sepetin kenarları elmayı sarıyor", E(300, 60, 12, 12, RD, 2.2) + P("M268 58H332L324 92H276Z", "#d9b071", 2.4) + P("M272 70H328M275 82H325", "none", 1.6, WO), 282, 34)])
# ---- okul öncesi ve 1: ölçme
PIC["tr_atas"] = ("Ataşla ölçelim, terazide tartalım", R(0, 0, 360, 240, "#fdf6e6", 0) + dash(30, 14, 30, 112, "#8a948d"), [
    ("kalem", "kalem: 6 ataş", "ataşlar boşluk bırakmadan dizildi", P("M30 26H196L214 34L196 42H30Z", YE, 2.4) + "".join(R(31 + i * 30.5, 48, 28, 10, "none", 2.4, 5, BLU) for i in range(6)), 262, 36),
    ("silgi", "silgi: 2 ataş", "kalemden daha kısa", R(30, 72, 60, 16, R2, 2.4, 4) + "".join(R(31 + i * 30.5, 94, 28, 10, "none", 2.4, 5, BLU) for i in range(2)), 134, 82),
    ("agir", "ağır taraf aşağıda: karpuz", "ağır olan kefe aşağı iner", L(180, 214, 180, 128, K, 5) + P("M150 220H210", "none", 6) + L(92, 160, 268, 124, K, 5) + D(180, 142, 6, RD) + P("M62 196Q92 216 122 196Z", "#cfd5da", 2.4) + L(92, 160, 64, 196, K, 1.8) + L(92, 160, 120, 196, K, 1.8) + E(92, 180, 20, 17, GR, 2.4) + P("M84 166Q78 180 84 195M98 165Q104 180 98 196", "none", 2, "#174f31"), 92, 226),
    ("hafif", "hafif taraf yukarıda: tüy", "hafif olan kefe yukarı çıkar", P("M238 160Q268 180 298 160Z", "#cfd5da", 2.4) + L(268, 124, 240, 160, K, 1.8) + L(268, 124, 296, 160, K, 1.8) + P("M250 158Q262 134 288 142Q284 158 250 158Z", "#fff", 2) , 272, 194)])
# ---- 1: sıra
def _kid(x, c, h="#5a3b20"): return E(x, 118, 15, 15, "#f3cfa9", 2.2) + P("M%d 114Q%d 96 %d 114" % (x - 15, x, x + 15), h, 2) + P("M%d 190L%d 138Q%d 130 %d 138L%d 190Z" % (x - 16, x - 12, x, x + 12, x + 16), c, 2.2) + L(x - 7, 190, x - 7, 208, K, 4) + L(x + 7, 190, x + 7, 208, K, 4)
PIC["tr_dolmus"] = ("Dolmuş sırası", R(0, 0, 360, 206, "#eaf4fb", 0) + R(0, 206, 360, 34, "#b9bfc4", 0) + P("M8 200V92Q8 78 24 78H84Q96 78 100 92V200Z", "#f0c93d", 2.8) + R(20, 90, 60, 34, "#cfe8f7", 2.2, 4) + E(36, 202, 13, 13, "#444", 2.4) + T(52, 150, "DOLMUŞ", 14), [
    ("bir", "birinci", "kapıya en yakın olan, önünde kimse yok", _kid(130, RD), 130, 88), ("iki", "ikinci", "önünde 1 kişi var", _kid(180, BLU, "#2b2b2b"), 180, 72), ("uc", "üçüncü", "önünde 2, arkasında 2 kişi var: tam ortada", _kid(230, YE), 230, 88),
    ("dort", "dördüncü", "sondan ikinci", _kid(280, GR, "#7a4a22"), 280, 72), ("bes", "beşinci", "sonuncu, arkasında kimse yok", _kid(330, PU, "#2b2b2b"), 330, 88)])
# ---- 1–2: cisimler
PIC["tr_bakkal"] = ("Bakkalın rafı", R(0, 0, 360, 240, "#fbf1de", 0) + R(0, 122, 360, 10, WO, 2) + R(0, 222, 360, 10, WO, 2), [
    ("kup", "küp", "6 yüzü de kare: zekâ küpü", P("M28 62L46 46H102V104L84 122H28Z", YE, 2.4) + P("M28 62H84V122M84 62L102 46", "none", 2.2) + "".join(L(28 + i * 18.7, 62, 28 + i * 18.7, 122, K, 1.2) + L(28, 62 + i * 20, 84, 62 + i * 20, K, 1.2) for i in (1, 2)), 64, 28),
    ("kure", "küre", "her yöne yuvarlanır: karpuz", E(180, 88, 38, 34, GR, 2.6) + P("M166 56Q152 88 166 120M180 54V122M194 56Q208 88 194 120", "none", 4, "#1d5c38"), 180, 38),
    ("sil", "silindir", "2 daire yüzü var: konserve", P("M262 62V112Q292 130 322 112V62Z", R2, 2.4) + E(292, 62, 30, 11, "#e9eef0", 2.4) + T(292, 94, "nohut", 14), 292, 38),
    ("koni", "koni", "1 daire yüzü ve sivri ucu var: külah", P("M40 156H88L64 222Z", "#e8b56a", 2.4) + E(64, 156, 24, 8, "#fbe3ec", 2.4), 112, 184),
    ("prizma", "dikdörtgenler prizması", "yüzleri dikdörtgen: çay paketi", P("M176 170L190 158H290V210L276 222H176Z", B2, 2.4) + P("M176 170H276V222M276 170L290 158", "none", 2.2) + T(226, 196, "ÇAY", 18), 234, 146)])
# ---- 2: kroki
_g = lambda i, j: (60 + i * 48, 214 - j * 40)
PIC["tr_mahalle"] = ("Mahallenin krokisi", R(0, 0, 360, 240, "#f2f7ee", 0) + "".join(L(60 + i * 48 - 24, 14, 60 + i * 48 - 24, 234, "#b9cbbf", 1.4) for i in range(7)) + "".join(L(36, 234 - j * 44, 324, 234 - j * 44, "#b9cbbf", 1.4) for j in range(6)), [
    ("okul", "okul", "başlangıç: kırmızı bayrak", R(42, 196, 36, 32, O2, 2.4) + P("M42 196L60 184L78 196Z", RD, 2.2), 60, 178),
    ("park", "park", "okuldan 2 kare sağa", E(156, 206, 15, 13, GR, 2.4) + R(153, 216, 6, 14, WO, 1.8), 192, 208),
    ("firin", "fırın", "parktan 1 kare yukarı", R(138, 150, 36, 32, "#e8d3ae", 2.4) + E(156, 168, 12, 6, "#d59a52", 2), 156, 140),
    ("ecz", "eczane", "okuldan 4 kare sağa, 2 kare yukarı", R(234, 106, 36, 32, "#fff", 2.4) + P("M252 111V133M241 122H263", "none", 6, RD), 252, 96),
    ("cesme", "çeşme", "eczaneden 2 kare yukarı", R(238, 20, 28, 30, "#cfd5da", 2.4, 3) + P("M252 34V46", "none", 4, BLU), 304, 34)])
# ---- 3: köşe, yüz, ayrıt
PIC["tr_kup"] = ("Küpün elemanları", W0 + P("M70 96L126 46H282V158L226 208H70Z", PALE, 3) + P("M70 96H226V208M226 96L282 46", "none", 3) + P("M70 208L126 158V46M126 158H282", "none", 2, "#8a948d", "stroke-dasharray='6 5'"), [
    ("yuz", "yüz", "küpün 6 yüzü var, hepsi kare", P("M74 100H222V204H74Z", B2, 0), 112, 130), ("ayrit", "ayrıt", "iki yüzün birleştiği çizgi: 12 tane", L(226, 96, 226, 208, RD, 7), 252, 178),
    ("kose", "köşe", "üç ayrıtın birleştiği nokta: 8 tane", D(226, 96, 9, OR), 254, 112), ("gizli", "görünmeyen ayrıt", "arkada kalır, kesik çizgiyle çizilir: 3 tane", L(126, 158, 282, 158, PU, 5, "8 6"), 180, 172),
    ("ust", "üst yüz", "alt yüze eş ve paraleldir", P("M76 94L128 49H278L228 94Z", YE, 0), 172, 66)])
# ---- 3, 5, 11: çokgenler
PIC["tr_cokgen"] = ("Çokgenleri say", W0, [
    ("uc", "üçgen", "3 kenar, köşegeni yok", pol(56, 74, 44, 3, R2), 56, 116), ("dort", "dörtgen", "4 kenar, 2 köşegen", P("M128 34H214L226 96H140Z", B2, 2.6) + dash(128, 34, 226, 96, RD) + dash(214, 34, 140, 96, RD), 178, 116),
    ("bes", "beşgen", "5 kenar, 5 köşegen", pol(302, 64, 42, 5, YE), 302, 116), ("alti", "düzgün altıgen", "6 eş kenar, bal peteği gibi", pol(62, 178, 42, 6, O2, pi / 6), 62, 228),
    ("sekiz", "sekizgen", "8 kenar, DUR levhası gibi", pol(180, 178, 42, 8, "#d9483b", pi / 8) + T(180, 178, "DUR", 20, "#fff"), 180, 228), ("degil", "çokgen değil", "bir kenarı eğri", P("M262 208V152Q302 116 342 152V208Z", "#e6e0d2", 2.6), 302, 228)])
# ---- 4: üçgen çeşitleri
def _t(n, a, b): return L(a[0], a[1], b[0], b[1], K, 3) + "".join(L((a[0] + b[0]) / 2 + (i - (n - 1) / 2) * 6 * cos(atan2(b[1] - a[1], b[0] - a[0])) - 6 * sin(atan2(b[1] - a[1], b[0] - a[0])), (a[1] + b[1]) / 2 + (i - (n - 1) / 2) * 6 * sin(atan2(b[1] - a[1], b[0] - a[0])) + 6 * cos(atan2(b[1] - a[1], b[0] - a[0])), (a[0] + b[0]) / 2 + (i - (n - 1) / 2) * 6 * cos(atan2(b[1] - a[1], b[0] - a[0])) + 6 * sin(atan2(b[1] - a[1], b[0] - a[0])), (a[1] + b[1]) / 2 + (i - (n - 1) / 2) * 6 * sin(atan2(b[1] - a[1], b[0] - a[0])) - 6 * cos(atan2(b[1] - a[1], b[0] - a[0])), RD, 2.6) for i in range(n))
def _tri(p, c, m): return P("M%s %sL%s %sL%s %sZ" % (p[0] + p[1] + p[2]), c, 0) + _t(m[0], p[0], p[1]) + _t(m[1], p[1], p[2]) + _t(m[2], p[2], p[0])
PIC["tr_ucgen"] = ("Kenarlarına göre üçgenler, dikdörtgen ve kare", W0, [
    ("esk", "eşkenar üçgen", "üç kenarı da eşit", _tri(((18, 104), (102, 104), (60, 31)), YE, (1, 1, 1)), 60, 122), ("iki", "ikizkenar üçgen", "iki kenarı eşit", _tri(((140, 104), (204, 104), (172, 20)), B2, (0, 1, 1)), 172, 122),
    ("ces", "çeşitkenar üçgen", "üç kenarı da farklı", _tri(((240, 104), (346, 104), (262, 44)), R2, (0, 0, 0)), 292, 122), ("dik", "dikdörtgen", "karşılıklı kenarlar eşit, köşeler dik", R(34, 152, 130, 60, G2, 3) + P("M34 164H46V152M152 152V164H164M34 200H46V212M152 212V200H164", "none", 1.8), 99, 228),
    ("kare", "kare", "dört kenarı eşit; o da bir dikdörtgendir", R(236, 146, 68, 68, P2, 3) + P("M236 158H248V146M292 146V158H304M236 202H248V214M292 214V202H304", "none", 1.8), 270, 228)])
# ---- 5: doğru, ışın, doğru parçası
PIC["tr_dogru"] = ("Doğru mu, ışın mı, doğru parçası mı?", W0, [
    ("dogru", "AB doğrusu", "iki yönde de sonsuza gider, uzunluğu ölçülmez", arr(180, 34, 16, 34, BLU, 4) + arr(16, 34, 180, 34, BLU, 4) + D(62, 34) + D(134, 34) + T(62, 16, "A", 16) + T(134, 16, "B", 16), 98, 56),
    ("isin", "[CD ışını", "C noktasında başlar, D yönünde sonsuza gider", arr(214, 34, 346, 34, GR, 4) + D(214, 34, 6) + D(292, 34) + T(214, 16, "C", 16) + T(292, 16, "D", 16), 280, 56),
    ("parca", "[EF] doğru parçası", "iki ucu da belli, uzunluğu |EF| ile gösterilir", L(28, 114, 148, 114, OR, 5) + D(28, 114, 6) + D(148, 114, 6) + T(28, 96, "E", 16) + T(148, 96, "F", 16), 88, 136),
    ("dik", "dik doğrular", "dik açıyla kesişir: ⊥", L(214, 120, 346, 120, RD, 4) + L(280, 80, 280, 164, RD, 4) + P("M280 108H292V120", "none", 2.4), 318, 148),
    ("par", "paralel doğrular", "hiç kesişmez: //", L(24, 180, 156, 164, PU, 4) + L(24, 208, 156, 192, PU, 4), 92, 224),
    ("nokta", "K noktası", "yalnız yer bildirir, büyüklüğü yoktur", D(280, 202, 7) + T(300, 200, "K", 17), 280, 224)])
# ---- 5, 12: çember
PIC["tr_cember"] = ("Çemberin elemanları", W0 + E(176, 122, 92, 92, PALE, 3.4), [
    ("mer", "merkez O", "çemberin her noktasına eşit uzaklıkta", D(176, 122, 6), 176, 140), ("yari", "yarıçap", "merkezden çembere: r", L(176, 122, 241, 57, RD, 5), 218, 98),
    ("cap", "çap", "merkezden geçen kiriş, 2r uzunluğunda", L(84, 122, 268, 122, BLU, 5) + D(176, 122, 6), 118, 108), ("kiris", "kiriş", "çemberin iki noktasını birleştirir", L(104, 179, 236, 192, GR, 5), 172, 174),
    ("teg", "teğet", "çembere tek noktada değer, yarıçapa diktir", L(300, 18, 300, 18, K, 0) + L(191, 7, 291, 107, OR, 5) + D(241, 57, 6, OR), 306, 86), ("yay", "yay", "çemberin bir parçası", P("M90.200 88A92 92 0 0 1 144.500 35.500", "none", 7, PU), 86, 42)])
# ---- 6, 11: dörtgenler
def _d(d, c, g=()): return P(d, c, 2.8) + "".join(dash(*q) for q in g)
PIC["tr_dortgen"] = ("Dörtgen ailesi", W0, [
    ("yam", "yamuk", "en az bir çift paralel kenar", _d("M18 98H118L94 34H48Z", YE), 68, 116), ("par", "paralelkenar", "köşegenler birbirini ortalar", _d("M138 98H222L246 34H162Z", G2, [(138, 98, 246, 34), (222, 98, 162, 34)]), 190, 116),
    ("esk", "eşkenar dörtgen", "4 kenar eşit, köşegenler dik kesişir", _d("M304 16L340 64L304 112L268 64Z", P2, [(304, 16, 304, 112), (268, 64, 340, 64)]), 304, 124),
    ("dik", "dikdörtgen", "4 dik açı, köşegenler eşit", _d("M22 152H132V212H22Z", B2, [(22, 152, 132, 212), (132, 152, 22, 212)]), 77, 228), ("kare", "kare", "hem dikdörtgen hem eşkenar dörtgen", _d("M162 146H230V214H162Z", R2, [(162, 146, 230, 214), (230, 146, 162, 214)]), 196, 228),
    ("del", "deltoid", "iki çift ardışık kenar eşit, paralel kenar yok", _d("M304 142L330 168L304 218L278 168Z", O2, [(304, 142, 304, 218)]), 304, 230)])
# ---- 6: alan birimleri
PIC["tr_metrekare"] = ("1 metrekarenin içi", W0 + R(24, 16, 200, 200, "#fdf6e6", 3) + "".join(L(24 + i * 20, 16, 24 + i * 20, 216, "#d9c9a4", 1.2) + L(24, 16 + i * 20, 224, 16 + i * 20, "#d9c9a4", 1.2) for i in range(1, 10)), [
    ("m2", "1 m²", "kenarı 1 m olan kare", R(24, 16, 200, 200, "none", 5, 0, BLU), 124, 228), ("sira", "10 dm²", "bir sıra: 10 kare", R(24, 16, 200, 20, YE, 2), 124, 26), ("dm2", "1 dm²", "kenarı 1 dm; 100 tanesi 1 m² eder", R(104, 116, 20, 20, RD, 2), 114, 150),
    ("cm2", "1 cm²", "kenarı 1 cm; 100 tanesi 1 dm² eder", R(262, 40, 60, 60, "#f7d3cb", 2.4) + "".join(L(262 + i * 6, 40, 262 + i * 6, 100, "#d9a094", .8) + L(262, 40 + i * 6, 322, 40 + i * 6, "#d9a094", .8) for i in range(1, 10)) + R(286, 64, 6, 6, RD, 1), 292, 116),
    ("ha", "1 hektar", "100 m × 100 m = 10.000 m²: büyük bir tarla", P("M246 196L276 154H346L340 196Z", "#cfe3a3", 2.4) + "".join(L(256 + i * 18, 194, 282 + i * 13, 156, GR, 2) for i in range(5)), 294, 214)])
# ---- 6, 12: merkez açı ve yay
_x = lambda a, r=92: "%.1f %.1f" % (170 + r * cos(a * pi / 180), 124 - r * sin(a * pi / 180))
PIC["tr_yay"] = ("90° merkez açı ve gördüğü yay", W0 + E(170, 124, 92, 92, PALE, 3), [
    ("aci", "merkez açı 90°", "köşesi merkezde: tam turun 1/4 kadarı", P("M170 124L%sA34 34 0 0 0 %sZ" % (_x(20, 34), _x(110, 34)), YE, 2.4), 190, 68), ("yay", "yay", "çemberin 1/4 kadarı uzunluğunda", P("M%sA92 92 0 0 0 %s" % (_x(20), _x(110)), "none", 8, RD), 260, 40),
    ("kol", "yarıçaplar", "açının kolları", P("M%sL170 124L%s" % (_x(20), _x(110)), "none", 4.6, BLU), 236, 122), ("mer", "merkez O", "360° açı burada toplanır", D(170, 124, 6), 170, 144), ("buyuk", "büyük yay 270°", "geri kalan: 360° − 90°", P("M%sA92 92 0 1 0 %s" % (_x(110), _x(20)), "none", 6, GR), 86, 196)])
# ---- 7: orta dikme ve açıortay
PIC["tr_dikme"] = ("Orta dikme ve açıortay", W0 + T(20, 132, "A", 16) + T(160, 132, "B", 16) + T(196, 212, "O", 16), [
    ("ab", "[AB]", "ikiye bölünen doğru parçası", L(24, 112, 156, 112, K, 4) + D(24, 112) + D(156, 112), 52, 132), ("od", "orta dikme", "orta noktadan geçer, [AB] ile 90° yapar", L(90, 18, 90, 212, RD, 4) + P("M90 100H102V112", "none", 2.2), 90, 226),
    ("p", "P noktası", "A ve B noktalarına eşit uzaklıkta", dash(24, 112, 90, 48, BLU, 3) + dash(156, 112, 90, 48, BLU, 3) + D(90, 48, 7, BLU), 130, 40), ("aci", "AOB açısı", "ortadan bölünen açı", P("M212 206L340 178M212 206L276 64", "none", 4) + P("M264 194.600A53 53 0 0 0 234 157.500", "none", 2.6, OR), 320, 200),
    ("ort", "açıortay", "açıyı iki eş açıya böler", arr(212, 206, 330, 108, GR, 4), 330, 92)])
# ---- 7, 10: yardımcı elemanlar
PIC["tr_yardimci"] = ("Aynı köşeden üç doğru parçası", W0 + P("M110 26L330 196H40Z", PALE, 3) + T(110, 12, "A", 16) + T(26, 204, "B", 16) + T(344, 204, "C", 16), [
    ("yuk", "yükseklik", "karşı kenara dik iner", L(110, 26, 110, 196, RD, 4.4) + P("M110 184H122V196", "none", 2.2), 92, 128), ("acio", "açıortay", "A açısını iki eş açıya böler", L(110, 26, 152.500, 196, GR, 4.4), 122, 214),
    ("ken", "kenarortay", "karşı kenarın orta noktasına gider", L(110, 26, 185, 196, BLU, 4.4), 178, 128), ("orta", "orta nokta D", "|BD| = |DC|", D(185, 196, 7, BLU), 216, 214), ("bc", "[BC] kenarı", "A köşesinin karşısında", L(196, 196, 326, 196, K, 6), 276, 180)])
# ---- 7: görünümler
def _cube(x, y, f, s=34): h = s * .45; return P("M%s %sh%sv%sh-%sZ" % (x, y, s, s, s), f, 2.2) + P("M%s %sl%s-%sh%sl-%s %sZ" % (x, y, h, h, s, h, h), "#fff", 2.2) + P("M%s %sl%s-%sv%sl-%s %sZ" % (x + s, y, h, h, s, h, h), "#d8dee2", 2.2)
def _sq(x, y, c, f, s=22): return "".join(R(x + i * s, y + j * s, s, s, f, 2.2) for i, j in c)
PIC["tr_gorunum"] = ("Dört küplük yapı", W0 + _cube(76, 66, YE) + _cube(42, 100, YE) + _cube(76, 100, YE) + _cube(110, 100, YE) + arr(86, 176, 86, 142, RD, 4), [
    ("on", "önden görünüm", "ortadaki sütun 2 kare yüksek", _sq(236, 34, ((0, 1), (1, 0), (1, 1), (2, 1)), R2), 269, 20), ("sag", "sağdan görünüm", "tek sütun, 2 kare yüksek", _sq(258, 106, ((0, 0), (0, 1)), B2), 270, 92),
    ("ust", "üstten görünüm", "yan yana 3 kare, yükseklik görünmez", _sq(236, 190, ((0, 0), (1, 0), (2, 0)), G2), 269, 176), ("yon", "ön taraf", "ok, önden bakışı gösterir", T(86, 192, "ön", 17, RD), 86, 212),
    ("kule", "2 küplük kule", "üstten bakınca tek kare görünür", R(76, 66, 34, 68, "none", 3.4, 0, PU), 60, 48)])
# ---- 7: hacim
PIC["tr_litre"] = ("1 dm³ = 1 L", W0 + "".join(L(30 + i * 13, 86, 30 + i * 13, 216, "#9fc3dd", 1) + L(30, 86 + i * 13, 160, 86 + i * 13, "#9fc3dd", 1) for i in range(1, 10)), [
    ("dm3", "1 dm³", "kenarları 10 cm olan küp", P("M30 86L74 48H204V178L160 216H30Z", "none", 3) + P("M30 86H160V216M160 86L204 48", "none", 3), 116, 32), ("cm3", "1 cm³", "1000 tanesi 1 dm³ eder", R(30, 203, 13, 13, RD, 2), 58, 228),
    ("litre", "1 L süt", "1 dm³ küpü tam doldurur", P("M246 96V84L262 66H300L316 84V214H246Z", "#fff", 2.8) + P("M246 96H316M262 66L281 84L300 66", "none", 2.2) + T(281, 144, "SÜT", 19) + T(281, 170, "1 L", 18, BLU), 281, 50),
    ("sira", "10 cm³", "bir sıra küp", R(30, 86, 130, 13, YE, 1.8), 96, 112)])
# ---- 8: açı kenar
PIC["tr_kenar"] = ("Hangi açı, hangi kenarın karşısında?", W0 + P("M44 196H332L118 40Z", PALE, 3) + T(118, 22, "A", 17) + T(28, 206, "B", 17) + T(346, 206, "C", 17), [
    ("a", "a kenarı: en uzun", "en büyük açının, A açısının karşısında", L(44, 196, 332, 196, RD, 6), 188, 216), ("A", "A açısı: en büyük", "karşısında en uzun kenar var", P("M106.500 64.300A27 27 0 0 0 139.800 55.900L118 40Z", RD, 2), 158, 50),
    ("c", "c kenarı: en kısa", "en küçük açının, C açısının karşısında", L(44, 196, 118, 40, BLU, 6), 66, 116), ("C", "C açısı: en küçük", "karşısında en kısa kenar var", P("M286 196A46 46 0 0 1 294.800 168.900L332 196Z", BLU, 2), 266, 180), ("b", "b kenarı", "B açısının karşısında", L(118, 40, 332, 196, GR, 6), 244, 112)])
# ---- 8: eşlik
PIC["tr_eslik"] = ("ABC ≅ DEF", W0 + P("M26 178L80 54L158 178Z", PALE, 3) + P("M334 178L280 54L202 178Z", "#fdf6e6", 3) + "".join(T(x, y, t, 17) for x, y, t in ((80, 38, "A"), (14, 190, "B"), (170, 190, "C"), (280, 38, "D"), (346, 190, "E"), (190, 190, "F"))), [
    ("ab", "[AB] ile [DE]", "eşleşen kenarlar: tek çizgi", L(26, 178, 80, 54, RD, 5) + L(334, 178, 280, 54, RD, 5) + L(45, 112, 61, 120, K, 3) + L(315, 112, 299, 120, K, 3), 50, 90), ("bc", "[BC] ile [EF]", "eşleşen kenarlar: çift çizgi", L(26, 178, 158, 178, BLU, 5) + L(202, 178, 334, 178, BLU, 5) + "".join(L(x, 170, x, 186, K, 3) for x in (88, 96, 264, 272)), 92, 204),
    ("b", "B ile E açısı", "eşit iki kenarın arasında: KAK", P("M26 178H54A28 28 0 0 0 37.200 152.300Z", YE, 2.4) + P("M334 178H306A28 28 0 0 1 322.800 152.300Z", YE, 2.4), 72, 160), ("ac", "[AC] ile [DF]", "eşlikten sonra bunun da eşit olduğu anlaşılır", L(80, 54, 158, 178, GR, 5) + L(280, 54, 202, 178, GR, 5), 136, 106)])
# ---- 9: Öklid
PIC["tr_oklid"] = ("Dik üçgende yükseklik", W0 + P("M36 190H324L140 57Z", PALE, 3) + T(140, 40, "A", 17) + T(22, 200, "B", 17) + T(338, 200, "C", 17) + T(140, 208, "H", 16) + P("M130.300 69.300L142.900 79L152.700 66.400", "none", 2.2), [
    ("h", "h yüksekliği", "h² = p · k", L(140, 57, 140, 190, RD, 5) + P("M140 178H152V190", "none", 2.2), 158, 130), ("p", "p parçası", "[BH]: c kenarına komşu", L(36, 190, 134, 190, BLU, 6), 84, 208), ("k", "k parçası", "[HC]: b kenarına komşu", L(146, 190, 324, 190, GR, 6), 236, 208),
    ("c", "c dik kenarı", "c² = p · (p + k)", L(36, 190, 140, 57, OR, 5), 66, 112), ("b", "b dik kenarı", "b² = k · (p + k)", L(140, 57, 324, 190, PU, 5), 250, 112)])
# ---- 10: trigonometrik oranlar
PIC["tr_trig"] = ("α açısına göre kenarlar", W0 + P("M46 196H306V56Z", PALE, 3) + P("M290 196V180H306", "none", 2.4) + T(30, 204, "A", 17) + T(322, 204, "C", 17) + T(322, 48, "B", 17), [
    ("al", "α açısı", "kenarların adı bu açıya göre konur", P("M46 196H102A56 56 0 0 0 95.300 169.400Z", YE, 2.4), 122, 180), ("hip", "hipotenüs", "dik açının karşısında, en uzun", L(46, 196, 306, 56, RD, 7), 146, 106), ("kar", "karşı dik kenar", "sin α = karşı ÷ hipotenüs", L(306, 56, 306, 196, BLU, 7), 262, 142),
    ("kom", "komşu dik kenar", "cos α = komşu ÷ hipotenüs", L(46, 196, 306, 196, GR, 7), 190, 216)])
# ---- 10: sinüs ve kosinüs teoremi
PIC["tr_abc"] = ("ABC üçgeni ve çevrel çemberi", W0 + E(176, 124, 100, 100, "#f7faf8", 2.6, "#8a948d") + P("M95.100 182.800L145.100 28.900L276 124Z", PALE, 3) + T(80, 194, "A", 17) + T(138, 14, "C", 17) + T(292, 124, "B", 17), [
    ("a", "a kenarı", "A açısının karşısında", L(145.1, 28.9, 276, 124, RD, 6), 226, 62), ("b", "b kenarı", "B açısının karşısında", L(95.1, 182.8, 145.1, 28.9, BLU, 6), 98, 104), ("c", "c kenarı", "C açısının karşısında", L(95.1, 182.8, 276, 124, GR, 6), 200, 170),
    ("A", "A açısı", "b ile c arasında: a² = b² + c² − 2bc · cos A", P("M95.100 182.800L105.300 151.400A33 33 0 0 1 126.500 172.600Z", YE, 2.4), 140, 146), ("r", "yarıçap R", "a ÷ sin A = 2R", dash(176, 124, 206.9, 219.1, PU, 4) + D(176, 124, 5, PU), 218, 200)])
# ---- 10: fonksiyon
_a = (54, 98, 142, 186)
PIC["tr_fonk"] = ("f, x değerini x² ile eşler", W0 + E(96, 120, 46, 100, PALE, 3) + E(264, 120, 46, 100, "#fdf3dd", 3) + T(96, 10, "A", 16) + T(264, 10, "B", 16), [
    ("tan", "tanım kümesi A", "her elemandan tam bir ok çıkar", "".join(T(90, y, v, 18) for y, v in zip(_a, ("−3", "−1", "1", "2"))), 90, 214), ("gor", "görüntü kümesi {1, 4, 9}", "ok gelen elemanlar", "".join(T(270, y, v, 18) for y, v in zip(_a[:3], ("9", "1", "4"))), 268, 226),
    ("iki", "1 sayısına gelen iki ok", "fonksiyondur ama bire bir değildir", arr(106, 98, 250, 96, BLU, 3) + arr(106, 142, 250, 104, BLU, 3), 180, 84), ("dig", "öbür oklar", "f(−3) = 9, f(2) = 4", arr(106, 54, 250, 54, GR, 3) + arr(106, 186, 250, 146, GR, 3), 180, 178),
    ("bos", "7: ok gelmiyor", "B içinde olabilir ama görüntü değildir", E(270, 186, 16, 15, R2, 2) + T(270, 186, "7", 18), 186, 206)])
# ---- 10: ağaç
_q = [(262, 24), (262, 60), (262, 96), (262, 144), (262, 180), (262, 216)]; _l = ("çay", "süt", "ayran")
PIC["tr_agac"] = ("Bir yiyecek ve bir içecek", W0 + "".join(L(182, (60, 180)[i // 3], 228, y, "#8a948d", 2.4) + (T(x, y, _l[i % 3], 15) if i != 5 else "") for i, (x, y) in enumerate(_q) if i != 5), [
    ("bas", "başlangıç", "daha hiçbir şey seçilmedi", L(30, 120, 98, 60, K, 2.4) + L(30, 120, 98, 180, K, 2.4) + D(26, 120, 8, RD), 44, 146), ("bir", "1. seçim: 2 yol", "simit ya da poğaça", "".join(R(98, y - 15, 84, 30, c, 2.4, 8) + T(140, y, t, 16) for y, c, t in ((60, O2, "simit"), (180, G2, "poğaça"))), 140, 32),
    ("dal", "bir dal", "poğaça ile ayran: tek bir seçim", L(182, 180, 228, 216, RD, 6) + T(262, 216, "ayran", 15), 186, 222), ("uc", "dalların uçları", "2 · 3 = 6 farklı kahvaltı", R(304, 12, 26, 216, "none", 2.6, 8, BLU) + T(317, 120, "6", 18, BLU), 290, 120)])
# ---- 12: limit
_X = lambda x: 60 + x * 56; _Y = lambda y: 200 - y * 32
PIC["tr_limit"] = ("x = 2 noktasında f", W0 + arr(20, 200, 346, 200, K, 2.4) + arr(60, 232, 60, 10, K, 2.4) + "".join(T(_X(i), 216, i, 13) for i in (1, 2, 3, 4)) + "".join(T(44, _Y(i), i, 13) for i in (1, 2, 3, 4, 5)) + T(352, 214, "x", 14), [
    ("sol", "soldan limit: 2", "x, 2 sayısına soldan yaklaşırken", L(_X(-.4), _Y(.8), _X(2), _Y(2), BLU, 5), 96, 148), ("sag", "sağdan limit: 4", "x, 2 sayısına sağdan yaklaşırken", L(_X(2), _Y(4), _X(4.4), _Y(5.2), GR, 5), 266, 74),
    ("bos", "boş nokta (2, 4)", "grafik bu noktaya yaklaşır ama uğramaz", E(_X(2), _Y(4), 7, 7, "#fff", 3), 136, 62), ("dolu", "dolu nokta (2, 2)", "f(2) = 2", D(_X(2), _Y(2), 7, RD), 218, 146), ("fark", "aradaki sıçrama", "iki limit eşit değil: x = 2 için limit yok", dash(_X(2), _Y(2.3), _X(2), _Y(3.7), OR, 4), 216, 106)])
