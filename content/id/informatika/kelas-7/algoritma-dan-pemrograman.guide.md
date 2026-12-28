## Program pertama yang mengambil keputusan
Mesin parkir di mal tidak bertanya kepada siapa pun. Ia menghitung jam, memilih tarif, dan mengulanginya untuk setiap mobil. Tiga hal itu adalah tiga struktur dasar pemrograman.

!chart Mulai ; /Baca_umur ; ?umur_<_12 => Tiket_anak => Tiket_dewasa ; Selesai | Belah ketupat selalu punya dua jalan keluar.

## Runtutan: urutannya berarti
```py
harga = 5000
harga = harga + 1000
harga = harga * 2
print(harga)
---
12000
```

Tukar baris kedua dan ketiga, hasilnya menjadi 11.000. Komputer membaca dari atas ke bawah, satu baris setiap kali.

## Percabangan: hanya satu jalan yang diambil
```py
umur = 11
if umur < 5:
    print("gratis")
elif umur < 12:
    print("tiket anak")
else:
    print("tiket dewasa")
---
tiket anak
```

Python berhenti pada kondisi **pertama** yang benar. Karena itu urutan kondisinya penting. Kalau `umur < 12` ditulis paling atas, balita pun ikut membayar tiket anak.

Bagian yang menjorok ke dalam disebut indentasi. Bagi Python, indentasi bukan hiasan: itulah tanda baris mana yang ikut di dalam `if`.

## Batas yang menipu
“Diskon untuk belanja **paling sedikit** Rp50.000.” Apakah belanja tepat Rp50.000 mendapat diskon? Ya. Jadi tulis `>=`, bukan `>`.

| Kalimat | Tanda |
| lebih dari 10 | > |
| paling sedikit 10 | >= |
| kurang dari 10 | < |
| paling banyak 10 | <= |

Selalu uji program dengan angka yang **tepat di batas**.

## Perulangan for: jumlahnya sudah diketahui
```py
for i in range(3):
    print("ketukan", i)
---
ketukan 0
ketukan 1
ketukan 2
```

`range(3)` memberi tiga nilai, mulai dari 0. Tiga nilai, bukan sampai tiga.

## Perulangan while: berhenti kalau syaratnya habis
```py
tabungan = 0
minggu = 0
while tabungan < 50000:
    tabungan = tabungan + 15000
    minggu = minggu + 1
print(minggu, tabungan)
---
4 60000
```

Kita tidak tahu sejak awal perlu berapa minggu, jadi `while` lebih cocok. Kalau baris yang menambah tabungan terlupa, perulangan ini tidak akan pernah selesai.

::: Menelusuri dengan tabel
? Berapa kali blok di dalam while tadi dijalankan, dan mengapa bukan 3 kali?
Setelah 3 minggu tabungannya 45.000. Itu masih kurang dari 50.000.
Jadi blok dijalankan sekali lagi.
= 4 kali
:::

## Dalam bentuk blok
```blocks
ulangi 4 kali
  maju 50 langkah
  putar 90 derajat
| Program ini menggambar persegi. Apa yang harus diubah supaya menjadi segitiga sama sisi?
```

Untuk segitiga: ulangi 3 kali dan putar 120 derajat, sebab satu putaran penuh 360 derajat dibagi tiga.

## Program di pagi hari
Tulis kegiatan pagimu sebagai algoritma. Pakailah paling sedikit satu “jika” (jika hujan…) dan satu “ulangi” (ulangi sampai…). Lalu gambar diagram alirnya. Bagian mana yang paling sering membuatmu terlambat?
