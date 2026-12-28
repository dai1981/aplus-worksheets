## Mencoba tanpa risiko
Bagaimana kalau pintu keluar stadion hanya dua? Bagaimana kalau hujan turun lima hari berturut-turut? Kita tidak mau mencobanya sungguhan. Karena itu dibuatlah tiruan di dalam komputer: sebuah **model** yang bisa dijalankan berkali-kali.

!pic id_simulasi

## Model selalu sengaja tidak lengkap
Untuk meramal banyaknya ikan di tambak, model tidak perlu tahu warna ikannya. Tetapi ia perlu tahu berapa yang lahir dan berapa yang dipanen. Tulislah selalu **anggapanmu**:

- Makanan selalu cukup.
- Tidak ada penyakit.
- Tidak ada ikan yang datang dari luar.

Kalau hasilnya jauh dari kenyataan, periksa anggapan itu lebih dulu.

## Linear dan eksponensial berdampingan
!trend 0 200 1000 hari_0:30 hari_1:60 hari_2:120 hari_3:240 hari_4:480 hari_5:960 | Kabar yang diteruskan: setiap hari menjadi dua kali lipat.

| Hari | Ditambah 30 | Dikali 2 |
| 0 | 30 | 30 |
| 1 | 60 | 60 |
| 3 | 120 | 240 |
| 5 | 180 | 960 |

Di hari pertama keduanya sama! Pertumbuhan eksponensial menipu karena awalnya terlihat biasa saja.

## Simulasi tambak
```py
ikan = 100
for bulan in range(1, 5):
    lahir = ikan * 20 // 100
    ikan = ikan + lahir - 10
    print(bulan, ikan)
---
1 110
2 122
3 136
4 153
```

**Parameternya** 20% dan 10 ekor. Ubah panen menjadi 20 ekor, dan banyaknya ikan tetap 100 selamanya. Ubah menjadi 25 ekor, dan tambaknya perlahan kosong. Satu bilangan kecil menentukan nasib seluruh tambak.

## Memasukkan kebetulan
```py norun
import random
kena = 0
for i in range(1000):
    if random.randint(1, 6) == 6:
        kena = kena + 1
print(kena / 1000)
```

Setiap kali dijalankan hasilnya sedikit berbeda, tetapi selalu di sekitar 0,17, yaitu {1/6}. Dengan 10 lemparan saja, hasilnya bisa 0 atau 0,4. Makin banyak percobaan, makin tenang hasilnya.

::: Antrean di kantin
? Setiap menit datang 4 siswa dan terlayani 3 siswa. Antrean awal kosong. Berapa panjangnya setelah 15 menit istirahat?
Setiap menit bertambah 4 − 3 = 1 siswa.
15 × 1 = 15.
= 15 siswa
:::

Satu penjual tambahan yang melayani satu siswa per menit sudah menghilangkan antrean itu.

## Seberapa bisa dipercaya?
**Validasi** berarti membandingkan hasil model dengan data nyata, misalnya data tahun lalu yang sudah diketahui. Model cuaca diperiksa seperti ini setiap hari. Ramalan esok hari cukup baik, ramalan dua minggu lagi sangat tidak pasti, karena kesalahan kecil di awal terus membesar.

## Simulasi penularan dengan kertas
Satu siswa memegang kartu merah. Setiap putaran, setiap pemegang kartu merah memberi kartu merah kepada dua orang acak. Yang sudah punya kartu tidak bertambah. Catat banyaknya pemegang kartu setiap putaran. Mengapa pertumbuhannya melambat di akhir? Ulangi dengan aturan “hanya memberi kepada satu orang”.
