# -*- coding: utf-8 -*-
"""
Rambu lalu lintas untuk latihan ujian teori SIM A (drv.py id), digambar di kotak 100 x 100.
Golongan menurut Peraturan Menteri Perhubungan PM 13 Tahun 2014 tentang Rambu Lalu Lintas:
  P = rambu peringatan (belah ketupat kuning, simbol hitam), L = rambu larangan (lingkaran putih bertepi merah,
  STOP segi delapan, beri jalan segitiga terbalik), R = rambu perintah (lingkaran biru), J = rambu petunjuk (persegi biru/hijau).
Indonesia berlalu lintas di lajur KIRI: bundaran searah jarum jam.
  SIGNS[key]: group, name, meaning, action, draw; sign(key), one(key), board([keys]).
"""
import au_drv_signs as AU
import kr_drv_signs as KR
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, car, person, truck, n

RED, BLU, GRN, BLK, WHT, YEL = "#c8102e", "#0055a5", "#00704a", "#111", "#fff", "#ffcc00"

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def au(k):
    return AU.SIGNS[k]["draw"]


ring, bcirc, bsq = KR.ring, KR.bcirc, KR.bsq


def gsq(inner=""):
    return rect(6, 6, 88, 88, GRN, WHT, 2, 6) + inner


def crossed(letter):
    return lambda: ring(T(50, 66, letter, 46) + path("M24 24L76 76", RED, 7))


def speed(v):
    return lambda: ring(T(50, 63, str(v), 34 if v < 100 else 28))


def min_speed(v):
    return lambda: bcirc(T(50, 60, str(v), 32, WHT) + path("M28 70H72", WHT, 5))


def no_entry():
    return circ(50, 50, 48, RED, WHT, 1) + rect(16, 42, 68, 16, WHT, r=1)


def no_x(inner):
    return ring(inner + path("M24 24L76 76", RED, 7))


def bike_sym(x, y, s=1.0, col=BLK):
    return (circ(x, y, 10 * s, "none", col, 3) + circ(x + 32 * s, y, 10 * s, "none", col, 3)
            + path("M%s %sL%s %sL%s %sL%s %s" % (n(x), n(y), n(x + 12 * s), n(y - 18 * s), n(x + 26 * s), n(y - 18 * s), n(x + 32 * s), n(y)), col, 3))


def moto(x, y, s=1.0, col=BLK):
    """sepeda motor menghadap ke kanan; (x, y) = pusat roda belakang"""
    def P(a, b):
        return (x + a * s, y + b * s)
    return (circ(x, y, 9 * s, col) + circ(x + 38 * s, y, 9 * s, col)
            + poly([P(-2, -6), P(6, -16), P(30, -16), P(40, -4), P(26, -2), P(10, -2)], col)
            + path("M%s %sL%s %s" % (n(x + 30 * s), n(y - 16 * s), n(x + 34 * s), n(y - 26 * s)), col, 3.5 * s)
            + poly([P(12, -16), P(16, -32), P(24, -32), P(22, -16)], col)
            + circ(x + 19 * s, y - 38 * s, 6 * s, col))


def stop():
    return octagon() if callable(octagon) else ""


def give_way():
    return poly([(3, 8), (97, 8), (50, 94)], RED, WHT, 1) + poly([(19, 17), (81, 17), (50, 75)], WHT)


def keep_left():
    return bcirc(arrow("M64 30L38 64", (32, 72), 128, 9, 18, WHT))


def ahead():
    return bcirc(arrow("M50 82V38", (50, 26), 270, 10, 20, WHT))


def turn_left():
    return bcirc(arrow("M62 82V52Q62 40 50 40H40", (28, 40), 180, 9, 20, WHT))


def round_cw():
    g = ""
    for a in (0, 120, 240):
        import math
        r = math.radians(a)
        x, y = 50 + 22 * math.cos(r), 50 + 22 * math.sin(r)
        g += arrow("M%s %sA22 22 0 0 1 %s %s" % (n(x), n(y), n(50 + 22 * math.cos(r + 1.3)), n(50 + 22 * math.sin(r + 1.3))),
                   (50 + 22 * math.cos(r + 1.6), 50 + 22 * math.sin(r + 1.6)), a + 180, 7, 13, WHT)
    return bcirc(g)


def moto_lane():
    return bsq(moto(30, 74, 1.0, WHT) + T(50, 26, "LAJUR KIRI", 11, WHT))


def bus_lane():
    g = bsq(rect(24, 30, 52, 32, WHT, r=5) + rect(30, 36, 40, 10, BLU, r=2) + circ(36, 64, 5, WHT) + circ(64, 64, 5, WHT))
    return g + T(50, 86, "BUS", 13, WHT)


def hospital():
    return bsq(rect(30, 26, 40, 48, WHT, r=3) + path("M50 34V66M34 50H66", RED, 9))


def fuel():
    return bsq(rect(32, 26, 26, 50, WHT, r=3) + rect(36, 32, 18, 12, BLU, r=1) + path("M58 40H66V70", WHT, 4))


def parking():
    return bsq(T(50, 70, "P", 58, WHT))


def mosque():
    return bsq(path("M30 70V52Q50 30 70 52V70Z", WHT, 0) + poly([(30, 70), (30, 52), (50, 36), (70, 52), (70, 70)], WHT) + rect(46, 26, 8, 12, WHT))


def u_turn_ok():
    return bcirc(path("M62 80V44Q62 28 48 28Q34 28 34 44V58", WHT, 8) + poly([(24, 56), (44, 56), (34, 72)], WHT))


def direction():
    return gsq(T(40, 35, "Bandung", 12, WHT) + arrow("M70 31H76", (84, 31), 0, 5, 10, WHT)
               + T(56, 74, "Bogor", 13, WHT) + arrow("M34 70H26", (16, 70), 180, 5, 10, WHT))


def toll():
    return gsq(T(50, 44, "TOL", 26, WHT) + T(50, 72, "Cikampek", 12, WHT))


def one_way():
    return rect(4, 30, 92, 40, BLU, WHT, 2, 4) + arrow("M14 50H74", (88, 50), 0, 10, 18, WHT)


def zebra():
    return bsq(poly([(50, 16), (86, 82), (14, 82)], WHT) + person(52, 36, 0.85) + "".join(rect(24 + 12 * i, 76, 7, 4, BLK) for i in range(5)))


# ---------------------------------------------------------------- rambu peringatan (P)
S("tikungan-kiri", "P", "Tikungan ke kiri", "di depan ada tikungan ke kiri", "Kurangi kecepatan sebelum tikungan dan tetap di lajur kiri.", au("curve-left"))
S("tikungan-kanan", "P", "Tikungan ke kanan", "di depan ada tikungan ke kanan", "Kurangi kecepatan sebelum tikungan dan jangan memotong ke lajur kanan.", au("curve-right"))
S("tikungan-tajam", "P", "Tikungan tajam", "di depan ada tikungan tajam", "Kurangi kecepatan banyak sebelum masuk tikungan.", au("sharp-turn"))
S("tikungan-ganda", "P", "Tikungan beruntun", "di depan ada beberapa tikungan berturut-turut", "Kurangi kecepatan dan tetap di lajur kiri sepanjang tikungan.", au("winding"))
S("simpang-empat", "P", "Simpang empat", "di depan ada persimpangan empat", "Kurangi kecepatan dan waspadai kendaraan dari kiri dan kanan.", au("crossroad"))
S("simpang-tiga", "P", "Simpang tiga (T)", "jalan di depan berakhir pada persimpangan bentuk T", "Kurangi kecepatan dan bersiap belok kiri atau kanan.", au("t-junction"))
S("bundaran-p", "P", "Bundaran", "di depan ada bundaran", "Kurangi kecepatan dan bersiap memberi jalan kepada kendaraan di bundaran.", au("roundabout"))
S("apill-p", "P", "Alat pemberi isyarat lalu lintas (lampu lalu lintas)", "di depan ada lampu lalu lintas", "Bersiaplah untuk berhenti bila lampu berubah.", au("signals-ahead"))
S("penyeberang", "P", "Banyak pejalan kaki menyeberang", "di depan banyak pejalan kaki menyeberang", "Kurangi kecepatan dan bersiap berhenti untuk pejalan kaki.", au("pedestrians"))
S("anak", "P", "Banyak anak-anak", "di depan banyak anak-anak, misalnya dekat sekolah", "Kurangi kecepatan dan waspadai anak yang tiba-tiba menyeberang.", au("children"))
S("sepeda", "P", "Banyak pesepeda", "di depan banyak pesepeda", "Beri jarak yang cukup ketika melewati pesepeda.", au("cyclists"))
S("hewan", "P", "Banyak hewan ternak", "hewan ternak bisa berada di jalan", "Kurangi kecepatan dan bersiap berhenti.", au("cattle"))
S("licin", "P", "Jalan licin", "jalan di depan licin, terutama saat basah", "Hindari pengereman, belok, dan percepatan mendadak.", au("slippery"))
S("turunan", "P", "Turunan curam", "di depan ada turunan curam", "Pindah ke gigi rendah dan gunakan pengereman mesin.", au("steep-descent"))
S("jembatan-sempit", "P", "Jembatan sempit", "jembatan di depan lebih sempit dari jalan", "Kurangi kecepatan dan pastikan jalan kosong sebelum melintas.", au("narrow-bridge"))
S("penyempitan", "P", "Penyempitan jalan", "jalan di depan menyempit", "Kurangi kecepatan dan waspadai kendaraan dari depan.", au("road-narrows"))
S("dua-arah", "P", "Lalu lintas dua arah", "di depan lalu lintas berjalan dua arah", "Tetap di lajur kiri karena ada kendaraan dari arah berlawanan.", au("two-way"))
S("polisi-tidur", "P", "Jalan tidak rata / alat pembatas kecepatan", "di depan ada permukaan jalan yang menonjol atau tidak rata", "Kurangi kecepatan agar kendaraan tetap terkendali.", au("bump"))
S("perlintasan-p", "P", "Perlintasan kereta api tanpa pintu", "di depan ada perlintasan sebidang dengan rel kereta api", "Kurangi kecepatan, lihat ke kiri dan kanan, dan berhenti bila kereta datang.", au("railway-ahead"))
S("pekerjaan", "P", "Ada pekerjaan di jalan", "di depan sedang ada pekerjaan jalan", "Kurangi kecepatan dan ikuti petunjuk petugas.", au("roadwork"))

# ---------------------------------------------------------------- rambu larangan (L)
S("stop", "L", "Stop (berhenti)", "kendaraan wajib berhenti sebelum melanjutkan perjalanan", "Berhenti penuh di garis henti, lalu jalan setelah aman.", au("stop"))
S("beri-jalan", "L", "Beri jalan", "beri kesempatan lebih dulu kepada kendaraan di jalan yang akan dimasuki", "Kurangi kecepatan dan dahulukan kendaraan dari jalan lain.", give_way)
S("dilarang-masuk", "L", "Dilarang masuk", "kendaraan dilarang masuk dari arah ini", "Jangan masuk; cari jalan lain.", no_entry)
S("dilarang-parkir", "L", "Dilarang parkir", "dilarang parkir di tempat ini", "Jangan parkir; berhenti sebentar untuk menurunkan penumpang masih boleh.", crossed("P"))
S("dilarang-berhenti", "L", "Dilarang berhenti", "dilarang berhenti di tempat ini, termasuk berhenti sebentar", "Jangan berhenti sama sekali, bahkan untuk menurunkan penumpang.", crossed("S"))
S("dilarang-kiri", "L", "Dilarang belok kiri", "kendaraan dilarang belok ke kiri", "Jangan belok kiri di sini.", KR.SIGNS["no-left"]["draw"])
S("dilarang-kanan", "L", "Dilarang belok kanan", "kendaraan dilarang belok ke kanan", "Jangan belok kanan di sini.", KR.SIGNS["no-right"]["draw"])
S("dilarang-putar", "L", "Dilarang berputar balik", "kendaraan dilarang berputar balik", "Jangan putar balik di tempat ini.", KR.SIGNS["no-u"]["draw"])
S("dilarang-mendahului", "L", "Dilarang mendahului", "kendaraan dilarang mendahului kendaraan lain", "Jangan mendahului; ikuti kendaraan di depan.", KR.SIGNS["no-pass"]["draw"])
S("dilarang-truk", "L", "Dilarang masuk bagi truk", "truk dilarang lewat jalan ini", "Truk harus mencari jalan lain.", lambda: no_x(truck(24, 36, 0.95)))
S("dilarang-motor", "L", "Dilarang masuk bagi sepeda motor", "sepeda motor dilarang lewat jalan ini", "Pengendara sepeda motor harus mencari jalan lain.", lambda: no_x(moto(30, 64, 1.0)))
S("dilarang-klakson", "L", "Dilarang membunyikan klakson", "dilarang membunyikan klakson, misalnya dekat rumah sakit", "Jangan membunyikan klakson.",
  lambda: no_x(poly([(30, 42), (44, 42), (62, 28), (62, 72), (44, 58), (30, 58)], BLK)))
for v in (30, 40, 60, 80, 100):
    S("maks-%d" % v, "L", "Batas kecepatan maksimum %d km/jam" % v, "kendaraan dilarang melaju lebih dari %d km/jam" % v,
      "Melaju paling cepat %d km/jam, lebih pelan bila keadaan tidak baik." % v, speed(v))
S("tinggi", "L", "Batas tinggi kendaraan", "kendaraan yang lebih tinggi dari ukuran yang tertera dilarang lewat", "Bila kendaraanmu lebih tinggi dari 3,5 m, cari jalan lain.",
  lambda: KR.height("3,5 m")())

# ---------------------------------------------------------------- rambu perintah (R)
S("lurus", "R", "Wajib lurus", "kendaraan wajib berjalan lurus", "Berjalan lurus; jangan belok.", ahead)
S("wajib-kiri", "R", "Wajib belok kiri", "kendaraan wajib belok kiri", "Belok ke kiri.", turn_left)
S("lajur-kiri", "R", "Wajib melewati sisi kiri", "kendaraan wajib melewati sisi kiri rambu", "Lewati pulau jalan atau rintangan dari sisi kiri.", keep_left)
S("bundaran", "R", "Wajib mengikuti arah bundaran", "kendaraan wajib mengitari bundaran searah jarum jam", "Masuk bundaran dan berputar searah jarum jam.", round_cw)
S("min-60", "R", "Batas kecepatan minimum 60 km/jam", "kendaraan wajib melaju paling lambat 60 km/jam", "Bila lalu lintas lancar, melaju 60 km/jam atau lebih.", min_speed(60))
S("lajur-motor", "R", "Lajur khusus sepeda motor", "lajur kiri ini khusus untuk sepeda motor", "Sepeda motor memakai lajur ini; mobil tidak masuk.", moto_lane)
S("lajur-bus", "R", "Lajur khusus bus", "lajur ini khusus untuk bus", "Kendaraan lain tidak boleh masuk lajur ini.", bus_lane)
S("putar-boleh", "R", "Tempat berputar balik", "kendaraan boleh berputar balik di sini", "Putar balik di sini setelah memastikan aman.", u_turn_ok)

# ---------------------------------------------------------------- rambu petunjuk (J)
S("satu-arah", "J", "Jalan satu arah", "jalan ini hanya untuk satu arah", "Berjalan hanya ke arah panah.", one_way)
S("penyeberangan", "J", "Tempat penyeberangan pejalan kaki", "di sini ada tempat penyeberangan pejalan kaki (zebra cross)", "Berhenti bila ada pejalan kaki yang menyeberang atau akan menyeberang.", zebra)
S("rumah-sakit", "J", "Rumah sakit", "di dekat sini ada rumah sakit", "Jalan dengan tenang dan jangan membunyikan klakson.", hospital)
S("spbu", "J", "Stasiun pengisian bahan bakar (SPBU)", "di dekat sini ada SPBU", "Ikuti arah ini bila perlu mengisi bahan bakar.", fuel)
S("tempat-parkir", "J", "Tempat parkir", "di sini ada tempat parkir", "Parkir di tempat yang disediakan.", parking)
S("pendahulu", "J", "Petunjuk arah", "menunjukkan arah ke kota atau tempat tujuan", "Pilih lajur sesuai arah tujuan sejak dini.", direction)
S("jalan-tol", "J", "Petunjuk jalan tol", "menunjukkan arah masuk jalan tol", "Siapkan kartu uang elektronik dan ikuti aturan jalan tol.", toll)

GROUP_NAMES = {"P": "rambu peringatan", "L": "rambu larangan", "R": "rambu perintah", "J": "rambu petunjuk"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='rambu lalu lintas'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='empat rambu A sampai D' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- lampu lalu lintas (vertikal: merah, kuning, hijau) ----------
LIGHTS = [
    ("merah", ["on", None, None], "lampu merah", "berhenti di belakang garis henti."),
    ("kuning", [None, "on", None], "lampu kuning menyala", "bersiap berhenti; berhenti di garis henti bila masih bisa berhenti dengan aman."),
    ("hijau", [None, None, "on"], "lampu hijau", "boleh berjalan dengan tetap memperhatikan pejalan kaki dan kendaraan lain."),
    ("kuning-kedip", [None, "flash", None], "lampu kuning berkedip", "berhati-hati, kurangi kecepatan, dan jalan dengan waspada."),
]


def light_svg(states):
    cols = [RED, "#ffb000", "#1aa64a"]
    g = rect(30, 4, 40, 112, "#222", r=6)
    for i, st in enumerate(states):
        cy = 24 + i * 36
        g += circ(50, cy, 13, cols[i] if st else "#3a3a3a")
        if st == "flash":
            for dx, dy in ((-17, -17), (17, -17), (-17, 17), (17, 17)):
                g += path("M%s %sL%s %s" % (n(50 + dx * 0.8), n(cy + dy * 0.8), n(50 + dx * 1.15), n(cy + dy * 1.15)), cols[i], 2.2, cap="round")
    return "<div class='qfig'><svg viewBox='0 0 100 120' width='110' role='img' aria-label='lampu lalu lintas'>%s</svg></div>" % g


# ---------- marka membujur (mobil biru berjalan ke atas di lajur kiri) ----------
CENTRE = {
    "utuh": ("garis utuh", "S", False),
    "ganda": ("garis ganda utuh", "SS", False),
    "putus": ("garis putus-putus", "B", True),
    "putus-utuh": ("garis ganda: garis putus-putus di sisi lajurmu dan garis utuh di sisi lain", "SB", True),
    "utuh-putus": ("garis ganda: garis utuh di sisi lajurmu dan garis putus-putus di sisi lain", "BS", False),
}


def centre_svg(kind):
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [96, 104]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        else:
            g += "<path d='M%d 0V160' stroke='#fff' stroke-width='3' stroke-dasharray='14 14'/>" % x
    g += rect(60, 112, 24, 36, "#2b6cb0", r=5) + rect(63, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(58, 30, 28, 46, "#7a5230", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='jalan dilihat dari atas'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
