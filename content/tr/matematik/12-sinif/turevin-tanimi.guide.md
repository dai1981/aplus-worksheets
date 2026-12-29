## Hız göstergesi neyi gösterir?
Ankara–Konya 260 km, 2,5 saat: ortalama 104 km/sa. Ama göstergede o an 118 yazıyordu. Ortalama **iki an** arasında, gösterge **tek anda**. Tek anda yol 0, süre 0: {0/0}! Limit tam burada imdada yetişir.

s(t) = t² (metre), t = 3 yakınında:

| Aralık | Ortalama hız |
| [3, 4] | 7 |
| [3, 3,1] | 6,1 |
| [3, 3,01] | 6,01 |
| [2,99, 3] | 5,99 |

Hepsi 6’ya gidiyor: **anlık hız 6 m/s**.

## Tanım
f′(a) = lim (h→0) {f(a + h) − f(a)//h}

::: f(x) = x² için genel a
? (a + h)² − a² = 2ah + h²
h’ye böl: 2a + h
h → 0
= 2a
:::

f(a + h)’yi f(a) + h sanmak hesabı 1’e götürür. (a + h)²’yi **aç**.

::: f(x) = {1/x}
? {1//a + h} − {1/a} = {−h//a(a + h)}
h’ye böl: {−1//a(a + h)}
= −{1//a²}
:::

Eşdeğer yazım: lim (x→a) {f(x) − f(a)//x − a}. Yukarıdaki belirsizlik konusundaki {√x − 2//x − 4} sorusu, aslında √x’in 4’teki türeviydi: {1/4}.

## Kesenden teğete
!fn -1 4 -2 9 1 1 x^2 ~2*x-1 ~4*x-3 1,1 3,9 | x²: (1, 1)–(3, 9) keseni ve (1, 1)’deki teğet

İkinci nokta birinciye kaydıkça kesen döner, teğete oturur. Ortalama değişim = kesenin eğimi, türev = **teğetin eğimi**.

## Birimini oku
f(x) TL, x kg ise f′(x) **TL/kg**. T(t) derece, t dakika ise °C/dk. f′(10) = −3: “10. dakikada sıcaklık dakikada 3 derece **düşme hızında**.” Sıcaklık −3 derece demek değil!

## Türev nerede yok?
| Durum | Örnek |
| köşe | mutlak değer x, x = 0: soldan −1, sağdan 1 |
| sıçrama, delik | sürekli değil |
| düşey teğet | küp kök x, x = 0 |

Türevlenebilen her fonksiyon süreklidir; tersi doğru değil. Köşede sürekli ama türevsiz.

Grafiğe çok yaklaş: düzleşip doğruya benziyorsa türevi var. Köşe, ne kadar yaklaşırsan yaklaş köşe kalır.

## Merdivenden türeve
Telefonla bir asansörün ya da yürüyen bir arkadaşının videosunu çek; konumunu her 0,5 saniyede oku. Ardışık farklardan ortalama hızları bul, bir tabloya yaz. Aralığı 0,25 saniyeye indirince hız grafiği daha “dürüst” mü oldu, yoksa ölçme hatası mı büyüdü? Limiti gerçek hayatta neden sonuna kadar götüremediğini açıkla.
