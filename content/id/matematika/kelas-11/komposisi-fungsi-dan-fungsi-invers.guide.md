## Dua mesin berurutan
Toko memberi diskon 20% **dan** kupon Rp15.000. Harga Rp200.000. Diskon dulu: 160.000 − 15.000 = 145.000. Kupon dulu: 185.000 × 0,8 = 148.000. Urutan mesin mengubah hasil.

!flow crayon=x ; leaf=g ; star=f ; paper=f(g(x)) | (f ∘ g)(x): g bekerja lebih dulu

Dalam tulisan f ∘ g, yang dekat dengan x bekerja lebih dulu. Baca dari **kanan**.

## Menghitung komposisi
::: Dua urutan
? f(x) = 2x + 1, g(x) = x² − 3
(f ∘ g)(x) = 2(x² − 3) + 1 = 2x² − 5
(g ∘ f)(x) = (2x + 1)² − 3 = 4x² + 4x − 2
= berbeda
:::

Pakailah kurung ketika mengganti. Tanpa kurung, 2x² − 3 + 1 akan salah.

## Mencari salah satu fungsinya
(f ∘ g)(x) = 6x + 5 dan f(x) = 2x + 1. Maka 2g(x) + 1 = 6x + 5, g(x) = 3x + 2. Kalau yang diketahui g(x) = x + 2 dan (f ∘ g)(x) = x² + 4x: misalkan t = x + 2, x = t − 2, jadi f(t) = (t − 2)² + 4(t − 2) = t² − 4.

## Invers: menekan tombol batal
f mengalikan 3 lalu mengurangi 6. Inversnya **menambah 6 lalu membagi 3**: f⁻¹(x) = {x + 6//3}. Urutan dan operasinya terbalik.

!fn -4 6 -7 6 1 1 3*x-6 (x+6)/3 ~x | Grafik f dan f⁻¹ bercermin terhadap y = x

f⁻¹(x) **bukan** {1//f(x)}. Untuk f(4) = 6, f⁻¹(6) = 4, sedangkan 1 : f(4) = {1/6}.

## Siapa yang punya invers?
f(x) = x² mengirim 3 dan −3 ke 9. Ke mana 9 harus kembali? Tidak jelas, jadi inversnya bukan fungsi. Kalau domainnya dibatasi x ≥ 0, inversnya √x. Uji dengan garis mendatar: memotong grafik paling banyak sekali.

## Fungsi pecahan
f(x) = {2x + 1//x − 3}. Tulis y(x − 3) = 2x + 1, kumpulkan x: x(y − 2) = 3y + 1, jadi f⁻¹(x) = {3x + 1//x − 2}, x ≠ 2. Yang terlarang untuk f⁻¹ adalah nilai yang tidak pernah dicapai f.

## Domain komposisi
f(x) = √x, g(x) = x − 5. (f ∘ g)(x) = √(x − 5) hanya untuk x ≥ 5. Nilai g(x) harus diterima oleh f.

## Invers komposisi
(f ∘ g)⁻¹ = g⁻¹ ∘ f⁻¹. Memakai kaus kaki lalu sepatu; melepasnya sepatu lebih dulu.

## Sandi dua lapis
Ubah huruf menjadi bilangan 1–26. Lapis pertama f(x) = 3x + 2, lapis kedua g(x) = 100 − x. Kirim pesan pendek. Berikan rumus pembukanya sebagai **satu** fungsi. Mengapa f(x) = x² − 10x akan menjadi sandi yang buruk?
