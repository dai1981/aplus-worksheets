## Yirmi sekiz kutu mu, bir raf mı?

Sınıfın notları için `not1`, `not2`, … `not28` diye yirmi sekiz değişken açtığını düşün. Ortalama formülü sayfadan taşar. **Liste** hepsini numaralı bir rafta tutar ve rafın tek bir adı vardır.

!cells 70 85* 90 55 | İndeks 1’deki eleman ikinci sıradadır

İndeks “baştan kaç adım uzakta?” sorusunun cevabıdır. İlk eleman sıfır adım uzaktadır; sayma bu yüzden 0’dan başlar.

```py
notlar = [70, 85, 90, 55]
print(notlar[0], notlar[-1])
print(len(notlar))
print(notlar[1:3])
---
70 55
4
[85, 90]
```

::: Dilimin sonu
? `notlar[1:3]` neden üç değil iki eleman verdi?
Başlangıç 1 içeride, bitiş 3 dışarıda.
3 − 1 = 2
= 1 ve 2 numaralı elemanlar gelir.
:::

`notlar[4]` yazarsan `IndexError` alırsın: Dört eleman var ama son indeks 3.

## Rafı düzenlemek

| Komut | Ne yapar? |
| `append(x)` | sona ekler |
| `insert(0, x)` | başa sokar |
| `remove(x)` | ilk x’i çıkarır |
| `pop()` | sonuncuyu alıp verir |
| `sort()` | küçükten büyüğe dizer |

```py
kuyruk = ["Ela", "Mert"]
kuyruk.append("Su")
kuyruk.pop(0)
print(kuyruk)
---
['Mert', 'Su']
```

Tuzak: `kuyruk = kuyruk.sort()` yazarsan listen `None` olur. `sort` listeyi yerinde düzenler, geriye bir şey vermez.

## Listeyi gezen döngü

```py
sicaklik = [31, 28, 35, 33]
sayac = 0
for s in sicaklik:
    if s > 30:
        sayac = sayac + 1
print("Sıcak gün:", sayac)
---
Sıcak gün: 3
```

## Fonksiyon: Bir kez yaz, bin kez kullan

!pic trd-fonksiyon

**Parametre** tarifteki “un miktarı” yazısıdır, **argüman** ise o gün gerçekten koyduğun 500 gramdır.

```py
def ortalama(liste):
    return sum(liste) / len(liste)

print(ortalama([70, 90]))
print(ortalama([40, 50, 60]))
---
80.0
50.0
```

## return ile print aynı değil

`print` sonucu ekrana **gösterir**, `return` sonucu programa **geri verir**. Gösterilen şeyle hesap yapamazsın.

```py
def goster(x):
    print(x * 2)

y = goster(5)
print(y)
---
10
None
```

::: None nereden çıktı?
? `y` neden 10 değil?
Fonksiyonda `return` yok.
Geri verilecek değer olmayınca Python `None` verir.
= `print(x * 2)` yerine `return x * 2` yazılmalı.
:::

## Boş liste sorusu

`ortalama([])` ne olur? `len` sıfır verir ve sıfıra bölünür: `ZeroDivisionError`. İyi bir fonksiyon önce `if len(liste) == 0` diye sorar.

## Takım kurucu

Sınıf listesini alan ve takım sayısını soran `takimlar(liste, sayi)` fonksiyonunu tasarla. İpucu: `i % sayi` her öğrenciyi sırayla bir takıma yollar. 10 kişi 3 takıma bölünürse kaçar kişi olur? Önce elle bul, sonra programla karşılaştır.
