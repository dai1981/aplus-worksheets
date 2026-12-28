## Mendekat tanpa sampai
f(x) = {x² − 9//x − 3} tidak punya nilai di x = 3: hasilnya {0//0}. Tetapi hitunglah di sekitarnya.

| x | 2,9 | 2,99 | 3,01 | 3,1 |
| f(x) | 5,9 | 5,99 | 6,01 | 6,1 |

Semakin dekat ke 3, nilainya semakin dekat ke **6**. Limit bertanya tentang tujuan perjalanan, bukan tentang apa yang ada di titik itu.

!fn -1 6 0 9 1 1 x+3 o,3,6 | Garis x + 3 dengan satu lubang di x = 3

## Selalu mulai dengan substitusi
- Bilangan biasa: itulah limitnya, selesai.
- {0//0}: bentuk tak tentu, masih ada pekerjaan.
- Bukan nol dibagi nol: tidak ada limit berhingga.

{0//0} bukan 0 dan bukan 1. Ia berarti “belum tahu”.

## Menghapus penyebab nol
::: Memfaktorkan
? lim x→2 {x² + x − 6//x² − 4}
{(x − 2)(x + 3)//(x − 2)(x + 2)}
{x + 3//x + 2} di x = 2
= {5/4}
:::

Mencoret (x − 2) diperbolehkan karena x **mendekati** 2, tidak pernah sama dengan 2.

Kalau ada akar, kalikan dengan sekawan. {√(x + 4) − 2//x} untuk x → 0 menjadi {x//x(√(x + 4) + 2)} = {1//√(x + 4) + 2}, limitnya {1/4}.

## Dua sisi harus sepakat
f(x) = {|x|//x}: dari kanan 1, dari kiri −1. Tujuannya berbeda, jadi limit di 0 tidak ada.

## Menuju tak hingga
Untuk x sangat besar, hanya pangkat tertinggi yang berarti.

| Pangkat tertinggi | Limit |
| sama | hasil bagi koefisiennya |
| penyebut lebih tinggi | 0 |
| pembilang lebih tinggi | ∞ atau −∞ |

{4x² + 1//2x² − x}: bagi semuanya dengan x²: {4 + 1/x²//2 − 1/x} → 2.

Untuk ∞ − ∞, seperti √(x² + 6x) − x, kalikan sekawan: {6x//√(x² + 6x) + x} → {6//2} = 3. Jawabannya bukan 0!

## Jembatan ke turunan
{f(x + h) − f(x)//h} untuk h → 0 selalu berbentuk {0//0}. Seluruh kalkulus dibangun di atas cara kita menyelesaikannya.

## Paradoks pelari
Pelari menempuh setengah jarak, lalu setengah sisanya, dan seterusnya. Apakah ia pernah tiba? Potong pita 64 cm dengan cara itu sebanyak mungkin dan jumlahkan potongannya. Tuliskan jumlah setelah n potongan sebagai rumus dan cari limitnya. Lalu jawab pelari itu.
