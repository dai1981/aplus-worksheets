## Rumah, cat, dan listrik
HTML adalah dinding dan ruangannya. CSS adalah cat dan perabotnya. JavaScript adalah listriknya. Rumah tanpa cat masih bisa dihuni. Karena itu mulailah selalu dari HTML yang masuk akal.

!pic id_halamanweb

## Halaman lengkap yang kecil
```html
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <title>Batik Mbak Rina</title>
  <link rel="stylesheet" href="gaya.css">
</head>
<body>
  <h1>Batik Tulis</h1>
  <p>Dibuat di <a href="lasem.html">Lasem</a>.</p>
  <img src="kawung.jpg" alt="Kain batik motif kawung cokelat">
</body>
</html>
```

Yang ada di `head` tidak tampil di halaman, tetapi dibaca peramban dan mesin pencari. Atribut `alt` dibacakan kepada pengguna tunanetra dan muncul kalau gambarnya gagal dimuat.

## CSS: siapa, apa, berapa
```text
h1       { color: #7a3b12; font-size: 32px; }
.harga   { font-weight: bold; }
#keranjang { position: fixed; }
```

| Penulisan | Memilih |
| h1 | semua judul utama |
| .harga | semua elemen dengan class="harga" |
| #keranjang | satu elemen dengan id itu |

Kalau aturannya bertentangan, id lebih kuat daripada class, dan class lebih kuat daripada nama tag. Kalau sama kuat, yang **ditulis belakangan** menang.

::: Berapa lebar kotaknya?
? Lebar isi 200 px, padding 20 px di setiap sisi, garis tepi 5 px di setiap sisi. Berapa lebar seluruhnya dengan perhitungan bawaan?
Padding kiri dan kanan: 2 × 20 = 40.
Garis tepi kiri dan kanan: 2 × 5 = 10.
200 + 40 + 10 = 250.
= 250 px
:::

Dengan `box-sizing: border-box`, lebar 200 px sudah termasuk padding dan garis tepi.

## Satu halaman untuk semua layar
Kebanyakan pengunjung memakai ponsel. Rancang dulu untuk layar sempit, lalu tambahkan aturan untuk layar lebar. Pakailah ukuran yang lentur, seperti persen, dan pastikan tombolnya cukup besar untuk ibu jari.

## Percakapan dengan server
!pic id_http

| Kode | Artinya |
| 200 | berhasil |
| 301 | pindah alamat untuk selamanya |
| 403 | dilarang |
| 404 | tidak ditemukan |
| 500 | servernya bermasalah |

Hafalkan angka depannya: **4** kesalahan di pihak peminta, **5** di pihak server.

**GET** menaruh datanya di alamat, jadi terlihat di riwayat peramban. Kata sandi tidak boleh dikirim dengan GET. Untuk itu ada **POST**, tentu lewat HTTPS.

## Di peramban atau di server?
Memeriksa apakah formulir kosong bisa dilakukan JavaScript di peramban. Cepat dan nyaman. Tetapi pengguna bisa mematikannya. Karena itu harga, hak akses, dan saldo **selalu diperiksa lagi di server**. Jangan pernah mempercayai data hanya karena datang dari halamanmu sendiri.

## Mengingat pengunjung
HTTP tidak punya ingatan. Setiap permintaan berdiri sendiri. **Cookie** adalah catatan kecil yang dititipkan server di peramban, supaya keranjang belanjamu tidak hilang. Cookie dari pihak ketiga bisa mengikuti kebiasaanmu di banyak situs, dan kamu boleh menolaknya.

## Halaman yang bisa dipakai semua orang
- Kontras warna huruf dan latarnya cukup.
- Semua bisa dicapai dengan tombol Tab.
- Tautan bertuliskan “Lihat jadwal”, bukan “klik di sini”.
- Informasi tidak hanya disampaikan dengan warna.

## Situs untuk orang yang kamu kenal
Buat halaman untuk usaha atau kegiatan seseorang di sekitarmu: satu judul, satu foto dengan alt, tiga informasi terpenting, dan cara menghubungi. Uji di ponsel, lalu matikan gambarnya. Apakah pengunjung masih mendapat yang ia perlukan?
