## Kalau segitiganya tidak siku-siku
sin = depan : miring hanya berlaku pada segitiga siku-siku. Tetapi setiap segitiga bisa **dibelah** oleh garis tinggi menjadi dua segitiga siku-siku. Dari sanalah semua aturan ini lahir.

!geo A=0,0 B=7,0 C=2.5,3.5 D=2.5,0 [ABC] ~CD AC:b CB:a AB:c CD:t | Garis tinggi t milik kedua segitiga

Dari kiri t = b sin A, dari kanan t = a sin B. Keduanya sama: {a//sin A} = {b//sin B}. Itulah aturan sinus.

## Memilih aturan
| Diketahui | Pakai |
| dua sudut dan satu sisi | sinus |
| dua sisi dan sudut di depan salah satunya | sinus (hati-hati, bisa dua jawaban) |
| dua sisi dan sudut **apit** | kosinus |
| tiga sisi | kosinus |

## Aturan kosinus = Pythagoras + koreksi
c² = a² + b² − 2ab cos C. Kalau C = 90°, cos C = 0 dan tinggallah Pythagoras. Sudut tumpul punya kosinus negatif, sehingga c² menjadi **lebih besar**. Masuk akal: sudut melebar, sisi di depannya memanjang.

::: Tiga sisi
? a = 7, b = 5, c = 8. Berapa sudut A?
cos A = {25 + 64 − 49//2 × 5 × 8} = {40/80} = ½
= 60°
:::

Sisi yang dikurangkan adalah sisi di depan sudut yang dicari.

## Luas dengan dua sisi dan sudut
Tingginya b sin C, jadi luasnya ½ab sin C. Untuk a = 10, b = 6, C = 30°: ½ × 60 × ½ = 15.

## Elevasi dan depresi
Sudut elevasi diukur dari garis **mendatar** ke atas, depresi ke bawah. Dari mercusuar 60 m, kapal terlihat dengan depresi 30°. Sudut di kapal juga 30° (berseberangan). Jaraknya 60 : tan 30° = 60√3 ≈ 104 m.

## Dua jawaban yang sah
a = 6, b = 8, A = 40°. sin B = {8 sin 40°//6} ≈ 0,857. B bisa 59° atau 121°. Keduanya membentuk segitiga. Kalkulator hanya menampilkan yang pertama.

## Jarak dua pulau
Dari titik di pantai, dua pulau berjarak 4 km dan 7 km dengan sudut 120° di antaranya. d² = 16 + 49 + 28 = 93, jadi sekitar 9,6 km. Tanda menjadi tambah karena cos 120° = −½.

## Triangulasi sungai
Tanpa menyeberang, ukur lebar sungai atau jalan lebar. Tandai dua titik A dan B berjarak 20 m di tepi sini, pilih pohon C di seberang, ukur sudut A dan B. Hitung AC lalu lebarnya. Mengapa hasilnya buruk kalau kedua sudut hampir 90°?
