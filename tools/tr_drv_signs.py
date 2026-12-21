# -*- coding: utf-8 -*-
"""
Trafik işaretleri: ehliyet sınavı (sürücü adayı e-sınavı) alıştırmaları için (drv.py tr), 100 x 100 kutuda çizilir.
Gruplar Karayolları Trafik Yönetmeliği'ne göre:
  T = tehlike uyarı işaretleri (kırmızı kenarlı beyaz üçgen), Z = trafik tanzim işaretleri (yasaklama, kısıtlama, mecburiyet),
  B = trafik bilgi işaretleri (mavi veya yeşil dikdörtgen), P = duraklama ve park etme işaretleri.
Türkiye'de trafik SAĞDAN akar: dönel kavşakta saat yönünün tersine dönülür.
  SIGNS[key]: group, name, meaning, action, draw; sign(key), one(key), board([keys]).
"""
import de_drv_signs as DE
import uk_drv_signs as UK
from us_dmv_signs import T, poly, rect, circ, path, arrow, octagon, light, n

RED, BLU, GRN, BLK, WHT, YEL = UK.RED, UK.BLU, "#00704a", UK.BLK, UK.WHT, UK.YEL
ring, blue, tri = UK.ring, UK.blue, UK.tri

SIGNS = {}


def S(key, group, name, meaning, action, draw):
    SIGNS[key] = dict(key=key, group=group, name=name, meaning=meaning, action=action, draw=draw)


def de(k):
    return DE.SIGNS[k]["draw"]


def uk(k):
    return UK.SIGNS[k]["draw"]


def mirror(g):
    return "<g transform='translate(100 0) scale(-1 1)'>%s</g>" % g


def speed(v):
    return lambda: ring(T(50, 63, str(v), 36 if v < 100 else 28))


def bsq(inner=""):
    return rect(6, 6, 88, 88, BLU, WHT, 2, 6) + inner


def gsq(inner=""):
    return rect(6, 6, 88, 88, GRN, WHT, 2, 6) + inner


def dur():
    return octagon() + T(50, 59, "DUR", 27, WHT)


def one_way():
    return rect(4, 30, 92, 40, BLU, WHT, 2, 4) + arrow("M14 50H74", (88, 50), 0, 10, 18, WHT)


def fuel():
    return bsq(rect(32, 26, 26, 50, WHT, r=3) + rect(36, 32, 18, 12, BLU, r=1) + path("M58 40H66V70", WHT, 4))


def otoyol(end=False):
    g = gsq(path("M26 84L42 30M74 84L58 30", WHT, 6) + path("M50 80V68M50 58V48M50 40V32", WHT, 4)
            + rect(30, 18, 40, 8, WHT, r=1))
    if end:
        g += path("M14 86L86 14", RED, 7)
    return g


def direction():
    return bsq(T(42, 35, "Ankara", 13, WHT) + arrow("M72 31H78", (86, 31), 0, 5, 10, WHT)
               + T(58, 74, "İzmir", 13, WHT) + arrow("M34 70H26", (16, 70), 180, 5, 10, WHT))


def hospital():
    return bsq(T(50, 66, "H", 50, WHT))


def bend_left():
    return mirror(uk("bend-right")())


# ---------------------------------------------------------------- T: tehlike uyarı işaretleri
S("sag-viraj", "T", "Sağa tehlikeli viraj", "ileride sağa dönen tehlikeli bir viraj var", "Virajdan önce hızını azalt ve kendi şeridinde kal.", uk("bend-right"))
S("sol-viraj", "T", "Sola tehlikeli viraj", "ileride sola dönen tehlikeli bir viraj var", "Virajdan önce hızını azalt, karşı şeride taşma.", bend_left)
S("devamli-viraj", "T", "Sola tehlikeli devamlı virajlar", "ileride ilki sola olmak üzere birbirini izleyen virajlar var", "Hızını azalt ve virajlar boyunca şeridinde kal.", uk("double-bend"))
S("egim-inis", "T", "Tehlikeli eğim (iniş)", "ileride dik bir iniş var", "Önceden küçük vitese geç ve motor freninden yararlan.", uk("steep-hill-down"))
S("egim-cikis", "T", "Tehlikeli eğim (çıkış)", "ileride dik bir yokuş var", "Zamanında küçük vitese geç; yokuşta öndeki araçla mesafeni koru.", uk("steep-hill-up"))
S("kasisli", "T", "Kasisli yol", "ileride yol yüzeyi engebeli veya kasisli", "Hızını azalt ki araç sarsılmasın ve kontrolü kaybetme.", uk("uneven-road"))
S("kaygan", "T", "Kaygan yol", "yol yüzeyi ıslakken veya kirliyken kaygan olabilir", "Ani fren, ani direksiyon ve ani gazdan kaçın.", uk("slippery-road"))
S("buzlanma", "T", "Gizli buzlanma", "yolda görünmeyen buzlanma olabilir", "Soğuk havada hızını azalt ve takip mesafesini artır.", uk("ice"))
S("daralan", "T", "İki taraftan daralan kaplama", "ileride yol her iki taraftan daralıyor", "Hızını azalt ve karşıdan gelen araçlara dikkat et.", uk("road-narrows"))
S("calisma", "T", "Yolda çalışma", "ileride yolda çalışma var", "Hızını azalt; işçilere ve iş makinelerine dikkat et.", uk("road-works"))
S("isikli", "T", "Işıklı işaret cihazı", "ileride ışıklı trafik işareti var", "Durmaya hazır ol; ışık kırmızıya dönebilir.", uk("traffic-signals"))
S("yaya-gecidi-t", "T", "Yaya geçidi", "ileride yaya geçidi var", "Hızını azalt ve geçitteki yayalara yol vermeye hazır ol.", uk("pedestrians"))
S("okul", "T", "Okul geçidi", "ileride okul geçidi var; çocuklar yola çıkabilir", "Hızını azalt ve durmaya hazır ol.", uk("children"))
S("bisiklet-t", "T", "Bisiklet geçebilir", "bisikletliler yola çıkabilir veya yolu kesebilir", "Bisikletlilere dikkat et ve yanlarından geçerken yeterli mesafe bırak.", uk("cycle-route"))
S("hayvan", "T", "Vahşi hayvanlar geçebilir", "yola vahşi hayvanlar çıkabilir", "Özellikle akşam ve gece hızını azalt.", de("wildwechsel"))
S("kontrolsuz-kavsak", "T", "Kontrolsüz kavşak", "ileride geçiş üstünlüğü işaretle belirtilmemiş bir kavşak var", "Hızını azalt; sağdan gelen araçlara ilk geçiş hakkını ver.", de("kreuzung-rechts"))
S("tali-yol-kavsagi", "T", "Ana yol - tali yol kavşağı", "ileride ana yol ile tali yolun kesiştiği bir kavşak var; ana yoldasın",
  "Dikkatle devam et; tali yoldan çıkabilecek araçlara karşı hazırlıklı ol.", de("vorfahrt"))
S("donel-t", "T", "Dönel kavşak", "ileride dönel kavşak var", "Hızını azalt ve kavşak içindeki araçlara yol vermeye hazır ol.", uk("roundabout-ahead"))
S("bariyerli", "T", "Kontrollü demiryolu geçidi", "ileride bariyerli (kontrollü) demiryolu geçidi var", "Hızını azalt; bariyer inerken veya ışık yanarken dur.", uk("level-crossing-barrier"))
S("bariyersiz", "T", "Kontrolsüz demiryolu geçidi", "ileride bariyersiz (kontrolsüz) demiryolu geçidi var", "Hızını azalt; geçide gelmeden dur, iki yana bak ve tren yoksa geç.", uk("level-crossing-no-barrier"))
S("demiryolu-x", "T", "Tek hatlı demiryolu hemzemin geçidi", "demiryolu geçidi hemen ileride; geçide en yakın işarettir", "Gerekirse dur ve trene ilk geçiş hakkını ver.", de("andreaskreuz"))
S("dikkat", "T", "Dikkat", "ileride işaretle belirtilmemiş bir tehlike var", "Hızını azalt ve dikkatli ol.", uk("other-danger"))

# ---------------------------------------------------------------- Z: trafik tanzim işaretleri
S("dur", "Z", "Dur", "kavşağa girmeden önce durmak ve yol vermek zorunludur", "Dur çizgisinde tam dur; yol boşsa ve güvenliyse geç.", dur)
S("yol-ver", "Z", "Yol ver", "girilen yoldaki araçlara yol vermek zorunludur", "Hızını azalt, gerekirse dur ve ana yoldaki araçlara yol ver.", de("vorfahrt-gewaehren"))
S("ana-yol", "Z", "Ana yol", "bulunduğun yol ana yoldur; kavşaklarda ilk geçiş hakkın var", "Dikkatle devam et; yine de diğer araçlara karşı tetikte ol.", de("vorfahrtstrasse"))
S("ana-yol-sonu", "Z", "Ana yol sonu", "ana yol burada sona eriyor", "Kavşaklarda geçiş hakkının değişeceğini düşün ve hızını azalt.", de("ende-vorfahrtstrasse"))
S("tasit-kapali", "Z", "Taşıt trafiğine kapalı yol", "bu yola her türlü taşıtla girmek yasaktır", "Taşıtla girme; başka bir yol kullan.", de("verbot-fahrzeuge"))
S("girilmez", "Z", "Girilmez", "bu yöne doğru taşıtla girmek yasaktır", "Bu yoldan girme; başka bir yol bul.", uk("no-entry"))
S("sola-donulmez", "Z", "Sola dönülmez", "sola dönmek yasaktır", "Burada sola dönme.", uk("no-left-turn"))
S("saga-donulmez", "Z", "Sağa dönülmez", "sağa dönmek yasaktır", "Burada sağa dönme.", uk("no-right-turn"))
S("u-donulmez", "Z", "U dönüşü yapılmaz", "U dönüşü yapmak yasaktır", "Burada geri dönme.", uk("no-u-turn"))
S("gecmek-yasak", "Z", "Öndeki taşıtı geçmek yasaktır", "motorlu taşıtların öndeki taşıtı geçmesi yasaktır", "Yasak bitene kadar öndeki aracın arkasında kal.", de("ueberholverbot"))
for v in (30, 50, 70, 90):
    S("azami-%d" % v, "Z", "Azami hız sınırı %d km/sa" % v, "saatte %d kilometreden hızlı gitmek yasaktır" % v,
      "En fazla %d km/sa ile git; şartlar kötüyse daha yavaş." % v, speed(v))
S("yaya-giremez", "Z", "Yayalar giremez", "bu yola yayaların girmesi yasaktır", "Yaya isen başka bir yol kullan.", uk("no-pedestrians"))
S("bisiklet-giremez", "Z", "Bisiklet giremez", "bu yola bisikletle girmek yasaktır", "Bisikletle girme.", uk("no-cycling"))
S("ileri-mecburi", "Z", "İleri mecburi yön", "yalnızca ileri gitmek zorunludur", "Düz devam et; sağa veya sola dönme.", uk("ahead-only"))
S("saga-mecburi", "Z", "Sağa mecburi yön", "sağa dönmek zorunludur", "Burada sağa dön.", de("rechts-abbiegen"))
S("sagdan-gidiniz", "Z", "Sağdan gidiniz", "adanın veya engelin sağından geçmek zorunludur", "Ada veya engelin sağ tarafından geç.", de("rechts-vorbei"))
S("ada-etrafi", "Z", "Ada etrafında dönünüz", "adanın etrafında ok yönünde dönmek zorunludur", "Dönel kavşakta saat yönünün tersine, ok yönünde dön.", de("kreisverkehr"))
S("bisiklet-yolu", "Z", "Bisiklet yolu", "bu yol yalnızca bisikletliler içindir", "Taşıtla bisiklet yoluna girme.", de("radweg"))
S("yaya-yolu", "Z", "Yaya yolu", "bu yol yalnızca yayalar içindir", "Taşıtla yaya yoluna girme.", de("gehweg"))
S("yasak-sonu", "Z", "Bütün yasaklama ve kısıtlamaların sonu", "işaretle konmuş hız, geçme gibi bütün yasak ve kısıtlamalar burada biter",
  "Yeniden genel kuralları uygula, örneğin yerleşim yeri dışında 90 km/sa.", de("ende-verbote"))

# ---------------------------------------------------------------- B: trafik bilgi işaretleri
S("tek-yon", "B", "Tek yönlü yol", "bu yolda taşıtlar yalnızca ok yönünde gidebilir", "Yalnızca ok yönünde git.", one_way)
S("yaya-gecidi-b", "B", "Yaya geçidi (bilgi)", "burada yaya geçidi bulunuyor", "Geçitteki veya geçmek üzere olan yayalar için dur ve yol ver.", de("fussgaengerueberweg"))
S("cikmaz", "B", "Çıkmaz yol", "bu yolun ilerisi taşıtlar için kapalı, çıkmaz", "Bu yola ancak orada işin varsa gir.", de("sackgasse"))
S("hastane", "B", "Hastane", "yakında hastane var", "Sakin sür ve korna çalma.", hospital)
S("akaryakit", "B", "Akaryakıt istasyonu", "yakında akaryakıt istasyonu var", "Yakıt alman gerekiyorsa bu yönü izle.", fuel)
S("otoyol", "B", "Otoyol başlangıcı", "otoyol burada başlıyor", "Otoyol kurallarına uy: duraklama, geri gitme ve U dönüşü yasaktır.", lambda: otoyol())
S("otoyol-sonu", "B", "Otoyol sonu", "otoyol burada sona eriyor", "Hızını azalt; karşı yönden gelen trafik olabilir.", lambda: otoyol(True))
S("yon", "B", "Yön levhası", "şehirlerin veya yerlerin yönünü gösterir", "Gideceğin yöne göre şeridini erkenden seç.", direction)

# ---------------------------------------------------------------- P: duraklama ve park etme işaretleri
S("park-yeri", "P", "Park yeri", "burada park etmek serbesttir", "Aracını gösterilen yere park et.", de("parken"))
S("park-yasak", "P", "Park etmek yasaktır", "burada park etmek yasaktır; kısa süre duraklamak serbesttir", "Park etme; yolcu indirmek için kısa süre duraklayabilirsin.", uk("no-waiting"))
S("durak-park-yasak", "P", "Duraklamak ve park etmek yasaktır", "burada duraklamak da park etmek de yasaktır", "Hiç durma; yolcu indirmek için bile.", uk("no-stopping"))

GROUP_NAMES = {"T": "tehlike uyarı işareti", "Z": "trafik tanzim işareti", "B": "trafik bilgi işareti", "P": "duraklama ve park etme işareti"}


def sign(key):
    return SIGNS[key]["draw"]()


def one(key, size=150):
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='%d' role='img' aria-label='trafik işareti'>%s</svg></div>" % (size, sign(key))


def board(keys):
    W = 110 * len(keys) - 10
    g = []
    for i, k in enumerate(keys):
        g.append("<g transform='translate(%d 0)'>%s</g>" % (110 * i, sign(k)))
        g.append(T(110 * i + 50, 122, "ABCD"[i], 16, "#333"))
    return ("<div class='qfig'><svg viewBox='0 0 %d 128' class='nv' role='img' aria-label='A ile D arası dört trafik işareti' data-pf='xl'>%s</svg></div>"
            % (W, "".join(g)))


def keys(group=None):
    return [k for k in SIGNS if group is None or SIGNS[k]["group"] == group]


# ---------- ışıklı işaretler ----------
LIGHTS = [
    ("kirmizi", ["on", None, None], "kırmızı ışık", "dur çizgisinin gerisinde durmalı."),
    ("kirmizi-sari", ["on", "on", None], "kırmızı ve sarı ışık birlikte", "yeşil yanacağı için hazırlanmalı ama henüz hareket etmemeli."),
    ("yesil", [None, None, "on"], "yeşil ışık", "yol boşsa geçebilir; dönerken yayalara yol vermelidir."),
    ("sari", [None, "on", None], "sarı ışık", "güvenle durabiliyorsa kavşağa girmeden durmalı."),
    ("sari-yanip", [None, "flash", None], "yanıp sönen sarı ışık", "hızını azaltıp dikkatle geçmeli."),
    ("kirmizi-yanip", ["flash", None, None], "yanıp sönen kırmızı ışık", "durmalı, yol vermeli ve yol boşsa geçmeli."),
]


def light_svg(states):
    st = ["on" if s == "flash" else s for s in states]
    fl = "flash" in states
    return "<div class='qfig'><svg viewBox='0 0 100 100' width='120' role='img' aria-label='trafik ışığı'>%s</svg></div>" % light(st, fl)


# ---------- yer işaretlemeleri (sağdan akan trafik, mavi araç sağ şeritte yukarı gider) ----------
CENTRE = {
    "duz": ("düz (devamlı) çizgi", "S", False),
    "cift": ("çift düz çizgi", "SS", False),
    "kesik": ("kesik çizgi", "B", True),
    "kesik-duz": ("çift çizgi: senin tarafında kesik, öbür tarafta düz", "BS", True),
    "duz-kesik": ("çift çizgi: senin tarafında düz, öbür tarafta kesik", "SB", False),
}


def centre_svg(kind):
    """pat[0] = senin (sağ) tarafındaki çizgi"""
    g = rect(40, 0, 120, 160, "#5b5f63", r=0) + path("M44 0V160M156 0V160", WHT, 3)
    pat = CENTRE[kind][1]
    xs = [100] if len(pat) == 1 else [104, 96]
    for x, p in zip(xs, pat):
        if p == "S":
            g += path("M%d 0V160" % x, WHT, 3)
        else:
            g += "<path d='M%d 0V160' stroke='%s' stroke-width='3' stroke-dasharray='12 18'/>" % (x, WHT)
    g += rect(116, 112, 24, 36, "#2b6cb0", r=5) + rect(119, 118, 18, 9, "#cfe3ff", r=2)
    g += rect(114, 30, 28, 46, "#a0522d", r=3)
    return "<div class='qfig'><svg viewBox='30 0 140 160' width='150' role='img' aria-label='yukarıdan yol ve orta çizgi'>%s</svg></div>" % g


def may_cross(kind):
    return CENTRE[kind][2]
