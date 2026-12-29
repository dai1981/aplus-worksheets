## Yeni bilgi, küçülen dünya
Zar atıldı, görmedin. 6 olma olasılığı {1/6}. Arkadaşın “çift geldi” dedi. Artık dünya &#123;2, 4, 6&#125;: {1/3}. Zar değişmedi, **bildiğin** değişti.

P(A | B) = {P(A ∩ B)//P(B)}. Çizginin sağı, artık kesin olandır.

## Tablodan okumak
| | Servis | Yürüyerek | Toplam |
| Geç kaldı | 12 | 8 | 20 |
| Vaktinde | 48 | 132 | 180 |
| Toplam | 60 | 140 | 200 |

- P(geç | servis) = {12/60} = 0,20
- P(servis | geç) = {12/20} = 0,60

“Geç kalanların %60’ı servisçi” ile “servisçilerin %60’ı geç kalıyor” gece ile gündüz kadar farklı. Haberler bu ikisini sık karıştırır.

## Çarpım kuralı
P(A ∩ B) = P(B) × P(A | B). Torbada 5 kırmızı, 3 mavi; geri koymadan iki çekiliş:

::: İkisi de kırmızı
? {5/8} × {4/7}
= {20/56} = {5/14}
:::

::: Farklı renk
? KM ya da MK
{5/8} × {3/7} + {3/8} × {5/7}
= {30/56} = {15/28}
:::

Geri koysaydın ikinci payda yine 8 olurdu. “Geri koymadan” sözü, dünyanın küçüldüğünü bildirir.

## Bağımsız mı?
A ile B **bağımsız** ise B’yi öğrenmek A’yı değiştirmez: P(A | B) = P(A), yani P(A ∩ B) = P(A) × P(B).

Yukarıdaki tabloda P(geç) = 0,10; P(geç | servis) = 0,20. Bağımsız değil: servis, geç kalmayı iki katına çıkarmış.

Ayrık ile bağımsız aynı şey değildir. Ayrık olaylar birbirini **yasaklar**; biri olduysa öteki kesin olmaz. Bundan büyük bağımlılık yok!

## İki çocuk
Bir ailede iki çocuk var. “En az biri kız” bilgisiyle ikisinin de kız olması: KK, KE, EK → {1/3}. “**Büyüğü** kız” bilgisiyle: KK, KE → {1/2}. Bilginin nasıl verildiği sonucu değiştirir.

## Kumarbaz yanılgısı
Rulette 6 kez kırmızı geldi. Yedinci siyah olmaya “borçlu” mu? Bağımsız denemelerde geçmiş, geleceği değiştirmez. 7 kırmızının **baştan** olasılığı küçüktür; 6’sı olmuşken yedincininki değişmez.

::: Yedekli sistem
? İki pompa bağımsız, her biri 0,1 olasılıkla arızalı. İkisi birden?
0,1 × 0,1
= 0,01
:::

Aynı elektrik hattına bağlılarsa bağımsızlık biter; 0,01’e güvenme.

## Üç kapı
Üç bardaktan birinin altında şeker. Arkadaşın seçer; sen boş olan **başka** bir bardağı açarsın (yerini biliyorsun). Değiştirsin mi? 30 kez değiştirmeden, 30 kez değiştirerek oynayın. Oranlar {1/3} ve {2/3}’e mi yaklaştı? Sunucunun bilgisi olmasaydı sonuç ne olurdu?
