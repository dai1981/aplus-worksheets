## Mesin yang memperbaiki tebakannya
Kamu menebak harga rumah kos dari ukuran kamarnya. Tebakan pertamamu meleset. Kamu geser sedikit ke arah yang benar, lalu mencoba lagi. Setelah ribuan kali, tebakanmu cukup baik. Sebagian besar pembelajaran mesin bekerja seperti ini: **menebak, mengukur kesalahan, memperbaiki sedikit**.

## Mengenali jenis masalahnya
| Pertanyaan | Jenis |
| Apakah surel ini spam? | klasifikasi |
| Berapa suhu besok? | regresi |
| Kelompok pembeli apa saja yang ada? | klasterisasi |
| Langkah apa yang memberi nilai tertinggi? | pembelajaran penguatan |

Yang pertama dan kedua memerlukan **label**. Bedanya: kategori atau bilangan.

## Regresi: garis terbaik
Harga kos (ratus ribu rupiah) terhadap luas kamar:

!fn 0 14 0 14 2 2 0.8*x+2 .9_m²,9,9 .6_m²,6,7 .12_m²,12,11.4 | Garis ini meringkas polanya. Tidak semua titik terletak tepat di atasnya.

::: Memakai garisnya
? Model: harga = 0,8 × luas + 2, dalam ratus ribu rupiah. Berapa perkiraan untuk kamar 10 m²?
0,8 × 10 = 8.
8 + 2 = 10.
= 10 ratus ribu, yaitu Rp1.000.000
:::

Bagaimana dengan kamar 100 m²? Rumusnya tetap memberi jawaban, tetapi tidak ada data sebesar itu saat latihan. Meramal jauh di luar data latih sangat berisiko.

## Matriks kebingungan
Model mendeteksi buah busuk. Dari 100 buah:

| | Ditebak busuk | Ditebak baik |
| sebenarnya busuk | 18 | 2 |
| sebenarnya baik | 8 | 72 |

- **Akurasi**: (18 + 72) dari 100, yaitu 90%.
- **Presisi**: dari 26 yang ditebak busuk, 18 benar. Sekitar 69%.
- **Recall**: dari 20 yang busuk, 18 tertangkap. 90%.

Pedagang yang tidak mau membuang buah baik mementingkan presisi. Rumah sakit yang mencari pasien sakit mementingkan recall.

## Menghafal atau memahami?
| | Data latih | Data uji |
| terlalu sederhana (underfitting) | buruk | buruk |
| pas | baik | baik |
| menghafal (overfitting) | sangat baik | buruk |

Tanda bahayanya adalah **jarak** antara kedua kolom. Obat overfitting: data lebih banyak, model lebih sederhana, atau berhenti berlatih lebih awal.

## Tiga tumpukan data
Kalau kamu mencoba dua puluh model dan memilih yang terbaik pada data uji, data uji itu sebenarnya sudah ikut melatih pilihanmu. Karena itu data dibagi tiga: **latih** untuk belajar, **validasi** untuk memilih, dan **uji** yang disentuh sekali saja di akhir.

Kebocoran lain: foto yang hampir sama dari pasien yang sama masuk ke latih dan uji. Hasilnya indah, tetapi palsu.

## Jaringan saraf tiruan
Satu neuron mengalikan setiap masukan dengan bobot, menjumlahkan, dan memutuskan seberapa kuat ia menyala. Ribuan neuron disusun berlapis. Berlatih berarti mengubah bobot-bobotnya. Hasilnya bisa sangat baik, tetapi alasannya sulit dijelaskan. Untuk keputusan tentang manusia, itu masalah yang serius.

## Rantai tanggung jawab
Sebuah model menolak permohonan beasiswa. Data lamanya berasal dari zaman ketika siswa dari desa jarang mendaftar. Model “belajar” bahwa siswa desa jarang diterima. Siapa yang bertanggung jawab: pembuat model, pengumpul data, atau lembaga yang memakainya? Keputusan penting harus bisa **dijelaskan dan digugat**, dan harus ada manusia yang memutuskan di akhir.

## Melatih model tanpa kode
Dengan alat pelatihan gambar di peramban, latih model yang membedakan dua gerakan tangan. Pakai 20 contoh dari satu orang, lalu uji pada orang lain. Turunkah akurasinya? Tambahkan contoh dari lima orang dengan latar yang berbeda, lalu uji lagi. Tulis kesimpulanmu tentang keragaman data.
