## Menyewa, bukan membeli
Situs pendaftaran sekolah ramai tiga hari dalam setahun. Kalau membeli server untuk hari teramai, 362 hari sisanya ia menganggur. Dengan komputasi awan, sekolah menyewa banyak selama tiga hari dan sedikit sepanjang tahun. Kelenturan ini disebut **elastisitas**.

!pic id_awan

## Analogi makan siang
| Model | Seperti | Yang kamu urus |
| IaaS | menyewa dapur | bahan, resep, memasak |
| PaaS | membawa bahan, koki memasak | resep dan bahannya |
| SaaS | makan di warung | memesan |

Makin ke bawah makin mudah, tetapi makin sedikit yang bisa kamu atur sendiri.

## Membandingkan biaya
::: Beli atau sewa?
? Server sendiri: Rp30.000.000 di awal dan Rp500.000 per bulan. Sewa: Rp1.500.000 per bulan. Setelah berapa bulan biayanya sama?
Setiap bulan, sewa lebih mahal 1.500.000 − 500.000 = 1.000.000.
Selisih awalnya 30.000.000.
30.000.000 : 1.000.000 = 30.
= 30 bulan
:::

Hitungan itu belum memasukkan listrik padam, perbaikan, dan orang yang merawatnya. Sebaliknya, sewa bergantung pada internet yang lancar.

## Tanggung jawab bersama
Penyedia awan menjaga gedung, mesin, dan jaringannya. **Kamu** tetap bertanggung jawab atas kata sandi, hak akses, dan data. Banyak kebocoran terjadi karena folder awan dibiarkan terbuka untuk umum, bukan karena penyedianya dibobol.

Tanyakan juga: di negara mana data disimpan? Bagaimana mengambilnya kembali kalau pindah penyedia?

## IoT dari ujung ke ujung
!pic id_sawah

| Tahap | Pertanyaan perancangnya |
| sensor | seberapa teliti dan seberapa sering? |
| jaringan | sejauh apa dan seirit apa? |
| pengolahan | di tempat atau di awan? |
| aktuator | apa yang terjadi kalau ia macet? |

## Jaringan yang mana?
- **Wifi**: cepat, boros listrik, puluhan meter.
- **Bluetooth**: irit, sangat dekat.
- **LoRa**: sangat irit, beberapa kilometer, tetapi hanya untuk pesan pendek. Cocok untuk sawah dan sungai.
- **Seluler**: jangkauannya luas, ada biaya langganan.

Sensor kelembapan mengirim beberapa byte setiap setengah jam. Ia tidak memerlukan wifi yang cepat, melainkan baterai yang tahan setahun.

## Mengolah di tepi
Mobil yang melihat anak menyeberang tidak boleh menunggu jawaban dari pusat data. Keputusannya diambil **di tempat**. Ini disebut *edge computing*. Yang dikirim ke awan hanya ringkasannya.

::: Data yang dihemat
? Kamera menghasilkan 2 GB setiap jam. Setelah diolah di tempat, yang dikirim hanya 5 MB per jam. Berapa GB yang dihemat dalam sehari?
Tanpa pengolahan: 24 × 2 = 48 GB.
Dengan pengolahan: 24 × 5 = 120 MB, yaitu 0,12 GB.
48 − 0,12 = 47,88.
= 47,88 GB
:::

## Mudah dilupakan, mudah dibobol
Bola lampu pintar dipasang lalu dilupakan bertahun-tahun. Sandinya masih bawaan pabrik, pembaruannya tidak pernah dipasang. Tiga kebiasaan: ganti sandinya, pasang pembaruan, dan pisahkan perangkat IoT di jaringan tamu.

Pertimbangkan juga privasi. Meteran listrik pintar bisa menunjukkan kapan rumahmu kosong.

## Kalau awan sedang mendung
Satu gangguan di pusat data besar bisa mematikan ribuan layanan sekaligus. Sistem yang penting disebar di beberapa lokasi. Dan pintu rumah pintar harus tetap bisa dibuka dengan kunci biasa.

## Rancangan untuk desamu
Pilih satu masalah nyata: tandon air, kebakaran lahan, parkir, atau sampah. Gambar rantainya dari sensor sampai aktuator. Tentukan jaringannya, apa yang diolah di tempat, dan berapa byte yang dikirim setiap hari. Terakhir, tulis satu kalimat: siapa yang dirugikan kalau alat ini salah membaca?
