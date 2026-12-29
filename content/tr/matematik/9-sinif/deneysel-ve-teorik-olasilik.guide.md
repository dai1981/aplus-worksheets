## Buffon’un parası, senin paran
On sekizinci yüzyılda Buffon bir parayı 4.040 kez atıp 2.048 tura saymış: 0,5069. Sen 10 kez atsan 0,7 çıkabilir. Fark, deneyin **uzunluğunda**.

| Atış | Tura | Oran |
| 10 | 7 | 0,7 |
| 100 | 56 | 0,56 |
| 1.000 | 512 | 0,512 |
| 4.040 | 2.048 | 0,507 |

Deney uzadıkça deneysel olasılık teorik değere yaklaşır. Buna **büyük sayılar yasası** denir. “Tura gelecek sıradaydı” demez; yalnız oranın sakinleştiğini söyler.

## Tümevarımın gücü ve sınırı
Gözlemlerden genel sonuca varmak **tümevarımsal** akıl yürütme. 1.000 kez güneş doğdu, yarın da doğar. Kuvvetli ama kesinlik değil. Teorik olasılık ise varsayımdan (çıktılar eşit) hesapla gelir.

## İki zarlı bir oyun
Toplamlar 2’den 12’ye 11 tane. Her biri {1/11} mi? 36 sıralı çift say:

| Toplam | 2 | 3 | 4 | 5 | 6 | 7 |
| Yol | 1 | 2 | 3 | 4 | 5 | **6** |

8’den 12’ye 5, 4, 3, 2, 1. P(7) = {6/36} = {1/6}. (2, 5) ile (5, 2) farklı çıktılar; zarların biri kırmızı biri mavi olsaydı bundan kuşkun olmazdı.

::: En az biri
? İki zarda en az bir 6 gelme?
Hiç 6 yok: 5 × 5 = 25
1 − {25/36}
= {11/36}
:::

{1/6} + {1/6} = {12/36} fazladır: (6, 6) iki kez sayıldı.

## Üç para
8 çıktı: YYY, YYT, YTY, TYY, YTT, TYT, TTY, TTT. Tam iki yazı: {3/8}. “0, 1, 2, 3 yazı: dört durum, {1/4}” diyen, eşit olmayan durumları eşit sanmıştır.

## Deney yapmak şart olanlar
Raptiye, şişe kapağı, bir oyuncunun serbest atışı, bir ilacın etkisi… Simetri yoksa teori susar, deney konuşur.

::: Kestirim
? Bir şişe kapağı 400 atışta 148 kez ağzı yukarı düştü. 1.000 atışta kaç kez beklersin?
{148/400} = 0,37
= yaklaşık 370
:::

## Balık sayma
Gölden 50 balık yakala, işaretle, bırak. Bir hafta sonra 80 yakala, 4’ü işaretli. {4/80} = {50/N} → N ≈ 1.000. Deneysel olasılıkla görünmeyeni saymak! Varsayım: işaretliler göle iyice karıştı.

## Monte Carlo ile π
Bir karenin içine çeyrek daire çiz. Kareye rastgele nokta at (bilgisayarda iki rastgele sayı üret, x² + y² ≤ 1 mi bak). Çeyreğe düşenlerin oranı {π//4}’e yaklaşır. 50, 500 ve 5.000 nokta için π tahminini yaz. Nokta sayısı 10 katına çıkınca bir basamak daha doğru çıktı mı?
