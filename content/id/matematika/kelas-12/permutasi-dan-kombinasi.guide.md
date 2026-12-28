## Podium atau regu?
Dari 8 pelari dipilih 3. Kalau untuk emas, perak, perunggu, urutannya **penting**: 8 × 7 × 6 = 336. Kalau untuk regu estafet tanpa jabatan, susunan ABC, ACB, BAC, BCA, CAB, CBA adalah regu yang sama. Bagi dengan 6: 56.

| | Permutasi | Kombinasi |
| urutan | penting | tidak |
| rumus | {n!//(n − r)!} | {n!//r!(n − r)!} |
| contoh | ketua dan wakil | dua perwakilan |

Ujilah dengan menukar dua anggota. Kalau hasilnya **berbeda**, pakai permutasi.

## Kembaran tersembunyi
C(10, 7) = C(10, 3) = 120. Memilih 7 yang ikut sama dengan memilih 3 yang tinggal. Hitunglah yang lebih kecil.

## Pascal
!draw 300 130 ; t 150 16 "1" 14 ; t 134 38 "1" 14 ; t 166 38 "1" 14 ; t 118 60 "1" 14 ; t 150 60 "2" 14 ; t 182 60 "1" 14 ; t 102 82 "1" 14 ; t 134 82 "3" 14 ; t 166 82 "3" 14 ; t 198 82 "1" 14 ; t 86 104 "1" 14 ; t 118 104 "4" 14 ; t 150 104 "6" 14 G ; t 182 104 "4" 14 ; t 214 104 "1" 14

C(4, 2) = 6 adalah jumlah dua bilangan di atasnya, 3 + 3. Alasannya: regu yang memuat Ani ditambah regu yang tidak memuat Ani. Angka-angka ini juga menjadi koefisien (a + b)⁴.

::: Regu bersyarat
? Dari 6 putra dan 5 putri dipilih 4 orang, tepat 2 putri
Putri: C(5, 2) = 10
Putra: C(6, 2) = 15
= 150 cara
:::

Untuk “paling sedikit 1 putri”: semua dikurangi tanpa putri, C(11, 4) − C(6, 4) = 330 − 15 = 315. Memilih satu putri dulu lalu tiga orang bebas akan menghitung regu yang sama **berkali-kali**.

## Huruf yang sama
KATAK: 5 huruf, K dua kali, A dua kali. {5!//2! × 2!} = 30. Pembagian menghapus pertukaran yang tidak terlihat.

## Melingkar
Enam orang mengelilingi meja bundar: (6 − 1)! = 120. Setiap susunan bisa diputar enam kali tanpa berubah. Untuk gelang yang bisa **dibalik**, bagi lagi dengan 2.

## Jalan di kota berpetak
Dari pojok kiri bawah ke titik 4 petak ke kanan dan 3 ke atas tanpa mundur: susun 7 langkah, 3 di antaranya ke atas. C(7, 3) = 35 rute.

## Peluang dengan kombinasi
Lima kartu diambil dari 52. Peluang semuanya hati: C(13, 5) : C(52, 5) = 1.287 : 2.598.960 ≈ 0,0005.

## Satu truk pasir
Dalam permainan memilih 6 dari 45 angka ada C(45, 6) = 8.145.060 kemungkinan. Bandingkan: kalau setiap kemungkinan sebutir pasir, taksir beratnya. Kalau satu tebakan Rp10.000, berapa biaya membeli semuanya? Tulis surat pendek kepada seseorang yang yakin “sebentar lagi pasti kena”.
