## Tiga miliar detak setiap detik
Jantungmu berdetak sekitar 100.000 kali sehari. Prosesor 3 GHz berdetak tiga miliar kali dalam **satu detik**. Dalam satu detak, cahaya pun hanya menempuh sekitar 10 cm. Itulah sebabnya jarak di dalam komputer menjadi penting.

## Siklus yang tidak pernah berhenti
!pic id_register

Ikuti satu perintah, misalnya “tambahkan isi alamat 9”:

1. **Fetch.** Alamat di PC disalin ke MAR. Perintahnya datang lewat MDR. PC bertambah satu.
2. **Decode.** Unit kendali mengenali: ini penjumlahan, datanya di alamat 9.
3. **Execute.** Data diambil dan ALU menjumlahkannya dengan akumulator.

Lalu mulai lagi. Perintah **lompat** bekerja dengan mengubah isi PC. Dengan cara itulah if dan perulangan bisa ada.

## Perintah dan data tinggal serumah
Pada model **von Neumann**, program dan data disimpan di memori yang sama. Program menjadi mudah diganti: cukup muat yang baru. Kelemahannya, keduanya lewat bus yang sama dan harus bergantian.

!pic id_neumann

## Piramida memori
!pic id_piramida

Mengapa tidak membuat semuanya dari register saja? Karena harganya sangat mahal dan panas. Bayangkan sebaliknya:

| Memori | Kalau register = 1 detik… |
| cache | beberapa detik |
| RAM | beberapa menit |
| SSD | lebih dari sehari |

Perbandingan ini kira-kira saja, tetapi menunjukkan mengapa CPU berusaha keras supaya datanya sudah ada di cache.

## Mengapa cache berhasil?
Program cenderung memakai data yang **baru saja** dipakai dan data yang **berdekatan**. Menelusuri tabel baris demi baris biasanya lebih cepat daripada kolom demi kolom, karena baris disimpan berurutan.

::: Kena atau meleset?
? Mengambil dari cache memerlukan 2 ns, dari RAM 100 ns. Kalau 95% data ditemukan di cache, berapa rata-rata waktunya?
95% × 2 = 1,9 ns.
5% × 100 = 5 ns.
1,9 + 5 = 6,9.
= 6,9 ns
:::

Naikkan keberhasilannya menjadi 99%, dan rata-ratanya turun menjadi sekitar 3 ns.

## Berapa banyak memori yang bisa ditunjuk?
Dengan alamat 32 bit ada 2 pangkat 32 alamat. Kalau setiap alamat menunjuk satu byte, itu sekitar 4 GB. Karena itu komputer 32 bit tidak bisa memanfaatkan RAM yang lebih besar secara penuh. Komputer 64 bit tidak punya masalah ini.

## GHz bukan satu-satunya ukuran
Waktu menjalankan program bergantung pada tiga hal: banyaknya perintah, siklus per perintah, dan lamanya satu siklus. Prosesor 3 GHz yang memerlukan 2 siklus per perintah kalah dari prosesor 2 GHz yang hanya perlu 1 siklus.

Sejak pertengahan 2000-an, kecepatan clock hampir tidak naik lagi karena panasnya tidak tertahankan. Pembuat prosesor beralih ke **banyak inti**.

## Pipa perakitan
Mencuci, membilas, dan menjemur masing-masing 10 menit. Untuk empat ember, kamu tidak menunggu ember pertama selesai seluruhnya. Begitu ia dibilas, ember kedua mulai dicuci. Prosesor melakukan hal yang sama dengan fetch, decode, dan execute. Namanya **pipelining**.

## Menjadi CPU
Bagi peran: PC, unit kendali, ALU, akumulator, dan memori (kartu bernomor). Jalankan program: muat alamat 7, tambah alamat 8, simpan ke alamat 9, berhenti. Siapa yang paling sibuk? Siapa yang paling sering menunggu?
