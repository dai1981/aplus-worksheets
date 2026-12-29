## “Beş” demek yetmiyor
Pilota “5 birim ilerle” denirse sorar: Neyin beşi, hangi yöne? Fizik bir sayıyı üç bilgiyle tamamlar: büyüklük, birim ve gerekiyorsa yön.
## Yedi temel, sayısız türetilmiş
| Temel nicelik | SI birimi | Sembolü |
| Uzunluk | metre | m |
| Kütle | kilogram | kg |
| Zaman | saniye | s |
| Sıcaklık | kelvin | K |
| Elektrik akımı | amper | A |
| Madde miktarı | mol | mol |
| Işık şiddeti | kandela | cd |
Ötekiler bunlardan kurulur: sürat m/s, kuvvet kg·m/s² (newton). Tuzak: Ağırlık türetilmiş, kütle temeldir. Litre ve °C günlük birimlerdir, SI temel birimi değildir.
## Skaler mi, vektörel mi?
Şu soruyu sor: “Nereye?” sorusu anlamlı mı? “3 kg nereye?” anlamsız → skaler. “20 N nereye?” anlamlı → vektörel.
| Skaler | Vektörel |
| kütle, zaman, sıcaklık, enerji, sürat, alınan yol | kuvvet, hız, ivme, yer değiştirme, ağırlık |
Yönü olan her şey vektör değildir. Sıcaklık “aşağı düştü” denir ama bir pusula yönü yoktur.
## Aynı doğrultuda
Aynı yönlü vektörler toplanır, zıt yönlüler çıkarılır. Eksi işareti “küçük” değil “ters yön” demektir: −8 N, büyüklüğü 8 olan ve seçtiğin yönün tersine bakan kuvvettir.
## İki toplama yöntemi, tek sonuç
**Uç uca ekleme:** İkincinin başını birincinin ucuna taşı, baştan sona çiz.
**Paralelkenar:** İkisini aynı noktadan başlat, paralelkenarı tamamla, köşegeni çiz.
!draw 380 190 ; > 40,150 160,150 B ; > 160,150 160,60 G ; > 40,150 160,60 O ; > 230,150 350,150 B ; > 230,150 230,60 G ; ~ 230,60 350,60 S 2 ; ~ 350,150 350,60 S 2 ; > 230,150 350,60 O ; t 100 178 "uç uca" 14 ; t 290 178 "paralelkenar" 14 | Turuncu ok iki çizimde de aynı bileşke
::: Kareli kâğıtta bileşke
? A vektörü 4 birim sağa, 1 birim yukarı; B vektörü 1 birim sola, 3 birim yukarı. A + B?
Sağ-sol: 4 − 1 = 3 birim sağ
Yukarı-aşağı: 1 + 3 = 4 birim yukarı
Büyüklük: √(3² + 4²) = 5
= 3 sağ, 4 yukarı; büyüklüğü 5 birim
:::
Kare sayarak bileşenlere ayırmak trigonometriye gerek bırakmaz. Programda da bu düzey yeterlidir.
## Bileşke en çok, en az kaç olur?
6 N ile 10 N: Aynı yönde 16 N, zıt yönde 4 N. Aradaki açı ne olursa olsun bileşke 4 ile 16 arasında kalır. 3 N çıkarsa çizimde hata vardır.
## Dört temel kuvvet
| Kuvvet | Menzil | Nerede iş başında? |
| Güçlü nükleer | çok kısa | protonları çekirdekte tutar |
| Elektromanyetik | sonsuz | sürtünme, kimyasal bağ, pusula |
| Zayıf nükleer | çok kısa | beta bozunması |
| Kütle çekim | sonsuz | elma, Ay, galaksi |
Kütle çekim en zayıfıdır ama hep çektiği için büyük ölçekte sahneyi o yönetir. Küçük bir mıknatıs, koca Dünya’nın çektiği ataşı kaldırır.
## Sınıfın haritası
Kapıdan masana üç ayrı yol çiz, her adımı bir ok yap. Üçünün de bileşkesi neden aynı çıkıyor? Bir arkadaşın yalnız bileşkeyi bilse masanı bulabilir mi, peki izlediğin yolu?
