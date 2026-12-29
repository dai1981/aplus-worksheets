## Kendi kendine açılan çöp kutusu

Okulun geri dönüşüm kutularına yine yanlış şeyler atılmış. Ya kutu, plastik şişeyi görünce kapağını kendisi açsaydı? Bunun için üç parça gerekir: gören bir **kamera**, tanıyan bir **model**, hareket eden bir **motor**.

!flow kamera görür ; model tanır ; koşul karar verir ; motor açar | Girdiden çıktıya

## Bedenimiz de böyle çalışır

| Görev | Bizde | Üründe |
| algılamak | göz, kulak, deri | kamera, mikrofon, sensör |
| karar vermek | beyin | model ve program |
| tepki vermek | kas, ses | motor, LED, buzzer |

!pic trd-robot

## Güven değeri

Model kesin konuşmaz, bir **güven** yüzdesi verir: “%82 plastik, %11 cam, %7 kâğıt.” Üçünün toplamı 100’dür. Kapağın ne zaman açılacağına eşik koyarak sen karar verirsin.

::: Eşik 70 olsun
? Güven %82 ise? %58 ise?
82, 70 sayısından büyük: koşul doğru, kapak açılır.
58, 70 sayısından küçük: kapak kapalı kalır.
= İlkinde açılır, ikincisinde “Emin değilim” ışığı yanar.
:::

Eşik çok düşükse kutu yanlış şeylere de açılır. Çok yüksekse doğru şişeyi bile geri çevirir. En iyi değer **denenerek** bulunur.

```blocks
yeşil bayrağa tıklanınca
sürekli tekrarla
  eğer etiket = plastik ve güven > 70 ise
    servo motoru 90 derece dön
    3 saniye bekle
  değilse
    kırmızı LED göster
```

## Veri toplarken dört çeşitlilik

- Şişenin **duruşu**: dik, yatık, ezilmiş
- **Işık**: sabah, akşam, lamba altında
- **Arka plan**: masa, bahçe, el içinde
- “**Hiçbiri**” sınıfı: boş kutu, el, yaprak

Dördüncüsü en çok unutulandır. Model yalnız plastik, cam, kâğıt biliyorsa kediye de bunlardan birini söylemek zorunda kalır!

## Ölçütle değerlendir

::: Yirmi deneme
? 20 denemede 17 doğru, 3 yanlış. Hedefimiz %90’dı.
17 ÷ 20 = 0,85
%85, hedefin 5 puan altında.
= Yanlış olan üç şişeye bak: Üçü de ezilmişse ezilmiş şişe fotoğrafı ekle.
:::

## Gizlilik ve güvenlik

Kamera kutunun içine baksın, koridora değil. Görüntüleri saklamak gerekmiyorsa hemen silinsin. Kapak kapanırken bir parmak sıkışır mı? Ürünü yapan bunu da düşünür.

## Sunumda ne anlatmalı?

1. Sorun kimin sorunu?
2. Ürün ne algılıyor, ne yapıyor?
3. Kaç denemede kaç doğru?
4. Nerede yanılıyor?
5. Bir ay daha olsa ne eklerdik?

## Kartondan prototip

Elektronik gerekmeden dene: Biriniz kamera olup gördüğünü söylesin, biriniz model olup yüzde versin, biriniz koşul bloğu olup “aç” ya da “bekle” desin, biriniz kapağı eliyle kaldırsın. On nesne deneyin. Zincirin en zayıf halkası hanginizdi?
