## Çini duvarına yaklaşınca

İznik çinisiyle kaplı bir duvara uzaktan bakınca lale görürsün. Burnunu yaklaştırınca yalnız küçük karolar kalır. Dijital resim de böyledir; karolarının adı **piksel**dir.

!pixel 00100 01110 11111 01110 00100 | 5 × 5 = 25 piksellik bir motif

## Çözünürlüğü hesapla

Toplam piksel sayısı için en ile boyu çarparsın. İkisini de iki katına çıkarırsan sonuç dört katına çıkar.

| En × boy | Piksel sayısı |
| 100 × 50 | 5.000 |
| 200 × 100 | 20.000 |
| 400 × 200 | 80.000 |

::: Afiş basılacak mı?
? 300 × 200 piksellik küçük bir resmi dev afişe bassak ne olur?
Resimde 300 × 200 = 60.000 piksel var, sayı artmaz.
Her piksel kocaman bir kareye dönüşür.
= Resim basamaklı ve bulanık görünür. Baştan büyük bir resim seçilmeli.
:::

## Bitmap mi, vektör mü?

!pic trd-vektor

- **Bitmap** (.jpg, .png, .bmp): Her pikselin rengi tek tek yazılıdır. Fotoğraf için doğru seçim.
- **Vektör** (.svg): “Şu noktadan şuna çizgi çek” diye tarif edilir. Logo ve levha için uygundur; ne kadar büyütsen kenarı pürüzsüzdür.

Fotoğraflarda çoğunlukla .jpg yer kazandırır. Arka planı saydam bir çıkartma istiyorsan .png seç, çünkü .jpg saydamlık tutamaz.

## Üç lamba, milyonlarca renk

Ekrandaki her pikselde kırmızı, yeşil ve mavi ışık vardır. Her birinin gücü 0 ile 255 arasındadır.

| R | G | B | Görünen |
| 255 | 255 | 0 | sarı |
| 255 | 0 | 0 | kırmızı |
| 0 | 0 | 0 | siyah |
| 255 | 255 | 255 | beyaz |

Sulu boyada bütün renkleri karıştırınca koyulaşır, ışıkta ise beyazlaşır.

## Önce kurgu, sonra program

Programı açmadan dört soruya cevap yaz: **Kim** bakacak? **Ne** yapmasını istiyorum? **Hangi** söz en önemli? **Nereye** asılacak?

!flow kurgu ; kaba çizim ; tasarım ; denetim | 23 Nisan afişi dört adımda

Üç metre uzaktan okunmuyorsa yazı küçüktür. Beşten çok renk varsa gözün nereye bakacağını şaşırır.

## Görseli kim yapmış?

Aramada çıkan her resim serbest değildir. Kendi fotoğrafını çek, kendin çiz ya da kullanımına izin verilen bir görsel seç ve kaynağını köşeye yaz.

## Kareli kâğıtta piksel sanatı

8 × 8 kare çiz, içine bir kilim motifi boya. Sonra her satırı 0 ve 1 ile kodla ve kodu yalnız telefonla arkadaşına oku. Onun çizdiği motif seninkine benzedi mi?
