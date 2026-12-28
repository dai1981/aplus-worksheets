## Dari cerita menjadi diagram
“Anggota boleh meminjam banyak buku. Setiap peminjaman punya tanggal.” Dari kalimat seperti ini lahirlah **ERD**. Kata benda menjadi entitas, kata kerja menjadi hubungan.

!pic id_erd

## Tiga macam hubungan
| Hubungan | Contoh | Cara menyimpannya |
| satu ke satu | siswa – kartu pelajar | satu tabel, atau kunci tamu yang unik |
| satu ke banyak | wali kelas – siswa | kunci tamu di sisi **banyak** |
| banyak ke banyak | siswa – ekskul | tabel penghubung |

Mengapa kunci tamunya di sisi banyak? Setiap siswa punya satu wali kelas, jadi cukup satu kolom. Kalau diletakkan di tabel wali kelas, kamu memerlukan 36 kolom untuk 36 siswa.

Untuk siswa dan ekskul, buat tabel **Ikut** yang berisi pasangan (nis, id_ekskul). Kunci primernya gabungan keduanya.

## Dua tabel untuk latihan
| Siswa: nis | nama | id_kelas |
| 1 | Ayu | 12A |
| 2 | Beni | 12B |
| 3 | Citra | 12A |
| 4 | Dodi | (kosong) |

| Kelas: id_kelas | wali |
| 12A | Bu Sari |
| 12B | Pak Joko |
| 12C | Bu Tia |

```sql
SELECT nama, wali
FROM Siswa
JOIN Kelas ON Siswa.id_kelas = Kelas.id_kelas;
```

Hasilnya tiga baris: Ayu, Beni, Citra. Dodi hilang karena tidak punya kelas, dan Bu Tia hilang karena tidak punya siswa. JOIN biasa hanya menyimpan yang **berpasangan**. Untuk mempertahankan semua siswa, pakai `LEFT JOIN`. Wali Dodi menjadi NULL.

Kalau baris ON terlupa, setiap siswa dipasangkan dengan setiap kelas: 4 × 3 = 12 baris yang sebagian besar tidak masuk akal.

## WHERE dan HAVING
Urutan kerjanya berbeda dari urutan menulisnya:

!flow rock=FROM ; leaf=WHERE ; nest=GROUP_BY ; owl=HAVING | SELECT dan ORDER BY dikerjakan paling akhir.

- WHERE menyaring **baris**, sebelum dikelompokkan.
- HAVING menyaring **kelompok**, sesudah dihitung.

::: Kelas yang ramai
? Tampilkan kelas yang mempunyai lebih dari satu siswa dalam tabel di atas.
Kelompokkan menurut id_kelas dan hitung: 12A ada 2, 12B ada 1.
Syaratnya tentang hasil hitungan, jadi memakai HAVING COUNT(*) > 1.
= hanya 12A
:::

## Normalisasi: satu fakta, satu tempat
Bayangkan satu tabel besar berisi nama siswa, kelas, wali, dan nomor telepon wali. Tiga masalah muncul:

- **Mengubah**: Bu Sari berganti nomor, dan puluhan baris harus diperbaiki.
- **Menghapus**: siswa terakhir pindah, dan data walinya ikut hilang.
- **Menambah**: wali baru belum bisa dicatat sebelum punya siswa.

Pecahlah menurut pertanyaan: “Kolom ini bercerita tentang apa?” Nomor telepon bercerita tentang wali, bukan siswa. Jadi tempatnya di tabel wali.

## Integritas dan transaksi
Kunci tamu melarang siswa masuk ke kelas 12Z yang tidak ada. Itu **integritas referensial**.

Memindahkan uang berarti mengurangi satu rekening dan menambah yang lain. Kalau listrik padam di antaranya, uangnya hilang. **Transaksi** membuat keduanya terjadi bersama atau tidak sama sekali.

## Jangan menyambung kueri dari ketikan pengguna
Kalau nama yang diketik langsung disambung ke kueri, orang jahat bisa mengetik potongan SQL. Serangan ini disebut **SQL injection**. Pakailah parameter, misalnya `WHERE nama = ?`, dan biarkan pustaka mengisinya dengan aman.

## Basis data untuk usaha di sekitarmu
Wawancarai pemilik warung, penjahit, atau bengkel. Apa yang mereka catat? Buat ERD-nya dengan paling sedikit tiga entitas, tentukan kunci-kuncinya, dan tulis satu kueri JOIN dengan GROUP BY yang jawabannya benar-benar ingin mereka ketahui.
