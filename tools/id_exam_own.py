# -*- coding: utf-8 -*-
"""UTBK/TKA: soal buatan sendiri untuk id_exam.py (kind "x").
Penalaran Umum: silogisme, implikasi, pola bilangan dan huruf, analogi, perbandingan P dan Q, urutan.
Pengetahuan dan Pemahaman Umum: sinonim, antonim, makna kata dalam konteks, hubungan makna.
Biologi: persilangan, golongan darah, Hardy–Weinberg, kromosom, piramida energi.
Setiap fungsi: fn(R, lv) -> item atau None (lv 0..1 = tingkat kesulitan)."""
from fractions import Fraction
from id_sci import it


def _w(R, a, pool, n=3):
    w = []
    for x in R.sample(pool, len(pool)):
        if x != a and x not in w:
            w.append(x)
        if len(w) == n:
            return w
    return None


def _mk(q, a, wrongs, e):
    if not wrongs or len(set(wrongs + [a])) < 4:
        return None
    return it(q, a, wrongs[:3], e)


# ============================================================ PENALARAN UMUM: deduktif
GRUP = ["peserta lomba debat", "anggota klub sains", "pemegang kartu perpustakaan", "penerima beasiswa", "relawan bank sampah", "pengurus OSIS",
        "siswa kelas unggulan", "pemain tim futsal", "anggota paduan suara", "peserta seleksi olimpiade", "petugas upacara", "pengunjung pameran buku",
        "anggota pramuka", "juara kelas", "pembaca majalah sekolah"]
ORANG = ["Rani", "Dimas", "Sinta", "Bayu", "Putri", "Fajar", "Nadia", "Arif", "Lestari", "Yoga"]
NOSIM = "Tidak dapat ditarik simpulan yang pasti."


def silogisme(R, lv):
    A, B, C = R.sample(GRUP, 3)
    x = R.choice(ORANG)
    k = R.randrange(7 if lv > 0.4 else 5)
    if k == 0:
        q = "Semua %s adalah %s. Semua %s adalah %s." % (A, B, B, C)
        a = "Semua %s adalah %s." % (A, C)
        w = ["Semua %s adalah %s." % (C, A), "Tidak ada %s yang merupakan %s." % (A, C), "Sebagian %s bukan %s." % (A, C)]
        e = "A ⊂ B dan B ⊂ C, maka A ⊂ C."
    elif k == 1:
        q = "Semua %s adalah %s. %s adalah %s." % (A, B, x, A)
        a = "%s adalah %s." % (x, B)
        w = ["%s bukan %s." % (x, B), "Semua %s adalah %s." % (B, A), "%s mungkin bukan %s." % (x, A)]
        e = "%s termasuk %s, dan semua %s adalah %s." % (x, A, A, B)
    elif k == 2:
        q = "Tidak ada %s yang merupakan %s. Semua %s adalah %s." % (A, B, C, A)
        a = "Tidak ada %s yang merupakan %s." % (C, B)
        w = ["Semua %s adalah %s." % (C, B), "Sebagian %s adalah %s." % (C, B), "Semua %s adalah %s." % (B, C)]
        e = "Semua %s termasuk %s, sedangkan %s tidak ada yang %s." % (C, A, A, B)
    elif k == 3:
        q = "Semua %s adalah %s. Sebagian %s adalah %s." % (A, B, C, A)
        a = "Sebagian %s adalah %s." % (C, B)
        w = ["Semua %s adalah %s." % (C, B), "Tidak ada %s yang merupakan %s." % (C, B), "Semua %s adalah %s." % (B, C)]
        e = "Sebagian %s termasuk %s, dan semua %s adalah %s." % (C, A, A, B)
    elif k == 4:
        q = "Semua %s adalah %s. %s bukan %s." % (A, B, x, B)
        a = "%s bukan %s." % (x, A)
        w = ["%s adalah %s." % (x, A), "Semua %s adalah %s." % (B, A), "%s adalah %s." % (x, B)]
        e = "Jika %s termasuk %s, ia pasti %s. Karena bukan %s, ia bukan %s." % (x, A, B, B, A)
    elif k == 5:
        q = "Semua %s adalah %s. Sebagian %s adalah %s." % (A, B, B, C)
        a = NOSIM
        w = ["Sebagian %s adalah %s." % (A, C), "Semua %s adalah %s." % (A, C), "Tidak ada %s yang merupakan %s." % (A, C)]
        e = "Sebagian %s yang merupakan %s belum tentu termasuk %s, jadi tidak ada simpulan yang pasti." % (B, C, A)
    else:
        q = "Semua %s adalah %s. %s adalah %s." % (A, B, x, B)
        a = NOSIM
        w = ["%s adalah %s." % (x, A), "%s bukan %s." % (x, A), "Semua %s adalah %s." % (B, A)]
        e = "%s termasuk %s, tetapi belum tentu termasuk %s." % (x, B, A)
    return _mk("Perhatikan premis berikut. %s Simpulan yang tepat adalah …" % q, a, w, e)


PQ = [("hujan turun", "hujan tidak turun", "jalan menjadi licin", "jalan tidak licin"), ("Rani rajin berlatih", "Rani tidak rajin berlatih", "Rani memenangi lomba", "Rani tidak memenangi lomba"),
      ("harga bahan bakar naik", "harga bahan bakar tidak naik", "ongkos angkutan naik", "ongkos angkutan tidak naik"), ("listrik padam", "listrik tidak padam", "pompa air berhenti", "pompa air tidak berhenti"),
      ("Bayu bangun pagi", "Bayu tidak bangun pagi", "Bayu tiba tepat waktu", "Bayu tidak tiba tepat waktu"), ("tanaman disiram", "tanaman tidak disiram", "tanaman tumbuh subur", "tanaman tidak tumbuh subur"),
      ("toko itu buka", "toko itu tidak buka", "lampunya menyala", "lampunya tidak menyala"), ("sungai meluap", "sungai tidak meluap", "sawah tergenang", "sawah tidak tergenang"),
      ("Putri lulus seleksi", "Putri tidak lulus seleksi", "Putri mengikuti pelatihan", "Putri tidak mengikuti pelatihan"), ("permintaan naik", "permintaan tidak naik", "harga barang naik", "harga barang tidak naik"),
      ("jalan macet", "jalan tidak macet", "bus terlambat", "bus tidak terlambat"), ("kelas bersih", "kelas tidak bersih", "siswa nyaman belajar", "siswa tidak nyaman belajar")]


def implikasi(R, lv):
    p, np_, q, nq = R.choice(PQ)
    k = R.randrange(6 if lv > 0.35 else 3)
    if k == 0:
        return _mk("Jika %s, maka %s. Ternyata %s. Simpulan yang sah adalah …" % (p, q, p), q[0].upper() + q[1:] + ".", [nq.capitalize() + ".", np_.capitalize() + ".", NOSIM], "Modus ponens: p benar, maka q benar.")
    if k == 1:
        return _mk("Jika %s, maka %s. Ternyata %s. Simpulan yang sah adalah …" % (p, q, nq), np_[0].upper() + np_[1:] + ".", [p.capitalize() + ".", q.capitalize() + ".", NOSIM], "Modus tollens: q salah, maka p salah.")
    if k == 2:
        return _mk("Pernyataan manakah yang setara (ekuivalen) dengan ‘Jika %s, maka %s’?" % (p, q), "Jika %s, maka %s." % (nq, np_),
                   ["Jika %s, maka %s." % (q, p), "Jika %s, maka %s." % (np_, nq), "%s dan %s." % (p.capitalize(), nq)], "Kontraposisi: jika tidak q, maka tidak p.")
    if k == 3:
        return _mk("Negasi dari pernyataan ‘Jika %s, maka %s’ adalah …" % (p, q), "%s dan %s." % (p.capitalize(), nq),
                   ["Jika %s, maka %s." % (np_, nq), "%s dan %s." % (np_.capitalize(), q), "Jika %s, maka %s." % (p, nq)], "Negasi dari p ⇒ q adalah p dan tidak q.")
    if k == 4:
        return _mk("Jika %s, maka %s. Ternyata %s. Simpulan yang sah adalah …" % (p, q, q), NOSIM, [p.capitalize() + ".", np_.capitalize() + ".", nq.capitalize() + "."],
                   "q benar tidak berarti p benar (kesalahan menegaskan konsekuen).")
    p2, np2, r, nr = R.choice([x for x in PQ if x[0] != p])
    return _mk("Jika %s, maka %s. Jika %s, maka %s. Pernyataan manakah yang dapat disimpulkan?" % (p, q, q, r), "Jika %s, maka %s." % (p, r),
               ["Jika %s, maka %s." % (r, p), "Jika %s, maka %s." % (np_, nr), "%s dan %s." % (p.capitalize(), nr)], "Silogisme: p ⇒ q dan q ⇒ r, maka p ⇒ r.")


# ============================================================ PENALARAN UMUM: induktif
def _num(n):
    return ("−" if n < 0 else "") + "{:,}".format(abs(n)).replace(",", ".")


def pola_bilangan(R, lv):
    k = R.randrange(3 + int(lv * 4))
    if k == 0:
        a, d = R.randint(2, 30), R.choice([x for x in range(-9, 13) if x])
        s = [a + d * i for i in range(6)]
        e = "Selalu bertambah %d." % d if d > 0 else "Selalu berkurang %d." % -d
    elif k == 1:
        a, r = R.randint(1, 6), R.choice([2, 3])
        s = [a * r ** i for i in range(6)]
        e = "Setiap suku dikali %d." % r
    elif k == 2:
        a, d1 = R.randint(1, 10), R.randint(1, 4)
        s, x, d = [a], a, d1
        for _ in range(5):
            x += d
            d += 1
            s.append(x)
        e = "Selisihnya bertambah satu: %s." % ", ".join(str(s[i + 1] - s[i]) for i in range(5))
    elif k == 3:
        a, b = R.randint(1, 9), R.randint(10, 30)
        da, db = R.randint(2, 5), R.choice([-3, -2, 2, 3, 4])
        s = []
        for i in range(3):
            s += [a + da * i, b + db * i]
        e = "Dua pola berselang-seling: %s dan %s." % (", ".join(map(str, s[::2])), ", ".join(map(str, s[1::2])))
    elif k == 4:
        c = R.randint(0, 5)
        s = [i * i + c for i in range(1, 7)]
        e = "Bilangan kuadrat ditambah %d." % c
    elif k == 5:
        a, b = R.randint(1, 5), R.randint(1, 6)
        s = [a, b]
        for _ in range(4):
            s.append(s[-1] + s[-2])
        e = "Setiap suku adalah jumlah dua suku sebelumnya."
    else:
        a, m, c = R.randint(1, 4), 2, R.choice([1, 2, -1])
        s = [a]
        for _ in range(5):
            s.append(s[-1] * m + c)
        e = "Setiap suku dikali 2 lalu %s %d." % ("ditambah" if c > 0 else "dikurangi", abs(c))
    ans = s[-1]
    shown = s[:-1]
    wrong = [ans + 1, ans - 1, ans + (s[-2] - s[-3]), 2 * s[-2] - s[-3] if 2 * s[-2] - s[-3] != ans else ans + 2, ans + 2]
    w = []
    for x in wrong:
        if x != ans and x not in w:
            w.append(x)
    return _mk("Bilangan berikutnya dari pola %s, … adalah …" % ", ".join(_num(x) for x in shown), _num(ans), [_num(x) for x in w[:3]], e + " Jawabannya %s." % _num(ans))


ABJ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def pola_huruf(R, lv):
    k = R.randrange(3 if lv < 0.5 else 4)
    if k == 0:
        st, d = R.randrange(0, 8), R.randint(2, 4)
        idx = [st + d * i for i in range(6)]
        e = "Setiap huruf melompat %d posisi." % d
    elif k == 1:
        st = R.randrange(0, 6)
        idx, x, d = [st], st, 1
        for _ in range(5):
            x += d
            d += 1
            idx.append(x)
        e = "Lompatannya bertambah: 1, 2, 3, 4, 5."
    elif k == 2:
        st = R.randrange(18, 26)
        d = R.randint(2, 3)
        idx = [st - d * i for i in range(6)]
        e = "Huruf mundur %d posisi." % d
    else:
        a, b = R.randrange(0, 5), R.randrange(12, 18)
        idx = []
        for i in range(3):
            idx += [a + 2 * i, b + 3 * i]
        e = "Dua pola berselang-seling: maju 2 dan maju 3."
    if min(idx) < 0 or max(idx) > 25:
        return None
    ans = ABJ[idx[-1]]
    w = [ABJ[i] for i in (idx[-1] + 1, idx[-1] - 1, idx[-1] + 2, idx[-2] + 1) if 0 <= i < 26 and ABJ[i] != ans]
    w = list(dict.fromkeys(w))
    return _mk("Huruf berikutnya dari pola %s, … adalah …" % ", ".join(ABJ[i] for i in idx[:-1]), ans, w, e)


ANALOGI = [("dokter : rumah sakit", "guru : sekolah", ["guru : murid", "guru : buku", "guru : kapur"], "tempat bekerja"),
           ("pena : menulis", "gunting : memotong", ["gunting : kertas", "gunting : tajam", "gunting : penjahit"], "alat dan kegunaannya"),
           ("padi : beras", "kedelai : tempe", ["kedelai : petani", "kedelai : sawah", "kedelai : biji"], "bahan dan hasil olahannya"),
           ("haus : minum", "lapar : makan", ["lapar : perut", "lapar : nasi", "lapar : kenyang"], "keadaan dan tindakan untuk mengatasinya"),
           ("panas : dingin", "terang : gelap", ["terang : lampu", "terang : siang", "terang : cahaya"], "lawan kata"),
           ("pilot : pesawat", "nakhoda : kapal", ["nakhoda : laut", "nakhoda : pelabuhan", "nakhoda : penumpang"], "pengemudi dan kendaraannya"),
           ("mawar : bunga", "kakaktua : burung", ["kakaktua : sangkar", "kakaktua : bulu", "kakaktua : terbang"], "jenis dan golongannya"),
           ("kayu : meja", "benang : kain", ["benang : jarum", "benang : penjahit", "benang : warna"], "bahan dan barang jadinya"),
           ("termometer : suhu", "barometer : tekanan udara", ["barometer : cuaca", "barometer : raksa", "barometer : alat"], "alat dan besaran yang diukur"),
           ("lebah : madu", "sapi : susu", ["sapi : rumput", "sapi : kandang", "sapi : petani"], "hewan dan hasilnya"),
           ("roda : mobil", "sayap : pesawat", ["sayap : burung", "sayap : terbang", "sayap : pilot"], "bagian dan keseluruhan"),
           ("rajin : pandai", "boros : miskin", ["boros : kaya", "boros : hemat", "boros : uang"], "sebab dan akibat"),
           ("api : panas", "es : dingin", ["es : air", "es : beku", "es : kulkas"], "benda dan sifatnya"),
           ("petani : cangkul", "nelayan : jala", ["nelayan : ikan", "nelayan : laut", "nelayan : perahu layar"], "pekerja dan alat utamanya"),
           ("hakim : pengadilan", "apoteker : apotek", ["apoteker : obat", "apoteker : resep", "apoteker : dokter"], "tempat bekerja"),
           ("bulan : bumi", "bumi : matahari", ["bumi : bulan", "bumi : bintang", "bumi : langit"], "benda dan yang dikelilinginya"),
           ("detik : menit", "menit : jam", ["menit : hari", "menit : waktu", "menit : jarum"], "satuan dan satuan yang lebih besar"),
           ("penyair : puisi", "komponis : lagu", ["komponis : penyanyi", "komponis : piano", "komponis : nada"], "pencipta dan karyanya"),
           ("air : haus", "obat : sakit", ["obat : dokter", "obat : pil", "obat : apotek"], "pengatasi dan masalahnya"),
           ("kaki : sepatu", "kepala : topi", ["kepala : rambut", "kepala : otak", "kepala : leher"], "bagian tubuh dan pelindungnya"),
           ("buku : perpustakaan", "lukisan : galeri", ["lukisan : pelukis", "lukisan : kanvas", "lukisan : warna"], "benda dan tempat penyimpanannya"),
           ("ulat : kupu-kupu", "berudu : katak", ["berudu : kolam", "berudu : air", "berudu : telur"], "tahap awal dan bentuk dewasa"),
           ("gelap : pelita", "bodoh : ilmu", ["bodoh : sekolah", "bodoh : malas", "bodoh : pintar"], "kekurangan dan pengatasinya"),
           ("arsitek : gedung", "insinyur : jembatan", ["insinyur : mesin hitung", "insinyur : kampus", "insinyur : helm"], "perancang dan hasil rancangannya")]


def analogi(R, lv):
    a, b, w, rel = R.choice(ANALOGI)
    if R.random() < 0.5:
        return _mk("Pasangan kata yang hubungannya sama dengan ‘%s’ adalah …" % a, b, w, "Hubungannya: %s." % rel)
    x, y = b.split(" : ")
    others = [r[1].split(" : ")[1] for r in ANALOGI if r[1] != b]
    ws = [v.split(" : ")[1] for v in w] + others
    w2 = []
    for v in ws:
        if v != y and v not in w2:
            w2.append(v)
    return _mk("%s = %s : …" % (a, x), y, w2[:3], "Hubungannya: %s, jadi %s : %s." % (rel, x, y))


PQ_OPT = ["P > Q", "P < Q", "P = Q", "Hubungan P dan Q tidak dapat ditentukan"]


def pq(R, lv):
    k = R.randrange(7)
    if k == 0:
        a, b, c = R.randint(1, 18) * 5, R.randint(2, 40) * 10, R.randint(1, 18) * 5
        P, Q = Fraction(a * b, 100), Fraction(c * b, 100)
        txt = "P = %d%% dari %d<br>Q = %d%% dari %d" % (a, b, c, b)
    elif k == 1:
        n1, d1, n2, d2 = R.randint(1, 8), R.randint(2, 9), R.randint(1, 8), R.randint(2, 9)
        if n1 >= d1 or n2 >= d2:
            return None
        P, Q = Fraction(n1, d1), Fraction(n2, d2)
        txt = "P = %d/%d<br>Q = %d/%d" % (n1, d1, n2, d2)
    elif k == 2:
        a, b = R.randint(2, 5), R.randint(2, 5)
        m, n = R.randint(2, 6), R.randint(2, 6)
        P, Q = a ** m, b ** n
        txt = "P = %d<sup>%d</sup><br>Q = %d<sup>%d</sup>" % (a, m, b, n)
    elif k == 3:
        xs = [R.randint(50, 95) for _ in range(4)]
        P = Fraction(sum(xs), 4)
        Q = R.choice([int(P), int(P) + 1, P]) if P.denominator > 1 else R.choice([P, P + 1, P - 1])
        txt = "Nilai ulangan Rani: %s.<br>P = rata-rata nilai Rani<br>Q = %s" % (", ".join(map(str, xs)), str(Q).replace(".", ","))
    elif k == 4:
        lo = R.choice([0, 1])
        txt = "x adalah bilangan real dengan x &gt; %d.<br>P = x²<br>Q = x" % lo
        P, Q = (2, 1) if lo == 1 else (None, None)
    elif k == 5:
        y = R.randint(2, 9)
        x = y + R.choice([-2, -1, 0, 1, 2])
        txt = "x + %d = %d<br>P = x<br>Q = %d" % (y, x + y, y)
        P, Q = x, y
    else:
        n = R.randint(5, 30)
        b = R.randint(2, 6)
        txt = "Harga %d buku adalah Rp%s.<br>P = harga 1 buku<br>Q = Rp%s" % (b, _num(n * b * 1000), _num(R.choice([n, n + 1, n - 1]) * 1000))
        P, Q = n * 1000, int(txt.split("Q = Rp")[1].replace(".", ""))
    if P is None:
        a, e = PQ_OPT[3], "Untuk 0 < x < 1, x² < x; untuk x > 1, x² > x. Jadi hubungannya tidak pasti."
    else:
        a = PQ_OPT[0] if P > Q else PQ_OPT[1] if P < Q else PQ_OPT[2]
        e = "P = %s dan Q = %s." % (_frac(P), _frac(Q))
    return it("Berdasarkan informasi berikut, manakah hubungan yang benar antara P dan Q?<br>%s" % txt, a, [x for x in PQ_OPT if x != a], e)


def _frac(x):
    x = Fraction(x)
    if x.denominator == 1:
        return _num(x.numerator)
    return ("%.3f" % float(x)).rstrip("0").replace(".", ",")


TINGGI = [("lebih tinggi daripada", "paling tinggi", "paling pendek"), ("lebih cepat daripada", "paling cepat", "paling lambat"),
          ("lebih tua daripada", "paling tua", "paling muda"), ("lebih berat daripada", "paling berat", "paling ringan")]


def urutan(R, lv):
    n = 4 if lv < 0.5 else 5
    ps = R.sample(list("KLMNPQRSTUVW"), n)
    rel, top, bot = R.choice(TINGGI)
    pairs = [(ps[i], ps[i + 1]) for i in range(n - 1)]
    R.shuffle(pairs)
    facts = " ".join("%s %s %s." % (a, rel, b) for a, b in pairs)
    k = R.randrange(3)
    if k == 0:
        return _mk("%s Siapakah yang %s?" % (facts, top), ps[0], R.sample(ps[1:], 3), "Urutan: %s." % " – ".join(ps))
    if k == 1:
        return _mk("%s Siapakah yang %s?" % (facts, bot), ps[-1], R.sample(ps[:-1], 3), "Urutan: %s." % " – ".join(ps))
    i = R.randrange(1, n - 1)
    return _mk("%s Siapakah yang berada di urutan ke-%d dari yang %s?" % (facts, i + 1, top), ps[i], R.sample([p for p in ps if p != ps[i]], 3),
               "Urutan: %s." % " – ".join(ps))


# ============================================================ PENGETAHUAN DAN PEMAHAMAN UMUM
SINONIM = [("abstrak", "tidak berwujud"), ("akurat", "tepat"), ("ambigu", "bermakna ganda"), ("anjuran", "saran"), ("bias", "berat sebelah"), ("defisit", "kekurangan"),
           ("dominan", "menonjol"), ("efisien", "hemat"), ("eksplisit", "tersurat"), ("implisit", "tersirat"), ("elegan", "anggun"), ("fiktif", "khayalan"),
           ("fluktuasi", "naik turun"), ("frustrasi", "putus asa"), ("hipotesis", "dugaan sementara"), ("ilegal", "tidak sah"), ("imbas", "pengaruh"), ("insentif", "perangsang"),
           ("intensif", "sungguh-sungguh"), ("kendala", "hambatan"), ("kompeten", "cakap"), ("konkret", "nyata"), ("kontras", "bertentangan"), ("kredibel", "dapat dipercaya"),
           ("lugas", "apa adanya"), ("mitigasi", "pengurangan risiko"), ("nirlaba", "tidak mencari untung"), ("nisbi", "relatif"), ("otentik", "asli"), ("prestise", "wibawa"),
           ("prioritas", "yang didahulukan"), ("proaktif", "giat berinisiatif"), ("rasional", "masuk akal"), ("relevan", "berkaitan"), ("rentan", "mudah terkena"), ("sahih", "benar"),
           ("signifikan", "berarti"), ("simultan", "serentak"), ("spontan", "serta-merta"), ("stagnan", "tidak bergerak"), ("subsidi", "bantuan dana"), ("valid", "sahih"),
           ("vakum", "kosong"), ("verifikasi", "pemeriksaan"), ("vital", "sangat penting"), ("wacana", "gagasan"), ("ilusi", "khayalan"), ("kultur", "budaya"),
           ("kurasi", "pemilihan cermat"), ("niscaya", "pasti"), ("paradigma", "kerangka berpikir"), ("tendensi", "kecenderungan"), ("utopia", "angan-angan"), ("galat", "kesalahan")]
ANTONIM = [("abstrak", "konkret"), ("absolut", "relatif"), ("agresif", "pasif"), ("ambigu", "jelas"), ("defisit", "surplus"), ("eksplisit", "implisit"), ("ekspor", "impor"),
           ("eksternal", "internal"), ("fiksi", "fakta"), ("heterogen", "homogen"), ("ilegal", "legal"), ("inflasi", "deflasi"), ("kontra", "pro"), ("makro", "mikro"),
           ("maksimum", "minimum"), ("mayoritas", "minoritas"), ("modern", "tradisional"), ("objektif", "subjektif"), ("optimis", "pesimis"), ("permanen", "sementara"),
           ("positif", "negatif"), ("produsen", "konsumen"), ("rasional", "irasional"), ("sinonim", "antonim"), ("statis", "dinamis"), ("teoretis", "praktis"),
           ("transparan", "tertutup"), ("vertikal", "horizontal"), ("induktif", "deduktif"), ("konvergen", "divergen"), ("kuantitatif", "kualitatif"), ("aktif", "pasif"),
           ("ekstrovert", "introvert"), ("analog", "digital"), ("primer", "sekunder"), ("formal", "informal"), ("lazim", "janggal"), ("sukarela", "terpaksa"), ("hulu", "hilir"), ("pasang", "surut")]
KONTEKS = [("Kaki gunung itu dipenuhi kebun teh.", "kaki", "bagian bawah", ["anggota tubuh untuk berjalan", "satuan panjang", "penopang meja"]),
           ("Ibu membeli kepala ikan untuk dimasak.", "kepala", "bagian tubuh paling atas", ["pemimpin", "bagian awal", "akal pikiran"]),
           ("Kepala sekolah memimpin upacara.", "kepala", "pemimpin", ["bagian tubuh paling atas", "bagian awal", "otak"]),
           ("Ia bekerja keras sebagai tulang punggung keluarga.", "tulang punggung", "pencari nafkah utama", ["bagian rangka tubuh", "orang yang sakit", "anggota termuda"]),
           ("Harga cabai sedang naik daun.", "naik daun", "sedang meningkat atau populer", ["memanjat pohon", "rusak", "turun drastis"]),
           ("Para pejabat itu bermain mata dengan pengusaha.", "bermain mata", "bersekongkol diam-diam", ["berkedip-kedip", "bermain bersama anak", "melihat dengan teliti"]),
           ("Rencana itu masih di atas kertas.", "di atas kertas", "baru berupa rencana", ["sudah selesai", "tertulis rapi", "sangat mahal"]),
           ("Ia membanting tulang demi sekolah adiknya.", "membanting tulang", "bekerja sangat keras", ["memukul tulang", "berolahraga", "marah besar"]),
           ("Bisa ular itu sangat berbahaya.", "bisa", "racun", ["mampu", "boleh", "sempat"]),
           ("Kami bisa menyelesaikan tugas ini hari ini.", "bisa", "mampu", ["racun", "luka", "harus"]),
           ("Ia menabung di bank setiap bulan.", "bank", "lembaga keuangan", ["tempat duduk panjang", "gudang", "pasar"]),
           ("Data itu disimpan di bank data perpustakaan.", "bank data", "tempat penyimpanan data", ["lembaga keuangan", "buku tabungan", "kantor pos"]),
           ("Badan pengawas itu memeriksa laporan keuangan.", "badan", "lembaga", ["tubuh", "bagian tengah", "ukuran besar"]),
           ("Badannya lemas setelah berlari.", "badan", "tubuh", ["lembaga", "organisasi", "bagian buku"]),
           ("Ia berhasil menarik perhatian juri.", "menarik", "memikat", ["menghela", "mengambil uang", "menyeret"]),
           ("Petugas menarik pajak dari para pedagang.", "menarik", "memungut", ["memikat", "menyeret", "mengundurkan"]),
           ("Gagasan itu menjadi buah bibir masyarakat.", "buah bibir", "bahan pembicaraan", ["makanan kesukaan", "hasil panen", "pujian palsu"]),
           ("Anak itu menjadi buah hati keluarganya.", "buah hati", "anak yang disayangi", ["buah yang manis", "hadiah", "jantung"]),
           ("Ia hanya menjadi kambing hitam dalam kasus itu.", "kambing hitam", "orang yang disalahkan", ["hewan peliharaan", "orang yang beruntung", "saksi utama"]),
           ("Pidato itu menyulut semangat para pemuda.", "menyulut", "membangkitkan", ["membakar rumah", "memadamkan", "menurunkan"]),
           ("Ekonomi negara itu sedang lesu.", "lesu", "tidak bergairah", ["lelah sekali", "berkembang pesat", "sangat sehat"]),
           ("Ia tinggi hati sejak menjadi juara.", "tinggi hati", "sombong", ["bertubuh tinggi", "baik hati", "bersemangat"]),
           ("Rumah itu dijual dengan harga miring.", "harga miring", "harga murah", ["harga tidak jelas", "harga mahal", "harga tetap"]),
           ("Ia pulang dengan tangan hampa.", "tangan hampa", "tanpa hasil", ["tangan kosong karena sakit", "membawa banyak barang", "tangan bersih"])]
HUBUNGAN = [("mawar – bunga", "hiponimi (jenis dan golongannya)"), ("kakaktua – burung", "hiponimi (jenis dan golongannya)"), ("bayam – sayuran", "hiponimi (jenis dan golongannya)"),
            ("biola – alat musik", "hiponimi (jenis dan golongannya)"), ("pandai – pintar", "sinonimi (persamaan makna)"), ("bohong – dusta", "sinonimi (persamaan makna)"),
            ("ajar – didik", "sinonimi (persamaan makna)"), ("mulai – awal", "sinonimi (persamaan makna)"), ("naik – turun", "antonimi (lawan makna)"), ("jual – beli", "antonimi (lawan makna)"),
            ("guru – murid", "antonimi (lawan makna)"), ("luas – sempit", "antonimi (lawan makna)"), ("bang (kakak) – bank (lembaga)", "homofon (bunyi sama, tulisan dan makna berbeda)"),
            ("sanksi (hukuman) – sangsi (ragu)", "homofon (bunyi sama, tulisan dan makna berbeda)"), ("massa (orang banyak) – masa (waktu)", "homofon (bunyi sama, tulisan dan makna berbeda)"),
            ("apel (buah) – apel (upacara)", "homonim (tulisan dan bunyi sama, makna berbeda)"), ("bisa (racun) – bisa (mampu)", "homonim (tulisan dan bunyi sama, makna berbeda)"),
            ("genting (atap) – genting (gawat)", "homonim (tulisan dan bunyi sama, makna berbeda)"), ("teras (inti kayu) – teras (beranda)", "homonim (tulisan dan bunyi sama, makna berbeda)")]
REL = sorted({r for _, r in HUBUNGAN})


def sinonim(R, lv):
    w, a = R.choice(SINONIM)
    ws = _w(R, a, [b for x, b in SINONIM if x != w and b != a])
    return _mk("Sinonim kata ‘%s’ adalah …" % w, a, ws, "‘%s’ bermakna %s." % (w, a))


def antonim(R, lv):
    w, a = R.choice(ANTONIM)
    if R.random() < 0.5:
        w, a = a, w
    pool = [b for x, b in ANTONIM if b != a and x != w] + [x for x, b in ANTONIM if x != a and b != w]
    ws = _w(R, a, sorted(set(pool)))
    return _mk("Antonim kata ‘%s’ adalah …" % w, a, ws, "Lawan kata ‘%s’ adalah ‘%s’." % (w, a))


def konteks(R, lv):
    s, w, a, wr = R.choice(KONTEKS)
    return _mk("Makna kata ‘%s’ dalam kalimat ‘%s’ adalah …" % (w, s.rstrip(".")), a, list(wr), "Dalam kalimat itu, ‘%s’ berarti %s." % (w, a))


def hubungan(R, lv):
    p, r = R.choice(HUBUNGAN)
    if R.random() < 0.5:
        return _mk("Hubungan makna pasangan kata ‘%s’ adalah …" % p, r, [x for x in REL if x != r][:3] if len(REL) == 4 else _w(R, r, REL), "‘%s’: %s." % (p, r))
    good = [x for x, y in HUBUNGAN if y == r]
    a = R.choice(good)
    ws = _w(R, a, [x for x, y in HUBUNGAN if y != r])
    return _mk("Pasangan kata manakah yang termasuk %s?" % r, a, ws, "‘%s’ termasuk %s." % (a, r))


# ============================================================ BIOLOGI: hitungan
SIFAT = [("bunga merah", "bunga putih", "M", "m"), ("batang tinggi", "batang pendek", "T", "t"), ("biji bulat", "biji keriput", "B", "b"), ("buah manis", "buah asam", "R", "r")]


def genetika(R, lv):
    (d1, r1, A, a), (d2, r2, Bb, b) = R.sample(SIFAT, 2)
    k = R.randrange(6)
    n = R.choice([80, 120, 160, 200, 240, 320, 400, 480])
    if k == 0:
        return _mk("Tanaman %s heterozigot (%s%s) disilangkan dengan sesamanya. Berapa perbandingan fenotipe keturunannya (%s : %s)?" % (d1, A, a, d1, r1), "3 : 1", ["1 : 2 : 1", "1 : 1", "9 : 3 : 3 : 1"],
                   "%s%s × %s%s menghasilkan %s%s : %s%s : %s%s = 1 : 2 : 1, sehingga fenotipe dominan : resesif = 3 : 1." % (A, a, A, a, A, A, A, a, a, a))
    if k == 1:
        return _mk("Tanaman %s%s disilangkan dengan %s%s. Berapa perbandingan genotipe keturunannya (%s%s : %s%s : %s%s)?" % (A, a, A, a, A, A, A, a, a, a), "1 : 2 : 1", ["3 : 1", "1 : 1", "2 : 1 : 1"],
                   "Kotak Punnett memberi %s%s, %s%s, %s%s, %s%s." % (A, A, A, a, a, A, a, a))
    if k == 2:
        x = n // 2
        return _mk("Tanaman %s heterozigot (%s%s) disilangkan dengan tanaman %s (%s%s). Dari %d keturunan, berapa yang diperkirakan ber%s?" % (d1, A, a, r1, a, a, n, r1.split()[0]),
                   str(x), [str(n // 4), str(3 * n // 4), str(n)], "%s%s × %s%s = 1 %s%s : 1 %s%s, jadi setengahnya: %d." % (A, a, a, a, A, a, a, a, x))
    m = R.choice([160, 320, 480, 640, 800])
    if k == 3:
        x = 9 * m // 16
        return _mk("Tanaman %s%s%s%s (%s, %s) disilangkan dengan sesamanya. Dari %d keturunan, berapa yang %s dan %s?" % (A, a, Bb, b, d1, d2, m, d1, d2),
                   str(x), [str(3 * m // 16), str(m // 16), str(m // 4)], "Dihibrid heterozigot × heterozigot memberi 9 : 3 : 3 : 1; dominan-dominan = 9/16 × %d = %d." % (m, x))
    if k == 4:
        x = m // 16
        y = 3 * m // 16
        if R.random() < 0.5:
            return _mk("Persilangan %s%s%s%s × %s%s%s%s menghasilkan %d keturunan. Berapa yang %s dan %s?" % (A, a, Bb, b, A, a, Bb, b, m, r1, r2), str(x), [str(9 * m // 16), str(y), str(m // 4)],
                       "Resesif-resesif = 1/16 × %d = %d." % (m, x))
        return _mk("Persilangan %s%s%s%s × %s%s%s%s menghasilkan %d keturunan. Berapa yang %s dan %s?" % (A, a, Bb, b, A, a, Bb, b, m, d1, r2), str(y), [str(9 * m // 16), str(x), str(m // 4)],
                   "Dominan-resesif = 3/16 × %d = %d." % (m, y))
    return _mk("Pada bunga pukul empat, merah (MM) dan putih (mm) bersifat intermediet sehingga Mm berwarna merah muda. Persilangan Mm × Mm menghasilkan %d keturunan. Berapa yang berwarna merah muda?" % n,
               str(n // 2), [str(n // 4), str(3 * n // 4), str(n)], "Mm × Mm = 1 MM : 2 Mm : 1 mm; merah muda = 2/4 × %d = %d." % (n, n // 2))


DARAH = {"A": ["IAIA", "IAi"], "B": ["IBIB", "IBi"], "AB": ["IAIB"], "O": ["ii"]}


def _child(g1, g2):
    a1 = [g1[:2], g1[2:]]
    a2 = [g2[:2], g2[2:]]
    out = {}
    for x in a1:
        for y in a2:
            s = {x, y}
            t = "AB" if s == {"IA", "IB"} else "A" if "IA" in s else "B" if "IB" in s else "O"
            out[t] = out.get(t, 0) + Fraction(1, 4)
    return out


def _gs(g):
    return g.replace("IA", "I<sup>A</sup>").replace("IB", "I<sup>B</sup>").replace("i", "I<sup>O</sup>").replace("I<sup>O</sup>I<sup>O</sup>", "I<sup>O</sup>I<sup>O</sup>")


def golongan_darah(R, lv):
    gs = ["IAIA", "IAi", "IBIB", "IBi", "IAIB", "ii"]
    g1, g2 = R.sample(gs, 2)
    ch = _child(g1, g2)
    if R.random() < 0.5:
        a = ", ".join(sorted(ch))
        allg = ["A", "B", "AB", "O"]
        w = [", ".join(sorted(R.sample(allg, R.randint(1, 4)))) for _ in range(12)]
        ws = _w(R, a, sorted(set(w)))
        return _mk("Ayah bergenotipe %s dan ibu bergenotipe %s. Golongan darah apa saja yang mungkin dimiliki anaknya?" % (_gs(g1), _gs(g2)), a, ws, "Kombinasi alel menghasilkan golongan %s." % a)
    t = R.choice(sorted(ch))
    p = ch[t]
    pc = "%d%%" % int(p * 100)
    ws = _w(R, pc, ["0%", "25%", "50%", "75%", "100%"])
    return _mk("Ayah bergenotipe %s dan ibu bergenotipe %s. Berapa peluang anaknya bergolongan darah %s?" % (_gs(g1), _gs(g2), t), pc, ws, "Dari empat kombinasi alel yang sama besar peluangnya, golongan %s muncul %s." % (t, pc))


def hardy(R, lv):
    q = R.choice([Fraction(1, 10), Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 4)])
    p = 1 - q
    N = R.choice([1000, 2000, 5000, 10000])
    k = R.randrange(3)
    pct = lambda x: ("%g" % float(x * 100)).replace(".", ",") + "%"
    if k == 0:
        return _mk("Dalam populasi seimbang Hardy–Weinberg, %s individu bersifat resesif (aa). Berapa frekuensi alel a?" % pct(q * q), str(float(q)).replace(".", ","),
                   [str(float(q * q)).replace(".", ","), str(float(p)).replace(".", ","), str(float(2 * p * q)).replace(".", ",")], "q² = %s, jadi q = √q² = %s." % (str(float(q * q)).replace(".", ","), str(float(q)).replace(".", ",")))
    if k == 1:
        x = int(2 * p * q * N)
        return _mk("Frekuensi alel a dalam populasi %s orang adalah %s. Menurut hukum Hardy–Weinberg, berapa orang yang heterozigot (Aa)?" % (_num(N), str(float(q)).replace(".", ",")), _num(x),
                   [_num(int(q * q * N)), _num(int(p * p * N)), _num(int(p * q * N))], "2pq × N = 2 × %s × %s × %s = %s." % (str(float(p)).replace(".", ","), str(float(q)).replace(".", ","), _num(N), _num(x)))
    x = int(q * q * N)
    return _mk("Frekuensi alel resesif dalam populasi %s orang adalah %s. Berapa orang yang diperkirakan bergenotipe aa?" % (_num(N), str(float(q)).replace(".", ",")), _num(x),
               [_num(int(2 * p * q * N)), _num(int(q * N)), _num(int(p * p * N))], "q² × N = %s." % _num(x))


ORG = [("manusia", 46), ("kucing", 38), ("anjing", 78), ("padi", 24), ("jagung", 20), ("lalat buah", 8), ("sapi", 60), ("ayam", 78)]


def kromosom(R, lv):
    o, d = R.choice(ORG)
    k = R.randrange(4)
    if k == 0:
        return _mk("Sel tubuh %s memiliki %d kromosom (2n). Berapa kromosom dalam sel gametnya?" % (o, d), str(d // 2), [str(d), str(d * 2), str(d // 4)], "Meiosis menghasilkan sel haploid (n) = %d." % (d // 2))
    if k == 1:
        return _mk("Sel tubuh %s memiliki %d kromosom. Berapa kromosom pada setiap sel anak hasil mitosis?" % (o, d), str(d), [str(d // 2), str(d * 2), str(d // 4)], "Mitosis menghasilkan sel anak yang identik: %d kromosom." % d)
    if k == 2:
        return _mk("Satu sel induk mengalami meiosis lengkap. Berapa sel anak yang dihasilkan?", "4", ["2", "1", "8"], "Meiosis I menghasilkan 2 sel, meiosis II menghasilkan 4 sel haploid.") if R.random() < 0.3 else \
            _mk("Satu sel %s (2n = %d) membelah secara mitosis tiga kali berturut-turut. Berapa sel yang dihasilkan?" % (o, d), "8", ["6", "3", "16"], "Setiap mitosis menggandakan jumlah sel: 2 × 2 × 2 = 8.")
    return _mk("Sel sperma %s memiliki %d kromosom. Berapa kromosom pada zigot hasil pembuahan?" % (o, d // 2), str(d), [str(d // 2), str(d * 2), str(d // 4)], "Sperma (n) + ovum (n) = zigot 2n = %d." % d)


def piramida(R, lv):
    E = R.choice([10000, 20000, 50000, 80000, 100000, 200000, 500000])
    t = R.randint(1, 3)
    x = E // 10 ** t
    lv_name = {1: "konsumen tingkat I", 2: "konsumen tingkat II", 3: "konsumen tingkat III"}[t]
    return _mk("Produsen dalam suatu ekosistem menyimpan energi %s kkal. Jika hanya 10%% energi berpindah ke setiap tingkat trofik berikutnya, berapa energi yang diterima %s?" % (_num(E), lv_name),
               _num(x) + " kkal", [_num(x * 10) + " kkal", _num(max(x // 10, 1)) + " kkal", _num(E - E // 10) + " kkal"], "Setiap tingkat hanya menerima 10%%: %s ÷ 10 pangkat %d = %s kkal." % (_num(E), t, _num(x)))


# ============================================================ teks pelajaran untuk unit yang seluruhnya buatan sendiri
TEXTS = {
    "deduktif": (["Penalaran deduktif menarik simpulan khusus dari pernyataan umum (premis). Simpulan harus pasti benar jika premisnya benar.",
                  "Pola silogisme: Semua A adalah B; semua B adalah C; jadi semua A adalah C. Jika ada kata sebagian atau premisnya tidak menghubungkan kelompok, simpulan bisa tidak pasti.",
                  "Implikasi ‘jika p, maka q’: modus ponens (p, jadi q), modus tollens (tidak q, jadi tidak p), kontraposisi (jika tidak q, maka tidak p), dan negasinya (p dan tidak q)."],
                 [("Semua pengurus OSIS adalah anggota pramuka. Dimas pengurus OSIS. Simpulan?", ["Dimas termasuk kelompok pengurus OSIS.", "Semua pengurus OSIS anggota pramuka."], "Dimas anggota pramuka."),
                  ("Jika hujan turun, jalan licin. Jalan tidak licin. Simpulan?", ["Modus tollens."], "Hujan tidak turun.")],
                 [("Dari ‘Jika p, maka q’ dan q, menyimpulkan p.", "Tidak sah; q bisa disebabkan hal lain."), ("Negasi ‘jika p, maka q’ adalah ‘jika tidak p, maka tidak q’.", "Negasinya ‘p dan tidak q’.")],
                 [("Apa itu premis?", "Pernyataan yang dianggap benar dan menjadi dasar penarikan simpulan."),
                  ("Kapan simpulan tidak dapat ditarik?", "Ketika premis tidak cukup menghubungkan kelompok yang ditanyakan, misalnya ‘Semua A adalah B; X adalah B’.")]),
    "induktif": (["Penalaran induktif mencari pola dari beberapa contoh, lalu memperkirakan kelanjutannya.",
                  "Pada pola bilangan, periksa selisih, rasio, selisih bertingkat, atau dua pola yang berselang-seling. Pola huruf dapat diubah menjadi nomor urut abjad.",
                  "Analogi membandingkan dua pasangan kata yang hubungannya sama, misalnya alat dan kegunaannya atau bahan dan hasilnya."],
                 [("2, 5, 9, 14, 20, …", ["Selisihnya 3, 4, 5, 6.", "Selisih berikutnya 7."], "27"),
                  ("pena : menulis = gunting : …", ["Hubungannya alat dan kegunaan."], "memotong")],
                 [("Hanya memeriksa selisih pertama.", "Periksa juga selisih kedua dan pola selang-seling."), ("Analogi asal berkaitan.", "Hubungannya harus sama persis.")],
                 [("Bagaimana mengubah pola huruf menjadi angka?", "Gunakan nomor urut abjad: A = 1, B = 2, …, Z = 26."),
                  ("Apa yang dimaksud analogi?", "Persamaan hubungan antara dua pasangan kata.")]),
    "kuantitatif": (["Penalaran kuantitatif menuntut perbandingan nilai dengan cermat tanpa harus selalu menghitung sampai tuntas.",
                     "Pada soal P dan Q, hitung atau perkirakan P dan Q, lalu pilih P > Q, P < Q, P = Q, atau tidak dapat ditentukan jika nilainya bergantung pada variabel.",
                     "Pada soal urutan, susun informasi menjadi satu barisan dari yang paling besar sampai paling kecil."],
                    [("P = 30% dari 80, Q = 25% dari 100. Hubungannya?", ["P = 24.", "Q = 25."], "P < Q"),
                     ("x &gt; 0, P = x², Q = x.", ["Jika x = 0,5, P < Q.", "Jika x = 2, P > Q."], "tidak dapat ditentukan")],
                    [("Menganggap x selalu bilangan bulat.", "Periksa juga pecahan, nol, dan bilangan negatif bila diizinkan."), ("Lupa mengubah persen.", "30% = 30/100.")],
                    [("Kapan memilih ‘tidak dapat ditentukan’?", "Ketika ada dua nilai yang memenuhi syarat tetapi memberi hubungan P dan Q yang berbeda."),
                     ("Bagaimana menyelesaikan soal urutan?", "Tulis setiap informasi sebagai tanda lebih besar, lalu gabungkan menjadi satu barisan.")]),
    "kosakata": (["Pengetahuan dan Pemahaman Umum menguji penguasaan kosakata: sinonim, antonim, dan makna kata dalam konteks.",
                  "Sinonim adalah kata yang maknanya sama atau mirip; antonim adalah lawan makna. Perhatikan kelas kata: sinonim kata sifat juga kata sifat.",
                  "Makna kata bisa berubah menurut konteks (polisemi dan ungkapan), jadi bacalah seluruh kalimat sebelum menjawab."],
                 [("Sinonim kata ‘signifikan’ adalah …", ["Signifikan berarti penting atau berarti."], "berarti"),
                  ("Antonim kata ‘eksplisit’ adalah …", ["Eksplisit berarti tersurat."], "implisit")],
                 [("Memilih kata yang hanya berhubungan.", "Sinonim harus semakna, bukan sekadar berkaitan."), ("Mengartikan ungkapan secara harfiah.", "Ungkapan seperti ‘naik daun’ bermakna kiasan.")],
                 [("Bagaimana menebak makna kata yang belum dikenal?", "Lihat kata-kata di sekitarnya, imbuhan, dan akar katanya."),
                  ("Apa itu hiponimi?", "Hubungan makna antara kata khusus dan kata umumnya, misalnya mawar dan bunga.")]),
}

# nama fungsi yang boleh dipakai sebagai sumber "x"
MAKERS = {"silogisme": silogisme, "implikasi": implikasi, "pola_bilangan": pola_bilangan, "pola_huruf": pola_huruf, "analogi": analogi, "pq": pq, "urutan": urutan,
          "sinonim": sinonim, "antonim": antonim, "konteks": konteks, "hubungan": hubungan,
          "genetika": genetika, "golongan_darah": golongan_darah, "hardy": hardy, "kromosom": kromosom, "piramida": piramida}
