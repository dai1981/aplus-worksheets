# -*- coding: utf-8 -*-
"""Bahasa Indonesia: fungsi soal（maker(R, …) → item）。suku kata, imbuhan meN-/ber-, kata baku, di/ke, huruf kapital, kalimat bertanda…"""
import re
from id_sci import it
from ela_common import item_cs


def b(w):
    return "<b>%s</b>" % w


def pick4(R, ans, wrong):
    w = []
    for x in wrong:
        if x != ans and x not in w:
            w.append(x)
    if len(w) < 3:
        return None
    return R.sample(w, 3)


def cap(s):
    return s[0].upper() + s[1:]


# ------------------------------------------------------------ huruf dan suku kata
VOKAL = "aiueo"
ABJAD = "abcdefghijklmnopqrstuvwxyz"


def huruf_next(R):
    i = R.randrange(0, 25)
    a = ABJAD[i + 1].upper()
    ws = pick4(R, a, [ABJAD[j].upper() for j in (i - 1, i, i + 2, i + 3) if 0 <= j < 26 and j != i + 1])
    return it("Huruf apa yang datang sesudah huruf %s?" % b(ABJAD[i].upper()), a, ws, "Urutan abjad: %s, %s." % (ABJAD[i].upper(), a)) if ws else None


def huruf_prev(R):
    i = R.randrange(1, 26)
    a = ABJAD[i - 1].upper()
    ws = pick4(R, a, [ABJAD[j].upper() for j in (i - 2, i, i + 1, i + 2) if 0 <= j < 26 and j != i - 1])
    return it("Huruf apa yang datang sebelum huruf %s?" % b(ABJAD[i].upper()), a, ws, "Urutan abjad: %s, %s." % (a, ABJAD[i].upper())) if ws else None


def abjad_first(R, words):
    ws = R.sample(words, 4)
    a = sorted(ws)[0]
    return it("Kata mana yang paling awal menurut urutan abjad?", a, [w for w in ws if w != a], "Menurut urutan abjad, %s paling awal." % a)


def huruf_awal(R, words):
    w = R.choice(words)
    a = w[0].upper()
    ws = pick4(R, a, R.sample([c.upper() for c in ABJAD if c.upper() != a], 6))
    return it("Kata %s diawali huruf apa?" % b(w), a, ws, "%s diawali huruf %s." % (cap(w), a))


def huruf_akhir(R, words):
    w = R.choice(words)
    a = w[-1].upper()
    ws = pick4(R, a, R.sample([c.upper() for c in ABJAD if c.upper() != a], 6))
    return it("Kata %s diakhiri huruf apa?" % b(w), a, ws, "%s diakhiri huruf %s." % (cap(w), a))


def vokal_count(R, words):
    w = R.choice(words)
    n = sum(1 for c in w if c in VOKAL)
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n + 3) if x > 0])
    v = ", ".join(c for c in w if c in VOKAL)
    return it("Berapa huruf vokal dalam kata %s?" % b(w), str(n), ws, "Huruf vokal dalam %s: %s." % (w, v)) if ws else None


def vokal_pick(R):
    a = R.choice(VOKAL).upper()
    ws = R.sample([c.upper() for c in ABJAD if c not in VOKAL], 3)
    return it("Manakah yang termasuk huruf vokal?", a, ws, "Huruf vokal ada lima: A, I, U, E, O.")


def konsonan_pick(R):
    a = R.choice([c for c in ABJAD if c not in VOKAL]).upper()
    ws = R.sample([c.upper() for c in VOKAL], 3)
    return it("Manakah yang termasuk huruf konsonan?", a, ws, "Selain A, I, U, E, O, semua huruf adalah konsonan.")


# kata dengan pemenggalan suku kata
SUKU = ["bu-ku", "ma-ta", "me-ja", "ku-da", "ba-tu", "sa-pi", "bo-la", "ka-ki", "ru-mah", "a-pel", "ga-jah", "ja-gung", "ke-la-pa",
        "se-ko-lah", "ku-cing", "pi-sang", "sa-pu", "ta-ngan", "ba-ju", "to-pi", "ke-li-nci", "pen-sil", "ba-yam", "nas-kah", "can-tik",
        "sem-bi-lan", "ma-ta-ha-ri", "ke-ra-jin-an", "pe-la-ngi", "ja-lan-an", "se-pe-da", "ke-re-ta", "ga-ram", "ta-man", "in-dah",
        "ma-kan", "mi-num", "pe-pa-ya", "se-mang-ka", "nya-nyi", "bu-nga", "pin-tu", "jen-de-la", "ki-ta", "ka-mus", "a-yam",
        "i-bu", "a-yah", "a-dik", "ka-kak", "ne-nek", "ka-kek", "pa-sar", "sa-wah", "gu-nung", "su-ngai", "pan-tai", "pu-lau",
        "ha-ri-mau", "ku-pu-ku-pu", "ber-sih", "ce-ri-ta", "la-pang-an", "a-ir", "la-ut", "ka-in", "bu-ah"]
SUKU = [w for w in SUKU if w != "ke-li-nci"] + ["ke-lin-ci"]


def kata(w):
    return w.replace("-", "")


def suku_count(R, words=SUKU):
    w = R.choice(words)
    n = w.count("-") + 1
    ws = pick4(R, str(n), [str(x) for x in (n - 1, n + 1, n + 2, n + 3) if x > 0])
    return it("Kata %s terdiri atas berapa suku kata?" % b(kata(w)), str(n), ws, "%s dipenggal %s, jadi ada %d suku kata." % (cap(kata(w)), w, n)) if ws else None


def _bad_splits(w):
    s = w.split("-")
    out = set()
    for i in range(len(s) - 1):
        a, c = s[i], s[i + 1]
        if c and c[0] not in VOKAL and len(c) > 1:
            out.add("-".join(s[:i] + [a + c[0], c[1:]] + s[i + 2:]))
        if a and a[-1] not in VOKAL and len(a) > 1:
            out.add("-".join(s[:i] + [a[:-1], a[-1] + c] + s[i + 2:]))
        out.add("-".join(s[:i] + [a + c] + s[i + 2:]))
    flat = kata(w)
    if len(s) == 2 and len(flat) >= 4:
        out.add(flat[0] + "-" + flat[1:])
        out.add(flat[:-1] + "-" + flat[-1])
    return sorted(x for x in out if x != w and "--" not in x and not x.startswith("-") and not x.endswith("-"))


def suku_split(R, words=SUKU):
    w = R.choice(words)
    ws = pick4(R, w, _bad_splits(w))
    return it("Pemenggalan suku kata %s yang benar adalah …" % b(kata(w)), w, ws, "Kata %s dipenggal %s." % (kata(w), w)) if ws else None


def suku_awal(R, words=SUKU):
    w = R.choice([x for x in words if "-" in x])
    a = w.split("-")[0]
    others = sorted({x.split("-")[0] for x in words} - {a})
    ws = R.sample(others, 3)
    return it("Suku kata pertama dari kata %s adalah …" % b(kata(w)), a, ws, "%s dipenggal %s. Suku kata pertamanya %s." % (cap(kata(w)), w, a))


# ------------------------------------------------------------ imbuhan meN-
MONO = {"cat", "tik", "lap", "bom", "pel", "rem", "las", "bor", "sah"}


def men(w):
    if w in MONO:
        return "menge" + w
    c = w[0]
    if c in VOKAL or c in "gh":
        return "meng" + w
    if c == "k":
        return "meng" + w[1:]
    if c == "p":
        return "mem" + w[1:]
    if c in "bfv":
        return "mem" + w
    if c == "t":
        return "men" + w[1:]
    if c in "dcjz":
        return "men" + w
    if c == "s":
        return "meny" + w[1:]
    return "me" + w


ME = ["baca", "beli", "bantu", "bawa", "buang", "pukul", "pakai", "pinjam", "potong", "pilih", "tulis", "tanam", "tolong", "tunggu",
      "tarik", "tangkap", "sapu", "siram", "simpan", "sobek", "kirim", "kupas", "kunci", "gambar", "goreng", "gunting",
      "gosok", "hitung", "hapus", "hias", "ambil", "ajar", "isi", "ukur", "olah", "angkat", "dengar", "dorong", "dapat", "cuci",
      "cari", "cium", "cetak", "jual", "jahit", "jemur", "jaga", "lempar", "lukis", "lipat", "masak", "minum", "rawat", "rangkai",
      "nyanyi", "warnai", "cat", "tik", "lap", "sikat", "tendang", "panjat", "kejar", "ikat", "ejek", "undang", "sebut", "tebak"]
ME_ART = {"baca": "membaca buku", "tulis": "menulis surat", "sapu": "menyapu lantai", "siram": "menyiram bunga", "cuci": "mencuci baju",
          "masak": "memasak nasi", "gambar": "menggambar rumah", "kirim": "mengirim surat", "potong": "memotong kue", "ambil": "mengambil buku"}


def _men_wrong(w):
    out = ["me" + w, "mem" + w, "men" + w, "meng" + w, "meny" + w, "mem" + w[1:], "men" + w[1:], "meng" + w[1:], "meny" + w[1:], "menge" + w]
    good = men(w)
    return [x for x in out if x != good and not x.startswith("menyy")]


def men_form(R, words=ME):
    w = R.choice(words)
    a = men(w)
    ws = pick4(R, a, _men_wrong(w))
    return it("Kata dasar %s mendapat awalan me-. Kata yang benar adalah …" % b(w), a, ws, "%s + me- → %s." % (w, a)) if ws else None


def men_base(R, words=ME):
    w = R.choice(words)
    f = men(w)
    cand = [f[2:], f[3:], f[4:], f[1:], f[5:]]
    ws = pick4(R, w, [x for x in cand if len(x) >= 2])
    return it("Kata %s berasal dari kata dasar …" % b(f), w, ws, "%s = me- + %s." % (cap(f), w)) if ws else None


def men_gap(R, rows):
    """rows: [(kalimat dengan ___, kata dasar)]"""
    s, w = R.choice(rows)
    a = men(w)
    ws = pick4(R, a, _men_wrong(w))
    return it("Lengkapi kalimat: %s (%s)" % (s, w), a, ws, "%s + me- → %s." % (w, a)) if ws else None


# ------------------------------------------------------------ imbuhan ber-
BER = [("main", "bermain"), ("lari", "berlari"), ("jalan", "berjalan"), ("sepeda", "bersepeda"), ("nyanyi", "bernyanyi"),
       ("teman", "berteman"), ("doa", "berdoa"), ("renang", "berenang"), ("kerja", "bekerja"), ("ternak", "beternak"),
       ("ajar", "belajar"), ("cerita", "bercerita"), ("kumpul", "berkumpul"), ("warna", "berwarna"), ("dua", "berdua"),
       ("tanya", "bertanya"), ("pikir", "berpikir"), ("hias", "berhias"), ("olahraga", "berolahraga"), ("sepatu", "bersepatu"),
       ("baju", "berbaju"), ("tiga", "bertiga"), ("telur", "bertelur"), ("buah", "berbuah"), ("bunga", "berbunga"),
       ("sedih", "bersedih"), ("tamu", "bertamu"), ("latih", "berlatih"), ("diskusi", "berdiskusi"), ("kebun", "berkebun"),
       ("dagang", "berdagang"), ("syukur", "bersyukur"), ("rumah", "berumah"), ("teriak", "berteriak"), ("istirahat", "beristirahat")]


def _ber_wrong(w, f):
    out = ["ber" + w, "be" + w, "bel" + w, "berr" + w, "bert" + w]
    return [x for x in out if x != f and not x.startswith("bertt")]


def ber_form(R):
    w, f = R.choice(BER)
    ws = pick4(R, f, _ber_wrong(w, f))
    return it("Kata dasar %s mendapat awalan ber-. Kata yang benar adalah …" % b(w), f, ws, "%s + ber- → %s." % (w, f)) if ws else None


def ber_base(R):
    w, f = R.choice(BER)
    cand = [f[2:], f[3:], f[1:], "r" + f[3:], f[4:]]
    ws = pick4(R, w, [x for x in cand if len(x) >= 2])
    return it("Kata %s berasal dari kata dasar …" % b(f), w, ws, "%s = ber- + %s." % (cap(f), w)) if ws else None


# ------------------------------------------------------------ kata baku
BAKU = [("apotek", "apotik"), ("aktivitas", "aktifitas"), ("analisis", "analisa"), ("antre", "antri"), ("atlet", "atlit"), ("cabai", "cabe"),
        ("cokelat", "coklat"), ("ijazah", "ijasah"), ("izin", "ijin"), ("jadwal", "jadual"), ("jenazah", "jenasah"), ("kualitas", "kwalitas"),
        ("karier", "karir"), ("kategori", "katagori"), ("khotbah", "kotbah"), ("konkret", "kongkrit"), ("kreatif", "kreatip"), ("lembap", "lembab"),
        ("nasihat", "nasehat"), ("praktik", "praktek"), ("risiko", "resiko"), ("sistem", "sistim"), ("sekadar", "sekedar"), ("silakan", "silahkan"),
        ("telur", "telor"), ("teknik", "tehnik"), ("utang", "hutang"), ("zaman", "jaman"), ("November", "Nopember"), ("Februari", "Pebruari"),
        ("ekstrem", "ekstrim"), ("objek", "obyek"), ("provinsi", "propinsi"), ("rezeki", "rejeki"), ("saksama", "seksama"), ("sopir", "supir"),
        ("teoretis", "teoritis"), ("terampil", "trampil"), ("hakikat", "hakekat"), ("kaidah", "kaedah"), ("frekuensi", "frekwensi"),
        ("kuitansi", "kwitansi"), ("Senin", "Senen"), ("Kamis", "Kemis"), ("Rabu", "Rebo"), ("imbau", "himbau"), ("andal", "handal"),
        ("embus", "hembus"), ("isap", "hisap"), ("jenderal", "jendral"), ("metode", "metoda"), ("napas", "nafas"), ("paham", "faham"),
        ("rapor", "raport"), ("sutra", "sutera"), ("kalender", "kalendar"), ("detail", "detil"), ("efektif", "efektip"), ("manajemen", "managemen"),
        ("miliar", "milyar"), ("nomor", "nomer"), ("persentase", "prosentase"), ("sertifikat", "sertipikat"), ("survei", "survey"),
        ("tauge", "toge"), ("ramadan", "ramadhan"), ("mengubah", "merubah"), ("standar", "standart"), ("kuno", "kuna"), ("tradisional", "tradisionil"),
        ("ubah", "rubah"), ("hipotesis", "hipotesa"), ("formal", "formil"), ("sistematis", "sistimatis"), ("diagnosis", "diagnosa"),
        ("musala", "mushola"), ("kaus", "kaos"), ("ambulans", "ambulan"), ("kantong", "kantung"), ("hierarki", "hirarki"), ("kosa kata", "kosakata")]
BAKU = [p for p in BAKU if p[0] not in ("kantong", "kosa kata", "ubah")]


def baku_pick(R, rows=BAKU):
    p = R.sample(rows, 4)
    a = p[0][0]
    return it("Manakah kata yang baku?", a, [x[1] for x in p[1:]], "%s adalah kata baku. Bentuk tidak bakunya %s." % (cap(a), p[0][1]))


def tidakbaku_pick(R, rows=BAKU):
    p = R.sample(rows, 4)
    a = p[0][1]
    return it("Manakah kata yang tidak baku?", a, [x[0] for x in p[1:]], "%s tidak baku. Yang baku adalah %s." % (cap(a), p[0][0]))


def salah_eja(w):
    """bentuk keliru yang mirip (untuk pengecoh): h di awal, kh/k, f/p, sy/s, z/j, ks/x, e/a, huruf ganda"""
    out = set()
    if w.startswith("h"):
        out.add(w[1:])
    elif w[0] in "aiueo":
        out.add("h" + w)
    for x, y in (("kh", "k"), ("f", "p"), ("p", "f"), ("sy", "s"), ("z", "j"), ("ks", "x"), ("ai", "e"), ("au", "o"),
                 ("e", "a"), ("a", "e"), ("i", "e"), ("u", "o"), ("o", "u"), ("v", "f"), ("q", "k")):
        i = w.find(x, 1)
        if i > 0:
            out.add(w[:i] + y + w[i + len(x):])
    for i in range(1, len(w) - 1):
        if w[i] not in "aiueo " and w[i - 1] in "aiueo" and w[i + 1] in "aiueo":
            out.add(w[:i] + w[i] + w[i:])
            break
    return out


def baku_of(R, rows=BAKU):
    g, bad = R.choice(rows)
    real = {x for p in rows for x in p}
    near = sorted(v for v in salah_eja(g) | salah_eja(bad) if v not in real and v != g and len(v) > 2)
    if len(near) < 2:
        return None
    ws = pick4(R, g, [bad] + R.sample(near, 2))
    return it("Bentuk baku dari kata %s adalah …" % b(bad), g, ws, "Yang baku adalah %s, bukan %s." % (g, bad)) if ws else None


# ------------------------------------------------------------ di dan ke: awalan atau kata depan
# (sebelum, kata, sesudah, terpisah?)
DI = [("Ibu memasak", "dapur", ".", True), ("Kami bermain", "lapangan", ".", True), ("Buku itu", "baca", " oleh Rina.", False),
      ("Adik tidur", "kamar", ".", True), ("Surat itu", "kirim", " kemarin.", False), ("Ayah bekerja", "kantor", ".", True),
      ("Tanaman itu", "siram", " setiap pagi.", False), ("Kucing tidur", "bawah", " meja.", True), ("Rumah nenek", "cat", " warna biru.", False),
      ("Kami menginap", "hotel", ".", True), ("Sampah harus", "buang", " ke tempatnya.", False), ("Bola itu", "tendang", " oleh Budi.", False),
      ("Burung bertengger", "atas", " pohon.", True), ("Paman tinggal", "Medan", ".", True), ("Kue itu", "bagi", " sama rata.", False),
      ("Mobil diparkir", "depan", " rumah.", True), ("Lantai kelas", "sapu", " oleh petugas piket.", False), ("Kami berkemah", "hutan", ".", True),
      ("Pintu itu", "kunci", " oleh Pak Satpam.", False), ("Ikan hidup", "air", ".", True), ("Hadiah itu", "bungkus", " dengan kertas merah.", False),
      ("Bendera", "kibarkan", " setiap Senin.", False), ("Nenek duduk", "teras", ".", True), ("Soal itu", "kerjakan", " dengan teliti.", False),
      ("Kakak belajar", "perpustakaan", ".", True), ("Baju itu", "jemur", " di halaman.", False), ("Petani menanam padi", "sawah", ".", True),
      ("Nama saya", "panggil", " oleh guru.", False), ("Toko itu ada", "seberang", " jalan.", True), ("Lukisan itu", "pajang", " di dinding.", False),
      ("Kami makan siang", "kantin", ".", True), ("Jalan itu", "perbaiki", " tahun ini.", False)]
KE = [("Kami pergi", "pasar", ".", True), ("Adik", "hujanan", " sepulang sekolah.", False), ("Ayah berangkat", "kantor", ".", True),
      ("Budi terpilih menjadi", "tua", " kelas.", False), ("Kakak pindah", "Bandung", ".", True), ("Rina pergi", "sekolah", " naik sepeda.", True),
      ("Ia meraih juara", "dua", ".", False), ("Kami berlibur", "Bali", ".", True),
      ("Bola itu menggelinding", "bawah", " meja.", True), ("Paman", "tinggalan", " bus pagi.", False), ("Kami naik", "atas", " bukit.", True),
      ("Tulisannya", "lihatan", " rapi.", False), ("Nenek pulang", "desa", ".", True), ("Kami datang", "rumah", " Dina.", True),
      ("Hari", "tiga", " kami ke museum.", False), ("Adik", "takutan", " melihat petir.", False), ("Burung terbang", "selatan", ".", True)]


def _join(r, w, pre):
    a, wd, z, sep = r
    return "%s %s%s%s%s" % (a, pre, " " if w else "", wd, z)


def dike_right(R, rows, pre):
    rs = R.sample(rows, 4)
    a = _join(rs[0], rs[0][3], pre)
    ws = [_join(r, not r[3], pre) for r in rs[1:]]
    e = "‘%s’ di sini %s, jadi ditulis %s." % (pre + (" " if rs[0][3] else "") + rs[0][1], "kata depan (menunjukkan tempat atau arah)" if rs[0][3] else "awalan", "terpisah" if rs[0][3] else "serangkai")
    return it("Penulisan ‘%s’ yang benar terdapat pada kalimat …" % pre, a, ws, e)


def dike_wrong(R, rows, pre):
    rs = R.sample(rows, 4)
    a = _join(rs[0], not rs[0][3], pre)
    ws = [_join(r, r[3], pre) for r in rs[1:]]
    good = pre + (" " if rs[0][3] else "") + rs[0][1]
    return it("Penulisan ‘%s’ yang salah terdapat pada kalimat …" % pre, a, ws, "Seharusnya ditulis %s." % b(good))


def dike_kind(R, rows, pre):
    r = R.choice(rows)
    w = pre + (" " if r[3] else "") + r[1]
    a = "kata depan, ditulis terpisah" if r[3] else "awalan, ditulis serangkai"
    ws = ["kata depan, ditulis serangkai", "awalan, ditulis terpisah", "kata depan, ditulis terpisah", "awalan, ditulis serangkai"]
    return it("Pada kalimat ‘%s’, kata %s termasuk …" % (_join(r, r[3], pre), b(w)), a, [x for x in ws if x != a], "%s menunjukkan %s." % (cap(w), "tempat atau arah, jadi kata depan" if r[3] else "kata kerja atau bentukan kata, jadi awalan"))


# ------------------------------------------------------------ huruf kapital: kalimat dengan [Nama] (nama diri)
NAMA = re.compile(r"\[([^\]]+)\]")


def _plain(s):
    return NAMA.sub(lambda m: m.group(1), s)


def kapital_variants(s):
    good = _plain(s)
    out = set()
    names = NAMA.findall(s)
    for n in names:
        out.add(NAMA.sub(lambda m: m.group(1).lower() if m.group(1) == n else m.group(1), s))
    words = re.sub(NAMA, "", s).split()
    plain = good.split()
    for i, w in enumerate(plain):
        if i > 0 and w[0].islower() and w.strip(".,?!") in words and len(w) > 3:
            out.add(" ".join(plain[:i] + [w[0].upper() + w[1:]] + plain[i + 1:]))
    out.add(good[0].lower() + good[1:])
    return good, sorted(x for x in out if x != good)


def kapital_right(R, rows):
    s = R.choice(rows)
    g, bad = kapital_variants(s)
    ws = pick4(R, g, bad)
    return item_cs("Kalimat yang penulisan huruf kapitalnya benar adalah …", g, ws, "Huruf kapital dipakai di awal kalimat dan pada nama diri: %s." % ", ".join(NAMA.findall(s))) if ws else None


def kapital_wrong(R, rows):
    rs = R.sample(rows, 4)
    g, bad = kapital_variants(rs[0])
    a = R.choice(bad)
    return item_cs("Kalimat yang penulisan huruf kapitalnya salah adalah …", a, [_plain(r) for r in rs[1:]], "Yang benar: %s" % g)


# ------------------------------------------------------------ kalimat bertanda: [kata|label]
MARK = re.compile(r"\[([^\]|]+)\|([a-z]+)\]")


def strip(s):
    return MARK.sub(lambda m: m.group(1), s)


def chunks(s):
    return [(m.group(1), m.group(2)) for m in MARK.finditer(s)]


def mark_find(R, rows, ask, stem="Manakah %s dalam kalimat berikut? %s"):
    """ask: label → 'subjek'"""
    s = R.choice(rows)
    ch = chunks(s)
    labs = [l for _, l in ch if l in ask]
    if not labs:
        return None
    lab = R.choice(labs)
    ans = [t for t, l in ch if l == lab][0]
    same = {w for t, l in ch if l == lab for w in t.split()}
    other = [t for t, l in ch if l != lab]
    words = [w.strip(",.?!") for w in strip(s).split() if w.strip(",.?!") not in same and len(w.strip(",.?!")) > 2]
    ws = pick4(R, ans, other + [w for w in words if w.lower() not in {o.lower() for o in other}])
    if not ws:
        return None
    return it(stem % (ask[lab], strip(s)), ans, ws, "%s: %s." % (cap(ask[lab]), ans))


def mark_name(R, rows, labels, extra=()):
    s = R.choice(rows)
    ch = [(t, l) for t, l in chunks(s) if l in labels]
    if not ch:
        return None
    t, l = R.choice(ch)
    q = MARK.sub(lambda m: "<u>%s</u>" % m.group(1) if m.group(1) == t and m.group(2) == l else m.group(1), s)
    ws = pick4(R, labels[l], [labels[x] for x in labels if labels[x] != labels[l]] + [x for x in extra if x != labels[l]])
    if not ws:
        return None
    return it("Kata atau kelompok kata yang bergaris bawah adalah … %s" % q, labels[l], ws, "‘%s’ adalah %s." % (t, labels[l]))


# ------------------------------------------------------------ umum
def gap(R, rows):
    """rows: [(kalimat dengan ___, jawaban, [salah…], penjelasan)]"""
    q, a, bad, e = R.choice(rows)
    ws = pick4(R, a, bad)
    return it(q, a, ws, e) if ws else None


def spell(R, rows, stem="Kata manakah yang penulisannya benar?"):
    good, bad = R.choice(rows)
    ws = pick4(R, good, bad)
    return it(stem, good, ws, "Yang benar: %s." % good) if ws else None


def pick_one(R, good, bad, stem, e="{a}"):
    """pilih satu dari daftar benar, tiga dari daftar salah"""
    a = R.choice(good)
    return it(stem, a, R.sample(bad, 3), e.format(a=a))


# ------------------------------------------------------------ paragraf: kalimat utama dan ide pokok
def para_q(R, paras, kind):
    """paras: [(kalimat utama, [3 kalimat penjelas], ide pokok)]。kind: utama / ide / letak"""
    i = R.randrange(len(paras))
    top, sup, ide = paras[i]
    ded = R.random() < 0.5
    if ded:
        body = [top] + sup
    else:
        t = "Jadi, " + top[0].lower() + top[1:]
        body = sup + [t]
        top = t
    para = "<span class='pas'>%s</span>" % " ".join(body)
    if kind == "utama":
        return it("Bacalah paragraf berikut. %s Kalimat utama paragraf tersebut adalah …" % para, top, sup, "Kalimat utama berisi gagasan pokok. Kalimat lainnya menjelaskan gagasan itu.")
    if kind == "ide":
        others = [p[2] for j, p in enumerate(paras) if j != i]
        return it("Bacalah paragraf berikut. %s Ide pokok paragraf tersebut adalah …" % para, ide, R.sample(others, 3), "Ide pokoknya: %s." % ide)
    a = "di awal paragraf (deduktif)" if ded else "di akhir paragraf (induktif)"
    ws = ["di awal paragraf (deduktif)", "di akhir paragraf (induktif)", "di tengah paragraf", "tidak ada kalimat utama"]
    return it("Bacalah paragraf berikut. %s Letak kalimat utama paragraf tersebut adalah …" % para, a, [w for w in ws if w != a],
              "Kalimat utama (%s) ada %s." % (top.rstrip("."), a.split(" (")[0]))


# ------------------------------------------------------------ suku kata dalam larik
def syll_word(w):
    w = re.sub(r"[^a-zé]", "", w.lower())
    n = sum(1 for c in w if c in VOKAL)
    if re.search(r"(ai|au|oi)$", w):
        n -= 1
    return max(n, 1) if w else 0


def syll_line(line):
    return sum(syll_word(w) for w in line.split())


def larik_syll(R, lines):
    ln = R.choice(lines)
    n = syll_line(ln)
    ws = pick4(R, str(n), [str(x) for x in (n - 2, n - 1, n + 1, n + 2)])
    return it("Berapa jumlah suku kata pada larik ‘%s’?" % ln.rstrip(",."), str(n), ws, "Larik itu terdiri atas %d suku kata." % n) if ws else None


def pantun_q(R, rows, kind=None):
    """rows: [(4 larik, jenis atau None, sajak atau None)]"""
    lines, jenis, sajak = R.choice(rows)
    text = "<span class='pas'>%s</span>" % "<br>".join(lines)
    kinds = ["isi", "sampiran"] + (["jenis"] if jenis else []) + (["sajak"] if sajak else [])
    k = kind if kind in kinds else R.choice(kinds)
    if kind and kind not in kinds:
        return None
    if k == "isi":
        a = " ".join(lines[2:])
        ws = [" ".join(lines[:2]), lines[0] + " " + lines[2], lines[1] + " " + lines[3]]
        return it("Bacalah pantun berikut. %s Isi pantun tersebut terdapat pada …" % text, a, ws, "Isi pantun ada pada larik ketiga dan keempat.")
    if k == "sampiran":
        a = " ".join(lines[:2])
        ws = [" ".join(lines[2:]), lines[0] + " " + lines[2], lines[1] + " " + lines[3]]
        return it("Bacalah pantun berikut. %s Sampiran pantun tersebut adalah …" % text, a, ws, "Sampiran ada pada larik pertama dan kedua.")
    if k == "jenis":
        ws = [x for x in ("pantun nasihat", "pantun jenaka", "pantun teka-teki", "pantun agama", "pantun perpisahan") if x != jenis]
        return it("Bacalah pantun berikut. %s Pantun tersebut termasuk …" % text, jenis, R.sample(ws, 3), "Isinya menunjukkan bahwa ini %s." % jenis)
    ws = [x for x in ("a-b-a-b", "a-a-b-b", "a-b-b-a", "a-a-a-a") if x != sajak]
    return it("Bacalah pantun berikut. %s Sajak (rima) pantun tersebut adalah …" % text, sajak, ws, "Bunyi akhir larik 1 sama dengan larik 3, dan larik 2 sama dengan larik 4: %s." % sajak if sajak == "a-b-a-b" else "Sajaknya %s." % sajak)


# ------------------------------------------------------------ kalimat langsung: tanda baca
def langsung_variants(s):
    """s: Ibu berkata, “Ayo makan.”"""
    m = re.match(r"^(.*?), “(.)(.*?)([.?!])”$", s)
    if not m:
        return []
    a, f, rest, p = m.groups()
    out = ["%s “%s%s%s”" % (a, f, rest, p), "%s, “%s%s%s”" % (a, f.lower(), rest, p), "%s, “%s%s”%s" % (a, f, rest, p), "%s, %s%s%s" % (a, f, rest, p)]
    return [x for x in out if x != s]


def langsung_q(R, rows):
    s = R.choice(rows)
    ws = pick4(R, s, langsung_variants(s))
    if not ws:
        return None
    return item_cs("Penulisan kalimat langsung yang benar adalah …", s, ws, "Kalimat langsung: koma sebelum petik, petik dibuka, huruf kapital di awal ucapan, tanda baca akhir di dalam petik.")


# ------------------------------------------------------------ pe-an dan ke-an
PEAN = ["tulis", "kirim", "bangun", "baca", "jual", "beli", "siram", "pandang", "dengar", "ambil", "umum", "terbang", "tanam", "hitung",
        "didik", "gambar", "cuci", "lukis", "simpan", "potong", "hapus", "cetak", "bayar", "pilih", "ukur", "ajar"]
PEAN_SP = {"ajar": "pelajaran"}


def pean(w):
    return PEAN_SP.get(w) or "pe" + men(w)[2:] + "an"


def pean_form(R):
    w = R.choice(PEAN)
    a = pean(w)
    ws = pick4(R, a, ["pe" + x[2:] + "an" for x in _men_wrong(w)] + ["per" + w + "an", "pe" + w + "an"])
    return it("Kata dasar %s mendapat imbuhan pe-an. Kata yang benar adalah …" % b(w), a, ws, "%s + pe-an → %s." % (w, a)) if ws else None


def pean_base(R):
    w = R.choice(PEAN)
    f = pean(w)
    cand = [f[2:-2], f[3:-2], f[4:-2], f[1:-2], f[:-2]]
    ws = pick4(R, w, [x for x in cand if len(x) >= 2])
    return it("Kata %s berasal dari kata dasar …" % b(f), w, ws, "%s = pe-an + %s." % (cap(f), w)) if ws else None
