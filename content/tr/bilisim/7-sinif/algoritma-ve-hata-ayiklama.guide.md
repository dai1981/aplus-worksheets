## Program çalışıyor ama yanlış söylüyor

Ayşe’nin programı üç sınavın ortalamasını 173 buldu. Notların hepsi 100’den küçük! Ekranda kırmızı bir uyarı yok, bilgisayar hâlinden memnun. En sinsi hata budur: **mantık hatası**. Onu bulacak olan sensin.

```py
a, b, c = 60, 80, 100
print(a + b + c / 3)
print((a + b + c) / 3)
---
173.33333333333334
80.0
```

İlk satırda yalnız 100 üçe bölünüyor. Matematikteki işlem önceliği burada da geçerli.

## Hatanın üç ailesi

| Aile | Ne zaman çıkar? | Örnek |
| sözdizimi | program başlamadan | kapanmayan ayraç |
| çalışma zamanı | tam o satırda | sıfıra bölme |
| mantık | hiç uyarı vermez | yanlış formül |

## İzleme tablosu: Kâğıttaki dedektif

```py
x = 5
y = 2
x = x + y
y = x - y
print(x, y)
---
7 5
```

| Satır | x | y |
| 1 | 5 | |
| 2 | 5 | 2 |
| 3 | 7 | 2 |
| 4 | 7 | 5 |

Değeri değişmeyen kutuyu da yaz. Çoğu öğrenci dördüncü satırda **eski** x’i kullanır ve 3 bulur; oysa x artık 7’dir.

## Araya print koymak

Uzun bir döngüde her turda ne olduğunu görmek istiyorsan içine geçici bir `print` koy.

```py
carpim = 0
for i in range(1, 4):
    carpim = carpim * i
    print("tur", i, "->", carpim)
---
tur 1 -> 0
tur 2 -> 0
tur 3 -> 0
```

::: Hatayı gördün mü?
? 1 × 2 × 3 = 6 beklerken neden hep 0?
Başlangıç değeri 0. Sıfırla çarpılan her şey sıfırdır.
= Çarpımda ilk değer 1 olmalı; toplamda 0.
:::

## Hangi değerlerle denemeli?

Geçme notunun 50 olduğu bir programı 80 ile denemek pek bir şey söylemez. Hata en çok **sınırda** saklanır.

- Sınır: 49, 50, 51
- Uçlar: 0 ve 100
- Olmaması gereken: −5, 120, boş cevap

!draw 340 90 ; - 20,50 320,50 K 3 ; o 170 50 7 R ; o 140 50 5 O ; o 200 50 5 O ; o 26 50 5 B ; o 314 50 5 B ; t 170 24 "50" 15 ; t 136 76 "49" 14 ; t 204 76 "51" 14 ; t 26 76 "0" 14 ; t 312 76 "100" 14 | Denenecek beş nokta

## Yarıya bölerek ara

Kırk satırlık programda hata nerede? Yirminci satıra bir `print` koy. Değer orada doğruysa hata aşağıdadır, yanlışsa yukarıda. Her denemede yarısı elenir; altı denemede satırı bulursun.

## Oyuncak ördeğe anlat

Programcılar takılınca masadaki bir oyuncağa kodu satır satır anlatır. Gülünç görünür ama işe yarar: Yüksek sesle söylerken “Burada x sıfır… Bir dakika, sıfır olmamalıydı!” dersin.

## Hata takası

Çalışan kısa bir program yaz, içine **üç** hata gizle: her aileden bir tane. Arkadaşınla değiş. Her bulunan hata için ailesini de söyleyen iki puan alır.
