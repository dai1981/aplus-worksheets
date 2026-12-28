## Satu dapur, banyak pesanan
Laptopmu punya beberapa inti CPU, tetapi menjalankan ratusan proses. Semuanya terasa berjalan bersamaan. Rahasianya, setiap proses mendapat giliran yang sangat pendek. Yang mengatur gilirannya adalah **penjadwal** di dalam sistem operasi.

!pic id_proses

Perhatikan: dari “menunggu”, sebuah proses tidak langsung berjalan. Ia harus kembali ke antrean **siap**.

## FCFS dan masalah truk besar
!pic id_gantt

P3 hanya perlu 1 ms, tetapi menunggu 8 ms di belakang dua tugas yang lebih panjang. Seperti pembeli satu botol air di belakang troli penuh.

## SJF: yang pendek dulu
| Algoritma | Urutan | Waktu tunggu | Rata-rata |
| FCFS | P1, P2, P3 | 0, 5, 8 | 4,33 |
| SJF | P3, P2, P1 | 0, 1, 4 | 1,67 |

Mengapa SJF selalu menang dalam rata-rata? Waktu tugas pertama ditunggu oleh **semua** yang di belakangnya. Karena itu yang pertama sebaiknya sependek mungkin.

Kelemahannya: kalau tugas pendek terus berdatangan, tugas panjang tidak pernah dilayani. Ini disebut **starvation**. Obatnya, prioritas dinaikkan sedikit demi sedikit selama menunggu.

## Round Robin langkah demi langkah
Kuantumnya 2 ms, tugasnya P1 = 5, P2 = 3, P3 = 1, dan semuanya datang pada waktu 0.

| Waktu | Berjalan | Sisa sesudahnya |
| 0–2 | P1 | 3 |
| 2–4 | P2 | 1 |
| 4–5 | P3 | selesai |
| 5–7 | P1 | 1 |
| 7–8 | P2 | selesai |
| 8–9 | P1 | selesai |

::: Waktu tunggu pada Round Robin
? Berapa lama P1 menunggu seluruhnya?
P1 selesai pada waktu 9 dan bekerja selama 5 ms.
Selebihnya ia menunggu: 9 − 5 = 4.
= 4 ms
:::

Rumus yang praktis untuk semua algoritma: **waktu tunggu = waktu selesai − waktu datang − lama kerja**. Pada Round Robin, menghitung hanya sampai mulai pertama kali menghasilkan angka yang terlalu kecil.

## Kuantum yang pas
- Terlalu besar: Round Robin menjadi sama saja dengan FCFS.
- Terlalu kecil: waktu habis untuk **berganti** proses. Setiap pergantian harus menyimpan isi register dan memuat yang baru.

## Tugas lain sistem operasi
- **Memori**: setiap program merasa punya memori sendiri, dan tidak bisa mengintip milik yang lain. Kalau RAM penuh, sebagian dipindahkan ke SSD, dan komputer terasa berat.
- **Berkas**: menyusun folder, mengatur siapa yang boleh membaca atau menulis.
- **Perangkat**: berbicara dengan printer lewat *driver*.
- **Pengguna**: membedakan akun biasa dan administrator.

Bekerja sehari-hari dengan akun biasa lebih aman. Malware yang masuk hanya mendapat hak yang sama kecilnya.

## Kebuntuan di perempatan
Program A memegang printer dan menunggu pemindai. Program B memegang pemindai dan menunggu printer. Keduanya menunggu selamanya: **deadlock**. Satu cara mencegahnya: semua program harus meminta perangkat dalam urutan yang sama.

## Mengamati laptopmu
Buka pengelola tugas di komputermu. Berapa proses yang berjalan? Mana yang memakai memori paling banyak? Buka lima tab peramban dan amati perubahannya. Lalu buat soal penjadwalan sendiri dengan empat tugas dan minta teman menghitung FCFS, SJF, dan Round Robin.
