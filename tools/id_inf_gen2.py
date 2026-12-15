# -*- coding: utf-8 -*-
"""Indonesia / Informatika kelas 11–12（Fase F）: generator soal tambahan.
OOP, strategi algoritmik (greedy, brute force, divide and conquer), penjadwalan proses, BFS/DFS, Dijkstra,
SQL JOIN dan agregasi, fungsi hash, arsitektur komputer, pembersihan data, HTML/HTTP. fn(R) -> item atau None."""
import math
from fractions import Fraction
from id_sci import it, num
from fr_inf_gen import code, run
from id_inf_gen import mil, sq, nq, pyout, _graf, SISWA, sql_tab

OUT = "Apa yang ditampilkan program ini di layar?"


def _dec(x):
    """pecahan/desimal dengan koma, tanpa nol di belakang"""
    x = Fraction(x).limit_denominator(1000)
    if x.denominator == 1:
        return mil(x.numerator)
    s = ("%.2f" % float(x)).rstrip("0").rstrip(".")
    return s.replace(".", ",")


def dq(q, ans, wrongs, unit, e):
    a = _dec(ans)
    out = []
    for w in wrongs:
        if w is None or w < 0:
            continue
        s = _dec(w)
        if s != a and s not in out:
            out.append(s)
    if len(out) < 3:
        return None
    u = " " + unit if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


# ------------------------------------------------------------ OOP
CLS = [("Akun", "saldo", "setor", "tarik"), ("Tabungan", "uang", "simpan", "ambil"), ("Tangki", "air", "isi", "buang"), ("Dompet", "isi", "tambah", "kurang")]
WARIS = [("Hewan", "Kucing", "suara", "bersuara", "Meong"), ("Hewan", "Anjing", "suara", "bersuara", "Guk"), ("Kendaraan", "Sepeda", "roda", "4", "2"),
         ("Bentuk", "Segitiga", "sisi", "0", "3"), ("Pegawai", "Guru", "tugas", "bekerja", "mengajar"), ("Alat", "Printer", "fungsi", "alat", "mencetak")]


def oop(R):
    k = R.randrange(5)
    if k == 0:
        c, at, up, down = R.choice(CLS)
        s = R.randint(2, 9) * 10
        a, b2, d = R.randint(1, 9) * 10, R.randint(1, 9) * 10, R.randint(1, 15) * 10
        lines = ["class %s:" % c, "  def __init__(self, x):", "    self.%s = x" % at, "  def %s(self, n):" % up, "    self.%s += n" % at,
                 "  def %s(self, n):" % down, "    if n <= self.%s:" % at, "      self.%s -= n" % at, "o = %s(%d)" % (c, s), "o.%s(%d)" % (up, a), "o.%s(%d)" % (down, d), "o.%s(%d)" % (up, b2), "print(o.%s)" % at]
        res = s + a + b2 - (d if d <= s + a else 0)
        alt = s + a + b2 - d if d <= s + a else s + a + b2 - d
        return pyout(lines, [s + a + b2, alt, s, res + d if d > s + a else res - d], "Metode %s hanya mengurangi jika nilainya cukup. Hasil akhir: %d." % (down, res))
    if k == 1:
        x, y, n = R.randint(1, 9), R.randint(1, 9), R.randint(2, 6)
        lines = ["class Kotak:", "  def __init__(self, isi):", "    self.isi = isi", "  def tambah(self, n):", "    self.isi += n",
                 "a = Kotak(%d)" % x, "b = Kotak(%d)" % y, "a.tambah(%d)" % n, "print(a.isi + b.isi)"]
        return pyout(lines, [x + y + 2 * n, x + y, x + n, y + n], "Setiap objek punya atributnya sendiri: hanya a yang bertambah %d, jadi %d + %d = %d." % (n, x + n, y, x + y + n))
    if k == 2:
        p, ch, m, v1, v2 = R.choice(WARIS)
        lines = ["class %s:" % p, "  def %s(self):" % m, "    return '%s'" % v1, "class %s(%s):" % (ch, p), "  def %s(self):" % m, "    return '%s'" % v2, "x = %s()" % ch, "print(x.%s())" % m]
        return pyout(lines, [v1, "%s %s" % (v1, v2), "Error", p], "%s menimpa (override) metode %s milik %s, jadi yang dipanggil versi %s." % (ch, m, p, ch))
    if k == 3:
        n = R.randint(2, 7)
        names = ["Ani", "Budi", "Citra", "Dewi", "Eka", "Fajar", "Gita"][:n]
        lines = ["class Siswa:", "  jumlah = 0", "  def __init__(self, nama):", "    self.nama = nama", "    Siswa.jumlah += 1"] + ["s%d = Siswa('%s')" % (i + 1, x) for i, x in enumerate(names)] + ["print(Siswa.jumlah)"]
        return pyout(lines, [1, 0, n + 1, n - 1, 2 * n], "Atribut kelas jumlah bertambah 1 setiap objek dibuat: %d objek." % n)
    p, l = R.randint(2, 12), R.randint(2, 12)
    while p == l:
        l = R.randint(2, 12)
    m = R.choice(["luas", "keliling"])
    lines = ["class PersegiPanjang:", "  def __init__(self, p, l):", "    self.p = p", "    self.l = l", "  def luas(self):", "    return self.p * self.l",
             "  def keliling(self):", "    return 2 * (self.p + self.l)", "r = PersegiPanjang(%d, %d)" % (p, l), "print(r.%s())" % m]
    a = p * l if m == "luas" else 2 * (p + l)
    return pyout(lines, [p * l if m == "keliling" else 2 * (p + l), p + l, a + 2, 2 * p * l], "Metode %s menghitung %s = %d." % (m, "p × l" if m == "luas" else "2 × (p + l)", a))


# ------------------------------------------------------------ strategi algoritmik
def _coins_min(cs, x):
    INF = 10 ** 9
    d = [0] + [INF] * x
    for v in range(1, x + 1):
        for c in cs:
            if c <= v and d[v - c] + 1 < d[v]:
                d[v] = d[v - c] + 1
    return d[x]


def _coins_greedy(cs, x):
    n = 0
    for c in sorted(cs, reverse=True):
        n += x // c
        x %= c
    return n if x == 0 else None


def strategi(R):
    k = R.randrange(6)
    if k == 0:
        cs = [1000, 500, 200, 100]
        x = R.randint(3, 49) * 100
        g = _coins_greedy(cs, x)
        return nq("Uang kembalian Rp%s akan diberikan dengan koin Rp1.000, Rp500, Rp200, dan Rp100. Dengan strategi greedy (selalu mengambil koin terbesar yang masih muat), berapa keping koin yang dipakai?" % mil(x),
                  g, [x // 100, g + 1, g - 1, x // 1000 + 1], "", "Ambil koin terbesar berulang-ulang sampai sisa nol: %d keping." % g)
    if k == 1:
        cs = R.choice([[1, 3, 4], [1, 4, 5], [1, 5, 6], [1, 6, 9]])
        good = [x for x in range(6, 19) if _coins_greedy(cs, x) != _coins_min(cs, x)]
        x = R.choice(good)
        g, m = _coins_greedy(cs, x), _coins_min(cs, x)
        if R.random() < 0.5:
            return nq("Koin yang tersedia bernilai %s. Berapa keping koin <b>paling sedikit</b> untuk membentuk nilai %d?" % (", ".join(map(str, cs)), x), m, [g, m + 1, x // max(cs) + 2, x], "",
                      "Greedy memberi %d keping, tetapi kombinasi lain hanya butuh %d keping. Greedy tidak selalu optimal." % (g, m))
        return nq("Koin yang tersedia bernilai %s. Dengan strategi greedy (selalu koin terbesar dulu), berapa keping koin untuk nilai %d?" % (", ".join(map(str, cs)), x), g, [m, g + 1, x, g + 2], "",
                  "Greedy mengambil %d dulu, lalu sisanya: %d keping (padahal minimum %d)." % (max(cs), g, m))
    if k == 2:
        d = R.randint(3, 6)
        base = R.choice([10, 26, 2])
        nm = {10: "angka 0–9", 26: "huruf kecil a–z", 2: "bit 0 atau 1"}[base]
        a = base ** d
        return nq("Sebuah kata sandi terdiri atas %d karakter, masing-masing berupa %s. Berapa kemungkinan kata sandi yang harus dicoba dengan brute force?" % (d, nm), a,
                  [base * d, d ** base if d ** base < 10 ** 12 else a * base, a // base, a * base], "", "Setiap posisi punya %d pilihan: %d pangkat %d = %s." % (base, base, d, mil(a)))
    if k == 3:
        n = R.choice([8, 16, 32, 64, 128, 256, 1024])
        lv = int(math.log2(n))
        return nq("Merge sort membagi list berisi %s elemen menjadi dua bagian terus-menerus sampai setiap bagian berisi satu elemen. Berapa tingkat pembagian yang terjadi?" % mil(n), lv,
                  [n // 2, n, lv + 1, lv * 2], "", "Setiap tingkat membagi dua: 2 pangkat %d = %s, jadi ada %d tingkat (divide and conquer)." % (lv, mil(n), lv))
    if k == 4:
        n = R.randint(4, 8)
        a = math.factorial(n)
        return nq("Seorang kurir harus mengunjungi %d lokasi. Jika semua urutan dicoba (brute force), berapa banyak urutan kunjungan yang mungkin?" % n, a,
                  [n * n, 2 ** n, a // n, n * (n - 1)], "", "Banyak urutan = %d! = %s. Karena tumbuh sangat cepat, dipakai strategi lain seperti greedy." % (n, mil(a)))
    items = R.sample([("air", 1, 3), ("roti", 2, 5), ("senter", 3, 8), ("jaket", 4, 9), ("buku", 2, 3), ("obat", 1, 6), ("tenda", 5, 10)], 4)
    cap = R.randint(4, 7)
    best = 0
    for m in range(16):
        w = sum(items[i][1] for i in range(4) if m >> i & 1)
        v = sum(items[i][2] for i in range(4) if m >> i & 1)
        if w <= cap:
            best = max(best, v)
    txt = "; ".join("%s (berat %d kg, nilai %d)" % x for x in items)
    tot = sum(x[2] for x in items)
    return nq("Ransel hanya muat %d kg. Barang: %s. Berapa nilai total terbesar yang dapat dibawa (setiap barang dibawa utuh atau tidak sama sekali)?" % (cap, txt), best,
              [tot, best - 1, best + 2, max(x[2] for x in items)], "", "Coba semua kombinasi yang beratnya tidak lebih dari %d kg: nilai terbesar %d." % (cap, best))


# ------------------------------------------------------------ penjadwalan proses
def jadwal(R):
    n = R.randint(3, 4)
    names = ["P1", "P2", "P3", "P4"][:n]
    bt = [R.randint(1, 9) for _ in names]
    txt = ", ".join("%s = %d ms" % (a, b2) for a, b2 in zip(names, bt))
    k = R.randrange(4)
    if k == 0:
        w, t = [], 0
        for b2 in bt:
            w.append(t)
            t += b2
        avg = Fraction(sum(w), n)
        return dq("Proses tiba bersamaan dengan urutan %s dan waktu eksekusi %s. Dengan penjadwalan FCFS, berapa rata-rata waktu tunggu?" % (", ".join(names), txt), avg,
                  [Fraction(sum(bt), n), Fraction(sum(w) + sum(bt), n), Fraction(sum(w), n - 1), avg + 1], "ms", "Waktu tunggu: %s; rata-rata %s ms." % (", ".join(map(str, w)), _dec(avg)))
    if k == 1:
        s = sorted(bt)
        w, t = [], 0
        for b2 in s:
            w.append(t)
            t += b2
        avg = Fraction(sum(w), n)
        f, t = [], 0
        for b2 in bt:
            f.append(t)
            t += b2
        return dq("Proses tiba bersamaan dengan waktu eksekusi %s. Dengan penjadwalan SJF (proses terpendek lebih dulu), berapa rata-rata waktu tunggu?" % txt, avg,
                  [Fraction(sum(f), n), Fraction(sum(bt), n), avg + 1, Fraction(sum(w) + sum(bt), n)], "ms", "Urutan: %s; waktu tunggu %s; rata-rata %s ms." % (", ".join(map(str, s)), ", ".join(map(str, w)), _dec(avg)))
    if k == 2:
        tot = sum(bt)
        return nq("Proses %s dijalankan bergantian satu prosesor tanpa jeda. Kapan semua proses selesai?" % txt, tot, [max(bt), tot + n, tot - 1, tot * 2], "ms",
                  "Satu prosesor menjalankan proses satu per satu: total %d ms." % tot)
    q = R.choice([2, 3])
    rem = list(bt)
    order, t = [], 0
    while any(rem):
        for i in range(n):
            if rem[i]:
                d = min(q, rem[i])
                t += d
                rem[i] -= d
                if rem[i] == 0:
                    order.append(names[i])
    a = ", ".join(order)
    fc = ", ".join(names)
    sj = ", ".join(x for _, x in sorted(zip(bt, names)))
    rv = ", ".join(reversed(order))
    return sq("Proses %s tiba bersamaan (urutan antrean %s). Dengan Round Robin kuantum %d ms, bagaimana urutan proses selesai?" % (txt, fc, q), a, [fc, sj, rv, ", ".join(reversed(names))],
              "Setiap proses mendapat %d ms bergiliran; urutan selesai: %s." % (q, a))


# ------------------------------------------------------------ graf: BFS, DFS, Dijkstra
def _adj(s, e):
    return {x: sorted([y for a, y in e if a == x] + [a for a, y in e if y == x]) for x in s}


def _bfs(adj, st):
    seen, q, out = {st}, [st], []
    while q:
        x = q.pop(0)
        out.append(x)
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                q.append(y)
    return out


def _dfs(adj, st):
    out = []

    def go(x):
        out.append(x)
        for y in adj[x]:
            if y not in out:
                go(y)
    go(st)
    return out


def telusur(R):
    for _ in range(20):
        s, e = _graf(R)
        adj = _adj(s, e)
        bf, df = _bfs(adj, "A"), _dfs(adj, "A")
        if bf != df:
            break
    else:
        return None
    txt = ", ".join("%s–%s" % p for p in e)
    rule = "Jika ada beberapa tetangga, kunjungi menurut urutan abjad."
    if R.random() < 0.5:
        a, w = bf, df
        q = "Graf tak berarah memiliki sisi: %s. %s Bagaimana urutan kunjungan BFS (penelusuran melebar) mulai dari A?" % (txt, rule)
        e2 = "BFS mengunjungi semua tetangga A dulu (memakai queue): %s." % ", ".join(a)
    else:
        a, w = df, bf
        q = "Graf tak berarah memiliki sisi: %s. %s Bagaimana urutan kunjungan DFS (penelusuran mendalam) mulai dari A?" % (txt, rule)
        e2 = "DFS masuk sedalam mungkin sebelum mundur (memakai stack): %s." % ", ".join(a)
    alt = ["A"] + sorted(a[1:], reverse=True)
    return sq(q, ", ".join(a), [", ".join(w), ", ".join(sorted(a)), ", ".join(alt), ", ".join(a[:1] + a[1:][::-1])], e2)


def dijkstra(R):
    nodes = list("ABCDE")
    for _ in range(30):
        e = {}
        for i in range(1, 5):
            e[tuple(sorted((nodes[i], R.choice(nodes[:i]))))] = R.randint(1, 9)
        for _ in range(R.randint(2, 3)):
            p = tuple(sorted(R.sample(nodes, 2)))
            e.setdefault(p, R.randint(1, 9))
        adj = {x: {} for x in nodes}
        for (a, b2), w in e.items():
            adj[a][b2] = w
            adj[b2][a] = w
        dist = {x: 10 ** 9 for x in nodes}
        dist["A"] = 0
        done = set()
        while len(done) < 5:
            x = min((v for v in nodes if v not in done), key=lambda v: dist[v])
            done.add(x)
            for y, w in adj[x].items():
                dist[y] = min(dist[y], dist[x] + w)
        tgt = R.choice(["D", "E"])
        hops = {"A": 0}
        q = ["A"]
        while q:
            x = q.pop(0)
            for y in adj[x]:
                if y not in hops:
                    hops[y] = hops[x] + 1
                    q.append(y)
        direct = e.get(tuple(sorted(("A", tgt))))
        if dist[tgt] >= 4 and hops[tgt] >= 1:
            break
    txt = ", ".join("%s–%s (%d)" % (a, b2, w) for (a, b2), w in sorted(e.items()))
    d = dist[tgt]
    return nq("Jalan antarkota: %s. Angka dalam kurung adalah jarak dalam km. Berapa jarak terpendek dari A ke %s?" % (txt, tgt), d,
              [direct if direct and direct != d else d + 2, d + 1, sum(e.values()), d - 1, d + 3], "km", "Dengan algoritma Dijkstra, jarak terpendek A ke %s adalah %d km." % (tgt, d))


# ------------------------------------------------------------ basis data: JOIN dan agregasi
WALI = ["Bu Rina", "Pak Adi", "Bu Sari", "Pak Joko"]


def sql_join(R):
    rows = R.sample(SISWA, 6)
    kelas = sorted({r[1] for r in rows})
    wali = dict(zip(kelas, R.sample(WALI, len(kelas)))) if len(kelas) <= 4 else None
    if not wali:
        return None
    t2 = "<table class='sn-table'><tr><th>kelas</th><th>wali</th></tr>%s</table>" % "".join("<tr><td>%s</td><td>%s</td></tr>" % (c, w) for c, w in wali.items())
    k = R.randrange(4)
    if k == 0:
        r = R.choice(rows)
        return sq(sql_tab(rows) + t2 + "Apa hasil kueri ini?<span class='code'>SELECT k.wali FROM Siswa s JOIN Kelas k ON s.kelas = k.kelas WHERE s.nama = '%s';</span>" % r[0],
                  wali[r[1]], [w for w in WALI if w != wali[r[1]]], "Kelas %s berada di kelas %s, dan wali kelas %s adalah %s." % (r[0], r[1], r[1], wali[r[1]]))
    if k == 1:
        c = R.choice(kelas)
        n = sum(1 for r in rows if r[1] == c)
        return nq(sql_tab(rows) + t2 + "Berapa baris yang dihasilkan kueri ini?<span class='code'>SELECT s.nama FROM Siswa s JOIN Kelas k ON s.kelas = k.kelas WHERE k.wali = '%s';</span>" % wali[c],
                  n, [6, n + 1, len(kelas), n - 1 if n > 1 else 3], "", "%s adalah wali kelas %s, yang berisi %d siswa." % (wali[c], c, n))
    if k == 2:
        c = R.choice(kelas)
        s = [r[2] for r in rows if r[1] == c]
        a = Fraction(sum(s), len(s))
        return dq(sql_tab(rows) + "Apa hasil kueri ini?<span class='code'>SELECT AVG(nilai) FROM Siswa WHERE kelas = '%s';</span>" % c, a,
                  [sum(s), max(s), min(s), Fraction(sum(r[2] for r in rows), 6)], "", "Rata-rata nilai kelas %s = %d ÷ %d = %s." % (c, sum(s), len(s), _dec(a)))
    g = {}
    for r in rows:
        g.setdefault(r[1], []).append(r[2])
    n = R.choice([70, 75, 80])
    c = sum(1 for v in g.values() if sum(v) / len(v) > n)
    return nq(sql_tab(rows) + "Berapa baris yang dihasilkan kueri ini?<span class='code'>SELECT kelas, AVG(nilai) FROM Siswa GROUP BY kelas HAVING AVG(nilai) &gt; %d;</span>" % n, c,
              [len(g), c + 1, 6, len(g) - c if len(g) - c != c else c + 2], "", "HAVING menyaring kelompok: kelas dengan rata-rata di atas %d ada %d." % (n, c))


# ------------------------------------------------------------ hash
def hashq(R):
    m = R.choice([7, 10, 11, 13])
    k = R.randrange(3)
    if k == 0:
        x = R.randint(20, 999)
        return nq("Fungsi hash h(k) = k mod %d dipakai untuk tabel hash berukuran %d. Di indeks berapa kunci <b>%d</b> disimpan?" % (m, m, x), x % m,
                  [x // m, (x + 1) % m if (x + 1) % m else m - 1, m, x % (m + 1)], "", "%d mod %d = %d (sisa pembagian)." % (x, m, x % m))
    if k == 1:
        xs = R.sample(range(10, 200), 5)
        idx = [x % m for x in xs]
        c = len(xs) - len(set(idx))
        return nq("Kunci %s dimasukkan ke tabel hash dengan h(k) = k mod %d. Berapa kunci yang mengalami tabrakan (collision) dengan kunci sebelumnya?" % (", ".join(map(str, xs)), m), c,
                  [c + 1, 5, len(set(idx)), c + 2], "", "Indeks: %s. Kunci yang indeksnya sudah terisi bertabrakan: %d." % (", ".join(map(str, idx)), c))
    n = R.randint(3, 9)
    lf = Fraction(n, m)
    return dq("Tabel hash berukuran %d berisi %d kunci. Berapa faktor muatan (load factor)-nya?" % (m, n), lf, [Fraction(m, n), n, Fraction(n, m + 1), lf + Fraction(1, 2)], "",
              "Faktor muatan = jumlah kunci ÷ ukuran tabel = %d ÷ %d = %s." % (n, m, _dec(lf)))


# ------------------------------------------------------------ arsitektur komputer
def arsitektur(R):
    k = R.randrange(5)
    if k == 0:
        g = R.choice([Fraction(3, 2), 2, Fraction(5, 2), 3, Fraction(7, 2), 4])
        a = int(g * 10 ** 9)
        return nq("Prosesor berkecepatan %s GHz. Berapa siklus clock yang terjadi dalam satu detik?" % _dec(g), a, [int(g * 10 ** 6), int(g * 10 ** 3), a * 10, int(g)], "siklus",
                  "1 GHz = 1.000.000.000 siklus per detik, jadi %s GHz = %s siklus." % (_dec(g), mil(a)))
    if k == 1:
        n = R.choice([8, 10, 12, 16, 20, 24, 32])
        a = 2 ** n
        return nq("Sebuah prosesor memakai alamat memori %d bit. Paling banyak berapa lokasi memori yang dapat dialamatinya?" % n, a, [n * 2, 2 ** (n - 1), n ** 2, 2 ** (n + 1)], "lokasi",
                  "Dengan n bit ada 2 pangkat n alamat: 2 pangkat %d = %s." % (n, mil(a)))
    if k == 2:
        h = R.choice([80, 85, 90, 95])
        tc, tm = R.choice([1, 2]), R.choice([50, 60, 80, 100])
        a = Fraction(h, 100) * tc + Fraction(100 - h, 100) * (tc + tm)
        return dq("Akses cache butuh %d ns dan akses RAM butuh %d ns tambahan saat cache miss. Jika hit rate %d%%, berapa rata-rata waktu akses?" % (tc, tm, h), a,
                  [Fraction(h, 100) * tc + Fraction(100 - h, 100) * tm, tc + tm, Fraction(tc + tm, 2), a + 5], "ns",
                  "Rata-rata = %d%% × %d + %d%% × (%d + %d) = %s ns." % (h, tc, 100 - h, tc, tm, _dec(a)))
    if k == 3:
        g = R.choice([1, 2, 3, 4])
        ins = R.choice([2, 4, 6, 8]) * 10 ** 9
        cpi = R.choice([1, 2])
        a = Fraction(ins * cpi, g * 10 ** 9)
        return dq("Program berisi %s instruksi, setiap instruksi butuh %d siklus, dan prosesor berkecepatan %d GHz. Berapa detik waktu eksekusinya?" % (mil(ins), cpi, g), a,
                  [Fraction(ins, g * 10 ** 9), a * 2, Fraction(ins * cpi, 10 ** 9), a + 1], "detik", "Waktu = instruksi × siklus per instruksi ÷ frekuensi = %s detik." % _dec(a))
    c, t = R.choice([2, 4, 8]), R.choice([8, 12, 16, 24, 40])
    return nq("Sebuah pekerjaan dapat dibagi rata ke beberapa inti. Dengan satu inti, pekerjaan selesai dalam %d detik. Berapa detik jika dikerjakan %d inti sekaligus (tanpa biaya tambahan)?" % (t * c, c),
              t, [t * c, t * c - c, c, t + c], "detik", "Pekerjaan dibagi rata ke %d inti: %d ÷ %d = %d detik." % (c, t * c, c, t))


# ------------------------------------------------------------ analisis data: pembersihan
def bersih(R):
    k = R.randrange(4)
    xs = [R.randint(50, 95) for _ in range(6)]
    if k == 0:
        d = R.sample(xs, 2)
        data = xs + d
        R.shuffle(data)
        u = len(set(data))
        return nq("Data nilai: %s. Setelah baris duplikat dihapus (setiap nilai hanya muncul sekali), berapa data yang tersisa?" % ", ".join(map(str, data)), u,
                  [len(data), u - 1, u + 1, len(data) - 1], "", "Nilai yang berbeda ada %d." % u)
    if k == 1:
        data = [str(x) for x in xs[:5]]
        pos = R.randrange(1, 5)
        data.insert(pos, "kosong")
        s = sum(xs[:5])
        a = Fraction(s, 5)
        return dq("Data tinggi tanaman (cm): %s. Data kosong diabaikan. Berapa rata-ratanya?" % ", ".join(data), a, [Fraction(s, 6), a + 1, max(xs[:5]), Fraction(s, 4)], "",
                  "Jumlahkan 5 data yang terisi lalu bagi 5: %d ÷ 5 = %s." % (s, _dec(a)))
    if k == 2:
        base = [R.randint(40, 60) for _ in range(6)]
        out = R.choice([250, 300, 5, 900])
        data = base + [out]
        R.shuffle(data)
        return sq("Data suhu ruangan (°C) dari sensor: %s. Data manakah yang paling mungkin merupakan pencilan (outlier) akibat kesalahan sensor?" % ", ".join(map(str, data)), str(out),
                  [str(x) for x in sorted(set(base))[::-1]], "%d sangat jauh dari data lainnya (sekitar 40–60)." % out)
    n = R.randint(20, 60)
    m = R.randint(2, 9)
    return nq("Sebuah survei memiliki %d responden, tetapi %d responden tidak mengisi pertanyaan umur. Jika baris yang tidak lengkap dihapus, berapa baris yang tersisa?" % (n, m),
              n - m, [n, n + m, m, n - m - 1], "", "%d − %d = %d baris." % (n, m, n - m))


# ------------------------------------------------------------ jaringan lanjut
def subnet(R):
    p = R.choice([24, 25, 26, 27, 28, 29, 30])
    k = R.randrange(3)
    h = 2 ** (32 - p) - 2
    mask = {24: "255.255.255.0", 25: "255.255.255.128", 26: "255.255.255.192", 27: "255.255.255.224", 28: "255.255.255.240", 29: "255.255.255.248", 30: "255.255.255.252"}
    if k == 0:
        return nq("Sebuah jaringan memakai prefiks /%d. Berapa alamat host yang dapat dipakai?" % p, h, [h + 2, 2 ** (32 - p), 32 - p, h - 2 if h > 2 else 6], "",
                  "Bit host = 32 − %d = %d; 2 pangkat %d − 2 = %d (dikurangi alamat jaringan dan broadcast)." % (p, 32 - p, 32 - p, h))
    if k == 1:
        return sq("Subnet mask manakah yang sesuai dengan prefiks /%d?" % p, mask[p], [mask[x] for x in mask if x != p], "/%d berarti %d bit pertama bernilai 1: %s." % (p, p, mask[p]))
    need = R.randint(5, 120)
    best = max(x for x in mask if 2 ** (32 - x) - 2 >= need)
    return nq("Sebuah laboratorium membutuhkan %d alamat host. Prefiks terbesar (jaringan terkecil) yang masih cukup adalah /…" % need, best, [x for x in mask if x != best], "",
              "/%d menyediakan %d host, cukup untuk %d komputer." % (best, 2 ** (32 - best) - 2, need))
