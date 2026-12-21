# -*- coding: utf-8 -*-
"""Ehliyet sınavı 1. bölüm: tehlike uyarı, trafik tanzim, bilgi ve park işaretleri, ışıklı işaretler ve yer işaretlemeleri (drv.py tr trafik-isaretleri)."""
import drv
import tr_drv_signs as S
import tr_drv_q as Q
from sci_common import item
from us_dmv import near

T_, Z_, B_, P_ = S.keys("T"), S.keys("Z"), S.keys("B"), S.keys("P")
ALL = list(S.SIGNS)
cap, dot = Q.cap, Q.dot


def U(*a, **k):
    return drv.U("tr", *a, **k)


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


def dec(x, d=1):
    s = ("%." + str(d) + "f") % x
    return s.replace(".", ",")


GEN = ["", "Otomobilinle şehir içinde gidiyorsun.", "Ailenle tatile gidiyorsun.", "Direksiyon eğitimi alıyorsun.", "İşe otomobille gidiyorsun.",
       "Çocuğunu okula götürüyorsun.", "Kiralık bir otomobil kullanıyorsun.", "Aracın yüklü.", "Yeni ehliyet aldın ve aday sürücüsün."]
WX = ["", "Hava karardı.", "Yağmur yağıyor.", "Yolda sis var.", "Sabahın erken saatleri.", "Güneş alçakta ve göz alıyor.", "Akşam oluyor.", "Yol ıslak."]


# ================================================================ tehlike uyarı işaretleri
T_QA = [
    ("Tehlike uyarı işaretlerinin şekli ve rengi nasıldır?", "Kırmızı kenarlı beyaz üçgen, siyah sembollü",
     ["Kırmızı kenarlı beyaz daire", "Mavi zeminli daire", "Yeşil zeminli dikdörtgen"],
     "Tehlike uyarı işaretleri ilerideki tehlikeyi bildirir. Kırmızı kenarlı beyaz bir üçgendir ve sembolü siyahtır."),
    ("Tehlike uyarı işaretleri yerleşim yeri dışında tehlikeli yerden ne kadar önce konur?", "150–250 metre önce",
     ["10–20 metre önce", "500–1000 metre önce", "Tam tehlikeli yerin üzerine"],
     "Yerleşim yeri dışında tehlike uyarı işaretleri tehlikeli yerden 150–250 m önce, yerleşim yeri içinde yaklaşık 50 m önce konur."),
    ("Tehlike uyarı işaretleri yerleşim yeri içinde tehlikeli yerden ne kadar önce konur?", "Yaklaşık 50 metre önce",
     ["Yaklaşık 500 metre önce", "Yaklaşık 5 metre önce", "Yaklaşık 2 kilometre önce"],
     "Yerleşim yeri içinde hızlar düşük olduğu için uyarı işaretleri tehlikeli yerden yaklaşık 50 m önce konur."),
    ("Tehlike uyarı işaretini gören sürücü genel olarak ne yapmalıdır?", "Dikkatini artırmalı, gerekirse hızını azaltmalı",
     ["Her zaman tam durmalı", "Uzun süre korna çalmalı", "Dörtlü flaşörü yakmalı"],
     "Tehlike uyarı işaretleri bir şeyi yasaklamaz; ilerideki tehlikeye hazırlanmayı ister."),
    ("Bariyersiz demiryolu geçidine yaklaşan sürücü ne yapmalıdır?", "Hızını azaltmalı, geçide gelmeden durup iki yana bakmalı, tren yoksa geçmeli",
     ["Trene yetişmemek için hızlanmalı", "Korna çalıp hiç durmadan geçmeli", "Öndeki araca yakın takip ederek geçmeli"],
     "Demiryolu geçitlerinde ilk geçiş hakkı trenindir. Bariyer yoksa sürücü durup iki yana bakmalı, tren gelmiyorsa geçmelidir."),
    ("Demiryolu geçidinde ilk geçiş hakkı kimindir?", "Trenin", ["Geçide önce gelen otomobilin", "Sağdan gelen aracın", "Yayaların"],
     "Demiryolu hemzemin geçitlerinde tren her zaman önceliklidir; sürücü trene yol vermek zorundadır."),
    ("Aracın demiryolu geçidinin üzerinde arızalandı ve tren geliyor. Önce ne yapılmalıdır?", "Bütün yolcular hemen araçtan çıkarılıp raylardan uzaklaştırılmalı",
     ["Aracı tekrar tekrar çalıştırmaya çalışmak", "Araçta oturup çekici beklemek", "Yolcular içerideyken aracı itmek"],
     "İnsanların güvenliği araçtan önemlidir. Önce herkes raylardan uzaklaştırılır, sonra görevliler veya 112 aranır."),
    ("Dik bir inişte fren nasıl kullanılmalıdır?", "Küçük vitese geçilerek motor freninden yararlanılmalı",
     ["Vites boşa alınmalı", "Ayak freni sürekli basılı tutulmalı", "El freni çekilerek inilmeli"],
     "Ayak freni uzun süre kullanılırsa frenler ısınır ve tutmaz hâle gelebilir. Küçük vites motor frenini devreye sokar."),
    ("“Kaygan yol” işaretini gören sürücü neden kaçınmalıdır?", "Ani fren, ani direksiyon ve ani gazdan",
     ["Hızını azaltmaktan", "Takip mesafesini artırmaktan", "Direksiyonu iki elle tutmaktan"],
     "Kaygan yolda lastikler kolayca kayar; bu yüzden bütün ani hareketlerden kaçınılır."),
    ("“Okul geçidi” işaretini gören sürücü nasıl davranmalıdır?", "Hızını azaltmalı ve yola çıkabilecek çocuklar için durmaya hazır olmalı",
     ["Çocuklar kenara çekilsin diye korna çalmalı", "Hızlanıp bölgeyi çabuk geçmeli", "Yolun ortasından gitmeli"],
     "Çocuklar aniden yola koşabilir. Okul yakınında her an durabilecek bir hızla gidilmelidir."),
    ("“Vahşi hayvanlar geçebilir” işareti olan yolda hangi saatlerde daha dikkatli olunmalıdır?", "Akşam alacakaranlığında ve gece",
     ["Yalnızca öğle saatlerinde", "Sadece kış aylarında öğlen", "Hiçbir saatte dikkat gerekmez"],
     "Vahşi hayvanlar en çok alacakaranlıkta ve gece hareket eder; o saatlerde hızı azaltmak gerekir."),
    ("“Kontrolsüz kavşak” işaretini gören sürücü kime ilk geçiş hakkı vermelidir?", "Sağdan gelen araçlara", ["Soldan gelen araçlara", "Kavşağa en hızlı gelen araca", "Büyük araçlara"],
     "Geçiş üstünlüğü işaretle belirlenmemiş (kontrolsüz) kavşaklarda sağdan gelen araçlara ilk geçiş hakkı verilir."),
    ("“Dönel kavşak” işaretini gören sürücü kavşağa girerken kime yol vermelidir?", "Kavşağın içindeki araçlara", ["Kavşağa yeni girecek araçlara", "Sağdan girmek isteyenlere", "Kimseye; dönel kavşakta yol verilmez"],
     "Dönel kavşaklarda ilk geçiş hakkı kavşağın içinde dönmekte olan araçlarındır."),
]
T_TF = [
    "Tehlike uyarı işaretleri [kırmızı kenarlı beyaz üçgen|kırmızı kenarlı beyaz daire|mavi zeminli daire|yeşil zeminli dikdörtgen] şeklindedir",
    "Tehlike uyarı işaretleri yerleşim yeri dışında tehlikeli yerden [150–250|10–20|500–1000|1000–2000] metre önce konur",
    "Tehlike uyarı işaretleri yerleşim yeri içinde tehlikeli yerden yaklaşık [50|500|5|1000] metre önce konur",
    "Demiryolu geçidinde ilk geçiş hakkı [trenindir|otomobilindir|sağdan gelenindir|yayanındır]",
    "Kontrolsüz kavşakta ilk geçiş hakkı [sağdan gelen araçlarındır|soldan gelen araçlarındır|en büyük aracındır|en hızlı aracındır]",
    "Dönel kavşakta ilk geçiş hakkı [kavşak içindeki araçlarındır|kavşağa girecek araçlarındır|sağdan gelen araçlarındır|kamyonlarındır]",
    "Dik inişte frenlerin ısınmaması için [küçük vitese geçilir|vites boşa alınır|ayak freni sürekli basılır|el freni çekilir]",
    "“Sola tehlikeli viraj” işaretinde yol ileride [sola|sağa|aşağıya|geriye] döner",
    ("Tehlike uyarı işaretleri bir şeyi yasaklamaz, sürücüyü ilerideki tehlikeye hazırlar", "Tehlike uyarı işaretleri her zaman tam durmayı zorunlu kılar"),
    ("Kaygan yolda ani fren yapmak aracın kaymasına yol açabilir", "Kaygan yolda durmanın en güvenli yolu ani fren yapmaktır"),
    ("Bariyerli geçitte bariyer inmeye başlayınca sürücü durmak zorundadır", "Bariyerli geçitte bariyer inerken hızlanarak geçmek doğru davranıştır"),
    ("Okul geçidi yakınında sürücü durmaya hazır bir hızla gitmelidir", "Okul geçidi yakınında çocuklar kenara çekilsin diye korna çalınmalıdır"),
    ("Yolda çalışma işareti varsa hız azaltılır ve işçilere dikkat edilir", "Yolda çalışma işareti varsa bölgeyi çabuk geçmek için hızlanılır"),
    ("Araç raylar üzerinde kalırsa önce insanlar araçtan çıkarılır", "Araç raylar üzerinde kalırsa yolcular araçta beklemelidir"),
    ("Gizli buzlanma işareti, yolda görünmeyen buz olabileceğini bildirir", "Gizli buzlanma işareti yalnızca yazın kullanılır"),
]

HAZ = [("sag-viraj", "İleride sağa dönen bir viraj"), ("sol-viraj", "İleride sola dönen bir viraj"), ("devamli-viraj", "Birbirini izleyen virajlar"),
       ("egim-inis", "Dik bir iniş"), ("egim-cikis", "Dik bir yokuş"), ("kasisli", "Engebeli, kasisli yol"), ("kaygan", "Kayabilecek kadar kaygan yol"),
       ("buzlanma", "Görünmeyen buzlanma"), ("daralan", "Her iki taraftan daralan yol"), ("calisma", "Yolda yapılan çalışma"),
       ("isikli", "İleride trafik ışıkları"), ("yaya-gecidi-t", "İleride yaya geçidi"), ("okul", "İleride okul geçidi"), ("bisiklet-t", "Yola çıkabilecek bisikletliler"),
       ("hayvan", "Yola çıkabilecek vahşi hayvanlar"), ("kontrolsuz-kavsak", "İşaretle düzenlenmemiş bir kavşak"), ("donel-t", "İleride dönel kavşak"),
       ("bariyerli", "Bariyerli demiryolu geçidi"), ("bariyersiz", "Bariyersiz demiryolu geçidi"), ("dikkat", "Başka bir tehlike")]


def hazard(R, lv):
    k, a = R.choice(HAZ)
    w = near(R, [x[1] for x in HAZ if x[0] != k], a)
    return item(S.one(k) + "Bu tehlike uyarı işareti hangi tehlikeyi bildirir?", a, w, "Bu, %s. Anlamı: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


def t_dist(R, lv):
    k = R.choice(T_)
    if R.random() < 0.55:
        place = R.choice([("yerleşim yeri dışında", "150–250 metre önce"), ("yerleşim yeri içinde", "Yaklaşık 50 metre önce")])
        opts = ["150–250 metre önce", "Yaklaşık 50 metre önce", "Yaklaşık 5 metre önce", "1–2 kilometre önce", "Tam tehlikeli yerin üzerinde"]
        w = pick3(R, opts, place[1])
        return item(S.one(k) + "Bu işaret %s tehlikeli yerden ne kadar önce konur?" % place[0], place[1], w,
                    "Tehlike uyarı işaretleri yerleşim yeri dışında tehlikeli yerden 150–250 m, yerleşim yeri içinde yaklaşık 50 m önce konur.")
    z = R.choice([50, 100, 150, 200, 250, 300, 400, 500])
    opts = ["Yaklaşık %d m ileride" % x for x in (50, 100, 150, 200, 250, 300, 400, 500) if x != z]
    R.shuffle(opts)
    return item(S.one(k) + "Bu işaretin altında “%d m” yazan bir ek levha var. Tehlikeli yer nerededir?" % z, "Yaklaşık %d m ileride" % z, opts[:3],
                "Yalnızca uzaklık yazan ek levha, tehlikeli yere olan mesafeyi gösterir: yaklaşık %d m." % z)


def reaction(R, lv):
    v = R.choice([36, 45, 54, 63, 72, 81, 90, 108])
    t = R.choice([1, 1, 1.5, 2])
    d = round(v / 3.6 * t)
    a = "Yaklaşık %d m" % d
    w = ["Yaklaşık %d m" % x for x in sorted({round(v / 3.6), round(v * t), max(3, d - 8), d + 10, round(v / 10 * t)}) if x != d]
    R.shuffle(w)
    an = R.choice(["bir geyik", "bir yaban domuzu", "bir köpek", "bir inek", "bir koyun sürüsü", "bir tilki"])
    return item(S.one("hayvan") + "Saatte %d km hızla giderken yola %s çıktığını görüyorsun. Frene basman %s saniye sürüyor. "
                "Bu sürede araç ne kadar yol alır (reaksiyon mesafesi)?" % (v, an, dec(t, 1).replace(",0", "")), a, w[:3],
                "%d km/sa, saniyede yaklaşık %s m demektir (%d ÷ 3,6). %s saniyede araç yaklaşık %d m gider. Duruş mesafesi = reaksiyon mesafesi + fren mesafesi."
                % (v, dec(v / 3.6), v, dec(t, 1).replace(",0", ""), d))


RAIL = [("Geçitte ışıklı uyarı yanıp sönüyor ve zil çalıyor.", "Işık sönene kadar geçidin önünde durmak"),
        ("Bariyerler inmeye başladı.", "Durmak ve geçide girmemek"),
        ("Geçidin karşı tarafında trafik sıkışık, aracına yer yok.", "Karşıda yer açılana kadar geçidin önünde beklemek"),
        ("Aracın rayların üzerinde arızalandı ve tren sesi duyuluyor.", "Hemen bütün yolcuları araçtan çıkarıp raylardan uzaklaştırmak"),
        ("Geçitte bariyer ve görevli yok.", "Durup iki yana bakmak, tren yoksa geçmek"),
        ("Bir tren geçti ama ışıklı uyarı hâlâ yanıyor.", "Beklemeye devam etmek; başka bir tren gelebilir")]


def rail(R, lv):
    sit, a = R.choice(RAIL)
    w = pick3(R, [x[1] for x in RAIL] + ["Tren gelmeden hızlanarak geçmek", "Bariyerlerin arasından dolaşarak geçmek"], a)
    k = "bariyerli" if "Bariyer" in sit and "yok" not in sit else "bariyersiz"
    return item(S.one(k) + "%s Ne yapılmalıdır?" % sit, a, w,
                "Işıklı uyarı yanarken veya bariyer inerken geçide girilmez. Karşıda yer yoksa geçide girilmez ki araç rayların üzerinde kalmasın.")


CURVE = [("Virajdan önce", "Düz yolda, virajdan önce hızını azaltmak"),
         ("Virajın içinde", "Gaz vermeden, sabit hızla direksiyonu yumuşakça çevirmek"),
         ("Virajdan çıkarken", "Yol düzleşince yavaş yavaş gaz vermek")]


def curve(R, lv):
    k = R.choice(["sag-viraj", "sol-viraj", "devamli-viraj"])
    when, a = R.choice(CURVE)
    w = pick3(R, [x[1] for x in CURVE] + ["Virajın ortasında sert fren yapmak", "Virajı kısaltmak için karşı şeride girmek", "Virajda öndeki aracı geçmek"], a)
    return item(S.one(k) + "%s doğru sürüş hangisidir?" % when, a, w,
                "Hız virajdan önce azaltılır; virajda sert fren yapılmaz; çıkarken yavaş yavaş gaz verilir. Virajda geçme yapılmaz.")


# ================================================================ trafik tanzim işaretleri
Z_QA = [
    ("Yasaklama ve kısıtlama bildiren trafik tanzim işaretlerinin çoğu nasıldır?", "Kırmızı kenarlı beyaz daire",
     ["Kırmızı kenarlı beyaz üçgen", "Yeşil zeminli dikdörtgen", "Sarı zeminli kare"],
     "Yasaklama ve kısıtlama işaretleri genellikle kırmızı kenarlı beyaz dairedir; mecburiyet işaretleri mavi zeminli dairedir."),
    ("Mecburiyet bildiren işaretler nasıldır?", "Mavi zeminli daire, beyaz sembollü", ["Kırmızı kenarlı beyaz daire", "Kırmızı sekizgen", "Kahverengi dikdörtgen"],
     "İleri, sağa mecburi yön veya “sağdan gidiniz” gibi mecburiyet işaretleri mavi zeminli dairedir."),
    ("“Dur” işaretinin bulunduğu yerde ne yapılır?", "Yol boş görünse bile tam durulur, sonra yol verilerek geçilir",
     ["Yol boşsa durmadan yavaşça geçilir", "Korna çalıp geçilir", "Yalnızca polis varsa durulur"],
     "“Dur” işareti tam durmayı zorunlu kılar; yol boş olsa bile araç dur çizgisinde tamamen durdurulur."),
    ("Ters duran kırmızı kenarlı üçgen hangi işarettir?", "Yol ver", ["Dur", "Girilmez", "Tek yönlü yol"],
     "“Yol ver” işaretinde hız azaltılır ve ana yoldaki araçlara yol verilir; gerekirse durulur."),
    ("“Azami hız sınırı 70” işareti ne anlama gelir?", "Saatte 70 kilometreden hızlı gidilemez", ["Saatte en az 70 kilometreyle gidilmelidir", "70 metre ileride tehlike vardır", "70 tondan ağır araçlar giremez"],
     "Kırmızı kenarlı dairedeki sayı, gidilebilecek en yüksek hızı gösterir."),
    ("“Öndeki taşıtı geçmek yasaktır” işareti neyi yasaklar?", "Motorlu taşıtların öndeki taşıtı geçmesini", ["Duraklamayı", "Sola dönmeyi", "Işıkları yakmayı"],
     "Bu işaretin bulunduğu kesimde yasak bitene kadar öndeki taşıt geçilmez."),
    ("“Bütün yasaklama ve kısıtlamaların sonu” işaretinden sonra hangi kurallar uygulanır?", "Genel kurallar, örneğin yerleşim yeri dışında otomobil için 90 km/sa",
     ["Hız sınırı tamamen kalkar", "Yalnızca 30 km/sa ile gidilir", "Geçme her zaman yasak olur"],
     "İşaretle konmuş yasaklar biter; yolun türüne göre genel hız sınırları ve kurallar geçerli olur."),
    ("“Ada etrafında dönünüz” işaretinde hangi yöne dönülür?", "Saat yönünün tersine", ["Saat yönünde", "İstenen yöne", "Önce sağa sonra sola"],
     "Türkiye'de trafik sağdan aktığı için dönel kavşakta adanın etrafında saat yönünün tersine dönülür."),
    ("“Girilmez” işaretinin bulunduğu yola ne yapılır?", "Bu yönden taşıtla girilmez", ["Yalnızca gece girilir", "Korna çalınarak girilir", "Yavaşlayarak girilir"],
     "“Girilmez” işareti, işaretin bulunduğu yönden yola taşıtla girmeyi yasaklar."),
    ("“Ana yol” işareti (sarı kare) neyi bildirir?", "Bulunduğun yolun ana yol olduğunu ve kavşaklarda ilk geçiş hakkının sende olduğunu",
     ["Yolun sonunun geldiğini", "Yolda çalışma olduğunu", "Park yeri olduğunu"],
     "Ana yol üzerindeki sürücü, kavşaklarda tali yoldan gelenlere göre ilk geçiş hakkına sahiptir; yine de dikkatli olmalıdır."),
    ("“Taşıt trafiğine kapalı yol” işareti neyi yasaklar?", "Her türlü taşıtın yola girmesini", ["Yalnızca bisikletin girmesini", "Yalnızca yayaların girmesini", "Yalnızca duraklamayı"],
     "Bu işaret, her türlü taşıtın yola girmesini yasaklar."),
]
Z_TF = [
    "Yasaklama işaretlerinin çoğu [kırmızı kenarlı beyaz daire|mavi zeminli daire|yeşil dikdörtgen|sarı kare] şeklindedir",
    "Mecburiyet işaretleri [mavi zeminli daire|kırmızı kenarlı beyaz üçgen|kırmızı sekizgen|kahverengi dikdörtgen] şeklindedir",
    "“Dur” işareti [kırmızı sekizgen|ters üçgen|mavi daire|sarı kare] şeklindedir",
    "“Yol ver” işareti [ters duran üçgen|sekizgen|mavi daire|yeşil kare] şeklindedir",
    "“Ada etrafında dönünüz” işaretinde [saat yönünün tersine|saat yönünde|istenen yöne|önce sağa] dönülür",
    "“Ana yol” işareti [sarı kare|kırmızı sekizgen|mavi daire|yeşil dikdörtgen] şeklindedir",
    ("“Dur” işaretinde yol boş olsa bile tam durmak gerekir", "“Dur” işaretinde yol boşsa yavaşlamak yeterlidir"),
    ("“Yol ver” işaretinde, ana yol boşsa durmadan geçilebilir", "“Yol ver” işaretinde her zaman en az üç saniye durulmalıdır"),
    ("Azami hız sınırı işaretindeki sayı en yüksek hızı gösterir", "Azami hız sınırı işaretindeki sayı en düşük hızı gösterir"),
    ("“Öndeki taşıtı geçmek yasaktır” işaretinde sol taraftaki araç kırmızıdır", "“Öndeki taşıtı geçmek yasaktır” işaretinde iki araç da yeşildir"),
    ("Mecburiyet işaretleri bir hareketi zorunlu kılar", "Mecburiyet işaretleri yalnızca bir öneridir, uyulmasa da olur"),
    ("“Girilmez” işareti olan yöne taşıtla girilmez", "“Girilmez” işareti olan yöne gece girilebilir"),
    ("“Sağdan gidiniz” işareti adanın veya engelin sağından geçmeyi zorunlu kılar", "“Sağdan gidiniz” işareti sağa dönmeyi yasaklar"),
]

SPEEDS = [("yerleşim yeri içinde", 50), ("yerleşim yeri dışındaki iki yönlü yolda", 90), ("bölünmüş yolda", 110), ("otoyolda", 120)]


def speed_scene(R, lv):
    k = R.choice(["azami-30", "azami-50", "azami-70", "azami-90"])
    lim = int(k.split("-")[1])
    v = lim + R.choice([-15, -10, -5, 0, 5, 10, 15, 20, 25])
    ok = v <= lim
    a = "Evet, sınırı aşmıyor" if ok else "Hayır, sınırı %d km/sa aşıyor" % (v - lim)
    w = ["Evet, sınırı aşmıyor", "Hayır, sınırı %d km/sa aşıyor" % abs(v - lim), "Evet, bu sınır yalnızca kamyonlar içindir",
         "Evet, polis yoksa sorun olmaz", "Hayır, sınırın yarısından az gitmek gerekir"]
    w = [x for x in w if x != a][:3]
    return item(S.one(k) + "Hız göstergesi %d km/sa gösteriyor. Bu hız işarete uygun mu?" % v, a, w,
                "Bu işarette en yüksek hız %d km/sa. %d km/sa %s." % (lim, v, "sınırı aşmıyor" if ok else "sınırı aşıyor"))


def road_speed(R, lv):
    road, v = R.choice(SPEEDS)
    if R.random() < 0.5:
        w = ["%d km/sa" % x[1] for x in SPEEDS if x[1] != v]
        return item("Hız sınırı işareti yoksa otomobil %s en fazla kaç km/sa hızla gidebilir?" % road, "%d km/sa" % v, w,
                    "Otomobiller için genel hız sınırları: yerleşim yeri içinde 50, yerleşim yeri dışında iki yönlü yolda 90, bölünmüş yolda 110, otoyolda 120 km/sa.")
    over = R.choice([5, 10, 15, 20, 30])
    a = "Evet, %d km/sa ile %d km/sa olan sınırı aşıyorsun" % (v + over, v)
    w = ["Hayır, çünkü hız sınırı işareti yok", "Hayır, bu sınır yalnızca gece geçerlidir", "Hayır, bu sınır yalnızca kamyonlar içindir"]
    return item("Otomobille %s %d km/sa hızla gidiyorsun ve hız sınırı işareti yok. Hız sınırını aşıyor musun?" % (road, v + over), a, w,
                "İşaret olmasa da genel hız sınırları geçerlidir. Otomobil için %s sınır %d km/sa." % (road, v))


def stop_give(R, lv):
    k = R.choice(["dur", "yol-ver"])
    sit = R.choice(["Ana yol boş görünüyor.", "Ana yoldan bir motosiklet yaklaşıyor.", "Dur çizgisinin yakınında yayalar var.", "Ana yolda trafik yoğun.",
                    "Hava karanlık ve yol ıssız."])
    a = "Dur çizgisinde tam durmak, yol uygunsa geçmek" if k == "dur" else "Hızını azaltıp yol vermek, gerekirse durmak"
    w = pick3(R, ["Dur çizgisinde tam durmak, yol uygunsa geçmek", "Hızını azaltıp yol vermek, gerekirse durmak",
                  "Hız kesmeden devam etmek", "Ana yoldakiler dursun diye korna çalmak", "Uzun farları yakıp kavşağa girmek"], a)
    return item(S.one(k) + "Tali yoldan ana yola çıkmak üzeresin ve bu işaret var. %s Ne yapmalısın?" % sit, a, w,
                "“Dur” işareti yol boş olsa bile tam durmayı zorunlu kılar. “Yol ver” işaretinde yol verilir; ancak gerekirse durulur.")


MAND = [("ileri-mecburi", "Yalnızca ileri", ["Yalnızca sağa", "Yalnızca sola", "İstediği yöne"]),
        ("saga-mecburi", "Yalnızca sağa", ["Yalnızca ileri", "Yalnızca sola", "Geri dönebilir"]),
        ("sola-donulmez", "İleri veya sağa", ["Yalnızca sola", "Sola veya geri", "Hiçbir yöne"]),
        ("saga-donulmez", "İleri veya sola", ["Yalnızca sağa", "Sağa veya geri", "Hiçbir yöne"]),
        ("girilmez", "Bu yoldan içeri giremez, başka bir yol seçmeli", ["Yavaşlayarak girebilir", "Yalnızca gece girebilir", "Korna çalarak girebilir"])]


def mandatory(R, lv):
    k, a, w = R.choice(MAND)
    w = list(w)
    R.shuffle(w)
    return item(S.one(k) + "Kavşağa yaklaşıyorsun ve önünde bu işaret var. Hangi yöne gidebilirsin?", a, w,
                "Bu, %s: %s." % (Q.nm(k), S.SIGNS[k]["meaning"]))


# ================================================================ bilgi ve park işaretleri
B_QA = [
    ("Trafik bilgi işaretleri genellikle nasıldır?", "Mavi veya yeşil zeminli dikdörtgen", ["Kırmızı kenarlı üçgen", "Kırmızı sekizgen", "Kırmızı kenarlı daire"],
     "Bilgi işaretleri sürücüye yol, yer ve hizmetler hakkında bilgi verir; mavi veya yeşil dikdörtgendir."),
    ("Otoyol işaretleri hangi renktedir?", "Yeşil zeminli", ["Mavi zeminli", "Sarı zeminli", "Kırmızı zeminli"],
     "Türkiye'de otoyolla ilgili işaretler ve yönlendirme levhaları yeşil zeminlidir."),
    ("Duraklama nedir?", "Trafik zorunluluğu olmadan yolcu indirip bindirmek veya yük için aracın kısa süre durdurulması",
     ["Aracın sürücüsüz uzun süre bırakılması", "Kırmızı ışıkta beklemek", "Trafik sıkışınca durmak"],
     "Duraklama, trafik zorunluluğu dışında aracın yolcu veya yük indirip bindirmek gibi nedenlerle kısa süre durdurulmasıdır."),
    ("Park etme nedir?", "Aracın duraklama süresini aşacak şekilde bırakılması", ["Yolcu indirmek için kısa süre durmak", "Kırmızı ışıkta beklemek", "Görevlinin işaretiyle durmak"],
     "Park etme, aracın duraklama için gerekenden daha uzun süre bırakılmasıdır."),
    ("“Park etmek yasaktır” işareti olan yerde yolcu indirmek için durulabilir mi?", "Evet, kısa süre duraklamak serbesttir",
     ["Hayır, hiç durulamaz", "Evet, ama en fazla bir saat", "Yalnızca gece durulabilir"],
     "Bu işaret yalnızca parkı yasaklar. Yolcu indirmek için kısa süre duraklamak serbesttir."),
    ("“Duraklamak ve park etmek yasaktır” işaretinde yolcu indirmek için durulabilir mi?", "Hayır, durmak da yasaktır",
     ["Evet, kısa süre durulabilir", "Evet, dörtlü flaşör yanıyorsa", "Evet, sürücü araçtaysa"],
     "Bu işaret hem duraklamayı hem parkı yasaklar."),
    ("Otoyolda hangisi yasaktır?", "Duraklamak, park etmek, geri gitmek ve U dönüşü yapmak", ["Sağ şeritte gitmek", "Sinyal vererek şerit değiştirmek", "Dinlenme tesisine girmek"],
     "Otoyolda zorunlu haller dışında durmak, park etmek, geri gitmek ve U dönüşü yapmak yasaktır."),
    ("Otoyolda emniyet şeridi ne zaman kullanılır?", "Yalnızca arıza gibi zorunlu hallerde", ["Trafik sıkışınca ilerlemek için", "Öndeki aracı geçmek için", "Dinlenmek için"],
     "Emniyet şeridi zorunlu haller ve ambulans gibi geçiş üstünlüğü olan araçlar içindir; yol olarak kullanılmaz."),
    ("Kavşaklara ne kadar mesafe içinde duraklamak ve park etmek yasaktır?", "5 metre", ["50 metre", "1 metre", "100 metre"],
     "Kavşaklarda, yaya geçitlerinde, köprü ve tünellerde ve bunlara 5 metre mesafe içinde duraklamak ve park etmek yasaktır."),
    ("Otobüs durak yerlerine ne kadar mesafe içinde duraklamak yasaktır?", "15 metre", ["1 metre", "100 metre", "500 metre"],
     "Otobüs, troleybüs ve tramvay duraklarına 15 metre mesafe içinde duraklanamaz ve park edilemez."),
    ("“Çıkmaz yol” işaretinin bulunduğu yol nasıldır?", "Taşıtlar için ileride kapalıdır", ["Tek yönlüdür", "Otoyola bağlanır", "Yalnızca bisiklete açıktır"],
     "Çıkmaz yola ancak orada bir işiniz varsa girin; yolun diğer ucundan çıkılamaz."),
]
B_TF = [
    "Otoyol işaretleri [yeşil|mavi|sarı|kırmızı] zeminlidir",
    "Bilgi işaretleri genellikle [dikdörtgen|üçgen|sekizgen|daire] şeklindedir",
    "Kavşaklara [5|50|100|1] metre mesafe içinde park etmek yasaktır",
    "Otobüs duraklarına [15|1|100|500] metre mesafe içinde duraklamak yasaktır",
    "Otoyolda emniyet şeridi yalnızca [zorunlu hallerde|trafik sıkışınca|geçme yaparken|dinlenmek için] kullanılır",
    ("“Park etmek yasaktır” işaretinde yolcu indirmek için kısa süre durulabilir", "“Park etmek yasaktır” işaretinde yolcu indirmek de yasaktır"),
    ("“Duraklamak ve park etmek yasaktır” işaretinde hiç durulamaz", "“Duraklamak ve park etmek yasaktır” işaretinde dörtlü flaşörle durulabilir"),
    ("Park etme, duraklama süresini aşacak şekilde aracı bırakmaktır", "Park etme, yolcu indirmek için birkaç saniye durmaktır"),
    ("Otoyolda geri gitmek ve U dönüşü yapmak yasaktır", "Otoyolda çıkışı kaçıran sürücü emniyet şeridinde geri gidebilir"),
    ("“Tek yönlü yol” işaretinde taşıtlar yalnızca ok yönünde gidebilir", "“Tek yönlü yol” işaretinde motosikletler ters yöne gidebilir"),
    ("Yangın musluklarına 5 metre mesafe içinde park etmek yasaktır", "Yangın musluğunun hemen önüne park etmek serbesttir"),
    ("“Çıkmaz yol” işaretli yolun ileri ucu taşıtlara kapalıdır", "“Çıkmaz yol” işareti yolun otoyola bağlandığını gösterir"),
]

HALT = [("yolcu indirmek için bir dakika durmak, sürücü araçta", True),
        ("sürücü araçta, motor çalışırken arkadaşını beklemek için kısa süre durmak", True),
        ("aracı bırakıp alışveriş yapmaya gitmek", False),
        ("aracı bütün gece bırakmak", False),
        ("yolcu almak için kısa süre durmak", True),
        ("aracı bırakıp bir saat yemek yemek", False)]


def halt_scene(R, lv):
    k = R.choice(["park-yasak", "durak-park-yasak"])
    sit, is_stop = R.choice(HALT)
    allowed = (k == "park-yasak" and is_stop)
    a = "Evet, yapılabilir" if allowed else "Hayır, yapılamaz"
    w = ["Hayır, yapılamaz" if allowed else "Evet, yapılabilir", "Evet, dörtlü flaşör yanıyorsa", "Evet, yalnızca tatil günlerinde"]
    why = ("Bu bir duraklamadır, park değildir. “Park etmek yasaktır” işareti duraklamayı yasaklamaz." if allowed else
           ("“Duraklamak ve park etmek yasaktır” işareti hem duraklamayı hem parkı yasaklar." if k == "durak-park-yasak" else "Aracı bırakmak park etmektir ve burada yasaktır."))
    return item(S.one(k) + "Bu işaretin bulunduğu yerde %s mümkün mü?" % sit, a, w, why)


PLACE = [("bir kavşağa 3 metre mesafede", False), ("bir yaya geçidinin üzerinde", False), ("bir köprünün üzerinde", False), ("bir tünelin içinde", False),
         ("bir otobüs durağına 10 metre mesafede", False), ("bir yangın musluğunun 2 metre yakınında", False), ("bir garaj girişinin önünde", False),
         ("bir kavşağa 20 metre mesafede, yasak işareti olmayan yerde", True), ("park yeri işareti olan alanda", True),
         ("bir otobüs durağına 30 metre mesafede, yasak işareti olmayan yerde", True), ("bir demiryolu geçidinin üzerinde", False),
         ("tepe üstünde, görüşün kısıtlı olduğu yerde", False)]


def place_ok(R, lv):
    p, ok = R.choice(PLACE)
    a = "Evet, park edilebilir" if ok else "Hayır, park edilemez"
    w = ["Hayır, park edilemez" if ok else "Evet, park edilebilir", "Evet, dörtlü flaşör yakılırsa", "Evet, beş dakikadan kısa sürecekse"]
    return item("Aracını %s park etmek istiyorsun. Bu mümkün mü?" % p, a, w,
                "Kavşak, yaya geçidi, köprü, tünel ve demiryolu geçitlerinde ve bunlara 5 m mesafede; otobüs duraklarına 15 m, yangın musluklarına 5 m mesafede; "
                "garaj girişlerinin önünde ve görüşün kısıtlı olduğu yerlerde park edilmez.")


OTO = [("Otoyolda çıkışı kaçırdın.", "Bir sonraki çıkışa kadar devam etmek"),
       ("Otoyolda lastiğin patladı.", "Emniyet şeridine geçip dörtlü flaşörü yakmak, yansıtıcı üçgeni koymak"),
       ("Otoyolda uykun geldi.", "İlk dinlenme tesisine girip dinlenmek"),
       ("Otoyolda trafik sıkıştı ve emniyet şeridi boş.", "Kendi şeridinde beklemek; emniyet şeridini kullanmamak"),
       ("Otoyola giriş şeridindesin.", "Hızını otoyoldaki akışa uydurup boşluk bulunca katılmak"),
       ("Otoyolda en sol şeritte yavaş gidiyorsun ve arkandan araçlar geliyor.", "Sinyal verip sağdaki şeride geçmek")]


def oto(R, lv):
    sit, a = R.choice(OTO)
    w = pick3(R, [x[1] for x in OTO] + ["Emniyet şeridinde geri gitmek", "Orta refüjden U dönüşü yapmak", "Emniyet şeridinden hızla ilerlemek"], a)
    k = R.choice(["otoyol", "otoyol", "yon"])
    return item(S.one(k) + "%s Ne yapmalısın?" % sit, a, w,
                "Otoyolda geri gitmek, U dönüşü yapmak ve zorunlu hal dışında durmak yasaktır. Emniyet şeridi yalnızca zorunlu hallerde kullanılır.")


def dist_rule(R, lv):
    rows = [("bir kavşağa", 5), ("bir yaya geçidine", 5), ("bir otobüs durağına", 15), ("bir yangın musluğuna", 5), ("bir tünele", 5), ("bir demiryolu geçidine", 5)]
    p, d = R.choice(rows)
    x = R.choice([1, 2, 3, 4, 6, 8, 10, 12, 14, 16, 18, 20, 25])
    ok = x >= d
    a = "Evet, %d metre sınırının dışında" % d if ok else "Hayır, %d metre sınırının içinde" % d
    w = ["Hayır, %d metre sınırının içinde" % d if ok else "Evet, %d metre sınırının dışında" % d,
         "Evet, sınır yalnızca kamyonlar için", "Hayır, en az 50 metre uzakta olmalı"]
    return item("Aracını %s %d metre uzağa park etmek istiyorsun ve başka bir yasak işareti yok. Park edebilir misin?" % (p, x), a, w,
                "%s %d metre mesafe içinde park edilmez. Burada uzaklık %d metre." % (cap(p.replace("bir ", "")), d, x))


# ================================================================ ışıklı işaretler ve yer işaretlemeleri
M_QA = [
    ("Sarı ışık yandığında sürücü ne yapmalıdır?", "Güvenle durabiliyorsa kavşağa girmeden durmalıdır", ["Kırmızıya dönmeden geçmek için hızlanmalıdır", "Her durumda sert fren yapmalıdır", "Korna çalarak geçmelidir"],
     "Sarı ışık “dur, ışık değişiyor” demektir. Güvenle durulabiliyorsa durulur; dur çizgisine çok yakınsan dikkatle geçersin."),
    ("Kırmızı ve sarı ışık birlikte yanarsa ne anlama gelir?", "Yeşil yanmak üzere; hazırlan ama henüz hareket etme", ["Hemen hareket edebilirsin", "Işık arızalı; durmadan geç", "Kavşakta U dönüşü serbest"],
     "Kırmızı ve sarı birlikte yeşilin yanacağını bildirir. Hareket etmek için yeşil beklenir."),
    ("Yanıp sönen sarı ışık ne anlama gelir?", "Hızını azaltıp dikkatle geç", ["Mutlaka dur", "Geçmek yasak", "Işık yakında yeşil olacak"],
     "Yanıp sönen sarı ışık dikkat demektir; hız azaltılır ve dikkatle geçilir."),
    ("Yanıp sönen kırmızı ışık ne anlama gelir?", "Dur, yol ver, yol uygunsa geç", ["Hızını azaltmadan geç", "Kavşak kapalı; geri dön", "Yalnızca yayalar için"],
     "Yanıp sönen kırmızı ışıkta araç durdurulur; yol verilir ve yol uygunsa geçilir."),
    ("Trafik görevlisi kırmızı ışıkta sana “geç” işareti veriyor. Ne yapmalısın?", "Görevlinin işaretine uyup geçmelisin", ["Kırmızı ışık sönene kadar beklemelisin", "Önce korna çalmalısın", "Geri gitmelisin"],
     "Trafik görevlisinin işaretleri ışıklı işaretlerden, trafik işaret levhalarından ve yer işaretlemelerinden önce gelir."),
    ("Trafik kurallarına uyma sırası nasıldır?", "Görevli, ışıklı işaret, işaret levhası, yer işaretlemesi",
     ["Yer işaretlemesi, ışıklı işaret, görevli, levha", "Işıklı işaret, görevli, levha, yer işaretlemesi", "İşaret levhası, görevli, yer işaretlemesi, ışık"],
     "Önce trafik görevlisinin işaretine, sonra ışıklı işaretlere, sonra işaret levhalarına, en son yer işaretlemelerine uyulur."),
    ("Yolun ortasındaki düz (devamlı) çizgi ne anlama gelir?", "Çizginin üzerinden geçmek ve çizgiyi aşmak yasaktır", ["Güvenliyse aşılabilir", "Yalnızca gece aşılabilir", "Yalnızca motosikletler aşamaz"],
     "Düz çizgi aşılmaz; geçme veya sola dönüş için bile çizgiyi kesmemek gerekir."),
    ("Yolun ortasındaki kesik çizgi ne anlama gelir?", "Güvenliyse aşılabilir; geçme veya şerit değiştirme yapılabilir", ["Hiçbir zaman aşılamaz", "Yalnızca otobüsler aşabilir", "Dur çizgisi demektir"],
     "Kesik çizgi şeritleri ayırır ve güvenli olduğunda aşılabilir."),
    ("Taralı alan (zebra çizgili ada) ne anlama gelir?", "Bu alana girmek, durmak ve park etmek yasaktır", ["Yaya geçididir", "Park yeridir", "Otobüs durağıdır"],
     "Taralı alanlar trafiği yönlendirmek içindir; üzerine girilmez ve durulmaz."),
    ("Yeşil ışık yanarken kavşak dolu ve karşı tarafta yer yok. Ne yapılmalıdır?", "Kavşağa girmeyip yer açılana kadar beklemek", ["Kavşağa girip ortasında beklemek", "Korna çalarak öndekileri hızlandırmak", "Karşı şeride geçmek"],
     "Yeşil ışıkta bile karşıda yer yoksa kavşağa girilmez; aksi hâlde kavşak tıkanır."),
    ("Yeşil ışıkta sağa dönerken yaya geçidinde yayalar var. Ne yapılmalıdır?", "Yayalara yol verip sonra dönmek", ["Yayalar dursun diye korna çalmak", "Yayaların arkasından hızla dönmek", "Uzun farı yakıp dönmek"],
     "Dönüş yapan sürücü, gideceği yoldaki yaya geçidinde bulunan yayalara yol vermek zorundadır."),
]
M_TF = [
    "Trafik kurallarına uymada en önce [trafik görevlisinin işaretlerine|ışıklı işaretlere|işaret levhalarına|yer işaretlemelerine] uyulur",
    "Yer işaretlemeleri uyma sırasında [en sonda|en başta|ikinci sırada|üçüncü sırada] gelir",
    "Yanıp sönen sarı ışıkta sürücü [hızını azaltıp dikkatle geçer|mutlaka durur|geri döner|hızlanır]",
    "Yanıp sönen kırmızı ışıkta sürücü [durur, yol verir ve yol uygunsa geçer|hız kesmeden geçer|U dönüşü yapar|dörtlü flaşörü yakar]",
    "Kırmızı ve sarı birlikte yanınca [yeşil yanmak üzeredir|kırmızı yanmak üzeredir|ışık arızalıdır|kavşak kapanmıştır]",
    "Yolun ortasındaki [düz|kesik|sarı kesik|ince kesik] çizgi aşılamaz",
    ("Kesik çizgi güvenli olduğunda aşılabilir", "Kesik çizgi hiçbir zaman aşılamaz"),
    ("Çift çizgide senin tarafındaki çizgi kesikse, güvenliyse aşabilirsin", "Çift çizgide senin tarafındaki çizgi düz olsa bile aşabilirsin"),
    ("Taralı alana girmek ve orada durmak yasaktır", "Taralı alan, kısa süre park etmek için ayrılmış yerdir"),
    ("Yeşil ışıkta bile kavşak doluysa kavşağa girilmez", "Yeşil ışık yandıysa kavşak dolu olsa bile girmek gerekir"),
    ("Görevli kırmızı ışıkta “geç” işareti verirse görevliye uyulur", "Görevli işaret verse bile kırmızı ışıkta her zaman beklenir"),
    ("Dönen sürücü, gireceği yoldaki yaya geçidindeki yayalara yol verir", "Yeşil ışıkta dönen sürücüye yayalar yol vermek zorundadır"),
    ("Işıklı kavşaktaki enine düz çizgi dur çizgisidir", "Işıklı kavşaktaki enine düz çizgi park yeri sınırıdır"),
]

SCENE_Y = [(40, 50, "Dur çizgisinde durmak"), (35, 60, "Dur çizgisinde durmak"), (5, 50, "Güvenle duramayacağı için dikkatle geçmek"),
           (3, 60, "Güvenle duramayacağı için dikkatle geçmek"), (25, 40, "Dur çizgisinde durmak"), (2, 50, "Güvenle duramayacağı için dikkatle geçmek")]


def yellow(R, lv):
    d, v, a = R.choice(SCENE_Y)
    d2 = d + R.choice([0, 1, 2]) if d > 5 else d
    w = pick3(R, ["Dur çizgisinde durmak", "Güvenle duramayacağı için dikkatle geçmek", "Kırmızıya dönmeden hızlanarak geçmek",
                  "Dur çizgisini geçmişken sert fren yapmak", "Korna çalarak kavşağa girmek"], a)
    return item(S.light_svg([None, "on", None]) + "Aracın dur çizgisine %d m uzaktayken, %d km/sa hızla giderken ışık sarıya döndü. Ne yapmalısın?" % (d2, v), a, w,
                "Sarı ışıkta güvenle durulabiliyorsa durulur. Dur çizgisine çok yakınsan ve ani fren tehlikeliyse dikkatle geçilir.")


POL = [("Görevli kolunu dik olarak yukarı kaldırdı.", "Bütün araçlar durmaya hazırlanır"),
       ("Görevli yüzü sana dönük olarak duruyor.", "Durmak"),
       ("Görevli yan dönmüş ve kollarını yana açmış; sen onun sağ yanındasın.", "Kollara paralel yönde geçmek"),
       ("Görevli “dur” işareti veriyor, ışık ise yeşil.", "Durmak"),
       ("Görevli “geç” işareti veriyor, ışık ise kırmızı.", "Görevlinin işaretine uyup geçmek"),
       ("Görevli sırtı sana dönük olarak duruyor.", "Durmak")]


def police(R, lv):
    sit, a = R.choice(POL)
    w = pick3(R, ["Bütün araçlar durmaya hazırlanır", "Durmak", "Kollara paralel yönde geçmek", "Görevlinin işaretine uyup geçmek",
                  "Yalnızca ışıklı işarete uymak", "Korna çalıp beklemek"], a)
    return item("%s Sürücü ne yapmalıdır?" % sit, a, w,
                "Trafik görevlisinin yüzü veya sırtı dönük olan yönden gelenler durur; kollara paralel yönden gelenler geçer. Görevlinin işaretleri ışıklı işaretlerden önce gelir.")


SRC = [("trafik görevlisi", 4), ("ışıklı işaret", 3), ("işaret levhası", 2), ("yer işaretlemesi", 1)]
SAY = {"trafik görevlisi": ["“dur” işareti veriyor", "“geç” işareti veriyor"], "ışıklı işaret": ["kırmızı yanıyor", "yeşil yanıyor"],
       "işaret levhası": ["“Dur” işaretidir", "dönüşe izin veriyor"], "yer işaretlemesi": ["dur çizgisini gösteriyor", "ileri oku gösteriyor"]}


def conflict(R, lv):
    a, b = R.sample(SRC, 2)
    hi = a if a[1] > b[1] else b
    stop_hi = R.randrange(2)
    ia = 0 if (a is hi) == bool(stop_hi) else 1
    ib = 1 - ia
    sa, sb = SAY[a[0]][ia], SAY[b[0]][ib]
    ans = "%s" % cap(hi[0])
    w = [cap(x[0]) for x in SRC if x[0] != hi[0]]
    return item("Kavşakta %s %s; %s ise %s. Hangisine uyulur?" % (a[0], sa, b[0], sb), ans, w,
                "Uyma sırası: trafik görevlisi, ışıklı işaret, işaret levhası, yer işaretlemesi. Bu yüzden %s geçerlidir." % hi[0])


BOX = [("Yeşil yanıyor ve kavşağın karşısı boş.", "Kavşağa girip geçmek"),
       ("Yeşil yanıyor ama karşı tarafta araç kuyruğu kavşağa kadar uzanmış.", "Kavşağa girmeden yer açılmasını beklemek"),
       ("Sarı yanıyor ve öndeki araç kavşağın içinde durdu.", "Kavşağa girmemek"),
       ("Sola döneceksin ve karşıdan gelen araçları bekliyorsun; gideceğin yol boş.", "Kavşakta karşıdan gelenlere yol verip boşlukta dönmek")]


def box(R, lv):
    sit, a = R.choice(BOX)
    w = pick3(R, [x[1] for x in BOX] + ["Kavşağın ortasına girip orada beklemek", "Öndeki ilerlesin diye korna çalmak"], a)
    return item("Işıklı bir kavşağa geldin. %s Doğru davranış hangisidir?" % sit, a, w,
                "Karşıda yer yoksa yeşilde bile kavşağa girilmez. Sola dönen sürücü karşıdan düz gelen araçlara yol verir.")


ZEB = [("Bir anne çocuğuyla yaya geçidinden karşıya geçiyor.", "Durup yayaların geçmesini beklemek"),
       ("Çocuklar yaya geçidinin kenarında, geçmek üzereler.", "Hızını azaltıp durarak onlara yol vermek"),
       ("Yan şeritteki araç yaya geçidinin önünde durdu.", "Yavaşlamak; o aracın önünden yaya geçiyor olabilir"),
       ("Araçlar için yeşil yanıyor ama yaşlı bir yaya hâlâ geçidin ortasında.", "Yayanın geçmesini beklemek"),
       ("Beyaz bastonlu görme engelli bir kişi karşıya geçmek istiyor.", "Durup ona geçmesi için fırsat vermek")]


def zebra(R, lv):
    sit, a = R.choice(ZEB)
    w = pick3(R, [x[1] for x in ZEB] + ["Yayalar hızlansın diye korna çalmak", "Yaya geçidinin önünde duran aracı geçmek", "Yayaların arkasından durmadan geçmek"], a)
    return item(S.one("yaya-gecidi-b") + "%s Ne yapmalısın?" % sit, a, w,
                "Yaya geçitlerinde ve kavşaklarda geçmekte olan yayalara ilk geçiş hakkı verilir. Yaya geçidi önünde duran aracı geçmek tehlikelidir.")


OFF = [("Işıklar çalışmıyor ve kavşakta görevli yok.", "Hızını azaltıp levhalara ve geçiş hakkı kurallarına göre geçmek"),
       ("Işıklar sürekli yanıp sönen sarı yanıyor.", "Hızını azaltıp dikkatle geçmek"),
       ("Işıklar çalışmıyor, bir görevli trafiği yönetiyor.", "Görevlinin işaretine uymak"),
       ("Işıklar çalışmıyor ve kavşakta “Dur” levhası var.", "Durup yol verdikten sonra geçmek")]


def lamp_off(R, lv):
    sit, a = R.choice(OFF)
    w = pick3(R, [x[1] for x in OFF] + ["Kavşağa hız kesmeden girmek", "Işık düzelene kadar kavşağın ortasında beklemek"], a)
    return item("Bir kavşağa yaklaşıyorsun. %s Ne yapmalısın?" % sit, a, w,
                "Işıklar çalışmıyorsa görevliye, levhalara ve geçiş hakkı kurallarına uyulur. Yanıp sönen sarı “dikkat” demektir.")


ARROW = [("Kırmızı ışığın yanında sağa yeşil ok yanıyor; sağa döneceksin.", "Yayalara ve diğer araçlara yol vererek ok yönünde dönebilirsin"),
         ("Kırmızı ışık yanıyor, yeşil ok yok; sağa döneceksin.", "Yeşil ışığı beklemelisin"),
         ("Yeşil ışık yanıyor ama sola dönüş için ayrı bir kırmızı ok yanıyor; sola döneceksin.", "Sola dönmek için ok yeşile dönene kadar beklemelisin"),
         ("Kırmızı ışığın yanında sola yeşil ok yanıyor; düz gideceksin.", "Düz gitmek için kırmızı ışıkta beklemelisin")]


def arrows(R, lv):
    sit, a = R.choice(ARROW)
    w = pick3(R, [x[1] for x in ARROW] + ["Yol boşsa istediğin yöne geçebilirsin", "Korna çalarak dönebilirsin"], a)
    return item("%s Ne yapmalısın?" % sit, a, w,
                "Yeşil ok yalnızca gösterdiği yöne geçişe izin verir; geçerken yayalara yol verilir. Ok kırmızıysa o yöne gidilmez.")


UNITS = [
    U("tehlike-uyari-isaretleri", 1, "Tehlike uyarı işaretleri: viraj, kavşak, demiryolu geçidi, kaygan yol", "Tehlike uyarı işaretleri",
      "Ehliyet sınavı için tehlike uyarı işaretleri üzerine 1000 soru: virajlar, kavşaklar, demiryolu geçitleri, kaygan yol, okul geçidi ve reaksiyon mesafesi.",
      "Kırmızı kenarlı üçgen ilerideki tehlikeyi bildirir", "Tehlike uyarı işaretlerinin anlamı, ek levhalardaki uzaklık, demiryolu geçidinde davranış ve reaksiyon mesafesi hesabı.",
      "Karayolları Trafik Yönetmeliği'ndeki tehlike uyarı işaretleri ve tehlikeli yerlerde sürüş",
      ["<b>Tehlike uyarı işaretleri</b> kırmızı kenarlı beyaz üçgendir. Bir şeyi yasaklamaz; ilerideki <b>tehlikeyi</b> bildirir ve sürücüyü hazırlar.",
       "Yerleşim yeri dışında tehlikeli yerden <b>150–250 m</b>, yerleşim yeri içinde yaklaşık <b>50 m</b> önce konur. Ek levhadaki uzaklık tehlikeye olan mesafedir.",
       "<b>Demiryolu geçidinde</b> ilk geçiş hakkı trenindir. Işık yanarken veya bariyer inerken geçide girilmez; karşıda yer yoksa da girilmez."],
      [("Saatte 72 km hızla giderken yola bir inek çıkıyor. Frene 1 saniyede basarsan reaksiyon mesafesi ne olur?",
        ["72 km/sa = 72 ÷ 3,6 = saniyede 20 m", "1 saniyede araç 20 m gider"], "Yaklaşık 20 m")],
      ["Tehlike henüz görünmediği için hızı azaltmamak.", "Hayvandan kaçmak için direksiyonu sertçe kırmak.", "Karşı taraf tıkalıyken demiryolu geçidine girmek."],
      [("Tehlike uyarı işaretleri durmayı zorunlu kılar mı?", "Hayır. Bu işaretler tehlikeyi bildirir; sürücü dikkatini artırır ve gerekirse hızını azaltır."),
       ("Araç rayların üzerinde kalırsa ne yapılır?", "Önce bütün yolcular araçtan çıkarılıp raylardan uzaklaştırılır, sonra görevliler veya 112 aranır.")],
      dict(qa=T_QA, tf=T_TF, topic="tehlike uyarı işaretleri"),
      [(14, ctx(Q.meaning(T_), GEN)), (10, ctx(Q.action(T_), GEN)), (8, ctx(Q.name(T_), GEN)), (12, Q.pick(T_, ALL)), (8, Q.odd_kind(T_, ALL)),
       (6, Q.pair(T_)), (8, ctx(hazard, WX)), (12, ctx(t_dist, GEN)), (10, ctx(reaction, WX)), (12, ctx(rail, GEN)), (8, ctx(curve, WX))]),
    U("trafik-tanzim-isaretleri", 2, "Trafik tanzim işaretleri: dur, yol ver, yasaklar ve hız sınırları", "Trafik tanzim işaretleri",
      "Ehliyet sınavı için trafik tanzim işaretleri üzerine 1000 soru: dur, yol ver, girilmez, dönüş yasakları, mecburi yönler, ana yol ve hız sınırları.",
      "Kırmızı kenarlı daire yasaklar, mavi daire zorunlu kılar", "Dur ve yol ver işaretlerinin farkı, yasak ve mecburiyet işaretleri, ana yol ve otomobil için genel hız sınırları.",
      "Karayolları Trafik Yönetmeliği'ndeki trafik tanzim işaretleri ve otomobiller için hız sınırları",
      ["<b>Yasaklama ve kısıtlama</b> işaretlerinin çoğu kırmızı kenarlı beyaz dairedir. <b>Mecburiyet</b> işaretleri mavi zeminli dairedir.",
       "<b>Dur</b> işareti kırmızı sekizgendir; yol boş olsa bile tam durulur. <b>Yol ver</b> işareti ters üçgendir; ana yoldakilere yol verilir, gerekirse durulur.",
       "İşaret yoksa otomobil için genel hız sınırları: yerleşim yeri içinde <b>50</b>, dışında iki yönlü yolda <b>90</b>, bölünmüş yolda <b>110</b>, otoyolda <b>120</b> km/sa."],
      [("İşarette 70 yazıyor, hız göstergesi 85 km/sa gösteriyor. Hız sınırı aşılmış mı?", ["85 − 70 = 15", "Hız sınırı 15 km/sa aşılmış"], "Evet, aşılmış")],
      ["“Dur” işaretinde yol boş diye durmadan geçmek.", "Mavi mecburiyet işaretini bir öneri sanmak.", "Hız sınırı işareti yoksa sınır olmadığını düşünmek."],
      [("“Dur” ile “Yol ver” arasındaki fark nedir?", "“Dur” işaretinde her zaman tam durulur. “Yol ver” işaretinde yol verilir; ana yol boşsa durmadan geçilebilir."),
       ("Otomobil otoyolda en fazla kaç km/sa ile gidebilir?", "İşaretle başka bir sınır konmadıysa otomobil için otoyolda genel sınır saatte 120 km'dir.")],
      dict(qa=Z_QA, tf=Z_TF, topic="trafik tanzim işaretleri"),
      [(12, ctx(Q.meaning(Z_), GEN)), (10, ctx(Q.action(Z_), GEN)), (6, Q.name(Z_)), (10, Q.pick(Z_, ALL)), (5, Q.odd_kind(Z_, ALL)),
       (5, Q.pair(Z_)), (4, Q.group_of(ALL)), (4, Q.shape), (18, ctx(speed_scene, GEN)), (12, road_speed), (12, ctx(stop_give, GEN)),
       (10, ctx(mandatory, GEN))]),
    U("bilgi-ve-park-isaretleri", 3, "Bilgi, duraklama ve park işaretleri: otoyol, park yasakları, mesafeler", "Bilgi ve park işaretleri",
      "Ehliyet sınavı için bilgi işaretleri ile duraklama ve park etme işaretleri üzerine 1000 soru: otoyol, tek yönlü yol, park ve duraklama yasakları, yasak mesafeler.",
      "Park yasağında duraklamak serbest, durma yasağında değil", "Duraklama ile park etmenin farkı, park ve duraklama yasakları, kavşak ve durak mesafeleri, otoyol kuralları.",
      "Trafik bilgi işaretleri, duraklama ve park etme işaretleri ve kuralları (2918 sayılı Karayolları Trafik Kanunu madde 60–61)",
      ["<b>Bilgi işaretleri</b> mavi veya yeşil dikdörtgendir; otoyolla ilgili olanlar <b>yeşildir</b>.",
       "<b>Duraklama</b>, yolcu veya yük için kısa süre durmaktır. <b>Park</b>, aracı duraklama süresini aşacak şekilde bırakmaktır. “Park etmek yasaktır” işaretinde duraklanabilir.",
       "Kavşak, yaya geçidi, köprü, tünel ve demiryolu geçitlerinde ve bunlara <b>5 m</b> mesafede; otobüs duraklarına <b>15 m</b> mesafede duraklanmaz ve park edilmez."],
      [("Otobüs durağına 12 metre uzakta park edebilir misin?", ["Otobüs duraklarına 15 m mesafe içinde park edilmez", "12 m, 15 m sınırının içindedir"], "Hayır")],
      ["“Park etmek yasaktır” işaretinde yolcu indirmenin de yasak olduğunu sanmak.", "Otoyolda çıkışı kaçırınca geri gitmek.", "Trafik sıkışınca emniyet şeridinden ilerlemek."],
      [("Duraklama ile park etme arasındaki fark nedir?", "Duraklama, yolcu veya yük için kısa süre durmaktır. Park etme, aracı daha uzun süre bırakmaktır."),
       ("Otoyolda arıza olursa ne yapılır?", "Emniyet şeridine geçilir, dörtlü flaşör yakılır, yansıtıcı üçgen gelen sürücülerin göreceği bir yere konur ve yolcular bariyerin arkasında bekler.")],
      dict(qa=B_QA, tf=B_TF, topic="bilgi, duraklama ve park işaretleri"),
      [(12, ctx(Q.meaning(B_ + P_), GEN)), (10, ctx(Q.action(B_ + P_), GEN)), (6, Q.name(B_ + P_)), (10, Q.pick(B_ + P_, ALL)), (6, Q.odd_kind(B_ + P_, ALL)),
       (5, Q.pair(B_ + P_)), (4, Q.group_of(ALL)), (14, ctx(halt_scene, GEN)), (14, ctx(place_ok, GEN)), (12, ctx(oto, GEN)), (12, ctx(dist_rule, GEN))]),
    U("isikli-isaretler-ve-yer-isaretlemeleri", 4, "Işıklı işaretler ve yer işaretlemeleri: sarı ışık, görevli, çizgiler", "Işıklı işaretler ve yer işaretlemeleri",
      "Ehliyet sınavı için ışıklı işaretler, trafik görevlisinin işaretleri ve yer işaretlemeleri üzerine 1000 soru: sarı ışık, yanıp sönen ışıklar, yeşil ok, düz ve kesik çizgiler.",
      "Önce görevli, sonra ışık, sonra levha, en son çizgi", "Trafik ışıklarının anlamı, görevli işaretleri, uyma sırası, yeşil ok, kavşağa ne zaman girileceği ve düz ile kesik çizgiler.",
      "Işıklı trafik işaretleri, trafik görevlisinin işaretleri ve yer işaretlemeleri",
      ["<b>Sarı ışık</b> “dur, ışık değişiyor” demektir. <b>Kırmızı ve sarı birlikte</b> yeşilin yanacağını bildirir. <b>Yanıp sönen sarı</b> dikkat, <b>yanıp sönen kırmızı</b> dur ve yol ver demektir.",
       "Uyma sırası: <b>trafik görevlisi</b>, ışıklı işaret, işaret levhası, yer işaretlemesi. Görevlinin yüzü veya sırtı dönük olan yönden gelenler durur.",
       "<b>Düz çizgi</b> aşılmaz; <b>kesik çizgi</b> güvenliyse aşılabilir. Çift çizgide senin tarafındaki çizgiye göre davranılır. Taralı alana girilmez."],
      [("Işık yeşil ama görevli sana “dur” işareti veriyor. Ne yaparsın?", ["Işık ile görevli farklı şey söylüyor", "Görevlinin işareti önce gelir"], "Durursun")],
      ["Sarı ışıkta hızlanmak.", "Kırmızı ışıkta yeşil ok yokken sağa dönmek.", "Geçmek için yolun ortasındaki düz çizgiyi aşmak."],
      [("Kırmızı ışıkta sağa dönülebilir mi?", "Yalnızca sağa yeşil ok yanıyorsa veya bir işaret izin veriyorsa; yine de yayalara yol verilir."),
       ("Işıklar çalışmıyorsa ne yapılır?", "Hız azaltılır; varsa görevliye, yoksa levhalara ve geçiş hakkı kurallarına göre kavşak dikkatle geçilir.")],
      dict(qa=M_QA, tf=M_TF, topic="ışıklı işaretler ve yer işaretlemeleri", w_roman=2, w_count=2),
      [(10, ctx(Q.line_name, GEN)), (12, ctx(Q.lights, GEN)), (14, ctx(Q.centre, GEN)), (14, ctx(yellow, GEN)), (12, ctx(police, GEN)),
       (12, ctx(arrows, GEN)), (6, Q.shape), (12, ctx(conflict, GEN)), (10, ctx(box, GEN)), (12, ctx(zebra, GEN)), (10, ctx(lamp_off, WX))]),
]
