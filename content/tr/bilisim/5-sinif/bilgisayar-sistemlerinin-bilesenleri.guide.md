## Bilgisayar bir lokanta olsaydı

Müşteri siparişi garsona söyler. Aşçı tarife bakıp yemeği hazırlar. Yemek masaya gelir. Tezgâhta o an kullanılan malzemeler durur, kilerde ise yarın gerekecekler.

| Lokanta | Bilgisayar |
| garsonun aldığı sipariş | giriş birimi |
| aşçı | işlemci |
| tezgâh | RAM |
| kiler | SSD ya da disk |
| masaya gelen yemek | çıkış birimi |

Dükkân kapanınca tezgâh silinir, kiler durur. Elektrik kesildiğinde kaydetmediğin ödevin kaybolması da bundandır: Yazdıkların henüz tezgâhtaydı.

## Yön okunu çiz

Bir parçanın giriş mi çıkış mı olduğunu şaşırırsan okun yönünü düşün. Bilgi bilgisayara **giriyorsa** giriş, bilgisayardan **çıkıyorsa** çıkıştır.

!draw 340 150 ; r 120 40 100 70 #cfe4f7 ; t 170 80 "bilgisayar" 15 ; > 40,60 112,60 G ; > 40,95 112,95 G ; > 228,75 300,75 R ; t 60 45 "ses, tuş" 14 ; t 268 60 "görüntü" 14 | Yeşil oklar giriş, kırmızı ok çıkış

::: Zor bir soru
? Dokunmatik ekran hangi birim?
Resim gösterirken bilgi dışarı çıkar.
Parmağının yerini bildirirken bilgi içeri girer.
= İkisi birden: hem giriş hem çıkış birimi.
:::

!pic trd-bilgisayar

## Donanım susar, yazılım söyler

Donanımı elinle tutabilirsin; yazılımı tutamazsın. **İşletim sistemi** (Pardus, Windows, Android gibi) ikisinin arasında durur: Hangi programın çalışacağına, dosyanın nereye yazılacağına, yazıcıya sıranın ne zaman geleceğine o karar verir. Öteki programlar onun üstünde çalışır.

## Bitten gigabayta

Bilgisayar her şeyi 0 ve 1 ile yazar. Bunların her birine **bit** denir. Sekiz bit bir **bayt** eder.

!bits 01001101 | 64 + 8 + 4 + 1 = 77

| Birim | Ne kadar? | Aşağı yukarı ne sığar? |
| 1 bayt | 8 bit | bir harf |
| 1 KB | 1.000 bayt | kısa bir not |
| 1 MB | 1.000 KB | küçük bir fotoğraf |
| 1 GB | 1.000 MB | bir film |

::: Kaç KB?
? 3 MB kaç KB eder?
Büyük birimden küçüğe geçiyoruz, sayı büyüyecek.
3 × 1.000 = 3.000
= 3.000 KB
:::

## Hangisi bozuldu?

- Ekran karanlık ama fan sesi geliyor: Önce monitörün fişine bak.
- Harfler çıkmıyor: Klavyenin bağlantısını denetle.
- Kırk sekme açık, her şey ağır: Tezgâh, yani RAM dolmuş olabilir. Birkaç sekmeyi kapat.

## Kâğıttan bilgisayar

Dört arkadaş rol paylaşın: klavye, işlemci, RAM, ekran. Klavye küçük bir toplama işlemi yazıp versin, RAM kâğıdı tutsun, işlemci hesaplasın, ekran sonucu yüksek sesle söylesin. Sonra RAM olan kâğıdını düşürsün. Ne oldu?
