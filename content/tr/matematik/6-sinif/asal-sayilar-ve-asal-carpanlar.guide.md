## Eratosthenes’in eleği
İki bin yıldan uzun zaman önce Eratosthenes sayıları elemiş. Sen de yap: 1’den 50’ye kadar yaz, 1’i sil. 2’yi daire içine al, öbür katlarını çiz. 3’ü daire içine al, katlarını çiz. 5 ve 7 için de tekrarla. Çizilmeyenler **asal**.

2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47

50’ye kadar 15 asal kaldı. 11’e geçmeye gerek yok: 11 × 11 = 121, 50’yi aşıyor.

## 1 neden asal değil?
Asal sayının tam **iki** farklı böleni vardır. 1’in yalnız bir böleni var. 1’i asal saysaydık çarpanlara ayırma bitmezdi: 6 = 2 × 3 = 1 × 2 × 3 = 1 × 1 × 2 × 3…

2 ise tek çift asal. Öteki bütün çiftler 2’ye de bölünür.

## Asal görünen bileşikler
| Sayı | Gizli çarpan |
| 51 | 3 × 17 |
| 57 | 3 × 19 |
| 87 | 3 × 29 |
| 91 | 7 × 13 |

Tek ve 5 ile bitmiyor diye asal ilan etme. Önce rakam toplamına bak, sonra 7’yi dene.

## Çarpan ağacı
!tree 60 (6 (2, 3), 10 (2, 5)) | Yapraklar: 2, 2, 3, 5

60 = 2 × 2 × 3 × 5 = 2² × 3 × 5. Ağaca 4 × 15 ile başlasaydın? Dallar değişir, **yapraklar aynı** çıkar. Asal çarpanlar bir sayının parmak izi gibidir.

::: Bölerek
? 90’ı asal çarpanlarına ayır.
90 ÷ 2 = 45
45 ÷ 3 = 15
15 ÷ 3 = 5
5 ÷ 5 = 1, bitti.
= 2 × 3² × 5
:::

## İki soruyu ayır
“60’ın **asal çarpanları** nelerdir?” 2, 3 ve 5. “60’ı asal çarpanlarına **ayır**.” 2² × 3 × 5. Birinde liste, ötekinde bir çarpım isteniyor.

## Asal çarpandan bölene
2² × 3 × 5 yazımına bakıp 60’ın bölenlerini görebilirsin: içinden bazı parçaları seçip çarp. 2 × 5 = 10, 2² × 3 = 12, 3 × 5 = 15. 7 bölmez, çünkü içeride 7 yok.

## Asal avcıları
50 ile 100 arasındaki asalları ele. 10 tane bulman gerekiyor. Bulunca aralarındaki farklara bak: farkı yalnız 2 olan ikizler var mı? 100’e kadar kaç ikiz çift çıktı?
