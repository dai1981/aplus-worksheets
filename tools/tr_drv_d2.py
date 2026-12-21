# -*- coding: utf-8 -*-
"""Ehliyet sınavı 2. bölüm: hız ve takip mesafesi, kavşaklar ve geçiş hakkı, geçme ve otoyol, gece-hava koşulları ve çevre (drv.py tr trafik-ve-cevre-bilgisi)."""
import drv
import tr_drv_signs as S
import tr_drv_q as Q
from sci_common import item
from us_dmv import near
from tr_drv_d1 import ctx, pick3, dec, GEN, WX, SPEEDS

cap, dot = Q.cap, Q.dot


def U(*a, **k):
    return drv.U("tr", *a, **k)


def wl(R, vals, a, fmt):
    out = []
    for v in vals:
        s = fmt(v)
        if s != fmt(a) and s not in out:
            out.append(s)
    R.shuffle(out)
    return out[:3] if len(out) >= 3 else None


# ================================================================ hız ve takip mesafesi
H_QA = [
    ("Takip mesafesi en az ne kadar olmalıdır?", "Hızın yarısı kadar metre (örneğin 80 km/sa için 40 m)", ["Hızın onda biri kadar metre", "Her hızda 5 m", "Hız kadar kilometre"],
     "Sürücü kurslarında öğretilen kurala göre takip mesafesi, hızın yarısı kadar metreden az olmamalıdır. Islak yolda daha da artırılır."),
    ("“İki saniye kuralı” neyi ölçer?", "Öndeki araçla aradaki zaman mesafesini", ["Frene basma süresini", "Kavşakta bekleme süresini", "Şerit değiştirme süresini"],
     "Öndeki araç bir noktayı geçtikten sonra sen aynı noktaya en az iki saniyede varmalısın; ıslak yolda bu süre artırılır."),
    ("Duruş mesafesi neyin toplamıdır?", "Reaksiyon mesafesi ile fren mesafesinin", ["Takip mesafesi ile reaksiyon mesafesinin", "Fren mesafesi ile araç boyunun", "Hız ile sürenin"],
     "Sürücü tehlikeyi görüp frene basana kadar araç reaksiyon mesafesini, frene basıldıktan sonra fren mesafesini gider."),
    ("Hız iki katına çıkarsa fren mesafesi yaklaşık ne olur?", "Dört katına çıkar", ["Aynı kalır", "İki katına çıkar", "Yarıya iner"],
     "Fren mesafesi hızın karesiyle artar: hız 2 kat olursa fren mesafesi yaklaşık 4 kat olur."),
    ("Islak yolda fren mesafesi nasıl değişir?", "Uzar", ["Kısalır", "Değişmez", "Yarıya iner"],
     "Islak, karlı veya buzlu yolda lastikler daha az tutunur; fren mesafesi uzar. Bu yüzden hız azaltılır, takip mesafesi artırılır."),
    ("Otomobil için yerleşim yeri içindeki genel hız sınırı nedir?", "50 km/sa", ["30 km/sa", "70 km/sa", "90 km/sa"],
     "İşaretle başka bir sınır konmadıysa otomobil yerleşim yeri içinde en fazla 50 km/sa ile gidebilir."),
    ("Otomobil için bölünmüş yoldaki genel hız sınırı nedir?", "110 km/sa", ["90 km/sa", "120 km/sa", "130 km/sa"],
     "Otomobiller bölünmüş yollarda en fazla 110 km/sa, otoyolda 120 km/sa ile gidebilir."),
    ("Hız sınırı ne zaman sınırın altında gidilmesini gerektirir?", "Hava, yol ve trafik koşulları kötü olduğunda", ["Hiçbir zaman", "Yalnızca polis görünce", "Yalnızca otoyolda"],
     "Hız sınırı en yüksek hızdır. Yağmur, sis, kar, yoğun trafik veya kötü yolda daha yavaş gidilmesi gerekir."),
    ("Çok yavaş gitmek neden tehlikeli olabilir?", "Trafiğin akışını bozar ve arkadakileri tehlikeli geçmeye zorlar", ["Hiçbir zaman tehlikeli değildir", "Yakıtı artırır, başka sorun yoktur", "Lastikleri çabuk aşındırır"],
     "Gereksiz yere çok yavaş gitmek trafiği engeller; arkadaki sürücüler tehlikeli geçme yapabilir."),
    ("Yorgun sürücünün reaksiyon süresi nasıl değişir?", "Uzar; bu yüzden reaksiyon mesafesi de uzar", ["Kısalır", "Değişmez", "Sıfıra iner"],
     "Yorgunluk, alkol ve dikkat dağınıklığı reaksiyon süresini uzatır; araç frene basılana kadar daha çok yol alır."),
]
H_TF = [
    "Takip mesafesi en az hızın [yarısı|onda biri|dörtte biri|iki katı] kadar metre olmalıdır",
    "Saatte 80 km hızla giden otomobil için takip mesafesi en az [40|8|20|160] metredir",
    "Duruş mesafesi, reaksiyon mesafesi ile [fren mesafesinin|takip mesafesinin|araç boyunun|şerit genişliğinin] toplamıdır",
    "Hız iki katına çıkınca fren mesafesi yaklaşık [dört|iki|bir buçuk|on] katına çıkar",
    "Otomobil için otoyoldaki genel hız sınırı [120|90|110|150] km/sa'tir",
    "Otomobil için yerleşim yeri dışındaki iki yönlü yolda genel hız sınırı [90|50|110|120] km/sa'tir",
    "Islak yolda fren mesafesi [uzar|kısalır|değişmez|yarıya iner]",
    ("Hız sınırı, koşullar iyi olduğunda gidilebilecek en yüksek hızdır", "Hız sınırı, her koşulda gidilmesi gereken hızdır"),
    ("Yorgunluk reaksiyon süresini uzatır", "Yorgunluk reaksiyon süresini kısaltır"),
    ("Sis veya yağmurda takip mesafesi artırılmalıdır", "Sis veya yağmurda öndeki aracın stop lambalarını görmek için yaklaşmak gerekir"),
    ("Hız arttıkça sürücünün görüş alanı daralır", "Hız arttıkça sürücünün görüş alanı genişler"),
    ("Gereksiz yere çok yavaş gitmek de trafiği tehlikeye sokabilir", "Ne kadar yavaş gidilirse her zaman o kadar güvenlidir"),
]


def follow_half(R, lv):
    v = R.choice([40, 50, 60, 70, 80, 90, 100, 110, 120])
    a = v // 2
    if R.random() < 0.5:
        w = wl(R, [v // 10, v, v * 2, a + 10, a - 10, v // 4], a, lambda x: "%d m" % x)
        if not w:
            return None
        return item("Saatte %d km hızla gidiyorsun. Takip mesafesi en az kaç metre olmalıdır?" % v, "%d m" % a, w,
                    "Takip mesafesi en az hızın yarısı kadar metre olmalıdır: %d ÷ 2 = %d m." % (v, a))
    gap = R.choice([a - 20, a - 10, a - 5, a, a + 10, a + 20])
    gap = max(5, gap)
    ok = gap >= a
    ans = "Evet, en az %d m yeterlidir" % a if ok else "Hayır, en az %d m olmalıdır" % a
    w = ["Hayır, en az %d m olmalıdır" % a if ok else "Evet, en az %d m yeterlidir" % a, "Evet, %d m her hızda yeterlidir" % gap, "Hayır, en az %d m olmalıdır" % v]
    return item("Saatte %d km hızla giderken öndeki araçla aranda %d m var. Bu mesafe yeterli mi?" % (v, gap), ans, w,
                "Kurala göre takip mesafesi en az %d ÷ 2 = %d m olmalıdır. Aradaki %d m %s." % (v, a, gap, "yeterlidir" if ok else "yetersizdir"))


def two_sec(R, lv):
    v = R.choice([36, 54, 72, 90, 108])
    t = R.choice([2, 2, 3, 4])
    d = round(v / 3.6 * t)
    w = wl(R, [round(v / 3.6), v * t, d // 2, d + 20, round(v / 10 * t), d - 10], d, lambda x: "Yaklaşık %d m" % x)
    if not w:
        return None
    cond = {2: "Kuru yolda", 3: "Yağmurda", 4: "Islak ve karanlık yolda"}[t]
    return item("%s öndeki araçla aranda %d saniye bırakmak istiyorsun. Hızın %d km/sa ise bu kaç metreye denk gelir?" % (cond, t, v),
                "Yaklaşık %d m" % d, w, "%d km/sa = saniyede %s m (%d ÷ 3,6). %d saniyede yaklaşık %d m gidilir." % (v, dec(v / 3.6), v, t, d))


def stop_sum(R, lv):
    r = R.choice([10, 12, 14, 15, 17, 20, 22, 25, 28, 30])
    b = R.choice([8, 12, 15, 18, 20, 25, 32, 40, 45, 50, 60])
    a = r + b
    w = wl(R, [abs(b - r), r, b, a + 10, a * 2, a - 5], a, lambda x: "%d m" % x)
    if not w:
        return None
    if R.random() < 0.5:
        return item("Reaksiyon mesafesi %d m, fren mesafesi %d m. Duruş mesafesi kaç metredir?" % (r, b), "%d m" % a, w,
                    "Duruş mesafesi = reaksiyon mesafesi + fren mesafesi = %d + %d = %d m." % (r, b, a))
    w = wl(R, [a, r + 5, abs(a - r - 7), b + 10, b - 5], b, lambda x: "%d m" % x)
    if not w:
        return None
    return item("Duruş mesafesi %d m, reaksiyon mesafesi %d m. Fren mesafesi kaç metredir?" % (a, r), "%d m" % b, w,
                "Fren mesafesi = duruş mesafesi − reaksiyon mesafesi = %d − %d = %d m." % (a, r, b))


def brake_scale(R, lv):
    d0 = R.choice([5, 6, 8, 10, 12, 15, 20])
    v0 = R.choice([30, 40, 50, 60])
    k = R.choice([2, 2, 3])
    a = d0 * k * k
    w = wl(R, [d0 * k, d0 + k, d0 * k * 3, a + d0, d0], a, lambda x: "Yaklaşık %d m" % x)
    if not w:
        return None
    return item("Kuru yolda %d km/sa hızla fren mesafesi yaklaşık %d m. Aynı yolda %d km/sa hızla fren mesafesi yaklaşık ne olur?" % (v0, d0, v0 * k),
                "Yaklaşık %d m" % a, w,
                "Fren mesafesi hızın karesiyle artar. Hız %d katına çıkınca fren mesafesi %d × %d = %d katına çıkar: %d × %d = %d m." % (k, k, k, k * k, d0, k * k, a))


COND = [("Yağmur başladı ve yol ıslak.", "Hızını azaltıp takip mesafesini artırmak"),
        ("Yolda yoğun sis var, görüş 50 metrenin altında.", "Hızını çok azaltıp kısa farları ve sis farlarını yakmak"),
        ("Yol buzlu ve kaygan.", "Ani hareketlerden kaçınıp çok yavaş gitmek"),
        ("Önünde yük taşıyan bir kamyon gidiyor ve görüşünü kapatıyor.", "Takip mesafesini artırıp yolu daha iyi görmek"),
        ("Yorgunsun ve gözlerin kapanıyor.", "Güvenli bir yerde durup dinlenmek"),
        ("Yaya geçidi olan dar bir mahalle sokağındasın.", "Sınırın altında, her an durabilecek hızla gitmek")]


def cond(R, lv):
    sit, a = R.choice(COND)
    w = pick3(R, [x[1] for x in COND] + ["Hız sınırına kadar hızlanmak", "Öndeki araca yaklaşıp onu izlemek", "Uzun farları yakıp hızlanmak"], a)
    return item("%s Ne yapmalısın?" % sit, a, w, "Hız sınırı en yüksek hızdır; koşullar kötüleştikçe hız azaltılır ve takip mesafesi artırılır.")


def road_speed(R, lv):
    road, v = R.choice(SPEEDS)
    w = ["%d km/sa" % x for x in (30, 50, 70, 90, 110, 120, 130) if x != v]
    R.shuffle(w)
    return item("İşaret yoksa otomobil %s en fazla kaç km/sa hızla gidebilir?" % road, "%d km/sa" % v, w[:3],
                "Otomobil için genel hız sınırları: yerleşim yeri içinde 50, yerleşim yeri dışındaki iki yönlü yolda 90, bölünmüş yolda 110, otoyolda 120 km/sa.")


# ================================================================ kavşaklar ve geçiş hakkı
K_QA = [
    ("Kontrolsüz kavşakta ilk geçiş hakkı kimindir?", "Sağdan gelen aracın", ["Soldan gelen aracın", "Daha büyük aracın", "Kavşağa en hızlı gelenin"],
     "Trafik görevlisi, ışık veya işaret yoksa (kontrolsüz kavşak) sağdan gelen araca ilk geçiş hakkı verilir."),
    ("Dönel kavşakta ilk geçiş hakkı kimindir?", "Kavşak içinde dönmekte olan aracın", ["Kavşağa girmek isteyen aracın", "Sağdan gelen aracın", "Kamyonların"],
     "Dönel kavşaklarda kavşak içindeki araçlar önceliklidir; kavşağa girecek sürücü onlara yol verir."),
    ("Tali yoldan ana yola çıkan sürücü ne yapmalıdır?", "Ana yoldaki araçlara yol vermelidir", ["Korna çalıp hemen çıkmalıdır", "Ana yoldakiler kendisine yol vermelidir", "Hızlanarak araya girmelidir"],
     "Ana yol üzerindeki araçlar tali yoldan gelenlere göre önceliklidir."),
    ("Kavşakta sola dönecek sürücü kime yol vermelidir?", "Karşı yönden düz gelen veya sağa dönen araçlara", ["Kimseye", "Yalnızca kamyonlara", "Arkasındaki araçlara"],
     "Sola dönen sürücü, karşıdan gelen düz giden veya sağa dönen araçlara ilk geçiş hakkını verir."),
    ("Sağa dönüş yapacak sürücü hangi şeridi kullanmalıdır?", "En sağ şeridi", ["En sol şeridi", "Orta şeridi", "Herhangi bir şeridi"],
     "Sağa dönüş en sağ şeritten, sola dönüş en sol şeritten yapılır; dönüşten önce sinyal verilir ve şerit erkenden seçilir."),
    ("Ambulans sesli ve ışıklı uyarı vererek geliyor. Sürücü ne yapmalıdır?", "Yolu açıp sağa yanaşmalı, gerekirse durmalıdır", ["Hızlanıp önünden kaçmalıdır", "Olduğu yerde sol şeritte durmalıdır", "Ambulansın arkasından yakın takip etmelidir"],
     "Geçiş üstünlüğü olan araçlar (ambulans, itfaiye, polis) sesli ve ışıklı uyarı verirken diğer sürücüler yolu açar, sağa yanaşır ve gerekirse durur."),
    ("Geçiş üstünlüğü olan araçlar hangileridir?", "Ambulans, itfaiye ve görevdeki polis araçları", ["Otobüsler ve kamyonlar", "Taksiler", "Belediye otobüsleri"],
     "Ambulans, itfaiye, görevli polis araçları gibi araçlar sesli ve ışıklı uyarı verirken geçiş üstünlüğüne sahiptir."),
    ("Dönen sürücü yaya geçidinde yaya görürse ne yapar?", "Yayaya yol verir", ["Yaya beklemelidir", "Korna çalarak geçer", "Yayanın önünden hızla geçer"],
     "Kavşaklarda dönüş yapan sürücü, gireceği yoldaki yaya geçidinde bulunan yayalara ilk geçiş hakkı verir."),
    ("Dönüşten önce sinyal ne zaman verilmelidir?", "Dönüşten yeterince önce, diğer sürücülerin fark edeceği şekilde", ["Dönüşün tam ortasında", "Dönüş bittikten sonra", "Sinyal vermek zorunlu değildir"],
     "Sinyal, şerit değiştirmeden ve dönmeden yeterince önce verilir ve işlem bitince kapatılır."),
    ("Işıklı kavşakta yeşil yanarken kavşak içinde trafik sıkışıksa ne yapılır?", "Kavşağa girilmez", ["Kavşağa girip beklenir", "Korna çalınır", "Karşı şeride geçilir"],
     "Kavşak içinde durmak zorunda kalacaksan yeşil ışıkta bile kavşağa girmezsin."),
]
K_TF = [
    "Kontrolsüz kavşakta ilk geçiş hakkı [sağdan gelen|soldan gelen|büyük olan|hızlı olan] araca verilir",
    "Dönel kavşakta ilk geçiş hakkı [kavşak içindeki|kavşağa girecek|sağdan gelen|soldan gelen] araçlarındır",
    "Sağa dönüş [en sağ|en sol|orta|herhangi bir] şeritten yapılır",
    "Sola dönüş [en sol|en sağ|emniyet|herhangi bir] şeritten yapılır",
    "Ambulans sesli ve ışıklı uyarı verirken sürücü [sağa yanaşıp yol verir|hızlanır|sol şeritte durur|ambulansı yakından izler]",
    ("Tali yoldan gelen sürücü ana yoldaki araçlara yol verir", "Ana yoldaki sürücü tali yoldan gelen araçlara yol verir"),
    ("Sola dönen sürücü karşıdan düz gelen araca yol verir", "Karşıdan düz gelen sürücü sola dönecek araca yol verir"),
    ("Dönen sürücü, gireceği yoldaki yaya geçidinde bulunan yayalara yol verir", "Yeşil ışıkta dönen sürücüye yayalar yol vermek zorundadır"),
    ("Kavşağa yaklaşırken hız azaltılır ve dikkat artırılır", "Kavşağa yaklaşırken hızlanarak çabuk geçmek daha güvenlidir"),
    ("Kavşak içinde durmak zorunda kalacaksan kavşağa girmezsin", "Yeşil yanıyorsa kavşak dolu olsa bile kavşağa girmen gerekir"),
    ("Dönüşten önce şerit erkenden seçilir ve sinyal verilir", "Dönüşte sinyal yalnızca gece verilir"),
    ("Geçiş üstünlüğü olan araç sesli ve ışıklı uyarı verirken önceliklidir", "Ambulans uyarı verse bile kavşakta sıra beklemelidir"),
]

VEH = ["kırmızı otomobil", "mavi kamyonet", "beyaz minibüs", "gri otomobil", "yeşil kamyon", "siyah cip", "sarı taksi", "turuncu otobüs"]
PRI = [("A ana yolda gidiyor, B tali yoldan ana yola çıkıyor.", "A"),
       ("A dönel kavşağın içinde dönüyor, B kavşağa girmek üzere.", "A"),
       ("Kontrolsüz bir kavşakta B, A'nın sağından geliyor.", "B"),
       ("Kontrolsüz bir kavşakta A, B'nin sağından geliyor.", "A"),
       ("A sola dönecek, B karşı yönden düz geliyor.", "B"),
       ("B sola dönecek, A karşı yönden düz geliyor.", "A"),
       ("A'nın önünde “Yol ver” işareti var, B ana yolda.", "B"),
       ("B'nin önünde “Dur” işareti var, A ana yolda.", "A")]


def priority(R, lv):
    sit, who = R.choice(PRI)
    va, vb = R.sample(VEH, 2)
    a = "A (%s)" % va if who == "A" else "B (%s)" % vb
    other = "B (%s)" % vb if who == "A" else "A (%s)" % va
    w = [other, "İkisi aynı anda geçer", "Korna çalan geçer"]
    return item("A: %s, B: %s. %s İlk geçiş hakkı hangisinindir?" % (va, vb, sit), a, w,
                "Ana yoldaki tali yoldakine, dönel kavşak içindeki girecek olana, kontrolsüz kavşakta sağdan gelen öbürüne, "
                "düz giden sola dönene göre önceliklidir.")


EMR = [("Arkadan sesli ve ışıklı uyarı veren bir ambulans geliyor.", "Sağa yanaşıp yol vermek, gerekirse durmak"),
       ("Kırmızı ışıkta bekliyorsun ve arkadan itfaiye aracı uyarı vererek geliyor.", "Güvenliyse kavşağı tehlikeye sokmadan hafifçe kenara çekilip yol açmak"),
       ("Otoyolda trafik sıkıştı ve arkadan ambulans geliyor.", "Emniyet şeridini boş bırakıp kendi şeridinde kenara yanaşmak"),
       ("Karşı yönden uyarı veren bir polis aracı geliyor.", "Hızını azaltıp gerekirse sağa yanaşmak"),
       ("Ambulans geçtikten sonra yolu boşaldı.", "Ambulansı yakından izlemeden normal sürüşe dönmek")]


def emergency(R, lv):
    sit, a = R.choice(EMR)
    w = pick3(R, [x[1] for x in EMR] + ["Ambulansın arkasına takılıp hızlı gitmek", "Olduğu yerde sol şeritte durmak", "Hızlanıp ambulansın önünden kaçmak"], a)
    return item("%s Ne yapmalısın?" % sit, a, w,
                "Geçiş üstünlüğü olan araçlar uyarı verirken diğer sürücüler yolu açar, sağa yanaşır ve gerekirse durur; ama kavşakta tehlikeli hareket yapmaz.")


TURN = [("Sağa döneceksin ve yol iki şeritli.", "Önceden sağ şeride geçip sinyal vermek"),
        ("Sola döneceksin ve yol iki şeritli.", "Önceden sol şeride geçip sinyal vermek"),
        ("Dönüş yaptığın yolun yaya geçidinde yayalar var.", "Yayaların geçmesini beklemek"),
        ("Sağa dönerken sağ tarafında bir bisikletli gidiyor.", "Bisikletliyi kollayıp önce onun geçmesine izin vermek"),
        ("Dönüşünü yaptın ve sinyalin hâlâ yanıyor.", "Sinyali kapatmak")]


def turning(R, lv):
    sit, a = R.choice(TURN)
    w = pick3(R, [x[1] for x in TURN] + ["Son anda şerit değiştirip dönmek", "Korna çalıp hızla dönmek", "Sinyal vermeden dönmek"], a)
    return item("%s Doğru davranış hangisidir?" % sit, a, w, "Dönüş için şerit erkenden seçilir, sinyal verilir; yaya ve bisikletlilere yol verilir, dönüş bitince sinyal kapatılır.")


# ================================================================ geçme, şerit ve otoyol
G_QA = [
    ("Öndeki araç hangi taraftan geçilir?", "Soldan", ["Sağdan", "Emniyet şeridinden", "Her iki taraftan da serbestçe"],
     "Türkiye'de trafik sağdan aktığı için geçme soldan yapılır. Sağdan geçme ancak öndeki araç sola döneceğini belirtip sola yanaşmışsa serbesttir."),
    ("Hangi yerde öndeki aracı geçmek yasaktır?", "Görüşün yetersiz olduğu tepe üstlerinde ve virajlarda", ["Düz ve görüşü açık yolda", "Kesik çizgili yolda", "Geniş ve boş yolda"],
     "Tepe üstleri, virajlar, kavşaklar, yaya geçitleri, demiryolu geçitleri, köprü ve tüneller gibi yerlerde geçme yapılmaz."),
    ("Geçilmekte olan sürücü ne yapmalıdır?", "Sağa yanaşıp hızını artırmamalıdır", ["Hızını artırmalıdır", "Sola kayıp yolu kapatmalıdır", "Fren yapıp birden durmalıdır"],
     "Geçilen sürücü, geçen aracın güvenle önüne geçebilmesi için hızını artırmaz ve mümkünse sağa yanaşır."),
    ("Geçme yapmadan önce neye dikkat edilir?", "Karşı şeridin yeterince uzun boş olmasına ve arkadan geçen araç olmamasına", ["Yalnızca öndeki aracın rengine", "Yalnızca radyonun sesine", "Hiçbir şeye; hızlanmak yeterlidir"],
     "Geçmeden önce aynalar kontrol edilir, karşı şerit boş olmalı, sinyal verilmeli ve geçiş için yeterli mesafe olmalıdır."),
    ("Çok şeritli yolda sol şerit ne için kullanılır?", "Geçme için", ["Yavaş gitmek için", "Duraklamak için", "Park etmek için"],
     "Çok şeritli yollarda sağ şerit normal sürüş içindir; sol şerit geçmek için kullanılır ve geçmeden sonra sağa dönülür."),
    ("Otoyola giriş şeridinde nasıl davranılır?", "Hız otoyoldaki akışa uydurulur ve boşluk bulununca katılınır", ["Giriş şeridinin sonunda durulur", "Akış durana kadar korna çalınır", "Doğrudan sol şeride geçilir"],
     "Hızlanma şeridinde hız artırılır, sinyal verilir ve otoyoldaki araçları engellemeden katılınır."),
    ("Otoyolda hangisi serbesttir?", "Sağ şeritte akışa uygun hızla gitmek", ["Geri gitmek", "U dönüşü yapmak", "Emniyet şeridinde dinlenmek"],
     "Otoyolda geri gitmek, U dönüşü yapmak ve zorunlu hal dışında durmak yasaktır."),
    ("Kimler otoyola giremez?", "Yayalar, bisikletler ve traktörler", ["Otomobiller", "Otobüsler", "Kamyonetler"],
     "Otoyollar yalnızca motorlu taşıtlar içindir; yaya, bisiklet, motorsuz araç ve traktörler giremez."),
    ("Geçme için verilen sinyal ne zaman kapatılır?", "Geçme bitip kendi şeridine dönünce", ["Geçmeye başlarken", "Hiç kapatılmaz", "Ertesi kavşakta"],
     "Sinyal, geçme veya şerit değiştirme bitince kapatılır; yanık kalırsa diğer sürücüleri yanıltır."),
    ("Öndeki araç sola dönmek için sola yanaşmış ve sinyal veriyor. Nasıl geçilebilir?", "Sağından güvenle geçilebilir", ["Hiçbir şekilde geçilemez", "Solundan, karşı şeritten geçilir", "Korna çalıp beklenir"],
     "Sola döneceğini belirtip sola yanaşan aracı sağdan geçmek serbesttir."),
]
G_TF = [
    "Öndeki araç normalde [soldan|sağdan|emniyet şeridinden|kaldırımdan] geçilir",
    "Çok şeritli yolda sol şerit [geçme|park etme|duraklama|yavaş gitme] için kullanılır",
    "Geçilmekte olan sürücü hızını [artırmamalıdır|artırmalıdır|iki katına çıkarmalıdır|sıfıra indirmelidir]",
    "Otoyola [bisiklet|otomobil|otobüs|kamyon] ile girilemez",
    ("Tepe üstlerinde ve virajlarda geçme yapmak yasaktır", "Tepe üstlerinde geçme yapmak, karşıdan araç görünmüyorsa serbesttir"),
    ("Yaya geçitlerinde ve kavşaklarda geçme yapılmaz", "Yaya geçidinde geçme yapmak, yaya yoksa her zaman güvenlidir"),
    ("Sola dönmek için sola yanaşmış aracı sağdan geçmek serbesttir", "Sola dönmek için yanaşmış aracı karşı şeritten geçmek zorunludur"),
    ("Geçmeden önce aynalar kontrol edilir ve sinyal verilir", "Geçmeden önce sinyal vermek gereksizdir"),
    ("Otoyolda geri gitmek ve U dönüşü yapmak yasaktır", "Otoyolda çıkışı kaçıran sürücü emniyet şeridinde geri gidebilir"),
    ("Emniyet şeridi yalnızca zorunlu hallerde kullanılır", "Emniyet şeridi trafik sıkışınca ilerlemek için kullanılabilir"),
    ("Tünel ve köprülerde geçme yapılmaz", "Tünellerde geçme yapmak gündüz serbesttir"),
    ("Geçme bitince sinyal kapatılıp sağ şeride dönülür", "Geçme bitince sol şeritte kalmaya devam edilir"),
]

VIS = [("görüşün açık olduğu düz bir yolda", True), ("bir tepenin üstüne yaklaşırken", False), ("keskin bir virajda", False),
       ("bir kavşağın hemen önünde", False), ("bir yaya geçidinin önünde", False), ("bir köprünün üzerinde", False), ("bir tünelin içinde", False),
       ("bir demiryolu geçidine yaklaşırken", False)]
LINE = [("yol ortasında kesik çizgi var", True), ("yol ortasında düz çizgi var", False), ("“Öndeki taşıtı geçmek yasaktır” işareti var", False)]
ONC = [("karşı şerit uzun bir mesafe boyunca boş", True), ("karşıdan bir kamyon yaklaşıyor", False)]
SLOW = ["yavaş giden bir traktör", "yavaş giden bir kamyon", "yük taşıyan bir pikap", "yavaş giden bir otobüs"]


def ov_decide(R, lv):
    v, vok = R.choice(VIS)
    l, lok = R.choice(LINE)
    o, ook = R.choice(ONC)
    ok = vok and lok and ook
    a = "Evet, aynaları kontrol edip sinyal vererek geçebilir" if ok else "Hayır, geçmemelidir"
    w = ["Hayır, geçmemelidir" if ok else "Evet, aynaları kontrol edip sinyal vererek geçebilir", "Evet, korna çalarak hızlıca geçebilir", "Evet, sağdan geçebilir"]
    why = []
    if not vok:
        why.append("Bu yerde (%s) geçme yapılmaz." % v)
    if not lok:
        why.append("%s; bu durumda geçilmez." % cap(l))
    if not ook:
        why.append("Karşı şerit boş değil.")
    return item("Önünde %s var. %s gidiyorsun, %s ve %s. Geçebilir misin?" % (R.choice(SLOW), cap(v), l, o), a, w,
                " ".join(why) if why else "Görüş açık, çizgi kesik ve karşı şerit boş: güvenle geçilebilir.")


def ov_time(R, lv):
    dv = R.choice([10, 15, 18, 20, 30, 36])
    L = R.choice([30, 40, 45, 50, 60, 72, 90])
    t = L / (dv / 3.6)
    a = "Yaklaşık %s saniye" % dec(t, 1).replace(",0", "")
    w = wl(R, [L / dv, t / 2, t * 2, L / 3.6, t + 5], t, lambda x: "Yaklaşık %s saniye" % dec(x, 1).replace(",0", ""))
    if not w:
        return None
    return item("Öndeki aracı geçmek için ondan %d km/sa daha hızlı gidiyorsun. Geçmeyi bitirmek için ona göre %d m daha yol alman gerekiyor. "
                "Geçme yaklaşık kaç saniye sürer?" % (dv, L), a, w,
                "Hız farkı %d km/sa = saniyede %s m. %d m ÷ %s m/sn ≈ %s saniye. Bu süre boyunca karşı şeridin boş kalması gerekir."
                % (dv, dec(dv / 3.6), L, dec(dv / 3.6), dec(t, 1).replace(",0", "")))


BEING = [("Arkadaki araç seni geçmek için sinyal verdi.", "Hızını artırmamak ve sağa yanaşmak"),
         ("Seni geçen araç önüne girerken mesafe azaldı.", "Gazı bırakıp arayı açmak"),
         ("Arkandaki araç çok yakın takip ediyor ve geçmek istiyor.", "Sağa yanaşıp geçmesine izin vermek"),
         ("Karşıdan araç gelirken biri seni geçmeye çalışıyor.", "Yavaşlayıp onun sağa dönebilmesine yer açmak")]


def being(R, lv):
    sit, a = R.choice(BEING)
    w = pick3(R, [x[1] for x in BEING] + ["Hızlanıp geçmesini engellemek", "Sola kayıp yolu kapatmak", "Sert fren yapıp durmak"], a)
    return item("%s Ne yapmalısın?" % sit, a, w, "Geçilen sürücü hızını artırmaz, sağa yanaşır ve gerekirse yavaşlayarak geçen aracın güvenle önüne geçmesine yardım eder.")


SERIT = [("Üç şeritli yolda normal hızla gidiyorsun.", "En sağ şeridi kullanmak"),
         ("Öndeki aracı geçtin.", "Sinyal verip sağ şeride geri dönmek"),
         ("Şerit değiştirmek istiyorsun.", "Aynalara ve kör noktaya bakıp sinyal vermek"),
         ("Trafik sıkışık ve şeritler yavaş ilerliyor.", "Sık sık şerit değiştirmeden kendi şeridinde kalmak"),
         ("Daralan yolda iki şerit tek şeride iniyor.", "Fermuar sistemiyle sırayla birleşmek")]


def lane(R, lv):
    sit, a = R.choice(SERIT)
    w = pick3(R, [x[1] for x in SERIT] + ["Uzun süre sol şeritte kalmak", "Sinyal vermeden şerit değiştirmek", "Emniyet şeridinden ilerlemek"], a)
    return item("%s Doğru davranış hangisidir?" % sit, a, w, "Sağ şerit normal sürüş, sol şerit geçme içindir. Şerit değiştirmeden önce aynalar ve kör nokta kontrol edilir ve sinyal verilir.")


OTO2 = [("Otoyola giriyorsun ve hızlanma şeridindesin.", "Hızını akışa uydurup boşlukta otoyola katılmak"),
        ("Otoyoldan çıkacaksın.", "Çıkıştan önce sağ şeride geçip yavaşlama şeridinde hızını azaltmak"),
        ("Otoyolda aracın arızalandı.", "Emniyet şeridine geçip dörtlü flaşörü yakmak, yolcuları bariyerin arkasına almak"),
        ("Otoyolda çıkışı kaçırdın.", "Bir sonraki çıkışa kadar devam etmek"),
        ("Otoyolda uykun geldi.", "İlk dinlenme tesisinde durup dinlenmek")]


def oto2(R, lv):
    sit, a = R.choice(OTO2)
    w = pick3(R, [x[1] for x in OTO2] + ["Emniyet şeridinde geri gitmek", "Orta refüjden U dönüşü yapmak", "Emniyet şeridinde uyumak"], a)
    return item(S.one("otoyol") + "%s Ne yapmalısın?" % sit, a, w, "Otoyolda geri gitmek ve U dönüşü yasaktır; emniyet şeridi yalnızca zorunlu hallerde kullanılır.")


# ================================================================ gece, hava koşulları ve çevre
N_QA = [
    ("Gece karşıdan araç gelirken hangi far kullanılır?", "Kısa (yakını gösteren) far", ["Uzun (uzağı gösteren) far", "Yalnızca park lambası", "Sis farı ve uzun far birlikte"],
     "Karşılaşmalarda ve öndeki aracı yakından izlerken uzun far karşıdaki sürücünün gözünü kamaştırır; kısa far kullanılır."),
    ("Uzun far ne zaman kullanılabilir?", "Yerleşim yeri dışında, karşıdan veya önden araç yokken", ["Şehir içinde ışıklı caddelerde", "Karşıdan araç gelirken", "Öndeki aracı yakından izlerken"],
     "Uzun far, aydınlatılmamış yollarda başka sürücüyü kamaştırmayacaksa kullanılır."),
    ("Sis farları ne zaman yakılır?", "Sis, yoğun yağmur veya kar gibi görüşün çok azaldığı durumlarda", ["Her gece", "Şehir içinde her zaman", "Yalnızca güneşli havada"],
     "Sis farları yalnızca görüşü azaltan hava koşullarında kullanılır; açık havada başkalarını rahatsız eder."),
    ("Karşıdan gelen aracın farları gözünü kamaştırırsa ne yapmalısın?", "Hızını azaltıp gözünü yolun sağ kenarına çevirmek", ["Uzun farlarını yakıp karşılık vermek", "Gözlerini kapatıp düz gitmek", "Hızlanıp onu çabuk geçmek"],
     "Kamaşmada hız azaltılır ve bakış sağ kenar çizgisine yönlendirilir; asla uzun farla karşılık verilmez."),
    ("Yokuş aşağı, kaldırımı olan yolda park ederken ön tekerlekler nasıl çevrilir?", "Kaldırıma doğru", ["Yola doğru", "Düz bırakılır", "Önemi yoktur"],
     "Yokuş aşağı park ederken tekerlekler kaldırıma doğru çevrilir, el freni çekilir ve araç vitese takılır; araç kayarsa kaldırıma dayanır."),
    ("Yokuş yukarı, kaldırımı olan yolda park ederken ön tekerlekler nasıl çevrilir?", "Yola doğru (kaldırımın tersine)", ["Kaldırıma doğru", "Düz bırakılır", "Önemi yoktur"],
     "Yokuş yukarı park ederken tekerlekler yola doğru çevrilir; araç geri kayarsa arka kısmı kaldırıma dayanır."),
    ("Yakıt tasarrufu (eko sürüş) için hangisi doğrudur?", "Ani hızlanma ve frenlerden kaçınmak, uygun viteste gitmek", ["Motoru uzun süre rölantide çalıştırmak", "Lastik basıncını düşük tutmak", "Yüksek devirde küçük viteste gitmek"],
     "Yumuşak hızlanmak, uygun viteste gitmek, gereksiz yükü azaltmak ve doğru lastik basıncı yakıtı ve egzoz gazını azaltır."),
    ("Atık motor yağı ne yapılmalıdır?", "Atık yağ toplama noktalarına veya servislere verilmelidir", ["Toprağa dökülmelidir", "Kanalizasyona dökülmelidir", "Çöpe atılmalıdır"],
     "Atık yağ toprağı ve suyu kirletir; lisanslı toplama noktalarına teslim edilmelidir."),
    ("Kış lastiği hangi koşullarda daha iyi tutunur?", "Soğuk, karlı ve buzlu yollarda", ["Çok sıcak ve kuru yolda", "Yalnızca yazın", "Her koşulda aynıdır"],
     "Kış lastikleri soğukta yumuşak kalan karışımı ve derin dişleriyle karda ve buzda daha iyi tutunur."),
    ("Kaygan yolda araç kaymaya başlarsa ne yapılır?", "Ani frenden kaçınılır, direksiyon kayma yönüne yumuşakça çevrilir", ["Sert fren yapılır", "Direksiyon ters yöne sertçe kırılır", "Gaza basılır"],
     "Kaymada ani hareketler durumu kötüleştirir; direksiyon kayma yönüne yumuşakça çevrilerek araç toparlanır."),
]
N_TF = [
    "Karşıdan araç gelirken [kısa far|uzun far|sis farı|hiçbir far] kullanılır",
    "Yokuş aşağı park ederken ön tekerlekler [kaldırıma doğru|yola doğru|düz|sağa ve sola] çevrilir",
    "Yokuş yukarı park ederken ön tekerlekler [yola doğru|kaldırıma doğru|düz|geriye doğru] çevrilir",
    "Far kamaşmasında bakış [yolun sağ kenarına|karşıdaki aracın farına|aynaya|direksiyona] yönlendirilir",
    "Atık motor yağı [toplama noktalarına|toprağa|kanalizasyona|çöpe] verilir",
    ("Sis farları yalnızca görüşün çok azaldığı hava koşullarında kullanılır", "Sis farları her gece yakılmalıdır"),
    ("Uzun farla karşılık vermek karşıdaki sürücünün gözünü kamaştırır", "Gözü kamaşınca uzun farla karşılık vermek en doğru davranıştır"),
    ("Lastik basıncının düşük olması yakıt tüketimini artırır", "Lastik basıncının düşük olması yakıttan tasarruf sağlar"),
    ("Motoru gereksiz yere rölantide çalıştırmak çevreyi kirletir", "Motoru uzun süre rölantide çalıştırmak çevreye zarar vermez"),
    ("Islak yolda fren mesafesi uzar", "Islak yolda fren mesafesi kısalır"),
    ("Kaymada direksiyon kayma yönüne yumuşakça çevrilir", "Kaymada direksiyon ters yöne sertçe kırılır"),
    ("Tünele girerken farlar yakılır", "Tünele girerken farlar söndürülür"),
]

LGT = [("Işıklandırması olmayan bir köy yolundasın, karşıdan ve önden araç yok.", "Uzun far"),
       ("Gece karşıdan bir araç geliyor.", "Kısa far"),
       ("Gece öndeki aracı yakından izliyorsun.", "Kısa far"),
       ("Yoğun sis var ve görüş çok kısa.", "Kısa far ve sis farları"),
       ("Aracın arızalandı ve yol kenarında duruyorsun.", "Dörtlü flaşör"),
       ("Gündüz bir tünele giriyorsun.", "Kısa far"),
       ("Gece iyi aydınlatılmış bir şehir caddesindesin.", "Kısa far")]


def lights(R, lv):
    sit, a = R.choice(LGT)
    w = pick3(R, ["Uzun far", "Kısa far", "Kısa far ve sis farları", "Dörtlü flaşör", "Hiçbir ışık", "Yalnızca park lambası"], a)
    return item("%s Hangi ışığı kullanmalısın?" % sit, a, w,
                "Uzun far yalnızca kimseyi kamaştırmayacaksa kullanılır. Karşılaşmada ve yakın takipte kısa far, siste sis farı, arızada dörtlü flaşör yakılır.")


SLOPE = [("Yokuş aşağı, kaldırımı olan bir yola", "Ön tekerlekleri kaldırıma doğru çevirmek"),
         ("Yokuş yukarı, kaldırımı olan bir yola", "Ön tekerlekleri yola doğru çevirmek"),
         ("Yokuş aşağı, kaldırımı olmayan bir yola", "Ön tekerlekleri yol kenarına doğru çevirmek"),
         ("Düz bir yola", "Tekerlekleri düz bırakmak")]


def slope(R, lv):
    sit, a = R.choice(SLOPE)
    w = pick3(R, [x[1] for x in SLOPE] + ["Vitesi boşa alıp el frenini indirmek"], a)
    return item("Aracını %s park ediyorsun. El frenini çekip vitese taktıktan sonra tekerlekleri nasıl bırakırsın?" % sit, a, w,
                "Yokuşta tekerlekler, araç kayarsa yola doğru değil kaldırıma veya yol kenarına doğru gidecek şekilde çevrilir.")


ECO = [("Kırmızı ışığa yaklaşıyorsun.", "Gazı erkenden bırakıp araçla yavaşça yaklaşmak"),
       ("Uzun süre birini bekleyeceksin.", "Motoru durdurmak"),
       ("Bagajda aylardır kullanmadığın ağır eşyalar var.", "Gereksiz yükü boşaltmak"),
       ("Lastiklerin basıncı düşük.", "Lastikleri önerilen basınca şişirmek"),
       ("Düz yolda sabit hızla gidiyorsun.", "Uygun yüksek viteste, düşük devirde gitmek"),
       ("Kısa bir mesafeye gideceksin ve hava güzel.", "Yürümeyi veya bisikleti düşünmek")]


def eco(R, lv):
    sit, a = R.choice(ECO)
    w = pick3(R, [x[1] for x in ECO] + ["Motoru rölantide çalıştırıp beklemek", "Ani gaz verip ani fren yapmak", "Küçük viteste yüksek devirde gitmek"], a)
    return item("Yakıt tüketimini ve egzoz gazını azaltmak istiyorsun. %s Hangisi doğru davranıştır?" % sit, a, w,
                "Yumuşak sürüş, gereksiz rölantiden kaçınmak, doğru lastik basıncı ve gereksiz yükü azaltmak yakıtı ve çevre kirliliğini azaltır.")


WASTE = [("atık motor yağını", "Atık yağ toplama noktasına veya servise vermek"),
         ("eski aküyü", "Akü satıcısına veya atık akü toplama noktasına vermek"),
         ("eski lastikleri", "Lastikçiye veya ömrünü tamamlamış lastik toplama noktasına vermek"),
         ("kullanılmış antifrizi", "Servise veya tehlikeli atık toplama noktasına vermek")]


def waste(R, lv):
    sit, a = R.choice(WASTE)
    w = pick3(R, [x[1] for x in WASTE] + ["Toprağa dökmek veya gömmek", "Evsel çöpe atmak", "Dere kenarına bırakmak"], a)
    return item("Aracının %s ne yapmalısın?" % sit, a, w, "Araç atıkları toprağı ve suyu kirletir; ilgili toplama noktalarına teslim edilir.")


SKID = [("Islak yolda aracın arkası sağa kaydı.", "Direksiyonu yumuşakça sağa (kayma yönüne) çevirmek"),
        ("Islak yolda aracın arkası sola kaydı.", "Direksiyonu yumuşakça sola (kayma yönüne) çevirmek"),
        ("Yolda su birikintisi var ve direksiyon hafifledi (su kızağı).", "Gazı yavaşça bırakıp direksiyonu düz tutmak"),
        ("Buzlu yolda durman gerekiyor.", "Çok erken ve yumuşakça fren yapmak")]


def skid(R, lv):
    sit, a = R.choice(SKID)
    w = pick3(R, [x[1] for x in SKID] + ["Sert fren yapmak", "Direksiyonu ters yöne sertçe kırmak", "Gaza basıp hızlanmak"], a)
    return item("%s Ne yapmalısın?" % sit, a, w, "Kaymada ani fren, ani gaz ve sert direksiyon hareketinden kaçınılır; direksiyon kayma yönüne yumuşakça çevrilir.")


STOPTAB = [(50, 28), (70, 47), (90, 70), (110, 99)]


def vis_speed(R, lv):
    tab = ", ".join("%d km/sa: %d m" % x for x in STOPTAB)
    V = R.choice([30, 32, 35, 38, 40, 42, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95])
    ok = [v for v, d in STOPTAB if d <= V]
    if not ok:
        return None
    a = "%d km/sa" % max(ok)
    w = ["%d km/sa" % v for v, d in STOPTAB if "%d km/sa" % v != a]
    fog = R.choice(["Sis var", "Yoğun yağmur yağıyor", "Kar yağıyor", "Toz bulutu var", "Gece ve yol karanlık"])
    return item("%s ve yolu ancak %d m ileriye kadar görebiliyorsun. Kuru yolda duruş mesafeleri yaklaşık şöyledir: %s. "
                "Görebildiğin mesafe içinde durabilmek için en fazla hangi hızla gidebilirsin?" % (fog, V, tab), a, w,
                "Duruş mesafesi görüş mesafesinden uzun olmamalıdır. %d m görüşte duruş mesafesi %d m'yi aşmayan en yüksek hız %s." % (V, dict(STOPTAB)[max(ok)], a))


def fuel(R, lv):
    c = R.choice([4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 9])
    d = R.choice([150, 200, 250, 300, 350, 400, 450, 500, 600, 800])
    a = c * d / 100
    f = lambda x: "%s litre" % dec(x, 1).replace(",0", "")
    w = wl(R, [c * d / 10, a + c, a / 2, c * d / 1000, a * 1.5], a, f)
    if not w:
        return None
    if R.random() < 0.5:
        return item("Aracın 100 km'de %s litre yakıt tüketiyor. %d km yolda yaklaşık kaç litre yakıt harcar?" % (dec(c, 1).replace(",0", ""), d), f(a), w,
                    "%s litre × %d km ÷ 100 = %s." % (dec(c, 1).replace(",0", ""), d, f(a)))
    used = R.choice([12, 15, 18, 21, 24, 27, 30, 36, 40])
    d2 = R.choice([200, 250, 300, 400, 500, 600])
    a2 = used * 100 / d2
    w2 = wl(R, [used / d2 * 10, a2 * 2, a2 + 2, used / 10, a2 / 2], a2, f)
    if not w2:
        return None
    return item("Aracın %d km yolda %d litre yakıt harcadı. 100 km'de kaç litre yakmıştır?" % (d2, used), f(a2), w2,
                "%d litre ÷ %d km × 100 = %s." % (used, d2, f(a2)))


def tread(R, lv):
    kind = R.choice(["yaz", "kış"])
    lim = 1.6 if kind == "yaz" else 4.0
    x = R.choice([1.0, 1.2, 1.5, 1.6, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0])
    ok = x >= lim
    a = "Evet, yeterli" if ok else "Hayır, lastik değiştirilmeli"
    w = ["Hayır, lastik değiştirilmeli" if ok else "Evet, yeterli", "Evet, diş derinliğinin önemi yoktur", "Hayır, en az 8 mm olmalı"]
    return item("Ölçtüğün %s lastiğinin diş derinliği %s mm. Bu derinlik yeterli mi?" % (kind, dec(x, 1)), a, w,
                "Diş derinliği yaz lastiklerinde en az 1,6 mm, kış lastiklerinde en az 4 mm olmalıdır. %s mm %s." % (dec(x, 1), "yeterlidir" if ok else "yetersizdir"))


GLARE = [("Karşıdan gelen aracın uzun farları gözünü kamaştırıyor.", "Hızını azaltıp bakışını yolun sağ kenarına çevirmek"),
         ("Arkadaki aracın farları aynadan gözünü kamaştırıyor.", "İç dikiz aynasını gece konumuna almak"),
         ("Uzun farla giderken karşıdan bir araç göründü.", "Kısa fara geçmek"),
         ("Uzun farla giderken önündeki araca yaklaştın.", "Kısa fara geçmek"),
         ("Selektör yapıp öndeki aracı korkutmak istiyorsun.", "Gereksiz selektör yapmamak, mesafeyi korumak")]


def glare(R, lv):
    sit, a = R.choice(GLARE)
    w = pick3(R, [x[1] for x in GLARE] + ["Uzun farla karşılık vermek", "Gözlerini kapatıp düz devam etmek", "Hızlanıp hemen geçmek"], a)
    return item("%s Ne yapmalısın?" % sit, a, w, "Kamaşmada hız azaltılır ve bakış sağ kenara çevrilir; başkalarını kamaştırmamak için zamanında kısa fara geçilir.")


UNITS = [
    U("hiz-ve-takip-mesafesi", 1, "Hız ve takip mesafesi: hız sınırları, duruş ve fren mesafesi", "Hız ve takip mesafesi",
      "Ehliyet sınavı için hız ve takip mesafesi üzerine 1000 soru: otomobil hız sınırları, hızın yarısı kuralı, iki saniye kuralı, duruş ve fren mesafesi hesapları.",
      "Takip mesafesi en az hızın yarısı kadar metre", "Hız sınırları, takip mesafesi hesabı, duruş ve fren mesafesi, hız iki katına çıkınca fren mesafesinin artması ve kötü hava.",
      "Otomobiller için hız sınırları, takip mesafesi ve duruş mesafesi",
      ["Takip mesafesi en az <b>hızın yarısı kadar metre</b> olmalıdır: 80 km/sa için 40 m. Islak ve karanlık yolda artırılır.",
       "<b>Duruş mesafesi = reaksiyon mesafesi + fren mesafesi.</b> Fren mesafesi hızın karesiyle artar: hız 2 kat olunca yaklaşık 4 kat olur.",
       "Otomobil için genel sınırlar: yerleşim yeri içinde <b>50</b>, dışında iki yönlü yolda <b>90</b>, bölünmüş yolda <b>110</b>, otoyolda <b>120</b> km/sa. Koşullar kötüyse daha yavaş gidilir."],
      [("Saatte 100 km hızla giderken takip mesafesi en az kaç metre olmalıdır?", ["Hızın yarısı kadar metre", "100 ÷ 2 = 50"], "50 m")],
      ["Takip mesafesini her hızda aynı tutmak.", "Hız sınırını her koşulda gidilecek hız sanmak.", "Fren mesafesinin hızla doğru orantılı arttığını düşünmek."],
      [("Takip mesafesi nasıl hesaplanır?", "Hızın yarısı kadar metre en az mesafedir. Ayrıca iki saniye kuralıyla da kontrol edilebilir."),
       ("Islak yolda ne değişir?", "Fren mesafesi uzar. Hız azaltılır ve takip mesafesi artırılır.")],
      dict(qa=H_QA, tf=H_TF, topic="hız ve takip mesafesi"),
      [(16, ctx(follow_half, GEN)), (12, ctx(two_sec, GEN)), (12, ctx(stop_sum, GEN)), (12, ctx(brake_scale, GEN)), (12, ctx(cond, GEN)),
       (10, ctx(road_speed, GEN))]),
    U("kavsaklar-ve-gecis-hakki", 2, "Kavşaklar ve geçiş hakkı: ana yol, dönel kavşak, sağdan gelen araç", "Kavşaklar ve geçiş hakkı",
      "Ehliyet sınavı için kavşaklar ve geçiş hakkı üzerine 1000 soru: ana yol ve tali yol, dönel kavşak, kontrolsüz kavşakta sağdan gelen, sola dönüş, ambulans ve yayalar.",
      "Kontrolsüz kavşakta sağdan gelen önce geçer", "İki araçtan hangisinin önce geçeceği, dönel kavşak, sola dönüş, dönüş şeridi, geçiş üstünlüğü olan araçlar ve yayalar.",
      "Kavşaklarda geçiş hakkı ve geçiş üstünlüğü (2918 sayılı Karayolları Trafik Kanunu madde 57 ve 64)",
      ["Kavşakta önce görevliye, ışıklara ve levhalara uyulur. Bunlar yoksa <b>ana yoldaki</b> araç tali yoldakine, <b>dönel kavşak içindeki</b> araç girecek olana göre önceliklidir.",
       "<b>Kontrolsüz kavşakta</b> sağdan gelen araca yol verilir. <b>Sola dönen</b> sürücü karşıdan düz gelene yol verir; dönen sürücü yaya geçidindeki yayalara yol verir.",
       "<b>Ambulans, itfaiye ve polis</b> sesli ve ışıklı uyarı verirken yol açılır, sağa yanaşılır ve gerekirse durulur."],
      [("Kontrolsüz bir kavşakta gri otomobil senin sağından geliyor. Kim önce geçer?", ["Işık, görevli ve levha yok", "Sağdan gelene yol verilir"], "Gri otomobil")],
      ["Sola dönerken karşıdan düz gelene yol vermemek.", "Dönel kavşağa girerken içerideki araçları beklememek.", "Ambulans gelince sol şeritte durmak."],
      [("Dönel kavşakta kim önce geçer?", "Kavşağın içinde dönmekte olan araçlar. Kavşağa girecek olan onlara yol verir."),
       ("Ambulans gelince ne yapılır?", "Yol açılır, sağa yanaşılır, gerekirse durulur; ama kavşakta tehlikeli hareket yapılmaz.")],
      dict(qa=K_QA, tf=K_TF, topic="kavşaklar ve geçiş hakkı"),
      [(22, ctx(priority, GEN)), (12, ctx(emergency, GEN)), (12, ctx(turning, GEN)), (8, ctx(Q.meaning(["dur", "yol-ver", "ana-yol", "ana-yol-sonu", "ada-etrafi", "kontrolsuz-kavsak", "tali-yol-kavsagi", "donel-t"], list(S.SIGNS)), GEN)),
       (6, Q.pick(["dur", "yol-ver", "ana-yol", "ada-etrafi", "kontrolsuz-kavsak", "donel-t"], list(S.SIGNS)))]),
    U("gecme-serit-ve-otoyol", 3, "Geçme, şerit ve otoyol: geçme yasakları ve otoyol kuralları", "Geçme, şerit ve otoyol",
      "Ehliyet sınavı için geçme, şerit kullanımı ve otoyol üzerine 1000 soru: nerede geçilmez, geçilen sürücü, sağdan geçme, şerit değiştirme ve otoyol kuralları.",
      "Geçme soldan yapılır, görüş yetersizse yapılmaz", "Geçmenin yasak olduğu yerler, geçme süresi hesabı, geçilen sürücünün görevi, şerit seçimi, fermuar sistemi ve otoyola giriş-çıkış.",
      "Geçme, şerit izleme ve otoyol kuralları (2918 sayılı Karayolları Trafik Kanunu madde 54–56)",
      ["Geçme <b>soldan</b> yapılır. Tepe üstü, viraj, kavşak, yaya geçidi, demiryolu geçidi, köprü ve tünelde geçme yapılmaz; düz çizgi aşılmaz.",
       "Geçmeden önce aynalar ve kör nokta kontrol edilir, sinyal verilir, karşı şeridin yeterince boş olduğundan emin olunur. <b>Geçilen</b> sürücü hızını artırmaz.",
       "Çok şeritli yolda <b>sağ şerit</b> normal sürüş, <b>sol şerit</b> geçme içindir. Otoyolda geri gitmek, U dönüşü ve zorunlu hal dışında durmak yasaktır."],
      [("Öndeki araçtan 20 km/sa hızlısın ve geçme için ona göre 50 m yol alman gerekiyor. Geçme kaç saniye sürer?",
        ["20 km/sa = saniyede yaklaşık 5,6 m", "50 ÷ 5,6 ≈ 9 saniye"], "Yaklaşık 9 saniye")],
      ["Görüş yokken tepe üstünde geçmek.", "Geçilirken hızlanıp geçen aracı engellemek.", "Geçme bittikten sonra sol şeritte kalmak."],
      [("Sağdan geçme ne zaman serbesttir?", "Öndeki araç sola döneceğini belirtip sola yanaşmışsa sağdan geçilebilir."),
       ("Otoyolda çıkışı kaçırınca ne yapılır?", "Bir sonraki çıkışa kadar devam edilir; geri gitmek ve U dönüşü yasaktır.")],
      dict(qa=G_QA, tf=G_TF, topic="geçme, şerit ve otoyol"),
      [(22, ctx(ov_decide, WX)), (12, ctx(ov_time, GEN)), (10, ctx(being, GEN)), (10, ctx(lane, GEN)), (10, ctx(oto2, GEN)), (5, ctx(Q.centre, GEN))]),
    U("gece-hava-kosullari-ve-cevre", 4, "Gece, hava koşulları ve çevre: farlar, kayma, yokuşta park, eko sürüş", "Gece, hava koşulları ve çevre",
      "Ehliyet sınavı için gece sürüşü, kötü hava ve çevre üzerine 1000 soru: kısa ve uzun far, sis farı, kayma, yokuşta park, eko sürüş ve araç atıkları.",
      "Karşılaşmada kısa far, siste sis farı", "Hangi durumda hangi far, far kamaşması, kaygan yolda kayma, yokuşta park, yakıt tasarrufu ve atık yağ, akü ve lastiklerin atılması.",
      "Işıkların kullanılması, kötü hava ve gece sürüşü, çevreye duyarlı sürüş",
      ["Gece karşılaşmada ve öndeki aracı yakından izlerken <b>kısa far</b>, aydınlatılmamış ve boş yolda <b>uzun far</b>, siste <b>sis farları</b> kullanılır.",
       "Kaymada ani fren ve sert direksiyondan kaçınılır; direksiyon <b>kayma yönüne</b> yumuşakça çevrilir. Yokuş aşağı parkta tekerlekler <b>kaldırıma doğru</b> çevrilir.",
       "<b>Eko sürüş:</b> yumuşak hızlanma, uygun vites, doğru lastik basıncı, gereksiz rölantiden kaçınmak. Atık yağ, akü ve lastikler toplama noktalarına verilir."],
      [("Gece ışıksız bir yolda uzun farla gidiyorsun ve karşıdan araç geliyor. Ne yaparsın?", ["Uzun far karşıdakinin gözünü kamaştırır", "Kısa fara geçilir"], "Kısa fara geçerim")],
      ["Gözü kamaşınca uzun farla karşılık vermek.", "Kayan araçta sert fren yapmak.", "Atık yağı toprağa dökmek."],
      [("Sis farı ne zaman yakılır?", "Sis, yoğun yağmur veya kar gibi görüşün çok azaldığı durumlarda; açık havada yakılmaz."),
       ("Yokuşta park ederken tekerlekler neden çevrilir?", "Araç kayarsa yola doğru değil kaldırıma veya yol kenarına gitsin diye.")],
      dict(qa=N_QA, tf=N_TF, topic="gece, hava koşulları ve çevre", w_roman=3, w_count=2),
      [(14, ctx(lights, WX)), (10, ctx(slope, GEN)), (10, ctx(eco, GEN)), (6, ctx(waste, GEN)), (12, ctx(skid, WX)), (8, ctx(cond, GEN)),
       (16, ctx(vis_speed, GEN)), (16, ctx(fuel, GEN)), (12, ctx(tread, GEN)), (10, ctx(glare, WX))]),
]
