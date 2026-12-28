# -*- coding: utf-8 -*-
"""Pictures for maths in Vietnam (units without a number figure): a Tet tray as flat shapes, a study corner (box, cube, above, below), a ruler in cm, weighing and pouring, a road with a km stone,
a broken line, cylinders and balls, the circle, square units, lines and quadrilaterals, a cement tile, points and rays, the family of tu giac, a regular pyramid, a right triangle,
a circle with a tangent, sectors, solids of revolution, a parabola, the triangle ABC, a counting tree, a histogram, S.ABCD (parallel, perpendicular), a box with vectors, Oxyz."""
from math import sin, cos, pi
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU, WO = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d", "#7c5cc4", "#8a5a32"
B2, G2, O2, R2, P2, PALE = "#a9cdec", "#9bcf9f", "#f7d9a8", "#f3b6a4", "#c9b1ea", "#eef5fb"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def D(x, y, r=5, c=K): return E(x, y, r, r, c, 0)
def poly(x, y, r, n, c, a=0, w=2.6): return P("M" + "L".join("%.1f %.1f" % (x + r * sin(2 * pi * i / n + a), y - r * cos(2 * pi * i / n + a)) for i in range(n)) + "Z", c, w)
def dash(x1, y1, x2, y2, c="#8a948d", w=2): return L(x1, y1, x2, y2, c, w, "6 5")
# ---- lớp 1: hình phẳng
PIC["vn_mam"] = ("Hình gì trong ngày Tết?", R(0, 0, 360, 240, "#fbeee0", 0) + E(180, 124, 172, 112, "#d9a066", 3, WO) + E(180, 124, 158, 100, "#f6dcb8", 1.6, WO), [
    ("vuong", "bánh chưng: hình vuông", "4 cạnh dài bằng nhau", R(64, 52, 72, 72, "#7fae5a", 2.6, 3) + P("M88 52V124M112 52V124M64 76H136M64 100H136", "none", 3, "#e9dcb0"), 100, 138),
    ("tron", "bánh đa: hình tròn", "không có cạnh, không có góc", E(234, 78, 40, 40, "#fbe9c2", 2.6) + "".join(D(x, y, 2, "#b98a4a") for x, y in ((214, 66), (226, 88), (238, 62), (250, 84), (232, 104), (218, 92), (256, 66))), 292, 78),
    ("cn", "bao lì xì: hình chữ nhật", "2 cạnh dài và 2 cạnh ngắn", R(84, 148, 40, 66, RD, 2.6, 3) + P("M84 164L104 178L124 164", "none", 2, YE) + E(104, 196, 8, 8, YE, 1.4), 150, 196),
    ("tg", "nón lá: hình tam giác", "nhìn từ bên cạnh thấy 3 cạnh", P("M216 140L268 204H164Z", "#f2e3b3", 2.6) + P("M200 160H232M186 177H246M174 192H258", "none", 1.4, "#b99a5a"), 216, 218)])
# ---- lớp 1: khối và vị trí
def meo(x, y, c="#f0a860", s=1): return "<g transform='translate(%s %s) scale(%s)'>" % (x, y, s) + E(0, 8, 17, 13, c, 2) + E(0, -10, 12, 11, c, 2) + P("M-11 -14L-10 -26L-2 -20ZM11 -14L10 -26L2 -20Z", c, 1.8) + D(-4, -11, 1.8) + D(4, -11, 1.8) + P("M-3 -5Q0 -2 3 -5M17 10Q30 8 26 -6", "none", 1.8) + "</g>"
PIC["vn_ban"] = ("Góc học tập của Mai", R(0, 0, 360, 186, "#e9f2f8", 0) + R(0, 186, 360, 54, "#d9b88a", 0) + R(92, 118, 190, 12, WO, 2.4) + L(106, 130, 106, 206, WO, 7) + L(268, 130, 268, 206, WO, 7), [
    ("hop", "khối hộp chữ nhật", "hộp sữa: các mặt phẳng, có mặt dài hơn", P("M112 74L124 62H164V106L152 118H112Z", B2, 2.4) + P("M112 74H152V118M152 74L164 62", "none", 2.2) + T(132, 98, "SỮA", 13), 134, 48),
    ("lap", "khối lập phương", "khối ru-bích: 6 mặt đều là hình vuông", P("M190 84L202 72H236V106L224 118H190Z", O2, 2.4) + P("M190 84H224V118M224 84L236 72M201 84V118M212 84V118M190 95H224M190 106H224", "none", 1.8), 214, 58),
    ("tren", "sách ở trên bàn", "nằm trên mặt bàn, cao hơn gầm bàn", R(242, 100, 34, 8, RD, 1.8, 2) + R(244, 109, 34, 8, G2, 1.8, 2), 300, 98),
    ("duoi", "mèo ở dưới bàn", "ngồi giữa các chân bàn", meo(182, 186), 218, 152),
    ("trai", "cặp ở bên trái bàn", "em nhìn vào tranh, bên tay trái của em", R(24, 152, 50, 46, BLU, 2.4, 8) + P("M38 152Q38 138 49 138Q60 138 60 152", "none", 3) + R(34, 172, 30, 14, "#fff", 1.6, 3), 48, 216),
    ("phai", "ghế ở bên phải bàn", "bên tay phải của em", R(296, 160, 44, 9, WO, 2.2) + L(302, 169, 302, 210, WO, 5) + L(334, 114, 334, 210, WO, 5) + R(324, 114, 14, 40, "#c99a62", 2.2), 318, 224)])
# ---- lớp 1: thước xăng-ti-mét
_sx = 34
def _t(y): return R(20, y, 320, 34, "#fdf0c8", 2.4, 3) + "".join(L(30 + i * _sx / 2, y, 30 + i * _sx / 2, y + (12 if i % 2 == 0 else 7), K, 1.8 if i % 2 == 0 else 1.2) + (T(30 + i * _sx / 2, y + 24, i // 2, 12) if i % 2 == 0 else "") for i in range(19))
PIC["vn_thuoc"] = ("Đo bằng thước có vạch xăng-ti-mét", W0 + _t(72) + _t(186), [
    ("v0", "vạch số 0", "đặt một đầu của vật đúng ở đây", L(30, 40, 30, 74, RD, 4) + D(30, 40, 6, RD), 52, 32), ("but", "bút chì dài 5 cm", "đầu trái ở vạch 0, đầu phải ở vạch 5", P("M30 52H176L200 60L176 68H30Z", YE, 2.2) + P("M176 52V68M36 52V68", "none", 1.8), 116, 40),
    ("cm", "1 cm", "khoảng giữa hai vạch số liền nhau", R(30 + 6 * _sx, 74, _sx, 12, "#f59d5e", 1.6), 262, 58), ("sai", "cách đo sai", "đầu trái ở vạch 1, không đọc luôn số 5 được", P("M64 166H188L200 174L188 182H64Z", R2, 2.2), 132, 154), ("tay", "viên phấn dài 2 cm", "từ vạch 6 đến vạch 8: 8 − 6 = 2", R(30 + 6 * _sx, 166, 2 * _sx, 16, "#fff", 2.2, 4), 268, 154)])
# ---- lớp 2: ki-lô-gam và lít
def chai(x, y, w, h, c, f): return R(x, y + h - f, w, f, c, 0) + P("M%s %sV%sH%sV%sL%s %sV%sH%sV%sZ" % (x, y + 14, y + h, x + w, y + 14, x + w * .7, y + 5, y - 6, x + w * .3, y + 5), "none", 2.6)
PIC["vn_cho"] = ("Ở hàng gạo của cô Tư", R(0, 0, 360, 240, "#fdf6e8", 0) + R(0, 208, 360, 32, "#dcc49a", 0), [
    ("nang", "bên nặng hơn", "đĩa cân hạ xuống", L(96, 72, 96, 196, WO, 6) + P("M72 206H120L108 192H84Z", WO, 2) + L(36, 88, 156, 56, WO, 5) + P("M36 88L16 128H56Z", "none", 1.8) + P("M10 128H62Q58 146 36 146Q14 146 10 128Z", G2, 2.2) + E(36, 114, 18, 14, "#8fb84a", 2.2) + P("M36 100Q34 94 40 92", "none", 2, WO), 40, 164),
    ("nhe", "bên nhẹ hơn", "đĩa cân nâng lên", P("M156 56L136 96H176Z", "none", 1.8) + P("M130 96H182Q178 114 156 114Q134 114 130 96Z", O2, 2.2) + E(156, 88, 9, 8, RD, 2), 156, 36),
    ("kg", "quả cân 1 kg", "1 kg đọc là một ki-lô-gam", P("M132 206L138 180H166L172 206Z", "#9aa7ad", 2.4) + R(145, 168, 14, 12, "#9aa7ad", 2.2, 3) + T(152, 195, "1 kg", 12), 152, 156),
    ("tui", "túi gạo 5 kg", "nặng bằng 5 quả cân 1 kg", P("M196 206Q186 160 204 138H252Q270 160 260 206Z", "#fff", 2.6) + P("M204 138Q228 128 252 138", "none", 2) + T(228, 176, "GẠO", 14) + T(228, 194, "5 kg", 13), 228, 118),
    ("lit", "chai 1 l", "l đọc là lít, dùng để đo nước", chai(286, 146, 24, 60, B2, 40), 298, 124), ("can", "can 10 l", "rót đầy được 10 chai 1 l", P("M318 130H346V206H314V142Z", "#cfe8d8", 2.6) + P("M322 142H340", "none", 5, GR) + T(331, 176, "10 l", 13), 328, 112)])
# ---- lớp 2: mét, ki-lô-mét
PIC["vn_duong"] = ("Trên đường về quê", R(0, 0, 360, 150, "#dff0fa", 0) + R(0, 150, 360, 90, "#b9d98f", 0) + P("M0 236L150 150H210L360 236Z", "#8c9599", 0) + P("M180 232V214M180 204V190M180 182V172M180 165V158", "none", 4, "#fff"), [
    ("km", "cột cây số", "hai cột liền nhau cách nhau 1 km = 1000 m", P("M24 214V170Q24 152 46 152Q68 152 68 170V214Z", "#fff", 2.6) + P("M24 176V170Q24 152 46 152Q68 152 68 170V176Z", RD, 2.4) + T(46, 196, "7 km", 14), 46, 228),
    ("nha", "cửa nhà cao 2 m", "m là mét, 1 m = 10 dm = 100 cm", P("M248 92L300 54L352 92Z", "#c86a4a", 2.6) + R(258, 92, 84, 56, "#fbe9c2", 2.4) + R(288, 104, 24, 44, WO, 2.4), 300, 40),
    ("cay", "cây dừa cao khoảng 10 m", "gấp 5 lần chiều cao cái cửa", P("M96 150Q104 90 96 44H102Q112 92 104 150Z", WO, 2) + P("M99 44Q78 28 62 46M99 44Q86 18 66 22M99 44Q112 18 132 26M99 44Q122 30 136 50M99 44Q100 22 98 12", "none", 6, GR), 150, 76),
    ("gang", "gang tay dài khoảng 1 dm", "1 dm = 10 cm", P("M270 214Q278 190 288 200L292 184L299 198L306 182L311 198L320 186L321 202Q332 200 344 214Q306 228 270 214Z", "#e4b88c", 2.2), 306, 170)])
# ---- lớp 2: đường gấp khúc
PIC["vn_gapkhuc"] = ("Bản đồ đi học của Nam", R(0, 0, 360, 240, "#f7faf3", 0) + T(28, 62, "A", 16) + T(98, 150, "B", 16) + T(170, 36, "C", 16) + T(214, 132, "D", 16) + T(300, 204, "E", 16), [
    ("gk", "đường gấp khúc ABCD", "gồm 3 đoạn thẳng AB, BC, CD nối tiếp nhau", P("M40 72L100 130L166 50L214 112", "none", 6, RD), 160, 112), ("dt", "đoạn thẳng", "thẳng và có hai đầu", L(24, 206, 130, 206, BLU, 6) + D(24, 206, 6) + D(130, 206, 6), 76, 190),
    ("dth", "đường thẳng", "kéo dài mãi về hai phía", L(4, 226, 170, 226, GR, 4), 214, 228), ("cong", "đường cong", "không thẳng, không có góc nhọn nào", P("M236 34Q262 8 286 34T344 34", "none", 6, PU), 290, 62),
    ("diem", "điểm E", "một chấm nhỏ, đặt tên bằng chữ in hoa", D(300, 184, 8, OR), 324, 172), ("tu", "hình tứ giác", "4 cạnh khép kín", P("M250 84L334 92L322 148L262 142Z", O2, 3), 292, 118)])
# ---- lớp 2: khối trụ, khối cầu
PIC["vn_tru2"] = ("Khối trụ hay khối cầu?", R(0, 0, 360, 240, "#fdf6ea", 0) + R(8, 196, 344, 14, WO, 2.4), [
    ("trong", "cái trống", "gần giống khối trụ: hai mặt trống là hình tròn", P("M20 108Q12 152 24 190Q58 206 92 190Q104 152 96 108Z", RD, 2.6) + E(58, 108, 38, 12, "#fbe9c2", 2.6) + P("M18 146Q58 164 98 146", "none", 3, YE), 58, 82),
    ("lon", "hộp sữa đặc: khối trụ", "có 2 mặt tròn bằng nhau, xếp chồng được", P("M116 128V188Q140 202 164 188V128Z", B2, 2.4) + E(140, 128, 24, 8, "#e8f3fb", 2.4) + R(117, 146, 46, 22, "#fff", 0) + T(140, 158, "SỮA", 12), 140, 106),
    ("bong", "quả bóng: khối cầu", "không có mặt phẳng nào, lăn được mọi phía", E(212, 164, 31, 31, "#fff", 2.6) + poly(212, 164, 12, 5, K, 0, 1) + P("M212 152V134M223 160L241 154M219 174L230 190M205 174L194 190M201 160L183 154", "none", 1.8), 212, 120),
    ("bi", "viên bi: khối cầu", "nhỏ nhưng vẫn là khối cầu", E(268, 184, 11, 11, GR, 2.2) + P("M260 180Q268 190 276 180", "none", 1.6, "#fff"), 268, 160), ("hop", "bao diêm: khối hộp chữ nhật", "các mặt đều phẳng nên không lăn", P("M296 168L308 156H348V184L336 196H296Z", O2, 2.4) + P("M296 168H336V196M336 168L348 156", "none", 2), 320, 142)])
# ---- lớp 3: hình tròn, trung điểm, góc vuông
PIC["vn_tron3"] = ("Hình tròn tâm O và đoạn thẳng AB", W0 + E(110, 118, 86, 86, PALE, 3), [
    ("o", "tâm O", "cách đều mọi điểm trên đường tròn", D(110, 118, 7, RD), 98, 136), ("r", "bán kính OM", "từ tâm đến đường tròn", L(110, 118, 171, 57, BLU, 6), 128, 74), ("d", "đường kính", "đi qua tâm, dài gấp đôi bán kính", L(24, 118, 196, 118, GR, 5), 60, 106),
    ("td", "trung điểm I", "ở giữa A và B, IA = IB", L(222, 52, 344, 52, K, 4) + D(222, 52, 5) + D(344, 52, 5) + D(283, 52, 8, OR) + T(222, 36, "A", 15) + T(344, 36, "B", 15) + P("M250 46V58M314 46V58", "none", 3, OR), 283, 76),
    ("vg", "góc vuông", "vừa khít góc của ê ke", P("M238 116V206H334", "none", 5) + P("M238 184H260V206", "none", 3, RD), 286, 172)])
# ---- lớp 4: đơn vị diện tích
PIC["vn_dvdt"] = ("Đơn vị nào hợp?", W0 + R(20, 20, 180, 180, "#f5f8ee", 3) + "".join(P("M%d 20V200M20 %dH200" % (20 + i * 18, 20 + i * 18), "none", .8, "#b8c7b0") for i in range(1, 10)), [
    ("m2", "tấm bìa 1 m²", "hình vuông cạnh 1 m (vẽ nhỏ lại)", P("M20 210V224H200V210", "none", 3, GR), 110, 224), ("dm2", "1 dm²", "cả tấm có 10 × 10 = 100 ô như thế", R(20, 20, 18, 18, RD, 2), 62, 32), ("hang", "một hàng 10 ô", "10 dm²", R(20, 92, 180, 18, YE, 1.6), 110, 82),
    ("dm", "hình vuông 1 dm²", "phóng to: cạnh 10 cm, có 100 ô 1 cm²", R(232, 28, 100, 100, B2, 2.6) + "".join(P("M%d 28V128M232 %dH332" % (232 + i * 10, 28 + i * 10), "none", .7, "#5d8fb8") for i in range(1, 10)), 282, 142), ("mm", "1 mm²", "bé bằng đầu bút chì, 1 cm² = 100 mm²", D(300, 190, 3, RD) + L(300, 190, 330, 214, "#8a948d", 1.6), 326, 224)])
# ---- lớp 4: song song, vuông góc, hình bình hành, hình thoi
PIC["vn_songsong"] = ("Nhìn các cặp cạnh", W0, [
    ("ss", "hai đường thẳng song song", "không bao giờ cắt nhau", L(16, 34, 150, 34, BLU, 5) + L(16, 64, 150, 64, BLU, 5), 84, 16), ("vg", "hai đường thẳng vuông góc", "cắt nhau tạo thành góc vuông", L(254, 12, 254, 98, RD, 5) + L(196, 60, 326, 60, RD, 5) + P("M254 46H268V60", "none", 2.6), 300, 84),
    ("bh", "hình bình hành", "hai cặp cạnh đối song song và bằng nhau", P("M20 200L54 128H160L126 200Z", G2, 3) + P("M88 122V134M70 194V206", "none", 3), 88, 220), ("thoi", "hình thoi", "4 cạnh bằng nhau", P("M264 116L324 162L264 208L204 162Z", P2, 3) + P("M238 142L232 132M290 142L296 132M238 182L232 192M290 182L296 192", "none", 3), 264, 226),
    ("cheo", "hai đường chéo hình thoi", "vuông góc với nhau", dash(264, 116, 264, 208, RD, 3) + dash(204, 162, 324, 162, RD, 3), 340, 148)])
# ---- lớp 6: gạch bông
PIC["vn_gachbong"] = ("Viên gạch bông hình lục giác đều", W0 + poly(130, 120, 104, 6, "#f2e3cf", pi / 6, 3) + T(130, 138, "O", 15), [
    ("tgd", "tam giác đều", "3 cạnh bằng nhau, 3 góc 60°; có 6 tam giác như thế", P("M130 120L78 30H182Z", YE, 2.6), 130, 62), ("cc", "đường chéo chính", "đi qua tâm O, dài gấp đôi cạnh", L(26, 120, 234, 120, RD, 5), 60, 108), ("cp", "đường chéo phụ", "không đi qua tâm; 6 đường này bằng nhau", L(182, 30, 182, 210, BLU, 4), 200, 156), ("canh", "cạnh", "6 cạnh bằng nhau", L(78, 210, 182, 210, GR, 6), 130, 226),
    ("vuong", "hình vuông", "4 cạnh bằng nhau, 4 góc vuông", R(270, 24, 62, 62, B2, 2.8), 301, 100), ("cn", "hình chữ nhật", "4 góc vuông, 2 đường chéo bằng nhau", R(256, 124, 90, 46, G2, 2.8), 301, 184)])
# ---- lớp 6: điểm, đường thẳng, tia
PIC["vn_tia"] = ("Đọc hình cho đúng", W0 + T(80, 40, "A", 16) + T(200, 40, "B", 16) + T(312, 40, "C", 16), [
    ("dt", "đường thẳng AB", "không giới hạn về hai phía", L(8, 56, 352, 56, BLU, 4), 24, 76), ("hang", "3 điểm thẳng hàng", "A, B, C cùng nằm trên một đường thẳng", D(80, 56, 7, RD) + D(200, 56, 7, RD) + D(312, 56, 7, RD), 200, 80),
    ("tia", "tia Ox", "bắt đầu từ gốc O, không giới hạn về phía x", D(40, 124, 6) + L(40, 124, 200, 124, GR, 5) + T(40, 106, "O", 16) + T(204, 108, "x", 16), 120, 142), ("doan", "đoạn thẳng MN", "có hai đầu mút M và N", L(236, 124, 336, 124, OR, 5) + D(236, 124, 6) + D(336, 124, 6) + T(236, 106, "M", 16) + T(336, 106, "N", 16), 286, 142),
    ("trung", "trung điểm I", "nằm giữa hai đầu mút và cách đều chúng", L(40, 196, 220, 196, K, 4) + D(130, 196, 8, PU) + P("M80 188V204M180 188V204", "none", 3, PU) + T(40, 178, "P", 16) + T(220, 178, "Q", 16), 130, 176), ("ngoai", "điểm D", "không thuộc đường thẳng PQ", D(300, 178, 7, RD) + T(320, 178, "D", 16), 300, 206)])
# ---- lớp 8: các tứ giác
PIC["vn_tugiac"] = ("Họ nhà tứ giác", W0, [
    ("tc", "hình thang cân", "hai đáy song song, hai góc kề một đáy bằng nhau", P("M20 104H132L106 34H46Z", YE, 3), 76, 76), ("bh", "hình bình hành", "các cạnh đối song song", P("M148 104H224L250 34H174Z", G2, 3), 200, 72), ("th", "hình thoi", "4 cạnh bằng nhau", P("M306 14L340 70L306 126L272 70Z", P2, 3), 306, 70),
    ("cn", "hình chữ nhật", "4 góc vuông", R(20, 150, 124, 62, B2, 3) + P("M20 164H34V150", "none", 2.2, RD), 84, 184), ("vu", "hình vuông", "vừa là hình chữ nhật vừa là hình thoi", R(174, 142, 74, 74, R2, 3) + P("M174 156H188V142", "none", 2.2, RD), 211, 182), ("tt", "tứ giác thường", "chỉ biết tổng 4 góc bằng 360°", P("M276 146L344 158L330 224L268 206Z", O2, 3), 306, 186)])
# ---- lớp 8: hình chóp tứ giác đều
PIC["vn_chop"] = ("Hình chóp tứ giác đều S.ABCD", W0 + P("M60 190L120 142H290L230 190Z", "#f6efe0", 0) + dash(60, 190, 120, 142) + dash(120, 142, 290, 142) + dash(175, 24, 120, 142) + P("M175 24L60 190H230L290 142Z", "none", 2.6) + T(46, 200, "A", 16) + T(238, 206, "B", 16) + T(304, 142, "C", 16) + T(108, 132, "D", 16), [
    ("s", "đỉnh S", "các mặt bên gặp nhau ở đây", D(175, 24, 7, RD), 196, 20), ("sb", "cạnh bên SB", "4 cạnh bên bằng nhau", L(175, 24, 230, 190, BLU, 6), 236, 104), ("cao", "đường cao SO", "vuông góc với mặt đáy, dùng để tính thể tích", L(175, 24, 175, 166, GR, 5) + D(175, 166, 5, GR), 154, 124),
    ("td", "trung đoạn SM", "vuông góc với cạnh đáy, dùng để tính diện tích xung quanh", L(175, 24, 145, 190, OR, 5) + D(145, 190, 5, OR), 116, 104), ("ab", "cạnh đáy AB", "đáy là hình vuông", L(60, 190, 230, 190, K, 7), 145, 212)])
# ---- lớp 9: tam giác vuông
PIC["vn_tgv"] = ("Tam giác ABC vuông tại A", W0 + P("M60 196H310L60 46Z", PALE, 3) + P("M60 178H78V196", "none", 2.4) + T(46, 208, "A", 17) + T(324, 208, "C", 17) + T(46, 40, "B", 17), [
    ("goc", "góc nhọn C", "góc đang xét, ký hiệu α", P("M310 196H262A48 48 0 0 1 268.800 171.300Z", YE, 2.4), 236, 180), ("huyen", "cạnh huyền BC", "đối diện góc vuông, dài nhất", L(60, 46, 310, 196, RD, 7), 212, 100), ("doi", "cạnh đối của góc C", "AB: không chạm vào đỉnh C", L(60, 46, 60, 196, BLU, 7), 96, 126), ("ke", "cạnh kề của góc C", "AC: cùng góc vuông tạo nên góc C", L(60, 196, 310, 196, GR, 7), 180, 218)])
# ---- lớp 9: đường tròn và đường thẳng
PIC["vn_tieptuyen"] = ("Đường tròn (O; R) và các đường thẳng", W0 + E(150, 130, 78, 78, PALE, 3) + D(150, 130, 5) + T(136, 142, "O", 16), [
    ("tt", "tiếp tuyến", "chỉ có 1 điểm chung, d = R", L(16, 52, 330, 52, RD, 5), 290, 36), ("tx", "tiếp điểm A", "OA vuông góc với tiếp tuyến", L(150, 130, 150, 52, K, 2.4) + D(150, 52, 7, RD), 150, 34), ("cat", "cát tuyến", "cắt đường tròn tại 2 điểm, d < R", L(30, 176, 290, 176, BLU, 5), 306, 162), ("day", "dây EF", "đoạn thẳng nối 2 điểm của đường tròn", L(86, 176, 214, 176, OR, 7), 150, 192),
    ("ngoai", "đường thẳng không giao nhau", "không có điểm chung, d > R", L(276, 70, 350, 220, GR, 5), 300, 226)])
# ---- lớp 9: hình quạt, vành khuyên
PIC["vn_quat"] = ("Cung, hình quạt và vành khuyên", W0 + E(104, 118, 86, 86, PALE, 2.8), [
    ("quat", "hình quạt tròn 90°", "S = πR² × 90 : 360", P("M104 118V32A86 86 0 0 1 190 118Z", YE, 2.6), 136, 84), ("cung", "cung tròn 90°", "l = 2πR × 90 : 360", P("M104 32A86 86 0 0 1 190 118", "none", 7, RD), 192, 44), ("r", "bán kính R", "từ tâm đến đường tròn", L(104, 118, 43, 179, BLU, 6), 88, 160),
    ("vk", "hình vành khuyên", "S = π(R² − r²): lấy hình lớn trừ hình nhỏ", E(284, 130, 62, 62, G2, 2.8) + E(284, 130, 34, 34, "#fff", 2.8), 284, 208), ("rn", "bán kính nhỏ r", "của đường tròn bên trong", L(284, 130, 318, 130, OR, 5) + D(284, 130, 4), 284, 116)])
# ---- lớp 9: trụ, nón, cầu
PIC["vn_non"] = ("Hình trụ, hình nón, hình cầu", W0 + P("M22 60V184Q66 210 110 184V60Z", PALE, 2.6) + P("M22 184Q66 160 110 184", "none", 2) + P("M134 184L184 44L234 184Q184 210 134 184Z", "#fbf3dc", 2.6) + E(300, 134, 50, 50, "#fdf0d8", 2.6) + P("M250 134Q300 158 350 134", "none", 2), [
    ("day", "đáy hình trụ", "hình tròn có diện tích πr²", E(66, 60, 44, 14, YE, 2.6), 66, 34), ("h", "chiều cao h", "khoảng cách giữa hai đáy", L(66, 60, 66, 190, RD, 6), 86, 128), ("l", "đường sinh l", "từ đỉnh đến đường tròn đáy; l² = h² + r²", L(184, 44, 234, 184, BLU, 6), 230, 100),
    ("hn", "chiều cao hình nón", "vuông góc với đáy, ngắn hơn đường sinh", L(184, 46, 184, 184, GR, 6), 168, 146), ("rn", "bán kính đáy r", "từ tâm đáy đến mép nón", L(184, 186, 234, 186, OR, 6), 206, 212), ("rc", "bán kính hình cầu R", "từ tâm đến mặt cầu", L(300, 134, 335, 99, PU, 6) + D(300, 134, 6), 300, 114)])
# ---- lớp 9: y = ax²
def _c(f, x0, x1, X, Y, n=40): return "M" + "L".join("%.1f %.1f" % (X(x0 + (x1 - x0) * i / n), Y(f(x0 + (x1 - x0) * i / n))) for i in range(n + 1))
_X = lambda x: 180 + x * 32; _Y = lambda y: 196 - y * 21
PIC["vn_parabol"] = ("Đồ thị y = x² và y = ½x²", W0 + "".join(P("M%d 16V226" % _X(i), "none", .8, "#d5e0da") for i in range(-5, 6)) + "".join(P("M20 %dH340" % _Y(i), "none", .8, "#d5e0da") for i in range(-1, 9)) + L(12, 196, 348, 196, K, 2.4) + T(344, 212, "x", 15) + T(194, 22, "y", 15) + "".join(T(_X(i), 210, str(i).replace("-", "−"), 11) for i in (-4, -2, 2, 4)), [
    ("dinh", "đỉnh O(0; 0)", "điểm thấp nhất khi a > 0", D(180, 196, 7, RD), 200, 224), ("truc", "trục đối xứng Oy", "hai nhánh là ảnh của nhau qua trục này", L(180, 8, 180, 230, PU, 5), 144, 24), ("hep", "đồ thị y = x²", "a lớn hơn nên hẹp hơn", P(_c(lambda x: x * x, -2.9, 2.9, _X, _Y), "none", 5, BLU), 246, 60), ("rong", "đồ thị y = ½x²", "a nhỏ hơn nên rộng hơn", P(_c(lambda x: x * x / 2, -4, 4, _X, _Y), "none", 5, GR), 300, 92),
    ("diem", "điểm (2; 4)", "thuộc y = x² vì 2² = 4", D(_X(2), _Y(4), 7, OR), 214, 112), ("dx", "điểm (−2; 4)", "đối xứng với (2; 4)", D(_X(-2), _Y(4), 7, OR), 90, 112)])
# ---- lớp 10: tam giác ABC
PIC["vn_tamgiac"] = ("Tam giác ABC và đường tròn ngoại tiếp", W0 + E(180, 122, 104, 104, "#f6faf6", 2) + P("M133 29L83 160L282 140Z", PALE, 3) + T(126, 16, "A", 17) + T(68, 172, "B", 17) + T(298, 146, "C", 17), [
    ("a", "cạnh a", "đối diện góc A", L(83, 160, 282, 140, RD, 7), 180, 172), ("b", "cạnh b", "đối diện góc B", L(133, 29, 282, 140, BLU, 7), 224, 74), ("c", "cạnh c", "đối diện góc C", L(133, 29, 83, 160, GR, 7), 92, 90),
    ("h", "đường cao hₐ", "S = ½ · a · hₐ", L(133, 29, 145.500, 153.700, OR, 5), 158, 112), ("r", "bán kính R", "a = 2R sin A", dash(180, 122, 253, 196, PU, 5) + D(180, 122, 6, PU), 228, 196)])
# ---- lớp 10: sơ đồ cây
_ps = [(140, 60), (140, 180)]; _q = [(250, 24), (250, 60), (250, 96), (250, 144), (250, 180), (250, 216)]; _l = ["trà đá", "nước mía", "sữa đậu"]
PIC["vn_cay"] = ("Bữa sáng: một món và một đồ uống", W0 + "".join(L(170, _ps[i // 3][1], x - 38, y, "#8a948d", 2.4) for i, (x, y) in enumerate(_q) if i != 4) + "".join(T(x, y, _l[i % 3], 13) for i, (x, y) in enumerate(_q) if i not in (3, 4)), [
    ("goc", "điểm bắt đầu", "chưa chọn gì", L(30, 120, 110, 60, K, 2.4) + L(30, 120, 110, 180, K, 2.4) + D(26, 120, 8, RD), 32, 146), ("m", "công đoạn 1: 2 cách", "phở hoặc bún chả", "".join(R(x - 32, y - 14, 64, 28, O2, 2, 6) + T(x, y, t, 13) for (x, y), t in zip(_ps, ("phở", "bún chả"))), 110, 34),
    ("nh", "một nhánh trọn vẹn", "bún chả và nước mía: một cách chọn", L(172, 180, 212, 180, GR, 6) + T(250, 180, "nước mía", 13), 194, 206), ("la", "ngọn của cây", "đếm các ngọn: 2 × 3 = 6 cách", R(216, 131, 68, 26, YE, 2, 6) + T(250, 144, "trà đá", 13), 312, 144)])
# ---- lớp 11: mẫu số liệu ghép nhóm
_H = (4, 9, 14, 8, 5)
def _b(i, c): return R(58 + i * 54, 196 - _H[i] * 11, 54, _H[i] * 11, c, 2.2)
PIC["vn_ghepnhom"] = ("Thời gian đi học của 40 học sinh (phút)", W0 + P("M40 16V196H346", "none", 2.6) + "".join(T(28, 196 - v * 11, v, 12) + L(36, 196 - v * 11, 40, 196 - v * 11, K, 2) for v in (0, 5, 10, 15)) + "".join(_b(i, "#dfeaf3") for i in (0, 3)) + "".join(T(58 + i * 54, 210, i * 10, 12) for i in range(6)), [
    ("mot", "nhóm chứa mốt [20; 30)", "tần số lớn nhất, 14 học sinh", _b(2, YE), 193, 30), ("tr", "nhóm [10; 20)", "đứng ngay trước: 14 − 9 = 5", _b(1, B2), 139, 86), ("cu", "nhóm [40; 50)", "có 5 học sinh", _b(4, G2), 301, 128),
    ("dau", "đầu mút trái 20", "số 20 thuộc nhóm [20; 30), không thuộc [10; 20)", L(166, 60, 166, 196, RD, 5) + D(166, 196, 6, RD), 166, 228), ("gt", "giá trị đại diện 35", "trung bình hai đầu mút: (30 + 40) : 2", D(247, 150, 7, PU), 247, 136)])
# ---- lớp 11: hình chóp, song song
_ch = P("M60 186L130 134H300", "none", 0) + dash(60, 186, 130, 134) + dash(130, 134, 300, 134) + dash(160, 22, 130, 134) + P("M160 22L60 186H230L300 134Z", "none", 2.6) + T(46, 198, "A", 16) + T(238, 204, "B", 16) + T(314, 134, "C", 16) + T(118, 124, "D", 16) + T(160, 10, "S", 16)
PIC["vn_songsong3"] = ("Hình chóp S.ABCD, đáy là hình bình hành", W0 + _ch, [
    ("ab", "đường thẳng AB", "song song với CD vì đáy là hình bình hành", L(60, 186, 230, 186, BLU, 7), 145, 208), ("mn", "đường trung bình MN", "song song với AB, nên MN // (ABCD)", L(110, 104, 195, 104, RD, 6) + D(110, 104, 5) + D(195, 104, 5) + T(94, 100, "M", 14) + T(212, 100, "N", 14), 152, 90),
    ("sc", "đường thẳng SC", "chéo với AB: không cùng nằm trong mặt phẳng nào", L(160, 22, 300, 134, OR, 6), 254, 72), ("sb", "giao tuyến SB", "của (SAB) và (SBC)", L(160, 22, 230, 186, GR, 6), 236, 152), ("o", "điểm O", "AC cắt BD: điểm chung của (SAC) và (SBD)", dash(60, 186, 300, 134) + dash(230, 186, 130, 134) + D(180, 160, 7, PU), 164, 146)])
_v = P("M110 150V30", "none", 0) + dash(110, 150, 54, 206) + dash(110, 150, 290, 150) + dash(110, 26, 110, 150) + P("M110 26L54 206H234L290 150ZM110 26L234 206", "none", 2.6) + T(96, 144, "A", 16) + T(40, 214, "B", 16) + T(246, 218, "C", 16) + T(304, 150, "D", 16) + T(110, 12, "S", 16)
PIC["vn_vuonggoc3"] = ("S.ABCD: đáy là hình vuông, SA ⊥ (ABCD)", W0 + _v, [
    ("sa", "đường cao SA", "vuông góc với mọi đường thẳng trong đáy", L(110, 26, 110, 150, RD, 7), 86, 96), ("bc", "đường thẳng BC", "BC ⊥ AB và BC ⊥ SA nên BC ⊥ (SAB)", L(54, 206, 234, 206, BLU, 7), 144, 226), ("ac", "hình chiếu AC", "của SC trên mặt đáy", L(110, 150, 234, 206, GR, 5, "9 6"), 188, 172),
    ("goc", "góc giữa SC và đáy", "là góc SCA", P("M234 206L212 196A24 24 0 0 1 218 183Z", YE, 2), 268, 194), ("sd", "cạnh SD", "vuông góc với CD vì CD ⊥ (SAD)", L(110, 26, 290, 150, OR, 6), 222, 84)])
# ---- lớp 12: hình hộp và vectơ
PIC["vn_hop"] = ("Hình hộp ABCD.A′B′C′D′", W0 + P("M70 86H200V216H70ZM70 86L130 34H260V164L200 216M200 86L260 34", "none", 2.4) + dash(70, 216, 130, 164) + dash(130, 164, 260, 164) + dash(130, 164, 130, 34) + "".join(T(x, y, t, 15) for x, y, t in ((58, 226, "B"), (212, 226, "C"), (274, 166, "D"), (118, 152, "A"), (56, 80, "B′"), (186, 74, "C′"), (274, 28, "D′"), (118, 24, "A′"))), [
    ("ab", "vectơ AB", "gốc A, ngọn B", L(130, 164, 74, 212, RD, 6) + P("M70 216L86 212L76 200Z", RD, 0), 84, 184), ("dc", "vectơ bằng vectơ AB", "DC: cùng hướng và cùng độ dài", L(260, 164, 204, 212, BLU, 6) + P("M200 216L216 212L206 200Z", BLU, 0), 250, 200), ("ad", "vectơ AD", "gốc A, ngọn D", L(130, 164, 252, 164, GR, 6) + P("M260 164L246 156V172Z", GR, 0), 190, 150),
    ("aa", "vectơ AA′", "gốc A, ngọn A′", L(130, 164, 130, 42, OR, 6) + P("M130 34L122 48H138Z", OR, 0), 150, 104), ("ac", "vectơ AC′", "AB + AD + AA′ theo quy tắc hình hộp", L(130, 164, 196, 91, PU, 6) + P("M200 86L186 93L197 103Z", PU, 0), 176, 126)])
PIC["vn_oxyz"] = ("Hệ trục toạ độ Oxyz", W0 + L(150, 150, 150, 14, K, 2.6) + L(150, 150, 346, 150, K, 2.6) + L(150, 150, 30, 234, K, 2.6) + P("M150 8L144 22H156ZM352 150L338 144V156ZM24 238L40 234L32 222Z", K, 0) + dash(90, 192, 250, 192) + dash(250, 192, 310, 150) + dash(250, 192, 250, 92) + dash(150, 50, 310, 50) + dash(250, 92, 310, 50) + dash(310, 50, 310, 150) + dash(90, 192, 90, 92) + dash(90, 92, 250, 92) + dash(90, 92, 150, 50) + T(138, 142, "O", 16) + T(24, 214, "x", 16) + T(342, 134, "y", 16) + T(166, 16, "z", 16), [
    ("m", "điểm M(2; 3; 4)", "hoành độ 2, tung độ 3, cao độ 4", D(250, 92, 8, RD), 256, 70), ("h", "hình chiếu H(2; 3; 0)", "trên mặt phẳng (Oxy): cao độ bằng 0", D(250, 192, 8, BLU), 268, 210), ("a", "điểm trên trục Ox", "(2; 0; 0)", D(90, 192, 7, GR), 104, 212), ("b", "điểm trên trục Oy", "(0; 3; 0)", D(310, 150, 7, GR), 322, 168), ("c", "điểm trên trục Oz", "(0; 0; 4)", D(150, 50, 7, GR), 124, 46)])
# ---- names placed clear of the drawing: picture -> part = (x, y[, shorter name])
_AT = {"vn_mam": {"tron": (234, 132), "cn": (92, 230), "tg": (254, 220)}, "vn_ban": {"hop": (116, 48), "lap": (236, 56), "tren": (306, 88), "trai": (52, 216, "cặp ở bên trái"), "phai": (306, 226, "ghế ở bên phải")},
    "vn_thuoc": {"v0": (44, 24), "but": (150, 40)}, "vn_cho": {"lit": (284, 128), "can": (332, 108)}, "vn_duong": {"cay": (190, 84, "cây dừa cao 10 m"), "gang": (284, 170, "gang tay khoảng 1 dm")}, "vn_gapkhuc": {"gk": (176, 156)},
    "vn_tru2": {"lon": (124, 226, "hộp sữa: khối trụ"), "bong": (214, 98), "bi": (268, 226), "hop": (300, 128, "bao diêm: khối hộp")}, "vn_tron3": {"r": (100, 66), "d": (64, 104), "o": (112, 138)}, "vn_dvdt": {"m2": (110, 234)},
    "vn_songsong": {"vg": (296, 96, "vuông góc"), "cheo": (312, 128, "hai đường chéo")}, "vn_gachbong": {"cc": (76, 106), "cp": (240, 218)}, "vn_tia": {"dt": (58, 80), "ngoai": (312, 206)}, "vn_tgv": {"doi": (122, 126)},
    "vn_chop": {"sb": (250, 100), "cao": (104, 162), "td": (98, 84)}, "vn_tieptuyen": {"tx": (120, 34), "ngoai": (296, 232, "không có điểm chung"), "cat": (38, 160)}, "vn_non": {"h": (66, 218), "l": (246, 80, "đường sinh l"), "hn": (184, 30, "chiều cao nón"), "rc": (300, 60, "bán kính cầu R")},
    "vn_parabol": {"truc": (116, 12)}, "vn_tamgiac": {"c": (72, 88), "h": (184, 96), "r": (268, 176)}, "vn_cay": {"goc": (36, 146, "bắt đầu"), "nh": (96, 212), "la": (318, 126, "một ngọn")}, "vn_ghepnhom": {"gt": (262, 92), "cu": (316, 126), "tr": (106, 86)},
    "vn_songsong3": {"sb": (276, 176), "sc": (270, 62), "mn": (128, 84)}, "vn_vuonggoc3": {"ac": (170, 194), "goc": (296, 194)}, "vn_hop": {"dc": (282, 196)}, "vn_oxyz": {"c": (84, 44, "điểm trên Oz"), "b": (314, 172, "điểm trên Oy"), "a": (120, 214, "điểm trên Ox")}}
for _k, _v in _AT.items():
    _t, _bg, _ps = PIC[_k]; assert not set(_v) - {p[0] for p in _ps}, _k
    PIC[_k] = (_t, _bg, [(p[0], (_v[p[0]] + (p[1],))[2], p[2], p[3]) + _v[p[0]][:2] if p[0] in _v else p for p in _ps])
