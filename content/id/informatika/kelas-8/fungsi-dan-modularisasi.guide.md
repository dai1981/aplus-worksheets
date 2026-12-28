## Mesin jus di program
Mesin jus menerima buah, mengolahnya, dan mengeluarkan jus. Kamu tidak perlu tahu isi mesinnya. Fungsi juga begitu: **ada yang masuk, ada yang keluar**, dan bisa dipakai berkali-kali.

!pic id_fungsi

## Tiga hal yang sering tercampur
| Istilah | Letaknya | Contoh |
| parameter | di baris def | jarak |
| argumen | di dalam panggilan | 7 |
| nilai kembali | setelah return | 14000 |

```py
def ongkos(jarak):
    return 2000 * jarak

print(ongkos(7))
print(ongkos(3) + ongkos(5))
---
14000
16000
```

Baris kedua hanya bisa berhasil karena `ongkos` **mengembalikan** bilangan yang bisa dijumlahkan.

## print bukan return
```py
def ganda(x):
    print(x * 2)

hasil = ganda(4)
print(hasil)
---
8
None
```

`print` seperti berteriak ke layar. Orang mendengarnya, tetapi programnya tidak memegang apa-apa. `return` seperti menyerahkan barang ke tangan pemanggil.

Satu hal lagi: begitu `return` dijalankan, fungsinya selesai. Baris di bawahnya tidak pernah dikerjakan.

## Menulis fungsi dari tiga keputusan
Sebelum mengetik, jawab dulu:

1. Apa yang harus diketahui? → parameter
2. Apa yang harus dihasilkan? → return
3. Kata kerja apa yang menggambarkannya? → nama fungsi

::: Diskon koperasi
? Buat fungsi yang menerima harga dan persen diskon, lalu memberi harga akhir. Berapa hasilnya untuk 40.000 dan 25%?
Potongannya 25% dari 40.000, yaitu 10.000.
Harga akhir 40.000 − 10.000 = 30.000.
= 30.000 rupiah
:::

```py
def harga_akhir(harga, persen):
    potongan = harga * persen // 100
    return harga - potongan

print(harga_akhir(40000, 25))
print(harga_akhir(40000, 0))
---
30000
40000
```

Uji juga nilai yang aneh: diskon 0% dan 100%.

## Nilai bawaan
```py
def sapa(nama, salam="Selamat pagi"):
    return salam + ", " + nama

print(sapa("Ayu"))
print(sapa("Beni", "Horas"))
---
Selamat pagi, Ayu
Horas, Beni
```

Parameter yang punya nilai bawaan boleh tidak diisi.

## Variabel di dalam tinggal di dalam
Variabel `potongan` tadi hidup di dalam fungsi saja. Kalau kamu menulis `print(potongan)` di luar, Python berkata bahwa nama itu tidak dikenal. Ini menguntungkan: kamu boleh memakai nama yang sama di fungsi lain tanpa saling mengganggu.

## Memanggil fungsi di dalam fungsi
f(x) = 2x + 1. Untuk f(f(3)), kerjakan dari **dalam**: f(3) = 7, lalu f(7) = 15.

## Modul: kotak alat yang sudah jadi
```py
import math
print(math.sqrt(49))
print(math.ceil(4.1), math.floor(4.9))
---
7.0
5 4
```

`ceil` membulatkan ke atas. Ini berguna untuk pertanyaan seperti “perlu berapa mobil untuk 41 orang kalau satu mobil muat 10?”

## Bagi tugas menjadi fungsi
Kelompokmu akan membuat program kasir koperasi. Tulis nama lima fungsi yang kalian perlukan, lengkap dengan parameter dan nilai kembalinya, **tanpa menulis isinya**. Lalu bagi: setiap orang mengisi satu atau dua fungsi. Kalau perjanjiannya jelas, semua bagian bisa disatukan tanpa pertengkaran.
