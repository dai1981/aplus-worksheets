## Dua tawaran gaji
Perusahaan A: Rp4.000.000 per bulan pada tahun pertama, naik Rp300.000 setiap tahun. Perusahaan B: Rp4.000.000, naik 6% setiap tahun. Pada tahun ke-10, A membayar Rp6.700.000, B sekitar Rp6.758.000. Awalnya A menang, akhirnya B menyusul.

A adalah barisan **aritmetika** (ditambah tetap), B barisan **geometri** (dikali tetap).

## Suku ke-n
| | Aritmetika | Geometri |
| rumus | a + (n − 1)b | a × r^(n − 1) |
| suku tengah | {Uₙ₋₁ + Uₙ₊₁//2} | √(Uₙ₋₁ × Uₙ₊₁) |

Dari suku pertama ke suku ke-n hanya ada n − 1 langkah.

## Mengapa rumus jumlahnya begitu?
**Aritmetika.** Tulis deretnya maju dan mundur, lalu jumlahkan. Setiap pasangan bernilai a + Uₙ, dan ada n pasangan. Itu dua kali Sₙ, jadi Sₙ = {n//2}(a + Uₙ).

**Geometri.** Sₙ = a + ar + … + ar^(n − 1). Kalikan r: rSₙ = ar + … + arⁿ. Kurangkan, hampir semuanya saling menghapus: rSₙ − Sₙ = arⁿ − a. Jadi Sₙ = {a(rⁿ − 1)//r − 1}.

::: Deret geometri
? 3 + 6 + 12 + … sampai 8 suku
a = 3, r = 2
3 × (2⁸ − 1) = 3 × 255
= 765
:::

## Menjumlahkan tanpa akhir
8 + 4 + 2 + 1 + ½ + … Setiap suku menutup setengah dari sisa jarak ke 16.

!strip 8:8 4:4 2:2 1:1 ½:0.5 :0.5 / 16:16 | Setiap potongan menutup setengah dari sisanya

Kalau −1 < r < 1, maka rⁿ menuju nol dan S∞ = {a//1 − r}. Untuk r = 2 atau r = −1 jumlah tak hingganya **tidak ada**.

## Bola yang memantul
Jatuh dari 6 m, memantul {2/3} tinggi sebelumnya. Lintasan turun: 6 + 4 + {8/3} + … = 6 : {1/3} = 18 m. Lintasan naik: 4 + {8/3} + … = 12 m. Seluruhnya 30 m. Melupakan lintasan naik adalah kesalahan klasik.

## Dari jumlah ke suku
Sₙ = 2n² + 3n. Suku ke-n = Sₙ − Sₙ₋₁. U₁ = S₁ = 5, S₂ = 14, jadi U₂ = 9. Bedanya 4, sehingga Uₙ = 4n + 1.

## Desimal berulang
0,363636… = {36/100} + {36/10000} + … dengan r = {1/100}. Jumlahnya {0,36//0,99} = {4/11}.

## Karpet segitiga
Gambar segitiga sama sisi, hubungkan titik tengah sisinya, hapus yang di tengah. Ulangi pada tiga segitiga yang tersisa. Berapa segitiga setelah n langkah? Berapa bagian luas yang tersisa? Jumlahkan luas yang dihapus dengan deret tak hingga. Apa anehnya hasil itu?
