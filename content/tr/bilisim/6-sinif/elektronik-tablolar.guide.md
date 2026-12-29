## Kantin defteri konuşuyor

Kantinci Hasan amca her akşam satılanları deftere yazar, sonra hesap makinesiyle toplar. Bir sayıyı yanlış okuduysa bütün hesabı baştan yapar. Elektronik tabloda sayıyı düzeltmesi yeter; toplam **kendiliğinden** yenilenir. Tabloyu defterden ayıran şey budur.

| | A | B | C | D |
| 1 | Ürün | Adet | Fiyat | Tutar |
| 2 | simit | 40 | 15 | `=B2*C2` |
| 3 | ayran | 25 | 12 | `=B3*C3` |
| 4 | Toplam | | | =TOPLA(D2:D3) |

::: Elle denetleyelim
? D4 hücresinde ne görünür?
D2: 40 × 15 = 600
D3: 25 × 12 = 300
= 600 + 300 = 900
:::

## Adres: önce harf

Hücre adı savaş gemisi oyunundaki gibidir: C5, C sütunu ile 5. satırın kesiştiği yer. İki nokta ise “…-den …-e kadar” demektir. **A2:A6** beş hücredir, dört değil: 2, 3, 4, 5, 6.

## Hangi işlev, hangi soru?

| Sorun | İşlev |
| Toplam ne kadar? | TOPLA |
| Ortası ne? | ORTALAMA |
| En yükseği? | MAK |
| En düşüğü? | MİN |
| Kaç tanesi 70’i geçti? | EĞERSAY |

ORTALAMA boş hücreyi hesaba katmaz ama **0 yazılı** hücreyi katar. Sınava girmeyen arkadaşına 0 yazarsan sınıf ortalaması düşer.

## Formül yolculuğa çıkınca

D2’deki `=B2*C2` formülünü köşesinden tutup aşağı çek. Üçüncü satırda `=B3*C3` olur, çünkü formül “iki sol ile bir sol hücreyi çarp” diye düşünür. Peki herkesin kullandığı tek bir sayı varsa?

::: Sabitlenmiş hücre
? Kermeste her ürüne F1’deki 5 TL paket ücreti eklenecek. D2’ye ne yazılır?
F1 aşağı kayarsa F2, F3 olur ve boş kalır.
Dolar işareti onu yerine çiviler.
= =C2+$F$1
:::

## Hata mesajları ne diyor?

- **#####** : Sayı sığmadı, sütunu genişlet.
- **#SAYI/0!** : Sıfıra ya da boş hücreye bölüyorsun.
- **#AD?** : İşlevin adı yanlış yazılmış.

## Grafiği seç

Karşılaştırma için sütun, zaman içindeki değişim için çizgi, bütünün payları için pasta. Eksenlerin adını yazmadan bitirme.

!trend 0 10 40 Oca:12 Şub:18 Mar:26 Nis:34 | Biriken geri dönüşüm kapağı (kg)

## Bir haftalık harçlık tablosu

Sütunlar: gün, ne aldım, ne kadar, gerekli miydi (E/H). Hafta sonunda =TOPLA ile harcamanı, =EĞERSAY ile kaç kez “H” yazdığını bul. Gelecek hafta tek bir “H” az olsun.
