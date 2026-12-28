## Satu panggung, empat cara berpikir
Kelasmu mendapat tugas menggelar pentas seni. Kalau dipikir sekaligus, kepala terasa penuh. Coba pecah dengan empat pertanyaan ini.

| Pertanyaan | Nama caranya | Pada pentas seni |
| Bagian kecilnya apa saja? | dekomposisi | panggung, acara, konsumsi |
| Apa yang berulang? | pengenalan pola | setiap penampil: naik, tampil, turun |
| Apa yang boleh diabaikan? | abstraksi | denah panggung tidak perlu warna tirai |
| Apa urutannya? | algoritma | susunan acara dari pembuka sampai penutup |

Keempatnya tidak harus dikerjakan berurutan. Sering kali kamu kembali memecah lagi setelah menemukan pola.

## Memecah sampai terasa ringan
!tree Pentas_seni(Acara(MC,Tari),Tempat(Tenda,Kursi),Konsumsi(Snack,Air)) | Berhentilah memecah ketika setiap bagian bisa dikerjakan satu atau dua orang.

Tanda bahwa pecahanmu masih terlalu besar: temanmu bertanya, “Jadi aku harus mulai dari mana?”

## Pola menghemat tenaga
!batik k p c k p c ? | Motif ini berulang setiap tiga gambar.

Kamu tidak perlu menggambar 50 petak untuk tahu petak ke-50. Cukup lihat sisa pembagiannya.

::: Petak ke-50
? Motif berulang setiap 3 petak: kawung, parang, ceplok. Motif apa di petak ke-50?
50 dibagi 3 bersisa 2, karena 3 × 16 = 48.
Sisa 2 berarti sama dengan petak ke-2.
= parang
:::

Kalau sisanya 0, petaknya sama dengan petak **terakhir** dalam pola, bukan petak pertama.

## Abstraksi: peta yang sengaja tidak lengkap
Peta jalur KRL di dinding stasiun tidak menunjukkan kelokan rel yang sebenarnya. Jaraknya pun tidak sesuai. Peta itu tetap berguna, sebab penumpang hanya perlu tahu urutan stasiun dan tempat berganti kereta.

- Untuk **masinis**, kelokan rel justru penting.
- Untuk **petugas kebersihan**, letak tempat sampah yang penting.

Jadi “detail yang tidak penting” bergantung pada siapa yang memakai dan untuk apa.

## Algoritma untuk robot
!robot 5 4 1,4,U F2 TR F3 goal=4,2 | Maju 2, belok kanan, maju 3.

Robot tidak menebak maksudmu. Ia melakukan **persis** yang tertulis. Perhatikan: “belok kanan” hanya memutar badan robot. Ia masih berdiri di petak yang sama sampai ada perintah maju.

1. Tulis posisi awal dan arah hadapnya.
2. Kerjakan satu perintah saja.
3. Tulis lagi posisi dan arahnya.

Cara ini terasa lambat, tetapi hampir tidak pernah salah.

## Algoritma yang baik itu seperti apa?
- **Jelas**: “tambahkan sedikit garam” membingungkan, “tambahkan satu sendok teh garam” tidak.
- **Ada akhirnya**: “aduk terus” tidak pernah selesai, “aduk sampai mengental” bisa selesai.
- **Memberi hasil** yang bisa diperiksa.

## Permainan: teman jadi robot
Tulis perintah untuk membuat teh manis, lalu minta temanmu menjalankannya **persis** seperti tertulis. Kalau kamu lupa menulis “buka tutup gula”, sendoknya akan membentur tutup. Perbaiki tulisanmu dan ulangi. Kegiatan memperbaiki itulah yang nanti disebut debugging.
