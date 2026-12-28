## Tiga struk, tiga harga
| Struk | Isi | Total |
| 1 | nasi, lauk, teh | 28.000 |
| 2 | 2 nasi, lauk, 2 teh | 38.000 |
| 3 | nasi, 2 lauk, teh | 46.000 |

Struk 3 dikurangi struk 1: satu lauk Rp18.000. Struk 2 dikurangi struk 1: nasi + teh = Rp10.000. Kita mentok! Ketiga struk tidak cukup membedakan nasi dan teh, karena keduanya **selalu muncul sama banyak**. Tiga persamaan belum tentu berarti satu jawaban.

## Turun satu anak tangga setiap kali
!flow tree=tiga_variabel ; plant=dua_variabel ; sprout=satu_variabel ; star=periksa | Setiap langkah membuang satu variabel

::: Sistem lengkap
? x + y + z = 6 (1); 2x − y + z = 3 (2); x + 2y − z = 2 (3)
(1) + (3): 2x + 3y = 8
(2) + (3): 3x + y = 5
y = 5 − 3x, jadi 2x + 15 − 9x = 8, x = 1
y = 2, lalu z = 6 − 1 − 2 = 3
= (1, 2, 3)
:::

Yang dibuang di **kedua** pasangan harus variabel yang sama, di sini z. Kalau pasangan pertama membuang z dan pasangan kedua membuang x, kamu masih punya tiga variabel.

## Memilih variabel yang dibuang
Cari yang koefisiennya 1 atau −1, atau yang tandanya berlawanan. Lima detik memilih menghemat lima menit menghitung.

## Bentuk yang simetris
x + y = 5, y + z = 7, x + z = 6. Jumlahkan ketiganya: 2(x + y + z) = 18, jadi jumlahnya 9. Kurangi setiap persamaan: z = 4, x = 2, y = 3.

## Arti geometrinya
Persamaan dengan tiga variabel adalah **bidang** di ruang. Tiga bidang bisa bertemu di satu titik (seperti pojok kamar), pada satu garis (seperti halaman buku), atau tidak bertemu sama sekali.

| Hasil akhir | Artinya |
| x = 1, y = 2, z = 3 | satu penyelesaian |
| 0 = 0 | tak terhingga banyak |
| 0 = 5 | tidak ada | <!--wrong-->

## Parabola melalui tiga titik
y = ax² + bx + c melalui (1, 2), (2, 3), (3, 6). Tiga titik memberi tiga persamaan: a + b + c = 2, 4a + 2b + c = 3, 9a + 3b + c = 6. Kurangkan berurutan: 3a + b = 1 dan 5a + b = 3, jadi a = 1, b = −2, c = 3.

## Memeriksa
Masukkan ke ketiga persamaan **semula**. Persamaan hasil eliminasi bisa saja sudah mengandung kesalahanmu.

## Campuran tiga bahan
Rancang camilan 100 g dari kacang, kismis, dan jagung dengan kandungan gula dan protein tertentu. Ambil data dari kemasan. Susun tiga persamaan dan selesaikan. Kalau salah satu hasilnya negatif, apa artinya bagi resepmu?
