# -*- coding: utf-8 -*-
"""Türkiye / Bilişim Teknolojileri ve Yazılım, 7. ve 8. sınıf (seçmeli ders; 5–6. sınıf programının temaları üzerine kurulur).
7. sınıfta Python ile metin tabanlı programlamaya geçilir. Sayı ve değişkenlerin hemen ardına ek getirilmez."""
from tr_inf import I
import tr_inf_gen as D
from tr_inf_gen import sq, nq, mil
from fr_inf_gen import code, run, lst

VQ = "‘{k}’ ne anlama gelir?"
VB = "Hangi terim bu tanıma uyar: {v}?"
OUT = "Bu program ekrana ne yazar?"


def tf(K, data, t1, t2):
    return [(K.TF(*data, topic=t1), 10), (K.TF(*data, topic=t2), 10)]


def std(K, T, G, TF, a, b):
    return [("Kavramlar", [(K.P(T, VQ, VB), 20)]), ("Gruplandırma", [(K.G(G), 20)]), ("Doğru mu, yanlış mı?", tf(K, TF, a, b)),
            ("Uygulama", [(K.P(T, "‘{k}’ ne için kullanılır?"), 10), (K.G(G), 10)]),
            ("Karışık sorular", [(K.P(T, VQ, VB), 7), (K.G(G), 7), (K.TF(*TF, topic=a), 6)])]


def pyout(lines, wrongs, e, q=OUT):
    try:
        a = run(lines)
    except Exception:
        return None
    if "\n" in a:
        return None
    return sq(code(lines) + q, a, [str(w) for w in wrongs], e)


def pynum(lines, wrongs, e, q=OUT):
    try:
        a = int(run(lines))
    except Exception:
        return None
    return nq(code(lines) + q, a, wrongs, "", e)


# ============================================================ Python soruları
def py_temel(R):
    a, b = R.randint(2, 20), R.randint(2, 9)
    k = R.randrange(5)
    if k == 0:
        return pynum(["a = %d" % a, "b = %d" % b, "a = a + b", "print(a * 2)" ], [a * 2, (a + b), a + b * 2, a * b], "Önce a güncellenir: %d + %d = %d, sonra 2 ile çarpılır." % (a, b, a + b))
    if k == 1:
        return pynum(["x = %d" % (a * b + 1), "print(x // %d)" % b], [a * b + 1, (a * b + 1) % b if (a * b + 1) % b else b, a + 1, b], "// tam bölme yapar; kalanı atar.")
    if k == 2:
        return pynum(["x = %d" % (a * b + b - 1), "print(x %% %d)" % b], [a, b, a * b, (a * b + b - 1) // b], "% kalanı verir.")
    if k == 3:
        ad = R.choice(["Ali", "Elif", "Can", "Zeynep", "Mert", "Ayşe", "Emir", "Defne"])
        return pyout(["ad = '%s'" % ad, "print('Merhaba ' + ad)"], ["Merhaba ad", "Merhaba" + ad, "'Merhaba ' + ad"], "+ işareti metinleri birleştirir.")
    s = R.choice(["'5'", "'12'", "'7'"])
    return pyout(["x = %s" % s, "print(x * 2)"], [str(int(s.strip("'")) * 2), "Hata", s.strip("'")], "x bir metin (str) olduğu için * 2 metni iki kez yan yana yazar.")


def py_kosul(R):
    k = R.randrange(3)
    p = R.randint(30, 100)
    if k == 0:
        g = R.choice([50, 60, 70])
        L = ["puan = %d" % p, "if puan >= %d:" % g, "  print('geçti')", "else:", "  print('kaldı')"]
        return pyout(L, ["kaldı" if p >= g else "geçti", "puan", "geçti kaldı"], "%d, %d sayısından %s." % (p, g, "büyük ya da eşit" if p >= g else "küçük"))
    if k == 1:
        L = ["puan = %d" % p, "if puan >= 85:", "  print('pekiyi')", "elif puan >= 70:", "  print('iyi')", "elif puan >= 50:", "  print('orta')", "else:", "  print('zayıf')"]
        return pyout(L, ["pekiyi", "iyi", "orta", "zayıf"], "Koşullar yukarıdan aşağı denetlenir; ilk doğru olan dal çalışır.")
    x = R.randint(1, 30)
    L = ["x = %d" % x, "if x % 2 == 0 and x > 10:", "  print('A')", "elif x % 2 == 0:", "  print('B')", "else:", "  print('C')"]
    return pyout(L, ["A", "B", "C"], "x % 2 == 0 çift sayı demektir; and ile iki koşul birlikte doğru olmalıdır.")


def py_dongu(R):
    k = R.randrange(4)
    n = R.randint(3, 8)
    if k == 0:
        s = sum(range(1, n + 1))
        return pynum(["toplam = 0", "for i in range(1, %d):" % (n + 1), "  toplam = toplam + i", "print(toplam)"], [s - n, s + n + 1, n, n * n],
                     "range(1, %d) sayıları 1’den %d sayısına kadar verir; toplamları %d olur." % (n + 1, n, s))
    if k == 1:
        a = R.randint(2, 5)
        return pynum(["x = 1", "for i in range(%d):" % n, "  x = x * %d" % a, "print(x)"], [a * n, a ** (n - 1), a ** (n + 1), n], "Döngü %d kez çalışır; her seferinde x, %d ile çarpılır." % (n, a))
    if k == 2:
        g = R.randint(20, 100)
        x, c = 1, 0
        while x < g:
            x *= 2
            c += 1
        return pynum(["x = 1", "sayac = 0", "while x < %d:" % g, "  x = x * 2", "  sayac = sayac + 1", "print(sayac)"], [c + 1, c - 1 if c > 1 else c + 2, x, g // 2],
                     "x her turda ikiye katlanır: %s; döngü %d kez döner." % (", ".join(str(2 ** i) for i in range(c + 1)), c))
    a = R.randint(1, 3)
    L = ["for i in range(%d, %d):" % (a, a + n), "  print(i, end=' ')"]
    return pyout(L, [" ".join(str(i) for i in range(a, a + n + 1)), " ".join(str(i) for i in range(a + 1, a + n + 1)), " ".join(str(i) for i in range(0, n))],
                 "range(a, b) a sayısından başlar, b sayısına gelmeden durur.")


def py_liste(R):
    xs = R.sample(range(1, 40), R.randint(4, 6))
    k = R.randrange(5)
    if k == 0:
        i = R.randint(0, len(xs) - 1)
        return pynum(["notlar = %s" % lst(xs), "print(notlar[%d])" % i], [xs[i - 1] if i else xs[-1], xs[(i + 1) % len(xs)], i, len(xs)], "Liste indeksleri 0’dan başlar.")
    if k == 1:
        v = R.randint(41, 60)
        return pynum(["notlar = %s" % lst(xs), "notlar.append(%d)" % v, "print(len(notlar))"], [len(xs), v, len(xs) + 2, len(xs) - 1], "append bir eleman ekler; liste uzunluğu bir artar.")
    if k == 2:
        return pynum(["notlar = %s" % lst(xs), "print(max(notlar) - min(notlar))"], [max(xs), min(xs), sum(xs), max(xs) + min(xs)], "En büyük ile en küçük değerin farkı alınır.")
    if k == 3:
        g = R.randint(10, 30)
        c = sum(1 for x in xs if x > g)
        if c == 0:
            return None
        return pynum(["notlar = %s" % lst(xs), "say = 0", "for n in notlar:", "  if n > %d:" % g, "    say = say + 1", "print(say)"], [len(xs), c + 1, len(xs) - c if len(xs) - c != c else c + 2, g],
                     "Döngü her elemanı denetler; %d sayısından büyük olanlar sayılır." % g)
    return pyout(["notlar = %s" % lst(xs), "notlar.sort()", "print(notlar[0], notlar[-1])"], ["%d %d" % (xs[0], xs[-1]), "%d %d" % (max(xs), min(xs)), "%d %d" % (sorted(xs)[1], sorted(xs)[-2])],
                 "sort küçükten büyüğe sıralar; [0] en küçük, [-1] en büyük elemandır.")


def py_fonk(R):
    a, b = R.randint(2, 12), R.randint(2, 12)
    k = R.randrange(3)
    if k == 0:
        return pynum(["def alan(en, boy):", "  return en * boy", "print(alan(%d, %d) + alan(2, 3))" % (a, b)], [a * b, a * b + 5, (a + 2) * (b + 3), a + b + 5], "alan(%d, %d) = %d ve alan(2, 3) = 6." % (a, b, a * b))
    if k == 1:
        return pynum(["def kare(x):", "  return x * x", "print(kare(%d) - kare(%d))" % (max(a, b), min(a, b))], [max(a, b) - min(a, b), (max(a, b) - min(a, b)) ** 2, max(a, b) ** 2, a * b],
                     "Önce her iki kare hesaplanır, sonra çıkarılır.") if a != b else None
    L = ["def buyuk(x, y):", "  if x > y:", "    return x", "  return y", "print(buyuk(%d, %d) + buyuk(%d, %d))" % (a, b, b + 1, a)]
    return pynum(L, [a + b, max(a, b) * 2, a + b + 1, min(a, b) + min(a + 0, b + 1)], "buyuk iki sayıdan büyük olanı döndürür.")


def py_hata(R):
    rows = [(["print('Merhaba)"], "SyntaxError", "Tırnak kapatılmamış."), (["if x > 5", "  print(x)"], "SyntaxError", "if satırının sonunda iki nokta (:) eksik."),
            (["print(sayi)"], "NameError", "sayi adında bir değişken tanımlanmamış."), (["x = 10 / 0"], "ZeroDivisionError", "Bir sayı sıfıra bölünemez."),
            (["t = [1, 2, 3]", "print(t[3])"], "IndexError", "Listede 0, 1 ve 2 indeksleri vardır."), (["x = int('on')"], "ValueError", "‘on’ metni tam sayıya çevrilemez."),
            (["x = '5' + 3"], "TypeError", "Metin ile sayı + ile toplanamaz."), (["for i in range(3):", "print(i)"], "IndentationError", "Döngünün içindeki satır girintili olmalı."),
            (["d = {'a': 1}", "print(d['b'])"], "KeyError", "Sözlükte ‘b’ anahtarı yok."), (["Print('Selam')"], "NameError", "Python büyük-küçük harfe duyarlıdır; doğrusu print.")]
    L, a, e = R.choice(rows)
    w = [x for x in ["SyntaxError", "NameError", "ZeroDivisionError", "IndexError", "ValueError", "TypeError", "IndentationError", "KeyError"] if x != a]
    R.shuffle(w)
    return sq(code(L) + "Bu kod çalıştırılınca hangi hata oluşur?", a, w, e)


def arama(R):
    n = R.choice([8, 16, 32, 64, 128, 256, 1000])
    k = R.randrange(3)
    import math
    if k == 0:
        l = math.ceil(math.log2(n + 1))
        return nq("Sıralı bir listede %s eleman var. İkili arama (binary search) en fazla kaç karşılaştırma yapar?" % mil(n), l, [n, n // 2, l * 2, l + 3], "",
                  "Her adımda arama alanı yarıya iner: yaklaşık %d adım." % l)
    if k == 1:
        return nq("Sırasız bir listede %s eleman var. Doğrusal aramada aranan eleman listede yoksa kaç karşılaştırma yapılır?" % mil(n), n, [n // 2, n - 1, n + 1, 1], "",
                  "Eleman yoksa listenin tamamı tek tek denetlenir.")
    xs = sorted(R.sample(range(1, 60), 7))
    t = R.choice(xs)
    lo, hi, c, seq = 0, len(xs) - 1, 0, []
    while lo <= hi:
        m = (lo + hi) // 2
        c += 1
        seq.append(xs[m])
        if xs[m] == t:
            break
        if xs[m] < t:
            lo = m + 1
        else:
            hi = m - 1
    return nq("%s listesinde ikili arama ile %d aranıyor. Kaçıncı karşılaştırmada bulunur?" % (lst(xs), t), c, [xs.index(t) + 1, c + 1, 7, c + 2], "",
              "Karşılaştırılan elemanlar sırasıyla: %s." % ", ".join(map(str, seq))) if c != xs.index(t) + 1 else None


def siralama(R):
    xs = R.sample(range(1, 50), 5)
    k = R.randrange(2)
    if k == 0:
        ys = xs[:]
        for i in range(len(ys) - 1):
            if ys[i] > ys[i + 1]:
                ys[i], ys[i + 1] = ys[i + 1], ys[i]
        if ys == xs or ys == sorted(xs):
            return None
        return sq("Kabarcık sıralaması (bubble sort) %s listesine uygulanıyor. İlk turdan sonra liste nasıl olur?" % lst(xs), lst(ys), [lst(sorted(xs)), lst(xs), lst(xs[::-1])],
                  "Yan yana iki eleman karşılaştırılır, büyük olan sağa geçer; ilk turun sonunda en büyük eleman en sağdadır.")
    ys = xs[:]
    m = ys.index(min(ys))
    ys[0], ys[m] = ys[m], ys[0]
    if ys == xs:
        return None
    return sq("Seçmeli sıralama (selection sort) %s listesine uygulanıyor. İlk adımdan sonra liste nasıl olur?" % lst(xs), lst(ys), [lst(sorted(xs)), lst(xs), lst([min(xs)] + [x for x in xs if x != min(xs)])] if lst([min(xs)] + [x for x in xs if x != min(xs)]) != lst(ys) else [lst(sorted(xs)), lst(xs), lst(xs[::-1])],
              "En küçük eleman bulunur ve ilk elemanla yer değiştirir.")


# ============================================================ tablolar
PY = [("değişken", "değeri saklayan ve program çalışırken değişebilen ad"), ("print()", "ekrana yazı yazan fonksiyon"), ("input()", "kullanıcıdan klavyeyle veri alan fonksiyon"),
      ("int", "tam sayı veri tipi"), ("float", "ondalıklı sayı veri tipi"), ("str", "metin veri tipi"), ("bool", "True ya da False değerini alan veri tipi"),
      ("atama", "bir değişkene = ile değer verme"), ("yorum satırı", "# ile başlayan ve çalıştırılmayan açıklama"), ("//", "tam bölme işleci")]
PY_G = {"tam sayı (int)": ["42", "-7", "0", "1000", "15"], "metin (str)": ["'Merhaba'", "'42'", "'Ankara'", "'3,5'", "'True'"], "ondalıklı sayı (float)": ["3.5", "0.25", "-1.5", "2.0", "9.81"]}
PY_TF = (["Python büyük-küçük harfe duyarlıdır.", "input() ile alınan veri metin olarak gelir.", "# ile başlayan satır çalıştırılmaz.", "Değişken adları rakamla başlayamaz.", "7 // 2 işleminin sonucu 3 olur."],
         [("Değişken adlarında boşluk kullanılabilir.", "Boşluk yerine alt çizgi kullanılır: ogrenci_adi."), ("'5' + 3 işleminin sonucu 8 olur.", "Metin ile sayı toplanamaz; hata oluşur."),
          ("print ve Print aynı komuttur.", "Python büyük-küçük harfe duyarlıdır."), ("7 % 2 işleminin sonucu 3 olur.", "% kalanı verir: 1.")])
KD = [("koşul", "doğru ya da yanlış olan ifade"), ("if", "koşul doğruysa bloğu çalıştırır"), ("else", "koşul yanlışsa çalışan blok"), ("elif", "önceki koşul yanlışsa yeni bir koşul denetler"),
      ("for döngüsü", "belirli sayıda ya da bir listenin her elemanı için tekrarlar"), ("while döngüsü", "koşul doğru olduğu sürece tekrarlar"), ("range()", "sayı dizisi üreten fonksiyon"),
      ("sonsuz döngü", "koşulu hiç yanlış olmayan, durmayan döngü"), ("and", "iki koşulun da doğru olmasını ister"), ("or", "koşullardan birinin doğru olması yeter")]
KD_TF = (["range(5) 0, 1, 2, 3 ve 4 sayılarını üretir.", "while döngüsünde koşul bir gün yanlış olmalıdır.", "elif ancak önceki koşullar yanlışsa denetlenir.", "Girinti, hangi satırların bloğa ait olduğunu gösterir."],
         [("range(5) 1’den 5’e kadar sayıları üretir.", "0’dan başlar ve 4’te biter."), ("else bloğuna da koşul yazılır.", "else koşulsuzdur."),
          ("Python’da girinti önemsizdir.", "Girinti blokları belirler."), ("and ile bağlanan koşullardan biri doğruysa sonuç doğrudur.", "Bu or için geçerlidir.")])
HT = [("hata ayıklama (debugging)", "programdaki hataları bulup düzeltme"), ("sözdizimi hatası", "dil kurallarına uymayan yazım hatası"), ("çalışma zamanı hatası", "program çalışırken ortaya çıkan hata"),
      ("mantık hatası", "program çalışır ama yanlış sonuç verir"), ("test", "programı farklı girdilerle deneyip sonuçları kontrol etme"), ("akış şeması", "algoritmayı şekil ve oklarla gösteren çizim"),
      ("sözde kod", "algoritmanın günlük dile yakın yazılışı"), ("algoritma", "bir problemi çözmek için sıralı adımlar")]
HT_G = {"sözdizimi hatası": ["unutulan iki nokta (:)", "kapatılmayan tırnak", "eksik parantez", "yanlış girinti"],
        "mantık hatası": ["ortalamayı hesaplarken yanlış sayıya bölmek", "> yerine < yazmak", "döngünün bir eksik dönmesi", "toplamı döngünün içinde sıfırlamak"]}
HT_TF = (["Mantık hatasında program çalışır ama sonuç yanlıştır.", "Hata mesajı genellikle hatanın satırını gösterir.", "Gerçekçi ve uç değerlerle test yapmak gerekir.", "Akış şemasında karar adımı eşkenar dörtgenle gösterilir."],
         [("Sözdizimi hatası olan program sorunsuz çalışır.", "Program hiç başlamaz."), ("Bir kez çalışan program hatasızdır.", "Başka girdilerde hata çıkabilir."),
          ("Mantık hatasını bilgisayar her zaman bulur.", "Sonuçları kendimiz kontrol etmeliyiz."), ("Akış şemasında başlangıç kare ile gösterilir.", "Başla ve Bitir oval şekille gösterilir.")])
RB = [("sensör", "ortamdan ışık, sıcaklık, mesafe gibi bilgileri ölçen parça"), ("motor", "dönme hareketi üreten çıkış birimi"), ("LED", "ışık veren küçük çıkış birimi"),
      ("mikrodenetleyici", "robotun programını çalıştıran küçük bilgisayar"), ("servo motor", "belirli bir açıya dönebilen motor"), ("mesafe sensörü", "önündeki engelin uzaklığını ölçen sensör"),
      ("buzzer", "ses çıkaran parça"), ("eşik değer", "karar vermek için ölçümle karşılaştırılan sınır değer"), ("devre kartı", "elektronik parçaların bağlandığı kart")]
RB_G = {"giriş birimi (sensör)": ["ışık sensörü", "sıcaklık sensörü", "mesafe sensörü", "düğme", "nem sensörü"], "çıkış birimi": ["motor", "LED", "buzzer", "servo motor", "ekran"]}
RB_TF = (["Robot ölçer, karar verir ve harekete geçer.", "Mesafe sensörü engel algılamak için kullanılır.", "LED bir çıkış birimidir.", "Robotun programı mikrodenetleyicide çalışır."],
         [("Motor bir giriş birimidir.", "Motor bir çıkış birimidir."), ("Sensörler robotu hareket ettirir.", "Sensörler ölçüm yapar; hareketi motorlar sağlar."),
          ("Robotun programı bir kez çalışıp biter.", "Genellikle sürekli tekrar eden bir döngü içinde çalışır."), ("Işık sensörü sesi ölçer.", "Işık sensörü ışık miktarını ölçer.")])
SG = [("dijital ayak izi", "internette bıraktığımız tüm izler"), ("siber zorbalık", "internet üzerinden birini rahatsız etme, tehdit etme ya da aşağılama"), ("oltalama (phishing)", "sahte mesajla şifre ya da kişisel bilgi çalmaya çalışma"),
      ("kötü amaçlı yazılım", "virüs, solucan ya da casus yazılım gibi zarar veren program"), ("iki adımlı doğrulama", "şifreye ek olarak telefona gelen kodla giriş"), ("güçlü parola", "uzun, harf, rakam ve sembol içeren parola"),
      ("gizlilik ayarları", "paylaşımları kimlerin görebileceğini belirleyen ayarlar"), ("KVKK", "Türkiye’de kişisel verileri koruyan kanun"), ("güncelleme", "programlardaki güvenlik açıklarını kapatan yeni sürüm")]
SG_G = {"kişisel veri": ["T.C. kimlik numarası", "ev adresi", "telefon numarası", "doğum tarihi", "okul numarası"], "güvenli davranış": ["iki adımlı doğrulamayı açmak", "şüpheli bağlantıya tıklamamak", "programları güncel tutmak", "her hesap için farklı parola kullanmak", "profili gizli yapmak", "konum paylaşımını kapatmak"],
         "riskli davranış": ["parolayı arkadaşlarla paylaşmak", "tanımadığı kişiyle buluşmak", "ödül vaat eden bağlantıya tıklamak", "ortak bilgisayarda oturumu açık bırakmak", "uygulama izinlerini okumadan onaylamak"]}
SG_TF = (["Paylaştığımız bir şeyi internetten tamamen silmek çok zordur.", "Siber zorbalığa uğrayan kişi durumu güvendiği bir yetişkine anlatmalıdır.", "Bankalar şifrenizi e-postayla istemez.", "Herkese açık Wi-Fi ağlarında dikkatli olunmalıdır."],
         [("Aynı parolayı her yerde kullanmak güvenlidir.", "Bir hesap ele geçirilirse hepsi tehlikeye girer."), ("Siber zorbalık yapılan mesajlar hemen silinmelidir.", "Kanıt olarak saklanmalı ve bildirilmelidir."),
          ("Kimlik numarasını oyun sitelerine yazmak zararsızdır.", "Kişisel veriler paylaşılmamalıdır."), ("Güncellemeler bilgisayarı yavaşlattığı için hiç yapılmamalıdır.", "Güncellemeler güvenlik açıklarını kapatır.")])
TB = [("hücre", "satır ve sütunun kesiştiği kutu"), ("formül", "= ile başlayan hesaplama"), ("TOPLA", "seçili hücrelerdeki sayıları toplayan işlev"), ("ORTALAMA", "seçili sayıların ortalamasını bulan işlev"),
      ("EĞER", "koşula göre iki değerden birini veren işlev"), ("mutlak başvuru", "kopyalanınca değişmeyen hücre adresi, örneğin $A$1"), ("grafik", "verileri sütun, çizgi ya da daire ile gösterme"),
      ("sıralama", "verileri bir sütuna göre küçükten büyüğe ya da büyükten küçüğe dizme"), ("filtre", "yalnızca belirli koşula uyan satırları gösterme")]
TB_G = {"çizgi grafiği": ["bir haftalık sıcaklık değişimi", "yıllara göre nüfus", "aylık su tüketimi"], "pasta grafiği": ["sınıftaki öğrencilerin en sevdiği spor dağılımı", "bütçenin harcama kalemlerine dağılımı", "oy oranları"],
        "sütun grafiği": ["sınıfların kitap okuma sayıları", "şehirlerin nüfus karşılaştırması", "kantinde satılan ürün sayıları"]}
TB_TF = (["Formül = işaretiyle başlar.", "$A$1 kopyalanınca değişmez.", "Zaman içindeki değişimi göstermek için çizgi grafiği uygundur.", "Filtre veriyi silmez, gizler."],
         [("Pasta grafiği zaman içindeki değişimi en iyi gösterir.", "Bunu çizgi grafiği gösterir."), ("A1 adresi kopyalanınca hiç değişmez.", "Göreli adres kopyalanınca değişir."),
          ("Sıralama verileri kalıcı olarak siler.", "Sıralama yalnızca satırların yerini değiştirir."), ("Ortalama her zaman en büyük değere eşittir.", "Ortalama tüm değerlerin toplamının sayıya bölümüdür.")])
YZ = [("yapay zekâ", "insan zekâsı gerektiren işleri yapabilen bilgisayar sistemleri"), ("makine öğrenmesi", "bilgisayarın örnek verilerden kural öğrenmesi"), ("eğitim verisi", "modelin öğrendiği örnekler"),
      ("test verisi", "modelin ne kadar iyi çalıştığını ölçmek için kullanılan yeni veriler"), ("denetimli öğrenme", "doğru cevabı bilinen örneklerle öğrenme"), ("sınıflandırma", "veriyi gruplara ayırma"),
      ("yanlılık (bias)", "tek yanlı verilerin haksız sonuçlara yol açması"), ("sohbet robotu", "insanlarla doğal dilde yazışan program"), ("görüntü tanıma", "fotoğraftaki nesneleri tanıma")]
YZ_G = {"yapay zekâ uygulaması": ["yüz tanıma ile telefon kilidi açma", "çeviri uygulaması", "sesli asistan", "spam e-posta filtresi", "film önerisi yapan sistem", "sürücüsüz araç", "fotoğraftaki nesneleri tanıyan uygulama", "metin üreten sohbet robotu"],
        "yapay zekâ kullanmayan araç": ["hesap makinesi", "elektrikli süpürge düğmesi", "zamanlayıcı", "el feneri", "mekanik terazi", "kurşun kalem açacağı", "basit çalar saat"]}
YZ_TF = (["Yapay zekâ, eğitim verisindeki önyargıları öğrenebilir.", "Yapay zekânın verdiği bilgiler kontrol edilmelidir.", "Daha çeşitli eğitim verisi genellikle daha iyi sonuç verir.", "Görüntü tanıma bir yapay zekâ uygulamasıdır."],
         [("Yapay zekâ hiçbir zaman hata yapmaz.", "Yapay zekâ da yanılabilir."), ("Model test verisiyle eğitilir.", "Model eğitim verisiyle öğrenir; test verisi ölçmek içindir."),
          ("Yapay zekânın ürettiği her metin doğrudur.", "Bilgiler başka kaynaklardan doğrulanmalıdır."), ("Yapay zekâ veri olmadan öğrenebilir.", "Makine öğrenmesi örnek verilere ihtiyaç duyar.")])
NI = [("nesnelerin interneti (IoT)", "sensörlü cihazların internete bağlanıp veri paylaşması"), ("akıllı ev", "aydınlatma ve ısıtma gibi sistemlerin uzaktan kontrol edildiği ev"), ("bulut", "verilerin internetteki sunucularda saklanması"),
      ("akıllı saat", "nabız ve adım gibi bilgileri ölçen giyilebilir cihaz"), ("akıllı şehir", "trafik ve enerji gibi hizmetlerin sensörlerle yönetildiği şehir"), ("veri gizliliği", "toplanan verilerin izinsiz kullanılmaması"),
      ("uzaktan kontrol", "bir cihazı telefondan ya da internetten yönetme"), ("otomasyon", "işlerin insan müdahalesi olmadan yapılması")]
NI_G = {"IoT cihazı": ["akıllı termostat", "akıllı saat", "internete bağlı güvenlik kamerası", "akıllı priz", "akıllı sulama sistemi", "akıllı ampul", "internete bağlı buzdolabı", "akıllı kapı kilidi"], "IoT cihazı olmayan araç": ["mekanik saat", "kurşun kalem", "düz cetvel", "el feneri", "kâğıt defter", "bisiklet zili", "tahta sandalye"]}
NI_TF = (["IoT cihazları sürekli veri toplayabilir.", "IoT cihazlarının parolası fabrika ayarında bırakılmamalıdır.", "Akıllı şehirlerde trafik ışıkları sensörlerle yönetilebilir.", "Bulutta saklanan veriler sunucularda durur."],
         [("IoT cihazlarının güncellenmesine gerek yoktur.", "Güvenlik için güncellenmelidir."), ("Bulut, verilerin gökyüzünde saklanmasıdır.", "Veriler internetteki sunucularda saklanır."),
          ("IoT cihazları hiçbir kişisel veri toplamaz.", "Konum ve sağlık gibi veriler toplayabilir."), ("Akıllı ev yalnızca evdeyken kontrol edilebilir.", "Uzaktan da kontrol edilebilir.")])
AG = [("IP adresi", "ağdaki her cihazın sayısal adresi"), ("DNS", "alan adlarını IP adreslerine çeviren sistem"), ("yönlendirici (router)", "veri paketlerini ağlar arasında yönlendiren cihaz"),
      ("paket", "verinin küçük parçalara bölünmüş hâli"), ("protokol", "cihazların iletişim kuralları"), ("HTTPS", "web sayfalarının şifreli aktarıldığı protokol"), ("bant genişliği", "saniyede aktarılabilen veri miktarı"),
      ("sunucu", "başka bilgisayarlara hizmet veren bilgisayar"), ("modem", "evdeki ağı internet servis sağlayıcısına bağlayan cihaz")]
AG_TF = (["Veriler internette paketlere bölünerek gönderilir.", "HTTPS bağlantısı şifrelidir.", "DNS, alan adını IP adresine çevirir.", "Farklı paketler farklı yollardan gidebilir."],
         [("Paketler her zaman aynı yoldan gider.", "Farklı yollardan gidip hedefte birleştirilebilir."), ("HTTP ile HTTPS arasında fark yoktur.", "HTTPS şifreli bağlantıdır."),
          ("İnternet tek bir büyük bilgisayardır.", "Birbirine bağlı milyonlarca ağdan oluşur."), ("IP adresi bilgisayarın adıdır.", "IP adresi sayısal bir adrestir.")])
KR = [("yazılım geliştirici", "programları tasarlayıp yazan kişi"), ("veri bilimci", "büyük verileri inceleyip anlam çıkaran kişi"), ("siber güvenlik uzmanı", "sistemleri saldırılara karşı koruyan kişi"),
      ("oyun geliştirici", "bilgisayar oyunları tasarlayıp yapan kişi"), ("arayüz tasarımcısı", "uygulamaların kullanıcı ekranlarını tasarlayan kişi"), ("ağ yöneticisi", "kurumların bilgisayar ağlarını kuran ve yöneten kişi"),
      ("yapay zekâ mühendisi", "makine öğrenmesi modelleri geliştiren kişi"), ("proje planı", "işin adımlarını, görev dağılımını ve süresini gösteren plan"), ("prototip", "fikri denemek için yapılan ilk örnek")]
KR_G = {"proje aşaması": ["problemi tanımlama", "plan yapma", "prototip üretme", "test etme", "sunum yapma", "kullanıcı görüşü alma"], "takım çalışması davranışı": ["görevleri paylaşmak", "fikirlere saygı göstermek", "düzenli iletişim kurmak", "birbirine geri bildirim vermek", "teslim tarihine uymak", "yardım istemekten çekinmemek"],
        "bilişim mesleği": ["yazılım geliştirici", "veri bilimci", "siber güvenlik uzmanı", "oyun geliştirici", "ağ yöneticisi", "arayüz tasarımcısı"]}
KR_TF = (["Projeye problemi tanımlayarak başlamak gerekir.", "Prototip, fikri test etmek için yapılır.", "Takım çalışmasında görev paylaşımı önemlidir.", "Kullanıcıdan alınan geri bildirim ürünü geliştirir."],
         [("Proje planı yapmak zaman kaybıdır.", "Plan işi düzenler ve gecikmeyi önler."), ("Prototip son ürünle aynıdır.", "Prototip denemek için yapılan ilk örnektir."),
          ("Test yapmak yalnızca proje bitince gerekir.", "Test sürekli yapılmalıdır."), ("Bilişim meslekleri yalnızca program yazmaktan ibarettir.", "Tasarım, güvenlik, veri ve ağ gibi birçok alan vardır.")])


def UNITS(grade):
    if grade == "7-sinif":
        return [
            I(6, [], "python-ile-programlamaya-giris", "Python ile metin tabanlı programlamaya giriş", "Python’a giriş",
              "Blok tabanlı programlamadan metin tabanlı programlamaya geçer; Python’da değişken, veri tipi, işleç ve ekrana yazdırma kullanır.",
              "değişkenler, veri tipleri (int, float, str, bool), atama, aritmetik işleçler, print ve input",
              "Değişken bir kutudur, = içine değer koyar", "Python satır satır çalışır; değişkenin değeri her atamada değişebilir.",
              ["Python’da <b>değişken</b> = ile değer alır: yas = 13. Metinler tırnak içinde yazılır.", "<b>//</b> tam bölme, <b>%</b> kalan verir. input() ile alınan veri metindir; sayıya çevirmek için int() kullanılır.",
               "<b>print()</b> ekrana yazar; + işareti metinleri birleştirir."],
              [("a = 5, b = 3, a = a + b ise a kaç olur?", ["a + b = 8.", "Yeni değer a değişkenine yazılır."], "8")],
              [("Metin ile sayıyı toplamaya çalışmak.", "Önce int() ile sayıya çevir."), ("print yerine Print yazmak.", "Python büyük-küçük harfe duyarlıdır.")],
              [("Neden Python?", "Okunması kolaydır ve bilimden oyuna kadar her alanda kullanılır."), ("Blok kodlamadan farkı nedir?", "Komutları yazarak veririz; daha esnektir ama yazım kurallarına dikkat etmek gerekir.")],
              lambda K: [("Program çıktıları", [(K.F(py_temel), 20)]), ("Veri tipleri", [(K.G(PY_G), 20)]), ("Kavramlar", [(K.P(PY, VQ, VB), 20)]),
                         ("Doğru mu, yanlış mı?", tf(K, PY_TF, "Python", "değişkenler")), ("Karışık sorular", [(K.F(py_temel), 10), (K.G(PY_G), 10)])]),
            I(6, [], "kosul-ve-dongu-yapilari", "Python’da koşul ve döngü yapıları", "Koşul ve döngüler",
              "Python’da if, elif ve else ile karar yapıları, for ve while ile döngüler kurar ve programın akışını izler.",
              "if, elif, else, karşılaştırma ve mantıksal işleçler, for ve range, while ve sonsuz döngü",
              "Koşul seçtirir, döngü tekrar ettirir", "Girinti hangi satırların koşula ya da döngüye ait olduğunu gösterir.",
              ["<b>if</b> koşul doğruysa çalışır; <b>elif</b> ve <b>else</b> diğer durumları ele alır.", "<b>for i in range(5)</b> döngüsü 0’dan 4’e kadar 5 kez döner; <b>while</b> koşul doğru olduğu sürece tekrar eder.",
               "<b>and</b> iki koşulun da, <b>or</b> en az birinin doğru olmasını ister."],
              [("for i in range(1, 4) hangi sayıları verir?", ["Başlangıç dahil, bitiş hariç."], "1, 2, 3")],
              [("İki noktayı (:) unutmak.", "if, for ve while satırları : ile biter."), ("while döngüsünde değişkeni güncellemeyi unutmak.", "Yoksa sonsuz döngü oluşur.")],
              [("for mu while mı?", "Tekrar sayısı biliniyorsa for, bir koşula bağlıysa while kullanılır."), ("Girinti neden önemli?", "Python blokları girintiyle ayırır.")],
              lambda K: [("Koşullar", [(K.F(py_kosul), 20)]), ("Döngüler", [(K.F(py_dongu), 20)]), ("Kavramlar", [(K.P(KD, VQ, VB), 20)]),
                         ("Doğru mu, yanlış mı?", tf(K, KD_TF, "koşullar", "döngüler")), ("Karışık sorular", [(K.F(py_kosul), 10), (K.F(py_dongu), 10)])]),
            I(6, [], "algoritma-ve-hata-ayiklama", "Algoritma tasarımı ve hata ayıklama", "Hata ayıklama",
              "Problemi çözmek için algoritma ve akış şeması hazırlar, Python programlarındaki sözdizimi, çalışma zamanı ve mantık hatalarını bulur.",
              "algoritma, sözde kod, akış şeması, hata türleri, hata mesajları ve test",
              "Hata mesajını oku, satırı bul", "Sözdizimi hatası programı durdurur; mantık hatası çalışır ama yanlış sonuç verir.",
              ["<b>Sözdizimi hatası</b>: kural ihlali (eksik iki nokta, tırnak). <b>Çalışma zamanı hatası</b>: sıfıra bölme gibi. <b>Mantık hatası</b>: yanlış sonuç.",
               "Hata mesajındaki hata türü ve satır numarası, hatayı bulmayı kolaylaştırır.", "Programı farklı ve uç değerlerle <b>test</b> etmek gerekir."],
              [("print(sayi) hangi hatayı verir?", ["sayi tanımlanmamış."], "NameError")],
              [("Çalışan programı hatasız sanmak.", "Sonuçları da kontrol et."), ("Hata mesajını okumadan kodu değiştirmek.", "Önce mesajı ve satırı oku.")],
              [("Hata ayıklamayı kolaylaştıran yöntem nedir?", "Ara değerleri print ile yazdırmak ya da adım adım çalıştırmak."), ("Akış şeması neden kullanılır?", "Programı yazmadan önce mantığını görmeyi sağlar.")],
              lambda K: [("Hata türleri", [(K.F(py_hata), 8), (K.F(D.block_debug), 12)]), ("Hata sınıflandırma", [(K.G(HT_G), 16), (K.F(D.block_debug), 4)]), ("Kavramlar", [(K.P(HT, VQ, VB), 20)]),
                         ("Algoritma", [(K.F(D.seq_order), 10), (K.F(py_kosul), 10)]), ("Doğru mu, yanlış mı?", tf(K, HT_TF, "hata ayıklama", "algoritmalar"))]),
            I(2, [], "robotik-kodlama", "Robotik kodlama ve sensörler", "Robotik kodlama",
              "Sensör ve çıkış birimlerini tanır, robotlar için ölçme, karar ve hareket döngüsüyle çalışan programlar tasarlar.",
              "sensörler, motorlar, LED ve buzzer, mikrodenetleyici, eşik değer, robotun hareket algoritması",
              "Ölç, karar ver, hareket et", "Robot sensörden okuduğu değeri eşik değerle karşılaştırır ve buna göre motorları çalıştırır.",
              ["<b>Sensörler</b> ölçer (giriş), <b>motor</b>, <b>LED</b> ve <b>buzzer</b> harekete geçer (çıkış).", "Program genellikle sürekli bir döngüde çalışır: ölç, karşılaştır, uygula.",
               "<b>Eşik değer</b>: örneğin mesafe 20 cm’den azsa dur."],
              [("Mesafe 12 cm, eşik 20 cm. Robot ne yapar?", ["12, 20 sayısından küçük.", "Engel yakın."], "durur ya da döner")],
              [("Sensörü çıkış birimi sanmak.", "Sensörler giriş birimidir."), ("Döngüyü unutmak.", "Robot sürekli ölçmezse engeli göremez.")],
              [("Robotlar nerede kullanılır?", "Fabrikalarda, tarımda, sağlıkta ve evlerde (robot süpürge)."), ("Hangi kartlar kullanılır?", "Okullarda sıkça mikrodenetleyici kartları ve eğitim robotları kullanılır.")],
              lambda K: [("Sensör kararları", [(K.F(D.sensor), 20)]), ("Giriş ve çıkış birimleri", [(K.G(RB_G), 20)]), ("Robot hareketi", [(K.F(D.robot), 20)]),
                         ("Kavramlar", [(K.P(RB, VQ, VB), 20)]), ("Doğru mu, yanlış mı?", tf(K, RB_TF, "robotlar", "sensörler"))]),
            I(2, [], "elektronik-tablolarla-veri-analizi", "Elektronik tablolarla veri analizi", "Veri analizi",
              "Elektronik tabloda formül ve işlevlerle veriyi işler, sıralar, filtreler ve uygun grafikle gösterir.",
              "hücre ve formül, TOPLA, ORTALAMA, MAK, EĞER ve EĞERSAY işlevleri, mutlak başvuru, sıralama, filtre ve grafikler",
              "Formül = ile başlar", "Doğru işlevi ve doğru grafiği seçmek veriyi anlamayı kolaylaştırır.",
              ["Formüller <b>=</b> ile başlar: =TOPLA(A1:A5). <b>EĞER</b> koşula göre değer verir.", "<b>Mutlak başvuru</b> $A$1 kopyalanınca değişmez.",
               "Zaman içindeki değişim için çizgi, oranlar için pasta, karşılaştırma için sütun grafiği seçilir."],
              [("=ORTALAMA(A1:A4), değerler 4, 6, 8, 10 ise?", ["Toplam 28.", "28 / 4."], "7")],
              [("Formülü = olmadan yazmak.", "Hücre metin olarak kalır."), ("Pasta grafiğiyle zaman değişimini göstermek.", "Çizgi grafiği kullan.")],
              [("Filtre veriyi siler mi?", "Hayır, yalnızca koşula uymayan satırları gizler."), ("EĞERSAY ne yapar?", "Bir aralıkta koşula uyan hücreleri sayar.")],
              lambda K: [("Formüller", [(K.F(D.tablo), 20)]), ("Grafik seçimi", [(K.G(TB_G), 20)]), ("Kavramlar", [(K.P(TB, VQ, VB), 20)]),
                         ("Doğru mu, yanlış mı?", tf(K, TB_TF, "elektronik tablolar", "grafikler")), ("Karışık sorular", [(K.F(D.tablo), 10), (K.G(TB_G), 10)])]),
            I(4, [], "siber-guvenlik-ve-dijital-ayak-izi", "Siber güvenlik, siber zorbalık ve dijital ayak izi", "Siber güvenlik",
              "Dijital ayak izinin farkına varır, kişisel verilerini korur, siber zorbalık ve oltalama karşısında doğru davranışları uygular.",
              "dijital ayak izi, kişisel veriler ve KVKK, güçlü parola ve iki adımlı doğrulama, oltalama, kötü amaçlı yazılım ve siber zorbalık",
              "İnternete giren iz bırakır", "Kişisel verilerini paylaşma, güçlü parola kullan, şüpheli bağlantılara tıklama ve zorbalığı bildir.",
              ["Paylaştığımız her şey <b>dijital ayak izi</b> bırakır ve silinmesi çok zordur.", "<b>Güçlü parola</b> uzun olur; harf, rakam ve sembol içerir. <b>İki adımlı doğrulama</b> ek koruma sağlar.",
               "<b>Siber zorbalığa</b> uğrayan kişi mesajları saklamalı ve güvendiği bir yetişkine anlatmalıdır."],
              [("Hangi parola daha güçlü: ‘ayse2010’ mi, ‘Kum!Saat7Deniz’ mi?", ["Uzunluk ve karakter çeşidine bak."], "Kum!Saat7Deniz")],
              [("Her hesapta aynı parolayı kullanmak.", "Her hesap için farklı parola seç."), ("Zorbalık mesajlarını silmek.", "Kanıt olarak sakla ve bildir.")],
              [("KVKK nedir?", "Kişisel Verilerin Korunması Kanunu; verilerin izinsiz işlenmesini önler."), ("Oltalamayı nasıl anlarım?", "Acele ettiren, şifre isteyen ve adresi garip görünen mesajlara dikkat et.")],
              lambda K: [("Parola ve şifreleme", [(K.F(D.sifre), 20)]), ("Kişisel veri ve güvenli davranış", [(K.G(SG_G), 20)]), ("Kavramlar", [(K.P(SG, VQ, VB), 20)]),
                         ("Doğru mu, yanlış mı?", tf(K, SG_TF, "siber güvenlik", "dijital ayak izi")), ("Karışık sorular", [(K.F(D.sifre), 10), (K.G(SG_G), 10)])]),
        ]
    return [
        I(6, [], "listeler-ve-fonksiyonlar", "Python’da listeler ve fonksiyonlar", "Listeler ve fonksiyonlar",
          "Python’da listelerle veri saklar ve işler, tekrar eden işleri fonksiyonlara ayırır ve fonksiyonlardan değer döndürür.",
          "liste oluşturma, indeks, append, len, sort, max ve min, listeyi döngüyle gezme, def ile fonksiyon, parametre ve return",
          "Liste çok değeri, fonksiyon çok satırı toplar", "Listede indeks 0’dan başlar; fonksiyon return ile sonucu geri verir.",
          ["<b>Liste</b> birden çok değeri sırayla saklar: notlar = [70, 85, 90]. İlk eleman notlar[0], son eleman notlar[-1].",
           "<b>append</b> ekler, <b>len</b> eleman sayısını, <b>sort</b> sıralamayı yapar.", "<b>def</b> ile fonksiyon tanımlanır; <b>return</b> sonucu döndürür ve fonksiyon tekrar tekrar kullanılabilir."],
          [("notlar = [70, 85, 90] ise notlar[1] nedir?", ["İndeks 0’dan başlar."], "85")],
          [("İlk elemanın indeksini 1 sanmak.", "İlk eleman 0 indeksindedir."), ("return yerine print kullanmak.", "print yalnızca yazar; return değeri geri verir.")],
          [("Fonksiyon neden kullanılır?", "Aynı kodu tekrar yazmamak ve programı parçalara ayırmak için."), ("Liste ile değişkenin farkı nedir?", "Değişken tek değer, liste birçok değer tutar.")],
          lambda K: [("Liste işlemleri", [(K.F(py_liste), 20)]), ("Fonksiyonlar", [(K.F(py_fonk), 20)]), ("Kavramlar", [(K.P(PY + [("liste", "birden çok değeri sırayla saklayan veri yapısı"), ("return", "fonksiyonun sonucu geri vermesi")], VQ, VB), 20)]),
                     ("Döngü ve liste", [(K.F(py_liste), 10), (K.F(py_dongu), 10)]), ("Karışık sorular", [(K.F(py_fonk), 10), (K.F(py_liste), 10)])]),
        I(6, [], "arama-ve-siralama-algoritmalari", "Arama ve sıralama algoritmaları", "Arama ve sıralama",
          "Doğrusal ve ikili aramayı, kabarcık ve seçmeli sıralamayı adım adım uygular ve algoritmaların hızını karşılaştırır.",
          "doğrusal arama, ikili arama, kabarcık sıralaması, seçmeli sıralama, adım sayısı ve verimlilik",
          "İkili arama her adımda yarıya indirir", "İkili arama yalnızca sıralı listede çalışır ama çok hızlıdır; doğrusal arama her listede çalışır.",
          ["<b>Doğrusal arama</b> elemanları baştan sona tek tek denetler.", "<b>İkili arama</b> sıralı listenin ortasına bakar ve aramayı her adımda yarıya indirir.",
           "<b>Kabarcık sıralaması</b> yan yana elemanları karşılaştırır; <b>seçmeli sıralama</b> en küçüğü bulup başa koyar."],
          [("1.000 elemanlı sıralı listede ikili arama en fazla kaç adım?", ["2 üzeri 10 = 1.024."], "yaklaşık 10")],
          [("Sırasız listede ikili arama yapmak.", "Liste önce sıralanmalıdır."), ("Kabarcık sıralamasının tek turda bittiğini sanmak.", "Liste sıralanana kadar turlar tekrar eder.")],
          [("Hangi sıralama daha hızlı?", "Büyük listelerde birleştirme ve hızlı sıralama gibi algoritmalar kabarcık sıralamasından çok daha hızlıdır."), ("Arama motorları nasıl hızlı bulur?", "Verileri önceden düzenleyip dizinler.")],
          lambda K: [("Arama", [(K.F(arama), 20)]), ("Sıralama", [(K.F(siralama), 20)]), ("Liste ile arama", [(K.F(D.search), 10), (K.F(py_liste), 10)]),
                     ("Karışık sorular", [(K.F(arama), 10), (K.F(siralama), 10)]), ("Algoritmalar", [(K.F(siralama), 10), (K.F(arama), 10)])]),
        I(5, [], "yapay-zeka-ve-makine-ogrenmesi", "Yapay zekâ ve makine öğrenmesi", "Yapay zekâ",
          "Makine öğrenmesinin verilerden nasıl öğrendiğini açıklar, basit modellerin doğruluğunu hesaplar ve yapay zekânın etik sorunlarını tartışır.",
          "yapay zekâ uygulamaları, eğitim ve test verisi, denetimli öğrenme, sınıflandırma, en yakın komşu, doğruluk oranı ve yanlılık",
          "Yapay zekâ verilerden öğrenir", "Modelin iyi olması verilerin çeşitli ve doğru olmasına bağlıdır; sonuçları her zaman kontrol etmek gerekir.",
          ["<b>Makine öğrenmesi</b>: model, <b>eğitim verisindeki</b> örneklerden kural çıkarır, <b>test verisiyle</b> ölçülür.", "<b>Doğruluk oranı</b> = doğru tahmin sayısı / toplam tahmin.",
           "Tek yanlı veriler <b>yanlılığa</b> yol açar; yapay zekânın sonuçları doğrulanmalıdır."],
          [("100 tahminden 85 tanesi doğru. Doğruluk oranı?", ["85 / 100."], "%85")],
          [("Yapay zekânın hiç yanılmadığını sanmak.", "Yapay zekâ da hata yapar."), ("Eğitim ve test verisini karıştırmak.", "Model eğitim verisiyle öğrenir, test verisiyle ölçülür.")],
          [("Yapay zekâ ödev yazabilir mi?", "Yazabilir ama bilgiler yanlış olabilir; kendi emeğini katmak ve kaynakları kontrol etmek gerekir."), ("Yanlılık nasıl azalır?", "Çeşitli ve dengeli verilerle eğitilerek.")],
          lambda K: [("Doğruluk oranı", [(K.F(D.dogruluk), 20)]), ("Öğrenme türleri ve en yakın komşu", [(K.F(D.ogrenme), 8), (K.F(D.komsu), 12)]), ("Kavramlar", [(K.P(YZ, VQ, VB), 20)]),
                     ("Uygulamalar", [(K.G(YZ_G), 20)]), ("Doğru mu, yanlış mı?", tf(K, YZ_TF, "yapay zekâ", "makine öğrenmesi"))]),
        I(2, [], "nesnelerin-interneti-ve-akilli-sistemler", "Nesnelerin interneti ve akıllı sistemler", "Nesnelerin interneti",
          "Nesnelerin interneti ve akıllı sistemlerin nasıl çalıştığını açıklar, sensör verisine göre karar veren sistemler tasarlar ve güvenlik risklerini değerlendirir.",
          "IoT cihazları, akıllı ev ve akıllı şehir, bulut, sensör verisi ve otomasyon, veri gizliliği ve cihaz güvenliği",
          "Sensör ölçer, internet taşır, uygulama yönetir", "IoT cihazları veri toplar ve paylaşır; parolalarını değiştirmek ve güncel tutmak gerekir.",
          ["<b>Nesnelerin interneti</b>: sensörlü cihazlar internete bağlanır ve veri paylaşır.", "Veriler çoğu zaman <b>bulutta</b> saklanır ve telefondan izlenir.",
           "IoT cihazlarının fabrika parolaları değiştirilmeli ve <b>güncellemeleri</b> yapılmalıdır."],
          [("Nem %30 sayısının altına inince sulama başlıyor. Nem %25 ise?", ["25, 30 sayısından küçük."], "sulama başlar")],
          [("IoT cihazlarını güvenlik riski olmadan düşünmek.", "Parola ve güncellemelere dikkat et."), ("Bulutu fiziksel bir yer sanmamak.", "Veriler sunucularda saklanır.")],
          [("Akıllı şehirler ne kazandırır?", "Trafik, enerji ve atık yönetimini verilerle iyileştirir."), ("IoT verileri kimin?", "Kullanıcının; hangi verilerin toplandığını bilmek ve izin vermek önemlidir.")],
          lambda K: [("Sensör kararları", [(K.F(D.sensor), 20)]), ("IoT cihazları", [(K.G(NI_G), 20)]), ("Kavramlar", [(K.P(NI, VQ, VB), 20)]),
                     ("Doğru mu, yanlış mı?", tf(K, NI_TF, "nesnelerin interneti", "akıllı sistemler")), ("Karışık sorular", [(K.F(D.sensor), 10), (K.G(NI_G), 10)])]),
        I(3, [], "internet-ve-aglarin-calismasi", "İnternet ve ağların çalışması", "İnternet ve ağlar",
          "İnternette verinin paketlere bölünerek nasıl iletildiğini, IP adresi, DNS ve protokollerin görevlerini açıklar ve aktarım sürelerini hesaplar.",
          "IP adresi, DNS, yönlendirici, modem, paketler, protokoller ve HTTPS, bant genişliği ve aktarım süresi",
          "Veri paketlere bölünüp yolculuk eder", "DNS adı adrese çevirir, yönlendiriciler paketleri yönlendirir, HTTPS bağlantıyı şifreler.",
          ["Veriler küçük <b>paketlere</b> bölünür; her paket hedefe farklı yoldan gidebilir.", "<b>DNS</b> alan adını IP adresine çevirir; <b>yönlendiriciler</b> paketleri ağlar arasında taşır.",
           "Aktarım süresi = dosya boyutu (bit) / bağlantı hızı. 1 bayt = 8 bit."],
          [("40 MB dosya, 80 Mbps bağlantı. Kaç saniye?", ["40 MB = 320 Mb.", "320 / 80."], "4 saniye")],
          [("Bayt ile biti karıştırmak.", "1 bayt = 8 bit."), ("HTTP ve HTTPS’i aynı sanmak.", "HTTPS şifrelidir.")],
          [("İnternetin sahibi var mı?", "Tek bir sahibi yoktur; birbirine bağlı birçok ağdan oluşur."), ("Paketler neden bölünür?", "Ağ verimli kullanılır ve kaybolan parça yeniden gönderilebilir.")],
          lambda K: [("Aktarım süresi", [(K.F(D.hiz), 20)]), ("Paketler", [(K.F(D.paket), 20)]), ("Kavramlar", [(K.P(AG, VQ, VB), 20)]),
                     ("Doğru mu, yanlış mı?", tf(K, AG_TF, "internet", "ağlar")), ("Karışık sorular", [(K.F(D.hiz), 10), (K.F(D.birimler), 10)])]),
        I(1, [], "bilisim-meslekleri-ve-proje-gelistirme", "Bilişim meslekleri ve proje geliştirme", "Meslekler ve projeler",
          "Bilişim alanındaki meslekleri tanır, bir dijital ürün projesini planlar, takım hâlinde geliştirir, test eder ve sunar.",
          "bilişim meslekleri, proje aşamaları, görev dağılımı, prototip, test, geri bildirim ve sunum",
          "Planla, üret, test et, geliştir", "İyi bir proje problemi tanımlayarak başlar, prototiple denenir ve geri bildirimle geliştirilir.",
          ["Proje aşamaları: <b>problemi tanımlama</b>, plan, <b>prototip</b>, test ve sunum.", "Takımda görevler paylaşılır ve düzenli iletişim kurulur.",
           "Bilişimde yazılım geliştirici, veri bilimci, siber güvenlik uzmanı ve oyun geliştirici gibi birçok meslek vardır."],
          [("Bir uygulamanın ilk deneme sürümüne ne denir?", ["Fikri denemek için yapılır."], "prototip")],
          [("Plan yapmadan kodlamaya başlamak.", "Önce problemi ve adımları netleştir."), ("Geri bildirimi önemsememek.", "Kullanıcı görüşleri ürünü geliştirir.")],
          [("Bilişim meslekleri için ne gerekir?", "Problem çözme, matematik, takım çalışması ve sürekli öğrenme."), ("Proje nasıl sunulur?", "Problemi, çözümü, test sonuçlarını ve geliştirme fikirlerini kısa ve açık anlatarak.")],
          lambda K: std(K, KR, KR_G, KR_TF, "proje geliştirme", "takım çalışması")),
    ]
