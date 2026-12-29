## Kendi kendine mesaj atan tarla

Gece saat üç. Adana’da bir çiftçinin telefonu titriyor: “3. sıra, toprak nemi %18.” Yazan bir insan değil, toprağa saplanmış küçük bir sensör. İnternete bağlanıp veri alıp veren eşyalara **nesnelerin interneti** (IoT) denir.

!pic trd-sera

## Dört katman

| Katman | Görevi | Serada |
| algılama | ölçer | nem sensörü |
| ağ | taşır | Wi-Fi ya da LoRa |
| işleme | saklar, karşılaştırır | bulut |
| uygulama | gösterir, komut alır | telefon |

Her katman ayrı ayrı bozulabilir. Uygulama “veri yok” diyorsa sensörü sökmeden önce ağa bak.

## Eşik tek başına yetmez

```py
nemler = [41, 39, 40, 38, 41]
for nem in nemler:
    if nem < 40:
        print(nem, "vana açık")
    else:
        print(nem, "vana kapalı")
---
41 vana kapalı
39 vana açık
40 vana kapalı
38 vana açık
41 vana kapalı
```

::: Vana neden çıldırdı?
? Nem 40’ın çevresinde oynadıkça vana durmadan açılıp kapanıyor. Çözüm?
Tek eşik yerine iki eşik koy.
%35’in altında aç, %45’in üstüne çıkana kadar kapatma.
= Aradaki boşluk vanayı dinlendirir. Kombiler de böyle çalışır.
:::

## Ne sıklıkla ölçmeli?

::: Pil hesabı
? Bir ölçüm ve gönderim pilin 10.000’de birini harcıyor. 10 dakikada bir ölçerse pil kaç gün yeter?
Günde 1.440 ÷ 10 = 144 ölçüm
10.000 ÷ 144 ≈ 69
= Yaklaşık 69 gün. 30 dakikada bir ölçerse günde 48 ölçüm yapar, pil 208 gün gider.
:::

Toprak dakikada bir değişmez. Kalp ritmi ise beklemez: Ölçüm aralığını **ölçülen şey** belirler.

## Bulutta mı, yerinde mi?

Yolda insan gören bir araç, frene basmak için uzaktaki sunucudan cevap bekleyemez. Kararı kendi içinde verir; buna **uç bilişim** denir. Bir yıllık enerji raporu ise rahatça bulutta hazırlanır.

## Akıllı ama güvenli

- Fabrika parolasını ilk gün değiştir.
- Aygıtları misafir ağına bağla; kamera ele geçirilse bile bilgisayarına ulaşılamasın.
- Güncelleme vermeyen ucuz kameradan uzak dur.
- Mikrofonlu oyuncağı kullanmıyorsan pilini çıkar.

::: Kapı kilidi internetsiz kalırsa?
? Elektrik ve internet kesildi, akıllı kilit çalışmıyor. Tasarımcı neyi unutmuş olabilir?
Her akıllı sistemin elle çalışan bir yedeği olmalı.
= Anahtar yuvası ya da içeriden açılan mekanik kol.
:::

## Şehir ölçeğinde

Doluluğunu bildiren çöp konteyneri kamyonun boşuna dolaşmasını önler. Kavşaktaki sensör, araç yoksa kırmızıyı uzatmaz. Depremde gazı kendiliğinden kesen vana saniyeler kazandırır.

## Kendi akıllı eşyan

Evdeki en sıradan eşyayı seç: terlik, tencere, saksı. Hangi sensörü takardın, hangi veriyi yollardı, eşik ne olurdu? Son soruyu atlama: **Buna gerçekten gerek var mı?**
