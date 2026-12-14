# -*- coding: utf-8 -*-
"""Bahasa Melayu Tahun 1–3."""
import bm
from bm import I, S5, it

B = bm

WORDS = ["ayam", "bola", "cawan", "durian", "epal", "gajah", "harimau", "ikan", "jam", "kucing", "lembu", "meja", "nanas", "oren", "pensel", "rumah",
         "sekolah", "topi", "ular", "wau", "yoyo", "zirafah", "buku", "kasut", "lori", "pisang", "rambutan", "tikus", "beg", "katak"]
SUKU = ["bu-ku", "ma-ta", "me-ja", "ku-da", "ba-tu", "bo-la", "ka-ki", "ru-mah", "ga-jah", "ke-la-pa", "pi-sang", "ku-cing", "se-ko-lah", "ha-ri-mau",
        "ram-bu-tan", "ta-ngan", "ka-sut", "ba-ju", "pin-tu", "ti-kus", "ka-tak", "be-ru-ang", "te-li-nga", "ke-re-ta", "ba-si-kal", "pe-sa-wat",
        "ku-pu-ku-pu", "ce-pat", "a-nak", "i-kan", "u-lar", "e-pal", "ja-gung", "ten-te-ra", "per-pus-ta-ka-an", "ma-ka-nan"]
VK = {"huruf vokal": ["a", "e", "i", "o", "u"], "huruf konsonan": ["b", "c", "d", "f", "g", "h", "j", "k", "l", "m", "n", "p", "r", "s", "t", "w", "y", "z"]}
AWAL = [("ayam", "a"), ("bola", "b"), ("cawan", "c"), ("durian", "d"), ("epal", "e"), ("gajah", "g"), ("harimau", "h"), ("ikan", "i"), ("jam", "j"),
        ("kucing", "k"), ("lembu", "l"), ("meja", "m"), ("nanas", "n"), ("oren", "o"), ("pensel", "p"), ("rumah", "r"), ("sekolah", "s"), ("topi", "t"),
        ("ular", "u"), ("wau", "w"), ("yoyo", "y"), ("zirafah", "z")]
NAMA = {"kata nama am": ["kucing", "sekolah", "guru", "bandar", "sungai", "kereta", "budak", "pokok", "gunung", "pulau", "negeri", "buku"],
        "kata nama khas": ["Ali", "Siti", "Kuala Lumpur", "Sungai Pahang", "Gunung Kinabalu", "Pulau Pinang", "Johor", "Encik Ahmad", "Hari Raya", "Selasa", "Malaysia", "Sabah"]}
KHAS = [("Ali pergi ke Melaka.", ["ali pergi ke Melaka.", "Ali pergi ke melaka.", "ali pergi ke melaka."]),
        ("Siti tinggal di Ipoh.", ["siti tinggal di Ipoh.", "Siti tinggal di ipoh.", "siti tinggal di ipoh."]),
        ("Kami melawat Zoo Negara.", ["kami melawat Zoo Negara.", "Kami melawat zoo negara.", "Kami melawat Zoo negara."]),
        ("Hari ini hari Isnin.", ["hari ini hari Isnin.", "Hari ini hari isnin.", "hari ini hari isnin."]),
        ("Ayah bekerja di Kuching.", ["ayah bekerja di Kuching.", "Ayah bekerja di kuching.", "ayah bekerja di kuching."]),
        ("Mei Ling suka membaca.", ["mei Ling suka membaca.", "Mei ling suka membaca.", "mei ling suka membaca."]),
        ("Kumar berasal dari Perak.", ["kumar berasal dari Perak.", "Kumar berasal dari perak.", "kumar berasal dari perak."]),
        ("Kami mendaki Gunung Ledang.", ["kami mendaki Gunung Ledang.", "Kami mendaki gunung ledang.", "Kami mendaki Gunung ledang."]),
        ("Ibu membeli ikan di Kota Bharu.", ["ibu membeli ikan di Kota Bharu.", "Ibu membeli ikan di kota bharu.", "Ibu membeli ikan di Kota bharu."]),
        ("Cikgu Aminah mengajar kami.", ["cikgu Aminah mengajar kami.", "Cikgu aminah mengajar kami.", "cikgu aminah mengajar kami."]),
        ("Kami berkelah di Port Dickson.", ["kami berkelah di Port Dickson.", "Kami berkelah di port dickson.", "Kami berkelah di Port dickson."]),
        ("Adik lahir pada bulan Mac.", ["adik lahir pada bulan Mac.", "Adik lahir pada bulan mac.", "adik lahir pada bulan mac."]),
        ("Datuk tinggal di Langkawi.", ["datuk tinggal di Langkawi.", "Datuk tinggal di langkawi.", "datuk tinggal di langkawi."]),
        ("Ahmad dan Ravi berkawan baik.", ["ahmad dan Ravi berkawan baik.", "Ahmad dan ravi berkawan baik.", "ahmad dan ravi berkawan baik."]),
        ("Kami menyambut Hari Kebangsaan.", ["kami menyambut Hari Kebangsaan.", "Kami menyambut hari kebangsaan.", "Kami menyambut Hari kebangsaan."]),
        ("Sungai Rajang sangat panjang.", ["sungai Rajang sangat panjang.", "Sungai rajang sangat panjang.", "sungai rajang sangat panjang."])]
PJ = [("seekor", "kucing"), ("sebuah", "kereta"), ("sebatang", "pensel"), ("sehelai", "kertas"), ("sebiji", "bola"), ("seorang", "guru"), ("sekuntum", "bunga"),
      ("sepucuk", "surat"), ("sebilah", "pisau"), ("sekeping", "gambar"), ("seutas", "rantai"), ("sebentuk", "cincin"), ("sepasang", "kasut"), ("sekaki", "payung"),
      ("setandan", "pisang"), ("seikat", "sayur"), ("seketul", "batu"), ("sepohon", "pokok kelapa"), ("sepinggan", "nasi"), ("secawan", "teh"), ("sebutir", "pasir")]
PJG = {"penjodoh bilangan seekor": ["kucing", "ayam", "lembu", "ikan", "burung", "rama-rama", "gajah"],
       "penjodoh bilangan sebuah": ["kereta", "rumah", "buku", "kampung", "sekolah", "kapal", "bandar"],
       "penjodoh bilangan sebatang": ["pensel", "sungai", "jalan", "pokok", "pen", "tiang", "lilin"],
       "penjodoh bilangan sehelai": ["kertas", "baju", "daun", "kain", "rambut", "bendera", "tuala"],
       "penjodoh bilangan seorang": ["guru", "murid", "doktor", "budak", "polis", "petani", "jururawat"]}
PJGAP = [("Ali membeli ___ bola.", "sebiji", ["seekor", "sehelai", "sebatang"], "Bola menggunakan sebiji."),
         ("Ibu memetik ___ bunga.", "sekuntum", ["sebiji", "seekor", "sebuah"], "Bunga menggunakan sekuntum."),
         ("Saya menulis ___ surat.", "sepucuk", ["sehelai", "sebuah", "seorang"], "Surat menggunakan sepucuk."),
         ("Ada ___ kucing di bawah meja.", "seekor", ["seorang", "sebuah", "sebiji"], "Haiwan menggunakan seekor."),
         ("Ayah membeli ___ kereta baharu.", "sebuah", ["seekor", "sebatang", "sebiji"], "Kereta menggunakan sebuah."),
         ("Kakak memakai ___ cincin.", "sebentuk", ["sebiji", "sehelai", "seutas"], "Cincin menggunakan sebentuk."),
         ("Adik memegang ___ payung.", "sekaki", ["sebatang", "sebuah", "sehelai"], "Payung menggunakan sekaki."),
         ("Datuk menebang ___ pokok.", "sebatang", ["sebuah", "seekor", "sebiji"], "Pokok menggunakan sebatang (atau sepohon)."),
         ("Saya ada ___ gambar.", "sekeping", ["sebiji", "seekor", "sebatang"], "Gambar menggunakan sekeping."),
         ("Ibu memakai ___ rantai emas.", "seutas", ["sebuah", "sebiji", "sekuntum"], "Rantai menggunakan seutas."),
         ("Kami membeli ___ pisang.", "setandan", ["sebatang", "seorang", "sepucuk"], "Pisang menggunakan setandan."),
         ("Abang memakai ___ kasut baharu.", "sepasang", ["sebuah", "sebiji", "seekor"], "Kasut menggunakan sepasang."),
         ("___ doktor merawat pesakit.", "Seorang", ["Seekor", "Sebuah", "Sebiji"], "Manusia menggunakan seorang."),
         ("Nenek membawa ___ sayur.", "seikat", ["seekor", "sebuah", "sepucuk"], "Sayur menggunakan seikat."),
         ("Adik memotong ___ kertas.", "sehelai", ["sebiji", "seekor", "sebuah"], "Kertas menggunakan sehelai."),
         ("Abang melontar ___ batu.", "seketul", ["sehelai", "seekor", "sepucuk"], "Batu menggunakan seketul."),
         ("Pak Ali ada ___ lembu.", "seekor", ["seorang", "sebuah", "sebatang"], "Haiwan menggunakan seekor."),
         ("Ibu memotong ___ tembikai.", "sebiji", ["sehelai", "seekor", "sebatang"], "Tembikai menggunakan sebiji."),
         ("Saya meminum ___ susu.", "secawan", ["sebiji", "sebuah", "seekor"], "Minuman dalam cawan menggunakan secawan."),
         ("Kakak menggunakan ___ pisau.", "sebilah", ["sebiji", "seekor", "sehelai"], "Pisau menggunakan sebilah."),
         ("Ada ___ sungai di kampung saya.", "sebatang", ["sebiji", "sehelai", "seekor"], "Sungai menggunakan sebatang."),
         ("Ali menaiki ___ bas.", "sebuah", ["seekor", "sebatang", "sehelai"], "Bas menggunakan sebuah."),
         ("Ibu menjahit ___ baju.", "sehelai", ["sebiji", "seekor", "sebuah"], "Baju menggunakan sehelai."),
         ("Ada ___ burung di atas dahan.", "seekor", ["seorang", "sebuah", "sehelai"], "Haiwan menggunakan seekor."),
         ("___ murid sedang membaca.", "Seorang", ["Seekor", "Sebiji", "Sebatang"], "Manusia menggunakan seorang."),
         ("Saya meminjam ___ buku di perpustakaan.", "sebuah", ["seekor", "sehelai", "sebatang"], "Buku menggunakan sebuah."),
         ("Ayah membeli ___ durian.", "sebiji", ["sehelai", "seekor", "sebatang"], "Durian menggunakan sebiji."),
         ("Kakak menyalakan ___ lilin.", "sebatang", ["sebiji", "seekor", "sehelai"], "Lilin menggunakan sebatang.")]
KGN = [("saya", "orang pertama"), ("aku", "orang pertama"), ("kami", "orang pertama"), ("kita", "orang pertama"),
       ("awak", "orang kedua"), ("kamu", "orang kedua"), ("anda", "orang kedua"), ("engkau", "orang kedua"),
       ("dia", "orang ketiga"), ("beliau", "orang ketiga"), ("mereka", "orang ketiga"), ("baginda", "orang ketiga")]
KGNG = {"kata ganti nama diri orang pertama": ["saya", "aku", "kami", "kita", "beta", "patik"],
        "kata ganti nama diri orang kedua": ["awak", "kamu", "anda", "engkau", "kalian", "tuanku"],
        "kata ganti nama diri orang ketiga": ["dia", "beliau", "mereka", "baginda", "ia", "nya"]}
KGNGAP = [("Cikgu Rahman guru besar kami. ___ sangat baik hati.", "Beliau", ["Dia", "Ia", "Mereka"], "Beliau digunakan untuk orang yang dihormati."),
          ("Ali dan Abu berlari. ___ berlari laju.", "Mereka", ["Dia", "Beliau", "Kami"], "Lebih daripada seorang: mereka."),
          ("Sultan Johor tiba. ___ disambut rakyat.", "Baginda", ["Beliau", "Dia", "Mereka"], "Raja dan sultan: baginda."),
          ("Saya dan adik ke kedai. ___ membeli roti.", "Kami", ["Mereka", "Dia", "Kamu"], "Saya dan orang lain (tidak termasuk pendengar): kami."),
          ("Kucing itu comel. ___ berwarna putih.", "Ia", ["Beliau", "Baginda", "Mereka"], "Ia digunakan untuk haiwan dan benda."),
          ("Mari kita pergi! ___ semua akan bergembira.", "Kita", ["Kami", "Mereka", "Beliau"], "Termasuk orang yang bercakap dan mendengar: kita."),
          ("Siti, adakah ___ sudah makan?", "awak", ["saya", "dia", "beliau"], "Orang yang kita bercakap dengannya: awak."),
          ("Dr. Lim doktor terkenal. ___ merawat ramai pesakit.", "Beliau", ["Ia", "Baginda", "Kami"], "Beliau untuk orang yang dihormati."),
          ("Raja menitahkan rakyat. ___ murka.", "Baginda", ["Dia", "Ia", "Kami"], "Raja: baginda."),
          ("Ravi kawan saya. ___ suka bermain bola.", "Dia", ["Baginda", "Ia", "Mereka"], "Seorang kawan: dia."),
          ("Para murid berbaris. ___ menyanyikan lagu Negaraku.", "Mereka", ["Dia", "Beliau", "Ia"], "Ramai orang: mereka."),
          ("Rumah itu besar. ___ mempunyai lima bilik.", "Ia", ["Beliau", "Baginda", "Mereka"], "Benda: ia."),
          ("Puan Lee pengetua sekolah. ___ memberi ucapan.", "Beliau", ["Ia", "Baginda", "Kita"], "Orang yang dihormati: beliau."),
          ("Ali memperkenalkan diri, “___ Ali, murid Tahun 2.”", "Saya", ["Dia", "Mereka", "Beliau"], "Orang yang bercakap tentang dirinya: saya."),
          ("Permaisuri melawat hospital. ___ bertanya khabar pesakit.", "Baginda", ["Beliau", "Ia", "Mereka"], "Kerabat diraja: baginda."),
          ("Abang dan kakak sedang belajar. ___ akan menduduki peperiksaan.", "Mereka", ["Dia", "Kami", "Ia"], "Dua orang atau lebih: mereka."),
          ("Ibu bertanya, “Adakah ___ sudah siap?”", "kamu", ["saya", "beliau", "baginda"], "Orang yang diajak bercakap: kamu."),
          ("Burung itu terbang tinggi. ___ hinggap di dahan.", "Ia", ["Beliau", "Baginda", "Kami"], "Haiwan: ia."),
          ("Datuk saya bekas askar. ___ sangat berani.", "Beliau", ["Ia", "Baginda", "Mereka"], "Orang tua yang dihormati: beliau."),
          ("Mei Ling memanggil saya, “Mari ___ bermain bersama!”", "kita", ["kami", "mereka", "beliau"], "Termasuk pendengar: kita."),
          ("Lembu itu gemuk. ___ makan rumput setiap hari.", "Ia", ["Beliau", "Baginda", "Kami"], "Haiwan: ia."),
          ("Puan Siti jururawat. ___ bertugas di hospital.", "Beliau", ["Ia", "Baginda", "Kita"], "Orang dewasa yang dihormati: beliau."),
          ("Raja Muda tiba di sekolah. ___ disambut oleh murid.", "Baginda", ["Beliau", "Ia", "Kami"], "Kerabat diraja: baginda."),
          ("Ibu dan ayah ke pasar. ___ membeli ikan.", "Mereka", ["Dia", "Ia", "Kita"], "Dua orang atau lebih: mereka."),
          ("Saya dan kawan-kawan berkhemah. ___ memasang khemah sendiri.", "Kami", ["Mereka", "Kita", "Beliau"], "Saya dan orang lain: kami."),
          ("Buku itu tebal. ___ ada 300 halaman.", "Ia", ["Beliau", "Baginda", "Mereka"], "Benda: ia."),
          ("Cikgu bertanya kepada Ali, “Adakah ___ faham?”", "kamu", ["saya", "beliau", "mereka"], "Orang yang diajak bercakap: kamu."),
          ("Kakak saya pandai melukis. ___ memenangi pertandingan.", "Dia", ["Ia", "Baginda", "Kami"], "Seorang ahli keluarga: dia.")]
KK = {"kata kerja": ["makan", "minum", "berlari", "menulis", "membaca", "tidur", "menyanyi", "melompat", "memasak", "berenang", "menyapu", "bermain"],
      "kata adjektif": ["besar", "kecil", "cantik", "tinggi", "rendah", "merah", "manis", "pandai", "rajin", "sejuk", "panjang", "gembira"]}
KKS = ["[Adik|kn] [menangis|kk] [kuat|ka].", "[Kucing|kn] [yang|x] [comel|ka] [itu|x] [tidur|kk].", "[Ali|kn] [menendang|kk] [bola|kn] [besar|ka].",
       "[Ibu|kn] [memasak|kk] [kari|kn] [pedas|ka].", "[Burung|kn] [itu|x] [terbang|kk] [tinggi|ka].", "[Siti|kn] [memakai|kk] [baju|kn] [merah|ka].",
       "[Abang|kn] [membaca|kk] [buku|kn] [tebal|ka].", "[Pokok|kn] [itu|x] [sangat|x] [tinggi|ka].", "[Kami|kn] [makan|kk] [nasi|kn] [lemak|kn].",
       "[Ayah|kn] [mencuci|kk] [kereta|kn] [kotor|ka].", "[Rumah|kn] [nenek|kn] [sangat|x] [cantik|ka].", "[Adik|kn] [minum|kk] [susu|kn] [panas|ka].",
       "[Murid|kn] [rajin|ka] [itu|x] [menulis|kk] [karangan|kn].", "[Gajah|kn] [itu|x] [sangat|x] [besar|ka].", "[Kakak|kn] [menyanyi|kk] [lagu|kn] [merdu|ka]."]
KKL = {"kn": "kata nama", "kk": "kata kerja", "ka": "kata adjektif"}
TB = [("Siapakah nama awak?", ["Siapakah nama awak.", "Siapakah nama awak!", "Siapakah, nama awak?"]),
      ("Saya suka makan durian.", ["Saya suka makan durian?", "saya suka makan durian.", "Saya suka, makan durian."]),
      ("Wah, cantiknya bunga itu!", ["Wah cantiknya bunga itu?", "Wah, cantiknya bunga itu.", "wah, cantiknya bunga itu!"]),
      ("Ibu membeli ikan, sayur dan buah.", ["Ibu membeli ikan sayur dan buah.", "Ibu membeli, ikan, sayur dan buah.", "Ibu membeli ikan, sayur, dan, buah."]),
      ("Di manakah rumah awak?", ["Di manakah rumah awak.", "di manakah rumah awak?", "Di manakah, rumah awak?"]),
      ("Aduh, sakitnya kaki saya!", ["Aduh sakitnya kaki saya?", "Aduh, sakitnya kaki saya.", "aduh, sakitnya kaki saya!"]),
      ("Kami pergi ke sekolah.", ["Kami pergi ke sekolah?", "kami pergi ke sekolah.", "Kami pergi, ke sekolah."]),
      ("Bilakah awak akan pulang?", ["Bilakah awak akan pulang.", "bilakah awak akan pulang?", "Bilakah awak, akan pulang?"]),
      ("Saya ada pensel, pemadam dan pembaris.", ["Saya ada pensel pemadam dan pembaris.", "Saya ada, pensel, pemadam dan pembaris.", "saya ada pensel, pemadam dan pembaris."]),
      ("Amboi, cantiknya baju awak!", ["Amboi cantiknya baju awak?", "Amboi, cantiknya baju awak.", "amboi, cantiknya baju awak!"]),
      ("Mengapakah awak lewat?", ["Mengapakah awak lewat.", "mengapakah awak lewat?", "Mengapakah, awak lewat?"]),
      ("Ayah menanam cili, terung dan bendi.", ["Ayah menanam cili terung dan bendi.", "Ayah menanam, cili, terung dan bendi.", "ayah menanam cili, terung dan bendi."]),
      ("Berapakah harga buku ini?", ["Berapakah harga buku ini.", "berapakah harga buku ini?", "Berapakah, harga buku ini?"]),
      ("Hore, kita menang!", ["Hore kita menang?", "Hore, kita menang.", "hore, kita menang!"]),
      ("Adik tidur awal malam ini.", ["Adik tidur awal malam ini?", "adik tidur awal malam ini.", "Adik tidur, awal malam ini."]),
      ("Bagaimanakah awak ke sekolah?", ["Bagaimanakah awak ke sekolah.", "bagaimanakah awak ke sekolah?", "Bagaimanakah, awak ke sekolah?"])]
TBR = [("noktah (.)", "di hujung ayat penyata"), ("tanda soal (?)", "di hujung ayat tanya"), ("tanda seru (!)", "di hujung ayat seruan atau perintah yang kuat"),
       ("koma (,)", "untuk memisahkan senarai perkataan"), ("huruf besar", "di awal ayat dan pada kata nama khas"), ("tanda petik (“ ”)", "untuk cakap ajuk, iaitu kata-kata seseorang")]
TBG = {"ayat tanya (?)": ["Siapakah nama awak", "Di manakah rumah awak", "Bilakah awak pulang", "Mengapakah awak menangis", "Berapakah umur awak", "Apakah warna kegemaran awak"],
       "ayat penyata (.)": ["Saya suka membaca", "Ayah pergi ke pejabat", "Kucing itu tidur", "Hari ini hujan", "Kami tinggal di Ipoh", "Adik makan nasi"],
       "ayat seruan (!)": ["Wah, cantiknya bunga itu", "Aduh, sakitnya kaki saya", "Hore, kita menang", "Amboi, besarnya rumah itu", "Syabas, kamu berjaya", "Cis, jahatnya dia"]}
GANDA = [("buku-buku", "kata ganda penuh"), ("rumah-rumah", "kata ganda penuh"), ("kanak-kanak", "kata ganda penuh"), ("murid-murid", "kata ganda penuh"),
         ("bunga-bunga", "kata ganda penuh"), ("pepohon", "kata ganda separa"), ("lelangit", "kata ganda separa"), ("jejari", "kata ganda separa"),
         ("dedaun", "kata ganda separa"), ("rerambut", "kata ganda separa"), ("sayur-mayur", "kata ganda berentak"), ("lauk-pauk", "kata ganda berentak"),
         ("gunung-ganang", "kata ganda berentak"), ("kuih-muih", "kata ganda berentak"), ("bolak-balik", "kata ganda berentak"), ("kayu-kayan", "kata ganda berentak"),
         ("saudara-mara", "kata ganda berentak"), ("batu-batan", "kata ganda berentak"), ("bukit-bukau", "kata ganda berentak"), ("cerita-cerita", "kata ganda penuh")]
GANDAG = {"kata ganda penuh": [k for k, v in GANDA if v == "kata ganda penuh"], "kata ganda separa": [k for k, v in GANDA if v == "kata ganda separa"],
          "kata ganda berentak": [k for k, v in GANDA if v == "kata ganda berentak"]}
GANDAS = [("Semua murid hadir hari ini.", ["Semua murid-murid hadir hari ini.", "Semua-semua murid hadir hari ini.", "Semua murid murid hadir hari ini."], "Selepas semua, kata nama tidak digandakan."),
          ("Para guru menghadiri mesyuarat.", ["Para guru-guru menghadiri mesyuarat.", "Para-para guru menghadiri mesyuarat.", "Para guru guru menghadiri mesyuarat."], "Para sudah menunjukkan ramai."),
          ("Banyak kereta di jalan raya.", ["Banyak kereta-kereta di jalan raya.", "Banyak-banyak kereta di jalan raya.", "Banyak kereta kereta di jalan raya."], "Selepas banyak, tidak perlu kata ganda."),
          ("Ibu membeli sayur-sayuran di pasar.", ["Ibu membeli sayur sayuran di pasar.", "Ibu membeli sayur-sayuran-sayuran di pasar.", "Ibu membeli sayursayuran di pasar."], "Kata ganda ditulis dengan tanda sempang."),
          ("Kanak-kanak itu bermain di taman.", ["Kanak kanak itu bermain di taman.", "Kanakkanak itu bermain di taman.", "Kanak-kanak-kanak itu bermain di taman."], "Kanak-kanak ditulis dengan tanda sempang."),
          ("Beberapa orang pelajar datang lewat.", ["Beberapa orang pelajar-pelajar datang lewat.", "Beberapa-beberapa orang pelajar datang lewat.", "Beberapa orang pelajar pelajar datang lewat."], "Selepas beberapa, tidak perlu kata ganda."),
          ("Rumah-rumah di kampung itu cantik.", ["Rumah rumah di kampung itu cantik.", "Rumahrumah di kampung itu cantik.", "Semua rumah-rumah di kampung itu cantik."], "Kata ganda penuh ditulis dengan tanda sempang."),
          ("Segala barang sudah dibeli.", ["Segala barang-barang sudah dibeli.", "Segala-gala barang-barang sudah dibeli.", "Segala barang barang sudah dibeli."], "Selepas segala, kata nama tidak digandakan."),
          ("Pelbagai kuih dijual di gerai itu.", ["Pelbagai kuih-kuih dijual di gerai itu.", "Pelbagai-bagai kuih dijual di gerai itu.", "Pelbagai kuih kuih dijual di gerai itu."], "Pelbagai sudah menunjukkan banyak."),
          ("Dua ekor kucing tidur di situ.", ["Dua ekor kucing-kucing tidur di situ.", "Dua-dua ekor kucing-kucing tidur di situ.", "Dua ekor kucing kucing tidur di situ."], "Selepas bilangan, kata nama tidak digandakan.")]
QG = [("Semua", "selepas semua"), ("Para", "selepas para"), ("Banyak", "selepas banyak"), ("Beberapa", "selepas beberapa"), ("Segala", "selepas segala"), ("Pelbagai", "selepas pelbagai")]
NG = [("murid", "datang awal"), ("guru", "bermesyuarat"), ("pelajar", "membaca buku"), ("doktor", "merawat pesakit"), ("peserta", "berbaris di padang"), ("petani", "menanam padi")]


def ganda_sent(R):
    (qq, why), (n, v) = R.choice(QG), R.choice(NG)
    if qq == "Para" and n in ("murid",):
        return None
    good = "%s %s %s." % (qq, n, v)
    bad = ["%s %s-%s %s." % (qq, n, n, v), "%s-%s %s-%s %s." % (qq, qq.lower(), n, n, v), "%s %s %s %s." % (qq, n, n, v)]
    return it("Ayat manakah yang betul?", good, bad, "Kata nama tidak digandakan %s." % why)
GANDAM = [("pohon", "pepohon"), ("daun", "dedaun"), ("jari", "jejari"), ("langit", "lelangit"), ("rambut", "rerambut"), ("sayur", "sayur-mayur"), ("lauk", "lauk-pauk"),
          ("gunung", "gunung-ganang"), ("kuih", "kuih-muih"), ("kayu", "kayu-kayan"), ("saudara", "saudara-mara"), ("batu", "batu-batan"), ("bukit", "bukit-bukau")]
HUB = {"kata hubung": ["dan", "atau", "tetapi", "kerana", "walaupun", "supaya", "jika", "apabila", "sambil", "lalu", "serta", "manakala"],
       "kata sendi nama": ["di", "ke", "dari", "daripada", "kepada", "pada", "untuk", "dengan", "oleh", "tentang", "bagi", "dalam"]}
HUBG = [("Ali suka makan nasi ___ ayam goreng.", "dan", ["tetapi", "kerana", "walaupun"], "Dan menghubungkan dua benda yang sama penting."),
        ("Siti rajin belajar ___ dia lulus cemerlang.", "kerana", ["tetapi", "walaupun", "atau"], "Hmm"),
        ("Dia mahu bermain ___ hujan turun lebat.", "tetapi", ["dan", "kerana", "supaya"], "Tetapi menunjukkan pertentangan."),
        ("Awak mahu teh ___ kopi?", "atau", ["dan", "kerana", "tetapi"], "Atau memberi pilihan."),
        ("Adik menangis ___ dia jatuh.", "kerana", ["tetapi", "atau", "supaya"], "Kerana memberi sebab."),
        ("Kami bersenam ___ badan sihat.", "supaya", ["tetapi", "atau", "walaupun"], "Supaya menunjukkan tujuan."),
        ("___ hujan, dia tetap datang.", "Walaupun", ["Kerana", "Supaya", "Atau"], "Walaupun menunjukkan sesuatu yang bertentangan."),
        ("Ibu memasak ___ menyanyi.", "sambil", ["supaya", "atau", "walaupun"], "Sambil: dua perbuatan serentak."),
        ("___ loceng berbunyi, murid masuk ke kelas.", "Apabila", ["Walaupun", "Supaya", "Atau"], "Apabila menunjukkan waktu."),
        ("Kamu boleh keluar ___ kerja sudah siap.", "jika", ["tetapi", "walaupun", "atau"], "Jika menunjukkan syarat."),
        ("Abang membeli buku ___ pensel.", "dan", ["tetapi", "walaupun", "supaya"], "Dan menghubungkan dua benda."),
        ("Ayah penat ___ dia tetap bekerja.", "tetapi", ["kerana", "supaya", "atau"], "Tetapi menunjukkan pertentangan."),
        ("Ali bermain bola ___ adiknya membaca buku.", "manakala", ["supaya", "kerana", "jika"], "Manakala membandingkan dua perkara."),
        ("Dia bangun ___ terus mandi.", "lalu", ["walaupun", "atau", "supaya"], "Lalu: perbuatan berikutnya."),
        ("Kami berjalan kaki ___ bas rosak.", "kerana", ["tetapi", "atau", "supaya"], "Kerana memberi sebab."),
        ("Belajarlah bersungguh-sungguh ___ berjaya.", "supaya", ["tetapi", "atau", "walaupun"], "Supaya menunjukkan tujuan."),
        ("Kakak membasuh pinggan ___ abang menyapu lantai.", "manakala", ["supaya", "kerana", "jika"], "Manakala membandingkan dua perkara."),
        ("Kami makan malam ___ menonton televisyen.", "sambil", ["supaya", "walaupun", "atau"], "Sambil: dua perbuatan serentak."),
        ("Pilih warna merah ___ biru.", "atau", ["dan", "kerana", "supaya"], "Atau memberi pilihan."),
        ("Bawalah payung ___ tidak basah.", "supaya", ["kerana", "tetapi", "atau"], "Supaya menunjukkan tujuan."),
        ("Dia gembira ___ mendapat hadiah.", "kerana", ["tetapi", "supaya", "atau"], "Kerana memberi sebab."),
        ("___ cuaca panas, kami tetap bermain di padang.", "Walaupun", ["Kerana", "Supaya", "Atau"], "Walaupun: bertentangan."),
        ("Ibu membeli ikan ___ udang.", "dan", ["tetapi", "walaupun", "supaya"], "Dan menghubungkan dua benda."),
        ("Saya mahu ke taman ___ ibu tidak benarkan.", "tetapi", ["kerana", "supaya", "dan"], "Tetapi menunjukkan pertentangan.")]
HUBG[1] = ("Siti lulus cemerlang ___ dia rajin belajar.", "kerana", ["tetapi", "walaupun", "atau"], "Kerana memberi sebab.")
SEND = [("Ayah bekerja ___ Johor Bahru.", "di", ["ke", "pada", "kepada"], "Di digunakan di hadapan tempat."),
        ("Kami pergi ___ pasar.", "ke", ["di", "kepada", "pada"], "Ke digunakan di hadapan tempat yang dituju."),
        ("Surat itu untuk diberikan ___ guru besar.", "kepada", ["ke", "di", "dari"], "Kepada digunakan di hadapan orang."),
        ("Hadiah ini ___ ibu saya.", "daripada", ["dari", "di", "ke"], "Daripada digunakan di hadapan orang."),
        ("Dia baru pulang ___ Sabah.", "dari", ["daripada", "kepada", "pada"], "Dari digunakan di hadapan tempat."),
        ("Kami berjumpa ___ hari Ahad.", "pada", ["di", "ke", "kepada"], "Pada digunakan di hadapan waktu."),
        ("Ali lebih tinggi ___ Abu.", "daripada", ["dari", "pada", "kepada"], "Daripada digunakan untuk perbandingan."),
        ("Buku itu ada ___ saya.", "pada", ["di", "kepada", "ke"], "Pada digunakan di hadapan orang (ada pada)."),
        ("Ibu menghantar adik ___ sekolah.", "ke", ["di", "kepada", "pada"], "Ke digunakan di hadapan tempat."),
        ("Mereka bermain ___ padang.", "di", ["ke", "pada", "kepada"], "Di digunakan di hadapan tempat."),
        ("Kerusi itu dibuat ___ kayu.", "daripada", ["dari", "di", "ke"], "Daripada menunjukkan asal kejadian benda."),
        ("Saya bertanya ___ cikgu.", "kepada", ["ke", "di", "pada"], "Kepada digunakan di hadapan orang."),
        ("Kelas bermula ___ pukul lapan.", "pada", ["di", "ke", "dari"], "Pada digunakan di hadapan waktu."),
        ("Pak Cik datang ___ Kelantan.", "dari", ["daripada", "kepada", "di"], "Dari digunakan di hadapan tempat."),
        ("Adik meminta wang ___ ayah.", "daripada", ["dari", "kepada", "ke"], "Daripada digunakan di hadapan orang."),
        ("Kami tinggal ___ Taman Melati.", "di", ["ke", "pada", "kepada"], "Di digunakan di hadapan tempat."),
        ("Ayah memberikan hadiah ___ adik.", "kepada", ["ke", "di", "dari"], "Kepada digunakan di hadapan orang."),
        ("Gelang itu diperbuat ___ emas.", "daripada", ["dari", "di", "ke"], "Daripada menunjukkan asal kejadian."),
        ("Kami bercuti ___ bulan Disember.", "pada", ["di", "ke", "kepada"], "Pada digunakan di hadapan waktu."),
        ("Bas itu bergerak ___ Kuala Lumpur ke Ipoh.", "dari", ["daripada", "kepada", "pada"], "Dari digunakan di hadapan tempat asal."),
        ("Kucing itu tidur ___ bawah meja.", "di", ["ke", "pada", "kepada"], "Di digunakan di hadapan tempat."),
        ("Saya menerima surat ___ Pak Cik Hassan.", "daripada", ["dari", "ke", "di"], "Daripada digunakan di hadapan orang."),
        ("Adik berlari ___ kedai.", "ke", ["di", "kepada", "pada"], "Ke digunakan di hadapan tempat yang dituju."),
        ("Kakak lebih rajin ___ abang.", "daripada", ["dari", "pada", "kepada"], "Daripada untuk perbandingan.")]
SENDR = [("di", "di hadapan tempat: di rumah"), ("ke", "di hadapan tempat yang dituju: ke sekolah"), ("dari", "di hadapan tempat atau waktu asal: dari Ipoh"),
         ("daripada", "di hadapan orang, asal kejadian dan perbandingan: daripada ibu"), ("kepada", "di hadapan orang yang menerima: kepada guru"),
         ("pada", "di hadapan waktu dan orang: pada hari Isnin"), ("dengan", "menunjukkan cara atau bersama-sama: dengan cepat")]
MEN = [("baca", "membaca"), ("beli", "membeli"), ("pukul", "memukul"), ("pakai", "memakai"), ("tulis", "menulis"), ("tanam", "menanam"), ("tolong", "menolong"),
       ("dengar", "mendengar"), ("cuci", "mencuci"), ("jahit", "menjahit"), ("sapu", "menyapu"), ("siram", "menyiram"), ("sanyi", "menyanyi"),
       ("ambil", "mengambil"), ("ikat", "mengikat"), ("ukur", "mengukur"), ("gosok", "menggosok"), ("hantar", "menghantar"), ("kira", "mengira"),
       ("lukis", "melukis"), ("masak", "memasak"), ("rasa", "merasa"), ("nanti", "menanti"), ("cat", "mengecat"), ("bom", "mengebom")]
MEN = [m for m in MEN if m[0] != "sanyi"] + [("nyanyi", "menyanyi")]
BER = [("main", "bermain"), ("lari", "berlari"), ("jalan", "berjalan"), ("basikal", "berbasikal"), ("renang", "berenang"), ("kawan", "berkawan"),
       ("cakap", "bercakap"), ("ajar", "belajar"), ("kerja", "bekerja"), ("sembunyi", "bersembunyi"), ("diri", "berdiri"), ("bual", "berbual"),
       ("sukan", "bersukan"), ("senam", "bersenam"), ("baju", "berbaju"), ("topi", "bertopi"), ("kasut", "berkasut"), ("rehat", "berehat"),
       ("ternak", "berternak"), ("tanya", "bertanya"), ("pakat", "berpakat"), ("tolak", "bertolak"), ("gembira", "bergembira"), ("nyanyi", "bernyanyi"),
       ("doa", "berdoa"), ("sedekah", "bersedekah"), ("kemah", "berkemah"), ("jumpa", "berjumpa")]
DI = [("baca", "dibaca"), ("tulis", "ditulis"), ("makan", "dimakan"), ("beli", "dibeli"), ("pukul", "dipukul"), ("masak", "dimasak"), ("sapu", "disapu"),
      ("ambil", "diambil"), ("cuci", "dicuci"), ("hantar", "dihantar"), ("tanam", "ditanam"), ("lukis", "dilukis")]


def _menw(base, form):
    w = {"mem" + base, "men" + base, "meng" + base, "meny" + base[1:], "me" + base, "menge" + base, "mem" + base[1:], "men" + base[1:]}
    w.discard(form)
    return sorted(w)


def men_q(R):
    base, form = R.choice(MEN)
    ws = B.pick4(R, form, _menw(base, form))
    return it("Apakah bentuk kata kerja %s apabila diberi awalan meN-?" % B.b(base), form, ws, "%s + meN- → %s." % (base, form)) if ws else None


def ber_q(R):
    base, form = R.choice(BER)
    w = sorted({"ber" + base, "be" + base, "bel" + base, "ber" + base[1:], "berr" + base} - {form})
    ws = B.pick4(R, form, w)
    return it("Apakah bentuk kata %s apabila diberi awalan ber-?" % B.b(base), form, ws, "%s + ber- → %s." % (base, form)) if ws else None


def base_q(R):
    base, form = R.choice(MEN + BER + DI)
    w = sorted({form[2:], form[3:], form[4:], form[1:], form[:-1]} - {base, ""})
    ws = B.pick4(R, base, w)
    return it("Apakah kata dasar bagi %s?" % B.b(form), base, ws, "%s berasal daripada kata dasar %s." % (form, base)) if ws else None


SIMP = [("buah hati", "orang yang sangat disayangi"), ("ringan tulang", "rajin bekerja"), ("berat tulang", "malas bekerja"), ("panjang tangan", "suka mencuri"),
        ("kepala batu", "degil, tidak mahu mendengar nasihat"), ("cakar ayam", "tulisan yang buruk"), ("anak emas", "orang yang paling disayangi"),
        ("kaki ayam", "tidak memakai kasut"), ("tangan terbuka", "pemurah, suka menolong"), ("mulut murai", "suka bercakap banyak"), ("naik darah", "sangat marah"),
        ("ulat buku", "suka membaca"), ("buta huruf", "tidak tahu membaca dan menulis"), ("harga mati", "harga yang tidak boleh dikurangkan"),
        ("makan angin", "bersiar-siar atau melancong"), ("kaki bangku", "tidak pandai bermain bola"), ("lidah bercabang", "tidak boleh dipercayai cakapnya"),
        ("besar kepala", "sombong dan degil"), ("kera sumbang", "orang yang tidak suka bergaul"), ("bulan madu", "masa bercuti selepas berkahwin"),
        ("ringan mulut", "peramah, suka menegur orang"), ("murah hati", "pemurah"), ("kecil hati", "berasa tersinggung")]
SIMPGAP = [("Ali seorang yang ___. Dia selalu membantu ibu di rumah.", "ringan tulang", ["berat tulang", "panjang tangan", "kepala batu"], "Ringan tulang bermaksud rajin."),
           ("Tulisan Abu seperti ___. Cikgu tidak dapat membacanya.", "cakar ayam", ["buah hati", "kaki ayam", "ulat buku"], "Cakar ayam bermaksud tulisan yang buruk."),
           ("Siti seorang ___. Dia membaca tiga buah buku seminggu.", "ulat buku", ["kaki bangku", "mulut murai", "kera sumbang"], "Ulat buku bermaksud suka membaca."),
           ("Ayah ___ apabila melihat bilik yang bersepah.", "naik darah", ["makan angin", "bulan madu", "buta huruf"], "Naik darah bermaksud sangat marah."),
           ("Budak itu ___. Dia selalu mengambil barang orang.", "panjang tangan", ["ringan tulang", "tangan terbuka", "murah hati"], "Panjang tangan bermaksud suka mencuri."),
           ("Kami ___ ke Cameron Highlands semasa cuti sekolah.", "makan angin", ["naik darah", "kepala batu", "harga mati"], "Makan angin bermaksud bersiar-siar."),
           ("Adik ___ kerana tidak dipelawa bermain.", "kecil hati", ["besar kepala", "ringan mulut", "murah hati"], "Kecil hati bermaksud tersinggung."),
           ("Hasnah ___. Dia suka bercakap sepanjang hari.", "mulut murai", ["kaki bangku", "ulat buku", "kera sumbang"], "Mulut murai bermaksud suka bercakap."),
           ("Saya ___. Saya tidak pandai bermain bola sepak.", "kaki bangku", ["kaki ayam", "cakar ayam", "anak emas"], "Kaki bangku bermaksud tidak pandai bermain bola."),
           ("Murid ___ itu tidak mahu mendengar nasihat guru.", "kepala batu", ["buah hati", "ringan tulang", "murah hati"], "Kepala batu bermaksud degil."),
           ("Datuk seorang yang ___. Dia selalu bersedekah.", "murah hati", ["berat tulang", "panjang tangan", "besar kepala"], "Murah hati bermaksud pemurah."),
           ("Budak-budak kampung itu bermain ___ di halaman.", "kaki ayam", ["kaki bangku", "cakar ayam", "kera sumbang"], "Kaki ayam bermaksud tidak memakai kasut."),
           ("Harga baju itu RM30, ___. Tidak boleh dikurangkan lagi.", "harga mati", ["buah hati", "bulan madu", "anak emas"], "Harga mati bermaksud harga tetap."),
           ("Dia ___. Dia tidak suka bergaul dengan kawan-kawan.", "kera sumbang", ["mulut murai", "ringan mulut", "ulat buku"], "Kera sumbang bermaksud tidak suka bergaul."),
           ("Adik ialah ___ ibu kerana dia anak bongsu.", "buah hati", ["kaki bangku", "cakar ayam", "kera sumbang"], "Buah hati bermaksud orang yang sangat disayangi."),
           ("Pak Mat ___. Dia malas membantu jiran.", "berat tulang", ["ringan tulang", "murah hati", "ulat buku"], "Berat tulang bermaksud malas."),
           ("Nenek saya ___ kerana tidak bersekolah dahulu.", "buta huruf", ["ulat buku", "kaki ayam", "bulan madu"], "Buta huruf bermaksud tidak tahu membaca dan menulis."),
           ("Jangan percaya cakapnya. Dia ___.", "lidah bercabang", ["ringan tulang", "murah hati", "ulat buku"], "Lidah bercabang bermaksud tidak boleh dipercayai."),
           ("Sejak menang pertandingan, Ahmad menjadi ___.", "besar kepala", ["kecil hati", "ringan tulang", "buah hati"], "Besar kepala bermaksud sombong."),
           ("Mak Cik Ros ___. Dia selalu menegur jiran.", "ringan mulut", ["berat tulang", "panjang tangan", "kera sumbang"], "Ringan mulut bermaksud peramah."),
           ("Selepas berkahwin, mereka pergi ___ ke Bali.", "bulan madu", ["naik darah", "cakar ayam", "harga mati"], "Bulan madu ialah masa bercuti selepas berkahwin."),
           ("Hamid ___ cikgu kerana selalu mendapat pujian.", "anak emas", ["kaki bangku", "kera sumbang", "mulut murai"], "Anak emas bermaksud orang yang paling disayangi."),
           ("Encik Tan seorang yang ___. Dia membantu sesiapa sahaja.", "tangan terbuka", ["panjang tangan", "kepala batu", "berat tulang"], "Tangan terbuka bermaksud pemurah.")]


def UNITS(grade):
    return {"year-1": _y1, "year-2": _y2, "year-3": _y3}[grade]()


def _y1():
    return [
        I("R", "huruf-dan-abjad", "Huruf dan abjad", "Huruf dan abjad", "Mengenal huruf vokal dan konsonan dan susunan abjad.", "vokal, konsonan dan susunan abjad",
          "a, e, i, o, u ialah huruf vokal", "Huruf lain ialah huruf konsonan. Abjad bermula dengan A dan berakhir dengan Z.",
          ["Abjad bahasa Melayu ada 26 huruf, dari A hingga Z.", "Huruf a, e, i, o dan u ialah huruf vokal. Huruf lain ialah huruf konsonan.",
           "Setiap perkataan bermula dengan satu huruf: bola bermula dengan b."],
          [("Huruf apakah yang datang selepas C?", ["A, B, C, D …"], "D"), ("Ikan bermula dengan huruf apa?", ["Sebut i-kan."], "i")],
          [("huruf b ialah vokal", "huruf b ialah konsonan"), ("abjad bermula dengan Z", "abjad bermula dengan A"), ("ayam bermula dengan huruf y", "ayam bermula dengan huruf a")],
          [("Berapakah huruf vokal?", "Lima: a, e, i, o, u."), ("Mengapa perlu tahu susunan abjad?", "Untuk mencari perkataan dalam kamus.")],
          lambda K: S5(K, [("Huruf seterusnya", [(K.F(B.huruf_next), 20)]), ("Vokal dan konsonan", VK, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Huruf awal", AWAL, "Perkataan {k} bermula dengan huruf apa?", "Perkataan manakah bermula dengan huruf {v}?")],
                       ["Huruf a ialah huruf vokal.", "Ada lima huruf vokal.", "Abjad bermula dengan A.", "Bola bermula dengan huruf b.", "Huruf k ialah konsonan."],
                       [("Huruf m ialah huruf vokal.", "Huruf m ialah konsonan."), ("Ada sepuluh huruf vokal.", "Ada lima."), ("Abjad berakhir dengan Y.", "Abjad berakhir dengan Z."),
                        ("Ikan bermula dengan huruf k.", "Ikan bermula dengan huruf i."), ("Huruf u ialah konsonan.", "Huruf u ialah vokal.")], "huruf",
                       mix=[(K.F(B.abjad_first, WORDS), 10), (K.F(B.huruf_next), 4), (K.P(AWAL, "Perkataan {k} bermula dengan huruf apa?", "Perkataan manakah bermula dengan huruf {v}?"), 6)])),
        I("R", "suku-kata", "Suku kata", "Suku kata", "Membaca dan memecahkan perkataan kepada suku kata.", "bu-ku, ke-la-pa dan ku-pu-ku-pu",
          "Bu-ku ada dua suku kata", "Setiap suku kata ada satu huruf vokal. Kira vokal untuk mengira suku kata.",
          ["Perkataan dibina daripada suku kata: bu-ku, ma-ta.", "Setiap suku kata ada satu bunyi vokal. Ke-la-pa ada tiga suku kata.",
           "Sebut perlahan-lahan dan tepuk tangan untuk setiap suku kata."],
          [("Berapakah suku kata dalam kucing?", ["ku-cing"], "2"), ("Pecahkan sekolah.", ["se-ko-lah"], "se-ko-lah")],
          [("ku-ci-ng", "ku-cing"), ("bu-k-u", "bu-ku"), ("kelapa ada dua suku kata", "ke-la-pa ada tiga")],
          [("Bagaimana kira suku kata?", "Tepuk tangan setiap kali menyebut satu bahagian perkataan."), ("Adakah ng satu huruf?", "Ng ialah gabungan dua huruf yang membawa satu bunyi: ku-cing.")],
          lambda K: S5(K, [("Kira suku kata", [(K.F(B.suku, SUKU), 20)]), ("Pecahkan perkataan", [(K.F(B.suku_pecah, SUKU), 20)]),
                           ("Abjad", [(K.F(B.abjad_last, WORDS), 20)])],
                       ["Buku ada dua suku kata.", "Kelapa ada tiga suku kata.", "Setiap suku kata ada satu bunyi vokal.", "Kucing dipecahkan ku-cing.", "Rumah dipecahkan ru-mah."],
                       [("Buku ada tiga suku kata.", "Buku ada dua."), ("Kucing dipecahkan kuc-ing.", "Kucing dipecahkan ku-cing."), ("Suku kata tidak ada vokal.", "Setiap suku kata ada vokal."),
                        ("Kelapa ada dua suku kata.", "Ke-la-pa ada tiga."), ("Rumah dipecahkan r-umah.", "Rumah dipecahkan ru-mah.")], "suku kata")),
        I("G", "kata-nama-am-dan-khas", "Kata nama am dan kata nama khas", "Kata nama", "Kata nama am dan kata nama khas serta huruf besar.", "Ali, Ipoh, kucing dan sekolah",
          "Kata nama khas bermula dengan huruf besar", "Kata nama am ialah nama umum: kucing. Kata nama khas ialah nama tertentu: Ali, Ipoh.",
          ["Kata nama ialah nama orang, haiwan, benda dan tempat.", "Kata nama am ialah nama umum: budak, sekolah, sungai.",
           "Kata nama khas ialah nama tertentu: Ali, Sekolah Kebangsaan Seri Indah, Sungai Pahang. Ia ditulis dengan huruf besar."],
          [("Adakah Melaka kata nama am atau khas?", ["Melaka ialah nama tempat tertentu."], "kata nama khas"), ("Bagaimana menulis nama ali?", ["Nama orang ialah kata nama khas."], "Ali")],
          [("ali", "Ali"), ("sungai pahang", "Sungai Pahang"), ("Kucing (dalam ayat biasa)", "kucing")],
          [("Adakah hari dan bulan kata nama khas?", "Ya. Isnin, Selasa, Januari dan Mac ditulis dengan huruf besar."), ("Bila kata nama am bermula dengan huruf besar?", "Hanya pada awal ayat.")],
          lambda K: S5(K, [("Am atau khas?", NAMA, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Huruf besar", [(K.F(B.spell, KHAS, "Ayat manakah yang ditulis dengan betul?", True), 12), (K.G(NAMA, "Perkataan manakah ialah {g}?", "Perkataan manakah bukan {g}?"), 8)]),
                           ("Huruf awal", AWAL, "Perkataan {k} bermula dengan huruf apa?", "Perkataan manakah bermula dengan huruf {v}?")],
                       ["Ali ialah kata nama khas.", "Kucing ialah kata nama am.", "Kata nama khas bermula dengan huruf besar.", "Isnin ditulis dengan huruf besar.", "Sekolah ialah kata nama am."],
                       [("Ipoh ialah kata nama am.", "Ipoh ialah kata nama khas."), ("Kata nama am ditulis dengan huruf besar.", "Hanya di awal ayat."),
                        ("Guru ialah kata nama khas.", "Guru ialah kata nama am."), ("Selasa ditulis dengan huruf kecil.", "Selasa ditulis dengan huruf besar."),
                        ("Nama orang ditulis dengan huruf kecil.", "Nama orang ditulis dengan huruf besar.")], "kata nama",
                       mix=[(K.G(NAMA, "Yang manakah {g}?", "Yang manakah bukan {g}?"), 10), (K.F(B.spell, KHAS, "Ayat manakah yang ditulis dengan betul?", True), 4),
                            (K.F(B.abjad_first, WORDS), 6)])),
        I("W", "tanda-baca", "Tanda baca", "Tanda baca", "Noktah, tanda soal, tanda seru, koma dan huruf besar dalam ayat.", "noktah, tanda soal, tanda seru dan koma",
          "Ayat tanya berakhir dengan tanda soal", "Ayat penyata berakhir dengan noktah. Ayat seruan berakhir dengan tanda seru.",
          ["Setiap ayat bermula dengan huruf besar.", "Ayat penyata berakhir dengan noktah (.). Ayat tanya berakhir dengan tanda soal (?). Ayat seruan berakhir dengan tanda seru (!).",
           "Koma (,) memisahkan senarai: ikan, sayur dan buah."],
          [("Tanda apakah di hujung: Siapakah nama awak", ["Ini ayat tanya."], "tanda soal (?)"), ("Tanda apakah di hujung: Wah, cantiknya", ["Ini ayat seruan."], "tanda seru (!)")],
          [("Siapakah nama awak.", "Siapakah nama awak?"), ("saya suka makan.", "Saya suka makan."), ("ikan sayur dan buah", "ikan, sayur dan buah")],
          [("Adakah koma sebelum dan?", "Tidak. Kita menulis ikan, sayur dan buah."), ("Bila guna tanda seru?", "Selepas kata seru dan ayat yang menunjukkan perasaan kuat: Wah, cantiknya!")],
          lambda K: S5(K, [("Ayat yang betul", [(K.F(B.spell, TB, "Ayat manakah yang betul tanda bacanya?", True), 12), (K.G(TBG, "Ayat yang manakah sepatutnya {g}?", "Ayat yang manakah bukan {g}?"), 8)]),
                           ("Jenis ayat", TBG, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"),
                           ("Kegunaan tanda baca", TBR, "Di manakah kita menggunakan {k}?", "Tanda baca apakah digunakan {v}?")],
                       ["Ayat tanya berakhir dengan tanda soal.", "Ayat penyata berakhir dengan noktah.", "Ayat bermula dengan huruf besar.", "Koma memisahkan senarai.", "Tanda seru menunjukkan perasaan kuat."],
                       [("Ayat tanya berakhir dengan noktah.", "Ayat tanya berakhir dengan tanda soal."), ("Ayat bermula dengan huruf kecil.", "Ayat bermula dengan huruf besar."),
                        ("Koma ditulis sebelum dan.", "Tidak perlu koma sebelum dan."), ("Ayat seruan berakhir dengan tanda soal.", "Ayat seruan berakhir dengan tanda seru."),
                        ("Noktah ditulis di awal ayat.", "Noktah ditulis di hujung ayat.")], "tanda baca",
                       mix=[(K.F(B.spell, TB, "Ayat manakah yang betul tanda bacanya?", True), 2), (K.G(TBG, "Ayat manakah ialah {g}?", "Ayat manakah bukan {g}?"), 12),
                            (K.P(TBR, "Di manakah kita menggunakan {k}?", "Tanda baca apakah digunakan {v}?"), 6)])),
    ]


def _y2():
    return [
        I("G", "penjodoh-bilangan", "Penjodoh bilangan", "Penjodoh bilangan", "Penjodoh bilangan seperti seekor, sebuah, sebatang dan sehelai.", "seekor kucing, sebuah kereta, sehelai kertas",
          "Seekor kucing, sebuah kereta", "Penjodoh bilangan ialah kata yang digunakan bersama bilangan dan kata nama.",
          ["Kita menggunakan penjodoh bilangan di antara bilangan dan kata nama: tiga ekor kucing.", "Seekor untuk haiwan, seorang untuk manusia, sebuah untuk benda besar seperti kereta dan rumah.",
           "Sebatang untuk benda panjang, sehelai untuk benda nipis, sebiji untuk benda bulat."],
          [("___ pensel", ["Pensel panjang dan kecil."], "sebatang"), ("___ bunga", ["Bunga menggunakan penjodoh khas."], "sekuntum")],
          [("seekor guru", "seorang guru"), ("sebuah kucing", "seekor kucing"), ("sebiji kertas", "sehelai kertas")],
          [("Bolehkah pokok menggunakan sepohon?", "Ya, sepohon dan sebatang boleh digunakan untuk pokok."), ("Bilakah tidak perlu penjodoh bilangan?", "Apabila menggunakan kata bilangan tak tentu seperti semua atau banyak.")],
          lambda K: S5(K, [("Penjodoh yang sesuai", [(K.F(B.gap, PJGAP), 20)]), ("Kumpulan penjodoh", PJG, "Kata nama manakah menggunakan {g}?", "Kata nama manakah tidak menggunakan {g}?"),
                           ("Pasangan", PJ, "Kata nama manakah sesuai dengan {k}?", "Penjodoh bilangan manakah sesuai dengan {v}?")],
                       ["Kucing menggunakan seekor.", "Kereta menggunakan sebuah.", "Kertas menggunakan sehelai.", "Guru menggunakan seorang.", "Bunga menggunakan sekuntum."],
                       [("Guru menggunakan seekor.", "Guru menggunakan seorang."), ("Kertas menggunakan sebiji.", "Kertas menggunakan sehelai."),
                        ("Kucing menggunakan sebuah.", "Kucing menggunakan seekor."), ("Surat menggunakan sekuntum.", "Surat menggunakan sepucuk."),
                        ("Bola menggunakan sehelai.", "Bola menggunakan sebiji.")], "penjodoh bilangan")),
        I("G", "kata-ganti-nama-diri", "Kata ganti nama diri", "Kata ganti nama", "Kata ganti nama diri orang pertama, kedua dan ketiga.", "saya, awak, dia, beliau dan baginda",
          "Saya, awak, dia", "Orang pertama: saya, kami, kita. Orang kedua: awak, kamu, anda. Orang ketiga: dia, beliau, mereka.",
          ["Kata ganti nama menggantikan nama orang: Ali → dia.", "Orang pertama ialah yang bercakap: saya, aku, kami, kita. Orang kedua ialah yang diajak bercakap: awak, kamu, anda.",
           "Orang ketiga ialah yang dibicarakan: dia, beliau, mereka. Beliau untuk orang yang dihormati, baginda untuk raja."],
          [("Siapakah beliau?", ["Beliau digunakan untuk orang yang dihormati."], "orang ketiga yang dihormati"), ("Kami atau kita?", ["Kita termasuk pendengar."], "kita, jika pendengar turut serta")],
          [("Kucing itu, beliau tidur.", "Kucing itu, ia tidur."), ("Sultan itu, dia murka.", "Sultan itu, baginda murka."), ("Ali dan Abu, dia bermain.", "Ali dan Abu, mereka bermain.")],
          [("Apakah beza kami dan kita?", "Kami tidak termasuk orang yang mendengar. Kita termasuk orang yang mendengar."), ("Bolehkah beliau digunakan untuk haiwan?", "Tidak. Untuk haiwan dan benda kita gunakan ia.")],
          lambda K: S5(K, [("Ganti nama yang sesuai", [(K.F(B.gap, KGNGAP), 20)]), ("Orang pertama, kedua, ketiga", KGNG, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Jenis", KGN, "{k} ialah kata ganti nama diri …", "Kata ganti nama manakah ialah kata ganti nama diri {v}?", dict(match=False, extra=("kata nama khas",)))],
                       ["Saya ialah kata ganti nama orang pertama.", "Awak ialah kata ganti nama orang kedua.", "Beliau digunakan untuk orang yang dihormati.", "Baginda digunakan untuk raja.",
                        "Mereka bermaksud lebih daripada seorang."],
                       [("Beliau digunakan untuk kucing.", "Untuk haiwan kita gunakan ia."), ("Awak ialah orang pertama.", "Awak ialah orang kedua."),
                        ("Kami termasuk pendengar.", "Kita termasuk pendengar."), ("Baginda digunakan untuk guru.", "Baginda untuk raja."),
                        ("Mereka bermaksud seorang sahaja.", "Mereka bermaksud ramai.")], "kata ganti nama diri",
                       mix=[(K.G(KGNG, "Yang manakah {g}?", "Yang manakah bukan {g}?"), 14), (K.F(B.gap, KGNGAP), 4), (K.P(KGN, "{k} ialah kata ganti nama diri …", "Kata ganti nama manakah ialah kata ganti nama diri {v}?", match=False, extra=("kata nama khas",)), 2)])),
        I("G", "kata-kerja-dan-kata-adjektif", "Kata kerja dan kata adjektif", "Kata kerja", "Kata kerja untuk perbuatan dan kata adjektif untuk sifat.", "makan, berlari, besar dan cantik",
          "Kata kerja: perbuatan. Kata adjektif: sifat", "Kata kerja menunjukkan perbuatan: makan, menulis. Kata adjektif menerangkan sifat: besar, merah.",
          ["Kata kerja menunjukkan perbuatan atau keadaan: makan, tidur, berlari, menulis.", "Kata adjektif menerangkan sifat kata nama: besar, kecil, merah, cantik, pandai.",
           "Kata adjektif boleh didahului oleh sangat atau amat: sangat besar."],
          [("Apakah golongan kata cantik?", ["Cantik menerangkan sifat."], "kata adjektif"), ("Apakah golongan kata berenang?", ["Berenang ialah perbuatan."], "kata kerja")],
          [("merah ialah kata kerja", "merah ialah kata adjektif"), ("makan ialah kata adjektif", "makan ialah kata kerja"), ("sangat makan", "sangat lapar")],
          [("Bagaimana mengenal kata adjektif?", "Cuba letak sangat di hadapannya: sangat tinggi. Jika sesuai, ia kata adjektif."), ("Adakah tidur kata kerja?", "Ya, tidur ialah kata kerja.")],
          lambda K: S5(K, [("Kerja atau adjektif?", KK, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Golongan kata dalam ayat", [(K.F(B.mark_name, KKS, KKL, ("kata seru",)), 20)]),
                           ("Cari perkataan", [(K.F(B.mark_find, KKS, {"kk": "kata kerja", "ka": "kata adjektif"}), 20)])],
                       ["Makan ialah kata kerja.", "Besar ialah kata adjektif.", "Kata adjektif menerangkan sifat.", "Kata kerja menunjukkan perbuatan.", "Sangat boleh diletakkan di hadapan kata adjektif."],
                       [("Merah ialah kata kerja.", "Merah ialah kata adjektif."), ("Berlari ialah kata adjektif.", "Berlari ialah kata kerja."),
                        ("Kata adjektif menunjukkan perbuatan.", "Kata adjektif menerangkan sifat."), ("Cantik ialah kata nama.", "Cantik ialah kata adjektif."),
                        ("Tidur ialah kata adjektif.", "Tidur ialah kata kerja.")], "kata kerja dan kata adjektif")),
        I("G", "kata-ganda", "Kata ganda", "Kata ganda", "Kata ganda penuh, separa dan berentak serta penggunaannya.", "buku-buku, pepohon dan sayur-mayur",
          "Buku-buku, pepohon, sayur-mayur", "Ganda penuh mengulang seluruh kata, ganda separa mengulang suku kata awal, ganda berentak mengubah bunyi.",
          ["Kata ganda penuh: buku-buku, rumah-rumah. Ia menunjukkan banyak.", "Kata ganda separa: pepohon, dedaun, jejari. Suku kata pertama diulang.",
           "Kata ganda berentak: sayur-mayur, lauk-pauk, gunung-ganang. Selepas semua, para dan bilangan, kita tidak menggandakan kata nama."],
          [("Apakah jenis kata ganda lauk-pauk?", ["Bunyi bahagian kedua berubah."], "kata ganda berentak"), ("Semua murid atau semua murid-murid?", ["Semua sudah bermaksud banyak."], "semua murid")],
          [("semua murid-murid", "semua murid"), ("para guru-guru", "para guru"), ("buku buku", "buku-buku")],
          [("Mengapa tidak boleh tulis para guru-guru?", "Para sudah menunjukkan ramai, jadi kata ganda tidak perlu."), ("Adakah kanak-kanak kata ganda?", "Ya, kanak-kanak ialah kata ganda penuh.")],
          lambda K: S5(K, [("Jenis kata ganda", GANDAG, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Ayat yang betul", [(K.F(B.sent, GANDAS), 6), (K.F(ganda_sent), 14)]),
                           ("Bentuk ganda", GANDAM, "Apakah kata ganda bagi {k}?", "Apakah kata dasar bagi {v}?")],
                       ["Buku-buku ialah kata ganda penuh.", "Pepohon ialah kata ganda separa.", "Sayur-mayur ialah kata ganda berentak.", "Kita menulis semua murid, bukan semua murid-murid.",
                        "Kata ganda penuh ditulis dengan tanda sempang."],
                       [("Pepohon ialah kata ganda berentak.", "Pepohon ialah kata ganda separa."), ("Para guru-guru ialah bentuk yang betul.", "Yang betul: para guru."),
                        ("Lauk-pauk ialah kata ganda penuh.", "Lauk-pauk ialah kata ganda berentak."), ("Kata ganda ditulis tanpa tanda sempang.", "Kata ganda ditulis dengan tanda sempang."),
                        ("Semua murid-murid ialah bentuk yang betul.", "Yang betul: semua murid.")], "kata ganda",
                       mix=[(K.G(GANDAG, "Yang manakah {g}?", "Yang manakah bukan {g}?"), 10), (K.P(GANDAM, "Apakah kata ganda bagi {k}?", "Apakah kata dasar bagi {v}?"), 10)])),
    ]


def _y3():
    return [
        I("G", "kata-hubung", "Kata hubung", "Kata hubung", "Kata hubung yang menyambung perkataan dan ayat: dan, atau, tetapi, kerana dan lain-lain.", "dan, atau, tetapi, kerana dan supaya",
          "Kata hubung menyambung ayat", "Dan menambah, atau memberi pilihan, tetapi menunjukkan pertentangan, kerana memberi sebab, supaya menunjukkan tujuan.",
          ["Kata hubung menyambung dua perkataan atau dua ayat.", "Dan menambah maklumat, atau memberi pilihan, tetapi menunjukkan pertentangan.",
           "Kerana memberi sebab, supaya memberi tujuan, walaupun menunjukkan sesuatu yang bertentangan, apabila menunjukkan waktu."],
          [("Dia lapar ___ dia belum makan.", ["Belum makan ialah sebab."], "kerana"), ("Awak mahu air sirap ___ air oren?", ["Ada dua pilihan."], "atau")],
          [("Dia penat dan dia tetap bekerja.", "Dia penat tetapi dia tetap bekerja."), ("Saya belajar kerana lulus.", "Saya belajar supaya lulus."), ("Awak mahu teh dan kopi? (pilihan)", "Awak mahu teh atau kopi?")],
          [("Apakah beza kerana dan supaya?", "Kerana memberi sebab, supaya memberi tujuan."), ("Adakah di kata hubung?", "Tidak, di ialah kata sendi nama.")],
          lambda K: S5(K, [("Pilih kata hubung", [(K.F(B.gap, HUBG), 20)]), ("Hubung atau sendi?", HUB, "Yang manakah {g}?", "Yang manakah bukan {g}?"),
                           ("Kata hubung dan maknanya", [("dan", "menambah maklumat"), ("atau", "memberi pilihan"), ("tetapi", "menunjukkan pertentangan"), ("kerana", "memberi sebab"),
                                                         ("supaya", "menunjukkan tujuan"), ("apabila", "menunjukkan waktu"), ("sambil", "dua perbuatan serentak"), ("jika", "menunjukkan syarat")],
                            "Apakah fungsi kata hubung {k}?", "Kata hubung manakah {v}?")],
                       ["Dan menambah maklumat.", "Atau memberi pilihan.", "Kerana memberi sebab.", "Tetapi menunjukkan pertentangan.", "Supaya menunjukkan tujuan."],
                       [("Kerana menunjukkan tujuan.", "Kerana memberi sebab."), ("Atau menambah maklumat.", "Atau memberi pilihan."),
                        ("Di ialah kata hubung.", "Di ialah kata sendi nama."), ("Tetapi memberi pilihan.", "Tetapi menunjukkan pertentangan."),
                        ("Sambil menunjukkan syarat.", "Sambil menunjukkan dua perbuatan serentak.")], "kata hubung")),
        I("G", "kata-sendi-nama", "Kata sendi nama", "Kata sendi nama", "Kata sendi nama di, ke, dari, daripada, kepada dan pada.", "di, ke, dari, daripada, kepada dan pada",
          "Di rumah, ke sekolah, kepada guru", "Di dan ke untuk tempat, kepada untuk orang, pada untuk waktu, daripada untuk orang dan perbandingan.",
          ["Kata sendi nama terletak di hadapan kata nama: di rumah, ke sekolah.", "Di dan ke digunakan di hadapan tempat. Dari digunakan untuk tempat atau waktu asal.",
           "Kepada dan daripada digunakan di hadapan orang. Pada digunakan di hadapan waktu. Daripada juga digunakan untuk perbandingan: lebih tinggi daripada."],
          [("Hadiah ___ ibu.", ["Ibu ialah orang."], "daripada"), ("Kami bertolak ___ pukul tujuh.", ["Pukul tujuh ialah waktu."], "pada")],
          [("ke guru", "kepada guru"), ("dari ibu (orang)", "daripada ibu"), ("di hari Isnin", "pada hari Isnin")],
          [("Mengapa di ditulis terpisah?", "Di sebagai kata sendi nama ditulis terpisah: di rumah. Di- sebagai imbuhan dirapatkan: dibaca."), ("Lebih besar dari atau daripada?", "Lebih besar daripada.")],
          lambda K: S5(K, [("Pilih kata sendi", [(K.F(B.gap, SEND), 20)]), ("Kegunaan", SENDR, "Bilakah kita menggunakan {k}?", "Kata sendi nama manakah digunakan {v}?"),
                           ("Hubung atau sendi?", HUB, "Yang manakah {g}?", "Yang manakah bukan {g}?")],
                       ["Di digunakan di hadapan tempat.", "Kepada digunakan di hadapan orang.", "Pada digunakan di hadapan waktu.", "Daripada digunakan untuk perbandingan.",
                        "Di sebagai kata sendi ditulis terpisah."],
                       [("Ke digunakan di hadapan orang.", "Kepada digunakan di hadapan orang."), ("Dari digunakan untuk perbandingan.", "Daripada digunakan untuk perbandingan."),
                        ("Di hari Isnin ialah bentuk yang betul.", "Pada hari Isnin."), ("Di rumah ditulis dirumah.", "Ditulis terpisah: di rumah."),
                        ("Pada digunakan di hadapan tempat.", "Pada digunakan di hadapan waktu.")], "kata sendi nama")),
        I("G", "imbuhan-awalan", "Imbuhan awalan meN-, ber- dan di-", "Imbuhan awalan", "Awalan meN-, ber- dan di- dan perubahan bentuknya.", "membaca, menulis, menyapu, mengambil dan bermain",
          "Baca → membaca, sapu → menyapu", "MeN- berubah menjadi mem-, men-, meny-, meng- atau menge- mengikut huruf awal kata dasar.",
          ["Awalan meN- berubah: mem- (b, p), men- (c, d, j, t), meny- (s), meng- (vokal, g, h, k), me- (l, m, n, r).",
           "Huruf p, t, s dan k di awal kata dasar biasanya digugurkan: pukul → memukul, tulis → menulis, sapu → menyapu, kira → mengira.",
           "Awalan ber- membentuk kata kerja seperti bermain dan berlari. Awalan di- membentuk ayat pasif: dibaca, ditulis."],
          [("meN- + tolong", ["t digugurkan."], "menolong"), ("Kata dasar mengambil?", ["Buang meng-."], "ambil")],
          [("mentulis", "menulis"), ("mensapu", "menyapu"), ("menkira", "mengira")],
          [("Mengapa cat menjadi mengecat?", "Kata dasar satu suku kata menerima menge-: mengecat, mengebom."), ("Mengapa ajar menjadi belajar?", "Ini bentuk khas: ber- + ajar → belajar.")],
          lambda K: S5(K, [("Awalan meN-", [(K.F(men_q), 20)]), ("Awalan ber-", [(K.F(ber_q), 20)]), ("Kata dasar", [(K.F(base_q), 20)])],
                       ["Tulis menjadi menulis.", "Sapu menjadi menyapu.", "Ambil menjadi mengambil.", "Main menjadi bermain.", "Baca menjadi dibaca dalam ayat pasif."],
                       [("Tulis menjadi mentulis.", "Tulis menjadi menulis."), ("Sapu menjadi mensapu.", "Sapu menjadi menyapu."),
                        ("Kira menjadi menkira.", "Kira menjadi mengira."), ("Ajar menjadi berajar.", "Ajar menjadi belajar."), ("Cat menjadi mencat.", "Cat menjadi mengecat.")], "imbuhan awalan",
                       mix=[(K.F(men_q), 7), (K.F(ber_q), 6), (K.F(base_q), 7)])),
        I("S", "simpulan-bahasa", "Simpulan bahasa", "Simpulan bahasa", "Simpulan bahasa dan maknanya.", "ringan tulang, cakar ayam, ulat buku dan naik darah",
          "Dua perkataan, satu makna baharu", "Simpulan bahasa ialah ungkapan dua perkataan yang membawa makna khas, bukan makna biasa.",
          ["Simpulan bahasa ialah ungkapan pendek yang membawa makna kiasan.", "Ringan tulang bukan bermaksud tulang yang ringan, tetapi rajin bekerja.",
           "Gunakan simpulan bahasa dalam karangan supaya bahasa lebih menarik."],
          [("Apakah maksud cakar ayam?", ["Bayangkan kesan cakar ayam di tanah."], "tulisan yang buruk"), ("Simpulan bahasa untuk suka membaca?", ["Seperti ulat yang makan kertas."], "ulat buku")],
          [("panjang tangan = tangan yang panjang", "panjang tangan = suka mencuri"), ("berat tulang = rajin", "berat tulang = malas"), ("kaki bangku = kaki kerusi", "kaki bangku = tidak pandai bermain bola")],
          [("Apakah beza simpulan bahasa dengan peribahasa?", "Simpulan bahasa pendek (biasanya dua perkataan). Peribahasa lebih panjang dan memberi nasihat."),
           ("Bagaimana menghafal simpulan bahasa?", "Bayangkan gambarnya dan gunakannya dalam ayat sendiri.")],
          lambda K: S5(K, [("Maksud", SIMP, "Apakah maksud simpulan bahasa {k}?", "Simpulan bahasa manakah bermaksud {v}?"),
                           ("Lengkapkan ayat", [(K.F(B.gap, SIMPGAP), 20)]),
                           ("Lagi maksud", SIMP[::-1], "Apakah makna {k}?", "Ungkapan manakah membawa maksud {v}?")],
                       ["Ringan tulang bermaksud rajin.", "Cakar ayam bermaksud tulisan buruk.", "Ulat buku bermaksud suka membaca.", "Naik darah bermaksud sangat marah.",
                        "Simpulan bahasa mempunyai makna kiasan."],
                       [("Berat tulang bermaksud rajin.", "Berat tulang bermaksud malas."), ("Panjang tangan bermaksud tinggi.", "Panjang tangan bermaksud suka mencuri."),
                        ("Kaki ayam bermaksud tidak pandai bermain bola.", "Kaki ayam bermaksud tidak berkasut."), ("Buah hati bermaksud buah yang manis.", "Buah hati bermaksud orang yang disayangi."),
                        ("Simpulan bahasa difahami secara biasa sahaja.", "Simpulan bahasa mempunyai makna kiasan.")], "simpulan bahasa",
                       mix=[(K.P(SIMP, "Apakah maksud simpulan bahasa {k}?", "Simpulan bahasa manakah bermaksud {v}?"), 9), (K.F(B.gap, SIMPGAP), 2),
                            (K.P(SIMP[::-1], "Apakah makna {k}?", "Ungkapan manakah membawa maksud {v}?"), 9)])),
    ]
