## Hangi tarife benim için?
Spor salonu A: kayıt 600 TL, giriş 50 TL. B: kayıt yok, giriş 90 TL.

y = 50x + 600 ve y = 90x. Eşitlik: 40x = 600, x = 15. Ayda 15’ten az gidersen B, çok gidersen A. Tam 15’te 1.350 TL, fark yok.

!fn 0 30 0 2700 5 450 50*x+600 90*x 15,1350 | 15’e kadar alttaki doğru B, sonra A

## Cümleden m ve n’ye
- **n** tek seferlik olan: açılış, kayıt, başlangıçtaki su, mumun ilk boyu.
- **m** “her … için” diyen: km başına, günde, dakikada.

Azalma varsa m eksi. “Saatte 2 cm kısalıyor” → −2.

::: Mum
? 24 cm’lik mum saatte 1,5 cm kısalıyor. Boyu ne zaman 9 cm?
y = 24 − 1,5x
24 − 1,5x = 9
1,5x = 15
= 10 saat sonra
:::

::: İki veriden
? 3 günlük kira 2.900 TL, 7 günlük 6.100 TL. Sabit ücret?
4 gün 3.200 TL, gün 800 TL
2.900 − 3 × 800
= 500 TL
:::

2.900 ÷ 3 yapan sabit ücreti günlere yedirmiş olur; 7 gün için tutmaz.

## Kararı programa yazdır
```
OKU x
a ← 50 × x + 600
b ← 90 × x
EĞER a < b İSE
    YAZ "A salonu"
DEĞİLSE
    EĞER a = b İSE
        YAZ "Fark yok"
    DEĞİLSE
        YAZ "B salonu"
```

Üç durumu da dene: x = 10 → B, x = 15 → fark yok, x = 20 → A. Eşitlik satırını yazmasaydık 15’te B derdi.

## Grafik okuma tuzakları
İki eksende farklı ölçek olabilir. Çizgilerden dik olan **hızlı değişen**, yukarıda olan **şu an büyük olandır**. Bunlar aynı şey değil.

## Modelin sınırı
x negatif olamaz, giriş sayısı kesirli olamaz, mum 16 saatten sonra yok. Kuralın yanına “0 ≤ x ≤ 16” yazmak çözümün parçası.

## Çözüm basamakları
!flow Değişkeni_seç ; m_ve_n’yi_bul ; Kur_ve_çöz ; Sınırları_denetle | Dört kısa durak

## Aile meclisi
Evde kullanılan iki telefon ya da internet tarifesini karşılaştır. Her birini doğrusal fonksiyon olarak yaz, kesişimi bul, sözde kodla karar programı yap. Son üç ayın gerçek kullanımını programa gir. Aileniz doğru tarifede mi? Kampanya bitince m mi değişiyor, n mi?
