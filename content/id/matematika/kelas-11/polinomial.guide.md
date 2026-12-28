## Dari kotak karton
Karton 20 cm × 14 cm dipotong persegi x di setiap pojok lalu dilipat menjadi kotak. Volumenya x(20 − 2x)(14 − 2x) = 4x³ − 68x² + 280x. Tiga ukuran dikalikan, muncullah polinomial berderajat **tiga**.

## Membagi seperti porogapit
P(x) = (x − a) × H(x) + S. Sama seperti 29 = 4 × 7 + 1. Sisa berderajat lebih kecil daripada pembaginya; untuk pembagi x − a sisanya hanya bilangan.

## Horner
::: (2x³ − 3x² + 5) : (x − 2)
? Koefisien 2, −3, 0, 5 (suku x tidak ada, tulis 0)
2 turun
−3 + 2 × 2 = 1
0 + 1 × 2 = 2
5 + 2 × 2 = 9
= hasil bagi 2x² + x + 2, sisa 9
:::

Melupakan angka 0 menggeser semua hasil. Untuk pembagi x + 3 gunakan **−3**.

## Mengapa sisanya P(a)?
Masukkan x = a ke dalam P(x) = (x − a)H(x) + S. Suku pertama menjadi nol, jadi P(a) = S. Satu baris, dan teoremanya terbukti. Periksa contoh tadi: 2 × 8 − 3 × 4 + 5 = 9.

Kalau P(a) = 0, tidak ada sisa, dan (x − a) adalah **faktor**.

## Mencari faktor
x³ − 6x² + 11x − 6. Akar bulat harus membagi −6: coba ±1, ±2, ±3, ±6. P(1) = 0. Horner memberi x² − 5x + 6 = (x − 2)(x − 3). Selesai: (x − 1)(x − 2)(x − 3).

!fn -1 4 -7 7 1 2 x^3-6*x^2+11*x-6 .A,1,0 .B,2,0 .C,3,0 | Setiap faktor menjadi titik potong

## Rasional juga mungkin
Untuk 2x³ + … dengan konstanta 3, akar rasional berbentuk {pembagi 3//pembagi 2}: ±1, ±3, ±½, ±{3/2}.

## Akar berulang
(x − 1)²(x + 2): di x = 1 grafiknya **menyentuh** sumbu x lalu berbalik, di x = −2 ia menembus. Pangkat genap menyentuh, pangkat ganjil menembus.

## Hubungan akar dan koefisien
Untuk ax³ + bx² + cx + d = 0: jumlah akar −{b//a}, hasil kali akar −{d//a}, jumlah hasil kali berpasangan {c//a}.

## Sisa oleh pembagi kuadrat
P(x) dibagi (x − 1)(x + 2) bersisa ax + b. P(1) = 5 dan P(−2) = −1: a + b = 5, −2a + b = −1, jadi a = 2, b = 3. Sisanya 2x + 3.

## Merancang roller coaster
Rancang fungsi berderajat empat yang menyentuh tanah di x = 0 dan x = 6 serta menembus di dua tempat lain. Tulis dalam bentuk faktor, gambarkan dengan aplikasi grafik, dan atur koefisien depannya supaya tingginya masuk akal. Apa yang harus diubah agar keretanya tidak pernah masuk ke bawah tanah?
