## Ketika lembar kerja tidak cukup lagi
Perpustakaan sekolah mencatat peminjaman di satu lembar kerja. Lama-lama, nama “Siti Aminah” tertulis dengan tiga cara, dan dua petugas saling menimpa catatan. **Basis data** dibuat untuk masalah seperti ini: banyak data, banyak pengguna, satu aturan.

!pic id_tabel

## Kunci primer: siapa sebenarnya kamu?
Dua siswa bisa bernama sama. NISN tidak. Kunci primer yang baik itu unik, tidak kosong, dan **tidak berubah**. Nomor ponsel unik, tetapi orang sering menggantinya.

## Tabel untuk latihan
| nama | kelas | nilai |
| Ayu | 10A | 88 |
| Beni | 10B | 72 |
| Citra | 10A | 95 |
| Dodi | 10B | 80 |
| Eka | 10A | 67 |

## Membaca kueri seperti kalimat
```sql
SELECT nama, nilai
FROM Siswa
WHERE kelas = '10A' AND nilai >= 80
ORDER BY nilai DESC;
```

“Ambil nama dan nilai, dari tabel Siswa, yang kelasnya 10A dan nilainya paling sedikit 80, urutkan dari yang terbesar.” Hasilnya:

| nama | nilai |
| Citra | 95 |
| Ayu | 88 |

SELECT memilih **kolom**, WHERE memilih **baris**. Kebanyakan kesalahan pemula berasal dari menukar keduanya.

## AND dan OR yang bercampur
AND dikerjakan sebelum OR. Bandingkan:

- `kelas=’10A’ OR kelas=’10B’ AND nilai>90` → semua siswa 10A, ditambah siswa 10B yang nilainya di atas 90.
- `(kelas=’10A’ OR kelas=’10B’) AND nilai>90` → hanya Citra.

Kalau ragu, pakailah kurung.

## Meringkas dengan fungsi agregat
::: Rata-rata per kelas
? Apa hasil SELECT kelas, AVG(nilai) FROM Siswa GROUP BY kelas?
Kelompok 10A: 88, 95, 67. Jumlahnya 250, rata-ratanya sekitar 83,3.
Kelompok 10B: 72 dan 80. Rata-ratanya 76.
= dua baris: 10A sekitar 83,3 dan 10B 76
:::

`COUNT(*)` menghitung baris, `SUM(nilai)` menjumlahkan isinya. Untuk menjawab “ada berapa siswa?”, yang benar COUNT.

## Mencari dengan pola
`LIKE ’A%’` berarti diawali huruf A. Tanda % mewakili apa saja, termasuk kosong. Jadi `LIKE ’%a%’` menemukan nama yang memuat huruf a di mana pun.

Untuk data yang kosong, jangan menulis `= NULL`. Tulislah `IS NULL`. NULL berarti “tidak diketahui”, dan sesuatu yang tidak diketahui tidak bisa dikatakan sama dengan apa pun.

## Mengubah data: hati-hati!
```sql
UPDATE Siswa SET nilai = 90 WHERE nama = 'Ayu';
DELETE FROM Siswa WHERE nama = 'Eka';
```

Tanpa WHERE, perintah pertama mengubah nilai **semua** siswa menjadi 90, dan yang kedua mengosongkan tabel. Kebiasaan yang aman: jalankan dulu SELECT dengan syarat yang sama, lihat barisnya, baru ubah.

## Mengapa dipecah menjadi beberapa tabel?
Kalau alamat penerbit ditulis di setiap buku, pindah alamat berarti mengubah ratusan baris. Dengan tabel Penerbit tersendiri, cukup satu baris. Setiap fakta disimpan **di satu tempat saja**.

## Basis data kantin
Rancang dua tabel untuk kantin sekolahmu: Menu dan Penjualan. Tentukan kolom, kunci primer, dan kunci tamunya. Lalu tulis tiga pertanyaan yang ingin dijawab pemilik kantin, beserta kuerinya.
