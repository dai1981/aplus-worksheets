## Kuralı kim yazdı?

Programcı istenmeyen e-postaları ayırmak istiyor. Birinci yol: “BEDAVA geçiyorsa sil.” Dolandırıcı ertesi gün “B3DAVA” yazar ve kural çöker. İkinci yol: Modele on binlerce işaretlenmiş ileti göster, ayrımı kendisi çıkarsın.

| | Klasik program | Makine öğrenmesi |
| Verilen | veri + kural | veri + cevap |
| Çıkan | cevap | kural (model) |

Bu ünite seçmeli dersin konusudur; altıncı sınıfta gördüğün eğitim ve test verisinin üstüne kuruludur.

## Üç daire, iç içe

!draw 340 200 ; o 170 100 92 #dbe9f7 ; o 170 116 68 #bcd8f0 ; o 170 134 42 #8fbfe6 ; t 170 28 "yapay zekâ" 14 ; t 170 72 "makine öğr." 13 ; t 170 128 "derin" 14 ; t 170 146 "öğrenme" 14 | Her derin öğrenme makine öğrenmesidir, tersi doğru değil

**Derin öğrenme** çok katmanlı yapay sinir ağları kullanır. İlk katman çizgileri, sonraki köşeleri, daha sonrakiler göz ve kulak gibi parçaları yakalar.

## Tahminleri tabloya dök

Yüz e-postayı deneyelim. Gerçekte 20’si istenmeyen.

| | “istenmeyen” dedi | “temiz” dedi |
| gerçekten istenmeyen | 16 | 4 |
| gerçekten temiz | 6 | 74 |

::: Doğruluk ve hatalar
? Model kaç doğru yaptı, hangi yanlış daha kötü?
Doğru: 16 + 74 = 90, yani %90.
4 istenmeyen gelen kutusuna sızdı.
6 temiz ileti çöpe gitti; belki biri okuldan gelen önemli bir duyuruydu.
= Doğruluk %90. Hangi yanlışın ağır olduğuna sayı değil, kullanan insan karar verir.
:::

## Ezberleyen model

!trend 40 20 100 1:58 2:72 3:81 4:84 5:80 6:74 | Test doğruluğu: 4. turdan sonra düşüyor

Eğitim sürdükçe eğitim verisindeki başarı artar, ama bir yerden sonra **test** başarısı düşer. Model konuyu değil soruları ezberlemiştir. Buna aşırı öğrenme denir; en iyi durak burada dördüncü turdur.

## Sohbet robotu ne yapıyor?

Dil modeli, önceki sözcüklere bakıp sıradaki parçayı tahmin eder. “Ağaç yaşken…” yazınca “eğilir” demesi, cümleyi milyonlarca kez gördüğü içindir. Doğruluğu değil **olasılığı** arar. Bu yüzden var olmayan bir kitabı, sayfa numarasıyla birlikte, kendinden emin biçimde yazabilir.

## İyi istem dört parçadır

- **Rol ve amaç:** “8. sınıf öğrencisine anlat.”
- **Konu:** “Basınç, katılarda.”
- **Biçim:** “Üç örnek ve bir soru.”
- **Sınır:** “Formülü sonda ver.”

Adını, okulunu, başkasının fotoğrafını isteme ekleme.

## Yanlılık ve sorumluluk

Yalnız yetişkin sesiyle eğitilen asistan çocuğu anlamaz. Geçmişte hep erkek işe alınmışsa, bu veriden öğrenen model kadın adayları geri sıraya atabilir. Suçlu bilgisayar değildir: Veriyi seçen, sonucu denetlemeyen insandır.

## Yalan avı

Bir sohbet robotuna yaşadığın ilçenin tarihini sor. Cevaptaki her bilgiyi numaralandır, üçünü belediye ya da kütüphane kaynağından denetle. Doğru, yanlış, bulunamadı diye işaretle. Sonucunu sınıf tablosuna ekleyin: Yanlışlar en çok hangi tür bilgide çıktı?
