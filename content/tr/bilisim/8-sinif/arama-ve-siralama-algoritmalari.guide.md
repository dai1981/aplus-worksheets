## Sayı tutma oyununun şampiyonu

1 ile 100 arasında bir sayı tuttum. “50’den büyük mü?” diye sorarsan yarısı bir anda gider. “7 mi?” diye sorarsan çoğu zaman yalnız bir sayı eksilir. Doğru soruları soran kişi en çok **yedi** soruda bulur. İkili arama bu oyunun ta kendisidir.

## İki arama yan yana

| | Doğrusal | İkili |
| Nasıl? | baştan tek tek | ortadan bölerek |
| Koşulu | yok | liste sıralı olmalı |
| 1.000 elemanda en çok | 1.000 bakış | 10 bakış |

Eleman sayısı 2.000 olursa doğrusal aramanın işi iki katına çıkar. İkili aramaya ise yalnız **bir** bakış eklenir, çünkü ilk bakış fazlalığı hemen atar.

## 8’i ikili aramayla bulalım

!cells 3 8 12 19* 24 31 40 | Birinci bakış: ortada 19 var, 8 daha küçük

!cells 3 8* 12 19~ 24~ 31~ 40~ | İkinci bakış: kalan üçün ortası 8, bulundu

::: Sırasız listede deneyelim
? [40, 8, 3, 31, 12] listesinde 8’i ikili aramayla ararsak?
Ortadaki 3. Aranan 8 daha büyük, demek ki “sağda”.
Sağda 31 ve 12 var. 8 yok!
= “Yok” der, oysa ikinci sırada duruyordu. Sırasız listede ikili arama güvenilmez.
:::

```py
def ikili(liste, aranan):
    sol, sag, adim = 0, len(liste) - 1, 0
    while sol <= sag:
        orta = (sol + sag) // 2
        adim = adim + 1
        if liste[orta] == aranan:
            return orta, adim
        elif liste[orta] < aranan:
            sol = orta + 1
        else:
            sag = orta - 1
    return -1, adim

print(ikili([3, 8, 12, 19, 24, 31, 40], 8))
print(ikili([3, 8, 12, 19, 24, 31, 40], 20))
---
(1, 2)
(-1, 3)
```

## Kabarcık: Yandakine bak

Yan yana duran ikiliyi karşılaştır, soldaki büyükse yer değiştir. Bir tur bitince en büyük eleman sona varır; su altındaki kabarcık gibi.

!cells noidx Başta: 5 2 4 1 / 1._tur: 2 4 1 5* / 2._tur: 2 1 4* 5* / 3._tur: 1* 2* 4* 5* | Yeşiller artık yerinde

::: En çok kaç karşılaştırma?
? 5 elemanı kabarcıkla sıralamak için?
Birinci turda 4, sonra 3, 2 ve 1.
4 + 3 + 2 + 1 = 10
= 10 karşılaştırma
:::

## Seçerek ve ekleyerek

**Seçmeli sıralama** kalanların en küçüğünü bulup başa koyar; oyuna en kısa oyuncudan dizilen takım gibi. **Eklemeli sıralama** elindeki kâğıtları dizerken yaptığın şeydir: Yeni kâğıdı alır, doğru aralığa sokarsın. Liste zaten neredeyse sıralıysa eklemeli çok hızlı biter.

## Sıralamaya değer mi?

Bir kez arayacaksan sıralama boşuna emektir; doğrusal ara, bitsin. Aynı listede her gün yüzlerce arama yapacaksan baştan sıralamak kazandırır. Kütüphane kitaplarını bu yüzden dizer.

## Kronometreli kart deneyi

On karta karışık sayılar yaz. Bir kişi kabarcıkla, bir kişi seçerek sıralasın; üçüncü kişi **karşılaştırmaları** saysın. Sonra desteyi neredeyse sıralı hâle getirip yeniden deneyin. Hangi yöntemin sayısı değişti?
