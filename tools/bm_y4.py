# -*- coding: utf-8 -*-
"""Bahasa Melayu Tahun 4–6."""
import bm
from bm import I, S5, it

B = bm

TANYA = [("Siapakah nama guru kelas awak?", "siapa", "orang"), ("Apakah makanan kegemaran awak?", "apa", "benda"), ("Di manakah awak tinggal?", "di mana", "tempat"),
         ("Bilakah awak akan bercuti?", "bila", "waktu"), ("Mengapakah awak lewat?", "mengapa", "sebab"), ("Bagaimanakah awak ke sekolah?", "bagaimana", "cara"),
         ("Berapakah harga buku itu?", "berapa", "bilangan atau harga"), ("Ke manakah ayah pergi?", "ke mana", "tempat dituju"), ("Dari manakah awak datang?", "dari mana", "tempat asal")]
KT = [("siapa", "bertanya tentang orang"), ("apa", "bertanya tentang benda"), ("di mana", "bertanya tentang tempat"), ("bila", "bertanya tentang waktu"),
      ("mengapa", "bertanya tentang sebab"), ("bagaimana", "bertanya tentang cara atau keadaan"), ("berapa", "bertanya tentang bilangan atau harga"),
      ("ke mana", "bertanya tentang tempat yang dituju"), ("dari mana", "bertanya tentang tempat asal")]
KTGAP = [("___ guru besar sekolah ini? Encik Rahim.", "Siapakah", ["Apakah", "Bilakah", "Di manakah"], "Jawapannya orang: siapakah."),
         ("___ awak tidak hadir semalam? Saya demam.", "Mengapakah", ["Siapakah", "Bilakah", "Berapakah"], "Jawapannya sebab: mengapakah."),
         ("___ peperiksaan bermula? Minggu depan.", "Bilakah", ["Siapakah", "Di manakah", "Bagaimanakah"], "Jawapannya waktu: bilakah."),
         ("___ letaknya Gunung Kinabalu? Di Sabah.", "Di manakah", ["Bilakah", "Siapakah", "Berapakah"], "Jawapannya tempat: di manakah."),
         ("___ harga sepasang kasut itu? RM50.", "Berapakah", ["Siapakah", "Mengapakah", "Di manakah"], "Jawapannya harga: berapakah."),
         ("___ cara membuat kek? Campurkan tepung, gula dan telur.", "Bagaimanakah", ["Siapakah", "Bilakah", "Berapakah"], "Jawapannya cara: bagaimanakah."),
         ("___ warna bendera Malaysia? Merah, putih, biru dan kuning.", "Apakah", ["Siapakah", "Bilakah", "Di manakah"], "Jawapannya benda: apakah."),
         ("___ ayah pergi pagi tadi? Ke pejabat.", "Ke manakah", ["Dari manakah", "Siapakah", "Bilakah"], "Jawapannya tempat yang dituju: ke manakah."),
         ("___ datangnya buah durian itu? Dari Raub.", "Dari manakah", ["Ke manakah", "Bilakah", "Siapakah"], "Jawapannya tempat asal: dari manakah."),
         ("___ orang murid di dalam kelas awak? Tiga puluh orang.", "Berapakah", ["Siapakah", "Bilakah", "Apakah"], "Jawapannya bilangan: berapakah."),
         ("___ nama ibu negara Malaysia? Kuala Lumpur.", "Apakah", ["Siapakah", "Bilakah", "Mengapakah"], "Bertanya tentang nama tempat: apakah."),
         ("___ Hari Kebangsaan disambut? Pada 31 Ogos.", "Bilakah", ["Di manakah", "Siapakah", "Bagaimanakah"], "Jawapannya waktu: bilakah."),
         ("___ awak menangis? Kaki saya sakit.", "Mengapakah", ["Bilakah", "Siapakah", "Berapakah"], "Jawapannya sebab: mengapakah."),
         ("___ yang menulis surat ini? Kakak saya.", "Siapakah", ["Apakah", "Di manakah", "Bilakah"], "Jawapannya orang: siapakah."),
         ("___ awak menyimpan buku itu? Di dalam beg.", "Di manakah", ["Bilakah", "Siapakah", "Mengapakah"], "Jawapannya tempat: di manakah."),
         ("___ keadaan datuk sekarang? Dia sudah sihat.", "Bagaimanakah", ["Siapakah", "Di manakah", "Berapakah"], "Bertanya tentang keadaan: bagaimanakah."),
         ("___ umur adik awak? Lima tahun.", "Berapakah", ["Bilakah", "Siapakah", "Di manakah"], "Jawapannya bilangan: berapakah."),
         ("___ kawan baik awak? Mei Ling.", "Siapakah", ["Apakah", "Bilakah", "Mengapakah"], "Jawapannya orang: siapakah."),
         ("___ awak pergi ke sekolah? Dengan menaiki bas.", "Bagaimanakah", ["Siapakah", "Bilakah", "Berapakah"], "Jawapannya cara: bagaimanakah."),
         ("___ kamu bertolak ke Ipoh? Esok pagi.", "Bilakah", ["Di manakah", "Siapakah", "Apakah"], "Jawapannya waktu: bilakah."),
         ("___ awak tidak makan? Saya sudah kenyang.", "Mengapakah", ["Bilakah", "Siapakah", "Di manakah"], "Jawapannya sebab: mengapakah."),
         ("___ abang awak bekerja? Di sebuah kilang.", "Di manakah", ["Bilakah", "Mengapakah", "Siapakah"], "Jawapannya tempat: di manakah."),
         ("___ jenis kenderaan itu? Lori.", "Apakah", ["Siapakah", "Bilakah", "Di manakah"], "Jawapannya benda: apakah."),
         ("___ kamu mahu pergi selepas ini? Ke perpustakaan.", "Ke manakah", ["Dari manakah", "Bilakah", "Siapakah"], "Jawapannya tempat dituju: ke manakah."),
         ("___ kamu baru pulang? Dari rumah nenek.", "Dari manakah", ["Ke manakah", "Siapakah", "Bilakah"], "Jawapannya tempat asal: dari manakah.")]
KP = {"kata perintah": ["sila", "tolong", "jangan", "mari", "harap", "minta", "usah"],
      "kata tanya": ["siapa", "apa", "bila", "mengapa", "bagaimana", "berapa", "kenapa"],
      "kata seru": ["wah", "aduh", "amboi", "cis", "oh", "syabas", "hore"]}
KPR = [("sila", "menjemput atau mempersilakan: Sila duduk."), ("tolong", "meminta bantuan: Tolong tutup pintu."), ("jangan", "melarang: Jangan buang sampah."),
       ("mari", "mengajak: Mari kita pergi."), ("harap", "memohon dengan hormat: Harap bertenang."), ("minta", "memohon: Minta perhatian semua.")]
KPGAP = [("___ masuk, tetamu kami.", "Sila", ["Jangan", "Mari", "Minta"], "Menjemput tetamu: sila."), ("___ buang sampah merata-rata.", "Jangan", ["Sila", "Mari", "Tolong"], "Melarang: jangan."),
         ("___ kita bermain di taman.", "Mari", ["Jangan", "Sila", "Harap"], "Mengajak: mari."), ("___ ambilkan buku itu untuk saya.", "Tolong", ["Jangan", "Mari", "Harap"], "Meminta bantuan: tolong."),
         ("___ semua murid beratur.", "Harap", ["Jangan", "Mari", "Tolong"], "Permintaan yang sopan: harap."), ("___ bermain di tepi kolam.", "Jangan", ["Sila", "Mari", "Minta"], "Melarang: jangan."),
         ("___ perhatian semua, majlis akan bermula.", "Minta", ["Jangan", "Mari", "Tolong"], "Memohon: minta."), ("___ ambil tempat masing-masing.", "Sila", ["Jangan", "Minta", "Mari"], "Mempersilakan: sila."),
         ("___ kita membersihkan kelas bersama-sama.", "Mari", ["Jangan", "Minta", "Sila"], "Mengajak: mari."), ("___ bising di dalam perpustakaan.", "Jangan", ["Sila", "Mari", "Tolong"], "Melarang: jangan."),
         ("___ angkat beg ini, berat sungguh.", "Tolong", ["Jangan", "Harap", "Mari"], "Meminta bantuan: tolong."), ("___ maaf, saya terlambat.", "Minta", ["Jangan", "Mari", "Sila"], "Minta maaf.")]
AKH = [("main", "mainan"), ("minum", "minuman"), ("makan", "makanan"), ("tulis", "tulisan"), ("lukis", "lukisan"), ("pakai", "pakaian"), ("jual", "jualan"),
       ("bangun", "bangunan"), ("kenal", "kenalan"), ("ajar", "ajaran"), ("hidang", "hidangan"), ("sayur", "sayuran")]
AKHK = [("baca", "bacakan"), ("tulis", "tuliskan"), ("hantar", "hantarkan"), ("ambil", "ambilkan"), ("dekat", "dekati"), ("lawat", "lawati"), ("hormat", "hormati"),
        ("sayang", "sayangi"), ("masuk", "masuki"), ("jauh", "jauhi")]
APIT = [("ke-…-an", "kebersihan"), ("ke-…-an", "kesihatan"), ("ke-…-an", "keselamatan"), ("ke-…-an", "kegembiraan"), ("ke-…-an", "kecantikan"),
        ("pe-…-an", "pemandangan"), ("pe-…-an", "pendidikan"), ("pe-…-an", "perjalanan"), ("pe-…-an", "pengalaman"), ("pe-…-an", "permainan"),
        ("per-…-an", "perbualan"), ("per-…-an", "persatuan"), ("per-…-an", "pertandingan"), ("ber-…-an", "berlarian"), ("ber-…-an", "berpelukan"),
        ("ber-…-an", "bersalaman")]
APIT = [(w, a) for a, w in APIT]
APITG = {"apitan ke-…-an": [w for w, a in APIT if a == "ke-…-an"], "apitan pe-…-an atau per-…-an": [w for w, a in APIT if a in ("pe-…-an", "per-…-an")],
         "apitan ber-…-an": [w for w, a in APIT if a == "ber-…-an"]}
IMBGAP = [("Kita mesti menjaga ___ kelas. (bersih)", "kebersihan", ["pembersihan", "bersihan", "berbersihan"], "Ke- + bersih + -an: kebersihan."),
          ("___ di Pulau Langkawi sangat indah. (pandang)", "Pemandangan", ["Kepandangan", "Pandangan", "Berpandangan"], "Pe- + pandang + -an: pemandangan."),
          ("Kami menghadiri ___ pidato. (tanding)", "pertandingan", ["ketandingan", "tandingan", "bertandingan"], "Per- + tanding + -an: pertandingan."),
          ("___ itu penting untuk semua orang. (sihat)", "Kesihatan", ["Penyihatan", "Sihatan", "Bersihatan"], "Ke- + sihat + -an: kesihatan."),
          ("Ibu menyediakan ___ yang lazat. (hidang)", "hidangan", ["kehidangan", "penghidangan", "berhidangan"], "Hidang + -an: hidangan."),
          ("Tolong ___ surat ini kepada cikgu. (hantar)", "hantarkan", ["hantari", "hantaran", "kehantaran"], "Hantar + -kan: hantarkan."),
          ("Kita mesti ___ ibu bapa. (hormat)", "hormati", ["hormatkan", "hormatan", "kehormatan"], "Hormat + -i: hormati."),
          ("Murid-murid ___ apabila tamat sekolah. (lari)", "berlarian", ["kelarian", "pelarian", "larian"], "Ber- + lari + -an: berlarian."),
          ("Adik suka mengumpul ___. (main)", "mainan", ["kemainan", "bermainan", "mainkan"], "Main + -an: mainan."),
          ("Datuk menceritakan ___ semasa muda. (alam)", "pengalaman", ["kealaman", "alaman", "beralaman"], "Pe- + alam + -an: pengalaman."),
          ("Aspek ___ mesti diutamakan semasa berkhemah. (selamat)", "keselamatan", ["penyelamatan", "selamatan", "berselamatan"], "Ke- + selamat + -an: keselamatan."),
          ("Tolong ___ cerita itu kepada adik. (baca)", "bacakan", ["bacai", "bacaan", "kebacaan"], "Baca + -kan: bacakan."),
          ("___ ke Melaka mengambil masa dua jam. (jalan)", "Perjalanan", ["Kejalanan", "Jalanan", "Berjalanan"], "Per- + jalan + -an: perjalanan."),
          ("Kami ___ selepas solat hari raya. (salam)", "bersalaman", ["kesalaman", "penyalaman", "salamkan"], "Ber- + salam + -an: bersalaman."),
          ("Kami gembira dengan ___ guru baharu itu. (datang)", "kedatangan", ["pendatangan", "datangan", "berdatangan"], "Ke- + datang + -an: kedatangan."),
          ("Kami bergotong-royong untuk ___ kampung. (indah)", "keindahan", ["pengindahan", "indahan", "berindahan"], "Ke- + indah + -an: keindahan."),
          ("Ali menyertai ___ bola sepak sekolah. (pasuk)", "pasukan", ["kepasukan", "pemasukan", "berpasukan"], "Pasuk + -an: pasukan."),
          ("Jangan ___ kawan yang sedang bersedih. (jauh)", "jauhi", ["jauhkan", "jauhan", "kejauhan"], "Jauh + -i: jauhi."),
]
PERI = [("bagai aur dengan tebing", "saling membantu dan bergantung antara satu sama lain"), ("seperti kacang lupakan kulit", "lupa akan asal usul atau orang yang membantu"),
        ("ringan sama dijinjing, berat sama dipikul", "bekerjasama dalam susah dan senang"), ("bersatu teguh, bercerai roboh", "perpaduan membawa kekuatan"),
        ("sediakan payung sebelum hujan", "bersedia sebelum sesuatu berlaku"), ("harapkan pagar, pagar makan padi", "orang yang dipercayai mengkhianati amanah"),
        ("melentur buluh biarlah dari rebungnya", "mendidik anak sejak kecil"), ("seperti katak di bawah tempurung", "berpengetahuan sempit"),
        ("sambil menyelam minum air", "membuat dua kerja dalam satu masa"), ("malu bertanya sesat jalan", "tidak bertanya akan merugikan diri"),
        ("tak kenal maka tak cinta", "kita perlu mengenali sesuatu sebelum menyukainya"), ("di mana bumi dipijak, di situ langit dijunjung", "menghormati adat tempat kita tinggal"),
        ("bagai pinang dibelah dua", "sangat sepadan atau serupa"), ("ada gula, ada semut", "tempat yang mendatangkan rezeki didatangi ramai orang"),
        ("air dicincang tidak akan putus", "pertelingkahan adik-beradik tidak memutuskan hubungan"), ("hendak seribu daya, tak hendak seribu dalih", "jika mahu, pasti ada jalan"),
        ("bulat air kerana pembetung, bulat manusia kerana muafakat", "muafakat menyatukan manusia"), ("yang bulat tidak datang bergolek, yang pipih tidak datang melayang", "kejayaan memerlukan usaha"),
        ("biar putih tulang, jangan putih mata", "lebih baik mati daripada menanggung malu"), ("berat mata memandang, berat lagi bahu memikul", "penderitaan orang yang mengalaminya lebih berat")]
PERIGAP = [("Ali dan Abu sentiasa membantu antara satu sama lain, ___.", "bagai aur dengan tebing", ["seperti katak di bawah tempurung", "harapkan pagar, pagar makan padi", "ada gula, ada semut"]),
           ("Selepas berjaya, dia tidak lagi mengenang jasa gurunya, ___.", "seperti kacang lupakan kulit", ["bagai aur dengan tebing", "sediakan payung sebelum hujan", "bagai pinang dibelah dua"]),
           ("Penduduk kampung bergotong-royong membersihkan surau. ___", "Ringan sama dijinjing, berat sama dipikul.", ["Seperti kacang lupakan kulit.", "Ada gula, ada semut.", "Harapkan pagar, pagar makan padi."]),
           ("Kita membeli ubat sebelum musim tengkujuh, ___.", "sediakan payung sebelum hujan", ["seperti katak di bawah tempurung", "air dicincang tidak akan putus", "bagai pinang dibelah dua"]),
           ("Pengawal itu mencuri barang yang dijaganya, ___.", "harapkan pagar, pagar makan padi", ["bagai aur dengan tebing", "malu bertanya sesat jalan", "tak kenal maka tak cinta"]),
           ("Ibu mengajar adik bersolat sejak kecil, ___.", "melentur buluh biarlah dari rebungnya", ["ada gula, ada semut", "bagai pinang dibelah dua", "seperti kacang lupakan kulit"]),
           ("Ayah menghantar surat sambil membeli surat khabar, ___.", "sambil menyelam minum air", ["harapkan pagar, pagar makan padi", "seperti katak di bawah tempurung", "air dicincang tidak akan putus"]),
           ("Dia tidak pernah membaca dan tidak tahu perkembangan dunia, ___.", "seperti katak di bawah tempurung", ["bagai aur dengan tebing", "sambil menyelam minum air", "ada gula, ada semut"]),
           ("Kembar itu sangat serupa, ___.", "bagai pinang dibelah dua", ["seperti kacang lupakan kulit", "harapkan pagar, pagar makan padi", "malu bertanya sesat jalan"]),
           ("Ramai peniaga datang ke bandar baharu itu, ___.", "ada gula, ada semut", ["bagai aur dengan tebing", "sediakan payung sebelum hujan", "air dicincang tidak akan putus"]),
           ("Walaupun bergaduh, adik-beradik itu berbaik semula, ___.", "air dicincang tidak akan putus", ["ada gula, ada semut", "seperti katak di bawah tempurung", "sambil menyelam minum air"]),
           ("Ali tidak bertanya arah lalu tersesat, ___.", "malu bertanya sesat jalan", ["bagai pinang dibelah dua", "ada gula, ada semut", "bagai aur dengan tebing"]),
           ("Rakyat pelbagai kaum hidup bersatu padu, ___.", "bersatu teguh, bercerai roboh", ["seperti kacang lupakan kulit", "harapkan pagar, pagar makan padi", "malu bertanya sesat jalan"]),
           ("Dia belajar bersungguh-sungguh kerana tahu bahawa ___.", "yang bulat tidak datang bergolek, yang pipih tidak datang melayang", ["ada gula, ada semut", "bagai pinang dibelah dua", "air dicincang tidak akan putus"]),
           ("Kami mengikut adat orang Sabah semasa tinggal di sana, ___.", "di mana bumi dipijak, di situ langit dijunjung", ["harapkan pagar, pagar makan padi", "seperti katak di bawah tempurung", "sambil menyelam minum air"])]
PERIGAP = [(q, a, w, "Peribahasa yang sesuai: %s." % a.rstrip(".")) for q, a, w in PERIGAP]
PANTUN = [("Pulau Pandan jauh ke tengah, / Gunung Daik bercabang tiga; / Hancur badan dikandung tanah, / Budi yang baik dikenang juga.", "pantun budi"),
          ("Buah cempedak di luar pagar, / Ambil galah tolong jolokkan; / Saya budak baru belajar, / Kalau salah tolong tunjukkan.", "pantun nasihat"),
          ("Pisang emas dibawa belayar, / Masak sebiji di atas peti; / Hutang emas boleh dibayar, / Hutang budi dibawa mati.", "pantun budi"),
          ("Kalau ada sumur di ladang, / Boleh kita menumpang mandi; / Kalau ada umurku panjang, / Boleh kita berjumpa lagi.", "pantun perpisahan")]
PANR = [("pantun", "puisi tradisional Melayu yang biasanya empat baris"), ("pembayang", "dua baris pertama pantun empat kerat"), ("maksud", "dua baris terakhir pantun empat kerat"),
        ("rima akhir pantun", "biasanya abab"), ("rangkap", "satu kumpulan baris dalam puisi"), ("pantun dua kerat", "pantun yang hanya ada dua baris"),
        ("suku kata pantun", "biasanya lapan hingga dua belas suku kata sebaris"), ("pantun budi", "pantun tentang mengenang jasa dan kebaikan"),
        ("pantun nasihat", "pantun yang memberi pengajaran"), ("pantun jenaka", "pantun yang lucu dan menghiburkan")]
PANG = {"pembayang": ["Pulau Pandan jauh ke tengah", "Buah cempedak di luar pagar", "Pisang emas dibawa belayar", "Kalau ada sumur di ladang", "Gunung Daik bercabang tiga",
                      "Ambil galah tolong jolokkan", "Masak sebiji di atas peti", "Boleh kita menumpang mandi"],
        "maksud": ["Hancur badan dikandung tanah", "Budi yang baik dikenang juga", "Saya budak baru belajar", "Kalau salah tolong tunjukkan", "Hutang emas boleh dibayar",
                   "Hutang budi dibawa mati", "Kalau ada umurku panjang", "Boleh kita berjumpa lagi"]}
PANRIM = [("Pulau Pandan jauh ke tengah", "Hancur badan dikandung tanah"), ("Gunung Daik bercabang tiga", "Budi yang baik dikenang juga"),
          ("Buah cempedak di luar pagar", "Saya budak baru belajar"), ("Ambil galah tolong jolokkan", "Kalau salah tolong tunjukkan"),
          ("Pisang emas dibawa belayar", "Hutang emas boleh dibayar"), ("Masak sebiji di atas peti", "Hutang budi dibawa mati"),
          ("Kalau ada sumur di ladang", "Kalau ada umurku panjang"), ("Boleh kita menumpang mandi", "Boleh kita berjumpa lagi")]


def pantun_jenis(R):
    t, j = R.choice(PANTUN)
    return it("Apakah jenis pantun ini? %s" % t.replace(" / ", "<br>"), j, [x for x in ("pantun budi", "pantun nasihat", "pantun perpisahan", "pantun jenaka") if x != j],
              "Pantun ini ialah %s." % j)


AYAT = {"ayat penyata": ["Ali pergi ke sekolah.", "Hari ini hujan lebat.", "Ibu memasak di dapur.", "Kami tinggal di Seremban.", "Kucing itu tidur di atas sofa.",
                         "Bunga itu berwarna merah.", "Ayah seorang doktor."],
        "ayat tanya": ["Di manakah awak tinggal?", "Siapakah nama awak?", "Bilakah awak pulang?", "Mengapakah dia menangis?", "Adakah awak sudah makan?",
                       "Berapakah harga buku itu?", "Bagaimanakah awak datang?"],
        "ayat perintah": ["Sila duduk.", "Jangan bising.", "Tolong tutup pintu itu.", "Mari kita pergi.", "Ambil buku itu.", "Harap bertenang.", "Simpan beg di dalam loker."],
        "ayat seruan": ["Wah, cantiknya bunga itu!", "Aduh, sakitnya!", "Syabas, kamu berjaya!", "Amboi, besarnya rumah itu!", "Hore, kita menang!", "Cis, jahatnya dia!",
                        "Oh, sedihnya cerita itu!"]}
AYATR = [("ayat penyata", "ayat yang menyatakan sesuatu dan berakhir dengan noktah"), ("ayat tanya", "ayat yang bertanya dan berakhir dengan tanda soal"),
         ("ayat perintah", "ayat yang menyuruh, melarang, menjemput atau meminta"), ("ayat seruan", "ayat yang melahirkan perasaan dan berakhir dengan tanda seru"),
         ("ayat suruhan", "ayat perintah yang menyuruh: Ambil buku itu."), ("ayat larangan", "ayat perintah yang melarang: Jangan bising."),
         ("ayat silaan", "ayat perintah yang menjemput: Sila masuk."), ("ayat permintaan", "ayat perintah yang meminta: Tolong angkat beg ini.")]
PERG = {"ayat suruhan": ["Ambil buku itu.", "Tutup tingkap.", "Siapkan kerja rumah.", "Kemas bilik kamu.", "Basuh tangan sebelum makan."],
        "ayat larangan": ["Jangan bising.", "Jangan buang sampah.", "Usah bermain di jalan raya.", "Jangan berlari di koridor.", "Jangan memetik bunga."],
        "ayat silaan": ["Sila duduk.", "Sila masuk.", "Jemput makan.", "Sila ambil tempat.", "Dipersilakan naik ke pentas."],
        "ayat permintaan": ["Tolong angkat beg ini.", "Minta perhatian semua.", "Harap bertenang.", "Tolong tutup pintu.", "Minta maaf atas kelewatan."]}
SPRED = ["[Ali|s] [bermain bola|p].", "[Ibu|s] [memasak nasi lemak|p].", "[Kucing itu|s] [tidur di atas sofa|p].", "[Murid-murid|s] [membaca buku cerita|p].",
         "[Ayah saya|s] [seorang doktor|p].", "[Bunga itu|s] [sangat cantik|p].", "[Pokok kelapa|s] [tumbuh di tepi pantai|p].", "[Kami|s] [ke perpustakaan|p].",
         "[Adik|s] [menangis kerana lapar|p].", "[Guru besar|s] [memberikan ucapan|p].", "[Rumah datuk|s] [di Kuala Kangsar|p].", "[Hujan|s] [turun dengan lebat|p].",
         "[Burung itu|s] [terbang tinggi|p].", "[Kakak|s] [membeli sehelai baju|p].", "[Abang saya|s] [pemain bola sepak|p].",
         "[Pak Cik Ahmad|s] [menjual buah-buahan di pasar|p].", "[Bas sekolah itu|s] [berwarna kuning|p].", "[Para petani|s] [menuai padi di sawah|p].", "[Rumah panjang itu|s] [terletak di Sarawak|p]."]
MAJ = {"ayat tunggal": ["Ali bermain bola.", "Ibu memasak.", "Kucing itu tidur.", "Kami belajar di kelas.", "Bunga itu cantik.", "Ayah membaca surat khabar.", "Hujan turun lebat."],
       "ayat majmuk": ["Ali bermain bola dan Abu membaca buku.", "Ibu memasak sambil menyanyi.", "Dia lapar kerana belum makan.", "Saya mahu pergi tetapi hujan turun.",
                       "Kami belajar supaya berjaya.", "Adik menangis apabila jatuh.", "Awak mahu teh atau kopi?"]}
GAB = [("Ali bermain bola. Abu bermain bola.", "Ali dan Abu bermain bola.", ["Ali bermain bola tetapi Abu bermain bola.", "Ali bermain bola kerana Abu bermain bola.", "Ali bermain bola supaya Abu bermain bola."]),
       ("Ibu memasak. Ibu menyanyi.", "Ibu memasak sambil menyanyi.", ["Ibu memasak tetapi menyanyi.", "Ibu memasak kerana menyanyi.", "Ibu memasak supaya menyanyi."]),
       ("Dia lapar. Dia belum makan.", "Dia lapar kerana belum makan.", ["Dia lapar tetapi belum makan.", "Dia lapar supaya belum makan.", "Dia lapar atau belum makan."]),
       ("Saya mahu bermain. Hujan turun.", "Saya mahu bermain tetapi hujan turun.", ["Saya mahu bermain kerana hujan turun.", "Saya mahu bermain supaya hujan turun.", "Saya mahu bermain sambil hujan turun."]),
       ("Kami belajar. Kami mahu berjaya.", "Kami belajar supaya berjaya.", ["Kami belajar tetapi berjaya.", "Kami belajar atau berjaya.", "Kami belajar sambil berjaya."]),
       ("Adik jatuh. Adik menangis.", "Adik menangis kerana jatuh.", ["Adik menangis tetapi jatuh.", "Adik menangis supaya jatuh.", "Adik menangis atau jatuh."]),
       ("Ayah penat. Ayah terus bekerja.", "Ayah penat tetapi terus bekerja.", ["Ayah penat kerana terus bekerja.", "Ayah penat supaya terus bekerja.", "Ayah penat sambil terus bekerja."]),
       ("Kakak membasuh pinggan. Abang menyapu lantai.", "Kakak membasuh pinggan manakala abang menyapu lantai.", ["Kakak membasuh pinggan supaya abang menyapu lantai.", "Kakak membasuh pinggan kerana abang menyapu lantai.", "Kakak membasuh pinggan walaupun abang menyapu lantai."]),
       ("Siti rajin. Siti lulus cemerlang.", "Siti lulus cemerlang kerana rajin.", ["Siti lulus cemerlang tetapi rajin.", "Siti lulus cemerlang supaya rajin.", "Siti lulus cemerlang atau rajin."]),
       ("Datuk membaca akhbar. Datuk minum kopi.", "Datuk membaca akhbar sambil minum kopi.", ["Datuk membaca akhbar supaya minum kopi.", "Datuk membaca akhbar kerana minum kopi.", "Datuk membaca akhbar tetapi minum kopi."]),
       ("Cuaca panas. Kami tetap bermain.", "Walaupun cuaca panas, kami tetap bermain.", ["Kerana cuaca panas, kami tetap bermain.", "Supaya cuaca panas, kami tetap bermain.", "Atau cuaca panas, kami tetap bermain."]),
       ("Loceng berbunyi. Murid masuk ke kelas.", "Apabila loceng berbunyi, murid masuk ke kelas.", ["Walaupun loceng berbunyi, murid masuk ke kelas.", "Supaya loceng berbunyi, murid masuk ke kelas.", "Atau loceng berbunyi, murid masuk ke kelas."])]


def gab_q(R):
    a, good, bad = R.choice(GAB)
    return it("Gabungkan dua ayat ini dengan betul: %s" % a, good, bad, "Ayat majmuk yang betul: %s" % good)


AP = [("Ali menendang bola.", "Bola ditendang oleh Ali."), ("Ibu memasak nasi.", "Nasi dimasak oleh ibu."), ("Guru memeriksa buku.", "Buku diperiksa oleh guru."),
      ("Ayah membaiki kereta.", "Kereta dibaiki oleh ayah."), ("Siti menulis surat.", "Surat ditulis oleh Siti."), ("Polis menangkap pencuri itu.", "Pencuri itu ditangkap oleh polis."),
      ("Kakak menyapu lantai.", "Lantai disapu oleh kakak."), ("Petani menanam padi.", "Padi ditanam oleh petani."), ("Doktor merawat pesakit.", "Pesakit dirawat oleh doktor."),
      ("Adik memakan kek itu.", "Kek itu dimakan oleh adik."), ("Datuk membaca akhbar.", "Akhbar dibaca oleh datuk."), ("Pengawas menutup pintu kelas.", "Pintu kelas ditutup oleh pengawas.")]
AP2 = [("Saya membeli buku.", "Buku saya beli."), ("Kami menghias kelas.", "Kelas kami hias."), ("Awak mencuci pinggan.", "Pinggan awak cuci."),
       ("Kita menanam pokok.", "Pokok kita tanam."), ("Saya menulis cerita itu.", "Cerita itu saya tulis."), ("Kami mengecat pagar.", "Pagar kami cat.")]


def pasif_q(R):
    a, p = R.choice(AP + AP2)
    words = p.rstrip(".").split()
    bad = ["%s di%s oleh %s." % (words[0], words[-1], words[1]) if " oleh " not in p else p.replace(" oleh ", " ke "),
           a.replace("me", "di", 1), p.replace("di", "me", 1) if " oleh " in p else "%s di%s %s." % (words[0], words[-1], words[1])]
    if " oleh " not in p:
        bad[0] = "%s di%s oleh %s." % (words[0], words[-1], words[1])
    bad = [x for x in dict.fromkeys(bad) if x != p]
    ws = B.pick4(R, p, bad + [a])
    return it("Apakah ayat pasif bagi: %s" % a, p, ws, "Ayat pasif: %s" % p) if ws else None


def aktif_q(R):
    a, p = R.choice(AP)
    ws = B.pick4(R, a, [p, a.replace(" me", " di", 1), p.replace(" di", " me", 1)])
    return it("Apakah ayat aktif bagi: %s" % p, a, ws, "Ayat aktif: %s" % a) if ws else None


APG = {"ayat aktif": [a for a, _ in AP[:9]], "ayat pasif": [p for _, p in AP[:9]] + ["Buku saya beli.", "Kelas kami hias."]}
ISTANA = [("santap", "makan"), ("beradu", "tidur"), ("bersiram", "mandi"), ("mangkat", "meninggal dunia"), ("gering", "sakit"), ("bersemayam", "tinggal atau duduk"),
          ("berangkat", "pergi"), ("titah", "perintah atau kata-kata raja"), ("murka", "marah"), ("bonda", "ibu"), ("ayahanda", "ayah"), ("anakanda", "anak"),
          ("adinda", "adik"), ("kekanda", "kakak atau abang"), ("berputera", "melahirkan anak lelaki"), ("bercemar duli", "turun atau datang ke tempat rakyat"),
          ("junjung kasih", "terima kasih"), ("tuanku", "panggilan kepada raja"), ("beta", "saya (raja bercakap)"), ("patik", "saya (rakyat bercakap dengan raja)")]
ISTGAP = [("Sultan sedang ___ di istana. (makan)", "santap", ["makan", "beradu", "bersiram"], "Bahasa istana untuk makan: santap."),
          ("Baginda ___ awal malam tadi. (tidur)", "beradu", ["tidur", "santap", "mangkat"], "Bahasa istana untuk tidur: beradu."),
          ("Sultan ___ ke Pahang pagi ini. (pergi)", "berangkat", ["pergi", "bersiram", "gering"], "Bahasa istana untuk pergi: berangkat."),
          ("Raja itu sedang ___. (sakit)", "gering", ["sakit", "murka", "beradu"], "Bahasa istana untuk sakit: gering."),
          ("Baginda ___ di kolam istana. (mandi)", "bersiram", ["mandi", "santap", "berangkat"], "Bahasa istana untuk mandi: bersiram."),
          ("Seluruh negeri berkabung apabila sultan ___. (meninggal dunia)", "mangkat", ["mati", "gering", "beradu"], "Bahasa istana untuk meninggal dunia: mangkat."),
          ("Sultan ___ apabila mendengar berita buruk itu. (marah)", "murka", ["marah", "santap", "bersiram"], "Bahasa istana untuk marah: murka."),
          ("Rakyat mendengar ___ baginda dengan teliti. (perintah)", "titah", ["perintah", "murka", "santap"], "Bahasa istana untuk perintah raja: titah."),
          ("“___ menjunjung titah, tuanku,” kata Bendahara.", "Patik", ["Saya", "Beta", "Aku"], "Rakyat bercakap dengan raja: patik."),
          ("“___ amat gembira hari ini,” titah sultan.", "Beta", ["Patik", "Saya", "Hamba"], "Raja menyebut dirinya: beta."),
          ("Baginda ___ di istana lama di Kuala Kangsar. (tinggal)", "bersemayam", ["tinggal", "berangkat", "beradu"], "Bahasa istana untuk tinggal: bersemayam."),
          ("Ampun ___, patik mohon izin. (panggilan raja)", "tuanku", ["encik", "tuan", "cikgu"], "Panggilan kepada raja: tuanku.")]
ISTG = {"bahasa istana": ["santap", "beradu", "bersiram", "mangkat", "gering", "bersemayam", "berangkat", "titah", "murka", "patik", "beta"],
        "bahasa biasa": ["makan", "tidur", "mandi", "meninggal dunia", "sakit", "tinggal", "pergi", "perintah", "marah", "saya", "kata"]}
CA = [("Ali berkata, “Saya suka membaca.”", "Ali berkata bahawa dia suka membaca."), ("Ibu berkata, “Saya akan ke pasar.”", "Ibu berkata bahawa dia akan ke pasar."),
      ("Cikgu berkata, “Kamu mesti belajar bersungguh-sungguh.”", "Cikgu berkata bahawa kami mesti belajar bersungguh-sungguh."),
      ("Siti berkata, “Saya sudah makan.”", "Siti berkata bahawa dia sudah makan."), ("Ayah berkata, “Saya penat hari ini.”", "Ayah berkata bahawa dia penat hari itu."),
      ("Abu berkata, “Saya akan pulang esok.”", "Abu berkata bahawa dia akan pulang keesokan harinya."),
      ("Kakak berkata, “Saya sedang membaca.”", "Kakak berkata bahawa dia sedang membaca."), ("Datuk berkata, “Saya dahulu seorang askar.”", "Datuk berkata bahawa dia dahulu seorang askar."),
      ("Mei Ling berkata, “Saya tinggal di Ipoh.”", "Mei Ling berkata bahawa dia tinggal di Ipoh."), ("Ravi berkata, “Saya suka bermain hoki.”", "Ravi berkata bahawa dia suka bermain hoki."),
      ("Adik berkata, “Saya mahu aiskrim.”", "Adik berkata bahawa dia mahu aiskrim."),
      ("Hassan berkata, “Saya akan menyertai pertandingan itu.”", "Hassan berkata bahawa dia akan menyertai pertandingan itu."),
      ("Nenek berkata, “Saya rindu akan cucu-cucu.”", "Nenek berkata bahawa dia rindu akan cucu-cucu."),
      ("Aminah berkata, “Saya belum siap membuat kerja rumah.”", "Aminah berkata bahawa dia belum siap membuat kerja rumah."),
      ("Pak Cik Lim berkata, “Saya menjual sayur di pasar.”", "Pak Cik Lim berkata bahawa dia menjual sayur di pasar."),
      ("Kumar berkata, “Saya sudah membaca buku itu.”", "Kumar berkata bahawa dia sudah membaca buku itu."),
      ("Puan Rosnah berkata, “Saya akan bercuti minggu depan.”", "Puan Rosnah berkata bahawa beliau akan bercuti minggu berikutnya."),
      ("Abang berkata, “Saya mahu menjadi jurutera.”", "Abang berkata bahawa dia mahu menjadi jurutera."),
      ("Farah berkata, “Saya takut akan gelap.”", "Farah berkata bahawa dia takut akan gelap."), ("Guru besar berkata, “Saya bangga dengan kejayaan kamu.”", "Guru besar berkata bahawa beliau bangga dengan kejayaan kami.")]


def pindah_q(R):
    a, p = R.choice(CA)
    bad = [p.replace("bahawa dia", "bahawa saya").replace("bahawa beliau", "bahawa saya"), p.replace(" bahawa ", ", “") + "”", a.replace(", “", " ").replace("”", "")]
    bad += [p.replace(" bahawa", "")]
    ws = B.pick4(R, p, [x for x in bad if x != p])
    return it("Tukarkan kepada cakap pindah: %s" % a, p, ws, "Cakap pindah: %s Kata ganti nama saya bertukar menjadi dia." % p) if ws else None


def ajuk_q(R):
    a, p = R.choice(CA)
    bad = [a.replace("“", "").replace("”", ""), a.replace(", “Saya", ", “Dia"), a.replace("“", "‘").replace("”", "’") .replace(",", "")]
    ws = B.pick4(R, a, [x for x in bad if x != a])
    return it("Tukarkan kepada cakap ajuk: %s" % p, a, ws, "Cakap ajuk memetik kata-kata asal dalam tanda petikan: %s" % a) if ws else None


CAR = [("cakap ajuk", "kata-kata asal seseorang yang ditulis dalam tanda petikan"), ("cakap pindah", "kata-kata seseorang yang disampaikan semula tanpa tanda petikan"),
       ("tanda petikan", "tanda “ ” yang mengapit kata-kata asal"), ("bahawa", "kata hubung yang biasa digunakan dalam cakap pindah"),
       ("saya → dia", "perubahan kata ganti nama orang pertama dalam cakap pindah"), ("kamu → kami", "perubahan kata ganti nama orang kedua dalam cakap pindah"),
       ("hari ini → hari itu", "perubahan keterangan waktu dalam cakap pindah"), ("tanda koma", "diletakkan sebelum tanda petikan pembuka dalam cakap ajuk"),
       ("huruf besar", "digunakan pada perkataan pertama di dalam tanda petikan")]
PINJ = [("agama", "Sanskrit"), ("bahasa", "Sanskrit"), ("raja", "Sanskrit"), ("syurga", "Sanskrit"), ("istana", "Sanskrit"), ("dosa", "Sanskrit"), ("guru", "Sanskrit"),
        ("kitab", "Arab"), ("ilmu", "Arab"), ("hukum", "Arab"), ("adil", "Arab"), ("masjid", "Arab"), ("kertas", "Arab"), ("waktu", "Arab"),
        ("almari", "Portugis"), ("bendera", "Portugis"), ("garpu", "Portugis"), ("jendela", "Portugis"), ("meja", "Portugis"), ("minggu", "Portugis"),
        ("televisyen", "Inggeris"), ("komputer", "Inggeris"), ("bas", "Inggeris"), ("teksi", "Inggeris"), ("doktor", "Inggeris"), ("polis", "Inggeris"),
        ("teh", "Cina"), ("kicap", "Cina"), ("tauhu", "Cina"), ("cawan", "Cina"), ("mi", "Cina"), ("kedai", "Tamil"), ("kapal", "Tamil"), ("mempelai", "Tamil"), ("kolam", "Tamil")]
PINJG = {"kata pinjaman bahasa Arab": [k for k, v in PINJ if v == "Arab"], "kata pinjaman bahasa Sanskrit": [k for k, v in PINJ if v == "Sanskrit"],
         "kata pinjaman bahasa Portugis": [k for k, v in PINJ if v == "Portugis"], "kata pinjaman bahasa Inggeris": [k for k, v in PINJ if v == "Inggeris"]}
EJAAN = [("televisyen", ["televisi", "television", "telivisyen"]), ("universiti", ["universitas", "university", "univesiti"]), ("aktiviti", ["aktivitas", "activiti", "aktivity"]),
         ("kualiti", ["kualitas", "quality", "kwaliti"]), ("teksi", ["taksi", "taxi", "teksy"]), ("polis", ["polisi", "police", "pulis"]), ("sistem", ["sistim", "system", "sitem"]),
         ("komputer", ["computer", "kompyuter", "kumputer"]), ("kerana", ["karena", "kerna", "kerena"]), ("wang", ["uang", "wangg", "uwang"]),
         ("sains", ["sains-sains", "science", "sain"]), ("pejabat", ["kantor", "pejebat", "pajabat"]), ("matematik", ["matematika", "mathematik", "metematik"]),
         ("fizik", ["fisika", "physic", "fisik"]), ("kimia", ["chemia", "kemia", "kimiah"]), ("insurans", ["asuransi", "insurance", "insuran"]),
         ("bajet", ["budget", "bajit", "baget"]), ("kafeteria", ["cafeteria", "kafetaria", "kapeteria"]), ("organisasi", ["organization", "organisasy", "orgenisasi"]),
         ("muzium", ["museum", "musium", "muziam"]), ("zoo", ["kebun binatang", "zuu", "zooh"]), ("ekonomi", ["economy", "ekonomy", "ikonomi"]),
         ("klinik", ["clinic", "klinic", "kelinik"]), ("program", ["programme", "progrem", "porgram"]), ("statistik", ["statistika", "statistic", "setatistik"])]
WAC = [("pertama", "menyusun isi"), ("seterusnya", "menyusun isi"), ("akhir sekali", "menyusun isi"), ("selain itu", "menambah isi"),
       ("di samping itu", "menambah isi"), ("tambahan pula", "menambah isi"), ("oleh itu", "menunjukkan akibat"), ("oleh sebab itu", "menunjukkan akibat"),
       ("akibatnya", "menunjukkan akibat"), ("namun begitu", "menunjukkan pertentangan"), ("walau bagaimanapun", "menunjukkan pertentangan"),
       ("sebaliknya", "menunjukkan pertentangan"), ("contohnya", "memberi contoh"), ("misalnya", "memberi contoh"), ("kesimpulannya", "membuat kesimpulan"),
       ("konklusinya", "membuat kesimpulan"), ("tuntasnya", "membuat kesimpulan")]
WACG = {"penanda wacana menambah isi": [k for k, v in WAC if v == "menambah isi"], "penanda wacana kesimpulan": [k for k, v in WAC if v == "membuat kesimpulan"],
        "penanda wacana pertentangan": [k for k, v in WAC if v == "menunjukkan pertentangan"], "penanda wacana akibat": [k for k, v in WAC if v == "menunjukkan akibat"],
        "penanda wacana contoh": [k for k, v in WAC if v == "memberi contoh"]}
WACGAP = [("Kita perlu bersenam. ___, kita juga perlu makan makanan seimbang.", "Selain itu", ["Kesimpulannya", "Sebaliknya", "Contohnya"], "Menambah isi: selain itu."),
          ("Dia tidak belajar. ___, dia gagal dalam ujian.", "Akibatnya", ["Contohnya", "Selain itu", "Pertama"], "Menunjukkan akibat: akibatnya."),
          ("Banyak buah tempatan yang sedap. ___, durian dan manggis.", "Contohnya", ["Akibatnya", "Kesimpulannya", "Namun begitu"], "Memberi contoh: contohnya."),
          ("Hujan turun lebat. ___, perlawanan tetap diteruskan.", "Namun begitu", ["Oleh itu", "Contohnya", "Selain itu"], "Pertentangan: namun begitu."),
          ("___, semua pihak perlu bekerjasama menjaga alam sekitar.", "Kesimpulannya", ["Contohnya", "Pertama", "Sebaliknya"], "Membuat kesimpulan: kesimpulannya."),
          ("Jalan raya licin. ___, pemandu mesti berhati-hati.", "Oleh itu", ["Contohnya", "Sebaliknya", "Pertama"], "Menunjukkan akibat: oleh itu."),
          ("___, kita perlu menentukan tajuk karangan.", "Pertama", ["Kesimpulannya", "Akibatnya", "Sebaliknya"], "Menyusun isi: pertama."),
          ("Membaca menambah ilmu. ___, membaca juga mengurangkan tekanan.", "Di samping itu", ["Akibatnya", "Kesimpulannya", "Contohnya"], "Menambah isi: di samping itu."),
          ("Ramai orang menyangka dia sombong. ___, dia seorang yang peramah.", "Sebaliknya", ["Oleh itu", "Selain itu", "Contohnya"], "Pertentangan: sebaliknya."),
          ("Kilang itu membuang sisa ke sungai. ___, ikan-ikan mati.", "Akibatnya", ["Contohnya", "Pertama", "Namun begitu"], "Menunjukkan akibat: akibatnya."),
          ("___, kita hendaklah menjaga kesihatan.", "Tuntasnya", ["Contohnya", "Pertama", "Sebaliknya"], "Membuat kesimpulan: tuntasnya."),
          ("Banyak sukan boleh dimainkan. ___, badminton dan bola sepak.", "Misalnya", ["Akibatnya", "Namun begitu", "Kesimpulannya"], "Memberi contoh: misalnya."),
          ("Kita perlu menjimatkan air. ___, kita perlu menjimatkan elektrik.", "Tambahan pula", ["Akibatnya", "Sebaliknya", "Contohnya"], "Menambah isi: tambahan pula."),
          ("Dia sudah berlatih. ___, dia tetap kalah dalam perlawanan itu.", "Walau bagaimanapun", ["Oleh itu", "Contohnya", "Selain itu"], "Pertentangan: walau bagaimanapun."),
          ("Hujan turun berhari-hari. ___, banjir berlaku.", "Oleh sebab itu", ["Contohnya", "Sebaliknya", "Pertama"], "Akibat: oleh sebab itu."),
          ("___, kita kumpulkan bahan untuk eksperimen.", "Pertama", ["Kesimpulannya", "Akibatnya", "Sebaliknya"], "Menyusun isi: pertama."),
          ("Kita sudah menulis isi. ___, kita perlu menyemak ejaan.", "Seterusnya", ["Contohnya", "Akibatnya", "Sebaliknya"], "Menyusun isi: seterusnya."),
          ("___, kita bentangkan hasil kerja di hadapan kelas.", "Akhir sekali", ["Contohnya", "Sebaliknya", "Akibatnya"], "Menyusun isi: akhir sekali.")]
SYAIR = [("syair", "puisi tradisional empat baris serangkap dengan rima aaaa"), ("gurindam", "puisi tradisional dua baris serangkap dengan rima aa"),
         ("pantun", "puisi tradisional empat baris serangkap dengan rima abab"), ("seloka", "puisi tradisional yang berisi sindiran atau jenaka"),
         ("sajak", "puisi moden yang bebas daripada ikatan bentuk"), ("Gurindam Dua Belas", "gurindam terkenal karya Raja Ali Haji"),
         ("Syair Siti Zubaidah", "syair cerita yang terkenal"), ("syarat dan jawab", "dua baris gurindam: baris pertama syarat, baris kedua jawapan")]
SYAIRG = {"ciri syair": ["rima akhir aaaa", "keempat-empat baris ialah maksud", "biasanya bercerita", "tiada pembayang", "sering dibaca berlagu panjang"],
          "ciri gurindam": ["dua baris serangkap", "rima akhir aa", "baris pertama ialah syarat", "baris kedua ialah jawapan", "berisi nasihat dan agama"],
          "ciri pantun": ["rima akhir abab", "ada pembayang", "dua baris terakhir ialah maksud", "digunakan ketika berbalas", "pembayang biasanya tentang alam"]}


def UNITS(grade):
    return {"year-4": _y4, "year-5": _y5, "year-6": _y6}[grade]()


def _y4():
    return [
        I("G", "kata-tanya-dan-kata-perintah", "Kata tanya, kata perintah dan kata seru", "Kata tanya", "Kata tanya, kata perintah dan kata seru dalam ayat.", "siapa, bila, mengapa, sila, jangan dan wah",
          "Kata tanya membentuk ayat tanya", "Siapa untuk orang, bila untuk waktu, di mana untuk tempat. Kata perintah: sila, tolong, jangan, mari.",
          ["Kata tanya digunakan untuk bertanya: siapa, apa, bila, di mana, mengapa, bagaimana, berapa.", "Partikel -kah boleh ditambah: siapakah, bilakah.",
           "Kata perintah digunakan untuk menyuruh atau melarang: sila, tolong, jangan, mari, harap, minta. Kata seru melahirkan perasaan: wah, aduh, amboi."],
          [("___ awak lewat? Bas rosak.", ["Jawapannya sebab."], "Mengapakah"), ("___ buang sampah di sini.", ["Ayat ini melarang."], "Jangan")],
          [("Siapakah warna kegemaran awak?", "Apakah warna kegemaran awak?"), ("Bilakah awak tinggal?", "Di manakah awak tinggal?"), ("Sila bising.", "Jangan bising.")],
          [("Bila kita menggunakan -kah?", "Partikel -kah menegaskan kata tanya dalam ayat tanya: siapakah, bilakah."), ("Apakah beza sila dan tolong?", "Sila menjemput, tolong meminta bantuan.")],
          lambda K: S5(K, [("Kata tanya yang sesuai", [(K.F(B.gap, KTGAP), 20)]), ("Kegunaan", KT, "Kata tanya {k} digunakan untuk …", "Kata tanya manakah digunakan untuk {v}?"),
                           ("Golongan kata", KP, "Yang manakah {g}?", "Yang manakah bukan {g}?")],
                       ["Siapa bertanya tentang orang.", "Bila bertanya tentang waktu.", "Jangan ialah kata perintah larangan.", "Wah ialah kata seru.", "Mengapa bertanya tentang sebab."],
                       [("Bila bertanya tentang tempat.", "Bila bertanya tentang waktu."), ("Siapa bertanya tentang benda.", "Siapa bertanya tentang orang."),
                        ("Jangan ialah kata tanya.", "Jangan ialah kata perintah."), ("Aduh ialah kata perintah.", "Aduh ialah kata seru."), ("Berapa bertanya tentang cara.", "Berapa bertanya tentang bilangan.")],
                       "kata tanya dan kata perintah", mix=[(K.F(B.gap, KTGAP), 4), (K.F(B.gap, KPGAP), 6), (K.G(KP, "Yang manakah {g}?", "Yang manakah bukan {g}?"), 10)])),
        I("G", "imbuhan-akhiran-dan-apitan", "Imbuhan akhiran dan apitan", "Akhiran dan apitan", "Akhiran -an, -kan, -i dan apitan ke-…-an, pe-…-an, per-…-an dan ber-…-an.",
          "makanan, bacakan, kebersihan dan pemandangan", "Bersih → kebersihan", "Akhiran ditambah di belakang kata dasar. Apitan ditambah di depan dan di belakang serentak.",
          ["Akhiran -an membentuk kata nama: makan → makanan, tulis → tulisan.", "Akhiran -kan dan -i membentuk kata kerja: bacakan, hormati.",
           "Apitan ditambah di depan dan belakang: ke-…-an (kebersihan), pe-…-an (pemandangan), per-…-an (perjalanan), ber-…-an (berlarian)."],
          [("ke- + selamat + -an", ["Apitan ke-…-an."], "keselamatan"), ("Jenis imbuhan pada pemandangan?", ["Pe- di depan, -an di belakang."], "apitan pe-…-an")],
          [("kebersihkan", "kebersihan"), ("penandingan", "pertandingan"), ("hormatkan ibu bapa", "hormati ibu bapa")],
          [("Apakah beza -kan dan -i?", "Kedua-duanya membentuk kata kerja; -kan sering bermaksud untuk orang lain (bacakan), -i sering bermaksud pada sesuatu (dekati)."),
           ("Adakah pe- dan per- sama?", "Tidak. Pandang → pemandangan, tetapi tanding → pertandingan.")],
          lambda K: S5(K, [("Pilih bentuk yang betul", [(K.F(B.gap, IMBGAP), 14), (K.G(APITG, "Perkataan berimbuhan manakah mempunyai {g}?", "Perkataan berimbuhan manakah tidak mempunyai {g}?"), 6)]), ("Jenis apitan", APITG, "Perkataan manakah mempunyai {g}?", "Perkataan manakah tidak mempunyai {g}?"),
                           ("Akhiran", AKH + AKHK, "Apakah bentuk berimbuhan bagi {k} dalam senarai ini?", "Apakah kata dasar bagi {v}?")],
                       ["Kebersihan mempunyai apitan ke-…-an.", "Makanan mempunyai akhiran -an.", "Hormati mempunyai akhiran -i.", "Pertandingan mempunyai apitan per-…-an.",
                        "Apitan ditambah di depan dan di belakang kata dasar."],
                       [("Kebersihan mempunyai awalan sahaja.", "Ia mempunyai apitan ke-…-an."), ("Hormati mempunyai akhiran -kan.", "Ia mempunyai akhiran -i."),
                        ("Pertandingan berasal daripada pe- + tanding.", "Ia berasal daripada per- + tanding + -an."), ("Apitan ditambah di depan sahaja.", "Apitan ditambah di depan dan belakang."),
                        ("Makanan ialah kata kerja.", "Makanan ialah kata nama.")], "imbuhan akhiran dan apitan",
                       mix=[(K.F(B.gap, IMBGAP), 2), (K.G(APITG, "Perkataan manakah mempunyai {g}?", "Perkataan manakah tidak mempunyai {g}?"), 10),
                            (K.P(AKH + AKHK, "Apakah bentuk berimbuhan bagi {k} dalam senarai ini?", "Apakah kata dasar bagi {v}?"), 8)])),
        I("S", "peribahasa", "Peribahasa", "Peribahasa", "Peribahasa Melayu yang lazim dan maksudnya.", "bagai aur dengan tebing, sediakan payung sebelum hujan",
          "Peribahasa memberi nasihat secara halus", "Peribahasa ialah susunan kata yang tetap dengan makna tersirat. Ia memberi nasihat dan pengajaran.",
          ["Peribahasa ialah ungkapan tetap yang membawa makna kiasan.", "Banyak peribahasa menggunakan alam: aur, tebing, pinang, katak. Bayangkan gambarnya untuk memahami maksud.",
           "Gunakan peribahasa dalam karangan supaya bahasa lebih indah."],
          [("Maksud bagai aur dengan tebing?", ["Aur (buluh) tumbuh di tebing sungai dan menahan tanah."], "saling membantu"), ("Peribahasa untuk bersedia lebih awal?", ["Payung disediakan sebelum hujan."], "sediakan payung sebelum hujan")],
          [("sediakan hujan sebelum payung", "sediakan payung sebelum hujan"), ("seperti kacang lupakan kulit = suka kacang", "= lupa asal usul"),
           ("bagai pinang dibelah dua = bergaduh", "= sangat sepadan")],
          [("Apakah beza peribahasa dan simpulan bahasa?", "Simpulan bahasa pendek, biasanya dua perkataan. Peribahasa lebih panjang dan sering memberi nasihat."),
           ("Mengapa peribahasa menggunakan alam?", "Masyarakat Melayu dahulu dekat dengan alam, jadi mereka menggunakan alam sebagai perbandingan.")],
          lambda K: S5(K, [("Maksud peribahasa", PERI, "Apakah maksud peribahasa {k}?", "Peribahasa manakah bermaksud {v}?"),
                           ("Peribahasa dalam ayat", [(K.F(B.gap, PERIGAP), 12), (K.P(SIMP_, "Apakah maksud simpulan bahasa {k}?", "Simpulan bahasa manakah bermaksud {v}?"), 8)]),
                           ("Lagi maksud", PERI[::-1], "Peribahasa {k} bermaksud …", "Pilih peribahasa yang tepat untuk maksud ini: {v}.")],
                       ["Bagai aur dengan tebing bermaksud saling membantu.", "Peribahasa mempunyai makna kiasan.", "Sediakan payung sebelum hujan bermaksud bersedia awal.",
                        "Harapkan pagar, pagar makan padi bermaksud orang yang dipercayai berkhianat.", "Seperti katak di bawah tempurung bermaksud berpengetahuan sempit."],
                       [("Seperti kacang lupakan kulit bermaksud rajin.", "Ia bermaksud lupa asal usul."), ("Bagai pinang dibelah dua bermaksud bergaduh.", "Ia bermaksud sangat sepadan."),
                        ("Peribahasa difahami secara bersurat sahaja.", "Peribahasa mempunyai makna tersirat."), ("Ada gula, ada semut bermaksud suka makanan manis.", "Ia bermaksud tempat yang mendatangkan rezeki didatangi ramai."),
                        ("Malu bertanya sesat jalan bermaksud jangan bertanya.", "Ia bermaksud tidak bertanya akan merugikan diri.")], "peribahasa",
                       mix=[(K.P(PERI, "Apakah maksud peribahasa {k}?", "Peribahasa manakah bermaksud {v}?"), 10), (K.P(PERI[::-1], "Peribahasa {k} bermaksud …", "Pilih peribahasa yang tepat untuk maksud ini: {v}."), 10)])),
        I("S", "pantun", "Pantun", "Pantun", "Bentuk pantun empat kerat: pembayang, maksud, rima abab dan jenis pantun.", "pembayang, maksud, rima dan jenis pantun",
          "Dua baris pembayang, dua baris maksud", "Pantun empat kerat ada pembayang (baris 1 dan 2) dan maksud (baris 3 dan 4). Rimanya abab.",
          ["Pantun ialah puisi tradisional Melayu. Pantun empat kerat mempunyai empat baris serangkap.",
           "Dua baris pertama ialah pembayang, biasanya tentang alam. Dua baris terakhir ialah maksud yang hendak disampaikan.",
           "Rima akhir pantun ialah abab: baris 1 berima dengan baris 3, baris 2 dengan baris 4. Setiap baris ada lapan hingga dua belas suku kata."],
          [("Baris manakah ialah maksud?", ["Pantun empat kerat."], "baris ketiga dan keempat"), ("Apakah rima pantun empat kerat?", ["Baris 1 dan 3 berima."], "abab")],
          [("pembayang ialah dua baris terakhir", "pembayang ialah dua baris pertama"), ("rima pantun ialah aaaa", "rima pantun ialah abab"), ("pantun ada sepuluh baris", "pantun biasa ada empat baris")],
          [("Mengapa ada pembayang?", "Pembayang menyediakan bunyi dan suasana sebelum maksud disampaikan."), ("Siapakah pencipta pantun?", "Pantun ialah warisan lisan masyarakat Melayu; penciptanya tidak diketahui.")],
          lambda K: S5(K, [("Unsur pantun", PANR, "Apakah {k}?", "Apakah istilah untuk {v}?"),
                           ("Pembayang atau maksud?", PANG, "Baris manakah ialah {g}?", "Baris manakah bukan {g}?"),
                           ("Baris yang berima", PANRIM, "Baris manakah berima dengan: {k}?", "Baris manakah berima dengan: {v}?")],
                       ["Pantun empat kerat ada empat baris.", "Dua baris pertama ialah pembayang.", "Rima pantun ialah abab.", "Dua baris terakhir ialah maksud.", "Pantun ialah puisi tradisional."],
                       [("Pembayang ialah dua baris terakhir.", "Pembayang ialah dua baris pertama."), ("Rima pantun ialah aaaa.", "Rima pantun ialah abab."),
                        ("Pantun ialah puisi moden.", "Pantun ialah puisi tradisional."), ("Maksud ialah baris pertama dan kedua.", "Maksud ialah baris ketiga dan keempat."),
                        ("Pantun tidak berima.", "Pantun berima abab.")], "pantun",
                       mix=[(K.P(PANR, "Apakah {k}?", "Apakah istilah untuk {v}?"), 6), (K.G(PANG, "Baris manakah ialah {g}?", "Baris manakah bukan {g}?"), 6),
                            (K.P(PANRIM, "Baris manakah berima dengan: {k}?", "Baris manakah berima dengan: {v}?"), 6), (K.F(pantun_jenis), 2)])),
    ]


SIMP_ = [("buah hati", "orang yang sangat disayangi"), ("ringan tulang", "rajin bekerja"), ("berat tulang", "malas bekerja"), ("panjang tangan", "suka mencuri"),
         ("kepala batu", "degil"), ("cakar ayam", "tulisan yang buruk"), ("anak emas", "orang yang paling disayangi"), ("kaki ayam", "tidak memakai kasut"),
         ("tangan terbuka", "pemurah"), ("mulut murai", "suka bercakap banyak"), ("naik darah", "sangat marah"), ("ulat buku", "suka membaca")]


def _y5():
    return [
        I("G", "jenis-ayat", "Jenis ayat", "Jenis ayat", "Ayat penyata, ayat tanya, ayat perintah dan ayat seruan.", "penyata, tanya, perintah (suruhan, larangan, silaan, permintaan) dan seruan",
          "Empat jenis ayat", "Ayat penyata memberi maklumat, ayat tanya bertanya, ayat perintah menyuruh atau melarang, ayat seruan melahirkan perasaan.",
          ["Ayat penyata menyatakan sesuatu: Ali pergi ke sekolah.", "Ayat tanya bertanya sesuatu dan berakhir dengan tanda soal.",
           "Ayat perintah ada empat jenis: suruhan, larangan, silaan dan permintaan. Ayat seruan melahirkan perasaan dengan kata seru seperti wah dan aduh."],
          [("Jenis ayat: Jangan bising.", ["Ayat ini melarang."], "ayat perintah (larangan)"), ("Jenis ayat: Wah, cantiknya!", ["Ada kata seru wah."], "ayat seruan")],
          [("Sila duduk ialah ayat seruan", "ialah ayat perintah (silaan)"), ("Di manakah awak tinggal. (noktah)", "Di manakah awak tinggal?"), ("Aduh, sakitnya? (tanda soal)", "Aduh, sakitnya!")],
          [("Adakah ayat perintah selalu kasar?", "Tidak. Ayat silaan dan permintaan sopan: Sila duduk, Tolong bantu saya."), ("Bolehkah ayat tanya tanpa kata tanya?", "Boleh, dengan adakah: Adakah awak sudah makan?")],
          lambda K: S5(K, [("Jenis ayat", AYAT, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"), ("Ayat perintah", PERG, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"),
                           ("Istilah", AYATR, "Apakah {k}?", "Apakah istilah untuk {v}?")],
                       ["Ayat penyata berakhir dengan noktah.", "Ayat tanya berakhir dengan tanda soal.", "Jangan bising ialah ayat larangan.", "Sila duduk ialah ayat silaan.",
                        "Ayat seruan melahirkan perasaan."],
                       [("Sila duduk ialah ayat larangan.", "Ia ialah ayat silaan."), ("Ayat seruan berakhir dengan noktah.", "Ia berakhir dengan tanda seru."),
                        ("Jangan bising ialah ayat penyata.", "Ia ialah ayat perintah."), ("Ayat tanya mesti ada kata siapa.", "Kata tanya lain juga boleh digunakan."),
                        ("Tolong tutup pintu ialah ayat seruan.", "Ia ialah ayat permintaan.")], "jenis ayat")),
        I("G", "ayat-tunggal-dan-ayat-majmuk", "Subjek, predikat, ayat tunggal dan ayat majmuk", "Ayat majmuk", "Subjek dan predikat, ayat tunggal dan ayat majmuk.", "subjek, predikat dan menggabungkan ayat",
          "Subjek + predikat = ayat", "Ayat tunggal ada satu subjek dan satu predikat. Ayat majmuk menggabungkan dua ayat dengan kata hubung.",
          ["Ayat terdiri daripada subjek (yang diterangkan) dan predikat (yang menerangkan): Ali | bermain bola.",
           "Ayat tunggal ada satu subjek dan satu predikat. Ayat majmuk terbina daripada dua ayat atau lebih yang digabungkan.",
           "Kita menggabungkan ayat dengan kata hubung seperti dan, tetapi, kerana, supaya, sambil dan apabila."],
          [("Apakah subjek dalam: Kucing itu tidur?", ["Siapa yang tidur?"], "kucing itu"), ("Gabungkan: Ibu memasak. Ibu menyanyi.", ["Dua perbuatan serentak."], "Ibu memasak sambil menyanyi.")],
          [("Bermain bola Ali. (susunan biasa)", "Ali bermain bola."), ("Dia lapar tetapi belum makan.", "Dia lapar kerana belum makan."), ("ayat tunggal ada dua predikat", "ayat tunggal ada satu predikat")],
          [("Adakah ayat majmuk mesti panjang?", "Tidak. Ia hanya perlu menggabungkan dua ayat, contohnya Ibu memasak sambil menyanyi."), ("Bagaimana mencari subjek?", "Tanya siapa atau apa yang diterangkan.")],
          lambda K: S5(K, [("Subjek dan predikat", [(K.F(B.mark_find, SPRED, {"s": "subjek", "p": "predikat"}), 20)]),
                           ("Tunggal atau majmuk?", MAJ, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"),
                           ("Gabungkan ayat", [(K.F(gab_q), 10), (K.F(B.gap, HUBG_), 10)])],
                       ["Ayat terdiri daripada subjek dan predikat.", "Ayat tunggal ada satu subjek dan satu predikat.", "Ayat majmuk menggabungkan dua ayat.", "Kata hubung digunakan untuk membina ayat majmuk.",
                        "Dalam Ali bermain bola, Ali ialah subjek."],
                       [("Ayat tunggal mempunyai dua predikat.", "Ayat tunggal mempunyai satu predikat."), ("Subjek ialah bahagian yang menerangkan.", "Predikat ialah bahagian yang menerangkan."),
                        ("Ayat majmuk tidak ada kata hubung.", "Ayat majmuk biasanya ada kata hubung."), ("Dalam Ali bermain bola, bola ialah subjek.", "Ali ialah subjek."),
                        ("Ibu memasak sambil menyanyi ialah ayat tunggal.", "Ia ialah ayat majmuk.")], "ayat tunggal dan ayat majmuk",
                       mix=[(K.F(B.mark_find, SPRED, {"s": "subjek", "p": "predikat"}), 10), (K.G(MAJ, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"), 6), (K.F(gab_q), 2), (K.F(B.gap, HUBG_), 2)])),
        I("G", "ayat-aktif-dan-ayat-pasif", "Ayat aktif dan ayat pasif", "Ayat pasif", "Menukar ayat aktif kepada ayat pasif dan sebaliknya.", "Ali menendang bola → Bola ditendang oleh Ali",
          "Ali menendang bola – Bola ditendang oleh Ali", "Ayat aktif mengutamakan pelaku. Ayat pasif mengutamakan benda yang dikenai perbuatan; kata kerja menerima di-.",
          ["Ayat aktif: subjek melakukan perbuatan. Ali menendang bola. Kata kerja biasanya berawalan meN-.",
           "Ayat pasif: benda yang dikenai perbuatan menjadi subjek. Bola ditendang oleh Ali. Kata kerja menerima awalan di-.",
           "Untuk saya, kami, kita dan awak tidak digunakan di- dan oleh: Buku saya beli."],
          [("Pasifkan: Ibu memasak nasi.", ["Nasi menjadi subjek.", "memasak → dimasak oleh ibu."], "Nasi dimasak oleh ibu."), ("Pasifkan: Saya membeli buku.", ["Ganti nama saya tidak guna di-."], "Buku saya beli.")],
          [("Buku dibeli oleh saya.", "Buku saya beli."), ("Bola ditendang Ali oleh.", "Bola ditendang oleh Ali."), ("Nasi memasak oleh ibu.", "Nasi dimasak oleh ibu.")],
          [("Bolehkah oleh digugurkan?", "Boleh jika pelaku terus mengikut kata kerja: Bola ditendang Ali."), ("Mengapa tidak menulis dibeli oleh saya?", "Bagi kata ganti nama diri pertama dan kedua, bentuknya ialah saya beli, kami beli, awak beli.")],
          lambda K: S5(K, [("Ayat pasif", [(K.F(pasif_q), 14), (K.G(APG, "Ayat manakah ditulis sebagai {g}?", "Ayat manakah tidak ditulis sebagai {g}?"), 6)]), ("Ayat aktif", [(K.F(aktif_q), 10), (K.G(APG, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"), 10)]),
                           ("Aktif atau pasif?", APG, "Yang manakah {g}?", "Yang manakah bukan {g}?")],
                       ["Ayat pasif menggunakan awalan di-.", "Bola ditendang oleh Ali ialah ayat pasif.", "Ayat aktif mengutamakan pelaku.", "Buku saya beli ialah ayat pasif.",
                        "Dalam ayat pasif, benda yang dikenai perbuatan menjadi subjek."],
                       [("Ayat pasif menggunakan awalan meN-.", "Ayat pasif menggunakan di-."), ("Buku dibeli oleh saya ialah bentuk yang betul.", "Yang betul: Buku saya beli."),
                        ("Ali menendang bola ialah ayat pasif.", "Ia ialah ayat aktif."), ("Ayat aktif mengutamakan benda.", "Ayat aktif mengutamakan pelaku."),
                        ("Ayat pasif tidak ada kata kerja.", "Ayat pasif ada kata kerja berawalan di-.")], "ayat aktif dan ayat pasif",
                       mix=[(K.F(pasif_q), 2), (K.F(aktif_q), 2), (K.G(APG, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"), 8), (K.G(APG, "Ayat manakah ditulis sebagai {g}?", "Ayat manakah tidak ditulis sebagai {g}?"), 8)])),
        I("L", "bahasa-istana", "Bahasa istana", "Bahasa istana", "Bahasa istana yang digunakan oleh dan kepada raja.", "santap, beradu, bersiram, titah, patik dan beta",
          "Raja santap, rakyat makan", "Bahasa istana ialah bahasa khas untuk raja dan kerabat diraja: santap (makan), beradu (tidur), gering (sakit).",
          ["Bahasa istana digunakan oleh dan kepada raja serta kerabat diraja.", "Contoh: santap (makan), beradu (tidur), bersiram (mandi), gering (sakit), mangkat (meninggal dunia), berangkat (pergi).",
           "Raja menyebut dirinya beta. Rakyat menyebut dirinya patik dan memanggil raja tuanku."],
          [("Bahasa istana untuk tidur?", ["Raja tidur → baginda …"], "beradu"), ("Rakyat menyebut dirinya …", ["Ketika bercakap dengan raja."], "patik")],
          [("Sultan sedang makan.", "Sultan sedang santap."), ("Raja itu sakit.", "Raja itu gering."), ("Patik amat gembira, titah raja.", "Beta amat gembira, titah raja.")],
          [("Siapakah yang menggunakan bahasa istana?", "Raja, kerabat diraja dan rakyat yang bercakap dengan mereka."), ("Apakah beza titah dan sabda?", "Titah digunakan untuk kata-kata raja. Sabda biasanya untuk Nabi.")],
          lambda K: S5(K, [("Maksud bahasa istana", ISTANA, "Apakah maksud bahasa istana {k}?", "Apakah bahasa istana bagi {v}?"), ("Lengkapkan ayat", [(K.F(B.gap, ISTGAP), 10), (K.G(ISTG, "Dalam {g}, perkataan manakah digunakan?", "Dalam {g}, perkataan manakah tidak digunakan?"), 10)]),
                           ("Istana atau biasa?", ISTG, "Perkataan manakah ialah {g}?", "Perkataan manakah bukan {g}?")],
                       ["Santap bermaksud makan.", "Beradu bermaksud tidur.", "Raja menyebut dirinya beta.", "Rakyat menyebut dirinya patik.", "Mangkat bermaksud meninggal dunia."],
                       [("Santap bermaksud tidur.", "Santap bermaksud makan."), ("Rakyat menyebut dirinya beta.", "Rakyat menyebut dirinya patik."), ("Gering bermaksud marah.", "Gering bermaksud sakit."),
                        ("Bersiram bermaksud pergi.", "Bersiram bermaksud mandi."), ("Murka bermaksud gembira.", "Murka bermaksud marah.")], "bahasa istana",
                       mix=[(K.P(ISTANA, "Apakah maksud bahasa istana {k}?", "Apakah bahasa istana bagi {v}?"), 12), (K.G(ISTG, "Perkataan manakah ialah {g}?", "Perkataan manakah bukan {g}?"), 8)])),
    ]


HUBG_ = [("Kami bersenam ___ badan sihat.", "supaya", ["tetapi", "atau", "walaupun"], "Supaya menunjukkan tujuan."),
         ("Dia gembira ___ mendapat hadiah.", "kerana", ["tetapi", "supaya", "atau"], "Kerana memberi sebab."),
         ("Ayah penat ___ dia tetap bekerja.", "tetapi", ["kerana", "supaya", "atau"], "Tetapi menunjukkan pertentangan."),
         ("Ibu memasak ___ menyanyi.", "sambil", ["supaya", "atau", "walaupun"], "Sambil: dua perbuatan serentak."),
         ("___ loceng berbunyi, murid masuk ke kelas.", "Apabila", ["Walaupun", "Supaya", "Atau"], "Apabila menunjukkan waktu."),
         ("Awak mahu teh ___ kopi?", "atau", ["dan", "kerana", "tetapi"], "Atau memberi pilihan."),
         ("Kakak menyapu lantai ___ abang mencuci kereta.", "manakala", ["supaya", "kerana", "jika"], "Manakala membandingkan dua perkara."),
         ("Kamu boleh bermain ___ kerja rumah sudah siap.", "jika", ["tetapi", "walaupun", "atau"], "Jika menunjukkan syarat."),
         ("___ penat, dia tetap membantu ibu.", "Walaupun", ["Kerana", "Supaya", "Atau"], "Walaupun: bertentangan."),
         ("Siti membaca buku ___ menunggu bas.", "sambil", ["supaya", "walaupun", "atau"], "Sambil: serentak."),
         ("Datuk berehat ___ dia letih.", "kerana", ["tetapi", "atau", "supaya"], "Kerana memberi sebab."),
         ("Bawa air ___ tidak dahaga.", "supaya", ["kerana", "tetapi", "atau"], "Supaya: tujuan.")]


def _y6():
    return [
        I("W", "cakap-ajuk-dan-cakap-pindah", "Cakap ajuk dan cakap pindah", "Cakap ajuk", "Menukar cakap ajuk kepada cakap pindah dan sebaliknya.", "tanda petikan, bahawa dan perubahan kata ganti nama",
          "“Saya suka” → dia suka", "Cakap ajuk memetik kata-kata asal dalam tanda petikan. Dalam cakap pindah, saya menjadi dia dan kita gunakan bahawa.",
          ["Cakap ajuk ialah kata-kata asal seseorang dalam tanda petikan: Ali berkata, “Saya suka membaca.”",
           "Cakap pindah menyampaikan semula kata-kata itu tanpa tanda petikan: Ali berkata bahawa dia suka membaca.",
           "Dalam cakap pindah, kata ganti nama berubah (saya → dia, kamu → kami) dan keterangan waktu berubah (hari ini → hari itu, esok → keesokan harinya)."],
          [("Cakap pindah: Ibu berkata, “Saya akan ke pasar.”", ["Saya → dia.", "Tambah bahawa."], "Ibu berkata bahawa dia akan ke pasar."),
           ("Apakah yang berlaku pada esok?", ["Waktu berubah dalam cakap pindah."], "keesokan harinya")],
          [("Ali berkata bahawa saya suka membaca.", "Ali berkata bahawa dia suka membaca."), ("Ali berkata, Saya suka membaca.", "Ali berkata, “Saya suka membaca.”"),
           ("Ibu berkata bahawa, “Dia akan ke pasar.”", "Ibu berkata bahawa dia akan ke pasar.")],
          [("Perlukah bahawa dalam cakap pindah?", "Bahawa biasanya digunakan, tetapi dalam ayat tanya kita gunakan sama ada atau kata tanya."), ("Di manakah koma dalam cakap ajuk?", "Sebelum tanda petikan pembuka: Ali berkata, “…”")],
          lambda K: S5(K, [("Ke cakap pindah", [(K.F(pindah_q), 20)]), ("Ke cakap ajuk", [(K.F(ajuk_q), 10), (K.P(CAR, "Apakah {k}?", "Apakah istilah untuk {v}?"), 10)]),
                           ("Istilah", CAR, "Apakah maksud {k}?", "Apakah yang dimaksudkan dengan: {v}?")],
                       ["Cakap ajuk ditulis dalam tanda petikan.", "Cakap pindah tidak menggunakan tanda petikan.", "Saya berubah menjadi dia dalam cakap pindah.", "Bahawa digunakan dalam cakap pindah.",
                        "Esok berubah menjadi keesokan harinya."],
                       [("Cakap pindah ditulis dalam tanda petikan.", "Cakap ajuk ditulis dalam tanda petikan."), ("Saya tidak berubah dalam cakap pindah.", "Saya berubah menjadi dia."),
                        ("Bahawa digunakan dalam cakap ajuk.", "Bahawa digunakan dalam cakap pindah."), ("Hari ini tetap hari ini dalam cakap pindah.", "Hari ini menjadi hari itu."),
                        ("Cakap ajuk tidak perlu koma.", "Koma ditulis sebelum tanda petikan.")], "cakap ajuk dan cakap pindah",
                       mix=[(K.F(pindah_q), 4), (K.F(ajuk_q), 6), (K.P(CAR, "Apakah maksud {k}?", "Apakah yang dimaksudkan dengan: {v}?"), 4), (K.P(CAR, "Apakah {k}?", "Apakah istilah untuk {v}?"), 6)])),
        I("R", "kata-pinjaman-dan-ejaan", "Kata pinjaman dan ejaan", "Kata pinjaman", "Kata pinjaman daripada bahasa lain dan ejaan baku bahasa Melayu.", "Sanskrit, Arab, Portugis, Inggeris, Cina, Tamil dan ejaan baku",
          "Bahasa Melayu meminjam daripada banyak bahasa", "Agama dan raja dari Sanskrit, kitab dan ilmu dari Arab, meja dan bendera dari Portugis, komputer dari Inggeris.",
          ["Bahasa Melayu meminjam kata daripada banyak bahasa melalui perdagangan, agama dan penjajahan.", "Sanskrit: agama, raja, syurga. Arab: kitab, ilmu, masjid. Portugis: meja, bendera, garpu. Inggeris: komputer, teksi.",
           "Kata pinjaman dieja mengikut sistem ejaan bahasa Melayu: televisyen, universiti, aktiviti, kualiti."],
          [("Asal kata kitab?", ["Kata yang berkaitan dengan agama Islam dan ilmu."], "Arab"), ("Ejaan yang betul: televisi atau televisyen?", ["Bahasa Melayu menggunakan -syen."], "televisyen")],
          [("aktivitas", "aktiviti"), ("universitas", "universiti"), ("karena", "kerana")],
          [("Mengapa banyak kata Portugis?", "Portugis menjajah Melaka pada tahun 1511 dan meninggalkan kata seperti meja, bendera dan jendela."), ("Siapakah yang menentukan ejaan?", "Dewan Bahasa dan Pustaka.")],
          lambda K: S5(K, [("Bahasa asal", PINJG, "Perkataan manakah ialah {g}?", "Perkataan manakah bukan {g}?"), ("Ejaan baku", [(K.F(B.spell, EJAAN), 20)]),
                           ("Dari mana?", PINJ, "Perkataan {k} dipinjam daripada bahasa …", None, dict(match=False))],
                       ["Kitab dipinjam daripada bahasa Arab.", "Meja dipinjam daripada bahasa Portugis.", "Agama dipinjam daripada bahasa Sanskrit.", "Ejaan yang betul ialah televisyen.",
                        "Komputer dipinjam daripada bahasa Inggeris."],
                       [("Kitab dipinjam daripada bahasa Portugis.", "Kitab daripada bahasa Arab."), ("Ejaan yang betul ialah aktivitas.", "Ejaan yang betul ialah aktiviti."),
                        ("Meja dipinjam daripada bahasa Inggeris.", "Meja daripada bahasa Portugis."), ("Bahasa Melayu tidak meminjam kata.", "Bahasa Melayu meminjam daripada banyak bahasa."),
                        ("Teh dipinjam daripada bahasa Arab.", "Teh daripada bahasa Cina.")], "kata pinjaman",
                       mix=[(K.G(PINJG, "Perkataan manakah ialah {g}?", "Perkataan manakah bukan {g}?"), 10), (K.F(B.spell, EJAAN), 2), (K.P(PINJ, "Perkataan {k} dipinjam daripada bahasa …", None, match=False), 8)])),
        I("W", "penanda-wacana", "Penanda wacana", "Penanda wacana", "Penanda wacana untuk menyusun isi, menambah isi, memberi contoh dan membuat kesimpulan.", "pertama, selain itu, contohnya, oleh itu dan kesimpulannya",
          "Penanda wacana menyambung idea", "Selain itu menambah isi, contohnya memberi contoh, oleh itu menunjukkan akibat, kesimpulannya menutup karangan.",
          ["Penanda wacana ialah perkataan atau frasa yang menghubungkan ayat dan perenggan.", "Menyusun isi: pertama, seterusnya, akhir sekali. Menambah isi: selain itu, di samping itu.",
           "Memberi contoh: contohnya, misalnya. Akibat: oleh itu, akibatnya. Pertentangan: namun begitu, sebaliknya. Kesimpulan: kesimpulannya, tuntasnya."],
          [("Dia tidak belajar. ___, dia gagal.", ["Gagal ialah akibat."], "Akibatnya"), ("Penanda wacana untuk perenggan penutup?", ["Ia menutup karangan."], "Kesimpulannya")],
          [("Kesimpulannya, pertama kita …", "Pertama, kita …"), ("Contohnya, dia gagal kerana malas.", "Akibatnya, dia gagal."), ("selain daripada itu (berlebihan)", "selain itu")],
          [("Mengapa penanda wacana penting?", "Ia menjadikan karangan lancar dan mudah difahami."), ("Bolehkah satu penanda wacana diulang-ulang?", "Lebih baik guna variasi: selain itu, di samping itu, tambahan pula.")],
          lambda K: S5(K, [("Pilih penanda wacana", [(K.F(B.gap, WACGAP), 12), (K.P(WAC, "Apakah fungsi penanda wacana {k}?", None, match=False), 8)]),
                           ("Kumpulan", WACG, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Fungsi", WAC, "Penanda wacana {k} digunakan untuk …", "Penanda wacana manakah digunakan untuk {v}?", dict(match=False))],
                       ["Selain itu digunakan untuk menambah isi.", "Kesimpulannya digunakan di perenggan penutup.", "Contohnya digunakan untuk memberi contoh.", "Oleh itu menunjukkan akibat.",
                        "Namun begitu menunjukkan pertentangan."],
                       [("Kesimpulannya digunakan di perenggan pengenalan.", "Ia digunakan di perenggan penutup."), ("Contohnya menunjukkan akibat.", "Contohnya memberi contoh."),
                        ("Selain itu menunjukkan pertentangan.", "Selain itu menambah isi."), ("Penanda wacana tidak penting dalam karangan.", "Ia menjadikan karangan lancar."),
                        ("Akibatnya digunakan untuk memberi contoh.", "Akibatnya menunjukkan akibat.")], "penanda wacana",
                       mix=[(K.G(WACG, "Yang manakah {g}?", "Yang manakah bukan {g}?"), 14),
                            (K.P(WAC, "Penanda wacana {k} digunakan untuk …", "Penanda wacana manakah digunakan untuk {v}?", match=False), 6)])),
        I("S", "syair-dan-gurindam", "Syair dan gurindam", "Syair dan gurindam", "Puisi tradisional: syair, gurindam, pantun dan seloka.", "ciri syair, gurindam, pantun dan seloka",
          "Syair aaaa, gurindam aa, pantun abab", "Syair empat baris dengan rima aaaa. Gurindam dua baris dengan rima aa. Pantun empat baris dengan rima abab.",
          ["Puisi tradisional Melayu termasuk pantun, syair, gurindam dan seloka.", "Syair: empat baris serangkap, rima aaaa, semua baris ialah maksud, biasanya bercerita.",
           "Gurindam: dua baris serangkap, rima aa. Baris pertama syarat, baris kedua jawapan. Gurindam Dua Belas ialah karya Raja Ali Haji."],
          [("Rima akhir syair?", ["Semua baris sama bunyi."], "aaaa"), ("Berapa baris serangkap gurindam?", ["Syarat dan jawapan."], "dua")],
          [("syair ada pembayang", "syair tiada pembayang"), ("gurindam empat baris", "gurindam dua baris"), ("rima syair abab", "rima syair aaaa")],
          [("Siapakah Raja Ali Haji?", "Pujangga dari Riau yang menulis Gurindam Dua Belas pada tahun 1847."), ("Apakah beza syair dan pantun?", "Pantun ada pembayang dan rima abab. Syair tiada pembayang dan rimanya aaaa.")],
          lambda K: S5(K, [("Jenis puisi", SYAIR, "Apakah {k}?", "Apakah yang dimaksudkan dengan: {v}?"), ("Ciri-ciri", SYAIRG, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Unsur pantun", PANR, "Apakah {k}?", "Apakah istilah untuk {v}?")],
                       ["Rima syair ialah aaaa.", "Gurindam ada dua baris serangkap.", "Pantun ada pembayang.", "Gurindam Dua Belas dikarang oleh Raja Ali Haji.", "Syair biasanya bercerita."],
                       [("Syair ada pembayang.", "Syair tiada pembayang."), ("Gurindam ada empat baris serangkap.", "Gurindam ada dua baris."), ("Rima pantun ialah aaaa.", "Rima pantun ialah abab."),
                        ("Sajak ialah puisi tradisional.", "Sajak ialah puisi moden."), ("Gurindam Dua Belas dikarang oleh Hang Tuah.", "Ia dikarang oleh Raja Ali Haji.")], "puisi tradisional")),
    ]
