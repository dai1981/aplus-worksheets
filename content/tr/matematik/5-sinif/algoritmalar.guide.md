## Çay demlemek de bir algoritma
Suyu kaynat, çayı koy, suyu dök, bekle, doldur. Sırası bozulursa çay olmaz. **Algoritma**: bir işi bitiren, sıralı ve herkesin aynı anladığı adımlar.

“Biraz çay koy” iyi bir adım değil. Biraz ne kadar? “2 kaşık çay koy” açık bir adım.

## Sayı makinesi
!flow Giriş ; ×_3 ; +_4 ; Çıkış | 5 girerse: 15, sonra 19

| Giriş | × 3 | + 4 (çıkış) |
| 2 | 6 | 10 |
| 5 | 15 | 19 |
| 10 | 30 | 34 |

Adımların yerini değiştir: önce + 4, sonra × 3. 5 girince 27 çıkar. Aynı işlemler, başka sonuç!

## Makineyi geri çalıştırmak
::: Çıkış 40 ise giriş kaç?
? × 3, + 4 makinesi 40 verdi.
Son adımdan başla, işlemi tersine çevir.
40 − 4 = 36
36 ÷ 3
= 12
:::

Sırayı koruyup önce 3’e bölen 40 ÷ 3’te takılır. Ayakkabıyı çorabın üstüne giydin, çıkarırken önce ayakkabı!

## Bildiğin algoritmalar
Alt alta toplama da bir algoritmadır:

1. Birler sütununu topla.
2. Toplam 10 ya da fazlaysa birler rakamını yaz, 1’i sola taşı.
3. Sıradaki sütuna geç, eldeyi de ekle.
4. Sütun kalmayınca dur.

“Dur” adımı da gereklidir. Bilgisayar, durması söylenmezse sonsuza dek çalışır.

## Karar içeren adım
::: Akış izleme
? Sayı çiftse 2’ye böl, tekse 1 ekle. Sayı 1 olunca dur. 10’la başla.
10 → 5 → 6 → 3 → 4 → 2 → 1
= 6 adım
:::

Her adımın yanına yeni değeri yaz. Aklında tutmaya kalkarsan üçüncü adımda kaybolursun.

## Hatayı bulmak
“Bir sayının 2 katının 6 fazlası” için biri şöyle yazmış: + 6, × 2. 5 için 22 veriyor. Doğrusu 2 × 5 + 6 = 16. Cümlede önce söylenen “2 katı” önce yapılmalı. Hatalı adımı bulmak için **küçük bir sayıyla** dene.

## Robot aşçı
Bir arkadaşın robot olsun, sen sandviç tarifi ver. Yalnız söylediğini yapabilir. “Peyniri koy” deyince nereye koyacağını sorarsa eksik adım bulmuşsun demektir. Tarifi düzeltip yeniden yaz. Kaçıncı sürümde robot sandviçi başardı?
