## Tebak angka 1 sampai 100
Temanmu memikirkan sebuah angka. Kamu boleh menebak, dan ia hanya menjawab “lebih besar”, “lebih kecil”, atau “tepat”. Kalau kamu menebak 1, 2, 3, …, kamu bisa memerlukan 100 tebakan. Kalau selalu menebak yang **di tengah**, tujuh tebakan pasti cukup. Permainan ini adalah pencarian biner.

## Pencarian biner di atas kertas
Cari 41 di antara delapan bilangan yang sudah urut.

!cells Langkah_1: 6 13 19 27! 34 41 58 72 / Langkah_2: 6~ 13~ 19~ 27~ 34 41* 58 72 | Tengah pertama 27: terlalu kecil, jadi separuh kiri dibuang. Tengah berikutnya 41: ketemu.

Kalau banyak datanya genap, ada dua yang di tengah. Buatlah perjanjian, misalnya selalu mengambil yang kiri, lalu patuhi terus.

```py
def biner(data, dicari):
    kiri = 0
    kanan = len(data) - 1
    langkah = 0
    while kiri <= kanan:
        tengah = (kiri + kanan) // 2
        langkah = langkah + 1
        if data[tengah] == dicari:
            return tengah, langkah
        if data[tengah] < dicari:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return -1, langkah

d = [6, 13, 19, 27, 34, 41, 58, 72]
print(biner(d, 41))
print(biner(d, 20))
---
(5, 2)
(-1, 3)
```

Hasil −1 berarti tidak ada. Perhatikan `+ 1` dan `- 1`: tanpa itu, program bisa berputar selamanya di tempat yang sama.

## Tiga cara menyusun kartu
Pegang lima kartu: 5, 2, 9, 1, 6.

| Cara | Gerakannya | Setelah satu putaran |
| bubble | tukar tetangga yang terbalik | 2, 5, 1, 6, 9 |
| selection | ambil yang terkecil ke depan | 1, 2, 9, 5, 6 |
| insertion | sisipkan kartu berikutnya | 2, 5, 9, 1, 6 |

Kalau kamu biasa bermain kartu remi, kemungkinan besar kamu memakai insertion sort tanpa sadar.

## Mengikuti bubble sort satu putaran
!cells Mulai: 5! 2! 9 1 6 / Tukar: 2 5! 9! 1 6 / Tetap: 2 5 9! 1! 6 / Tukar: 2 5 1 9! 6! / Tukar: 2 5 1 6 9* | Yang terbesar, 9, “menggelembung” ke ujung kanan.

Untuk lima kartu ada empat perbandingan dalam putaran pertama. Putaran kedua cukup tiga, karena 9 sudah pasti di tempatnya.

::: Paling banyak berapa perbandingan?
? Berapa perbandingan bubble sort untuk lima kartu kalau semua putaran dijalankan?
Putaran-putarannya memerlukan 4, 3, 2, dan 1 perbandingan.
4 + 3 + 2 + 1 = 10.
= 10 perbandingan
:::

## Kapan mengurutkan ada gunanya?
Mengurutkan juga perlu waktu. Kalau hanya mencari **satu kali** di daftar yang acak, langsung saja mencari berurutan. Kalau akan mencari **ratusan kali**, urutkan dulu, lalu nikmati pencarian biner.

## Yang sama nilainya
Daftar siswa sudah urut menurut abjad. Sekarang diurutkan menurut nilai. Apakah dua siswa yang nilainya sama tetap urut abjad? Pada bubble dan insertion sort, ya. Pengurutan seperti ini disebut **stabil**. Pada selection sort biasa, belum tentu.

## Lomba di lapangan
Mintalah delapan teman berbaris acak. Urutkan menurut bulan lahir dengan bubble sort, dan hitung pertukarannya. Kocok lagi, lalu lakukan dengan selection sort. Mana yang pertukarannya lebih sedikit? Mana yang perbandingannya lebih sedikit?
