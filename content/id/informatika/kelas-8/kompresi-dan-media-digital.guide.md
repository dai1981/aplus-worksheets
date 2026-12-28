## Mengapa foto di grup jadi buram?
Foto aslimu 4 MB. Setelah dikirim lewat aplikasi pesan, tinggal ratusan kB. Aplikasi mengecilkannya supaya cepat sampai dan hemat kuota. Sebagian detail dibuang, dan tidak bisa diminta kembali.

## Menghitung ukuran tanpa kompresi
Tiga faktor: lebar, tinggi, dan byte setiap piksel.

::: Foto untuk mading
? Gambar 800 × 600 piksel, RGB 3 byte. Berapa MB?
800 × 600 = 480.000 piksel.
480.000 × 3 = 1.440.000 byte.
= 1,44 MB
:::

Kalau lebar *dan* tinggi dilipatduakan, ukurannya menjadi **empat** kali, bukan dua kali.

## RLE, langkah demi langkah
RLE mencatat berapa kali warna yang sama muncul berturut-turut.

!pixel 00000000 01111110 01111110 00000000 | Baris pertama: 8 putih. Baris kedua: 1 putih, 6 hitam, 1 putih.

| Baris | Kode RLE | Karakter |
| PPPPPPPP | 8P | 2 |
| PHHHHHHP | 1P6H1P | 6 |
| PHPHPHPH | 1P1H1P1H1P1H1P1H | 16 |

Baris terakhir tidak ada di gambar. Ia menunjukkan bahwa RLE bisa membuat data **membengkak**. RLE bagus untuk logo dan gambar kartun, buruk untuk foto dedaunan.

## Lossless atau lossy?
Pertanyaan kuncinya: **apakah hasilnya harus persis sama?**

- Program, naskah, dan data nilai: satu huruf berubah sudah merusak. Pakai lossless.
- Foto liburan, lagu, dan video: mata dan telinga tidak merasakan sedikit perbedaan. Lossy cukup.

!flow deer=foto ; ice=JPEG ; frog=JPEG_lagi | Setiap kali JPEG disimpan ulang, sebagian detail dibuang lagi.

Karena itu simpan foto aslinya. Edit dari yang asli, jangan dari kiriman grup.

## Suara menjadi angka
Mikrofon mengukur getaran berkali-kali setiap detik. Banyaknya pengukuran disebut **laju sampel**. Setiap ukuran disimpan dengan sejumlah bit.

::: Rekaman pantun
? Rekaman mono 10 detik, 8.000 sampel per detik, 16 bit setiap sampel. Berapa kB?
10 × 8.000 = 80.000 sampel.
16 bit = 2 byte, jadi 80.000 × 2 = 160.000 byte.
= 160 kB
:::

Untuk stereo, kalikan lagi dengan dua karena ada saluran kiri dan kanan.

## Video: ribuan gambar
Satu detik video bisa berisi 30 gambar. Kalau setiap gambar 6 MB, satu detik saja sudah 180 MB. Tidak ada kuota yang cukup. Kompresi video menghemat dengan cara cerdik: ia hanya menyimpan **bagian yang berubah** dari satu gambar ke gambar berikutnya. Pembaca berita yang duduk diam lebih mudah dikecilkan daripada air terjun.

## Persen penghematan
File 5 MB menjadi 1 MB. Penghematannya bukan 20%, melainkan 80%: yang **hilang** 4 MB dari 5 MB. Bacalah soalnya, apakah yang ditanya sisa atau penghematannya.

## Laboratorium kompresi
Ambil satu foto. Simpan sebagai PNG, lalu sebagai JPEG kualitas tinggi dan kualitas rendah. Catat ukurannya. Perbesar bagian tepi benda pada JPEG kualitas rendah: apakah kamu melihat kotak-kotak kecil? Lalu kompres ketiganya ke ZIP. Mengapa ukurannya hampir tidak berkurang?
