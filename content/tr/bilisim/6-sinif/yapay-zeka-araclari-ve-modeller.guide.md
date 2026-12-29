## Pazarda öğrenen çırak

Yeni çırak kavunları ayırt etmeyi öğreniyor. Ustası her kavunu gösterip “tatlı” ya da “ham” diyor. Yüz kavun sonra çırak kokuya, renge, ağırlığa bakıp kendisi söylüyor. Burada kavunun özellikleri **girdi**, ustanın sözü **etiket**, çırağın edindiği alışkanlık ise **model**dir.

## Kavunları sayıya çevir

| Koku (1-10) | Kabuk (1-10) | Etiket |
| 8 | 7 | tatlı |
| 9 | 6 | tatlı |
| 2 | 3 | ham |
| 3 | 2 | ham |

::: Yeni kavun geldi
? Kokusu 7, kabuğu 7. En yakın örnek hangisi?
(8, 7) örneğine uzaklık yalnız 1.
Ham kavunlar çok daha uzakta.
= Model “tatlı” der. Bu yönteme en yakın komşu denir.
:::

## Neden veriyi ikiye ayırıyoruz?

!pic trd-egitimtest

Öğretmen sınavda, derste çözdüğü soruların **aynısını** sorsa kimin anladığını bilemezdi. Modeli de hiç görmediği örneklerle sınarız. Eğitimde %100, testte %55 alan model öğrenmemiş, ezberlemiştir.

::: Doğruluğu bul
? 40 yaprağın 34’ünü bildi.
34 ÷ 40 = 0,85
= %85
:::

## Doğruluk her şeyi söylemez

Yüz e-postadan yalnız beşi tehlikeli olsun. Hepsine “güvenli” diyen tembel bir model %95 doğru çıkar ama tek bir tehlikeyi bile yakalayamaz. Bu yüzden “**Neyi** kaçırdı?” diye de sorulur.

## Üç öğrenme biçimi

- **Denetimli:** Usta cevabı söylüyor. Etiketli kavunlar.
- **Denetimsiz:** Etiket yok. Model benzerleri kendisi yığınlara ayırıyor.
- **Pekiştirmeli:** Deneyip ödül ya da ceza alıyor. Bisiklete binmeyi öğrenmek gibi.

## Önyargı nereden sızar?

Bütün köpek fotoğrafları karda, bütün kedi fotoğrafları kanepede çekilmişse model köpeği değil **karı** öğrenir. Kanepedeki köpeğe “kedi” der. Çözüm daha çok fotoğraf değil, daha çeşitli fotoğraftır: başka yer, başka ışık, başka tür.

!flow sorunu seç ; veri topla ; etiketle ; eğit ve sına | Model kurmanın yolu

## Hata yapınca bedel ne?

Şarkı öneren model yanılırsa bir düğmeyle geçersin. İlaç dozunu öneren ya da birini suçlayan model yanılırsa sonuç ağırdır. Böyle yerlerde son kararı **insan** vermelidir.

## Çıkartmalarla model kur

On düğme ya da kapak topla, rengini ve çapını tabloya yaz, “ceket” ya da “gömlek” diye etiketle. Tabloyu arkadaşına ver, iki yeni düğmeyi göstermeden yalnız sayılarını söyle. Doğru tahmin etti mi? Etmediyse hangi özelliği eklemek işe yarardı?
