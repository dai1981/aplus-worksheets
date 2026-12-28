## Mengajar dengan contoh, bukan dengan aturan
Bagaimana menjelaskan cara membedakan jeruk nipis dan jeruk manis kepada komputer? “Kalau kuning maka…” Selalu ada pengecualian. Pembelajaran mesin mengambil jalan lain: beri banyak contoh berlabel, dan biarkan program mencari polanya sendiri.

| Pemrograman biasa | Pembelajaran mesin |
| aturan + data → jawaban | data + jawaban → aturan |

## k tetangga terdekat
Buah baru diletakkan di antara contoh yang sudah dikenal. Siapa tetangganya?

!pic id_tetangga

Dengan k = 3, dua tetangga berkata jeruk nipis dan satu berkata jeruk manis. Mayoritas menang.

- k terlalu kecil: satu contoh yang salah label bisa menipu.
- k terlalu besar: contoh yang jauh ikut bersuara.
- k ganjil menghindari hasil seri untuk dua kelas.

## Mengapa data uji harus dipisahkan?
!pic id_latihuji

Kalau guru memberi soal ujian yang persis sama dengan latihan, nilai tinggi tidak membuktikan apa-apa. Murid mungkin hanya menghafal. Model pun begitu. Model yang hebat pada data latih dan buruk pada data baru disebut **overfitting**.

## Akurasi bisa menipu
::: Detektor yang malas
? Dari 1.000 transaksi, 10 adalah penipuan. Sebuah program selalu menjawab “aman”. Berapa akurasinya?
Ia benar pada 990 transaksi.
990 : 1.000 = 0,99.
= 99%, padahal tidak satu pun penipuan tertangkap
:::

Karena itu lihat juga **jenis kesalahannya**. Untuk deteksi penyakit, melewatkan orang sakit lebih berbahaya daripada memeriksa ulang orang sehat. Untuk penyaring spam justru sebaliknya: membuang surel penting lebih merugikan.

## Bias masuk lewat data
Aplikasi pengenal suara dilatih terutama dengan satu logat. Penutur dengan logat lain dari daerah lain sering tidak dipahami. Tidak ada yang berniat jahat. Datanya saja yang tidak mewakili semua orang.

Tiga pertanyaan sebelum mempercayai sebuah sistem AI:

1. Datanya dari siapa? Siapa yang tidak ada di dalamnya?
2. Siapa yang memberi label?
3. Siapa yang dirugikan kalau hasilnya salah, dan bisakah ia mengajukan keberatan?

## AI generatif: pandai menyambung kata
Model bahasa menebak kata berikutnya yang paling cocok, berdasarkan teks yang sangat banyak. Ia tidak memeriksa kenyataan. Karena itu ia bisa menulis judul buku yang tidak pernah ada dengan sangat meyakinkan. Ini disebut **halusinasi**.

| Cocok untuk | Harus diperiksa | Jangan |
| mencari ide | tanggal dan angka | data pribadi |
| memperbaiki kalimat | kutipan dan sumber | keputusan medis |
| membuat latihan soal | terjemahan istilah | mengaku karyamu |

Kalau kamu memakai AI untuk tugas, ikuti aturan gurumu dan sebutkan bagian mana yang dibantu.

## Belajar tanpa label
Ada juga cara lain. **Klasterisasi** mengelompokkan data yang mirip tanpa diberi nama kelompoknya. **Pembelajaran penguatan** belajar dari hadiah dan hukuman, seperti melatih program bermain catur.

## Melatih “AI” dari teman sebangku
Siapkan 20 foto daun, 10 mangga dan 10 jambu. Pakai 14 untuk melatih seseorang yang belum bisa membedakannya, tanpa menjelaskan aturannya. Uji dengan 6 sisanya dan hitung akurasinya. Lalu tanyakan: ciri apa yang ia pakai? Mungkin ia melihat **latar belakang** fotonya, bukan daunnya. Kesalahan seperti ini juga terjadi pada mesin.
