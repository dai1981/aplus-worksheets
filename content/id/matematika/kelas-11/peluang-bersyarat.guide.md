## Informasi menyempitkan dunia
Sebuah dadu dilempar di balik papan. Peluang mata 6 adalah {1/6}. Lalu seseorang berkata, “matanya genap”. Kini hanya tersisa 2, 4, 6 dan peluangnya {1/3}. Dadunya tidak berubah, **pengetahuan** kita yang berubah.

P(B | A) dibaca “peluang B jika diketahui A”. Ruang sampelnya kini A.

## Membaca tabel
| | Berkacamata | Tidak | Jumlah |
| Putra | 6 | 14 | 20 |
| Putri | 9 | 11 | 20 |
| Jumlah | 15 | 25 | 40 |

- P(berkacamata) = {15/40}
- P(berkacamata | putri) = {9/20}
- P(putri | berkacamata) = {9/15}

Dua yang terakhir **berbeda**. Yang disebut setelah tanda | menentukan baris atau kolom yang menjadi penyebut.

## Tes yang hampir sempurna
Sebuah penyakit diderita 1 dari 1.000 orang. Tesnya menemukan 99% penderita, dan salah menandai 5% orang sehat. Hasilmu positif. Seberapa mungkin kamu sakit?

::: Dengan 100.000 orang
? Hitung banyak orangnya
Sakit: 100, positif 99
Sehat: 99.900, positif 4.995
Semua positif: 5.094
= {99/5094} ≈ 1,9%
:::

Bukan 99%! Karena orang sehat jauh lebih banyak, kesalahan kecil pada mereka menghasilkan banyak hasil positif palsu. Itulah sebabnya hasil positif biasanya diikuti tes kedua.

## Teorema Bayes
P(A₁ | B) = {P(A₁) × P(B | A₁)//P(B)}. Rumus ini mengerjakan persis perhitungan di atas dengan peluang. Kalau rumusnya membingungkan, kembalilah ke **banyak orang**.

## Peluang total
Mesin 1 membuat 60% barang (cacat 2%), mesin 2 membuat 40% (cacat 5%).

!ptree M1:0.6 M2:0.4 ; C:0.02 B:0.98 ; C:0.05 B:0.95 | C cacat, B baik

P(cacat) = 0,012 + 0,020 = 0,032. Barang cacat berasal dari mesin 2 dengan peluang 0,020 : 0,032 = 0,625, walaupun mesin 2 membuat lebih sedikit barang.

## Bebas dalam bahasa baru
A dan B saling bebas kalau P(B | A) = P(B): informasi tentang A tidak mengubah apa pun.

## Tiga pintu
Di balik satu dari tiga pintu ada hadiah. Kamu memilih satu, pembawa acara yang **tahu letaknya** membuka pintu kosong yang lain. Pindah atau bertahan? Mainkan 30 kali dengan gelas dan kelereng, separuh selalu pindah. Jelaskan hasilnya dengan peluang bersyarat.
