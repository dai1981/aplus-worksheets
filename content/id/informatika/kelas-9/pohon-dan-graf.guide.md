## Pohon yang akarnya di atas
Silsilah keluarga, bagan pertandingan, dan folder di komputermu punya bentuk yang sama: satu titik awal yang bercabang terus. Ilmuwan komputer menggambarnya terbalik, akar di atas dan daun di bawah.

!tree C:(Sekolah(IPA,IPS),Foto(2026,2027)) | Setiap folder hanya punya satu folder induk.

## Apa bedanya dengan graf biasa?
Pohon adalah graf yang **tersambung** dan **tidak punya siklus**. Akibatnya:

- Dari satu simpul ke simpul lain hanya ada **satu** jalan.
- Dengan n simpul selalu ada n − 1 sisi.
- Hapus satu sisi saja, pohonnya terbelah dua. Tambah satu sisi, muncul siklus.

Jaringan jalan sengaja **bukan** pohon, supaya ada jalan lain kalau satu jembatan rusak.

## Pohon pencarian biner
Aturannya satu: di setiap simpul, semua yang di kiri lebih kecil dan semua yang di kanan lebih besar. Mari sisipkan 50, 30, 70, 20, 40, 60 satu per satu.

!tree 50(30(20,40),70(60,)) | 60 lebih besar dari 50, jadi ke kanan. Lebih kecil dari 70, jadi ke kiri.

Penyisipan selalu dimulai dari **akar** dan berakhir di tempat kosong. Simpul lama tidak pernah digeser.

::: Mencari 40
? Berapa perbandingan untuk menemukan 40 di pohon ini?
40 dibandingkan dengan 50: lebih kecil, ke kiri.
40 dibandingkan dengan 30: lebih besar, ke kanan.
40 dibandingkan dengan 40: sama.
= 3 perbandingan
:::

## Urutan datang mengubah bentuk
Kalau yang disisipkan 10, 20, 30, 40 dalam keadaan sudah urut, pohonnya hanya memanjang ke kanan seperti tali. Pencariannya menjadi selambat pencarian berurutan. Pohon yang **seimbang** jauh lebih berguna.

## Tiga cara berjalan
| Cara | Urutannya | Hasil pada pohon tadi |
| preorder | akar, kiri, kanan | 50 30 20 40 70 60 |
| inorder | kiri, akar, kanan | 20 30 40 50 60 70 |
| postorder | kiri, kanan, akar | 20 40 30 60 70 50 |

Cara mengingatnya: kata *pre*, *in*, dan *post* memberi tahu **kapan akar disebut**: sebelum, di tengah, atau sesudah. Kiri selalu mendahului kanan.

Postorder berguna untuk menghitung ukuran folder. Kamu harus tahu ukuran semua isinya sebelum bisa menyebut ukuran folder itu sendiri.

## Pohon keputusan
Permainan “Tebak hewan” juga memakai pohon. Setiap pertanyaan adalah simpul, setiap jawaban adalah cabang.

!tree Bisa_terbang?(Berbulu?(Elang,Kelelawar),Hidup_di_air?(Pesut,Komodo)) yn | Dengan 2 pertanyaan kamu membedakan 4 hewan. Dengan 10 pertanyaan, 1.024 hewan.

## Menanam pohon di kelas
Setiap siswa menulis tanggal lahirnya (1–31) di kertas. Siswa pertama menjadi akar dan berdiri di depan. Yang lain maju satu per satu dan mencari tempatnya di kiri atau kanan. Setelah selesai, bacalah secara inorder. Apa yang kalian temukan? Bagaimana kalau ada dua tanggal yang sama?
