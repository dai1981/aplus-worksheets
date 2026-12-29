## Köprüdeki yolcu

Bir köylü; kurt, kuzu ve ot ile dere kıyısındadır. Kayığa kendisinden başka yalnız **bir** şey sığar. Yalnız kalırsa kurt kuzuyu, kuzu otu yer. Hepsini nasıl geçirir? Kâğıt kesip üç parça hazırla ve önce kendin dene.

1. Kuzuyu geçir.
2. Boş dön.
3. Kurdu geçir, **kuzuyu geri getir**.
4. Otu geçir.
5. Boş dön, kuzuyu geçir.

Çözümün can alıcı yeri üçüncü adımdır: Bazen ilerlemek için geri gitmek gerekir. Bir sorunu sonlu, açık ve sıralı adımlarla çözen bu listeye **algoritma** denir.

## Üç soruyla sorunu tanı

Okula hep geç kalıyorsun. Hemen “Koşarım!” deme.

| Soru | Cevap |
| Elimde ne var? (girdi) | kalkış saati, yolun süresi |
| Ne istiyorum? (çıktı) | 08.30’da okulda olmak |
| Arada ne olacak? (işlem) | süreleri toplayıp geriye saymak |

::: Kaçta kalkmalı?
? Hazırlık 40, yol 25 dakika. Okul 08.30’da.
40 + 25 = 65 dakika, yani 1 saat 5 dakika.
08.30’dan 1 saat 5 dakika geriye git.
= 07.25
:::

## Akış şeması

!chart Başla ; /havaya bak ; ?yağmur => şemsiye al => şapka al ; evden çık ; Bitir | Baklava dilimi sorar, dikdörtgen yapar

Şekillerin anlamı: oval başlar ve bitirir, paralelkenar bilgi alır ya da verir, dikdörtgen iş yapar, baklava dilimi soru sorar. Sorudan her zaman **iki** ok çıkar.

## Robotu adım adım yürüt

!robot 5 4 1,4,U F2 TR F2 TL F1 goal=3,1 | İki ileri, sağa dön, iki ileri, sola dön, bir ileri

“Sağa dön” komutu robotu yana kaydırmaz, yalnız yüzünü çevirir. Şaşırmamak için kâğıdı robotun baktığı yöne döndür.

## Hatayı yakalamak

Bilgisayar tarihinde ünlü bir not vardır: 1947’de bir makinenin rölesinde bir güve bulundu ve deftere bantlandı. Bugün de hataya İngilizcede “böcek” (bug) denir. Ayıklama üç adımdır:

!flow Çalıştır ; Farkı bul ; Bir şeyi düzelt ; Yeniden dene | Her seferinde yalnız tek değişiklik

::: Limonata algoritması
? Adımlar: limonu sık, şeker ekle, bardağa dök, su ekle, karıştır. Hata nerede?
Bardağa döktükten sonra su ekleniyor.
Karıştırma da bardakta kalıyor.
= “Bardağa dök” en sona gitmeli.
:::

## Belirsiz sözcükler

“Biraz tuz at”, “iyice pişir”, “şuraya git”: İnsan anlar, bilgisayar anlamaz. Biraz kaç gram? İyice kaç dakika? Algoritmada ölçülebilir söz kullan.

## Kâğıt uçak sınavı

Bir kâğıt uçağın katlanışını yazıyla anlat, çizim yok. Arkadaşın yalnız yazdıklarını yapsın, sen ağzını açma. Uçak uçmazsa hata onda değil, algoritmandadır. Hangi satırı değiştirirdin?
