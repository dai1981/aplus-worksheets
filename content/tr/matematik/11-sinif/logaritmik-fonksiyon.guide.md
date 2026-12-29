## Üstelin aynadaki yüzü
y = 2^x grafiğini y = x’e göre yansıt: y = log₂ x. (3, 8) → (8, 3). Her şey yer değiştirir.

!fn -3 8 -3 8 1 1 2^x log(x)/log(2)@0.13:8 ~x 0,1 1,0 | 2^x, log₂ x ve ayna y = x

| | 2^x | log₂ x |
| Tanım | ℝ | (0, ∞) |
| Görüntü | (0, ∞) | ℝ |
| Asimptot | y = 0 | x = 0 |
| Geçtiği nokta | (0, 1) | (1, 0) |

## Çok yavaş bir büyüme
log₂ x’i 1 artırmak için x’i **iki katına** çıkarman gerek. x bir milyon olduğunda log₂ x ≈ 20. Yine de sınırı yok; yeterince beklersen her sayıyı geçer.

0 ile 1 arasında değerler negatif, 0’a yaklaşınca −∞’a dalar.

## Tanım kümesi: içi pozitif
::: f(x) = log₃(x² − 4)
? Tanım kümesi?
x² > 4
= (−∞, −2) ∪ (2, ∞)
:::

::: g(x) = log(5 − x) + log(x + 1)
? Tanım kümesi?
x < 5 ve x > −1
= (−1, 5)
:::

≥ değil **>**. log 0 yok.

log x² ile 2 log x aynı fonksiyon mu? İlki x ≠ 0 için, ikincisi yalnız x > 0 için tanımlı. Doğru eşitlik: log x² = 2 log |x|.

## Taban 1’den küçükse
log_(1/2) x azalandır: log_(1/2) 8 = −3. Eşitsizliklerde yön çevirmenin kaynağı bu. Dönüşüm: log_(1/2) x = −log₂ x, yani x eksenine göre yansıma.

## Kaydırılmış hâller
h(x) = log₂(x − 3) + 1: düşey asimptot x = 3, (4, 1)’den geçer, sıfırı: log₂(x − 3) = −1 → x = 3,5.

log₂(8x) = 3 + log₂ x: yatayda sıkıştırmak, yukarı kaydırmakla **aynı**! Üstel ve logaritmaya özgü bir sihir.

::: Tersini bul
? f(x) = 3^(x + 1) − 2
y + 2 = 3^(x + 1)
x = log₃(y + 2) − 1
= f⁻¹(x) = log₃(x + 2) − 1, x > −2
:::

f’nin görüntüsü (−2, ∞); tersinin tanım kümesi tam da o.

## Grafikle karşılaştır
√x ile log₂ x yarışı: x = 4 → 2 ve 2. x = 8 → 2,83 ve 3: log önde. x = 16 → 4 ve 4. Sonra √x bir daha geçilmez. Üç aile, sonsuza giden yolda sıralanır: log < kök < üstel.

## Kulak deneyi
Bir ses uygulamasında aynı notanın şiddetini iki kat, dört kat, sekiz kat yap. Artışlar sana eşit adımlar gibi mi geldi? Duyularımız kabaca logaritmiktir. 60 dB konuşma ile 90 dB gürültü arasında enerji kaç kat? Mutfaktaki üç sesi ölç, en gürültülünün enerjisinin en sessize oranını hesapla.
