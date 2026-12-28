## Mengapa 3 + 4 menjadi 34?
```py
print(3 + 4)
print("3" + "4")
---
7
34
```

Tanda kutip mengubah segalanya. Tanpa kutip, 3 adalah bilangan. Dengan kutip, “3” adalah tulisan, dan menjumlahkan tulisan berarti **menyambungnya**.

## Empat tipe yang harus kamu kenal
| Tipe | Isinya | Contoh |
| int | bilangan bulat | banyak anggota regu |
| float | bilangan desimal | suhu badan 36.7 |
| str | teks | nama, alamat |
| bool | benar atau salah | sudah bayar? |

Di Python tanda desimal adalah **titik**: 36.7, bukan 36,7. Dalam pelajaran Matematika kita menulis koma, tetapi di dalam program harus titik.

**Nomor telepon itu teks, bukan bilangan.** Kamu tidak pernah menjumlahkan nomor telepon, dan angka 0 di depannya akan hilang kalau disimpan sebagai bilangan. Hal yang sama berlaku untuk NISN dan kode pos.

## Variabel seperti kotak berlabel
```py
poin = 10
poin = poin + 5
print(poin)
---
15
```

Dalam Matematika, “poin = poin + 5” mustahil. Dalam program, tanda = berarti **simpan**. Bacalah dari kanan: hitung dulu poin + 5, lalu simpan hasilnya ke dalam poin.

## Menukar isi dua gelas
Kamu punya gelas teh dan gelas susu, dan ingin menukar isinya. Kamu perlu gelas ketiga. Begitu juga variabel:

```py
a = "teh"
b = "susu"
sementara = a
a = b
b = sementara
print(a, b)
---
susu teh
```

Kalau langsung menulis `a = b` lalu `b = a`, tehnya hilang: dua-duanya menjadi susu. Cobalah.

## input() selalu memberi teks
```py
# input: 7
umur = input()
print(umur * 2)
print(int(umur) * 2)
---
77
14
```

Baris pertama mengulang tulisan “7” dua kali. Baris kedua mengubahnya dulu menjadi bilangan. Untuk bilangan desimal pakai `float()`.

## Tiga tanda bagi
!piring apple 3x5 | 17 kue dibagi 5 anak: masing-masing 3, dan sisa 2 kue tidak digambar.

```py
print(17 / 5)
print(17 // 5)
print(17 % 5)
---
3.4
3
2
```

- `/` membagi biasa dan selalu memberi float.
- `//` hanya mengambil bagian bulatnya.
- `%` hanya mengambil sisanya.

::: Menit menjadi jam
? Film berdurasi 135 menit. Berapa jam dan berapa menit?
135 // 60 menghasilkan 2.
135 % 60 menghasilkan 15.
= 2 jam 15 menit
:::

Sisa pembagian juga dipakai untuk memeriksa ganjil atau genap: kalau `n % 2` bernilai 0, n genap.

## Menyusun keluaran yang enak dibaca
```py
nama = "Beni"
nilai = 88
print(f"{nama} mendapat {nilai} poin")
---
Beni mendapat 88 poin
```

Huruf f di depan tanda kutip membuat isi kurung kurawal diganti dengan nilai variabelnya.

## Mesin kembalian
Rancang program yang menerima harga dan uang yang dibayarkan, lalu menampilkan kembaliannya. Setelah berhasil, tambahkan: berapa lembar Rp10.000 yang harus diberikan? Petunjuk: kamu memerlukan // dan %.
