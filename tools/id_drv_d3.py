# -*- coding: utf-8 -*-
"""Ujian teori SIM bagian 3: SIM dan surat kendaraan, alkohol-kantuk-ponsel, cuaca-malam-perawatan, sabuk keselamatan dan kecelakaan (drv.py id keselamatan-dan-pengemudi)."""
import drv
import id_drv_signs as S
from sci_common import item
from id_drv_d1 import ctx, pick3, rp, GEN, WX
from id_drv_d2 import dec, wl, fine_maker, AMTS


def U(*a, **k):
    return drv.U("id", *a, **k)


WHO = ["", "Kamu baru lulus ujian SIM A.", "Kamu mengemudi mobil kantor.", "Kamu mengemudi mobil orang tuamu.", "Kamu pengemudi berumur 30 tahun.",
       "Kamu pengemudi yang sudah berpengalaman.", "Kamu mengemudi bersama temanmu."]


# ================================================================ SIM dan surat kendaraan
LI_QA = [
    ("Berapa umur paling rendah untuk mendapat SIM A?", "17 tahun", ["16 tahun", "18 tahun", "20 tahun"],
     "Pasal 81 ayat (2) UU 22/2009: SIM A, C, dan D paling rendah 17 tahun, SIM B I 20 tahun, SIM B II 21 tahun."),
    ("Berapa umur paling rendah untuk mendapat SIM B I?", "20 tahun", ["17 tahun", "18 tahun", "21 tahun"],
     "Pasal 81 ayat (2) UU 22/2009: SIM B I paling rendah 20 tahun."),
    ("Berapa umur paling rendah untuk mendapat SIM B II?", "21 tahun", ["17 tahun", "20 tahun", "25 tahun"],
     "Pasal 81 ayat (2) UU 22/2009: SIM B II paling rendah 21 tahun."),
    ("SIM A dipakai untuk mengemudikan …", "Mobil penumpang dan barang dengan berat total paling banyak 3.500 kg", ["Sepeda motor", "Truk gandeng dan alat berat", "Bus besar"],
     "SIM A untuk mobil dengan jumlah berat yang diperbolehkan paling banyak 3.500 kg. SIM C untuk sepeda motor, SIM B I untuk lebih dari 3.500 kg, SIM B II untuk alat berat dan kendaraan gandengan."),
    ("Berapa lama SIM berlaku?", "5 tahun dan dapat diperpanjang", ["1 tahun", "Seumur hidup", "10 tahun"],
     "Pasal 85 ayat (2) UU 22/2009: SIM berlaku selama 5 tahun dan dapat diperpanjang."),
    ("Surat apa yang wajib dibawa saat mengemudi?", "SIM dan STNK", ["KTP dan kartu keluarga", "BPKB dan akta jual beli", "Paspor dan SIM"],
     "Pasal 106 ayat (5) UU 22/2009: saat pemeriksaan, pengemudi wajib menunjukkan STNK dan SIM."),
    ("Berapa denda paling banyak bagi pengemudi yang tidak memiliki SIM?", "Rp1.000.000", ["Rp250.000", "Rp500.000", "Rp3.000.000"],
     "Pasal 281 UU 22/2009: kurungan paling lama 4 bulan atau denda paling banyak Rp1.000.000."),
    ("Berapa denda paling banyak bagi pengemudi yang punya SIM tetapi tidak dapat menunjukkannya?", "Rp250.000", ["Rp100.000", "Rp500.000", "Rp1.000.000"],
     "Pasal 288 ayat (2) UU 22/2009: kurungan paling lama 1 bulan atau denda paling banyak Rp250.000."),
    ("Berapa denda paling banyak karena tidak membawa STNK?", "Rp500.000", ["Rp100.000", "Rp250.000", "Rp1.000.000"],
     "Pasal 288 ayat (1) UU 22/2009: kurungan paling lama 2 bulan atau denda paling banyak Rp500.000."),
    ("Pelat nomor mobil pribadi berwarna apa?", "Dasar putih dengan tulisan hitam", ["Dasar kuning dengan tulisan hitam", "Dasar merah dengan tulisan putih", "Dasar biru dengan tulisan putih"],
     "Sejak 2022 pelat nomor kendaraan pribadi berdasar putih dengan tulisan hitam. Kuning untuk angkutan umum, merah untuk kendaraan instansi pemerintah."),
    ("Ujian untuk mendapat SIM terdiri atas …", "Ujian teori dan ujian praktik, setelah syarat kesehatan dan psikologi", ["Ujian praktik saja", "Wawancara saja", "Ujian teori saja"],
     "Pasal 81 UU 22/2009: syarat SIM meliputi usia, administrasi, kesehatan jasmani dan rohani, serta lulus ujian teori dan praktik."),
    ("Perlengkapan apa yang wajib ada di mobil?", "Sabuk keselamatan, ban cadangan, segitiga pengaman, dongkrak, pembuka roda, dan P3K",
     ["Hanya ban cadangan", "Hanya segitiga pengaman", "Tali derek dan bendera"],
     "Pasal 57 ayat (3) UU 22/2009 mengatur perlengkapan wajib mobil. Pasal 278: tanpa perlengkapan itu, denda paling banyak Rp250.000."),
]
LI_TF = [
    "Umur paling rendah untuk SIM A adalah [17|16|18|21] tahun",
    "Umur paling rendah untuk SIM B I adalah [20|17|18|25] tahun",
    "Umur paling rendah untuk SIM B II adalah [21|17|18|20] tahun",
    "SIM berlaku selama [5|1|3|10] tahun dan dapat diperpanjang",
    "Sepeda motor dikemudikan dengan SIM [C|A|B I|B II]",
    "Pengemudi yang tidak memiliki SIM diancam denda paling banyak [Rp1.000.000|Rp250.000|Rp100.000|Rp10.000.000]",
    "Tidak membawa STNK diancam denda paling banyak [Rp500.000|Rp50.000|Rp5.000.000|Rp10.000.000]",
    "Pelat nomor mobil pribadi berdasar [putih|kuning|merah|hijau] dengan tulisan hitam",
    "Pelat nomor angkutan umum berdasar [kuning|putih|merah|biru]",
    "Pelat nomor kendaraan instansi pemerintah berdasar [merah|kuning|putih|hijau]",
    ("Saat diperiksa polisi, pengemudi wajib menunjukkan SIM dan STNK", "Saat diperiksa polisi, cukup menunjukkan KTP"),
    ("Segitiga pengaman termasuk perlengkapan wajib mobil", "Segitiga pengaman hanya wajib untuk truk"),
    ("Ujian SIM terdiri atas ujian teori dan ujian praktik", "Ujian SIM hanya berupa ujian praktik mengemudi"),
    ("SIM A dipakai untuk mobil dengan berat total paling banyak 3.500 kg", "SIM A dipakai untuk semua jenis kendaraan termasuk bus besar"),
]

SIMS = [("SIM A", 17, "mobil dengan berat total paling banyak 3.500 kg"), ("SIM C", 17, "sepeda motor"), ("SIM B I", 20, "mobil lebih dari 3.500 kg"),
        ("SIM B II", 21, "alat berat dan kendaraan dengan gandengan"), ("SIM D", 17, "kendaraan khusus penyandang disabilitas")]


def sim_age(R, lv):
    name, age, use = R.choice(SIMS)
    who = R.choice(["Rina", "Budi", "Dewi", "Agus", "Sari", "Joko", "Putri", "Andi"])
    a_ = age + R.choice([-2, -1, 0, 1, 3])
    ok = a_ >= age
    a = "Boleh, umurnya sudah cukup" if ok else "Belum boleh, umur paling rendah %d tahun" % age
    w = ["Belum boleh, umur paling rendah %d tahun" % age if ok else "Boleh, umurnya sudah cukup", "Belum boleh, umur paling rendah %d tahun" % (age + 4),
         "Boleh, asal didampingi orang tua"]
    return item("%s berumur %d tahun dan ingin membuat %s untuk %s. Apakah boleh?" % (who, a_, name, use), a, w,
                "Pasal 81 ayat (2) UU 22/2009: SIM A, C, D paling rendah 17 tahun; SIM B I 20 tahun; SIM B II 21 tahun.")


def sim_use(R, lv):
    name, age, use = R.choice(SIMS)
    if R.random() < 0.5:
        w = [x[2] for x in SIMS if x[0] != name]
        R.shuffle(w)
        return item("%s dipakai untuk mengemudikan …" % name, use[:1].upper() + use[1:], [x[:1].upper() + x[1:] for x in w[:3]],
                    "SIM A: mobil sampai 3.500 kg. SIM B I: lebih dari 3.500 kg. SIM B II: alat berat dan gandengan. SIM C: sepeda motor. SIM D: kendaraan khusus penyandang disabilitas.")
    w = [x[0] for x in SIMS if x[0] != name]
    R.shuffle(w)
    return item("SIM apa yang diperlukan untuk mengemudikan %s?" % use, name, w[:3], "%s dipakai untuk %s." % (name, use))


def renew(R, lv):
    y = R.choice([2019, 2020, 2021, 2022, 2023, 2024])
    m = R.choice(["Januari", "Maret", "Mei", "Juli", "September", "November"])
    d = R.choice([3, 9, 14, 21, 28])
    a = "%d %s %d" % (d, m, y + 5)
    w = ["%d %s %d" % (d, m, y + k) for k in (1, 3, 10)]
    return item("SIM A seseorang diterbitkan pada %d %s %d dan berlaku 5 tahun. Kapan masa berlakunya habis?" % (d, m, y), a, w,
                "Pasal 85 ayat (2) UU 22/2009: SIM berlaku 5 tahun. %d + 5 = %d." % (y, y + 5))


PLATE = [("dasar putih, tulisan hitam", "kendaraan pribadi"), ("dasar kuning, tulisan hitam", "angkutan umum"),
         ("dasar merah, tulisan putih", "kendaraan instansi pemerintah"), ("dasar hijau, tulisan hitam", "kendaraan di kawasan perdagangan bebas")]


def plate(R, lv):
    col, use = R.choice(PLATE)
    if R.random() < 0.5:
        w = [x[1] for x in PLATE if x[0] != col]
        return item("Pelat nomor dengan %s dipakai oleh …" % col, use[:1].upper() + use[1:], [x[:1].upper() + x[1:] for x in w],
                    "Pelat putih tulisan hitam untuk pribadi, kuning untuk angkutan umum, merah untuk instansi pemerintah, hijau untuk kawasan perdagangan bebas.")
    w = [x[0] for x in PLATE if x[0] != col]
    return item("Pelat nomor %s berwarna …" % use, col[:1].upper() + col[1:], [x[:1].upper() + x[1:] for x in w], "Pelat nomor %s: %s." % (use, col))


EQUIP = ["sabuk keselamatan", "ban cadangan", "segitiga pengaman", "dongkrak", "pembuka roda", "perlengkapan P3K"]
NOT_EQ = ["kotak tisu", "pewangi mobil", "payung", "bantal leher", "kamera dasbor", "tali derek"]


def equip(R, lv):
    if R.random() < 0.5:
        a = R.choice(EQUIP)
        w = R.sample(NOT_EQ, 3)
        return item("Manakah yang termasuk perlengkapan wajib mobil menurut Pasal 57 UU 22/2009?", a[:1].upper() + a[1:], [x[:1].upper() + x[1:] for x in w],
                    "Perlengkapan wajib mobil: sabuk keselamatan, ban cadangan, segitiga pengaman, dongkrak, pembuka roda, dan P3K.")
    a = R.choice(NOT_EQ)
    w = R.sample(EQUIP, 3)
    return item("Manakah yang TIDAK termasuk perlengkapan wajib mobil menurut Pasal 57 UU 22/2009?", a[:1].upper() + a[1:], [x[:1].upper() + x[1:] for x in w],
                "Perlengkapan wajib mobil: sabuk keselamatan, ban cadangan, segitiga pengaman, dongkrak, pembuka roda, dan P3K. %s bukan perlengkapan wajib." % a.capitalize())


FINE1 = [("tidak memiliki SIM", 1000000, "Pasal 281"), ("tidak dapat menunjukkan SIM yang dimilikinya", 250000, "Pasal 288 ayat (2)"),
         ("tidak membawa STNK", 500000, "Pasal 288 ayat (1)"), ("mobilnya tidak dilengkapi perlengkapan wajib", 250000, "Pasal 278"),
         ("mobilnya tidak memasang pelat nomor yang sah", 500000, "Pasal 280"), ("mobilnya tidak memenuhi syarat teknis seperti spion dan lampu rem", 500000, "Pasal 285 ayat (2)")]


# ================================================================ alkohol, kantuk, ponsel
DR_QA = [
    ("Bagaimana seharusnya mengemudi menurut Pasal 106 ayat (1) UU 22/2009?", "Dengan wajar dan penuh konsentrasi", ["Secepat mungkin", "Sambil menelepon bila perlu", "Mengikuti kendaraan di depan dari dekat"],
     "Pasal 106 ayat (1): pengemudi wajib mengemudikan kendaraannya dengan wajar dan penuh konsentrasi."),
    ("Berapa denda paling banyak karena mengemudi sambil memakai ponsel?", "Rp750.000", ["Rp250.000", "Rp500.000", "Rp1.000.000"],
     "Pasal 283 UU 22/2009: mengemudi secara tidak wajar atau terganggu konsentrasinya diancam kurungan paling lama 3 bulan atau denda paling banyak Rp750.000."),
    ("Setelah mengemudi 4 jam berturut-turut, pengemudi wajib istirahat paling singkat …", "Setengah jam", ["5 menit", "2 jam", "Tidak wajib istirahat"],
     "Pasal 90 ayat (3) UU 22/2009: setelah mengemudi 4 jam berturut-turut, istirahat paling singkat setengah jam."),
    ("Berapa jam paling lama pengemudi angkutan umum bekerja dalam sehari?", "8 jam", ["4 jam", "12 jam", "16 jam"],
     "Pasal 90 ayat (2) UU 22/2009: waktu kerja pengemudi paling lama 8 jam sehari."),
    ("Apa tanda-tanda pengemudi mulai mengantuk?", "Sering menguap dan mata terasa berat", ["Merasa lapar", "Ingin mendengar musik", "Ingin menyalip"],
     "Bila sering menguap, mata berat, atau sulit menjaga lajur, segera berhenti di tempat aman dan beristirahat."),
    ("Cara terbaik mengatasi kantuk saat mengemudi adalah …", "Berhenti di tempat aman dan tidur sebentar", ["Membuka jendela dan menambah kecepatan", "Menyalakan musik keras", "Minum kopi lalu terus mengemudi berjam-jam"],
     "Kopi dan musik hanya membantu sebentar. Satu-satunya cara aman adalah beristirahat atau tidur."),
    ("Bagaimana pengaruh alkohol pada pengemudi?", "Memperlambat reaksi dan membuat pengemudi terlalu berani", ["Membuat reaksi lebih cepat", "Membuat penglihatan lebih tajam", "Tidak berpengaruh bila sedikit"],
     "Alkohol menurunkan konsentrasi dan memperlambat reaksi. Jangan mengemudi setelah minum minuman beralkohol."),
    ("Kamu minum obat flu yang menyebabkan kantuk. Apa yang sebaiknya dilakukan?", "Tidak mengemudi sampai pengaruh obat hilang", ["Mengemudi pelan-pelan", "Mengemudi sambil membuka jendela", "Minum kopi lalu mengemudi"],
     "Obat yang menyebabkan kantuk sama berbahayanya dengan mengantuk. Baca keterangan obat sebelum mengemudi."),
    ("Bolehkah membaca pesan di ponsel saat berhenti di lampu merah?", "Sebaiknya tidak, karena perhatian tetap harus pada lalu lintas", ["Boleh, karena mobil sedang berhenti", "Boleh, asal pesan pendek", "Wajib, agar tidak terlewat"],
     "Kendaraan yang menunggu lampu masih termasuk mengemudi. Gunakan ponsel hanya setelah menepi dan berhenti di tempat aman."),
]
DR_TF = [
    "Pengemudi wajib mengemudi dengan wajar dan penuh [konsentrasi|kecepatan|musik|kopi]",
    "Mengemudi sambil memakai ponsel diancam denda paling banyak [Rp750.000|Rp75.000|Rp7.500.000|Rp75.000.000]",
    "Setelah mengemudi 4 jam berturut-turut, istirahat paling singkat [setengah jam|5 menit|10 menit|2 jam]",
    "Waktu kerja pengemudi paling lama [8|4|12|16] jam sehari",
    ("Kopi dan musik keras tidak bisa menggantikan istirahat", "Minum kopi membuat pengemudi bisa terus mengemudi tanpa istirahat"),
    ("Alkohol memperlambat reaksi pengemudi", "Sedikit alkohol membuat reaksi pengemudi lebih cepat"),
    ("Obat yang menyebabkan kantuk bisa membuat mengemudi berbahaya", "Obat flu tidak pernah berpengaruh pada cara mengemudi"),
    ("Sering menguap dan sulit menjaga lajur adalah tanda mengantuk", "Sering menguap adalah tanda pengemudi sedang sangat waspada"),
    ("Sebelum memakai ponsel, menepi dan berhenti di tempat aman", "Mengetik pesan saat jalan lurus dan sepi tidak berbahaya"),
    ("Microsleep adalah tertidur beberapa detik tanpa disadari", "Microsleep adalah tidur lama di rest area"),
]


def blind(R, lv):
    v = R.choice([40, 50, 60, 72, 80, 90, 100])
    t = R.choice([2, 3, 4, 5])
    why = R.choice(["melihat layar ponsel", "membaca pesan", "tertidur sesaat (microsleep)", "mencari barang di jok sebelah", "mengatur navigasi di ponsel"])
    d = v / 3.6 * t
    a = "Sekitar %s m" % dec(d, 0)
    w = wl(R, [v * t, v / 3.6, d / 2, d * 2, d + 25], a, "Sekitar %s m")
    return item("Kamu melaju %d km/jam lalu %s selama %d detik. Berapa jauh mobil berjalan tanpa kamu melihat jalan?" % (v, why, t), a, w,
                "%d km/jam ≈ %s m per detik. %d detik × %s m ≈ %s m. Selama itu kamu seperti mengemudi dengan mata tertutup."
                % (v, dec(v / 3.6), t, dec(v / 3.6), dec(d, 0)))


def rest(R, lv):
    h0 = R.choice([5, 6, 7, 8, 9, 13, 14, 20])
    m0 = R.choice([0, 15, 30, 45])
    a = "%02d.%02d" % ((h0 + 4) % 24, m0)
    w = ["%02d.%02d" % ((h0 + k) % 24, m0) for k in (2, 6, 8)]
    return item("Kamu mulai mengemudi tanpa berhenti pukul %02d.%02d. Paling lambat pukul berapa kamu harus beristirahat paling singkat setengah jam?" % (h0, m0), a, w,
                "Pasal 90 UU 22/2009: setelah 4 jam berturut-turut, istirahat paling singkat setengah jam. %02d.%02d + 4 jam = %s." % (h0, m0, a))


DIST = [("Ponselmu berdering saat mengemudi di jalan raya.", "Biarkan, lalu telepon balik setelah menepi di tempat aman"),
        ("Kamu merasa sangat mengantuk di jalan antarkota.", "Menepi di tempat aman dan tidur sebentar"),
        ("Temanmu mengajak mengemudi pulang setelah minum minuman beralkohol.", "Tidak mengemudi; naik taksi atau minta orang lain mengemudi"),
        ("Kamu harus mengecek alamat di aplikasi peta.", "Mengatur tujuan sebelum berangkat atau setelah menepi"),
        ("Kamu baru minum obat yang bisa menyebabkan kantuk.", "Tidak mengemudi sampai pengaruh obat hilang"),
        ("Kamu sedang sangat marah setelah bertengkar.", "Menenangkan diri dulu sebelum mengemudi"),
        ("Anak di jok belakang menangis dan meminta perhatian.", "Menepi di tempat aman sebelum mengurus anak")]


def dist(R, lv):
    sit, a = R.choice(DIST)
    w = pick3(R, [x[1] for x in DIST] + ["Mengangkat telepon sambil berjalan pelan", "Membuka jendela lalu terus mengemudi", "Mengetik pesan saat jalan sepi"], a)
    return item("%s Apa yang benar?" % sit, a, w, "Pasal 106 ayat (1): pengemudi wajib mengemudi dengan wajar dan penuh konsentrasi. Ponsel, kantuk, alkohol, obat, dan emosi mengganggu konsentrasi.")


FINE_D = [("mengemudi sambil memakai ponsel", 750000, "Pasal 283"), ("mengemudi tidak wajar karena terganggu konsentrasinya", 750000, "Pasal 283"),
          ("ikut balapan liar di jalan", 3000000, "Pasal 297"), ("tidak memakai sabuk keselamatan", 250000, "Pasal 289")]


# ================================================================ cuaca, malam, dan perawatan
WE_QA = [
    ("Kapan lampu utama mobil wajib dinyalakan?", "Pada malam hari dan dalam kondisi tertentu seperti hujan atau kabut", ["Hanya di jalan tol", "Hanya saat parkir", "Tidak pernah wajib"],
     "Pasal 107 ayat (1) UU 22/2009: pengemudi wajib menyalakan lampu utama pada malam hari dan pada kondisi tertentu."),
    ("Berapa denda paling banyak karena tidak menyalakan lampu utama mobil pada malam hari?", "Rp250.000", ["Rp100.000", "Rp500.000", "Rp1.000.000"],
     "Pasal 293 ayat (1) UU 22/2009: kurungan paling lama 1 bulan atau denda paling banyak Rp250.000."),
    ("Kapan lampu jauh harus diganti lampu dekat?", "Saat berpapasan dengan kendaraan lain atau mengikuti kendaraan di depan", ["Saat jalan kosong di luar kota", "Saat berada di jalan tol kosong", "Tidak perlu diganti"],
     "Lampu jauh menyilaukan pengemudi lain. Ganti ke lampu dekat saat ada kendaraan dari depan atau di depanmu."),
    ("Kamu disilaukan lampu jauh mobil dari depan. Apa yang dilakukan?", "Melihat ke tepi kiri jalan dan mengurangi kecepatan", ["Membalas dengan lampu jauh", "Menatap lampu itu", "Menambah kecepatan"],
     "Jangan membalas. Lihat ke garis tepi kiri dan kurangi kecepatan sampai mobil itu lewat."),
    ("Berapa kedalaman alur ban paling sedikit yang dianjurkan untuk mobil?", "1,6 mm", ["0,5 mm", "5 mm", "10 mm"],
     "Ban dengan alur kurang dari 1,6 mm (tanda TWI sudah rata) mudah tergelincir di jalan basah dan sebaiknya diganti."),
    ("Kapan tekanan ban sebaiknya diperiksa?", "Saat ban masih dingin, sebelum perjalanan", ["Setelah mengemudi jauh saat ban panas", "Sekali setahun", "Tidak perlu diperiksa"],
     "Tekanan ban diperiksa saat dingin dan disesuaikan dengan angka dari pabrik mobil."),
    ("Rem terasa blong di turunan. Apa yang dilakukan?", "Turunkan gigi bertahap dan pakai rem tangan pelan-pelan", ["Mematikan mesin", "Memindahkan gigi ke netral", "Membuka pintu"],
     "Rem mesin dari gigi rendah dan rem tangan yang ditarik pelan-pelan membantu mengurangi kecepatan."),
    ("Setelah melewati genangan air yang dalam, apa yang dilakukan?", "Menginjak rem pelan beberapa kali agar rem kering", ["Langsung menambah kecepatan", "Mematikan mesin", "Tidak perlu apa-apa"],
     "Rem yang basah kurang pakem. Rem pelan-pelan beberapa kali untuk mengeringkannya."),
    ("Kapan sebaiknya tidak melewati genangan banjir?", "Bila air lebih tinggi dari setengah ban atau arusnya deras", ["Bila mobil berwarna gelap", "Bila jalan di depan kosong", "Bila pagi hari"],
     "Air yang tinggi bisa masuk ke mesin, dan arus deras bisa menghanyutkan mobil. Cari jalan lain."),
    ("Apa yang dilakukan saat kabut tebal?", "Menyalakan lampu dekat dan lampu kabut, mengurangi kecepatan", ["Menyalakan lampu jauh", "Menyalakan lampu hazard sambil berjalan cepat", "Mengikuti lampu belakang mobil di depan dari dekat"],
     "Lampu jauh memantul di kabut dan menyilaukan. Pakai lampu dekat, kurangi kecepatan, dan jaga jarak."),
]
WE_TF = [
    "Lampu utama wajib dinyalakan pada [malam hari|siang hari di tol|saat parkir|saat mengisi bensin]",
    "Tidak menyalakan lampu utama mobil di malam hari diancam denda paling banyak [Rp250.000|Rp25.000|Rp2.500.000|Rp25.000.000]",
    "Saat berpapasan dengan mobil lain di malam hari, gunakan lampu [dekat|jauh|hazard|kabut belakang]",
    "Alur ban mobil sebaiknya paling sedikit [1,6|0,5|5|10] mm",
    "Tekanan ban diperiksa saat ban masih [dingin|panas|basah|kempis]",
    ("Saat kabut, lampu jauh justru memantul dan menyilaukan", "Saat kabut, lampu jauh membuat jalan paling terlihat"),
    ("Setelah melewati genangan, rem pelan beberapa kali agar rem kering", "Setelah melewati genangan, rem langsung bekerja normal"),
    ("Jangan melewati banjir yang arusnya deras", "Banjir yang deras aman dilewati bila mobil berjalan cepat"),
    ("Saat disilaukan, lihat ke tepi kiri jalan dan kurangi kecepatan", "Saat disilaukan, balas dengan lampu jauh"),
    ("Wiper yang sudah aus sebaiknya diganti sebelum musim hujan", "Wiper tidak perlu diperiksa karena tidak berpengaruh pada keselamatan"),
]

CHECK = [("Air radiator berkurang", "Mesin bisa terlalu panas"), ("Minyak rem berkurang", "Rem bisa tidak pakem"), ("Oli mesin kotor dan berkurang", "Mesin cepat aus dan bisa rusak"),
         ("Ban gundul", "Ban mudah tergelincir di jalan basah"), ("Lampu rem mati", "Pengemudi di belakang tidak tahu kamu mengerem"),
         ("Aki lemah", "Mesin sulit dihidupkan"), ("Wiper aus", "Kaca depan tidak bersih saat hujan"), ("Tekanan ban kurang", "Ban cepat panas dan bisa pecah")]


def check(R, lv):
    k, v = R.choice(CHECK)
    if R.random() < 0.5:
        w = pick3(R, [x[1] for x in CHECK], v)
        return item("Saat memeriksa mobil sebelum berangkat, kamu menemukan: %s. Apa akibatnya bila dibiarkan?" % k.lower(), v, w, "%s: %s. Periksa sebelum perjalanan jauh." % (k, v.lower()))
    w = pick3(R, [x[0] for x in CHECK], k)
    return item("Masalah apa yang bisa menyebabkan keadaan ini: %s?" % v.lower(), k, w, "%s: %s." % (k, v.lower()))


LIGHT = [("Kamu mengemudi di jalan gelap tanpa lampu jalan dan tidak ada mobil lain.", "Lampu jauh"),
         ("Ada mobil dari depan mendekat pada malam hari.", "Lampu dekat"),
         ("Kamu mengikuti mobil lain dari dekat pada malam hari.", "Lampu dekat"),
         ("Kabut tebal dengan jarak pandang sangat pendek.", "Lampu dekat dan lampu kabut"),
         ("Kamu berhenti darurat di bahu jalan.", "Lampu hazard"),
         ("Kamu mengemudi di kota yang terang pada malam hari.", "Lampu dekat")]


def lights(R, lv):
    sit, a = R.choice(LIGHT)
    w = [x for x in ["Lampu jauh", "Lampu dekat", "Lampu dekat dan lampu kabut", "Lampu hazard", "Tanpa lampu"] if x != a]
    R.shuffle(w)
    return item("%s Lampu apa yang dipakai?" % sit, a, w[:3], "Lampu jauh hanya bila tidak ada kendaraan lain di depan. Lampu dekat saat berpapasan, mengikuti, dan di kota. Lampu hazard untuk berhenti darurat.")


WET = [("Hujan deras mulai turun.", "Menyalakan lampu dekat, mengurangi kecepatan, dan memperpanjang jarak"),
       ("Jalan di depan tergenang banjir setinggi pintu mobil.", "Tidak melewatinya dan mencari jalan lain"),
       ("Genangan air setinggi mata kaki di depan.", "Melewatinya pelan dengan gigi rendah tanpa berhenti di tengah"),
       ("Mobil terasa mengambang saat melewati genangan dengan cepat.", "Melepas gas pelan-pelan dan memegang setir lurus"),
       ("Jalan menurun dan berlumpur setelah hujan.", "Memakai gigi rendah dan menghindari pengereman mendadak"),
       ("Kaca depan berembun di dalam saat hujan.", "Menyalakan AC atau defogger ke arah kaca"),
       ("Angin kencang di jembatan panjang.", "Mengurangi kecepatan dan memegang setir dengan dua tangan")]


def wet(R, lv):
    sit, a = R.choice(WET)
    w = pick3(R, [x[1] for x in WET] + ["Menyalakan lampu hazard dan menambah kecepatan", "Mengerem keras berulang kali", "Menyalakan lampu jauh"], a)
    return item("%s Apa yang benar?" % sit, a, w, "Saat hujan, banjir, lumpur, atau angin kencang: kurangi kecepatan, hindari gerakan mendadak, dan jangan melewati air yang dalam.")


def visib(R, lv):
    vis = R.choice([30, 40, 50, 60, 80, 100])
    ok = R.choice([30, 40, 50, 60, 70, 80, 90])
    # jarak henti kira-kira: reaksi 1 detik + rem (v/10)^2/2
    stop = ok / 3.6 + (ok / 10) ** 2 / 2
    safe = stop <= vis
    a = "Ya, jarak henti sekitar %s m masih dalam jarak pandang" % dec(stop, 0) if safe else "Tidak, jarak henti sekitar %s m lebih panjang dari jarak pandang" % dec(stop, 0)
    w = ["Tidak, jarak henti sekitar %s m lebih panjang dari jarak pandang" % dec(stop, 0) if safe else "Ya, jarak henti sekitar %s m masih dalam jarak pandang" % dec(stop, 0),
         "Ya, karena lampu hazard menyala", "Tidak, karena kabut selalu melarang mengemudi"]
    return item("Kabut membuat jarak pandang hanya %d m. Jarak henti mobilmu pada %d km/jam sekitar %s m. Apakah kecepatan ini aman?" % (vis, ok, dec(stop, 0)), a, w,
                "Kecepatan aman bila mobil bisa berhenti sebelum batas jarak pandang. Bila tidak, kurangi kecepatan.")


def tyre(R, lv):
    rec = R.choice([30, 32, 33, 35, 36])
    got = rec + R.choice([-8, -6, -4, 0, 0, 4, 6])
    if got < rec:
        a = "Tambah angin sampai %d psi" % rec
    elif got > rec:
        a = "Kurangi angin sampai %d psi" % rec
    else:
        a = "Sudah sesuai, tidak perlu diubah"
    w = pick3(R, ["Tambah angin sampai %d psi" % rec, "Kurangi angin sampai %d psi" % rec, "Sudah sesuai, tidak perlu diubah",
                  "Tambah angin sampai %d psi" % (rec + 8), "Kurangi angin sampai %d psi" % (rec - 8)], a)
    return item("Tekanan ban yang dianjurkan pabrik %d psi. Saat ban dingin, alat ukur menunjukkan %d psi. Apa yang dilakukan?" % (rec, got), a, w,
                "Sesuaikan tekanan ban dengan angka dari pabrik (biasanya di pintu pengemudi atau buku manual), diukur saat ban masih dingin.")


def tread(R, lv):
    mm = R.choice([0.8, 1.0, 1.2, 1.4, 1.6, 2.0, 3.0, 4.5, 6.0])
    f = lambda x: ("%.1f" % x).replace(".", ",")
    if mm < 1.6:
        a = "Ganti ban, alurnya kurang dari 1,6 mm"
    elif mm < 3:
        a = "Masih boleh, tetapi mulai siapkan ban baru"
    else:
        a = "Masih baik"
    w = pick3(R, ["Ganti ban, alurnya kurang dari 1,6 mm", "Masih boleh, tetapi mulai siapkan ban baru", "Masih baik", "Ganti ban, alurnya kurang dari 8 mm"], a)
    return item("Alur ban mobilmu tinggal %s mm. Bagaimana keadaannya?" % f(mm), a, w,
                "Alur di bawah 1,6 mm (tanda TWI rata) berbahaya di jalan basah. Di bawah sekitar 3 mm daya cengkeram di jalan basah mulai menurun.")


def oil(R, lv):
    every = R.choice([5000, 7500, 10000])
    last = R.choice([12000, 23500, 31000, 45200, 58800, 66000])
    nxt = last + every
    f = lambda x: "{:,}".format(x).replace(",", ".")
    a = "Pada %s km" % f(nxt)
    w = ["Pada %s km" % f(x) for x in (last + every // 2, last + every * 2, nxt + 1000)]
    return item("Buku manual menganjurkan ganti oli setiap %s km. Oli terakhir diganti pada odometer %s km. Kapan ganti oli berikutnya?" % (f(every), f(last)), a, w,
                "%s + %s = %s km." % (f(last), f(every), f(nxt)))


def flood(R, lv):
    tyre_h = R.choice([60, 64, 66, 70])
    water = R.choice([10, 15, 20, 25, 35, 40, 50])
    half = tyre_h // 2
    ok = water < half
    a = "Boleh, pelan-pelan dengan gigi rendah" if ok else "Jangan, cari jalan lain"
    w = ["Jangan, cari jalan lain" if ok else "Boleh, pelan-pelan dengan gigi rendah", "Boleh, dengan kecepatan tinggi agar cepat lewat", "Boleh, asal mesin dimatikan"]
    return item("Tinggi ban mobilmu sekitar %d cm. Genangan di depan setinggi %d cm dan airnya tenang. Bolehkah dilewati?" % (tyre_h, water), a, w,
                "Pedoman umum: jangan melewati air yang lebih tinggi dari setengah ban (sekitar %d cm), dan jangan melewati air yang deras." % half)


# ================================================================ sabuk keselamatan, anak, kecelakaan
SA_QA = [
    ("Siapa yang wajib memakai sabuk keselamatan di mobil menurut Pasal 106 ayat (6)?", "Pengemudi dan penumpang di sampingnya", ["Hanya pengemudi", "Hanya penumpang belakang", "Tidak ada yang wajib"],
     "Pasal 106 ayat (6) UU 22/2009: pengemudi dan penumpang yang duduk di samping pengemudi wajib memakai sabuk keselamatan. Penumpang belakang juga sebaiknya memakainya."),
    ("Berapa denda paling banyak karena tidak memakai sabuk keselamatan?", "Rp250.000", ["Rp50.000", "Rp500.000", "Rp1.000.000"],
     "Pasal 289 UU 22/2009: kurungan paling lama 1 bulan atau denda paling banyak Rp250.000."),
    ("Di mana anak kecil sebaiknya duduk di mobil?", "Di kursi belakang dengan kursi anak yang sesuai", ["Di pangkuan orang dewasa di depan", "Di kursi depan tanpa sabuk", "Di bagasi"],
     "Di kursi depan, kantong udara bisa melukai anak. Anak kecil paling aman di kursi belakang dengan kursi anak."),
    ("Apa yang wajib dilakukan pengemudi yang terlibat kecelakaan?", "Berhenti, menolong korban, dan melapor ke kepolisian terdekat", ["Pergi agar tidak terlambat", "Menunggu korban datang ke rumah", "Memindahkan mobil lalu pulang"],
     "Pasal 231 ayat (1) UU 22/2009: pengemudi wajib menghentikan kendaraan, memberi pertolongan, melapor ke Kepolisian terdekat, dan memberi keterangan."),
    ("Berapa ancaman bagi pengemudi yang lari setelah kecelakaan tanpa menolong atau melapor?", "Kurungan paling lama 3 tahun atau denda paling banyak Rp75.000.000", ["Denda Rp250.000", "Teguran lisan", "Denda Rp1.000.000"],
     "Pasal 312 UU 22/2009 mengatur ancaman bagi pengemudi yang tidak menghentikan kendaraan, tidak menolong, atau tidak melapor."),
    ("Nomor darurat umum di Indonesia adalah …", "112", ["911", "999", "000"],
     "112 adalah nomor panggilan darurat. 110 polisi, 118 atau 119 ambulans, 113 pemadam kebakaran."),
    ("Nomor telepon polisi di Indonesia adalah …", "110", ["113", "118", "911"], "110 untuk polisi. 112 untuk semua keadaan darurat."),
    ("Bagaimana memberikan pijat jantung (RJP) pada orang dewasa?", "30 tekanan dada lalu 2 napas buatan, 100–120 tekanan per menit", ["5 tekanan lalu 1 napas", "10 tekanan per menit", "Hanya memberi minum"],
     "RJP orang dewasa: tekan di tengah dada sedalam sekitar 5–6 cm, 100–120 kali per menit, 30 tekanan lalu 2 napas buatan."),
    ("Korban kecelakaan sadar dan mengeluh leher sakit. Apa yang dilakukan?", "Jangan memindahkan korban kecuali ada bahaya, tunggu petugas", ["Mendudukkan korban", "Memberinya minum banyak", "Mengangkat korban ke mobil sendiri"],
     "Bila leher atau punggung cedera, memindahkan korban bisa memperparah cedera. Pindahkan hanya bila ada bahaya seperti api."),
]
SA_TF = [
    "Pengemudi dan penumpang [di samping pengemudi|di bagasi|di atap|di belakang saja] wajib memakai sabuk keselamatan",
    "Tidak memakai sabuk keselamatan diancam denda paling banyak [Rp250.000|Rp25.000|Rp2.500.000|Rp25.000.000]",
    "Nomor darurat umum di Indonesia adalah [112|911|999|000]",
    "Nomor telepon polisi di Indonesia adalah [110|113|118|119]",
    "RJP orang dewasa: [30|5|10|50] tekanan dada lalu 2 napas buatan",
    "Pijat jantung dilakukan [100–120|20–30|50–60|200–220] kali per menit",
    ("Pengemudi yang terlibat kecelakaan wajib berhenti dan menolong korban", "Pengemudi yang terlibat kecelakaan boleh pergi bila korbannya sadar"),
    ("Anak kecil paling aman duduk di kursi belakang dengan kursi anak", "Anak kecil paling aman dipangku di kursi depan"),
    ("Jangan meninggalkan anak sendirian di mobil yang terkunci", "Anak boleh ditinggal di mobil tertutup asal sebentar"),
    ("Korban dengan cedera leher sebaiknya tidak dipindahkan kecuali ada bahaya", "Korban dengan cedera leher harus segera didudukkan"),
]

ACC = [("Kamu menabrak sepeda motor dan pengendaranya terluka.", "Berhenti, menolong korban, memanggil ambulans, dan melapor ke polisi"),
       ("Kamu melihat kecelakaan di depan dan belum ada orang menolong.", "Menepi di tempat aman, menyalakan hazard, lalu menelepon 112"),
       ("Ada mobil terbalik dan keluar asap dari mesinnya.", "Menjauhkan orang dari mobil itu dan memanggil 113 atau 112"),
       ("Korban tidak bernapas dan tidak sadar.", "Memanggil 112 lalu memberi RJP"),
       ("Korban berdarah banyak di lengan.", "Menekan luka dengan kain bersih"),
       ("Mobilmu menyerempet mobil yang diparkir dan pemiliknya tidak ada.", "Meninggalkan identitas dan melapor kepada polisi"),
       ("Banyak orang berkerumun di lokasi kecelakaan dan lalu lintas macet.", "Mengatur agar lokasi aman dan memberi jalan untuk ambulans"),
       ("Pengendara motor yang jatuh tampak tidak terluka dan ingin pergi.", "Tetap memeriksa keadaannya dan mencatat identitas"),
       ("Kecelakaan terjadi di tikungan pada malam hari.", "Memasang segitiga pengaman jauh sebelum tikungan dan menyalakan hazard"),
       ("Ada bensin tumpah dari mobil yang ringsek.", "Melarang orang merokok dan menjauhkan orang dari mobil"),
       ("Korban terjepit di dalam mobil yang tidak terbakar.", "Tidak memaksa menarik korban dan menunggu petugas")]


def accident(R, lv):
    sit, a = R.choice(ACC)
    w = pick3(R, [x[1] for x in ACC] + ["Pergi agar tidak terlambat", "Memotret lalu pergi", "Memberi korban minum banyak"], a)
    return item("%s Apa yang dilakukan?" % sit, a, w,
                "Pasal 231 UU 22/2009: berhenti, beri pertolongan, laporkan ke Kepolisian, dan beri keterangan. Utamakan keselamatan dan panggil bantuan.")


NUM = [("polisi", "110"), ("pemadam kebakaran", "113"), ("ambulans", "118 atau 119"), ("semua keadaan darurat", "112")]


def number(R, lv):
    who, n = R.choice(NUM)
    w = [x[1] for x in NUM if x[1] != n]
    return item("Nomor telepon untuk %s di Indonesia adalah …" % who, n, w, "110 polisi, 113 pemadam kebakaran, 118 atau 119 ambulans, 112 untuk semua keadaan darurat.")


def cpr(R, lv):
    n = R.choice([30, 60, 90, 120, 150])
    rate = R.choice([100, 110, 120])
    a = "%d tekanan dan %d napas" % (n, n // 30 * 2)
    w = ["%d tekanan dan %d napas" % (n, n // 30), "%d tekanan dan %d napas" % (n, n // 15 * 2), "%d tekanan dan %d napas" % (n // 2, n // 30 * 2)]
    return item("Kamu memberi RJP dengan pola 30:2 pada kecepatan %d tekanan per menit. Bila sudah memberi %d tekanan dada, berapa napas buatan yang sudah diberikan?" % (rate, n), a, w,
                "Pola 30:2 berarti setiap 30 tekanan diikuti 2 napas. %d tekanan = %d putaran, jadi %d napas." % (n, n // 30, n // 30 * 2))


SEAT = [("pengemudi", True), ("penumpang di samping pengemudi", True), ("penumpang di kursi belakang", None)]


def belt(R, lv):
    who, must = R.choice(SEAT)
    a = "Ya, wajib" if must else "Sangat dianjurkan demi keselamatan"
    w = ["Tidak, hanya bila di jalan tol", "Tidak perlu bila perjalanan dekat", "Ya, wajib" if not must else "Sangat dianjurkan demi keselamatan"]
    return item("Apakah %s harus memakai sabuk keselamatan?" % who, a, w,
                "Pasal 106 ayat (6) UU 22/2009 mewajibkan pengemudi dan penumpang di sampingnya. Penumpang belakang juga terlindungi bila memakai sabuk.")


KIDS = [("Anakmu berumur 2 tahun ikut dalam perjalanan.", "Duduk di kursi anak yang menghadap belakang di kursi belakang"),
        ("Anakmu ingin duduk di depan karena ingin melihat jalan.", "Tetap di kursi belakang dengan pengaman yang sesuai"),
        ("Kamu akan belanja sebentar dan anak sedang tidur di mobil.", "Membawa anak ikut keluar, tidak meninggalkannya di mobil"),
        ("Anakmu yang berumur 7 tahun terlalu kecil untuk sabuk biasa.", "Memakai kursi penguat (booster) agar sabuk pas di badan"),
        ("Pintu belakang bisa dibuka anak dari dalam.", "Mengaktifkan kunci pengaman anak (child lock)"),
        ("Bayi baru lahir dibawa pulang dari rumah sakit.", "Memakai kursi bayi yang menghadap ke belakang"),
        ("Anak ingin mengeluarkan kepala dari jendela.", "Menutup jendela dan mengunci tombol jendela"),
        ("Kursi anak dipasang di kursi depan yang memiliki kantong udara.", "Memindahkan kursi anak ke kursi belakang"),
        ("Sabuk melewati leher anak, bukan bahunya.", "Memakai booster agar sabuk melewati bahu dan pinggul")]


def kids(R, lv):
    sit, a = R.choice(KIDS)
    w = pick3(R, [x[1] for x in KIDS] + ["Memangku anak di kursi depan", "Membiarkan anak berdiri di antara kursi"], a)
    return item("%s Apa yang benar?" % sit, a, w, "Anak paling aman di kursi belakang dengan kursi anak atau booster yang sesuai. Jangan meninggalkan anak sendirian di mobil.")


FINE_S = [("tidak memakai sabuk keselamatan", 250000, "Pasal 289"), ("tidak menolong korban dan tidak melapor setelah kecelakaan", 75000000, "Pasal 312")]


def fine_s(R, lv):
    what, amt, pasal = R.choice(FINE_S)
    w = [rp(x) for x in AMTS + [25000000, 75000000] if x != amt]
    R.shuffle(w)
    return item("Berapa denda paling banyak bagi pengemudi yang %s?" % what, rp(amt), w[:3], "%s UU 22/2009: denda paling banyak %s (atau kurungan)." % (pasal, rp(amt)))


FA = [("Korban luka bakar ringan di tangan.", "Mendinginkan luka dengan air mengalir sekitar 10–20 menit"),
      ("Korban berdarah banyak dari kaki.", "Menekan luka dengan kain bersih dan mengangkat kaki bila bisa"),
      ("Korban pingsan tetapi masih bernapas normal.", "Membaringkan korban miring dalam posisi pemulihan"),
      ("Korban tampak pucat, dingin, dan gelisah setelah kecelakaan.", "Membaringkan korban, menyelimuti, dan memanggil ambulans"),
      ("Lengan korban tampak patah.", "Tidak meluruskan lengan dan menahannya agar tidak bergerak"),
      ("Korban tidak sadar dan tidak bernapas normal.", "Memanggil 112 dan segera memulai RJP"),
      ("Korban pengendara motor masih memakai helm dan lehernya sakit.", "Tidak melepas helm kecuali korban tidak bernapas"),
      ("Ada serpihan kaca menancap di lengan korban.", "Tidak mencabutnya dan menekan di sekitar luka"),
      ("Korban sadar dan kakinya terluka ringan.", "Menenangkan korban dan membersihkan luka dengan air bersih"),
      ("Korban muntah saat tidak sadar.", "Memiringkan korban agar jalan napasnya bebas")]


def first_aid(R, lv):
    sit, a = R.choice(FA)
    w = pick3(R, [x[1] for x in FA] + ["Memberi korban minum banyak", "Mengoleskan pasta gigi pada luka bakar", "Mengangkat korban ke mobil sendiri"], a)
    return item("%s Apa pertolongan pertama yang tepat?" % sit, a, w, "Panggil 112, jangan menambah cedera, dan berikan pertolongan sesuai keadaan korban sampai petugas datang.")


STEPS = ["Menyalakan lampu hazard dan memasang segitiga pengaman", "Memeriksa keadaan korban", "Menelepon 112 atau ambulans",
         "Memberi pertolongan pertama", "Melapor dan memberi keterangan kepada polisi"]


def step(R, lv):
    i = R.randrange(len(STEPS) - 1)
    a = STEPS[i + 1]
    w = [x for x in STEPS if x not in (a, STEPS[i])]
    R.shuffle(w)
    return item("Kamu melihat kecelakaan dan menepi. Langkah yang dianjurkan berikutnya setelah ‘%s’ adalah …" % STEPS[i].lower(), a, w[:3],
                "Urutan yang aman: amankan lokasi, periksa korban, panggil bantuan, beri pertolongan pertama, lalu lapor dan beri keterangan kepada polisi.")


PEOPLE = [("pengemudi", "wajib"), ("penumpang yang duduk di samping pengemudi", "wajib"), ("ibu hamil yang duduk di depan", "wajib"),
          ("penumpang dewasa di kursi belakang", "dianjurkan"), ("sopir taksi", "wajib"), ("instruktur yang duduk di samping peserta kursus", "wajib")]
TRIP = ["untuk perjalanan dekat di dalam kompleks", "di jalan tol", "di jalan kota yang macet", "untuk perjalanan jauh antarkota"]


def belt2(R, lv):
    who, k = R.choice(PEOPLE)
    trip = R.choice(TRIP)
    a = "Ya, wajib memakai sabuk keselamatan" if k == "wajib" else "Sangat dianjurkan memakai sabuk keselamatan"
    w = [x for x in ["Ya, wajib memakai sabuk keselamatan", "Sangat dianjurkan memakai sabuk keselamatan", "Tidak perlu karena perjalanannya dekat",
                     "Tidak perlu bila mobil punya kantong udara"] if x != a]
    return item("Apakah %s harus memakai sabuk keselamatan %s?" % (who, trip), a, w,
                "Pasal 106 ayat (6) UU 22/2009 mewajibkan pengemudi dan penumpang di sampingnya, di jalan mana pun dan sejauh apa pun. Kantong udara tidak menggantikan sabuk.")


def fall(R, lv):
    v = R.choice(list(range(25, 125, 5)))
    h = (v / 3.6) ** 2 / 19.6
    a = "Sekitar %s m" % dec(h, 0)
    w = wl(R, [h * 2, h / 2, v / 3.6, h + 10, v / 10], a, "Sekitar %s m")
    return item("Menabrak tembok pada %d km/jam kira-kira sama dengan jatuh dari ketinggian berapa? (gunakan h = v² ÷ 20, v dalam m/detik)" % v, a, w,
                "%d km/jam ≈ %s m per detik. h ≈ %s² ÷ 20 ≈ %s m. Itulah sebabnya sabuk keselamatan sangat penting." % (v, dec(v / 3.6), dec(v / 3.6), dec(h, 0)))


def cpr2(R, lv):
    rate = R.choice([100, 105, 110, 115, 120])
    mins = R.choice([1, 2, 3, 4, 5, 6])
    n = rate * mins
    a = "Sekitar %s tekanan" % "{:,}".format(n).replace(",", ".")
    w = ["Sekitar %s tekanan" % "{:,}".format(x).replace(",", ".") for x in (n // 2, n + rate, rate + mins * 10)]
    return item("Kamu memberi tekanan dada %d kali per menit selama %d menit (tanpa menghitung jeda napas). Berapa tekanan yang diberikan?" % (rate, mins), a, w,
                "%d × %d = %d. RJP dilakukan 100–120 tekanan per menit sampai petugas datang atau korban bernapas normal." % (rate, mins, n))


SCN = [("Ada mobil terbakar setelah tabrakan.", "113"), ("Ada korban luka parah yang perlu dibawa ke rumah sakit.", "118 atau 119"),
       ("Kamu ingin melaporkan kecelakaan kepada polisi.", "110"), ("Kamu tidak tahu harus menelepon siapa dalam keadaan darurat.", "112"),
       ("Ada pengemudi yang lari setelah menabrak orang.", "110"), ("Pohon tumbang menimpa mobil dan api mulai muncul.", "113")]


def scn(R, lv):
    sit, a = R.choice(SCN)
    w = [x for x in ["110", "112", "113", "118 atau 119"] if x != a]
    return item("%s Nomor mana yang paling tepat ditelepon?" % sit, a, w, "110 polisi, 113 pemadam kebakaran, 118 atau 119 ambulans, 112 untuk semua keadaan darurat.")


UNITS = [
    U("sim-dan-surat-kendaraan", 1, "SIM dan surat kendaraan: umur, golongan SIM, STNK, pelat nomor", "SIM dan surat kendaraan",
      "1000 soal latihan ujian teori SIM A tentang golongan SIM dan umur, masa berlaku SIM, SIM dan STNK, pelat nomor, perlengkapan wajib mobil, dan denda.",
      "SIM A: paling rendah 17 tahun", "Latihan golongan SIM dan umur paling rendah, masa berlaku 5 tahun, surat yang wajib dibawa, warna pelat nomor, dan perlengkapan wajib mobil.",
      "Surat Izin Mengemudi (Pasal 77–89), STNK, dan perlengkapan kendaraan (Pasal 57) UU 22 Tahun 2009",
      ["<b>SIM A, C, D</b> paling rendah 17 tahun, <b>SIM B I</b> 20 tahun, <b>SIM B II</b> 21 tahun. SIM berlaku <b>5 tahun</b>.",
       "Saat mengemudi bawalah <b>SIM dan STNK</b>. Tidak punya SIM: denda paling banyak Rp1.000.000. Tidak membawa STNK: Rp500.000.",
       "Perlengkapan wajib mobil: sabuk keselamatan, ban cadangan, <b>segitiga pengaman</b>, dongkrak, pembuka roda, dan P3K."],
      [("Dewi berumur 18 tahun. Bolehkah ia membuat SIM B I?", ["SIM B I paling rendah 20 tahun", "18 < 20"], "Belum boleh")],
      ["Mengira SIM berlaku seumur hidup.", "Hanya membawa KTP saat mengemudi.", "Mengira pelat kuning untuk mobil pribadi."],
      [("Apa beda SIM A dan SIM B I?", "SIM A untuk mobil dengan berat total paling banyak 3.500 kg. SIM B I untuk kendaraan yang lebih berat."),
       ("Berapa denda tilang yang benar-benar dibayar?", "UU menyebut denda paling banyak. Jumlah yang dibayar ditetapkan pengadilan dan bisa lebih kecil.")],
      dict(qa=LI_QA, tf=LI_TF, topic="SIM dan surat kendaraan", w_roman=3, w_count=2),
      [(16, ctx(sim_age, WHO)), (12, sim_use), (8, renew), (10, plate), (12, equip), (10, fine_maker(FINE1))]),
    U("alkohol-kantuk-dan-ponsel", 2, "Alkohol, kantuk, dan ponsel: konsentrasi, istirahat 4 jam, obat", "Alkohol, kantuk, dan ponsel",
      "1000 soal latihan ujian teori SIM A tentang mengemudi dengan konsentrasi, ponsel, kantuk dan microsleep, istirahat setelah 4 jam, alkohol, obat, dan denda.",
      "Mengemudi wajar dan penuh konsentrasi", "Latihan bahaya ponsel dan kantuk, menghitung jarak yang ditempuh tanpa melihat jalan, aturan istirahat, dan pengaruh alkohol serta obat.",
      "Konsentrasi mengemudi (Pasal 106), waktu kerja dan istirahat pengemudi (Pasal 90), dan sanksinya",
      ["Pasal 106 ayat (1): mengemudi dengan <b>wajar dan penuh konsentrasi</b>. Ponsel, kantuk, alkohol, obat, dan emosi mengganggu konsentrasi.",
       "Mengemudi sambil memakai ponsel diancam denda paling banyak <b>Rp750.000</b> (Pasal 283).",
       "Setelah <b>4 jam</b> mengemudi berturut-turut, istirahat paling singkat <b>setengah jam</b> (Pasal 90)."],
      [("Kamu melaju 72 km/jam dan melihat ponsel 3 detik. Berapa jauh mobil berjalan?", ["72 ÷ 3,6 = 20 m per detik", "3 × 20 = 60 m"], "Sekitar 60 m")],
      ["Mengira melihat ponsel sebentar tidak berbahaya.", "Minum kopi lalu terus mengemudi berjam-jam.", "Mengemudi setelah minum obat yang menyebabkan kantuk."],
      [("Apakah boleh memakai ponsel dengan alat bebas genggam?", "Pembicaraan tetap mengganggu konsentrasi. Lebih aman menepi dulu sebelum menelepon."),
       ("Apa itu microsleep?", "Tertidur beberapa detik tanpa disadari. Pada 80 km/jam, 3 detik sama dengan sekitar 67 m tanpa kendali.")],
      dict(qa=DR_QA, tf=DR_TF, topic="alkohol, kantuk, dan ponsel", w_roman=3, w_count=2),
      [(18, ctx(blind, WX)), (12, rest), (16, ctx(dist, GEN)), (8, fine_maker(FINE_D))]),
    U("cuaca-malam-dan-perawatan", 3, "Cuaca, malam, dan perawatan: lampu, kabut, banjir, ban, rem", "Cuaca, malam, dan perawatan",
      "1000 soal latihan ujian teori SIM A tentang lampu utama di malam hari, lampu jauh dan dekat, kabut, hujan, banjir, alur ban 1,6 mm, dan pemeriksaan mobil.",
      "Lampu dekat saat berpapasan", "Latihan memilih lampu, mengemudi di kabut dan hujan, melewati genangan, serta memeriksa ban, rem, oli, dan air radiator.",
      "Lampu kendaraan (Pasal 107), mengemudi dalam cuaca buruk, dan perawatan kendaraan",
      ["Lampu utama wajib menyala <b>pada malam hari</b> dan kondisi tertentu (Pasal 107). Saat berpapasan atau mengikuti mobil lain, pakai <b>lampu dekat</b>.",
       "Saat kabut atau hujan deras, kurangi kecepatan sampai mobil bisa berhenti dalam jarak pandang. Jangan melewati banjir yang dalam atau deras.",
       "Periksa mobil sebelum berangkat: <b>ban</b> (alur paling sedikit 1,6 mm, tekanan saat dingin), rem, oli, air radiator, lampu, dan wiper."],
      [("Jarak pandang 40 m. Jarak henti pada 60 km/jam sekitar 35 m. Apakah aman?", ["35 m < 40 m", "Mobil bisa berhenti sebelum batas pandang"], "Ya, tetapi kecepatan tidak boleh ditambah")],
      ["Membalas lampu jauh dengan lampu jauh.", "Memakai lampu jauh di kabut.", "Menambah kecepatan setelah melewati genangan tanpa mengeringkan rem."],
      [("Kapan memakai lampu hazard?", "Saat berhenti darurat. Lampu hazard bukan untuk berjalan di hujan atau kabut."),
       ("Bagaimana memeriksa alur ban?", "Lihat tanda TWI di alur ban. Bila permukaan ban sudah rata dengan tanda itu (sekitar 1,6 mm), ganti ban.")],
      dict(qa=WE_QA, tf=WE_TF, topic="cuaca, malam, dan perawatan", w_roman=3, w_count=2),
      [(14, check), (14, ctx(lights, GEN)), (12, ctx(visib, GEN)), (14, ctx(wet, GEN)), (10, tyre), (10, tread), (8, oil), (10, ctx(flood, WX))]),
    U("sabuk-keselamatan-anak-dan-kecelakaan", 4, "Sabuk keselamatan, anak, dan kecelakaan: P3K, RJP, nomor darurat", "Sabuk, anak, dan kecelakaan",
      "1000 soal latihan ujian teori SIM A tentang sabuk keselamatan, anak di mobil, kewajiban saat kecelakaan, nomor darurat 112, pertolongan pertama, dan RJP.",
      "Berhenti, tolong, laporkan", "Latihan siapa yang wajib memakai sabuk, posisi anak di mobil, langkah saat terjadi kecelakaan, nomor darurat, dan menghitung RJP 30:2.",
      "Sabuk keselamatan (Pasal 106), kewajiban saat kecelakaan (Pasal 231), dan pertolongan pertama",
      ["Pengemudi dan penumpang di sampingnya <b>wajib memakai sabuk keselamatan</b> (Pasal 106 ayat 6). Denda paling banyak Rp250.000.",
       "Saat kecelakaan: <b>berhenti, menolong korban, melapor</b> ke Kepolisian terdekat (Pasal 231). Lari dari kecelakaan diancam denda paling banyak Rp75.000.000.",
       "Nomor darurat: <b>112</b>; polisi 110, ambulans 118 atau 119, pemadam 113. RJP: 30 tekanan dada lalu 2 napas, 100–120 kali per menit."],
      [("Kamu sudah memberi 90 tekanan dada dengan pola 30:2. Berapa napas buatan yang sudah diberikan?", ["90 ÷ 30 = 3 putaran", "3 × 2 = 6"], "6 napas")],
      ["Memangku anak di kursi depan.", "Pergi setelah menyerempet karena korban tampak baik-baik saja.", "Mendudukkan korban yang leher atau punggungnya sakit."],
      [("Apakah penumpang belakang wajib memakai sabuk?", "UU mewajibkan pengemudi dan penumpang depan, tetapi sabuk melindungi semua penumpang. Pakailah sabuk di semua kursi."),
       ("Nomor apa yang ditelepon setelah kecelakaan?", "112 untuk semua keadaan darurat, atau 110 polisi dan 118/119 ambulans.")],
      dict(qa=SA_QA, tf=SA_TF, topic="sabuk keselamatan dan kecelakaan", w_roman=3, w_count=2),
      [(12, ctx(accident, GEN)), (10, ctx(accident, WX)), (6, number), (8, cpr), (4, belt), (14, ctx(kids, WHO)), (4, fine_s), (14, ctx(first_aid, GEN)), (8, ctx(first_aid, WX)), (10, ctx(step, GEN)), (16, ctx(belt2, GEN)), (10, fall), (10, cpr2), (10, ctx(scn, WX))]),
]
