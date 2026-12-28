# -*- coding: utf-8 -*-
"""Indonesia (Kurikulum Merdeka: IPAS, IPA, Fisika, Kimia, Biologi): drawings that other countries use too, with the words of Indonesian textbooks,
own drawings (landscape from the volcano to the strait, Wallace and Weber lines, the two monsoons, a wayang kulit screen, an angklung, a komodo, a bacteriophage, the brain,
a kitchen with the three ways of heat) and Indonesian curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib, json, os
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "CO₂ di udara", "solar eclipse": "gerhana matahari", "lunar eclipse": "gerhana bulan", "right side": "sisi kanan", "left side": "sisi kiri"}
T = """id-tubuh = body | Tubuh kita
 head = kepala ~ tempat mata, telinga, hidung, dan mulut
 neck = leher ~ menghubungkan kepala dengan badan
 arm = lengan ~ dari bahu sampai pergelangan tangan
 shoulder = bahu ~ membuat lengan bisa berputar
 chest = dada ~ mengembang saat kamu menarik napas
 tummy = perut ~ berbunyi saat kamu lapar
 elbow = siku ~ tempat lengan menekuk
 hand = tangan ~ memegang dan meraba
 leg = kaki ~ menopang tubuh dan melangkah
 knee = lutut ~ tempat kaki menekuk
 foot = telapak kaki ~ menapak di tanah
id-tumbuhan = plant | Bagian tumbuhan
 root = akar ~ menyerap air dan menahan tumbuhan di tanah
 stem = batang ~ menopang daun dan mengalirkan air
 leaf = daun ~ tempat utama fotosintesis
 flower = bunga ~ alat berkembang biak, nanti menjadi buah dan biji
id-ikan = fish | Tubuh ikan
 tail = sirip ekor ~ mendorong ikan maju
 dor = sirip punggung ~ menjaga ikan tetap tegak
 bod = sisik ~ melindungi tubuh
 gill = insang ~ mengambil oksigen dari air
 eye = mata ~ melihat tanpa kelopak
 mo = mulut ~ mengambil makanan dan air
id-burung = bird | Tubuh burung
 tail = ekor ~ mengatur arah dan membantu mengerem
 leg = kaki dan cakar ~ mencengkeram dahan
 bod = bulu ~ menjaga suhu tubuh tetap hangat
 wing = sayap ~ mengangkat burung saat terbang
 head = kepala ~ tempat mata dan otak
 beak = paruh ~ mengambil makanan, tanpa gigi
id-serangga = insect | Tubuh serangga
 ant = antena ~ mencium bau dan meraba
 leg = enam kaki ~ jumlahnya selalu tiga pasang
 abd = perut (abdomen) ~ bagian paling belakang
 tho = dada (toraks) ~ tempat kaki dan sayap melekat
 head = kepala ~ tempat mata dan mulut
 wing = sayap ~ dipakai untuk terbang
id-bunga = flower | Bunga dibelah
 sepal = kelopak ~ melindungi bunga saat masih kuncup
 petal = mahkota ~ menarik perhatian serangga
 fil = tangkai sari ~ menopang kepala sari
 anther = kepala sari ~ menghasilkan serbuk sari
 ovary = bakal buah ~ berkembang menjadi buah
 ovule = bakal biji ~ menjadi biji setelah pembuahan
 style = tangkai putik ~ menghubungkan kepala putik dengan bakal buah
 stigma = kepala putik ~ tempat serbuk sari menempel
id-kecambah = seed | Isi biji kacang
 coat = kulit biji ~ melindungi isi biji
 food = keping biji (kotiledon) ~ cadangan makanan untuk kecambah
 shoot = calon batang ~ tumbuh ke atas menuju cahaya
 root = calon akar ~ keluar paling dulu dari biji
id-sel-hewan = animalcell | Sel hewan
 cyto = sitoplasma ~ cairan tempat organel berada
 mem = membran sel ~ mengatur zat yang keluar masuk
 nuc = nukleus (inti sel) ~ menyimpan DNA dan mengatur sel
 mit = mitokondria ~ tempat respirasi sel, penghasil ATP
 rib = ribosom ~ tempat menyusun protein
id-sel-tumbuhan = plantcell | Sel tumbuhan
 wall = dinding sel ~ dari selulosa, membuat bentuk sel tetap
 cyto = sitoplasma ~ cairan tempat organel berada
 mem = membran sel ~ mengatur zat yang keluar masuk
 vac = vakuola ~ menyimpan air dan zat terlarut
 nuc = nukleus (inti sel) ~ menyimpan DNA dan mengatur sel
 mit = mitokondria ~ tempat respirasi sel, penghasil ATP
 chl = kloroplas ~ tempat fotosintesis
 rib = ribosom ~ tempat menyusun protein
id-bakteri = bacteria | Sel bakteri
 flag = flagela ~ cambuk untuk bergerak
 wall = dinding sel ~ dari peptidoglikan, menjaga bentuk
 mem = membran sel ~ mengatur zat yang keluar masuk
 dna = DNA melingkar ~ bebas di sitoplasma, tanpa membran inti
 plas = plasmid ~ DNA kecil tambahan, dipakai dalam rekayasa genetika
 rib = ribosom ~ tempat menyusun protein
id-jantung = heart | Bagian dalam jantung
 vc = vena kava ~ membawa darah miskin oksigen dari tubuh
 ao = aorta ~ membawa darah kaya oksigen ke seluruh tubuh
 pa = arteri pulmonalis ~ membawa darah miskin oksigen ke paru-paru
 ra = serambi kanan ~ menerima darah dari tubuh
 la = serambi kiri ~ menerima darah dari paru-paru
 rv = bilik kanan ~ memompa darah ke paru-paru
 lv = bilik kiri ~ memompa darah ke seluruh tubuh, dindingnya paling tebal
id-pencernaan = digest | Perjalanan makanan
 mouth = mulut ~ mengunyah dan mencampur makanan dengan ludah
 oes = kerongkongan ~ mendorong makanan dengan gerak peristaltik
 liver = hati ~ menghasilkan empedu untuk mengemulsi lemak
 stom = lambung ~ mengaduk makanan dengan asam dan pepsin
 large = usus besar ~ menyerap kembali air
 small = usus halus ~ tempat sari makanan diserap ke darah
 rect = rektum ~ menampung tinja sebelum dikeluarkan
id-paru = lungs | Sistem pernapasan
 nose = hidung ~ menyaring, menghangatkan, dan melembapkan udara
 dia = diafragma ~ mendatar saat kita menarik napas
 lung = paru-paru ~ mengembang ketika rongga dada membesar
 trach = trakea ~ batang tenggorok dengan cincin tulang rawan
 bron = bronkus ~ cabang trakea ke paru-paru kiri dan kanan
 alv = alveolus ~ tempat pertukaran oksigen dan karbon dioksida
id-mata = eye | Mata dilihat dari samping
 vit = badan bening ~ menjaga bentuk bola mata
 ret = retina ~ tempat bayangan jatuh, berisi sel peka cahaya
 nerve = saraf optik ~ membawa sinyal ke otak
 cor = kornea ~ lapisan bening paling depan
 iris = iris ~ memberi warna pada mata dan mengatur lebar pupil
 pup = pupil ~ lubang tempat cahaya masuk
 lens = lensa mata ~ mencembung dan memipih agar bayangan tajam
id-telinga = ear | Bagian dalam telinga
 outer = daun telinga ~ mengumpulkan bunyi
 canal = saluran telinga ~ meneruskan bunyi ke dalam
 drum = gendang telinga ~ bergetar ketika bunyi datang
 bones = tulang pendengaran ~ memperkuat getaran
 coch = rumah siput (koklea) ~ mengubah getaran menjadi sinyal saraf
 nerve = saraf pendengaran ~ membawa sinyal ke otak
id-gigi = tooth | Gigi dibelah
 en = email ~ lapisan terluar yang paling keras
 den = dentin ~ lapisan tebal di bawah email
 pulp = pulpa ~ berisi saraf dan pembuluh darah
 gum = gusi ~ menutup dan melindungi akar gigi
id-rangka = skeleton | Rangka manusia
 skull = tengkorak ~ melindungi otak
 spine = tulang belakang ~ menegakkan tubuh dan melindungi sumsum tulang belakang
 ribs = tulang rusuk ~ melindungi jantung dan paru-paru
 arm = tulang lengan ~ membuat kita bisa mengangkat dan melempar
 pel = tulang panggul ~ menghubungkan badan dengan tungkai
 fem = tulang paha ~ tulang terpanjang di tubuh
 shin = tulang kering dan betis ~ berada di antara lutut dan pergelangan kaki
id-neuron = neuron | Sel saraf (neuron)
 den = dendrit ~ menerima rangsang dari sel lain
 ax = akson ~ meneruskan rangsang menjauhi badan sel
 my = selubung mielin ~ membuat rangsang merambat lebih cepat
 body = badan sel ~ berisi nukleus
 end = ujung akson ~ meneruskan pesan melalui sinapsis
id-daun = leaf | Irisan daun
 cut = kutikula ~ lapisan lilin yang mengurangi penguapan
 up = epidermis atas ~ lapisan pelindung yang bening
 pal = jaringan tiang (palisade) ~ paling banyak kloroplasnya
 sp = jaringan spons ~ berongga, tempat gas bergerak
 vein = berkas pengangkut ~ berisi xilem dan floem
 gu = sel penjaga ~ membuka dan menutup stomata
 st = stomata ~ tempat CO₂ masuk dan uap air keluar
id-gunungapi = volcano | Isi sebuah gunung api
 ash = awan abu ~ dapat terbawa angin sampai jauh
 cone = lapisan abu dan lava ~ menumpuk dari letusan demi letusan
 lava = lava ~ magma yang sudah sampai di permukaan
 vent = pipa kawah ~ jalan magma naik
 cham = dapur magma ~ tempat batuan pijar berkumpul
 crat = kawah ~ lubang di puncak gunung
id-bumi = earth | Lapisan-lapisan Bumi
 crust = kerak ~ lapisan terluar yang tipis, tempat kita tinggal
 man = mantel ~ lapisan paling tebal, mengalir sangat lambat
 out = inti luar ~ logam cair yang menghasilkan medan magnet Bumi
 in = inti dalam ~ padat karena tekanannya sangat besar
id-air = water | Siklus air
 sea = laut ~ tempat sebagian besar air Bumi
 gw = air tanah ~ sumber air sumur dan mata air
 run = aliran permukaan ~ membawa air kembali ke laut
 eva = penguapan ~ air cair berubah menjadi uap karena panas matahari
 con = pengembunan ~ uap air menjadi titik air yang membentuk awan
 pre = hujan ~ titik air yang berat jatuh ke bumi
id-karbon = carbon | Siklus karbon
 tree = fotosintesis ~ mengambil CO₂ dari udara
 cow = pernapasan ~ mengembalikan CO₂ dari makhluk hidup ke udara
 fac = pembakaran ~ melepaskan karbon yang tersimpan jutaan tahun
 sea = laut ~ menyerap sebagian CO₂
 dec = pengurai ~ membusukkan sisa makhluk hidup
 coal = bahan bakar fosil ~ simpanan karbon jauh di bawah tanah
id-simbol = symbols | Simbol rangkaian listrik
 cell = sel ~ sumber tegangan tunggal
 batt = baterai ~ beberapa sel yang disusun seri
 lamp = lampu ~ mengubah energi listrik menjadi cahaya
 so = sakelar terbuka ~ memutus arus
 motor = motor ~ mengubah energi listrik menjadi gerak
 buz = bel listrik ~ mengubah energi listrik menjadi bunyi
id-alatukur = symbols2 | Simbol komponen dan alat ukur
 res = resistor ~ memberi hambatan tetap
 am = amperemeter ~ mengukur arus, dipasang seri
 vm = voltmeter ~ mengukur tegangan, dipasang paralel
 vr = hambatan geser ~ hambatannya dapat diatur
 ldr = LDR ~ hambatannya turun saat terang
 di = dioda ~ hanya mengalirkan arus ke satu arah
id-atom = atom | Isi sebuah atom
 shell = ruang kosong ~ mengisi hampir seluruh atom
 nuc = inti atom ~ sangat kecil, memuat hampir seluruh massa
 pro = proton ~ bermuatan positif
 neu = neutron ~ tidak bermuatan
 ele = elektron ~ bermuatan negatif, berada di kulit atom
id-gelombang = wave | Gelombang transversal
 cr = puncak ~ titik paling tinggi
 tr = dasar ~ titik paling rendah
 am = amplitudo ~ simpangan terjauh dari titik setimbang
 wl = panjang gelombang ~ jarak dari puncak ke puncak berikutnya
id-tanah = ca-soil | Profil tanah
 lit = horizon O (serasah) ~ daun dan ranting yang mulai lapuk
 top = horizon A ~ gelap dan kaya humus
 worm = cacing tanah ~ menggemburkan tanah
 sub = horizon B ~ tempat mineral dari atas mengendap
 par = horizon C ~ batuan yang sedang melapuk
 bed = horizon R (batuan induk) ~ batuan padat asal tanah
id-sepeda = ca-bike | Pesawat sederhana pada sepeda
 whe = roda ~ roda berporos yang memperkecil gesekan
 bra = tuas rem ~ memperbesar gaya jari pada rem
 sea = baut sadel ~ bidang miring yang melingkar
 cha = rantai ~ meneruskan gaya dari depan ke belakang
 rea = gir belakang ~ diputar oleh rantai
 fro = gir depan ~ diputar oleh pedal
id-pdam = ca-treat | Dari sungai sampai ke keran
 int = saringan masuk ~ menahan sampah dan ranting
 coa = koagulasi ~ tawas membuat kotoran halus menggumpal
 set = bak pengendapan ~ gumpalan kotoran turun ke dasar
 fil = bak penyaring ~ pasir dan kerikil menahan sisa kotoran
 dis = disinfeksi ~ klorin membunuh kuman
 tap = air bersih ~ dialirkan ke rumah-rumah
id-dongkrak = ca-lift | Dongkrak hidrolik di bengkel
 fl = zat cair ~ meneruskan tekanan ke segala arah
 sp = pengisap kecil ~ ditekan dengan gaya kecil
 fo = gaya kecil ~ diberikan oleh montir
 bp = pengisap besar ~ mendapat gaya yang jauh lebih besar
 car = mobil ~ beban yang diangkat
id-rumahkaca = ca-green | Efek rumah kaca
 gas = gas rumah kaca ~ menyerap sebagian panas dari Bumi
 land = permukaan Bumi ~ menjadi hangat lalu memancarkan panas
 ice = es dan salju ~ memantulkan banyak cahaya
 sun = cahaya matahari ~ menembus atmosfer
 ir = radiasi inframerah ~ panas yang dipancarkan permukaan Bumi
 back = panas yang kembali ~ membuat Bumi tetap hangat
 out = panas yang lepas ~ keluar ke angkasa
id-mitosis = ca-mitosis | Empat tahap mitosis
 pro = profase ~ kromosom menebal dan mulai tampak
 met = metafase ~ kromosom berjajar di bidang tengah
 ana = anafase ~ kromatid ditarik ke dua kutub
 tel = telofase ~ dua inti baru terbentuk
id-mikroskop = ca-scope | Mikroskop cahaya
 arm = lengan mikroskop ~ dipegang saat memindahkan mikroskop
 eye = lensa okuler ~ dekat dengan mata pengamat
 obj = lensa objektif ~ dekat dengan benda yang diamati
 foc = pengatur fokus ~ membuat bayangan tajam
 sta = meja preparat ~ tempat menaruh preparat
 lig = sumber cahaya ~ menerangi preparat dari bawah
id-nefron = ca-nephron | Satu nefron ginjal
 glo = glomerulus ~ tempat filtrasi darah
 bow = kapsula Bowman ~ menampung urine primer
 pct = tubulus proksimal ~ menyerap kembali glukosa dan sebagian besar air
 loh = lengkung Henle ~ menyerap kembali air dan garam
 dct = tubulus distal ~ tempat augmentasi
 col = tubulus pengumpul ~ mengalirkan urine ke pelvis ginjal
id-volta = ca-galv | Sel Volta seng–tembaga
 zns = larutan ZnSO₄ ~ menerima ion Zn²⁺ yang baru
 cus = larutan CuSO₄ ~ ion Cu²⁺-nya berkurang
 an = anode seng ~ kutub negatif, tempat oksidasi
 cat = katode tembaga ~ kutub positif, tempat reduksi
 sb = jembatan garam ~ menyeimbangkan muatan kedua larutan
 wir = kawat ~ jalan elektron dari seng ke tembaga
id-energi-sel = ca-energy | Mitokondria dan kloroplas
 mout = membran luar ~ pembungkus mitokondria
 min = krista ~ lipatan membran dalam, tempat transpor elektron
 mat = matriks ~ tempat siklus Krebs
 cout = membran kloroplas ~ pembungkus rangkap
 str = stroma ~ tempat siklus Calvin
 gra = grana ~ tumpukan tilakoid, tempat reaksi terang
id-rutherford = nz-foil | Percobaan Rutherford
 src = sumber alfa ~ memancarkan partikel bermuatan positif
 foil = lempeng emas ~ sangat tipis, menjadi sasaran
 st = lintasan lurus ~ bukti bahwa atom sebagian besar ruang kosong
 small = lintasan sedikit berbelok ~ partikel yang lewat dekat inti
 back = lintasan terpantul ~ bukti adanya inti yang padat dan positif
 scr = layar berpendar ~ menunjukkan tempat partikel tiba
id-plta = nz-hydro | Pembangkit Listrik Tenaga Air (PLTA)
 lake = waduk ~ menyimpan energi potensial air
 dam = bendungan ~ menahan air, makin ke bawah makin tebal
 pen = pipa pesat ~ mengalirkan air dengan cepat ke bawah
 tur = turbin ~ diputar oleh air
 gen = generator ~ mengubah gerak menjadi listrik
 riv = sungai ~ menerima air yang sudah dipakai
id-gerhana = in-eclipse | Dua macam gerhana
 sun = Matahari ~ sumber cahaya
 m1 = bulan baru ~ menutupi Matahari
 um = bayangan Bulan ~ jatuh di Bumi
 e = Bumi ~ menghalangi cahaya pada gerhana bulan
 m2 = bulan purnama ~ berada di dalam bayangan Bumi
id-lubangjarum = in-pinhole | Kamera lubang jarum dari kaleng
 can = lilin ~ benda yang bercahaya
 ray = berkas cahaya ~ merambat lurus dan bersilangan di lubang
 box = kaleng tertutup ~ membuat bagian dalam gelap
 hole = lubang kecil ~ satu-satunya jalan cahaya
 img = bayangan ~ terbalik di kertas minyak
id-elektromagnet = in-emag | Paku menjadi elektromagnet
 nail = paku besi ~ inti yang memperkuat medan magnet
 coil = lilitan kawat ~ menghasilkan medan magnet saat dialiri arus
 clip = klip kertas ~ ditarik oleh elektromagnet
 bat = baterai ~ sumber arus listrik
 sw = sakelar ~ menyalakan dan mematikan magnet
id-batang = in-dicot | Irisan batang dikotil muda
 epi = epidermis ~ lapisan pelindung paling luar
 cor = korteks ~ jaringan di antara epidermis dan berkas pengangkut
 pith = empulur ~ bagian tengah batang
 phl = floem ~ mengangkut hasil fotosintesis
 cam = kambium ~ membelah ke luar dan ke dalam sehingga batang membesar
 xyl = xilem ~ mengangkut air dan mineral dari akar
id-antibodi = in-antib | Antibodi menangkap antigen
 hvy = rantai berat ~ dua rantai panjang di tengah
 lgt = rantai ringan ~ dua rantai pendek di sisi luar
 bind = tempat pengikatan antigen ~ bentuknya cocok hanya untuk satu antigen
 ss = jembatan disulfida ~ menyatukan rantai-rantai
 ag = antigen ~ bagian kuman yang dikenali
id-celah = in-ydse | Percobaan celah ganda Young
 src = celah tunggal ~ membuat cahaya koheren
 two = celah ganda ~ menjadi dua sumber gelombang
 wav = gelombang bertumpuk ~ mengalami interferensi
 scr = layar ~ tempat pola terlihat
 br = pita terang ~ interferensi konstruktif
 dk = pita gelap ~ interferensi destruktif
id-biogas = in-biogas | Biogas dari kotoran sapi
 mix = lubang masuk ~ tempat campuran kotoran dan air
 tank = digester ~ bakteri mengurai bahan tanpa oksigen
 dome = penampung gas ~ naik saat gas terkumpul
 gas = pipa gas ~ mengalirkan metana ke kompor
 out = lubang keluar ~ sisanya menjadi pupuk
id-padi = ph-rice | Tanaman padi di sawah
 grain = malai ~ tempat butir gabah
 leaf = daun panjang ~ menangkap cahaya matahari
 stem = batang berongga ~ menyalurkan udara ke akar yang terendam
 water = air sawah ~ dangkal, menekan pertumbuhan gulma
 root = akar serabut ~ ciri tumbuhan monokotil
id-kelapa = ph-niyog | Buah kelapa dibelah
 husk = sabut ~ berserat dan ringan, membuat kelapa terapung
 shell = tempurung ~ keras, melindungi isi biji
 meat = daging buah ~ diparut menjadi santan
 wat = air kelapa ~ cadangan untuk calon tumbuhan
 emb = calon tunas ~ tumbuh dari lubang tempurung
id-pesisir = ph-coast | Dari hutan bakau sampai laut dalam
 man = hutan bakau ~ akarnya menahan lumpur dan ombak
 sea = padang lamun ~ tempat makan duyung dan penyu hijau
 cor = terumbu karang ~ rumah bagi ribuan jenis ikan
 deep = laut dalam ~ cahaya hampir tidak sampai ke sini
id-palung = ph-trench | Di selatan Jawa: Palung Jawa
 sea = lempeng Indo-Australia ~ bergerak ke utara dan menunjam
 tre = palung laut ~ bagian laut terdalam di batas lempeng
 land = lempeng Eurasia ~ tempat Pulau Jawa berada
 mag = magma ~ terbentuk ketika batuan mantel meleleh, lalu naik
 vol = gunung api ~ berderet sejajar dengan palung
id-pltp = ph-geo | Pembangkit Listrik Tenaga Panas Bumi (PLTP)
 hot = batuan panas berair ~ dipanaskan magma di bawahnya
 up = sumur produksi ~ membawa uap ke permukaan
 turb = turbin ~ diputar oleh uap
 gen = generator ~ mengubah gerak menjadi listrik
 back = sumur injeksi ~ mengembalikan air ke dalam bumi
id-gempa = ph-lindol | Bagian-bagian gempa bumi
 fault = sesar ~ bidang tempat batuan bergeser
 foc = hiposentrum ~ pusat gempa di dalam bumi
 epi = episentrum ~ titik di permukaan tepat di atas pusat gempa
 wave = gelombang seismik ~ merambat ke segala arah
 house = rumah di dekatnya ~ merasakan guncangan paling kuat
id-bakau = sg-mangrove | Hutan bakau saat air surut
 leaf = daun ~ sebagian jenis membuang kelebihan garam lewat daun
 prop = akar tunjang ~ menopang pohon di atas lumpur
 breath = akar napas ~ mengambil udara saat air surut
 skip = ikan gelodok ~ dapat berjalan di atas lumpur
 heron = burung kuntul ~ mencari ikan kecil dan kepiting
 mud = lumpur ~ kaya sisa daun, tetapi miskin oksigen
id-sepatu = sg-hibiscus | Bunga sepatu dibelah
 petal = mahkota ~ lebar dan merah, menarik hewan penyerbuk
 sepal = kelopak ~ hijau, melindungi kuncup
 ovary = bakal buah ~ berisi bakal biji
 style = tangkai putik ~ panjang, dikelilingi tabung benang sari
 anther = kepala sari ~ menghasilkan serbuk sari
 stigma = kepala putik ~ lima bulatan di paling ujung
id-bayangan = sg-torch | Membuat bayangan
 ray = cahaya ~ merambat lurus dari senter
 scr = layar ~ tempat bayangan terlihat
 torch = senter ~ sumber cahaya
 obj = benda tak tembus cahaya ~ menghalangi cahaya
 sh = bayangan ~ daerah yang tidak terkena cahaya
id-rangkaian = sg-circuit | Rangkaian listrik sederhana
 wire = kabel ~ jalan arus listrik
 bulb = lampu ~ menyala bila rangkaian tertutup
 sw = sakelar ~ membuka dan menutup rangkaian
 bat = baterai ~ sumber energi listrik
id-neraca = sg-spring | Neraca pegas (dinamometer)
 spr = pegas ~ bertambah panjang saat ditarik
 ptr = jarum penunjuk ~ menunjukkan besar gaya
 sca = skala ~ dibaca dalam newton
 hook = kait ~ tempat menggantungkan beban
 load = beban ~ benda yang diukur beratnya
id-distilasi = sg-distil | Penyulingan air asin
 flask = labu distilasi ~ tempat campuran dididihkan
 ther = termometer ~ mengawasi suhu uap
 cond = kondensor ~ mendinginkan uap menjadi cair
 rec = penampung ~ menerima air murni
 heat = pembakar ~ memberi kalor
id-kromatografi = sg-chroma | Kromatografi tinta spidol
 paper = kertas saring ~ tempat zat warna merambat
 solv = pelarut ~ naik membawa zat warna
 start = garis awal ~ digambar dengan pensil, bukan pulpen
 front = batas pelarut ~ titik tertinggi yang dicapai pelarut
 one = tinta satu zat ~ hanya menghasilkan satu noda
 mix = tinta campuran ~ terpisah menjadi beberapa noda
id-rahim = sg-female | Organ reproduksi perempuan dari depan
 duct = tuba falopi ~ tempat pembuahan biasanya terjadi
 ov = ovarium ~ menghasilkan sel telur dan estrogen
 ut = rahim (uterus) ~ tempat janin tumbuh
 cer = serviks ~ leher rahim
 vag = vagina ~ jalan lahir bayi
id-pembuluh = sg-vessel | Darah melewati sel tubuh
 art = arteri ~ membawa darah dari jantung
 cap = kapiler ~ dindingnya setebal satu sel
 vein = vena ~ membawa darah kembali ke jantung
 cell = sel tubuh ~ memerlukan oksigen dan glukosa
 dif = difusi ~ pertukaran zat antara darah dan sel
id-lensa = sg-lens | Bayangan nyata lensa cembung
 ax = sumbu utama ~ garis lurus melalui pusat lensa
 obj = benda ~ berada lebih jauh dari titik fokus
 lens = lensa cembung ~ mengumpulkan sinar
 ray = sinar sejajar ~ dibiaskan melalui titik fokus
 f = titik fokus ~ tempat sinar sejajar berkumpul
 img = bayangan nyata ~ terbalik dan dapat ditangkap layar
id-vili = sg-villus | Satu vilus di usus halus
 epi = dinding tipis ~ setebal satu lapis sel
 mic = mikrovili ~ memperluas permukaan penyerapan
 cap = kapiler darah ~ menerima glukosa dan asam amino
 lac = pembuluh kil ~ menerima asam lemak dan gliserol
id-motor = sg-motor | Motor listrik arus searah
 n = kutub utara ~ garis medan magnet keluar dari sini
 s = kutub selatan ~ garis medan magnet masuk ke sini
 coil = kumparan ~ berputar karena gaya Lorentz
 com = komutator ~ membalik arah arus setiap setengah putaran
 br = sikat karbon ~ menghubungkan komutator yang berputar dengan rangkaian
 bat = baterai ~ sumber arus searah
id-trafo = sg-trans | Trafo step-down
 core = inti besi lunak ~ meneruskan fluks magnet
 pri = kumparan primer ~ lilitannya lebih banyak
 sec = kumparan sekunder ~ lilitannya lebih sedikit
 in = arus masuk ~ dari stopkontak 220 V
 load = ponsel ~ memakai tegangan rendah
id-sepuh = sg-cellz | Melapisi sendok dengan tembaga
 sol = larutan CuSO₄ ~ mengandung ion Cu²⁺
 an = anode tembaga (+) ~ perlahan larut
 cat = sendok, katode (−) ~ dilapisi tembaga
 bat = baterai ~ memaksa reaksi berlangsung
 ion = ion Cu²⁺ ~ bergerak menuju katode
id-kilang = sg-frac | Menara distilasi di kilang minyak
 gas = gas (LPG) ~ rantai karbon terpendek, keluar di puncak
 pet = bensin ~ bahan bakar sepeda motor
 ker = kerosin ~ minyak tanah dan avtur
 die = solar ~ bahan bakar truk dan kapal
 lub = minyak pelumas ~ melicinkan mesin
 bit = residu (aspal) ~ rantai terpanjang, tertinggal di dasar
 cru = minyak mentah ~ masuk ke bagian bawah menara
id-ginjal = sg-urin | Sistem urine
 ven = vena ginjal ~ membawa darah yang sudah disaring
 art = arteri ginjal ~ membawa darah yang akan disaring
 kid = ginjal ~ menyaring darah
 ure = ureter ~ mengalirkan urine ke kandung kemih
 bla = kandung kemih ~ menampung urine
 uret = uretra ~ mengeluarkan urine dari tubuh
id-janin = sg-plac | Janin di dalam rahim
 ute = dinding rahim ~ berotot dan dapat meregang
 sac = kantung amnion ~ membungkus janin
 flu = air ketuban ~ melindungi dari guncangan
 pla = plasenta ~ tempat pertukaran zat antara ibu dan janin
 cord = tali pusat ~ menghubungkan janin dengan plasenta
 bab = janin ~ tumbuh sekitar 38 minggu sejak pembuahan
id-pltb = ie-turbine | Turbin angin (PLTB)
 blade = bilah ~ diputar oleh angin
 hub = poros bilah ~ tempat ketiga bilah menyatu
 gear = kotak roda gigi ~ mempercepat putaran
 shaft = poros ~ meneruskan putaran ke generator
 gen = generator ~ mengubah gerak menjadi listrik
 tow = menara ~ membuat bilah berada di angin yang kencang
 cab = kabel ~ mengalirkan listrik ke jaringan
"""
PIC = {}
for ln in T.strip("\n").split("\n"):
    if not ln.startswith(" "):
        a, t = ln.split(" | "); new, old = a.split(" = "); o = BASE[old]; w = {}; bg = o[1]
        for x, y in BG.items(): bg = bg.replace(">" + x + "<", ">" + y + "<")
        PIC[new] = [t, bg.replace("x='34'", "x='50'").replace("x='326'", "x='306'") if old == "heart" else bg, None, o[2], w]
    else:
        k, v = ln.strip().split(" = ", 1); n, d = v.split(" ~ "); w[k] = (n, d)
for n, p in PIC.items():
    miss = [a[0] for a in p[3] if a[1] and a[0] not in p[4]] + [k for k in p[4] if k not in [a[0] for a in p[3]]]
    if miss: raise SystemExit("%s: %s" % (n, miss))
    PIC[n] = (p[0], p[1], [((a[0],) + p[4][a[0]] + tuple(a[3:])) if a[0] in p[4] else a for a in p[3]])
SKY, SEA, GRS, BR, SAND, SKIN = "#eaf4fb", "#7fb8e6", "#8fbf6a", "#8b6a45", "#f0dca8", "#e3b48a"
# ---- from the volcano to the strait
PIC["id-bentang"] = ("Bentang alam dari gunung sampai laut", R(0, 0, 360, 240, SKY, 0) + R(0, 176, 360, 64, SEA, 0), [
 ("gun", "gunung api", "berbentuk kerucut dan punya kawah", P("M0,190L62,54L74,62L86,54L150,170V190Z", "#8d9a7a") + P("M66,58q8,8 16,0", "#e0713a", 2), 72, 118),
 ("dan", "danau", "cekungan berisi air di daratan", E(158, 172, 30, 8, "#5aa0d6", 2), 158, 150),
 ("buk", "bukit", "tinggi dan tumpul, lebih rendah daripada gunung", P("M176,182Q204,120 232,182Z", "#8fae62"), 206, 118),
 ("dat", "dataran rendah", "luas dan datar, tempat sawah dan kota", P("M0,240V186Q120,180 262,184L290,240Z", "#a9cf7f") + "".join(P("M%d,198h26M%d,208h26" % (x, x + 6), "none", 2, "#5d9a4a") for x in (60, 100, 140, 180)), 120, 224),
 ("pan", "pantai", "tempat daratan bertemu laut", P("M250,184Q276,186 292,204L306,240H276Z", SAND), 268, 222),
 ("sel", "selat", "laut sempit di antara dua pulau", P("M288,190H330V240H304Z", "#6aa9dc", 0) + P("M296,200q5,-4 10,0t10,0", "none", 2, "#fff"), 306, 170),
 ("pul", "pulau kecil", "daratan yang seluruhnya dikelilingi air", P("M318,192Q338,166 360,176V206Q336,208 318,192Z", "#7fae5a"), 330, 146)])
# ---- Wallace and Weber
_W = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "map_data", "world.json")))
def _mp(lon, lat): return round((lon - 94) * 7.55, 1), round(108 - lat * 7.55, 1)
def _poly(names, col, keep=None, w=1.2):
    o = ""
    for c in names:
        for r in _W[c]:
            x = [a[0] for a in r]; y = [a[1] for a in r]; cx, cy = sum(x) / len(x), sum(y) / len(y)
            if max(x) < 93 or min(x) > 142 or min(y) > 15 or max(y) < -18: continue
            if keep and not keep(cx, cy): continue
            o += P("M" + "L".join("%s,%s" % _mp(*a) for a in r) + "Z", col, w)
    return o
_ln = lambda pts: P("M" + "L".join("%s,%s" % _mp(*a) for a in pts), "none", 5, "#c8372d", "stroke-dasharray='9,6'")
_id = lambda f, c: _poly(["Indonesia"], c, f)
PIC["id-wallace"] = ("Tiga wilayah fauna Indonesia", R(0, 0, 360, 240, "#d3e8f7", 0) + _poly(["Malaysia", "Papua New Guinea", "Australia", "Philippines", "Timor-Leste", "Thailand", "Brunei", "Singapore"] if "Timor-Leste" in _W else ["Malaysia", "Papua New Guinea", "Australia", "Philippines", "Thailand"], "#dcd8cc", None, .8), [
 ("bar", "wilayah asiatis", "rumah gajah, harimau, badak, dan orang utan", _id(lambda x, y: x < 117.6 and not (115.8 < x < 118 and y < -7.5), "#e8a552"), 104, 52),
 ("tan", "wilayah peralihan", "rumah anoa, babirusa, dan komodo", _id(lambda x, y: (x >= 117.6 or (115.8 < x < 118 and y < -7.5)) and x < 127.6 and not (x > 125.6 and y < -1 and y > -2.6 and x > 127), "#8fbf6a"), 206, 152),
 ("tim", "wilayah australis", "rumah cenderawasih, kasuari, dan kanguru pohon", _id(lambda x, y: x >= 127.6, "#b99ad9"), 306, 92),
 ("wal", "garis Wallace", "lewat di antara Kalimantan dan Sulawesi, Bali dan Lombok", _ln([(115.75, -10.5), (115.75, -8), (118.2, -3), (119, 1), (121.5, 4.2), (126, 5.4)]), 190, 28),
 ("web", "garis Weber", "lewat di antara Sulawesi dan Papua", _ln([(127.6, -12), (130.2, -8.4), (130, -5), (126.6, -2.4), (125.8, 0), (128.8, 3.6)]).replace("#c8372d", "#2a62a8"), 280, 212)])
# ---- two monsoons
PIC["id-muson"] = ("Dua angin muson", R(0, 0, 360, 240, "#d3e8f7", 0) + TX(56, 132, "khatulistiwa", 11, "#7a7a7a") + P("M0,122H360", "none", 1.6, "#9a9a9a", "stroke-dasharray='5,5'"), [
 ("asi", "Asia", "benua di utara, sumber udara pada bulan Oktober–April", P("M0,0H250Q236,34 200,40Q188,72 168,58Q150,30 120,48Q96,84 84,58Q70,34 0,40Z", "#e9d59a"), 60, 22),
 ("aus", "Australia", "benua di selatan, sumber udara kering pada bulan April–Oktober", P("M196,240Q198,204 232,200Q246,184 262,196Q276,186 282,204Q296,190 304,184Q316,206 336,214L344,240Z", "#e8a27a"), 262, 222),
 ("ina", "Indonesia", "negara kepulauan di antara dua benua", P("M66,96L118,142L108,148L60,104ZM122,152L176,160V167L120,160ZM132,100Q158,82 166,100Q164,128 144,130Q130,120 132,100ZM184,104L198,102L190,112L200,128L190,124L188,138L182,136ZM260,114L286,120L312,130V154L284,142L264,126Z", "#6aa35a"), 296, 98),
 ("bar", "angin muson barat", "membawa banyak uap air: musim hujan", P("M96,70Q128,84 148,76M150,64Q180,84 214,84", "none", 7, "#2f7fc0") + P("M140,66L156,74L144,86ZM206,74L222,85L206,94Z", "#2f7fc0", 1.4, "#2f7fc0"), 172, 62),
 ("tim", "angin muson timur", "membawa sedikit uap air: musim kemarau", P("M246,184Q210,184 190,176M210,204Q170,206 134,186", "none", 7, "#d98a2b") + P("M200,168L182,174L196,188ZM146,180L126,182L140,196Z", "#d98a2b", 1.4, "#d98a2b"), 120, 212)])
# ---- wayang kulit
PIC["id-wayang"] = ("Pertunjukan wayang kulit dilihat dari samping", R(0, 0, 360, 240, "#3a4356", 0) + R(0, 206, 360, 34, "#8b6a45", 0), [
 ("ble", "blencong", "lampu, sumber cahayanya", P("M60,28V62", "none", 3, "#d9b98c") + P("M36,62H84L74,84H46Z", "#c9962f") + E(60, 54, 7, 11, "#ffd23f", 1.6, "#e0a100"), 58, 104),
 ("cah", "berkas cahaya", "merambat lurus dan melebar", P("M72,66L150,44M72,70L150,92M72,74L150,146", "none", 3, "#ffd76a") + HIT(112, 68, 26, 18), 112, 28),
 ("way", "wayang", "benda dari kulit yang tak tembus cahaya", P("M158,70Q152,54 164,48Q176,50 172,64L180,68L170,74L176,120L166,126L156,118Z", "#c65f3a") + P("M166,126V176", "none", 4, "#e8d3a0"), 176, 192),
 ("kel", "kelir", "layar kain putih yang tembus sebagian cahaya", R(246, 22, 10, 184, "#fdfbf2"), 250, 222),
 ("bay", "bayangan", "daerah gelap di layar, lebih besar daripada wayang", P("M258,54Q280,40 276,72L284,78L272,84L276,146L260,150Z", "#171c28", 1.6, "#59637a"), 300, 34),
 ("pen", "penonton", "melihat bayangan dari balik layar", E(326, 142, 13, 14, SKIN) + P("M308,206V176Q308,160 326,160Q344,160 344,176V206Z", "#5a9ad0"), 322, 118)])
# ---- angklung
def _tube(x, y, h, w): return P("M%s,%sV%sH%sV%sH%sV%sH%sV%sZ" % (x, y + h, y + h * .45, x + w * .4, y, x + w * .56, y + h * .45, x + w, y + h), "#e2c57a")
PIC["id-angklung"] = ("Angklung, alat musik bambu", R(0, 0, 360, 240, "#fbf6ea", 0), [
 ("ran", "rangka", "dipegang dengan satu tangan", P("M108,18V206M174,46V206M250,74V206M96,92H262", "none", 6, "#a5773f"), 296, 92),
 ("bes", "tabung besar", "bergetar lebih lambat: nadanya lebih rendah", _tube(118, 28, 168, 44), 60, 70),
 ("kec", "tabung kecil", "bergetar lebih cepat: nadanya lebih tinggi", _tube(192, 84, 112, 34), 236, 58),
 ("das", "tabung dasar", "dibentur kaki tabung saat angklung digoyang", R(88, 200, 190, 20, "#d3ab5c", 2.4, 9), 316, 210),
 ("uda", "udara", "ikut bergetar sehingga bunyinya lebih keras", R(126, 124, 20, 62, "#cfe6f4", 1.4, 6), 54, 160)])
# ---- komodo
PIC["id-komodo"] = ("Komodo, kadal terbesar di dunia", R(0, 0, 360, 240, SKY, 0) + R(0, 176, 360, 64, "#dcc58c", 0), [
 ("eko", "ekor", "kuat, dipakai untuk memukul dan menyeimbangkan", P("M232,120Q300,118 350,176Q300,152 226,164Z", "#8a8562"), 310, 112),
 ("kak", "cakar", "tajam, untuk merobek mangsa dan menggali sarang", "".join(P("M%d,150L%d,184L%d,190L%d,190L%d,184L%d,152Z" % (x, x - 8, x - 18, x + 10, x + 8, x + 18), "#7a7554") for x in (112, 208)), 160, 206),
 ("sis", "sisik", "mengandung tulang kecil, seperti baju pelindung", P("M92,124Q160,84 236,118Q244,158 200,166H120Q92,158 92,124Z", "#9a946c") + "".join(E(x, y, 5, 3, "#7f7a57", 1, "#6b6748") for x, y in ((130, 120), (150, 112), (172, 110), (194, 116), (140, 138), (164, 132), (188, 136), (212, 132))), 172, 74),
 ("kep", "kepala", "punya rahang dengan gigi bergerigi", P("M96,122Q72,98 40,112Q24,118 26,128Q40,140 66,142L96,154Z", "#8a8562") + E(58, 118, 3, 3, "#222", 1), 68, 84),
 ("lid", "lidah bercabang", "menangkap bau mangsa dari jauh", P("M26,130L10,136L2,130M10,136L4,144", "none", 3, "#d9b32f") + HIT(12, 136, 14, 12), 40, 164)])
# ---- bacteriophage
PIC["id-fag"] = ("Bakteriofag di atas sel bakteri", R(0, 0, 360, 240, "#f3f6fb", 0) + P("M0,214Q180,186 360,214V240H0Z", "#bfe0b8", 2.4), [
 ("kap", "kapsid (kepala)", "selubung protein yang melindungi materi genetik", P("M180,18L220,40V84L180,106L140,84V40Z", "#a9b9ea"), 264, 40),
 ("dna", "asam nukleat", "materi genetik, DNA atau RNA", P("M164,48Q180,38 194,50T170,66T194,80", "none", 5, "#d1495b") + HIT(180, 64, 22, 22), 100, 64),
 ("leh", "leher", "menghubungkan kepala dengan ekor", R(170, 106, 20, 9, "#8d9bd0"), 222, 116),
 ("eko", "selubung ekor", "berkerut untuk memasukkan asam nukleat", R(168, 116, 24, 62, "#c3cdf0") + P("M168,128H192M168,140H192M168,152H192M168,164H192", "none", 1.6), 122, 140),
 ("ser", "serabut ekor", "mengenali dan menempel pada bakteri", P("M170,180L122,150L96,200M190,180L238,150L264,200M174,182L150,168L138,200M186,182L210,168L222,200", "none", 3.4, "#5a67a8"), 286, 160),
 ("bak", "sel inang", "bakteri yang akan dipakai untuk memperbanyak diri", HIT(300, 226, 60, 14), 300, 226)])
# ---- brain
PIC["id-otak"] = ("Bagian utama otak", R(0, 0, 360, 240, "#fdf4ef", 0), [
 ("bat", "batang otak", "mengatur denyut jantung dan pernapasan", P("M168,150Q190,146 204,152Q206,186 214,206H188Q180,182 168,166Z", "#d99a7a"), 160, 206),
 ("bes", "otak besar", "mengatur berpikir, ingatan, dan gerak sadar", P("M88,130Q60,92 96,62Q120,26 170,32Q226,18 262,58Q300,84 284,126Q270,150 226,146Q170,160 128,152Q100,152 88,130Z", "#f0b7a4") + P("M112,72Q130,60 146,76T180,70M100,108Q124,96 140,112T182,104T224,112M196,52Q214,64 236,58M240,86Q254,96 270,92", "none", 2.6, "#c67f6b"), 176, 90),
 ("kec", "otak kecil", "mengatur keseimbangan dan kerapian gerak", P("M214,150Q250,142 272,154Q276,184 240,188Q214,182 214,150Z", "#e08f7d") + P("M222,160Q246,154 268,164M224,172Q246,166 262,176", "none", 2, "#a9584a"), 304, 178),
 ("sum", "sumsum tulang belakang", "jalan pesan ke tubuh dan pusat gerak refleks", P("M188,206H214L212,240H192Z", "#e8c07a"), 280, 222)])
# ---- a warung kitchen: conduction, convection, radiation
PIC["id-dapur"] = ("Tiga cara kalor berpindah di dapur", R(0, 0, 360, 240, "#fbf6ea", 0) + R(0, 212, 360, 28, "#c9a57a", 0), [
 ("api", "api kompor", "sumber kalor", P("M116,190Q104,168 122,160Q120,174 130,170Q128,154 144,146Q142,164 154,166Q158,154 170,150Q184,172 172,190Z", "#f2932f") + R(88, 190, 112, 22, "#9aa3a8", 2.4, 4), 54, 200),
 ("pan", "dinding panci", "dilewati kalor secara konduksi", P("M84,66V136Q84,146 96,146H192Q204,146 204,136V66H194V134H94V66Z", "#a8b4bd"), 40, 100),
 ("air", "air yang berputar", "memindahkan kalor secara konveksi", R(95, 82, 98, 52, "#a9d4f0", 0) + P("M122,126V96M122,96l-6,8M122,96l6,8M166,96V126M166,126l-6,-8M166,126l6,-8M130,92H158M158,122H130", "none", 3, "#2f7fc0"), 144, 62),
 ("gag", "gagang plastik", "isolator, supaya tangan tidak panas", R(204, 76, 56, 14, "#3d4350", 2.4, 6), 264, 62),
 ("rad", "tangan", "menerima kalor secara radiasi", P("M196,172q8,-6 16,0t16,0t16,0M196,184q8,-6 16,0t16,0t16,0", "none", 3, "#e2572f") + P("M262,196Q258,176 268,162L276,164L274,176L306,170V200Z", SKIN), 306, 148)])
def _at(pic, **pos):
    t = PIC[pic]
    PIC[pic] = t[:2] + ([q[:4] + pos[q[0]] + tuple(q[6:]) if q[0] in pos else q for q in t[2]],) + tuple(t[3:])
_at("id-telinga", nerve=(286, 60), bones=(196, 78), canal=(120, 78))
_at("id-lensa", obj=(66, 40), ray=(130, 88))
_at("id-palung", sea=(74, 132))
_at("id-gunungapi", cone=(66, 112))
_at("id-pdam", fil=(224, 190), dis=(300, 58), set=(160, 58), coa=(94, 190))
_at("id-gelombang", cr=(34, 28), wl=(136, 14))
_at("id-padi", stem=(238, 74), grain=(300, 40))
_at("id-komodo", lid=(64, 166))
_at("id-gerhana", m1=(196, 34), m2=(316, 214))
_at("id-angklung", uda=(60, 156))
_at("id-kecambah", shoot=(300, 212), food=(268, 60))
WEB = {
 "id-sawah": (["Padi@grass; Rumput", "Belalang; Tikus sawah; Wereng@bug", "Katak@frog; Laba-laba@spider", "Ular sawah@snake; Elang@hawk"], "Padi>Belalang Padi>Tikussawah Padi>Wereng Rumput>Belalang Belalang>Katak Wereng>Laba-laba Laba-laba>Katak Katak>Ularsawah Tikussawah>Ularsawah Tikussawah>Elang Ularsawah>Elang"),
 "id-hutan": (["Pohon ara@tree; Rumput@grass", "Orang utan; Babi hutan; Rusa sambar@deer", "Harimau sumatra"], "Pohonara>Orangutan Pohonara>Babihutan Rumput>Rusasambar Babihutan>Harimausumatra Rusasambar>Harimausumatra"),
 "id-karang": (["Fitoplankton@plankton; Alga", "Zooplankton@shrimp; Ikan kakatua@fish", "Ikan teri@fish; Kerapu", "Tongkol; Hiu karang@shark"], "Fitoplankton>Zooplankton Alga>Ikankakatua Zooplankton>Ikanteri Ikankakatua>Kerapu Ikanteri>Tongkol Ikanteri>Kerapu Kerapu>Hiukarang Tongkol>Hiukarang"),
 "id-rawabakau": (["Daun bakau@leaf; Alga", "Kepiting@crab; Siput bakau@snail; Udang@prawn", "Ikan gelodok; Bangau tongtong@bird", "Buaya muara"], "Daunbakau>Kepiting Alga>Siputbakau Daunbakau>Udang Alga>Udang Kepiting>Bangautongtong Udang>Ikangelodok Siputbakau>Ikangelodok Ikangelodok>Bangautongtong Bangautongtong>Buayamuara"),
}
import pics_sci
C = """heating | waktu → | suhu | Es dipanaskan terus-menerus. Letakkan bola di saat es sedang <b>mencair</b>. ~ Selama mencair suhunya tetap 0 °C: bagian datar yang pertama. | Es dipanaskan terus-menerus. Letakkan bola di saat air sedang <b>mendidih</b>. ~ Selama mendidih suhunya tetap 100 °C: bagian datar yang kedua. | Es dipanaskan terus-menerus. Letakkan bola di saat semuanya <b>air cair</b> yang makin panas. ~ Di antara dua bagian datar, semuanya cair dan suhunya naik.
cooling | waktu → | suhu | Lilin batik cair mendingin. Letakkan bola di saat lilin <b>membeku</b>. ~ Selama membeku suhunya tetap, jadi grafiknya datar. | Lilin batik cair mendingin. Letakkan bola di saat <b>semuanya sudah padat</b>. ~ Setelah bagian datar, lilin padat terus mendingin.
logistic | waktu → | banyak individu | Letakkan bola di saat populasi <b>bertambah paling cepat</b>. ~ Di tengah kurva paling curam: yang berkembang biak banyak dan makanannya masih cukup. | Letakkan bola di saat populasi mencapai <b>daya dukung</b> lingkungan. ~ Kurvanya mendatar: kelahiran kira-kira sama dengan kematian.
exo | jalannya reaksi → | energi | Letakkan bola di <b>pereaksi</b>. ~ Pereaksi ada di kiri, pada awal reaksi. | Letakkan bola di puncak, saat <b>energi aktivasi</b> terlewati. ~ Tinggi dari pereaksi ke puncak adalah energi aktivasi. | Letakkan bola di <b>hasil reaksi</b>. ~ Hasil reaksi lebih rendah daripada pereaksi. Kalor dilepas: reaksinya eksoterm.
endo | jalannya reaksi → | energi | Letakkan bola di <b>hasil reaksi</b>. ~ Hasil reaksi lebih tinggi daripada pereaksi: reaksinya endoterm. | Letakkan bola di <b>puncak</b> penghalang energi. ~ Tinggi dari pereaksi ke puncak adalah energi aktivasi.
enzyme | suhu (°C) | kerja enzim | Letakkan bola di <b>suhu optimum</b> enzim manusia ini. ~ Enzim ini bekerja paling baik di sekitar suhu tubuh. | Letakkan bola di saat enzim <b>rusak (denaturasi)</b>. ~ Panas yang tinggi mengubah bentuk sisi aktif sehingga substrat tidak cocok lagi. | Letakkan bola di saat enzim lambat karena <b>dingin</b>. ~ Saat dingin, enzim dan substrat jarang bertumbukan. Enzimnya tidak rusak.
lightrate | intensitas cahaya → | laju fotosintesis | Letakkan bola di tempat <b>cahaya</b> menjadi faktor pembatas. ~ Di sini, makin banyak cahaya makin cepat fotosintesisnya. | Letakkan bola di tempat <b>faktor lain</b> menjadi pembatas. ~ Cahaya ditambah pun tidak berpengaruh. Yang kurang CO₂ atau suhunya.
predprey | waktu → | banyak individu | Biru: tikus sawah. Merah: ular sawah. Di kurva biru, letakkan bola saat <b>tikus paling banyak</b>. ~ Tidak lama kemudian ular juga mencapai jumlah terbanyak. | Biru: tikus sawah. Merah: ular sawah. Di kurva biru, letakkan bola saat <b>tikus paling sedikit</b>. ~ Tidak lama kemudian ular kekurangan makanan.
equil | waktu → | konsentrasi | Biru: pereaksi. Merah: hasil reaksi. Letakkan bola di saat sudah <b>setimbang</b>. ~ Kedua kurva mendatar: laju reaksi ke kanan sama dengan laju ke kiri. | Biru: pereaksi. Merah: hasil reaksi. Letakkan bola di saat reaksi ke kanan <b>paling cepat</b>. ~ Pada awal, pereaksi paling banyak dan kurvanya paling curam.
rate | waktu → | volume gas | Letakkan bola di saat reaksi <b>paling cepat</b>. ~ Kurva paling curam pada awal, ketika pereaksi masih banyak. | Letakkan bola di saat reaksi <b>sudah selesai</b>. ~ Kurvanya mendatar: salah satu pereaksi habis.
terminal | waktu → | kecepatan | Seorang penerjun melompat. Letakkan bola di saat ia pertama kali jatuh dengan <b>kecepatan tetap</b>. ~ Hambatan udara sama besar dengan beratnya. | Seorang penerjun melompat. Letakkan bola di saat <b>parasut terbuka</b>. ~ Kecepatannya turun tajam karena hambatan udara jauh lebih besar.
action | waktu (ms) | potensial (mV) | Letakkan bola di <b>potensial istirahat</b>. ~ Potensial membrannya sekitar −70 mV. | Letakkan bola di saat ion natrium <b>masuk</b> (depolarisasi). ~ Saluran natrium terbuka dan potensialnya naik cepat. | Letakkan bola di saat ion kalium <b>keluar</b> (repolarisasi). ~ Saluran kalium terbuka dan potensialnya turun.
glucose | waktu → | gula darah | Seseorang baru saja makan. Letakkan bola di saat <b>insulin</b> paling diperlukan. ~ Setelah makan, gula darah mencapai puncaknya. Insulin menurunkannya. | Seseorang baru saja makan. Letakkan bola di saat gula darahnya <b>kembali normal</b>. ~ Umpan balik mengembalikan gula darah ke nilai semula.
keeling | tahun | CO₂ di udara (ppm) | Letakkan bola di saat CO₂ pertama kali mencapai sekitar <b>400 ppm</b>. ~ Pengukuran di Mauna Loa mencapai sekitar 400 ppm sekitar tahun 2014–2015. | Letakkan bola di saat CO₂ sekitar <b>350 ppm</b>. ~ Itu terjadi menjelang akhir tahun 1980-an. Tahun 1960 baru sekitar 317 ppm.
bind | banyak nukleon → | energi ikat per nukleon | Letakkan bola di inti yang <b>paling stabil</b>. ~ Puncaknya berada di dekat besi. | Letakkan bola di inti yang melepas energi lewat <b>fusi</b>. ~ Inti yang sangat ringan naik di bagian curam ketika bergabung. | Letakkan bola di inti yang melepas energi lewat <b>fisi</b>. ~ Inti yang sangat berat terbelah menjadi inti sedang yang lebih stabil.
titr | volume NaOH yang ditambahkan → | pH | HCl dititrasi dengan NaOH. Letakkan bola di <b>titik ekuivalen</b>. ~ Di tengah lonjakan pH, asam dan basa tepat habis bereaksi. Di sini pH-nya 7. | HCl dititrasi dengan NaOH. Letakkan bola di saat <b>asamnya masih banyak</b>. ~ Sebelum lonjakan pH, asam masih berlebih."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv " + n)
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["id-" + n] = c
