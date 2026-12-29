## Aynı yüksekliğe iki kez
Dönme dolapta yerden 18 m’ye kaç kez ulaşırsın? Bir turda **iki**: çıkarken ve inerken. sin x = {1/2} denkleminin [0°, 360°)’de iki çözümü olmasının nedeni bu.

!fn 0 2*pi -1 1 pi/2 0.5 sin(x) ~0.5 pi/6,0.5 5*pi/6,0.5 | Yatay doğru, dalgayı iki yerde kesiyor

## Yol haritası
1. sin, cos ya da tan’ı yalnız bırak.
2. |a| > 1 mi? sin ve cos için çözüm yok.
3. Referans açıyı bul (**pozitif** değerle).
4. İşarete göre bölgeleri seç, açıları yaz.

::: 2 cos x + √3 = 0
? [0°, 360°)
cos x = −{√3//2}, referans 30°
Kosinüs 2. ve 3. bölgede negatif
= 150° ve 210°
:::

Hesap makinesi 150 der ve susar. Öteki çözümü **sen** eklersin.

## Bütün çözümler
| Denklem | Genel çözüm |
| cos x = cos α | x = ±α + 2kπ |
| sin x = sin α | x = α + 2kπ, x = π − α + 2kπ |
| tan x = tan α | x = α + kπ |

tan için tek satır, çünkü periyodu π. k tam sayı; k’yi yazmayan sonsuz çözümden birini vermiş olur.

## Katlı açı: aralığı da katla
::: sin 2x = {1/2}
? [0°, 360°)
2x için aralık [0°, 720°)
2x = 30, 150, 390, 510
= x = 15°, 75°, 195°, 255°
:::

Önce ikiye bölüp aralığı unutanlar yalnız 15 ve 75’i bulur. İki kat hızlı dalga, iki kat fazla kesişir: dört.

## Çarpanlara ayır, bölme
::: 2 sin x cos x = cos x
? [0°, 360°)
cos x (2 sin x − 1) = 0
cos x = 0: 90°, 270°
sin x = {1/2}: 30°, 150°
= Dört çözüm
:::

cos x’e **bölseydin** ilk ikisi kaybolurdu. Sıfır olabilecek bir şeye bölünmez.

## Karesel kılık
2 sin²x + 3 cos x = 0 → 2(1 − cos²x) + 3 cos x = 0. t = cos x: 2t² − 3t − 2 = 0 → (2t + 1)(t − 2) = 0. t = 2 olamaz, t = −{1/2} → 120°, 240°. Özdeşlik, iki farklı fonksiyonu tek harfe indirdi.

## Bağlamda
::: Liman
? Derinlik h(t) = 8 + 3 sin({π//6}t), t saat. Gemi 9,5 m istiyor.
sin({π//6}t) ≥ {1/2}
{π//6} ≤ {π//6}t ≤ {5π//6}
= 1. ile 5. saatler arası (12 saatte bir yinelenir)
:::

## Kesişim avı
sin x = cos x: tan x = 1 → 45°, 225°. Grafikle doğrula. Peki sin x = x (radyan)? Yalnız x = 0; sin x = {x/10}? Doğruyu çiz, **7** kesişim say. Cebirle çözülmeyen denklemi grafik çözer. sin x = {x/20} için kaç kesişim beklersin? Tahmin et, bir grafik programıyla say, kuralı bulmaya çalış.
