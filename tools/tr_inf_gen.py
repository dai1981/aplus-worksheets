# -*- coding: utf-8 -*-
"""Türkiye / Bilişim Teknolojileri ve Yazılım: Türkçe soru üreticileri (id_inf_gen ve kr_inf_gen'den uyarlandı).
fn(R) -> item ya da None。5–6. sınıf blok tabanlı programlama kullanır, kodlar blok biçiminde gösterilir.
Sayı ve değişkenlerin hemen ardına ek getirilmez（“%d kez”, “%d adım” gibi yazılır）。"""
from tr_sci import it, num
from fr_inf_gen import code, lst


def mil(n):
    """1.000, 12.345 (binlik ayırıcı nokta)"""
    s = "{:,}".format(abs(n)).replace(",", ".")
    return ("−" if n < 0 else "") + s


def sq(q, a, wrong, e):
    out = []
    for w in wrong:
        w = str(w)
        if w.strip().lower() != str(a).strip().lower() and w.strip().lower() not in [x.lower() for x in out]:
            out.append(w)
    if len(out) < 3:
        return None
    return it(q, str(a), out[:3], e)


def _f(x):
    if isinstance(x, int) or float(x).is_integer():
        return mil(int(round(x)))
    return num(x)


def nq(q, ans, wrongs, unit, e, neg=False):
    a = _f(ans)
    out = []
    for w in wrongs:
        if w is None:
            continue
        if (w < 0 and not neg) or w == 0:
            continue
        s = _f(w)
        if s != a and s not in out:
            out.append(s)
    if len(out) < 3:
        return None
    if unit == "%":
        return it(q, "%" + a, ["%" + x for x in out[:3]], e)
    u = (" " + unit) if unit else ""
    return it(q, a + u, [x + u for x in out[:3]], e)


# ------------------------------------------------------------ algoritma ve bloklar
YON = ["kuzey", "doğu", "güney", "batı"]


def robot(R):
    x, y, d = 0, 0, 0
    cmds = []
    for _ in range(R.randint(4, 7)):
        c = R.choice(["1 adım ileri git", "1 adım ileri git", "2 adım ileri git", "sağa dön", "sola dön"])
        cmds.append(c)
        if c.endswith("git"):
            n = int(c[0])
            x += [0, 1, 0, -1][d] * n
            y += [1, 0, -1, 0][d] * n
        elif c.startswith("sağa"):
            d = (d + 1) % 4
        else:
            d = (d - 1) % 4
    q = code(cmds) + "Robot (0, 0) noktasından <b>kuzeye</b> bakarak başlıyor. Dönme blokları robotu yerinde 90 derece çevirir. "
    if R.random() < 0.5:
        a = "(%d, %d)" % (x, y)
        return sq(q + "Bütün bloklar çalıştıktan sonra robot hangi noktadadır?", a, ["(%d, %d)" % (y, x), "(%d, %d)" % (x + 1, y), "(%d, %d)" % (x, y - 1), "(%d, %d)" % (-x, y)],
                  "Blokları sırayla izle ve robotun baktığı yönü her dönüşte güncelle. Kuzeye gidince y, doğuya gidince x bir artar.")
    return sq(q + "Bütün bloklar çalıştıktan sonra robot hangi yöne bakar?", YON[d], [z for z in YON if z != YON[d]],
              "Sağa dönüş sırası kuzey → doğu → güney → batı şeklindedir; sola dönüş bunun tersidir.")


SEKIL = {3: "eşkenar üçgen", 4: "kare", 5: "düzgün beşgen", 6: "düzgün altıgen", 8: "düzgün sekizgen"}


def block_loop(R):
    k = R.randrange(4)
    n, m = R.randint(2, 6), R.randint(2, 5)
    if k == 0:
        L = ["puan = 0 yap", "[%d kez tekrarla]" % n, "  puanı %d değiştir" % m, "puanı söyle"]
        return nq(code(L) + "Kukla en sonda hangi sayıyı söyler?", n * m, [n + m, m, n * m + m, n * (m + 1)], "",
                  "Puana %d sayısı %d kez eklenir: %d × %d = %d." % (m, n, n, m, n * m))
    if k == 1:
        L = ["[%d kez tekrarla]" % n, "  [%d kez tekrarla]" % m, "    el çırp"]
        return nq(code(L) + "Toplam kaç kez el çırpılır?", n * m, [n + m, n, m, n * m + 1], "",
                  "İç döngü %d kez, dış döngü %d kez çalışır: %d × %d = %d." % (m, n, n, m, n * m))
    if k == 2:
        s = R.choice(sorted(SEKIL))
        L = ["kalemi bastır", "[%d kez tekrarla]" % s, "  %d adım git" % R.choice([50, 60, 80, 100]), "  %d derece sağa dön" % (360 // s)]
        return sq(code(L) + "Bu bloklar hangi şekli çizer?", SEKIL[s], [v for kk, v in sorted(SEKIL.items()) if kk != s],
                  "Aynı uzunlukta %d kez gidip her seferinde %d derece dönmek, %d kenarlı bir şekil çizer: %s." % (s, 360 // s, s, SEKIL[s]))
    a = R.randint(1, 4)
    L = ["x = %d yap" % a, "[x > 10 olana kadar tekrarla]", "  x değerini %d değiştir" % m]
    xx, c = a, 0
    while not xx > 10:
        xx += m
        c += 1
    return nq(code(L) + "Döngünün içindeki blok kaç kez çalışır?", c, [c + 1, c - 1 if c > 1 else c + 2, 10 // m, 10], "",
              "x değeri %d ile başlar, her seferinde %d artar ve %d olunca döngü durur: %d kez." % (a, m, xx, c))


def block_if(R):
    k = R.randrange(3)
    if k == 0:
        t = R.randint(10, 35)
        lim = R.choice([20, 25, 28])
        L = ["sıcaklık = sıcaklık sensörü değeri yap", "[eğer sıcaklık > %d ise]" % lim, "  vantilatörü aç", "[değilse]", "  vantilatörü kapat"]
        a = "vantilatörü aç" if t > lim else "vantilatörü kapat"
        return sq(code(L) + "Sensör <b>%d</b> derece ölçerse hangi blok çalışır?" % t, a,
                  ["vantilatörü kapat" if a == "vantilatörü aç" else "vantilatörü aç", "iki blok da çalışır", "hiçbir blok çalışmaz"],
                  "%d sayısı %d sayısından %s, bu yüzden koşul %s." % (t, lim, "büyüktür" if t > lim else "büyük değildir", "doğrudur" if t > lim else "yanlıştır"))
    if k == 1:
        n = R.randint(1, 40)
        L = ["[eğer (sayı mod 2) = 0 ise]", "  “çift” de", "[değilse]", "  “tek” de"]
        a = "çift" if n % 2 == 0 else "tek"
        return sq(code(L) + "Sayı <b>%d</b> olduğunda kukla ne der?" % n, a, ["tek" if a == "çift" else "çift", "hiçbir şey demez", "önce çift, sonra tek"],
                  "%d sayısının 2 ile bölümünden kalan %d olur." % (n, n % 2))
    v = R.randint(0, 100)
    L = ["[eğer ışık < 30 ise]", "  lambayı tam yak", "[değilse eğer ışık < 70 ise]", "  lambayı kıs", "[değilse]", "  lambayı söndür"]
    a = "lambayı tam yak" if v < 30 else ("lambayı kıs" if v < 70 else "lambayı söndür")
    return sq(code(L) + "Işık sensörü <b>%d</b> değerini ölçerse hangi blok çalışır?" % v, a,
              [x for x in ["lambayı tam yak", "lambayı kıs", "lambayı söndür", "hiçbir blok çalışmaz"] if x != a],
              "Koşullar yukarıdan aşağıya denetlenir; yalnız ilk doğru koşulun bloğu çalışır.")


def degisken(R):
    k = R.randrange(4)
    a, c = R.randint(2, 15), R.randint(2, 9)
    if k == 0:
        L = ["can = %d yap" % a, "canı −%d değiştir" % c, "canı %d değiştir" % (c + 1), "canı söyle"]
        return nq(code(L) + "Kukla en sonda hangi sayıyı söyler?", a + 1, [a, a - c, a + c + 1, a + 2 * c + 1], "",
                  "%d − %d + %d = %d." % (a, c, c + 1, a + 1))
    if k == 1:
        L = ["puan = %d yap" % a, "puan = puan × 2 yap", "puanı %d değiştir" % c, "puanı söyle"]
        return nq(code(L) + "Kukla en sonda hangi sayıyı söyler?", 2 * a + c, [a + c, 2 * (a + c), 2 * a, a * c], "",
                  "Puan önce %d, sonra %d, en sonda %d olur." % (a, 2 * a, 2 * a + c))
    if k == 2:
        L = ["x = %d yap" % a, "y = %d yap" % c, "x = y yap", "y = x yap", "x ve y değerlerini söyle"]
        return sq(code(L) + "Kukla hangi değerleri söyler?", "x = %d, y = %d" % (c, c), ["x = %d, y = %d" % (c, a), "x = %d, y = %d" % (a, a), "x = %d, y = %d" % (a, c)],
                  "x = y yapılınca x değeri %d olur; ardından y = x yapılınca y yine %d olur. Değerler yer değiştirmez." % (c, c))
    n = R.randint(3, 6)
    L = ["toplam = 0 yap", "sayaç = 1 yap", "[%d kez tekrarla]" % n, "  toplamı sayaç kadar değiştir", "  sayacı 1 değiştir", "toplamı söyle"]
    return nq(code(L) + "Kukla en sonda hangi sayıyı söyler?", n * (n + 1) // 2, [n * n, n * (n - 1) // 2, n + 1, n * (n + 1)], "",
              "Toplama sırasıyla 1, 2, …, %d eklenir: %d." % (n, n * (n + 1) // 2))


ISLER = [(["suyu kaynat", "demliğe çay koy", "kaynar suyu dök", "demlenmesini bekle"], "çay demleme"),
         (["diş macununu fırçaya sık", "dişleri fırçala", "ağzını çalkala", "fırçayı yıka"], "diş fırçalama"),
         (["saksıya toprak koy", "tohumu ek", "üstünü toprakla ört", "sula"], "tohum ekme"),
         (["bilgisayarı aç", "oturum aç", "programı başlat", "dosyayı kaydet"], "bilgisayarla çalışma"),
         (["iki dilim ekmek al", "ekmeğe peynir koy", "dilimleri üst üste koy", "ikiye kes"], "sandviç hazırlama"),
         (["trafik ışığına bak", "yeşil ışığı bekle", "sağa sola bak", "yaya geçidinden geç"], "karşıdan karşıya geçme"),
         (["fotoğrafı seç", "fotoğrafı düzenle", "açıklama yaz", "paylaş"], "sınıf panosuna fotoğraf ekleme"),
         (["konu belirle", "bilgi topla", "slaytları hazırla", "sunumu yap"], "sunum hazırlama"),
         (["malzemeleri hazırla", "yumurtaları kır", "karıştır", "tavada pişir"], "omlet yapma")]


def seq_order(R):
    st, name = R.choice(ISLER)
    if R.random() < 0.5:
        i = R.randint(0, 3)
        return sq("‘%s’ algoritmasında <b>%s</b> adım hangisidir?" % (name.capitalize(), ["birinci", "ikinci", "üçüncü", "dördüncü"][i]), st[i], [s for s in st if s != st[i]],
                  "Doğru sıra: %s." % " → ".join(st))
    p = st[:]
    while p == st:
        R.shuffle(p)
    return sq("‘%s’ algoritmasının adımları hangi seçenekte doğru sıradadır?" % name.capitalize(), " → ".join(st),
              [" → ".join(p), " → ".join(st[::-1]), " → ".join(st[1:] + st[:1])], "Doğru sıra: %s." % " → ".join(st))


def block_debug(R):
    s = R.choice(sorted(SEKIL))
    k = R.randrange(2)
    step = R.choice([50, 80, 100])
    if k == 0:
        bad = R.choice([x for x in (45, 60, 90, 120, 72) if x != 360 // s])
        L = ["kalemi bastır", "[%d kez tekrarla]" % s, "  %d adım git" % step, "  %d derece sağa dön" % bad]
        a = "dönme açısını %d derece yapmalı" % (360 // s)
        return sq(code(L) + "Elif bu bloklarla <b>%s</b> çizmek istiyor ama şekil kapanmıyor. Hatayı nasıl düzeltmeli?" % SEKIL[s], a,
                  ["tekrar sayısını %d yapmalı" % (s + 1), "adım sayısını %d yapmalı" % (step * 2), "sağa yerine sola dönmeli"],
                  "Düzgün bir şeklin dış açıları toplamı 360 derecedir: 360 ÷ %d = %d." % (s, 360 // s))
    badn = R.choice([x for x in (3, 4, 5, 6, 8) if x != s])
    L = ["kalemi bastır", "[%d kez tekrarla]" % badn, "  %d adım git" % step, "  %d derece sağa dön" % (360 // s)]
    a = "tekrar sayısını %d yapmalı" % s
    return sq(code(L) + "Can bu bloklarla <b>%s</b> çizmek istiyor ama sonuç yanlış. Hatayı nasıl düzeltmeli?" % SEKIL[s], a,
              ["dönme açısını %d derece yapmalı" % (360 // badn), "adım sayısını %d yapmalı" % (step // 2), "kalemi kaldırmalı"],
              "%s çizmek için %d kenar gerekir, yani blok %d kez tekrarlanmalı." % (SEKIL[s].capitalize(), s, s))


def search(R):
    xs = R.sample(range(1, 60), 8)
    x = R.choice(xs)
    i = xs.index(x)
    return nq("Sıralı aramada <b>%d</b> sayısı %s listesinde baştan sona doğru aranıyor. Sayı bulunana kadar kaç karşılaştırma yapılır?" % (x, lst(xs)), i + 1,
              [i, 8, i + 2, 8 - i], "", "Her adımda bir eleman karşılaştırılır; aranan sayı listenin %s sırasındadır." % ["birinci", "ikinci", "üçüncü", "dördüncü", "beşinci", "altıncı", "yedinci", "sekizinci"][i])


# ------------------------------------------------------------ veri boyutu
def birimler(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([2, 3, 4, 5, 8, 16, 32, 64])
        u, f = R.choice([("KB", 1000), ("MB", 10 ** 6), ("GB", 10 ** 9)])
        return nq("<b>%d %s</b> kaç bayttır? (1 KB = 1.000 bayt alınız.)" % (n, u), n * f, [n * f // 1000 if f > 1000 else n * 1024, n * f * 8, n * f * 10, n * f // 8], "bayt",
                  "%d × %s = %s bayt." % (n, mil(f), mil(n * f)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512])
        return nq("<b>%d bayt</b> kaç bittir?" % n, n * 8, [n // 8 if n >= 8 else n * 4, n * 2, n * 16, n * 10], "bit", "1 bayt = 8 bit olduğundan %d × 8 = %d bit." % (n, n * 8))
    if k == 2:
        g = R.choice([16, 32, 64, 128, 256, 500])
        f = R.choice([2, 4, 5, 8])
        return nq("<b>%d GB</b> kapasiteli bir USB belleğe her biri %d MB olan dosyalardan en fazla kaç tane sığar? (1 GB = 1.000 MB alınız.)" % (g, f), g * 1000 // f,
                  [g * 1024 // f, g // f, g * 1000 * f, g * 100 // f], "dosya", "%d GB = %s MB ve %s ÷ %d = %s." % (g, mil(g * 1000), mil(g * 1000), f, mil(g * 1000 // f)))
    n = R.choice([2, 3, 4, 5, 10])
    m = R.choice([2, 3, 4, 5, 6, 8])
    return nq("Bir klasörde her biri <b>%d MB</b> olan %d fotoğraf var. Klasörün toplam boyutu kaç MB olur?" % (m, n), n * m, [n + m, n * m * 8, n * m + m, n * m * 10], "MB",
              "%d × %d = %d MB." % (n, m, n * m))


def resim(R):
    k = R.randrange(3)
    w, h = R.choice([(4000, 3000), (1920, 1080), (1280, 720), (800, 600), (640, 480), (1024, 768)])
    if k == 0:
        return nq("<b>%s × %s</b> piksel boyutundaki bir görselde kaç piksel vardır?" % (mil(w), mil(h)), w * h, [w + h, w * h * 3, w * h // 2, w * h * 8], "piksel",
                  "%s × %s = %s piksel." % (mil(w), mil(h), mil(w * h)))
    if k == 1:
        mb = w * h * 3 / 1000000
        return nq("<b>%s × %s</b> piksel boyutundaki bir görsel, piksel başına 3 bayt (RGB) ile sıkıştırılmadan kaydediliyor. Dosya yaklaşık kaç MB olur? (1 MB = 1.000.000 bayt)" % (mil(w), mil(h)), mb,
                  [w * h / 1000000, mb * 8, mb * 2, mb / 2], "MB", "%s × %s × 3 = %s bayt." % (mil(w), mil(h), mil(w * h * 3)))
    bits = R.choice([1, 2, 4, 8, 16, 24])
    return nq("Piksel başına <b>%d bit</b> kullanılırsa en fazla kaç farklı renk gösterilebilir?" % bits, 2 ** bits, [bits * 2, 2 ** bits - 1, bits ** 2, 2 ** (bits + 1)], "renk",
              "%d bit ile 2 üzeri %d = %s farklı birleşim yapılır." % (bits, bits, mil(2 ** bits)))


def rle(R):
    s = "".join(R.choice("BS") * R.randint(1, 5) for _ in range(R.randint(3, 5)))
    runs = []
    for c in s:
        if runs and runs[-1][1] == c:
            runs[-1][0] += 1
        else:
            runs.append([1, c])
    enc = "".join("%d%s" % (n, c) for n, c in runs)
    if R.random() < 0.5:
        return sq("Siyah (S) ve beyaz (B) piksellerden oluşan bir satır <b>%s</b> şeklindedir. Tekrar sayısıyla sıkıştırma (önce sayı, sonra renk) uygulanırsa sonuç ne olur?" % s, enc,
                  ["".join("%s%d" % (c, n) for n, c in runs), "".join("%d%s" % (n + 1, c) for n, c in runs), "%d%s" % (len(s), s[0]), "".join("1" + c for c in s[:4])],
                  "Art arda gelen aynı renkler sayılır: %s." % enc)
    return sq("Sıkıştırılmış <b>%s</b> satırı hangi piksel dizisini gösterir?" % enc, s,
              [s[::-1] if s[::-1] != s else s + "B", s[1:] + s[0] if s[1:] + s[0] != s else s + "S", "".join("S" if c == "B" else "B" for c in s)],
              "Her renk, önündeki sayı kadar tekrarlanır.")


def ses(R):
    k = R.randrange(3)
    if k == 0:
        hz = R.choice([8000, 16000, 22050, 44100, 48000])
        bit = R.choice([8, 16])
        s = R.choice([1, 2, 5, 10])
        by = hz * bit // 8 * s
        return nq("Örnekleme hızı %s Hz, örnek başına %d bit olan tek kanallı (mono) bir ses <b>%d saniye</b> boyunca sıkıştırılmadan kaydediliyor. Dosya kaç bayt olur?" % (mil(hz), bit, s), by,
                  [hz * bit * s, hz * s, by * 2, hz * bit // 8], "bayt", "%s × %d ÷ 8 × %d = %s bayt." % (mil(hz), bit, s, mil(by)))
    if k == 1:
        fps = R.choice([24, 25, 30, 60])
        s = R.choice([2, 5, 10, 20, 30, 60])
        return nq("Saniyede <b>%d kare</b> (fps) ile çekilen <b>%d saniyelik</b> bir videoda kaç kare vardır?" % (fps, s), fps * s, [fps + s, fps * s * 2, fps * (s - 1), s * 10], "kare",
                  "%d × %d = %s kare." % (fps, s, mil(fps * s)))
    mb = R.choice([2, 3, 4, 5, 8])
    dk = R.choice([2, 3, 4, 5, 10])
    return nq("Bir müzik dosyası dakikada yaklaşık <b>%d MB</b> yer kaplıyor. <b>%d dakikalık</b> bir şarkı yaklaşık kaç MB olur?" % (mb, dk), mb * dk, [mb + dk, mb * dk * 60, mb * (dk + 1), mb * dk * 8], "MB",
              "%d × %d = %d MB." % (mb, dk, mb * dk))


# ------------------------------------------------------------ elektronik tablo
def tablo(R):
    A = [R.randint(2, 30) for _ in range(4)]
    B_ = [R.randint(2, 30) for _ in range(4)]
    tab = ("<table class='sn-table'><tr><th></th><th>A</th><th>B</th></tr>" + "".join("<tr><th>%d</th><td>%d</td><td>%d</td></tr>" % (i + 1, A[i], B_[i]) for i in range(4)) + "</table>")
    k = R.randrange(7)
    if k == 0:
        return nq(tab + "<b>=TOPLA(A1:A4)</b> formülünün sonucu nedir?", sum(A), [sum(A) - A[0], sum(B_), sum(A) + A[3], A[0] + A[3]], "", "A1 ile A4 arasındaki hücrelerin toplamı %d." % sum(A))
    if k == 1:
        return nq(tab + "<b>=MAK(B1:B4)</b> formülünün sonucu nedir?", max(B_), [min(B_), sum(B_), B_[3], max(A) if max(A) != max(B_) else max(B_) + 1], "",
                  "B1 ile B4 arasındaki en büyük değer %d." % max(B_))
    if k == 2:
        return nq(tab + "<b>=MİN(A1:A4)</b> formülünün sonucu nedir?", min(A), [max(A), sum(A), A[0] if A[0] != min(A) else A[1], min(B_) if min(B_) != min(A) else min(A) + 1], "",
                  "A1 ile A4 arasındaki en küçük değer %d." % min(A))
    if k == 3:
        i = R.randint(0, 3)
        return nq(tab + "<b>=A%d*B%d</b> formülünün sonucu nedir?" % (i + 1, i + 1), A[i] * B_[i], [A[i] + B_[i], A[i] * B_[(i + 1) % 4], A[i] * A[i], A[i] * B_[i] + 1], "",
                  "%d × %d = %d." % (A[i], B_[i], A[i] * B_[i]))
    if k == 4:
        v = R.choice([10, 15, 20])
        c = sum(1 for x in A if x > v)
        return nq(tab + "<b>=EĞERSAY(A1:A4;\"&gt;%d\")</b> formülünün sonucu nedir?" % v, c, [c + 1, 4 - c, c - 1 if c else 4, 4], "", "Değeri %d sayısından büyük olan hücreler sayılır." % v)
    if k == 5:
        s = sum(B_)
        if s % 4:
            return None
        return nq(tab + "<b>=ORTALAMA(B1:B4)</b> formülünün sonucu nedir?", s // 4, [s, s // 4 + 1, max(B_), s // 2], "", "(%s) ÷ 4 = %d." % (" + ".join(map(str, B_)), s // 4))
    i = R.randint(1, 4)
    j = R.randint(i + 1, 6)
    return sq("C%d hücresinde <b>=A%d+B$1</b> formülü var. Bu formül C%d hücresine kopyalanırsa hangi formül oluşur?" % (i, i, j), "=A%d+B$1" % j,
              ["=A%d+B$%d" % (j, j), "=A%d+B$1" % i, "=A%d+B%d" % (j, j)],
              "Göreli başvuru A%d satırla birlikte kayar ve A%d olur; B$1 içindeki $ işareti satırı sabitler." % (i, j))


# ------------------------------------------------------------ ağ ve internet
def hiz(R):
    mb = R.choice([5, 10, 20, 40, 50, 100, 200])
    d = R.choice([2, 4, 5, 8, 10, 20, 40])
    t = mb * 8 / d
    if t != int(t):
        return None
    t = int(t)
    return nq("<b>%d MB</b> boyutundaki bir dosya <b>%d Mbps</b> hızındaki bir bağlantıyla kaç saniyede indirilir?" % (mb, d), t,
              [mb // d if mb % d == 0 and mb // d != t else t + 1, mb * d, t * 8, t // 2 if t % 2 == 0 else t + 2], "saniye",
              "%d MB = %s megabit; %s ÷ %d = %d saniye." % (mb, mil(mb * 8), mil(mb * 8), d, t))


def paket(R):
    k = R.randrange(2)
    if k == 0:
        f = R.choice([3000, 4500, 6000, 7500, 12000, 15000])
        p = R.choice([500, 1000, 1500])
        n = -(-f // p)
        return nq("<b>%s bayt</b> boyutundaki bir dosya, her biri en fazla <b>%s bayt</b> veri taşıyan paketlere bölünüyor. Kaç paket gerekir?" % (mil(f), mil(p)), n,
                  [n + 1, f // 100, n * 2, p // 100], "paket", "%s ÷ %s işleminin sonucu yukarı yuvarlanır: %d paket." % (mil(f), mil(p), n))
    n = R.randint(6, 12)
    p = R.randint(1, 3)
    return nq("Bir ileti <b>%d paket</b> hâlinde gönderiliyor ve yolda %d paket kayboluyor. Kaç paketin yeniden gönderilmesi gerekir?" % (n, p), p,
              [n, n - p, p + 1, 1 if p != 1 else 2], "paket", "Yalnız kaybolan paketler yeniden gönderilir: %d paket." % p)


# ------------------------------------------------------------ güvenlik
def sifre(R):
    k = R.randrange(5)
    if k == 0:
        n = R.choice([3, 4, 5, 6])
        return nq("Bir PIN, 0–9 arasındaki rakamlardan oluşan <b>%d basamaklı</b> bir koddur. Kaç farklı PIN oluşturulabilir?" % n, 10 ** n,
                  [10 * n, 9 ** n, 10 ** (n - 1), 10 ** n - 1], "", "Her basamak için 10 seçenek vardır: 10 üzeri %d = %s." % (n, mil(10 ** n)))
    if k == 1:
        n = R.choice([2, 3, 4])
        return nq("Bir parola, 26 küçük harften seçilen <b>%d harften</b> oluşuyor. Kaç farklı parola oluşturulabilir?" % n, 26 ** n,
                  [26 * n, 25 ** n, 26 ** (n - 1), 26 * 26 * n], "", "Her konum için 26 seçenek vardır: 26 üzeri %d = %s." % (n, mil(26 ** n)))
    if k == 2:
        m, nm = R.choice([(10, "rakamlardan"), (26, "küçük harflerden"), (36, "küçük harf ve rakamlardan"), (52, "büyük ve küçük harflerden"), (62, "büyük harf, küçük harf ve rakamlardan")])
        return nq("Yalnız %s (%d karakter) oluşan bir parolaya <b>bir karakter daha</b> eklenirse olası parola sayısı kaç katına çıkar?" % (nm, m), m, [2, m + 1, m * 2, m - 1], "",
                  "Yeni konum için %d seçenek vardır, bu yüzden olası parola sayısı %d katına çıkar." % (m, m))
    if k == 3:
        n = R.randint(3, 6)
        r = R.choice([10, 100, 1000])
        if 10 ** n <= r:
            return None
        t = 10 ** n // r
        return nq("Bir program saniyede <b>%s</b> PIN deneyebiliyor. <b>%d basamaklı</b> bütün PIN kodlarını denemek en kötü durumda kaç saniye sürer?" % (mil(r), n), t,
                  [t * 10, t // 10 if t >= 100 else t + 5, n * r, t + 1], "saniye", "10 üzeri %d = %s olasılık vardır; %s ÷ %s = %s saniye." % (n, mil(10 ** n), mil(10 ** n), mil(r), mil(t)))
    w = R.choice(["SIFRE", "ROBOT", "BILGI", "KODLA", "VERI", "MESAJ", "OKUL", "AKILLI"])
    kk = R.randint(1, 5)
    c = "".join(chr((ord(x) - 65 + kk) % 26 + 65) for x in w)
    if R.random() < 0.5:
        return sq("<b>%s</b> kelimesi, anahtarı %d olan Sezar şifresiyle (26 harfli İngiliz alfabesinde ileri kaydırma) şifreleniyor. Şifreli metin nedir?" % (w, kk), c,
                  ["".join(chr((ord(x) - 65 + kk + 1) % 26 + 65) for x in w), "".join(chr((ord(x) - 65 - kk) % 26 + 65) for x in w), c[::-1]],
                  "Her harf alfabede %d harf ileri kaydırılır." % kk)
    return sq("Anahtarı %d olan Sezar şifresiyle (26 harfli İngiliz alfabesi) şifrelenmiş metin <b>%s</b> şeklindedir. Asıl kelime nedir?" % (kk, c), w,
              ["".join(chr((ord(x) - 65 + kk) % 26 + 65) for x in c), w[::-1], "".join(chr((ord(x) - 65 - kk + 1) % 26 + 65) for x in c)],
              "Her harf alfabede %d harf geri kaydırılır." % kk)


# ------------------------------------------------------------ yapay zekâ
def dogruluk(R):
    tp, tn = R.randint(30, 60), R.randint(30, 60)
    fp, fn = R.randint(2, 15), R.randint(2, 15)
    tot = tp + tn + fp + fn
    tab = ("<table class='sn-table'><tr><th></th><th>tahmin: istenmeyen</th><th>tahmin: normal</th></tr><tr><th>gerçekte istenmeyen</th><td>%d</td><td>%d</td></tr>"
           "<tr><th>gerçekte normal</th><td>%d</td><td>%d</td></tr></table>" % (tp, fn, fp, tn))
    if R.random() < 0.5:
        return nq(tab + "Bir yapay zekâ modeli %d e-postayı sınıflandırdı. Kaç e-posta doğru sınıflandırıldı?" % tot, tp + tn, [tp, tot, tp + fp, tn + fn], "e-posta",
                  "Doğru tahminler: %d + %d = %d." % (tp, tn, tp + tn))
    p = round(100 * (tp + tn) / tot)
    return nq(tab + "Modelin doğruluk oranı yaklaşık yüzde kaçtır? (Tam sayıya yuvarlayınız.)", p, [round(100 * tp / tot), round(100 * (fp + fn) / tot), round(100 * tp / (tp + fp)), p + 10], "%",
              "Doğruluk = doğru tahmin ÷ toplam = %d ÷ %d ≈ %%%d." % (tp + tn, tot, p))


def komsu(R):
    pts = []
    while len(pts) < 6:
        p = (R.randint(0, 9), R.randint(0, 9), R.choice(["kedi", "köpek"]))
        if (p[0], p[1]) not in [(q[0], q[1]) for q in pts]:
            pts.append(p)
    x, y = R.randint(1, 8), R.randint(1, 8)
    k = R.choice([1, 3])
    d = sorted(pts, key=lambda p: ((p[0] - x) ** 2 + (p[1] - y) ** 2, p[0], p[1]))
    dd = [(p[0] - x) ** 2 + (p[1] - y) ** 2 for p in d]
    if dd[k - 1] == dd[k]:
        return None
    vote = [p[2] for p in d[:k]]
    a = max(sorted(set(vote)), key=vote.count)
    txt = "; ".join("(%d, %d) %s" % p for p in pts)
    return sq("Eğitim verisi: %s. En yakın komşu yöntemiyle (<b>k = %d</b>, düz çizgi uzaklığı) (%d, %d) noktası hangi etiketi alır?" % (txt, k, x, y),
              a, ["kedi" if a == "köpek" else "köpek", "karar verilemez", "iki etiketi de"], "En yakın %d nokta: %s." % (k, "; ".join("(%d, %d) %s" % p for p in d[:k])))


OGRENME = [("kedi ve köpek fotoğraflarını etiketleyip modele öğretmek, sonra yeni fotoğrafı sınıflandırmak", "denetimli öğrenme"),
           ("evlerin büyüklüğü ve fiyatlarıyla yeni bir evin fiyatını tahmin etmek", "denetimli öğrenme"),
           ("istenmeyen ve normal diye işaretlenmiş e-postalarla istenmeyen e-postaları ayıklamak", "denetimli öğrenme"),
           ("el yazısı rakamları doğru cevaplarıyla öğretip rakam tanımak", "denetimli öğrenme"),
           ("ders çalışma süresi ve notlarla sınav notunu tahmin etmek", "denetimli öğrenme"),
           ("müşterilerin alışveriş kayıtlarını benzer gruplara ayırmak", "denetimsiz öğrenme"),
           ("etiketsiz çiçek fotoğraflarını benzerlerine göre gruplamak", "denetimsiz öğrenme"),
           ("haber metinlerini konusu benzer olanlara göre gruplamak", "denetimsiz öğrenme"),
           ("müzik zevki benzer kullanıcı gruplarını bulmak", "denetimsiz öğrenme"),
           ("bir oyunda puanı artıran hamleleri deneyerek öğrenmek", "pekiştirmeli öğrenme"),
           ("bir robotun düşmeden yürümeyi deneme yanılmayla öğrenmesi", "pekiştirmeli öğrenme"),
           ("satrançta kazanınca ödül alarak hamle seçmeyi öğrenmek", "pekiştirmeli öğrenme")]


def ogrenme(R):
    x, k = R.choice(OGRENME)
    return sq("Şu örnek hangi makine öğrenmesi türüne girer: <b>%s</b>?" % x, k,
              [z for z in ["denetimli öğrenme", "denetimsiz öğrenme", "pekiştirmeli öğrenme", "kurala dayalı programlama"] if z != k],
              "Doğru cevapları (etiketleri) olan veriyle öğrenme denetimli, etiketsiz veriyi gruplama denetimsiz, ödül alarak öğrenme pekiştirmeli öğrenmedir.")


def sensor(R):
    k = R.randrange(3)
    if k == 0:
        lim = R.choice([20, 30, 40, 50])
        v = R.randint(5, 90)
        L = ["[eğer mesafe < %d ise]" % lim, "  motorları durdur", "[değilse]", "  ileri git"]
        a = "motorları durdur" if v < lim else "ileri git"
        return sq(code(L) + "Mesafe sensörü <b>%d cm</b> ölçerse robot ne yapar?" % v, a, ["ileri git" if a != "ileri git" else "motorları durdur", "sağa dön", "iki bloğu da yapar"],
                  "Ölçülen değer %d, sınır %d; koşul %s." % (v, lim, "doğrudur" if v < lim else "yanlıştır"))
    if k == 1:
        t = R.randint(15, 35)
        h = R.randint(20, 90)
        L = ["[eğer sıcaklık > 28 ve nem > 60 ise]", "  klimayı aç", "[değilse eğer sıcaklık > 28 ise]", "  vantilatörü aç", "[değilse]", "  hepsini kapat"]
        a = "klimayı aç" if t > 28 and h > 60 else ("vantilatörü aç" if t > 28 else "hepsini kapat")
        return sq(code(L) + "Sıcaklık <b>%d</b> derece, nem <b>%d</b> iken hangi blok çalışır?" % (t, h), a, [x for x in ["klimayı aç", "vantilatörü aç", "hepsini kapat", "hiçbir blok"] if x != a],
                  "Koşullar yukarıdan aşağıya sırayla denetlenir; ‘ve’ iki koşulun da doğru olmasını ister.")
    lab = R.choice(["elma", "muz", "portakal", "limon"])
    puan = R.randint(40, 99)
    lim = R.choice([60, 70, 80])
    L = ["[eğer etiket = “elma” ve güven > %d ise]" % lim, "  yeşil ışığı yak", "[değilse]", "  kırmızı ışığı yak"]
    a = "yeşil ışığı yak" if lab == "elma" and puan > lim else "kırmızı ışığı yak"
    return sq(code(L) + "Görüntü tanıma modeli kameradaki meyveyi <b>%s</b> olarak tanıyor ve güven değeri <b>%d</b> çıkıyor. Hangi blok çalışır?" % (lab, puan), a,
              ["kırmızı ışığı yak" if a == "yeşil ışığı yak" else "yeşil ışığı yak", "iki ışık da yanar", "hiçbir ışık yanmaz"],
              "İki koşulun da doğru olması gerekir: etiket elma mı, güven değeri %d sayısından büyük mü?" % lim)
