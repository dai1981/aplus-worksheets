# -*- coding: utf-8 -*-
"""Bahasa Melayu Tingkatan 1–5（KSSM）。"""
import bm
from bm import I, S5, it

B = bm

GK = ["[Ali|kn] [membeli|kk] [sebuah|kt] [buku|kn] [baharu|ka].", "[Wah|kt], [cantiknya|ka] [bunga|kn] [itu|kt]!", "[Ibu|kn] [memasak|kk] [di|kt] [dapur|kn].",
      "[Mereka|kn] [berlari|kk] [dengan|kt] [pantas|ka].", "[Kucing|kn] [yang|kt] [comel|ka] [itu|kt] [tidur|kk].", "[Murid|kn] [rajin|ka] [itu|kt] [mendapat|kk] [hadiah|kn].",
      "[Ayah|kn] [sangat|kt] [penat|ka] [hari|kn] [ini|kt].", "[Kami|kn] [bermain|kk] [bola|kn] [tetapi|kt] [hujan|kn] [turun|kk].", "[Pak Ali|kn] [menjual|kk] [ikan|kn] [segar|ka].",
      "[Adik|kn] [menangis|kk] [kerana|kt] [lapar|ka].", "[Datuk|kn] [membaca|kk] [akhbar|kn] [pada|kt] [waktu|kn] [pagi|kn].", "[Siti|kn] [ialah|kt] [pelajar|kn] [cemerlang|ka]."]
GKL = {"kn": "kata nama", "kk": "kata kerja", "ka": "kata adjektif", "kt": "kata tugas"}
GKG = {"kata nama": ["sekolah", "kegembiraan", "Ali", "dia", "pelajar", "kebersihan", "Kuala Lumpur", "mereka"],
       "kata kerja": ["membaca", "berlari", "tidur", "dimakan", "menulis", "berjalan", "duduk", "menyanyi"],
       "kata adjektif": ["cantik", "tinggi", "merah", "rajin", "sejuk", "bulat", "lambat", "gembira"],
       "kata tugas": ["dan", "di", "sangat", "wah", "yang", "kerana", "tidak", "ialah"]}
KTJ = [("dan", "kata hubung"), ("tetapi", "kata hubung"), ("kerana", "kata hubung"), ("di", "kata sendi nama"), ("kepada", "kata sendi nama"), ("daripada", "kata sendi nama"),
       ("wah", "kata seru"), ("aduh", "kata seru"), ("siapa", "kata tanya"), ("bila", "kata tanya"), ("sila", "kata perintah"), ("jangan", "kata perintah"),
       ("sangat", "kata penguat"), ("paling", "kata penguat"), ("tidak", "kata nafi"), ("bukan", "kata nafi"), ("ialah", "kata pemeri"), ("adalah", "kata pemeri"),
       ("sedang", "kata bantu"), ("akan", "kata bantu"), ("semua", "kata bilangan"), ("beberapa", "kata bilangan")]
MAJM = [("jalan raya", "rangkai kata bebas"), ("kapal terbang", "rangkai kata bebas"), ("bilik darjah", "rangkai kata bebas"), ("air terjun", "rangkai kata bebas"),
        ("meja tulis", "rangkai kata bebas"), ("gambar rajah", "istilah khusus"), ("garis pusat", "istilah khusus"), ("hak cipta", "istilah khusus"), ("kertas kerja", "istilah khusus"),
        ("kaki bangku", "kiasan"), ("buah hati", "kiasan"), ("cakar ayam", "kiasan"), ("tangan terbuka", "kiasan"),
        ("setiausaha", "kata majmuk mantap"), ("kakitangan", "kata majmuk mantap"), ("tandatangan", "kata majmuk mantap"), ("jawatankuasa", "kata majmuk mantap"),
        ("warganegara", "kata majmuk mantap"), ("matahari", "kata majmuk mantap"), ("antarabangsa", "kata majmuk mantap")]
MAJG = {"kata majmuk yang ditulis terpisah": ["jalan raya", "kapal terbang", "bilik darjah", "air terjun", "meja tulis", "kertas kerja", "rumah sakit", "terima kasih"],
        "kata majmuk yang ditulis bercantum": ["setiausaha", "kakitangan", "tandatangan", "jawatankuasa", "warganegara", "matahari", "antarabangsa", "kerjasama", "beritahu", "olahraga"]}
MAJS = [("jalan raya", ["jalanraya", "jalan-raya", "jalan rayaa"]), ("kapal terbang", ["kapalterbang", "kapal-terbang", "kapal terbangg"]), ("setiausaha", ["setia usaha", "setia-usaha", "setiausahaa"]),
        ("kakitangan", ["kaki tangan", "kaki-tangan", "kakitanggan"]), ("tandatangan", ["tanda tangan", "tanda-tangan", "tandatanggan"]), ("jawatankuasa", ["jawatan kuasa", "jawatan-kuasa", "jawatankuase"]),
        ("warganegara", ["warga negara", "warga-negara", "warganegeri"]), ("bilik darjah", ["bilikdarjah", "bilik-darjah", "bilik derjah"]), ("matahari", ["mata hari", "mata-hari", "matahary"]),
        ("antarabangsa", ["antara bangsa", "antara-bangsa", "antarbangsa"]), ("terima kasih", ["terimakasih", "terima-kasih", "trima kasih"]), ("kerjasama", ["kerja sama", "kerja-sama", "kerjasame"]),
        ("air terjun", ["airterjun", "air-terjun", "air terjunn"]), ("beritahu", ["beri tahu", "beri-tahu", "biritahu"]), ("olahraga", ["olah raga", "olah-raga", "olahrage"]),
        ("tanggungjawab", ["tanggung jawab", "tanggung-jawab", "tangungjawab"]), ("kapal selam", ["kapalselam", "kapal-selam", "kapal salam"]), ("pejabat pos", ["pejabatpos", "pejabat-pos", "pejabat poss"]),
        ("sukarela", ["suka rela", "suka-rela", "sukarella"]), ("bumiputera", ["bumi putera", "bumi-putera", "bumiputra"]), ("pesuruhjaya", ["pesuruh jaya", "pesuruh-jaya", "pesuruhjaye"]),
        ("garis pusat", ["garispusat", "garis-pusat", "garis pussat"]), ("rumah sakit", ["rumahsakit", "rumah-sakit", "rumah sakid"]), ("pusat membeli-belah", ["pusatmembeli-belah", "pusat-membeli belah", "pusat membeli belah"]),
        ("darah daging", ["darahdaging", "darah-daging", "darah dageng"]), ("padang bola", ["padangbola", "padang-bola", "padang bolla"]), ("kertas kerja", ["kertaskerja", "kertas-kerja", "kertas kereja"])]
MAJGAN = [("jalan raya", "jalan-jalan raya"), ("kapal terbang", "kapal-kapal terbang"), ("bilik darjah", "bilik-bilik darjah"), ("air terjun", "air-air terjun"),
          ("setiausaha", "setiausaha-setiausaha"), ("jawatankuasa", "jawatankuasa-jawatankuasa"), ("kakitangan", "kakitangan-kakitangan"), ("warganegara", "warganegara-warganegara"),
          ("rumah sakit", "rumah-rumah sakit"), ("meja tulis", "meja-meja tulis"),
          ("kapal selam", "kapal-kapal selam"), ("pejabat pos", "pejabat-pejabat pos"), ("padang bola", "padang-padang bola"), ("kertas kerja", "kertas-kertas kerja"),
          ("gambar rajah", "gambar-gambar rajah"), ("tandatangan", "tandatangan-tandatangan"), ("pesuruhjaya", "pesuruhjaya-pesuruhjaya"), ("kereta api", "kereta-kereta api"),
          ("bilik air", "bilik-bilik air"), ("alat tulis", "alat-alat tulis"), ("sekolah rendah", "sekolah-sekolah rendah"), ("taman permainan", "taman-taman permainan")]


def gan_q(R):
    k, v = R.choice(MAJGAN)
    w = k.split()
    bad = (["%s %s-%s" % (w[0], w[1], w[1]), "%s-%s-%s" % (w[0], w[1], w[0]), "%s-%s %s-%s" % (w[0], w[0], w[1], w[1])] if len(w) == 2
           else [k[:len(k) // 2] + "-" + k, k + " " + k, k + "-" + k[:4]])
    ws = B.pick4(R, v, [x for x in bad if x != v])
    return it("Apakah bentuk gandaan bagi kata majmuk %s?" % B.b(k), v, ws, "Bentuk gandaan: %s." % v) if ws else None


GAYA = [("personifikasi", "memberikan sifat manusia kepada benda: angin berbisik"), ("simile", "perbandingan dengan seperti, bagai, umpama: putih seperti salji"),
        ("metafora", "perbandingan secara terus tanpa kata seperti: lautan ilmu"), ("hiperbola", "gambaran yang berlebih-lebihan: menangis air mata darah"),
        ("repetisi", "pengulangan kata dalam baris yang sama"), ("anafora", "pengulangan kata di awal baris yang berturut-turut"),
        ("epifora", "pengulangan kata di akhir baris yang berturut-turut"), ("aliterasi", "pengulangan bunyi konsonan yang sama"),
        ("asonansi", "pengulangan bunyi vokal yang sama"), ("inversi", "susunan kata yang diterbalikkan: indah sungguh pemandangan itu"),
        ("sinkope", "singkatan perkataan: ku untuk aku, kan untuk akan")]
GAYAX = {"simile": ["putih seperti salji", "hatinya bagai kaca", "matanya bersinar seperti bintang", "laju bagai kilat", "sejuk umpama ais"],
         "metafora": ["lautan ilmu", "bahtera kehidupan", "api cemburu", "taman hati", "gunung harapan"],
         "personifikasi": ["angin berbisik", "ombak menari", "bulan tersenyum", "hujan menangis", "pohon melambai"],
         "hiperbola": ["menangis air mata darah", "suaranya membelah langit", "kerjanya bertimbun setinggi gunung", "tunggu seribu tahun", "panasnya membakar bumi"]}
PROSA = [("tema", "persoalan utama atau idea pokok sesebuah karya"), ("persoalan", "perkara-perkara kecil yang dibincangkan dalam karya"),
         ("watak utama", "watak yang paling penting dan menggerakkan cerita"), ("watak sampingan", "watak yang membantu watak utama"),
         ("plot", "jalinan peristiwa dalam cerita secara sebab dan akibat"), ("latar tempat", "tempat berlakunya peristiwa"), ("latar masa", "waktu berlakunya peristiwa"),
         ("latar masyarakat", "gambaran masyarakat dalam cerita"), ("sudut pandangan orang pertama", "pengarang bercerita menggunakan aku atau saya"),
         ("sudut pandangan orang ketiga", "pengarang bercerita menggunakan dia atau nama watak"), ("klimaks", "bahagian cerita yang paling menegangkan"),
         ("peleraian", "bahagian penyelesaian konflik di akhir cerita"), ("nilai", "sifat baik yang ditonjolkan seperti kasih sayang dan tanggungjawab"),
         ("pengajaran", "nasihat yang boleh diambil daripada cerita")]
PLOT = {"permulaan": ["watak diperkenalkan", "latar diperkenalkan", "keadaan awal cerita", "pengenalan kepada konflik"],
        "perkembangan": ["konflik mula berlaku", "masalah semakin rumit", "watak berusaha mengatasi masalah"],
        "klimaks": ["konflik di tahap paling tinggi", "saat paling menegangkan", "keputusan penting dibuat"],
        "peleraian": ["konflik diselesaikan", "cerita berakhir", "nasib watak diketahui"]}
PROSAG = {"unsur struktur": ["tema", "persoalan", "watak", "plot", "latar", "sudut pandangan"], "unsur nilai": ["kasih sayang", "tanggungjawab", "keberanian", "kejujuran", "hormat-menghormati", "kerajinan"]}

AMJ = {"ayat majmuk gabungan": ["Ali membaca buku dan Abu menulis surat.", "Saya mahu pergi tetapi hujan turun.", "Awak mahu teh atau kopi?", "Ibu memasak serta mengemas rumah.",
                                 "Dia pandai tetapi malas.", "Kakak menjahit baju dan adik melukis."],
       "ayat majmuk pancangan relatif": ["Budak yang memakai topi itu adik saya.", "Buku yang saya beli sangat menarik.", "Rumah yang terletak di bukit itu milik datuk.",
                                         "Pelajar yang rajin akan berjaya.", "Kucing yang hitam itu sakit.", "Lagu yang dinyanyikannya sangat merdu."],
       "ayat majmuk pancangan komplemen": ["Ayah berkata bahawa dia akan pulang lewat.", "Guru mengumumkan bahawa sekolah ditutup.", "Dia mahu untuk menjadi doktor.",
                                           "Saya tahu bahawa dia jujur.", "Kami berharap bahawa cuaca akan baik.", "Polis menjelaskan bahawa jalan itu ditutup."],
       "ayat majmuk pancangan keterangan": ["Dia lulus kerana rajin belajar.", "Kami bersenam supaya badan sihat.", "Apabila loceng berbunyi, murid masuk ke kelas.",
                                            "Walaupun hujan, dia tetap datang.", "Jika awak rajin, awak akan berjaya.", "Dia tersenyum apabila menerima hadiah."]}
SALAH = [("Kesalahan kata sendi", "Dia lebih tinggi daripada abangnya.", ["Dia lebih tinggi dari abangnya.", "Dia lebih tinggi kepada abangnya.", "Dia lebih tinggi pada abangnya."], "Perbandingan menggunakan daripada."),
         ("Kesalahan kata sendi", "Surat itu dihantar kepada pengetua.", ["Surat itu dihantar ke pengetua.", "Surat itu dihantar di pengetua.", "Surat itu dihantar dari pengetua."], "Kepada digunakan di hadapan orang."),
         ("Kesalahan kata sendi", "Kami bertemu pada hari Sabtu.", ["Kami bertemu di hari Sabtu.", "Kami bertemu ke hari Sabtu.", "Kami bertemu dari hari Sabtu."], "Pada digunakan di hadapan waktu."),
         ("Kesalahan kata ganda", "Semua murid hadir.", ["Semua murid-murid hadir.", "Semua-semua murid hadir.", "Semua murid murid hadir."], "Selepas semua, kata nama tidak digandakan."),
         ("Kesalahan kata ganda", "Para peserta berkumpul di dewan.", ["Para peserta-peserta berkumpul di dewan.", "Para-para peserta berkumpul di dewan.", "Peserta-peserta para berkumpul di dewan."], "Para sudah menunjukkan jamak."),
         ("Kesalahan kata penguat", "Pemandangan itu sangat cantik.", ["Pemandangan itu sangat cantik sekali.", "Pemandangan itu paling sangat cantik.", "Pemandangan itu terlalu sangat cantik."], "Sangat dan sekali tidak digunakan serentak."),
         ("Kesalahan kata penguat", "Dia pelajar yang paling rajin.", ["Dia pelajar yang paling terrajin.", "Dia pelajar yang paling rajin sekali.", "Dia pelajar yang sangat paling rajin."], "Paling tidak digunakan bersama ter- atau sekali."),
         ("Kesalahan kata penguat", "Kuih itu amat sedap.", ["Kuih itu amat sedap sekali.", "Kuih itu amat sungguh sedap.", "Kuih itu amat sangat sedap."], "Satu kata penguat sudah memadai."),
         ("Kesalahan frasa", "Rumah tempat saya tinggal sangat besar.", ["Rumah di mana saya tinggal sangat besar.", "Rumah yang mana saya tinggal sangat besar.", "Rumah di mana-mana saya tinggal sangat besar."], "Di mana ialah kata tanya, bukan penghubung."),
         ("Kesalahan frasa", "Setiap murid mesti membawa buku.", ["Masing-masing murid mesti membawa buku.", "Setiap murid-murid mesti membawa buku.", "Setiap-setiap murid mesti membawa buku."], "Masing-masing tidak diletakkan di hadapan kata nama."),
         ("Kesalahan imbuhan", "Pelajar itu menyertai pertandingan pidato.", ["Pelajar itu menyertakan pertandingan pidato.", "Pelajar itu sertai pertandingan pidato.", "Pelajar itu bersertai pertandingan pidato."], "Menyertai bermaksud masuk atau ikut serta."),
         ("Kesalahan imbuhan", "Kerajaan menitikberatkan pendidikan.", ["Kerajaan menitikberat pendidikan.", "Kerajaan titikberatkan pendidikan.", "Kerajaan menitik beratkan pendidikan."], "Kata majmuk berapitan ditulis bercantum: menitikberatkan."),
         ("Kesalahan imbuhan", "Mereka bekerjasama membersihkan kawasan sekolah.", ["Mereka berkerjasama membersihkan kawasan sekolah.", "Mereka bekerja sama membersihkan kawasan sekolah.", "Mereka kerjasama membersihkan kawasan sekolah."], "Ber- + kerjasama menjadi bekerjasama."),
         ("Kesalahan kata pemeri", "Ali ialah ketua kelas.", ["Ali adalah ketua kelas.", "Ali iaitu ketua kelas.", "Ali merupakan adalah ketua kelas."], "Ialah digunakan di hadapan frasa nama."),
         ("Kesalahan kata pemeri", "Tugas itu adalah sukar.", ["Tugas itu ialah sukar.", "Tugas itu iaitu sukar.", "Tugas itu ialah adalah sukar."], "Adalah digunakan di hadapan frasa adjektif."),
         ("Kesalahan kata nafi", "Dia bukan guru.", ["Dia tidak guru.", "Dia bukan-bukan guru.", "Dia tak bukan guru."], "Bukan digunakan di hadapan frasa nama."),
         ("Kesalahan kata nafi", "Air itu tidak sejuk.", ["Air itu bukan sejuk.", "Air itu tidak-tidak sejuk.", "Air itu bukan tidak sejuk."], "Tidak digunakan di hadapan frasa adjektif."),
         ("Kesalahan kata nafi", "Adik tidak tidur lagi.", ["Adik bukan tidur lagi.", "Adik tidak-tidak tidur lagi.", "Adik bukannya tidur lagi."], "Tidak digunakan di hadapan frasa kerja."),
         ("Kesalahan kata ganda", "Pelbagai jenis kuih dijual.", ["Pelbagai jenis kuih-kuih dijual.", "Pelbagai-bagai jenis kuih-kuih dijual.", "Pelbagai jenis-jenis kuih dijual."], "Pelbagai sudah menunjukkan banyak."),
         ("Kesalahan kata sendi", "Kami tinggal di Melaka.", ["Kami tinggal ke Melaka.", "Kami tinggal pada Melaka.", "Kami tinggal kepada Melaka."], "Di digunakan di hadapan tempat."),
         ("Kesalahan kata sendi", "Hadiah itu daripada ibu.", ["Hadiah itu dari ibu.", "Hadiah itu kepada ibu dari.", "Hadiah itu di ibu."], "Daripada digunakan di hadapan orang."),
         ("Kesalahan kata penguat", "Bilik itu terlalu sempit.", ["Bilik itu terlalu sempit sekali.", "Bilik itu terlalu sangat sempit.", "Bilik itu terlalu amat sempit."], "Satu kata penguat sudah memadai."),
         ("Kesalahan imbuhan", "Ibu menghidangkan nasi kepada tetamu.", ["Ibu menghidangi nasi kepada tetamu.", "Ibu hidangkan nasi kepada tetamu.", "Ibu berhidangkan nasi kepada tetamu."], "MeN- + hidang + -kan: menghidangkan."),
         ("Kesalahan kata ganda", "Banyak pelancong datang ke Langkawi.", ["Banyak pelancong-pelancong datang ke Langkawi.", "Banyak-banyak pelancong-pelancong datang ke Langkawi.", "Pelancong-pelancong banyak datang ke Langkawi."], "Selepas banyak, kata nama tidak digandakan.")]
SALAHG = {}
for _t, _g, _b, _e in SALAH:
    SALAHG.setdefault(_t, []).append(_g)


def salah_q(R):
    t, g, b, e = R.choice(SALAH)
    return it("Ayat manakah yang betul? (%s)" % t.lower(), g, b, e)


def salah_cari(R):
    t, g, b, e = R.choice(SALAH)
    bad = R.choice(b)
    ws = B.pick4(R, g, [x for x in b if x != bad] + [g.replace(".", " lagi.")])
    return it("Bagaimanakah membetulkan ayat ini? %s" % bad, g, ws, e) if ws else None


RASMI = [("alamat pengirim", "ditulis di bahagian atas sebelah kiri"), ("alamat penerima", "ditulis di bawah alamat pengirim"), ("tarikh", "ditulis di sebelah kanan, sebaris dengan alamat penerima"),
         ("panggilan hormat", "Tuan, atau Puan, diikuti koma"), ("perkara", "tajuk surat yang ditulis dengan huruf besar dan dihitamkan"), ("penutup", "Sekian, terima kasih."),
         ("Yang benar,", "kata penutup sebelum tandatangan"), ("tandatangan", "diletakkan di bawah Yang benar,"), ("nama penuh", "ditulis dalam kurungan di bawah tandatangan")]
SURATG = {"surat kiriman rasmi": ["mempunyai perkara atau tajuk", "menggunakan bahasa baku", "diakhiri dengan Yang benar,", "ditujukan kepada pihak berkuasa",
                                  "menggunakan panggilan Tuan atau Puan", "isi bernombor"],
          "surat kiriman tidak rasmi": ["ditulis kepada keluarga atau sahabat", "boleh menggunakan bahasa mesra", "tiada perkara", "diakhiri dengan Yang menyayangimu,",
                                        "menggunakan panggilan seperti Ayahanda dan Bonda", "bertanya khabar di awal surat"]}
SEJ = [("Batu Bersurat Kedukan Bukit", "batu bersurat bahasa Melayu Kuno bertarikh 683 Masihi di Palembang"),
       ("Batu Bersurat Terengganu", "batu bersurat bertulisan Jawi bertarikh 1303 Masihi"),
       ("Perkara 152", "perkara dalam Perlembagaan Persekutuan tentang bahasa kebangsaan"),
       ("Dewan Bahasa dan Pustaka", "badan yang ditubuhkan pada tahun 1956 untuk mengembangkan bahasa Melayu"),
       ("Akta Bahasa Kebangsaan", "akta tentang penggunaan bahasa kebangsaan untuk maksud rasmi"),
       ("Abdullah Munsyi", "pengarang Hikayat Abdullah dan bapa kesusasteraan Melayu moden"),
       ("Za’ba", "pendeta bahasa yang menulis Pelita Bahasa Melayu"), ("Raja Ali Haji", "pengarang Gurindam Dua Belas dan Kitab Pengetahuan Bahasa"),
       ("tulisan Jawi", "tulisan berasaskan huruf Arab yang digunakan untuk bahasa Melayu"), ("tulisan Rumi", "tulisan berasaskan huruf Latin"),
       ("bahasa Melayu Kuno", "bahasa Melayu zaman kerajaan Sriwijaya yang menerima pengaruh Sanskrit"),
       ("bahasa Melayu Klasik", "bahasa Melayu zaman kesultanan Melayu yang menerima pengaruh Arab"),
       ("lingua franca", "bahasa perantaraan yang digunakan oleh pedagang di Kepulauan Melayu")]
SEJG = {"zaman bahasa Melayu Kuno": ["Batu Bersurat Kedukan Bukit", "kerajaan Sriwijaya", "huruf Pallava", "pengaruh bahasa Sanskrit"],
        "zaman bahasa Melayu Klasik": ["Batu Bersurat Terengganu", "Kesultanan Melayu Melaka", "tulisan Jawi", "Hikayat Hang Tuah", "Sejarah Melayu"],
        "zaman bahasa Melayu Moden": ["Hikayat Abdullah", "Dewan Bahasa dan Pustaka", "Perkara 152", "tulisan Rumi", "Akta Bahasa Kebangsaan"]}
SONG = {"ayat susunan biasa": ["Bunga itu cantik sungguh.", "Ibu pergi ke pasar.", "Kek itu dimakan oleh adik.", "Budak itu pandai.", "Murid-murid berbaris di padang.",
                               "Rumah datuk di Kuala Kangsar.", "Lagu itu merdu sekali."],
        "ayat susunan songsang": ["Cantik sungguh bunga itu.", "Ke pasar ibu pergi.", "Dimakan oleh adik kek itu.", "Pandai budak itu.", "Berbaris di padang murid-murid.",
                                  "Di Kuala Kangsar rumah datuk.", "Merdu sekali lagu itu."]}
SONGP = [("Bunga itu cantik sungguh.", "Cantik sungguh bunga itu."), ("Ibu pergi ke pasar.", "Ke pasar ibu pergi."), ("Budak itu pandai.", "Pandai budak itu."),
         ("Lagu itu merdu sekali.", "Merdu sekali lagu itu."), ("Ayah sedang membaca akhbar.", "Sedang membaca akhbar ayah."), ("Kucing itu gemuk.", "Gemuk kucing itu."),
         ("Datuk sudah tiba.", "Sudah tiba datuk."), ("Pemandangan itu indah sungguh.", "Indah sungguh pemandangan itu."), ("Kami ke perpustakaan.", "Ke perpustakaan kami."),
         ("Adik masih tidur.", "Masih tidur adik."),
         ("Langit itu biru.", "Biru langit itu."), ("Ali sudah pulang.", "Sudah pulang Ali."), ("Pasar itu sesak.", "Sesak pasar itu."), ("Abang di bengkel.", "Di bengkel abang."),
         ("Bas itu penuh.", "Penuh bas itu."), ("Nenek sedang menjahit.", "Sedang menjahit nenek."), ("Sungai itu dalam.", "Dalam sungai itu."), ("Kakak ke Johor.", "Ke Johor kakak.")]


def song_q(R):
    a, s = R.choice(SONGP)
    if R.random() < 0.5:
        w = a.rstrip(".").split()
        bad = [" ".join(w[::-1]).capitalize() + ".", a, (w[-1] + " " + " ".join(w[:-1])).capitalize() + "."]
        ws = B.pick4(R, s, [x for x in bad if x != s] + [s.replace(" ", " itu ", 1)])
        return it("Apakah susunan songsang bagi ayat: %s" % a, s, ws, "Dalam ayat songsang, predikat mendahului subjek: %s" % s) if ws else None
    w = s.rstrip(".").split()
    bad = [" ".join(w[::-1]).capitalize() + ".", s, (w[-1] + " " + " ".join(w[:-1])).capitalize() + "."]
    ws = B.pick4(R, a, [x for x in bad if x != a] + [a.replace(" ", " sedang ", 1)])
    return it("Apakah susunan biasa bagi ayat: %s" % s, a, ws, "Dalam susunan biasa, subjek mendahului predikat: %s" % a) if ws else None


LARAS = {"laras sains": ["proses fotosintesis berlaku di daun", "suhu air mendidih ialah 100 darjah Celsius", "sel ialah unit asas hidupan", "tenaga keupayaan bertukar menjadi tenaga kinetik"],
         "laras sukan": ["penjaga gol menepis bola", "pelari pecut memecah rekod kebangsaan", "jaringan pada minit ke-89", "pasukan itu mara ke separuh akhir"],
         "laras ekonomi": ["kadar inflasi meningkat", "pelaburan asing bertambah", "harga saham jatuh", "keluaran dalam negara kasar berkembang"],
         "laras iklan": ["dapatkan segera sebelum kehabisan", "jimat sehingga 50 peratus", "tawaran istimewa hari ini sahaja", "pilihan bijak untuk keluarga anda"],
         "laras undang-undang": ["tertakluk kepada syarat yang ditetapkan", "pihak pertama hendaklah membayar", "seksyen 5 akta tersebut", "barang siapa yang melanggar peraturan ini"]}
LARASR = [("laras bahasa", "variasi bahasa mengikut bidang dan situasi penggunaannya"), ("laras sains", "menggunakan istilah teknikal dan ayat yang tepat"),
          ("laras sastera", "menggunakan bahasa yang indah dan gaya bahasa"), ("laras iklan", "menggunakan ayat pendek yang memujuk pembeli"),
          ("laras undang-undang", "menggunakan ayat panjang yang tepat dan istilah khusus"), ("laras sukan", "menggunakan istilah permainan dan bahasa yang bersemangat"),
          ("laras ekonomi", "menggunakan istilah kewangan dan perdagangan"), ("laras agama", "menggunakan istilah keagamaan dan bahasa yang sopan")]
KARANG = [("karangan fakta", "menghuraikan isi berdasarkan fakta tentang sesuatu tajuk"), ("karangan keperihalan", "menggambarkan sesuatu tempat, peristiwa atau benda"),
          ("karangan laporan", "melaporkan sesuatu aktiviti dengan maklumat tarikh, tempat dan pelapor"), ("karangan ucapan", "teks yang disampaikan di hadapan hadirin dengan sapaan hormat"),
          ("karangan syarahan", "teks yang memberi penerangan dan bermula dengan sapaan kepada pengerusi majlis"), ("karangan perbahasan", "teks yang menyokong atau membangkang sesuatu usul"),
          ("karangan berita", "melaporkan peristiwa dengan tajuk, tempat dan tarikh di awal"), ("karangan rencana", "artikel untuk majalah atau akhbar yang mempunyai tajuk dan nama penulis"),
          ("karangan dialog", "perbualan antara dua orang watak atau lebih"), ("karangan autobiografi", "kisah diri seseorang atau sesuatu benda menggunakan aku atau saya"),
          ("catatan harian", "catatan peristiwa harian yang dimulakan dengan hari dan tarikh"), ("karangan cerita", "karangan naratif yang mempunyai watak, latar dan plot")]
KARG = {"ciri karangan ucapan": ["dimulakan dengan sapaan hormat kepada hadirin", "menggunakan kata ganti nama saya dan tuan-tuan", "diakhiri dengan ucapan terima kasih", "disampaikan dalam majlis rasmi"],
        "ciri karangan laporan": ["ada tajuk laporan", "ada nama, jawatan dan tandatangan pelapor", "menyatakan tarikh, masa dan tempat aktiviti", "ditulis dalam ragam pasif"],
        "ciri karangan perbahasan": ["menggunakan sapaan Tuan Speaker", "menyokong atau membangkang usul", "menyebut pihak kerajaan dan pihak pembangkang", "menghujahkan pendapat dengan bukti"]}
STR = [("pendahuluan", "perenggan pertama yang memperkenalkan tajuk"), ("isi", "perenggan yang mengandungi huraian utama"), ("huraian", "penjelasan lanjut tentang sesuatu isi"),
       ("contoh", "bukti atau misalan yang menyokong huraian"), ("penutup", "perenggan akhir yang membuat kesimpulan"), ("ayat topik", "ayat yang menyatakan isi utama sesuatu perenggan")]
FRASA = {"frasa nama": ["buku cerita", "rumah batu", "kereta ayah", "pelajar cemerlang", "pokok rambutan itu", "guru bahasa Melayu"],
         "frasa kerja": ["sedang membaca", "akan pergi", "berlari pantas", "sudah tidur", "makan nasi", "menulis surat"],
         "frasa adjektif": ["sangat cantik", "terlalu panas", "amat rajin", "merah menyala", "tinggi lampai", "paling pandai"],
         "frasa sendi nama": ["di rumah", "ke sekolah", "daripada ibu", "kepada guru", "pada hari Isnin", "dengan cepat"]}
POLA = [("Ali murid tahun lima.", "FN + FN"), ("Ayah seorang doktor.", "FN + FN"), ("Kuala Lumpur ibu negara Malaysia.", "FN + FN"), ("Dia ketua pasukan.", "FN + FN"),
        ("Adik tidur.", "FN + FK"), ("Ibu sedang memasak.", "FN + FK"), ("Burung itu terbang tinggi.", "FN + FK"), ("Kami bermain bola.", "FN + FK"),
        ("Bunga itu cantik.", "FN + FA"), ("Rumah datuk sangat besar.", "FN + FA"), ("Air sungai itu jernih.", "FN + FA"), ("Pelajar itu rajin.", "FN + FA"),
        ("Ayah ke pejabat.", "FN + FS"), ("Ibu di dapur.", "FN + FS"), ("Hadiah itu untuk awak.", "FN + FS"), ("Mereka dari Sabah.", "FN + FS")]
PEMERI = [("Ali ___ ketua kelas.", "ialah", ["adalah", "iaitu", "bahawa"], "Ialah sebelum frasa nama."), ("Tugas itu ___ sukar.", "adalah", ["ialah", "iaitu", "bahawa"], "Adalah sebelum frasa adjektif."),
          ("Kuala Lumpur ___ ibu negara Malaysia.", "ialah", ["adalah", "iaitu", "bahawa"], "Ialah sebelum frasa nama."), ("Hadiah itu ___ untuk pemenang.", "adalah", ["ialah", "iaitu", "bahawa"], "Adalah sebelum frasa sendi nama."),
          ("Kejayaan ___ hasil usaha yang gigih.", "ialah", ["adalah", "iaitu", "bahawa"], "Ialah sebelum frasa nama."), ("Pemandangan di situ ___ indah.", "adalah", ["ialah", "iaitu", "bahawa"], "Adalah sebelum frasa adjektif."),
          ("Matlamat kami ___ juara.", "ialah", ["adalah", "iaitu", "bahawa"], "Ialah sebelum frasa nama."), ("Ubat itu ___ untuk demam.", "adalah", ["ialah", "iaitu", "bahawa"], "Adalah sebelum frasa sendi nama."),
          ("Dia ___ guru.", "bukan", ["tidak", "tak", "jangan"], "Bukan sebelum frasa nama."), ("Air itu ___ sejuk.", "tidak", ["bukan", "jangan", "usah"], "Tidak sebelum frasa adjektif."),
          ("Adik ___ tidur lagi.", "tidak", ["bukan", "jangan", "usah"], "Tidak sebelum frasa kerja."), ("Itu ___ buku saya.", "bukan", ["tidak", "jangan", "usah"], "Bukan sebelum frasa nama."),
          ("Kami ___ penat.", "tidak", ["bukan", "jangan", "usah"], "Tidak sebelum frasa adjektif."), ("Dia ___ datang semalam.", "tidak", ["bukan", "jangan", "usah"], "Tidak sebelum frasa kerja."),
          ("Ini ___ kereta ayah.", "bukan", ["tidak", "jangan", "usah"], "Bukan sebelum frasa nama."), ("Hari ini ___ panas.", "tidak", ["bukan", "jangan", "usah"], "Tidak sebelum frasa adjektif."),
          ("Rumah itu ___ milik kami.", "bukan", ["tidak", "jangan", "usah"], "Bukan sebelum frasa nama."), ("Penyelesaian terbaik ___ berbincang.", "ialah", ["adalah", "iaitu", "bahawa"], "Ialah sebelum frasa nama."),
          ("Makanan itu ___ berkhasiat.", "adalah", ["ialah", "iaitu", "bahawa"], "Adalah sebelum frasa adjektif."), ("Sungai Rajang ___ sungai terpanjang di Malaysia.", "ialah", ["adalah", "iaitu", "bahawa"], "Ialah sebelum frasa nama."),
          ("Bas itu ___ bergerak lagi.", "tidak", ["bukan", "jangan", "usah"], "Tidak sebelum frasa kerja."), ("Saya ___ doktor.", "bukan", ["tidak", "jangan", "usah"], "Bukan sebelum frasa nama.")]
KLASIK = [("Hikayat Hang Tuah", "kisah kepahlawanan Laksamana Hang Tuah dan sahabat-sahabatnya"), ("Sejarah Melayu", "karya sejarah Kesultanan Melayu Melaka, juga dikenali sebagai Sulalatus Salatin"),
          ("Tun Sri Lanang", "pengarang yang dikaitkan dengan Sejarah Melayu"), ("Hikayat Abdullah", "karya Abdullah Munsyi yang dianggap permulaan sastera Melayu moden"),
          ("Hikayat Merong Mahawangsa", "hikayat tentang asal usul negeri Kedah"), ("Gurindam Dua Belas", "karya Raja Ali Haji yang berisi nasihat agama dan akhlak"),
          ("Tuhfat al-Nafis", "karya sejarah Melayu dan Bugis oleh Raja Ali Haji"), ("hikayat", "cerita prosa klasik tentang raja, wira atau pengembaraan"),
          ("cerita penglipur lara", "cerita lisan yang disampaikan oleh tukang cerita untuk menghiburkan"), ("cerita jenaka", "cerita lucu seperti Pak Pandir dan Lebai Malang"),
          ("cerita binatang", "cerita seperti Hikayat Sang Kancil yang membawa pengajaran")]
KLASG = {"prosa tradisional": ["hikayat", "cerita jenaka", "cerita binatang", "cerita penglipur lara", "mitos", "legenda"],
         "puisi tradisional": ["pantun", "syair", "gurindam", "seloka", "teromba", "nazam"],
         "karya moden": ["sajak", "cerpen", "novel", "drama moden", "puisi bebas", "skrip filem"]}
SN = [("Keris Mas", "Sasterawan Negara pertama, diiktiraf pada tahun 1981"), ("Shahnon Ahmad", "pengarang novel Ranjau Sepanjang Jalan"),
      ("Usman Awang", "penyair dan pengarang drama Uda dan Dara"), ("A. Samad Said", "pengarang novel Salina dan Hujan Pagi"),
      ("Abdullah Hussain", "pengarang novel Interlok"), ("Arena Wati", "pengarang novel Sandera"), ("Noordin Hassan", "dramatis yang menulis Bukan Lalang Ditiup Angin"),
      ("Zurinah Hassan", "penyair wanita pertama yang diiktiraf sebagai Sasterawan Negara"), ("Muhammad Haji Salleh", "penyair yang juga sarjana kesusasteraan")]
SNG = {"pengarang novel": ["Shahnon Ahmad", "A. Samad Said", "Abdullah Hussain", "Arena Wati", "Keris Mas"],
       "penyair": ["Zurinah Hassan", "Muhammad Haji Salleh", "Kemala", "Baha Zain", "Latiff Mohidin"],
       "dramatis": ["Noordin Hassan", "Syed Alwi", "Dinsman", "Johan Jaaffar"]}
PERI2 = [("seperti ayam kehilangan induk", "kebingungan kerana kehilangan tempat bergantung"), ("menang sorak, kampung tergadai", "berbangga dengan kemenangan kecil tetapi mengalami kerugian besar"),
         ("bagai menatang minyak yang penuh", "menjaga dengan penuh kasih sayang"), ("bagai melepaskan batuk di tangga", "melakukan sesuatu dengan tidak bersungguh-sungguh"),
         ("seperti aur ditarik sungsang", "sangat sukar dilakukan"), ("hangat-hangat tahi ayam", "bersemangat hanya pada awalnya"),
         ("bagai menghitung bulu kambing", "pekerjaan yang sia-sia"), ("pukul anak sindir menantu", "menyindir seseorang secara tidak langsung"),
         ("kalau tidak dipecahkan ruyung, manakan dapat sagunya", "kejayaan memerlukan usaha yang gigih"), ("biar lambat asalkan selamat", "berhati-hati lebih baik daripada tergesa-gesa"),
         ("berakit-rakit ke hulu, berenang-renang ke tepian", "bersusah-susah dahulu, bersenang-senang kemudian"), ("hujan emas di negeri orang, hujan batu di negeri sendiri", "tanah air sendiri lebih baik"),
         ("bagai kaduk naik junjung", "orang rendah yang berlagak setelah mendapat kedudukan"), ("seperti menanti buah yang tak gugur", "mengharapkan sesuatu yang tidak mungkin"),
         ("tepuk dada tanya selera", "membuat keputusan mengikut kehendak sendiri"), ("seperti cendawan tumbuh selepas hujan", "bertambah dengan banyak dan cepat"),
         ("bagai bulan dipagari bintang", "seseorang yang cantik dikelilingi orang ramai"), ("indah khabar dari rupa", "berita yang dilebih-lebihkan daripada keadaan sebenar"),
         ("seperti telur di hujung tanduk", "dalam keadaan yang sangat berbahaya"), ("gajah sama gajah berjuang, pelanduk mati di tengah-tengah", "orang kecil menjadi mangsa pertelingkahan orang besar")]
UNGK = [("cahaya mata", "anak"), ("buah fikiran", "pendapat atau idea"), ("anak sungai", "cabang sungai yang kecil"), ("darah daging", "anak atau keluarga sendiri"),
        ("lintah darat", "orang yang meminjamkan wang dengan bunga yang tinggi"), ("air muka", "rupa wajah yang menunjukkan perasaan"), ("bintang filem", "pelakon filem yang terkenal"),
        ("kaki bangku", "tidak pandai bermain bola"), ("telinga kuali", "tidak mendengar nasihat"), ("pisau cukur", "orang yang suka mengambil kesempatan, terutama terhadap lelaki kaya"),
        ("ringan tangan", "suka menolong orang"), ("tin kosong", "orang yang banyak bercakap tetapi tidak berilmu"), ("lipas kudung", "bergerak dengan sangat pantas"),
        ("bermuka-muka", "berpura-pura baik di hadapan orang"), ("tangkai jering", "sangat kedekut")]


def UNITS(grade):
    return {"form-1": _f1, "form-2": _f2, "form-3": _f3, "form-4": _f4, "form-5": _f5}[grade]()


def _f1():
    return [
        I("G", "golongan-kata", "Golongan kata", "Golongan kata", "Kata nama, kata kerja, kata adjektif dan kata tugas.", "empat golongan kata dan jenis kata tugas",
          "Empat golongan kata", "Bahasa Melayu ada empat golongan kata: kata nama, kata kerja, kata adjektif dan kata tugas.",
          ["Kata nama menamakan orang, benda, tempat dan konsep. Kata kerja menunjukkan perbuatan atau keadaan.",
           "Kata adjektif menerangkan sifat kata nama. Kata tugas ialah perkataan yang menghubungkan atau menerangkan, seperti dan, di, sangat, wah.",
           "Kata tugas ada banyak jenis: kata hubung, kata sendi nama, kata seru, kata tanya, kata perintah, kata penguat, kata nafi, kata pemeri dan kata bantu."],
          [("Golongan kata kegembiraan?", ["Ia nama bagi satu perasaan (konsep)."], "kata nama"), ("Jenis kata tugas sedang?", ["Sedang membantu kata kerja: sedang membaca."], "kata bantu")],
          [("kegembiraan ialah kata adjektif", "kegembiraan ialah kata nama"), ("sangat ialah kata adjektif", "sangat ialah kata penguat (kata tugas)"), ("di ialah kata kerja", "di ialah kata sendi nama")],
          [("Mengapa kegembiraan kata nama?", "Imbuhan ke-…-an menukar gembira menjadi kata nama."), ("Adakah dia kata nama?", "Ya. Kata ganti nama tergolong dalam kata nama.")],
          lambda K: S5(K, [("Golongan kata dalam ayat", [(K.F(B.mark_name, GK, GKL), 20)]), ("Empat golongan", GKG, "Perkataan manakah ialah {g}?", "Perkataan manakah bukan {g}?"),
                           ("Jenis kata tugas", KTJ, "Apakah jenis kata tugas bagi {k}?", "Perkataan manakah ialah {v}?", dict(match=False))],
                       ["Kegembiraan ialah kata nama.", "Sangat ialah kata penguat.", "Di ialah kata sendi nama.", "Ada empat golongan kata.", "Sedang ialah kata bantu."],
                       [("Sangat ialah kata adjektif.", "Sangat ialah kata penguat."), ("Kegembiraan ialah kata adjektif.", "Kegembiraan ialah kata nama."),
                        ("Di ialah kata hubung.", "Di ialah kata sendi nama."), ("Wah ialah kata tanya.", "Wah ialah kata seru."), ("Ada tiga golongan kata.", "Ada empat golongan kata.")], "golongan kata")),
        I("G", "kata-majmuk", "Kata majmuk", "Kata majmuk", "Kata majmuk: rangkai kata bebas, istilah khusus, kiasan dan kata majmuk yang telah mantap.", "jalan raya, kapal terbang, setiausaha dan tandatangan",
          "Jalan raya terpisah, setiausaha bercantum", "Kebanyakan kata majmuk ditulis terpisah. Kata majmuk yang telah mantap ditulis bercantum.",
          ["Kata majmuk ialah dua kata dasar yang membawa satu makna: jalan raya, kapal terbang.", "Ada tiga jenis: rangkai kata bebas (bilik darjah), istilah khusus (gambar rajah) dan kiasan (kaki bangku).",
           "Sebilangan kata majmuk telah mantap dan ditulis bercantum: setiausaha, kakitangan, tandatangan. Gandaan kata majmuk menggandakan kata pertama: jalan-jalan raya."],
          [("Ejaan: setia usaha atau setiausaha?", ["Kata majmuk mantap."], "setiausaha"), ("Gandaan jalan raya?", ["Gandakan kata pertama sahaja."], "jalan-jalan raya")],
          [("kapalterbang", "kapal terbang"), ("jalan raya-raya", "jalan-jalan raya"), ("setia usaha", "setiausaha")],
          [("Bagaimana tahu kata majmuk bercantum?", "Hafal senarai kata majmuk mantap seperti setiausaha, jawatankuasa, warganegara."), ("Bila ditambah imbuhan?", "Apitan menjadikannya bercantum: menandatangani, dititikberatkan.")],
          lambda K: S5(K, [("Ejaan kata majmuk", [(K.F(B.spell, MAJS, "Kata majmuk manakah dieja dengan betul?"), 20)]),
                           ("Terpisah atau bercantum?", MAJG, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Gandaan dan jenis", [(K.F(gan_q), 10), (K.P(MAJM, "Apakah jenis kata majmuk {k}?", "Yang manakah {v}?", match=False), 10)])],
                       ["Kapal terbang ditulis terpisah.", "Setiausaha ditulis bercantum.", "Gandaan jalan raya ialah jalan-jalan raya.", "Kaki bangku ialah kata majmuk kiasan.",
                        "Gambar rajah ialah istilah khusus."],
                       [("Setiausaha ditulis terpisah.", "Ia ditulis bercantum."), ("Gandaan jalan raya ialah jalan raya-raya.", "Gandaan yang betul ialah jalan-jalan raya."),
                        ("Kapal terbang ditulis bercantum.", "Ia ditulis terpisah."), ("Kaki bangku ialah istilah khusus.", "Ia ialah kata majmuk kiasan."),
                        ("Semua kata majmuk ditulis bercantum.", "Kebanyakannya ditulis terpisah.")], "kata majmuk")),
        I("S", "gaya-bahasa", "Gaya bahasa dalam puisi", "Gaya bahasa", "Gaya bahasa: personifikasi, simile, metafora, hiperbola, repetisi, anafora dan lain-lain.", "simile, metafora, personifikasi dan hiperbola",
          "Simile ada seperti, metafora tidak", "Simile membandingkan dengan seperti, bagai atau umpama. Metafora membandingkan secara terus.",
          ["Gaya bahasa menjadikan karya lebih indah dan bermakna.", "Simile menggunakan seperti, bagai, umpama. Metafora membandingkan secara langsung: lautan ilmu.",
           "Personifikasi memberi sifat manusia kepada benda. Hiperbola melebih-lebihkan. Anafora mengulang kata di awal baris, epifora di akhir baris."],
          [("Gaya bahasa: angin berbisik", ["Angin tidak boleh berbisik."], "personifikasi"), ("Gaya bahasa: putih seperti salji", ["Ada kata seperti."], "simile")],
          [("lautan ilmu ialah simile", "lautan ilmu ialah metafora"), ("bulan tersenyum ialah hiperbola", "bulan tersenyum ialah personifikasi"), ("anafora di akhir baris", "anafora di awal baris")],
          [("Apakah beza aliterasi dan asonansi?", "Aliterasi mengulang bunyi konsonan, asonansi mengulang bunyi vokal."), ("Apakah sinkope?", "Singkatan perkataan, contohnya ku (aku) dan kan (akan).")],
          lambda K: S5(K, [("Jenis gaya bahasa", GAYA, "Apakah {k}?", "Gaya bahasa manakah bermaksud {v}?"), ("Kenal pasti", GAYAX, "Contoh manakah ialah {g}?", "Contoh manakah bukan {g}?"),
                           ("Lagi contoh", GAYAX, "Ungkapan manakah menggunakan gaya bahasa {g}?", "Ungkapan manakah tidak menggunakan gaya bahasa {g}?")],
                       ["Simile menggunakan kata seperti atau bagai.", "Lautan ilmu ialah metafora.", "Angin berbisik ialah personifikasi.", "Anafora ialah pengulangan di awal baris.",
                        "Hiperbola ialah gambaran yang berlebih-lebihan."],
                       [("Lautan ilmu ialah simile.", "Ia ialah metafora."), ("Anafora ialah pengulangan di akhir baris.", "Itu epifora."), ("Simile tidak menggunakan seperti.", "Simile menggunakan seperti."),
                        ("Bulan tersenyum ialah hiperbola.", "Ia ialah personifikasi."), ("Aliterasi ialah pengulangan bunyi vokal.", "Aliterasi ialah pengulangan bunyi konsonan.")], "gaya bahasa")),
        I("R", "unsur-prosa", "Unsur prosa: tema, watak, plot dan latar", "Unsur prosa", "Tema, persoalan, watak, plot, latar, sudut pandangan, nilai dan pengajaran dalam cerpen dan novel.",
          "tema, persoalan, watak, plot, latar dan sudut pandangan", "Tema ialah idea utama cerita", "Plot bergerak dari permulaan, perkembangan, klimaks hingga peleraian.",
          ["Tema ialah idea pokok cerita. Persoalan ialah perkara-perkara kecil yang turut dibincangkan.",
           "Watak utama menggerakkan cerita, watak sampingan membantu. Latar terdiri daripada latar tempat, masa dan masyarakat.",
           "Plot ialah jalinan peristiwa: permulaan, perkembangan, klimaks dan peleraian. Sudut pandangan menunjukkan siapa yang bercerita."],
          [("Cerita menggunakan aku. Sudut pandangan?", ["Pencerita ialah watak."], "orang pertama"), ("Bahagian paling menegangkan?", ["Konflik paling tinggi."], "klimaks")],
          [("tema = tajuk cerita", "tema = idea utama cerita"), ("klimaks di awal cerita", "klimaks menjelang akhir cerita"), ("latar hanya tempat", "latar ialah tempat, masa dan masyarakat")],
          [("Apakah beza nilai dan pengajaran?", "Nilai ialah sifat baik dalam cerita. Pengajaran ialah nasihat untuk pembaca."), ("Adakah setiap cerita ada peleraian?", "Kebanyakan ada, tetapi ada cerita yang berakhir terbuka.")],
          lambda K: S5(K, [("Istilah prosa", PROSA, "Apakah {k}?", "Apakah istilah untuk {v}?"), ("Tahap plot", PLOT, "Yang manakah berlaku pada tahap {g}?", "Yang manakah tidak berlaku pada tahap {g}?"),
                           ("Struktur atau nilai?", PROSAG, "Yang manakah {g}?", "Yang manakah bukan {g}?")],
                       ["Tema ialah idea utama cerita.", "Klimaks ialah bahagian paling menegangkan.", "Latar terdiri daripada tempat, masa dan masyarakat.", "Watak utama menggerakkan cerita.",
                        "Peleraian ialah penyelesaian konflik."],
                       [("Tema ialah tajuk cerita.", "Tema ialah idea utama."), ("Klimaks berlaku di awal cerita.", "Klimaks berlaku menjelang akhir."), ("Latar hanya tempat.", "Latar ialah tempat, masa dan masyarakat."),
                        ("Watak sampingan menggerakkan cerita.", "Watak utama menggerakkan cerita."), ("Sudut pandangan orang pertama menggunakan dia.", "Ia menggunakan aku atau saya.")], "unsur prosa")),
    ]


def _f2():
    return [
        I("G", "jenis-ayat-majmuk", "Jenis ayat majmuk", "Ayat majmuk", "Ayat majmuk gabungan, pancangan relatif, pancangan komplemen, pancangan keterangan dan campuran.", "dan, yang, bahawa dan kerana dalam ayat majmuk",
          "Dan → gabungan, yang → relatif", "Ayat majmuk gabungan menggunakan dan, tetapi, atau. Pancangan relatif menggunakan yang. Pancangan komplemen menggunakan bahawa atau untuk.",
          ["Ayat majmuk gabungan menggabungkan ayat yang setara dengan dan, tetapi, atau, serta.", "Ayat majmuk pancangan relatif menggunakan yang: Budak yang memakai topi itu adik saya.",
           "Pancangan komplemen menggunakan bahawa atau untuk. Pancangan keterangan menggunakan kerana, supaya, apabila, jika, walaupun."],
          [("Jenis: Saya tahu bahawa dia jujur.", ["Ada bahawa."], "pancangan komplemen"), ("Jenis: Dia lulus kerana rajin.", ["Kerana menerangkan sebab."], "pancangan keterangan")],
          [("Budak yang memakai topi = gabungan", "pancangan relatif"), ("bahawa = kata hubung gabungan", "bahawa ialah kata hubung pancangan komplemen"), ("dan = pancangan", "dan ialah kata hubung gabungan")],
          [("Apakah ayat majmuk campuran?", "Ayat yang mengandungi lebih daripada satu jenis ayat majmuk."), ("Adakah tetapi gabungan?", "Ya. Tetapi menggabungkan dua ayat yang setara.")],
          lambda K: S5(K, [("Jenis ayat majmuk", AMJ, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"),
                           ("Kata hubung", [("dan", "ayat majmuk gabungan"), ("tetapi", "ayat majmuk gabungan"), ("atau", "ayat majmuk gabungan"), ("yang", "ayat majmuk pancangan relatif"),
                                            ("bahawa", "ayat majmuk pancangan komplemen"), ("untuk", "ayat majmuk pancangan komplemen"), ("kerana", "ayat majmuk pancangan keterangan"),
                                            ("supaya", "ayat majmuk pancangan keterangan"), ("apabila", "ayat majmuk pancangan keterangan"), ("walaupun", "ayat majmuk pancangan keterangan")],
                            "Kata hubung {k} membentuk …", "Kata hubung manakah membentuk {v}?", dict(match=False)),
                           ("Contoh lain", AMJ, "Contoh manakah tergolong dalam {g}?", "Contoh manakah tidak tergolong dalam {g}?")],
                       ["Yang membentuk ayat majmuk pancangan relatif.", "Bahawa membentuk ayat majmuk pancangan komplemen.", "Dan membentuk ayat majmuk gabungan.", "Kerana membentuk ayat majmuk pancangan keterangan.",
                        "Ayat majmuk campuran mengandungi lebih daripada satu jenis."],
                       [("Yang membentuk ayat majmuk gabungan.", "Yang membentuk pancangan relatif."), ("Bahawa membentuk pancangan keterangan.", "Bahawa membentuk pancangan komplemen."),
                        ("Dan membentuk pancangan relatif.", "Dan membentuk ayat majmuk gabungan."), ("Ayat majmuk hanya ada satu jenis.", "Ada beberapa jenis."),
                        ("Kerana membentuk pancangan komplemen.", "Kerana membentuk pancangan keterangan.")], "ayat majmuk")),
        I("G", "kesalahan-tatabahasa", "Kesalahan tatabahasa lazim", "Kesalahan tatabahasa", "Kesalahan lazim dalam kata sendi, kata ganda, kata penguat, kata pemeri, kata nafi dan imbuhan.",
          "daripada atau dari, semua murid, sangat … sekali dan di mana", "Kenal pasti dan betulkan kesalahan", "Semua murid, bukan semua murid-murid. Sangat cantik, bukan sangat cantik sekali.",
          ["Kesalahan kata sendi: dari untuk tempat dan masa, daripada untuk orang dan perbandingan.", "Kesalahan kata ganda: tidak menggandakan kata nama selepas semua, para, banyak dan pelbagai.",
           "Kesalahan kata penguat: jangan gunakan dua penguat serentak (sangat … sekali). Di mana ialah kata tanya, bukan penghubung."],
          [("Betulkan: Dia lebih tinggi dari abangnya.", ["Perbandingan."], "Dia lebih tinggi daripada abangnya."), ("Betulkan: Para guru-guru hadir.", ["Para sudah jamak."], "Para guru hadir.")],
          [("sangat cantik sekali", "sangat cantik"), ("rumah di mana saya tinggal", "rumah tempat saya tinggal"), ("masing-masing murid", "setiap murid")],
          [("Mengapa di mana salah dalam ayat penyata?", "Di mana ialah kata tanya. Dalam ayat penyata gunakan tempat atau yang."), ("Bolehkah sangat dan sekali digunakan bersama?", "Tidak. Gunakan salah satu sahaja.")],
          lambda K: S5(K, [("Ayat yang betul", [(K.F(salah_q), 20)]), ("Betulkan ayat", [(K.F(salah_cari), 20)]),
                           ("Ialah, adalah, tidak, bukan", [(K.F(B.gap, PEMERI), 20)])],
                       ["Daripada digunakan untuk perbandingan.", "Kita menulis semua murid, bukan semua murid-murid.", "Sangat dan sekali tidak digunakan serentak.", "Ialah digunakan sebelum frasa nama.",
                        "Tidak digunakan sebelum frasa adjektif."],
                       [("Dari digunakan untuk perbandingan.", "Daripada digunakan untuk perbandingan."), ("Para guru-guru ialah bentuk yang betul.", "Para guru."),
                        ("Sangat cantik sekali ialah bentuk yang betul.", "Sangat cantik."), ("Ialah digunakan sebelum frasa adjektif.", "Adalah digunakan sebelum frasa adjektif."),
                        ("Bukan digunakan sebelum frasa kerja.", "Tidak digunakan sebelum frasa kerja.")], "kesalahan tatabahasa",
                       mix=[(K.F(salah_q), 4), (K.F(salah_cari), 6), (K.F(B.gap, PEMERI), 2), (K.P(KTJ, "Apakah jenis kata tugas bagi {k}?", "Perkataan manakah ialah {v}?", match=False), 8)])),
        I("W", "surat-kiriman-rasmi", "Surat kiriman rasmi dan tidak rasmi", "Surat kiriman", "Format surat kiriman rasmi dan ciri surat kiriman tidak rasmi.", "alamat, tarikh, perkara, Yang benar dan tandatangan",
          "Surat rasmi ada perkara", "Surat kiriman rasmi ada alamat pengirim, alamat penerima, tarikh, panggilan Tuan, perkara, isi bernombor dan Yang benar.",
          ["Surat kiriman rasmi ditulis kepada pihak berkuasa atau organisasi, contohnya pengetua atau majlis perbandaran.",
           "Formatnya: alamat pengirim, alamat penerima, tarikh, panggilan hormat (Tuan,), perkara (huruf besar dan dihitamkan), isi bernombor, penutup Sekian, terima kasih., Yang benar, tandatangan dan nama penuh.",
           "Surat kiriman tidak rasmi ditulis kepada keluarga atau sahabat dengan bahasa yang mesra."],
          [("Di manakah perkara?", ["Selepas panggilan hormat."], "selepas Tuan,"), ("Penutup surat rasmi?", ["Sebelum tandatangan."], "Yang benar,")],
          [("Yang menyayangimu, (surat rasmi)", "Yang benar,"), ("perkara ditulis huruf kecil", "perkara ditulis huruf besar dan dihitamkan"), ("Ayahanda, (surat rasmi kepada pengetua)", "Tuan,")],
          [("Perlukah isi bernombor?", "Ya, isi surat kiriman rasmi lazimnya bernombor."), ("Adakah surat tidak rasmi ada perkara?", "Tidak, surat kiriman tidak rasmi tidak mempunyai perkara.")],
          lambda K: S5(K, [("Bahagian surat rasmi", RASMI, "Apakah yang betul tentang {k}?", "Bahagian manakah {v}?"),
                           ("Rasmi atau tidak rasmi?", SURATG, "Yang manakah ciri {g}?", "Yang manakah bukan ciri {g}?"),
                           ("Jenis karangan", KARANG, "Apakah {k}?", "Jenis karangan manakah {v}?")],
                       ["Surat rasmi mempunyai perkara.", "Surat rasmi diakhiri dengan Yang benar,.", "Perkara ditulis dengan huruf besar.", "Surat tidak rasmi ditulis kepada keluarga atau sahabat.",
                        "Isi surat rasmi lazimnya bernombor."],
                       [("Surat tidak rasmi mempunyai perkara.", "Surat tidak rasmi tiada perkara."), ("Surat rasmi diakhiri dengan Yang menyayangimu,.", "Ia diakhiri dengan Yang benar,."),
                        ("Perkara ditulis dengan huruf kecil.", "Ia ditulis dengan huruf besar."), ("Surat rasmi menggunakan bahasa pasar.", "Surat rasmi menggunakan bahasa baku."),
                        ("Tarikh tidak perlu dalam surat rasmi.", "Tarikh perlu ditulis.")], "surat kiriman")),
        I("R", "sejarah-bahasa-melayu", "Sejarah bahasa Melayu", "Sejarah bahasa", "Bahasa Melayu Kuno, Klasik dan Moden, tulisan Jawi dan Rumi, dan kedudukan bahasa kebangsaan.",
          "Kedukan Bukit, Batu Bersurat Terengganu, Perkara 152 dan DBP", "Dari batu bersurat ke bahasa kebangsaan", "Bahasa Melayu Kuno tercatat di Kedukan Bukit (683 M). Batu Bersurat Terengganu (1303) menggunakan Jawi.",
          ["Bahasa Melayu Kuno digunakan pada zaman Sriwijaya. Batu Bersurat Kedukan Bukit (683 M) ialah antara bukti terawal.",
           "Bahasa Melayu Klasik berkembang pada zaman Kesultanan Melayu Melaka dengan pengaruh Arab dan tulisan Jawi. Batu Bersurat Terengganu bertarikh 1303.",
           "Bahasa Melayu Moden bermula dengan Abdullah Munsyi. Perkara 152 Perlembagaan menjadikan bahasa Melayu bahasa kebangsaan, dan Dewan Bahasa dan Pustaka ditubuhkan pada tahun 1956."],
          [("Batu bersurat bertulisan Jawi tertua di Semenanjung?", ["Ditemui di Kuala Berang."], "Batu Bersurat Terengganu"), ("Perkara Perlembagaan tentang bahasa kebangsaan?", ["Nombor perkara."], "Perkara 152")],
          [("Batu Bersurat Terengganu bertulisan Pallava", "bertulisan Jawi"), ("DBP ditubuhkan pada 1990", "pada 1956"), ("bahasa Melayu Kuno dipengaruhi Arab", "dipengaruhi Sanskrit")],
          [("Mengapa bahasa Melayu menjadi lingua franca?", "Kerana kedudukan pelabuhan Melaka dan Kepulauan Melayu sebagai pusat perdagangan."), ("Siapakah Za’ba?", "Pendeta bahasa yang menulis Pelita Bahasa Melayu.")],
          lambda K: S5(K, [("Tokoh dan bukti", SEJ, "Apakah {k}?", "Apakah yang dimaksudkan: {v}?"), ("Zaman", SEJG, "Yang manakah berkaitan dengan {g}?", "Yang manakah tidak berkaitan dengan {g}?"),
                           ("Karya klasik", KLASIK, "Apakah {k}?", "Apakah karya atau istilah yang dimaksudkan: {v}?")],
                       ["Batu Bersurat Kedukan Bukit bertarikh 683 Masihi.", "Batu Bersurat Terengganu bertulisan Jawi.", "Perkara 152 menetapkan bahasa kebangsaan.", "Dewan Bahasa dan Pustaka ditubuhkan pada tahun 1956.",
                        "Abdullah Munsyi menulis Hikayat Abdullah."],
                       [("Batu Bersurat Terengganu bertulisan Rumi.", "Ia bertulisan Jawi."), ("Perkara 153 menetapkan bahasa kebangsaan.", "Perkara 152 yang menetapkannya."),
                        ("Dewan Bahasa dan Pustaka ditubuhkan pada tahun 1990.", "Ia ditubuhkan pada tahun 1956."), ("Bahasa Melayu Kuno dipengaruhi bahasa Portugis.", "Ia dipengaruhi bahasa Sanskrit."),
                        ("Raja Ali Haji menulis Hikayat Abdullah.", "Abdullah Munsyi yang menulisnya.")], "sejarah bahasa Melayu")),
    ]


def _f3():
    return [
        I("G", "ayat-songsang", "Ayat susunan biasa dan ayat songsang", "Ayat songsang", "Ayat susunan biasa (subjek + predikat) dan ayat songsang (predikat + subjek).", "Bunga itu cantik → Cantik bunga itu",
          "Predikat di hadapan = ayat songsang", "Susunan biasa: subjek dahulu. Susunan songsang: predikat dahulu, contohnya Cantik sungguh bunga itu.",
          ["Ayat susunan biasa: subjek + predikat. Bunga itu | cantik sungguh.", "Ayat songsang: predikat + subjek. Cantik sungguh | bunga itu.",
           "Ayat songsang digunakan untuk memberi penegasan, terutama dalam karya kreatif. Dalam penulisan rasmi, susunan biasa lebih digalakkan."],
          [("Songsangkan: Ibu pergi ke pasar.", ["Predikat ke pasar pergi dipindahkan ke hadapan."], "Ke pasar ibu pergi."), ("Jenis: Pandai budak itu.", ["Predikat pandai di hadapan."], "ayat songsang")],
          [("Cantik bunga itu = susunan biasa", "= ayat songsang"), ("Ibu pasar ke pergi", "Ke pasar ibu pergi"), ("susunan biasa: predikat dahulu", "susunan biasa: subjek dahulu")],
          [("Mengapa penulis menggunakan ayat songsang?", "Untuk menegaskan predikat dan memberi kesan gaya."), ("Adakah ayat songsang salah?", "Tidak, tetapi ia jarang digunakan dalam penulisan rasmi.")],
          lambda K: S5(K, [("Biasa atau songsang?", SONG, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"), ("Tukar susunan", [(K.F(song_q), 20)]),
                           ("Pola ayat dasar", POLA, "Apakah pola ayat: {k}", "Ayat manakah berpola {v}?", dict(match=False))],
                       ["Ayat songsang mendahulukan predikat.", "Susunan biasa mendahulukan subjek.", "Cantik sungguh bunga itu ialah ayat songsang.", "Ayat songsang memberi penegasan.",
                        "Ibu pergi ke pasar ialah susunan biasa."],
                       [("Susunan biasa mendahulukan predikat.", "Susunan biasa mendahulukan subjek."), ("Pandai budak itu ialah susunan biasa.", "Ia ialah ayat songsang."),
                        ("Ayat songsang sentiasa salah.", "Ayat songsang betul tetapi jarang dalam penulisan rasmi."), ("Ayat songsang mendahulukan subjek.", "Ia mendahulukan predikat."),
                        ("Ke pasar ibu pergi ialah susunan biasa.", "Ia ialah ayat songsang.")], "ayat songsang")),
        I("R", "laras-bahasa", "Laras bahasa", "Laras bahasa", "Variasi bahasa mengikut bidang: laras sains, sukan, ekonomi, iklan, undang-undang dan sastera.", "laras sains, sukan, ekonomi, iklan dan undang-undang",
          "Bidang lain, bahasa lain", "Laras bahasa ialah gaya bahasa mengikut bidang. Laras sains tepat dan teknikal, laras iklan pendek dan memujuk.",
          ["Laras bahasa ialah variasi bahasa mengikut bidang dan situasi.", "Laras sains menggunakan istilah teknikal. Laras ekonomi menggunakan istilah kewangan. Laras sukan bersemangat.",
           "Laras iklan pendek dan memujuk. Laras undang-undang panjang dan tepat. Laras sastera indah dan menggunakan gaya bahasa."],
          [("Laras: jimat sehingga 50 peratus", ["Memujuk pembeli."], "laras iklan"), ("Laras: kadar inflasi meningkat", ["Istilah kewangan."], "laras ekonomi")],
          [("penjaga gol menepis bola = laras sains", "= laras sukan"), ("laras iklan menggunakan ayat panjang", "laras iklan menggunakan ayat pendek"), ("laras undang-undang menggunakan bahasa santai", "menggunakan bahasa tepat dan formal")],
          [("Mengapa perlu tahu laras bahasa?", "Supaya kita menggunakan bahasa yang sesuai dengan situasi dan bidang."), ("Adakah laras bahasa sama dengan dialek?", "Tidak. Dialek berbeza mengikut tempat, laras berbeza mengikut bidang.")],
          lambda K: S5(K, [("Kenal pasti laras", LARAS, "Ungkapan manakah ialah {g}?", "Ungkapan manakah bukan {g}?"), ("Ciri laras", LARASR, "Apakah ciri {k}?", "Laras manakah {v}?"),
                           ("Lagi contoh", LARAS, "Contoh manakah sesuai untuk {g}?", "Contoh manakah tidak sesuai untuk {g}?")],
                       ["Laras sains menggunakan istilah teknikal.", "Laras iklan menggunakan ayat pendek yang memujuk.", "Laras bahasa berbeza mengikut bidang.", "Kadar inflasi meningkat ialah laras ekonomi.",
                        "Laras sastera menggunakan gaya bahasa yang indah."],
                       [("Laras iklan menggunakan ayat yang panjang.", "Ia menggunakan ayat pendek."), ("Laras bahasa sama dengan dialek.", "Laras berbeza mengikut bidang, dialek mengikut tempat."),
                        ("Penjaga gol menepis bola ialah laras sains.", "Ia ialah laras sukan."), ("Laras undang-undang menggunakan bahasa santai.", "Ia menggunakan bahasa formal."),
                        ("Laras sains penuh dengan gaya bahasa.", "Laras sains tepat dan teknikal.")], "laras bahasa")),
        I("S", "peribahasa-lanjutan", "Peribahasa dan ungkapan", "Peribahasa lanjutan", "Peribahasa dan ungkapan yang lazim dalam penulisan.", "berakit-rakit ke hulu, seperti telur di hujung tanduk, tin kosong",
          "Peribahasa memperindah karangan", "Gunakan peribahasa yang sesuai dengan isi karangan supaya hujah lebih menarik.",
          ["Peribahasa ialah ungkapan tetap yang membawa makna kiasan dan nasihat.", "Contohnya, berakit-rakit ke hulu, berenang-renang ke tepian bermaksud bersusah-susah dahulu, bersenang-senang kemudian.",
           "Ungkapan (simpulan bahasa) pula pendek, contohnya tin kosong dan lipas kudung."],
          [("Maksud seperti telur di hujung tanduk?", ["Telur mudah jatuh dan pecah."], "dalam keadaan yang sangat berbahaya"), ("Ungkapan untuk orang kedekut?", ["Tangkai buah jering."], "tangkai jering")],
          [("hangat-hangat tahi ayam = sangat rajin", "= bersemangat pada awal sahaja"), ("tin kosong = bekas kosong", "= orang yang banyak cakap tetapi tidak berilmu"), ("berakit-rakit ke hilir", "berakit-rakit ke hulu")],
          [("Di manakah peribahasa diletakkan dalam karangan?", "Selalunya di pendahuluan atau penutup, tetapi juga dalam huraian."), ("Bolehkah peribahasa diubah?", "Tidak. Susunan peribahasa adalah tetap.")],
          lambda K: S5(K, [("Maksud peribahasa", PERI2, "Apakah maksud peribahasa {k}?", "Peribahasa manakah bermaksud {v}?"), ("Ungkapan", UNGK, "Apakah maksud ungkapan {k}?", "Ungkapan manakah bermaksud {v}?"),
                           ("Lagi peribahasa", PERI2[::-1], "Peribahasa {k} membawa maksud …", "Pilih peribahasa yang membawa maksud: {v}.")],
                       ["Tin kosong bermaksud orang yang banyak cakap tetapi tidak berilmu.", "Seperti telur di hujung tanduk bermaksud dalam bahaya.", "Peribahasa mempunyai susunan yang tetap.",
                        "Tangkai jering bermaksud kedekut.", "Hangat-hangat tahi ayam bermaksud bersemangat pada awalnya sahaja."],
                       [("Tin kosong bermaksud bekas yang kosong.", "Ia bermaksud orang yang banyak cakap tetapi tidak berilmu."), ("Tangkai jering bermaksud pemurah.", "Ia bermaksud kedekut."),
                        ("Peribahasa boleh diubah susunannya.", "Susunannya tetap."), ("Hangat-hangat tahi ayam bermaksud sangat tekun.", "Ia bermaksud bersemangat pada awalnya sahaja."),
                        ("Lipas kudung bermaksud sangat lambat.", "Ia bermaksud sangat pantas.")], "peribahasa dan ungkapan")),
        I("W", "jenis-karangan", "Jenis dan struktur karangan", "Jenis karangan", "Jenis karangan berformat dan tidak berformat serta struktur pendahuluan, isi dan penutup.",
          "ucapan, laporan, berita, rencana, perbahasan dan struktur perenggan", "Pendahuluan, isi, penutup", "Setiap karangan ada pendahuluan, isi dan penutup. Karangan berformat mempunyai ciri khusus.",
          ["Struktur karangan: pendahuluan, isi (dengan huraian dan contoh) dan penutup.", "Karangan berformat seperti ucapan, laporan, berita, rencana, perbahasan dan surat mempunyai format khas.",
           "Karangan tidak berformat termasuk karangan fakta, keperihalan, cerita dan autobiografi."],
          [("Karangan yang menggunakan Tuan Speaker?", ["Ada usul dan pihak."], "perbahasan"), ("Perenggan yang membuat kesimpulan?", ["Perenggan terakhir."], "penutup")],
          [("laporan tidak perlu nama pelapor", "laporan perlu nama, jawatan dan tandatangan pelapor"), ("berita tanpa tempat dan tarikh", "berita bermula dengan tempat dan tarikh"),
           ("ucapan tanpa sapaan hormat", "ucapan bermula dengan sapaan hormat")],
          [("Apakah ayat topik?", "Ayat yang menyatakan isi utama sesuatu perenggan, biasanya di awal perenggan."), ("Berapa isi dalam karangan?", "Biasanya lima atau enam isi, setiap satu dalam perenggan sendiri.")],
          lambda K: S5(K, [("Jenis karangan", KARANG, "Apakah {k}?", "Jenis karangan manakah {v}?"), ("Ciri format", KARG, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Struktur", STR, "Apakah {k} dalam karangan?", "Apakah istilah untuk {v}?")],
                       ["Karangan mempunyai pendahuluan, isi dan penutup.", "Perbahasan menggunakan sapaan Tuan Speaker.", "Laporan mempunyai nama dan jawatan pelapor.", "Ayat topik menyatakan isi utama perenggan.",
                        "Berita menyatakan tempat dan tarikh di awal."],
                       [("Laporan tidak perlu nama pelapor.", "Laporan perlu nama pelapor."), ("Penutup ialah perenggan pertama.", "Penutup ialah perenggan akhir."),
                        ("Ucapan tidak ada sapaan.", "Ucapan bermula dengan sapaan hormat."), ("Perbahasan hanya menyokong usul.", "Perbahasan menyokong atau membangkang."),
                        ("Ayat topik berada di akhir karangan.", "Ayat topik biasanya di awal perenggan.")], "karangan")),
    ]


def _f4():
    return [
        I("G", "frasa-dan-pola-ayat", "Frasa dan pola ayat dasar", "Frasa dan pola ayat", "Frasa nama, frasa kerja, frasa adjektif, frasa sendi nama dan empat pola ayat dasar.", "FN + FN, FN + FK, FN + FA dan FN + FS",
          "Empat pola ayat dasar", "Subjek ialah frasa nama. Predikat boleh jadi frasa nama, frasa kerja, frasa adjektif atau frasa sendi nama.",
          ["Frasa ialah gabungan perkataan yang tidak mempunyai subjek dan predikat: buku cerita, sedang membaca, sangat cantik, di rumah.",
           "Bahasa Melayu ada empat pola ayat dasar: FN + FN (Ali murid), FN + FK (Adik tidur), FN + FA (Bunga itu cantik), FN + FS (Ibu di dapur).",
           "Kenal pasti predikat untuk menentukan pola ayat."],
          [("Pola: Ibu di dapur.", ["Predikat di dapur ialah frasa sendi nama."], "FN + FS"), ("Jenis frasa: sangat cantik", ["Inti frasa ialah cantik."], "frasa adjektif")],
          [("Bunga itu cantik = FN + FK", "= FN + FA"), ("di rumah = frasa nama", "= frasa sendi nama"), ("sedang membaca = frasa adjektif", "= frasa kerja")],
          [("Apakah beza frasa dan ayat?", "Ayat ada subjek dan predikat, frasa tidak."), ("Adakah subjek selalu frasa nama?", "Ya, dalam pola ayat dasar subjek ialah frasa nama.")],
          lambda K: S5(K, [("Jenis frasa", FRASA, "Yang manakah {g}?", "Yang manakah bukan {g}?"), ("Pola ayat", POLA, "Apakah pola ayat: {k}", "Ayat manakah berpola {v}?", dict(match=False)),
                           ("Ialah, adalah, tidak, bukan", [(K.F(B.gap, PEMERI), 20)])],
                       ["Ali murid ialah pola FN + FN.", "Adik tidur ialah pola FN + FK.", "Di rumah ialah frasa sendi nama.", "Ayat ada subjek dan predikat.", "Sangat cantik ialah frasa adjektif."],
                       [("Bunga itu cantik ialah pola FN + FK.", "Ia ialah FN + FA."), ("Di rumah ialah frasa nama.", "Ia ialah frasa sendi nama."), ("Frasa ada subjek dan predikat.", "Ayat ada subjek dan predikat."),
                        ("Ibu di dapur ialah pola FN + FA.", "Ia ialah FN + FS."), ("Sedang membaca ialah frasa nama.", "Ia ialah frasa kerja.")], "frasa dan pola ayat")),
        I("R", "kesusasteraan-melayu-klasik", "Kesusasteraan Melayu klasik", "Sastera klasik", "Prosa dan puisi tradisional, hikayat dan karya agung Melayu.", "Hikayat Hang Tuah, Sejarah Melayu, hikayat dan cerita rakyat",
          "Hikayat, syair, pantun dan gurindam", "Prosa tradisional termasuk hikayat dan cerita rakyat. Puisi tradisional termasuk pantun, syair, gurindam dan seloka.",
          ["Kesusasteraan Melayu klasik terbahagi kepada prosa tradisional dan puisi tradisional.", "Prosa tradisional: hikayat, cerita jenaka, cerita binatang, mitos dan legenda.",
           "Karya agung seperti Hikayat Hang Tuah dan Sejarah Melayu menggambarkan kehidupan istana dan masyarakat Melayu lama."],
          [("Karya tentang Kesultanan Melayu Melaka?", ["Juga dipanggil Sulalatus Salatin."], "Sejarah Melayu"), ("Pak Pandir ialah watak …", ["Cerita lucu."], "cerita jenaka")],
          [("Hikayat Hang Tuah ialah puisi", "ialah prosa"), ("syair ialah karya moden", "syair ialah puisi tradisional"), ("Gurindam Dua Belas oleh Tun Sri Lanang", "oleh Raja Ali Haji")],
          [("Mengapa karya klasik penting?", "Ia merakam nilai, adat dan sejarah masyarakat Melayu."), ("Apakah cerita penglipur lara?", "Cerita lisan yang disampaikan oleh tukang cerita untuk menghiburkan.")],
          lambda K: S5(K, [("Karya dan istilah", KLASIK, "Apakah {k}?", "Apakah karya atau istilah yang dimaksudkan: {v}?"), ("Jenis karya", KLASG, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Puisi tradisional", [("syair", "puisi empat baris serangkap dengan rima aaaa"), ("gurindam", "puisi dua baris serangkap dengan rima aa"),
                                                  ("pantun", "puisi empat baris dengan pembayang dan maksud"), ("seloka", "puisi yang berisi sindiran atau jenaka"),
                                                  ("teromba", "puisi adat masyarakat Melayu"), ("nazam", "puisi yang berisi nasihat dan dilagukan")],
                            "Apakah {k}?", "Puisi tradisional manakah ialah {v}?")],
                       ["Hikayat Hang Tuah ialah prosa tradisional.", "Sejarah Melayu juga dikenali sebagai Sulalatus Salatin.", "Gurindam Dua Belas dikarang oleh Raja Ali Haji.", "Syair ialah puisi tradisional.",
                        "Pak Pandir ialah watak cerita jenaka."],
                       [("Hikayat Hang Tuah ialah puisi.", "Ia ialah prosa."), ("Syair ialah karya moden.", "Syair ialah puisi tradisional."), ("Sajak ialah puisi tradisional.", "Sajak ialah puisi moden."),
                        ("Gurindam Dua Belas dikarang oleh Abdullah Munsyi.", "Ia dikarang oleh Raja Ali Haji."), ("Cerita binatang tidak membawa pengajaran.", "Cerita binatang membawa pengajaran.")], "kesusasteraan Melayu klasik")),
        I("G", "kata-ganda-dan-majmuk-lanjutan", "Kata ganda dan kata majmuk lanjutan", "Ganda dan majmuk", "Ejaan dan penggunaan kata ganda serta kata majmuk dalam penulisan.", "gandaan kata majmuk, ganda berimbuhan dan ejaan",
          "Jalan-jalan raya, bukan jalan raya-raya", "Kata majmuk digandakan pada kata pertama sahaja, kecuali yang telah mantap: setiausaha-setiausaha.",
          ["Kata majmuk yang ditulis terpisah digandakan pada kata pertama: jalan-jalan raya, kapal-kapal terbang.",
           "Kata majmuk yang telah mantap digandakan sepenuhnya: setiausaha-setiausaha, jawatankuasa-jawatankuasa.",
           "Kata ganda tidak digunakan selepas penanda jamak seperti semua, para, banyak, beberapa dan pelbagai."],
          [("Gandaan bilik darjah?", ["Kata pertama sahaja."], "bilik-bilik darjah"), ("Gandaan setiausaha?", ["Kata majmuk mantap."], "setiausaha-setiausaha")],
          [("bilik darjah-darjah", "bilik-bilik darjah"), ("setia-setiausaha", "setiausaha-setiausaha"), ("beberapa buku-buku", "beberapa buku")],
          [("Bagaimana menulis kata ganda berimbuhan?", "Imbuhan diletakkan pada keseluruhan: berlari-lari, sayur-sayuran, kebiru-biruan."), ("Adakah kanak-kanak boleh dipendekkan?", "Dalam penulisan rasmi, tulis kanak-kanak, bukan kanak2.")],
          lambda K: S5(K, [("Gandaan kata majmuk", [(K.F(gan_q), 20)]), ("Ejaan kata majmuk", [(K.F(B.spell, MAJS, "Kata majmuk manakah dieja dengan betul?"), 20)]),
                           ("Kesalahan kata ganda", [(K.F(salah_q), 10), (K.G(MAJG, "Yang manakah {g}?", "Yang manakah bukan {g}?"), 10)])],
                       ["Gandaan jalan raya ialah jalan-jalan raya.", "Gandaan setiausaha ialah setiausaha-setiausaha.", "Selepas semua, kata nama tidak digandakan.", "Kapal terbang ditulis terpisah.",
                        "Jawatankuasa ditulis bercantum."],
                       [("Gandaan jalan raya ialah jalan raya-raya.", "Gandaan yang betul ialah jalan-jalan raya."), ("Gandaan setiausaha ialah setia-setiausaha.", "Ia ialah setiausaha-setiausaha."),
                        ("Selepas semua, kata nama digandakan.", "Ia tidak digandakan."), ("Jawatankuasa ditulis terpisah.", "Ia ditulis bercantum."),
                        ("Kapal terbang ditulis bercantum.", "Ia ditulis terpisah.")], "kata ganda dan kata majmuk",
                       mix=[(K.F(gan_q), 2), (K.F(B.spell, MAJS, "Kata majmuk manakah dieja dengan betul?"), 2), (K.P(MAJM, "Apakah jenis kata majmuk {k}?", "Yang manakah {v}?", match=False), 16)])),
        I("W", "karangan-berformat-spm", "Karangan berformat", "Karangan berformat", "Format ucapan, laporan, berita, rencana dan perbahasan untuk peperiksaan.", "sapaan, tajuk, nama pelapor dan penutup",
          "Format membawa markah", "Setiap karangan berformat mempunyai ciri wajib, contohnya sapaan dalam ucapan dan nama pelapor dalam laporan.",
          ["Ucapan bermula dengan sapaan hormat mengikut hierarki dan berakhir dengan ucapan terima kasih.", "Laporan mempunyai tajuk, isi bernombor atau berperenggan dan nama, jawatan serta tandatangan pelapor.",
           "Berita bermula dengan tempat dan tarikh. Rencana mempunyai tajuk dan nama penulis. Perbahasan menggunakan Tuan Speaker dan menyebut pihak kerajaan atau pembangkang."],
          [("Karangan yang bermula dengan KUALA LUMPUR, 5 Mac –", ["Tempat dan tarikh di awal."], "berita"), ("Penutup ucapan?", ["Hadirin perlu dihargai."], "ucapan terima kasih")],
          [("laporan tanpa nama pelapor", "laporan dengan nama, jawatan dan tandatangan pelapor"), ("rencana tanpa tajuk", "rencana mempunyai tajuk"), ("ucapan tanpa sapaan", "ucapan bermula dengan sapaan hormat")],
          [("Bolehkah laporan ditulis dalam ragam aktif?", "Boleh, tetapi ragam pasif lazim digunakan dalam laporan."), ("Siapakah yang disapa dahulu dalam ucapan?", "Orang yang paling tinggi kedudukannya.")],
          lambda K: S5(K, [("Ciri format", KARG, "Yang manakah {g}?", "Yang manakah bukan {g}?"), ("Jenis karangan", KARANG, "Apakah {k}?", "Jenis karangan manakah {v}?"),
                           ("Penanda wacana", [(k, v) for k, v in __import__("bm_y4").WAC], "Penanda wacana {k} digunakan untuk …", "Penanda wacana manakah digunakan untuk {v}?", dict(match=False))],
                       ["Berita bermula dengan tempat dan tarikh.", "Ucapan diakhiri dengan ucapan terima kasih.", "Laporan mempunyai nama pelapor.", "Perbahasan menggunakan sapaan Tuan Speaker.",
                        "Rencana mempunyai tajuk dan nama penulis."],
                       [("Berita tidak perlu tarikh.", "Berita bermula dengan tempat dan tarikh."), ("Laporan tidak perlu nama pelapor.", "Laporan memerlukan nama pelapor."),
                        ("Perbahasan menggunakan sapaan Tuan Pengerusi Speaker sahaja.", "Perbahasan menggunakan Tuan Speaker."), ("Ucapan tidak memerlukan sapaan.", "Ucapan bermula dengan sapaan hormat."),
                        ("Rencana tidak mempunyai tajuk.", "Rencana mempunyai tajuk.")], "karangan berformat")),
    ]


def _f5():
    return [
        I("R", "sasterawan-negara", "Sasterawan Negara dan karya", "Sasterawan Negara", "Sasterawan Negara Malaysia dan karya-karya mereka.", "Keris Mas, Usman Awang, A. Samad Said, Shahnon Ahmad dan Zurinah Hassan",
          "Anugerah Sastera Negara sejak 1981", "Sasterawan Negara ialah gelaran tertinggi bagi penulis Malaysia. Keris Mas ialah yang pertama (1981).",
          ["Anugerah Sastera Negara diberikan kepada penulis yang banyak menyumbang kepada kesusasteraan Melayu.", "Keris Mas ialah Sasterawan Negara pertama. Shahnon Ahmad menulis Ranjau Sepanjang Jalan, A. Samad Said menulis Salina.",
           "Usman Awang terkenal dengan puisi dan drama Uda dan Dara. Zurinah Hassan ialah penyair wanita pertama yang menerima gelaran ini."],
          [("Pengarang Salina?", ["Novel tentang kehidupan selepas perang."], "A. Samad Said"), ("Sasterawan Negara pertama?", ["Diiktiraf pada tahun 1981."], "Keris Mas")],
          [("Usman Awang menulis Salina", "A. Samad Said menulis Salina"), ("Sasterawan Negara pertama ialah Shahnon Ahmad", "ialah Keris Mas"), ("Interlok oleh Arena Wati", "Interlok oleh Abdullah Hussain")],
          [("Siapakah yang memberikan anugerah ini?", "Kerajaan Malaysia, melalui Anugerah Sastera Negara."), ("Adakah semua Sasterawan Negara novelis?", "Tidak. Ada penyair, dramatis dan novelis.")],
          lambda K: S5(K, [("Tokoh dan karya", SN, "Siapakah {k}?", "Sasterawan Negara manakah {v}?"), ("Jenis penulis", SNG, "Siapakah antara berikut {g}?", "Siapakah antara berikut bukan {g}?"),
                           ("Karya klasik", KLASIK, "Apakah {k}?", "Apakah karya atau istilah yang dimaksudkan: {v}?")],
                       ["Keris Mas ialah Sasterawan Negara pertama.", "A. Samad Said menulis Salina.", "Shahnon Ahmad menulis Ranjau Sepanjang Jalan.", "Abdullah Hussain menulis Interlok.",
                        "Zurinah Hassan ialah penyair wanita pertama yang menjadi Sasterawan Negara."],
                       [("Usman Awang menulis Salina.", "A. Samad Said menulis Salina."), ("Shahnon Ahmad ialah Sasterawan Negara pertama.", "Keris Mas ialah yang pertama."),
                        ("Interlok ditulis oleh Arena Wati.", "Interlok ditulis oleh Abdullah Hussain."), ("Semua Sasterawan Negara ialah novelis.", "Ada penyair dan dramatis juga."),
                        ("Uda dan Dara ditulis oleh A. Samad Said.", "Ia ditulis oleh Usman Awang.")], "Sasterawan Negara")),
        I("G", "kesalahan-bahasa-spm", "Kesalahan bahasa dalam peperiksaan", "Kesalahan bahasa", "Mengenal pasti dan membetulkan kesalahan ejaan, istilah, tatabahasa dan tanda baca.", "kesalahan lazim yang sering berulang",
          "Kenal pasti, betulkan, semak", "Semak kata sendi, kata ganda, kata penguat, imbuhan, kata pemeri dan ejaan kata pinjaman.",
          ["Banyak kesalahan berulang: dari/daripada, kata ganda selepas penanda jamak, dua kata penguat, di mana sebagai penghubung.",
           "Semak imbuhan: menyertai, bekerjasama, menitikberatkan. Semak kata pemeri: ialah sebelum frasa nama, adalah sebelum frasa adjektif dan frasa sendi nama.",
           "Semak ejaan kata pinjaman: aktiviti, kualiti, universiti, televisyen."],
          [("Betulkan: semua pelajar-pelajar", ["Semua sudah jamak."], "semua pelajar"), ("Ejaan: kwaliti atau kualiti?", ["Ejaan baku."], "kualiti")],
          [("berkerjasama", "bekerjasama"), ("paling tercantik", "paling cantik"), ("aktivitas", "aktiviti")],
          [("Bagaimana mengelakkan kesalahan?", "Baca semula karangan dan semak satu jenis kesalahan pada satu masa."), ("Mengapa berkerjasama salah?", "Awalan ber- menjadi be- apabila kata dasar bermula dengan suku kata er: bekerja, bekerjasama.")],
          lambda K: S5(K, [("Ayat yang betul", [(K.F(salah_q), 20)]), ("Betulkan ayat", [(K.F(salah_cari), 20)]),
                           ("Ejaan baku", [(K.F(B.spell, __import__("bm_y4").EJAAN), 20)])],
                       ["Bekerjasama ialah ejaan yang betul.", "Daripada digunakan untuk perbandingan.", "Selepas para, kata nama tidak digandakan.", "Ejaan yang betul ialah kualiti.",
                        "Satu kata penguat sudah memadai."],
                       [("Berkerjasama ialah ejaan yang betul.", "Bekerjasama ialah ejaan yang betul."), ("Paling tercantik ialah bentuk yang betul.", "Paling cantik."),
                        ("Aktivitas ialah ejaan baku bahasa Melayu.", "Ejaan baku ialah aktiviti."), ("Di mana boleh menjadi penghubung dalam ayat penyata.", "Di mana ialah kata tanya."),
                        ("Para pelajar-pelajar ialah bentuk yang betul.", "Para pelajar.")], "kesalahan bahasa",
                       mix=[(K.F(salah_q), 3), (K.F(salah_cari), 3), (K.F(B.gap, PEMERI), 14)])),
        I("S", "peribahasa-dan-ungkapan-spm", "Peribahasa dan ungkapan dalam penulisan", "Peribahasa dan ungkapan", "Peribahasa dan ungkapan yang sesuai untuk karangan dan pemahaman.",
          "peribahasa nasihat, ungkapan kiasan dan penggunaannya", "Peribahasa yang tepat, karangan yang hidup", "Pilih peribahasa yang sesuai dengan konteks ayat, bukan sekadar menghafal.",
          ["Peribahasa dan ungkapan menambah keindahan bahasa dan kekuatan hujah.", "Fahami maksud setiap peribahasa supaya dapat digunakan dalam konteks yang betul.",
           "Contoh: gajah sama gajah berjuang, pelanduk mati di tengah-tengah sesuai untuk isu orang kecil menjadi mangsa."],
          [("Peribahasa untuk kejayaan memerlukan usaha?", ["Ruyung perlu dipecahkan untuk mendapat sagu."], "kalau tidak dipecahkan ruyung, manakan dapat sagunya"),
           ("Maksud lintah darat?", ["Lintah menghisap darah."], "orang yang meminjamkan wang dengan bunga tinggi")],
          [("air muka = air di muka", "= rupa wajah yang menunjukkan perasaan"), ("biar cepat asalkan selamat", "biar lambat asalkan selamat"), ("darah daging = darah dan daging", "= anak atau keluarga sendiri")],
          [("Berapa banyak peribahasa perlu digunakan?", "Satu atau dua yang tepat sudah memadai dalam sebuah karangan."), ("Bolehkah peribahasa diletakkan di penutup?", "Ya, peribahasa sering digunakan untuk merumuskan.")],
          lambda K: S5(K, [("Maksud peribahasa", PERI2, "Apakah maksud peribahasa {k}?", "Peribahasa manakah bermaksud {v}?"),
                           ("Ungkapan", UNGK, "Ungkapan {k} bermaksud …", "Pilih ungkapan yang bermaksud: {v}."),
                           ("Peribahasa umum", __import__("bm_y4").PERI, "Peribahasa {k} membawa maksud …", "Pilih peribahasa yang membawa maksud: {v}.")],
                       ["Lintah darat bermaksud orang yang meminjamkan wang dengan bunga tinggi.", "Darah daging bermaksud keluarga sendiri.", "Biar lambat asalkan selamat menasihati supaya berhati-hati.",
                        "Air muka bermaksud rupa wajah yang menunjukkan perasaan.", "Cahaya mata bermaksud anak."],
                       [("Cahaya mata bermaksud lampu.", "Ia bermaksud anak."), ("Lintah darat bermaksud haiwan di sawah.", "Ia bermaksud orang yang meminjamkan wang dengan bunga tinggi."),
                        ("Darah daging bermaksud makanan.", "Ia bermaksud keluarga sendiri."), ("Biar cepat asalkan selamat ialah peribahasa yang betul.", "Yang betul: biar lambat asalkan selamat."),
                        ("Peribahasa hanya untuk pantun.", "Peribahasa juga digunakan dalam karangan.")], "peribahasa dan ungkapan")),
        I("R", "unsur-sastera-dan-gaya-bahasa", "Unsur sastera dan gaya bahasa", "Unsur sastera", "Menganalisis tema, persoalan, watak, plot, latar, gaya bahasa dan nilai dalam karya.",
          "analisis karya: tema, persoalan, gaya bahasa dan nilai", "Analisis karya langkah demi langkah", "Kenal pasti tema dahulu, kemudian persoalan, watak, plot, latar, gaya bahasa dan nilai.",
          ["Analisis karya bermula dengan tema dan persoalan.", "Kemudian kenal pasti watak, plot, latar dan sudut pandangan.",
           "Gaya bahasa seperti simile, metafora dan personifikasi menjadikan karya lebih berkesan. Nilai dan pengajaran ialah mesej kepada pembaca."],
          [("Gaya bahasa: hatinya bagai kaca", ["Ada bagai."], "simile"), ("Sifat baik dalam cerita disebut …", ["Bukan pengajaran."], "nilai")],
          [("tema = nilai", "tema ialah idea utama, nilai ialah sifat baik"), ("metafora menggunakan seperti", "simile menggunakan seperti"), ("plot = latar", "plot ialah jalinan peristiwa")],
          [("Bagaimana menulis jawapan analisis?", "Nyatakan unsur, berikan bukti daripada teks dan huraikan kesannya."), ("Apakah beza tema dan persoalan?", "Tema ialah idea utama; persoalan ialah idea-idea sampingan.")],
          lambda K: S5(K, [("Istilah prosa", PROSA, "Apakah {k}?", "Apakah istilah untuk {v}?"), ("Gaya bahasa", GAYAX, "Contoh manakah ialah {g}?", "Contoh manakah bukan {g}?"),
                           ("Tahap plot", PLOT, "Yang manakah berlaku pada tahap {g}?", "Yang manakah tidak berlaku pada tahap {g}?")],
                       ["Tema ialah idea utama karya.", "Simile menggunakan seperti atau bagai.", "Peleraian ialah penyelesaian konflik.", "Nilai ialah sifat baik dalam cerita.",
                        "Persoalan ialah idea sampingan dalam karya."],
                       [("Tema ialah sifat baik dalam cerita.", "Itu nilai."), ("Metafora menggunakan seperti.", "Simile menggunakan seperti."), ("Klimaks ialah pengenalan watak.", "Klimaks ialah saat paling menegangkan."),
                        ("Persoalan sama dengan tema.", "Persoalan ialah idea sampingan."), ("Latar ialah jalinan peristiwa.", "Plot ialah jalinan peristiwa.")], "unsur sastera")),
    ]
