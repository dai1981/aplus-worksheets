## Tepedeki dağcı
Çıkarken eğim +, inerken −, zirvede 0. Bu kadar basit bir gözlem, “en iyi”yi bulma aracına dönüşür.

f(x) = x³ − 6x² + 9x + 1 → f′(x) = 3(x − 1)(x − 3)

| Aralık | f′ | f |
| x < 1 | + | artan |
| 1 ile 3 | − | azalan |
| x > 3 | + | artan |

x = 1’de yerel maksimum 5, x = 3’te yerel minimum 1. Tabloyu **f′ için** yap, sonucu f için oku.

!fn -1 5 -2 8 1 2 x^3-6*x^2+9*x+1 ^Tepe,1,5 .Çukur,3,1 | f′(x) = 0 olan iki yer

## f′ = 0 yetmez
x³ için f′(0) = 0 ama tepe yok; dağcı bir an düzlükte soluklanıp çıkmayı sürdürüyor. **İşaret değişmeli.** Tersine, |x − 2|’nin en küçük değeri köşede: f′ orada yok. Aday listesi: f′ = 0 olanlar, f′ olmayanlar, aralığın **uçları**.

::: Kapalı aralık
? Aynı f, [0, 5]
f(0) = 1, f(1) = 5, f(3) = 1, f(5) = 21
= En büyük 21 (uçta), en küçük 1
:::

Yerel tepe 5, aralığın en büyüğü değil.

## Optimizasyon tarifi
!flow Şekil_ve_harf ; Tek_değişkene_indir ; Türevi_sıfırla ; Uçları_denetle | Dört durak

::: Kapaksız kutu
? 24 × 24 karton, köşelerden x kesiliyor
V = x(24 − 2x)², 0 < x < 12
V′ = (24 − 2x)(24 − 6x)
x = 12 (kutu yok) ya da 4
= x = 4, V = 1.024 cm³
:::

::: Teneke tasarrufu
? Hacmi 250π olan kapaklı silindir, en az yüzey
h = {250//r²}; A = 2πr² + {500π//r}
A′ = 4πr − {500π//r²} = 0 → r³ = 125
= r = 5, h = 10
:::

h = 2r: yükseklik, çapa eşit.

## Hareket
Konum s, hız s′, ivme s″. s(t) = t³ − 9t² + 24t: hız 3(t − 2)(t − 4). 2. ve 4. saniyede durup yön değiştirir. İlk 4 saniyede **yer değiştirme** s(4) − s(0) = 16; **alınan yol** 20 + 4 = 24. Yön değişimini görmeyen ikisini eşit sanır.

## İki kez türev
f″ > 0 çukur (kâse), f″ < 0 tümsek. f′ = 0 olan yerde f″ negatifse tepe. Haberdeki “artış hızı yavaşladı” sözü: f hâlâ artıyor, f″ negatif.

## Kestirme yol
Kıyıdan 3 km açıkta bir ada, kıyıda 8 km ötede köy. Kürekle 4, yürüyerek 5 km/sa. Kıyıya x noktasında çık: T(x) = {√(x² + 9)//4} + {8 − x//5}. T′ = 0 → x = 4. Okul bahçesinde canlandır: kum havuzunda yavaş, betonda hızlı. Hesapladığın geçiş noktasını iki komşu noktayla süre tutarak karşılaştır. Fark kronometrenin hatasından büyük mü?
