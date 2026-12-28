## Memasak untuk hajatan
Satu orang memasak untuk 500 tamu perlu berhari-hari. Dengan sepuluh orang, sayuran selesai dipotong dalam sejam. Tetapi nasi tetap harus ditanak sampai matang, dan tidak menjadi sepuluh kali lebih cepat walaupun ditunggui sepuluh orang.

Komputer menghadapi hal yang sama. Sebagian pekerjaan bisa dibagi, sebagian tidak.

## Bisa dibagi atau tidak?
Tanyakan: **apakah bagian ini memerlukan hasil bagian lain?**

| Pekerjaan | Bisa bersamaan? | Alasannya |
| mengecilkan 1.000 foto | ya | setiap foto berdiri sendiri |
| menghitung suara di 50 TPS | ya | lalu dijumlahkan |
| Fibonacci satu per satu | tidak | perlu dua nilai sebelumnya |

## Menghitung waktunya
!draw 340 150 ; r 20 30 60 26 O ; r 80 30 240 26 B ; t 50 48 "10" 13 K ; t 200 48 "120" 13 K ; t 170 20 "satu prosesor: 130 detik" 13 K ; r 20 84 60 26 O ; r 80 84 60 14 B ; r 80 98 60 14 B ; r 80 112 60 14 B ; r 80 126 60 14 B ; t 50 102 "10" 13 K ; t 240 110 "empat prosesor: 40 detik" 13 K | Jingga: harus berurutan. Biru: dibagi empat, 120 : 4 = 30 detik.

::: Rapor satu sekolah
? Membaca data memerlukan 5 detik dan harus berurutan. Mencetak 600 rapor memerlukan 240 detik dan bisa dibagi. Berapa lama dengan 8 prosesor? Berapa percepatannya?
Bagian yang dibagi: 240 : 8 = 30 detik.
Seluruhnya: 5 + 30 = 35 detik.
Tanpa pembagian: 5 + 240 = 245 detik, dan 245 : 35 = 7.
= 35 detik, 7 kali lebih cepat
:::

Percepatannya 7, bukan 8. Lima detik di awal menahannya.

## Batas yang tidak bisa ditembus
Kalau bagian berurutannya 5 detik, waktu totalnya **tidak akan pernah** kurang dari 5 detik, walaupun kamu membeli seribu prosesor. Jadi sering lebih menguntungkan memperbaiki bagian berurutan daripada menambah prosesor.

## Masalah dua orang satu buku kas
Dua bendahara membaca saldo Rp100.000 pada saat yang sama. Yang satu menambah Rp20.000 dan menulis Rp120.000. Yang lain menambah Rp50.000 dan menulis Rp150.000. Satu setoran hilang!

Ini disebut **race condition**. Obatnya kunci: selama satu orang memegang buku kas, yang lain harus menunggu.

Kalau dua orang masing-masing memegang satu kunci dan saling menunggu kunci yang lain, keduanya diam selamanya. Namanya **deadlock**, seperti empat mobil yang saling mengunci di perempatan.

## Terdistribusi: banyak komputer yang berjauhan
Pada komputasi paralel, prosesor-prosesornya ada di satu mesin dan berbagi memori. Pada komputasi **terdistribusi**, komputernya terpisah dan harus saling mengirim pesan.

- Kalau satu komputer rusak, yang lain bisa melanjutkan.
- Tetapi mengirim data lewat jaringan memerlukan waktu.
- Salinan data di dua kota harus dijaga supaya tetap sama.

Mencari nama di mesin pencari melibatkan sangat banyak komputer sekaligus. Masing-masing memegang sebagian kecil dari daftarnya.

## Menghitung kacang bersama
Sediakan satu mangkuk kacang hijau. Ukur waktu satu orang menghitung semuanya. Lalu bagi ke dua, empat, dan delapan orang, termasuk waktu membagi dan menjumlahkan hasilnya. Buat grafiknya. Pada berapa orang waktunya mulai tidak berkurang lagi, dan mengapa?
