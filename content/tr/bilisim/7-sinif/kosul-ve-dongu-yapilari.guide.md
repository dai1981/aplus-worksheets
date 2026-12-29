## Lunaparkın kapısındaki görevli

Boyun 140 santimetreden kısaysa hız trenine binemezsin. Görevli her gelene aynı soruyu sorar ve iki kapıdan birini gösterir. Programdaki `if` de böyle çalışır: Koşulun cevabı yalnız `True` ya da `False` olur.

```py
boy = 140
if boy >= 140:
    print("Bin bakalım!")
else:
    print("Gelecek yıl gel.")
---
Bin bakalım!
```

Tam 140 gelince ne olacağını `=` işareti belirler. `>` yazsaydık bu çocuk dışarıda kalırdı.

## Üç kapı: elif

```py
sicaklik = 18
if sicaklik >= 28:
    print("deniz")
elif sicaklik >= 15:
    print("bisiklet")
else:
    print("sıcak çikolata")
---
bisiklet
```

Python yukarıdan aşağı bakar ve **ilk doğru** kapıdan girer; ötekilere hiç uğramaz. Bu yüzden büyük sınırı üste yazarsın. Sırayı ters çevirirsen 30 derecede de “bisiklet” der.

## Girinti süs değildir

Dört boşlukla içeri alınan satırlar koşula aittir. Boşluğu silersen satır koşulun dışına çıkar ve her durumda çalışır.

::: İki satır, iki anlam
? “puan = puan + 10” satırı girintiliyken ve girintisizken ne fark eder?
Girintili: yalnız cevap doğruysa eklenir.
Girintisiz: yanlış cevapta da eklenir.
= Kod aynı, boşluk değişince oyun değişir.
:::

## Sayısı belliyse for

```py
toplam = 0
for gun in range(1, 6):
    toplam = toplam + gun * 2
print(toplam)
---
30
```

`range(1, 6)` altıyı **içermez**: 1, 2, 3, 4, 5. Kaç tur döndüğünü bulmak için büyükten küçüğü çıkar: 6 − 1 = 5.

| gun | eklenen | toplam |
| 1 | 2 | 2 |
| 2 | 4 | 6 |
| 3 | 6 | 12 |
| 4 | 8 | 20 |
| 5 | 10 | 30 |

## Ne zaman biteceği belli değilse while

```py
kumbara = 100
hafta = 0
while kumbara < 250:
    kumbara = kumbara + 40
    hafta = hafta + 1
print(hafta, kumbara)
---
4 260
```

::: Neden 3 değil 4?
? 3 hafta sonunda kumbarada ne var?
100 + 3 × 40 = 220
220 < 250 olduğu için döngü bir kez daha döner.
= 4. haftada 260 TL ile durur.
:::

`kumbara` satırını unutursan sayı hiç artmaz, koşul hep doğru kalır: **sonsuz döngü**. Çalışan programı Ctrl + C ile durdurabilirsin.

## and, or, not

- `yas >= 12 and yas <= 14`: İkisi birden doğru olmalı.
- `gun == "Cmt" or gun == "Paz"`: Biri yeter.
- `not yagmur`: Cevabı ters çevirir.

Tek `=` kutuya değer koyar, çift `==` karşılaştırır. Koşulda tek eşittir yazmak en yaygın yanlıştır.

## Çarpım tablosu yarışması

Program rastgele beş çarpma sorsun, doğru sayısını tutsun, 5’te 5 yapana “Usta!” desin. Sonra bir kural ekle: Yanlış cevapta soru tekrar gelsin. Bunun için `for` mu, `while` mı gerekir? Nedenini tek cümleyle yaz.
