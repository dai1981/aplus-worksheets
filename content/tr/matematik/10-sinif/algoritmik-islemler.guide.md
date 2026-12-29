## Bilgisayara saydırmak
Kafanda C(5, 2) = 10 dersin. Bilgisayar tek tek yazar:

```
s ← 0
i ← 1’den 5’e KADAR
    j ← i + 1’den 5’e KADAR
        s ← s + 1
YAZ s
```

i = 1 iken j: 2, 3, 4, 5 (4 tur). i = 2 iken 3 tur, sonra 2, 1, 0. Toplam 10. **j, i’den sonra başladığı için** (2, 1) hiç yazılmaz: sıra önemsiz.

| Döngü koşulu | Ne sayar? | n = 5 |
| j, 1’den n’e | tekrarlı sıralı | 25 |
| j ≠ i | sıralı | 20 |
| j > i | seçim | 10 |

Üç satır kod farkı, üç ayrı sayma sorusu.

## Faktöriyel üreten döngü
```
f ← 1
i ← 1’den n’e KADAR
    f ← f × i
YAZ f
```

f ← 0 ile başlasan? 0 × her şey = 0. Çarpım biriktirirken başlangıç **1**, toplam biriktirirken **0**: etkisiz elemanlar.

::: İzle
? n = 5 için f’nin aldığı değerler
1, 2, 6, 24, 120
= 120
:::

## Fonksiyonu adımlara çevirmek
f(x) = 2(x − 3)² + 1 için: al x; 3 çıkar; karesini al; 2 ile çarp; 1 ekle. Sırayı bozup önce 2 ile çarpsan 4(x − 3)² olur. Ters fonksiyon da aynı listeyi **sondan** okumaktır.

```
OKU y
EĞER y < 1 İSE
    YAZ "Çözüm yok"
DEĞİLSE
    d ← √((y − 1) ÷ 2)
    YAZ 3 − d, 3 + d
```

y = 9: d = 2 → 1 ve 5. y = 1: iki aynı sayı, 3 ve 3. y = 0: “Çözüm yok”. Programı üç durumla sınadık.

## Koşullu sayma
::: Kaç kez artar?
? i: 1’den 100’e, “i çift VE i 3’ün katı ise s ← s + 1”
6’nın katları: 100 ÷ 6 → 16 tam
= 16
:::

VE yerine VEYA yazılsaydı: 50 + 33 − 16 = 67.

## Emek hesabı
İç içe iki döngü n² tur, üç döngü n³ tur. n = 1.000 için bir milyon ve bir milyar. 8 karakterli şifreyi tek tek denemek 62⁸ ≈ 2,2 × 10¹⁴ deneme. Bir karakter eklemek işi 62’ye **katlar**. Uzun şifre neden iyidir, işte sayısı.

## Hatayı avla
“Toplam hep son sayı çıkıyor.” s ← i yazılmış, s ← s + i olmalıydı. “Bir eksik sayıyor.” j ≤ 5 yerine j < 5. Hata tarifinden satırı bulmak, dedektiflik.

## Turnuva takvimi
6 takımlı bir turnuvada herkes herkesle bir kez oynayacak. Maçları yazdıran döngüyü sözde kodla yaz, 15 maç çıktığını denetle. Sonra bir kural ekle: aynı takım art arda iki maç oynamasın. Elle bir sıra bulabildin mi? Bu kuralı koda yazmak neden saymaktan zor?
