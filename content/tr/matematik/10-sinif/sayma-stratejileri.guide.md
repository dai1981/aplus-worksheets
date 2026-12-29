## Listelemeden saymak
3 çorba, 4 ana yemek, 2 tatlı: her çorba 4 yemekle, her ikili 2 tatlıyla: 3 × 4 × 2 = 24 menü. “Bir şey yiyeceğim, çorba **ya da** tatlı” ise 3 + 2 = 5.

!pic tr_agac | 2 × 3: altı uç, altı kahvaltı

**Ve → çarp, ya da → topla** (seçenekler çakışmıyorsa).

## Sıra önemli mi?
Üç kişi: Ada, Bora, Can. Başkan–yardımcı seçimi: Ada–Bora ile Bora–Ada farklı → 6. İki kişilik temizlik ekibi: aynı → 3.

| | Sıra önemli | Sıra önemsiz |
| Soru dili | sırala, görev ver, şifre | seç, ekip, el sıkışma |
| Sayı | P(n, r) = {n!//(n − r)!} | C(n, r) = {P(n, r)//r!} |
| 8’den 3 | 336 | 56 |

336’yı neden 3! = 6’ya böldük? Her ekip, içindeki 6 farklı dizilişle altı kez sayılmıştı.

Sınama sorusu: iki elemanı yer değiştir, **yeni** bir sonuç oldu mu?

## Kısıtı önce yerleştir
::: Çift sayı
? 0, 1, 2, 3, 4 ile rakamları farklı üç basamaklı kaç çift sayı?
Son basamak 0: 4 × 3 = 12
Son 2 ya da 4: 2 × 3 × 3 = 18 (baş 0 olamaz)
= 30
:::

0’ı öbürleriyle aynı torbaya koyan 36 bulur. Zor basamak önce!

::: Yan yana
? 6 kişi sıraya girecek, Elif ile Deniz yan yana.
İkisini bir blok say: 5!
Blok içi 2
= 240. Yan yana **olmasın**: 720 − 240 = 480
:::

## Tekrarlı harfler
ANKARA: 6 harf, üç A. A’ları yer değiştirmek yeni sözcük vermez: 6! ÷ 3! = 120.

## Seçim incelikleri
C(n, r) = C(n, n − r): gidenleri seçmek, kalanları seçmektir. C(10, 8) yerine C(10, 2) = 45 hesapla.

“En az bir kız”: 5 kız, 4 erkekten 3 kişi → C(9, 3) − C(4, 3) = 84 − 4 = 80. Bir kızı seçip kalan 8’den 2 almak (5 × 28 = 140) aynı ekipleri **birkaç kez** sayar.

## Izgara yolları
4 sağa 3 yukarı gideceksin: SSSSYYY dizilişi → C(7, 3) = 35 yol. Yol sorusu, gizli bir kombinasyon.

## Pascal’ın kenarında
Belli bir kişiyi düşün: ekipte ya var ya yok. C(n, r) = C(n − 1, r − 1) + C(n − 1, r). Üçgenin her sayısı üstündeki ikinin toplamı. Harezmî’den sonra Ömer Hayyam ve Çinli matematikçiler de bu üçgeni biliyordu.

## Plaka hesabı
34 ABC 123 biçimindeki plakalarda (iki basamaklı il, üç harf, üç rakam) bir ilde en çok kaç araç olabilir? Kullanılan harf sayısını araştır, hesapla. İstanbul’un araç sayısıyla karşılaştır. Yetmiyorsa neden iki harf–dört rakamlı biçim de var? Toplam kapasiteyi toplama ve çarpmayla bul.
