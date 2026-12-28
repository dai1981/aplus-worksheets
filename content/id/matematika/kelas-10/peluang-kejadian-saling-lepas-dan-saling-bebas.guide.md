## Dua kata yang sering tertukar
**Saling lepas:** tidak bisa terjadi bersamaan. Satu lemparan dadu tidak bisa menunjukkan 2 dan 5 sekaligus.

**Saling bebas:** yang satu tidak memengaruhi peluang yang lain. Koin tidak peduli pada dadu.

| | Saling lepas | Saling bebas |
| bisa bersamaan? | tidak | biasanya bisa |
| P(A ∩ B) | 0 | P(A) × P(B) |
| kata kunci | atau | dan |

Dua kejadian yang mungkin terjadi dan saling lepas justru **sangat** saling memengaruhi: kalau yang satu terjadi, yang lain pasti gagal.

## Mengapa irisannya dikurangkan?
!draw 320 150 ; o 130 75 58 W ; o 196 75 58 W ; t 100 80 "3 As" 14 ; t 163 80 "1" 16 R ; t 226 80 "12 hati" 14 ; t 90 14 "As" 14 G ; t 236 14 "Hati" 14 B

Satu set kartu bridge berisi 52 kartu, 4 As dan 13 hati. As hati termasuk **keduanya**. Kalau dijumlahkan, ia terhitung dua kali. Banyaknya 4 + 13 − 1 = 16, peluangnya {16/52} = {4/13}.

## Menguji kebebasan
::: Apakah bebas?
? Dadu. A = genap, B = lebih dari 4
P(A) = {1/2}, P(B) = {1/3}, hasil kalinya {1/6}
A ∩ B hanya mata 6: {1/6}
= sama, jadi saling bebas
:::

Tidak perlu menebak dari ceritanya. Kalau B = lebih dari 3, P(B) = {1/2} dan P(A ∩ B) = {2/6}. {1/4} bukan {1/3}, jadi tidak bebas.

## Rangkaian lampu
Lampu A menyala dengan peluang 0,9, lampu B 0,8, saling bebas. Seri (keduanya harus baik): 0,72. Paralel (cukup salah satu): 1 − 0,1 × 0,2 = 0,98. Menyusun paralel meningkatkan keandalan secara dramatis.

## Paling sedikit satu
Peluang tidak pernah muncul 6 dalam 4 lemparan: ({5/6})⁴ ≈ 0,482. Jadi peluang paling sedikit satu kali 6 sekitar 0,518, sedikit lebih dari setengah. Bukan {4/6}.

## Frekuensi harapan
P(jumlah 9 pada dua dadu) = {4/36} = {1/9}. Dalam 180 lemparan diharapkan 20 kali.

## Tiga kejadian
P(A ∪ B ∪ C) = jumlah ketiganya dikurangi irisan setiap pasangan, **ditambah** irisan ketiganya. Yang terakhir terbuang tiga kali dan harus dikembalikan sekali.

## Survei kelas
Tanyai semua teman dua pertanyaan ya/tidak, misalnya “punya adik?” dan “suka durian?”. Isi diagram Venn. Hitung P(A), P(B), P(A ∩ B) dan uji kebebasannya. Hampir pasti hasilnya tidak tepat sama. Seberapa dekat menurutmu cukup dekat, dan mengapa?
