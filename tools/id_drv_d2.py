# -*- coding: utf-8 -*-
"""Ujian teori SIM bagian 2: kecepatan dan jarak, persimpangan dan hak utama, mendahului dan jalan tol, berhenti dan parkir (drv.py id aturan-berlalu-lintas)."""
import drv
import id_drv_signs as S
import id_drv_q as Q
from sci_common import item
from us_dmv import near
from id_drv_d1 import ctx, pick3, rp, GEN, WX


def U(*a, **k):
    return drv.U("id", *a, **k)


def dec(x, d=1):
    t = ("%." + str(d) + "f") % x
    return t.rstrip("0").rstrip(".").replace(".", ",") if "." in t else t


def wl(R, vals, a, fmt):
    w = [x for x in dict.fromkeys(fmt % dec(v, 0) for v in vals if v > 0) if x != a]
    R.shuffle(w)
    return w[:3] if len(w) >= 3 else None


# ================================================================ kecepatan dan jarak
SP_QA = [
    ("Bila tidak ada rambu, berapa batas kecepatan paling tinggi di jalan tol?", "100 km/jam", ["80 km/jam", "120 km/jam", "60 km/jam"],
     "PM 111/2015: jalan bebas hambatan paling rendah 60 km/jam dan paling tinggi 100 km/jam."),
    ("Bila tidak ada rambu, berapa batas kecepatan paling tinggi di jalan antarkota?", "80 km/jam", ["100 km/jam", "60 km/jam", "50 km/jam"],
     "PM 111/2015: jalan antarkota paling tinggi 80 km/jam."),
    ("Bila tidak ada rambu, berapa batas kecepatan paling tinggi di kawasan perkotaan?", "50 km/jam", ["30 km/jam", "60 km/jam", "80 km/jam"],
     "PM 111/2015: jalan di kawasan perkotaan paling tinggi 50 km/jam."),
    ("Bila tidak ada rambu, berapa batas kecepatan paling tinggi di kawasan permukiman?", "30 km/jam", ["20 km/jam", "40 km/jam", "50 km/jam"],
     "PM 111/2015: jalan di kawasan permukiman paling tinggi 30 km/jam."),
    ("Apa yang dimaksud jarak henti?", "Jarak reaksi ditambah jarak pengereman", ["Jarak pengereman saja", "Jarak ke kendaraan di depan", "Jarak reaksi dikurangi jarak pengereman"],
     "Jarak henti adalah jarak dari saat melihat bahaya sampai mobil benar-benar berhenti: jarak reaksi + jarak pengereman."),
    ("Bila kecepatan menjadi dua kali, jarak pengereman menjadi kira-kira …", "Empat kali", ["Dua kali", "Tiga kali", "Sama saja"],
     "Jarak pengereman sebanding dengan kuadrat kecepatan. Kecepatan dua kali, jarak pengereman empat kali."),
    ("Berapa jarak aman yang dianjurkan dengan kendaraan di depan pada jalan kering?", "Paling sedikit 3 detik", ["Paling sedikit 1 detik", "Setengah detik", "10 detik"],
     "Pilih benda di pinggir jalan. Saat kendaraan di depan melewatinya, hitung sampai 3. Bila mobilmu sudah lewat sebelum hitungan selesai, kamu terlalu dekat."),
    ("Bagaimana jarak aman saat hujan?", "Diperpanjang, misalnya menjadi paling sedikit dua kali", ["Dipersingkat agar tidak didahului", "Sama seperti jalan kering", "Tidak perlu jarak karena semua pelan"],
     "Di jalan basah, jarak pengereman lebih panjang. Perpanjang jarak dengan kendaraan di depan."),
    ("Apa itu aquaplaning?", "Ban mengambang di atas lapisan air sehingga setir dan rem tidak bekerja", ["Rem panas karena dipakai terus", "Mesin kemasukan air", "Ban kempis karena jalan berlubang"],
     "Aquaplaning terjadi bila kecepatan tinggi di genangan air. Jangan mengerem keras; lepaskan gas pelan-pelan dan pegang setir lurus."),
    ("Berapa denda paling banyak karena melanggar batas kecepatan?", "Rp500.000", ["Rp100.000", "Rp1.000.000", "Rp3.000.000"],
     "Pasal 287 ayat (5) UU 22/2009: kurungan paling lama 2 bulan atau denda paling banyak Rp500.000."),
    ("Berapa denda paling banyak karena ikut balapan liar di jalan?", "Rp3.000.000", ["Rp500.000", "Rp250.000", "Rp10.000.000"],
     "Pasal 297 UU 22/2009: balapan di jalan diancam kurungan paling lama 1 tahun atau denda paling banyak Rp3.000.000."),
]
SP_TF = [
    "Bila tidak ada rambu, batas kecepatan paling tinggi di jalan tol adalah [100|80|120|60] km/jam",
    "Bila tidak ada rambu, batas kecepatan paling tinggi di jalan antarkota adalah [80|100|60|50] km/jam",
    "Bila tidak ada rambu, batas kecepatan paling tinggi di kawasan perkotaan adalah [50|30|80|100] km/jam",
    "Bila tidak ada rambu, batas kecepatan paling tinggi di kawasan permukiman adalah [30|50|60|80] km/jam",
    "Di jalan tol, kecepatan paling rendah adalah [60|30|40|80] km/jam",
    "Jarak henti adalah jarak reaksi [ditambah|dikurangi|dikali|dibagi] jarak pengereman",
    "Bila kecepatan dua kali lipat, jarak pengereman menjadi sekitar [empat kali|dua kali|setengahnya|sama saja]",
    "Jarak aman dengan kendaraan di depan pada jalan kering paling sedikit [3 detik|1 detik|setengah detik|10 detik]",
    ("Saat hujan, jarak dengan kendaraan di depan sebaiknya diperpanjang", "Saat hujan, jarak dengan kendaraan di depan sebaiknya diperpendek"),
    ("Mengemudi terlalu pelan di jalan tol juga melanggar karena ada batas kecepatan paling rendah", "Di jalan tol, mengemudi sepelan apa pun selalu diperbolehkan"),
    ("Saat aquaplaning, lepaskan gas pelan-pelan dan jangan mengerem keras", "Saat aquaplaning, injak rem sekeras mungkin dan putar setir"),
    ("Rambu batas kecepatan berlaku walaupun jalan sedang sepi", "Rambu batas kecepatan hanya berlaku ketika jalan ramai"),
]

ROADS = [("jalan tol", 100), ("jalan antarkota", 80), ("jalan kawasan perkotaan", 50), ("jalan kawasan permukiman", 30)]


def road_limit(R, lv):
    road, v = R.choice(ROADS)
    over = R.choice([5, 10, 15, 20, 25, 30, 40])
    sp = v + over if R.random() < 0.7 else v - R.choice([0, 5, 10])
    if road == "jalan tol" and sp < 60:
        sp = 70
    bad = sp > v
    a = "Ya, melebihi batas %d km/jam sebanyak %d km/jam" % (v, sp - v) if bad else "Tidak, masih dalam batas %d km/jam" % v
    w = ["Tidak, karena tidak ada rambu batas kecepatan", "Ya, melebihi batas %d km/jam sebanyak %d km/jam" % (v, abs(sp - v) + 10),
         "Tidak, masih dalam batas %d km/jam" % (v + 20), "Ya, melebihi batas %d km/jam sebanyak %d km/jam" % (v - 10 if v > 30 else 20, abs(sp - v) + 5)]
    w = [x for x in w if x != a][:3]
    return item("Kamu melaju %d km/jam di %s tanpa rambu batas kecepatan. Apakah kamu melanggar batas kecepatan umum?" % (sp, road), a, w,
                "PM 111/2015: tol 100, antarkota 80, perkotaan 50, permukiman 30 km/jam. Di %s batasnya %d km/jam." % (road, v))


def reaction_dist(R, lv):
    v = R.choice([36, 40, 50, 54, 60, 72, 80, 90, 100, 108])
    t = R.choice([1, 1.5, 2])
    d = v / 3.6 * t
    a = "Sekitar %s m" % dec(d, 0)
    w = wl(R, [v * t, v / 3.6, d * 2, max(3, d - 7), v / 10 * t, d + 12], a, "Sekitar %s m")
    who = R.choice(["Kamu melihat bola menggelinding ke jalan.", "Lampu rem mobil di depan menyala.", "Seorang anak tiba-tiba berlari ke jalan.", "Truk di depan mendadak berhenti."])
    return item("%s Kecepatanmu %d km/jam dan kamu butuh %s detik sebelum menginjak rem. Berapa jauh mobil berjalan selama itu?" % (who, v, dec(t)), a, w,
                "%d km/jam = %d ÷ 3,6 ≈ %s m per detik. Dalam %s detik: sekitar %s m." % (v, v, dec(v / 3.6), dec(t), dec(d, 0)))


def brake_scale(R, lv):
    v = R.choice([30, 40, 50, 60])
    b = R.choice([6, 8, 10, 12, 14])
    k = R.choice([2, 3])
    a = "Sekitar %d m" % (b * k * k)
    w = wl(R, [b * k, b + k * 10, b * k * k * 2, b * (k + 1)], a, "Sekitar %s m")
    return item("Pada kecepatan %d km/jam, jarak pengereman sebuah mobil %d m. Berapa kira-kira jarak pengeremannya pada %d km/jam di jalan yang sama?" % (v, b, v * k),
                a, w, "Jarak pengereman sebanding dengan kuadrat kecepatan. Kecepatan %d kali, jarak %d × %d = %d kali: %d × %d = %d m." % (k, k, k, k * k, b, k * k, b * k * k))


def gap3(R, lv):
    v = R.choice([36, 54, 60, 72, 80, 90, 100])
    s = R.choice([2, 3, 4, 6])
    d = v / 3.6 * s
    a = "Sekitar %s m" % dec(d, 0)
    w = wl(R, [v / 3.6, v * s / 10, d / 2, d * 1.5, v, d + 20], a, "Sekitar %s m")
    why = {2: "", 3: "", 4: " (jalan basah)", 6: " (hujan deras atau malam berkabut)"}[s]
    return item("Kamu melaju %d km/jam dan ingin menjaga jarak %d detik%s dari mobil di depan. Kira-kira berapa meter jarak itu?" % (v, s, why), a, w,
                "%d km/jam ≈ %s m per detik. %d detik × %s m ≈ %s m." % (v, dec(v / 3.6), s, dec(v / 3.6), dec(d, 0)))


WEATH = [("Hujan deras dan jalan tergenang.", "Mengurangi kecepatan dan memperpanjang jarak"),
         ("Kabut tebal sehingga jarak pandang hanya 50 m.", "Mengurangi kecepatan dan menyalakan lampu utama"),
         ("Mobil di depan berjalan sangat dekat dengan truk.", "Menjaga jarak lebih jauh dari mobil itu"),
         ("Kamu diikuti sangat dekat oleh mobil di belakang.", "Memperpanjang jarak dengan mobil di depan agar bisa mengerem pelan"),
         ("Jalan menurun panjang dan basah.", "Memakai gigi rendah dan mengurangi kecepatan sebelum turunan")]


def weather(R, lv):
    sit, a = R.choice(WEATH)
    w = pick3(R, [x[1] for x in WEATH] + ["Menambah kecepatan agar cepat sampai", "Mengerem mendadak berulang kali", "Menyalakan lampu hazard sambil berjalan"], a)
    return item("%s Apa yang sebaiknya dilakukan?" % sit, a, w,
                "Saat jalan licin, gelap, atau padat, kurangi kecepatan dan perpanjang jarak supaya masih bisa berhenti dengan aman.")


# ================================================================ persimpangan dan hak utama
IN_QA = [
    ("Kendaraan mana yang paling didahulukan menurut Pasal 134 UU 22/2009?", "Pemadam kebakaran yang sedang bertugas",
     ["Iring-iringan pengantar jenazah", "Kendaraan pimpinan Lembaga Negara", "Kendaraan pejabat negara asing"],
     "Urutan hak utama: pemadam kebakaran, ambulans, kendaraan pertolongan kecelakaan, pimpinan Lembaga Negara, pejabat negara asing, iring-iringan jenazah, konvoi tertentu."),
    ("Ambulans dengan sirene dan lampu merah datang dari belakang. Apa yang dilakukan?", "Menepi ke kiri dan memberi jalan",
     ["Mempercepat kendaraan di depan ambulans", "Berhenti di tengah lajur", "Mengikuti ambulans dari dekat"],
     "Kendaraan yang mendapat hak utama harus didahulukan. Menepi dengan aman dan beri jalan."),
    ("Di persimpangan tanpa lampu dan tanpa rambu, empat jalan sama besar. Siapa didahulukan?", "Kendaraan dari arah kiri",
     ["Kendaraan dari arah kanan", "Kendaraan yang lebih besar", "Kendaraan yang membunyikan klakson"],
     "Pasal 113 ayat (1) huruf c UU 22/2009: di persimpangan empat atau lebih yang sama besar, hak utama diberikan kepada kendaraan dari cabang sebelah kiri."),
    ("Kamu keluar dari gang kecil ke jalan utama. Siapa didahulukan?", "Kendaraan di jalan utama", ["Kamu, karena datang lebih dulu", "Kendaraan dari kanan saja", "Kendaraan yang lebih kecil"],
     "Pasal 113 ayat (1) huruf b: pengemudi dari cabang yang lebih kecil atau dari pekarangan memberi hak utama kepada kendaraan di jalan utama."),
    ("Apa yang wajib dilakukan sebelum membelok?", "Mengamati keadaan sekitar dan menyalakan lampu penunjuk arah",
     ["Membunyikan klakson panjang", "Menyalakan lampu hazard", "Menambah kecepatan"],
     "Pasal 112 ayat (1) UU 22/2009: pengemudi yang akan membelok wajib mengamati lalu lintas dan memberi isyarat dengan lampu penunjuk arah atau tangan."),
    ("Berapa denda paling banyak karena membelok tanpa isyarat?", "Rp250.000", ["Rp50.000", "Rp500.000", "Rp1.000.000"],
     "Pasal 294 UU 22/2009: kurungan paling lama 1 bulan atau denda paling banyak Rp250.000."),
    ("Berapa denda paling banyak karena tidak mengutamakan pejalan kaki atau pesepeda?", "Rp500.000", ["Rp100.000", "Rp250.000", "Rp1.000.000"],
     "Pasal 284 UU 22/2009: kurungan paling lama 2 bulan atau denda paling banyak Rp500.000."),
    ("Lampu isyarat warna apa yang dipakai kendaraan polisi?", "Biru dengan sirene", ["Kuning tanpa sirene", "Hijau dengan sirene", "Putih berkedip"],
     "Pasal 59 UU 22/2009: lampu biru dan sirene untuk kendaraan Polri, lampu merah dan sirene untuk ambulans, pemadam, dan sejenisnya, lampu kuning tanpa sirene untuk patroli tol, derek, dan sejenisnya."),
    ("Lampu isyarat kuning tanpa sirene dipakai oleh …", "Kendaraan derek dan patroli jalan tol", ["Ambulans", "Kendaraan polisi", "Pemadam kebakaran"],
     "Lampu kuning tanpa sirene menandakan kendaraan yang perlu diperhatikan, misalnya derek, patroli tol, dan perawatan jalan. Tidak mendapat hak utama."),
    ("Saat belok kanan di persimpangan, siapa yang harus didahulukan?", "Kendaraan dari arah depan yang berjalan lurus",
     ["Tidak ada, kamu yang lebih dulu", "Kendaraan di belakangmu", "Kendaraan yang parkir"],
     "Saat belok kanan, kamu memotong arus dari depan. Tunggu sampai kendaraan dari depan lewat."),
]
IN_TF = [
    "Menurut Pasal 134, kendaraan yang paling didahulukan adalah [pemadam kebakaran yang bertugas|iring-iringan pengantar jenazah|kendaraan pimpinan Lembaga Negara|kendaraan pejabat negara asing]",
    "Di persimpangan empat yang sama besar tanpa lampu dan rambu, hak utama ada pada kendaraan dari arah [kiri|kanan|depan|belakang]",
    "Kendaraan dari gang atau pekarangan memberi hak utama kepada kendaraan di [jalan utama|gang lain|trotoar|bahu jalan]",
    "Kendaraan polisi memakai lampu isyarat [biru|merah|kuning|hijau] dengan sirene",
    "Ambulans memakai lampu isyarat [merah|biru|kuning|hijau] dengan sirene",
    "Membelok tanpa isyarat diancam denda paling banyak [Rp250.000|Rp50.000|Rp1.000.000|Rp5.000.000]",
    "Tidak mengutamakan pejalan kaki diancam denda paling banyak [Rp500.000|Rp50.000|Rp5.000.000|Rp10.000.000]",
    ("Sebelum membelok, pengemudi wajib menyalakan lampu penunjuk arah atau memberi isyarat tangan", "Sebelum membelok, cukup membunyikan klakson tanpa isyarat lampu"),
    ("Kendaraan berlampu kuning tanpa sirene tidak mendapat hak utama", "Kendaraan berlampu kuning tanpa sirene mendapat hak utama paling tinggi"),
    ("Iring-iringan pengantar jenazah termasuk kendaraan yang mendapat hak utama", "Iring-iringan pengantar jenazah tidak termasuk kendaraan yang mendapat hak utama"),
    ("Saat belok kanan, kendaraan dari depan yang berjalan lurus didahulukan", "Saat belok kanan, kendaraan yang membelok selalu didahulukan"),
]

ORDER = ["mobil pemadam kebakaran yang sedang bertugas", "ambulans yang membawa orang sakit", "kendaraan yang menolong korban kecelakaan",
         "kendaraan pimpinan Lembaga Negara", "kendaraan pejabat negara asing yang menjadi tamu negara", "iring-iringan pengantar jenazah"]


def priority2(R, lv):
    i, j = sorted(R.sample(range(len(ORDER)), 2))
    a, b = ORDER[i], ORDER[j]
    pair = [a, b]
    R.shuffle(pair)
    w = [ORDER[j].capitalize(), "Keduanya sama", "Yang datang lebih dulu"]
    return item("Di sebuah persimpangan, %s dan %s datang bersamaan dengan sirene. Mana yang lebih didahulukan menurut Pasal 134 UU 22/2009?" % tuple(pair),
                a[:1].upper() + a[1:], w, "Urutan Pasal 134: pemadam kebakaran, ambulans, kendaraan pertolongan kecelakaan, pimpinan Lembaga Negara, pejabat negara asing, iring-iringan jenazah, konvoi tertentu.")


LAMP = [("biru dengan sirene", "kendaraan petugas Kepolisian", True), ("merah dengan sirene", "ambulans, pemadam kebakaran, atau mobil jenazah", True),
        ("kuning tanpa sirene", "derek, patroli jalan tol, atau kendaraan perawatan jalan", False)]


def lamp_kind(R, lv):
    col, who, pri = R.choice(LAMP)
    if R.random() < 0.5:
        w = [x[1] for x in LAMP if x[0] != col] + ["angkutan umum dan taksi"]
        return item("Kendaraan dengan lampu isyarat %s biasanya adalah …" % col, who[:1].upper() + who[1:], [x[:1].upper() + x[1:] for x in w],
                    "Pasal 59 UU 22/2009: biru dan sirene untuk polisi; merah dan sirene untuk ambulans, pemadam, jenazah, dan sejenisnya; kuning tanpa sirene untuk derek, patroli tol, dan sejenisnya.")
    a = "Ya, harus diberi jalan" if pri else "Tidak, tetapi tetap berhati-hati di dekatnya"
    w = ["Ya, harus diberi jalan" if not pri else "Tidak, tetapi tetap berhati-hati di dekatnya", "Ya, semua kendaraan berlampu wajib diikuti", "Tidak, lampu isyarat tidak berarti apa-apa"]
    return item("Sebuah kendaraan menyalakan lampu isyarat %s. Apakah kendaraan itu mendapat hak utama?" % col, a, w,
                "Lampu merah atau biru dengan sirene menandakan kendaraan yang sedang bertugas dan harus diberi jalan. Lampu kuning tanpa sirene hanya peringatan.")


JUNC = [("Di persimpangan empat yang sama besar, sebuah mobil datang dari kirimu dan sebuah mobil dari kananmu.", "Mobil dari kiri"),
        ("Kamu keluar dari halaman rumah ke jalan, ada sepeda motor lewat di jalan.", "Sepeda motor di jalan"),
        ("Kamu di jalan cabang dengan rambu ‘beri jalan’, ada mobil di jalan utama.", "Mobil di jalan utama"),
        ("Kamu akan belok kanan dan ada mobil dari depan berjalan lurus.", "Mobil dari depan yang berjalan lurus"),
        ("Di persimpangan tiga tegak lurus, kamu datang dari jalan cabang dan ada mobil di jalan yang lurus.", "Mobil di jalan yang lurus"),
        ("Kamu belok kiri dan ada pesepeda di sebelah kiri mobilmu.", "Pesepeda di sebelah kiri")]


def junction(R, lv):
    sit, a = R.choice(JUNC)
    w = pick3(R, ["Mobilmu", "Mobil dari kanan", "Yang membunyikan klakson lebih dulu", "Kendaraan yang lebih besar"] + [x[1] for x in JUNC], a)
    return item(S.one(R.choice(["simpang-empat", "simpang-tiga", "beri-jalan"])) + "%s Siapa yang didahulukan?" % sit, a, w,
                "Pasal 113 UU 22/2009: dari cabang kecil atau pekarangan beri jalan ke jalan utama; di persimpangan empat sama besar dahulukan yang dari kiri; "
                "di persimpangan tiga tegak lurus dahulukan yang dari jalan lurus. Saat belok, dahulukan pejalan kaki dan pesepeda.")


SIGN_T = [("belok kiri", "lampu sein kiri"), ("belok kanan", "lampu sein kanan"), ("pindah ke lajur kanan", "lampu sein kanan"),
          ("pindah ke lajur kiri", "lampu sein kiri"), ("menepi untuk berhenti di kiri jalan", "lampu sein kiri"),
          ("keluar dari tempat parkir di kiri jalan ke lajur", "lampu sein kanan"), ("berhenti darurat di bahu jalan", "lampu hazard")]


def signal(R, lv):
    act, a = R.choice(SIGN_T)
    w = [x for x in ["Lampu sein kiri", "Lampu sein kanan", "Lampu hazard", "Klakson panjang", "Lampu jauh berkedip"] if x.lower() != a.lower()]
    R.shuffle(w)
    return item("Kamu akan %s. Isyarat apa yang dipakai?" % act, a[:1].upper() + a[1:], w[:3],
                "Pasal 112 UU 22/2009: sebelum membelok atau pindah lajur, amati keadaan sekitar lalu beri isyarat dengan lampu penunjuk arah. Lampu hazard untuk berhenti darurat.")


# ================================================================ mendahului dan jalan tol
OV_QA = [
    ("Dari sisi mana kendaraan lain boleh didahului?", "Dari sisi kanan", ["Dari sisi kiri", "Dari bahu jalan", "Dari sisi mana saja"],
     "Pasal 109 ayat (1) UU 22/2009: mendahului memakai lajur sebelah kanan dari kendaraan yang didahului, dengan jarak pandang bebas dan ruang yang cukup."),
    ("Kapan boleh mendahului dari kiri?", "Bila kendaraan di depan sedang akan belok kanan dan sudah memberi isyarat",
     ["Kapan saja bila lajur kiri kosong", "Bila terburu-buru", "Tidak pernah boleh dalam keadaan apa pun"],
     "Pasal 109 ayat (3): dalam keadaan tertentu, misalnya kendaraan di depan akan belok kanan, lajur kiri boleh dipakai dengan tetap memperhatikan keselamatan."),
    ("Kamu sedang didahului mobil lain. Apa yang dilakukan?", "Tetap di lajur dan tidak menambah kecepatan", ["Menambah kecepatan agar tidak didahului", "Pindah ke kanan menghalangi", "Mengerem mendadak"],
     "Kendaraan yang didahului wajib memberi kesempatan dan tidak menambah kecepatan."),
    ("Di mana dilarang mendahului?", "Di tikungan dan tanjakan yang tidak terlihat ujungnya", ["Di jalan lurus yang lebar", "Di jalan tol lajur kanan", "Di jalan dua lajur searah"],
     "Mendahului hanya boleh bila jarak pandang bebas. Di tikungan, puncak tanjakan, persimpangan, dan perlintasan kereta api, jarak pandang terbatas."),
    ("Mobilmu mogok di jalan tol. Apa yang harus dipasang di belakang mobil?", "Segitiga pengaman", ["Bendera merah", "Batu besar", "Ban serep"],
     "Pasal 121 UU 22/2009: pengemudi yang berhenti dalam keadaan darurat wajib memasang segitiga pengaman, lampu isyarat bahaya, atau isyarat lain."),
    ("Setelah memasang segitiga pengaman di jalan tol, di mana penumpang sebaiknya menunggu?", "Di luar pagar pembatas, jauh dari lajur", ["Di dalam mobil", "Di bahu jalan di depan mobil", "Di lajur kiri"],
     "Mobil di bahu jalan bisa ditabrak. Penumpang menunggu di tempat aman di luar pagar pembatas."),
    ("Bolehkah mundur atau putar balik di jalan tol?", "Tidak boleh", ["Boleh bila terlewat pintu keluar", "Boleh di bahu jalan", "Boleh pada malam hari"],
     "Di jalan tol dilarang mundur dan putar balik. Bila terlewat, lanjut ke pintu keluar berikutnya."),
    ("Bagaimana cara masuk ke jalan tol dari lajur percepatan?", "Menambah kecepatan di lajur percepatan, beri isyarat, lalu masuk bila ada celah",
     ["Berhenti di ujung lajur percepatan", "Langsung masuk ke lajur kanan", "Masuk pelan-pelan tanpa isyarat"],
     "Lajur percepatan dipakai untuk menyamakan kecepatan dengan lalu lintas di tol sebelum masuk."),
]
OV_TF = [
    "Mendahului dilakukan dari sisi [kanan|kiri|bahu jalan|trotoar] kendaraan yang didahului",
    "Mobil yang mogok di jalan wajib dipasangi [segitiga pengaman|bendera merah|batu besar|ban serep] di belakangnya",
    "Di jalan tol, kendaraan berjalan di lajur [kiri|kanan|bahu|tengah jalan] dan memakai lajur kanan untuk mendahului",
    "Kendaraan yang didahului sebaiknya [tidak menambah kecepatan|menambah kecepatan|pindah ke kanan|membunyikan klakson panjang]",
    ("Di tikungan yang tidak terlihat ujungnya, dilarang mendahului", "Di tikungan, mendahului paling aman karena kendaraan lain melambat"),
    ("Di jalan tol dilarang mundur dan putar balik", "Di jalan tol boleh mundur di bahu jalan bila terlewat pintu keluar"),
    ("Mendahului dari kiri hanya boleh dalam keadaan tertentu, misalnya kendaraan di depan akan belok kanan", "Mendahului dari kiri selalu boleh bila lajur kiri kosong"),
    ("Saat menunggu bantuan di tol, penumpang sebaiknya berada di luar pagar pembatas", "Saat menunggu bantuan di tol, penumpang sebaiknya duduk di dalam mobil"),
    ("Mendahului di garis utuh dilarang", "Mendahului di garis utuh boleh bila jalan sepi"),
]

PLACE = [("di tikungan tajam", False), ("di puncak tanjakan", False), ("di persimpangan", False), ("di perlintasan kereta api", False),
         ("di zebra cross", False), ("di jembatan sempit", False), ("di jalan lurus dengan garis putus-putus dan jarak pandang jauh", True),
         ("di jalan tol lewat lajur kanan", True), ("di jalan dengan garis utuh di tengah", False)]


def ov_place(R, lv):
    p, ok = R.choice(PLACE)
    a = "Boleh bila aman" if ok else "Tidak boleh"
    w = ["Tidak boleh" if ok else "Boleh bila aman", "Boleh asal membunyikan klakson", "Boleh asal menyalakan lampu jauh"]
    return item("Bolehkah mendahului %s?" % p, a, w,
                "Mendahului memerlukan jarak pandang bebas dan ruang yang cukup. Di tikungan, tanjakan, persimpangan, perlintasan, penyeberangan, jembatan sempit, dan garis utuh tidak boleh.")


BREAK = [("Ban mobil pecah di jalan tol.", "Menepi ke bahu jalan, nyalakan lampu hazard, pasang segitiga pengaman"),
         ("Mesin mati di lajur kiri jalan antarkota pada malam hari.", "Menyalakan lampu hazard dan memasang segitiga pengaman di belakang mobil"),
         ("Mobil mogok di bahu jalan tol dan menunggu derek.", "Semua orang menunggu di luar pagar pembatas"),
         ("Mesin terlalu panas dan keluar uap dari kap mesin.", "Menepi, mematikan mesin, dan tidak langsung membuka tutup radiator"),
         ("Kamu merasa sangat mengantuk di jalan tol.", "Keluar ke rest area dan tidur sebentar")]


def breakdown(R, lv):
    sit, a = R.choice(BREAK)
    w = pick3(R, [x[1] for x in BREAK] + ["Berhenti di lajur kanan dan menunggu", "Membuka tutup radiator saat masih panas", "Mundur ke pintu keluar terakhir"], a)
    return item("%s Apa yang benar?" % sit, a, w,
                "Pasal 121 UU 22/2009: saat berhenti darurat, pasang segitiga pengaman dan nyalakan lampu hazard. Utamakan keselamatan orang.")


def overtake_time(R, lv):
    v1 = R.choice([50, 60, 70, 80, 90])
    v2 = v1 - R.choice([10, 15, 20, 25, 30])
    L = R.choice([30, 40, 50, 60, 70])
    t = L / ((v1 - v2) / 3.6)
    a = "Sekitar %s detik" % dec(t, 0)
    w = wl(R, [L / (v1 / 3.6), t / 2, t * 2, L / (v1 - v2), t + 5], a, "Sekitar %s detik")
    return item("Mobilmu melaju %d km/jam akan mendahului truk yang melaju %d km/jam. Kamu perlu maju %d m lebih jauh dari truk. Berapa lama kira-kira?"
                % (v1, v2, L), a, w,
                "Selisih kecepatan %d km/jam ≈ %s m per detik. %d m ÷ %s ≈ %s detik. Selama itu kamu berada di lajur kanan, jadi jarak pandang harus cukup."
                % (v1 - v2, dec((v1 - v2) / 3.6), L, dec((v1 - v2) / 3.6), dec(t, 0)))


# ================================================================ berhenti dan parkir
PK_QA = [
    ("Apa beda berhenti dan parkir menurut UU 22/2009?", "Berhenti sementara tanpa ditinggal pengemudi; parkir ditinggal pengemudi",
     ["Berhenti lebih dari satu jam; parkir kurang dari satu jam", "Tidak ada bedanya", "Berhenti hanya malam hari; parkir siang hari"],
     "Pasal 1 UU 22/2009: berhenti adalah keadaan kendaraan tidak bergerak untuk sementara dan tidak ditinggalkan pengemudi; parkir adalah keadaan tidak bergerak yang ditinggalkan pengemudi."),
    ("Di mana dilarang berhenti dan parkir?", "Di zebra cross", ["Di tempat parkir resmi", "Di garasi rumah", "Di area parkir SPBU"],
     "Berhenti atau parkir di tempat penyeberangan menghalangi pejalan kaki dan berbahaya."),
    ("Bagaimana posisi mobil saat parkir di pinggir jalan?", "Di sisi kiri jalan, searah arus lalu lintas", ["Di sisi kanan, melawan arus", "Di tengah jalan", "Di atas trotoar"],
     "Di Indonesia kendaraan berjalan di kiri, jadi parkir di sisi kiri jalan dan menghadap searah arus."),
    ("Apa yang dilakukan sebelum membuka pintu mobil di pinggir jalan?", "Melihat ke belakang apakah ada sepeda motor atau sepeda",
     ["Langsung membuka pintu lebar-lebar", "Membunyikan klakson", "Menyalakan lampu jauh"],
     "Pintu yang dibuka mendadak bisa ditabrak pengendara dari belakang. Lihat spion dan ke belakang dulu."),
    ("Mobil diparkir di jalan menurun dengan trotoar di sisi kiri. Ke mana roda depan dibelokkan?", "Ke kiri, ke arah trotoar",
     ["Ke kanan, ke arah jalan", "Lurus saja", "Tidak perlu dibelokkan bila rem tangan ditarik"],
     "Bila rem gagal, mobil akan menahan diri di trotoar dan tidak meluncur ke jalan. Tarik juga rem tangan dan masukkan gigi."),
    ("Saat parkir di tanjakan dengan gigi manual, gigi dimasukkan ke …", "Gigi satu", ["Gigi mundur", "Netral", "Gigi tiga"],
     "Di tanjakan masukkan gigi satu, di turunan gigi mundur, sebagai tambahan rem tangan. Pada mobil otomatis pakai posisi P."),
    ("Bolehkah parkir di atas trotoar?", "Tidak boleh", ["Boleh bila sebentar", "Boleh bila jalan sempit", "Boleh pada malam hari"],
     "Trotoar adalah hak pejalan kaki. Pasal 25 dan 28 UU 22/2009 melarang perbuatan yang mengganggu fungsi perlengkapan jalan dan trotoar."),
    ("Kamu berhenti darurat di pinggir jalan pada malam hari. Lampu apa yang dinyalakan?", "Lampu hazard", ["Lampu jauh", "Lampu kabut belakang saja", "Lampu kabin"],
     "Lampu hazard memberi tahu pengemudi lain bahwa kendaraan berhenti dalam keadaan darurat."),
]
PK_TF = [
    "Berhenti adalah keadaan kendaraan tidak bergerak untuk sementara dan [tidak ditinggalkan pengemudi|ditinggalkan pengemudi semalam|dikunci dari luar|mesinnya dibongkar]",
    "Parkir adalah keadaan kendaraan tidak bergerak dan [ditinggalkan pengemudi|pengemudi tetap di dalam|sedang menunggu lampu hijau|sedang antre di tol]",
    "Mobil diparkir di sisi [kiri|kanan|tengah|mana saja] jalan, searah arus lalu lintas",
    "Saat berhenti darurat, nyalakan [lampu hazard|lampu jauh|lampu kabin|lampu kabut depan]",
    "Parkir di jalan menurun dengan trotoar di kiri: roda depan dibelokkan ke [kiri|kanan|depan|atas]",
    ("Sebelum membuka pintu, lihat ke belakang apakah ada sepeda motor", "Pintu boleh langsung dibuka karena sepeda motor pasti berhenti"),
    ("Dilarang berhenti dan parkir di zebra cross", "Zebra cross boleh dipakai berhenti sebentar"),
    ("Trotoar adalah tempat untuk pejalan kaki, bukan tempat parkir", "Trotoar boleh dipakai parkir bila jalan sempit"),
    ("Di tanjakan, masukkan gigi satu dan tarik rem tangan", "Di tanjakan, biarkan gigi netral agar mudah berangkat lagi"),
]

SPOT = [("di zebra cross", False), ("di atas trotoar", False), ("di persimpangan", False), ("di jembatan", False), ("di dalam terowongan", False),
        ("di depan pintu masuk pemadam kebakaran", False), ("di depan pintu keluar-masuk pekarangan orang", False), ("di tempat parkir resmi", True),
        ("di jalan dengan rambu ‘dilarang berhenti’", False), ("di dekat hidran kebakaran", False), ("di rel kereta api", False),
        ("di bagian jalan yang diberi marka garis kuning berbiku-biku", False), ("di halaman parkir pusat belanja", True)]


def spot(R, lv):
    p, ok = R.choice(SPOT)
    a = "Boleh" if ok else "Tidak boleh"
    w = ["Tidak boleh" if ok else "Boleh", "Boleh asal lampu hazard menyala", "Boleh asal hanya lima menit"]
    return item(S.one(R.choice(["dilarang-parkir", "tempat-parkir", "dilarang-berhenti"])) + "Bolehkah memarkir mobil %s?" % p, a, w,
                "Jangan parkir di tempat yang membahayakan atau menghalangi orang lain: penyeberangan, trotoar, persimpangan, jembatan, terowongan, rel, depan jalan keluar-masuk, dan dekat hidran.")


SLOPE = [("jalan menurun dengan trotoar di kiri", "Belokkan roda depan ke kiri, tarik rem tangan, masukkan gigi mundur"),
         ("jalan menanjak dengan trotoar di kiri", "Belokkan roda depan ke kanan, tarik rem tangan, masukkan gigi satu"),
         ("jalan menurun tanpa trotoar", "Belokkan roda depan ke kiri ke arah tepi jalan dan tarik rem tangan"),
         ("jalan datar", "Roda lurus, tarik rem tangan, dan masukkan gigi")]


def slope(R, lv):
    sit, a = R.choice(SLOPE)
    w = pick3(R, [x[1] for x in SLOPE] + ["Biarkan gigi netral dan tidak perlu rem tangan"], a)
    return item("Kamu memarkir mobil bertransmisi manual di %s. Cara yang benar adalah …" % sit, a, w,
                "Roda dibelokkan agar mobil tertahan trotoar atau tepi jalan bila rem gagal. Di tanjakan gigi satu, di turunan gigi mundur, selalu dengan rem tangan.")


def leave(R, lv):
    sit, a = R.choice([("Kamu akan keluar dari tempat parkir di kiri jalan.", "Menyalakan sein kanan, melihat spion dan ke belakang, lalu masuk bila aman"),
                       ("Penumpangmu akan turun dari pintu kanan di pinggir jalan.", "Meminta penumpang turun lewat pintu kiri"),
                       ("Kamu akan membuka pintu pengemudi di pinggir jalan.", "Melihat spion dan menoleh ke belakang sebelum membuka pintu"),
                       ("Kamu akan mundur dari tempat parkir.", "Mundur pelan sambil melihat ke belakang, minta bantuan bila tidak jelas")])
    w = pick3(R, ["Menyalakan sein kanan, melihat spion dan ke belakang, lalu masuk bila aman", "Meminta penumpang turun lewat pintu kiri",
                  "Melihat spion dan menoleh ke belakang sebelum membuka pintu", "Mundur pelan sambil melihat ke belakang, minta bantuan bila tidak jelas",
                  "Langsung keluar dengan cepat", "Membunyikan klakson lalu jalan tanpa melihat"], a)
    return item("%s Apa yang benar?" % sit, a, w, "Sebelum bergerak dari tempat parkir atau membuka pintu, pastikan tidak ada kendaraan, sepeda, atau orang di dekat mobil.")



# ================================================================ tambahan soal situasi
VEH = ["sebuah mobil", "sebuah sepeda motor", "sebuah truk", "sebuah angkot", "sebuah bus", "sebuah taksi", "sebuah mobil pikap"]


def junction2(R, lv):
    kind = R.choice(["sama", "cabang", "utama", "t-cabang", "t-lurus"])
    v = R.choice(VEH)
    if kind == "sama":
        side = R.choice(["kiri", "kanan"])
        sit = "Kamu tiba di persimpangan empat yang sama besar tanpa lampu dan rambu. Pada saat yang sama %s datang dari arah %smu." % (v, side)
        me_first = side == "kanan"
        why = "Pasal 113 ayat (1) huruf c: di persimpangan empat sama besar, dahulukan kendaraan dari kiri."
    elif kind == "cabang":
        sit = "Kamu keluar dari jalan kecil ke jalan utama. %s lewat di jalan utama." % v.capitalize()
        me_first = False
        why = "Pasal 113 ayat (1) huruf b: dari cabang kecil, beri jalan kepada kendaraan di jalan utama."
    elif kind == "utama":
        sit = "Kamu berjalan lurus di jalan utama. %s akan keluar dari gang di kirimu." % v.capitalize()
        me_first = True
        why = "Kendaraan dari gang memberi jalan kepada kendaraan di jalan utama, tetapi tetaplah waspada."
    elif kind == "t-cabang":
        sit = "Di persimpangan tiga tegak lurus, kamu datang dari jalan cabang. %s lewat di jalan yang lurus." % v.capitalize()
        me_first = False
        why = "Pasal 113 ayat (1) huruf e: di persimpangan tiga tegak lurus, dahulukan kendaraan di jalan yang lurus."
    else:
        sit = "Di persimpangan tiga tegak lurus, kamu berjalan di jalan yang lurus. %s datang dari jalan cabang." % v.capitalize()
        me_first = True
        why = "Pasal 113 ayat (1) huruf e: kendaraan di jalan yang lurus didahulukan."
    a = "Kamu jalan lebih dulu" if me_first else "Kamu memberi jalan lebih dulu"
    w = ["Kamu memberi jalan lebih dulu" if me_first else "Kamu jalan lebih dulu", "Yang membunyikan klakson lebih dulu", "Kendaraan yang lebih besar"]
    return item("%s Siapa yang jalan lebih dulu?" % sit, a, w, why)


EMG = [("ambulans bersirene", "lampu merah"), ("mobil pemadam kebakaran bersirene", "lampu merah"), ("mobil polisi dengan lampu biru dan sirene", "lampu biru")]
WHERE = [("di jalan dua lajur searah", "Menepi ke kiri dan memberi ruang di lajur kanan"),
         ("ketika kamu sedang menunggu lampu merah", "Bergeser sedikit bila aman agar ada celah, tanpa menerobos persimpangan"),
         ("di jalan sempit satu lajur", "Menepi ke kiri sejauh mungkin dan berhenti sebentar"),
         ("di jalan tol yang padat", "Menepi ke kiri dan membuka jalan di lajur kanan"),
         ("di persimpangan saat lampu hijau", "Tidak masuk persimpangan dan memberi jalan lebih dulu")]


def emergency(R, lv):
    who, _ = R.choice(EMG)
    where, a = R.choice(WHERE)
    w = pick3(R, [x[1] for x in WHERE] + ["Menambah kecepatan di depannya", "Mengikuti tepat di belakangnya", "Berhenti mendadak di tengah lajur"], a)
    return item("Kamu mendengar %s dari belakang %s. Apa yang dilakukan?" % (who, where), a, w,
                "Kendaraan bersirene yang sedang bertugas mendapat hak utama (Pasal 134 dan 135). Beri jalan dengan aman tanpa membahayakan orang lain.")


FINE2 = [("membelok tanpa memberi isyarat", 250000, "Pasal 294"), ("berpindah lajur tanpa memberi isyarat", 250000, "Pasal 295"),
         ("tidak mengutamakan pejalan kaki atau pesepeda", 500000, "Pasal 284"), ("menerobos lampu merah", 500000, "Pasal 287 ayat (2)"),
         ("tidak memberi jalan kepada kendaraan bersirene yang bertugas", 250000, "Pasal 287 ayat (4)"), ("melanggar rambu atau marka", 500000, "Pasal 287 ayat (1)")]
FINE3 = [("melanggar batas kecepatan", 500000, "Pasal 287 ayat (5)"), ("ikut balapan liar di jalan", 3000000, "Pasal 297"),
         ("melanggar rambu dilarang mendahului", 500000, "Pasal 287 ayat (1)"), ("tidak memasang segitiga pengaman saat mogok", 250000, "Pasal 278"),
         ("berpindah lajur tanpa memberi isyarat", 250000, "Pasal 295")]
FINE4 = [("parkir di tempat yang dilarang rambu", 500000, "Pasal 287 ayat (1)"), ("berhenti di tempat yang dilarang marka", 500000, "Pasal 287 ayat (1)"),
         ("tidak memasang segitiga pengaman saat berhenti darurat", 250000, "Pasal 278"), ("tidak mengutamakan pejalan kaki", 500000, "Pasal 284")]
AMTS = [100000, 250000, 500000, 750000, 1000000, 3000000]


def fine_maker(rows):
    def f(R, lv):
        what, amt, pasal = R.choice(rows)
        w = [rp(x) for x in AMTS if x != amt]
        R.shuffle(w)
        return item("Berapa denda paling banyak bagi pengemudi yang %s?" % what, rp(amt), w[:3],
                    "%s UU 22/2009: denda paling banyak %s (atau kurungan). Jumlah yang dibayar ditentukan pengadilan." % (pasal, rp(amt)))
    return f


TURN_P = [("Kamu belok kiri dan ada orang menyeberang di jalan yang akan kamu masuki.", "Berhenti dan menunggu orang itu menyeberang"),
          ("Kamu belok kiri dan ada sepeda motor di sisi kiri mobilmu.", "Memberi kesempatan sepeda motor itu lewat dulu"),
          ("Kamu belok kanan dan mobil dari depan masih berjalan lurus.", "Menunggu sampai mobil dari depan lewat"),
          ("Kamu akan belok kanan di jalan dua arah.", "Mengambil posisi di dekat garis tengah dan menyalakan sein kanan"),
          ("Kamu akan belok kiri di jalan dua lajur searah.", "Mengambil lajur kiri dan menyalakan sein kiri"),
          ("Kamu akan putar balik di tempat yang diizinkan.", "Menyalakan sein kanan, melihat ke depan dan belakang, lalu berputar bila kosong")]


def turn_p(R, lv):
    sit, a = R.choice(TURN_P)
    w = pick3(R, [x[1] for x in TURN_P] + ["Membunyikan klakson lalu langsung belok", "Belok dari lajur kanan dengan cepat"], a)
    return item("%s Apa yang benar?" % sit, a, w, "Sebelum belok, ambil lajur yang sesuai, beri isyarat, dan dahulukan pejalan kaki, pesepeda, serta kendaraan dari depan.")


VIS = [("jarak pandang ke depan bebas", True), ("jarak pandang terhalang tikungan", False), ("kamu mendekati puncak tanjakan", False),
       ("jalan lurus panjang terlihat jelas", True), ("ada persimpangan 50 m di depan", False), ("ada perlintasan kereta api di depan", False)]
LINE = [("garis tengah putus-putus", True), ("garis tengah utuh", False), ("garis ganda dengan garis putus-putus di sisi lajurmu", True),
        ("garis ganda dengan garis utuh di sisi lajurmu", False)]
ONC = [("tidak ada kendaraan dari depan", True), ("ada bus dari depan yang sudah dekat", False), ("jalur kanan kosong sampai jauh", True),
       ("ada sepeda motor dari depan di jalur kanan", False)]
SLOW = ["truk yang lambat", "traktor", "bus yang lambat", "mobil pikap bermuatan penuh", "delman", "truk tangki"]


def ov_decide(R, lv):
    v, ok1 = R.choice(VIS)
    l, ok2 = R.choice(LINE)
    o, ok3 = R.choice(ONC)
    ok = ok1 and ok2 and ok3
    a = "Boleh mendahului lewat kanan dengan hati-hati" if ok else "Tidak boleh mendahului sekarang"
    w = ["Tidak boleh mendahului sekarang" if ok else "Boleh mendahului lewat kanan dengan hati-hati", "Boleh mendahului lewat kiri",
         "Boleh mendahului asal membunyikan klakson panjang"]
    why = []
    if not ok1:
        why.append("jarak pandang tidak bebas")
    if not ok2:
        why.append("garis utuh tidak boleh dilintasi")
    if not ok3:
        why.append("ada kendaraan dari depan")
    return item("Kamu di belakang %s di jalan dua arah. Ada %s, %s, dan %s. Apa keputusanmu?" % (R.choice(SLOW), l, v, o), a, w,
                "Mendahului boleh bila jarak pandang bebas, garis boleh dilintasi, dan ada ruang cukup (Pasal 109)." + (" Di sini tidak boleh karena " + ", ".join(why) + "." if why else ""))


BEING = [("Mobil di belakang menyalakan sein kanan dan mulai mendahuluimu.", "Tetap di lajur dan tidak menambah kecepatan"),
         ("Bus di belakang ingin mendahului, tetapi jalan di depan berliku.", "Tetap di lajur dan memberi kesempatan saat jalan sudah lurus"),
         ("Mobil yang mendahului kembali ke lajurmu terlalu dekat.", "Melepas gas agar jarak kembali aman"),
         ("Truk di depanmu memberi isyarat sein kiri lalu menepi.", "Mendahului dengan hati-hati bila jalan di depan kosong"),
         ("Kamu sedang mendahului dan tiba-tiba ada mobil dari depan.", "Batalkan, kurangi kecepatan, dan kembali ke belakang truk")]


def being(R, lv):
    sit, a = R.choice(BEING)
    w = pick3(R, [x[1] for x in BEING] + ["Menambah kecepatan agar tidak didahului", "Pindah ke kanan menghalangi", "Mengerem mendadak"], a)
    return item("%s Apa yang benar?" % sit, a, w, "Saat didahului, jangan menambah kecepatan. Saat mendahului, batalkan bila keadaan berubah dan tidak aman.")


TOL2 = [("Kamu akan masuk jalan tol dari lajur percepatan.", "Menambah kecepatan di lajur percepatan, beri sein kanan, masuk bila ada celah"),
        ("Pintu keluar tol yang kamu tuju 2 km lagi.", "Pindah ke lajur kiri lebih awal dan menyalakan sein kiri"),
        ("Jalan tol macet total karena kecelakaan di depan.", "Tetap di lajur dan tidak memakai bahu jalan"),
        ("Hujan deras di jalan tol sehingga jarak pandang pendek.", "Mengurangi kecepatan dan menyalakan lampu utama"),
        ("Kamu sudah mengemudi 4 jam tanpa istirahat.", "Beristirahat di rest area paling sedikit 30 menit"),
        ("Saldo kartu tol habis saat di gerbang.", "Mengikuti petunjuk petugas tanpa mundur")]


def tol2(R, lv):
    sit, a = R.choice(TOL2)
    w = pick3(R, [x[1] for x in TOL2] + ["Mundur ke lajur sebelumnya", "Mendahului lewat bahu jalan", "Berhenti di lajur kanan"], a)
    return item("%s Apa yang benar?" % sit, a, w,
                "Di jalan tol jangan mundur, berputar, atau memakai bahu jalan kecuali darurat. Pasal 90 UU 22/2009: setelah mengemudi 4 jam, istirahat paling singkat setengah jam.")


PLACE4 = [("di zebra cross", False, False), ("di atas trotoar", False, False), ("di tengah persimpangan", False, False), ("di jembatan", False, False),
          ("di dalam terowongan", False, False), ("di rel kereta api", False, False), ("di depan rambu ‘dilarang parkir’", True, False),
          ("di depan rambu ‘dilarang berhenti’", False, False), ("di tempat parkir resmi", True, True), ("di depan pintu keluar-masuk pemadam kebakaran", False, False),
          ("di depan pintu garasi rumah orang", False, False), ("di pinggir jalan yang tidak ada rambu dan tidak mengganggu", True, True)]
ACT4 = [("menurunkan penumpang sebentar dan pengemudi tetap di mobil", "stop"), ("menunggu teman beberapa menit tanpa keluar dari mobil", "stop"),
        ("meninggalkan mobil untuk makan siang", "park"), ("meninggalkan mobil semalaman", "park"), ("meninggalkan mobil untuk menarik uang di ATM", "park")]


def place_act(R, lv):
    p, stop_ok, park_ok = R.choice(PLACE4)
    act, k = R.choice(ACT4)
    ok = stop_ok if k == "stop" else park_ok
    a = "Boleh" if ok else "Tidak boleh"
    w = ["Tidak boleh" if ok else "Boleh", "Boleh asal lampu hazard menyala", "Boleh asal pada hari libur"]
    return item("Bolehkah %s %s?" % (act, p), a, w,
                "Ini %s. %s" % ("berhenti" if k == "stop" else "parkir",
                                "Berhenti dan parkir dilarang di tempat yang membahayakan atau menghalangi orang lain. Rambu ‘dilarang parkir’ masih membolehkan berhenti."))


SLOPE2 = [("menurun", True), ("menanjak", True), ("menurun", False), ("menanjak", False)]


def slope2(R, lv):
    dirn, curb = R.choice(SLOPE2)
    auto = R.random() < 0.4
    if dirn == "menurun":
        wheel = "ke kiri (ke arah tepi jalan)"
    else:
        wheel = "ke kanan" if curb else "ke kiri (ke arah tepi jalan)"
    gear = "posisi P" if auto else ("gigi mundur" if dirn == "menurun" else "gigi satu")
    a = "Roda depan %s, rem tangan, dan %s" % (wheel, gear)
    alts = []
    for wh in ["ke kiri (ke arah tepi jalan)", "ke kanan", "lurus"]:
        for g in (["posisi P", "posisi N"] if auto else ["gigi mundur", "gigi satu", "netral"]):
            alts.append("Roda depan %s, rem tangan, dan %s" % (wh, g))
    w = pick3(R, alts, a)
    return item("Kamu memarkir mobil %s di jalan %s, di sisi kiri jalan, %s. Cara yang paling aman adalah …"
                % ("bertransmisi otomatis" if auto else "bertransmisi manual", dirn, "ada trotoar" if curb else "tidak ada trotoar"), a, w,
                "Di turunan roda menghadap tepi jalan; di tanjakan dengan trotoar roda menghadap ke jalan agar roda belakang tertahan trotoar. "
                "Selalu tarik rem tangan. Manual: tanjakan gigi satu, turunan gigi mundur. Otomatis: posisi P.")


NIGHT = [("Kamu berhenti di pinggir jalan gelap karena ban kempis.", "Lampu hazard dan segitiga pengaman"),
         ("Kamu parkir di tempat parkir yang terang.", "Matikan semua lampu dan kunci mobil"),
         ("Kamu berhenti sebentar menurunkan penumpang di pinggir jalan pada malam hari.", "Lampu sein kiri saat menepi, lalu lampu kota tetap menyala"),
         ("Mobilmu mogok di tikungan pada malam hari.", "Lampu hazard dan segitiga pengaman jauh sebelum tikungan")]


def night(R, lv):
    sit, a = R.choice(NIGHT)
    w = pick3(R, [x[1] for x in NIGHT] + ["Lampu jauh menyala terus", "Tidak perlu lampu apa pun"], a)
    return item("%s Apa yang dilakukan?" % sit, a, w, "Pastikan kendaraan yang berhenti terlihat oleh pengemudi lain. Saat darurat, pakai lampu hazard dan segitiga pengaman.")


UNITS = [
    U("kecepatan-dan-jarak-aman", 1, "Kecepatan dan jarak aman: batas kecepatan, jarak henti, aturan 3 detik", "Kecepatan dan jarak aman",
      "1000 soal latihan ujian teori SIM A tentang batas kecepatan menurut jenis jalan, jarak reaksi, jarak pengereman, aturan 3 detik, hujan, dan denda.",
      "Jarak henti = jarak reaksi + rem", "Latihan batas kecepatan umum, menghitung jarak reaksi dan jarak aman dalam meter, serta mengemudi saat hujan dan kabut.",
      "Batas kecepatan menurut PM 111 Tahun 2015, jarak henti, dan jarak aman",
      ["Tanpa rambu: <b>jalan tol 100 km/jam</b> (paling rendah 60), <b>antarkota 80</b>, <b>perkotaan 50</b>, <b>permukiman 30</b>.",
       "<b>Jarak henti</b> = jarak reaksi + jarak pengereman. Jarak reaksi = kecepatan (km/jam ÷ 3,6) × waktu reaksi. Kecepatan dua kali, jarak pengereman empat kali.",
       "Jaga jarak <b>3 detik</b> di jalan kering, lebih lama saat hujan, gelap, atau kabut."],
      [("Kamu melaju 72 km/jam dan menjaga jarak 3 detik. Berapa meter jaraknya?", ["72 ÷ 3,6 = 20 m per detik", "3 × 20 = 60 m"], "Sekitar 60 m")],
      ["Mengira jalan tanpa rambu tidak punya batas kecepatan.", "Menjaga jarak yang sama saat hujan.", "Mengerem keras saat ban mengambang di genangan."],
      [("Apakah batas kecepatan berlaku saat jalan sepi?", "Ya. Batas kecepatan berlaku kapan saja, walaupun jalan sepi."),
       ("Bagaimana memakai aturan 3 detik?", "Saat mobil di depan melewati sebuah tiang, hitung ‘seribu satu, seribu dua, seribu tiga’. Bila mobilmu sudah lewat tiang itu, kamu terlalu dekat.")],
      dict(qa=SP_QA, tf=SP_TF, topic="kecepatan dan jarak"),
      [(16, ctx(road_limit, GEN)), (14, ctx(reaction_dist, WX)), (10, brake_scale), (12, ctx(gap3, WX)), (12, ctx(weather, GEN)),
       (10, ctx(Q.meaning(["maks-30", "maks-40", "maks-60", "maks-80", "maks-100", "min-60"], list(S.SIGNS)), GEN))]),
    U("persimpangan-dan-hak-utama", 2, "Persimpangan dan hak utama: dari kiri, jalan utama, ambulans, sein", "Persimpangan dan hak utama",
      "1000 soal latihan ujian teori SIM A tentang hak utama di persimpangan, kendaraan prioritas menurut Pasal 134, lampu isyarat, isyarat belok, dan pejalan kaki.",
      "Persimpangan sama besar: dahulukan dari kiri", "Latihan siapa yang didahulukan di persimpangan, urutan kendaraan prioritas, warna lampu isyarat, dan isyarat sebelum belok.",
      "Hak utama di persimpangan (Pasal 113), kendaraan prioritas (Pasal 134), isyarat (Pasal 112)",
      ["Di persimpangan tanpa lampu dan rambu, kendaraan dari <b>cabang kecil</b> atau pekarangan memberi jalan ke <b>jalan utama</b>. Bila empat jalan sama besar, dahulukan kendaraan dari <b>kiri</b>.",
       "Urutan kendaraan prioritas: <b>pemadam kebakaran, ambulans</b>, kendaraan pertolongan kecelakaan, pimpinan Lembaga Negara, pejabat negara asing, iring-iringan jenazah, konvoi tertentu.",
       "Sebelum belok atau pindah lajur, amati keadaan dan nyalakan <b>lampu sein</b>. Saat belok, dahulukan pejalan kaki dan pesepeda."],
      [("Di persimpangan empat yang sama besar, mobil A dari kirimu dan mobil B dari kananmu. Siapa lebih dulu?", ["Persimpangan sama besar", "Pasal 113: dahulukan yang dari kiri"], "Mobil A dari kiri")],
      ["Mengira kendaraan dari kanan selalu didahulukan.", "Tetap melaju di depan ambulans bersirene.", "Membelok tanpa menyalakan lampu sein."],
      [("Apakah kendaraan berlampu kuning harus diberi jalan?", "Lampu kuning tanpa sirene (derek, patroli tol) tidak mendapat hak utama, tetapi tetap berhati-hatilah di dekatnya."),
       ("Siapa yang lebih didahulukan, ambulans atau pemadam kebakaran?", "Pemadam kebakaran yang sedang bertugas berada di urutan pertama Pasal 134, ambulans di urutan kedua.")],
      dict(qa=IN_QA, tf=IN_TF, topic="persimpangan dan hak utama", w_roman=3, w_count=2),
      [(16, ctx(junction2, GEN)), (12, ctx(emergency, GEN)), (8, fine_maker(FINE2)), (12, ctx(turn_p, GEN)), (16, ctx(junction, GEN)), (12, priority2), (10, lamp_kind), (12, ctx(signal, GEN)), (8, ctx(Q.meaning(["simpang-empat", "simpang-tiga", "beri-jalan", "stop", "bundaran", "apill-p"], list(S.SIGNS)), GEN))]),
    U("mendahului-dan-jalan-tol", 3, "Mendahului dan jalan tol: lewat kanan, tempat terlarang, mogok", "Mendahului dan jalan tol",
      "1000 soal latihan ujian teori SIM A tentang cara mendahului, tempat dilarang mendahului, lajur di jalan tol, segitiga pengaman, dan menunggu bantuan dengan aman.",
      "Mendahului lewat kanan bila jarak pandang bebas", "Latihan sisi untuk mendahului, tempat yang dilarang, waktu yang diperlukan untuk mendahului, dan tindakan saat mogok di jalan tol.",
      "Mendahului (Pasal 109), keadaan darurat (Pasal 121), dan jalan tol",
      ["Mendahului lewat <b>kanan</b>, bila jarak pandang bebas dan ruang cukup. Lewat kiri hanya dalam keadaan tertentu, misalnya kendaraan di depan akan belok kanan.",
       "Jangan mendahului di <b>tikungan, puncak tanjakan, persimpangan, perlintasan, zebra cross, jembatan sempit</b>, atau garis utuh.",
       "Mogok di tol: menepi ke bahu jalan, <b>lampu hazard</b>, <b>segitiga pengaman</b>, dan semua orang menunggu di luar pagar pembatas."],
      [("Mobilmu 80 km/jam mendahului truk 60 km/jam dan perlu maju 50 m. Berapa lama?", ["Selisih 20 km/jam ≈ 5,6 m per detik", "50 ÷ 5,6 ≈ 9 detik"], "Sekitar 9 detik")],
      ["Mendahului di tikungan karena kendaraan di depan pelan.", "Menambah kecepatan saat sedang didahului.", "Menunggu di dalam mobil yang mogok di bahu jalan tol."],
      [("Bolehkah mendahului lewat bahu jalan tol?", "Tidak. Bahu jalan hanya untuk keadaan darurat."),
       ("Berapa jauh segitiga pengaman dipasang?", "Pasang cukup jauh di belakang mobil agar pengemudi lain sempat melihat dan melambat; di jalan cepat seperti tol, lebih jauh lagi.")],
      dict(qa=OV_QA, tf=OV_TF, topic="mendahului dan jalan tol", w_roman=3, w_count=2),
      [(22, ctx(ov_decide, WX)), (12, ctx(being, GEN)), (14, ctx(tol2, WX)), (8, fine_maker(FINE3)), (16, ctx(ov_place, GEN)), (12, ctx(breakdown, WX)), (14, ctx(overtake_time, WX)), (10, ctx(Q.centre, GEN)), (10, ctx(Q.meaning(["dilarang-mendahului", "jalan-tol", "min-60", "maks-100"], list(S.SIGNS)), GEN))]),
    U("berhenti-dan-parkir", 4, "Berhenti dan parkir: tempat terlarang, tanjakan, membuka pintu", "Berhenti dan parkir",
      "1000 soal latihan ujian teori SIM A tentang beda berhenti dan parkir, tempat yang dilarang, parkir di tanjakan dan turunan, lampu hazard, dan membuka pintu dengan aman.",
      "Parkir di kiri jalan, searah arus", "Latihan beda berhenti dan parkir, tempat yang tidak boleh untuk parkir, posisi roda dan gigi di tanjakan, serta keluar dari parkir dengan aman.",
      "Berhenti dan parkir menurut UU 22 Tahun 2009",
      ["<b>Berhenti</b>: kendaraan diam sementara dan tidak ditinggalkan pengemudi. <b>Parkir</b>: kendaraan ditinggalkan pengemudi.",
       "Jangan parkir di <b>zebra cross, trotoar, persimpangan, jembatan, terowongan, rel</b>, depan jalan keluar-masuk, atau dekat hidran.",
       "Di jalan miring, belokkan roda ke arah trotoar atau tepi jalan (turunan) dan pakai <b>rem tangan</b> serta gigi."],
      [("Kamu parkir di turunan dengan trotoar di kiri. Ke mana roda depan?", ["Bila rem gagal, mobil harus tertahan trotoar", "Roda menghadap trotoar"], "Ke kiri")],
      ["Parkir di atas trotoar karena jalan sempit.", "Membuka pintu tanpa melihat ke belakang.", "Mengira berhenti lama dengan pengemudi pergi masih disebut berhenti."],
      [("Bolehkah menurunkan penumpang di tempat dilarang parkir?", "Boleh, karena itu berhenti sebentar, kecuali ada rambu ‘dilarang berhenti’."),
       ("Lampu apa yang dinyalakan saat berhenti darurat?", "Lampu hazard, dan pasang segitiga pengaman bila perlu.")],
      dict(qa=PK_QA, tf=PK_TF, topic="berhenti dan parkir", w_roman=3, w_count=2),
      [(20, ctx(place_act, GEN)), (14, slope2), (10, ctx(night, GEN)), (6, fine_maker(FINE4)), (16, ctx(spot, GEN)), (12, slope), (12, ctx(leave, GEN)), (8, ctx(Q.meaning(["dilarang-parkir", "dilarang-berhenti", "tempat-parkir"], list(S.SIGNS)), GEN))]),
]

