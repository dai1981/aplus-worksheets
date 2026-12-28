## Rak bernomor dan loker bernama
Di rak bernomor kamu berkata, “Ambilkan yang nomor dua.” Di loker bernama kamu berkata, “Ambilkan milik Siti.” List adalah rak, dictionary adalah loker. Pilihlah menurut **cara kamu akan mencarinya**.

!cells rendang soto* pecel gudeg | Indeks mulai dari 0, jadi `menu[1]` adalah soto.

```py
menu = ["rendang", "soto", "pecel", "gudeg"]
print(menu[0], menu[-1], len(menu))
---
rendang gudeg 4
```

Mengapa mulai dari 0? Anggap indeks sebagai **jarak dari depan**. Untuk yang pertama, jaraknya nol. Akibatnya, indeks terakhir selalu satu kurangnya dari panjang list.

## Mengubah list
```py
menu = ["rendang", "soto"]
menu.append("papeda")
menu.insert(1, "coto")
menu[0] = "rawon"
menu.remove("soto")
print(menu)
---
['rawon', 'coto', 'papeda']
```

| Ingin | Tulis |
| menambah di belakang | append(x) |
| menyisipkan | insert(i, x) |
| mengambil yang terakhir | pop() |
| memeriksa ada atau tidak | x in menu |

## Irisan: ujung kanannya tidak ikut
```py
hari = ["Sen", "Sel", "Rab", "Kam", "Jum"]
print(hari[1:3])
print(hari[:2])
print(hari[3:])
---
['Sel', 'Rab']
['Sen', 'Sel']
['Kam', 'Jum']
```

Banyaknya elemen sama dengan selisih kedua angkanya: 3 − 1 = 2.

## Berjalan menyusuri list
```py
hujan = [0, 12, 5, 0, 20]
total = 0
basah = 0
for h in hujan:
    total = total + h
    if h > 0:
        basah = basah + 1
print(total, basah)
---
37 3
```

Pola ini akan sering kamu pakai: siapkan **penampung** bernilai 0 sebelum perulangan, isi di dalamnya, dan cetak setelah selesai. Kalau `total = 0` ditaruh di dalam perulangan, penampungnya dikosongkan setiap kali.

## Dictionary: kunci dan nilai
```py
harga = {"pisang goreng": 2000, "es teh": 4000}
harga["bakwan"] = 1500
harga["es teh"] = 5000
print(harga["bakwan"], len(harga))
for barang, rupiah in harga.items():
    print(barang, rupiah)
---
1500 3
pisang goreng 2000
es teh 5000
bakwan 1500
```

Satu kunci hanya boleh muncul sekali. Menulis `harga["es teh"]` lagi tidak menambah yang baru, tetapi **mengganti** nilainya.

## Kalau kuncinya tidak ada
```py
harga = {"es teh": 4000}
print(harga.get("es jeruk", "belum dijual"))
---
belum dijual
```

Dengan kurung siku, program berhenti dan menampilkan KeyError. Dengan `get`, kamu bisa menyiapkan jawaban cadangan.

::: Menghitung suara
? Suara masuk: ["A", "B", "A", "A", "C"]. Struktur mana yang cocok untuk menghitung perolehan setiap calon?
Setiap calon punya satu hitungan yang dicari menurut namanya.
Jadi kuncinya nama calon, nilainya banyak suara.
= dictionary, dengan isi A: 3, B: 1, C: 1
:::

## Dua nama untuk satu list
```py
a = [1, 2]
b = a
b.append(3)
print(a)
---
[1, 2, 3]
```

`b = a` tidak menyalin. Dua nama itu menunjuk rak yang sama. Untuk salinan sungguhan tulis `b = a.copy()`.

## Kamus bahasa daerah
Buat dictionary berisi sepuluh kata bahasa daerahmu dan artinya dalam bahasa Indonesia. Tulis program yang meminta satu kata dan menampilkan artinya. Apa jawaban programmu kalau katanya belum ada? Bisakah pengguna menambahkannya?
