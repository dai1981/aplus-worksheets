## Dua program yang sama-sama benar
Program Ani dan program Budi sama-sama menemukan nama ganda dalam daftar. Untuk 100 nama, keduanya selesai dalam sekejap. Untuk satu juta nama, program Ani selesai dalam beberapa detik, program Budi belum selesai setelah berjam-jam. Laptopnya sama. Yang berbeda **cara kerjanya**.

## Menghitung langkah, bukan detik
Detik bergantung pada komputernya. Karena itu kita bertanya: kalau datanya dua kali lipat, pekerjaannya menjadi berapa kali?

| Kelas | Data 2 kali lipat | Contoh |
| O(1) | tetap | mengambil data[5] |
| O(log n) | tambah satu langkah | pencarian biner |
| O(n) | 2 kali | menjumlahkan list |
| O(n log n) | sedikit lebih dari 2 kali | merge sort |
| O(n²) | 4 kali | dua perulangan bersarang |
| O(2ⁿ) | dikuadratkan | mencoba semua kombinasi |

!fn 0 10 0 60 2 10 x x*x@0:7.7 .Linear,8,8 .Kuadrat,6,36 | Untuk n kecil keduanya hampir sama. Bedanya baru terasa ketika datanya banyak.

## Membaca kode
```py
def ada_ganda(data):
    hitung = 0
    for i in range(len(data)):
        for j in range(i + 1, len(data)):
            hitung = hitung + 1
    return hitung

print(ada_ganda(list(range(10))))
print(ada_ganda(list(range(20))))
---
45
190
```

Data dua kali lipat, perbandingannya sekitar empat kali. Banyaknya n(n − 1)/2. Dalam notasi Big-O, kita hanya menyimpan yang **paling cepat tumbuh** dan membuang bilangan pengalinya: O(n²).

Aturan praktis:

- perulangan berurutan → ambil yang terbesar
- perulangan di dalam perulangan → kalikan
- data dibagi dua setiap kali → log n

## Cara yang lebih cepat
```py
def ada_ganda_cepat(data):
    pernah = set()
    for x in data:
        if x in pernah:
            return True
        pernah.add(x)
    return False

print(ada_ganda_cepat([4, 8, 1, 8]))
---
True
```

Hanya satu perulangan: O(n). Harganya, kita memerlukan tempat untuk menyimpan himpunan `pernah`. Menukar **memori dengan waktu** seperti ini sangat sering dilakukan.

## Memperkirakan waktu
::: Dari kelas ke kabupaten
? Program O(n²) memerlukan 0,5 detik untuk 1.000 siswa. Berapa lama untuk 60.000 siswa?
Datanya 60 kali lipat.
Waktunya 60 × 60 = 3.600 kali lipat.
3.600 × 0,5 = 1.800 detik.
= 30 menit
:::

Program O(n) yang sama-sama memerlukan 0,5 detik di awal hanya perlu 30 detik.

## Berapa langkah pencarian biner?
Tanyakan: berapa kali harus membagi dua sampai tersisa satu? Untuk 1.000 data sekitar 10, untuk sejuta 20, untuk semiliar 30. Data seribu kali lebih banyak hanya menambah sepuluh langkah.

## Terbaik, rata-rata, terburuk
Pencarian berurutan bisa beruntung: yang dicari ada di depan. Biasanya kita menyebut kasus **terburuk**, karena itulah janji yang bisa dipegang.

## Big-O bukan segalanya
Untuk 20 data, insertion sort yang O(n²) sering lebih cepat daripada merge sort, sebab langkah-langkahnya sederhana. Big-O berbicara tentang data yang **banyak**.

## Ukur sendiri
Tulis program yang membuat list acak berisi 1.000, 2.000, 4.000, dan 8.000 bilangan. Ukur waktu selection sort buatanmu dan `sorted()` bawaan Python dengan modul `time`. Buat tabelnya. Berapa kali lipat waktunya setiap kali datanya dilipatduakan?
