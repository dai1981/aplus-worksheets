## Köprünün ortası sökük
f(x) = {x² − 4//x − 2} fonksiyonuna 2’yi soramazsın. Ama 2’nin dibine kadar gidebilirsin:

| x | 1,9 | 1,99 | 2,01 | 2,1 |
| f(x) | 3,9 | 3,99 | 4,01 | 4,1 |

İki yandan da 4’e gidiyor. **lim (x→2) f(x) = 4.** f(2) yok, limit var. Limit “orada ne var?” değil, “oraya **giderken** nereye varıyorum?” sorusudur.

!fn -1 5 0 7 1 1 x+2 o,2,4 | 2’de boş nokta, ama yol 4’e çıkıyor

## Soldan, sağdan
!pic tr_limit | İki yandan yaklaşma

Otopark: ilk saate kadar 50 TL, 1 saati geçince 80 TL. 1’e soldan yaklaşınca 50, sağdan 80. Sol ≠ sağ → **limit yok**. Fonksiyonun f(1) = 50 olması bunu değiştirmez.

::: Parçalı
? x < 3 için x + 1, x ≥ 3 için 2x − k. x→3’te limit olması için k?
Sol 4, sağ 6 − k
= k = 2
:::

## Ne zaman yerine koyabilirim?
Polinomda, paydası sıfır olmayan rasyonelde, kök içi pozitif kökte: doğrudan. lim (x→−1) (x³ + 5) = 4. Limit toplama, çarpma ve (payda limiti 0 değilse) bölmeyle uyumludur.

## Üç farklı “olmaz”
| Yerine koyunca | Anlamı |
| {0/5} | 0, sorun yok |
| {5/0} | sınırsız büyür, düşey asimptot |
| {0/0} | belirsiz, daha çalış |

{1//(x − 2)²}: iki yandan +∞. {1//x − 2}: soldan −∞, sağdan +∞. ∞ bir sayı değil, davranışın adı.

## Sonsuzda
::: Uzaktaki yarış
? lim (x→∞) {3x² + 5x//2x² − 7}
En büyük kuvvete böl: {3 + 5/x//2 − 7/x²}
= {3/2}
:::

- Pay derecesi küçük → 0
- Eşit → baş katsayıların oranı
- Pay büyük → sınırsız

Hesabı x = 1.000 koyarak sına: 1,5025.

## Sıkça duyulan yanlış
“Limit, fonksiyonun hiç ulaşamadığı sayıdır.” Hayır: f(x) = 5 için her yerde limit 5 ve hep ulaşılıyor. “Yaklaşır” sözcüğü ulaşmayı yasaklamaz.

## Zoom oyunu
Bir grafik programında {x² − 9//x − 3}, {|x|//x} ve {1//x²} çiz. Sırayla 3, 0 ve 0’a yakınlaş. Her biri için sağ–sol tablosu yap ve üç farklı “hikâye” yaz. Programın 3’teki deliği neden göstermediğini açıkla; bir araca ne zaman güvenmemen gerektiğine iki örnek ver.
