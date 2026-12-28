## Menjumlahkan irisan tipis
Kecepatan 10 m/s selama 5 detik: jaraknya 50 m, yaitu luas persegi panjang di bawah grafik. Kalau kecepatannya berubah-ubah, iris grafiknya menjadi banyak persegi panjang tipis dan jumlahkan. Lambang ∫ adalah huruf S yang ditarik panjang, dari kata **summa**.

!graph 1 9 0.5:0.25 1:1 1.5:2.25 2:4 2.5:6.25 3:9 | Irisan di bawah y = x²: makin tipis, makin teliti

## Teorema yang menyatukan
Luasnya dari a sampai x, sebut L(x), bertambah sebesar f(x) kali selisih x yang kecil. Jadi laju pertambahan luas adalah **f(x) sendiri**: L′ = f. Karena itu luas bisa dihitung dengan antiturunan:

∫ₐᵇ f(x) dx = F(b) − F(a).

::: Menghitung
? ∫ dari 1 sampai 3 untuk (3x² − 2x)
F(x) = x³ − x²
F(3) = 27 − 9 = 18, F(1) = 0
= 18
:::

C tidak ditulis karena akan saling menghapus. Beri kurung pada F(a), terutama kalau negatif.

## Integral bukan selalu luas
∫ dari −2 sampai 2 untuk x³ adalah 0: bagian bawah dan atas saling menghapus. **Luas** daerahnya 4 + 4 = 8. Untuk luas, pecah di titik potong sumbu x dan ambil nilai positifnya.

## Luas antara dua kurva
!fn -1 3 -1 5 1 1 x^2 2*x .P,2,4 .O,0,0 | Daerah antara y = 2x dan y = x²

1. Titik potong: x² = 2x, x = 0 dan x = 2.
2. Yang di atas: uji x = 1, 2 > 1, jadi 2x.
3. ∫ dari 0 sampai 2 untuk (2x − x²) = [x² − {x³//3}] = 4 − {8/3} = {4/3}.

Atas dikurangi bawah tetap benar walaupun daerahnya berada di bawah sumbu x.

Untuk parabola dan garis ada pintasan {D√D//6a²}, D dari persamaan gabungannya. Di sini D = 4: {4 × 2//6} = {4/3}. Cocok.

## Sifat batas
| Sifat | Artinya |
| ∫ₐᵃ = 0 | irisan tanpa lebar |
| ∫ₐᵇ = −∫ᵇₐ | arah dibalik |
| ∫ₐᵇ + ∫ᵇ꜀ = ∫ₐ꜀ | perjalanan disambung |

## Nilai rata-rata fungsi
{1//b − a}∫ₐᵇ f(x) dx. Suhu, daya listrik, dan kecepatan rata-rata yang sebenarnya dihitung dengan cara ini, bukan dengan merata-ratakan awal dan akhir.

## Benda putar
Putar y = √x mengelilingi sumbu x dari 0 sampai 4. Setiap irisan adalah cakram dengan luas πy² = πx. Volumenya ∫πx dx = 8π. Irisan tipis, lagi-lagi.

## Luas daun
Letakkan daun di kertas berpetak 1 cm. Tentukan rumus parabola yang mendekati tepi atas dan bawahnya, lalu hitung luasnya dengan integral. Bandingkan dengan menghitung petak dan dengan menimbang guntingan kertas. Cara mana yang paling dekat, dan dari mana selisihnya?
