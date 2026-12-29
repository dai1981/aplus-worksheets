## Test pozitif, hasta mısın?
Hastalık 1.000 kişide 10’unda var. Test hastaların %90’ını yakalıyor, sağlıklıların %5’ine yanlışlıkla “pozitif” diyor. Pozitif çıktın. Hasta olma olasılığın %90 mı?

1.000 kişiyi düşün:

| | Pozitif | Negatif | Toplam |
| Hasta | 9 | 1 | 10 |
| Sağlıklı | 49,5 | 940,5 | 990 |
| Toplam | 58,5 | 941,5 | 1.000 |

9 ÷ 58,5 ≈ **%15**. Şaşırtıcı ama doğru. Hastalık nadir olduğu için yanlış alarmların kaynağı (sağlıklılar) çok kalabalık.

## Ağaç: ileri git, topla

!ptree A:0.6 B:0.4 ; K:0.05 S:0.95 ; K:0.1 S:0.9 | K: kusurlu, S: sağlam. Dal boyunca çarp, K’leri topla.

**Toplam olasılık:** P(K) = P(A) × P(K | A) + P(B) × P(K | B)

::: Kusurlu ürün
? A makinesi üretimin %60’ı, kusur %5. B %40, kusur %10.
0,6 × 0,05 + 0,4 × 0,1
= 0,07
:::

%5 ile %10’un ortalaması 7,5 değil: makineler eşit üretmiyor, **ağırlıklı** ortalama.

## Bayes: geri dön
Kusurluyu gördün; A’dan mı geldi? P(A | K) = {0,03//0,07} = {3/7} ≈ %43. Pay, ilgilendiğin **tek dal**; payda, K’ye giden **bütün dallar**.

A daha az kusur yapar ama çok ürettiği için kusurluların azımsanmayacak kısmı ondan.

## Önce ve sonra
| | Önce | Kusurlu görünce |
| A | 0,60 | 0,43 |
| B | 0,40 | 0,57 |

Kanıt inancı **güncelledi**. İkinci bir kusurlu daha (aynı makineden) görürsen 0,43 ve 0,57 yeni başlangıç olur: A: 0,43 × 0,05, B: 0,57 × 0,10 → A yaklaşık 0,27. Zihin her kanıtla biraz daha kayar.

## Yön karıştırma, büyük hata
P(pozitif | hasta) = 0,90, P(hasta | pozitif) = 0,15. Mahkemede “Masum birinde bu iz binde bir görülür” cümlesi, “masum olma olasılığı binde bir” **demek değildir**. Bu karışıklığa savcı yanılgısı denir.

::: İstenmeyen posta
? E-postaların %40’ı istenmeyen. “Bedava” sözcüğü istenmeyenlerin %30’unda, ötekilerin %2’sinde. “Bedava” içeren e-posta?
0,4 × 0,3 = 0,12
0,6 × 0,02 = 0,012
{0,12//0,132}
= yaklaşık %91 istenmeyen
:::

Filtreler yüzlerce sözcükle aynı hesabı yapar.

## İkinci test
%15 çıkan kişiye bağımsız ikinci test: önce 0,154. Pozitifse 0,1386 ÷ (0,1386 + 0,0423) ≈ %77. Doktorların “bir test daha” demesinin matematiği.

## Bin kart deneyi
100 kart hazırla: 5’i “hasta” (arkasında gizli). Hastalara 9/10, sağlıklılara 1/10 olasılıkla pozitif damgası vurmak için 10 yüzlü zar at. Pozitifleri topla: kaçı gerçekten hasta? Hastalığın sıklığını 5’ten 30’a çıkarıp yinele. Tarama testlerinin neden önce **riskli** gruplara yapıldığını sonuçlarla açıkla.
