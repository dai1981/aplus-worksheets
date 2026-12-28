## Kerja mesin gambar
Aplikasi gambar menyimpan bentuk sebagai titik. Memutar, mencerminkan, memperbesar: semuanya adalah satu operasi pada setiap titik, dan bisa ditulis sebagai **matriks**.

| Transformasi | Matriks |
| cermin sumbu x | [[1 0; 0 −1]] |
| cermin y = x | [[0 1; 1 0]] |
| putar θ | [[cos θ −sin θ; sin θ cos θ]] |
| dilatasi k | [[k 0; 0 k]] |

Lupa sebuah matriks? Tanyakan ke mana (1, 0) dan (0, 1) pergi. Itulah kolom-kolomnya.

## Komposisi: urutan menentukan
::: Dua urutan
? Titik (3, 1): cermin sumbu x, putar 90°
Cermin dulu: (3, −1), lalu (1, 3)
Putar dulu: (−1, 3), lalu (−1, −3)
= hasilnya berbeda
:::

T₂ ∘ T₁ berarti T₁ lebih dulu, dan matriksnya M₂M₁. Yang dikerjakan pertama berada paling **dekat** dengan titiknya, di sebelah kanan.

!xy4 4 P,3,1 A,1,3 B,-1,-3 | P dan dua bayangannya

## Pola komposisi
- Dua cermin sejajar berjarak d: translasi sejauh 2d.
- Dua cermin berpotongan dengan sudut α: rotasi sebesar 2α.
- Dua rotasi berpusat sama: sudutnya dijumlahkan.
- Dua dilatasi berpusat sama: faktornya dikalikan.

Cermin sumbu x lalu y = x: sudut di antaranya 45°, jadi rotasi 90°.

## Pusat yang bukan titik asal
Geser supaya pusatnya ke titik asal, lakukan transformasinya, geser kembali. Putar (5, 2) sejauh 90° mengelilingi (1, 1): (4, 1) → (−1, 4) → (0, 5).

## Mentransformasikan kurva
Cari bayangan garis y = 2x + 1 karena cermin y = x. (x′, y′) = (y, x), jadi x = y′ dan y = x′. Masukkan: x′ = 2y′ + 1, yaitu y = {x − 1//2}.

Yang diganti adalah x dan y **lama**. Nyatakan yang lama dengan yang baru, bukan sebaliknya.

## Determinan menghitung luas
Luas bayangan = |det M| × luas asal. Dilatasi 3: det = 9. Rotasi: det = 1. Cermin: det = −1, luasnya tetap tetapi arah putarannya terbalik.

## Transformasi yang meregangkan
[[2 0; 0 1]] hanya melebarkan ke arah x. Lingkaran x² + y² = 1 menjadi elips. Bangunnya tidak lagi sebangun.

## Membatalkan
Invers matriks mengembalikan semuanya. Rotasi 30° dibatalkan rotasi −30°. Untuk M₂M₁, batalkan M₂ lebih dulu.

## Logo dalam satu rumus
Rancang satu bentuk kecil dengan koordinat bulat. Hasilkan logo berputar enam kelopak dengan matriks rotasi 60° dalam lembar kerja. Lalu ganti salah satu matriks dengan [[1 0,5; 0 1]]. Apa yang terjadi, dan di mana kamu pernah melihat bentuk seperti itu pada huruf?
