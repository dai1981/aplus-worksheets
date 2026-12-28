## Bus kota tanpa peta jalan
Lihat jalur bus ini. Panjang garisnya tidak sesuai jarak, dan letak titiknya dikira-kira saja. Yang benar hanyalah satu hal: **halte mana yang tersambung dengan halte mana**. Gambar seperti ini disebut graf.

!pic id_halte

## Kosakata yang perlu dihafal
| Istilah | Artinya | Pada bus |
| simpul | titik | halte |
| sisi | garis penghubung | ruas antara dua halte |
| derajat | banyak sisi di satu simpul | berapa ruas yang bertemu di halte |
| lintasan | urutan sisi | perjalananmu |
| siklus | lintasan yang kembali ke awal | jalur melingkar |

## Dua gambar, satu graf
!net A=50,40 B=150,40 C=100,130 D=250,40 E=350,40 F=300,130 A-B B-C A-C D-E E-F D-F 400x160 | Segitiga di kiri dan di kanan adalah graf dengan bentuk sambungan yang sama.

Kalau semua simpul digeser tetapi sambungannya tetap, grafnya tidak berubah. Jangan tertipu oleh gambarnya. Buatlah daftar tetangga, lalu bandingkan daftarnya.

## Rahasia jumlah derajat
Setiap sisi punya dua ujung. Ketika kamu menghitung derajat semua simpul, setiap sisi terhitung dua kali.

::: Salaman di hari raya
? Enam sepupu berkumpul dan setiap orang bersalaman satu kali dengan setiap orang lain. Ada berapa salaman?
Setiap orang bersalaman dengan 5 orang: derajatnya 5.
Jumlah derajat 6 × 5 = 30.
Setiap salaman terhitung dua kali: 30 : 2 = 15.
= 15 salaman
:::

Akibatnya, jumlah derajat **selalu genap**. Kalau hitunganmu ganjil, pasti ada sisi yang terlewat.

## BFS: seperti riak di kolam
Lempar batu ke kolam. Riaknya sampai dulu ke yang dekat, baru ke yang jauh. BFS bekerja seperti itu dengan bantuan antrean.

!net A=50,80 B=140,30 C=140,130 D=240,30 E=240,130 F=330,80 A-B A-C B-D C-E D-F E-F 380x160 | Mulai dari A.

| Langkah | Dikunjungi | Antrean |
| 1 | A | B, C |
| 2 | B | C, D |
| 3 | C | D, E |
| 4 | D | E, F |

Tandai simpul **ketika masuk antrean**, bukan ketika keluar. Kalau tidak, F masuk dua kali: lewat D dan lewat E.

Dari A ke F diperlukan 3 sisi. BFS menjamin tidak ada jalan dengan sisi lebih sedikit. Tetapi ingat: sisi paling sedikit belum tentu **waktu** paling singkat. Untuk itu setiap sisi harus diberi bobot, dan itu akan kamu pelajari di kelas 11.

## Garis berarah
“Mengikuti” di media sosial tidak selalu dibalas. Kamu mengikuti seorang penyanyi, tetapi ia tidak mengikutimu. Sisi seperti ini digambar dengan panah. Pertemanan yang harus disetujui kedua pihak digambar tanpa panah.

## Bisakah digambar tanpa mengangkat pensil?
Gambar sebuah amplop: persegi dengan dua diagonal dan segitiga di atasnya. Bisakah kamu menggambarnya tanpa mengangkat pensil dan tanpa mengulang garis? Hitung simpul yang derajatnya ganjil. Kalau ada 0 atau 2, bisa. Kalau lebih, tidak mungkin. Coba buat gambar sendiri yang mustahil, lalu tantang temanmu.
