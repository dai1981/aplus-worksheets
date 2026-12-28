## Tukang bangunan dan tali 12 simpul
Untuk membuat sudut siku-siku, tukang memakai ukuran 3, 4, dan 5. Tali dengan 12 bagian sama dibentuk menjadi segitiga dengan sisi 3, 4, 5, dan sudut di depan sisi 5 pasti tegak lurus.

!pyth 3 4 | 9 petak + 16 petak = 25 petak

Teorema Pythagoras berbicara tentang **luas**: persegi pada sisi miring sama luas dengan kedua persegi lainnya bersama-sama.

## Sebuah bukti dengan menyusun ulang
Buat persegi besar bersisi a + b. Letakkan empat segitiga siku-siku yang sama di keempat pojoknya. Lubang di tengah berbentuk persegi miring dengan luas c². Sekarang geser keempat segitiga itu menjadi dua persegi panjang. Lubangnya berubah menjadi dua persegi, a² dan b². Persegi besar dan segitiganya tidak berubah, jadi **a² + b² = c²**.

!draw 330 150 ; r 10 10 130 130 G ; p W 60,10 140,60 90,140 10,90 ; t 75 80 "c²" 18 ; r 190 10 130 130 G ; r 190 10 50 50 W ; r 240 60 80 80 W ; - 190,140 240,60 K ; - 240,60 320,10 K ; t 215 41 "a²" 16 ; t 280 106 "b²" 16

## Mencari sisi
| Dicari | Hitungan |
| sisi miring | c = √(a² + b²) |
| sisi siku-siku | a = √(c² − b²) |

::: Tangga di dinding
? Tangga 2,5 m, kakinya 0,7 m dari dinding
2,5² − 0,7² = 6,25 − 0,49 = 5,76
√5,76 = 2,4
= 2,4 m
:::

Tentukan dulu sisi miringnya: ia berada di depan sudut siku-siku. Tangga selalu menjadi sisi miring.

## Tripel yang layak diingat
3-4-5, 5-12-13, 8-15-17, 7-24-25, dan semua kelipatannya. Melihat 9 dan 12? Itu 3 × (3, 4), sisi miringnya 15.

## Kalau hasilnya bukan bilangan bulat
Sisi 2 dan 3: c = √13. Biarkan sebagai akar, atau taksir: di antara 3 dan 4, kira-kira 3,6.

## Kebalikannya
Bandingkan kuadrat sisi terpanjang dengan jumlah kuadrat yang lain. 5, 6, 7: 49 kurang dari 61, jadi lancip. 4, 5, 8: 64 lebih dari 41, jadi tumpul.

## Jarak dan diagonal ruang
Jarak titik (1, 2) dan (7, 10): mendatar 6, tegak 8, jadi 10 satuan. Diagonal ruang balok 3 × 4 × 12: alasnya 5, lalu √(5² + 12²) = 13.

## Memeriksa pojok kelas
Dari sudut kelas ukur 60 cm sepanjang satu dinding dan 80 cm sepanjang dinding lain. Ukur jarak kedua tanda. Kalau tepat 100 cm, sudutnya siku-siku. Periksa empat sudut. Kalau hasilnya 101 cm, sudutnya lebih besar atau lebih kecil daripada 90°?
