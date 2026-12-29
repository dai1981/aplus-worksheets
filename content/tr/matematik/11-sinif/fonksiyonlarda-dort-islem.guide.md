## İki eğriyi üst üste koymak
Bir kafede sabit gider s(x) = 400, malzeme m(x) = 25x. Toplam gider (s + m)(x) = 25x + 400. Her x’te iki yüksekliği **topla**: yeni bir grafik. Gelir r(x) = 60x − 0,5x² ise kâr (r − s − m)(x) = −0,5x² + 35x − 400.

Çıkarırken paranteze dikkat: r(x) − (25x + 400) = … − 25x **− 400**. Kârı 800 TL şişiren hata, bu tek işarettir.

## Dört işlem
f(x) = x² − 4, g(x) = x − 2

| İşlem | Kural | Tanım |
| f + g | x² + x − 6 | ℝ |
| f − g | x² − x − 2 | ℝ |
| f × g | (x² − 4)(x − 2) | ℝ |
| {f/g} | x + 2 | ℝ’den **2 çıkar** |

Bölüm x + 2’ye sadeleşti ama 2’de delik kaldı. Çünkü önce f(2) ve g(2) hesaplanır: 0 ÷ 0.

!fn -3 5 -1 7 1 1 x+2 o,2,4 | {f/g}: doğru gibi ama (2, 4) noktası boş

## Tanım kümesi: ortak bölge
İki fonksiyonun da **konuşabildiği** yer. f(x) = √(x + 3), g(x) = √(5 − x): [−3, ∞) ∩ (−∞, 5] = [−3, 5]. Bölmede ayrıca payda ≠ 0: {f/g} için [−3, 5).

::: Değerden değere
? f(3) = −2, g(3) = 5. (2f − 3g)(3) ve (f × g)(3)?
−4 − 15
= −19 ve −10
:::

Kural bilmeden de olur. İşlemler **noktada** yapılır.

## Grafik okurken
f + g’nin sıfırı, f ile g’nin sıfırlarının toplamı değildir; f(x) = −g(x) olan yerdir. f − g’nin sıfırları ise iki grafiğin **kesişim noktaları**. f − g > 0: f’nin üstte olduğu bölge.

f × g’nin sıfırları: f’nin sıfırları **ve** g’nin sıfırları. Bu ise doğru.

## Çift, tek ve işlemler
| | + | × |
| çift, çift | çift | çift |
| tek, tek | tek | **çift** |
| çift, tek | genelde ne o ne bu | tek |

x (tek) × sin x (tek) = x sin x, çift. İspatı bir satır: f(−x)g(−x) = (−f(x))(−g(x)) = f(x)g(x).

Artan + artan = artan. Artan × artan için güvence yok: x × x = x², negatiflerde azalıyor.

## Her fonksiyon ikiye ayrılır
f(x) = {f(x) + f(−x)//2} + {f(x) − f(−x)//2}: çift parça + tek parça. x² + 3x için zaten görünüyor; 2^x için dene.

## Dalgaların toplamı
sin x + sin 1,1x: kulağın “vuu–vuu” diye duyduğu **vuruş**. Gitar akort eden, iki dalganın farkını dinler; vuruş yavaşladıkça teller uyuşur. Bir grafik programında sin x + {1/3}sin 3x + {1/5}sin 5x çiz. Terim ekledikçe eğri hangi şekle benziyor? Kaç terimde köşeler yeterince keskin göründü?
