## Data seribu orang
Tinggi seribu siswa tidak mungkin ditulis satu per satu. Kelompokkan: 150–154, 155–159, … Kita mendapat gambaran, tetapi kehilangan nilai aslinya. Karena itu semua hasil dari tabel seperti ini adalah **taksiran**.

| Kelas | f | Titik tengah | F kumulatif |
| 40–49 | 4 | 44,5 | 4 |
| 50–59 | 11 | 54,5 | 15 |
| 60–69 | 10 | 64,5 | 25 |
| 70–79 | 9 | 74,5 | 34 |
| 80–89 | 6 | 84,5 | 40 |

## Batas dan tepi
Kelas 60–69 berisi nilai yang dibulatkan, jadi sebenarnya dari 59,5 sampai 69,5. Tepi bawahnya **59,5**, panjang kelasnya 10, bukan 9.

## Rata-rata
Anggap semua anggota kelas berada di titik tengah.

(4 × 44,5 + 11 × 54,5 + 10 × 64,5 + 9 × 74,5 + 6 × 84,5) : 40 = 2.600 : 40 = 65.

Dengan rata-rata sementara 64,5: selisihnya −20, −10, 0, 10, 20. Jumlah f × d = −80 − 110 + 0 + 90 + 120 = 20. Lalu 64,5 + 20 : 40 = 65. Bilangannya jauh lebih kecil.

## Median sebagai perjalanan
Data ke-20 berada di kelas 60–69. Sebelum kelas ini sudah ada 15 data. Kita perlu 5 dari 10 data di dalamnya: **setengah** perjalanan melintasi kelas selebar 10.

::: Median
? n = 40, F = 15, f = 10, p = 10
59,5 + {20 − 15//10} × 10
= 59,5 + 5
= 64,5
:::

Rumusnya hanyalah kalimat itu: tepi bawah ditambah bagian perjalanan. Kuartil memakai data ke-10 dan ke-30.

## Modus
Kelas modus 50–59. d₁ = 11 − 4 = 7, d₂ = 11 − 10 = 1. Modusnya 49,5 + {7/8} × 10 = 58,25. Mendekati kelas sebelah kanan, karena tetangganya yang kanan lebih tinggi.

## Histogram dan ogive
!graph 2 12 40-49:4 50-59:11 60-69:10 70-79:9 80-89:6 | Frekuensi setiap kelas

Histogram memakai tepi kelas, sehingga batangnya berimpit. Ogive menggambarkan frekuensi kumulatif pada tepi **atas**: median terbaca di tinggi 20.

## Memilih banyak kelas
Terlalu sedikit kelas menyembunyikan bentuk data, terlalu banyak membuatnya bergerigi. Aturan kasar 1 + 3,3 log n menyarankan sekitar 6 kelas untuk 40 data.

## Berapa kehilangannya?
Ambil 40 data sungguhan, misalnya tinggi atau waktu perjalanan. Hitung mean dan median aslinya. Kelompokkan dengan panjang kelas 5, lalu 10, dan hitung lagi. Seberapa jauh taksirannya? Apakah batas awal kelas yang berbeda mengubah modusnya?
