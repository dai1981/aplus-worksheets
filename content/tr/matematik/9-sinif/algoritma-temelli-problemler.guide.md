## Yirmi üç yüzyıllık bir program
Öklid, iki sayının en büyük ortak ölçüsünü bulmak için bir **tarif** yazdı. Bugün telefonundaki güvenlik yazılımları hâlâ onu çalıştırıyor.

```
OKU a, b
b ≠ 0 İKEN TEKRARLA
    r ← a’nın b’ye bölümünden kalan
    a ← b
    b ← r
YAZ a
```

| Tur | a | b | r |
| 1 | 48 | 18 | 12 |
| 2 | 18 | 12 | 6 |
| 3 | 12 | 6 | 0 |
| son | **6** | 0 | |

İzleme tablosu, ekranda görünmeyeni görünür kılar.

## Üç yapı taşı
- **Sıra:** adımlar peş peşe
- **Koşul:** EĞER … İSE … DEĞİLSE
- **Döngü:** belli sayıda ya da bir koşul sürdükçe

Bütün programlar bu üçünün birleşimi.

## “=” ile “←”
s ← s + 5, “s’nin yeni değeri, eskisinin 5 fazlası”. Matematikte s = s + 5 çözümsüz bir denklem; programda çok doğal. Ok, bir **iş emri**dir.

::: Değiş tokuş
? a = 3, b = 8. a ← b, b ← a. Sonra?
a: 8
b, yeni a’yı alır: 8
= İkisi de 8! Takas için geçici bir kutu gerekir.
:::

## Bir eksik, bir fazla
```
t ← 0
i ← 1
i < 5 İKEN TEKRARLA
    t ← t + i
    i ← i + 1
YAZ t
```

1 + 2 + 3 + 4 = 10. 5 toplanmadı, çünkü i = 5 olunca koşul bozuldu. ≤ yazılsaydı 15. Programcıların en ünlü hatası budur; sınır değerleri **ayrıca** dene.

## Bitmeyen döngü
i ← i + 1 satırı unutulursa i hep 1 kalır, program sonsuza kadar döner. Her döngüde sor: koşulu bozacak bir şey oluyor mu?

## Düğümler ve yollar
Haritadaki kavşaklara nokta, yollara çizgi de: bir **çizge**. Kargocu her sokaktan tam bir kez geçebilir mi? En kısa yol hangisi? Algoritmalar burada parlar.

::: Açgözlü yol
? A–B 4, A–C 2, C–B 1, B–D 5, C–D 8 km. A’dan D’ye en kısa?
A–C–B–D: 2 + 1 + 5 = 8
A–B–D: 9, A–C–D: 10
= 8 km
:::

Yolun kenar sayısı en az olan değil, **toplamı** en az olan kısadır.

## Aynı iş, farklı emek
1’den 1.000’e toplamak: döngüyle 1.000 adım, 1.000 × 1.001 ÷ 2 ile 3 işlem. Sonuç aynı: 500.500. İyi algoritma yalnız doğru değil, tutumlu da olur.

## Kart sıralama yarışı
On sayı kartını karıştır. Yöntem 1: her turda en küçüğü bul, başa koy. Yöntem 2: komşuları karşılaştır, yanlışsa değiştir. Kaç karşılaştırma yaptığını say. Kartlar neredeyse sıralıyken hangisi kazanıyor? Yöntemini sözde kod olarak yaz ve başkasına uygulat.
