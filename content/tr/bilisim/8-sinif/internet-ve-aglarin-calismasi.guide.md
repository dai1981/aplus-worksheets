## Bir tık, 90 milisaniye

Göz kırpman yaklaşık 200 milisaniye sürer. Bu sürede bir sayfa isteği Trabzon’dan çıkıp İstanbul’a, oradan yurt dışındaki bir sunucuya gidip dönebilir. Bu ünitede o kısa anı ağır çekimde izliyoruz.

!pic trd-yolculuk

## Önce rehber: DNS

Bilgisayarlar adları değil sayıları bilir. **DNS** internetin telefon rehberidir: `harita.example` adını verirsin, `203.0.113.25` gibi bir IP adresi alırsın. DNS çökerse site ayakta olsa da adıyla açılmaz.

!flow ad yazılır ; DNS sayıyı verir ; istek gider ; sayfa gelir | Rehber her seferinde sorulmaz, cevap bir süre saklanır

## Parçalanan mektup

Uzun bir romanı kartpostallarla yolladığını düşün. Her karta gönderen, alıcı ve **sıra numarası** yazarsın. Kartlar ayrı yollardan, karışık sırayla gelir; numarayla dizilir. 4 numara eksikse yalnız o yeniden istenir.

!pic trd-paket

::: Kaç paket?
? 6.000 baytlık bir resim, her pakette 1.500 bayt taşınırsa?
6.000 ÷ 1.500 = 4
= 4 paket (adres bilgileri için ayrılan yeri saymadan)
:::

## Katmanlar: Herkes kendi işine

| Katman | Sorusu | Örnek |
| uygulama | Ne istiyorsun? | HTTP, e-posta |
| taşıma | Hepsi geldi mi? | TCP |
| internet | Hangi yoldan? | IP |
| ağ erişimi | Kabloda nasıl? | Wi-Fi, Ethernet |

TCP eksik paketi yeniden ister; dosya indirirken gereklidir. Canlı yayında ve oyunda ise geç gelen eski paket işe yaramaz, bu yüzden beklemeyen **UDP** seçilir. Görüntünün bir an bozulup düzelmesi bundandır.

## Bant genişliği ile gecikme

Bant genişliği **yolun şerit sayısı**, gecikme **yolun uzunluğu** gibidir. Yolu genişletmek, tek bir arabayı daha erken vardırmaz.

::: Film mi, oyun mu?
? A bağlantısı: 100 Mbps, 150 ms. B bağlantısı: 20 Mbps, 15 ms. Hangisi neye uygun?
Film indirirken çok veri akar: A.
Oyunda küçük ama anında cevap gerekir: B.
= Büyük sayı her iş için daha iyi değildir.
:::

## İndirme süresi

::: 8 ile çarpmayı unutma
? 150 MB’lık güncelleme 40 Mbps ile kaç saniyede iner?
150 × 8 = 1.200 megabit
1.200 ÷ 40 = 30
= 30 saniye. Gerçekte ağ paylaşıldığı için biraz uzar.
:::

## Durum kodları konuşuyor

- **200**: Tamam, buyur.
- **301**: Sayfa taşındı, yeni adrese git.
- **404**: Böyle bir sayfa yok.
- **503**: Sunucu şu an yetişemiyor.

404 görünce modemi kapatıp açma: Sunucudan cevap aldığına göre internetin çalışıyor!

## İplikle internet kur

Sekiz kişi daire olun, aranızda iplerle en az iki yol bırakan bir ağ kurun. Bir mesajı dört numaralı karta bölüp yollayın. Yolda bir ipi kesin. Kartlar yine de vardı mı? Kaçıncı ip kesilince biri ağdan koptu?
