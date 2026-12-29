## Tanıdık aile büyüyor
Doğrusal fonksiyonun (1. derece) ve karesel fonksiyonun (2. derece) bir üst sınıfı var: P(x) = aₙx^n + … + a₁x + a₀, üsler **doğal sayı**.

| İfade | Polinom mu? |
| 4x³ − √2x + 7 | evet (katsayı köklü olabilir) |
| 3√x + 1 | hayır, üs {1/2} |
| {5/x} + x | hayır, üs −1 |
| 9 | evet, derece 0 |

Katsayı istediği gerçek sayı olur; kural yalnız **üslerde**.

## İki hızlı ölçüm
- P(0): sabit terim (x’li her şey silinir)
- P(1): katsayılar toplamı (x’in kuvvetleri 1 olur)

::: Açmadan
? P(x) = (2x² − 3x + 2)⁵, katsayılar toplamı ve sabit terim?
P(1) = 1⁵
P(0) = 2⁵
= 1 ve 32
:::

P(x + 2)’nin katsayılar toplamı P(1) değil, **P(3)**. Önce x = 1 koy, sonra parantezi hesapla.

Çift dereceli terimlerin katsayıları toplamı: {P(1) + P(−1)//2}.

## Grafikler neler anlatır?
!fn -3 3 -6 6 1 2 x^3-3*x ~x^4-4*x^2+1 | x³ − 3x ve kesikli x⁴ − 4x² + 1

- Tek derece: uçlar **ters** yönlere gider → en az bir gerçek sıfır.
- Çift derece: uçlar **aynı** yöne gider → sıfırı olmayabilir.
- Derece n ise en çok n sıfır, en çok n − 1 dönüş.

Uzaktan bakınca yalnız baş terim konuşur: x = 100’de x³ = 1.000.000, 3x = 300.

Hem çift hem tek üs taşıyan x³ + x² ne çift ne tek fonksiyondur. x⁴ − 4x² + 1 çift, x³ − 3x tek.

## Derece hesabı
der(P × Q) = der P + der Q. Toplamda dikkat: (x³ + 2x) + (−x³ + 5) = 2x + 5; dereceler 3 iken toplamınki **1**. Baş terimler sadeleşebilir.

der P(x²) = 2 × der P; der P(P(x)) = (der P)².

## Çarpmayı düzenli yap
!mul x^2 -2x 5 / 2x 3 / 2x^3 -4x^2 10x 3x^2 -6x 15 | (2x + 3)(x² − 2x + 5) = 2x³ − x² + 4x + 15

Kontrol: x = 1 için 5 × 4 = 20 ve 2 − 1 + 4 + 15 = 20.

## Eşit polinomlar
a(x − 1) + b(x + 2) = 5x + 4 her x için doğruysa katsayılar eşit: a + b = 5, −a + 2b = 4 → b = 3, a = 2. Kestirme: x = 1 koy, 3b = 9.

## Kutunun hacmi
A4 kâğıdın köşelerinden kenarı x olan kareler kesip kutu yap: V(x) = x(21 − 2x)(29,7 − 2x). Bu üçüncü derece polinomun tanım kümesi 0 < x < 10,5. x = 2, 4, 6 için hesapla, aralarda en büyüğünü ara. Grafiğin 10,5’ten sonraki kısmı neden kutu değildir? Bulduğun en iyi kutuyu gerçekten yap ve pirinçle ölç.
