## Kas kelas yang menghitung sendiri
Bendahara kelas menulis uang masuk di buku. Setiap kali ada yang membayar, ia menjumlahkan dari awal. Di lembar kerja, ia cukup mengetik angkanya. Jumlahnya berubah sendiri.

## Data belum tentu informasi
Deretan “36, 38, 38, 39, 37” hanyalah **data**. Setelah kamu tahu itu ukuran sepatu dan yang terbanyak 38, barulah menjadi **informasi**: panitia perlu memesan paling banyak sepatu nomor 38.

## Membaca alamat sel
Huruf kolom dulu, baru nomor baris: **C4**, bukan 4C. Titik dua dibaca “sampai”. Jadi **B2:B5** berarti empat sel, bukan dua: B2, B3, B4, B5.

::: Berapa sel?
? Berapa banyak sel dalam C3:C12?
12 − 3 = 9, lalu tambah 1 karena kedua ujungnya ikut.
= 10 sel
:::

## Lima fungsi yang paling sering dipakai
Kolom B berisi sampah yang terkumpul setiap hari, dalam kilogram.

| | A | B |
| 2 | Senin | 12 |
| 3 | Selasa | 9 |
| 4 | Rabu | 15 |
| 5 | Kamis | 8 |

- `=SUM(B2:B5)` → 44
- `=AVERAGE(B2:B5)` → 11
- `=MAX(B2:B5)` → 15
- `=MIN(B2:B5)` → 8
- `=COUNTIF(B2:B5;">10")` → 2, yaitu **banyaknya hari** yang lebih dari 10 kg

Yang terakhir sering keliru. COUNTIF tidak menjumlahkan 12 dan 15. Ia hanya menghitung ada berapa sel.

Pemisah di dalam rumus bisa titik koma atau koma, tergantung pengaturan bahasa aplikasinya. Kalau muncul pesan kesalahan, coba yang satunya.

## Menyalin rumus: siapa yang ikut bergeser?
Di D2 ada rumus `=B2*C2`. Tarik ke bawah, dan D3 otomatis berisi `=B3*C3`. Alamatnya bergeser. Ini **alamat relatif**.

Kadang kamu tidak mau alamatnya bergeser. Misalnya harga satu kilogram botol plastik ditulis sekali saja di F1. Kuncilah dengan tanda dolar: `=B2*$F$1`. Disalin ke mana pun, F1 tetap F1.

| Baris | Tanpa $ | Dengan $ |
| 2 | =B2*F1 | =B2*$F$1 |
| 3 | =B3*F2 (kosong!) | =B3*$F$1 |
| 4 | =B4*F3 (kosong!) | =B4*$F$1 |

Kalau hasil salinanmu tiba-tiba 0 semua, periksa tanda dolarnya.

## Angka yang diam-diam menjadi teks
Kalau kamu mengetik “12 kg” di dalam sel, itu teks. SUM akan melewatinya. Ketik angkanya saja, lalu tulis satuannya di judul kolom: “Sampah (kg)”.

## Memilih grafik
- Membandingkan kelas 7A, 7B, 7C → diagram batang.
- Melihat perubahan dari Senin sampai Jumat → diagram garis.
- Melihat bagian dari seluruh sampah → diagram lingkaran.

!graph 5 15 Senin:12 Selasa:9 Rabu:15 Kamis:8 | Rabu paling tinggi. Mungkinkah karena ada kegiatan di sekolah?

## Penelitian kecil
Catat selama lima hari: berapa gelas air yang kamu minum? Masukkan ke lembar kerja, hitung rata-ratanya, dan buat satu grafik. Tulis satu kalimat informasi yang **tidak** terlihat kalau orang hanya membaca angkanya.
