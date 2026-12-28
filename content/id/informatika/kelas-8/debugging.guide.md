## Kesalahan itu petunjuk
Programmer yang berpengalaman pun membuat kesalahan setiap hari. Bedanya, mereka tidak panik. Mereka membaca pesannya, menebak, lalu menguji tebakannya.

!cycle baca pesan ; buat dugaan ; ubah satu hal ; uji lagi | Ubah satu hal saja setiap putaran, supaya kamu tahu mana yang menolong.

## Tiga jenis kesalahan
| Jenis | Kapan ketahuan | Contoh |
| syntax error | sebelum program berjalan | lupa titik dua |
| runtime error | di tengah jalan | membagi dengan 0 |
| kesalahan logika | hanya kalau kamu memeriksa | hasilnya salah tanpa pesan apa pun |

Yang ketiga paling berbahaya. Komputer tidak memberi tahu apa-apa, karena menurutnya semua baik-baik saja.

## Membaca pesan dari bawah
```py norun
nilai = [80, 90, 70]
print(nilai[3])
```

```text
Traceback (most recent call last):
  File "nilai.py", line 2, in <module>
    print(nilai[3])
IndexError: list index out of range
```

Mulailah dari **baris terakhir**: jenis kesalahannya IndexError. Lalu naik: terjadi di baris 2. Tiga elemen punya indeks 0, 1, dan 2. Indeks 3 tidak ada.

Kamus kecil:

- **NameError**: nama belum dibuat atau salah ketik.
- **TypeError**: tipenya tidak cocok, misalnya teks ditambah bilangan.
- **ValueError**: tipenya benar, isinya tidak, misalnya `int("dua")`.
- **ZeroDivisionError**: membagi dengan nol.

Untuk syntax error, kesalahannya kadang ada di **baris sebelumnya**. Kurung yang lupa ditutup baru terasa di baris berikutnya.

## Menjadi komputer selama satu menit
Program ini seharusnya menjumlahkan 1 sampai 4, yaitu 10.

```py
total = 0
for i in range(1, 4):
    total = total + i
print(total)
---
6
```

Buat tabel penelusuran:

| i | total sesudahnya |
| 1 | 1 |
| 2 | 3 |
| 3 | 6 |

Angka 4 tidak pernah muncul. Jadi yang harus diperbaiki adalah batasnya: `range(1, 5)`.

## Lampu senter bernama print
Kalau programnya panjang, sisipkan print sementara: `print("sampai sini", total)`. Letakkan di tengah. Kalau nilainya masih benar di sana, masalahnya ada di separuh bawah. Kalau sudah salah, di separuh atas. Setiap kali kamu membuang setengahnya.

## Memilih data uji
::: Kelulusan
? Aturannya: lulus jika nilainya 75 atau lebih. Data uji mana yang paling perlu dicoba?
Nilai biasa: 90 dan 40.
Tepat di batas: 75. Tepat di bawahnya: 74.
Nilai ujung: 0 dan 100.
= 74 dan 75 paling mudah membongkar kesalahan tanda > dan >=
:::

Tulislah **hasil yang diharapkan sebelum** menjalankan program. Kalau tidak, kamu cenderung menganggap apa pun yang keluar sudah benar.

## Bebek karet
Banyak programmer menjelaskan programnya, baris demi baris, kepada sebuah bebek mainan. Terdengar lucu, tetapi berhasil: saat menjelaskan, kamu mendadak mendengar sendiri baris yang tidak masuk akal. Tanpa bebek, pakailah penghapus atau adikmu.

## Rumah sakit program
Tulis program pendek yang benar. Buat salinannya dan sisipkan **satu** kesalahan dari setiap jenis. Tukarkan dengan teman. Siapa yang lebih cepat menyembuhkan ketiganya? Catat juga petunjuk mana yang membuat kalian menemukannya.
