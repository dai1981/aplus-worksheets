## Pesan di papan pengumuman
Bayangkan setiap pesanmu ditempel di papan pengumuman yang bisa dibaca semua orang. Begitulah kira-kira data yang melintasi jaringan. Kriptografi tidak menyembunyikan papannya. Ia membuat tulisannya tidak berarti bagi orang yang tidak punya kunci.

## Sandi Caesar dan kelemahannya
Dengan kunci 3, BATIK menjadi EDWLN. Huruf di ujung abjad berputar ke depan: Y menjadi B.

```py
def caesar(teks, kunci):
    hasil = ""
    for h in teks:
        hasil += chr((ord(h) - 65 + kunci) % 26 + 65)
    return hasil

sandi = caesar("BATIK", 3)
print(sandi, caesar(sandi, -3))
---
EDWLN BATIK
```

Bagian `% 26` itulah yang membuat abjadnya melingkar.

Ada dua cara membobolnya. Pertama, mencoba ke-25 kuncinya. Kedua, menghitung **huruf yang paling sering**. Dalam bahasa Indonesia, A adalah huruf yang paling sering muncul. Kalau dalam teks sandi yang panjang huruf D paling banyak, dugaan pertama: kuncinya 3.

## XOR, kunci yang membuka sendiri
| | Bit |
| pesan | 1 0 1 1 0 0 1 0 |
| kunci | 1 1 0 1 0 1 0 1 |
| sandi (XOR) | 0 1 1 0 0 1 1 1 |

Lakukan XOR sekali lagi dengan kunci yang sama, dan pesannya kembali. Kalau kuncinya benar-benar acak, sepanjang pesannya, dan **dipakai satu kali saja**, sandi ini terbukti tidak bisa dipecahkan. Masalahnya: bagaimana mengirim kunci sepanjang itu?

## Masalah bertukar kunci
Kunci **simetris** seperti satu anak kunci yang dimiliki dua orang. Cepat, tetapi harus diserahkan dulu dengan aman. Kunci **asimetris** memecahkannya dengan sepasang kunci.

!pic id_kunci

Bayangkan gembok terbuka yang kamu bagikan kepada semua orang. Siapa pun bisa menguncinya. Hanya kamu yang punya anak kuncinya.

::: Kunci siapa?
? Rani ingin mengirim pesan rahasia kepada Tegar. Kunci mana yang dipakai Rani, dan kunci mana yang dipakai Tegar?
Hanya Tegar yang boleh bisa membaca. Jadi yang membuka harus kunci privat Tegar.
Pasangannya untuk mengunci adalah kunci publik Tegar.
= Rani memakai kunci publik Tegar, Tegar memakai kunci privatnya sendiri
:::

## Tanda tangan digital: kebalikannya
Kalau Tegar memproses dokumen dengan kunci **privatnya**, semua orang bisa memeriksanya dengan kunci publik Tegar. Isinya tidak rahasia, tetapi terbukti bahwa Tegar yang menandatangani dan dokumennya tidak diubah.

| Tujuan | Kunci pengirim | Kunci penerima |
| kerahasiaan | publik milik penerima | privat milik penerima |
| tanda tangan | privat miliknya sendiri | publik milik pengirim |

## Hash: sidik jari yang tidak bisa dibalik
Hash mengubah data apa pun menjadi kode dengan panjang tetap. Mengubah satu huruf saja mengubah hampir seluruh kodenya. Situs yang baik tidak menyimpan kata sandimu, hanya hash-nya. Kalau kamu lupa sandi dan situsnya bisa **mengirimkan sandi lamamu**, itu pertanda buruk.

## HTTPS menggabungkan semuanya
Kunci asimetris dipakai sebentar untuk menyepakati kunci simetris, sebab yang simetris jauh lebih cepat. Sertifikat membuktikan siapa servernya. Semua ini selesai sebelum halaman pertama muncul.

## Roda sandi
Buat dua lingkaran kertas berisi abjad, yang kecil di atas yang besar, dan tusuk tengahnya. Kirim pesan sepuluh kata kepada teman tanpa memberi tahu kuncinya. Bisakah ia memecahkannya dengan menghitung huruf yang paling sering? Mengapa pesan yang sangat pendek lebih sulit dipecahkan dengan cara itu?
