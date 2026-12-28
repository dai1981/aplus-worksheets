## Memutar film ke belakang
Turunan mengubah jarak menjadi kecepatan. Kalau yang diketahui kecepatannya, bagaimana menemukan jaraknya? Kita mencari fungsi yang turunannya sudah diketahui. Itulah integral tak tentu.

Turunan x³ adalah 3x². Jadi ∫3x² dx = x³ + **C**.

## Mengapa ada C?
x³, x³ + 5, dan x³ − 100 semuanya punya turunan 3x². Turunan melupakan tinggi grafik. C adalah pengakuan jujur bahwa informasi itu hilang.

!fn -2 2 -4 6 1 1 x^2 x^2+2 x^2-3 | Semua kurva x² + C sejajar, gradiennya sama di setiap x

## Membalik aturan pangkat
Turunan: kali pangkat, kurangi satu. Kebalikannya: **tambah satu, bagi pangkat baru**.

| ∫ | Hasil |
| 6x² | 2x³ + C |
| 5 | 5x + C |
| √x = x^(1/2) | {2/3}x^(3/2) + C |
| {1//x³} = x⁻³ | −{1//2x²} + C |

Untuk x⁻¹ aturan ini gagal: kita akan membagi dengan nol. Fungsi itu punya integral jenis lain, logaritma natural.

## Rapikan dulu
Tidak ada aturan “integral hasil kali = hasil kali integral”. Kalikan atau bagilah lebih dulu.

∫(x + 2)(x − 3) dx = ∫(x² − x − 6) dx = {x³//3} − {x²//2} − 6x + C.

∫{x² + 1//√x} dx = ∫(x^(3/2) + x^(−1/2)) dx = {2/5}x^(5/2) + 2√x + C.

## Substitusi: aturan rantai dari belakang
::: ∫2x(x² + 1)⁴ dx
? Apa yang ada di dalam, dan apakah turunannya terlihat?
u = x² + 1, du = 2x dx
∫u⁴ du = {u⁵//5} + C
= {(x² + 1)⁵//5} + C
:::

Kalau yang tersedia hanya x dx, tulis x dx = ½ du. Untuk (ax + b)ⁿ hasilnya dibagi a **dan** n + 1.

## Menemukan C
f′(x) = 6x − 2 dan f(1) = 4. f(x) = 3x² − 2x + C, 3 − 2 + C = 4, C = 3. Satu titik memilih satu kurva dari seluruh keluarganya.

## Gerak jatuh
Percepatan −10 m/s². Kecepatan v = −10t + C, dengan v(0) = 20 maka C = 20. Tinggi h = −5t² + 20t + 25 kalau dilempar dari 25 m. Setiap integrasi memerlukan satu keterangan awal.

## Periksa dengan menurunkan
Setiap jawaban integral bisa diperiksa dalam sepuluh detik: turunkan. Tidak ada alasan untuk menyerahkan integral yang salah.

## Dari spidometer ke odometer
Saat menjadi penumpang, catat angka spidometer setiap 10 detik selama 3 menit. Gambar grafiknya. Taksir jaraknya dari grafik itu, lalu bandingkan dengan odometer. Apa peran C dalam cerita ini?
