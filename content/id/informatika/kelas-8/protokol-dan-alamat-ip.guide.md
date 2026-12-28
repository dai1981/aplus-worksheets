## Aturan sebelum bicara
Ketika menelepon, kamu berkata “Halo?”, menunggu jawaban, lalu menyebut nama. Tidak ada yang memaksa, tetapi semua orang mengikutinya. Komputer juga perlu aturan seperti itu. Namanya **protokol**. Berkat protokol, ponsel buatan satu negara bisa berbicara dengan server buatan negara lain.

## Tiga petugas pos
| Protokol | Seperti | Tugasnya |
| IP | alamat pada amplop | mengantar ke tempat yang benar |
| TCP | tanda terima | memastikan semuanya sampai dan urut |
| HTTPS | amplop yang disegel | isinya tidak bisa dibaca di jalan |

!pic id_paket

## DNS, buku telepon internet
Manusia mengingat nama, komputer memakai bilangan. **DNS** menerjemahkannya. Kalau DNS bermasalah, kamu tidak bisa membuka situs dengan namanya, walaupun internetmu sebenarnya baik-baik saja.

!flow owl=nama_situs ; worm=DNS ; rock=alamat_IP ; tree=server | Penerjemahan terjadi sebelum halaman diminta.

## Memeriksa alamat IPv4
Aturannya hanya dua: **empat bilangan**, dan masing-masing **0 sampai 255**. Mengapa 255? Karena setiap bilangan disimpan dalam satu byte.

- 172.16.0.9 → sah
- 192.168.1.300 → tidak, 300 terlalu besar
- 10.0.1 → tidak, hanya tiga bilangan

Alamat yang diawali 192.168 atau 10 adalah alamat **privat**. Alamat itu dipakai ulang di jutaan rumah dan tidak terlihat dari luar. Di luar, seluruh rumahmu biasanya memakai satu alamat publik milik router.

## Apa arti /24?
Bagian depan alamat menunjukkan jaringannya, bagian belakang menunjukkan perangkatnya. Tanda /24 berarti 24 bit, yaitu tiga bilangan pertama, untuk jaringan.

!cells 192* 168* 5* 20! noidx | Hijau: jaringan. Jingga: perangkat.

::: Satu jaringan atau bukan?
? Apakah 192.168.5.20/24 dan 192.168.6.20/24 berada di jaringan yang sama?
Tiga bilangan pertama: 192.168.5 dan 192.168.6.
Bilangan ketiganya berbeda.
= tidak, keduanya harus lewat router
:::

Pada jaringan /24, bilangan terakhir punya 256 kemungkinan. Dua di antaranya sudah dipesan: 0 untuk nama jaringannya dan 255 untuk menyapa semua perangkat. Jadi paling banyak 254 perangkat.

## Membaca alamat web
!pic id_url

Bacalah nama domain **dari belakang**. Pada `bank.contoh.example`, pemiliknya adalah contoh.example, bukan bank. Penipu memanfaatkan orang yang hanya membaca kata pertama.

## Gembok tidak berarti jujur
HTTPS memastikan tidak ada yang menguping di jalan. Ia **tidak** memastikan bahwa pemilik situsnya orang baik. Situs palsu pun bisa memakai HTTPS. Jadi periksa gemboknya *dan* namanya.

## Alamatnya hampir habis
IPv4 hanya menyediakan sekitar 4,3 miliar alamat, lebih sedikit daripada penduduk dunia. **IPv6** memakai 128 bit dan ditulis dengan heksadesimal, misalnya 2001:db8::1. Persediaannya praktis tidak akan habis.

## Selidiki jaringanmu
Cari alamat IP perangkatmu di pengaturan wifi. Bandingkan dengan alamat milik teman yang memakai wifi yang sama. Bagian mana yang sama? Bagian mana yang berbeda? Lalu bandingkan dengan alamat di rumah. Jangan heran kalau angka-angkanya mirip!
