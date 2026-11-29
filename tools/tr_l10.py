# -*- coding: utf-8 -*-
"""Türkiye / 10. sınıf Fizik, Kimya, Biyoloji（Maarif Modeli ortaöğretim programları）"""
from tr_sci import H, nq, num


def c_kin(R):
    k = R.random()
    v0 = R.choice([0, 2, 4, 5, 6, 10])
    a = R.choice([1, 2, 3, 4, 5])
    t = R.choice([2, 3, 4, 5, 6, 8, 10])
    if k < 0.35:
        v = v0 + a * t
        return nq("İlk hızı %s m/s olan bir araç %s m/s² sabit ivmeyle %s s hızlanıyor. Son hızı kaç m/s olur?" % (num(v0), num(a), num(t)),
                  v, [a * t, v0 + a, v0 * t + a, v * 2], "m/s", "v = v₀ + a·t = %s + %s × %s = %s m/s." % (num(v0), num(a), num(t), num(v)))
    if k < 0.7:
        x = v0 * t + a * t * t / 2
        return nq("İlk hızı %s m/s olan bir cisim %s m/s² sabit ivmeyle %s s hareket ediyor. Aldığı yol kaç metredir?" % (num(v0), num(a), num(t)),
                  x, [v0 * t + a * t * t, v0 * t, a * t * t / 2 + v0, (v0 + a * t) * t], "m",
                  "x = v₀·t + ½·a·t² = %s × %s + ½ × %s × %s² = %s m." % (num(v0), num(t), num(a), num(t), num(x)))
    v = R.choice([5, 10, 15, 20, 25, 30])
    t = R.choice([4, 6, 8, 10, 12, 20])
    return nq("Sabit %s m/s hızla giden bir bisikletli %s s’de kaç metre yol alır?" % (num(v), num(t)),
              v * t, [v + t, v * t * 2, v * t / 2, v], "m", "x = v × t = %s × %s = %s m." % (num(v), num(t), num(v * t)))


def c_energy(R):
    k = R.random()
    if k < 0.35:
        m = R.choice([1, 2, 4, 5, 10, 20, 50])
        v = R.choice([2, 3, 4, 5, 6, 10])
        E = m * v * v / 2
        return nq("Kütlesi %s kg olan bir cisim %s m/s hızla hareket ediyor. Kinetik enerjisi kaç jouledür?" % (num(m), num(v)),
                  E, [m * v, m * v * v, m * v / 2, E * 10], "J", "Eₖ = ½·m·v² = ½ × %s × %s² = %s J." % (num(m), num(v), num(E)))
    if k < 0.65:
        m = R.choice([2, 5, 10, 20, 50, 60, 80])
        h = R.choice([2, 3, 5, 10, 12, 15, 20])
        E = m * 10 * h
        return nq("Kütlesi %s kg olan bir cisim %s m yüksekliğe çıkarılıyor. Kazandığı çekim potansiyel enerjisi kaç jouledür? (g = 10 m/s²)" % (num(m), num(h)),
                  E, [m * h, E / 2, E * 10, m * 10 + h], "J", "Eₚ = m·g·h = %s × 10 × %s = %s J." % (num(m), num(h), num(E)))
    W = R.choice([600, 1200, 1500, 2400, 3000, 6000, 9000])
    t = R.choice([2, 3, 5, 10, 20, 30, 60])
    if W % t:
        return None
    return nq("Bir vinç %s J’lük işi %s s’de yapıyor. Gücü kaç vattır?" % (num(W), num(t)), W / t, [W * t, W, t, W / t * 10], "W",
              "Güç = iş ÷ süre = %s ÷ %s = %s W." % (num(W), num(t), num(W / t)))


def c_ohm(R):
    k = R.random()
    if k < 0.4:
        I = R.choice([0.5, 1, 1.5, 2, 3, 4, 5])
        Rr = R.choice([2, 4, 5, 6, 10, 12, 20])
        return nq("Direnci %s Ω olan bir dirençten %s A akım geçiyor. Uçları arasındaki potansiyel fark kaç volttur?" % (num(Rr), num(I)),
                  I * Rr, [Rr / I, I / Rr, I + Rr, I * Rr * 2], "V", "V = I × R = %s × %s = %s V." % (num(I), num(Rr), num(I * Rr)))
    if k < 0.7:
        a, b, c = R.choice([2, 3, 4, 5, 6]), R.choice([4, 6, 8, 10]), R.choice([1, 2, 5, 10])
        return nq("%s Ω, %s Ω ve %s Ω’luk üç direnç seri bağlanıyor. Eşdeğer direnç kaç ohmdur?" % (num(a), num(b), num(c)),
                  a + b + c, [a * b * c, (a + b + c) / 3, 1 / (1 / a + 1 / b + 1 / c), a + b], "Ω", "Seri bağlamada dirençler toplanır: %s + %s + %s = %s Ω." % (num(a), num(b), num(c), num(a + b + c)))
    a, b = R.choice([(3, 6), (4, 4), (6, 12), (10, 10), (4, 12), (20, 30), (12, 24), (6, 6)])
    eq = a * b / (a + b)
    return nq("%s Ω ve %s Ω’luk iki direnç paralel bağlanıyor. Eşdeğer direnç kaç ohmdur?" % (num(a), num(b)), eq, [a + b, (a + b) / 2, a * b, abs(a - b) or None], "Ω",
              "Paralel: Rₑ = (R₁ × R₂) ÷ (R₁ + R₂) = %s ÷ %s = %s Ω." % (num(a * b), num(a + b), num(eq)))


def c_wave(R):
    k = R.random()
    if k < 0.5:
        f = R.choice([2, 4, 5, 10, 20, 50, 100, 170, 340])
        lam = R.choice([0.5, 1, 2, 3, 4, 5])
        return nq("Frekansı %s Hz, dalga boyu %s m olan bir dalganın yayılma sürati kaç m/s’dir?" % (num(f), num(lam)),
                  f * lam, [f / lam, lam / f, f + lam, f * lam * 2], "m/s", "v = λ × f = %s × %s = %s m/s." % (num(lam), num(f), num(f * lam)))
    f = R.choice([2, 4, 5, 10, 20, 25, 50])
    return nq("Frekansı %s Hz olan bir dalganın periyodu kaç saniyedir?" % num(f), 1 / f, [f, f / 10, 2 / f, 10 / f], "s",
              "T = 1 ÷ f = 1 ÷ %s = %s s." % (num(f), num(1 / f)))


def P10():
    return [
        H("P", 1, "Kuvvet ve Hareket", "sabit-hizli-ve-sabit-ivmeli-hareket", "Sabit Hızlı ve Sabit İvmeli Hareket", "Sabit hızlı ve ivmeli hareket",
          "Sabit hızlı hareketi konum-zaman ve hız-zaman grafikleriyle açıklar; bir boyutta sabit ivmeli hareketin denklemlerini kullanır ve grafiklerini yorumlar.",
          "sabit hız, ivme, konum-zaman grafiği, hız-zaman grafiği, hareket denklemleri",
          "Sabit hızlı harekette x = v·t", "Sabit ivmeli harekette v = v₀ + a·t ve x = v₀·t + ½·a·t²; hız-zaman grafiğinin altındaki alan yer değiştirmeyi verir.",
          ["Sabit hızlı harekette konum-zaman grafiği eğik bir doğrudur; eğimi hızı verir. Hız-zaman grafiği yatay bir doğrudur.",
           "Sabit ivmeli harekette hız-zaman grafiği eğik doğrudur; eğim ivmeyi, altındaki alan yer değiştirmeyi verir.",
           "Hızlanan harekette hız ve ivme aynı yönde, yavaşlayan harekette zıt yöndedir."],
          [("Duran bir araç 3 m/s² ivmeyle 4 s hızlanıyor. Son hızı nedir?", ["v = v₀ + a·t", "0 + 3 × 4 = 12"], "12 m/s."),
           ("Hız-zaman grafiğinde yatay doğru neyi gösterir?", ["Hız değişmiyor."], "Sabit hızlı hareketi; ivme sıfırdır.")],
          [("Konum-zaman grafiğindeki alanı yol sanmak", "Yol, hız-zaman grafiğinin altındaki alandan bulunur."), ("Yavaşlayan cismin ivmesinin olmadığını sanmak", "Yavaşlayan cismin ivmesi harekete zıt yöndedir.")],
          [("Konum-zaman grafiğinin eğimi neyi verir?", "Hızı verir."), ("İvme-zaman grafiğinin altındaki alan neyi verir?", "Hız değişimini verir.")],
          [("Grafik yorumu",
            [("konum-zaman grafiğinin eğimi", "hız"), ("hız-zaman grafiğinin eğimi", "ivme"), ("hız-zaman grafiğinin altındaki alan", "yer değiştirme"),
             ("ivme-zaman grafiğinin altındaki alan", "hız değişimi"), ("yatay konum-zaman grafiği", "cisim duruyor"), ("yatay hız-zaman grafiği", "sabit hızlı hareket")],
            "‘{k}’ neyi verir ya da gösterir?", "Hangisi şunu verir ya da gösterir: {v}?"),
           ("Hareket türü",
            [("hız sabit, ivme sıfır", "düzgün doğrusal hareket"), ("hız düzgün artıyor", "düzgün hızlanan hareket"), ("hız düzgün azalıyor", "düzgün yavaşlayan hareket"),
             ("konum değişmiyor", "durgunluk"), ("hız ve ivme aynı yönde", "hızlanan hareket"), ("hız ve ivme zıt yönde", "yavaşlayan hareket")],
            "‘{k}’ ise hareket nedir?", "Hangi durumda hareket şöyledir: {v}?"),
           ("Denklemler",
            [("sabit hızlı harekette yol", "x = v·t"), ("sabit ivmeli harekette son hız", "v = v₀ + a·t"), ("sabit ivmeli harekette yer değiştirme", "x = v₀·t + ½·a·t²"),
             ("zamansız hız denklemi", "v² = v₀² + 2·a·x"), ("ivmenin tanımı", "a = Δv ÷ Δt"), ("ortalama hız (sabit ivmede)", "(v₀ + v) ÷ 2")],
            "‘{k}’ hangi bağıntıyla bulunur?", "Hangisi şu bağıntıyla bulunur: {v}?")],
          ["Konum-zaman grafiğinin eğimi hızı verir.", "Hız-zaman grafiğinin eğimi ivmeyi verir.", "Hız-zaman grafiğinin altındaki alan yer değiştirmeyi verir.", "Sabit hızlı harekette ivme sıfırdır.",
           "Yavaşlayan harekette ivme hıza zıt yöndedir.", "v = v₀ + a·t sabit ivmeli harekette kullanılır.", "Duran cismin konum-zaman grafiği yataydır.", "İvmenin birimi m/s²’dir."],
          [("Konum-zaman grafiğinin eğimi ivmeyi verir.", "Hızı verir."), ("Sabit hızlı harekette ivme sabit ve sıfırdan farklıdır.", "İvme sıfırdır."),
           ("Hız-zaman grafiğinin eğimi yolu verir.", "İvmeyi verir."), ("Yavaşlayan cismin ivmesi yoktur.", "İvmesi harekete zıttır."),
           ("Hız-zaman grafiği yataysa cisim duruyordur.", "Cisim sabit hızla gidiyordur."), ("Hızlanan harekette ivme hıza zıttır.", "Aynı yöndedir."),
           ("Sabit ivmeli harekette hız-zaman grafiği yataydır.", "Eğik doğrudur."), ("Yer değiştirme ivme-zaman grafiğinin alanıdır.", "Hız-zaman grafiğinin alanıdır.")],
          "doğrusal hareket", "forces-and-motion", calc=c_kin),
        H("P", 2, "Enerji", "is-enerji-ve-guc", "İş, Enerji, Güç ve Mekanik Enerjinin Korunumu", "İş, enerji ve güç",
          "İş, enerji ve güç arasındaki ilişkiyi açıklar ve hesaplar; enerji biçimlerini tanır; mekanik enerjinin (kinetik + potansiyel) korunumunu yorumlar; yenilenebilir ve yenilenemez enerji kaynaklarını karşılaştırır.",
          "iş, kinetik enerji, potansiyel enerji, güç, mekanik enerjinin korunumu, enerji kaynakları",
          "Güç birim zamanda yapılan iştir", "Sürtünmesiz ortamda mekanik enerji korunur: Eₖ + Eₚ sabittir.",
          ["İş W = F·x (J). Kinetik enerji Eₖ = ½·m·v², çekim potansiyel enerjisi Eₚ = m·g·h. Güç P = W ÷ t (W, vat).",
           "Sürtünmesiz ortamda kinetik ve potansiyel enerjinin toplamı (mekanik enerji) sabittir; sürtünme varsa bir kısmı ısıya dönüşür.",
           "Yenilenebilir kaynaklar: güneş, rüzgâr, hidroelektrik, jeotermal, biyokütle. Yenilenemez: kömür, petrol, doğal gaz, nükleer yakıt."],
          [("Hızı iki katına çıkan cismin kinetik enerjisi kaç katına çıkar?", ["Eₖ hızın karesiyle orantılıdır."], "4 katına."),
           ("1000 J işi 5 s’de yapan motorun gücü nedir?", ["P = W ÷ t"], "200 W.")],
          [("Kinetik enerjinin hızla doğru orantılı olduğunu sanmak", "Hızın karesiyle orantılıdır."), ("Güç ile enerjiyi aynı sanmak", "Güç, işin ne kadar hızlı yapıldığını gösterir.")],
          [("Kilovatsaat nedir?", "1 kW gücün 1 saatte aktardığı enerjidir; 3,6 milyon joule eder."), ("Türkiye’de hangi yenilenebilir kaynaklar kullanılır?", "Hidroelektrik, rüzgâr, güneş ve jeotermal enerji.")],
          [("Kavram ve bağıntı",
            [("iş", "W = F·x"), ("kinetik enerji", "Eₖ = ½·m·v²"), ("çekim potansiyel enerjisi", "Eₚ = m·g·h"), ("güç", "P = W ÷ t"), ("mekanik enerji", "Eₖ + Eₚ"), ("verim", "faydalı enerji ÷ harcanan enerji")],
            "‘{k}’ nasıl hesaplanır?", "Hangisi şu bağıntıyla hesaplanır: {v}?"),
           ("Birimler",
            [("iş", "joule"), ("güç", "vat"), ("enerji", "joule"), ("kuvvet", "newton"), ("elektrik enerjisi tüketimi", "kilovatsaat"), ("hız", "metre/saniye")],
            "‘{k}’ hangi birimle ölçülür?", "Hangisi {v} ile ölçülür?"),
           ("Enerji kaynağı",
            {"yenilenebilir": ["güneş", "rüzgâr", "hidroelektrik", "jeotermal", "biyokütle", "dalga enerjisi"], "yenilenemez": ["kömür", "petrol", "doğal gaz", "uranyum", "linyit", "fuel oil"]})],
          ["Güç birim zamanda yapılan iştir.", "Kinetik enerji hızın karesiyle orantılıdır.", "Sürtünmesiz ortamda mekanik enerji korunur.", "Gücün birimi vattır.",
           "Potansiyel enerji yükseklikle artar.", "Rüzgâr yenilenebilir bir kaynaktır.", "Sürtünmede enerjinin bir kısmı ısıya dönüşür.", "1 kWh 3,6 milyon jouledür."],
          [("Kinetik enerji hızla doğru orantılıdır.", "Hızın karesiyle orantılıdır."), ("Gücün birimi joule’dür.", "Vattır."), ("Sürtünme varken mekanik enerji artar.", "Azalır."),
           ("Doğal gaz yenilenebilir bir kaynaktır.", "Yenilenemez."), ("Güç ile enerji aynı şeydir.", "Güç enerji aktarım hızıdır."), ("Duran cismin kinetik enerjisi en büyüktür.", "Sıfırdır."),
           ("Potansiyel enerji yükseklikten bağımsızdır.", "Yükseklikle artar."), ("Verim 1’den büyük olabilir.", "Verim her zaman 1’den küçüktür.")],
          "iş, enerji ve güç", "energy", calc=c_energy),
        H("P", 3, "Elektrik", "elektrik-devreleri-ve-ohm-yasasi", "Elektrik Akımı, Ohm Yasası ve Dirençlerin Bağlanması", "Ohm yasası ve devreler",
          "Elektrik akımı, potansiyel fark ve direnç ilişkisini Ohm Yasası ile açıklar; dirençlerin seri ve paralel bağlanmasında eşdeğer direnci hesaplar; üreteçlerin bağlanmasını, kısa devreyi, elektrik akımının tehlikelerine karşı önlemleri ve topraklamanın önemini açıklar.",
          "akım, potansiyel fark, direnç, Ohm Yasası, seri ve paralel bağlama, kısa devre, topraklama",
          "V = I × R", "Seri bağlamada dirençler toplanır; paralel bağlamada eşdeğer direnç en küçük dirençten de küçüktür.",
          ["Akım (I, amper) yüklerin akış hızıdır; potansiyel fark (V, volt) voltmetreyle paralel, akım ampermetreyle seri ölçülür.",
           "Ohm Yasası: V = I·R. Seri bağlamada Rₑ = R₁ + R₂ + …; paralel bağlamada 1/Rₑ = 1/R₁ + 1/R₂ + ….",
           "Kısa devrede akım çok büyür, yangın çıkabilir; sigortalar devreyi keser. Topraklama kaçak akımı toprağa ileterek çarpılmayı önler."],
          [("12 V’luk bir pile bağlı 4 Ω’luk dirençten geçen akım nedir?", ["I = V ÷ R", "12 ÷ 4 = 3"], "3 A."),
           ("Evdeki prizler neden paralel bağlıdır?", ["Her araç aynı gerilimi almalı."], "Her araca 220 V düşer ve biri bozulunca diğerleri çalışır.")],
          [("Ampermetreyi paralel bağlamak", "Ampermetre seri, voltmetre paralel bağlanır."), ("Paralel bağlı dirençlerin eşdeğerinin büyüdüğünü sanmak", "Paralel bağlamada eşdeğer direnç küçülür.")],
          [("Sigorta ne işe yarar?", "Aşırı akımda devreyi açarak yangını ve hasarı önler."), ("Kaçak akım rölesi nedir?", "Kaçak akımı algılayıp elektriği keserek çarpılmayı önleyen güvenlik cihazıdır.")],
          [("Kavramlar",
            [("elektrik akımı", "birim zamanda iletkenden geçen yük miktarı"), ("potansiyel fark", "iki nokta arasındaki elektriksel enerji farkı"), ("direnç", "iletkenin akıma karşı gösterdiği zorluk"),
             ("ampermetre", "akımı ölçer, devreye seri bağlanır"), ("voltmetre", "potansiyel farkı ölçer, devreye paralel bağlanır"), ("kısa devre", "akımın dirençsiz yoldan çok büyük değerde geçmesi"),
             ("topraklama", "kaçak akımın toprağa iletilmesi"), ("sigorta", "aşırı akımda devreyi kesen güvenlik elemanı")],
            "‘{k}’ nedir?", "Hangisi şu açıklamaya uyar: {v}?"),
           ("Seri ve paralel",
            [("seri bağlı dirençlerde akım", "her dirençten aynı akım geçer"), ("paralel bağlı dirençlerde gerilim", "her direncin uçları arasında aynı gerilim vardır"),
             ("seri bağlamada eşdeğer direnç", "dirençlerin toplamıdır"), ("paralel bağlamada eşdeğer direnç", "en küçük dirençten de küçüktür"),
             ("seri bağlı pillerde toplam gerilim", "pillerin gerilimlerinin toplamıdır"), ("paralel bağlı özdeş pillerde gerilim", "bir pilin gerilimine eşittir")],
            "‘{k}’ için hangisi doğrudur?", "Hangisi şöyledir: {v}?"),
           ("Birimler",
            [("akım", "amper (A)"), ("potansiyel fark", "volt (V)"), ("direnç", "ohm (Ω)"), ("yük", "coulomb (C)"), ("elektriksel güç", "vat (W)"), ("elektrik enerjisi", "joule (J)")],
            "‘{k}’ hangi birimle ölçülür?", "Birimi {v} olan nicelik hangisidir?")],
          ["V = I × R’dir.", "Ampermetre devreye seri bağlanır.", "Voltmetre devreye paralel bağlanır.", "Seri bağlamada eşdeğer direnç dirençlerin toplamıdır.",
           "Paralel bağlamada eşdeğer direnç küçülür.", "Topraklama çarpılmayı önler.", "Kısa devrede akım çok büyür.", "Evdeki prizler paralel bağlıdır."],
          [("Ampermetre devreye paralel bağlanır.", "Seri bağlanır."), ("Paralel bağlamada eşdeğer direnç büyür.", "Küçülür."), ("Direnç arttıkça akım artar (aynı gerilimde).", "Akım azalır."),
           ("Topraklama gereksizdir.", "Kaçak akıma karşı korur."), ("Seri bağlı dirençlerden farklı akımlar geçer.", "Aynı akım geçer."), ("Direncin birimi volttur.", "Ohmdur."),
           ("Kısa devrede akım azalır.", "Akım çok büyür."), ("Evdeki prizler seri bağlıdır.", "Paralel bağlıdır.")],
          "elektrik devreleri", "energy", calc=c_ohm),
        H("P", 4, "Dalgalar", "dalgalar", "Dalgalar: Periyot, Frekans, Yansıma, Kırılma ve Deprem", "Dalgalar",
          "Periyodik hareketleri ve dalgaların temel kavramlarını (dalga boyu, frekans, periyot, genlik, yayılma sürati) açıklar; dalgaları sınıflandırır; su dalgalarında yansıma ve kırılmayı yorumlar; rezonans ve deprem dalgalarını ilişkilendirir.",
          "dalga boyu, frekans, periyot, genlik, mekanik ve elektromanyetik dalga, rezonans, deprem",
          "v = λ × f", "Dalga sürati ortama bağlıdır; frekans kaynağa bağlıdır ve ortam değişse de değişmez.",
          ["Dalga enerji taşır, maddeyi taşımaz. Dalga boyu (λ) art arda iki tepe arası uzaklık, frekans (f) saniyedeki titreşim sayısı, periyot T = 1/f.",
           "Mekanik dalgalar ortam gerektirir (ses, su, deprem); elektromanyetik dalgalar boşlukta da yayılır (ışık, radyo). Enine ve boyuna dalgalar vardır.",
           "Su dalgaları derin sudan sığ suya geçerken yavaşlar ve dalga boyu kısalır. Rezonans: dış titreşim frekansı doğal frekansa eşit olunca genlik büyür. Deprem dalgaları odak noktasından yayılır."],
          [("Frekansı 5 Hz, dalga boyu 2 m olan dalganın sürati nedir?", ["v = λ × f", "2 × 5 = 10"], "10 m/s."),
           ("Sığ suya geçen su dalgasının frekansı değişir mi?", ["Frekans kaynağa bağlıdır."], "Hayır, değişmez; sürat ve dalga boyu azalır.")],
          [("Dalganın maddeyi taşıdığını sanmak", "Dalga enerjiyi taşır, ortam tanecikleri yerinde titreşir."), ("Ortam değişince frekansın değiştiğini sanmak", "Frekans kaynağa bağlıdır, değişmez.")],
          [("Deprem büyüklüğü ile şiddeti arasındaki fark nedir?", "Büyüklük açığa çıkan enerjinin ölçüsüdür; şiddet bir yerdeki etkisidir."), ("Merkez üssü nedir?", "Odak noktasının yeryüzündeki izdüşümüdür.")],
          [("Kavramlar",
            [("dalga boyu", "art arda iki tepe arasındaki uzaklık"), ("frekans", "bir saniyedeki titreşim sayısı"), ("periyot", "bir tam titreşim için geçen süre"), ("genlik", "denge konumundan en büyük uzaklık"),
             ("rezonans", "doğal frekansla aynı frekansta titreştirilen sistemin genliğinin büyümesi"), ("odak noktası", "depremin yer altında başladığı nokta"),
             ("merkez üssü", "odak noktasının yeryüzündeki izdüşümü"), ("deprem büyüklüğü", "depremde açığa çıkan enerjinin ölçüsü")],
            "‘{k}’ nedir?", "Hangisi şu açıklamaya uyar: {v}?"),
           ("Dalga türü",
            {"mekanik dalga": ["ses dalgası", "su dalgası", "deprem dalgası", "yay dalgası", "ip dalgası", "ultrason"], "elektromanyetik dalga": ["görünür ışık", "radyo dalgası", "mikrodalga", "X ışını", "kızılötesi ışın", "morötesi ışın"]}),
           ("Ortam değişince",
            [("derinden sığa geçen su dalgasının sürati", "azalır"), ("derinden sığa geçen su dalgasının dalga boyu", "kısalır"), ("derinden sığa geçen su dalgasının frekansı", "değişmez"),
             ("sığdan derine geçen su dalgasının sürati", "artar"), ("sığdan derine geçen su dalgasının dalga boyu", "uzar"), ("sığdan derine geçen su dalgasının frekansı", "değişmez")],
            "‘{k}’ nasıl değişir?", None, ["önce artar, sonra sıfır olur"])],
          ["Dalga enerji taşır.", "v = λ × f’dir.", "Periyot frekansın tersidir.", "Ses mekanik bir dalgadır.",
           "Işık boşlukta yayılabilir.", "Ortam değişince frekans değişmez.", "Su dalgaları sığ suda yavaşlar.", "Rezonans genliği büyütür."],
          [("Dalgalar maddeyi bir yerden bir yere taşır.", "Dalgalar enerji taşır."), ("Ses boşlukta yayılır.", "Ses mekanik dalgadır, boşlukta yayılmaz."),
           ("Ortam değişince frekans değişir.", "Frekans değişmez."), ("Periyot frekansa eşittir.", "Periyot frekansın tersidir."),
           ("Su dalgaları sığ suda hızlanır.", "Yavaşlar."), ("Deprem dalgaları elektromanyetiktir.", "Mekaniktir."),
           ("Merkez üssü depremin yer altındaki başlangıç noktasıdır.", "O nokta odak noktasıdır."), ("Genlik frekansla aynıdır.", "Genlik titreşimin büyüklüğüdür.")],
          "dalgalar", "waves-and-light", calc=c_wave),
    ]


def c_mol(R):
    k = R.random()
    sub = R.choice([("H₂O", 18), ("CO₂", 44), ("NaCl", 58.5), ("CH₄", 16), ("O₂", 32), ("NH₃", 17), ("CaCO₃", 100), ("H₂", 2)])
    n = R.choice([0.1, 0.2, 0.25, 0.5, 1, 1.5, 2, 3, 4, 5])
    if k < 0.4:
        return nq("%s g %s kaç moldür? (mol kütlesi %s g/mol)" % (num(n * sub[1], 5), sub[0], num(sub[1])), n, [n * sub[1] * sub[1], sub[1] / n, n * 2, n * 10], "mol",
                  "n = m ÷ M = %s ÷ %s = %s mol." % (num(n * sub[1], 5), num(sub[1]), num(n)))
    if k < 0.7:
        return nq("%s mol %s kaç gramdır? (mol kütlesi %s g/mol)" % (num(n), sub[0], num(sub[1])), round(n * sub[1], 3), [sub[1] / n, n + sub[1], n * sub[1] * 2, sub[1]], "g",
                  "m = n × M = %s × %s = %s g." % (num(n), num(sub[1]), num(n * sub[1], 5)), d=5)
    return nq("%s mol %s kaç tane molekül içerir? (Avogadro sayısı 6,02 × 10²³)" % (num(n), sub[0]), n * 6.02e23, [6.02e23 / n, n * 6.02e22, n * 6.02e24, 6.02e23], "",
              "N = n × Nₐ = %s × 6,02 × 10²³ = %s molekül." % (num(n), num(n * 6.02e23)))


def c_gas(R):
    k = R.random()
    if k < 0.45:
        n = R.choice([0.1, 0.25, 0.5, 1, 2, 3, 5])
        return nq("Normal koşullarda (0 °C, 1 atm) %s mol gaz kaç litre hacim kaplar? (1 mol gaz 22,4 L)" % num(n), n * 22.4, [22.4 / n, n * 24.5, n * 2, n + 22.4], "L",
                  "V = n × 22,4 = %s × 22,4 = %s L." % (num(n), num(n * 22.4)))
    P1, V1 = R.choice([1, 2, 3, 4]), R.choice([2, 4, 6, 8, 10, 12])
    P2 = R.choice([x for x in [1, 2, 3, 4, 6, 8] if x != P1 and (P1 * V1) % x == 0] or [None])
    if not P2:
        return None
    V2 = P1 * V1 / P2
    return nq("Sabit sıcaklıkta %s atm basınçta %s L hacim kaplayan bir gazın basıncı %s atm yapılırsa hacmi kaç litre olur?" % (num(P1), num(V1), num(P2)),
              V2, [V1 * P2 / P1, V1, P1 * V1 * P2, V1 + P2 - P1 if V1 + P2 - P1 > 0 else None], "L", "Boyle: P₁·V₁ = P₂·V₂, V₂ = %s × %s ÷ %s = %s L." % (num(P1), num(V1), num(P2), num(V2)))


def c_sol(R):
    k = R.random()
    if k < 0.5:
        n = R.choice([0.1, 0.2, 0.25, 0.5, 1, 2])
        V = R.choice([0.1, 0.2, 0.25, 0.5, 1, 2])
        return nq("%s mol çözünen madde ile hazırlanan %s L çözeltinin molar derişimi kaç mol/L’dir?" % (num(n), num(V)), n / V, [n * V, V / n, n, n / V * 10], "mol/L",
                  "M = n ÷ V = %s ÷ %s = %s mol/L." % (num(n), num(V), num(n / V)))
    m = R.choice([10, 20, 25, 30, 40, 50])
    tot = R.choice([100, 200, 250, 400, 500])
    return nq("%s g tuz suda çözülerek %s g çözelti hazırlanıyor. Kütlece yüzde derişim kaçtır?" % (num(m), num(tot)), m / tot * 100, [m / (tot + m) * 100, tot / m, m / tot, m], "%",
              "Kütlece % = çözünen ÷ çözelti × 100 = %s ÷ %s × 100 = %%%s." % (num(m), num(tot), num(m / tot * 100)))


def K10():
    return [
        H("K", 1, "Etkileşim", "kimyasal-tepkimeler", "Kimyasal Tepkimeler: Türleri ve Denkleştirme", "Kimyasal tepkimeler",
          "Kimyasal tepkimelerin oluşumunu açıklar; asit-baz, çökelme, yanma, sentez, analiz ve redoks tepkimelerini sınıflandırır; tepkime denklemlerini denkleştirir.",
          "tepkime türleri, yanma, çökelme, asit-baz, redoks, denkleştirme",
          "Tepkimede atomlar yeniden düzenlenir, atom sayısı korunur", "Denkleştirmede her elementin atom sayısı iki tarafta eşit olmalıdır.",
          ["Kimyasal tepkimelerde bağlar kırılır ve yeni bağlar oluşur; kütle ve atom sayısı korunur.",
           "Türler: yanma (CH₄ + 2O₂ → CO₂ + 2H₂O), sentez (A + B → AB), analiz (AB → A + B), asit-baz (nötrleşme), çökelme (suda çözünmeyen katı oluşur), redoks (elektron alışverişi).",
           "Denkleştirme yalnızca katsayılarla yapılır; formüldeki alt indisler değiştirilmez."],
          [("H₂ + O₂ → H₂O denklemi nasıl denkleştirilir?", ["Oksijen sayısını eşitlemek için H₂O’ya 2 yazılır.", "Hidrojen için H₂’ye 2 yazılır."], "2H₂ + O₂ → 2H₂O."),
           ("AgNO₃ + NaCl → AgCl + NaNO₃ hangi tepkime türüdür?", ["AgCl suda çözünmez, katı oluşur."], "Çökelme tepkimesi.")],
          [("Denkleştirmede alt indisleri değiştirmek", "Yalnızca katsayılar değiştirilir."), ("Hâl değişimini kimyasal tepkime sanmak", "Erime ve buharlaşma fiziksel değişimdir.")],
          [("Redoks tepkimesi nedir?", "Elektron alışverişinin olduğu, yükseltgenme ve indirgenmenin birlikte gerçekleştiği tepkimedir."), ("Nötrleşmede ne oluşur?", "Tuz ve su oluşur.")],
          [("Tepkime türü",
            [("CH₄ + 2O₂ → CO₂ + 2H₂O", "yanma"), ("2H₂ + O₂ → 2H₂O", "sentez (oluşum)"), ("CaCO₃ → CaO + CO₂", "analiz (ayrışma)"), ("HCl + NaOH → NaCl + H₂O", "asit-baz (nötrleşme)"),
             ("AgNO₃ + NaCl → AgCl + NaNO₃", "çökelme"), ("Zn + CuSO₄ → ZnSO₄ + Cu", "redoks (yer değiştirme)"), ("2H₂O → 2H₂ + O₂", "analiz (ayrışma)"), ("N₂ + 3H₂ → 2NH₃", "sentez (oluşum)")],
            "‘{k}’ tepkimesinin türü nedir?", None),
           ("Denkleşmiş mi?",
            [("2H₂ + O₂ → 2H₂O", "denkleşmiştir"), ("H₂ + O₂ → H₂O", "denkleşmemiştir"), ("N₂ + 3H₂ → 2NH₃", "denkleşmiştir"), ("N₂ + H₂ → NH₃", "denkleşmemiştir"),
             ("CH₄ + 2O₂ → CO₂ + 2H₂O", "denkleşmiştir"), ("CH₄ + O₂ → CO₂ + H₂O", "denkleşmemiştir"), ("2Na + Cl₂ → 2NaCl", "denkleşmiştir"), ("Na + Cl₂ → NaCl", "denkleşmemiştir")],
            "‘{k}’ denklemi denkleşmiş midir?", None, ["yarı yarıya denkleşmiştir", "denklem yanlış maddeler içerir"]),
           ("Kavramlar",
            [("girenler", "tepkimeye giren maddeler"), ("ürünler", "tepkimede oluşan maddeler"), ("katsayı", "formülün önüne yazılan ve tanecik sayısını gösteren sayı"),
             ("çökelek", "çözeltide oluşan, suda çözünmeyen katı"), ("nötrleşme", "asit ile bazın tuz ve su oluşturması"), ("yanma", "maddenin oksijenle tepkimeye girip ısı açığa çıkarması"),
             ("kütlenin korunumu", "girenlerin kütlesi ürünlerin kütlesine eşittir")],
            "‘{k}’ nedir?", "Hangisi şu açıklamaya uyar: {v}?")],
          ["Kimyasal tepkimelerde atom sayısı korunur.", "Denkleştirme katsayılarla yapılır.", "Nötrleşmede tuz ve su oluşur.", "Çökelme tepkimesinde katı oluşur.",
           "Yanma tepkimeleri genellikle ısı açığa çıkarır.", "Redoks tepkimelerinde elektron alışverişi olur.", "CaCO₃ → CaO + CO₂ bir analiz tepkimesidir.", "Kimyasal tepkimede kütle korunur."],
          [("Denkleştirmede alt indisler değiştirilir.", "Yalnızca katsayılar değiştirilir."), ("Tepkimede atom sayısı değişir.", "Atom sayısı korunur."),
           ("Nötrleşmede oksijen gazı oluşur.", "Tuz ve su oluşur."), ("Erime bir kimyasal tepkimedir.", "Erime fiziksel değişimdir."),
           ("H₂ + O₂ → H₂O denkleşmiştir.", "2H₂ + O₂ → 2H₂O olmalıdır."), ("Çökelme tepkimesinde gaz çıkar.", "Suda çözünmeyen katı oluşur."),
           ("Redoks tepkimelerinde elektron alışverişi olmaz.", "Elektron alışverişi olur."), ("Kimyasal tepkimede kütle azalır.", "Kütle korunur.")],
          "kimyasal tepkimeler", "matter"),
        H("K", 1, "Etkileşim", "mol-ve-stokiyometri", "Mol Kavramı ve Stokiyometri", "Mol ve stokiyometri",
          "Mol kavramını, Avogadro sayısını ve mol kütlesini kullanır; tepkime denklemlerinden kütle ve mol hesaplamaları yapar; sınırlayıcı bileşen ve yüzde verimi açıklar.",
          "mol, Avogadro sayısı, mol kütlesi, stokiyometri, sınırlayıcı bileşen, yüzde verim",
          "1 mol = 6,02 × 10²³ tanecik", "Mol sayısı = kütle ÷ mol kütlesi; tepkime katsayıları mol oranlarını verir.",
          ["Mol, 6,02 × 10²³ (Avogadro sayısı) tanecik içeren madde miktarıdır. Mol kütlesi (g/mol) bir mol maddenin kütlesidir: H₂O için 18 g/mol.",
           "Stokiyometri: Denkleşmiş denklemdeki katsayılar mol oranını verir. 2H₂ + O₂ → 2H₂O’da 2 mol H₂ ile 1 mol O₂ tepkimeye girer.",
           "Sınırlayıcı bileşen önce tükenen maddedir ve ürün miktarını belirler. Yüzde verim = gerçek ürün ÷ kuramsal ürün × 100."],
          [("36 g su kaç moldür?", ["H₂O = 18 g/mol", "36 ÷ 18 = 2"], "2 mol."),
           ("2 mol H₂ tamamen tepkimeye girerse kaç mol H₂O oluşur? (2H₂ + O₂ → 2H₂O)", ["Mol oranı 2 : 2"], "2 mol.")],
          [("Mol kütlesini kütleyle karıştırmak", "Mol kütlesi 1 molün kütlesidir (g/mol)."), ("Katsayıları kütle oranı sanmak", "Katsayılar mol oranını verir, kütle oranını değil.")],
          [("Avogadro sayısı nedir?", "1 moldeki tanecik sayısıdır; 6,02 × 10²³."), ("Yüzde verim neden genellikle %100’den küçüktür?", "Yan tepkimeler ve kayıplar nedeniyle.")],
          [("Mol kütlesi",
            [("H₂O", "18 g/mol"), ("CO₂", "44 g/mol"), ("NaCl", "58,5 g/mol"), ("CH₄", "16 g/mol"), ("O₂", "32 g/mol"), ("NH₃", "17 g/mol"), ("CaCO₃", "100 g/mol"), ("H₂", "2 g/mol")],
            "‘{k}’ bileşiğinin mol kütlesi kaçtır? (H = 1, C = 12, N = 14, O = 16, Na = 23, Cl = 35,5, Ca = 40)", "Mol kütlesi {v} olan madde hangisidir? (H = 1, C = 12, N = 14, O = 16, Na = 23, Cl = 35,5, Ca = 40)"),
           ("Kavramlar",
            [("mol", "6,02 × 10²³ tanecik içeren madde miktarı"), ("Avogadro sayısı", "1 moldeki tanecik sayısı"), ("mol kütlesi", "1 mol maddenin gram cinsinden kütlesi"),
             ("sınırlayıcı bileşen", "tepkimede önce tükenen ve ürün miktarını belirleyen madde"), ("artan madde", "tepkime bittiğinde artakalan madde"), ("yüzde verim", "gerçek ürünün kuramsal ürüne oranının yüzdesi"),
             ("stokiyometri", "tepkimelerdeki madde miktarlarının hesaplanması")],
            "‘{k}’ nedir?", "Hangisi şu açıklamaya uyar: {v}?"),
           ("Mol oranı",
            [("2H₂ + O₂ → 2H₂O tepkimesinde H₂ : O₂", "2 : 1"), ("N₂ + 3H₂ → 2NH₃ tepkimesinde N₂ : H₂", "1 : 3"), ("N₂ + 3H₂ → 2NH₃ tepkimesinde N₂ : NH₃", "1 : 2"),
             ("CH₄ + 2O₂ → CO₂ + 2H₂O tepkimesinde CH₄ : O₂", "1 : 2"), ("2Na + Cl₂ → 2NaCl tepkimesinde Na : Cl₂", "2 : 1"), ("CaCO₃ → CaO + CO₂ tepkimesinde CaCO₃ : CO₂", "1 : 1")],
            "‘{k}’ mol oranı kaçtır?", None, ["3 : 2", "4 : 1"])],
          ["1 mol 6,02 × 10²³ tanecik içerir.", "Suyun mol kütlesi 18 g/mol’dür.", "Katsayılar mol oranını verir.", "Sınırlayıcı bileşen önce tükenir.",
           "Mol sayısı kütlenin mol kütlesine bölümüdür.", "Yüzde verim genellikle %100’den küçüktür.", "CO₂’nin mol kütlesi 44 g/mol’dür.", "Stokiyometri tepkimelerde miktar hesabıdır."],
          [("Katsayılar kütle oranını verir.", "Mol oranını verir."), ("1 mol 6,02 × 10²² tanecik içerir.", "6,02 × 10²³ tanecik içerir."),
           ("Suyun mol kütlesi 16 g/mol’dür.", "18 g/mol’dür."), ("Sınırlayıcı bileşen tepkimeden artar.", "Önce tükenir."),
           ("Mol sayısı kütle çarpı mol kütlesidir.", "Kütlenin mol kütlesine bölümüdür."), ("Yüzde verim her zaman %100’dür.", "Genellikle %100’den küçüktür."),
           ("Artan madde ürün miktarını belirler.", "Sınırlayıcı bileşen belirler."), ("1 mol O₂ 16 g’dır.", "1 mol O₂ 32 g’dır.")],
          "mol ve stokiyometri", "matter", calc=c_mol),
        H("K", 1, "Etkileşim", "gazlar", "Gazlar: Gaz Yasaları ve Kinetik Teori", "Gazlar",
          "Gazların özelliklerini ve gaz yasalarını (Boyle, Charles, Gay-Lussac, Avogadro) açıklar; ideal gaz denklemini kullanır; kinetik moleküler teoriyi, difüzyonu ve efüzyonu (Graham yasası) yorumlar.",
          "basınç, hacim, mutlak sıcaklık, Boyle, Charles, ideal gaz, difüzyon, Graham",
          "PV = nRT", "Sabit sıcaklıkta basınç artarsa hacim azalır; hafif gazlar daha hızlı yayılır.",
          ["Gaz yasaları: Boyle (P·V sabit, T sabit), Charles (V/T sabit, P sabit), Gay-Lussac (P/T sabit, V sabit), Avogadro (V/n sabit). Sıcaklık kelvin cinsinden kullanılır (K = °C + 273).",
           "İdeal gaz denklemi PV = nRT. Normal koşullarda (0 °C, 1 atm) 1 mol gaz 22,4 L hacim kaplar.",
           "Kinetik teori: Gaz tanecikleri sürekli, düzensiz hareket eder; ortalama kinetik enerji mutlak sıcaklıkla orantılıdır. Graham: hafif gazlar daha hızlı difüzlenir."],
          [("Sabit sıcaklıkta basıncı iki katına çıkan gazın hacmi nasıl değişir?", ["Boyle: P·V sabit."], "Yarıya iner."),
           ("27 °C kaç kelvindir?", ["K = °C + 273"], "300 K.")],
          [("Gaz yasalarında santigrat kullanmak", "Sıcaklık kelvin cinsinden kullanılmalıdır."), ("Ağır gazların daha hızlı yayıldığını sanmak", "Hafif gazlar daha hızlı yayılır.")],
          [("Difüzyon ile efüzyon farkı nedir?", "Difüzyon gazın başka gaz içinde yayılması, efüzyon küçük bir delikten boşluğa kaçmasıdır."), ("Mutlak sıfır nedir?", "0 K (−273 °C); taneciklerin hareketinin en az olduğu sıcaklık.")],
          [("Gaz yasası",
            [("Boyle yasası", "sabit sıcaklıkta basınç ile hacim ters orantılıdır"), ("Charles yasası", "sabit basınçta hacim mutlak sıcaklıkla doğru orantılıdır"),
             ("Gay-Lussac yasası", "sabit hacimde basınç mutlak sıcaklıkla doğru orantılıdır"), ("Avogadro yasası", "aynı koşullarda eşit hacimli gazlar eşit sayıda tanecik içerir"),
             ("ideal gaz denklemi", "PV = nRT"), ("Graham yasası", "hafif gazlar ağır gazlardan daha hızlı yayılır")],
            "‘{k}’ neyi ifade eder?", "Hangisi şunu ifade eder: {v}?"),
           ("Değişim",
            [("sabit sıcaklıkta basınç artırılırsa", "hacim azalır"), ("sabit basınçta sıcaklık artırılırsa", "hacim artar"), ("sabit hacimde sıcaklık artırılırsa", "basınç artar"),
             ("sabit sıcaklık ve basınçta gaz eklenirse", "hacim artar"), ("sıcaklık artırılırsa", "taneciklerin ortalama kinetik enerjisi artar"), ("gazın mol kütlesi küçülürse", "yayılma hızı artar")],
            "Şu durumda ne olur? ‘{k}’", None),
           ("Kavramlar",
            [("mutlak sıcaklık", "kelvin cinsinden sıcaklık"), ("normal koşullar", "0 °C ve 1 atm"), ("molar hacim", "normal koşullarda 1 mol gazın kapladığı 22,4 L"),
             ("difüzyon", "gaz taneciklerinin başka bir gaz içinde yayılması"), ("efüzyon", "gazın küçük bir delikten kaçması"), ("ideal gaz", "tanecikleri arasında etkileşim olmadığı varsayılan gaz"),
             ("gaz basıncı", "gaz taneciklerinin kabın çeperlerine çarpmasıyla oluşan basınç")],
            "‘{k}’ nedir?", "Hangisi şu açıklamaya uyar: {v}?")],
          ["Sabit sıcaklıkta basınç artarsa hacim azalır.", "Gaz yasalarında sıcaklık kelvin ile kullanılır.", "Normal koşullarda 1 mol gaz 22,4 L hacim kaplar.", "Hafif gazlar daha hızlı yayılır.",
           "Sıcaklık artınca taneciklerin kinetik enerjisi artar.", "PV = nRT ideal gaz denklemidir.", "0 K mutlak sıfırdır.", "Gaz basıncı taneciklerin çarpmasıyla oluşur."],
          [("Sabit sıcaklıkta basınç artarsa hacim artar.", "Hacim azalır."), ("Gaz yasalarında santigrat kullanılır.", "Kelvin kullanılır."), ("Ağır gazlar daha hızlı yayılır.", "Hafif gazlar daha hızlıdır."),
           ("Normal koşullarda 1 mol gaz 1 L kaplar.", "22,4 L kaplar."), ("Sıcaklık artınca kinetik enerji azalır.", "Artar."), ("Mutlak sıfır 0 °C’tur.", "Mutlak sıfır −273 °C’tur."),
           ("Sabit basınçta ısıtılan gazın hacmi azalır.", "Hacmi artar."), ("İdeal gaz taneciklerinin hacmi çok büyüktür.", "İhmal edilecek kadar küçük varsayılır.")],
          "gazlar", "matter", calc=c_gas),
        H("K", 2, "Çeşitlilik", "cozeltiler", "Çözeltiler: Çözünürlük, Derişim ve Koligatif Özellikler", "Çözeltiler",
          "Çözünme sürecini ve çözünürlüğe etki eden faktörleri açıklar; çözeltileri doymuşluk ve iletkenliklerine göre sınıflandırır; molar derişim, kütlece yüzde ve ppm hesaplar; kaynama noktası yükselmesi ve donma noktası düşmesini yorumlar.",
          "çözünürlük, doymuş, doymamış, aşırı doymuş, elektrolit, molarite, ppm, koligatif özellik",
          "Molar derişim = mol ÷ litre", "Çözünen eklenince çözeltinin kaynama noktası yükselir, donma noktası düşer.",
          ["Çözünürlük, belirli sıcaklıkta 100 g suda çözünebilen en fazla madde miktarıdır. Katıların çözünürlüğü genellikle sıcaklıkla artar; gazlarınki azalır.",
           "Doymamış çözelti daha fazla çözünen alabilir; doymuşta çözünebilecek en fazla madde vardır; aşırı doymuş kararsızdır. İyon içeren çözeltiler elektrolittir, elektriği iletir.",
           "Molarite M = n ÷ V. Kütlece yüzde = çözünen ÷ çözelti × 100. ppm milyonda bir kısımdır. Kışın yollara tuz dökmek donma noktasını düşürür."],
          [("0,5 mol NaOH ile 250 mL çözelti hazırlanırsa derişim nedir?", ["250 mL = 0,25 L", "0,5 ÷ 0,25 = 2"], "2 mol/L."),
           ("Gazlı içecek ısınınca neden gazı kaçar?", ["Gazların çözünürlüğü sıcaklıkla azalır."], "Çözünürlük azalır.")],
          [("Her maddenin çözünürlüğünün sıcaklıkla arttığını sanmak", "Gazların çözünürlüğü sıcaklıkla azalır."), ("Hacmi mL ile kullanmak", "Molar derişimde hacim litre olmalıdır.")],
          [("Koligatif özellik nedir?", "Çözünen tanecik sayısına bağlı olan, türüne bağlı olmayan özelliktir."), ("Şekerli su elektriği iletir mi?", "Hayır; şeker iyonlaşmaz, elektrolit değildir.")],
          [("Kavramlar",
            [("çözünürlük", "belirli sıcaklıkta çözünebilecek en fazla madde miktarı"), ("doymuş çözelti", "çözebileceği en fazla maddeyi içeren çözelti"), ("doymamış çözelti", "daha fazla çözünen alabilen çözelti"),
             ("aşırı doymuş çözelti", "çözünürlüğünden fazla çözünen içeren kararsız çözelti"), ("elektrolit", "iyon içerip elektriği ileten çözelti"), ("molarite", "1 litre çözeltideki mol sayısı"),
             ("ppm", "milyonda bir birim derişim"), ("koligatif özellik", "çözünen tanecik sayısına bağlı özellik")],
            "‘{k}’ nedir?", "Hangisi şu açıklamaya uyar: {v}?"),
           ("Elektrolit mi?",
            {"elektrolit": ["tuzlu su", "sirke", "limon suyu", "NaOH çözeltisi", "HCl çözeltisi", "maden suyu"], "elektrolit değil": ["şekerli su", "saf su", "alkol-su karışımı", "gliserin çözeltisi", "üre çözeltisi", "zeytinyağı"]}),
           ("Etki",
            [("katının çözünürlüğü sıcaklık artınca", "genellikle artar"), ("gazın çözünürlüğü sıcaklık artınca", "azalır"), ("gazın çözünürlüğü basınç artınca", "artar"),
             ("suya tuz eklenince kaynama noktası", "yükselir"), ("suya tuz eklenince donma noktası", "düşer"), ("çözünen tanecik sayısı artınca koligatif etki", "artar")],
            "‘{k}’ nasıl değişir?", None, ["hiç değişmez", "önce sıfır olur"])],
          ["Molar derişim mol sayısının litre cinsinden hacme bölümüdür.", "Gazların çözünürlüğü sıcaklıkla azalır.", "Tuzlu su elektrolittir.", "Tuz eklenen suyun donma noktası düşer.",
           "Şekerli su elektrolit değildir.", "Doymuş çözelti daha fazla çözünen alamaz.", "Koligatif özellikler tanecik sayısına bağlıdır.", "Aşırı doymuş çözelti kararsızdır."],
          [("Gazların çözünürlüğü sıcaklıkla artar.", "Azalır."), ("Şekerli su elektriği iyi iletir.", "Şeker iyonlaşmaz."), ("Tuz suyun donma noktasını yükseltir.", "Donma noktasını düşürür."),
           ("Molar derişimde hacim mililitredir.", "Litredir."), ("Doymamış çözelti çözünen alamaz.", "Daha fazla çözünen alabilir."),
           ("Koligatif özellikler çözünenin rengine bağlıdır.", "Tanecik sayısına bağlıdır."), ("Basınç artınca gazların çözünürlüğü azalır.", "Artar."),
           ("Saf su iyi bir elektrolittir.", "Saf su elektriği çok az iletir.")],
          "çözeltiler", "matter", calc=c_sol),
        H("K", 3, "Sürdürülebilirlik", "yesil-kimya-ve-cevre", "Yeşil Kimya, Atmosfer ve Küresel Sorunlar", "Yeşil kimya ve çevre",
          "Makro ve mikro ölçekli deneyleri yeşil kimya ilkeleriyle karşılaştırır; atom ekonomisini açıklar; atmosferdeki tepkimeleri (asit yağmuru, sera etkisi, ozon tabakasının incelmesi) ve küresel ısınmayı su ve karbon ayak izi kavramlarıyla değerlendirir.",
          "yeşil kimya, atom ekonomisi, mikro ölçekli deney, asit yağmuru, sera etkisi, ozon, karbon ayak izi",
          "Yeşil kimya atığı ve zararlı maddeyi en aza indirir", "Kükürt ve azot oksitleri asit yağmuruna, CFC’ler ozon incelmesine, CO₂ ve metan küresel ısınmaya yol açar.",
          ["Mikro ölçekli deneyler daha az kimyasal kullanır, daha az atık oluşturur ve daha güvenlidir.",
           "Atom ekonomisi: istenen ürüne dönüşen atomların oranıdır; yüksek olması daha az atık demektir.",
           "Atmosfer sorunları: SO₂ ve NOₓ → asit yağmuru; CFC → ozon tabakasının incelmesi; CO₂, CH₄ → sera etkisinin artması ve küresel ısınma."],
          [("Asit yağmurunun başlıca kaynağı nedir?", ["Kömür ve petrol yanınca kükürt ve azot oksitleri çıkar."], "Fosil yakıtların yanması."),
           ("Neden mikro ölçekli deney tercih edilir?", ["Daha az kimyasal kullanılır."], "Atık ve risk azalır, maliyet düşer.")],
          [("Ozon incelmesi ile küresel ısınmayı aynı sanmak", "Ozon incelmesi CFC’lerle, küresel ısınma sera gazlarıyla ilgilidir."), ("Atom ekonomisini verimle aynı sanmak", "Verim ürün miktarını, atom ekonomisi atomların kullanımını ölçer.")],
          [("Karbon ayak izi nedir?", "Bir kişi, ürün ya da etkinliğin neden olduğu toplam sera gazı salımıdır."), ("Ozon tabakası neden önemlidir?", "Güneş’in zararlı morötesi ışınlarını soğurur.")],
          [("Sorun ve neden",
            [("asit yağmuru", "kükürt dioksit ve azot oksitleri"), ("ozon tabakasının incelmesi", "kloroflorokarbonlar (CFC)"), ("küresel ısınma", "karbondioksit ve metan gibi sera gazları"),
             ("fotokimyasal sis", "araç egzozlarındaki azot oksitleri ve güneş ışığı"), ("ötrofikasyon", "gübre ve deterjanlardaki fosfat ve nitratlar"), ("okyanus asitlenmesi", "denizlerin fazla karbondioksit çözmesi")],
            "‘{k}’ sorununun başlıca nedeni nedir?", "Hangi sorunun başlıca nedeni şudur: {v}?"),
           ("Kavramlar",
            [("yeşil kimya", "zararlı madde ve atığı en aza indiren kimya"), ("atom ekonomisi", "giren atomların istenen ürüne dönüşme oranı"), ("mikro ölçekli deney", "çok az kimyasalla yapılan deney"),
             ("karbon ayak izi", "toplam sera gazı salımı"), ("su ayak izi", "bir ürün için harcanan toplam su"), ("sera etkisi", "atmosferin ısıyı tutması"),
             ("ozon tabakası", "morötesi ışınları soğuran atmosfer katmanı")],
            "‘{k}’ nedir?", "Hangisi şu açıklamaya uyar: {v}?"),
           ("Uygun mu?",
            {"çevre dostu uygulama": ["mikro ölçekli deney yapmak", "atom ekonomisi yüksek tepkime seçmek", "yenilenebilir enerji kullanmak", "baca filtresi takmak", "CFC’siz soğutucu kullanmak", "toplu taşımayı tercih etmek"],
             "çevreye zararlı uygulama": ["kükürtlü kömür yakmak", "CFC’li sprey kullanmak", "aşırı gübreleme", "atık asidi lavaboya dökmek", "orman yakmak", "gereksiz büyük ölçekli deney yapmak"]})],
          ["Yeşil kimya atığı azaltmayı hedefler.", "Asit yağmurunun nedeni kükürt ve azot oksitleridir.", "CFC’ler ozon tabakasını inceltir.", "Karbondioksit bir sera gazıdır.",
           "Mikro ölçekli deneyler daha az atık oluşturur.", "Ozon tabakası morötesi ışınları soğurur.", "Atom ekonomisi yüksek tepkime daha az atık oluşturur.", "Metan bir sera gazıdır."],
          [("Ozon incelmesinin nedeni karbondioksittir.", "Nedeni CFC’lerdir."), ("Asit yağmuru doğaldır, zararı yoktur.", "Ormanlara ve göllere zarar verir."),
           ("Mikro ölçekli deney daha çok atık oluşturur.", "Daha az atık oluşturur."), ("Sera etkisi tamamen zararlıdır.", "Doğal sera etkisi yaşam için gereklidir; artışı sorundur."),
           ("Atom ekonomisi ile verim aynıdır.", "Farklı kavramlardır."), ("Metan sera gazı değildir.", "Metan güçlü bir sera gazıdır."),
           ("Ozon tabakası kızılötesi ışınları tutar.", "Morötesi ışınları soğurur."), ("Baca filtresi kirliliği artırır.", "Kirliliği azaltır.")],
          "yeşil kimya ve atmosfer", "earths-systems"),
    ]


def Y10():
    return [
        H("Y", 1, "Enerji", "fotosentez-ve-kemosentez", "ATP, Fotosentez ve Kemosentez", "Fotosentez",
          "Canlılık için enerjinin gerekliliğini ve ATP’nin yapısını açıklar; fotosentezin ışığa bağlı ve ışıktan bağımsız tepkimelerini modeller; fotosentez hızını etkileyen faktörleri deneyle inceler; kemosentezi açıklar.",
          "ATP, klorofil, ışığa bağlı tepkimeler, Calvin döngüsü, fotosentez hızı, kemosentez",
          "Fotosentezde ışık enerjisi kimyasal enerjiye dönüşür", "6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂; ışık, CO₂ ve sıcaklık fotosentez hızını etkiler.",
          ["ATP (adenozin trifosfat) hücrenin enerji birimidir; fosfat bağları kırılınca enerji açığa çıkar.",
           "Fotosentez kloroplastta olur. Işığa bağlı tepkimelerde su parçalanır, O₂ çıkar, ATP ve NADPH oluşur. Işıktan bağımsız tepkimelerde (Calvin döngüsü) CO₂ ile glikoz yapılır.",
           "Kemosentez: Bazı bakteriler inorganik maddelerin (amonyak, hidrojen sülfür) oksitlenmesinden elde ettikleri enerjiyle besin üretir."],
          [("Fotosentezde açığa çıkan oksijen nereden gelir?", ["Işığa bağlı tepkimelerde su parçalanır."], "Sudan."),
           ("Işık şiddeti belli bir değerden sonra artırılsa fotosentez neden artmaz?", ["Başka bir faktör sınırlayıcı olur."], "CO₂ ya da sıcaklık sınırlayıcı olur.")],
          [("Oksijenin CO₂’den geldiğini sanmak", "Oksijen sudan gelir."), ("Calvin döngüsünün karanlıkta olması gerektiğini sanmak", "Işıktan bağımsızdır ama gündüz de gerçekleşir.")],
          [("Klorofil neden yeşildir?", "Kırmızı ve mavi ışığı soğurur, yeşil ışığı yansıtır."), ("Kemosentez yapan canlılar nerede yaşar?", "Toprakta ve okyanus tabanındaki sıcak su bacalarında.")],
          [("Yapı ve görev",
            [("ATP", "hücrede enerji taşıyan molekül"), ("kloroplast", "fotosentezin gerçekleştiği organel"), ("klorofil", "ışığı soğuran yeşil pigment"), ("tilakoit", "ışığa bağlı tepkimelerin olduğu zar"),
             ("stroma", "Calvin döngüsünün olduğu sıvı kısım"), ("stoma", "gaz alışverişini sağlayan yaprak gözeneği"), ("NADPH", "ışığa bağlı tepkimelerde oluşan elektron taşıyıcısı")],
            "‘{k}’ nedir ya da ne yapar?", "Hangisi şu açıklamaya uyar: {v}?"),
           ("Evre",
            {"ışığa bağlı tepkimeler": ["suyun parçalanması", "oksijen açığa çıkması", "ATP üretilmesi", "NADPH oluşması", "klorofilin ışığı soğurması", "tilakoit zarda gerçekleşmesi"],
             "ışıktan bağımsız tepkimeler": ["CO₂’nin bağlanması", "glikoz üretilmesi", "Calvin döngüsü", "ATP’nin harcanması", "stromada gerçekleşmesi", "NADPH’nin kullanılması"]}),
           ("Fotosentez hızı",
            [("ışık şiddeti artırılırsa (belli bir değere kadar)", "fotosentez hızı artar"), ("CO₂ miktarı artırılırsa (belli bir değere kadar)", "fotosentez hızı artar"),
             ("sıcaklık çok yükselirse", "enzimler bozulur, hız azalır"), ("su eksikliği olursa", "stomalar kapanır, hız azalır"), ("yeşil ışık verilirse", "hız düşük olur"),
             ("kırmızı ve mavi ışık verilirse", "hız yüksek olur")],
            "‘{k}’ fotosentez nasıl etkilenir?", None)],
          ["Fotosentez kloroplastta gerçekleşir.", "Fotosentezde açığa çıkan oksijen sudan gelir.", "Calvin döngüsünde glikoz üretilir.", "ATP hücrenin enerji birimidir.",
           "Klorofil yeşil ışığı yansıtır.", "Kemosentez yapan bakteriler inorganik maddelerden enerji elde eder.", "Çok yüksek sıcaklık fotosentezi yavaşlatır.", "Stomalar gaz alışverişini sağlar."],
          [("Oksijen karbondioksitten gelir.", "Sudan gelir."), ("Calvin döngüsü tilakoit zarda olur.", "Stromada olur."), ("Klorofil yeşil ışığı soğurur.", "Yeşil ışığı yansıtır."),
           ("Kemosentez Güneş ışığıyla yapılır.", "İnorganik maddelerin oksitlenmesiyle yapılır."), ("Işık şiddeti sınırsız artırılınca hız hep artar.", "Belli bir değerden sonra artmaz."),
           ("ATP glikozun kendisidir.", "ATP enerji taşıyan ayrı bir moleküldür."), ("Fotosentez mitokondride olur.", "Kloroplastta olur."),
           ("Işığa bağlı tepkimelerde glikoz üretilir.", "ATP ve NADPH üretilir.")],
          "fotosentez", "living-things-and-ecosystems"),
        H("Y", 1, "Enerji", "sindirim-ve-emilim", "Canlılarda Sindirim, İnsanda Emilim ve Taşınma", "Sindirim ve emilim",
          "Canlılardaki sindirim çeşitlerini (hücre içi, hücre dışı) ve sindirim yapılarını sınıflandırır; insanda karbonhidrat, protein ve yağların sindirimini, emilimini ve taşınmasını açıklar.",
          "hücre içi ve hücre dışı sindirim, enzimler, villus, emilim, lenf",
          "Sindirim büyük molekülleri küçük yapı taşlarına ayırır", "Karbonhidrat → glikoz, protein → amino asit, yağ → yağ asidi ve gliserol; emilim ince bağırsakta olur.",
          ["Hücre içi sindirim (amip, akyuvar) lizozom enzimleriyle; hücre dışı sindirim (insan) sindirim kanalında olur.",
           "Karbonhidrat sindirimi ağızda (amilaz), protein sindirimi midede (pepsin), yağ sindirimi ince bağırsakta (lipaz ve safra) başlar.",
           "Villuslar (bağırsak tüyleri) emilim yüzeyini artırır. Glikoz ve amino asitler kana, yağ asitleri ve gliserol lenfe geçer."],
          [("Pepsin enzimi nerede çalışır?", ["Asidik ortamda proteinleri parçalar."], "Midede."),
           ("Yağların sindirim ürünleri ilk önce nereye geçer?", ["Villuslardaki lenf kılcallarına."], "Lenfe.")],
          [("Safranın enzim olduğunu sanmak", "Safra enzim değildir; yağları damlacıklara ayırır."), ("Tüm emilimin midede olduğunu sanmak", "Emilim çoğunlukla ince bağırsakta olur.")],
          [("Villusların önemi nedir?", "Emilim yüzeyini çok artırır."), ("Kalın bağırsakta hangi vitamin üretilir?", "Bakteriler K ve bazı B vitaminlerini üretir.")],
          [("Enzim",
            [("tükürük amilazı", "ağızda nişastayı parçalar"), ("pepsin", "midede proteinleri parçalar"), ("pankreas lipazı", "ince bağırsakta yağları parçalar"), ("tripsin", "ince bağırsakta proteinleri parçalar"),
             ("pankreas amilazı", "ince bağırsakta nişastayı parçalar"), ("maltaz", "maltozu glikoza ayırır")],
            "‘{k}’ ne iş yapar?", "Hangi enzim şunu yapar: {v}?"),
           ("Sindirim çeşidi",
            {"hücre içi sindirim": ["amibin besin kofulunda sindirimi", "akyuvarın bakteriyi sindirmesi", "terliksi hayvanda sindirim", "lizozomla sindirim", "süngerlerde sindirim", "öglenada sindirim"],
             "hücre dışı sindirim": ["insanda midede sindirim", "mantarların besinleri dışarıda sindirmesi", "ince bağırsakta sindirim", "kuşlarda taşlıkta parçalama", "inekte işkembede sindirim", "örümceğin avını dışarıda sindirmesi"]}),
           ("Emilim",
            [("glikoz", "villuslardaki kan kılcallarına geçer"), ("amino asit", "villuslardaki kan kılcallarına geçer"), ("yağ asidi ve gliserol", "villuslardaki lenf kılcallarına geçer"),
             ("su", "çoğu ince bağırsakta, bir kısmı kalın bağırsakta emilir"), ("A, D, E, K vitaminleri", "yağlarla birlikte lenfe geçer"), ("mineraller", "ince bağırsaktan kana geçer")],
            "‘{k}’ nasıl emilir?", None)],
          ["Karbonhidrat sindirimi ağızda başlar.", "Protein sindirimi midede başlar.", "Safra yağları damlacıklara ayırır.", "Villuslar emilim yüzeyini artırır.",
           "Glikoz kana geçer.", "Yağ asitleri lenfe geçer.", "Amip hücre içi sindirim yapar.", "Pepsin proteinleri parçalar."],
          [("Safra bir enzimdir.", "Safra enzim değildir."), ("Protein sindirimi ağızda başlar.", "Midede başlar."), ("Yağ asitleri doğrudan kana geçer.", "Lenfe geçer."),
           ("Emilim midede olur.", "Çoğunlukla ince bağırsakta olur."), ("Akyuvar hücre dışı sindirim yapar.", "Hücre içi sindirim yapar."),
           ("Pepsin yağları parçalar.", "Proteinleri parçalar."), ("Villuslar emilim yüzeyini azaltır.", "Artırır."), ("Amilaz proteinleri sindirir.", "Nişastayı sindirir.")],
          "sindirim ve emilim", "living-things-and-ecosystems"),
        H("Y", 1, "Enerji", "hucresel-solunum-ve-fermantasyon", "Hücresel Solunum ve Fermantasyon", "Solunum ve fermantasyon",
          "Hücresel solunumun evrelerini (glikoliz, pirüvat oksidasyonu, sitrik asit döngüsü, elektron taşıma sistemi) modeller; farklı besin gruplarından enerji eldesini karşılaştırır; laktik asit ve etil alkol fermantasyonunu deneyle inceler.",
          "glikoliz, Krebs döngüsü, elektron taşıma sistemi, ATP, laktik asit, etil alkol fermantasyonu",
          "Oksijenli solunumda glikoz CO₂ ve suya kadar yıkılır", "Fermantasyon oksijensiz olur ve çok az ATP üretir; mayalar etil alkol, kaslar laktik asit oluşturur.",
          ["Glikoliz sitoplazmada olur: glikoz iki pirüvata ayrılır, net 2 ATP. Oksijen varsa pirüvat mitokondriye girer.",
           "Sitrik asit (Krebs) döngüsü mitokondri matriksinde, elektron taşıma sistemi iç zarda olur; ATP’nin çoğu burada üretilir ve son elektron alıcısı oksijendir.",
           "Fermantasyon: Laktik asit fermantasyonu (kas, yoğurt bakterisi) ve etil alkol fermantasyonu (maya, ekmek ve hamurun kabarması, CO₂ çıkışı)."],
          [("Hamurun kabarmasının nedeni nedir?", ["Maya etil alkol fermantasyonu yapar."], "Açığa çıkan CO₂ gazı."),
           ("Elektron taşıma sisteminde son elektron alıcısı hangisidir?", ["Su oluşur."], "Oksijen.")],
          [("Glikolizin mitokondride olduğunu sanmak", "Glikoliz sitoplazmada olur."), ("Fermantasyonun çok ATP ürettiğini sanmak", "Fermantasyon yalnızca glikolizdeki 2 ATP’yi üretir.")],
          [("Yorgun kaslarda ağrı nedendir?", "Oksijen yetersiz kalınca laktik asit fermantasyonu yapılır."), ("Yağlar enerji kaynağı olarak nasıl kullanılır?", "Gliserol ve yağ asitleri solunum yollarına katılarak çok ATP verir.")],
          [("Evre ve yeri",
            [("glikoliz", "sitoplazma"), ("pirüvat oksidasyonu", "mitokondri matriksi"), ("sitrik asit döngüsü", "mitokondri matriksi"), ("elektron taşıma sistemi", "mitokondri iç zarı"),
             ("etil alkol fermantasyonu", "sitoplazma"), ("laktik asit fermantasyonu", "sitoplazma")],
            "‘{k}’ hücrenin neresinde gerçekleşir?", None, ["kloroplast", "çekirdek"]),
           ("Ürün",
            [("glikoliz", "pirüvat ve net 2 ATP"), ("sitrik asit döngüsü", "CO₂, NADH ve FADH₂"), ("elektron taşıma sistemi", "çok sayıda ATP ve su"),
             ("etil alkol fermantasyonu", "etil alkol ve CO₂"), ("laktik asit fermantasyonu", "laktik asit"), ("oksijenli solunumun tamamı", "CO₂, su ve ATP")],
            "‘{k}’ sonucunda ne oluşur?", "Hangi süreçte şu oluşur: {v}?"),
           ("Fermantasyon türü",
            {"etil alkol fermantasyonu": ["ekmek hamurunun mayalanması", "üzüm suyundan şarap oluşması", "biyoetanol üretimi", "boza yapımı", "kefir üretimindeki maya etkinliği", "meyve suyunun ekşiyip köpürmesi"],
             "laktik asit fermantasyonu": ["yoğurt mayalanması", "turşu kurulması", "yorgun kasta yanma", "peynir yapımı", "ayran ve kefirde bakteri etkinliği", "lahana turşusu"]})],
          ["Glikoliz sitoplazmada olur.", "Krebs döngüsü mitokondri matriksinde olur.", "ATP’nin çoğu elektron taşıma sisteminde üretilir.", "Son elektron alıcısı oksijendir.",
           "Maya etil alkol fermantasyonu yapar.", "Yoğurt laktik asit fermantasyonuyla oluşur.", "Fermantasyon oksijensiz ortamda olur.", "Glikolizde net 2 ATP üretilir."],
          [("Glikoliz mitokondride olur.", "Sitoplazmada olur."), ("Fermantasyonda çok ATP üretilir.", "Yalnızca 2 ATP üretilir."), ("Hamur laktik asit nedeniyle kabarır.", "CO₂ nedeniyle kabarır."),
           ("Elektron taşıma sisteminde son alıcı CO₂’dir.", "Oksijendir."), ("Yoğurt etil alkol fermantasyonuyla oluşur.", "Laktik asit fermantasyonuyla oluşur."),
           ("Fermantasyon oksijen gerektirir.", "Oksijensiz olur."), ("Krebs döngüsü sitoplazmada olur.", "Mitokondri matriksinde olur."), ("Oksijenli solunumda alkol oluşur.", "CO₂ ve su oluşur.")],
          "hücresel solunum", "living-things-and-ecosystems"),
        H("Y", 2, "Ekoloji", "ekosistem-ekolojisi", "Ekosistem Ekolojisi: Etkileşimler ve Enerji Akışı", "Ekosistem ekolojisi",
          "Ekosistemin canlı ve cansız bileşenlerini açıklar; tür içi ve türler arası etkileşimleri (rekabet, avcılık, simbiyoz) sınıflandırır; süksesyonu ve popülasyon dinamiklerini (taşıma kapasitesi, çevre direnci) yorumlar; besin zinciri, besin ağı, ekolojik piramit ve biyolojik birikimi açıklar.",
          "biyotik, abiyotik, rekabet, simbiyoz, süksesyon, taşıma kapasitesi, ekolojik piramit, biyolojik birikim",
          "Enerji tek yönlü akar, madde döngü yapar", "Her beslenme basamağına enerjinin yaklaşık %10’u aktarılır; zehirler üst basamaklarda birikir.",
          ["Ekosistem; canlı (üretici, tüketici, ayrıştırıcı) ve cansız (ışık, su, sıcaklık, toprak) bileşenlerden oluşur.",
           "Türler arası etkileşimler: avcı-av, rekabet, simbiyoz (mutualizm: iki taraf yararlanır; kommensalizm: biri yararlanır, diğeri etkilenmez; parazitlik: biri yararlanır, diğeri zarar görür).",
           "Popülasyon büyümesini çevre direnci sınırlar; taşıma kapasitesi ortamın besleyebileceği en fazla birey sayısıdır. Süksesyon, bir alanda topluluğun zamanla değişmesidir."],
          [("Liken içindeki mantar ve alg ilişkisi nedir?", ["İki taraf da yararlanır."], "Mutualizm."),
           ("DDT neden en çok yırtıcı kuşlarda birikir?", ["Zehir parçalanmaz, besin zinciriyle aktarılır."], "Biyolojik birikim üst basamaklarda artar.")],
          [("Enerjinin ekosistemde döngü yaptığını sanmak", "Enerji tek yönlü akar; madde döngü yapar."), ("Kommensalizmi parazitlik sanmak", "Kommensalizmde diğer taraf zarar görmez.")],
          [("Endemik tür nedir?", "Yalnızca belirli bir bölgede doğal olarak yaşayan türdür."), ("Ötrofikasyon nedir?", "Göllerin aşırı besin tuzlarıyla zenginleşip alg patlaması ve oksijen azalması yaşamasıdır.")],
          [("Etkileşim türü",
            [("liken (mantar ve alg)", "mutualizm"), ("arı ve çiçek", "mutualizm"), ("köpek balığı ve vantuz balığı", "kommensalizm"), ("bit ve insan", "parazitlik"),
             ("tenya ve insan", "parazitlik"), ("baklagil ve azot bağlayan bakteri", "mutualizm"), ("orkide ve üzerinde yaşadığı ağaç", "kommensalizm"), ("aslan ve zebra", "avcı-av")],
            "‘{k}’ arasındaki ilişki nedir?", None, ["rekabet"]),
           ("Kavramlar",
            [("biyotik faktör", "ekosistemin canlı bileşeni"), ("abiyotik faktör", "ekosistemin cansız bileşeni"), ("taşıma kapasitesi", "ortamın besleyebileceği en fazla birey sayısı"),
             ("çevre direnci", "popülasyon büyümesini sınırlayan etkenler"), ("süksesyon", "bir alanda topluluğun zamanla değişmesi"), ("biyolojik birikim", "zehirlerin besin zincirinde yukarı doğru birikmesi"),
             ("ekolojik piramit", "beslenme basamaklarındaki enerji ya da biyokütlenin gösterimi"), ("ötrofikasyon", "suların aşırı besin tuzlarıyla zenginleşmesi")],
            "‘{k}’ nedir?", "Hangisi şu açıklamaya uyar: {v}?"),
           ("Biyotik mi, abiyotik mi?",
            {"biyotik faktör": ["üretici bitkiler", "ayrıştırıcı bakteriler", "otçul hayvanlar", "parazitler", "mantarlar", "avcı hayvanlar"],
             "abiyotik faktör": ["ışık", "sıcaklık", "su", "toprağın pH değeri", "rüzgâr", "mineraller"]})],
          ["Enerji ekosistemde tek yönlü akar.", "Madde döngüsel hareket eder.", "Liken mutualizm örneğidir.", "Zehirler üst beslenme basamaklarında birikir.",
           "Taşıma kapasitesi popülasyonu sınırlar.", "Işık abiyotik bir faktördür.", "Parazitlikte bir taraf zarar görür.", "Basamaklar arasında enerjinin çoğu kaybolur."],
          [("Enerji ekosistemde döngü yapar.", "Enerji tek yönlü akar."), ("Kommensalizmde iki taraf zarar görür.", "Biri yararlanır, diğeri etkilenmez."), ("Zehirler alt basamaklarda birikir.", "Üst basamaklarda birikir."),
           ("Işık biyotik bir faktördür.", "Abiyotiktir."), ("Popülasyonlar sınırsız büyür.", "Çevre direnci sınırlar."), ("Basamaklar arasında enerji kaybolmaz.", "Enerjinin çoğu ısı olarak kaybolur."),
           ("Arı ile çiçek arasında parazitlik vardır.", "Mutualizm vardır."), ("Süksesyon topluluğun hiç değişmemesidir.", "Topluluğun zamanla değişmesidir.")],
          "ekosistem ekolojisi", "living-things-and-ecosystems"),
        H("Y", 2, "Ekoloji", "madde-donguleri-ve-surdurulebilirlik", "Madde Döngüleri ve Ekolojik Sürdürülebilirlik", "Madde döngüleri",
          "Su, karbon ve azot döngülerini açıklar; iklim değişikliği, erozyon, habitat ve biyoçeşitlilik kaybı gibi çevre sorunlarını ve ekolojik ayak izini değerlendirir; atık yönetimi ve sürdürülebilirlik için çözümler önerir.",
          "su döngüsü, karbon döngüsü, azot döngüsü, nitrifikasyon, erozyon, ekolojik ayak izi, atık yönetimi",
          "Madde döngüleri maddeyi canlı ve cansız ortamda dolaştırır", "Azot bağlayan bakteriler havadaki N₂’yi canlıların kullanabileceği hâle getirir.",
          ["Karbon döngüsü: Fotosentez CO₂’yi bağlar; solunum, ayrışma ve yanma CO₂ salar. Fosil yakıtlar döngüye fazla karbon ekler.",
           "Azot döngüsü: azot bağlama (N₂ → NH₃), nitrifikasyon (NH₃ → NO₂⁻ → NO₃⁻), canlıların azotu kullanması, ayrışma (amonifikasyon), denitrifikasyon (NO₃⁻ → N₂).",
           "Çevre sorunları: erozyon, ormansızlaşma, habitat ve biyoçeşitlilik kaybı, iklim değişikliği. Çözümler: ağaçlandırma, sıfır atık, yenilenebilir enerji, koruma alanları."],
          [("Toprağa azot kazandırmak için hangi bitkiler ekilir?", ["Köklerinde azot bağlayan bakteriler yaşar."], "Baklagiller."),
           ("Erozyonu azaltmak için ne yapılmalıdır?", ["Bitki örtüsü toprağı tutar."], "Ağaçlandırma ve meraların korunması.")],
          [("Bitkilerin havadaki azotu doğrudan kullandığını sanmak", "Bitkiler azotu nitrat ya da amonyum hâlinde alır."), ("Denitrifikasyonu nitrifikasyonla karıştırmak", "Denitrifikasyon nitratı N₂ gazına çevirir.")],
          [("Ekolojik ayak izi nedir?", "Bir kişi ya da topluluğun tükettiği kaynakları üretmek ve atıklarını yok etmek için gereken alandır."), ("Türkiye’nin önemli çevre sorunlarından biri nedir?", "Erozyon; TEMA Vakfı bu konuda çalışmalar yapar.")],
          [("Döngü basamağı",
            [("azot bağlama", "havadaki N₂’nin amonyağa dönüşmesi"), ("nitrifikasyon", "amonyağın nitrite ve nitrata dönüşmesi"), ("denitrifikasyon", "nitratın N₂ gazına dönüşmesi"),
             ("amonifikasyon", "ölü canlılardaki azotun amonyağa dönüşmesi"), ("fotosentez", "CO₂’nin organik maddeye bağlanması"), ("hücresel solunum", "organik maddeden CO₂ açığa çıkması"),
             ("terleme (transpirasyon)", "bitkilerden suyun buhar olarak atmosfere geçmesi")],
            "‘{k}’ nedir?", "Hangisi şu açıklamaya uyar: {v}?"),
           ("Hangi döngü?",
            [("baklagil kök bakterileri", "azot döngüsü"), ("fosil yakıtların yanması", "karbon döngüsü"), ("bulut oluşumu", "su döngüsü"), ("nitrat oluşumu", "azot döngüsü"),
             ("okyanusların CO₂ çözmesi", "karbon döngüsü"), ("yağış", "su döngüsü"), ("şimşekle azot oksit oluşması", "azot döngüsü"), ("bitkilerde terleme", "su döngüsü")],
            "‘{k}’ hangi döngüyle ilgilidir?", None, ["fosfor döngüsü"]),
           ("Sorun ve çözüm",
            [("erozyon", "ağaçlandırma ve teraslama"), ("ötrofikasyon", "gübreyi ölçülü kullanmak ve atık suyu arıtmak"), ("habitat kaybı", "koruma alanları kurmak"),
             ("iklim değişikliği", "fosil yakıt kullanımını azaltmak"), ("atık sorunu", "sıfır atık ve geri dönüşüm"), ("su kıtlığı", "damla sulama ve suyun yeniden kullanımı")],
            "‘{k}’ sorununa uygun çözüm hangisidir?", "Şu çözüm hangi sorun içindir: {v}?")],
          ["Fotosentez CO₂’yi organik maddeye bağlar.", "Baklagiller toprağa azot kazandırır.", "Denitrifikasyon nitratı N₂ gazına çevirir.", "Fosil yakıtların yanması karbon döngüsünü etkiler.",
           "Erozyon bitki örtüsüyle azaltılabilir.", "Bitkiler azotu nitrat hâlinde alır.", "Terleme su döngüsünün bir parçasıdır.", "Ekolojik ayak izi kaynak tüketimini gösterir."],
          [("Bitkiler havadaki N₂’yi doğrudan kullanır.", "Nitrat ya da amonyum hâlinde alır."), ("Nitrifikasyon nitratı N₂’ye çevirir.", "Bu denitrifikasyondur."),
           ("Ağaç kesmek erozyonu azaltır.", "Artırır."), ("Solunum CO₂’yi bağlar.", "Solunum CO₂ salar."), ("Madde döngüleri bir kez olur ve biter.", "Sürekli tekrarlanır."),
           ("Gübre fazlalığı göllere yararlıdır.", "Ötrofikasyona yol açar."), ("Terleme karbon döngüsüdür.", "Su döngüsüdür."), ("Ekolojik ayak izi büyüdükçe çevre korunur.", "Çevre üzerindeki baskı artar.")],
          "madde döngüleri", "earths-systems"),
    ]


def UNITS(grade):
    return P10() + K10() + Y10()
