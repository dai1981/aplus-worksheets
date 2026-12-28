## Satu detik yang sangat sibuk
Kamu mengetik alamat situs dan menekan Enter. Kurang dari satu detik kemudian halamannya muncul. Di dalam satu detik itu terjadi lebih banyak hal daripada yang kamu bayangkan.

!pic id_kabellaut

## Tujuh langkah di balik Enter
1. Peramban memeriksa apakah alamat IP-nya sudah pernah dicatat.
2. Kalau belum, ia bertanya kepada server **DNS**.
3. Peramban membuka sambungan ke alamat itu.
4. Kunci enkripsi disepakati (HTTPS).
5. Peramban meminta halaman.
6. Server menjawab dengan HTML dalam bentuk paket-paket.
7. Peramban membaca HTML dan meminta gambar-gambarnya satu per satu.

## DNS bekerja berjenjang
Tidak ada satu komputer yang tahu semua nama. Untuk `www.sekolahku.sch.id`, pencarian berjalan dari **belakang**:

!flow tree=akar ; leaf=.id ; plant=.sch.id ; seed=sekolahku | Setiap tingkat hanya tahu siapa yang harus ditanya berikutnya.

Jawabannya dicatat untuk sementara di banyak tempat. Karena itu kunjungan kedua lebih cepat.

## Empat lapisan
!pic id_lapisan

Setiap lapisan membungkus isi dari lapisan di atasnya, seperti surat dalam amplop, amplop dalam karung, karung dalam truk. Di tujuan semuanya dibuka dalam urutan terbalik.

Keuntungannya: lapisan bisa diganti tanpa mengubah yang lain. Kamu berpindah dari wifi ke data seluler, dan perambanmu tidak perlu tahu.

## Router tidak mengenal seluruh jalan
Router hanya melihat alamat tujuan dan memilih **lompatan berikutnya** yang paling baik. Seperti bertanya jalan di setiap kampung: tidak ada yang tahu seluruh rute, tetapi setiap orang tahu harus ke arah mana.

## Bandwidth dan latensi
| Istilah | Seperti jalan raya | Terasa saat |
| bandwidth | banyaknya lajur | mengunduh file besar |
| latensi | lamanya perjalanan satu mobil | bermain gim, panggilan video |

::: Mengapa permainannya tersendat?
? Kecepatan unduh 100 Mbps, tetapi gerakan di gim terlambat. Apa sebabnya?
Data gim sangat kecil, jadi 100 Mbps lebih dari cukup.
Yang terasa adalah waktu pergi-pulang setiap pesan.
= latensinya tinggi, mungkin karena servernya jauh atau sinyal wifi terganggu
:::

Cahaya di dalam serat optik menempuh sekitar 200.000 km setiap detik. Ke server yang jauhnya 10.000 km diperlukan paling sedikit 50 milidetik, sekali jalan. Tidak ada peralatan mahal yang bisa mengalahkannya.

## Mengapa pulau-pulau dihubungkan kabel?
Satelit bisa menjangkau desa terpencil, tetapi kapasitasnya lebih kecil dan jaraknya jauh. Kabel laut serat optik membawa jauh lebih banyak data. Indonesia, dengan ribuan pulaunya, sangat bergantung padanya. Kalau satu kabel putus karena jangkar kapal atau gempa, lalu lintas dialihkan ke jalur lain dan terasa lebih lambat.

## Web bukan internet
Internet adalah jalannya. **Web** hanyalah salah satu yang lewat di atasnya, bersama surel, panggilan video, dan gim.

## Memerankan internet
Bagi peran: peramban, DNS, tiga router, dan server. Tulis permintaan di kertas berisi alamat pengirim dan tujuan. Jalankan sampai halaman kembali ke peramban. Lalu satu router “rusak”. Apakah pesannya masih bisa sampai?
