## Menjumlah dengan dua angka saja
Aturannya sama dengan penjumlahan bersusun biasa. Hanya saja, kita menyimpan ketika mencapai **dua**, bukan sepuluh.

| Yang dijumlahkan | Hasil | Simpan |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 | 1 | 1 |

::: 0110 ditambah 0111
? Jumlahkan 0110₂ dan 0111₂.
Kolom 1: 0 dan 1 menjadi 1.
Kolom 2: 1 dan 1 menjadi 0, simpan 1.
Kolom 3: 1, 1, dan simpanan menjadi 1, simpan 1.
Kolom 4: 0, 0, dan simpanan menjadi 1.
= 1101₂, dan memang 6 + 7 = 13
:::

## Bagaimana menulis tanda minus?
Memori hanya punya 0 dan 1. Tidak ada tempat untuk tanda minus. Gagasan pertama, memakai satu bit sebagai tanda, menimbulkan dua macam nol dan penjumlahan yang rumit.

Gagasan yang lebih cerdik datang dari penghitung kilometer lama. Mundurkan satu dari 000 dan muncullah 999. Jadi 999 bisa mewakili −1. Dalam 8 bit, satu sebelum 00000000 adalah 11111111. Itulah −1.

!draw 340 200 ; o 170 100 70 W ; t 170 22 "0000 = 0" 14 G ; t 288 62 "0001 = 1" 14 K ; t 290 104 "0010 = 2" 14 K ; t 170 192 "1000 = −8" 14 R ; t 52 62 "1111 = −1" 14 R ; t 50 104 "1110 = −2" 14 R ; t 284 150 "0111 = 7" 14 K ; > 170,100 170,42 O "" | Lingkaran 4 bit. Bergerak searah jarum jam berarti ditambah satu. Setelah 7 langsung −8.

## Bit pertama bernilai negatif
Ada cara membaca tanpa membalik apa pun. Dalam 8 bit, tempat paling kiri bernilai **−128**, sisanya tetap positif.

| −128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 |

−128 + 64 + 32 + 8 + 4 = −20.

Untuk memeriksa, pakai cara membalik: 20 adalah 00010100, dibalik 11101011, tambah 1 menjadi 11101100. Cocok.

## Pengurangan menjadi penjumlahan
Komputer tidak memerlukan rangkaian pengurangan. 9 − 5 dihitung sebagai 9 + (−5):

- 9 adalah 00001001
- −5 adalah 11111011
- jumlahnya 1 00000100

Angka 1 di depan tidak muat dalam 8 bit dan dibuang. Tersisa 00000100, yaitu 4.

## Overflow: hasil yang mustahil
100 + 50 dalam 8 bit komplemen dua menghasilkan 10010110, yaitu −106. Dua bilangan positif memberi hasil negatif!

Cara mengenalinya: **kedua bilangan bertanda sama, tetapi hasilnya bertanda lain**. Kalau tandanya berbeda, overflow tidak mungkin terjadi. Bit yang terbuang di kiri *bukan* tanda overflow, seperti terlihat pada 9 − 5 tadi.

## Rentangnya tidak setimpal
Dengan 8 bit: −128 sampai 127. Negatifnya lebih banyak satu, karena nol mengambil satu tempat di sisi positif. Akibatnya −128 tidak punya pasangan. Coba balik dan tambah 1: kamu kembali ke −128.

## Menambah panjang bit
Untuk mengubah 4 bit menjadi 8 bit, salin **bit tandanya** ke kiri. 0101 menjadi 00000101. Tetapi 1101, yaitu −3, menjadi 11111101, bukan 00001101 yang berarti 13.

## Jam yang meloncat
Buat jam kertas dengan 16 posisi, dari 0000 sampai 1111. Tulis nilai komplemen duanya di samping setiap posisi. Lalu mainkan: temanmu menyebut penjumlahan, kamu memutar jarum. Kapan jarumnya melewati batas antara 7 dan −8? Itulah overflow.
