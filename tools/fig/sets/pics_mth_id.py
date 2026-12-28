# -*- coding: utf-8 -*-
"""Pictures for maths in Indonesia (units without a number figure): a yard with a mango tree and a chicken coop, snacks as shapes, four times of the day, comparing at the market,
things on a warung shelf, measuring with jengkal, kites and tangram, polygons, the family of segi empat, floor tiles, congruent triangles, curved solids, a histogram,
a triangle for the sine rule, a matrix, the cube ABCD.EFGH, a tree diagram."""
from math import sin, cos, pi
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU, WO = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d", "#7c5cc4", "#8a5a32"
B2, G2, O2, R2, P2 = "#a9cdec", "#9bcf9f", "#f7d9a8", "#f3b6a4", "#c9b1ea"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
def D(x, y, r=5, c=K): return E(x, y, r, r, c, 0)
def ayam(x, y, c="#fff7e2", s=1): return "<g transform='translate(%s %s) scale(%s)'>" % (x, y, s) + P("M-16 0Q-24 -16 -10 -10Q4 -6 8 -20Q18 -26 20 -16Q22 6 4 10Q-12 12 -16 0Z", c, 2) + P("M20 -17L28 -13L20 -11Z", OR, 1.6) + P("M10 -23Q12 -30 16 -25Q21 -29 19 -21Z", RD, 1.4) + D(15, -17, 1.6) + P("M-2 10V18M6 9V18", "none", 2, OR) + "</g>"
# ---- posisi: halaman rumah
PIC["id_halaman"] = ("Halaman rumah Nenek", R(0, 0, 360, 176, "#e6f4fb", 0) + R(0, 176, 360, 64, "#cfe3b4", 0) + P("M46 176V96H60V176Z", WO, 2.2) + E(53, 66, 46, 40, "#69ad70", 2.4) + R(156, 96, 112, 58, "#e0b878", 2.6) + P("M146 98L212 62L278 98Z", "#b9674a", 2.6) + L(166, 154, 166, 196, WO, 5) + L(258, 154, 258, 196, WO, 5), [
    ("atas", "ayam di atas atap kandang", "lebih tinggi daripada kandang", ayam(212, 52), 254, 40),
    ("dalam", "ayam di dalam kandang", "terlihat di balik pintu, dikelilingi dinding", R(186, 106, 52, 44, "#6b4a2c", 2) + ayam(212, 134, "#f0c070", .9), 212, 164),
    ("bawah", "ayam di bawah kandang", "di antara kaki-kaki kandang, lebih rendah dari lantainya", ayam(212, 186, "#c98a5a", .85), 212, 220),
    ("sampingkiri", "sapu di antara keduanya", "pohon di sebelah kirinya, kandang di sebelah kanannya", L(120, 104, 120, 160, WO, 4) + P("M112 158H128L134 196H106Z", "#d8b35a", 2), 120, 210),
    ("kanan", "ember di kanan kandang", "tidak ada apa-apa lagi di kanannya", P("M300 162H340L334 198H306Z", B2, 2.4) + P("M300 162Q320 134 340 162", "none", 2.4), 278, 214),
    ("depan", "sandal di depan pohon", "di tanah, dekat akar pohon", P("M40 206Q50 198 58 206V222Q48 230 40 222Z", RD, 2) + P("M64 206Q74 198 82 206V222Q72 230 64 222Z", RD, 2), 84, 194)])
# ---- bentuk pada jajanan pasar
PIC["id_jajanan"] = ("Bentuk di tampah jajanan", W0 + E(180, 122, 174, 114, "#ecd6a4", 3, WO) + E(180, 122, 160, 101, "#f7ead0", 1.6, WO), [
    ("ling", "kerupuk: lingkaran", "bulat, tidak punya sudut", E(94, 82, 38, 38, "#fbe3b0", 2.6) + P("M70 78Q84 66 98 80T118 84M74 98Q92 90 110 102", "none", 1.8, "#d9a75a"), 94, 134),
    ("segi", "semangka: segitiga", "punya 3 sudut", P("M180 44L224 116H136Z", "#ef8a78", 2.6) + L(136, 116, 224, 116, GR, 7) + D(172, 86, 2.4) + D(188, 88, 2.4) + D(180, 104, 2.4), 180, 136),
    ("pers", "tahu: persegi", "4 sisinya sama panjang", R(240, 58, 64, 64, "#f6e7b4", 2.6), 272, 140),
    ("pp", "wajik: persegi panjang", "dua sisi panjang dan dua sisi pendek", R(64, 156, 108, 46, "#b9764a", 2.6) + "".join(D(76 + i * 14, 170 + i % 2 * 18, 2.4, "#e9c79a") for i in range(7)), 118, 214),
    ("ket", "ketupat", "4 sudut, satu sudut menghadap ke atas", P("M244 146L286 184L244 222L202 184Z", "#b7d98a", 2.6) + P("M223 165L265 203M230 158L272 196M265 165L223 203M258 158L216 196", "none", 1.8, GR), 312, 186)])
# ---- pagi siang sore malam
def orang(x, y, c): return E(x, y - 22, 9, 9, "#d9a67a", 1.8) + P("M%d %dA9 9 0 0 1 %d %dZ" % (x - 9, y - 23, x + 9, y - 23), "#2b2b2b", 1) + P("M%d %dH%dL%d %dH%dZ" % (x - 7, y - 12, x + 7, x + 10, y + 14, x - 10), c, 1.8)
PIC["id_hari"] = ("Satu hari di kampung", R(0, 0, 360, 240, "#fff", 0), [
    ("pagi", "pagi", "Matahari terbit. Kamu mandi dan berangkat ke sekolah.", R(6, 6, 170, 110, "#fde8c0", 2.4, 8) + E(44, 92, 20, 20, "#f7b84a", 2) + R(7, 92, 168, 23, "#a8cf8b", 0) + orang(120, 84, "#fff") + R(130, 72, 11, 16, RD, 1.6, 3), 90, 24),
    ("siang", "siang", "Matahari tinggi di atas kepala. Kamu makan siang.", R(184, 6, 170, 110, "#cfeafb", 2.4, 8) + E(268, 32, 17, 17, "#f9d44a", 2) + R(185, 92, 168, 23, "#a8cf8b", 0) + orang(232, 84, B2) + P("M282 82H318L310 94H290Z", "#fff", 1.8) + P("M288 82Q300 68 312 82", "#fdfdfd", 1.8), 330, 24),
    ("sore", "sore", "Matahari mulai rendah. Kamu bermain layang-layang.", R(6, 124, 170, 110, "#f9c7a0", 2.4, 8) + E(140, 208, 20, 20, "#ea7a3c", 2) + R(7, 210, 168, 23, "#88b26e", 0) + orang(52, 202, YE) + P("M100 138L114 154L100 174L88 154Z", RD, 2) + L(100, 174, 60, 196, K, 1.6), 40, 144),
    ("malam", "malam", "Ada bulan dan bintang. Kamu tidur.", R(184, 124, 170, 110, "#2f3e6e", 2.4, 8) + P("M322 140A18 18 0 1 0 336 168A14 14 0 1 1 322 140Z", "#f9e9a0", 1.6) + D(216, 146, 2.6, "#fff") + D(250, 162, 2.4, "#fff") + D(284, 142, 2.6, "#fff") + R(206, 194, 92, 22, B2, 2, 6) + E(222, 188, 10, 8, "#d9a67a", 1.6) + R(200, 214, 104, 8, WO, 1.6), 246, 180)])
# ---- membandingkan
PIC["id_banding"] = ("Bandingkan!", W0 + L(12, 122, 348, 122, "#d8ddd9", 2) + L(180, 12, 180, 228, "#d8ddd9", 2) + P("M264 104L250 118H278Z", GR, 2) + L(206, 100, 322, 66, WO, 5) + L(264, 84, 264, 104, K, 3), [
    ("pj", "bambu lebih panjang", "ujung kirinya sama, ujung kanannya lebih jauh", R(20, 34, 140, 14, G2, 2.4, 4) + P("M56 34V48M96 34V48M130 34V48", "none", 2), 90, 22),
    ("pd", "bambu lebih pendek", "ujung kirinya sama, ujung kanannya lebih dekat", R(20, 78, 86, 14, "#d6e6a4", 2.4, 4) + P("M50 78V92M80 78V92", "none", 2), 78, 108),
    ("br", "durian lebih berat", "papannya turun di sisi ini", E(218, 76, 21, 19, "#a9b84e", 2.4) + P("M200 70l5 5 5-7 5 7 5-7 5 7 5-7 5 7M202 84l6-5 6 6 6-6 6 6 6-6", "none", 1.6), 236, 44),
    ("rg", "kapas lebih ringan", "papannya naik di sisi ini", E(306, 50, 12, 10, "#fff", 2) + E(320, 46, 13, 11, "#fff", 2) + E(314, 56, 13, 9, "#fff", 2), 288, 24),
    ("tg", "kelapa lebih tinggi", "pangkalnya sejajar, puncaknya lebih ke atas", P("M52 218Q62 184 56 152H64Q70 186 62 218Z", WO, 2) + P("M60 152Q36 138 24 154M60 152Q46 132 34 136M60 152Q76 130 92 142M60 152Q84 142 98 158", "none", 5, GR), 72, 130),
    ("rn", "pisang lebih rendah", "pangkalnya sejajar, puncaknya lebih ke bawah", P("M126 218V188H136V218Z", "#cfe08a", 2) + P("M131 190Q108 176 104 196M131 190Q128 166 114 166M131 190Q138 166 152 172M131 190Q156 178 160 198", "none", 6, GR), 104, 228),
    ("by", "isi lebih banyak", "gelasnya sama, es kelapanya hampir penuh", R(208, 154, 46, 62, "#d8efe0", 0) + P("M206 142V216H254V142", "none", 3), 230, 132),
    ("sd", "isi lebih sedikit", "gelasnya sama, es kelapanya tinggal di dasar", R(288, 196, 46, 20, "#d8efe0", 0) + P("M286 142V216H336V142", "none", 3), 304, 180)])
# ---- bangun ruang di warung
PIC["id_warung"] = ("Di rak warung Bu Sri", R(0, 0, 360, 240, "#fdf4e3", 0) + R(8, 186, 344, 14, WO, 2.4) + R(20, 200, 12, 40, "#6b4a2c", 2) + R(328, 200, 12, 40, "#6b4a2c", 2), [
    ("tab", "kaleng susu: tabung", "atas dan bawahnya lingkaran, sisinya melengkung", P("M22 100V176Q50 190 78 176V100Z", B2, 2.4) + E(50, 100, 28, 10, "#e8f3fb", 2.4) + R(23, 124, 54, 26, "#fff", 0) + T(50, 137, "SUSU", 12), 56, 76),
    ("bal", "kotak teh: balok", "semua sisinya datar, ada sisi yang lebih panjang", P("M92 116L106 102H170V172L156 186H92Z", G2, 2.4) + P("M92 116H156V186M156 116L170 102", "none", 2.2) + T(124, 152, "TEH", 14), 130, 88),
    ("kub", "kotak kapur: kubus", "6 sisinya persegi yang sama besar", P("M184 140L196 128H242V174L230 186H184Z", O2, 2.4) + P("M184 140H230V186M230 140L242 128", "none", 2.2), 212, 114),
    ("bol", "bola bekel: bola", "tidak punya sisi datar, menggelinding ke mana saja", E(276, 162, 24, 24, RD, 2.4) + P("M254 156Q276 172 298 156", "none", 1.8), 276, 124),
    ("ker", "caping: kerucut", "alasnya lingkaran dan ada satu puncak", P("M262 74L306 30L350 74Q306 92 262 74Z", "#e2c07c", 2.4) + P("M306 30L290 82M306 30L322 82", "none", 1.6, WO), 306, 104)])
# ---- jengkal, klip, langkah
def klip(x, y, c=BLU): return P("M%d %dh26a7 7 0 0 1 0 14h-22a4 4 0 0 1 0 -8h18" % (x, y), "none", 2.6, c)
PIC["id_ukur"] = ("Mengukur buku dan meja tanpa penggaris", W0 + R(20, 30, 200, 60, "#f2d6b8", 2.6, 4) + T(120, 60, "buku", 15) + R(20, 170, 320, 16, WO, 2.6) + L(36, 186, 36, 234, WO, 6) + L(324, 186, 324, 234, WO, 6), [
    ("klip", "6 klip berderet rapat", "ujungnya bersambung, tanpa celah: panjang buku 6 klip", "".join(klip(24 + i * 33, 98) for i in range(6)), 120, 124),
    ("salah", "klip yang berjarak", "ada celah di antaranya, jadi hasilnya salah", klip(250, 40, RD) + klip(300, 40, RD) + klip(250, 74, RD), 292, 104),
    ("jeng", "satu jengkal", "dari ujung ibu jari sampai ujung kelingking", P("M24 160Q34 126 52 140L58 122L66 138L76 118L82 138L94 122L96 142Q110 136 128 160Q76 176 24 160Z", "#e4b88c", 2.4), 76, 200),
    ("sisa", "sisa meja", "masih muat kira-kira satu setengah jengkal lagi", L(238, 158, 338, 158, RD, 4) + P("M238 150V166M338 150V166", "none", 3, RD), 288, 142),
    ("jeng2", "jengkal kedua", "mulai tepat di tempat jengkal pertama berakhir", P("M130 160Q140 126 158 140L164 122L172 138L182 118L188 138L200 122L202 142Q216 136 234 160Q182 176 130 160Z", "#d8a27a", 2.4), 200, 204)])
# ---- menyusun bangun datar
PIC["id_susun"] = ("Rumah dan perahu dari potongan kertas", W0 + L(20, 214, 340, 214, "#c9d2cc", 3), [
    ("atap", "dua segitiga siku-siku", "dua segitiga yang sama menjadi satu segitiga yang lebih besar", P("M92 24L92 88H24Z", R2, 2.6) + P("M92 24L92 88H160Z", "#f7cfc2", 2.6), 92, 106),
    ("ding", "dua persegi panjang", "dua persegi panjang yang sama menjadi satu persegi", R(38, 88, 108, 62, B2, 2.6) + R(38, 150, 108, 62, "#cfe4f6", 2.6), 92, 150),
    ("layar", "layar perahu", "satu segitiga saja", P("M262 26V142H196Z", YE, 2.6), 236, 118),
    ("bad", "badan perahu", "kalau disatukan menjadi trapesium", P("M184 152H232V206Z", G2, 2.6) + R(232, 152, 54, 54, "#c7e6ca", 2.6) + P("M286 152H334L286 206Z", G2, 2.6), 258, 180),
    ("bend", "bendera", "segi empat kecil di puncak tiang", L(262, 14, 262, 152, WO, 4) + R(264, 14, 40, 12, RD, 1.6) + R(264, 26, 40, 12, "#fff", 1.6), 322, 26)])
# ---- segi banyak
def poly(x, y, r, n, c, a=0): return P("M" + "L".join("%.1f %.1f" % (x + r * sin(2 * pi * i / n + a), y - r * cos(2 * pi * i / n + a)) for i in range(n)) + "Z", c, 3)
PIC["id_datar"] = ("Ada berapa sisi?", W0, [
    ("s3", "segitiga", "3 sisi dan 3 titik sudut", P("M18 108L62 26L118 92Z", YE, 3), 66, 80), ("s4", "segi empat", "4 sisi dan 4 titik sudut, walaupun miring", P("M138 34L222 24L212 102L146 110Z", B2, 3), 180, 68),
    ("s5", "segi lima", "5 sisi dan 5 titik sudut", poly(292, 70, 46, 5, G2), 292, 72), ("s6", "segi enam", "6 sisi dan 6 titik sudut, seperti sarang lebah", poly(70, 178, 48, 6, O2, pi / 6), 70, 178),
    ("s8", "segi delapan", "8 sisi dan 8 titik sudut", poly(182, 178, 48, 8, R2, pi / 8), 182, 178), ("ling", "lingkaran", "tidak punya sisi lurus dan tidak punya titik sudut", E(294, 178, 44, 44, P2, 3), 294, 178)])
# ---- keluarga segi empat
PIC["id_segiempat"] = ("Keluarga segi empat", W0, [
    ("tr", "trapesium", "tepat sepasang sisinya sejajar", P("M20 104H134L106 34H56Z", YE, 3), 78, 76), ("jj", "jajargenjang", "dua pasang sisi sejajar, sudutnya miring", P("M148 104H224L250 34H174Z", G2, 3), 200, 72), ("bk", "belah ketupat", "4 sisi sama panjang, tanpa sudut siku-siku", P("M306 14L340 70L306 126L272 70Z", P2, 3), 306, 70),
    ("pp", "persegi panjang", "4 sudut siku-siku, dua ukuran sisi", R(20, 150, 128, 62, B2, 3) + P("M20 164H34V150", "none", 2.2, RD), 86, 184), ("ps", "persegi", "4 sudut siku-siku dan 4 sisi sama panjang", R(174, 142, 74, 74, R2, 3) + P("M174 156H188V142", "none", 2.2, RD), 211, 182), ("ll", "layang-layang", "dua pasang sisi yang berdekatan sama panjang", P("M306 136L340 164L306 230L272 164Z", O2, 3), 306, 178)])
# ---- luas dan volume
def kb(x, y, s, c=YE, t="#fbe7ad", r="#dba93a"): h = s * .45; return P("M%.1f %.1fh%.1fv%.1fh-%.1fZ" % (x, y, s, s, s), c, 2) + P("M%.1f %.1fl%.1f -%.1fh%.1fl-%.1f %.1fZ" % (x, y, h, h, s, h, h), t, 2) + P("M%.1f %.1fl%.1f -%.1fv%.1fl-%.1f %.1fZ" % (x + s, y, h, h, s, h, h), r, 2)
PIC["id_luas"] = ("Ubin untuk luas, kubus untuk volume", W0 + R(24, 40, 150, 90, "#fff", 3), [
    ("ub", "satu ubin", "satu satuan luas", R(24, 40, 30, 30, OR, 2.2), 39, 26), ("bar", "satu baris ubin", "5 ubin berjajar", "".join(R(24 + i * 30, 70, 30, 30, B2, 2.2) for i in range(5)), 200, 86), ("tot", "lantai yang tersisa", "kalau penuh, 3 baris × 5 ubin = 15 satuan", "".join(R(24 + i * 30, 100, 30, 30, "#f3f3ec", 1.6) for i in range(5)), 100, 146),
    ("k1", "kubus satuan", "satu satuan volume", kb(290, 172, 30), 308, 150), ("k2", "lapisan bawah", "2 baris × 3 kubus = 6 kubus", "".join(kb(110 + x * 30 - z * 13.5, 176 + z * 13.5, 30) for z in (0, 1) for x in range(3)), 160, 232), ("k3", "lapisan kedua", "menambah volume, tetapi alasnya tetap", kb(96.5, 159.5, 30, R2, "#fbd9ce", "#dd8a72"), 82, 170)])
# ---- segitiga kongruen
PIC["id_kongruen"] = ("ΔABC ≅ ΔPQR", W0 + P("M24 184L56 60L148 184Z", "#eef5fb", 3) + P("M212 60L244 184L336 60Z", "#eef5fb", 3) + T(14, 200, "B", 16) + T(56, 46, "A", 16) + T(158, 200, "C", 16) + T(200, 48, "Q", 16) + T(244, 202, "P", 16) + T(346, 48, "R", 16), [
    ("a", "pasangan titik A", "titik P, karena ada di urutan pertama", D(244, 184, 9, RD), 274, 190), ("bc", "pasangan sisi BC", "sisi QR: huruf kedua dan ketiga", L(212, 60, 336, 60, BLU, 7), 274, 40),
    ("c", "pasangan sudut C", "sudut R, besarnya sama", P("M336 60H298A38 38 0 0 0 313.400 90.600Z", YE, 2.4), 290, 88), ("ab", "sisi AB", "pasangannya sisi PQ", L(24, 184, 56, 60, GR, 7), 24, 112), ("ac", "sisi AC", "pasangannya sisi PR", L(56, 60, 148, 184, OR, 7), 122, 116)])
# ---- tabung kerucut bola
PIC["id_lengkung"] = ("Tabung, kerucut, dan bola", W0 + P("M22 60V184Q66 210 110 184V60Z", "#eef5fb", 2.6) + P("M22 184Q66 160 110 184", "none", 2, K) + P("M134 184L184 44L234 184Q184 210 134 184Z", "#eef5fb", 2.6) + E(300, 134, 50, 50, "#fdf0d8", 2.6) + P("M250 134Q300 158 350 134", "none", 2), [
    ("alas", "tutup tabung", "lingkaran dengan luas πr²", E(66, 60, 44, 14, YE, 2.6), 66, 34), ("t", "tinggi tabung t", "jarak antara alas dan tutup", L(66, 60, 66, 190, RD, 6), 86, 128), ("s", "garis pelukis s", "dari puncak ke tepi alas; s² = r² + t²", L(184, 44, 234, 184, BLU, 6), 230, 104),
    ("tk", "tinggi kerucut t", "tegak lurus alas, lebih pendek dari s", L(184, 46, 184, 184, GR, 6), 168, 146), ("rk", "jari-jari alas kerucut r", "dari pusat alas ke tepi", L(184, 186, 234, 186, OR, 6), 206, 212), ("rb", "jari-jari bola r", "dari pusat ke permukaan", L(300, 134, 335, 99, PU, 6) + D(300, 134, 6), 300, 116)])
# ---- histogram
_H = (4, 7, 12, 9, 5, 3)
def _b(i, c): return R(58 + i * 44, 196 - _H[i] * 12, 44, _H[i] * 12, c, 2.2)
PIC["id_histogram"] = ("Nilai ulangan 40 siswa", W0 + P("M40 16V196H346", "none", 2.6) + "".join(T(28, 196 - v * 12, v, 12) + L(36, 196 - v * 12, 40, 196 - v * 12, K, 2) for v in (0, 4, 8, 12)) + "".join(_b(i, "#dfeaf3") for i in (0, 3, 5)) + "".join(T(80 + i * 44, 210, "%d–%d" % (41 + i * 10, 50 + i * 10), 11) for i in range(6)), [
    ("mod", "kelas modus", "frekuensinya paling besar, 12 siswa", _b(2, YE), 168, 40), ("med", "kelas dengan frekuensi 7", "tepat sebelum kelas modus: d₁ = 12 − 7 = 5", _b(1, B2), 124, 100), ("f5", "kelas 81–90", "ada 5 siswa di kelas ini", _b(4, G2), 256, 126),
    ("tb", "tepi bawah 60,5", "batas kelas 61–70 dikurangi 0,5", L(146, 40, 146, 196, RD, 5) + D(146, 196, 6, RD), 146, 228), ("tt", "titik tengah 95,5", "wakil semua nilai di kelas 91–100: (91 + 100) : 2", D(300, 160, 7, PU), 292, 140)])
# ---- aturan sinus
PIC["id_sinus"] = ("Segitiga ABC dan garis tinggi", W0 + P("M36 196H318L122 44Z", "#eef5fb", 3) + T(24, 208, "A", 17) + T(330, 208, "B", 17) + T(122, 30, "C", 17) + P("M122 182H136V196", "none", 2.2), [
    ("a", "sisi a", "di depan sudut A", L(122, 44, 318, 196, RD, 7), 240, 108), ("b", "sisi b", "di depan sudut B", L(36, 196, 122, 44, BLU, 7), 60, 116), ("c", "sisi c", "di depan sudut C", L(36, 196, 318, 196, GR, 7), 200, 218),
    ("sa", "sudut A", "diapit sisi b dan sisi c", P("M36 196H76A40 40 0 0 0 55.700 161.200Z", YE, 2.4), 92, 176), ("tg", "garis tinggi t", "t = b sin A = a sin B", L(122, 48, 122, 194, PU, 5), 142, 130)])
# ---- matriks
PIC["id_matriks"] = ("Matriks A berordo 2 × 3", W0 + P("M78 30H60V210H78M282 30H300V210H282", "none", 4) + T(36, 126, "A =", 18), [
    ("b1", "baris pertama", "dibaca mendatar: 3, 0, 7", R(80, 42, 200, 64, O2, 2.2, 6) + "".join(T(x, 78, v, 24) for x, v in ((114, 3), (180, 0), (246, 7))), 180, 24), ("a21", "elemen a₂₁", "baris ke-2, kolom ke-1", R(84, 126, 60, 72, B2, 2.2, 6) + T(114, 164, 5, 24), 114, 222),
    ("a22", "elemen a₂₂", "baris ke-2, kolom ke-2", R(152, 126, 58, 72, G2, 2.2, 6) + T(181, 164, 8, 24), 181, 222), ("a23", "elemen a₂₃", "baris ke-2, kolom ke-3", R(218, 126, 60, 72, P2, 2.2, 6) + T(248, 164, 2, 24), 248, 222)])
# ---- kubus ABCD.EFGH
PIC["id_kubus"] = ("Kubus ABCD.EFGH", W0 + P("M70 86H200V216H70ZM70 86L130 34H260V164L200 216M200 86L260 34", "none", 2.6) + P("M70 216L130 164H260M130 164V34", "none", 2, "#8a948d") + "".join(T(x, y, t, 15) for x, y, t in ((58, 226, "A"), (212, 226, "B"), (274, 166, "C"), (118, 154, "D"), (58, 80, "E"), (188, 74, "F"), (272, 28, "G"), (120, 24, "H"))), [
    ("ab", "rusuk AB", "rusuk depan di bidang alas", L(70, 216, 200, 216, K, 7), 135, 232), ("hg", "rusuk sejajar AB", "HG: sebidang dengan AB dan tidak pernah bertemu", L(130, 34, 260, 34, BLU, 7), 195, 18), ("dh", "rusuk bersilangan", "DH: tidak bertemu dan tidak sebidang dengan AB", L(130, 34, 130, 164, RD, 7), 150, 108),
    ("bf", "rusuk memotong AB", "BF: bertemu di titik B, tegak lurus", L(200, 86, 200, 216, GR, 7), 222, 140), ("ag", "diagonal ruang AG", "panjangnya s√3", L(70, 216, 260, 34, OR, 4, "9 6"), 300, 60), ("ac", "diagonal sisi AC", "panjangnya s√2", L(70, 216, 260, 164, PU, 4, "9 6"), 300, 190)])
# ---- diagram pohon
_ps = [(150, 60), (150, 180)]; _q = [(262, 24), (262, 60), (262, 96), (262, 144), (262, 180), (262, 216)]; _l = ["sarung", "celana", "rok"]
PIC["id_pohon"] = ("Memilih baju, lalu bawahan", W0 + "".join(L(170, _ps[i // 3][1], x - 34, y, "#8a948d", 2.4) for i, (x, y) in enumerate(_q) if i != 4) + "".join(T(x, y, _l[i % 3], 13) for i, (x, y) in enumerate(_q) if i not in (3, 4)), [
    ("aw", "titik awal", "belum memilih apa-apa", L(34, 120, 126, 60, K, 2.4) + L(34, 120, 126, 180, K, 2.4) + D(30, 120, 8, RD), 34, 146), ("t1", "pilihan pertama: 2 baju", "batik atau putih", "".join(R(x - 26, y - 14, 52, 28, c, 2, 6) + T(x, y, t, 13) for (x, y), c, t in zip(_ps, (O2, "#fff"), ("batik", "putih"))), 120, 34),
    ("jl", "cabang lengkap", "baju putih dengan celana: satu cara", L(170, 180, 228, 180, GR, 6) + T(262, 180, "celana", 13), 206, 206), ("sr", "ujung cabang", "setiap ujung adalah satu cara yang berbeda", R(232, 131, 60, 26, YE, 2, 6) + T(262, 144, "sarung", 13), 206, 126)])
