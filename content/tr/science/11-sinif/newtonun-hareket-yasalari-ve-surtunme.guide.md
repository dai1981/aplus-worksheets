## Çaydanlığın altındaki örtü
Sihirbaz masa örtüsünü çeker, tabaklar yerinde kalır. Sihir değil, **eylemsizlik**: Örtü hızlı kaydığında sürtünmenin tabağı hızlandıracak zamanı olmaz.
## Önce resim, sonra denklem
Sorunun yarısı serbest cisim diyagramıdır. Yalnız cisme **etkiyen** kuvvetleri çiz.
!draw 360 210 ; r 0 160 360 14 #d9d4c6 L 0 ; r 140 100 80 60 #cfe0f5 K 2 ; > 180,130 180,200 R ; > 180,100 180,34 G ; > 220,130 320,130 B ; > 140,150 80,150 O ; t 208 196 "ağırlık" 13 ; t 208 44 "tepki" 13 ; t 290 116 "çekme" 13 ; t 70 136 "sürtünme" 13 | Yatay zeminde çekilen sandık
Çizim denetimi: Her okun yanına “bunu kim uyguluyor?” yaz. Yanıt veremiyorsan o kuvvet yoktur. “Hareket kuvveti” diye bir ok yoktur.
## Üç yasa, üç tuzak
| Yasa | Özeti | Sık düşülen tuzak |
| Eylemsizlik | net kuvvet 0 ise hız değişmez | “sabit hız için kuvvet gerekir” |
| Temel yasa | a = F ÷ m, burada F net kuvvet | tek kuvveti yazıp geçmek |
| Etki-tepki | eşit, zıt, **ayrı** cisimlerde | ağırlık ile tepkiyi çift sanmak |
Kitabın ağırlığının eşi masanın itmesi değil, kitabın **Dünya’yı** çekmesidir. Kamyon ile bisiklet çarpışınca kuvvetler eşittir, ivmeler eşit değildir.
## Sürtünme akıllıdır
Statik sürtünme gerektiği kadar olur, en çok k_s · N’ye çıkar. Kayma başlayınca kinetik sürtünme k_k · N olur ve genellikle daha küçüktür.
!fn 0 60 0 50 10 10 x@0:40 30+0*x@40:60 40,40 | Yatay: uygulanan kuvvet (N), dikey: sürtünme (N). 40 N’da kopar, 30 N’a düşer
::: Üç ayrı itme
? 10 kg’lık sandık, k_s = 0,4, k_k = 0,3, g = 10 m/s². 25 N, 40 N ve 50 N ile itiliyor.
N = 100 N; en büyük statik: 40 N; kinetik: 30 N
25 N: durur, sürtünme **25 N** (40 değil).
40 N: hareketin eşiğinde.
= 50 N: kayar, a = (50 − 30) ÷ 10 = 2 m/s²
:::
İlk yanıtta 40 N yazmak en sık hatadır. Duran cismi inceliyorsan önce dengeyi yaz.
Sürtünme temas alanına bağlı değildir. Yüzeylerin cinsine ve N’ye bağlıdır. N her zaman ağırlık kadar değildir: Yukarı eğik çekersen küçülür, eğik düzlemde de küçülür.
## Asansörde tartı
::: 60 kg’lık yolcu
? Asansör 2 m/s² ivmeyle yukarı hızlanıyor. Tartı kaç newton gösterir?
Net kuvvet yukarı: N − 600 = 60 × 2
= 720 N. Sabit hızla çıkarken 600 N. Yukarı çıkarken **yavaşlıyorsa** 480 N. Belirleyen hareketin değil, ivmenin yönüdür.
:::
## Yürümek de sürtünmeyledir
Ayağın yeri geriye iter, yer seni ileri iter. Buzda bu itme zayıftır. Sürtünme burada hareketi önlemez, sağlar. ABS fren, tekerleği kilitlemeyip statik sürtünmede tutar: Hem daha güçlü tutunma hem direksiyon.
## Eğimi açıyla ölç
Bir tahtanın üstüne defter, silgi, madeni para koy ve bir ucunu yavaşça kaldır. Her birinin kaymaya başladığı yüksekliği ve tabanı ölç. Yükseklik ÷ taban, statik sürtünme katsayısıdır. Sırala ve ayakkabı tabanında hangisini kullanırdın, yaz.
