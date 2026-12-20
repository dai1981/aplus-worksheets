# -*- coding: utf-8 -*-
"""Soal bergambar untuk latihan ujian teori SIM (drv.py id): rambu, lampu lalu lintas, marka."""
from sci_common import item
import id_drv_signs as S
from us_dmv import near, dot

KINDS = ["rambu peringatan", "rambu larangan", "rambu perintah", "rambu petunjuk"]
LET = "ABCD"


def kind(k):
    return S.GROUP_NAMES[S.SIGNS[k]["group"]]


def nm(k):
    return "rambu ‘%s’" % S.SIGNS[k]["name"]


def cap(t):
    return t[:1].upper() + t[1:]


def meaning(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["meaning"]
        w = near(R, [S.SIGNS[x]["meaning"] for x in pool if x != k], a)
        if not w:
            return None
        q = R.choice(["Apa arti rambu ini?", "Rambu ini memberi tahu apa?", "Arti rambu ini yang benar adalah …"])
        return item(S.one(k) + q, dot(cap(a)), [dot(cap(x)) for x in w], "Ini %s. Artinya: %s." % (nm(k), a))
    return f


def action(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["action"]
        w = near(R, [S.SIGNS[x]["action"] for x in pool if x != k and S.SIGNS[x]["action"] != a], a)
        if not w:
            return None
        q = R.choice(["Apa yang sebaiknya kamu lakukan saat melihat rambu ini?", "Tindakan pengemudi yang benar saat melihat rambu ini adalah …",
                      "Di tempat dengan rambu ini, apa yang harus dilakukan pengemudi?"])
        return item(S.one(k) + q, a, w, "%s: %s. Jadi: %s" % (cap(nm(k)), S.SIGNS[k]["meaning"], a))
    return f


def name(keys, pool=None):
    pool = pool or keys

    def f(R, lv):
        k = R.choice(keys)
        a = S.SIGNS[k]["name"]
        w = near(R, [S.SIGNS[x]["name"] for x in pool if x != k], a)
        if not w:
            return None
        return item(S.one(k) + R.choice(["Apa nama rambu ini?", "Rambu ini disebut …"]), a, w,
                    "Ini %s. Artinya: %s." % (nm(k), S.SIGNS[k]["meaning"]))
    return f


def group_of(keys):
    def f(R, lv):
        k = R.choice(keys)
        a = kind(k)
        w = [x for x in KINDS if x != a]
        return item(S.one(k) + "Rambu ini termasuk golongan apa?", cap(a), [cap(x) for x in w],
                    "%s termasuk %s. Rambu peringatan berbentuk belah ketupat kuning, rambu larangan bertepi merah, "
                    "rambu perintah berwarna biru dan bulat, rambu petunjuk berbentuk persegi biru atau hijau." % (cap(nm(k)), a))
    return f


def pick(keys, pool, per=4):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        others = [x for x in pool if x != k and S.SIGNS[x]["meaning"] != S.SIGNS[k]["meaning"]]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        i = order.index(k)
        it = item("Rambu mana yang artinya: %s?%s" % (S.SIGNS[k]["meaning"], S.board(order)), LET[i],
                  [x for x in LET if x != LET[i]],
                  "Jawaban %s: %s. Lainnya: %s." % (LET[i], nm(k), ", ".join("%s %s" % (LET[j], nm(x)) for j, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def odd_kind(keys, pool, per=3):
    used = {}

    def f(R, lv):
        k = R.choice(keys)
        if used.get(k, 0) >= per:
            return None
        kk = kind(k)
        others = [x for x in pool if kind(x) != kk]
        order = [k] + R.sample(others, 3)
        R.shuffle(order)
        i = order.index(k)
        it = item("Manakah yang termasuk %s?%s" % (kk, S.board(order)), LET[i], [x for x in LET if x != LET[i]],
                  "Jawaban %s: %s, termasuk %s. %s" % (LET[i], nm(k), kk, " ".join("%s: %s." % (LET[j], kind(x)) for j, x in enumerate(order) if x != k)))
        it["key"] = ",".join(order)
        used[k] = used.get(k, 0) + 1
        return it
    return f


def pair(keys, per=6):
    used = {}

    def f(R, lv):
        a, b = R.sample(keys, 2)
        if used.get(a, 0) >= per or used.get(b, 0) >= per:
            return None
        ma, mb = S.SIGNS[a]["name"], S.SIGNS[b]["name"]
        o1, o2 = R.sample([S.SIGNS[x]["name"] for x in keys if x not in (a, b)], 2)
        ans = "1: %s; 2: %s" % (ma, mb)
        w = ["1: %s; 2: %s" % (mb, ma), "1: %s; 2: %s" % (ma, o1), "1: %s; 2: %s" % (o2, mb)]
        svg = ("<div class='qfig'><svg viewBox='0 0 210 128' class='nv' role='img' aria-label='dua rambu' data-pf='lg'>"
               "<g>%s</g><g transform='translate(110 0)'>%s</g>%s%s</svg></div>" % (S.sign(a), S.sign(b), S.T(50, 122, "1", 16, "#333"), S.T(160, 122, "2", 16, "#333")))
        it = item("Pasangan nama yang benar untuk rambu 1 dan rambu 2 adalah …" + svg, ans, w,
                  "Rambu 1: %s, artinya %s. Rambu 2: %s, artinya %s." % (nm(a), S.SIGNS[a]["meaning"], nm(b), S.SIGNS[b]["meaning"]))
        it["key"] = a + "," + b
        used[a] = used.get(a, 0) + 1
        used[b] = used.get(b, 0) + 1
        return it
    return f


SHAPES = [("belah ketupat berwarna kuning dengan lambang hitam", "rambu peringatan yang memberi tahu bahaya di depan"),
          ("lingkaran putih bertepi merah", "rambu larangan yang melarang atau membatasi sesuatu"),
          ("lingkaran biru dengan lambang putih", "rambu perintah yang wajib diikuti"),
          ("segi delapan merah bertuliskan STOP", "rambu larangan yang mewajibkan berhenti"),
          ("segitiga terbalik bertepi merah", "rambu larangan yang mewajibkan memberi jalan"),
          ("persegi berwarna hijau", "rambu petunjuk arah ke kota atau jalan tol")]
MARKS = [("garis utuh membujur", "pengemudi dilarang melintasi garis itu"),
         ("garis putus-putus membujur", "pengemudi boleh melintasi garis itu bila aman"),
         ("garis ganda utuh", "pengemudi sama sekali dilarang melintasi kedua garis itu"),
         ("garis melintang utuh di depan lampu lalu lintas", "garis henti; kendaraan berhenti di belakang garis itu"),
         ("garis-garis putih sejajar melintang jalan (zebra cross)", "tempat penyeberangan pejalan kaki"),
         ("garis kuning berbiku-biku di tepi jalan", "dilarang parkir di sepanjang garis itu")]


def shape(R, lv):
    if R.random() < 0.5:
        s, m = R.choice(SHAPES)
        w = [x[1] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        if R.random() < 0.5:
            return item("Rambu yang berbentuk %s adalah …" % s, cap(m), [cap(x) for x in w[:3]], "Rambu berbentuk %s adalah %s." % (s, m))
        w = [x[0] for x in SHAPES if x[0] != s]
        R.shuffle(w)
        return item("Seperti apa bentuk %s?" % m, cap(s), [cap(x) for x in w[:3]], "%s berbentuk %s." % (cap(m), s))
    s, m = R.choice(MARKS)
    if R.random() < 0.5:
        w = [x[1] for x in MARKS if x[0] != s]
        R.shuffle(w)
        return item("Apa arti marka berupa %s?" % s, cap(m), [cap(x) for x in w[:3]], "Marka berupa %s: %s." % (s, m))
    w = [x[0] for x in MARKS if x[0] != s]
    R.shuffle(w)
    return item("Marka mana yang artinya: %s?" % m, cap(s), [cap(x) for x in w[:3]], "Marka berupa %s: %s." % (s, m))


def lights(R, lv):
    key, st, nmz, act = R.choice(S.LIGHTS)
    if R.random() < 0.6:
        w = near(R, [cap(x[3]) for x in S.LIGHTS if x[0] != key] + ["Tambah kecepatan agar lewat sebelum lampu berubah."], cap(act))
        return item(S.light_svg(st) + "Lampu lalu lintas menyala seperti gambar. Apa yang harus dilakukan pengemudi?", cap(act), w,
                    "Gambar: %s. Pengemudi %s" % (nmz, act))
    w = [cap(x[2]) for x in S.LIGHTS if x[0] != key]
    R.shuffle(w)
    return item(S.light_svg(st) + "Lampu lalu lintas pada gambar menunjukkan apa?", cap(nmz), w[:3], "Gambar: %s. Pengemudi %s" % (nmz, act))


def centre(R, lv):
    k = R.choice(list(S.CENTRE))
    ok = S.may_cross(k)
    a = "Boleh, setelah memastikan jalur kanan kosong" if ok else "Tidak boleh"
    w = ["Tidak boleh", "Boleh, setelah memastikan jalur kanan kosong",
         "Boleh, asal membunyikan klakson panjang", "Boleh, asal menyalakan lampu hazard"]
    w = [x for x in w if x != a]
    return item(S.centre_svg(k) + "Mobil biru berjalan di belakang truk yang lambat. Di tengah jalan ada %s. "
                "Bolehkah mobil biru melintasi garis itu untuk mendahului?" % S.CENTRE[k][0], a, w,
                "Garis putus-putus boleh dilintasi bila aman. Garis utuh tidak boleh dilintasi. "
                "Bila ada dua garis berdampingan, ikuti garis yang ada di sisi lajurmu.")


def line_name(R, lv):
    k = R.choice(list(S.CENTRE))
    a = S.CENTRE[k][0]
    w = [S.CENTRE[x][0] for x in S.CENTRE if x != k and S.CENTRE[x][1] != S.CENTRE[k][1][::-1]]
    R.shuffle(w)
    return item(S.centre_svg(k) + "Mobil biru berjalan ke atas di lajur kiri. Garis di tengah jalan itu adalah …", cap(a), [cap(x) for x in w[:3]],
                "Garis pada gambar adalah %s. %s" % (a, "Garis itu boleh dilintasi bila aman." if S.may_cross(k) else "Garis itu tidak boleh dilintasi."))
