# -*- coding: utf-8 -*-
"""Türkiye (Türkiye Yüzyılı Maarif Modeli: Fen Bilimleri 3-8, Fizik, Kimya, Biyoloji 9-12): drawings that other countries use too, with the words of Turkish schoolbooks,
own drawings (fairy chimneys, a turtle nest at night, a bağlama, an electroscope, a prism, a DNA strand, a rocket, a shadow play, a solar collector on a roof, the crossing plates of Anatolia) and Turkish curves.
new name = drawing | title / part = name ~ what it does"""
import copy, importlib
from pics_sci import P, E, R, T as TX, HIT, K
BASE = {}
for m in "pics_sci pics_sci_ca pics_sci_nz pics_sci_ie pics_sci_sg pics_sci_in pics_sci_za pics_sci_de pics_sci_ph pics_sci_fr pics_sci_id".split(): BASE.update(importlib.import_module(m).PIC)
BG = {"CO₂ in the air": "havadaki CO₂", "solar eclipse": "Güneş tutulması", "lunar eclipse": "Ay tutulması", "right side": "sağ taraf", "left side": "sol taraf"}
T = """tr-duyu = fr-sens | Duyu organlarımız
 peau = deri ~ sıcağı, soğuğu, pürüzlüyü hisseder
 yeux = göz ~ görmemizi sağlar
 nez = burun ~ koku alır
 langue = dil ~ tatlıyı, tuzluyu, ekşiyi, acıyı ayırt eder
 oreilles = kulak ~ sesleri duyar
 chev = saç ~ kesilince acımaz, duyu organı değildir
tr-bitki = plant | Çiçekli bir bitki
 root = kök ~ bitkiyi toprağa bağlar, su emer
 stem = gövde ~ yaprakları ve çiçeği taşır
 leaf = yaprak ~ ışıkla besin yapar
 flower = çiçek ~ tohumun oluştuğu yerdir
tr-bocek = insect | Bir böcek
 ant = duyarga ~ koku almaya ve yoklamaya yarar
 leg = altı bacak ~ hep üç çifttir
 abd = karın ~ en arkadaki bölümdür
 tho = göğüs ~ bacaklar ve kanatlar buraya bağlıdır
 head = baş ~ gözleri ve ağzı taşır
 wing = kanat ~ uçmayı sağlar
tr-kus = bird | Bir kuş
 tail = kuyruk ~ dönerken ve yavaşlarken işe yarar
 leg = ayak ~ dala tutunur
 bod = tüyler ~ vücudu sıcak tutar
 wing = kanat ~ havayı iterek uçurur
 head = baş ~ gözleri taşır
 beak = gaga ~ biçimi, kuşun ne yediğini anlatır
tr-balik = fish | Bir balık
 tail = kuyruk ~ balığı öne iter
 dor = sırt yüzgeci ~ yana devrilmeyi önler
 bod = pullar ~ vücudu örter
 gill = solungaç ~ suda çözünmüş oksijeni alır
 eye = göz ~ göz kapağı yoktur
 mo = ağız ~ su ve besin buradan girer
tr-dis = tooth | Bir dişin içi
 en = mine ~ dıştaki beyaz ve çok sert tabakadır
 den = dentin ~ minenin altındadır, daha yumuşaktır
 pulp = diş özü ~ sinirler ve damarlar buradadır
 gum = diş eti ~ dişin kökünü sarar
tr-tohum = seed | İkiye ayrılmış fasulye
 coat = tohum kabuğu ~ içerisini korur
 food = çenek ~ yavru bitkinin besin deposudur
 shoot = tomurcuk ~ ışığa doğru büyüyüp yaprak verir
 root = kökçük ~ çimlenirken ilk çıkan bölümdür
tr-toprak = ca-soil | Toprağın kesiti
 lit = yaprak döküntüsü ~ yeni düşmüş, henüz çürümemiş
 top = humuslu üst toprak ~ koyu renkli ve verimlidir
 worm = solucan ~ toprağı karıştırır, havalandırır
 sub = alt toprak ~ daha açık renkli ve sıkıdır
 par = ufalanmış kaya ~ parça parça ayrılmaya başlamıştır
 bed = ana kaya ~ henüz ufalanmamıştır
tr-dunya = earth | Dünya’nın katmanları
 crust = yer kabuğu ~ en ince ve üzerinde yaşadığımız katmandır
 man = manto ~ en kalın katmandır
 out = dış çekirdek ~ sıvıdır, demir ve nikel içerir
 in = iç çekirdek ~ katıdır ve en sıcak katmandır
tr-devre = sg-circuit | Basit elektrik devresi
 wire = kablo ~ akımı iletir
 bulb = ampul ~ akım geçince ışık verir
 sw = anahtar ~ devreyi açar ve kapatır
 bat = pil ~ enerji sağlar
tr-sembol = symbols | Devre elemanlarının sembolleri
 cell = pil ~ bir uzun, bir kısa çizgidir
 batt = batarya ~ art arda bağlanmış pillerdir
 lamp = ampul ~ içinde çarpı olan bir dairedir
 so = açık anahtar ~ akımın yolunu keser
 motor = motor ~ elektrik enerjisini harekete çevirir
 buz = zil ~ ses çıkarır
tr-sembol2 = symbols2 | Semboller ve ölçü aletleri
 res = direnç ~ akımı sınırlar
 am = ampermetre ~ devreye seri bağlanır
 vm = voltmetre ~ devreye paralel bağlanır
 vr = reosta ~ değeri elle ayarlanan dirençtir
 ldr = fotodirenç ~ ışık arttıkça direnci azalır
 di = diyot ~ akımı tek yönde geçirir
tr-iskelet = skeleton | İskeletimiz
 skull = kafatası ~ beyni korur
 spine = omurga ~ vücudu dik tutar, omuriliği korur
 ribs = kaburgalar ~ kalbi ve akciğerleri korur
 arm = pazı kemiği ~ omuz ile dirsek arasındadır
 pel = kalça kemiği ~ gövdeyi bacaklara bağlar
 fem = uyluk kemiği ~ vücudun en uzun kemiğidir
 shin = kaval kemiği ~ diz ile ayak bileği arasında, öndedir
tr-hayvanhucre = animalcell-lo | Hayvan hücresi
 cyto = sitoplazma ~ hücrenin içini doldurur
 mem = hücre zarı ~ madde giriş çıkışını denetler
 nuc = çekirdek ~ hücrenin yönetim merkezidir
tr-bitkihucre = plantcell-lo | Bitki hücresi
 wall = hücre duvarı ~ hücreye sertlik ve köşeli biçim verir
 cyto = sitoplazma ~ organellerin bulunduğu bölümdür
 mem = hücre zarı ~ duvarın hemen içindedir
 vac = koful ~ büyüktür, su ve çözünmüş maddeler depolar
 nuc = çekirdek ~ kalıtım bilgisini taşır
 chl = kloroplast ~ fotosentez yapar
tr-hucre = animalcell | Elektron mikroskobuyla hayvan hücresi
 cyto = sitoplazma ~ tepkimelerin çoğu burada olur
 mem = hücre zarı ~ seçici geçirgendir
 nuc = çekirdek ~ DNA’yı taşır
 mit = mitokondri ~ oksijenli solunumla ATP üretir
 rib = ribozom ~ protein üretir
tr-bakteri = bacteria | Bir bakteri
 flag = kamçı ~ hareket ettirir
 wall = hücre duvarı ~ biçim verir ve korur
 mem = hücre zarı ~ madde geçişini denetler
 dna = halkasal DNA ~ sitoplazmadadır, çekirdek yoktur
 plas = plazmit ~ küçük, fazladan bir DNA halkasıdır
 rib = ribozom ~ protein üretir
tr-mikroskop = ca-scope | Işık mikroskobu
 arm = kol ~ taşırken tutulur
 eye = oküler ~ göze yakın mercektir
 obj = objektif ~ örneğe yakın mercektir
 foc = ayar vidası ~ görüntüyü netleştirir
 sta = tabla ~ lamı taşır
 lig = ışık kaynağı ~ örneği alttan aydınlatır
tr-ay = in-eclipse | İki tutulma
 sun = Güneş ~ ışık kaynağıdır
 m1 = yeni ay ~ Güneş ile Dünya arasına girer
 um = Ay’ın gölgesi ~ Dünya’nın küçük bir bölümüne düşer
 e = Dünya ~ uzaya uzun bir gölge bırakır
 m2 = dolunay ~ Dünya’nın gölgesinden geçer
tr-cicek = flower | Çiçeğin içi
 sepal = çanak yaprak ~ tomurcukken çiçeği korur
 petal = taç yaprak ~ böcekleri çeker
 fil = sapçık ~ başçığı taşır
 anther = başçık ~ polen üretir
 ovary = yumurtalık ~ gelişip meyve olur
 ovule = tohum taslağı ~ döllenince tohum olur
 style = dişicik borusu ~ tepeciği yumurtalığa bağlar
 stigma = dişicik tepesi ~ poleni tutar
tr-disi = sg-female | Dişi üreme organları (önden)
 duct = yumurta kanalı ~ döllenme burada olur
 ov = yumurtalık ~ yumurta üretir
 ut = rahim (döl yatağı) ~ bebek burada gelişir
 cer = rahim ağzı ~ alttaki dar bölümdür
 vag = vajina ~ rahmi dışarıya bağlar
tr-anne = sg-plac | Anne karnındaki bebek
 ute = döl yatağı ~ bebek büyüdükçe genişleyen kaslı organdır
 sac = amniyon kesesi ~ bebeği sarar
 flu = amniyon sıvısı ~ darbeleri yumuşatır
 pla = plasenta ~ anne ile bebek arasında madde alışverişi sağlar
 cord = göbek bağı ~ bebeği plasentaya bağlar
 bab = fetüs ~ yaklaşık dokuz ay gelişir
tr-beyin = id-otak | Beynin bölümleri
 bes = beyin ~ düşünme, istemli hareket ve duyuların merkezidir
 kec = beyincik ~ dengeyi ve kasların uyumunu sağlar
 bat = omurilik soğanı ~ soluk alma ve kalp atışını düzenler
 sum = omurilik ~ refleksleri yönetir, beyne haber taşır
tr-noron = neuron | Sinir hücresi (nöron)
 den = dendrit ~ uyarıyı alır
 ax = akson ~ uyartıyı uca doğru iletir
 my = miyelin kılıf ~ iletimi hızlandırır
 body = hücre gövdesi ~ çekirdeği taşır
 end = akson ucu ~ uyartıyı sonraki hücreye aktarır
tr-goz = eye | Gözün içi
 vit = camsı cisim ~ gözün yuvarlaklığını korur
 ret = retina ~ ağ tabakadır, ışığa duyarlı hücreler buradadır
 nerve = görme siniri ~ uyartıyı beyne götürür
 cor = kornea ~ saydam tabakadır, ışığı ilk kıran bölümdür
 iris = iris ~ göz bebeğinin büyüklüğünü ayarlar
 pup = göz bebeği ~ ışığın girdiği açıklıktır
 lens = göz merceği ~ ışığı retinaya odaklar
tr-kulak = ear | Kulağın içi
 outer = kulak kepçesi ~ sesi toplar
 canal = kulak yolu ~ sesi içeri taşır
 drum = kulak zarı ~ ses gelince titreşir
 bones = çekiç, örs, üzengi ~ titreşimi büyütüp aktarır
 coch = salyangoz ~ titreşimi sinir uyartısına çevirir
 nerve = işitme siniri ~ uyartıyı beyne götürür
tr-sindirim = digest | Sindirim sistemi
 mouth = ağız ~ besini parçalar, tükürükle karıştırır
 oes = yemek borusu ~ lokmayı mideye iter
 liver = karaciğer ~ safra üretir, besin içinden geçmez
 stom = mide ~ besini asitli öz suyla bulamaç yapar
 large = kalın bağırsak ~ suyu geri emer
 small = ince bağırsak ~ besinler kana burada geçer
 rect = düz bağırsak ~ dışkıyı bekletir
tr-kalp = heart | Kalbin içi
 vc = üst ana toplardamar ~ vücuttan gelen kanı kalbe getirir
 ao = aort ~ oksijence zengin kanı vücuda götürür
 pa = akciğer atardamarı ~ kirli kanı akciğere götürür
 ra = sağ kulakçık ~ vücuttan gelen kan buraya dolar
 la = sol kulakçık ~ akciğerden gelen kan buraya dolar
 rv = sağ karıncık ~ kanı akciğere pompalar
 lv = sol karıncık ~ kanı bütün vücuda pompalar, duvarı en kalındır
tr-akciger = lungs | Solunum sistemi
 nose = burun ~ havayı ısıtır, nemlendirir, süzer
 dia = diyafram ~ soluk alırken kasılıp düzleşir
 lung = akciğer ~ havayla dolar
 trach = soluk borusu ~ havayı bronşlara taşır
 bron = bronş ~ akciğerin içinde dallanır
 alv = alveol ~ oksijen kana burada geçer
tr-bosaltim = sg-urin | Boşaltım sistemi
 ven = böbrek toplardamarı ~ süzülmüş kanı götürür
 art = böbrek atardamarı ~ üreli kanı getirir
 kid = böbrek ~ kanı süzer, idrar oluşturur
 ure = idrar borusu (üreter) ~ idrarı mesaneye taşır
 bla = mesane (idrar kesesi) ~ idrarı toplar
 uret = üretra ~ idrarı dışarı atar
tr-nefron = ca-nephron | Böbreğin birimi: nefron
 glo = glomerulus ~ kanın süzüldüğü kılcal yumaktır
 bow = Bowman kapsülü ~ süzüntüyü toplar
 pct = proksimal tüp ~ glikozun tamamını, suyun çoğunu geri emer
 loh = Henle kulpu ~ idrarın yoğunlaşmasına yardım eder
 dct = distal tüp ~ tuz ve pH ayarı yapar
 col = idrar toplama kanalı ~ idrarı havuzcuğa götürür
tr-damar = sg-vessel | Hücrelerin yanından geçen kan
 art = atardamar ~ kanı kalpten getirir
 cap = kılcal damar ~ duvarı tek sıra hücredir
 vein = toplardamar ~ kanı kalbe götürür
 cell = doku hücresi ~ oksijen kullanır
 dif = madde alışverişi ~ oksijen hücreye, karbondioksit kana geçer
tr-villus = sg-villus | İnce bağırsakta bir villus
 epi = ince duvar ~ tek sıra hücreden oluşur
 mic = mikrovillus ~ emme yüzeyini daha da büyütür
 cap = kılcal damar ~ glikoz ve amino asidi alır
 lac = lenf kılcalı ~ yağ sindirim ürünlerini alır
tr-atom = atom | Atomun yapısı
 shell = elektron bulutu ~ hacmin neredeyse tamamıdır
 nuc = çekirdek ~ kütlenin neredeyse tamamıdır
 pro = proton ~ pozitif yüklüdür
 neu = nötron ~ yüksüzdür
 ele = elektron ~ negatif yüklüdür
tr-damitma = sg-distil | Tuzlu suyu damıtma
 flask = balon ~ kaynayan karışımı taşır
 ther = termometre ~ buharın sıcaklığını ölçer
 cond = soğutucu ~ buharı yoğuşturur
 rec = toplama kabı ~ saf suyu toplar
 heat = ısıtıcı ~ karışımı kaynatır
tr-kromato = sg-chroma | Üç mürekkebin kromatografisi
 paper = kâğıt ~ sıvı buradan yukarı tırmanır
 solv = çözücü ~ boyaları sürükler
 start = başlangıç çizgisi ~ kurşun kalemle çizilir
 front = çözücü sınırı ~ sıvının çıktığı en yüksek yerdir
 one = saf boya ~ tek leke verir
 mix = karışım boya ~ birden çok leke verir
tr-mercek = sg-lens | İnce kenarlı mercekte görüntü
 ax = asal eksen ~ merceğin ortasından geçer
 obj = cisim ~ odaktan uzaktadır
 lens = ince kenarlı mercek ~ ışınları eksene yaklaştırır
 ray = paralel ışın ~ mercekten sonra odaktan geçer
 f = odak noktası F ~ paralel ışınların toplandığı yerdir
 img = görüntü ~ gerçek ve terstir
tr-golge = sg-torch | Gölge nasıl oluşur?
 ray = ışık ışını ~ doğrusal yayılır
 scr = perde ~ gölgenin düştüğü yerdir
 torch = el feneri ~ ışık kaynağıdır
 obj = opak cisim ~ ışığı geçirmez
 sh = gölge ~ perdenin ışık almayan bölümüdür
tr-su = water | Su döngüsü
 sea = deniz ~ Dünya’daki suyun neredeyse tamamı tuzlu sudur
 gw = yer altı suyu ~ toprağa sızan suyla dolar
 run = yüzey akışı ~ suyu denize geri götürür
 eva = buharlaşma ~ suyu gözle görülmeyen buhar yapar
 con = yoğuşma ~ bulutun damlacıklarını oluşturur
 pre = yağış ~ yağmur, kar ya da dolu olarak düşer
tr-karbon = carbon | Karbon döngüsü
 tree = fotosentez ~ havadaki karbondioksiti alır
 cow = solunum ~ karbondioksiti havaya verir
 fac = yanma ~ depolanmış karbonu hızla havaya katar
 sea = okyanus ~ karbondioksiti hem alır hem verir
 dec = ayrıştırıcılar ~ ölü canlıları parçalar
 coal = fosil yakıtlar ~ karbonu milyonlarca yıl saklamıştır
tr-sera = ca-green | Sera etkisi
 gas = sera gazları ~ su buharı, karbondioksit, metan gibi gazlardır
 land = yeryüzü ~ Güneş ışığıyla ısınır
 ice = kar ve buz ~ ışığın çoğunu yansıtır
 sun = Güneş ışığı ~ havadan büyük ölçüde geçer
 ir = kızılötesi ışıma ~ ısınan yerden çıkar
 back = geri gelen ışıma ~ yeryüzünü yeniden ısıtır
 out = uzaya giden ışıma ~ enerjiyi uzaklaştırır
tr-bisiklet = ca-bike | Bisikletteki basit makineler
 whe = tekerlek ~ yerde döner
 bra = fren kolu ~ bir kaldıraçtır, elle sıkılır
 sea = sele ~ boyuna göre ayarlanır
 cha = zincir ~ hareketi arka tekere taşır
 rea = arka dişli ~ küçük dişlidir
 fro = ön dişli ~ pedalların çevirdiği büyük dişlidir
tr-lift = ca-lift | Araba tamircisindeki hidrolik lift
 fl = sıvı ~ basıncı her noktaya aynı iletir
 sp = küçük piston ~ az kuvvetle itilir
 fo = küçük kuvvet ~ uygulanan kuvvettir
 bp = büyük piston ~ daha büyük kuvvet oluşur
 car = araba ~ yavaşça yükselir
tr-santral = za-power | Termik santralden prize
 coal = kömür ~ kimyasal enerji taşır
 boil = kazan ~ suyu buhara çevirir
 turb = türbin ~ buharın itmesiyle döner
 gen = jeneratör ~ hareketi elektriğe çevirir
 pyl = yüksek gerilim hattı ~ elektriği uzaklara taşır
 tow = soğutma kulesi ~ suyu soğutur
tr-baraj = nz-hydro | Hidroelektrik santral
 lake = baraj gölü ~ potansiyel enerji depolar
 dam = baraj duvarı ~ suyu tutar
 pen = cebri boru ~ suyu türbine indirir
 tur = türbin ~ suyun itmesiyle döner
 gen = jeneratör ~ hareketi elektriğe çevirir
 riv = nehir ~ suyu aşağı götürür
tr-rtes = ie-turbine | Rüzgâr türbininin içi
 blade = kanatlar ~ rüzgârın kinetik enerjisini yakalar
 hub = göbek ~ kanatları birleştirir
 gear = dişli kutusu ~ yavaş dönüşü hızlandırır
 shaft = mil ~ dönmeyi aktarır
 gen = jeneratör ~ hareketi elektriğe çevirir
 tow = kule ~ kanatları yüksekte tutar
 cab = kablo ~ elektriği şebekeye götürür
tr-dinamo = sg-spring | Dinamometre
 spr = yay ~ kuvvetle orantılı uzar
 ptr = gösterge ~ değeri işaret eder
 sca = ölçek ~ newton cinsindendir
 hook = kanca ~ cisim buraya asılır
 load = asılan cisim ~ ağırlığıyla yayı çeker
tr-kompost = in-compost | Kompost kutusunun içi
 cov = üst örtü ~ nemi tutar
 kit = mutfak artıkları ~ nemli ve besince zengindir
 dry = kuru yapraklar ~ havanın girmesini sağlar
 wor = solucanlar ~ artıkları parçalar
 com = hazır kompost ~ koyu renkli doğal gübredir
tr-aritma = ca-treat | Barajdan musluğa su
 int = su alma ~ barajdan suyu çeker
 coa = yumaklaştırma ~ küçük kirleri topaklar
 set = çöktürme ~ topaklar dibe iner
 fil = süzme ~ su kum tabakasından geçer
 dis = dezenfeksiyon ~ mikropları öldürür
 tap = musluk ~ içilebilir su gelir
tr-deprem = ph-lindol | Depremin kesiti
 fault = fay ~ kayaçların kaydığı kırıktır
 foc = odak (iç merkez) ~ kırılmanın başladığı noktadır
 epi = merkez üssü ~ odağın tam üstündeki yüzey noktasıdır
 wave = deprem dalgaları ~ enerjiyi her yöne taşır
 house = bina ~ sarsıntıdan etkilenir
tr-yaprak = leaf | Yaprağın kesiti
 cut = kütikula ~ su kaybını azaltan mumsu tabakadır
 up = üst epidermis ~ ışığı geçirir
 pal = palizat parankiması ~ kloroplastı en çok olan dokudur
 sp = sünger parankiması ~ gazlar boşluklarında dolaşır
 vein = iletim demeti ~ suyu getirir, besini götürür
 gu = bekçi hücreler ~ gözeneği açıp kapatır
 st = stoma ~ karbondioksit buradan girer
tr-govde = in-dicot | Genç bir gövdenin kesiti
 epi = epidermis ~ gövdeyi örter
 cor = korteks ~ dış bölümü doldurur
 pith = öz ~ ortadadır
 phl = floem ~ organik besini taşır
 cam = kambiyum ~ bölünerek enine kalınlaştırır
 xyl = ksilem ~ su ve mineral taşır
tr-mitoz = ca-mitosis | Mitozun dört evresi
 pro = profaz ~ kromozomlar kısalıp kalınlaşır
 met = metafaz ~ kromozomlar ortada dizilir
 ana = anafaz ~ kardeş kromatitler kutuplara çekilir
 tel = telofaz ~ iki yeni çekirdek oluşur
tr-mitoklor = ca-energy | Mitokondri ve kloroplast
 mout = mitokondrinin dış zarı ~ düzdür
 min = mitokondrinin iç zarı (krista) ~ ETS burada çalışır
 mat = matriks ~ Krebs döngüsü burada olur
 cout = kloroplastın zarları ~ çift katlıdır
 str = stroma ~ Calvin döngüsü burada olur
 gra = tilakoit (granum) ~ ışığa bağlı tepkimeler burada olur
tr-antikor = in-antib | Antikor ve antijen
 hvy = ağır zincir ~ uzun olandır, iki tanedir
 lgt = hafif zincir ~ kısa olandır, iki tanedir
 bind = bağlanma bölgesi ~ tek bir antijene uyar
 ss = disülfit bağı ~ zincirleri birbirine tutturur
 ag = antijen ~ mikrobun üzerindeki yabancı moleküldür
tr-young = in-ydse | Çift yarıkta girişim
 src = ışık kaynağı ~ iki yarığı birlikte aydınlatır
 two = çift yarık ~ iki yeni kaynak gibi davranır
 wav = üst üste binen dalgalar ~ güçlenir ya da söner
 scr = perde ~ saçakları gösterir
 br = aydınlık saçak ~ yol farkı dalga boyunun tam katıdır
 dk = karanlık saçak ~ yol farkı yarım dalga boyu fazladır
tr-motor = sg-motor | Doğru akım motoru
 n = N kutbu ~ kırmızı mıknatıs ucudur
 s = S kutbu ~ mavi mıknatıs ucudur
 coil = bobin ~ manyetik alanda döner
 com = komütatör ~ her yarım turda akımı ters çevirir
 br = fırçalar ~ akımı komütatöre iletir
 bat = pil ~ gerilim sağlar
tr-trafo = sg-trans | Şarj aletindeki transformatör
 core = demir çekirdek ~ manyetik akıyı taşır
 pri = birincil sarım ~ şebekeye bağlıdır, sarımı çoktur
 sec = ikincil sarım ~ cihaza bağlıdır, sarımı azdır
 in = giriş ~ prizden gelir
 load = cihaz ~ düşük gerilimle çalışır
tr-elektromiknatis = in-emag | Elektromıknatıs
 nail = demir çivi ~ çekirdektir, alanı güçlendirir
 coil = bobin ~ yalıtkanlı telin sarımıdır
 clip = ataçlar ~ akım geçtiği sürece tutunur
 bat = pil ~ akımı sağlar
 sw = anahtar ~ mıknatıslığı açar, kapatır
tr-galvanik = ca-galv | Çinko–bakır pili
 zns = ZnSO₄ çözeltisi ~ Zn²⁺ derişimi artar
 cus = CuSO₄ çözeltisi ~ Cu²⁺ derişimi azalır
 an = çinko elektrot ~ anottur, yükseltgenir ve aşınır
 cat = bakır elektrot ~ katottur, kütlesi artar
 sb = tuz köprüsü ~ yük denkliğini iyonlarla sağlar
 wir = dış tel ~ elektronlar anottan katoda buradan gider
tr-kaplama = sg-cellz | Kaşığı bakırla kaplama
 sol = bakır(II) sülfat çözeltisi ~ elektrolittir
 an = bakır anot ~ yavaş yavaş aşınır
 cat = kaşık, katot ~ bakırla kaplanır
 bat = üreteç ~ istemsiz tepkimeyi yürütür
 ion = Cu²⁺ iyonları ~ katoda doğru gider
tr-rutherford = nz-foil | Rutherford’un altın levha deneyi
 src = radyoaktif kaynak ~ alfa taneciği yayar
 foil = altın levha ~ çok incedir
 st = düz geçenler ~ atomun çoğunun boşluk olduğunu gösterir
 small = az sapanlar ~ çekirdeğin yakınından geçmiştir
 back = geri dönenler ~ çekirdeğe neredeyse tam çarpmıştır
 scr = floresan perde ~ tanecik çarpınca parlar
tr-petrol = sg-frac | Rafineride ham petrolün ayrılması
 gas = petrol gazı ~ kulenin en üstünden çıkar
 pet = benzin ~ kaynama noktası düşüktür
 ker = kerosen ~ uçak yakıtıdır
 die = motorin ~ orta katlarda yoğuşur
 lub = madeni yağ ~ uzun molekülleri vardır
 bit = bitüm (asfalt) ~ dipte kalır, yolda kullanılır
 cru = sıcak ham petrol ~ alttan kuleye girer
tr-dalga = wave | Enine bir dalga
 cr = dalga tepesi ~ en yüksek noktadır
 tr = dalga çukuru ~ en alçak noktadır
 am = genlik ~ dengeden en büyük uzaklıktır
 wl = dalga boyu ~ art arda iki tepe arasıdır
tr-orman = de-wald | Ormanın katları
 bod = orman toprağı ~ solucanlar ve kökler buradadır
 moos = yosun katı ~ nemi tutan alçak bir halıdır
 kraut = otsu bitkiler ~ eğrelti ve çiçekler buradadır
 strauch = çalı katı ~ fındık ve böğürtlen yetişir
 baum = ağaç katı ~ kayın ve göknar yükselir
tr-termometre = de-wetter | Okulun hava gözlem köşesi
 fahne = rüzgâr gülü ~ rüzgârın yönünü gösterir
 wsack = rüzgâr tulumu ~ sert rüzgârda dümdüz olur
 therm = termometre ~ gölgede hava sıcaklığını ölçer
 regen = yağış ölçer ~ yağan yağmuru toplar
tr-mutfak = id-dapur | Mutfakta ısının üç yolu
 api = ocak alevi ~ ısı kaynağıdır
 pan = taban ~ ısıyı iletimle içeri geçirir
 air = dönen su ~ konveksiyonla ısı taşır
 gag = kulp ~ tahta ya da plastiktir, ısıyı kötü iletir
 rad = ışıma ~ dokunmadan ellerine ulaşır
tr-kasirga = in-breeze | Yazın Ege kıyısında gündüz meltemi
 land = kara ~ çabuk ısınır
 sea = deniz ~ yavaş ısınır
 up = ısınan hava ~ yoğunluğu azalıp yükselir
 bre = deniz meltemi ~ denizden karaya eser
 top = dönen hava ~ yukarıda denize doğru gider
tr-pn = in-pn | İleri yönde p-n eklemi (diyot)
 p = p tipi yarı iletken ~ çoğunluk taşıyıcısı deliktir
 n = n tipi yarı iletken ~ çoğunluk taşıyıcısı elektrondur
 dep = yüksüz bölge ~ ileri gerilimde daralır
 bat = üreteç ~ artı ucu p tarafına bağlıdır
 res = direnç ~ akımı sınırlar
tr-kese = in-ovule | Tohum taslağındaki embriyo kesesi
 egg = yumurta hücresi ~ döllenince zigot (2n) olur
 cen = merkez hücre ~ iki polar çekirdek taşır, endosperm (3n) olur
 syn = sinerjit hücreler ~ polen tüpünü yönlendirir
 anti = antipot hücreler ~ karşı uçtaki üç hücredir
 tube = polen tüpü ~ iki sperm çekirdeği getirir
tr-biyogaz = in-biogas | Çiftlikte biyogaz tesisi
 mix = karıştırma havuzu ~ gübre suyla karıştırılır
 tank = fermantör ~ bakteriler oksijensiz ortamda çalışır
 dome = gaz deposu ~ metan burada birikir
 gas = gaz borusu ~ ocağa yakıt götürür
 out = çıkış havuzu ~ kalan bulamaç gübre olur
tr-akvaryum = de-teich | Göl kıyısından açığa
 ufer = kıyı ~ nemli topraktır, söğüt yetişir
 rohr = sazlık ~ kuş yuvalarını gizler
 seero = nilüferler ~ yaprakları suda yüzer
 tauch = su altı bitkileri ~ yavru balıklara sığınak olur
 frei = açık su ~ balıklar burada yüzer
 schl = dip çamuru ~ ayrıştırıcılar burada çalışır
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
SKY, SEA, BR, STEEL, GLASS, NIGHT = "#eaf4fb", "#7fb8e6", "#8b6a45", "#a8b4bd", "#e8f3f8", "#26324d"
RD, BL, GN = "#d1495b", "#2f7fc0", "#2f8f57"
# ---- 3. sınıf: fairy chimneys of Cappadocia
PIC["tr-peribacasi"] = ("Peribacası (Nevşehir)", R(0, 0, 360, 240, SKY, 0), [
 ("ruz", "rüzgâr", "taşıdığı kumla yüzeyi aşındırır", P("M14,40H72M20,58H86M12,76H64", "none", 4, "#8fa9bd"), 52, 20),
 ("yag", "yağmur suyu", "yumuşak kayayı oyar, sürükler", P("M276,20l-8,20M302,14l-8,20M328,22l-8,20M290,48l-8,20M316,46l-8,20", "none", 4.6, BL), 302, 92),
 ("sap", "sert kaya şapka", "zor aşınır, altını korur", P("M136,56Q180,18 224,56L212,74H148Z", "#6d5a4a"), 180, 32),
 ("tuf", "yumuşak tüf gövde", "volkan külünden oluşmuştur, kolay aşınır", P("M156,74H204Q214,140 236,206H124Q146,140 156,74Z", "#e6cfa6") + P("M150,120H210M142,150H218M134,180H226", "none", 2, "#c9a978"), 180, 142),
 ("dok", "dökülen kum ve çakıl", "aşınan kayadan kopan parçalardır", P("M60,206Q90,190 124,206ZM236,206Q276,188 308,206Z", "#cdb183"), 84, 184),
 ("zem", "vadi tabanı", "taşınan parçalar burada birikir", P("M0,206H360V240H0Z", "#b9cf8a"), 180, 224)])
# ---- 4. sınıf: turtle nest and light pollution
PIC["tr-caretta"] = ("Gece Caretta caretta kumsalı", R(0, 0, 360, 240, NIGHT, 0) + P("M0,104H360V240H0Z", "#cdb78f", 0), [
 ("den", "deniz", "üstünde Ay ışığı parlar, yavrular bu parlaklığa yönelir", P("M0,104H150Q120,170 60,240H0Z", "#31588a", 2.4) + P("M20,130h50M14,154h46M10,180h36", "none", 3, "#dfe9f5"), 56, 208),
 ("ay", "Ay", "ışığını Güneş’ten alır, yansıtır", E(54, 40, 18, 18, "#f5efcf"), 104, 40),
 ("lam", "sokak lambası", "yanlış yöne ışık verip yavruları şaşırtır", P("M310,122V44H276", "none", 5, "#8d979e") + P("M262,44H290L298,60H254Z", "#f0b429") + P("M254,62L226,118H318L298,62Z", "#fbe9a6", 0), 274, 26),
 ("yuv", "yuva", "yumurtalar kumun içinde sıcak kalır", P("M206,196Q240,168 274,196Q240,222 206,196Z", "#a58a5b") + "".join(E(x, y, 6, 6, "#fff", 1.4) for x, y in ((228, 194), (241, 188), (254, 195), (241, 201))), 306, 208),
 ("yav", "yavru kaplumbağalar", "denize ulaşmaya çalışır", "".join("<g transform='translate(%d %d)'>%s</g>" % (x, y, P("M-12,-6l-5,-5M-12,6l-5,5M8,-7l6,-5M8,7l6,5", "none", 3, "#3f5a3a") + E(0, 0, 12, 8, "#6f8f58", 1.8) + E(-14, 0, 4, 4, "#3f5a3a", 1)) for x, y in ((186, 152), (142, 176), (184, 188))), 158, 138)])
# ---- 8. sınıf: a bağlama
PIC["tr-baglama"] = ("Bağlama", R(0, 0, 360, 240, "#fbf3e2", 0), [
 ("tek", "tekne", "içi oyuktur, sesi güçlendirir", P("M20,136Q22,84 78,86Q132,92 152,126V146Q132,180 78,186Q22,188 20,136Z", "#a5622f") + E(76, 136, 8, 8, "#5b3517"), 74, 206),
 ("sap", "sap", "perdeleri taşır", P("M150,126H318V146H150Z", "#7f4722"), 236, 176),
 ("per", "perdeler", "telin titreşen boyunu kısaltır, ses incelir", P("M176,124V148M196,124V148M214,124V148M232,124V148M250,124V148M268,124V148M284,124V148", "none", 3.4, "#f4e2b8") + HIT(230, 136, 64, 14), 226, 104),
 ("tel", "teller", "vurulunca titreşir", P("M46,131H326M46,136H326M46,141H326", "none", 1.8, "#e9eef1") + HIT(112, 136, 26, 8), 112, 164),
 ("bur", "burgular", "teli gerer, gerginlik artınca ses incelir", P("M318,126L348,118V154L318,146Z", "#7f4722") + P("M328,122V104M340,118V100M328,150V168M340,154V172", "none", 6, "#d9a055"), 322, 86),
 ("miz", "tezene (mızrap)", "tele vurmaya yarar; hızlı vurunca ses şiddetlenir", P("M96,100l22,-34l12,8l-20,36Z", RD), 180, 60)])
# ---- 7. sınıf: electroscope
PIC["tr-elektroskop"] = ("Yüklü bir elektroskop", R(0, 0, 360, 240, "#f6f3ea", 0), [
 ("top", "topuz", "metaldir, yük buradan verilir", E(180, 40, 20, 20, "#c9ced2"), 230, 30),
 ("tip", "yalıtkan tıpa", "yükün cam kaba geçmesini önler", P("M156,84H204L198,104H162Z", "#b07a45"), 108, 92),
 ("cub", "metal çubuk", "yükü yapraklara iletir", P("M180,60V146", "none", 7, "#8d979e"), 226, 70),
 ("yap", "yapraklar", "aynı cins yüklendiği için açılır", P("M180,146L142,200M180,146L218,200", "none", 7, "#d9a01f"), 180, 216),
 ("kap", "cam kap", "yaprakları hava akımından korur", P("M150,104Q92,120 92,170Q92,222 140,228H220Q268,222 268,170Q268,120 210,104", "none", 4, "#5aa0d6") + HIT(102, 180, 12, 34) + HIT(258, 180, 12, 34), 310, 180),
 ("yuk", "eksi yükler", "topuzdan yapraklara kadar dağılır", "".join(P("M%d,%dh10" % (x, y), "none", 4, BL) for x, y in ((166, 34), (184, 34), (175, 46), (138, 172), (150, 186), (210, 172), (200, 186))) + HIT(150, 180, 12, 14), 62, 150)])
# ---- 6 / 11. sınıf: a prism
_c = ["#d1303a", "#ea7a1f", "#f0c51f", "#3f9a4c", "#2f7fc0", "#6b46b0"]
PIC["tr-prizma"] = ("Beyaz ışık prizmada", R(0, 0, 360, 240, "#20283c", 0), [
 ("bey", "beyaz ışık", "bütün renklerin karışımıdır", P("M10,170L140,122", "none", 7, "#ffffff"), 62, 118),
 ("pri", "cam prizma", "her rengi farklı miktarda kırar", P("M180,42L252,190H108Z", "#9fc4dd88", 3, "#dfeefa") + "".join(P("M140,122L%d,%d" % (212 + i * 2, 110 + i * 5), "none", 2.4, c) for i, c in enumerate(_c)), 180, 212),
 ("kir", "kırmızı", "en az kırılan renktir", P("M212,110L344,116", "none", 7, _c[0]), 316, 92),
 ("ara", "ara renkler", "turuncu, sarı, yeşil ve mavidir", "".join(P("M%d,%dL344,%d" % (212 + i * 2, 110 + i * 5, 116 + i * 18), "none", 7, _c[i]) for i in range(1, 5)), 290, 148),
 ("mor", "mor", "en çok kırılan renktir", P("M222,135L344,206", "none", 7, _c[5]), 312, 222)])
# ---- 8 / 12. sınıf: a piece of DNA
_nt = lambda y, a, b, ca, cb: R(112, y, 66, 20, ca, 2, 4) + R(182, y, 66, 20, cb, 2, 4) + "<text x='145' y='%d' text-anchor='middle' font-size='15' font-weight='800' fill='#fff'>%s</text><text x='215' y='%d' text-anchor='middle' font-size='15' font-weight='800' fill='#fff'>%s</text>" % (y + 15, a, y + 15, b)
PIC["tr-dna"] = ("Açılmış DNA parçası", R(0, 0, 360, 240, "#f6f8fb", 0), [
 ("fos", "fosfat", "nükleotitleri birbirine bağlar", "".join(E(x, y, 11, 11, "#f0b429") for x in (76, 284) for y in (28, 84, 140, 196)), 34, 56),
 ("sek", "deoksiriboz", "beş karbonlu bir şekerdir", "".join(P("M%d,%dl16,-12l16,12l-6,18h-20Z" % (x, y), "#8fc7a5") for x in (74, 254) for y in (56, 112, 168)), 306, 56),
 ("at", "adenin–timin çifti", "iki hidrojen bağıyla tutunur", _nt(54, "A", "T", RD, BL) + P("M178,60h4M178,68h4", "none", 2), 180, 34),
 ("gc", "guanin–sitozin çifti", "üç hidrojen bağıyla tutunur, daha sağlamdır", _nt(110, "G", "C", GN, "#7c5cc4") + P("M178,114h4M178,120h4M178,126h4", "none", 2), 180, 92),
 ("ta", "timin–adenin çifti", "karşılıklı eşleşme kuralı burada da geçerlidir", _nt(166, "T", "A", BL, RD) + P("M178,172h4M178,180h4", "none", 2), 180, 148),
 ("isk", "şeker-fosfat omurgası", "zincirin dış iskeletidir", P("M60,16V216M300,16V216", "none", 4, "#8d979e"), 180, 222)])
# ---- 7. sınıf: a rocket with a satellite
PIC["tr-roket"] = ("Uydu taşıyan roket", R(0, 0, 360, 240, NIGHT, 0) + "".join(E(x, y, 1.6, 1.6, "#fff", 0) for x, y in ((30, 30), (80, 70), (300, 40), (330, 110), (40, 150), (310, 180))), [
 ("kon", "koruyucu burun", "havada uyduyu korur, uzayda atılır", P("M156,66Q160,24 180,10Q200,24 204,66Z", "#dfe4e8"), 246, 26),
 ("uyd", "uydu", "yörüngeye bırakılan yüktür", R(168, 42, 24, 20, "#f0b429") + P("M160,52h8M192,52h8", "none", 4, BL), 116, 48),
 ("ust", "üst kademe", "uyduyu yörünge hızına çıkarır", R(156, 68, 48, 44, "#c9ced2"), 246, 90),
 ("alt", "birinci kademe", "en çok yakıt burada; bitince ayrılır", R(156, 114, 48, 72, "#e9edf0") + P("M156,166L138,190H156ZM204,166L222,190H204Z", RD), 100, 142),
 ("mot", "motor lülesi", "sıcak gazı aşağı püskürtür", P("M168,188H192L200,204H160Z", "#5b666e"), 246, 198),
 ("gaz", "püsküren gaz", "aşağı itilir, roketi yukarı iter", P("M162,206Q180,250 198,206Z", "#ffb72b", 2, "#e0801a") + HIT(180, 218, 18, 12), 122, 222)])
# ---- 5. sınıf: Karagöz shadow play
PIC["tr-karagoz"] = ("Karagöz perdesinin arkası", R(0, 0, 360, 240, "#efe2c8", 0), [
 ("isk", "ışık kaynağı", "perdenin arkasındadır, eskiden kandildi", E(44, 126, 12, 18, "#ffb72b", 2, "#e0801a") + P("M30,146H58L52,164H36Z", "#8b6a45"), 44, 190),
 ("isn", "ışınlar", "her yöne doğrusal gider", P("M58,122L148,74M58,128L148,130M58,134L148,180", "none", 3, "#e6a319"), 98, 66),
 ("tas", "tasvir (deri kukla)", "yarı saydam deridir, renkli gölge verir", E(182, 90, 13, 13, "#d98a4a") + P("M168,80Q182,58 200,78Z", RD) + P("M168,104H196L202,152H162Z", GN) + P("M170,152V178M194,152V178", "none", 6, BL), 182, 200),
 ("cub", "sopa", "kuklayı oynatmaya yarar", P("M182,124L122,216", "none", 5, "#5a4632"), 108, 222),
 ("per", "beyaz perde", "ışığın bir kısmını geçirir", R(246, 26, 14, 186, "#ffffff"), 250, 226),
 ("sey", "seyirci", "gölgeyi perdenin öteki yanından görür", E(322, 116, 15, 15, "#e6b98f") + P("M298,176Q300,136 322,136Q344,136 346,176Z", "#7c5cc4"), 318, 196)])
# ---- 6 / 9. sınıf: solar water heater
PIC["tr-guneskolektor"] = ("Çatıdaki güneş enerjili su ısıtıcısı", R(0, 0, 360, 240, SKY, 0) + P("M20,230V170L180,96L340,170V230Z", "#f3e3cf") + P("M8,176L180,94L352,176", "none", 8, "#b5563a"), [
 ("gun", "Güneş", "enerjisini ışımayla gönderir", E(320, 34, 18, 18, "#ffb72b", 2, "#e0801a") + P("M292,44l-18,8M296,58l-14,14M308,64l-6,18", "none", 4, "#e0801a"), 270, 30),
 ("pan", "siyah yüzeyli panel", "koyu renk ışığı daha çok soğurur", P("M196,96L286,138L262,164L172,122Z", "#26324d") + P("M190,120L262,154M200,110L272,144", "none", 2, "#5aa0d6"), 268, 178),
 ("cam", "cam kapak", "ışığı geçirir, ısı kaybını azaltır", P("M196,90L290,134", "none", 5, "#8fc4e4") + HIT(236, 106, 34, 10), 250, 78),
 ("dep", "yalıtımlı depo", "sıcak su bulunduğu için ısı kaybını azaltır", R(92, 46, 84, 38, "#dfe4e8", 2.6, 16), 134, 66),
 ("sic", "ısınan suyun borusu", "yoğunluğu azalan su yukarı, depoya çıkar", P("M196,100Q190,56 176,58", "none", 7, RD), 232, 44),
 ("sog", "soğuk suyun borusu", "yoğun olan soğuk su aşağı, panele iner", P("M108,84Q112,150 172,126", "none", 7, BL), 78, 138)])
# ---- 10 / 8. sınıf: plates of Anatolia (schematic)
PIC["tr-levhalar"] = ("Anadolu’nun levha hareketi (şematik)", R(0, 0, 360, 240, "#dcebf5", 0), [
 ("avr", "Avrasya Levhası", "kuzeydedir", P("M0,0H360V78Q250,66 170,84T0,92Z", "#cfd8b8"), 96, 40),
 ("kaf", "Kuzey Anadolu Fayı", "yanal hareketli, sağ yönlü büyük fay", P("M0,92Q100,96 170,84T318,72", "none", 7, "#d1303a"), 236, 58),
 ("ana", "Anadolu Levhası", "batıya doğru kayar", P("M0,98Q100,100 170,90T312,80L236,164Q120,176 0,170Z", "#f1d9a7") + P("M178,130H96", "none", 8, "#b5563a") + P("M100,116L76,130L100,144Z", "#b5563a", 1.4, "#b5563a"), 214, 126),
 ("daf", "Doğu Anadolu Fayı", "Anadolu ile Arabistan levhalarını ayırır", P("M318,72L240,166", "none", 7, "#d98a1f"), 256, 184),
 ("ara", "Arabistan Levhası", "kuzeye doğru iter", P("M326,76L250,168L262,240H360V76Z", "#e6c3a3") + P("M322,206V150", "none", 8, "#b5563a") + P("M308,156L322,130L336,156Z", "#b5563a", 1.4, "#b5563a"), 292, 224),
 ("afr", "Afrika Levhası", "güneydedir, kuzeye doğru yaklaşır", P("M0,178Q120,184 238,172L250,240H0Z", "#c9b6d6"), 110, 212)])
# ---- 9. sınıf: çift çeper: mercury free barometer? wing (Bernoulli)
PIC["tr-kanat"] = ("Uçak kanadının kesiti", R(0, 0, 360, 240, SKY, 0), [
 ("ust", "üstteki hava akımı", "daha hızlıdır, basıncı düşüktür", P("M14,104Q90,40 180,46T346,100M14,82Q90,18 180,24T346,80", "none", 4, "#d98a1f"), 74, 32),
 ("kan", "kanat", "üst yüzeyi kavislidir", P("M74,128Q100,72 180,76Q260,84 308,134Q180,140 74,128Z", "#c9ced2"), 190, 112),
 ("alt", "alttaki hava akımı", "daha yavaştır, basıncı yüksektir", P("M14,146Q180,164 346,148M14,168Q180,182 346,168", "none", 4, BL), 80, 194),
 ("kal", "kaldırma kuvveti", "aşağıdan yukarıya doğrudur", P("M250,96V46", "none", 8, GN) + P("M236,52L250,26L264,52Z", GN, 1.4, GN), 306, 40),
 ("agi", "ağırlık", "Dünya’nın çekimidir", P("M150,140V200", "none", 8, "#7c5cc4") + P("M136,194L150,220L164,194Z", "#7c5cc4", 1.4, "#7c5cc4"), 206, 216)])
def _at(pic, **pos):
    t = PIC[pic]
    PIC[pic] = t[:2] + ([q[:4] + pos[q[0]] + tuple(q[6:]) if q[0] in pos else q for q in t[2]],) + tuple(t[3:])
_at("tr-ay", e=(176, 224), m2=(304, 216))
_at("tr-young", src=(52, 120))
_at("tr-aritma", fil=(208, 62), dis=(292, 34))
_at("tr-devre", sw=(306, 100))
_at("tr-kalp", lv=(296, 212))
_at("tr-galvanik", an=(62, 56), cat=(296, 56))
_at("tr-rutherford", scr=(286, 20))
_at("tr-dalga", cr=(38, 28), wl=(136, 14))
WEB = {
 "tr-bozkir": (["Buğday@grass; Kekik", "Tarla faresi@mouse; Çekirge; Tavşan@rabbit", "Kertenkele", "Tilki@fox; Şahin@hawk"], "Buğday>Tarlafaresi Buğday>Çekirge Kekik>Tavşan Kekik>Çekirge Çekirge>Kertenkele Tarlafaresi>Tilki Tarlafaresi>Şahin Tavşan>Tilki Kertenkele>Şahin"),
 "tr-karadeniz": (["Kayın@tree; Fındık", "Sincap@squirrel; Karaca@deer; Tırtıl@caterpillar", "Baştankara@bird", "Atmaca@hawk; Kurt"], "Fındık>Sincap Kayın>Karaca Kayın>Tırtıl Tırtıl>Baştankara Baştankara>Atmaca Sincap>Atmaca Karaca>Kurt"),
 "tr-deniz": (["Fitoplankton@plankton; Deniz çayırı@kelp", "Zooplankton@shrimp; Deniz kestanesi", "Hamsi@fish; Çipura@fish", "Palamut@fish; Yunus"], "Fitoplankton>Zooplankton Denizçayırı>Denizkestanesi Zooplankton>Hamsi Denizkestanesi>Çipura Hamsi>Palamut Hamsi>Yunus Palamut>Yunus"),
}
import pics_sci
C = """heating | zaman → | sıcaklık | Buz durmadan ısıtılıyor. Topu buzun <b>eridiği</b> yere götür. ~ Erime boyunca sıcaklık 0 °C’ta kalır: ilk düz bölüm. | Buz durmadan ısıtılıyor. Topu suyun <b>kaynadığı</b> yere götür. ~ Kaynama boyunca sıcaklık 100 °C’ta kalır: ikinci düz bölüm. | Buz durmadan ısıtılıyor. Topu yalnız <b>sıvı su</b> bulunan yere götür. ~ İki düz bölümün arasında her şey sıvıdır ve sıcaklık artar.
cooling | zaman → | sıcaklık | Erimiş mum soğuyor. Topu mumun <b>donduğu</b> yere götür. ~ Donma sürerken sıcaklık neredeyse değişmez: düz bölüm. | Erimiş mum soğuyor. Topu <b>tamamen katı</b> olduğu yere götür. ~ Düz bölümden sonra mum katıdır, soğumayı sürdürür.
logistic | zaman → | birey sayısı | Topu popülasyonun <b>en hızlı arttığı</b> yere götür. ~ Eğri ortada en diktir: üreyen çok, besin hâlâ yeterli. | Topu <b>taşıma kapasitesine</b> ulaşılan yere götür. ~ Eğri düzleşir: doğan ve ölen sayısı neredeyse eşittir.
exo | tepkime ilerledikçe → | enerji | Topu <b>girenlerin</b> üzerine götür. ~ Girenler soldadır, başlangıçtadır. | Topu <b>aktivasyon enerjisinin</b> aşıldığı tepeye götür. ~ Girenlerden tepeye kadar olan çıkış aktivasyon enerjisidir. | Topu <b>ürünlerin</b> üzerine götür. ~ Ürünler girenlerden aşağıda: enerji açığa çıkmış, tepkime ekzotermik.
endo | tepkime ilerledikçe → | enerji | Topu <b>ürünlerin</b> üzerine götür. ~ Ürünler girenlerden yukarıda: tepkime endotermik. | Topu enerji engelinin <b>tepesine</b> götür. ~ Tepeye kadar olan çıkış aktivasyon enerjisidir.
enzyme | sıcaklık (°C) | enzim etkinliği | Topu bu insan enziminin <b>optimum sıcaklığına</b> götür. ~ Enzim, vücut sıcaklığına yakın en hızlı çalışır. | Topu enzimin <b>yapısının bozulduğu</b> yere götür. ~ Yüksek sıcaklıkta aktif bölgenin biçimi bozulur, substrat uymaz. | Topu enzimin <b>soğuk yüzünden</b> yavaşladığı yere götür. ~ Soğukta çarpışma azalır ama enzim bozulmaz.
lightrate | ışık şiddeti → | fotosentez hızı | Topu <b>ışığın</b> sınırladığı yere götür. ~ Burada ışık artınca hız da artar. | Topu <b>başka bir etkenin</b> sınırladığı yere götür. ~ Işığı artırmak artık işe yaramaz; CO₂ ya da sıcaklık yetersizdir.
predprey | zaman → | birey sayısı | Mavi av, kırmızı avcı. Mavi eğride topu <b>avın en çok</b> olduğu yere götür. ~ Kısa süre sonra kırmızı eğri de tepeye ulaşır. | Mavi av, kırmızı avcı. Mavi eğride topu <b>avın en az</b> olduğu yere götür. ~ Avcının besini azalmıştır, sayısı düşer.
equil | zaman → | derişim | Mavi giren, kırmızı ürün. Topu <b>dengeye</b> ulaşılmış bir yere götür. ~ İki eğri de yataydır: ileri ve geri tepkime hızları eşittir. | Mavi giren, kırmızı ürün. Topu ileri tepkimenin <b>en hızlı</b> olduğu yere götür. ~ Başta giren çoktur, eğri en diktir.
rate | zaman → | gaz hacmi | Topu tepkimenin <b>en hızlı</b> olduğu yere götür. ~ Başta eğri en diktir: giren madde çoktur. | Topu tepkimenin <b>bittiği</b> yere götür. ~ Eğri yatay: sınırlayıcı madde tükenmiştir.
terminal | zaman → | hız | Paraşütçü atlıyor. Topu ilk kez <b>limit hıza</b> ulaştığı yere götür. ~ Hava direnci ağırlığı dengeler, hız sabit kalır. | Paraşütçü atlıyor. Topu <b>paraşütün açıldığı</b> yere götür. ~ Hava direnci birden büyür, hız hızla düşer.
action | zaman (ms) | zar potansiyeli (mV) | Topu <b>dinlenme durumuna</b> götür (polarizasyon). ~ Zar potansiyeli yaklaşık −70 mV. | Topu sodyum iyonlarının <b>içeri girdiği</b> yere götür (depolarizasyon). ~ Sodyum kanalları açılır, potansiyel hızla yükselir. | Topu potasyum iyonlarının <b>dışarı çıktığı</b> yere götür (repolarizasyon). ~ Potasyum kanalları açılır, potansiyel düşer.
glucose | zaman → | kan şekeri | Bir kişi yemek yiyor. Topu <b>insülinin en çok gerektiği</b> yere götür. ~ Yemekten sonra kan şekeri tepeye çıkar, insülin onu düşürür. | Bir kişi yemek yiyor. Topu kan şekerinin <b>normale döndüğü</b> yere götür. ~ Negatif geri bildirim değeri eski düzeyine getirir.
keeling | yıl | havadaki CO₂ (ppm) | Topu CO₂’nin ilk kez yaklaşık <b>400 ppm</b> olduğu yere götür. ~ Mauna Loa’da bu değer 2014–2015 dolayında ölçüldü. | Topu CO₂’nin yaklaşık <b>350 ppm</b> olduğu yere götür. ~ 1980’lerin sonuydu. 1960’ta yaklaşık 317 ppm idi.
bind | kütle numarası → | bağlanma enerjisi / nükleon | Topu <b>en kararlı</b> çekirdeklere götür. ~ Tepe, demir dolayındadır. | Topu <b>füzyonla</b> enerji veren çekirdeklere götür. ~ Çok hafif çekirdekler birleşince eğrinin dik bölümünü çıkar. | Topu <b>fisyonla</b> enerji veren çekirdeklere götür. ~ Çok ağır çekirdek bölününce daha kararlı, orta büyüklükte çekirdekler oluşur.
titr | eklenen baz hacmi → | pH | HCl, NaOH ile titre ediliyor. Topu <b>eşdeğerlik noktasına</b> götür. ~ pH sıçramasının ortasıdır: H⁺ ve OH⁻ mol sayıları eşit. Kuvvetli asit–kuvvetli bazda pH 7. | HCl, NaOH ile titre ediliyor. Topu <b>hâlâ asit fazlası</b> bulunan yere götür. ~ Sıçramadan önce asit fazladır."""
CV = {}
for ln in C.split("\n"):
    n, x, y, *q = [z.strip() for z in ln.split(" | ")]; c = copy.deepcopy(pics_sci.CV[n]); c["x"], c["y"] = x, y
    if len(q) != len(c["c"]): raise SystemExit("cv " + n)
    for z, r in zip(q, c["c"]): r[0], r[3] = z.split(" ~ ")
    CV["tr-" + n] = c
