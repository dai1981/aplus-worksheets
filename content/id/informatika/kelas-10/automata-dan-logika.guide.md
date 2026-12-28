## Gerbang yang punya ingatan
Gerbang stasiun menanggapi dorongan yang sama dengan dua cara. Sebelum kartu ditempel, ia bergeming. Sesudahnya, ia berputar. Artinya gerbang itu **mengingat** sesuatu, walaupun hanya satu hal: terkunci atau terbuka.

!pic id_gerbang

## Lima hal yang membentuk automata
- kumpulan **keadaan**
- simbol **masukan** yang mungkin
- **transisi**: dari keadaan ini, dengan masukan itu, ke mana?
- satu **keadaan awal**
- **keadaan akhir**, digambar dengan lingkaran ganda

Sebagai tabel, gerbang tadi menjadi:

| Keadaan | tempel kartu | dorong |
| terkunci | terbuka | terkunci |
| terbuka | terbuka | terkunci |

Setiap kotak harus terisi. Kotak kosong berarti kamu lupa memikirkan sesuatu, misalnya orang yang menempelkan kartu dua kali.

## Menerima atau menolak kata
Automata bisa memeriksa bentuk tulisan. Contoh: menerima bilangan biner yang **habis dibagi 2**. Cukup dua keadaan: “terakhir 0” dan “terakhir 1”.

::: Berakhiran 01
? Rancang keadaan untuk menerima semua kata biner yang berakhiran 01.
S0: belum ada kemajuan.
S1: simbol terakhir 0.
S2: dua simbol terakhir 01, keadaan akhir.
Dari S2, membaca 0 kembali ke S1, dan membaca 1 kembali ke S0.
= tiga keadaan
:::

Rahasianya: beri nama setiap keadaan menurut **apa yang perlu diingat**. Kalau kamu tidak bisa menamainya, mungkin keadaan itu tidak perlu.

## Menelusuri 1001
| Dibaca | Keadaan sesudahnya |
| (awal) | S0 |
| 1 | S0 |
| 0 | S1 |
| 0 | S1 |
| 1 | S2 → diterima |

## Automata di dalam program
```py
aturan = {("S0", "0"): "S1", ("S0", "1"): "S0",
          ("S1", "0"): "S1", ("S1", "1"): "S2",
          ("S2", "0"): "S1", ("S2", "1"): "S0"}

def terima(kata):
    s = "S0"
    for simbol in kata:
        s = aturan[(s, simbol)]
    return s == "S2"

print(terima("1001"), terima("0110"), terima(""))
---
True False False
```

Kata kosong pun masukan yang sah. Hasilnya bergantung pada apakah keadaan awal juga keadaan akhir.

## Yang tidak bisa dilakukan automata
Automata hanya punya keadaan yang terbatas. Karena itu ia tidak bisa memeriksa apakah banyaknya kurung buka sama dengan kurung tutup untuk panjang berapa pun. Untuk menghitung tanpa batas diperlukan ingatan tambahan, misalnya **stack**.

## Bertemu logika Boolean
Setiap syarat transisi adalah pernyataan logika. Pintu lift menutup jika `tombol AND NOT terhalang`. Kalau tertulis `tombol OR NOT terhalang`, pintunya menjepit orang. Satu kata menentukan keselamatan.

Menyederhanakan juga menolong: `A OR (A AND B)` selalu sama dengan `A`. Buktikan dengan tabel empat baris.

## Di sekitarmu
Mesin cuci, lampu lalu lintas, layar kunci ponsel, dan tokoh dalam gim semuanya bekerja sebagai automata. Tokoh penjaga gim biasanya punya tiga keadaan: berpatroli, mengejar, kembali.

## Rancang mesin minuman
Sebuah mesin menjual teh seharga Rp5.000 dan menerima lembaran Rp1.000 dan Rp2.000. Gambar automatanya. Keadaan apa saja yang diperlukan? Apa yang terjadi kalau pembeli sudah memasukkan Rp4.000 lalu memasukkan Rp2.000 lagi? Tunjukkan gambarmu kepada teman dan minta ia mencari masukan yang membuat mesinmu bingung.
