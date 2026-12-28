## Awan titik
Setiap siswa menjadi satu titik: x jam belajar, y nilai. Satu titik tidak bercerita apa-apa. Tiga puluh titik membentuk awan yang punya **arah**.

!xy 10 1 1,3 2,4 3,4 4,6 5,5 6,7 7,8 8,7 9,9 | Naik ke kanan: korelasi positif

| Bentuk awan | Nilai r |
| rapat menaik | mendekati 1 |
| rapat menurun | mendekati −1 |
| menyebar bulat | mendekati 0 |
| melengkung rapat | bisa juga dekat 0 |

Baris terakhir penting: r hanya mengukur hubungan yang **lurus**. Gambar diagramnya dulu, baru hitung r.

## Garis terbaik menurut siapa?
Untuk setiap titik ada selisih tegak antara y sebenarnya dan ŷ pada garis, disebut **residu**. Garis regresi adalah garis yang jumlah kuadrat residunya paling kecil. Kuadrat dipakai supaya selisih atas dan bawah tidak saling menghapus.

::: Menghitung dengan tangan
? x: 1, 2, 3, 4, 5 dan y: 2, 4, 5, 4, 10
x̄ = 3, ȳ = 5
Σ(x − x̄)(y − ȳ) = 6 + 1 + 0 − 1 + 10 = 16
Σ(x − x̄)² = 10, jadi b = 1,6
a = 5 − 1,6 × 3 = 0,2
= ŷ = 0,2 + 1,6x
:::

Garis selalu melalui (x̄, ȳ).

## Membaca a dan b
ŷ = 40 + 5x: setiap tambahan satu jam **berkaitan dengan** kenaikan rata-rata 5 nilai. Angka 40 adalah perkiraan untuk nol jam, yang bermakna hanya kalau data di sekitar nol memang ada.

## Seberapa jauh boleh meramal?
Datanya dari 1 sampai 9 jam. Untuk 7,5 jam ramalannya wajar. Untuk 30 jam rumus memberi nilai 190. Garisnya tidak tahu bahwa nilai paling tinggi 100. Meramal di luar rentang data disebut ekstrapolasi dan sangat rapuh.

## r² sebagai bagian yang dijelaskan
r = 0,8 menghasilkan r² = 0,64: sekitar 64% keragaman y berkaitan dengan x lewat garis itu. Sisanya berasal dari hal lain.

## Korelasi bukan sebab
Penjualan es dan kasus tenggelam naik bersama. Es tidak menenggelamkan orang; **cuaca panas** menaikkan keduanya. Tanyakan selalu: adakah penyebab ketiga? Bisakah arahnya terbalik? Mungkinkah kebetulan?

## Satu titik yang nakal
Tambahkan titik (10, 1). Garisnya langsung mendatar. Pencilan menarik garis dengan kuat, karena residunya dikuadratkan.

## Meramal dengan data kelasmu
Kumpulkan panjang lengan bawah dan tinggi badan 15 orang. Gambar, tarik garis dengan mata, lalu hitung dengan lembar kerja. Sembunyikan satu orang, ramalkan tingginya. Berapa selisihnya? Apakah garismu berlaku juga untuk anak berusia tiga tahun?
