## Denemeden bilmek
Geçen yıl raptiye attık, saydık. Zar için atmaya gerek yok: altı yüz, hepsi aynı büyüklükte, birinin üstünlüğü yok. 5 gelme olasılığı {1/6}. Buna **teorik olasılık** denir.

**P(olay) = istenen çıktı sayısı ÷ bütün çıktıların sayısı**

Koşul: çıktılar **eşit olasılıklı** olmalı. “Yarın ya yağar ya yağmaz, öyleyse {1/2}” yanlış; iki çıktı var ama eşit değiller.

## Örnek uzay
Bütün olası çıktıların listesi. Zarda &#123;1, 2, 3, 4, 5, 6&#125;. Bir torbada 3 kırmızı, 5 mavi varsa 8 top var; “kırmızı, mavi” deyip 2 çıktı sayma.

!bag 3r 5b | Kırmızı {3/8}, mavi {5/8}

::: Harfler
? MATEMATİK sözcüğünden rastgele bir harf. M olma olasılığı?
9 harf, 2 tane M
= {2/9}
:::

## Tümleyen: geri kalan her şey
Bir olay ya olur ya olmaz. İkisi birlikte 1 eder. **P(A′) = 1 − P(A)**

::: Katı olmayanlar
? 1’den 50’ye kadar numaralı kartlardan çekilen kartın 7’nin katı **olmama** olasılığı?
7’nin katları: 7, 14, 21, 28, 35, 42, 49 → 7 tane
1 − {7/50}
= {43/50}
:::

43 kartı tek tek saymak yerine 7 saydık. “En az”, “olmasın”, “dışında” sözleri tümleyeni çağırır.

6 gelmenin tümleyeni “1 gelmek” değil, “6 **dışında** bir şey gelmek”tir.

## Teorik ile deneysel
60 atışta 6 gelmesini 10 kez bekleriz. 7 ya da 14 gelirse zar bozuk mu? Hayır. Beklenen, söz verilen değildir. 6.000 atışta 1.000’e çok daha yakın bir oran görürüz.

## Adil oyun
İki kişi: 1–4 gelirse A, 5–6 gelirse B kazanır. P(A) = {2/3}, P(B) = {1/3}. Adil değil. Puanla düzeltebilirsin: A kazanınca 1, B kazanınca 2 puan alsın.

::: Kaç top eklemeli?
? 4 sarı, 8 yeşil top. Sarı olasılığı {1/2} olsun diye kaç sarı eklenmeli?
Sarı sayısı yeşile eşit olmalı: 8
8 − 4
= 4
:::

## Olasılık bire yakınsa
P = 0,98 kesin değildir. 100 paraşütten 2’si açılmıyorsa kimse atlamaz. Olasılığın büyük görünmesi yetmez; sonucun ne kadar ağır olduğu da önemli.

## Çark tasarımcısı
12 eş dilimli bir çark çiz. Şartlar: P(kırmızı) = {1/3}, P(mavi) = 2 × P(sarı), P(yeşil) = 0. Kaçar dilim boyarsın? Bir tek çözüm mü var? Çarkı yapıp 60 kez çevir, sonuçları teorik olanla karşılaştır.
