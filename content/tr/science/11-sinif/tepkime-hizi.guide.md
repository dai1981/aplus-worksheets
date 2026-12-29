## Aynı demir, üç hız
Çivi aylarca paslanır, bulaşık teli bir gecede, ince demir tozu alevde kıvılcımla bir anda yanar. Madde aynı, **temas yüzeyi** farklı. Un değirmenlerindeki toz patlamaları da bu yüzdendir.
## Çarpışma yetmez
Tepkime için iki koşul: yeterli enerji **ve** uygun yön.
!draw 380 150 ; o 50 50 14 R ; o 78 50 14 B ; o 150 50 14 B ; > 96,50 128,50 O ; t 100 100 "uygun yön: etkin" 13 ; o 240 50 14 B ; o 268 50 14 R ; o 340 50 14 B ; > 286,50 318,50 O ; t 290 100 "ters yön: geri sekti" 13 | Mavi ile mavi buluşmalı
Oda sıcaklığında gaz tanecikleri saniyede milyarlarca kez çarpışır. Hepsi etkin olsaydı havadaki azot ile oksijen çoktan tepkimeye girerdi.
## Aktivasyon enerjisi: dağ geçidi
Bir vadiden ötekine geçmek için sırtı aşmalısın. Vadinin derinliği ΔH, sırtın yüksekliği Eₐ’dır. **Katalizör tünel açar**, vadilerin yerini değiştirmez.
| Etki | Eₐ | ΔH | k | Hız |
| Sıcaklık artar | aynı | aynı | artar | artar |
| Derişim artar | aynı | aynı | aynı | artar |
| Yüzey artar | aynı | aynı | artar | artar |
| Katalizör | düşer | aynı | artar | artar |
İleri Eₐ − geri Eₐ = ΔH. İleri 80, geri 120 ise ΔH = −40 kJ. Katalizör 30 düşürürse 50 ve 90 olur, fark yine −40.
## Ortalama hız
2N₂O₅ → 4NO₂ + O₂ tepkimesinde NO₂ oluşma hızı 0,04 mol/(L·s) ise O₂ dörtte biri: 0,01; N₂O₅’in tükenme hızı 0,02. Hangi maddenin hızı sorulduğuna bak.
!fn 0 10 0 1 1 0.2 exp(-0.35*x) 1-exp(-0.35*x) | Yatay zaman, dikey derişim: azalan giren, artan ürün; hız giderek düşer
## Hız denklemi deneyden çıkar
Katsayıya bakıp yazılmaz (tek basamaklı olduğu bilinmiyorsa).
| Deney | [A] | [B] | Hız |
| 1 | 0,1 | 0,1 | 2 |
| 2 | 0,2 | 0,1 | 4 |
| 3 | 0,1 | 0,2 | 8 |
::: Tabloyu çöz
? Hız denklemi ve toplam derece?
1 → 2: yalnız A 2 katı, hız 2 katı → derece 1
1 → 3: yalnız B 2 katı, hız 4 katı → derece 2
= Hız = k·[A]·[B]², toplam derece 3. A ve B’nin ikisi de 2 katına çıkarsa hız 2 × 4 = 8 katı olur.
:::
Derişimi değişince hız hiç değişmiyorsa derecesi 0’dır, denkleme yazılmaz.
Çok basamaklı tepkimede hızı **en yavaş** basamak belirler. Dört gişeli sınırda kuyruğu en yavaş memurun belirlemesi gibi.
## Yavaşlatmak da kimyadır
Buzdolabı her 10 °C düşüşte pek çok bozulma tepkimesini kabaca yarıya indirir. Vakumlu paket oksijeni azaltır, limon elmanın kararmasını yavaşlatır. Araçtaki katalitik dönüştürücü ise zehirli CO ve NO’yu hızla dönüştürür, platin gibi metaller içerir.
## Vitamin tableti yarışı
Efervesan tableti dört bardakta dene: bütün-soğuk, bütün-sıcak, ezilmiş-soğuk, ezilmiş-sıcak. Köpürmenin bitiş süresini ölç. Yüzeyin etkisi için hangi iki bardak, sıcaklık için hangi ikisi karşılaştırılır? Hangi etki daha büyük çıktı?
