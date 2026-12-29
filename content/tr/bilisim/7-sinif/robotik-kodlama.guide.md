## Kediyi uyandırmayan süpürge

Robot süpürge kanepeye varınca yavaşlar, kediyi görünce yolunu değiştirir, pili azalınca yuvasına döner. Bunu yapan tek bir zekâ değil, saniyede defalarca dönen küçük bir döngüdür: **Algıla, karar ver, hareket et.**

!cycle Algıla ; Karar ver ; Hareket et ; Yeniden ölç | Robotun nabzı

## Duyular ve kaslar

| Sensör | Ne ölçer? |
| ultrasonik | uzaklık |
| LDR | ışık |
| çizgi sensörü | koyu ya da açık zemin |
| DHT | sıcaklık ve nem |

| Eyleyici | Ne yapar? |
| DC motor | sürekli döner, tekerlek için |
| servo motor | istenen açıya gider, kapak için |
| buzzer | ses çıkarır |
| LED | ışık verir |

## Yarasa hesabı

Ultrasonik sensör bir ses yollar, yankıyı bekler. Ses havada saniyede yaklaşık 34.000 cm yol alır; yankı **gidip döndüğü** için sonucu ikiye böleriz.

::: Duvar ne kadar uzakta?
? Yankı 0,002 saniyede döndü.
34.000 × 0,002 = 68 cm (gidiş ve dönüş)
68 ÷ 2 = 34
= Duvar 34 cm uzakta.
:::

## Dijital ve analog

Kapı ya açıktır ya kapalı: **dijital**, yani 0 ya da 1. Odanın ışığı ise yavaş yavaş azalır: **analog**. Kart bu değeri çoğu zaman 0 ile 1.023 arasında bir sayıya çevirir. Karanlık eşiğini 300 seçersen 299 lambayı yakar, 301 yakmaz.

!line 0 1000 200 | 0 zifiri karanlık, büyük sayı parlak ışık

## Engelden kaçan robot

```py
olcumler = [60, 35, 18, 50]
for mesafe in olcumler:
    if mesafe < 20:
        print(mesafe, "dur, sağa dön")
    else:
        print(mesafe, "ilerle")
---
60 ilerle
35 ilerle
18 dur, sağa dön
50 ilerle
```

Gerçek robotta liste yerine sensörden okunan değer gelir ve ölçüm döngünün **içinde** yapılır. Dışında yapılırsa robot ilk gördüğü sayıya sonsuza dek inanır.

## Çizgi izleyen iki göz

| Sol göz | Sağ göz | Karar |
| beyaz | beyaz | düz git |
| siyah | beyaz | sola dön |
| beyaz | siyah | sağa dön |
| siyah | siyah | dur |

Tekerlekli robotlar dönmek için direksiyon kullanmaz: Bir motoru yavaşlatır, ötekini hızlandırır. Sola dönmek için hangisi yavaşlamalı? **Sol** motor.

## Çalışmıyorsa sırayla bak

1. Pil dolu mu?
2. Kablo doğru uca mı takılı?
3. LED’in uzun bacağı artı tarafta mı, direnç var mı?
4. Sensörün değerini ekrana yazdır: Elini yaklaştırınca değişiyor mu?
5. En son koda bak.

Motorlara dokunmadan önce pili çıkar; saç ve ip dönen parçalardan uzak dursun.

## Robot sensin

Gözlerini bağla. Arkadaşın yalnız dört komut verebilir: bir adım ileri, sağa dön, sola dön, dur. Sınıfın bir ucundan ötekine git. Komut sayısını yazın, sonra daha az komutla yeniden deneyin.
