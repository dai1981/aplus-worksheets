## Bloktan yazıya

Bu ünite seçmeli Bilişim Teknolojileri ve Yazılım dersi için hazırlandı. Beşinci ve altıncı sınıfta blokları sürüklüyordun, şimdi aynı komutları **yazacaksın**. Blokta yanlış yazmak mümkün değildi; Python’da tek bir tırnak bile programı durdurur. Karşılığında çok daha uzun ve hızlı programlar yazabilirsin.

| Blok | Python |
| "Selam" söyle | `print("Selam")` |
| puan = 0 yap | `puan = 0` |
| puanı 5 değiştir | `puan = puan + 5` |
| adını sor ve bekle | `ad = input("Adın? ")` |

## Fırındaki ilk program

```py
# input: 4
adet = int(input("Kaç simit? "))
tutar = adet * 15
print("Borcun:", tutar, "TL")
---
Borcun: 60 TL
```

İlk satırda üç iş iç içe yapılır: `input` yazılanı alır, `int` onu sayıya çevirir, `=` sonucu kutuya koyar. İçeriden dışarıya doğru oku.

## Tırnak neyi değiştirir?

```py
print("8" + "5")
print(8 + 5)
print("ha" * 3)
---
85
13
hahaha
```

::: Neden 85?
? İki satır neden farklı sonuç verdi?
Tırnak içindekiler metindir; + onları uç uca ekler.
Tırnaksız olanlar sayıdır; + onları toplar.
= Tür değişince işaretin görevi de değişir.
:::

## Dört ana tür

| Tür | Örnek | Ne için? |
| `int` | `27` | adet, yaş |
| `float` | `2.5` | ölçü, ortalama |
| `str` | `"Kars"` | ad, adres |
| `bool` | `True` | evet ya da hayır |

Python’da ondalık sayı **noktayla** yazılır. Defterinde 2,5 yazsan da programda `2.5` yazarsın.

## Bölmenin üç yüzü

```py
yumurta = 50
print(yumurta / 12)
print(yumurta // 12)
print(yumurta % 12)
---
4.166666666666667
4
2
```

50 yumurtayı on ikili kutulara koyarsan `//` dolan kutu sayısını, `%` dışarıda kalanı söyler. `%` burada yüzde işareti **değildir**.

::: Çift mi, tek mi?
? Bir sayının çift olduğunu nasıl anlarsın?
2 ile bölümünden kalan 0 ise çifttir.
= `sayi % 2 == 0`
:::

## Kutuya ad vermek

`ogrenci_sayisi` iyi bir addır. `2sinif` olmaz (rakamla başlıyor), `ders adi` olmaz (boşluk var), `if` olmaz (Python’un kendi sözcüğü). Büyük küçük harf de fark eder: `Puan` ile `puan` iki ayrı kutudur.

## Hata mesajını arkadaş edin

- `NameError`: Böyle bir ad yok. Yanlış mı yazdın?
- `SyntaxError`: Yazım kuralına uymuyor. Tırnak ya da ayraç eksik olabilir.
- `TypeError`: Metinle sayıyı karıştırdın.
- `ValueError`: `int("on")` gibi, çevrilemeyen bir değer verdin.

## Yaş hesaplayan falcı

Doğum yılını soran ve 2050’de kaç yaşında olacağını söyleyen bir program yaz. Sonra annene, dedene dene. Çıkan yaş bazen bir fazla olabilir; nedenini doğum gününe bakarak açıkla.
