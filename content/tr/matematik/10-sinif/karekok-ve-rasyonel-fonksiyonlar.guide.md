## Çift salıncak, tek fikir
İki yeni referans: √x ve {1/x}. İkisinin de “her x olmaz” diye bir huyu var. Kaydırma ve germe kuralları ise doğrusal, mutlak değer ve karesel fonksiyondakiyle aynı.

## √x: yavaşlayan büyüme
!fn -1 10 -1 5 1 1 sqrt(x)@0:10 sqrt(x-2)+1@2:10 0,0 2,1 | √x ve √(x − 2) + 1; başlangıç noktaları (0, 0) ve (2, 1)

1’den 4’e gelmek √’yi 1 artırır; bir 1 daha için 9’a, sonra 16’ya gitmen gerek. Hep artan ama giderek tembel.

| Fonksiyon | Başlangıç | Tanım | Görüntü |
| √(x − 2) + 1 | (2, 1) | [2, ∞) | [1, ∞) |
| √(3 − x) | (3, 0) | (−∞, 3] | [0, ∞) |
| −√x + 4 | (0, 4) | [0, ∞) | (−∞, 4] |

İçteki eksi **sağ–sol**, dıştaki eksi **yukarı–aşağı** çevirir.

::: Sarkaç
? Periyodu saniye olarak yaklaşık T = 2√L (L metre). T = 3 için L?
√L = 1,5
= 2,25 m
:::

Dört kat uzun sarkaç iki kat yavaş sallanır.

## {1/x}: hiç dokunmadan yaklaşmak
!fn -5 5 -5 5 1 1 1/x@-5:-0.2 1/x@0.2:5 | İki kol, x = 0 ve y = 0’a yaklaşıyor

x küçülüp 0’a yaklaşınca {1/x} patlar: 0,01 → 100. x büyüyünce söner: 1.000 → 0,001. Yaklaşıp varamadığı doğrulara **asimptot** denir.

“Azalan fonksiyon” demek için dikkat: her kolda ayrı ayrı azalır. Ama −1 < 1 iken f(−1) = −1 < f(1) = 1. Bütününde azalan değil!

## Bölerek görmek
::: {2x + 1//x − 3}
? Asimptotlar?
2x + 1 = 2(x − 3) + 7
= 2 + {7//x − 3}
= x = 3 ve y = 2
:::

{1/x} grafiği 7 kat gerilmiş, 3 sağa ve 2 yukarı gitmiş. Yatay asimptot 2, baş katsayıların oranı.

Paydayı sıfırlayan sayı **düşey**, x büyüyünce varılan sayı **yatay**. İkisini yer değiştirerek yazmak sık görülür.

## Paylaşılan masraf
Gezi otobüsü 12.000 TL, müze kişi başı 80 TL. Kişi başı ücret f(n) = {12.000//n} + 80. 20 kişi 680, 40 kişi 380, 60 kişi 280. Ne kadar kalabalık olursanız olun 80’in altına inmez: asimptot, hikâyede “taban fiyat”.

## Köklü denklem denetimi
√(x + 6) = x. Karesi: x² − x − 6 = 0 → (x − {1/2})² = {25/4} → 3 ya da −2. Yerine koy: √4 = −2 **yanlış**. Yalnız 3. Kare almak, sahte çözüm üretebilir.

## Işık ölçer
Karanlık odada telefonun ışık ölçer uygulamasıyla bir lambaya 0,5 m, 1 m, 1,5 m, 2 m uzaktan ölç. Işık {1//x²}’ye mi, {1/x}’e mi daha çok benziyor? Tablo yap, x² × ışık çarpımının sabit kalıp kalmadığına bak. Yatay asimptotun 0 olmamasının (odadaki başka ışıklar) nedenini açıkla.
