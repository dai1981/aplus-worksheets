## Dua aturan antre
Di dapur, piring bersih ditumpuk, dan yang diambil selalu yang paling atas. Di puskesmas, yang datang lebih dulu dilayani lebih dulu. Dua aturan sederhana ini ada di hampir setiap program.

!pic id_stackqueue

## Stack di dalam Python
```py
tumpukan = []
tumpukan.append("tugas IPA")
tumpukan.append("tugas IPS")
tumpukan.append("surat izin")
print(tumpukan.pop())
print(tumpukan)
---
surat izin
['tugas IPA', 'tugas IPS']
```

List Python cocok menjadi stack: `append` untuk push dan `pop()` untuk mengambil dari belakang.

## Tombol Undo
Setiap kali kamu mengetik, perubahan ditaruh di atas stack. Undo mengambil yang paling atas, yaitu perubahan **terakhir**. Tombol Redo bekerja dengan stack kedua: apa yang diambil Undo dipindahkan ke sana.

## Memeriksa pasangan kurung
Editor program memberi tanda merah kalau kurungmu tidak berpasangan. Ia memakai stack: kurung buka dimasukkan, kurung tutup mengeluarkan satu.

| Dibaca | Tindakan | Isi stack |
| ( | masuk | ( |
| [ | masuk | ( [ |
| ] | cocok, keluar | ( |
| ) | cocok, keluar | kosong |

Di akhir stack harus kosong. Untuk `([)]`, kurung `)` bertemu `[` di puncak. Tidak cocok, jadi salah, walaupun jumlah kurungnya sama.

## Queue di dalam Python
```py
from collections import deque
loket = deque()
loket.append("Bu Sari")
loket.append("Pak Dodi")
loket.append("Mbak Rina")
print(loket.popleft())
print(len(loket), loket[0])
---
Bu Sari
2 Pak Dodi
```

Mengapa tidak memakai `pop(0)` pada list biasa? Bisa, tetapi semua elemen lain harus bergeser satu tempat. Untuk antrean panjang, itu lambat.

::: Dua struktur, perintah yang sama
? Masukkan 1, 2, 3, lalu keluarkan dua kali, lalu masukkan 4. Apa isi stack? Apa isi queue?
Stack: yang keluar 3 dan 2. Tersisa 1, lalu masuk 4.
Queue: yang keluar 1 dan 2. Tersisa 3, lalu masuk 4.
= stack berisi 1, 4 dan queue berisi 3, 4
:::

## Kalau kosong dan kalau penuh
Mengambil dari stack yang kosong menimbulkan kesalahan yang disebut **underflow**. Selalu periksa dulu: `if len(tumpukan) > 0:`. Di komputer kecil, tempatnya terbatas, dan memasukkan terlalu banyak menimbulkan **overflow**.

## Antrean yang tidak adil dengan sengaja
Di unit gawat darurat, pasien yang paling parah didahulukan. Ini disebut **antrean berprioritas**. Urutan datang hanya dipakai kalau tingkat keparahannya sama. Sistem operasi juga memakainya: gerakan tetikusmu didahulukan daripada pembaruan yang berjalan di belakang layar.

## Kereta yang berbalik arah
Tulis kata **MALAM** dan **KOPI** satu huruf per kertas. Masukkan huruf-hurufnya ke stack, lalu keluarkan semua. Apa yang terbaca? Mengapa salah satunya tidak berubah? Dari sini, rancang program yang memeriksa apakah sebuah kata adalah palindrom.
