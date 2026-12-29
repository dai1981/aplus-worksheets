## Otomatik kapı nasıl düşünüyor?
“Biri yaklaşırsa aç. 5 saniye kimse yoksa kapat.” İki koşul, iki işlem. Matematikte de bir dizi adımı, makineye anlatır gibi eksiksiz yazabiliriz.

```
OKU x
y ← x × 3
y ← y − 6
YAZ y
```

Bu program 3x − 6 hesaplar. x = −2 için −12. Eksi sayıyla da denemeden programa güvenme.

## Üç yazım biçimi
- **Doğal dil:** “Sayıyı 3 ile çarp, 6 çıkar.”
- **Sözde kod:** yukarıdaki gibi satır satır.
- **Akış şeması:** kutular ve oklar; karar için baklava.

!flow x ; ×_3 ; −_6 ; y | Aynı algoritmanın akış hâli

## Tekrar: aynı işi n kez
```
t ← 0
TEKRARLA 5 kez
    t ← t + 4
YAZ t
```

t: 4, 8, 12, 16, 20. Beş kez 4 eklemek, 5 × 4. Tekrar sayısı n ise sonuç 4n.

Peki t başta 7 olsaydı? 4n + 7. Bir önceki yıl öğrendiğin örüntü kuralı, bir döngüymüş meğer!

::: Katlanan
? t ← 1, sonra 4 kez t ← t × 2. Sonuç?
2, 4, 8, 16
= 16
:::

## Koşul
::: Kargo
? Sipariş 500 TL ve üstündeyse kargo 0, değilse 60 TL. 480 TL’lik siparişte ödenen? 500’de?
480 < 500: 540
500 ≥ 500: 500
= 540 TL ve 500 TL
:::

20 TL daha alışveriş yapan daha az ödüyor! Algoritmayı incelemek, kuralın garip bir sonucunu gösterdi.

## Mutlak değer programı
```
EĞER x < 0 İSE
    y ← −x
DEĞİLSE
    y ← x
YAZ y
```

x = −8 için y = 8. “−x” yazması negatif çıkaracak sanılır, oysa −(−8) = 8.

## Denklem çözen algoritma
ax + b = c için: c’den b’yi çıkar, a’ya böl. Bir satır daha şart: “a = 0 ise dur”. 0’a bölme, programların en ünlü çökme nedenidir.

## İzleme tablosu tut
Hata ararken satır numarası, x, t, y sütunları aç; her adımda değerleri yaz. Kafadan izlemek üçüncü turda güvenilmez olur.

## Kutu oyununun beyni
Sevdiğin bir oyunun tek bir kuralını sözde kod olarak yaz: “Zar 6 gelirse bir daha at; üç kez 6 gelirse sıranı kaybet.” Arkadaşın bilgisayar olsun, zar atıp satır satır uygulasın. Kural kitabında yazmayan ama programın sorduğu bir durum çıktı mı?
