## Apartemen dengan banyak pintu
Alamat IP menunjuk satu gedung. **Port** menunjuk satu pintu di dalamnya. Server yang sama bisa melayani web di pintu 443 dan surel di pintu lain, tanpa tertukar.

| Port | Layanan |
| 22 | SSH, masuk jarak jauh yang terenkripsi |
| 53 | DNS |
| 80 | HTTP |
| 443 | HTTPS |

## Empat lapisan, empat tanggung jawab
!pic id_lapisan

Kalau ada masalah, periksa dari bawah: kabelnya, alamat IP-nya, portnya, baru aplikasinya.

## Jabat tangan tiga langkah
Sebelum mengirim data, TCP menyapa dulu:

!flow deer=SYN ; bear=SYN-ACK ; owl=ACK | “Halo?” – “Halo, saya dengar.” – “Baik, mulai.”

Setelah itu setiap bagian dikonfirmasi. Yang tidak dikonfirmasi dikirim ulang. **UDP** langsung berbicara tanpa menyapa. Untuk panggilan video itu lebih baik: suara yang hilang setengah detik lalu tidak berguna kalau datang terlambat.

## Subnet: membelah satu blok
Sekolah mendapat 192.168.10.0/24. Lab, guru, dan tamu sebaiknya dipisah, supaya komputer tamu tidak bisa mengintip nilai.

/26 berarti 26 bit untuk jaringan dan 6 bit untuk host. Setiap subnet berisi 64 alamat, yaitu 2 pangkat 6. Bloknya mulai pada kelipatan 64:

| Subnet | Host yang bisa dipakai | Broadcast |
| 192.168.10.0 | .1 sampai .62 | .63 |
| 192.168.10.64 | .65 sampai .126 | .127 |
| 192.168.10.128 | .129 sampai .190 | .191 |
| 192.168.10.192 | .193 sampai .254 | .255 |

::: Di subnet mana 192.168.10.100/26?
? Cari alamat jaringan dan broadcast-nya.
Ukuran blok 64. Kelipatan 64 terbesar yang tidak melebihi 100 adalah 64.
Blok berikutnya mulai di 128, jadi broadcast-nya satu sebelumnya.
= jaringan 192.168.10.64, broadcast 192.168.10.127
:::

## Dari prefiks ke mask
!bits 11000000 | Bilangan terakhir pada /26: dua bit pertama menyala, 128 + 64 = 192.

Jadi mask /26 adalah 255.255.255.192. Cara cepat: **256 dikurangi ukuran blok**. 256 − 64 = 192.

Komputer menemukan jaringannya dengan operasi AND antara alamat dan mask. Kalau hasilnya sama dengan milik tujuan, paket dikirim langsung. Kalau berbeda, paket diserahkan ke **gateway**, yaitu router.

## Memilih prefiks menurut kebutuhan
Lab memerlukan 40 komputer. Cari pangkat dua yang paling kecil dan paling sedikit 42 (40 host ditambah dua alamat khusus). Itu 64, jadi 6 bit host dan /26. Dengan /27 hanya tersedia 30.

## Alamat privat dan NAT
Alamat 10.x.x.x, 172.16 sampai 172.31, dan 192.168.x.x dipakai ulang di mana-mana. Router menggantinya dengan alamat publik ketika paket keluar, dan mencatat port untuk mengembalikan jawabannya kepada perangkat yang benar. Namanya **NAT**.

## Merancang jaringan sekolah
Kamu mendapat 172.16.5.0/24. Rancang subnet untuk: lab (50 komputer), guru (25), dan perpustakaan (10). Mulailah dari yang **paling besar**. Tulis alamat jaringan, rentang host, broadcast, dan mask-nya. Berapa alamat yang masih tersisa untuk gedung baru?
