# -*- coding: utf-8 -*-
"""Indonesia / Informatika: generator soal dalam bahasa Indonesia (diterjemahkan dari es_inf_gen).
fn(R) -> item atau None. Kode Python dijalankan untuk mendapatkan jawabannya."""
import math
from id_sci import it, num
from fr_inf_gen import code, run, lst, b, blank_form as _blank

OUT = "Apa yang ditampilkan program ini di layar?"


def mil(n):
    """1.000, 12.345 (titik sebagai pemisah ribuan)"""
    s = "{:,}".format(abs(n)).replace(",", ".")
    return ("−" if n < 0 else "") + s


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


def _f(x, d):
    if isinstance(x, int) or float(x).is_integer():
        return mil(int(round(x)))
    return num(x, d)


def nq(q, ans, wrongs, unit, e, d=3, neg=False):
    """jawaban angka: bilangan bulat ditulis tepat (12.000.000), desimal dengan 3 angka penting"""
    a = _f(ans, d)
    out = []
    for w in wrongs:
        if w is None:
            continue
        if (w < 0 and not neg) or w == 0:
            continue
        s = _f(w, d)
        if s != a and s not in out:
            out.append(s)
    if len(out) < 3:
        return None
    u = ("" if unit in ("%", "°") else " ") + unit if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


def pyout(lines, wrongs, e, q=OUT):
    try:
        a = run(lines)
    except Exception:
        return None
    return sq(code(lines) + q, a, [str(w) for w in wrongs], e)


def pynum(lines, wrongs, e, q=OUT):
    try:
        a = int(run(lines))
    except Exception:
        return None
    bf = _blank(lines, a, "id")
    if bf:
        return nq(bf[0], bf[1], bf[2], "", bf[3])
    return nq(code(lines) + q, a, wrongs, "", e, neg=a < 0)


# ------------------------------------------------------------ representasi bilangan
def bases(R):
    k = R.randrange(6)
    if k == 0:
        w = R.choice([4, 6, 8])
        n = R.randint(3, 2 ** w - 1)
        s = format(n, "b")
        return nq("Berapa nilai desimal dari bilangan biner <b>%s</b>₂?" % s, n, [int(s[::-1], 2), n + 1, n - 1, n * 2], "",
                  "Jumlahkan pangkat 2 pada posisi angka 1: %s = %d." % (" + ".join(str(2 ** (len(s) - 1 - i)) for i, c in enumerate(s) if c == "1"), n))
    if k == 1:
        n = R.randint(5, 255)
        a = format(n, "b")
        return sq("Bagaimana bilangan <b>%d</b> ditulis dalam biner?" % n, a, [format(n + 1, "b"), a[::-1].lstrip("0") or "0", format(n - 1, "b"), format(n * 2, "b")],
                  "Bagi dengan 2 berulang kali, lalu baca sisanya dari bawah ke atas: %d = %s₂." % (n, a))
    if k == 2:
        n = R.randint(17, 255)
        h = format(n, "X")
        return nq("Berapa nilai desimal dari <b>%s</b>₁₆?" % h, n, [int(h, 10) if h.isdigit() else n + 16, n + 1, n - 16, int(h[0], 16) + int(h[1], 16)], "",
                  "%s₁₆ = %d × 16 + %d = %d." % (h, int(h[0], 16), int(h[1], 16), n))
    if k == 3:
        n = R.randint(17, 255)
        h = format(n, "X")
        return sq("Bagaimana bilangan <b>%d</b> ditulis dalam heksadesimal?" % n, h, [format(n + 1, "X"), h[::-1], format(n - 1, "X"), str(n)], "%d = %d × 16 + %d, jadi %s₁₆." % (n, n // 16, n % 16, h))
    if k == 4:
        n = R.randint(17, 255)
        s = b(n)
        h = format(n, "X")
        return sq("Bagaimana <b>%s</b>₂ ditulis dalam heksadesimal?" % s, h, [format(n + 1, "X"), h[::-1], format(n ^ 1, "X"), format(n ^ 16, "X")],
                  "Kelompokkan bit per 4: %s %s → %s." % (s[:4], s[4:], h))
    w = R.choice([4, 5, 6, 8, 10, 16])
    return nq("Berapa bilangan asli terbesar yang dapat dinyatakan dengan <b>%d bit</b>?" % w, 2 ** w - 1, [2 ** w, w * 2, 2 ** (w - 1), w], "",
              "Dengan %d bit ada 2^%d = %s kombinasi, dari 0 sampai %s." % (w, w, mil(2 ** w), mil(2 ** w - 1)))


def suma_bin(R):
    a, c = R.randint(1, 127), R.randint(1, 127)
    s = a + c
    return sq("Hitung dalam biner: <b>%s + %s</b>" % (b(a), b(c)), b(s), [b(a | c), b((s + 1) % 256), b(a ^ c), b(s - 1)],
              "%d + %d = %d, yaitu %s dalam biner (dengan simpanan)." % (a, c, s, b(s)))


def texto(R):
    k = R.randrange(3)
    if k == 0:
        c = R.choice("BCDEFGHKLMNPRSTVZ")
        return nq("Dalam tabel ASCII, kode huruf ‘A’ adalah 65. Berapa kode huruf ‘%s’?" % c, ord(c), [ord(c) + 1, ord(c) - 1, ord(c) + 32, ord(c) - 64], "",
                  "Huruf-huruf berurutan: 65 + %d = %d." % (ord(c) - 65, ord(c)))
    if k == 1:
        c = R.choice("bcdefghlmnprstvz")
        return nq("Dalam tabel ASCII, kode huruf ‘a’ adalah 97. Berapa kode huruf ‘%s’?" % c, ord(c), [ord(c) - 32, ord(c) + 1, ord(c) - 1, ord(c) - 96], "", "97 + %d = %d." % (ord(c) - 97, ord(c)))
    w = R.choice(["café", "naïve", "résumé", "Jürgen", "São Paulo", "piñata", "garuda", "batik", "sekolah", "mangga", "€10", "Ø"])
    n = len(w.encode("utf-8"))
    return nq("Berapa byte yang dipakai oleh teks <b>%s</b> jika dikodekan dalam UTF-8?" % w, n, [len(w), n + 1, len(w) * 2, len(w) * 4], "",
              "Huruf Latin biasa dan spasi memakai 1 byte; huruf beraksen seperti é, ï, ü, ñ, ã, dan Ø memakai 2 byte; simbol € memakai 3 byte. Jadi %d byte." % n)


def imagen(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("Berapa jumlah piksel gambar berukuran <b>%s × %s</b> piksel?" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "", "%s × %s = %s piksel." % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("Gambar berukuran <b>%s × %s</b> piksel memakai RGB dengan 3 byte per piksel, tanpa kompresi. Berapa MB ukurannya (1 MB = 10⁶ byte)?" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s × %s × 3 = %s byte." % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("Dengan <b>%d bit</b> per piksel, berapa banyak warna berbeda yang dapat dinyatakan?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "",
              "Dengan %d bit ada 2^%d = %s kombinasi." % (bits, bits, mil(2 ** bits)))


def unidades(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("kB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("Berapa byte dalam <b>%d %s</b> (awalan SI, 1 kB = 1.000 byte)?" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "",
                  "%d × %s = %s byte." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("Berapa bit dalam <b>%d byte</b>?" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "", "1 byte = 8 bit: %d × 8 = %d bit." % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("Sebuah flashdisk <b>%d GB</b> akan diisi file yang masing-masing berukuran %d MB. Paling banyak berapa file yang muat (1 GB = 1.000 MB)?" % (g, f), g * 1000 // f, [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "",
                  "%d GB = %s MB; %s : %d = %s." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([1, 2, 4, 8])
    return nq("Berapa byte dalam <b>%d KiB</b> (1 KiB = 1.024 byte)?" % n, n * 1024, [n * 1000, n * 1024 * 8, n * 512, n * 2048], "", "%d × 1.024 = %s byte." % (n, mil(n * 1024)))


def rle(R):
    s = "".join(R.choice("PH") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("Satu baris gambar putih (P) dan hitam (H) adalah <b>%s</b>. Bagaimana hasilnya dengan pengodean pengulangan (RLE: angka lalu warna)?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "Hitung pengulangan warna yang sama secara berurutan: %s." % enc)
    return sq("Urutan manakah yang dinyatakan oleh baris hasil RLE <b>%s</b>?" % enc, s, [s[::-1] if s[::-1] != s else s + "P", s[1:] + s[0] if s[1:] + s[0] != s else s + "H", "".join("H" if c == "P" else "P" for c in s)],
              "Setiap warna diulang sebanyak angka di depannya.")


def complemento2(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(1, 127)
        a = b(256 - n)
        return sq("Bagaimana <b>−%d</b> dinyatakan dalam komplemen dua 8 bit?" % n, a, [b(n | 128), b(255 - n), b(n), b(256 - n + 1)],
                  "Tulis %d = %s, balik semua bit (%s), lalu tambah 1: %s." % (n, b(n), b(255 - n), a))
    if k == 1:
        n = R.randint(129, 254)
        return nq("Kata 8 bit <b>%s</b> menyatakan bilangan bulat dalam komplemen dua. Berapa nilainya?" % b(n), n - 256, [n, -(n - 128), 256 - n, n - 255], "",
                  "Bit paling kiri bernilai 1, jadi bilangannya negatif. %d − 256 = %d." % (n, n - 256), neg=True)
    w = R.choice([4, 8, 16])
    if k == 2:
        lo = -(2 ** (w - 1))
        return nq("Dalam komplemen dua dengan <b>%d bit</b>, berapa bilangan terkecil yang dapat dinyatakan?" % w, lo, [-(2 ** w), lo + 1, -(2 ** w - 1), lo - 1], "",
                  "Dengan %d bit rentangnya dari −%s sampai %s." % (w, mil(-lo), mil(-lo - 1)), neg=True)
    hi = 2 ** (w - 1) - 1
    return nq("Dalam komplemen dua dengan <b>%d bit</b>, berapa bilangan terbesar yang dapat dinyatakan?" % w, hi, [2 ** w - 1, hi + 1, 2 ** (w - 1) + 1, 2 ** w], "",
              "Dengan %d bit rentangnya dari −%s sampai %s." % (w, mil(hi + 1), mil(hi)))


# ------------------------------------------------------------ logika
def booleano(R):
    a, c = R.randint(0, 20), R.randint(0, 20)
    ex = R.choice(["x > 5 and y < 10", "x > 5 or y < 10", "not (x == y)", "x % 2 == 0 and y % 2 == 0", "x > y or x == 0", "not x > y and y > 3", "(x + y) > 20", "x != y and not y == 0"])
    return pyout(["x = %d" % a, "y = %d" % c, "print(%s)" % ex], ["True", "False", "Error", str(a), "None"],
                 "Hitung setiap perbandingan: and bernilai benar jika keduanya benar, or jika minimal satu benar, dan not membalik nilainya.")


GERBANG = {"AND": lambda x, y: x & y, "OR": lambda x, y: x | y, "XOR": lambda x, y: x ^ y, "NAND": lambda x, y: 1 - (x & y), "NOR": lambda x, y: 1 - (x | y)}


def gerbang(R):
    g = R.choice(sorted(GERBANG))
    x, y = R.randint(0, 1), R.randint(0, 1)
    if R.random() < 0.5:
        v = GERBANG[g](x, y)
        return sq("Berapa keluaran gerbang <b>%s</b> dengan masukan A = %d dan B = %d?" % (g, x, y), str(v), [str(1 - v), "2", "Tidak dapat ditentukan"], "Tabel kebenaran %s: untuk (%d, %d) keluarannya %d." % (g, x, y, v))
    c = sum(GERBANG[g](p, q) for p in (0, 1) for q in (0, 1))
    return nq("Pada tabel kebenaran gerbang <b>%s</b> dengan dua masukan, berapa baris yang keluarannya 1?" % g, c, [4 - c, c + 1, 2 if c != 2 else 3, 4 if c != 4 else 1], "",
              "Coba keempat kombinasi: %d di antaranya menghasilkan 1." % c)


# ------------------------------------------------------------ Python
def asigna(R):
    a, c = R.randint(2, 15), R.randint(2, 9)
    k = R.randrange(4)
    if k == 0:
        return pyout(["x = %d" % a, "y = %d" % c, "x = x + y", "y = x - y", "print(x, y)"], ["%d %d" % (a, c), "%d %d" % (c, a), "%d %d" % (a + c, c), "%d %d" % (a + c, a + c)],
                     "Ikuti penugasan baris demi baris.")
    if k == 1:
        x = a * 3 + c
        return pyout(["n = %d" % x, "print(n // %d, n %% %d)" % (c, c)], ["%d %d" % (x % c, x // c), "%s %d" % (x / c, x % c), "%d %d" % (x // c + 1, x % c)],
                     "// menghasilkan hasil bagi bulat dan % menghasilkan sisa pembagian.")
    if k == 2:
        return pynum(["n = %d" % a, "n = n * 2", "n = n - %d" % c, "print(n)"], [a * 2, a - c, (a - c) * 2, a * 2 + c], "n bernilai %d, lalu %d, lalu %d." % (a, 2 * a, 2 * a - c))
    return pyout(["print(%d ** 2 + %d / 2)" % (c, a * 2)], [str(c * 2 + a), str(c ** 2 + a), str(c ** 2 + a + 1) + ".0", "%d" % (c * c + a)], "** adalah pangkat dan / selalu menghasilkan bilangan desimal (float).")


def tipos(R):
    vals = [("42", "int"), ("3.5", "float"), ("'halo'", "str"), ("True", "bool"), ("'42'", "str"), ("-7", "int"), ("0.0", "float"), ("False", "bool"),
            ("7 / 2", "float"), ("7 // 2", "int"), ("'3' + '4'", "str"), ("2 > 1", "bool"), ("10 % 3", "int"), ("1e3", "float"),
            ("2026", "int"), ("1.75", "float"), ("'Bandung'", "str"), ("5 == 5", "bool"), ("3 * 4", "int"), ("3 * 0.5", "float"), ("'abc' * 2", "str"),
            ("10 >= 3", "bool"), ("-15", "int"), ("8 / 4", "float"), ("'True'", "str"), ("not True", "bool"), ("2 ** 5", "int"), ("'7.5'", "str"),
            ("4 < 1", "bool"), ("100 - 1", "int"), ("0.1 + 0.2", "float"), ("''", "str")]
    v, t = R.choice(vals)
    return pyout(["x = %s" % v, "print(type(x).__name__)"], ["int", "float", "str", "bool"], "Dalam Python, %s bertipe %s." % (v, t), q="Apa tipe nilai yang disimpan dalam x?")


def bucle(R):
    k = R.randrange(4)
    if k == 0:
        a, c = R.randint(0, 3), R.randint(5, 9)
        s = sum(range(a, c))
        return pynum(["s = 0", "for i in range(%d, %d):" % (a, c), "  s = s + i", "print(s)"], [s + c, s - a if a else s + 1, sum(range(a, c + 1)) + 1, c - a],
                     "range(%d, %d) berjalan dari %d sampai %d (nilai terakhir tidak ikut): s = %d." % (a, c, a, c - 1, s))
    if k == 1:
        n, d = R.randint(20, 90), R.choice([2, 3, 5])
        return pynum(["n = %d" % n, "c = 0", "while n > 0:", "  n = n // %d" % d, "  c = c + 1", "print(c)"], [n // d, n % d + 1, 1, 7], "%d dibagi %d terus sampai menjadi 0, dan langkahnya dihitung." % (n, d))
    if k == 2:
        n, m = R.randint(3, 6), R.randint(2, 5)
        return pynum(["c = 0", "for i in range(%d):" % n, "  for j in range(%d):" % m, "    c = c + 1", "print(c)"], [n + m, n * m + 1, n, m], "Perulangan bersarang: %d × %d = %d." % (n, m, n * m))
    xs = R.sample(range(1, 30), 6)
    v = R.choice([10, 12, 15, 18])
    c = sum(1 for x in xs if x > v)
    return pynum(["t = " + lst(xs), "c = 0", "for x in t:", "  if x > %d:" % v, "    c = c + 1", "print(c)"], [c + 1, 6 - c, c - 1 if c else 6, 6], "Hitung elemen yang lebih besar dari %d." % v)


def seleccion(R):
    x = R.randint(-5, 25)
    return pyout(["n = %d" % x, "if n < 0:", "  print('negatif')", "elif n < 10:", "  print('kecil')", "elif n < 20:", "  print('sedang')", "else:", "  print('besar')"],
                 ["negatif", "kecil", "sedang", "besar"], "Python memeriksa kondisi secara berurutan dan hanya menjalankan blok pertama yang benar.")


def nilai(R):
    x = R.randint(40, 100)
    return pyout(["nilai = %d" % x, "if nilai >= 90:", "  print('A')", "elif nilai >= 80:", "  print('B')", "elif nilai >= 70:", "  print('C')", "else:", "  print('D')"],
                 ["A", "B", "C", "D"], "Nilai %d dibandingkan dengan batas 90, 80, dan 70 secara berurutan." % x)


def lista(R):
    xs = R.sample(range(1, 50), R.randint(5, 7))
    k = R.randrange(6)
    T = "t = " + lst(xs)
    if k == 0:
        i = R.randint(1, len(xs) - 1)
        return pyout([T, "print(t[%d])" % i], [xs[i - 1], xs[(i + 1) % len(xs)], i, xs[-i]], "Indeks dimulai dari 0: t[%d] adalah elemen ke-%d." % (i, i + 1))
    if k == 1:
        return pyout([T, "print(t[-1] + t[0])"], [xs[-1] + xs[1], xs[-2] + xs[0], xs[0], xs[-1] * 2], "t[-1] adalah elemen terakhir dan t[0] adalah elemen pertama.")
    if k == 2:
        x = R.randint(50, 99)
        return pyout([T, "t.append(%d)" % x, "print(len(t))"], [len(xs), x, len(xs) + 2, 1], "append menambahkan satu elemen di akhir, jadi panjangnya bertambah 1.")
    if k == 3:
        return pyout([T, "print([x * 2 for x in t if x %% 2 == 0])"], [lst([x * 2 for x in xs]), lst([x for x in xs if x % 2 == 0]), lst([x * 2 for x in xs if x % 2]), "[]"],
                     "List comprehension ini hanya mengambil elemen genap lalu mengalikan masing-masing dengan 2.")
    if k == 4:
        a = R.randint(1, len(xs) - 3)
        return pyout([T, "print(t[%d:%d])" % (a, a + 2)], [lst(xs[a:a + 3]), lst(xs[a - 1:a + 1]), lst(xs[a + 1:a + 3]), lst(xs[a:a + 1])], "Irisan t[%d:%d] berhenti sebelum indeks %d." % (a, a + 2, a + 2))
    return pyout([T, "m = t[0]", "for x in t:", "  if x > m:", "    m = x", "print(m)"], [min(xs), xs[0], xs[-1], sum(xs)], "Ini algoritma mencari maksimum: m menyimpan nilai terbesar yang sudah ditemukan.")


NAMA = ["Siti", "Budi", "Rina", "Andi", "Dewi", "Rizky", "Putri", "Fajar"]


def registro(R):
    k = R.randrange(5)
    nn = R.sample(NAMA, 3)
    vv = R.sample(range(60, 100), 3)
    D = "d = {" + ", ".join("'%s': %d" % (a, c) for a, c in zip(nn, vv)) + "}"
    if k == 0:
        return pyout([D, "print(d['%s'])" % nn[1]], [vv[0], vv[2], nn[1], "KeyError"], "Nilai diambil berdasarkan kuncinya.")
    if k == 1:
        return pyout([D, "d['Agus'] = 85", "print(len(d))"], ["3", "85", "5", "1"], "Kunci baru menambah satu pasangan, jadi sekarang ada 4.")
    if k == 2:
        return pyout([D, "s = 0", "for c in d:", "  s = s + d[c]", "print(s)"], [str(sum(vv) + 1), nn[0], str(max(vv)), "3"], "Perulangan melewati setiap kunci; d[c] adalah nilai dari tiap kunci.")
    if k == 3:
        u = R.randint(12, 15)
        return pyout(["siswa = {'nama': '%s', 'umur': %d, 'nilai': %d}" % (nn[0], u, vv[1]), "print(siswa['nilai'] + siswa['umur'])"],
                     [u, vv[1], vv[1] + u + 1, "%s%d" % (nn[0], vv[1])], "Sebuah rekaman menyimpan beberapa atribut bernama; nilai dijumlahkan dengan umur.")
    return pyout([D, "print('%s' in d)" % R.choice(nn + ["Agus"])], ["True", "False", "None", "KeyError"], "in memeriksa apakah kunci ada di dalam dictionary.")


def funcion(R):
    a, c = R.randint(2, 6), R.randint(1, 9)
    k = R.randrange(4)
    if k == 0:
        return pynum(["def f(x):", "  return %d * x + %d" % (a, c), "print(f(f(1)))"], [a + c, a * (a + c), a * a + c, 2 * (a + c)], "f(1) = %d; lalu f(%d) = %d." % (a + c, a + c, a * (a + c) + c))
    if k == 1:
        n = R.randint(3, 7)
        return pynum(["def jumlah(n):", "  s = 0", "  for i in range(1, n + 1):", "    s = s + i", "  return s", "print(jumlah(%d))" % n], [n * (n - 1) // 2, n * n, n + 1, n * (n + 1)],
                     "1 + 2 + … + %d = %d." % (n, n * (n + 1) // 2))
    if k == 2:
        w, h = R.randint(2, 9), R.randint(2, 9)
        return pynum(["def luas(p, l):", "  return p * l", "print(luas(%d, %d) + luas(%d, %d))" % (w, h, h, 2)], [w * h + h + 2, w * h, 2 * (w + h), w * h * 2], "Fungsi yang sama dipakai untuk persegi panjang yang berbeda: %d + %d = %d." % (w * h, h * 2, w * h + h * 2))
    return pynum(["def g(x):", "  if x > %d:" % c, "    return x - %d" % c, "  return x + %d" % a, "print(g(%d) + g(%d))" % (c + a, c)], [2 * a, c + a, a + c + 1, 0],
                 "g(%d) = %d dan g(%d) = %d." % (c + a, a, c, c + a))


def texto_py(R):
    w = R.choice(["komputer", "algoritma", "python", "keyboard", "variabel", "program", "internet", "jaringan"])
    k = R.randrange(4)
    if k == 0:
        return pyout(["s = '%s'" % w, "print(len(s))"], [len(w) - 1, len(w) + 1, w[-1], len(w) * 2], "len menghasilkan jumlah karakter.")
    if k == 1:
        return pyout(["s = '%s'" % w, "print(s[1:4])"], [w[1:5], w[0:3], w[2:4], w[1]], "Irisan s[1:4] mengambil indeks 1, 2, dan 3.")
    if k == 2:
        c = R.choice(sorted(set(w)))
        return pyout(["s = '%s'" % w, "n = 0", "for c in s:", "  if c == '%s':" % c, "    n = n + 1", "print(n)"], [w.count(c) + 1, len(w), w.index(c), 0 if w.count(c) else 1],
                     "Hitung berapa kali ‘%s’ muncul: %d." % (c, w.count(c)))
    return pyout(["s = '%s'" % w, "print(s[::-1])"], [w, w[1:], w[:-1][::-1], w.upper()], "Irisan [::-1] membalik teks.")


# ------------------------------------------------------------ debugging
def depura(R):
    k = R.randrange(5)
    n = R.randint(3, 8)
    if k == 0:
        L = ["s = 0", "for i in range(1, %d):" % (n + 1), "  s = s + i", "print('jumlah:', s)"]
        bad = R.randint(1, 3)
        L2 = L[:]
        L2[bad] = {1: "for i in range(1, %d)" % (n + 1), 2: "s = s + i", 3: "print('jumlah:', s"}[bad]
        why = {1: "tanda titik dua di akhir for hilang", 2: "baris di dalam perulangan harus menjorok (indentasi)", 3: "tanda kurung tutup hilang"}[bad]
    elif k == 1:
        L2 = ["umur = input('Umur: ')", "lahir = 2026 - umur", "print(lahir)"]
        bad, why = 1, "input menghasilkan teks, jadi harus diubah dulu dengan int(umur)"
    elif k == 2:
        L2 = ["t = [4, 8, 15]", "print(t[3])"]
        bad, why = 1, "list ini hanya punya indeks 0, 1, dan 2, jadi t[3] tidak ada"
    elif k == 3:
        L2 = ["n = %d" % n, "if n = %d:" % n, "  print('sama')"]
        bad, why = 1, "untuk membandingkan dipakai ==, bukan ="
    else:
        L2 = ["x = %d" % n, "while x > 0:", "  print(x)", "x = x - 1"]
        bad, why = 3, "x = x - 1 berada di luar perulangan (tanpa indentasi), jadi perulangan tidak pernah berhenti"
    opts = ["baris %d" % (i + 1) for i in range(len(L2))]
    while len(opts) < 4:
        opts.append("tidak ada baris yang salah")
    return sq(code(L2) + "Program ini mengandung kesalahan. Di baris berapa kesalahannya?", "baris %d" % (bad + 1), [o for o in opts if o != "baris %d" % (bad + 1)],
              "Kesalahannya di baris %d: %s." % (bad + 1, why))


# ------------------------------------------------------------ algoritma klasik
def insertion(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(2, 4)
    t = xs[:]
    for i in range(1, k + 1):
        x, j = t[i], i
        while j > 0 and t[j - 1] > x:
            t[j] = t[j - 1]
            j -= 1
        t[j] = x
    return sq("Insertion sort diterapkan pada %s. Bagaimana isi list setelah elemen berindeks 1 sampai %d disisipkan?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 2]) + xs[k + 2:]), lst(sorted(xs[:k]) + xs[k:])], "Setelah %d langkah, %d elemen pertama sudah terurut satu sama lain." % (k, k + 1))


def selection(R):
    xs = R.sample(range(1, 40), 6)
    k = R.randint(1, 3)
    t = xs[:]
    for i in range(k):
        m = min(range(i, len(t)), key=lambda j: t[j])
        t[i], t[m] = t[m], t[i]
    return sq("Selection sort diterapkan pada %s. Bagaimana isi list setelah %d langkah?" % (lst(xs), k), lst(t),
              [lst(sorted(xs)), lst(xs), lst(sorted(xs[:k + 1]) + xs[k + 1:]), lst(sorted(xs)[:k] + [x for x in xs if x not in sorted(xs)[:k]])],
              "Pada setiap langkah dicari nilai terkecil di bagian yang belum terurut, lalu ditukar dengan elemen pertama bagian itu.")


def bubble(R):
    xs = R.sample(range(1, 40), 6)
    t = xs[:]
    sw = 0
    for i in range(5):
        if t[i] > t[i + 1]:
            t[i], t[i + 1] = t[i + 1], t[i]
            sw += 1
    if R.random() < 0.5:
        return sq("Bubble sort (dari kecil ke besar) pada %s: bagaimana isi list setelah putaran pertama?" % lst(xs), lst(t), [lst(sorted(xs)), lst(xs), lst(xs[1:] + xs[:1])],
                  "Bandingkan dua elemen bertetangga dan tukar jika urutannya salah; di akhir putaran, nilai terbesar berada paling belakang.")
    return nq("Bubble sort (dari kecil ke besar) pada %s: berapa kali terjadi pertukaran pada putaran pertama?" % lst(xs), sw, [sw + 1, 5, sw - 1 if sw else 6, 6 - sw], "", "Hitung pasangan bertetangga yang ditukar: %d." % sw)


def search(R):
    k = R.randrange(3)
    if k == 0:
        xs = R.sample(range(1, 60), 8)
        x = R.choice(xs)
        i = xs.index(x)
        return nq("Dengan pencarian sekuensial (linear), <b>%d</b> dicari dalam %s dari awal sampai akhir. Berapa kali perbandingan dilakukan sampai ditemukan?" % (x, lst(xs)), i + 1,
                  [i, 8, i + 2, 8 - i], "", "Satu elemen dibandingkan setiap kali: %d ada di posisi ke-%d." % (x, i + 1))
    n = R.choice([7, 15, 31, 63, 100, 1000, 1000000])
    if k == 1:
        c = math.floor(math.log2(n)) + 1
        return nq("Dalam list terurut berisi <b>%s</b> elemen, paling banyak berapa kali perbandingan yang dilakukan pencarian biner?" % mil(n), c, [n // 2, n, c * 2, c + 3], "",
                  "Setiap langkah membagi list menjadi dua: sekitar log₂(n) + 1 = %d perbandingan." % c)
    t = sorted(R.sample(range(1, 99), 9))
    x = R.choice(t)
    g, d, s = 0, len(t) - 1, []
    while g <= d:
        m = (g + d) // 2
        s.append(t[m])
        if t[m] == x:
            break
        if t[m] < x:
            g = m + 1
        else:
            d = m - 1
    return nq("<b>%d</b> dicari dengan pencarian biner dalam %s (tengah = (awal + akhir) // 2). Dengan berapa nilai %d dibandingkan?" % (x, lst(t), x), len(s),
              [t.index(x) + 1 if t.index(x) + 1 != len(s) else len(s) + 1, len(s) + 1, 9, len(s) - 1 if len(s) > 1 else 4], "", "Nilai yang dibandingkan: %s." % ", ".join(map(str, s)))


def kompleksitas(R):
    k = R.randrange(3)
    n = R.choice([1000, 2000, 10000])
    f = R.choice([2, 3, 10])
    if k == 0:
        return nq("Sebuah algoritma O(n²) membutuhkan 1 detik untuk n = %s. Kira-kira berapa detik untuk n = %s?" % (mil(n), mil(n * f)), f * f, [f, 2 * f, f ** 3, f + 1], "detik",
                  "Jika n menjadi %d kali lebih besar, waktunya bertambah %d² = %d kali." % (f, f, f * f))
    if k == 1:
        return nq("Sebuah algoritma O(n) membutuhkan 2 detik untuk n = %s. Kira-kira berapa detik untuk n = %s?" % (mil(n), mil(n * f)), 2 * f, [2 * f * f, f, 2 + f, 4 * f], "detik",
                  "Dengan biaya linear, waktu bertambah sebanding dengan n: %d × 2 = %d detik." % (f, 2 * f))
    xs = [("for i in range(n): s = s + i", "O(n)"), ("for i in range(n):<br>\u00a0\u00a0for j in range(n): c = c + 1", "O(n²)"), ("x = t[0] + t[-1]", "O(1)"),
          ("pencarian biner dalam list terurut", "O(log n)"), ("selection sort", "O(n²)"), ("merge sort", "O(n log n)"), ("mencari nilai terbesar dalam list", "O(n)")]
    c, a = R.choice(xs)
    return sq("Berapa kompleksitas waktu dari: <b>%s</b>?" % c, a, [x for x in ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n²)"] if x != a], "Perhatikan bagaimana jumlah operasi bertambah seiring n: %s." % a)


def _calls(n):
    return 1 if n <= 1 else 1 + _calls(n - 1) + _calls(n - 2)


def rekursi(R):
    k = R.randrange(4)
    if k == 0:
        n = R.randint(3, 7)
        return pynum(["def f(n):", "  if n == 0:", "    return 1", "  return n * f(n - 1)", "print(f(%d))" % n], [math.factorial(n - 1), n * (n + 1) // 2, math.factorial(n + 1), n * n],
                     "f menghitung faktorial: %d! = %d." % (n, math.factorial(n)))
    if k == 1:
        a, n = R.randint(2, 3), R.randint(3, 6)
        return pynum(["def p(b, n):", "  if n == 0:", "    return 1", "  return b * p(b, n - 1)", "print(p(%d, %d))" % (a, n)], [a * n, a ** (n - 1), n ** a, a ** (n + 1)], "p menghitung pangkat: %d^%d = %d." % (a, n, a ** n))
    if k == 2:
        n = R.randint(100, 9999)
        return pynum(["def s(n):", "  if n < 10:", "    return n", "  return n % 10 + s(n // 10)", "print(s(%d))" % n], [len(str(n)), n % 10, int(str(n)[::-1]) % 100, sum(int(c) for c in str(n)) + 1],
                     "s menjumlahkan angka-angka penyusun %d." % n)
    n = R.randint(3, 6)
    return nq(code(["def f(n):", "  if n <= 1:", "    return n", "  return f(n - 1) + f(n - 2)", "print(f(%d))" % n]) + "Berapa kali fungsi f dipanggil seluruhnya (termasuk panggilan pertama)?",
              _calls(n), [_calls(n) - 1, n, 2 ** n, _calls(n) + 2], "", "Setiap panggilan dengan n ≥ 2 memanggil dua kali lagi: f(%d) menghasilkan %d panggilan seluruhnya." % (n, _calls(n)))


def stack_queue(R):
    k = R.randrange(2)
    ops, st, out = [], [], []
    for _ in range(R.randint(5, 8)):
        if st and R.random() < 0.4:
            out.append(st.pop() if k == 0 else st.pop(0))
            ops.append("pop" if k == 0 else "dequeue")
        else:
            x = R.randint(1, 99)
            st.append(x)
            ops.append(("push(%d)" if k == 0 else "enqueue(%d)") % x)
    if not st or not out:
        return None
    nama = "stack (tumpukan)" if k == 0 else "queue (antrean)"
    if R.random() < 0.5:
        a = st[-1] if k == 0 else st[0]
        return sq("Pada %s yang kosong dilakukan operasi: %s. Elemen apa yang keluar pada pengambilan berikutnya?" % (nama, ", ".join(ops)), str(a),
                  [str(st[0] if k == 0 else st[-1])] + [str(x) for x in out[-2:]] + [str(len(st))], "Stack bersifat LIFO (yang terakhir masuk keluar pertama); queue bersifat FIFO (yang pertama masuk keluar pertama).")
    return sq("Pada %s yang kosong dilakukan operasi: %s. Elemen apa yang terakhir diambil?" % (nama, ", ".join(ops)), str(out[-1]), [str(x) for x in st[-2:]] + [str(x) for x in out[:-1][-2:]],
              "Ikuti operasinya satu per satu (%s)." % ("LIFO" if k == 0 else "FIFO"))


# ------------------------------------------------------------ graf dan pohon
def _graf(R):
    s = list("ABCDEF")[:R.randint(5, 6)]
    e = set()
    for i in range(1, len(s)):
        e.add(tuple(sorted((s[i], R.choice(s[:i])))))
    for _ in range(R.randint(1, 3)):
        p = tuple(sorted(R.sample(s, 2)))
        e.add(p)
    return s, sorted(e)


def graf(R):
    s, e = _graf(R)
    adj = {x: sorted([b2 for a, b2 in e if a == x] + [a for a, b2 in e if b2 == x]) for x in s}
    txt = ", ".join("%s–%s" % p for p in e)
    k = R.randrange(5)
    if k == 0:
        x = R.choice(s)
        d = len(adj[x])
        return nq("Sebuah graf tak berarah memiliki sisi: %s. Berapa derajat simpul <b>%s</b>?" % (txt, x), d, [d + 1, d - 1 if d > 1 else 4, len(e), len(s)], "", "%s terhubung dengan %s." % (x, ", ".join(adj[x])))
    if k == 1:
        return nq("Sebuah graf tak berarah memiliki sisi: %s. Berapa banyak sisinya?" % txt, len(e), [len(s), len(e) * 2, len(e) + 1, len(e) - 1], "", "Hitung pasangan dalam daftar: %d." % len(e))
    if k == 2:
        tot = sum(len(adj[x]) for x in s)
        return nq("Sebuah graf tak berarah memiliki sisi: %s. Berapa jumlah derajat semua simpulnya?" % txt, tot, [len(e), tot + 1, len(s), tot // 2 + 1], "",
                  "Setiap sisi dihitung dua kali, sekali di tiap ujungnya: 2 × %d = %d." % (len(e), tot))
    dist = {"A": 0}
    q = ["A"]
    while q:
        x = q.pop(0)
        for y in adj[x]:
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)
    if k == 3:
        x = R.choice(s[1:])
        return nq("Graf dengan sisi: %s. Berapa jumlah sisi paling sedikit pada lintasan dari A ke <b>%s</b>?" % (txt, x), dist[x], [dist[x] + 1, dist[x] + 2, len(s) - 1 if len(s) - 1 != dist[x] else 1], "",
                  "Mulai dari A dan bergerak lapis demi lapis melalui tetangga, %s dicapai dalam %d sisi." % (x, dist[x]))
    seen, q = ["A"], ["A"]
    while q:
        x = q.pop(0)
        for y in adj[x]:
            if y not in seen:
                seen.append(y)
                q.append(y)
    dfs = []

    def go(x):
        dfs.append(x)
        for y in adj[x]:
            if y not in dfs:
                go(y)
    go("A")
    return sq("Graf dengan sisi: %s. Bagaimana urutan penelusuran BFS (melebar) dari A (tetangga diurutkan menurut abjad)?" % txt, " ".join(seen),
              [" ".join(dfs), " ".join(s), " ".join(["A"] + sorted(s[1:], reverse=True))], "BFS mengunjungi semua tetangga A dulu, lalu tetangga dari tetangga itu (memakai queue).")


def pohon(R):
    vals = R.sample(range(1, 60), R.randint(6, 8))
    t = None

    def ins(t, v):
        if t is None:
            return [v, None, None]
        if v < t[0]:
            t[1] = ins(t[1], v)
        else:
            t[2] = ins(t[2], v)
        return t
    for v in vals:
        t = ins(t, v)

    def h(t):
        return 0 if t is None else 1 + max(h(t[1]), h(t[2]))

    def pre(t):
        return [] if t is None else [t[0]] + pre(t[1]) + pre(t[2])

    def ino(t):
        return [] if t is None else ino(t[1]) + [t[0]] + ino(t[2])

    def daun(t):
        return 0 if t is None else (1 if t[1] is None and t[2] is None else daun(t[1]) + daun(t[2]))
    q = "Nilai %s disisipkan berurutan ke dalam pohon pencarian biner yang kosong. " % lst(vals)
    k = R.randrange(4)
    if k == 0:
        return nq(q + "Berapa tinggi pohonnya (pohon yang hanya berisi akar tingginya 1)?", h(t), [h(t) + 1, h(t) - 1, len(vals), len(vals) // 2], "",
                  "Tinggi adalah jumlah simpul pada lintasan terpanjang dari akar ke daun: %d." % h(t))
    if k == 1:
        f = daun(t)
        return nq(q + "Berapa banyak daun (simpul tanpa anak) pada pohon itu?", f, [f + 1, f - 1 if f > 1 else 3, len(vals) - f, len(vals)], "", "Hitung simpul yang tidak punya anak kiri maupun kanan: %d." % f)
    if k == 2:
        return sq(q + "Bagaimana hasil penelusuran inorder (kiri, akar, kanan)?", " ".join(map(str, ino(t))), [" ".join(map(str, pre(t))), " ".join(map(str, vals)), " ".join(map(str, sorted(vals, reverse=True)))],
                  "Pada pohon pencarian biner, penelusuran inorder menghasilkan nilai dari kecil ke besar.")
    return sq(q + "Bagaimana hasil penelusuran preorder (akar, kiri, kanan)?", " ".join(map(str, pre(t))), [" ".join(map(str, ino(t))), " ".join(map(str, vals[::-1])), " ".join(map(str, sorted(vals, reverse=True)))],
              "Preorder: akar dulu, lalu subpohon kiri, lalu subpohon kanan.")


# ------------------------------------------------------------ automata
def automata(R):
    k = R.randrange(3)
    if k == 0:
        s = "".join(R.choice("01") for _ in range(R.randint(4, 8)))
        par = s.count("1") % 2 == 0
        return sq("Sebuah automata memiliki keadaan GENAP (awal) dan GANJIL. Saat membaca 1 keadaannya berganti; saat membaca 0 keadaannya tetap. Di keadaan apa automata berakhir setelah membaca <b>%s</b>?" % s,
                  "GENAP" if par else "GANJIL", ["GANJIL" if par else "GENAP", "macet pada angka 0 pertama", "kembali ke awal setiap membaca 0"], "String itu berisi %d angka 1, jadi keadaannya berganti %d kali." % (s.count("1"), s.count("1")))
    if k == 1:
        seq = [R.choice(["kartu", "dorong"]) for _ in range(R.randint(4, 7))]
        st = "terkunci"
        n = 0
        for e in seq:
            if st == "terkunci" and e == "kartu":
                st = "terbuka"
            elif st == "terbuka" and e == "dorong":
                st = "terkunci"
                n += 1
        q = ("Gerbang putar di stasiun mula-mula <b>terkunci</b>. Menempelkan kartu membuka kuncinya; dorongan saat gerbang terbuka meloloskan satu orang lalu gerbang terkunci lagi; selain itu tidak ada perubahan. "
             "Kejadian: %s. ") % ", ".join(seq)
        if R.random() < 0.5:
            return sq(q + "Bagaimana keadaan gerbang di akhir?", st, ["terbuka" if st == "terkunci" else "terkunci", "rusak", "tanpa keadaan"], "Ikuti tabel transisi kejadian demi kejadian.")
        return nq(q + "Berapa orang yang lewat?", n, [n + 1, seq.count("kartu"), seq.count("dorong"), n + 2], "", "Orang hanya lewat jika ada dorongan saat gerbang terbuka: %d." % n)
    w = "".join(R.choice("ab") for _ in range(R.randint(3, 6)))
    ok = w.endswith("ab")
    return sq("Sebuah automata menerima kata (dengan huruf a dan b) yang berakhiran ‘ab’. Apakah kata <b>%s</b> diterima?" % w, "ya" if ok else "tidak",
              ["tidak" if ok else "ya", "hanya jika diawali a", "tergantung panjangnya"], ("Kata %s berakhiran ‘ab’." if ok else "Kata %s tidak berakhiran ‘ab’.") % w)


# ------------------------------------------------------------ jaringan
def ip(R):
    a, c, d, e = R.choice([192, 10, 172]), R.randint(0, 255), R.randint(0, 255), R.randint(1, 254)
    if a == 192:
        c = 168
    m = R.choice([24, 16, 8])
    k = R.randrange(3)
    addr = "%d.%d.%d.%d" % (a, c, d, e)
    if k == 0:
        net = {24: "%d.%d.%d.0" % (a, c, d), 16: "%d.%d.0.0" % (a, c), 8: "%d.0.0.0" % a}[m]
        return sq("Berapa alamat jaringan dari perangkat <b>%s/%d</b>?" % (addr, m), net, ["%d.%d.%d.0" % (a, c, d), "%d.%d.0.0" % (a, c), "%d.0.0.0" % a, "%d.%d.%d.255" % (a, c, d)],
                  "Subnet mask /%d mempertahankan %d bit pertama (%d byte) dan membuat sisanya nol." % (m, m, m // 8))
    if k == 1:
        h = 2 ** (32 - m) - 2
        return nq("Berapa perangkat yang dapat diberi alamat dalam jaringan <b>/%d</b>?" % m, h, [2 ** (32 - m), h + 1, 2 ** m - 2, 32 - m], "",
                  "Tersisa %d bit untuk perangkat: 2^%d − 2 = %s (dikurangi alamat jaringan dan alamat broadcast)." % (32 - m, 32 - m, mil(h)))
    o = R.choice(["%d.%d.%d.%d" % (a, c, d, R.randint(1, 254)), "%d.%d.%d.%d" % (a, c, (d + 1) % 256, e)])
    same = o.split(".")[:m // 8] == addr.split(".")[:m // 8]
    return sq("Perangkat <b>%s</b> dan <b>%s</b> memakai subnet mask /%d. Apakah keduanya berada di jaringan yang sama?" % (addr, o, m), "ya" if same else "tidak", ["tidak" if same else "ya", "hanya jika ada router", "tidak dapat ditentukan"],
              "Bandingkan %d byte pertama dari kedua alamat." % (m // 8))


def kecepatan(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("Berapa detik yang dibutuhkan untuk mengirim file <b>%d MB</b> dengan koneksi <b>%d Mbps</b>?" % (mb, d), t, [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "detik",
              "%d MB = %s Mbit; %s : %d = %d detik." % (mb, mil(mb * 8), mil(mb * 8), d, t))


def paket(R):
    k = R.randrange(3)
    if k == 0:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("Sebuah file berukuran <b>%s byte</b> dibagi menjadi paket yang masing-masing membawa paling banyak <b>%s byte</b> data. Berapa paket yang diperlukan?" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "", "%s : %s = %s; dibulatkan ke atas: %d paket." % (mil(f), mil(p), num(f / p), n))
    if k == 1:
        n = R.randint(5, 9)
        order = list(range(1, n + 1))
        R.shuffle(order)
        return sq("Paket-paket sebuah pesan tiba dengan urutan %s. Setiap paket membawa nomor urut. Apa yang dilakukan komputer penerima?" % ", ".join(map(str, order)),
                  "mengurutkan paket menurut nomor urut lalu menyusun kembali pesannya", ["membuang paket yang tidak berurutan", "menampilkan pesan sesuai urutan kedatangan", "meminta seluruh pesan dikirim ulang"],
                  "Nomor urut memungkinkan pesan disusun kembali dengan benar walaupun paketnya datang tidak berurutan.")
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("Sebuah pesan dikirim dalam <b>%d paket</b> dan %d paket hilang di perjalanan. Berapa paket yang harus dikirim ulang?" % (n, p), p,
              [n, n - p, p + 1, 1 if p != 1 else 2], "", "Hanya paket yang hilang yang dikirim ulang: %d." % p)


# ------------------------------------------------------------ data dan lembar kerja
def lembar(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(6)
    if k == 0:
        return nq(tab + "Berapa nilai yang ditampilkan sel berisi rumus <b>=SUM(A1:A4)</b>?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "Jumlah A1 sampai A4: %d." % sum(A))
    if k == 1:
        return nq(tab + "Berapa nilai yang ditampilkan sel berisi rumus <b>=MAX(B1:B4)</b>?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "", "Nilai terbesar dari B1 sampai B4 adalah %d." % max(B_))
    if k == 2:
        i = R.randint(0, 3)
        return nq(tab + "Berapa nilai yang ditampilkan rumus <b>=A%d*B%d</b>?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "", "%d × %d = %d." % (A[i], B_[i], A[i] * B_[i]))
    if k == 3:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "Berapa nilai yang ditampilkan rumus <b>=COUNTIF(A1:A4;\">%d\")</b>?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "Hitung sel yang nilainya lebih dari %d." % v)
    if k == 4:
        s = sum(B_)
        if s % 4:
            return None
        return nq(tab + "Berapa nilai yang ditampilkan rumus <b>=AVERAGE(B1:B4)</b>?", s // 4, [s, s // 4 + 1, max(B_), s // 2], "", "(%s) : 4 = %d." % (" + ".join(map(str, B_)), s // 4))
    return sq("Sel C1 berisi <b>=A1+B$1</b>. Rumus apa yang muncul jika rumus itu disalin ke C3?", "=A3+B$1", ["=A3+B$3", "=A1+B$1", "=A3+B3"],
              "Referensi relatif A1 berubah menjadi A3; pada B$1 barisnya dikunci oleh tanda dolar.")


SISWA = [("Siti", "7A", 85), ("Budi", "7B", 70), ("Rina", "7A", 92), ("Andi", "7C", 65), ("Dewi", "7B", 78), ("Rizky", "7C", 74), ("Putri", "7A", 81), ("Fajar", "7B", 96)]


def sql_tab(rows):
    return "<b>Siswa</b><table class='sn-table'><tr><th>nama</th><th>kelas</th><th>nilai</th></tr>" + "".join("<tr><td>%s</td><td>%s</td><td>%d</td></tr>" % r for r in rows) + "</table>"


def sql(R):
    rows = R.sample(SISWA, 6)
    k = R.randrange(5)
    if k == 0:
        n = R.choice([70, 75, 80, 85])
        c = sum(1 for r in rows if r[2] >= n)
        return nq(sql_tab(rows) + "Berapa baris yang dihasilkan kueri ini?<span class='code'>SELECT nama FROM Siswa WHERE nilai &gt;= %d;</span>" % n, c, [c + 1, 6 - c, c - 1 if c else 6, 6], "", "Yang tersisa hanya nilai yang lebih besar atau sama dengan %d." % n)
    if k == 1:
        cl = R.choice(sorted({r[1] for r in rows}))
        s = [r[2] for r in rows if r[1] == cl]
        return nq(sql_tab(rows) + "Apa hasil kueri ini?<span class='code'>SELECT MAX(nilai) FROM Siswa WHERE kelas = '%s';</span>" % cl, max(s), [min(s), sum(s), len(s), 100], "", "Nilai tertinggi di kelas %s adalah %d." % (cl, max(s)))
    if k == 2:
        c = len({r[1] for r in rows})
        return nq(sql_tab(rows) + "Apa hasil kueri ini?<span class='code'>SELECT COUNT(DISTINCT kelas) FROM Siswa;</span>", c, [6, c + 1, c - 1 if c > 1 else 4, 3 if c != 3 else 2], "", "DISTINCT menghitung setiap kelas hanya sekali.")
    if k == 3:
        o = sorted(rows, key=lambda r: (r[2], r[0]))
        return sq(sql_tab(rows) + "Nama siapa yang muncul di baris pertama hasilnya?<span class='code'>SELECT nama FROM Siswa ORDER BY nilai;</span>", o[0][0], [o[-1][0], rows[0][0] if rows[0][0] != o[0][0] else rows[1][0], o[1][0]],
                  "ORDER BY mengurutkan dari kecil ke besar jika tidak ada keterangan lain.")
    g = {}
    for r in rows:
        g[r[1]] = g.get(r[1], 0) + 1
    return nq(sql_tab(rows) + "Berapa baris yang dihasilkan kueri ini?<span class='code'>SELECT kelas, COUNT(*) FROM Siswa GROUP BY kelas;</span>", len(g), [6, len(g) + 1, max(g.values()) if max(g.values()) != len(g) else 5, 1], "",
              "GROUP BY membuat satu baris untuk setiap kelas yang berbeda.")


def statistik(R):
    xs = sorted(R.sample(range(2, 40), R.choice([5, 7])))
    R.shuffle(xs)
    k = R.randrange(3)
    if k == 0:
        s = sorted(xs)
        return pyout(["t = " + lst(xs), "t.sort()", "print(t[len(t) // 2])"], [xs[len(xs) // 2], s[len(s) // 2 - 1], s[len(s) // 2 + 1], sum(xs) // len(xs)],
                     "Setelah diurutkan, elemen di tengah adalah median: %d." % s[len(s) // 2])
    if k == 1:
        return pynum(["t = " + lst(xs), "print(max(t) - min(t))"], [max(xs), max(xs) + min(xs), len(xs), max(xs) - min(xs) + 1], "Jangkauan adalah nilai terbesar dikurangi nilai terkecil: %d − %d." % (max(xs), min(xs)))
    tot = sum(xs)
    return pynum(["t = " + lst(xs), "print(sum(t) // len(t))"], [tot, tot // len(xs) + 1, len(xs), tot % len(xs)], "sum menjumlahkan nilai dan // memberi bagian bulat dari rata-rata: %d // %d." % (tot, len(xs)))


# ------------------------------------------------------------ keamanan dan kriptografi
def caesar(R):
    w = R.choice(["RAHASIA", "PYTHON", "ROUTER", "BINER", "PESAN", "SEKOLAH", "KUNCI", "SANDI"])
    k = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + k) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("<b>%s</b> dienkripsi dengan sandi Caesar berkunci %d (geser ke kanan, alfabet 26 huruf). Apa pesan terenkripsinya?" % (w, k), c,
                  ["".join(chr((ord(x) - 65 + k + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - k) % 26 + 65) for x in w), c[::-1]], "Setiap huruf maju %d posisi dalam alfabet." % k)
    return sq("Pesan <b>%s</b> dienkripsi dengan sandi Caesar berkunci %d (alfabet 26 huruf). Apa teks aslinya?" % (c, k), w,
              ["".join(chr((ord(x) - 65 + k) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - k + 1) % 26 + 65) for x in c)], "Setiap huruf dimundurkan %d posisi." % k)


def xor(R):
    a, c = R.randint(1, 255), R.randint(1, 255)
    return sq("Hitung XOR per bit: <b>%s XOR %s</b>" % (b(a), b(c)), b(a ^ c), [b(a | c), b(a & c), b((a ^ c) ^ 1)], "XOR bernilai 1 jika kedua bit berbeda.")


SIMB = [(36, "huruf kecil dan angka"), (52, "huruf besar dan huruf kecil"), (62, "huruf besar, huruf kecil, dan angka")]


def sandi(R):
    k = R.randrange(6)
    if k == 3:
        m, nama = R.choice(SIMB)
        n = R.choice([2, 3])
        return nq("Sebuah kata sandi terdiri dari <b>%d karakter</b> yang dipilih dari %d simbol (%s). Berapa banyak kata sandi berbeda yang mungkin?" % (n, m, nama), m ** n, [m * n, (m - 1) ** n, m ** (n - 1), m * m * n * 2], "",
                  "Ada %d pilihan di setiap posisi dari %d posisi: %d^%d = %s." % (m, n, m, n, mil(m ** n)))
    if k == 4:
        m, nama = R.choice(SIMB + [(10, "angka"), (26, "huruf kecil")])
        return nq("Pada kata sandi yang tersusun dari %s (%d simbol), jumlah kata sandi yang mungkin dikalikan berapa jika ditambah <b>satu karakter</b>?" % (nama, m), m, [2, m + 1, m * 2, m - 1], "",
                  "Posisi baru punya %d pilihan, jadi totalnya menjadi %d kali lebih banyak." % (m, m))
    if k == 5:
        n = R.randint(3, 6)
        r = R.choice([10, 100, 1000])
        if 10 ** n <= r:
            return None
        t = 10 ** n // r
        return nq("Sebuah program mencoba <b>%s kata sandi per detik</b>. Dalam kasus terburuk, berapa lama waktu untuk mencoba semua PIN %d angka?" % (mil(r), n), t, [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "detik",
                  "10^%d = %s kemungkinan; %s : %s = %s detik." % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("Sebuah PIN terdiri dari <b>%d angka</b> (0 sampai 9). Berapa banyak PIN berbeda yang mungkin?" % n, 10 ** n, [10 * n, 9 ** n, n ** 10, 10 ** (n - 1)], "", "Ada 10 pilihan di setiap posisi: 10^%d = %s." % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("Sebuah kata sandi terdiri dari <b>%d huruf</b> kecil (26 huruf). Berapa banyak kata sandi berbeda yang mungkin?" % n, 26 ** n, [26 * n, 25 ** n, 26 ** (n - 1), n ** 26 if n < 3 else 26 * 26 * n], "",
                  "26 pilihan di setiap posisi: 26^%d = %s." % (n, mil(26 ** n)))
    a, c = R.choice([(10, 4), (10, 6), (26, 4), (62, 4)]), R.choice([1000, 10000, 100000])
    tot = a[0] ** a[1]
    t = tot / c
    if t != int(t):
        return None
    return nq("Sebuah program mencoba <b>%s kata sandi per detik</b>. Dalam kasus terburuk, berapa detik untuk mencoba semua kata sandi %d karakter yang dipilih dari %d simbol?" % (mil(c), a[1], a[0]), int(t),
              [int(t) * 2, int(t) // 2 if int(t) > 1 else 3, a[0] * a[1], int(t) + 1], "detik", "%d^%d = %s kata sandi; %s : %s = %s detik." % (a[0], a[1], mil(tot), mil(tot), mil(c), mil(int(t))))


# ------------------------------------------------------------ komputasi paralel
def paralel(R):
    k = R.randrange(3)
    if k == 0:
        n = R.choice([2, 4, 5, 8, 10])
        t = R.choice([40, 60, 80, 120, 200])
        if t % n:
            return None
        return nq("Sebuah tugas memerlukan <b>%d menit</b> pada satu prosesor dan dapat dibagi menjadi bagian yang sama besar dan saling bebas. Berapa lama dengan <b>%d prosesor</b> dalam kondisi ideal?" % (t, n), t // n,
                  [t * n, t - n, t, t // n + n], "menit", "Setiap prosesor mengerjakan 1/%d pekerjaan secara bersamaan: %d : %d = %d menit." % (n, t, n, t // n))
    if k == 1:
        s, p = R.choice([(10, 50), (20, 40), (30, 60), (10, 90), (20, 80)])
        n = R.choice([2, 5, 10])
        if p % n:
            return None
        tot = s + p // n
        return nq("Sebuah program memiliki <b>%d detik</b> pekerjaan yang hanya bisa dikerjakan berurutan dan <b>%d detik</b> pekerjaan yang dapat dibagi ke beberapa prosesor. Berapa lama dengan %d prosesor?" % (s, p, n), tot,
                  [(s + p) // n, s + p, p // n, s * n + p // n], "detik", "Bagian berurutan tidak bisa dipercepat: %d + %d : %d = %d detik." % (s, p, n, tot))
    d = R.choice([2, 3, 4])
    c = R.choice([3, 4, 5, 6])
    return nq("Sebuah file disimpan di <b>%d server</b> berbeda, dengan %d salinan untuk setiap bagian. Dalam kasus terburuk, berapa server yang boleh rusak bersamaan tanpa ada bagian yang hilang?" % (c * d, d), d - 1,
              [d, c, c * d - 1, d + 1], "", "Jika setiap bagian punya %d salinan, bagian itu baru hilang jika %d server rusak sekaligus: %d kerusakan masih aman." % (d, d, d - 1))


# ------------------------------------------------------------ robotika
ARAH = ["utara", "timur", "selatan", "barat"]


def robot(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["maju", "maju", "kanan", "kiri"])
        cmds.append(c)
        if c == "maju":
            x += [0, 1, 0, -1][d]
            y += [1, 0, -1, 0][d]
        elif c == "kanan":
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = "Sebuah robot mulai di titik (0, 0) menghadap ke <b>utara</b>. Perintah ‘maju’ memindahkan satu kotak; ‘kanan’ dan ‘kiri’ memutar 90° tanpa berpindah. Perintah: %s. " % ", ".join(cmds)
    if R.random() < 0.5:
        a = "(%d, %d)" % (x, y)
        return sq(q + "Di titik mana robot berhenti?", a, ["(%d, %d)" % (y, x), "(%d, %d)" % (x + 1, y), "(%d, %d)" % (x, y - 1), "(%d, %d)" % (-x, y)],
                  "Ikuti perintahnya satu per satu sambil mengingat arah hadap robot.")
    return sq(q + "Ke arah mana robot menghadap di akhir?", ARAH[d], [z for z in ARAH if z != ARAH[d]], "Setiap putaran ke kanan berpindah satu arah mata angin searah jarum jam; ke kiri berlawanan arah jarum jam.")


def sensor(R):
    k = R.randrange(2)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        return pyout(["jarak = %d" % v, "if jarak < %d:" % lim, "  print('berhenti')", "else:", "  print('maju')"], ["berhenti", "maju", "belok", "error"],
                     "Sensor mengukur %d cm; batasnya %d cm." % (v, lim))
    cahaya = R.randint(0, 100)
    return pyout(["cahaya = %d" % cahaya, "if cahaya < 30:", "  print('lampu menyala')", "elif cahaya < 70:", "  print('lampu redup')", "else:", "  print('lampu mati')"],
                 ["lampu menyala", "lampu redup", "lampu mati", "error"], "Program membandingkan bacaan sensor cahaya (%d) dengan batas 30 dan 70." % cahaya)


# ------------------------------------------------------------ AI dan data
def akurasi(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    k = R.randrange(2)
    tab = ("<table class='sn-table'><tr><th></th><th>diprediksi spam</th><th>diprediksi bukan spam</th></tr><tr><th>spam</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>bukan spam</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if k == 0:
        return nq(tab + "Sebuah model AI mengklasifikasikan %d email. Berapa yang diklasifikasikan dengan benar?" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "", "Benar = %d + %d = %d." % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "Berapa akurasi model itu (persentase jawaban benar, dibulatkan)?", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "Akurasi = benar : total = %d : %d ≈ %d%%." % (tp + tn, tot, p))


def tetangga(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["kucing", "anjing"]))
        if (p[0], p[1]) not in [(q[0], q[1]) for q in pts]:
            pts.append(p)
    x, y = R.randint(1, 8), R.randint(1, 8)
    k = R.choice([1, 3])
    d = sorted(pts, key=lambda p: ((p[0] - x) ** 2 + (p[1] - y) ** 2, p[0], p[1]))
    dd = [(p[0] - x) ** 2 + (p[1] - y) ** 2 for p in d]
    if dd[k - 1] == dd[k]:
        return None
    vote = [p[2] for p in d[:k]]
    a = max(sorted(set(vote)), key=vote.count)
    txt = "; ".join("(%d, %d) %s" % p for p in pts)
    return sq("Data latih: %s. Dengan metode k tetangga terdekat (k-NN), <b>k = %d</b>, dan jarak garis lurus, label apa yang diberikan pada titik (%d, %d)?" % (txt, k, x, y),
              a, ["kucing" if a == "anjing" else "anjing", "seri", "tidak ada"], "%d titik terdekat: %s." % (k, "; ".join("(%d, %d) %s" % p for p in d[:k])))


def x_sum(v, t):
    return sum(v + i for i in range(t))


def simulasi(R):
    k = R.randrange(3)
    if k == 0:
        p, r, n = R.choice([100, 200, 500]), R.choice([2, 3]), R.randint(2, 4)
        return pynum(["populasi = %d" % p, "for tahun in range(%d):" % n, "  populasi = populasi * %d" % r, "print(populasi)"], [p * r * n, p * r ** (n - 1), p + r * n, p * r ** (n + 1)],
                     "Populasi dikalikan %d setiap tahun, sebanyak %d kali: %d × %d^%d." % (r, n, p, r, n))
    if k == 1:
        s, d, n = R.choice([1000, 2000, 5000]), R.choice([10, 20, 50]), R.randint(3, 6)
        return pynum(["air = %d" % s, "hari = 0", "while air > %d:" % (s - d * n), "  air = air - %d" % d, "  hari = hari + 1", "print(hari)"], [n + 1, n - 1, s // d, d],
                     "Tangki berkurang %d setiap hari sampai mencapai %d: %d hari." % (d, s - d * n, n))
    v, t = R.choice([2, 3, 4, 5]), R.randint(3, 6)
    return pynum(["x = 0", "v = %d" % v, "for t in range(%d):" % t, "  x = x + v", "  v = v + 1", "print(x)"], [v * t, x_sum(v, t) + v, v + t, x_sum(v, t) - 1],
                 "Pada setiap langkah kecepatan ditambahkan ke posisi lalu kecepatan bertambah 1: %s." % " + ".join(str(v + i) for i in range(t)))
