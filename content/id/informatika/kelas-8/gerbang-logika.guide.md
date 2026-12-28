## Lampu tangga di rumahmu
Banyak rumah punya sakelar di bawah *dan* di atas tangga. Lampunya bisa dinyalakan dari mana saja. Kalau kedua sakelar di posisi sama, lampu mati. Kalau berbeda, lampu menyala. Itulah **XOR**, dan kamu sudah memakainya sejak kecil.

## Kenali dari kalimat sehari-hari
| Gerbang | Kalimat | Bernilai 1 jika |
| AND | boleh berenang jika ada pelatih **dan** cuaca cerah | dua-duanya |
| OR | gratis untuk balita **atau** lansia | paling sedikit satu |
| NOT | lampu taman menyala jika **tidak** terang | masukannya 0 |
| XOR | memilih nasi goreng **atau** mi, salah satu saja | tepat satu |

Bahasa sehari-hari sering kabur. “Teh atau kopi?” biasanya berarti XOR. Dalam logika, OR selalu mengizinkan dua-duanya.

!gate AND OR NOT | Lambang dan tabel kebenarannya.

## Mengisi tabel kebenaran tanpa ada yang terlewat
Tulis masukannya seperti menghitung dalam biner: 00, 01, 10, 11. Dengan tiga masukan ada delapan baris, dari 000 sampai 111.

Lalu tambahkan **kolom antara**. Untuk (A OR B) AND NOT C:

| A B C | A OR B | NOT C | hasil |
| 0 0 0 | 0 | 1 | 0 |
| 0 1 0 | 1 | 1 | 1 |
| 1 0 0 | 1 | 1 | 1 |
| 1 1 0 | 1 | 1 | 1 |
| semua baris dengan C = 1 | – | 0 | 0 |

Baris terakhir adalah jalan pintas: kalau C = 1, NOT C = 0, dan AND dengan 0 pasti 0.

## Urutannya
Kurung dulu, lalu NOT, lalu AND, terakhir OR. Mirip dengan perkalian yang didahulukan sebelum penjumlahan.

::: Tanpa kurung
? Berapakah 1 OR 0 AND 0?
AND dikerjakan dulu: 0 AND 0 menghasilkan 0.
Lalu 1 OR 0 menghasilkan 1.
= 1
:::

Kalau OR yang didahulukan, hasilnya 0. Jadi urutannya sungguh berpengaruh.

## Membalik kalimat: hukum De Morgan
“Tidak benar bahwa Rani dan Tegar hadir.” Artinya: **Rani tidak hadir atau Tegar tidak hadir**. Bukan berarti dua-duanya tidak hadir.

- NOT (A AND B) sama dengan (NOT A) OR (NOT B)
- NOT (A OR B) sama dengan (NOT A) AND (NOT B)

Saat NOT masuk ke dalam kurung, AND berubah menjadi OR dan sebaliknya.

## Gerbang yang bisa berhitung
Untuk menjumlahkan dua bit diperlukan dua gerbang saja.

!pic id_halfadder

1 + 1 dalam biner adalah 10. Bit jumlahnya 0 (XOR), simpanannya 1 (AND). Dengan merangkai banyak penjumlah seperti ini, prosesor bisa menjumlahkan bilangan berapa pun.

## Di dalam program
```py
hujan = True
payung = False
print(hujan and not payung)
print(hujan or payung)
---
True
True
```

Baris pertama dibaca “hujan dan tidak membawa payung”: kamu akan basah.

## Rancang alarm
Rancang alarm untuk kandang ayam. Masukannya: P (pintu terbuka), M (malam), dan G (ada gerakan). Kapan alarm harus berbunyi? Tulis sebagai kalimat, lalu sebagai rumus dengan AND, OR, NOT. Uji dengan delapan baris tabel. Adakah baris yang membuat alarmmu berbunyi padahal hanya pemiliknya yang masuk?
