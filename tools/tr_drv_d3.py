# -*- coding: utf-8 -*-
"""Ehliyet sınavı 3. bölüm: ilk yardım temel bilgileri, ilk yardım uygulamaları, motor ve araç tekniği, sürücü belgesi-alkol-trafik adabı (drv.py tr ilk-yardim-motor-ve-trafik-adabi)."""
import drv
import tr_drv_q as Q
from sci_common import item
from tr_drv_d1 import ctx, pick3, dec, GEN
from tr_drv_d2 import wl
import tr_drv_d2 as D2

cap, dot = Q.cap, Q.dot


def U(*a, **k):
    return drv.U("tr", *a, **k)


SCENE = ["", "Şehirlerarası yolda bir kazaya ilk sen ulaştın.", "Bir kavşakta iki otomobil çarpıştı.", "Yol kenarında yaralı bir motosikletli var.",
         "Bir kazada yaralanan yolcuya yardım ediyorsun.", "Evde bir aile büyüğün rahatsızlandı.", "Bir dinlenme tesisinde biri yere yığıldı.",
         "Bir iş yerinde kaza oldu.", "Okul önünde bir çocuk yaralandı."]
WHO = ["", "Yeni ehliyet aldın.", "Ehliyetini on yıldır kullanıyorsun.", "Aday sürücüsün.", "Ailenin otomobilini kullanıyorsun.", "Şirket aracını kullanıyorsun.",
       "Uzun bir yolculuğa çıkacaksın.", "Arkadaşlarınla gezmeye gidiyorsun."]


# ================================================================ ilk yardım: temel bilgiler
A_QA = [
    ("İlk yardımın temel uygulamaları (KBK) hangi sırayla yapılır?", "Koruma, Bildirme, Kurtarma", ["Kurtarma, Koruma, Bildirme", "Bildirme, Kurtarma, Koruma", "Kurtarma, Bildirme, Koruma"],
     "Önce olay yeri ve kendin korunur, sonra 112 aranarak bildirilir, sonra hasta veya yaralıya müdahale edilir."),
    ("Türkiye'de acil yardım için hangi numara aranır?", "112", ["155", "110", "177"], "Ambulans, itfaiye, polis ve jandarma için tek numara 112'dir."),
    ("Olay yerinde ilk yapılacak iş nedir?", "Olay yerinin güvenliğini sağlamak", ["Yaralıyı hemen araçtan çıkarmak", "Fotoğraf çekmek", "Yaralıya su içirmek"],
     "İlk yardımcı önce kendi güvenliğini ve olay yerinin güvenliğini sağlar; yeni kazaların olmasını önler."),
    ("Bilinç kontrolü nasıl yapılır?", "Omuzlarına hafifçe dokunup “İyi misiniz?” diye seslenerek", ["Yüzüne su dökerek", "Tokat atarak", "Sertçe sarsarak"],
     "Hasta omuzlarından hafifçe tutulup seslenilir; sert sarsmak omurga yaralanmasını ağırlaştırabilir."),
    ("Solunum kontrolü ne kadar süre yapılır?", "En fazla 10 saniye “bak, dinle, hisset” ile", ["1 dakika", "5 dakika", "Hiç yapılmaz"],
     "Hava yolu açıldıktan sonra en fazla 10 saniye göğsün hareketine bakılır, nefes sesi dinlenir ve yanakta hissedilir."),
    ("Bilinci kapalı ama solunumu olan yaralıya hangi pozisyon verilir?", "Koma (derlenme) pozisyonu", ["Şok pozisyonu", "Yarı oturuş pozisyonu", "Yüzüstü düz pozisyon"],
     "Koma pozisyonu, kusmuk veya dilin hava yolunu tıkamasını önler."),
    ("Şok belirtileri gösteren bilinçli yaralıya hangi pozisyon verilir?", "Sırtüstü yatırılıp bacakları 30 cm kadar yükseltilir", ["Oturtulup başı geriye atılır", "Yüzüstü yatırılır", "Ayağa kaldırılıp yürütülür"],
     "Şok pozisyonunda kanın beyne ve kalbe gitmesi kolaylaşır."),
    ("Kazada yaralı motosikletlinin kaskı ne yapılmalıdır?", "Solunum sorunu yoksa çıkarılmaz", ["Hemen çıkarılır", "Kaskı sıkılaştırılır", "Kaskı çekerek yaralı oturtulur"],
     "Kask yanlış çıkarılırsa boyun ve omurga zarar görebilir; zorunlu değilse çıkarılmaz."),
    ("Rentek manevrası ne için kullanılır?", "Araç içindeki yaralıyı omurgasını koruyarak hızla çıkarmak için", ["Boğulan kişinin hava yolunu açmak için", "Kanamayı durdurmak için", "Kırığı tespit etmek için"],
     "Rentek manevrası, araçta yangın gibi tehlike varken yaralıyı baş-boyun-gövde eksenini bozmadan çıkarmak için yapılır."),
    ("Hava yolunu açmak için hangi yöntem kullanılır?", "Baş geri, çene yukarı pozisyonu", ["Başı öne eğmek", "Ağza su vermek", "Yaralıyı yüzüstü çevirmek"],
     "Bir el alna konup baş geriye itilir, diğer elin iki parmağıyla çene yukarı kaldırılır; dil hava yolundan çekilir."),
    ("İlk yardımcı yaralıya ne vermemelidir?", "Yiyecek, içecek ve ilaç", ["Güven veren sözler", "Battaniye", "Rahat bir pozisyon"],
     "İlk yardımcı ağızdan bir şey vermez; yaralının ameliyat gerekebilir veya boğulabilir."),
]
A_TF = [
    "İlk yardımın temel uygulamaları [koruma, bildirme, kurtarma|kurtarma, koruma, bildirme|bildirme, kurtarma, koruma|kurtarma, bildirme, koruma] sırasıyla yapılır",
    "Acil durumda aranacak tek numara [112|155|156|177] numarasıdır",
    "Solunum kontrolü en fazla [10|60|30|120] saniye yapılır",
    "Bilinci kapalı, solunumu olan yaralıya [koma|şok|yarı oturuş|yüzüstü] pozisyonu verilir",
    "Şok pozisyonunda bacaklar yaklaşık [30|5|80|100] cm yükseltilir",
    "Araçtaki yaralıyı omurgasını koruyarak çıkarmak için [Rentek manevrası|Heimlich manevrası|kalp masajı|turnike] uygulanır",
    ("Olay yerinde önce ilk yardımcının kendi güvenliği sağlanır", "Olay yerinde önce yaralı hemen taşınır, güvenlik sonra düşünülür"),
    ("Bilinç kontrolünde yaralı sertçe sarsılmaz", "Bilinç kontrolünde yaralı uyansın diye sertçe sarsılır"),
    ("İlk yardımcı yaralıya yiyecek, içecek ve ilaç vermez", "Yaralıya kendine gelsin diye su ve ağrı kesici verilir"),
    ("Motosikletli yaralının kaskı zorunlu değilse çıkarılmaz", "Motosikletli yaralının kaskı her zaman hemen çıkarılır"),
    ("Hava yolu baş geri, çene yukarı pozisyonuyla açılır", "Hava yolu başı öne eğerek açılır"),
    ("112 arandığında olayın yeri ve yaralı sayısı söylenir", "112 arandığında yalnızca “kaza var” deyip telefon kapatılır"),
    ("İlk yardım, sağlık ekipleri gelene kadar hayatı korumak için yapılır", "İlk yardım, sağlık ekibi gelmeden ilaçla tedavi yapmaktır"),
]

KBK = [("Kaza yerine gelince aracını güvenli bir yere çekip dörtlü flaşörü yaktın.", "Koruma"),
       ("Yansıtıcı üçgeni yaklaşan sürücülerin göreceği yere koydun.", "Koruma"),
       ("Kazadaki araçların kontağını kapattın.", "Koruma"),
       ("112'yi arayıp olay yerini ve yaralı sayısını bildirdin.", "Bildirme"),
       ("112'ye yaralıların durumunu ve tehlikeleri anlattın.", "Bildirme"),
       ("Bilinci kapalı yaralının hava yolunu açtın.", "Kurtarma"),
       ("Kanayan yaraya temiz bir bezle bastırdın.", "Kurtarma"),
       ("Solunumu olan bilinçsiz yaralıyı koma pozisyonuna getirdin.", "Kurtarma")]


def kbk(R, lv):
    sit, a = R.choice(KBK)
    w = [x for x in ["Koruma", "Bildirme", "Kurtarma", "Taşıma"] if x != a]
    return item("%s Bu, ilk yardımın temel uygulamalarından (KBK) hangisidir?" % sit, a, w,
                "Koruma: olay yerinin ve kişilerin güvenliği. Bildirme: 112'yi arayıp bilgi vermek. Kurtarma: hasta veya yaralıya ilk yardım uygulamak.")


POS = [("bilinci kapalı ama solunumu olan bir yaralı", "Koma (derlenme) pozisyonu"),
       ("soluk benizli, nabzı hızlı ve zayıf, bilinçli bir yaralı (şok belirtileri)", "Şok pozisyonu: sırtüstü, bacaklar yukarıda"),
       ("göğsünden yaralanmış ve nefes almakta zorlanan bilinçli bir yaralı", "Yarı oturuş pozisyonu"),
       ("omurga yaralanmasından şüphelenilen bir yaralı", "Kıpırdatmadan, baş-boyun-gövde ekseni korunarak sırtüstü düz"),
       ("karnından yaralanmış bilinçli bir yaralı", "Sırtüstü yatırıp dizleri bükmek"),
       ("bayılma hissi olan ama bilinci yerinde biri", "Sırtüstü yatırıp bacaklarını yükseltmek")]


def position(R, lv):
    sit, a = R.choice(POS)
    w = pick3(R, [x[1] for x in POS] + ["Ayağa kaldırıp yürütmek", "Yüzüstü yatırıp başını aşağı sarkıtmak"], a)
    return item("Karşında %s var. Hangi pozisyon uygundur?" % sit, a, w,
                "Bilinçsiz ve solunumu olana koma, şoktaki yaralıya şok, göğüs yaralanmasında yarı oturuş, omurga şüphesinde kıpırdatmadan düz pozisyon verilir.")


def pulse(R, lv):
    if R.random() < 0.5:
        s = R.choice([10, 15, 20, 30])
        c = R.choice(range(8, 41))
        bpm = c * 60 // s
        if 60 // s * s != 60:
            return None
        normal = 60 <= bpm <= 100
        a = "Dakikada %d; normal aralıkta" % bpm if normal else "Dakikada %d; normal aralığın dışında" % bpm
        w = ["Dakikada %d; %s" % (x, y) for x, y in [(c * 60 // s, "normal aralığın dışında" if normal else "normal aralıkta"), (c, "normal aralıkta"), (c * 2, "normal aralığın dışında"),
                                                        (bpm + 20, "normal aralıkta")] if "Dakikada %d; %s" % (x, y) != a]
        w = list(dict.fromkeys(w))[:3]
        if len(w) < 3:
            return None
        return item("Bilinçli bir yetişkinin bileğinden %d saniyede %d nabız saydın. Dakikadaki nabız kaçtır ve normal midir?" % (s, c), a, w,
                    "%d saniyedeki sayı × %d = %d. Yetişkinde dinlenme hâlindeki normal nabız dakikada 60–100'dür." % (s, 60 // s, bpm))
    s = R.choice([15, 20, 30])
    c = R.choice(range(2, 16))
    rpm = c * 60 // s
    normal = 12 <= rpm <= 20
    a = "Dakikada %d; normal aralıkta" % rpm if normal else "Dakikada %d; normal aralığın dışında" % rpm
    w = ["Dakikada %d; %s" % (x, y) for x, y in [(rpm, "normal aralığın dışında" if normal else "normal aralıkta"), (c, "normal aralıkta"), (rpm * 2, "normal aralığın dışında"),
                                                    (rpm + 6, "normal aralıkta")] if "Dakikada %d; %s" % (x, y) != a]
    w = list(dict.fromkeys(w))[:3]
    if len(w) < 3:
        return None
    return item("Bir yetişkinin göğsünün %d saniyede %d kez inip kalktığını saydın. Dakikadaki solunum sayısı kaçtır ve normal midir?" % (s, c), a, w,
                "%d × %d = %d. Yetişkinde normal solunum dakikada 12–20'dir." % (c, 60 // s, rpm))


CALL = [("Olay yerinin tam adresi ve yakınındaki belirgin yerler", True), ("Yaralı sayısı ve durumları", True), ("Olayın ne olduğu (kaza, yangın vb.)", True),
        ("Arayanın adı ve telefon numarası", True), ("Olay yerindeki tehlikeler (yangın, akaryakıt sızıntısı)", True),
        ("Kazaya karışan araçların fiyatı", False), ("Yaralıların hangi takımı tuttuğu", False), ("Kazanın kimin suçu olduğu tartışması", False)]


def call112(R, lv):
    good = [x[0] for x in CALL if x[1]]
    bad = [x[0] for x in CALL if not x[1]]
    if R.random() < 0.5:
        a = R.choice(bad)
        w = R.sample(good, 3)
        return item("112 arandığında aşağıdakilerden hangisini söylemek gerekmez?", a, w,
                    "112'ye olayın yeri, ne olduğu, yaralı sayısı ve durumu, tehlikeler ve arayanın bilgileri söylenir. Telefonu görevli kapatmadan kapatma.")
    a = R.choice(good)
    w = R.sample(bad, 3)
    return item("112 arandığında aşağıdakilerden hangisi mutlaka söylenmelidir?", a, w,
                "112'ye olayın yeri, ne olduğu, yaralı sayısı ve durumu, tehlikeler ve arayanın bilgileri söylenir.")


SAFE = [("Kaza yapan araçtan benzin sızıyor.", "Sigara içilmesine ve kıvılcıma izin vermemek, kontağı kapatmak"),
        ("Kaza virajda oldu ve gelen araçlar kazayı geç görüyor.", "Gelen sürücülerin göreceği yere yansıtıcı üçgen koymak"),
        ("Gece bir kaza yerine vardın.", "Aracını güvenli yere çekip dörtlü flaşör ve farlarla olay yerini aydınlatmak"),
        ("Yaralının yanında elektrik kablosu kopmuş.", "Elektrik kesilmeden yaralıya dokunmamak, 112'ye bildirmek"),
        ("Yaralı yanmakta olan bir aracın içinde.", "Rentek manevrasıyla yaralıyı hızla araçtan çıkarmak")]


def safety(R, lv):
    sit, a = R.choice(SAFE)
    w = pick3(R, [x[1] for x in SAFE] + ["Hemen yaralıya su içirmek", "Kaza yerinin fotoğraflarını çekmek", "Yaralıyı sertçe sarsıp uyandırmak"], a)
    return item("%s Ne yapmalısın?" % sit, a, w, "Önce olay yerinin ve kendinin güvenliği sağlanır; yeni bir kazanın veya yangının önüne geçilir.")


# ================================================================ ilk yardım uygulamaları
B_QA = [
    ("Yetişkinde temel yaşam desteğinde kalp masajı ve suni solunum oranı nedir?", "30 bası, 2 solunum", ["15 bası, 1 solunum", "5 bası, 5 solunum", "50 bası, 2 solunum"],
     "Yetişkinde 30 göğüs basısından sonra 2 suni solunum yapılır ve bu döngü sürdürülür."),
    ("Yetişkinde kalp masajı dakikada kaç bası hızında yapılır?", "100–120", ["40–60", "60–80", "150–180"],
     "Göğüs basıları dakikada 100–120 hızında, göğüs kemiğinin alt yarısına yapılır."),
    ("Yetişkinde göğüs kemiği ne kadar aşağı bastırılır?", "Yaklaşık 5 cm (6 cm'yi geçmeden)", ["1 cm", "10 cm", "15 cm"],
     "Etkili bası için göğüs yaklaşık 5 cm çöktürülür; her basıdan sonra göğsün geri gelmesi beklenir."),
    ("Bebeklerde kalp masajı nasıl yapılır?", "İki parmakla, yaklaşık 4 cm derinlikte", ["İki elle, 10 cm derinlikte", "Yumrukla", "Tek elin topuğuyla 8 cm"],
     "Bebeklerde göğüs kemiğinin alt yarısına iki parmakla yaklaşık 4 cm bası yapılır."),
    ("Dışarıdan görülen kanamada ilk yapılacak nedir?", "Temiz bir bezle yaranın üzerine doğrudan baskı yapmak", ["Hemen turnike uygulamak", "Yarayı suyla ovmak", "Yaraya toz bezi koymak"],
     "Kanamada önce yaraya doğrudan baskı yapılır. Turnike yalnızca kol veya bacağın koptuğu ya da kanamanın durmadığı durumlarda son çaredir."),
    ("Turnike uygulandıysa ne yapılmalıdır?", "Uygulama saati not edilip görünür yere yazılmalıdır", ["Her 5 dakikada bir gevşetilmelidir", "Üstü örtülüp unutulmalıdır", "Yaralı yürütülmelidir"],
     "Turnike uygulama saati sağlık ekibine bildirilir; turnike ilk yardımcı tarafından gevşetilmez."),
    ("Yanık bölgeye ne yapılır?", "En az 10–20 dakika çeşme suyu gibi serin su dökülür", ["Buz konur", "Diş macunu sürülür", "Kabarcıklar patlatılır"],
     "Yanık serin suyla soğutulur; buz, yağ, salça gibi şeyler sürülmez, kabarcıklar patlatılmaz."),
    ("Kırık şüphesi olan kol veya bacağa ne yapılır?", "Bir alt ve bir üst eklemi içine alacak şekilde tespit edilir", ["Düzeltmek için çekilir", "Masaj yapılır", "Yaralı yürütülür"],
     "Kırık bölge hareket ettirilmeden, bir alt ve bir üst eklemle birlikte sabitlenir."),
    ("Burun kanamasında ne yapılır?", "Baş öne eğilir, burun kanatlarına yaklaşık 5 dakika bastırılır", ["Baş geriye atılır", "Yaralı sırtüstü yatırılır", "Burna pamuk tıkanıp unutulur"],
     "Baş geriye atılırsa kan boğaza akar. Baş hafifçe öne eğilip burun kanatları sıkılır."),
    ("Hava yolu tam tıkanan ve öksüremeyen bilinçli yetişkine ne yapılır?", "Sırtına 5 vuruş ve karnına 5 bası (Heimlich manevrası)", ["Su içirilir", "Ağzına parmak sokulup körlemesine aranır", "Sırtüstü yatırılıp beklenir"],
     "Kişi öksüremiyorsa önce sırtına kürek kemikleri arasına 5 kez vurulur, sonra karın basısı (Heimlich) yapılır."),
    ("Kapalı garajda araç egzozundan zehirlenen kişiye ilk ne yapılır?", "Temiz havaya çıkarılır", ["Süt içirilir", "Uyutulur", "Garaj kapısı kapatılır"],
     "Karbonmonoksit zehirlenmesinde önce kişi temiz havaya çıkarılır; ilk yardımcı da kendini korur."),
]
B_TF = [
    "Yetişkinde kalp masajı ve suni solunum oranı [30:2|15:1|5:5|50:2] şeklindedir",
    "Yetişkinde göğüs basısı dakikada [100–120|40–60|60–80|150–180] hızında yapılır",
    "Yetişkinde göğüs yaklaşık [5|1|10|15] cm çöktürülür",
    "Bebekte kalp masajı [iki parmakla|iki elle|yumrukla|dirsekle] yapılır",
    "Yanık bölge en az [10–20|1–2|60–90|120] dakika serin suyla soğutulur",
    "Burun kanamasında baş [öne|geriye|sağa|sola] eğilir",
    "Kırık kol veya bacak bir alt ve bir üst [eklemle|kasla|parmakla|damarla] birlikte tespit edilir",
    ("Kanamada önce yaraya doğrudan baskı yapılır", "Kanamada her zaman önce turnike uygulanır"),
    ("Turnike uygulama saati not edilir", "Turnike ilk yardımcı tarafından her beş dakikada gevşetilir"),
    ("Yanık kabarcıkları patlatılmaz", "Yanık kabarcıkları iyileşsin diye patlatılır"),
    ("Yanığa buz veya diş macunu sürülmez", "Yanığa hemen buz konur ve diş macunu sürülür"),
    ("Karbonmonoksit zehirlenmesinde kişi temiz havaya çıkarılır", "Karbonmonoksit zehirlenmesinde kişiye süt içirmek yeterlidir"),
    ("Batan cisim yerinden çıkarılmadan sabitlenir", "Yaraya batan cisim hemen çekilip çıkarılır"),
]


def cpr_calc(R, lv):
    r = R.choice([100, 105, 110, 115, 120])
    if R.random() < 0.5:
        m = R.choice([1, 2, 3, 4, 5])
        a = r * m
        w = wl(R, [r, 30 * m, a // 2, a + 30, r * m * 2], a, lambda x: "%d" % x)
        if not w:
            return None
        return item("Dakikada %d hızında kalp masajı yapıyorsun. %d dakikada kaç bası yaparsın (soluk verme aralarını saymadan)?" % (r, m), str(a), w,
                    "%d bası/dakika × %d dakika = %d bası." % (r, m, a))
    t = 30 * 60 / r
    f = lambda x: "Yaklaşık %s saniye" % dec(x, 1).replace(",0", "")
    w = wl(R, [30 / r * 10, t * 2, t + 10, 60, t / 2], t, f)
    if not w:
        return None
    return item("Dakikada %d hızında 30 göğüs basısı yapmak yaklaşık kaç saniye sürer?" % r, f(t), w,
                "30 ÷ %d × 60 ≈ %s saniye." % (r, dec(t, 1).replace(",0", "")))


CPR_WHO = [("yetişkin", "Göğüs kemiğinin alt yarısına iki elle, yaklaşık 5 cm"),
           ("bebek", "Göğüs kemiğinin alt yarısına iki parmakla, yaklaşık 4 cm"),
           ("çocuk", "Göğüs kemiğinin alt yarısına tek elle, göğsün yaklaşık üçte biri kadar")]


def cpr_who(R, lv):
    who, a = R.choice(CPR_WHO)
    w = pick3(R, [x[1] for x in CPR_WHO] + ["Karnın ortasına yumrukla, yaklaşık 10 cm", "Sırtına iki elle, yaklaşık 2 cm"], a)
    return item("Solunumu olmayan bir %s için kalp masajı nasıl yapılır?" % who, a, w,
                "Yetişkinde iki elle yaklaşık 5 cm, çocukta tek elle göğsün üçte biri kadar, bebekte iki parmakla yaklaşık 4 cm bası yapılır.")


INJ = [("Kolundaki kesikten kan akıyor.", "Temiz bir bezle yaranın üzerine bastırmak"),
       ("Elinde yanık var ve deri kızarmış.", "Yanık bölgeyi 10–20 dakika serin suyla soğutmak"),
       ("Yanıkta su toplamış kabarcıklar var.", "Kabarcıkları patlatmadan temiz bir örtüyle kapatmak"),
       ("Bacağında kırık şüphesi var.", "Bacağı hareket ettirmeden bir alt ve bir üst eklemle birlikte tespit etmek"),
       ("Burnu kanıyor.", "Başını öne eğip burun kanatlarına bastırmak"),
       ("Bacağına bir metal parçası saplanmış.", "Cismi çıkarmadan çevresini destekleyip sabitlemek"),
       ("Gözüne toz kaçmış.", "Gözünü ovmadan bol temiz suyla yıkamak"),
       ("Kolu kopmuş ve kanama durmuyor.", "Turnike uygulayıp saatini not etmek"),
       ("Yemek yerken boğuluyor, öksüremiyor ve konuşamıyor.", "Sırtına 5 vuruş, sonra karnına 5 bası yapmak"),
       ("Kapalı garajda motoru çalışan aracın yanında bayılmış.", "Kendini koruyarak onu temiz havaya çıkarmak"),
       ("Bayılmak üzere, yüzü bembeyaz.", "Sırtüstü yatırıp bacaklarını yükseltmek")]


def injury(R, lv):
    sit, a = R.choice(INJ)
    w = pick3(R, [x[1] for x in INJ] + ["Su ve ağrı kesici vermek", "Başını geriye atmak", "Yaraya buz koymak"], a)
    who = R.choice(["Yaşlı bir adam", "Genç bir kadın", "On yaşında bir çocuk", "Bir iş arkadaşın", "Bir yolcu", "Komşun", "Bir turist"])
    return item("%s yardıma ihtiyaç duyuyor. %s Ne yapmalısın?" % (who, sit), a, w,
                "Kanamada doğrudan baskı, yanıkta serin su, kırıkta tespit, batan cisimde sabitleme, boğulmada sırt vuruşu ve karın basısı uygulanır.")


ORDER = ["Olay yerinin güvenliğini sağlamak", "Bilinci kontrol etmek", "112'yi aramak", "Hava yolunu açmak", "Solunumu kontrol etmek (10 saniye)",
         "30 göğüs basısı yapmak", "2 suni solunum yapmak"]


def order_q(R, lv):
    i = R.randrange(len(ORDER) - 1)
    a = ORDER[i + 1]
    w = pick3(R, [x for j, x in enumerate(ORDER) if j != i + 1 and j != i], a)
    return item("Yere yığılmış bir yetişkine temel yaşam desteği uyguluyorsun. “%s” adımından hemen sonra hangisi gelir?" % ORDER[i], a, w,
                "Sıra: " + " → ".join(ORDER) + ". Ardından 30 bası ve 2 solunum döngüsü sürdürülür.")


# ================================================================ motor ve araç tekniği
PARTS = [("Buji", "benzinli motorda yakıt-hava karışımını kıvılcımla ateşler"),
         ("Enjektör", "yakıtı silindire püskürtür"),
         ("Radyatör", "motoru soğutan suyun ısısını havaya verir"),
         ("Termostat", "motor soğutma suyunun ısısını ayarlar"),
         ("Akü", "elektrik enerjisini depolar ve marş için akım verir"),
         ("Alternatör (şarj dinamosu)", "motor çalışırken elektrik üretir ve aküyü şarj eder"),
         ("Marş motoru", "motorun ilk çalışmasını sağlar"),
         ("Debriyaj (kavrama)", "motorun gücünü vites kutusuna iletir veya keser"),
         ("Vites kutusu", "motorun gücünü yol koşullarına göre ayarlar"),
         ("Diferansiyel", "virajda iç ve dış tekerleklerin farklı hızlarda dönmesini sağlar"),
         ("Amortisör", "yoldan gelen sarsıntıları sönümler"),
         ("Yağ pompası", "motor yağını parçalara basınçla gönderir"),
         ("Hava filtresi", "motora giren havayı temizler"),
         ("Katalitik konvertör", "egzoz gazındaki zararlı maddeleri azaltır")]
LAMPS = [("Yağ basıncı ikaz lambası yandı.", "Motoru hemen durdurup yağı kontrol etmek"),
         ("Şarj (akü) ikaz lambası yanıyor.", "Şarj sisteminin, örneğin kayışın kontrol ettirilmesi"),
         ("Hararet göstergesi kırmızı bölgeye geldi.", "Aracı güvenli yerde durdurup motoru soğumaya bırakmak"),
         ("El freni çekili değilken fren ikaz lambası yanıyor.", "Fren hidroliğini ve sistemi kontrol ettirmek"),
         ("Motor arıza lambası yandı.", "Aracı en kısa sürede servise götürmek"),
         ("ABS ikaz lambası sürekli yanıyor.", "ABS sistemini kontrol ettirmek; normal frenler çalışsa da ABS devre dışı olabilir")]
SMOKE = [("Mavi", "motorun yağ yaktığını"), ("Siyah", "yakıtın tam yanmadığını (zengin karışımı)"), ("Beyaz ve yoğun (motor ısındıktan sonra)", "soğutma suyunun yandığını, örneğin conta arızasını")]
M_QA = [
    ("Dört zamanlı motorda zamanlar hangi sıradadır?", "Emme, sıkıştırma, ateşleme (iş), egzoz", ["Sıkıştırma, emme, egzoz, ateşleme", "Ateşleme, emme, egzoz, sıkıştırma", "Egzoz, ateşleme, sıkıştırma, emme"],
     "Dört zamanlı motor sırasıyla emme, sıkıştırma, ateşleme (iş) ve egzoz zamanlarını yapar."),
    ("Dizel motorda yakıt nasıl ateşlenir?", "Sıkıştırılan havanın sıcaklığıyla", ["Buji kıvılcımıyla", "Marş motoruyla", "Aküyle"],
     "Dizel motorda hava çok sıkıştırılıp ısınır; püskürtülen yakıt bu sıcaklıkla kendiliğinden yanar. Benzinli motorda ise buji kullanılır."),
    ("Motor yağı seviyesi ne zaman kontrol edilir?", "Araç düz zemindeyken, motor durduktan bir süre sonra", ["Motor yüksek devirde çalışırken", "Yokuşta dururken", "Seyir hâlindeyken"],
     "Doğru ölçüm için araç düz zeminde olmalı ve yağ karterde toplanmalıdır; seviye çubuktaki min ile max arasında olmalıdır."),
    ("Motor sıcakken radyatör kapağı neden açılmaz?", "Basınçlı sıcak su fışkırıp yakabilir", ["Kapak kırılır", "Yağ seviyesi düşer", "Akü boşalır"],
     "Sıcak sistem basınç altındadır; kapak açılırsa kaynar su ve buhar fışkırabilir."),
    ("Antifriz ne işe yarar?", "Soğutma suyunun donmasını ve kireçlenmeyi önler", ["Yakıtı artırır", "Yağı inceltir", "Lastikleri şişirir"],
     "Antifriz soğukta suyun donmasını önler; ayrıca paslanma ve kireçlenmeye karşı korur."),
    ("ABS ne sağlar?", "Ani frende tekerleklerin kilitlenmesini önler, direksiyon hâkimiyetini korur", ["Aracın daha hızlı gitmesini", "Yakıt tasarrufunu", "Motorun soğumasını"],
     "ABS sert frenlemede tekerleklerin kilitlenmesini önler; böylece fren yaparken direksiyon çevrilebilir."),
    ("Lastik basıncı ne zaman ölçülmelidir?", "Lastikler soğukken", ["Uzun yolculuktan hemen sonra", "Lastikler sıcakken", "Yalnızca yazın"],
     "Lastik ısındıkça basınç yükselir; doğru ölçüm soğuk lastikte yapılır."),
    ("Hususi otomobillerde araç muayenesi ne sıklıkla yapılır?", "İlk 3 yıldan sonra 2 yılda bir", ["Her yıl", "5 yılda bir", "Hiç yapılmaz"],
     "Yeni hususi otomobil 3 yaşında ilk muayeneye girer, sonra 2 yılda bir muayene edilir."),
    ("Lastikte diş derinliği en az ne kadar olmalıdır?", "1,6 mm (kış lastiğinde 4 mm)", ["0,5 mm", "8 mm", "Önemi yoktur"],
     "Diş derinliği yaz lastiklerinde en az 1,6 mm, kış lastiklerinde en az 4 mm olmalıdır."),
    ("Rot balans ayarı bozuksa ne olur?", "Direksiyon titrer ve lastikler düzensiz aşınır", ["Motor daha az yakar", "Frenler daha iyi tutar", "Akü daha çabuk şarj olur"],
     "Rot ayarı bozuksa araç bir yana çeker ve lastikler bir taraftan aşınır; balans bozuksa direksiyon titrer."),
]
M_TF = [
    "Dört zamanlı motorda ilk zaman [emme|egzoz|ateşleme|sıkıştırma] zamanıdır",
    "Benzinli motorda karışımı ateşleyen parçanın adı [buji|enjektör|termostat|amortisör]",
    "Virajda iç ve dış tekerleklerin farklı hızlarda dönmesini [diferansiyel|debriyaj|radyatör|akü] sağlar",
    "Motor çalışırken elektrik üreten parça [alternatördür|marş motorudur|bujidir|amortisördür]",
    "Egzozdan mavi duman çıkması motorun [yağ|su|hava|antifriz] yaktığını gösterir",
    "Hususi otomobil ilk muayeneye [3|1|5|10] yaşında girer",
    "Lastik basıncı lastikler [soğukken|sıcakken|ıslakken|dönerken] ölçülür",
    ("Yağ basıncı ikaz lambası yanarsa motor hemen durdurulmalıdır", "Yağ basıncı ikaz lambası yanarsa yola hızla devam edilmelidir"),
    ("Motor sıcakken radyatör kapağı açılmaz", "Motor sıcakken radyatör kapağı hemen açılıp su eklenir"),
    ("ABS fren sırasında direksiyon hâkimiyetini korumaya yardım eder", "ABS aracın fren mesafesini her zaman yarıya indirir"),
    ("Antifriz soğutma suyunun donmasını önler", "Antifriz motor yağının yerine kullanılır"),
    ("Dizel motorda yakıt sıkıştırılan havanın sıcaklığıyla tutuşur", "Dizel motorda yakıt buji kıvılcımıyla tutuşur"),
    ("Hava filtresi tıkanırsa yakıt tüketimi artar", "Hava filtresinin tıkanması yakıt tüketimini azaltır"),
]


def part(R, lv):
    p, f = R.choice(PARTS)
    if R.random() < 0.5:
        w = pick3(R, [x[0] for x in PARTS], p)
        return item("Hangi parça şu görevi yapar: %s?" % f, p, w, "%s %s." % (p, f))
    w = pick3(R, [cap(x[1]) for x in PARTS], cap(f))
    return item("%s ne işe yarar?" % p, cap(f), w, "%s %s." % (p, f))


def lamp(R, lv):
    sit, a = R.choice(LAMPS)
    w = pick3(R, [x[1] for x in LAMPS] + ["Lambayı görmezden gelip hızlanmak", "Radyoyu kapatmak"], a)
    return item("Seyir hâlinde gösterge panelinde: %s Ne yapmalısın?" % sit, a, w,
                "Kırmızı ikaz lambaları (yağ basıncı, hararet, fren) ciddi arızayı gösterir; araç güvenli bir yerde durdurulur.")


def smoke(R, lv):
    c, m = R.choice(SMOKE)
    if R.random() < 0.5:
        w = pick3(R, [x[1] for x in SMOKE] + ["lastik basıncının düşük olduğunu", "akünün dolu olduğunu"], m)
        return item("Egzozdan %s duman çıkıyor. Bu neyi gösterir?" % c.lower(), cap(m), [cap(x) for x in w], "%s duman %s gösterir." % (c, m))
    w = pick3(R, [x[0] for x in SMOKE] + ["Şeffaf, kokusuz", "Yeşil"], c)
    return item("Egzozdan hangi renkte duman çıkması %s gösterir?" % m, c, w, "%s duman %s gösterir." % (c, m))


def stroke(R, lv):
    st = ["Emme", "Sıkıştırma", "Ateşleme (iş)", "Egzoz"]
    i = R.randrange(4)
    a = st[(i + 1) % 4]
    w = [x for x in st if x != a]
    return item("Dört zamanlı motorda “%s” zamanından sonra hangi zaman gelir?" % st[i], a, w, "Sıra: emme → sıkıştırma → ateşleme (iş) → egzoz, sonra yeniden emme.")


def muayene(R, lv):
    y0 = R.choice(range(2015, 2026))
    if R.random() < 0.5:
        a = y0 + 3
        w = wl(R, [y0 + 1, y0 + 2, y0 + 5, y0 + 4], a, lambda x: str(x))
        if not w:
            return None
        return item("Hususi otomobilin ilk kez %d yılında trafiğe çıktı. İlk araç muayenesi hangi yılda yapılır?" % y0, str(a), w,
                    "Hususi otomobil 3 yaşında ilk muayeneye girer: %d + 3 = %d." % (y0, a))
    last = R.choice(range(2021, 2027))
    a = last + 2
    w = wl(R, [last + 1, last + 3, last + 5, last + 4], a, lambda x: str(x))
    if not w:
        return None
    return item("İlk muayenesini geçmiş hususi otomobilinin son muayenesi %d yılında yapıldı. Bir sonraki muayene hangi yılda yapılır?" % last, str(a), w,
                "İlk muayeneden sonra hususi otomobiller 2 yılda bir muayene edilir: %d + 2 = %d." % (last, a))


def oil(R, lv):
    per = R.choice([10000, 15000, 20000])
    last = R.choice(range(20000, 120001, 5000))
    now = last + R.choice(range(500, per, 500))
    a = last + per - now
    f = lambda x: "%s km" % "{:,}".format(x).replace(",", ".")
    w = wl(R, [now - last, per, a + 1000, abs(a - 1000), last + per], a, f)
    if not w:
        return None
    if not w:
        return None
    return item("Aracının yağı her %s km'de bir değiştiriliyor. Son değişim %s km'de yapıldı ve şimdi gösterge %s km. Kaç km sonra yağ değişmelidir?"
                % (f(per)[:-3], f(last)[:-3], f(now)[:-3]), f(a), w,
                "%s + %s = %s km'de değişim gerekir. %s − %s = %s." % (f(last)[:-3], f(per)[:-3], f(last + per)[:-3], f(last + per)[:-3], f(now)[:-3], f(a)))


CHECK = [("Motor yağı", "Haftalık veya uzun yoldan önce; araç düz zeminde, çubuk min–max arasında"),
         ("Lastik basıncı", "Ayda bir ve uzun yoldan önce; lastikler soğukken"),
         ("Soğutma suyu (antifriz)", "Motor soğukken, yedek depodaki seviyeye bakarak"),
         ("Fren hidroliği", "Depodaki seviye min ile max arasında mı diye bakarak"),
         ("Farlar ve stop lambaları", "Yola çıkmadan önce yanıp yanmadıklarına bakarak"),
         ("Silecek suyu", "Depoyu doldurarak, kışın donmayan sıvı kullanarak")]


def check(R, lv):
    k, v = R.choice(CHECK)
    w = pick3(R, [x[1] for x in CHECK], v)
    return item("“%s” kontrolü nasıl ve ne zaman yapılır?" % k, v, w, "%s: %s." % (k, v))


# ================================================================ sürücü belgesi, alkol ve trafik adabı
L_QA = [
    ("B sınıfı sürücü belgesi en erken kaç yaşında alınabilir?", "18", ["16", "17", "21"], "B sınıfı (otomobil) sürücü belgesi için en az 18 yaşında olmak gerekir."),
    ("B sınıfı sürücü belgesiyle hangi araçlar kullanılabilir?", "Otomobil ve azami yüklü ağırlığı 3.500 kg'ı geçmeyen kamyonet", ["Otobüs", "Çekici ve tır", "Yalnızca motosiklet"],
     "B sınıfı belge otomobil ve azami yüklü ağırlığı 3.500 kg'ı geçmeyen kamyoneti kapsar."),
    ("Sürücü adayı e-sınavında kaç soru sorulur ve kaç puan gerekir?", "50 soru, 70 puan", ["20 soru, 50 puan", "100 soru, 90 puan", "30 soru, 60 puan"],
     "E-sınav 50 sorudan oluşur, süresi 45 dakikadır ve 70 puan alan başarılı sayılır."),
    ("Aday sürücülük süresi ne kadardır?", "2 yıl", ["6 ay", "5 yıl", "10 yıl"], "İlk kez belge alan sürücüler 2 yıl aday sürücü sayılır."),
    ("Aday sürücü bu süre içinde kaç ceza puanı doldurursa belgesi iptal edilir?", "75", ["25", "100", "200"],
     "Aday sürücülük süresinde 75 ceza puanını dolduranların sürücü belgesi iptal edilir."),
    ("Bir yıl içinde kaç ceza puanı dolduran sürücünün belgesi geri alınır?", "100", ["50", "75", "150"],
     "Bir yıl içinde 100 ceza puanını dolduran sürücünün belgesi ilk seferinde 2 ay süreyle geri alınır ve eğitime gönderilir."),
    ("Hususi otomobil sürücüsü için alkol sınırı nedir?", "0,50 promil", ["0,00 promil", "1,00 promil", "0,80 promil"],
     "Hususi otomobil sürücüleri 0,50 promilin üstünde alkollü araç kullanamaz; diğer sürücüler için sınır 0,20 promildir."),
    ("Ticari araç ve yolcu taşıyan sürücüler için alkol sınırı nedir?", "0,20 promil", ["0,50 promil", "1,00 promil", "0,80 promil"],
     "Hususi otomobil dışındaki araçların sürücüleri için sınır 0,20 promildir."),
    ("Alkol sınırını ilk kez aşan sürücünün belgesi ne kadar süre geri alınır?", "6 ay", ["1 hafta", "2 yıl", "10 yıl"],
     "İlk seferde para cezası verilir ve belge 6 ay geri alınır. Beş yıl içinde ikinci seferde 2 yıl, üçüncüde 5 yıl geri alınır."),
    ("Sürüş sırasında cep telefonu nasıl kullanılabilir?", "Yalnızca eller serbest (kulaklık veya araç sistemi) ile", ["Elde tutarak mesaj yazarak", "Kulak ile omuz arasında tutarak", "Kırmızı ışıkta video izleyerek"],
     "Sürüş sırasında cep telefonunu elde tutarak kullanmak yasaktır; eller serbest düzenekle konuşulabilir."),
    ("Emniyet kemeri kimler için zorunludur?", "Araçtaki bütün yolcular ve sürücü için", ["Yalnızca sürücü için", "Yalnızca ön koltuktakiler için", "Yalnızca otoyolda"],
     "Emniyet kemeri ön ve arka koltuklardaki herkes için zorunludur."),
    ("Trafik adabı ne demektir?", "Trafikte başkalarına saygılı, sabırlı ve sorumlu davranmak", ["Yalnızca cezalardan kaçmak", "En hızlı gidenin haklı olması", "Kuralları yalnızca polis varken uygulamak"],
     "Trafik adabı; saygı, sabır, hoşgörü, empati ve sorumluluk gibi değerlerle trafikte uyumlu davranmaktır."),
    ("Zorunlu mali sorumluluk (trafik) sigortası ne işe yarar?", "Aracın başkalarına verdiği zararı karşılar", ["Kendi aracının bütün hasarını karşılar", "Yakıt masrafını karşılar", "Ceza puanını siler"],
     "Trafik sigortası zorunludur ve üçüncü kişilere verilen zararları karşılar. Kendi aracın için kasko isteğe bağlıdır."),
]
L_TF = [
    "B sınıfı sürücü belgesi için en az [18|16|17|21] yaşında olmak gerekir",
    "Aday sürücülük süresi [2|1|5|10] yıldır",
    "Aday sürücü [75|50|100|25] ceza puanını doldurursa belgesi iptal edilir",
    "Bir yıl içinde [100|50|75|30] ceza puanı dolduran sürücünün belgesi geri alınır",
    "Hususi otomobil sürücüsü için alkol sınırı [0,50|0,00|1,00|0,80] promildir",
    "Ticari araç sürücüsü için alkol sınırı [0,20|0,50|1,00|0,80] promildir",
    "Alkol sınırını ilk kez aşanın belgesi [6 ay|1 hafta|10 yıl|1 gün] geri alınır",
    "E-sınavda başarılı sayılmak için en az [70|50|90|35] puan gerekir",
    ("Sürüş sırasında telefon yalnızca eller serbest düzenekle kullanılabilir", "Sürüş sırasında telefonu elde tutarak mesaj yazmak serbesttir"),
    ("Emniyet kemeri arka koltuktakiler için de zorunludur", "Emniyet kemeri yalnızca ön koltuktakiler için zorunludur"),
    ("Trafik sigortası başkalarına verilen zararı karşılar", "Trafik sigortası yalnızca kendi aracının hasarını karşılar"),
    ("Yorgun sürücü güvenli bir yerde durup dinlenmelidir", "Yorgunluk kahve içerek her zaman tamamen geçer"),
    ("Gereksiz korna çalmak trafik adabına aykırıdır", "Korna, öndeki sürücüyü acele ettirmek için çalınmalıdır"),
]

CLASS = [("B", "Otomobil ve 3.500 kg'ı geçmeyen kamyonet"), ("A1", "Silindir hacmi 125 cm³'ü geçmeyen hafif motosiklet"),
         ("M", "Motorlu bisiklet (moped)"), ("C", "Kamyon"), ("D", "Otobüs"), ("F", "Lastik tekerlekli traktör")]


def lclass(R, lv):
    c, v = R.choice(CLASS)
    if R.random() < 0.5:
        w = pick3(R, [x[1] for x in CLASS], v)
        return item("%s sınıfı sürücü belgesi hangi araç içindir?" % c, v, w, "%s sınıfı: %s." % (c, v))
    w = pick3(R, [x[0] for x in CLASS], c)
    return item("Şu araç için hangi sınıf sürücü belgesi gerekir: %s?" % v, c, w, "%s: %s sınıfı belge gerekir." % (v, c))


def points(R, lv):
    aday = R.random() < 0.4
    lim = 75 if aday else 100
    k = R.choice([2, 3, 4, 5])
    pts = [R.choice([10, 15, 20, 30]) for _ in range(k)]
    tot = sum(pts)
    over = tot >= lim
    who = "Aday sürücüsün" if aday else "Ehliyetini 5 yıldır kullanıyorsun"
    per = "aday sürücülük süresinde" if aday else "bir yıl içinde"
    a = ("Evet, toplam %d puan; sınır %d" % (tot, lim)) if over else ("Hayır, toplam %d puan; sınır %d" % (tot, lim))
    w = list(dict.fromkeys([("Hayır, toplam %d puan; sınır %d" % (tot, lim)) if over else ("Evet, toplam %d puan; sınır %d" % (tot, lim)),
                            "Evet, toplam %d puan; sınır %d" % (tot, 175 - lim), "Hayır, toplam %d puan; sınır %d" % (tot + 10, lim),
                            "Hayır, ceza puanı hiçbir zaman ehliyeti etkilemez"]))
    w = [x for x in w if x != a][:3]
    return item("%s ve %s şu ceza puanlarını aldın: %s. Sınırı doldurdun mu?" % (who, per, " + ".join(map(str, pts))), a, w,
                "Toplam: %s = %d. Aday sürücülük süresinde 75, diğer sürücülerde bir yıl içinde 100 ceza puanı sınırdır." % (" + ".join(map(str, pts)), tot))


def promil(R, lv):
    kind = R.choice([("hususi otomobil", 0.5), ("taksi", 0.2), ("servis minibüsü", 0.2), ("kamyon", 0.2), ("hususi otomobil", 0.5)])
    x = R.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.45, 0.5, 0.55, 0.6, 0.7, 0.8, 1.0])
    ok = x <= kind[1]
    a = "Evet, sınırın içinde" if ok else "Hayır, sınırı aşıyor"
    w = ["Hayır, sınırı aşıyor" if ok else "Evet, sınırın içinde", "Evet, gece olduğu için serbest", "Hayır, en fazla 1,50 promil olmalı"]
    return item("Bir %s sürücüsünün ölçülen alkol değeri %s promil. Bu sürücü araç kullanabilir mi?" % (kind[0], dec(x, 2)), a, w,
                "Hususi otomobil sürücüleri için sınır 0,50, diğer sürücüler için 0,20 promildir. %s promil %s." % (dec(x, 2), "sınırın içindedir" if ok else "sınırı aşar"))


REPEAT = [("ilk kez", "6 ay"), ("beş yıl içinde ikinci kez", "2 yıl"), ("beş yıl içinde üçüncü kez", "5 yıl")]


def repeat(R, lv):
    n, a = R.choice(REPEAT)
    w = pick3(R, ["6 ay", "2 yıl", "5 yıl", "1 hafta", "10 yıl"], a)
    return item("Alkollü araç kullanırken %s yakalanan sürücünün belgesi ne kadar süre geri alınır?" % n, a, w,
                "Alkol sınırını aşan sürücünün belgesi ilk seferde 6 ay, beş yıl içinde ikinci seferde 2 yıl, üçüncüde 5 yıl geri alınır; ayrıca para cezası verilir.")


ADAP = [("Yaya geçidinde karşıya geçmeyi bekleyen yaşlı birine yol verdin.", "Saygı"),
        ("Trafik sıkışıkken öndeki sürücünün yavaş hareketine kızmadan bekledin.", "Sabır"),
        ("Hata yapan bir sürücüye bağırmadan anlayış gösterdin.", "Hoşgörü"),
        ("Bisikletlinin yerine kendini koyup ona geniş yer bıraktın.", "Empati"),
        ("Aracının bakımlarını zamanında yaptırıp kurallara uydun.", "Sorumluluk"),
        ("Gece yerleşim yerinde gereksiz korna çalmadın.", "Saygı"),
        ("Yeni ehliyet almış bir sürücünün yavaş park etmesini bekledin.", "Sabır"),
        ("Yolda arızalanan bir sürücünün durumunu anlayıp ona yardım ettin.", "Empati")]


def adap(R, lv):
    sit, a = R.choice(ADAP)
    w = [x for x in ["Saygı", "Sabır", "Hoşgörü", "Empati", "Sorumluluk"] if x != a]
    R.shuffle(w)
    return item("%s Bu davranış en çok hangi değeri gösterir?" % sit, a, w[:3],
                "Saygı: başkalarının haklarını gözetmek. Sabır: acele etmeden beklemek. Hoşgörü: hatalara anlayış göstermek. "
                "Empati: kendini başkasının yerine koymak. Sorumluluk: kurallara ve görevlere uymak.")


BEH = [("Öndeki araç yeşil yandığında hemen hareket etmedi.", "Biraz bekleyip gerekirse kısa ve nazik bir uyarı yapmak"),
       ("Birisi önüne kural dışı girdi.", "Sakin kalıp mesafeyi açmak"),
       ("Arkadaki sürücü sana selektör yapıp sinirli davranıyor.", "Tartışmaya girmeden uygun bir yerde yol vermek"),
       ("Yolculuktan önce yorgun ve uykusuzsun.", "Dinlenip yola çıkmayı ertelemek"),
       ("Telefonuna önemli bir mesaj geldi.", "Güvenli bir yerde durduktan sonra bakmak"),
       ("Arka koltuktaki arkadaşın emniyet kemeri takmak istemiyor.", "Kemerini takmadan yola çıkmamak")]


def behave(R, lv):
    sit, a = R.choice(BEH)
    w = pick3(R, [x[1] for x in BEH] + ["Uzun süre korna çalmak", "Öndeki aracı sıkıştırıp ders vermek", "Selektörle karşılık vermek"], a)
    return item("%s Ne yapmalısın?" % sit, a, w, "Trafikte sakin, sabırlı ve saygılı davranmak kazaları ve tartışmaları önler.")


PLACEX = ["", "Evdesin.", "Bir iş yerindesin.", "Bir parktasın.", "Bir dinlenme tesisindesin.", "Yolculukta mola verdiniz.", "Bir otoparktasın."]
FOOD = ["", "Bir lokantadasın.", "Evde akşam yemeği yiyorsunuz.", "Bir doğum günü partisindesin.", "Okul kantinindesin.", "Bir piknikte yemek yiyorsunuz.",
        "Bir dinlenme tesisinde yemek molası verdiniz."]
PERSON = ["", "Yaralı yaşlı bir adam.", "Yaralı genç bir kadın.", "Yaralı orta yaşlı bir erkek.", "Yaralı bir üniversite öğrencisi.", "Yaralı bir kamyon şoförü."]
CONS = [("Omuzlarına dokunup seslendiğinde gözlerini açıp cevap veriyor.", True), ("Seslendiğinde ve omzuna dokunduğunda hiçbir tepki vermiyor.", False)]
BREATH = [("Göğsü düzenli olarak inip kalkıyor ve nefesini hissediyorsun.", True), ("10 saniye boyunca göğsü hareket etmiyor, nefes sesi yok.", False)]


def assess(R, lv):
    c, cok = R.choice(CONS)
    b, bok = R.choice(BREATH)
    if cok:
        a = "Konuşarak durumunu değerlendirmek, 112'yi aramak ve yanında kalmak"
    elif bok:
        a = "112'yi arayıp yaralıyı koma pozisyonuna getirmek ve solunumunu izlemek"
    else:
        a = "112'yi arayıp hemen 30 bası ve 2 solunumla temel yaşam desteğine başlamak"
    w = pick3(R, ["Konuşarak durumunu değerlendirmek, 112'yi aramak ve yanında kalmak", "112'yi arayıp yaralıyı koma pozisyonuna getirmek ve solunumunu izlemek",
                  "112'yi arayıp hemen 30 bası ve 2 solunumla temel yaşam desteğine başlamak", "Yaralıya su içirip ayağa kaldırmak", "Yaralıyı sertçe sarsıp uyandırmaya çalışmak"], a)
    if cok:
        return item("%s Ne yapmalısın?" % c, a, w, "Bilinci açık yaralıyla konuşulur, 112 aranır ve yaralı izlenir.")
    return item("%s %s Ne yapmalısın?" % (c, b), a, w,
                "Bilinci kapalı ve solunumu olan yaralı koma pozisyonuna getirilir. Bilinci kapalı ve solunumu yoksa 112 aranır ve hemen temel yaşam desteğine başlanır.")


NINES = [("baş ve boyun", 9), ("sağ kol", 9), ("sol kol", 9), ("gövdenin önü", 18), ("gövdenin arkası", 18), ("sağ bacak", 18), ("sol bacak", 18)]


def nines(R, lv):
    k = R.choice([1, 2, 2, 3])
    parts = R.sample(NINES, k)
    a = sum(x[1] for x in parts)
    f = lambda x: "Yaklaşık %%%d" % x
    w = wl(R, [a + 9, a - 9 if a > 9 else a + 18, a + 18, 9 * k, a * 2], a, f)
    if not w:
        return None
    names = ", ".join(x[0] for x in parts[:-1]) + (" ve " if k > 1 else "") + parts[-1][0]
    return item("Bir yetişkinin %s yanmış. Dokuzlar kuralına göre yanık vücudun yaklaşık yüzde kaçıdır?" % names, f(a), w,
                "Dokuzlar kuralı: baş-boyun %9, her kol %9, gövdenin önü %18, arkası %18, her bacak %18, genital bölge %1. Toplam: "
                + " + ".join("%%%d" % x[1] for x in parts) + " = %%%d." % a)


BLEED = [("Kan fışkırır gibi, kalp atımıyla kesik kesik çıkıyor ve açık kırmızı.", "Atardamar kanaması"),
         ("Kan sürekli ve yavaşça akıyor, rengi koyu kırmızı.", "Toplardamar kanaması"),
         ("Kan yüzeysel sıyrıktan sızıntı şeklinde geliyor.", "Kılcal damar kanaması")]
BURN = [("Deri kızarmış, ağrılı ama su toplamamış.", "1. derece yanık"), ("Deride su dolu kabarcıklar oluşmuş ve çok ağrılı.", "2. derece yanık"),
        ("Deri kömürleşmiş gibi, beyaz veya siyah; ağrı az.", "3. derece yanık")]


def bleed_burn(R, lv):
    tab = R.choice([BLEED, BURN])
    sit, a = R.choice(tab)
    w = [x[1] for x in tab if x[1] != a] + [("Kemik kanaması" if tab is BLEED else "Donuk yanık")]
    return item("%s Bu hangisidir?" % sit, a, w,
                "Atardamar kanaması fışkırır ve açık kırmızıdır; toplardamar kanaması koyu kırmızı ve sürekli akar; kılcal kanama sızıntı şeklindedir."
                if tab is BLEED else "1. derece yanıkta kızarıklık, 2. derecede su toplama, 3. derecede derinin bütün katmanlarının hasarı vardır.")


CHOKE = [("Yetişkin bir kişi öksüremiyor ve konuşamıyor.", "Sırtına 5 vuruş, sonra karnına 5 bası"),
         ("Bir bebek boğuluyor ve ağlayamıyor.", "Yüzüstü kolunda tutup sırtına 5 vuruş, sonra göğsüne 5 bası"),
         ("Hamile bir kadın boğuluyor ve öksüremiyor.", "Sırtına 5 vuruş, sonra karın yerine göğsüne 5 bası"),
         ("Boğulan kişi etkili bir şekilde öksürüyor.", "Öksürmeye devam etmesini teşvik edip izlemek"),
         ("Boğulan yetişkin bilincini kaybedip yere yığıldı.", "112'yi arayıp temel yaşam desteğine başlamak")]


def choke(R, lv):
    sit, a = R.choice(CHOKE)
    w = pick3(R, [x[1] for x in CHOKE] + ["Ağzına su verip yutmasını söylemek", "Sırtüstü yatırıp beklemek"], a)
    return item("%s Ne yapmalısın?" % sit, a, w,
                "Öksürebilen kişi öksürmeye teşvik edilir. Öksüremeyen yetişkine sırt vuruşu ve karın basısı, bebek ve hamileye sırt vuruşu ve göğüs basısı uygulanır.")


def cycles(R, lv):
    n = R.choice(range(2, 11))
    if R.random() < 0.5:
        a = 30 * n
        w = wl(R, [32 * n, 15 * n, 2 * n, a + 30], a, lambda x: "%d bası" % x)
        if not w:
            return None
        return item("Yetişkine 30:2 oranıyla %d döngü temel yaşam desteği uyguladın. Toplam kaç göğüs basısı yaptın?" % n, "%d bası" % a, w,
                    "Her döngüde 30 bası vardır: %d × 30 = %d." % (n, a))
    a = 2 * n
    w = wl(R, [30 * n, n, 3 * n, a + 2], a, lambda x: "%d solunum" % x)
    if not w:
        return None
    return item("Yetişkine 30:2 oranıyla %d döngü temel yaşam desteği uyguladın. Toplam kaç suni solunum yaptın?" % n, "%d solunum" % a, w,
                "Her döngüde 2 suni solunum vardır: %d × 2 = %d." % (n, a))


def tyre_p(R, lv):
    rec = R.choice([2.0, 2.1, 2.2, 2.3, 2.4, 2.5])
    x = rec - R.choice([0.2, 0.3, 0.4, 0.5, 0.6, 0.7])
    d = rec - x
    f = lambda v: "%s bar" % dec(v, 1)
    w = wl(R, [x, rec, d * 2, d + 0.2, d / 2 if d > 0.3 else d + 0.4], d, f)
    if not w:
        return None
    return item("Aracının lastikleri için önerilen basınç %s bar. Soğuk lastikte %s bar ölçtün. Lastiğe ne kadar hava eklenmeli?" % (dec(rec, 1), dec(x, 1)), f(d), w,
                "%s − %s = %s bar. Düşük basınç yakıt tüketimini artırır ve lastiği aşındırır." % (dec(rec, 1), dec(x, 1), dec(d, 1)))


def antifreeze(R, lv):
    tot = R.choice([4, 5, 6, 7, 8, 9, 10])
    pc = R.choice([30, 40, 50])
    a = tot * pc / 100
    f = lambda v: "%s litre" % dec(v, 1).replace(",0", "")
    w = wl(R, [tot - a, tot * pc / 10, a / 2, a + 1, tot / 2 if pc != 50 else a + 2], a, f)
    if not w:
        return None
    return item("Soğutma sistemi %d litre ve kış için %%%d antifriz karışımı isteniyor. Kaç litre antifriz gerekir?" % (tot, pc), f(a), w,
                "%d litre × %d ÷ 100 = %s; geri kalanı sudur." % (tot, pc, f(a)))


UNITS = [
    U("ilk-yardim-temel-bilgiler", 1, "İlk yardım temel bilgileri: KBK, bilinç ve solunum, pozisyonlar", "İlk yardım temel bilgileri",
      "Ehliyet sınavı için ilk yardım temel bilgileri üzerine 1000 soru: koruma-bildirme-kurtarma, 112, bilinç ve solunum kontrolü, nabız, koma ve şok pozisyonları, Rentek manevrası.",
      "Önce koruma, sonra bildirme, sonra kurtarma", "KBK sırası, 112'ye ne söyleneceği, bilinç, solunum ve nabız kontrolü, yaralıya verilecek pozisyonlar ve olay yeri güvenliği.",
      "İlk yardımın temel uygulamaları, hasta veya yaralının değerlendirilmesi ve ilk yardım pozisyonları",
      ["İlk yardımın temel uygulamaları <b>Koruma, Bildirme, Kurtarma</b> (KBK) sırasıyla yapılır. Acil durumda <b>112</b> aranır.",
       "Bilinç omuzlara dokunup seslenerek, solunum en fazla <b>10 saniye</b> “bak, dinle, hisset” ile kontrol edilir. Yetişkinde nabız dakikada 60–100, solunum 12–20'dir.",
       "Bilinçsiz ve solunumu olana <b>koma pozisyonu</b>, şoktakine <b>şok pozisyonu</b>, göğüs yaralanmasında <b>yarı oturuş</b> verilir; omurga şüphesinde yaralı kıpırdatılmaz."],
      [("15 saniyede 18 nabız sayıldı. Dakikadaki nabız kaçtır?", ["60 ÷ 15 = 4", "18 × 4 = 72"], "Dakikada 72")],
      ["Olay yerinin güvenliğini sağlamadan yaralıya koşmak.", "Yaralıyı uyandırmak için sertçe sarsmak.", "Yaralıya su veya ilaç vermek."],
      [("Bilinçsiz ama nefes alan birine ne yapılır?", "Hava yolu açık tutulur ve koma (derlenme) pozisyonuna getirilir; 112 aranır ve solunumu izlenir."),
       ("Motosikletlinin kaskı çıkarılır mı?", "Solunumla ilgili bir sorun yoksa çıkarılmaz; boyun ve omurga zarar görebilir.")],
      dict(qa=A_QA, tf=A_TF, topic="ilk yardımın temel bilgileri", w_roman=3, w_count=2),
      [(12, ctx(kbk, SCENE)), (12, ctx(position, SCENE)), (14, ctx(pulse, SCENE)), (8, ctx(call112, SCENE)), (10, ctx(safety, SCENE)),
       (18, ctx(assess, SCENE)), (8, ctx(order_q, SCENE))]),
    U("ilk-yardim-uygulamalari", 2, "İlk yardım uygulamaları: kalp masajı, kanama, yanık, kırık, boğulma", "İlk yardım uygulamaları",
      "Ehliyet sınavı için ilk yardım uygulamaları üzerine 1000 soru: 30:2 kalp masajı, bası hızı ve derinliği, kanama, turnike, yanık, kırık, burun kanaması ve Heimlich manevrası.",
      "Yetişkinde 30 bası ve 2 solunum, dakikada 100–120", "Temel yaşam desteğinin sırası ve sayıları, kanamada doğrudan baskı, yanığa serin su, kırıkta tespit ve hava yolu tıkanmasında ne yapılacağı.",
      "Temel yaşam desteği ve kanama, yanık, kırık, zehirlenme ve hava yolu tıkanmasında ilk yardım",
      ["Yetişkinde <b>30 göğüs basısı ve 2 suni solunum</b>; bası hızı dakikada <b>100–120</b>, derinlik yaklaşık <b>5 cm</b>. Bebekte iki parmakla yaklaşık 4 cm.",
       "Kanamada önce yaraya <b>doğrudan baskı</b> yapılır; <b>turnike</b> son çaredir ve saati not edilir. Yanık <b>10–20 dakika serin suyla</b> soğutulur; buz ve diş macunu sürülmez.",
       "Kırık bir alt ve bir üst eklemle birlikte <b>tespit edilir</b>. Öksüremeyen boğulan yetişkine <b>sırta 5 vuruş, karına 5 bası</b> yapılır."],
      [("Dakikada 120 hızında 30 bası kaç saniye sürer?", ["120 bası 60 saniye sürer", "30 bası 60 × 30 ÷ 120 = 15 saniye"], "Yaklaşık 15 saniye")],
      ["Yanığa buz koymak veya kabarcıkları patlatmak.", "Burun kanamasında başı geriye atmak.", "Batan cismi yaradan çekip çıkarmak."],
      [("Kalp masajına ne zaman başlanır?", "Bilinci kapalı ve normal solunumu olmayan kişide 112 arandıktan sonra hemen başlanır."),
       ("Turnike ne zaman uygulanır?", "Kol veya bacak koptuğunda ya da doğrudan baskıyla duramayan hayatı tehdit eden kanamada son çare olarak uygulanır.")],
      dict(qa=B_QA, tf=B_TF, topic="ilk yardım uygulamaları", w_roman=3, w_count=2),
      [(10, cpr_calc), (8, ctx(cpr_who, SCENE)), (16, ctx(injury, PLACEX)), (8, ctx(order_q, SCENE)), (14, ctx(nines, SCENE)), (10, ctx(bleed_burn, SCENE)),
       (10, ctx(choke, FOOD)), (12, cycles)]),
    U("motor-ve-arac-teknigi", 3, "Motor ve araç tekniği: motor parçaları, ikaz lambaları, bakım", "Motor ve araç tekniği",
      "Ehliyet sınavı için motor ve araç tekniği üzerine 1000 soru: dört zamanlı motor, motor parçalarının görevleri, ikaz lambaları, egzoz dumanı, lastik, yağ ve araç muayenesi.",
      "Kırmızı ikaz lambası yanarsa aracı güvenle durdur", "Motor parçalarının görevleri, dört zaman, ikaz lambaları, egzoz dumanının rengi, yağ ve lastik kontrolü, muayene ve bakım hesapları.",
      "Motor ve araç tekniği: motorun çalışması, araç sistemleri, göstergeler ve periyodik bakım",
      ["Dört zamanlı motor <b>emme, sıkıştırma, ateşleme (iş), egzoz</b> zamanlarını yapar. Benzinli motorda <b>buji</b> ateşler, dizelde yakıt sıkıştırılan havanın sıcaklığıyla tutuşur.",
       "<b>Kırmızı ikaz lambaları</b> (yağ basıncı, hararet, fren) ciddi arızayı gösterir. Egzozdan <b>mavi</b> duman yağ yakmayı, <b>siyah</b> duman fazla yakıtı gösterir.",
       "Yağ düz zeminde, lastik basıncı <b>soğukken</b> ölçülür. Hususi otomobil <b>3 yaşında</b> ilk muayeneye girer, sonra <b>2 yılda bir</b> muayene edilir."],
      [("2022'de trafiğe çıkan hususi otomobil ilk muayeneye hangi yıl girer?", ["İlk muayene 3 yaşında", "2022 + 3 = 2025"], "2025")],
      ["Motor sıcakken radyatör kapağını açmak.", "Yağ basıncı lambası yanınca yola devam etmek.", "Lastik basıncını uzun yoldan hemen sonra ölçmek."],
      [("Yağ basıncı lambası yanarsa ne yapılır?", "Araç güvenli bir yerde hemen durdurulur, motor kapatılır ve yağ kontrol edilir; motor ciddi zarar görebilir."),
       ("Lastik diş derinliği en az ne olmalı?", "Yaz lastiklerinde 1,6 mm, kış lastiklerinde 4 mm.")],
      dict(qa=M_QA, tf=M_TF, topic="motor ve araç tekniği", w_roman=4, w_count=2),
      [(14, ctx(part, GEN)), (12, ctx(lamp, GEN)), (8, ctx(smoke, GEN)), (6, stroke), (10, muayene), (7, oil), (8, ctx(check, GEN)),
       (12, ctx(tyre_p, GEN)), (12, ctx(antifreeze, GEN)), (8, ctx(D2.tread, GEN))]),
    U("surucu-belgesi-alkol-ve-trafik-adabi", 4, "Sürücü belgesi, alkol ve trafik adabı: ceza puanı, promil, saygı", "Sürücü belgesi, alkol ve trafik adabı",
      "Ehliyet sınavı için sürücü belgesi, alkol ve trafik adabı üzerine 1000 soru: belge sınıfları, aday sürücülük, ceza puanı, alkol sınırları, telefon, emniyet kemeri ve trafikte saygı.",
      "Hususi otomobilde 0,50, diğerlerinde 0,20 promil", "Belge sınıfları ve yaşlar, aday sürücülük ve ceza puanı hesabı, alkol sınırları ve cezaları, telefon ve kemer, trafik adabının değerleri.",
      "Sürücü belgeleri, ceza puanı, alkollü araç kullanma (2918 sayılı Karayolları Trafik Kanunu madde 48) ve trafik adabı",
      ["B sınıfı belge için en az <b>18 yaş</b> gerekir. İlk belge alanlar <b>2 yıl aday sürücüdür</b>; bu sürede <b>75</b> ceza puanı dolarsa belge iptal edilir.",
       "Bir yıl içinde <b>100 ceza puanı</b> dolduranın belgesi geri alınır. Alkol sınırı hususi otomobilde <b>0,50</b>, diğer sürücülerde <b>0,20</b> promildir; ilk ihlalde belge 6 ay geri alınır.",
       "<b>Trafik adabı:</b> saygı, sabır, hoşgörü, empati ve sorumluluk. Telefon yalnızca eller serbest düzenekle kullanılır; emniyet kemeri bütün koltuklarda zorunludur."],
      [("Aday sürücüsün ve 20 + 30 + 20 ceza puanı aldın. Belgen iptal edilir mi?", ["20 + 30 + 20 = 70", "Aday sürücüde sınır 75"], "Hayır, henüz değil")],
      ["Arka koltukta emniyet kemerinin zorunlu olmadığını sanmak.", "Kırmızı ışıkta telefonu elde kullanmanın serbest olduğunu düşünmek.", "Alkol sınırının bütün sürücüler için aynı olduğunu sanmak."],
      [("Aday sürücü ne demek?", "İlk kez sürücü belgesi alan kişinin ilk 2 yılıdır. Bu sürede 75 ceza puanı dolarsa belge iptal edilir."),
       ("Alkollü araç kullanmanın cezası nedir?", "Sınırı aşana para cezası verilir ve belgesi ilk seferde 6 ay, beş yıl içinde ikinci seferde 2 yıl, üçüncüde 5 yıl geri alınır.")],
      dict(qa=L_QA, tf=L_TF, topic="sürücü belgesi, alkol ve trafik adabı"),
      [(12, ctx(lclass, WHO)), (10, points), (14, ctx(promil, WHO)), (8, ctx(repeat, WHO)), (14, adap), (12, ctx(behave, WHO))]),
]
