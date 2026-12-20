# -*- coding: utf-8 -*-
"""Ujian teori SIM bagian 1: rambu peringatan, rambu larangan, rambu perintah dan petunjuk, lampu dan marka (drv.py id rambu-dan-marka)."""
import drv
import id_drv_signs as S
import id_drv_q as Q
from sci_common import item
from us_dmv import near

P_, L_, R_, J_ = S.keys("P"), S.keys("L"), S.keys("R"), S.keys("J")
ALL = list(S.SIGNS)


def U(*a, **k):
    return drv.U("id", *a, **k)


def ctx(f, opts):
    def g(R, lv):
        it = f(R, lv)
        if it:
            c = R.choice(opts)
            if c:
                it["q"] = c + " " + it["q"]
        return it
    g.__name__ = f.__name__
    return g


def pick3(R, ws, a):
    w = [x for x in dict.fromkeys(ws) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


def rp(x):
    return "Rp" + "{:,}".format(x).replace(",", ".")


GEN = ["", "Kamu sedang mengemudikan mobil pribadi.", "Kamu mengemudi sambil membawa keluarga.", "Kamu sedang belajar mengemudi bersama instruktur.",
       "Kamu berangkat kerja dengan mobil.", "Kamu mengantar anak ke sekolah.", "Kamu mengemudikan mobil sewaan.", "Mobilmu membawa banyak barang."]
WX = ["", "Hari sudah malam.", "Hujan turun cukup deras.", "Jalan tertutup kabut.", "Hari masih pagi sekali.", "Matahari rendah dan menyilaukan.",
      "Hari menjelang magrib."]


# ================================================================ rambu peringatan
P_QA = [
    ("Bagaimana bentuk dan warna rambu peringatan?", "Belah ketupat berwarna kuning dengan lambang hitam",
     ["Lingkaran putih bertepi merah", "Lingkaran biru dengan lambang putih", "Persegi hijau dengan tulisan putih"],
     "Rambu peringatan memberi tahu bahaya atau tempat berbahaya di depan. Bentuknya belah ketupat, warnanya kuning dengan lambang hitam."),
    ("Apa yang sebaiknya dilakukan pengemudi saat melihat rambu peringatan?", "Waspada dan mengurangi kecepatan bila perlu",
     ["Selalu berhenti sebentar", "Membunyikan klakson panjang", "Menyalakan lampu hazard"],
     "Rambu peringatan tidak melarang apa pun, tetapi memberi tahu ada bahaya di depan. Bersiaplah dan kurangi kecepatan."),
    ("Di bawah rambu peringatan ada papan tambahan ‘100 m’. Apa artinya?", "Bahaya itu ada sekitar 100 m di depan",
     ["Panjang bagian berbahaya 100 m", "Jaga jarak 100 m dengan kendaraan di depan", "Dilarang parkir sejauh 100 m"],
     "Papan tambahan yang hanya berisi jarak menunjukkan jarak ke tempat berbahaya."),
    ("Rambu peringatan pekerjaan jalan berwarna oranye. Apa yang harus dilakukan?", "Kurangi kecepatan dan waspadai pekerja serta alat berat",
     ["Tambah kecepatan agar cepat lewat", "Mendahului kendaraan di bagian itu", "Berhenti dan menunggu pekerjaan selesai"],
     "Di tempat pekerjaan jalan, lajur menyempit dan ada pekerja. Kurangi kecepatan dan ikuti petunjuk petugas."),
    ("Bagaimana cara melewati perlintasan kereta api tanpa palang pintu?", "Berhenti sejenak, lihat ke kiri dan kanan, lalu lewat bila aman",
     ["Lewat dengan cepat agar tidak tertabrak", "Membunyikan klakson lalu langsung lewat", "Mengikuti rapat kendaraan di depan"],
     "Pasal 114 UU 22/2009: di perlintasan sebidang, pengemudi wajib berhenti ketika sinyal berbunyi atau palang mulai ditutup, dan wajib mendahulukan kereta api."),
    ("Siapa yang harus didahulukan di perlintasan sebidang kereta api?", "Kereta api", ["Kendaraan yang lebih dulu sampai", "Kendaraan dari arah kiri", "Pejalan kaki"],
     "Pasal 114 UU 22/2009: pengemudi wajib mendahulukan kereta api dan memberi hak utama kepada kendaraan yang lebih dulu melintasi rel."),
    ("Mesin mobilmu mati tepat di atas rel kereta api. Apa yang pertama kali dilakukan?", "Segera keluarkan semua penumpang menjauhi rel",
     ["Mencoba menghidupkan mesin berkali-kali", "Menelepon bengkel dan menunggu di dalam mobil", "Mendorong mobil sambil penumpang tetap di dalam"],
     "Keselamatan orang lebih penting dari mobil. Keluarkan semua orang dari rel, lalu beri tahu petugas atau 112."),
    ("Bagaimana memakai rem yang benar di turunan yang curam?", "Pakai gigi rendah agar rem mesin ikut bekerja",
     ["Memindahkan gigi ke netral", "Menginjak rem kaki terus-menerus", "Menarik rem tangan sambil berjalan"],
     "Jika hanya memakai rem kaki terlalu lama, rem bisa terlalu panas dan tidak pakem."),
    ("Rambu ‘jalan licin’ ada di depan. Apa yang harus dihindari?", "Mengerem, membelok, dan menambah gas secara mendadak",
     ["Mengurangi kecepatan", "Menjaga jarak lebih jauh", "Memegang setir dengan dua tangan"],
     "Di jalan licin ban mudah tergelincir, jadi hindari semua gerakan yang mendadak."),
    ("Rambu ‘banyak anak-anak’ ada di depan. Bagaimana mengemudi yang benar?", "Pelan-pelan dan siap berhenti kalau ada anak menyeberang",
     ["Membunyikan klakson terus", "Menambah kecepatan agar anak minggir", "Berjalan di tengah jalan"],
     "Anak-anak bisa tiba-tiba berlari ke jalan. Kurangi kecepatan agar bisa berhenti kapan saja."),
    ("Rambu ‘jembatan sempit’ ada di depan dan ada mobil dari arah depan. Apa yang sebaiknya dilakukan?", "Mengurangi kecepatan dan memberi kesempatan mobil itu lewat lebih dulu bila perlu",
     ["Masuk jembatan bersamaan", "Menyalakan lampu jauh agar mobil itu berhenti", "Mendahului kendaraan di jembatan"],
     "Jembatan sempit mungkin hanya cukup untuk satu kendaraan. Kurangi kecepatan dan beri jalan bila jembatan tidak cukup untuk berpapasan."),
    ("Rambu ‘alat pembatas kecepatan’ (polisi tidur) ada di depan. Apa yang dilakukan?", "Mengurangi kecepatan sebelum sampai di polisi tidur",
     ["Menambah kecepatan supaya mobil melompat", "Membelok ke trotoar untuk menghindarinya", "Mengerem keras di atas polisi tidur"],
     "Polisi tidur dibuat agar kendaraan berjalan pelan. Kurangi kecepatan sebelum sampai."),
]
P_TF = [
    "Rambu peringatan berbentuk [belah ketupat|lingkaran|segi delapan|segitiga terbalik] dan berwarna kuning",
    "Rambu peringatan memberi tahu adanya [bahaya di depan|larangan|perintah wajib|arah ke kota]",
    "Rambu peringatan untuk pekerjaan jalan berwarna [oranye|biru|hijau|putih]",
    "Pada rambu ‘tikungan ke kiri’, jalan di depan membelok ke [kiri|kanan|bawah|belakang]",
    "Di perlintasan kereta api, pengemudi wajib [mendahulukan kereta api|mendahului kereta api|membunyikan klakson panjang|menyalakan lampu hazard]",
    "Ketika palang pintu perlintasan mulai ditutup, pengemudi wajib [berhenti|mempercepat kendaraan|melewati palang dengan zig-zag|mundur ke jalur kanan]",
    ("Papan tambahan berisi jarak di bawah rambu peringatan menunjukkan jarak ke tempat berbahaya", "Papan tambahan berisi jarak menunjukkan panjang jalan yang boleh dipakai parkir"),
    ("Di turunan curam sebaiknya memakai gigi rendah agar rem mesin membantu", "Di turunan curam sebaiknya memindahkan gigi ke netral agar hemat bensin"),
    ("Di jalan licin, mengerem mendadak bisa membuat mobil tergelincir", "Di jalan licin, mengerem mendadak adalah cara paling aman untuk berhenti"),
    "Di dekat rambu ‘banyak anak-anak’ pengemudi harus [mengurangi kecepatan|menambah kecepatan|terus membunyikan klakson|berjalan di bahu jalan]",
    "Rambu ‘simpang empat’ memberi tahu ada [persimpangan|bundaran|jembatan|terowongan] di depan",
    "Di jalan dua arah, kendaraan dari depan berjalan di lajur [kanan|kiri|tengah|bahu] dilihat dari pengemudi",
    ("Rambu peringatan tidak melarang apa pun, tetapi mengajak pengemudi bersiap menghadapi bahaya", "Rambu peringatan selalu mewajibkan pengemudi berhenti sebentar"),
    ("Hewan di jalan sering muncul tiba-tiba, jadi kurangi kecepatan di dekat rambu ‘hewan’", "Di dekat rambu ‘hewan’ sebaiknya membunyikan klakson panjang agar hewan lari ke tengah jalan"),
    ("Mesin mati di atas rel: keluarkan penumpang dulu, baru urus mobil", "Mesin mati di atas rel: penumpang sebaiknya tetap di dalam mobil sambil menunggu bantuan"),
]

HAZ = [("tikungan-kiri", "Jalan di depan membelok ke kiri"), ("tikungan-kanan", "Jalan di depan membelok ke kanan"),
       ("tikungan-tajam", "Tikungan tajam di depan"), ("tikungan-ganda", "Tikungan beruntun di depan"),
       ("simpang-empat", "Persimpangan empat di depan"), ("simpang-tiga", "Persimpangan tiga di depan"),
       ("bundaran-p", "Bundaran di depan"), ("apill-p", "Lampu lalu lintas di depan"), ("penyeberang", "Tempat orang menyeberang di depan"),
       ("anak", "Banyak anak-anak, misalnya sekolah, di depan"), ("sepeda", "Banyak pesepeda di depan"), ("hewan", "Hewan mungkin menyeberang"),
       ("licin", "Jalan licin di depan"), ("turunan", "Turunan curam di depan"), ("jembatan-sempit", "Jembatan sempit di depan"),
       ("penyempitan", "Jalan menyempit di depan"), ("dua-arah", "Jalan dua arah di depan"), ("polisi-tidur", "Alat pembatas kecepatan di depan"),
       ("perlintasan-p", "Perlintasan kereta api tanpa palang pintu"), ("pekerjaan", "Pekerjaan jalan di depan")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Bahaya apa yang diberitahukan rambu peringatan ini?", a, w, "Ini %s. Artinya: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


def p_dist(R, lv):
    k = R.choice(P_)
    z = R.choice([50, 100, 150, 200, 300, 500])
    if R.random() < 0.6:
        opts = ["Sekitar %d m di depan" % x for x in (50, 100, 150, 200, 300, 500) if x != z]
        R.shuffle(opts)
        return item(S.one(k) + "Di bawah rambu ini ada papan tambahan ‘%d m’. Di mana tempat berbahaya itu?" % z, "Sekitar %d m di depan" % z, opts[:3],
                    "Papan tambahan yang berisi jarak menunjukkan jarak ke tempat berbahaya, yaitu sekitar %d m di depan." % z)
    km = R.choice([1, 2, 3, 4, 5])
    a = "Bagian berbahaya sepanjang %d km dimulai di sini" % km
    w = ["Bahaya baru dimulai %d km di depan" % km, "Hanya %d00 m pertama yang berbahaya" % km, "Bagian berbahaya sepanjang %d km dimulai di sini" % (km + 2)]
    return item(S.one(k) + "Di bawah rambu ini ada papan tambahan ‘%d km’ dengan panah ke atas di kedua ujungnya. Apa artinya?" % km, a, w,
                "Papan tambahan dengan panah di kedua ujung menunjukkan panjang bagian jalan yang berbahaya, di sini %d km." % km)


def reaction(R, lv):
    v = R.choice([30, 40, 50, 60, 70, 80, 90, 100])
    t = R.choice([1, 1, 1.5, 2])
    d = round(v / 3.6 * t)
    a = "Sekitar %d m" % d
    w = ["Sekitar %d m" % x for x in sorted({round(v / 3.6), round(v * t), max(3, d - 8), d + 10, round(v / 10 * t)}) if x != d]
    R.shuffle(w)
    tt = ("%g" % t).replace(".", ",")
    animal = R.choice(["seekor sapi", "seekor kambing", "seekor anjing", "seekor kerbau", "sekelompok ayam"])
    return item(S.one("hewan") + "Kamu melaju %d km/jam lalu melihat %s masuk ke jalan. Kamu butuh %s detik sebelum menginjak rem. "
                "Berapa jauh mobil berjalan selama waktu itu (jarak reaksi)?" % (v, animal, tt), a, w[:3],
                "%d km/jam sama dengan sekitar %s m per detik (%d ÷ 3,6). Dalam %s detik mobil berjalan sekitar %d m. Jarak henti = jarak reaksi + jarak pengereman."
                % (v, ("%.1f" % (v / 3.6)).replace(".", ","), v, tt, d))


RAIL = [("Sinyal perlintasan berbunyi dan lampu merah berkedip.", "Berhenti di depan perlintasan sampai sinyal berhenti berbunyi"),
        ("Palang pintu perlintasan mulai turun.", "Berhenti dan tidak masuk ke perlintasan"),
        ("Jalan di seberang rel macet sehingga tidak ada tempat untuk mobilmu.", "Menunggu di depan perlintasan sampai ada tempat di seberang"),
        ("Mobilmu mogok di atas rel dan sinyal mulai berbunyi.", "Segera keluarkan semua penumpang menjauhi rel"),
        ("Perlintasan ini tidak punya palang pintu dan tidak ada penjaga.", "Berhenti sejenak, lihat kiri dan kanan, lalu lewat bila aman"),
        ("Satu kereta baru saja lewat, tetapi sinyal masih berbunyi.", "Tetap menunggu karena kereta lain bisa datang")]


def rail(R, lv):
    sit, a = R.choice(RAIL)
    w = pick3(R, [x[1] for x in RAIL] + ["Lewat cepat sebelum kereta datang", "Melewati sela palang pintu dengan zig-zag"], a)
    return item(S.one("perlintasan-p") + "%s Apa yang harus dilakukan?" % sit, a, w,
                "Ketika sinyal berbunyi atau palang ditutup, jangan masuk ke perlintasan. Masuklah hanya bila ada tempat di seberang, supaya mobil tidak berhenti di atas rel.")


CURVE = [("Sebelum masuk tikungan", "Kurangi kecepatan di jalan lurus sebelum tikungan"),
         ("Saat berada di tikungan", "Jangan menambah gas; putar setir dengan halus pada kecepatan tetap"),
         ("Saat keluar dari tikungan", "Tambah gas pelan-pelan setelah jalan di depan terlihat lurus")]


def curve(R, lv):
    k = R.choice(["tikungan-tajam", "tikungan-ganda", "tikungan-kiri", "tikungan-kanan"])
    when, a = R.choice(CURVE)
    w = pick3(R, [x[1] for x in CURVE] + ["Mengerem keras di tengah tikungan", "Memotong tikungan melewati garis tengah", "Mendahului kendaraan di tikungan"], a)
    return item(S.one(k) + "%s, cara mengemudi yang benar adalah …" % when, a, w,
                "Kurangi kecepatan sebelum tikungan, jangan mengerem keras di dalamnya, dan tambah gas pelan-pelan saat keluar.")


# ================================================================ rambu larangan
L_QA = [
    ("Rambu larangan biasanya berbentuk apa?", "Lingkaran putih bertepi merah", ["Belah ketupat kuning", "Lingkaran biru", "Persegi hijau"],
     "Rambu larangan melarang atau membatasi sesuatu. Kebanyakan berbentuk lingkaran putih dengan tepi merah."),
    ("Apa beda berhenti dan parkir?", "Berhenti hanya sementara dan pengemudi tidak meninggalkan kendaraan",
     ["Berhenti boleh sampai satu jam", "Parkir hanya untuk menurunkan penumpang", "Tidak ada bedanya"],
     "UU 22/2009: berhenti adalah keadaan kendaraan tidak bergerak untuk sementara dan pengemudi tidak meninggalkan kendaraan. Parkir adalah keadaan tidak bergerak yang ditinggalkan pengemudi."),
    ("Di tempat dengan rambu ‘dilarang parkir’, bolehkah menurunkan penumpang sebentar?", "Boleh, karena berhenti sebentar tidak dilarang",
     ["Tidak boleh sama sekali", "Boleh, asal tidak lebih dari satu jam", "Hanya boleh malam hari"],
     "Rambu ‘dilarang parkir’ (huruf P dicoret) melarang parkir, tetapi berhenti sebentar masih boleh."),
    ("Di tempat dengan rambu ‘dilarang berhenti’, bolehkah menurunkan penumpang?", "Tidak boleh", ["Boleh, asal sebentar", "Boleh, asal lampu hazard menyala", "Boleh, asal pengemudi tetap di dalam"],
     "Rambu ‘dilarang berhenti’ (huruf S dicoret) melarang berhenti dan juga parkir."),
    ("Apa yang dilakukan di rambu STOP?", "Berhenti penuh di garis henti, lalu jalan bila aman",
     ["Pelan-pelan tanpa berhenti bila sepi", "Membunyikan klakson lalu jalan", "Berhenti hanya bila ada polisi"],
     "Di rambu STOP, kendaraan wajib berhenti penuh walaupun jalan tampak sepi."),
    ("Apa arti rambu segitiga terbalik bertepi merah?", "Beri kesempatan kendaraan di jalan utama lewat lebih dulu",
     ["Wajib berhenti penuh", "Dilarang masuk", "Jalan satu arah"],
     "Ini rambu ‘beri jalan’. Kurangi kecepatan dan berhenti bila perlu untuk memberi jalan."),
    ("Rambu batas kecepatan ‘60’ ada di jalan. Apa artinya?", "Kecepatan paling tinggi 60 km/jam", ["Kecepatan paling rendah 60 km/jam", "Jarak 60 m ke tempat berbahaya", "Berat kendaraan paling banyak 60 ton"],
     "Angka dalam lingkaran bertepi merah adalah batas kecepatan paling tinggi."),
    ("Rambu ‘dilarang mendahului’ ada di jalan. Apa yang tidak boleh dilakukan?", "Mendahului kendaraan bermotor lain",
     ["Berhenti di pinggir jalan", "Membelok ke kiri", "Menyalakan lampu"],
     "Rambu ini melarang mendahului sampai ada rambu akhir larangan atau persimpangan."),
    ("Rambu dengan angka ‘3,5 m’ dan dua segitiga di atas dan bawah artinya …", "Kendaraan yang tingginya lebih dari 3,5 m dilarang masuk",
     ["Kendaraan lebih lebar dari 3,5 m dilarang masuk", "Jaga jarak 3,5 m", "Kecepatan paling tinggi 35 km/jam"],
     "Rambu ini membatasi tinggi kendaraan beserta muatannya."),
    ("Siapa yang harus didahulukan di jalan yang ada rambu ‘beri jalan’?", "Kendaraan di jalan utama", ["Kendaraan dari arah kanan saja", "Kendaraan yang lebih kecil", "Kendaraan yang membunyikan klakson"],
     "Di rambu ‘beri jalan’, kendaraan dari jalan cabang memberi jalan kepada kendaraan di jalan utama."),
    ("Berapa denda paling banyak karena melanggar rambu lalu lintas?", "Rp500.000", ["Rp50.000", "Rp1.000.000", "Rp5.000.000"],
     "Pasal 287 ayat (1) UU 22/2009: melanggar rambu atau marka diancam kurungan paling lama 2 bulan atau denda paling banyak Rp500.000."),
    ("Berapa denda paling banyak karena melanggar batas kecepatan?", "Rp500.000", ["Rp100.000", "Rp250.000", "Rp1.000.000"],
     "Pasal 287 ayat (5) UU 22/2009: melanggar batas kecepatan paling tinggi atau paling rendah diancam kurungan paling lama 2 bulan atau denda paling banyak Rp500.000."),
]
L_TF = [
    "Rambu larangan kebanyakan berbentuk lingkaran putih dengan tepi [merah|biru|hijau|kuning]",
    "Rambu STOP berbentuk [segi delapan|segitiga terbalik|belah ketupat|persegi]",
    "Rambu ‘beri jalan’ berbentuk [segitiga terbalik|segi delapan|lingkaran biru|persegi hijau]",
    "Rambu ‘dilarang parkir’ berisi huruf [P|S|T|H] yang dicoret",
    "Rambu ‘dilarang berhenti’ berisi huruf [S|P|B|T] yang dicoret",
    "Di rambu STOP, kendaraan wajib [berhenti penuh|melambat saja|membunyikan klakson|menyalakan lampu hazard]",
    "Berhenti adalah keadaan kendaraan tidak bergerak untuk sementara dan pengemudi [tidak meninggalkan kendaraan|pergi berbelanja|mematikan lampu|tidur di jok]",
    ("Di tempat dengan rambu ‘dilarang parkir’, menurunkan penumpang sebentar masih boleh", "Di tempat dengan rambu ‘dilarang parkir’, berhenti sebentar juga dilarang"),
    ("Rambu ‘dilarang berhenti’ juga berarti dilarang parkir", "Rambu ‘dilarang berhenti’ hanya melarang berhenti, tetapi parkir masih boleh"),
    "Angka di dalam lingkaran bertepi merah menunjukkan kecepatan paling [tinggi|rendah|rata-rata|aman di malam hari]",
    "Melanggar rambu lalu lintas diancam denda paling banyak [Rp500.000|Rp50.000|Rp5.000.000|Rp10.000.000]",
    "Rambu dengan angka 3,5 m dan dua segitiga membatasi [tinggi|lebar|panjang|berat] kendaraan",
    ("Rambu ‘dilarang masuk’ berbentuk lingkaran merah dengan garis putih mendatar", "Rambu ‘dilarang masuk’ berbentuk lingkaran biru dengan panah putih"),
    ("Rambu ‘dilarang membunyikan isyarat suara’ biasanya dipasang di dekat rumah sakit atau sekolah", "Rambu ‘dilarang membunyikan isyarat suara’ mewajibkan pengemudi membunyikan klakson"),
]

SPEEDS = [("jalan bebas hambatan (jalan tol)", 100), ("jalan antarkota", 80), ("jalan di kawasan perkotaan", 50), ("jalan di kawasan permukiman", 30)]


def speed_scene(R, lv):
    k = R.choice(["maks-30", "maks-40", "maks-60", "maks-80", "maks-100"])
    lim = int(k.split("-")[1])
    v = lim + R.choice([-15, -10, -5, 0, 5, 10, 15, 20, 25])
    ok = v <= lim
    a = "Ya, masih di bawah atau sama dengan batas" if ok else "Tidak, melebihi batas %d km/jam" % (v - lim)
    w = ["Ya, masih di bawah atau sama dengan batas", "Tidak, melebihi batas %d km/jam" % abs(v - lim), "Ya, batas itu hanya berlaku untuk truk",
         "Ya, asal tidak ada polisi", "Tidak, karena harus di bawah separuh batas"]
    w = [x for x in w if x != a][:3]
    return item(S.one(k) + "Speedometer menunjukkan %d km/jam. Apakah kecepatan ini sesuai dengan rambu?" % v, a, w,
                "Rambu ini membatasi kecepatan paling tinggi %d km/jam. %d km/jam %s." % (lim, v, "tidak melebihi batas" if ok else "melebihi batas"))


def road_speed(R, lv):
    road, v = R.choice(SPEEDS)
    if R.random() < 0.5:
        w = ["%d km/jam" % x[1] for x in SPEEDS if x[1] != v]
        return item("Bila tidak ada rambu batas kecepatan, berapa batas kecepatan paling tinggi di %s?" % road, "%d km/jam" % v, w,
                    "PM 111/2015: jalan bebas hambatan 100 km/jam, jalan antarkota 80 km/jam, kawasan perkotaan 50 km/jam, kawasan permukiman 30 km/jam.")
    over = R.choice([5, 10, 15, 20, 30])
    a = "Ya, %d km/jam melebihi batas %d km/jam" % (v + over, v)
    w = ["Tidak, karena tidak ada rambu batas kecepatan", "Tidak, batas itu hanya berlaku malam hari", "Tidak, karena kelebihannya kurang dari %d km/jam" % (over + 10)]
    return item("Kamu melaju %d km/jam di %s yang tidak memiliki rambu batas kecepatan. Apakah kamu melanggar?" % (v + over, road), a, w,
                "Tanpa rambu pun ada batas umum (PM 111/2015). Di %s batasnya %d km/jam." % (road, v))


HALT = [("menurunkan penumpang selama satu menit, pengemudi tetap di mobil", True, True),
        ("menunggu teman 10 menit dengan mesin hidup dan pengemudi di mobil", True, True),
        ("meninggalkan mobil untuk membeli makanan", False, True),
        ("meninggalkan mobil semalaman", False, True),
        ("menaikkan penumpang sebentar", True, True)]


def halt_scene(R, lv):
    k = R.choice(["dilarang-parkir", "dilarang-berhenti"])
    sit, is_stop, _ = R.choice(HALT)
    allowed = (k == "dilarang-parkir" and is_stop)
    a = "Boleh" if allowed else "Tidak boleh"
    w = ["Boleh" if not allowed else "Tidak boleh", "Boleh, asal lampu hazard menyala", "Boleh, asal hanya pada hari libur"]
    why = ("Ini berhenti, bukan parkir. Rambu ‘dilarang parkir’ tidak melarang berhenti." if allowed else
           ("Rambu ‘dilarang berhenti’ melarang berhenti dan parkir." if k == "dilarang-berhenti" else "Meninggalkan kendaraan termasuk parkir, dan itu dilarang."))
    return item(S.one(k) + "Bolehkah %s di tempat dengan rambu ini?" % sit, a, w, why)


def stop_give(R, lv):
    k = R.choice(["stop", "beri-jalan"])
    sit = R.choice(["Jalan utama tampak kosong.", "Ada sepeda motor mendekat dari jalan utama.", "Ada pejalan kaki di dekat garis henti.", "Jalan utama ramai."])
    if k == "stop":
        a = "Berhenti penuh di garis henti, lalu jalan bila aman"
    else:
        a = "Kurangi kecepatan dan beri jalan; berhenti bila perlu"
    w = pick3(R, ["Berhenti penuh di garis henti, lalu jalan bila aman", "Kurangi kecepatan dan beri jalan; berhenti bila perlu",
                  "Jalan terus tanpa mengurangi kecepatan", "Membunyikan klakson agar kendaraan lain berhenti", "Menyalakan lampu jauh lalu masuk"], a)
    return item(S.one(k) + "Kamu sampai di rambu ini dari jalan cabang. %s Apa yang dilakukan?" % sit, a, w,
                "Rambu STOP mewajibkan berhenti penuh walau jalan kosong. Rambu ‘beri jalan’ mewajibkan memberi jalan; berhenti hanya bila perlu.")


def height(R, lv):
    lim = 3.5
    h = R.choice([2.6, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 4.0, 4.2])
    ok = h <= lim
    f = lambda x: ("%.1f" % x).replace(".", ",")
    a = "Boleh lewat" if ok else "Tidak boleh lewat"
    w = ["Tidak boleh lewat" if ok else "Boleh lewat", "Boleh lewat bila berjalan pelan", "Boleh lewat bila muatan diikat kuat"]
    return item(
        S.one("tinggi") + "Tinggi mobil boks beserta muatannya %s m. Bolehkah mobil itu lewat di tempat dengan rambu ini?" % f(h), a, w,
        "Yang dihitung adalah tinggi kendaraan beserta muatannya. %s m %s %s m." % (f(h), "tidak lebih dari" if ok else "lebih dari", f(lim)))


# ================================================================ rambu perintah dan petunjuk
R_QA = [
    ("Rambu perintah biasanya berbentuk apa?", "Lingkaran biru dengan lambang putih", ["Lingkaran putih bertepi merah", "Belah ketupat kuning", "Persegi hijau"],
     "Rambu perintah menyatakan perintah yang wajib dilakukan. Bentuknya lingkaran biru dengan lambang putih."),
    ("Rambu petunjuk ke kota atau jalan nasional biasanya berwarna apa?", "Hijau dengan tulisan putih", ["Kuning dengan tulisan hitam", "Merah dengan tulisan putih", "Oranye dengan tulisan hitam"],
     "Rambu petunjuk arah ke kota berwarna hijau. Rambu petunjuk tempat umum seperti SPBU dan rumah sakit berwarna biru."),
    ("Di bundaran di Indonesia, kendaraan berputar ke arah mana?", "Searah jarum jam", ["Berlawanan arah jarum jam", "Boleh ke mana saja", "Ke arah yang paling sepi"],
     "Di Indonesia kendaraan berjalan di lajur kiri, jadi di bundaran kendaraan berputar searah jarum jam."),
    ("Rambu lingkaran biru dengan angka ‘60’ bergaris bawah artinya …", "Kecepatan paling rendah 60 km/jam", ["Kecepatan paling tinggi 60 km/jam", "Jarak ke tol 60 km", "Lajur khusus kendaraan 60 ton"],
     "Rambu perintah dengan angka bergaris bawah menunjukkan kecepatan minimum. Di jalan tol, kecepatan paling rendah biasanya 60 km/jam."),
    ("Di jalan tol, lajur paling kanan dipakai untuk …", "Mendahului", ["Berjalan pelan", "Berhenti darurat", "Kendaraan berat berjalan terus"],
     "Di jalan tol, lajur kiri untuk berjalan dan lajur kanan untuk mendahului. Bahu jalan hanya untuk keadaan darurat."),
    ("Bahu jalan di jalan tol boleh dipakai untuk …", "Berhenti dalam keadaan darurat", ["Mendahului kendaraan yang lambat", "Beristirahat dan tidur", "Menunggu teman"],
     "Bahu jalan tol hanya untuk keadaan darurat. Untuk beristirahat, pakai rest area."),
    ("Rambu ‘lajur khusus bus’ ada di atas lajur kiri. Bolehkah mobil pribadi memakai lajur itu?", "Tidak boleh", ["Boleh, kalau lajur itu kosong", "Boleh, kalau sedang terburu-buru", "Boleh, kalau membawa penumpang"],
     "Lajur khusus hanya untuk kendaraan yang ditunjukkan pada rambu."),
    ("Rambu persegi biru bergambar orang di atas zebra cross artinya …", "Tempat penyeberangan pejalan kaki", ["Tempat menunggu bus", "Trotoar khusus sepeda", "Dilarang menyeberang"],
     "Ini rambu petunjuk tempat penyeberangan. Kurangi kecepatan dan dahulukan pejalan kaki yang menyeberang."),
    ("Apa yang dilakukan bila ada pejalan kaki sedang menyeberang di zebra cross?", "Berhenti dan mendahulukan pejalan kaki",
     ["Membunyikan klakson agar mereka cepat", "Lewat di belakang mereka tanpa berhenti", "Menyalakan lampu jauh"],
     "Pasal 106 ayat (2) UU 22/2009: pengemudi wajib mengutamakan keselamatan pejalan kaki dan pesepeda."),
    ("Rambu persegi panjang biru dengan panah putih ke kanan artinya …", "Jalan satu arah ke kanan", ["Wajib belok kanan di depan", "Dilarang belok kanan", "Lajur kanan untuk bus"],
     "Ini rambu petunjuk jalan satu arah. Kendaraan hanya boleh berjalan searah panah."),
]
R_TF = [
    "Rambu perintah berbentuk lingkaran berwarna [biru|merah|kuning|hijau]",
    "Rambu petunjuk arah ke kota berwarna [hijau|kuning|merah|oranye]",
    "Di bundaran di Indonesia kendaraan berputar [searah jarum jam|berlawanan arah jarum jam|ke arah mana saja|ke arah yang sepi]",
    "Di jalan tol, kecepatan paling tinggi biasanya [100|60|80|120] km/jam",
    "Di jalan tol, kecepatan paling rendah biasanya [60|40|30|80] km/jam",
    "Di jalan tol, lajur kanan dipakai untuk [mendahului|berjalan pelan|berhenti darurat|menunggu teman]",
    "Bahu jalan tol hanya untuk [keadaan darurat|mendahului|beristirahat|menurunkan penumpang]",
    ("Rambu perintah harus diikuti oleh pengemudi", "Rambu perintah hanya berupa saran dan boleh diabaikan"),
    ("Rambu petunjuk SPBU dan rumah sakit berwarna biru", "Rambu petunjuk SPBU dan rumah sakit berwarna merah"),
    ("Di zebra cross, pengemudi wajib mendahulukan pejalan kaki yang menyeberang", "Di zebra cross, pejalan kaki wajib menunggu mobil lewat dulu"),
    ("Lajur khusus bus tidak boleh dipakai mobil pribadi", "Lajur khusus bus boleh dipakai mobil pribadi bila lajur itu kosong"),
    ("Di jalan satu arah, kendaraan hanya boleh berjalan searah panah", "Di jalan satu arah, sepeda motor boleh melawan arah"),
    ("Rambu ‘wajib ikuti lajur kiri’ berarti kendaraan harus lewat di sisi kiri benda atau pulau jalan", "Rambu ‘wajib ikuti lajur kiri’ berarti kendaraan dilarang lewat di sisi kiri"),
]

TOL = [("Mobilmu melaju 80 km/jam di lajur kiri jalan tol.", "Tetap di lajur kiri karena lajur kiri untuk berjalan"),
       ("Kamu ingin mendahului truk yang lambat di jalan tol.", "Pindah ke lajur kanan setelah memberi isyarat, lalu kembali ke kiri"),
       ("Ban mobilmu kempis di jalan tol.", "Menepi ke bahu jalan, nyalakan lampu hazard, pasang segitiga pengaman"),
       ("Kamu mengantuk saat mengemudi di jalan tol.", "Keluar ke rest area terdekat dan beristirahat"),
       ("Kamu terlewat pintu keluar tol yang dituju.", "Lanjut ke pintu keluar berikutnya"),
       ("Kecepatanmu di jalan tol hanya 40 km/jam padahal jalan lancar.", "Menambah kecepatan sampai paling sedikit 60 km/jam bila aman")]


def tol(R, lv):
    sit, a = R.choice(TOL)
    w = pick3(R, [x[1] for x in TOL] + ["Berhenti di bahu jalan untuk beristirahat", "Mundur pelan-pelan di bahu jalan", "Mendahului lewat bahu jalan"], a)
    return item(S.one(R.choice(["jalan-tol", "min-60", "maks-100"])) + "%s Apa yang benar?" % sit, a, w,
                "Di jalan tol: lajur kiri untuk berjalan, lajur kanan untuk mendahului, kecepatan 60–100 km/jam, bahu jalan hanya untuk darurat. "
                "Dilarang mundur atau berputar balik.")


def roundabout(R, lv):
    sit, a = R.choice([
        ("Kamu akan masuk bundaran dan ada mobil yang sudah berputar di dalamnya.", "Beri kesempatan mobil yang sudah di dalam bundaran"),
        ("Kamu berada di dalam bundaran dan akan keluar di jalan berikutnya.", "Menyalakan lampu sein kiri sebelum keluar"),
        ("Kamu akan masuk bundaran.", "Mengurangi kecepatan dan berputar searah jarum jam"),
        ("Ada pejalan kaki menyeberang di pintu keluar bundaran.", "Berhenti dan mendahulukan pejalan kaki")])
    w = pick3(R, ["Beri kesempatan mobil yang sudah di dalam bundaran", "Menyalakan lampu sein kiri sebelum keluar", "Mengurangi kecepatan dan berputar searah jarum jam",
                  "Berhenti dan mendahulukan pejalan kaki", "Berputar berlawanan arah jarum jam agar lebih dekat", "Membunyikan klakson lalu masuk"], a)
    return item(S.one(R.choice(["bundaran", "bundaran-p"])) + "%s Apa yang benar?" % sit, a, w,
                "Di bundaran, kurangi kecepatan, beri kesempatan kendaraan yang sudah di dalam, berputar searah jarum jam, dan nyalakan sein kiri saat akan keluar.")


DIR = [("Bandung", "kanan"), ("Bogor", "kiri")]


def guide(R, lv):
    city, d = R.choice(DIR)
    other = "kiri" if d == "kanan" else "kanan"
    w = ["Belok %s" % other, "Lurus terus", "Putar balik"]
    return item(S.one("pendahulu") + "Kamu ingin ke %s. Ke arah mana kamu harus pergi menurut rambu ini?" % city, "Belok %s" % d, w,
                "Panah di samping nama kota menunjukkan arah. Panah %s pada tulisan %s berarti belok %s." % (d, city, d))


# ================================================================ lampu dan marka
M_QA = [
    ("Apa yang harus dilakukan ketika lampu kuning menyala?", "Bersiap berhenti; berhenti di garis henti bila masih aman",
     ["Menambah kecepatan agar sempat lewat", "Berhenti mendadak di tengah persimpangan", "Membunyikan klakson lalu jalan"],
     "Lampu kuning berarti lampu merah akan menyala. Berhenti di garis henti bila masih bisa berhenti dengan aman."),
    ("Polisi lalu lintas memberi tanda berhenti, tetapi lampu menyala hijau. Apa yang dilakukan?", "Berhenti, mengikuti perintah polisi",
     ["Jalan karena lampu hijau", "Membunyikan klakson kepada polisi", "Pindah ke lajur lain lalu jalan"],
     "Perintah petugas Kepolisian lebih diutamakan daripada lampu lalu lintas, rambu, dan marka."),
    ("Bagaimana urutan yang benar bila ada petunjuk yang berbeda-beda?", "Petugas polisi, lampu lalu lintas, rambu, lalu marka",
     ["Marka, rambu, lampu lalu lintas, lalu petugas polisi", "Rambu, marka, petugas polisi, lalu lampu lalu lintas", "Lampu lalu lintas, petugas polisi, marka, lalu rambu"],
     "Perintah petugas paling diutamakan, lalu lampu lalu lintas (APILL), rambu, dan terakhir marka jalan."),
    ("Bolehkah langsung belok kiri saat lampu merah?", "Tidak boleh, kecuali ada rambu atau lampu yang mengizinkan",
     ["Selalu boleh", "Boleh bila jalan sepi", "Boleh bila membunyikan klakson"],
     "Pasal 112 ayat (3) UU 22/2009: di persimpangan dengan APILL, pengemudi dilarang langsung belok kiri kecuali ditentukan lain oleh rambu atau APILL."),
    ("Apa arti lampu kuning yang berkedip terus?", "Berhati-hati dan kurangi kecepatan", ["Wajib berhenti penuh", "Jalan dengan cepat", "Dilarang masuk"],
     "Lampu kuning berkedip memberi tahu pengemudi untuk berhati-hati."),
    ("Apa arti garis utuh membujur di tengah jalan?", "Pengemudi dilarang melintasi garis itu", ["Pengemudi boleh melintas bila aman", "Jalan satu arah", "Tempat parkir"],
     "Marka membujur berupa garis utuh berfungsi sebagai larangan bagi kendaraan untuk melintasi garis itu."),
    ("Apa arti garis putus-putus membujur?", "Boleh dilintasi bila aman", ["Dilarang dilintasi", "Tempat berhenti bus", "Lajur khusus sepeda motor"],
     "Garis putus-putus membujur mengarahkan lalu lintas dan boleh dilintasi bila aman, misalnya untuk mendahului."),
    ("Di mana kendaraan berhenti ketika lampu merah?", "Di belakang garis henti", ["Di atas zebra cross", "Di tengah persimpangan", "Di depan garis henti"],
     "Kendaraan berhenti di belakang garis henti agar tidak menghalangi pejalan kaki dan kendaraan lain."),
    ("Apa arti marka kotak kuning bergaris silang di persimpangan?", "Kendaraan dilarang berhenti di dalam kotak itu",
     ["Tempat parkir sementara", "Tempat menunggu bus", "Tempat putar balik"],
     "Masuklah ke kotak kuning hanya bila jalan di seberangnya kosong, agar tidak berhenti di dalamnya."),
    ("Berapa denda paling banyak karena menerobos lampu merah?", "Rp500.000", ["Rp100.000", "Rp1.000.000", "Rp2.500.000"],
     "Pasal 287 ayat (2) UU 22/2009: melanggar APILL diancam kurungan paling lama 2 bulan atau denda paling banyak Rp500.000."),
]
M_TF = [
    "Ketika lampu merah menyala, kendaraan berhenti di belakang [garis henti|zebra cross|marka kotak kuning|garis putus-putus]",
    "Perintah [petugas polisi|marka jalan|rambu|lampu lalu lintas] paling diutamakan",
    "Lampu [kuning berkedip|merah menyala|hijau menyala|kuning menyala] berarti berhati-hati dan kurangi kecepatan",
    ("Garis utuh membujur tidak boleh dilintasi", "Garis utuh membujur boleh dilintasi bila jalan sepi"),
    ("Garis putus-putus membujur boleh dilintasi bila aman", "Garis putus-putus membujur sama sekali tidak boleh dilintasi"),
    "Menerobos lampu merah diancam denda paling banyak [Rp500.000|Rp50.000|Rp5.000.000|Rp10.000.000]",
    ("Di persimpangan dengan lampu lalu lintas, langsung belok kiri dilarang kecuali ada rambu yang mengizinkan", "Di persimpangan dengan lampu lalu lintas, belok kiri selalu boleh langsung"),
    ("Saat lampu kuning menyala, berhenti di garis henti bila masih aman", "Saat lampu kuning menyala, sebaiknya menambah kecepatan agar sempat lewat"),
    ("Lampu hijau tidak berarti boleh menabrak pejalan kaki yang masih menyeberang", "Saat lampu hijau, pejalan kaki di zebra cross wajib minggir"),
    ("Dua garis berdampingan: garis di sisi lajurmu yang menentukan boleh atau tidaknya melintas", "Dua garis berdampingan: garis yang jauh dari lajurmu yang menentukan boleh atau tidaknya melintas"),
    ("Zebra cross adalah tempat penyeberangan pejalan kaki", "Zebra cross adalah tempat kendaraan menunggu lampu hijau"),
]

SCENE_Y = [(10, 40, "Berhenti di garis henti"), (40, 50, "Berhenti di garis henti"), (3, 50, "Terus berjalan karena sudah tidak bisa berhenti dengan aman"),
           (5, 60, "Terus berjalan karena sudah tidak bisa berhenti dengan aman"), (30, 30, "Berhenti di garis henti"), (2, 40, "Terus berjalan karena sudah tidak bisa berhenti dengan aman")]


def yellow(R, lv):
    d, v, a = R.choice(SCENE_Y)
    d2 = d + R.choice([0, 1, 2]) if d > 5 else d
    w = pick3(R, ["Berhenti di garis henti", "Terus berjalan karena sudah tidak bisa berhenti dengan aman", "Menambah kecepatan agar tidak terkena lampu merah",
                  "Mengerem keras walau sudah di garis henti", "Membunyikan klakson dan masuk persimpangan"], a)
    return item(S.light_svg([None, "on", None]) + "Lampu berganti kuning ketika mobilmu %d m sebelum garis henti dengan kecepatan %d km/jam. Apa yang dilakukan?" % (d2, v), a, w,
                "Lampu kuning berarti bersiap berhenti. Bila masih cukup jauh, berhenti di garis henti. Bila sudah terlalu dekat dan berhenti mendadak berbahaya, lanjutkan dengan hati-hati.")


POL = [("Polisi mengangkat tangan lurus ke atas.", "Semua kendaraan bersiap berhenti"),
       ("Polisi berdiri menghadap kamu dengan tangan terentang ke depan.", "Berhenti"),
       ("Polisi berdiri menyamping dengan tangan terentang ke samping, badannya menghadap ke arah lain.", "Boleh jalan lurus"),
       ("Polisi memberi tanda berhenti, sedangkan lampu menyala hijau.", "Berhenti"),
       ("Polisi melambaikan tangan menyuruh jalan, sedangkan lampu menyala merah.", "Jalan mengikuti perintah polisi")]


def police(R, lv):
    sit, a = R.choice(POL)
    w = pick3(R, ["Semua kendaraan bersiap berhenti", "Berhenti", "Boleh jalan lurus", "Jalan mengikuti perintah polisi", "Mengikuti lampu lalu lintas saja", "Membunyikan klakson"], a)
    return item("%s Apa yang harus dilakukan pengemudi?" % sit, a, w,
                "Perintah petugas Kepolisian diutamakan daripada lampu lalu lintas dan rambu.")


LEFT = [("Lampu merah, tidak ada rambu apa pun di kiri.", "Tidak boleh, tunggu lampu hijau"),
        ("Lampu merah, ada rambu ‘belok kiri jalan terus’.", "Boleh belok kiri dengan hati-hati"),
        ("Lampu merah, ada rambu ‘belok kiri ikuti isyarat lampu’.", "Tidak boleh, tunggu lampu hijau"),
        ("Lampu hijau, ada pejalan kaki di zebra cross jalan kiri.", "Boleh belok setelah pejalan kaki selesai menyeberang"),
        ("Lampu merah dan jalan kiri sepi, tidak ada rambu apa pun.", "Tidak boleh, tunggu lampu hijau")]


def left_turn(R, lv):
    sit, a = R.choice(LEFT)
    w = pick3(R, ["Tidak boleh, tunggu lampu hijau", "Boleh belok kiri dengan hati-hati", "Boleh belok setelah pejalan kaki selesai menyeberang",
                  "Boleh belok asal membunyikan klakson", "Boleh belok asal menyalakan lampu hazard"], a)
    return item("Kamu akan belok kiri di persimpangan berlampu. %s Bolehkah kamu belok?" % sit, a, w,
                "Pasal 112 ayat (3) UU 22/2009: di persimpangan berlampu, dilarang langsung belok kiri kecuali rambu atau lampu mengizinkan. Pejalan kaki tetap didahulukan.")


SRC = [("petugas polisi", 4), ("lampu lalu lintas", 3), ("rambu", 2), ("marka jalan", 1)]
SAY = {"petugas polisi": ["menyuruh berhenti", "menyuruh jalan"], "lampu lalu lintas": ["menyala merah", "menyala hijau"],
       "rambu": ["menyuruh berhenti (STOP)", "membolehkan belok kiri jalan terus"], "marka jalan": ["menunjukkan garis henti", "menunjukkan panah lurus"]}


def conflict(R, lv):
    a, b = R.sample(SRC, 2)
    hi = a if a[1] > b[1] else b
    i = R.randrange(2)
    sa, sb = SAY[a[0]][i], SAY[b[0]][1 - i]
    ans = "Mengikuti %s" % hi[0]
    w = ["Mengikuti %s" % x[0] for x in SRC if x[0] != hi[0]]
    return item("Di persimpangan, %s %s, sedangkan %s %s. Petunjuk mana yang diikuti?" % (a[0], sa, b[0], sb), ans, w,
                "Urutan yang diutamakan: petugas polisi, lampu lalu lintas, rambu, lalu marka jalan. Jadi yang diikuti adalah %s." % hi[0])


BOX = [("Jalan di seberang kotak kuning kosong dan lampu hijau.", "Boleh masuk dan melewati kotak kuning"),
       ("Lampu hijau, tetapi antrean kendaraan sampai ke ujung kotak kuning.", "Menunggu di belakang kotak sampai ada tempat di seberang"),
       ("Lampu kuning dan kendaraan di depan berhenti di dalam kotak.", "Tidak masuk ke kotak kuning"),
       ("Kamu akan belok kanan dan menunggu kendaraan dari depan.", "Boleh menunggu di dalam kotak bila jalan tujuanmu kosong")]


def box(R, lv):
    sit, a = R.choice(BOX)
    w = pick3(R, [x[1] for x in BOX] + ["Masuk ke kotak lalu berhenti di tengahnya", "Membunyikan klakson agar kendaraan di depan maju"], a)
    return item("Di persimpangan ada marka kotak kuning bergaris silang. %s Apa yang benar?" % sit, a, w,
                "Kendaraan tidak boleh berhenti di dalam kotak kuning karena akan menghalangi persimpangan. Masuklah hanya bila ada tempat di seberang.")


ZEB = [("Seorang ibu sedang menyeberang di zebra cross.", "Berhenti dan menunggu ibu itu selesai menyeberang"),
       ("Anak-anak berdiri di tepi zebra cross dan tampak akan menyeberang.", "Mengurangi kecepatan dan berhenti memberi kesempatan"),
       ("Mobil di lajur sebelah berhenti di depan zebra cross.", "Mengurangi kecepatan karena mungkin ada orang menyeberang"),
       ("Lampu untuk kendaraan hijau, tetapi masih ada orang tua di tengah zebra cross.", "Menunggu orang itu selesai menyeberang"),
       ("Seorang penyandang tunanetra dengan tongkat putih akan menyeberang.", "Berhenti dan memberinya kesempatan menyeberang")]


def zebra(R, lv):
    sit, a = R.choice(ZEB)
    w = pick3(R, [x[1] for x in ZEB] + ["Membunyikan klakson agar mereka cepat", "Mendahului mobil yang berhenti di depan zebra cross", "Lewat di belakang mereka tanpa berhenti"], a)
    return item(S.one("penyeberangan") + "%s Apa yang dilakukan?" % sit, a, w,
                "Pasal 106 ayat (2) UU 22/2009: pengemudi wajib mengutamakan keselamatan pejalan kaki. Pasal 116: pengemudi wajib memperlambat kendaraan di tempat penyeberangan.")


MARK2 = [("panah lurus di lajur", "kendaraan di lajur itu hanya boleh berjalan lurus"),
         ("panah belok kiri di lajur", "kendaraan di lajur itu hanya boleh belok kiri"),
         ("panah belok kanan di lajur", "kendaraan di lajur itu hanya boleh belok kanan"),
         ("garis utuh di tepi jalan", "batas tepi jalur lalu lintas"),
         ("tulisan ‘BUS’ di lajur", "lajur itu khusus untuk bus"),
         ("garis serong (chevron) di antara dua jalur", "daerah itu tidak boleh dilewati kendaraan"),
         ("tulisan ‘STOP’ di depan garis melintang", "kendaraan wajib berhenti di garis itu")]


def mark2(R, lv):
    m, a = R.choice(MARK2)
    if R.random() < 0.5:
        w = near(R, [x[1] for x in MARK2 if x[0] != m], a)
        return item("Di jalan ada marka %s. Apa artinya?" % m, Q.cap(a), [Q.cap(x) for x in w], "Marka %s: %s." % (m, a))
    w = near(R, [x[0] for x in MARK2 if x[0] != m], m)
    return item("Marka mana yang artinya: %s?" % a, Q.cap(m), [Q.cap(x) for x in w], "Marka %s: %s." % (m, a))


def lamp_off(R, lv):
    sit, a = R.choice([("Lampu lalu lintas di persimpangan mati.", "Mengurangi kecepatan dan melewati persimpangan dengan hati-hati"),
                       ("Lampu lalu lintas mati dan ada polisi mengatur lalu lintas.", "Mengikuti perintah polisi"),
                       ("Lampu merah menyala sangat lama dan jalan sepi.", "Tetap menunggu sampai lampu hijau"),
                       ("Lampu hijau menyala, tetapi persimpangan macet di depan.", "Menunggu di belakang garis henti sampai ada tempat")])
    w = pick3(R, ["Mengurangi kecepatan dan melewati persimpangan dengan hati-hati", "Mengikuti perintah polisi", "Tetap menunggu sampai lampu hijau",
                  "Menunggu di belakang garis henti sampai ada tempat", "Menerobos karena tidak ada polisi", "Masuk persimpangan lalu berhenti di tengah"], a)
    return item("%s Apa yang benar?" % sit, a, w, "Utamakan keselamatan: ikuti petugas bila ada, dan jangan masuk persimpangan bila tidak bisa keluar lagi.")


def marking(R, lv):
    return Q.shape(R, lv)


UNITS = [
    U("rambu-peringatan", 1, "Rambu peringatan: tikungan, simpang, perlintasan kereta, jalan licin", "Rambu peringatan",
      "1000 soal latihan ujian teori SIM A tentang rambu peringatan: tikungan, persimpangan, perlintasan kereta api, jalan licin, anak-anak, hewan, dan jarak reaksi.",
      "Belah ketupat kuning memberi tahu bahaya", "Latihan arti rambu peringatan, papan tambahan berisi jarak, cara melewati perlintasan kereta api, dan menghitung jarak reaksi.",
      "Rambu peringatan menurut PM 13 Tahun 2014 dan cara mengemudi menghadapi bahaya",
      ["<b>Rambu peringatan</b> berbentuk belah ketupat kuning dengan lambang hitam. Rambu ini tidak melarang, tetapi memberi tahu <b>bahaya</b> di depan.",
       "Papan tambahan yang hanya berisi jarak menunjukkan jarak ke tempat berbahaya. Papan dengan panah di kedua ujung menunjukkan panjang bagian yang berbahaya.",
       "Di <b>perlintasan kereta api</b>, kereta api selalu didahulukan. Berhenti ketika sinyal berbunyi atau palang ditutup, dan masuk hanya bila ada tempat di seberang."],
      [("Kamu melaju 72 km/jam dan melihat sapi masuk ke jalan. Bila butuh 1 detik untuk menginjak rem, berapa jarak reaksinya?",
        ["72 km/jam = 72 ÷ 3,6 = 20 m per detik", "Dalam 1 detik mobil berjalan 20 m"], "Sekitar 20 m")],
      ["Tidak mengurangi kecepatan karena bahaya belum terlihat.", "Membanting setir keras untuk menghindari hewan.", "Masuk ke perlintasan padahal jalan di seberang macet."],
      [("Apakah rambu peringatan mewajibkan berhenti?", "Tidak. Rambu peringatan memberi tahu bahaya. Bersiaplah dan kurangi kecepatan bila perlu."),
       ("Bagaimana jika mobil mogok di atas rel?", "Segera keluarkan semua penumpang menjauhi rel, lalu beri tahu petugas atau hubungi 112.")],
      dict(qa=P_QA, tf=P_TF, topic="rambu peringatan"),
      [(14, ctx(Q.meaning(P_), GEN)), (10, ctx(Q.action(P_), GEN)), (8, ctx(Q.name(P_), GEN)), (12, Q.pick(P_, ALL)), (8, Q.odd_kind(P_, ALL)),
       (6, Q.pair(P_)), (8, ctx(hazard, WX)), (12, ctx(p_dist, GEN)), (10, ctx(reaction, WX)), (12, ctx(rail, GEN)), (8, ctx(curve, WX))]),
    U("rambu-larangan", 2, "Rambu larangan: STOP, beri jalan, parkir, berhenti, batas kecepatan", "Rambu larangan",
      "1000 soal latihan ujian teori SIM A tentang rambu larangan: STOP, beri jalan, dilarang masuk, dilarang parkir dan berhenti, batas kecepatan, dan denda.",
      "Lingkaran bertepi merah melarang atau membatasi", "Latihan beda berhenti dan parkir, rambu STOP dan beri jalan, batas kecepatan menurut jenis jalan, dan denda pelanggaran.",
      "Rambu larangan menurut PM 13 Tahun 2014, berhenti dan parkir, batas kecepatan menurut PM 111 Tahun 2015",
      ["<b>Rambu larangan</b> kebanyakan berbentuk lingkaran putih bertepi merah. Rambu <b>STOP</b> berbentuk segi delapan merah, rambu <b>beri jalan</b> berbentuk segitiga terbalik.",
       "<b>Berhenti</b> berarti kendaraan diam sementara dan pengemudi tidak pergi. <b>Parkir</b> berarti kendaraan ditinggalkan. Di rambu ‘dilarang parkir’ masih boleh berhenti sebentar.",
       "Tanpa rambu pun ada batas umum: jalan tol 100 km/jam, antarkota 80, perkotaan 50, permukiman 30 km/jam."],
      [("Rambu menunjukkan batas 60. Speedometer menunjukkan 75 km/jam. Apakah melanggar?", ["75 − 60 = 15", "Kecepatan melebihi batas 15 km/jam"], "Ya, melanggar")],
      ["Mengira rambu ‘dilarang parkir’ juga melarang menurunkan penumpang.", "Di rambu STOP hanya melambat tanpa berhenti penuh.", "Menghitung tinggi kendaraan tanpa muatan."],
      [("Apa beda rambu ‘dilarang parkir’ dan ‘dilarang berhenti’?", "Huruf P dicoret melarang parkir saja. Huruf S dicoret melarang berhenti dan parkir."),
       ("Berapa denda melanggar rambu?", "Pasal 287 UU 22/2009: denda paling banyak Rp500.000 atau kurungan paling lama 2 bulan. Jumlah yang dibayar ditentukan pengadilan.")],
      dict(qa=L_QA, tf=L_TF, topic="rambu larangan"),
      [(12, ctx(Q.meaning(L_), GEN)), (10, ctx(Q.action(L_), GEN)), (6, Q.name(L_)), (10, Q.pick(L_, ALL)), (5, Q.odd_kind(L_, ALL)),
       (5, Q.pair(L_)), (4, Q.group_of(ALL)), (4, Q.shape), (18, ctx(speed_scene, GEN)), (12, road_speed), (12, ctx(halt_scene, GEN)),
       (10, ctx(stop_give, GEN)), (8, ctx(height, GEN))]),
    U("rambu-perintah-dan-petunjuk", 3, "Rambu perintah dan petunjuk: bundaran, jalan tol, lajur khusus", "Rambu perintah dan petunjuk",
      "1000 soal latihan ujian teori SIM A tentang rambu perintah dan petunjuk: bundaran, kecepatan minimum, jalan tol, lajur khusus bus dan motor, penyeberangan, dan rambu arah.",
      "Lingkaran biru wajib diikuti", "Latihan arah putar di bundaran, aturan lajur di jalan tol, lajur khusus, tempat penyeberangan, dan cara membaca rambu arah ke kota.",
      "Rambu perintah dan rambu petunjuk menurut PM 13 Tahun 2014, aturan jalan tol",
      ["<b>Rambu perintah</b> berbentuk lingkaran biru dengan lambang putih dan wajib diikuti.",
       "<b>Rambu petunjuk</b> berbentuk persegi: hijau untuk arah ke kota dan jalan tol, biru untuk tempat umum seperti SPBU, rumah sakit, dan parkir.",
       "Di <b>jalan tol</b>, lajur kiri untuk berjalan dan lajur kanan untuk mendahului. Kecepatan 60–100 km/jam. Bahu jalan hanya untuk darurat."],
      [("Kamu ingin mendahului truk di jalan tol. Lewat lajur mana?", ["Lajur kanan untuk mendahului", "Beri isyarat, pindah ke kanan, lalu kembali ke kiri"], "Lajur kanan")],
      ["Mendahului lewat bahu jalan tol.", "Berputar berlawanan arah jarum jam di bundaran.", "Memakai lajur khusus bus karena lajur itu kosong."],
      [("Bolehkah beristirahat di bahu jalan tol?", "Tidak. Bahu jalan hanya untuk keadaan darurat. Untuk beristirahat, pakai rest area."),
       ("Mengapa bundaran di Indonesia searah jarum jam?", "Karena di Indonesia kendaraan berjalan di sebelah kiri jalan.")],
      dict(qa=R_QA, tf=R_TF, topic="rambu perintah dan petunjuk"),
      [(12, ctx(Q.meaning(R_ + J_), GEN)), (10, ctx(Q.action(R_ + J_), GEN)), (6, Q.name(R_ + J_)), (10, Q.pick(R_ + J_, ALL)), (6, Q.odd_kind(R_ + J_, ALL)),
       (5, Q.pair(R_ + J_)), (4, Q.group_of(ALL)), (5, Q.shape), (16, ctx(tol, GEN)), (12, ctx(roundabout, GEN)), (6, guide)]),
    U("lampu-lalu-lintas-dan-marka", 4, "Lampu lalu lintas dan marka: lampu kuning, belok kiri, garis jalan", "Lampu lalu lintas dan marka",
      "1000 soal latihan ujian teori SIM A tentang lampu lalu lintas, belok kiri saat lampu merah, perintah polisi, garis utuh dan putus-putus, zebra cross, dan denda.",
      "Lampu kuning: bersiap berhenti", "Latihan arti lampu lalu lintas, kapan boleh belok kiri langsung, urutan petunjuk lalu lintas, dan boleh tidaknya melintasi garis tengah.",
      "Alat pemberi isyarat lalu lintas (APILL), perintah petugas, dan marka jalan",
      ["<b>Lampu kuning</b> berarti bersiap berhenti. Berhenti di garis henti bila masih aman.",
       "Di persimpangan berlampu, <b>langsung belok kiri dilarang</b> kecuali ada rambu atau lampu yang mengizinkan (Pasal 112 ayat 3 UU 22/2009).",
       "Urutan yang diutamakan: <b>petugas polisi</b>, lampu lalu lintas, rambu, lalu marka. <b>Garis utuh</b> tidak boleh dilintasi, <b>garis putus-putus</b> boleh dilintasi bila aman."],
      [("Lampu hijau menyala, tetapi polisi memberi tanda berhenti. Apa yang dilakukan?", ["Petunjuknya berbeda", "Perintah petugas lebih diutamakan"], "Berhenti")],
      ["Menambah kecepatan saat lampu kuning.", "Belok kiri langsung saat lampu merah tanpa rambu yang mengizinkan.", "Melintasi garis utuh untuk mendahului."],
      [("Kapan boleh belok kiri saat lampu merah?", "Hanya bila ada rambu atau lampu yang mengizinkan, misalnya rambu ‘belok kiri jalan terus’."),
       ("Bagaimana bila lampu lalu lintas mati?", "Kurangi kecepatan dan lewati persimpangan dengan hati-hati, ikuti rambu dan petugas bila ada.")],
      dict(qa=M_QA, tf=M_TF, topic="lampu lalu lintas dan marka", w_roman=2, w_count=2),
      [(10, ctx(Q.line_name, GEN)), (12, ctx(Q.lights, GEN)), (14, ctx(Q.centre, GEN)), (14, ctx(yellow, GEN)), (12, ctx(police, GEN)),
       (14, ctx(left_turn, GEN)), (8, ctx(marking, WX)), (12, ctx(conflict, GEN)), (10, ctx(box, GEN)), (12, ctx(zebra, GEN)), (10, ctx(mark2, GEN)),
       (10, ctx(lamp_off, WX))]),
]
