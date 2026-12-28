## Komputer hanya mengenal dua keadaan
Di dalam komputer ada miliaran sakelar yang sangat kecil. Setiap sakelar hanya bisa menyala atau mati. Kita menulisnya 1 dan 0. Dari dua tanda inilah huruf, lagu, dan video dibentuk.

!bits 00010110 | Yang menyala bernilai 16, 4, dan 2. Jumlahnya 22.

## Dari biner ke desimal
Tulis nilai tempatnya dari kanan: 1, 2, 4, 8, 16… Setiap langkah ke kiri menjadi dua kali lipat. Lalu jumlahkan yang ada angka 1-nya.

::: Membaca 10101
? Berapakah 10101₂ dalam desimal?
Nilai tempatnya: 16, 8, 4, 2, 1.
Yang bernilai 1 hanya 16, 4, dan 1.
16 + 4 + 1 = 21.
= 21
:::

## Dari desimal ke biner dengan menimbang
Selain membagi dengan 2 berulang kali, ada cara “timbangan”. Untuk 45, ambil anak timbangan terbesar yang masih muat:

| Timbangan | Muat? | Sisa |
| 32 | ya → 1 | 13 |
| 16 | tidak → 0 | 13 |
| 8 | ya → 1 | 5 |
| 4 | ya → 1 | 1 |
| 2 | tidak → 0 | 1 |
| 1 | ya → 1 | 0 |

Hasilnya 101101₂. Angka terakhir 1 karena 45 ganjil. Ini cara memeriksa yang sangat cepat.

## Berapa banyak yang bisa ditulis?
1 bit memberi 2 pilihan, 2 bit memberi 4, 3 bit memberi 8. Setiap bit tambahan **melipatduakan** banyaknya. Dengan 8 bit ada 256 pola, yaitu bilangan 0 sampai 255. Terbesar 255, bukan 256, karena 0 juga dihitung.

## Heksadesimal: biner yang diringkas
Menulis 11010110 melelahkan dan mudah salah. Kelompokkan empat-empat dari kanan: 1101 dan 0110. Yang pertama 13, ditulis D. Yang kedua 6. Jadi D6.

!cells 1101 0110 / D 6 noidx | Empat bit selalu menjadi tepat satu angka heksadesimal.

Kamu pernah melihatnya pada kode warna: `#D62828` adalah merah.

## Huruf juga bilangan
```py
print(ord("A"), ord("B"), ord("a"))
print(chr(75), chr(79), chr(80), chr(73))
---
65 66 97
K O P I
```

ASCII hanya mencukupi untuk huruf Latin biasa. Untuk aksara Jawa, Bali, atau Lontara diperlukan **Unicode**, yang memberi nomor kepada aksara dari seluruh dunia.

## Gambar adalah kotak-kotak
!pixel 01010 11111 11111 01110 00100 | Gambar 5 × 5 dengan satu bit setiap piksel: 25 bit.

Untuk gambar berwarna, setiap piksel menyimpan tiga bilangan: merah, hijau, dan biru, masing-masing 0 sampai 255. Itu berarti 3 byte. Campuran cahaya berbeda dari campuran cat: merah dan hijau yang sama-sama penuh memberi **kuning**.

::: Ukuran sebuah ikon
? Ikon berukuran 100 × 100 piksel, 3 byte setiap piksel. Berapa byte?
100 × 100 = 10.000 piksel.
10.000 × 3 = 30.000.
= 30.000 byte, sama dengan 30 kB
:::

## Menghitung dengan jari
Dengan sepuluh jari biasa, kamu bisa menghitung sampai 10. Dengan jari biner, satu tangan saja sampai 31! Ibu jari bernilai 1, telunjuk 2, jari tengah 4, jari manis 8, kelingking 16. Tunjukkan umurmu dengan satu tangan. Lalu tebak: sampai berapa kalau memakai dua tangan?
