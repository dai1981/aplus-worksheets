## Oyun puanı hesaplayan program
Bir oyunda her altın 3 puan, bölüm bitince 20 puan daha. Program şöyle:

```
OKU altın
puan ← altın × 3
puan ← puan + 20
YAZ puan
```

Altın sayısı x ise program **3x + 20** üretir. Dört satır kod, bir cebirsel ifadeye sığdı.

← işareti “sağdakini hesapla, soldaki kutuya koy” demek. Eşittir değil: puan ← puan + 20 satırı kutudaki sayıyı 20 artırır.

## İzleme tablosu
| Satır | altın = 5 | altın = 12 |
| × 3 | 15 | 36 |
| + 20 | 35 | 56 |

Her satırdan sonra kutuda ne olduğunu yaz. Programın ne yaptığını anlamanın en güvenli yolu bu.

## Sıra değişince ifade değişir
| Adımlar | İfade | x = 4 |
| × 2, sonra + 5 | 2x + 5 | 13 |
| + 5, sonra × 2 | 2(x + 5) | 18 |
| × 2, + 10 | 2x + 10 | 18 |

Son iki satır her x için aynı sonucu verir. Farklı algoritmalar aynı işi yapabilir!

2(x + 5) yerine 2x + 5 yazan, toplama sonrası **bütün** kutunun ikiye katlandığını atlamıştır.

## Tablodan programa
::: Kuralı bul
? Giriş 1, 2, 3, 4 → çıkış 7, 11, 15, 19
Giriş 1 artınca çıkış 4 artıyor: × 4
1 × 4 = 4, çıkış 7: + 3
Sına: 4 × 4 + 3 = 19
= 4x + 3
:::

## Karar veren program
```
OKU yaş
EĞER yaş < 12 İSE
    ücret ← 40
DEĞİLSE
    ücret ← 80
YAZ ücret
```

12 yaşındaki biri kaç lira öder? 12 < 12 doğru değil: 80 TL. Sınır değeri denemeden programı teslim etme.

## Hata ayıklama
“Üç sayının ortalamasını bul” için yazılmış: topla ← a + b + c / 3. 6, 9, 3 için 16 veriyor, oysa 6 olmalı. İşlem önceliği yüzünden yalnız c bölündü. Düzeltme: (a + b + c) / 3.

Hata üç yerde saklanabilir: **sırada**, **sınırda**, **parantezde**.

## Geriye izleme
Çıkış 47, program 4x + 3. Tersten: 47 − 3 = 44, 44 ÷ 4 = 11. Son yapılan ilk çözülür.

## Kendi programın
Okul kantininde fiş kesen bir programı Türkçe satırlarla yaz: tost ve ayran adedi girilsin, toplam 200 TL’yi geçerse 20 TL indirim yapılsın. Üç farklı sipariş için izleme tablosu çıkar. Tam 200 TL’lik siparişte ne oluyor? İstediğin bu muydu?
