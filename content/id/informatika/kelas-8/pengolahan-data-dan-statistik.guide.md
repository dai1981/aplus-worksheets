## “Rata-rata uang saku Rp40.000”
Lima siswa mendapat uang saku per hari: Rp10.000, Rp10.000, Rp15.000, Rp15.000, dan Rp150.000. Rata-ratanya memang Rp40.000. Tetapi tidak seorang pun mendapat jumlah yang mendekati itu! Mengapa bisa begitu?

!banding A:10 B:10 C:15 D:15 E:150 | Dalam ribuan rupiah. Satu data menarik rata-ratanya jauh ke atas.

Data yang sangat berbeda ini disebut **pencilan**. Mediannya Rp15.000, dan itu menggambarkan kelompok ini dengan jauh lebih jujur.

## Memilih ukuran
| Pertanyaannya | Pakailah |
| Kalau dibagi rata, berapa bagian setiap orang? | rata-rata |
| Berapa nilai orang yang di tengah? | median |
| Ukuran kaus mana yang paling banyak dipesan? | modus |
| Seberapa lebar penyebarannya? | jangkauan |

Untuk memesan kaus, rata-rata ukuran tidak ada gunanya. Tidak ada kaus ukuran “M setengah”.

## Median kalau datanya genap
::: Enam lompatan
? Hasil lompat jauh dalam cm: 280, 310, 295, 330, 300, 285. Berapa mediannya?
Urutkan: 280, 285, 295, 300, 310, 330.
Dua yang di tengah: 295 dan 300.
(295 + 300) : 2 = 297,5.
= 297,5 cm
:::

Median boleh berupa nilai yang tidak ada dalam datanya.

## Rata-rata gabungan: jebakan klasik
Kelas A (20 siswa) rata-ratanya 80. Kelas B (30 siswa) rata-ratanya 70. Rata-rata seluruhnya **bukan** 75.

Jumlah nilai kelas A 20 × 80 = 1.600, kelas B 30 × 70 = 2.100. Totalnya 3.700 untuk 50 siswa, jadi 74. Kelas yang lebih besar menarik hasilnya lebih kuat.

## Dengan Python
```py
from statistics import mean, median, mode
data = [7, 8, 6, 8, 10, 8, 9]
print(mean(data), median(data), mode(data))
print(max(data) - min(data))
---
8 8 8
4
```

Di lembar kerja: `AVERAGE`, `MEDIAN`, `MODE`, lalu `MAX` dikurangi `MIN`.

## Grafik yang tidak berbohong, tetapi menipu
!draw 340 170 ; - 40,20 40,130 150,130 K 2 ; r 60 60 24 70 B ; r 104 30 24 100 B ; t 95 156 "mulai dari 90" 13 K ; - 200,20 200,130 310,130 K 2 ; r 220 36 24 94 G ; r 264 32 24 98 G ; t 255 156 "mulai dari 0" 13 K | Datanya sama. Di kiri bedanya tampak besar karena sumbunya tidak mulai dari nol.

Saat membaca grafik di berita, periksa tiga hal: angka awal pada sumbu, satuannya, dan jarak antartahun yang mungkin tidak sama.

## Menyaring sebelum menghitung
Data dari angket sering kotor. Ada yang menulis “15 thn”, ada yang mengosongkan, ada yang bercanda menulis 999. Periksa nilai terbesar dan terkecilnya dulu. Kesalahan paling sering ketahuan di sana.

## Statistik yang kamu buat sendiri
Tanyakan kepada 15 orang: berapa menit perjalananmu ke sekolah? Hitung rata-rata, median, dan modusnya. Lalu bayangkan ada siswa baru yang naik perahu selama 120 menit. Ukuran mana yang paling banyak berubah? Tulis kesimpulanmu dalam dua kalimat yang bisa dipahami orang yang tidak belajar statistik.
