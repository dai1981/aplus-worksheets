## Köşeleri yırtmak kanıt mı?
Kâğıt üçgenin üç köşesini koparıp yan yana dizdin, düz bir çizgi oldu. Güzel bir **doğrulama**. Ama milimetrik bir kaymayı göz görmez, bütün üçgenleri de denemedin. İspat başka:

!geo A=1.5,3 B=0,0 C=5,0 P=-1,3 Q=6,3 AB BC CA ~PQ | A’dan geçen PQ, [BC]’ye paralel

PAB açısı = B (iç ters), QAC açısı = C (iç ters). A’da üç açı bir doğru açı tamamlar: A + B + C = 180°. Tek bir şekil, **her** üçgen.

## Dış açı iki satırda
C’deki dış açı + C = 180. A + B + C = 180. Öyleyse dış açı = A + B. Bir turda üç dış açı 360°: üçgenin çevresinde yürüyen biri tam bir tur döner.

::: Uçurtma ucu
? A = 62°, C’deki dış açı 118°. B? Üçgen hangi tür?
B = 118 − 62 = 56°
C = 62°
= A ve C eşit: |AB| = |BC|, ikizkenar
:::

## İki açıortayın buluşması
B ve C’nin iç açıortayları I’da kesişirse BIC açısı = 90° + {A/2}.

{B/2} + {C/2} = {180° − A//2} = 90° − {A/2}. BIC = 180° − (90° − {A/2}). A = 40° ise 110°. Formülü ezberlemek yerine bu iki satırı yeniden kurabil.

## Büyük açı, büyük kenar: neden?
|AC| > |AB| olsun. [AC] üstünde |AD| = |AB| al. ABD ikizkenar: iki taban açısı eşit. ABC açısı bunlardan **birini içerir ve taşar**; C ise D’deki dış açı kuralından daha küçük kalır. Demek B > C.

## Eşitsizlikleri birleştir
::: Çevre aralığı
? |AB| = 6, |AC| = 10, A açısı geniş. |BC| tam sayı ise çevre en çok ve en az?
Üçgen: 4 < a < 16
A geniş: a² > 36 + 100, a > 11,66
a: 12, 13, 14, 15
= en az 28, en çok 31
:::

Yalnız ilk satırı kullanan 5’ten başlardı.

## İçteki nokta
D, ABC’nin içinde. |DB| + |DC| < |AB| + |AC|. BD’yi uzatıp [AC]’yi E’de kestir, üçgen eşitsizliğini iki kez yaz. İç yol daha kısadır.

| İddia | Durum |
| İki dar açının toplamı 90°’yi geçemez | çürük: 70 + 60 |
| Bir üçgende en az iki dar açı vardır | doğru |
| Dış açı her zaman geniştir | çürük: geniş açının dışı dardır |

## Ters köşe
“Bir üçgende en az iki dar açı vardır” cümlesini **çelişkiyle** ispatla: iki açı 90° ya da daha büyük olsa ne olurdu? Sonra kendi iddianı yaz, dinamik bir geometri programında bir köşeyi sürükleyerek çürütmeye çalış. Yüz denemede bozulmaması ispat sayılır mı?
