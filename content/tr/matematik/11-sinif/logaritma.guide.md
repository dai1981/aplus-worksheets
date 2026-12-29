## Eksik üssün adı
2^▢ = 32. Kutudaki sayıya log₂ 32 diyoruz: 5. Logaritma bir işlem korkusu değil, bir **soru**: “2’nin kaçıncı kuvveti 32?”

| Üstel | Logaritmik |
| 10³ = 1.000 | log 1.000 = 3 |
| 5⁰ = 1 | log₅ 1 = 0 |
| 3⁻² = {1/9} | log₃ {1/9} = −2 |
| 9^(1/2) = 3 | log₉ 3 = {1/2} |

Sonuç negatif olabilir, **içi** olamaz. log₂(−8)? 2’nin hiçbir kuvveti negatif değil.

log 7’yi hesaplayamıyorsun ama kestirebilirsin: 1 ile 10 arasında, demek 0 ile 1 arasında (≈ 0,845). log 7.000 ≈ 3,845.

## Çarpmayı toplamaya çevirmek
logₐ(xy) = logₐ x + logₐ y. Neden? x = a^m, y = a^n → xy = a^(m + n). Üs kuralının logaritma kılığı.

- logₐ({x/y}) = logₐ x − logₐ y
- logₐ(x^n) = n × logₐ x

1600’lerde gökbilimciler büyük çarpmaları logaritma cetveliyle toplamaya çevirip ömürlerini uzattılar, derlerdi.

::: Sadeleştir
? log₆ 9 + log₆ 4
log₆ 36
= 2
:::

::: Aç
? log₂({8√x//y³})
3 + {1/2}log₂ x − 3 log₂ y
= bu hâliyle bırak
:::

## Olmayan kurallar
| Yazılan | Çürüten örnek |
| log(x + y) = log x + log y | x = y = 10: log 20 ≈ 1,3; toplam 2 |
| {log x//log y} = log x − log y | log 100 ÷ log 10 = 2; fark 1 |
| (log x)² = 2 log x | x = 1.000: 9 ve 6 |

## Taban değiştirme
logₐ x = {log_b x//log_b a}. Makinede log₂ 10 tuşu yoksa: 1 ÷ 0,301 ≈ 3,32. Yan ürünler:

- logₐ b × log_b a = 1
- log₂ 3 × log₃ 4 × log₄ 8 = log₂ 8 = 3: zincir

::: log 2 = 0,30 ve log 3 = 0,48
? log 72 ve log 5?
72 = 2³ × 3² → 0,90 + 0,96 = 1,86
5 = 10 ÷ 2 → 1 − 0,30
= 1,86 ve 0,70
:::

## Doğal logaritma
Tabanı e olan logaritma **ln**. ln e = 1, ln 1 = 0, e^(ln 5) = 5. Üstel ile logaritma birbirini siler: a^(logₐ x) = x.

## Basamak sayısı
2¹⁰⁰ kaç basamak? 100 × 0,30103 = 30,1 → 10³⁰ ile 10³¹ arasında: **31** basamak.

## Ölçekler dünyası
Deprem büyüklüğü, desibel, pH logaritmiktir: 1 birim, 10 katlık bir değişim. Büyüklüğü 5 ve 7 olan iki depremin dalga genliği **100** kat, açığa çıkan enerjisi yaklaşık 1.000 kat farklıdır. Mutfaktan üç sıvının pH’ını (limon suyu ≈ 2, su 7, sabunlu su ≈ 10) araştır; hidrojen iyonu derişimlerinin birbirine oranını yaz. “pH 2 iki kat, pH 4’ten asit” diyen birine nasıl cevap verirsin?
