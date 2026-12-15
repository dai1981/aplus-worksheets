# -*- coding: utf-8 -*-
"""Units of UTBK-SNBT and TKA for id_exam.py: U(slug, sec, dom, title, short, kb, ks, std, what, src).
src: [(kind, grade, slug)]  kind m = matematika (id_smp, grade int), s = IPA (id_sci, "kelas-9"),
b = Bahasa Indonesia (id_bin, "kelas-7"), e = Bahasa Inggris (en_id_kelas_N, grade int).
sec: TPS / Literasi (UTBK), TKA (wajib/pilihan)."""


def U(slug, sec, dom, title, short, kb, ks, std, what, src):
    return dict(slug=slug, sec=sec, dom=dom, title=title, short=short, kb=kb, ks=ks, std=std, what=what, src=src)


def m(g, *slugs):
    return [("m", g, s) for s in slugs]


def s(g, *slugs):
    return [("s", "kelas-%d" % g, x) for x in slugs]


def b(g, *slugs):
    return [("b", "kelas-%d" % g, x) for x in slugs]


def e(g, *slugs):
    return [("e", g, x) for x in slugs]


def x(w, *names):
    """soal buatan sendiri (id_exam_own), bobot w setara satu set sumber"""
    return [("x", w, n) for n in names]


def t(key):
    """teks pelajaran dari id_exam_own.TEXTS (dipakai sebagai isi halaman)"""
    return [("t", None, key)]


# ============================================================ UTBK: Pengetahuan Kuantitatif (TPS)
PK = [
    U("bilangan-dan-operasi", "TPS", "Bilangan", "Bilangan, Pangkat, dan Bentuk Akar", "Bilangan",
      "Hitung dengan sifat bilangan, bukan dengan menebak.",
      "Bilangan bulat dan rasional, urutan operasi, bilangan berpangkat, notasi ilmiah, dan bentuk akar.",
      "Menggunakan sifat bilangan bulat, rasional, berpangkat, dan bentuk akar untuk menghitung dan membandingkan nilai.",
      "operasi bilangan bulat dan pecahan, sifat pangkat, notasi ilmiah, menyederhanakan bentuk akar",
      m(7, "bilangan-bulat", "operasi-bilangan-bulat", "bilangan-rasional", "operasi-bilangan-rasional")
      + m(8, "bilangan-berpangkat", "notasi-ilmiah") + m(9, "bentuk-akar")),
    U("aljabar-dan-persamaan", "TPS", "Aljabar", "Aljabar, Persamaan, dan Pertidaksamaan", "Aljabar",
      "Lakukan operasi yang sama di kedua ruas.",
      "Bentuk aljabar, faktorisasi, persamaan dan pertidaksamaan linear, sistem persamaan linear, dan persamaan kuadrat.",
      "Menyederhanakan bentuk aljabar dan menyelesaikan persamaan, pertidaksamaan, serta sistem persamaan.",
      "operasi bentuk aljabar, faktorisasi, persamaan linear, SPLDV, pertidaksamaan, persamaan kuadrat",
      m(7, "bentuk-aljabar", "persamaan-linear-satu-variabel", "pertidaksamaan-linear-satu-variabel")
      + m(8, "faktorisasi-bentuk-aljabar", "sistem-persamaan-linear-dua-variabel") + m(9, "persamaan-kuadrat")),
    U("fungsi-dan-grafik", "TPS", "Aljabar", "Relasi, Fungsi, dan Grafik", "Fungsi dan grafik",
      "Gradien = perubahan y dibagi perubahan x.",
      "Relasi dan fungsi, persamaan garis lurus, gradien, fungsi kuadrat, titik puncak, dan membaca grafik.",
      "Menyatakan fungsi dengan tabel, rumus, dan grafik; menentukan gradien, titik potong, dan titik puncak.",
      "nilai fungsi, gradien dan persamaan garis, fungsi kuadrat, sumbu simetri dan titik puncak",
      m(8, "relasi-dan-fungsi", "persamaan-garis-lurus") + m(9, "fungsi-kuadrat") + m(10, "persamaan-dan-fungsi-kuadrat")),
    U("perbandingan-dan-aritmetika-sosial", "TPS", "Bilangan", "Perbandingan, Persen, dan Aritmetika Sosial", "Perbandingan",
      "Tulis dulu perbandingannya, lalu kalikan silang.",
      "Rasio, perbandingan senilai dan berbalik nilai, persen, untung-rugi, diskon, pajak, dan bunga tunggal.",
      "Menyelesaikan masalah perbandingan, persentase, dan aritmetika sosial dalam kehidupan sehari-hari.",
      "rasio, perbandingan senilai dan berbalik nilai, skala, persen, untung, rugi, diskon, bunga tunggal",
      m(7, "rasio-dan-proporsi", "aritmetika-sosial")),
    U("geometri-dan-pengukuran", "TPS", "Geometri", "Garis, Sudut, Bangun Datar, dan Kesebangunan", "Geometri",
      "Cari dulu sudut atau sisi yang sudah diketahui.",
      "Sudut dan garis sejajar, segitiga dan segi empat, teorema Pythagoras, lingkaran, kesebangunan, dan kekongruenan.",
      "Menggunakan sifat sudut, bangun datar, teorema Pythagoras, lingkaran, dan kesebangunan untuk menghitung ukuran.",
      "pasangan sudut, keliling dan luas, Pythagoras, keliling dan luas lingkaran, sudut pusat, segitiga sebangun",
      m(7, "garis-dan-sudut", "segitiga-dan-segi-empat") + m(8, "teorema-pythagoras", "lingkaran")
      + m(9, "kesebangunan", "kekongruenan", "sudut-pusat-dan-sudut-keliling")),
    U("data-dan-peluang", "TPS", "Data dan Peluang", "Data, Statistika, dan Peluang Dasar", "Data dan peluang",
      "Urutkan data dulu sebelum mencari median.",
      "Membaca diagram, rata-rata, median, modus, jangkauan, kuartil, serta peluang empirik dan teoretik.",
      "Membaca dan menafsirkan data, menghitung ukuran pemusatan dan penyebaran, serta menentukan peluang sederhana.",
      "diagram batang dan lingkaran, mean, median, modus, kuartil, jangkauan, peluang empirik dan teoretik",
      m(7, "penyajian-data", "peluang") + m(8, "statistika", "peluang-empirik-dan-teoretik") + m(9, "ukuran-penyebaran-data")),
]

# ============================================================ UTBK: Penalaran Matematika (Literasi)
PM = [
    U("pola-barisan-dan-deret", "Literasi", "Bilangan", "Pola Bilangan, Barisan, dan Deret", "Pola dan barisan",
      "Cari beda atau rasio antarsuku yang berurutan.",
      "Pola bilangan, barisan dan deret aritmetika, barisan dan deret geometri, serta penerapannya dalam masalah nyata.",
      "Menemukan pola, menentukan suku ke-n dan jumlah n suku, serta memakainya dalam masalah kontekstual.",
      "pola gambar dan bilangan, suku ke-n, jumlah n suku, deret geometri tak hingga, masalah kontekstual",
      m(9, "pola-bilangan-dan-barisan") + m(10, "barisan-dan-deret")),
    U("pertumbuhan-bunga-dan-eksponen", "Literasi", "Bilangan", "Eksponen, Logaritma, Bunga, dan Pertumbuhan", "Pertumbuhan",
      "Pertumbuhan per periode berarti dikali, bukan ditambah.",
      "Sifat eksponen dan logaritma, bunga majemuk, pertumbuhan dan peluruhan, serta waktu penggandaan.",
      "Memodelkan bunga majemuk, pertumbuhan, dan peluruhan dengan fungsi eksponen serta menyelesaikannya dengan logaritma.",
      "sifat eksponen, sifat logaritma, bunga majemuk, pertumbuhan penduduk, peluruhan, waktu penggandaan",
      m(10, "bunga-majemuk-pertumbuhan-dan-peluruhan", "eksponen", "logaritma")),
    U("bangun-ruang-dan-pengukuran", "Literasi", "Geometri", "Bangun Ruang: Luas Permukaan, Volume, dan Jarak", "Bangun ruang",
      "Gambar jaring-jaring atau penampangnya dulu.",
      "Luas permukaan dan volume kubus, balok, prisma, limas, tabung, kerucut, dan bola, serta jarak dalam ruang.",
      "Menghitung luas permukaan dan volume bangun ruang serta jarak titik, garis, dan bidang dalam masalah nyata.",
      "kubus dan balok, prisma dan limas, tabung, kerucut, bola, jarak titik ke garis dan bidang",
      m(7, "luas-permukaan-dan-volume-kubus-dan-balok") + m(8, "prisma-dan-limas") + m(9, "tabung-kerucut-dan-bola") + m(12, "dimensi-tiga")),
    U("statistika-dan-interpretasi-data", "Literasi", "Data dan Peluang", "Statistika, Data Berkelompok, dan Regresi", "Statistika",
      "Baca dulu judul, satuan, dan skala data.",
      "Data berkelompok, histogram, ukuran pemusatan dan letak, ragam, simpangan baku, korelasi, dan regresi linear.",
      "Menafsirkan data berkelompok, menghitung ukuran pemusatan dan penyebaran, serta membaca hubungan dua variabel.",
      "tabel frekuensi, histogram, median dan kuartil data berkelompok, ragam, simpangan baku, korelasi, regresi",
      m(10, "statistika-data-berkelompok") + m(11, "ragam-dan-simpangan-baku", "korelasi-dan-regresi-linear")),
    U("peluang-dan-kaidah-pencacahan", "Literasi", "Data dan Peluang", "Kaidah Pencacahan dan Peluang", "Peluang",
      "Hitung dulu banyak hasil yang mungkin.",
      "Aturan perkalian, permutasi, kombinasi, peluang kejadian majemuk, saling lepas, saling bebas, dan bersyarat.",
      "Menghitung banyak susunan dengan kaidah pencacahan serta menentukan peluang kejadian majemuk dan bersyarat.",
      "aturan perkalian, permutasi, kombinasi, kejadian saling lepas dan saling bebas, peluang bersyarat",
      m(9, "peluang-kejadian-majemuk") + m(10, "peluang-kejadian-saling-lepas-dan-saling-bebas") + m(11, "peluang-bersyarat")
      + m(12, "kaidah-pencacahan", "permutasi-dan-kombinasi")),
    U("model-linear-dan-optimasi", "Literasi", "Aljabar", "Sistem Persamaan Linear dan Program Linear", "Model linear",
      "Ubah cerita menjadi persamaan dengan variabel yang jelas.",
      "Sistem persamaan linear tiga variabel, sistem pertidaksamaan linear dua variabel, daerah penyelesaian, dan nilai optimum.",
      "Memodelkan masalah nyata dengan sistem persamaan dan pertidaksamaan linear serta menentukan nilai optimum.",
      "SPLTV, eliminasi dan substitusi, daerah penyelesaian, titik pojok, nilai maksimum dan minimum",
      m(10, "sistem-persamaan-linear-tiga-variabel", "sistem-pertidaksamaan-linear-dua-variabel")),
    U("transformasi-dan-trigonometri", "Literasi", "Geometri", "Transformasi Geometri dan Trigonometri", "Transformasi dan trigonometri",
      "Tentukan dulu sisi depan, samping, dan miring.",
      "Translasi, refleksi, rotasi, dilatasi, perbandingan trigonometri, aturan sinus dan kosinus, serta luas segitiga.",
      "Menentukan bayangan hasil transformasi dan memakai trigonometri untuk menghitung panjang, sudut, dan luas.",
      "translasi, refleksi, rotasi, dilatasi, sin cos tan, sudut istimewa, aturan sinus, aturan kosinus",
      m(8, "transformasi-geometri") + m(9, "dilatasi") + m(10, "perbandingan-trigonometri", "aturan-sinus-kosinus-dan-luas-segitiga")),
]

# ============================================================ UTBK: Pemahaman Bacaan dan Menulis (TPS)
PBM = [
    U("ejaan-dan-pilihan-kata", "TPS", "Kebahasaan", "Ejaan, Tanda Baca, Kata Baku, dan Imbuhan", "Ejaan dan kata",
      "Cocokkan setiap kata dengan kaidah EYD dan KBBI.",
      "Kata baku, penulisan di dan ke, huruf kapital, tanda baca, kata serapan, dan imbuhan.",
      "Menyunting tulisan sesuai kaidah ejaan, tanda baca, kata baku, kata serapan, dan pembentukan kata berimbuhan.",
      "kata baku, di sebagai awalan atau kata depan, huruf kapital, tanda baca, kata serapan, imbuhan pe-an dan ke-an",
      b(4, "kata-baku", "penulisan-di-dan-ke", "pemakaian-huruf-kapital") + b(7, "ejaan-dan-tanda-baca")
      + b(9, "kata-serapan") + b(6, "imbuhan-pe-an-dan-ke-an") + b(12, "kata-baku-dan-penyuntingan")),
    U("kalimat-efektif-dan-paragraf", "TPS", "Kebahasaan", "Kalimat, Kata Hubung, dan Paragraf", "Kalimat dan paragraf",
      "Cari subjek dan predikat dulu, lalu periksa hubungannya.",
      "Unsur kalimat, kata hubung, kalimat majemuk, kalimat langsung dan tidak langsung, ide pokok, fakta dan opini.",
      "Menyusun kalimat yang efektif, memilih kata hubung yang tepat, dan menemukan ide pokok serta fakta dalam paragraf.",
      "subjek, predikat, objek, keterangan, konjungsi, kalimat majemuk, kalimat langsung, ide pokok, fakta dan opini",
      b(5, "subjek-predikat-objek-dan-keterangan", "kata-hubung") + b(8, "kalimat-majemuk")
      + b(6, "kalimat-langsung-dan-tidak-langsung", "fakta-dan-opini") + b(4, "ide-pokok-dan-kalimat-utama") + b(11, "kalimat-efektif") + b(12, "penalaran-dalam-paragraf")),
]

# ============================================================ UTBK: Literasi dalam Bahasa Indonesia
LBI = [
    U("teks-informasi-dan-argumentasi", "Literasi", "Membaca", "Teks Informasi, Eksposisi, dan Argumentasi", "Teks informasi",
      "Temukan tujuan teks dan bagian strukturnya.",
      "Teks deskripsi, prosedur, eksplanasi, berita, eksposisi, ulasan, laporan, tanggapan, diskusi, iklan, dan wawancara.",
      "Memahami isi, struktur, dan kaidah kebahasaan teks informasi dan argumentasi serta menilai gagasan di dalamnya.",
      "struktur dan ciri teks, unsur berita 5W+1H, tesis dan argumen, ulasan, laporan percobaan, teks diskusi",
      b(10, "teks-laporan-hasil-observasi") + b(11, "teks-eksplanasi", "karya-ilmiah", "proposal-kegiatan", "teks-resensi")
      + b(7, "teks-deskripsi", "teks-prosedur") + b(5, "teks-eksplanasi", "wawancara") + b(8, "teks-berita", "teks-eksposisi", "teks-ulasan")
      + b(9, "teks-laporan-percobaan", "teks-tanggapan", "teks-diskusi") + b(6, "iklan-dan-teks-persuasi")),
    U("teks-sastra-dan-majas", "Literasi", "Membaca", "Teks Sastra: Cerpen, Puisi, Pantun, dan Majas", "Teks sastra",
      "Tafsirkan makna dari kata dan peristiwa dalam teks.",
      "Cerpen dan unsur intrinsik, teks narasi dan fantasi, puisi, puisi rakyat, pantun, majas, dan pidato persuasif.",
      "Memahami unsur, makna, dan gaya bahasa karya sastra serta teks persuasif.",
      "tema, tokoh, alur, latar, amanat, rima dan bait, pantun dan syair, majas, pidato persuasif",
      b(9, "cerpen-dan-unsur-intrinsik") + b(10, "majas-dan-puisi", "teks-anekdot", "teks-biografi") + b(11, "teks-drama")
      + b(7, "teks-narasi-dan-cerita-fantasi", "puisi-rakyat") + b(6, "puisi") + b(4, "pantun") + b(5, "majas") + b(8, "pidato-persuasif")),
    U("teks-argumentasi-dan-penalaran", "Literasi", "Membaca", "Teks Argumentasi, Editorial, dan Penalaran", "Teks argumentasi",
      "Pisahkan klaim, alasan, dan bukti.",
      "Editorial, eksposisi, diskusi, debat, negosiasi, ceramah, kritik dan esai, fakta dan opini, serta pola penalaran paragraf.",
      "Menilai gagasan dan argumen dalam teks, membedakan fakta dan opini, serta mengenali pola penalaran deduktif dan induktif.",
      "struktur editorial, argumen kuat dan lemah, kesalahan berpikir, fakta dan opini, penalaran deduktif dan induktif, kritik dan esai",
      b(12, "teks-editorial", "penalaran-dalam-paragraf", "kritik-dan-esai") + b(10, "debat", "teks-negosiasi") + b(11, "teks-ceramah")
      + b(8, "teks-eksposisi") + b(9, "teks-diskusi") + b(6, "fakta-dan-opini")),
    U("sastra-lama-dan-sejarah-sastra", "Literasi", "Sastra", "Sastra Lama, Novel Sejarah, dan Angkatan Sastra", "Sastra Indonesia",
      "Kenali ciri zaman dari bahasa dan temanya.",
      "Hikayat dan kata arkais, pantun, syair, gurindam, novel sejarah, angkatan sastra Indonesia, dan teks drama.",
      "Memahami ciri, nilai, dan konteks sejarah karya sastra Indonesia dari sastra lama sampai sastra modern.",
      "ciri hikayat, kata arkais, nilai dalam hikayat, pantun dan syair, novel sejarah, angkatan sastra, pengarang dan karyanya",
      b(10, "hikayat") + b(12, "novel-sejarah", "angkatan-sastra-indonesia") + b(7, "puisi-rakyat") + b(11, "teks-drama") + b(4, "pantun")),
]

# ============================================================ UTBK: Literasi dalam Bahasa Inggris
LBE = [
    U("reading-comprehension", "Literasi", "Reading", "Reading Comprehension", "Reading comprehension",
      "Cari jawaban di teks, bukan dari pengetahuan sendiri.",
      "Main idea, detail, inference, referensi, dan tujuan penulis dalam teks deskriptif, naratif, informatif, dan argumentatif.",
      "Memahami ide pokok, informasi rinci, makna tersirat, dan tujuan penulis dalam teks bahasa Inggris.",
      "main idea, detail, inference, tujuan penulis, teks naratif, informatif, dan argumentatif",
      e(7, "reading-comprehension") + e(8, "reading-holidays-and-free-time") + e(9, "reading-stories-and-articles")
      + e(10, "reading-articles-and-stories", "reading-informative-texts") + e(11, "reading-argumentative-texts") + e(12, "reading-complex-texts")),
    U("vocabulary-in-context", "Literasi", "Vocabulary", "Vocabulary in Context", "Vocabulary",
      "Tebak makna kata dari kalimat di sekitarnya.",
      "Kosakata tema lingkungan, kerja, teknologi, ekonomi, dan globalisasi, kata yang mirip, serta pembentukan kata.",
      "Memahami makna kata dalam konteks, memilih kata yang tepat, dan membentuk kata dengan imbuhan bahasa Inggris.",
      "kosakata tematik, sinonim dan antonim, confusing words, word formation, collocation",
      e(9, "vocabulary-travel-health-and-feelings", "vocabulary-media-and-jobs") + e(10, "vocabulary-environment-and-nature", "vocabulary-work-and-society", "confusing-words", "word-formation")
      + e(11, "vocabulary-science-technology-and-society", "vocabulary-globalisation-and-migration") + e(12, "vocabulary-economy-and-work", "vocabulary-for-the-exam")),
    U("linking-words-style-and-dialogues", "Literasi", "Writing", "Linking Words, Style, and Dialogues", "Linking words and style",
      "Tentukan hubungan dua gagasan sebelum memilih penghubung.",
      "Linking words, kohesi paragraf, gaya formal dan informal, email formal, struktur kalimat, dan ungkapan dalam dialog.",
      "Memilih penghubung yang tepat, menjaga kohesi teks, dan menyesuaikan gaya bahasa dengan tujuan dan pembaca.",
      "linking words, however dan therefore, formal dan informal, email formal, struktur kalimat",
      e(10, "linking-words", "formal-letters-and-emails", "mediation-what-would-you-say") + e(11, "linking-words-in-essays", "formal-and-informal-english")
      + e(12, "sentence-structure-and-style", "formal-letters-and-argument", "writing-for-the-exam") + e(8, "dialogues-shopping-cafe-and-travel") + e(9, "dialogues-directions-phone-and-invitations")),
    U("grammar-in-context", "Literasi", "Grammar", "Grammar in Context", "Grammar in context",
      "Lihat keterangan waktu untuk memilih tense.",
      "Tenses, conditional, kalimat pasif, reported speech, dan kesalahan tata bahasa yang sering muncul.",
      "Menggunakan tata bahasa yang tepat dalam konteks dan mengenali kalimat yang salah secara gramatikal.",
      "tenses, conditional, passive voice, reported speech, kesalahan umum",
      e(11, "review-of-tenses", "common-mistakes", "conditionals-review") + e(12, "tenses-and-conditionals-for-the-exam", "reported-speech-and-passive-for-the-exam", "mistakes-to-avoid-in-the-exam")),
]

# ============================================================ TKA: Matematika (wajib)
TM = [
    U("eksponen-logaritma-dan-bentuk-akar", "TKA", "Bilangan", "Eksponen, Logaritma, dan Bentuk Akar", "Eksponen dan logaritma",
      "ᵃlog b = c berarti aᶜ = b.",
      "Sifat-sifat eksponen, bentuk akar dan merasionalkan penyebut, sifat-sifat logaritma, serta persamaan sederhana.",
      "Menggunakan sifat eksponen, bentuk akar, dan logaritma untuk menyederhanakan bentuk dan menyelesaikan persamaan.",
      "sifat eksponen, pangkat pecahan, merasionalkan penyebut, sifat logaritma, persamaan eksponen",
      m(9, "bentuk-akar") + m(10, "eksponen", "logaritma")),
    U("fungsi-dan-persamaan-kuadrat", "TKA", "Aljabar dan Fungsi", "Fungsi, Fungsi Kuadrat, Komposisi, dan Invers", "Fungsi",
      "Pada (f ∘ g)(x), kerjakan g dulu, lalu f.",
      "Persamaan kuadrat, diskriminan, fungsi kuadrat dan grafiknya, fungsi komposisi, dan fungsi invers.",
      "Menganalisis persamaan dan fungsi kuadrat serta menentukan fungsi komposisi dan fungsi invers.",
      "akar persamaan kuadrat, diskriminan, titik puncak, fungsi komposisi, fungsi invers",
      m(10, "persamaan-dan-fungsi-kuadrat") + m(11, "komposisi-fungsi-dan-fungsi-invers")),
    U("sistem-persamaan-dan-pertidaksamaan", "TKA", "Aljabar dan Fungsi", "Sistem Persamaan dan Pertidaksamaan Linear", "Sistem persamaan",
      "Eliminasi satu variabel, lalu substitusi.",
      "SPLDV, SPLTV, sistem pertidaksamaan linear dua variabel, daerah penyelesaian, dan nilai optimum.",
      "Menyelesaikan sistem persamaan dan pertidaksamaan linear serta masalah nyata yang memuatnya.",
      "eliminasi, substitusi, SPLTV, daerah penyelesaian, nilai optimum fungsi objektif",
      m(8, "sistem-persamaan-linear-dua-variabel") + m(10, "sistem-persamaan-linear-tiga-variabel", "sistem-pertidaksamaan-linear-dua-variabel")),
    U("barisan-deret-dan-keuangan", "TKA", "Bilangan", "Barisan, Deret, Bunga, dan Pertumbuhan", "Barisan dan deret",
      "Aritmetika: tambah beda. Geometri: kali rasio.",
      "Barisan dan deret aritmetika dan geometri, deret tak hingga, bunga majemuk, pertumbuhan, dan peluruhan.",
      "Menentukan suku dan jumlah barisan serta deret dan memakainya untuk bunga majemuk, pertumbuhan, dan peluruhan.",
      "suku ke-n, jumlah n suku, deret tak hingga, bunga majemuk, pertumbuhan, peluruhan",
      m(10, "barisan-dan-deret", "bunga-majemuk-pertumbuhan-dan-peluruhan")),
    U("trigonometri", "TKA", "Geometri dan Pengukuran", "Trigonometri: Perbandingan, Aturan, dan Fungsi", "Trigonometri",
      "Tentukan kuadran dulu untuk tanda sin, cos, tan.",
      "Perbandingan trigonometri, sudut istimewa, aturan sinus dan kosinus, luas segitiga, serta grafik fungsi trigonometri.",
      "Menggunakan perbandingan, aturan, dan fungsi trigonometri untuk menghitung panjang, sudut, luas, dan nilai fungsi.",
      "sin cos tan, sudut istimewa, sudut berelasi, aturan sinus dan kosinus, grafik fungsi trigonometri",
      m(10, "perbandingan-trigonometri", "aturan-sinus-kosinus-dan-luas-segitiga") + m(11, "fungsi-trigonometri")),
    U("statistika-dan-peluang", "TKA", "Data dan Peluang", "Statistika dan Peluang", "Statistika dan peluang",
      "Peluang = banyak kejadian ÷ banyak ruang sampel.",
      "Data berkelompok, ragam dan simpangan baku, kaidah pencacahan, serta peluang kejadian saling lepas dan saling bebas.",
      "Menghitung ukuran statistik data berkelompok dan menentukan peluang dengan kaidah pencacahan.",
      "data berkelompok, simpangan baku, aturan perkalian, kejadian saling lepas dan saling bebas",
      m(10, "statistika-data-berkelompok", "peluang-kejadian-saling-lepas-dan-saling-bebas") + m(11, "ragam-dan-simpangan-baku") + m(12, "kaidah-pencacahan")),
    U("geometri-dan-transformasi", "TKA", "Geometri dan Pengukuran", "Lingkaran, Transformasi, dan Dimensi Tiga", "Geometri",
      "Tentukan pusat dan jari-jari dari persamaannya.",
      "Persamaan lingkaran, garis singgung, transformasi geometri dan komposisinya, serta jarak dalam ruang.",
      "Menentukan persamaan lingkaran, bayangan hasil transformasi, dan jarak titik, garis, dan bidang dalam ruang.",
      "pusat dan jari-jari, garis singgung, translasi, refleksi, rotasi, dilatasi, komposisi, jarak dalam ruang",
      m(11, "persamaan-lingkaran") + m(12, "transformasi-geometri-dan-komposisinya", "dimensi-tiga")),
]

# ============================================================ TKA: Matematika Tingkat Lanjut (pilihan)
TML = [
    U("polinomial", "TKA", "Aljabar dan Fungsi", "Polinomial dan Teorema Sisa", "Polinomial",
      "Sisa pembagian P(x) oleh (x − a) adalah P(a).",
      "Nilai polinomial, operasi polinomial, pembagian bersusun dan Horner, teorema sisa, teorema faktor, dan akar.",
      "Melakukan operasi dan pembagian polinomial serta memakai teorema sisa dan teorema faktor.",
      "nilai polinomial, metode Horner, teorema sisa, teorema faktor, akar-akar polinomial",
      m(11, "polinomial")),
    U("matriks-dan-vektor", "TKA", "Aljabar dan Fungsi", "Matriks dan Vektor", "Matriks dan vektor",
      "Perkalian matriks: baris kali kolom.",
      "Operasi matriks, determinan, invers, persamaan matriks, operasi vektor, panjang vektor, dan hasil kali skalar.",
      "Melakukan operasi matriks dan vektor serta memakai determinan dan invers untuk menyelesaikan persamaan.",
      "penjumlahan dan perkalian matriks, determinan, invers, vektor, panjang vektor, hasil kali skalar",
      m(11, "matriks") + m(10, "vektor")),
    U("bilangan-kompleks", "TKA", "Bilangan", "Bilangan Kompleks", "Bilangan kompleks",
      "i² = −1; kumpulkan bagian real dan imajiner.",
      "Bentuk a + bi, operasi bilangan kompleks, konjugat, modulus, argumen, dan akar persamaan kuadrat kompleks.",
      "Melakukan operasi bilangan kompleks dan menentukan konjugat, modulus, dan argumennya.",
      "bagian real dan imajiner, operasi, konjugat, modulus, bentuk polar, akar kompleks",
      m(11, "bilangan-kompleks")),
    U("limit-fungsi", "TKA", "Kalkulus", "Limit Fungsi Aljabar", "Limit",
      "Bentuk 0/0: faktorkan atau kalikan sekawan dulu.",
      "Limit dengan substitusi, faktorisasi, perkalian sekawan, limit tak hingga, dan kekontinuan fungsi.",
      "Menentukan nilai limit fungsi aljabar dengan berbagai cara dan memahami makna kekontinuan.",
      "substitusi langsung, bentuk 0/0, faktorisasi, sekawan, limit tak hingga",
      m(12, "limit-fungsi-aljabar")),
    U("turunan-dan-aplikasinya", "TKA", "Kalkulus", "Turunan dan Aplikasinya", "Turunan",
      "Turunan xⁿ adalah n·xⁿ⁻¹.",
      "Aturan turunan, turunan hasil kali dan hasil bagi, aturan rantai, gradien garis singgung, nilai stasioner, dan optimasi.",
      "Menentukan turunan fungsi aljabar dan memakainya untuk garis singgung, fungsi naik-turun, dan nilai optimum.",
      "aturan pangkat, aturan rantai, garis singgung, fungsi naik dan turun, titik stasioner, maksimum dan minimum",
      m(12, "turunan-fungsi-aljabar", "aplikasi-turunan")),
    U("integral", "TKA", "Kalkulus", "Integral Tak Tentu, Integral Tentu, dan Luas", "Integral",
      "Integral xⁿ adalah xⁿ⁺¹ ÷ (n + 1) + C.",
      "Integral tak tentu, integral substitusi, integral tentu, sifat-sifatnya, dan luas daerah di antara kurva.",
      "Menentukan integral tak tentu dan tentu serta memakainya untuk menghitung luas daerah.",
      "aturan integral, konstanta C, substitusi, integral tentu, luas di bawah kurva dan di antara dua kurva",
      m(12, "integral-tak-tentu", "integral-tentu-dan-luas-daerah")),
]

# ============================================================ TKA: Bahasa Indonesia (wajib)
TBI = [
    U("kebahasaan-dan-penyuntingan", "TKA", "Kebahasaan", "Kebahasaan: Ejaan, Kata, dan Kalimat", "Kebahasaan",
      "Sunting kalimat satu per satu: ejaan, kata, lalu struktur.",
      "Kata baku, huruf kapital, tanda baca, kata serapan, imbuhan, unsur kalimat, kata hubung, dan kalimat majemuk.",
      "Menyunting teks sesuai kaidah ejaan, pembentukan kata, dan struktur kalimat bahasa Indonesia.",
      "kata baku, huruf kapital, tanda baca, kata serapan, imbuhan, unsur kalimat, kalimat majemuk",
      b(4, "kata-baku", "pemakaian-huruf-kapital", "penulisan-di-dan-ke") + b(9, "kata-serapan") + b(7, "ejaan-dan-tanda-baca")
      + b(6, "imbuhan-pe-an-dan-ke-an", "kalimat-langsung-dan-tidak-langsung") + b(5, "subjek-predikat-objek-dan-keterangan", "kata-hubung") + b(8, "kalimat-majemuk")
      + b(11, "kalimat-efektif") + b(12, "kata-baku-dan-penyuntingan")),
    U("memahami-teks", "TKA", "Membaca", "Memahami Teks Informasi dan Sastra", "Memahami teks",
      "Tentukan jenis teks, lalu cari gagasan utamanya.",
      "Ide pokok, fakta dan opini, teks berita, eksposisi, ulasan, diskusi, tanggapan, cerpen, puisi, dan majas.",
      "Memahami gagasan, struktur, dan unsur kebahasaan teks informasi maupun teks sastra.",
      "ide pokok, fakta dan opini, struktur teks, unsur intrinsik cerpen, puisi, majas",
      b(4, "ide-pokok-dan-kalimat-utama") + b(6, "fakta-dan-opini", "puisi") + b(8, "teks-berita", "teks-eksposisi", "teks-ulasan")
      + b(9, "teks-diskusi", "teks-tanggapan", "cerpen-dan-unsur-intrinsik") + b(5, "majas", "teks-eksplanasi")
      + b(10, "teks-laporan-hasil-observasi", "majas-dan-puisi") + b(11, "teks-eksplanasi")),
    U("teks-fungsional-dan-argumentatif", "TKA", "Membaca", "Teks Fungsional dan Argumentatif", "Teks fungsional",
      "Kenali tujuan teks dari bagian-bagiannya.",
      "Surat lamaran, proposal, negosiasi, debat, editorial, ceramah, dan iklan, beserta struktur dan kebahasaannya.",
      "Memahami tujuan, struktur, dan kebahasaan teks fungsional dan argumentatif yang dipakai dalam kehidupan sehari-hari.",
      "surat lamaran, proposal, negosiasi, debat, editorial, ceramah, iklan, pidato",
      b(12, "surat-lamaran-pekerjaan", "teks-editorial") + b(11, "proposal-kegiatan", "teks-ceramah") + b(10, "teks-negosiasi", "debat")
      + b(6, "iklan-dan-teks-persuasi") + b(8, "pidato-persuasif")),
    U("teks-sastra", "TKA", "Sastra", "Teks Sastra: Cerpen, Puisi, Hikayat, dan Drama", "Teks sastra",
      "Hubungkan unsur cerita dengan amanatnya.",
      "Unsur intrinsik cerpen, puisi dan majas, anekdot, hikayat, biografi, drama, dan novel sejarah.",
      "Memahami unsur, nilai, dan gaya bahasa karya sastra Indonesia, baik lama maupun modern.",
      "tema, tokoh, alur, latar, amanat, majas, hikayat dan kata arkais, anekdot, biografi, drama, novel sejarah",
      b(9, "cerpen-dan-unsur-intrinsik") + b(10, "hikayat", "teks-anekdot", "teks-biografi", "majas-dan-puisi") + b(11, "teks-drama") + b(12, "novel-sejarah")
      + b(7, "puisi-rakyat")),
]

# ============================================================ TKA: Bahasa Inggris (wajib)
TBE = [
    U("tenses", "TKA", "Grammar", "Tenses: Present, Past, Perfect, and Future", "Tenses",
      "Keterangan waktu menunjukkan tense yang tepat.",
      "Present perfect, since dan for, past continuous, present perfect continuous, past perfect, dan future perfect.",
      "Memilih dan membentuk tense yang tepat sesuai waktu dan urutan kejadian.",
      "present perfect, since dan for, past continuous, past perfect, future perfect",
      e(9, "present-perfect", "present-perfect-since-and-for", "present-perfect-or-past-simple", "past-continuous")
      + e(10, "present-perfect-continuous", "past-perfect") + e(11, "future-perfect-and-future-continuous")),
    U("conditionals-and-wishes", "TKA", "Grammar", "Conditionals, Wishes, and Unreal Past", "Conditionals",
      "Type 2 dan 3 membicarakan hal yang tidak nyata.",
      "Conditional type 1, 2, 3, mixed conditional, I wish dan if only, it’s time, dan would rather.",
      "Menggunakan kalimat pengandaian dan bentuk unreal past dengan tepat.",
      "conditional type 1, 2, 3, mixed conditional, I wish, if only, it’s time, would rather",
      e(9, "first-conditional") + e(10, "second-conditional", "third-conditional") + e(11, "conditionals-review", "mixed-conditionals", "i-wish-and-if-only", "its-time-id-rather-and-had-better")),
    U("passive-and-reported-speech", "TKA", "Grammar", "Passive Voice and Reported Speech", "Passive and reported speech",
      "Kalimat pasif: be + verb 3.",
      "Kalimat pasif dalam semua tense, reported speech, pertanyaan dan perintah tidak langsung, serta reporting verbs.",
      "Mengubah kalimat aktif ke pasif dan kalimat langsung ke tidak langsung dengan tepat.",
      "passive voice, passive dengan modal, reported speech, reported questions, reporting verbs",
      e(9, "the-passive") + e(10, "the-passive-in-all-tenses", "reported-speech", "reported-questions-and-commands")
      + e(11, "reporting-verbs") + e(12, "passive-with-reporting-verbs")),
    U("clauses-and-verb-forms", "TKA", "Grammar", "Clauses, Modals, and Verb Forms", "Clauses and verb forms",
      "Who untuk orang, which untuk benda.",
      "Relative clause, participle, gerund dan infinitive, modal verbs, modal perfect, question tags, inversion, dan cleft sentence.",
      "Menggunakan klausa, bentuk kata kerja, dan modal dengan tepat dalam kalimat.",
      "relative clause, participle, gerund dan to infinitive, modal, modal perfect, question tags, inversion",
      e(9, "relative-clauses", "modal-verbs") + e(10, "participles-and-relative-clauses", "gerunds-and-infinitives", "question-tags")
      + e(11, "modal-perfects") + e(12, "inversion", "cleft-sentences")),
    U("vocabulary-and-dialogues", "TKA", "Vocabulary", "Vocabulary, Phrasal Verbs, and Dialogues", "Vocabulary and dialogues",
      "Pilih ungkapan yang cocok dengan situasi.",
      "Phrasal verbs, collocation, kosakata tematik, serta ungkapan dalam percakapan sehari-hari.",
      "Memahami dan memakai kosakata, phrasal verbs, dan ungkapan percakapan sesuai konteks.",
      "phrasal verbs, collocation, kosakata tematik, ungkapan di toko, perjalanan, telepon, dan undangan",
      e(10, "phrasal-verbs") + e(11, "collocations-and-phrasal-verbs") + e(8, "vocabulary-food-clothes-and-shopping", "vocabulary-town-and-transport", "dialogues-shopping-cafe-and-travel")
      + e(9, "dialogues-directions-phone-and-invitations")),
]

# ============================================================ TKA: Fisika, Kimia, Biologi (pilihan)
TF = [
    U("mekanika", "TKA", "Fisika", "Besaran, Gerak, Gaya, Usaha, dan Momentum", "Mekanika",
      "Gambar dulu semua gaya yang bekerja.",
      "Besaran dan satuan, angka penting, gerak lurus, gerak parabola, gerak melingkar, hukum Newton, usaha, energi, dan momentum.",
      "Menganalisis gerak benda dengan hukum Newton, usaha dan energi, serta momentum dan impuls.",
      "besaran dan satuan, GLB dan GLBB, gerak parabola, hukum Newton, usaha dan energi, momentum dan impuls",
      s(10, "besaran-satuan-dan-dimensi", "angka-penting-dan-ketidakpastian") + s(11, "vektor-dan-gerak-parabola", "dinamika-gerak-hukum-newton", "gerak-melingkar", "momentum-dan-impuls")
      + s(7, "gerak-lurus", "gaya-dan-hukum-newton") + s(8, "usaha-dan-energi", "pesawat-sederhana")),
    U("fluida-termodinamika-dan-gelombang", "TKA", "Fisika", "Fluida, Suhu, Kalor, Termodinamika, dan Gelombang", "Fluida, kalor, gelombang",
      "Tuliskan besaran yang diketahui beserta satuannya.",
      "Tekanan, fluida statis dan dinamis, suhu, kalor, pemuaian, termodinamika, getaran, gelombang, bunyi, dan cahaya.",
      "Menerapkan konsep fluida, kalor, termodinamika, dan gelombang dalam perhitungan dan peristiwa sehari-hari.",
      "tekanan hidrostatis, hukum Archimedes, Bernoulli, kalor dan perubahan wujud, termodinamika, gelombang dan bunyi",
      s(11, "fluida-statis", "fluida-dinamis", "gelombang-mekanik-dan-bunyi", "termodinamika") + s(8, "tekanan-zat-padat-dan-cair", "tekanan-gas-dan-penerapannya", "getaran-dan-gelombang", "cahaya-dan-alat-optik")
      + s(7, "massa-jenis", "suhu-dan-termometer", "kalor-dan-perpindahannya", "pemuaian")),
    U("listrik-magnet-dan-fisika-modern", "TKA", "Fisika", "Listrik, Magnet, dan Fisika Modern", "Listrik dan fisika modern",
      "Hukum Ohm: V = I × R.",
      "Listrik statis, kapasitor, rangkaian arus searah, medan magnet, induksi, gelombang elektromagnetik, fisika kuantum, dan inti atom.",
      "Menganalisis rangkaian listrik, medan magnet, dan induksi serta konsep dasar fisika kuantum dan inti atom.",
      "hukum Coulomb, kapasitor, hukum Ohm dan Kirchhoff, gaya Lorentz, induksi, efek fotolistrik, radioaktivitas",
      s(12, "listrik-statis-dan-kapasitor", "rangkaian-arus-searah", "medan-magnet-dan-induksi-elektromagnetik", "gelombang-elektromagnetik", "fisika-kuantum", "fisika-inti-dan-radioaktivitas")
      + s(9, "listrik-statis", "listrik-dinamis", "kemagnetan-dan-induksi")),
]

TK = [
    U("struktur-atom-ikatan-dan-stoikiometri", "TKA", "Kimia", "Struktur Atom, Ikatan Kimia, dan Stoikiometri", "Atom dan stoikiometri",
      "Ubah semua besaran ke mol dulu.",
      "Struktur atom, sistem periodik, ikatan kimia, bentuk molekul, hukum dasar kimia, konsep mol, dan stoikiometri.",
      "Menjelaskan struktur atom dan ikatan kimia serta menghitung jumlah zat dalam reaksi dengan konsep mol.",
      "partikel atom, konfigurasi elektron, sifat periodik, ikatan ion dan kovalen, mol, pereaksi pembatas",
      s(10, "struktur-atom", "sistem-periodik-unsur", "hukum-dasar-kimia", "kimia-hijau") + s(11, "ikatan-kimia-dan-bentuk-molekul", "stoikiometri")
      + s(7, "wujud-zat-dan-model-partikel", "perubahan-fisika-dan-kimia") + s(8, "pemisahan-campuran")),
    U("energi-laju-kesetimbangan-dan-larutan", "TKA", "Kimia", "Reaksi, Larutan, Redoks, dan Senyawa Karbon", "Reaksi dan larutan",
      "Perhatikan tanda ΔH dan arah pergeseran kesetimbangan.",
      "Termokimia, laju reaksi, kesetimbangan, asam basa, larutan penyangga, sifat koligatif, redoks, elektrokimia, dan senyawa karbon.",
      "Menganalisis energi, laju, dan kesetimbangan reaksi, sifat larutan, reaksi redoks, serta senyawa karbon.",
      "ΔH reaksi, faktor laju, asas Le Chatelier, pH, buffer, sifat koligatif, sel volta, gugus fungsi",
      s(11, "termokimia", "laju-reaksi-dan-kesetimbangan", "hidrokarbon-dan-minyak-bumi") + s(12, "asam-basa-dan-ph", "larutan-penyangga-dan-hidrolisis", "sifat-koligatif-larutan", "redoks-dan-elektrokimia", "senyawa-karbon-dan-gugus-fungsi", "polimer-dan-biomolekul")
      + s(9, "reaksi-kimia", "asam-basa-dan-garam", "laju-reaksi")),
]

TB = [
    U("sel-jaringan-dan-keanekaragaman", "TKA", "Biologi", "Sel, Jaringan, dan Keanekaragaman Makhluk Hidup", "Sel dan keanekaragaman",
      "Hubungkan struktur dengan fungsinya.",
      "Sel dan organel, transpor membran, jaringan tumbuhan dan hewan, virus, bakteri, fungi, klasifikasi, dan keanekaragaman hayati.",
      "Menjelaskan struktur dan fungsi sel serta jaringan dan mengelompokkan makhluk hidup.",
      "organel sel, difusi dan osmosis, jaringan tumbuhan dan hewan, virus, bakteri, fungi, klasifikasi",
      s(11, "sel-dan-organel", "transpor-membran", "jaringan-tumbuhan", "jaringan-hewan") + s(10, "virus-dan-peranannya", "keanekaragaman-hayati-dan-klasifikasi", "bakteri-dan-fungi")
      + s(7, "klasifikasi-makhluk-hidup") + s(9, "pertumbuhan-dan-perkembangan")),
    U("sistem-organ-dan-metabolisme", "TKA", "Biologi", "Sistem Organ Manusia dan Metabolisme", "Sistem organ",
      "Ikuti jalannya zat dari masuk sampai keluar tubuh.",
      "Pencernaan, peredaran darah, pernapasan, ekskresi, koordinasi, reproduksi, imun, homeostasis, enzim, respirasi, dan fotosintesis.",
      "Menjelaskan kerja sistem organ manusia dan proses metabolisme sel.",
      "enzim pencernaan, jantung dan pembuluh, pernapasan, nefron, saraf dan hormon, imunitas, respirasi seluler, fotosintesis",
      s(8, "makanan-dan-nutrisi", "sistem-pencernaan", "sistem-peredaran-darah", "sistem-pernapasan", "sistem-ekskresi")
      + s(9, "sistem-koordinasi", "sistem-reproduksi-manusia", "homeostasis") + s(11, "sistem-imun") + s(12, "enzim-dan-metabolisme", "respirasi-seluler-dan-fotosintesis")),
    U("genetika-evolusi-dan-ekologi", "TKA", "Biologi", "Genetika, Evolusi, Bioteknologi, dan Ekologi", "Genetika dan ekologi",
      "Tuliskan genotipe induk dan gametnya dulu.",
      "DNA dan sintesis protein, pembelahan sel, pewarisan sifat, mutasi, evolusi, bioteknologi, ekologi, dan isu lingkungan.",
      "Menjelaskan pewarisan sifat, perubahan materi genetik, evolusi, bioteknologi, serta interaksi dalam ekosistem.",
      "DNA dan RNA, mitosis dan meiosis, persilangan Mendel, mutasi, seleksi alam, bioteknologi, ekosistem",
      s(12, "dna-dan-sintesis-protein", "pembelahan-sel", "pola-pewarisan-sifat", "mutasi", "evolusi")
      + s(9, "kromosom-dna-dan-gen", "pewarisan-sifat", "bioteknologi", "isu-isu-lingkungan") + s(7, "ekologi-dan-interaksi") + s(10, "perubahan-iklim")
      + x(30, "genetika", "golongan_darah", "hardy", "kromosom") + x(15, "piramida")),
]

# ============================================================ UTBK: Penalaran Umum (TPS)
PU = [
    U("penalaran-deduktif", "TPS", "Penalaran deduktif", "Penalaran Deduktif: Silogisme dan Implikasi", "Penalaran deduktif",
      "Simpulan harus pasti benar dari premisnya.",
      "Silogisme dengan kata semua, sebagian, dan tidak ada, modus ponens, modus tollens, kontraposisi, negasi implikasi, dan simpulan paragraf.",
      "Menarik simpulan yang sah dari premis dan mengenali simpulan yang tidak dapat ditarik.",
      "silogisme, premis umum dan khusus, implikasi, modus ponens dan tollens, kontraposisi, negasi, simpulan tidak pasti",
      t("deduktif") + x(60, "silogisme") + x(25, "implikasi") + b(12, "penalaran-dalam-paragraf")),
    U("penalaran-induktif", "TPS", "Penalaran induktif", "Penalaran Induktif: Pola Bilangan, Huruf, dan Analogi", "Penalaran induktif",
      "Cari polanya dulu: selisih, rasio, atau selang-seling.",
      "Pola bilangan bertingkat dan selang-seling, pola huruf, analogi kata, barisan aritmetika dan geometri.",
      "Menemukan pola dari beberapa contoh dan memperkirakan kelanjutannya, serta menemukan hubungan yang sama pada pasangan kata.",
      "pola bilangan, pola huruf, analogi, barisan aritmetika dan geometri, generalisasi",
      t("induktif") + x(70, "pola_bilangan") + x(20, "pola_huruf") + x(20, "analogi") + m(9, "pola-bilangan-dan-barisan") + m(10, "barisan-dan-deret")),
    U("penalaran-kuantitatif", "TPS", "Penalaran kuantitatif", "Penalaran Kuantitatif: Membandingkan P dan Q, Urutan", "Penalaran kuantitatif",
      "Bandingkan dulu, hitung seperlunya.",
      "Perbandingan nilai P dan Q, persen, pecahan, pangkat, rata-rata, urutan dan posisi, serta rasio.",
      "Membandingkan dua besaran, menentukan hubungan yang pasti, dan menyusun urutan dari informasi yang tersedia.",
      "hubungan P dan Q, persen, pecahan, pangkat, rata-rata, urutan, rasio dan proporsi",
      t("kuantitatif") + x(60, "pq") + x(40, "urutan") + m(7, "rasio-dan-proporsi", "aritmetika-sosial")),
]

# ============================================================ UTBK: Pengetahuan dan Pemahaman Umum (TPS)
PPU = [
    U("kosakata-sinonim-dan-antonim", "TPS", "Kosakata", "Kosakata: Sinonim, Antonim, dan Hubungan Makna", "Kosakata",
      "Pilih kata yang semakna, bukan sekadar berkaitan.",
      "Sinonim dan antonim kata ilmiah populer, hubungan makna (hiponimi, homonim, homofon), kata baku, dan kata serapan.",
      "Memahami makna kata, padanan, lawan kata, dan hubungan makna antarkata dalam bahasa Indonesia.",
      "sinonim, antonim, hiponimi, homonim, homofon, kata baku, kata serapan, istilah",
      t("kosakata") + x(40, "sinonim", "antonim") + x(20, "hubungan") + b(3, "sinonim") + b(2, "lawan-kata") + b(9, "kata-serapan")
      + b(4, "kata-baku") + b(12, "kata-baku-dan-penyuntingan")),
    U("makna-kata-dalam-konteks", "TPS", "Kosakata", "Makna Kata dalam Konteks, Ungkapan, dan Majas", "Makna dalam konteks",
      "Baca seluruh kalimat sebelum menentukan makna.",
      "Polisemi, ungkapan, majas, kata arkais, istilah, dan kalimat efektif dalam teks.",
      "Menentukan makna kata dan ungkapan sesuai konteks kalimat serta memahami bahasa kiasan.",
      "polisemi, ungkapan, majas, kata arkais, makna kontekstual, istilah",
      t("kosakata") + x(40, "konteks") + x(20, "analogi") + b(5, "majas") + b(10, "majas-dan-puisi", "hikayat", "teks-laporan-hasil-observasi") + b(11, "kalimat-efektif")),
]

# ============================================================ TKA: Bahasa Indonesia Tingkat Lanjut (pilihan)
TBIL = [
    U("teks-akademik-dan-ilmiah", "TKA", "Teks akademik", "Teks Akademik: Karya Ilmiah, Proposal, dan Resensi", "Teks akademik",
      "Sumber dan data menentukan mutu tulisan ilmiah.",
      "Sistematika karya ilmiah, kutipan dan daftar pustaka, proposal, resensi, laporan hasil observasi, dan teks eksplanasi.",
      "Memahami dan menyusun teks akademik dengan struktur, kutipan, dan bahasa yang tepat.",
      "karya ilmiah, kutipan, daftar pustaka, plagiarisme, proposal, resensi, laporan hasil observasi, eksplanasi",
      b(11, "karya-ilmiah", "proposal-kegiatan", "teks-resensi", "teks-eksplanasi") + b(10, "teks-laporan-hasil-observasi") + b(9, "teks-laporan-percobaan", "teks-diskusi")
      + b(5, "teks-eksplanasi") + b(7, "teks-deskripsi")),
    U("argumentasi-dan-penalaran", "TKA", "Argumentasi", "Argumentasi, Editorial, dan Penalaran", "Argumentasi",
      "Argumen kuat punya klaim, alasan, dan bukti.",
      "Editorial, debat, kesalahan berpikir, penalaran deduktif dan induktif, silogisme, kritik dan esai.",
      "Menilai argumen, menarik simpulan yang sah, dan menulis teks argumentatif yang logis.",
      "editorial, fakta dan opini, debat, kesalahan berpikir, silogisme, implikasi, kritik dan esai",
      b(12, "teks-editorial", "penalaran-dalam-paragraf", "kritik-dan-esai") + b(10, "debat") + x(25, "silogisme", "implikasi")),
    U("sastra-indonesia", "TKA", "Sastra", "Sastra Indonesia dari Hikayat sampai Novel Modern", "Sastra Indonesia",
      "Hubungkan karya dengan zamannya.",
      "Hikayat, puisi rakyat, angkatan sastra, novel sejarah, drama, anekdot, majas, serta pengarang dan karyanya.",
      "Memahami perkembangan sastra Indonesia, ciri setiap periode, dan unsur karya sastra.",
      "hikayat, kata arkais, angkatan sastra, novel sejarah, drama, anekdot, majas, pengarang dan karya",
      b(10, "hikayat", "teks-anekdot", "majas-dan-puisi") + b(12, "novel-sejarah", "angkatan-sastra-indonesia") + b(11, "teks-drama") + b(7, "puisi-rakyat")),
    U("kebahasaan-lanjut", "TKA", "Kebahasaan", "Kebahasaan Lanjut: Kalimat Efektif, EYD, dan Kosakata", "Kebahasaan lanjut",
      "Hemat, tepat, dan sesuai kaidah.",
      "Kalimat efektif, penyuntingan sesuai EYD, kata baku, kata serapan, surat resmi, sinonim, antonim, dan makna kontekstual.",
      "Menyunting kalimat dan memilih kata yang tepat sesuai kaidah bahasa Indonesia baku.",
      "kalimat efektif, ejaan, kata baku, kata serapan, surat lamaran, sinonim, antonim, makna kontekstual",
      b(11, "kalimat-efektif") + b(12, "kata-baku-dan-penyuntingan", "surat-lamaran-pekerjaan") + b(9, "kata-serapan") + x(25, "sinonim", "antonim", "konteks", "hubungan")
      + b(7, "ejaan-dan-tanda-baca") + b(4, "pemakaian-huruf-kapital", "penulisan-di-dan-ke") + b(5, "kata-hubung")),
]

# ============================================================ TKA: Bahasa Inggris Tingkat Lanjut (pilihan)
TBEL = [
    U("advanced-grammar", "TKA", "Grammar", "Advanced Grammar: Inversion, Cleft, and Conditionals", "Advanced grammar",
      "Struktur lanjut mengubah urutan kata untuk menekankan.",
      "Inversion, cleft sentences, mixed conditionals, modal perfects, future perfect, reporting verbs, dan passive with reporting verbs.",
      "Memahami dan memakai struktur kalimat bahasa Inggris tingkat lanjut secara tepat.",
      "inversion, cleft sentences, mixed conditionals, modal perfects, reporting verbs, passive with reporting verbs",
      e(12, "inversion", "cleft-sentences", "passive-with-reporting-verbs", "sentence-structure-and-style") + e(11, "mixed-conditionals", "modal-perfects", "reporting-verbs", "future-perfect-and-future-continuous")),
    U("academic-vocabulary", "TKA", "Vocabulary", "Academic Vocabulary and Collocations", "Academic vocabulary",
      "Kata yang tepat bergantung pada pasangannya.",
      "Kosakata ekonomi, sains dan teknologi, globalisasi, kolokasi, phrasal verbs, dan pembentukan kata.",
      "Menguasai kosakata akademik dan kolokasi untuk memahami teks tingkat lanjut.",
      "vocabulary economy, science and technology, globalisation, collocations, phrasal verbs, word formation",
      e(12, "vocabulary-economy-and-work", "vocabulary-for-the-exam") + e(11, "vocabulary-science-technology-and-society", "vocabulary-globalisation-and-migration", "collocations-and-phrasal-verbs")
      + e(10, "word-formation")),
    U("critical-reading", "TKA", "Reading", "Critical Reading of Complex Texts", "Critical reading",
      "Bedakan klaim penulis dan bukti yang dipakainya.",
      "Teks argumentatif dan kompleks: ide pokok, makna tersirat, sikap penulis, dan penghubung antargagasan.",
      "Membaca kritis teks argumentatif dan kompleks dalam bahasa Inggris.",
      "argumentative texts, complex texts, main idea, inference, writer’s attitude, linking words in essays",
      e(12, "reading-complex-texts") + e(11, "reading-argumentative-texts", "linking-words-in-essays") + e(10, "reading-articles-and-stories")),
    U("formal-writing-and-accuracy", "TKA", "Writing", "Formal Writing and Accuracy", "Formal writing",
      "Tulisan formal: tepat, ringkas, dan tanpa kesalahan umum.",
      "Bahasa formal dan informal, surat dan argumen formal, kesalahan umum, it’s time, would rather, had better, dan I wish.",
      "Menulis teks formal yang akurat dan menghindari kesalahan bahasa Inggris yang umum.",
      "formal and informal English, formal letters and arguments, common mistakes, it’s time, would rather, I wish",
      e(12, "formal-letters-and-argument", "writing-for-the-exam", "mistakes-to-avoid-in-the-exam") + e(11, "formal-and-informal-english", "common-mistakes", "its-time-id-rather-and-had-better", "i-wish-and-if-only")
      + e(10, "formal-letters-and-emails", "linking-words", "confusing-words", "question-tags") + e(11, "review-of-tenses", "conditionals-review")
      + e(12, "tenses-and-conditionals-for-the-exam", "reported-speech-and-passive-for-the-exam")),
]

UNITS = {
    "utbk": {"pengetahuan-kuantitatif": PK, "penalaran-matematika": PM, "pemahaman-bacaan-dan-menulis": PBM,
             "literasi-bahasa-indonesia": LBI, "literasi-bahasa-inggris": LBE, "penalaran-umum": PU,
             "pengetahuan-dan-pemahaman-umum": PPU},
    "tka": {"matematika": TM, "bahasa-indonesia": TBI, "bahasa-inggris": TBE, "matematika-tingkat-lanjut": TML,
            "fisika": TF, "kimia": TK, "biologi": TB, "bahasa-indonesia-tingkat-lanjut": TBIL,
            "bahasa-inggris-tingkat-lanjut": TBEL},
}
