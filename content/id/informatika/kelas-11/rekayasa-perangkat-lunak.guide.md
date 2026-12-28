## Membangun rumah atau menanam kebun?
Rumah harus dirancang sampai selesai sebelum fondasinya digali. Kebun ditanam sedikit, dilihat hasilnya, lalu diperbaiki. **Waterfall** seperti membangun rumah. **Agile** seperti berkebun. Dua-duanya masuk akal, tergantung pekerjaannya.

| | Waterfall | Agile |
| kebutuhan | jelas sejak awal | terus berubah |
| pengguna melihat hasil | di akhir | setiap beberapa minggu |
| cocok untuk | alat medis, sistem kereta | aplikasi dan situs baru |

## Makin lambat ditemukan, makin mahal
!steps saat menulis kebutuhan ; saat merancang ; saat menguji ; setelah dipakai orang | Memperbaiki kesalahan yang sama menjadi makin berat.

Salah paham pada tahap analisis cukup diperbaiki dengan mengubah satu kalimat. Setelah aplikasi dipakai ribuan orang, kamu harus mengubah kode, data, dan kepercayaan.

## Kebutuhan fungsional dan nonfungsional
- **Fungsional**: apa yang dilakukan. “Siswa bisa meminjam buku.”
- **Nonfungsional**: seberapa baik. “Halaman terbuka dalam dua detik”, “bisa dipakai penyandang tunanetra”.

“Aplikasinya harus cepat” tidak bisa diuji. “Kurang dari dua detik pada jaringan 4G” bisa.

## Git: mesin waktu untuk tim
!pic id_git

Alur kerja sehari-hari:

```text
git pull                      ambil versi terbaru
git switch -c tombol-kirim    buat cabang baru
git add form.py               pilih perubahan
git commit -m "Tambah tombol kirim"
git push                      kirim ke repositori bersama
```

Konflik muncul ketika dua orang mengubah **baris yang sama**. Git tidak tahu siapa yang benar, jadi ia bertanya. Itu bukan kerusakan. Buka filenya, bicarakan, pilih, lalu commit lagi. Perubahan yang kecil dan sering digabung jarang menimbulkan konflik.

## Pesan commit yang menolong
“update” tidak memberi tahu apa-apa. “Perbaiki total yang salah saat diskon 0” memberi tahu apa dan mengapa. Bayangkan kamu mencari penyebab kesalahan enam bulan lagi, di antara 400 commit.

## Menguji secara bertingkat
| Tingkat | Yang diuji |
| unit | satu fungsi |
| integrasi | beberapa bagian bersama |
| sistem | seluruh aplikasi |
| penerimaan | apakah pengguna puas |

```py
def ongkir(berat):
    if berat <= 0:
        raise ValueError("berat harus positif")
    return 9000 * -(-berat // 1)

assert ongkir(1) == 9000
assert ongkir(1.2) == 18000
print("semua uji lolos")
---
semua uji lolos
```

Ongkos dihitung per kilogram yang dimulai, jadi 1,2 kg dihitung 2 kg. Uji ini disimpan dan dijalankan lagi setiap kali kode berubah, supaya perbaikan baru tidak merusak yang lama.

::: Kelas ekuivalensi
? Umur yang sah untuk mendaftar adalah 13 sampai 18. Data uji mana yang paling sedikit tetapi cukup?
Di bawah batas: 12. Tepat di batas: 13 dan 18. Di atas batas: 19.
Satu nilai biasa di tengah: 15.
Satu masukan yang bukan bilangan: "abc".
= enam data uji
:::

## Utang teknis
Jalan pintas seperti menyalin kode yang sama ke lima tempat menghemat waktu hari ini. Bunganya dibayar nanti, saat kelimanya harus diperbaiki. Sisihkan waktu untuk merapikan (**refactoring**): mengubah susunan kode tanpa mengubah perilakunya.

## Sprint satu minggu
Bentuk tim berempat. Pilih satu masalah di sekolah, tulis lima cerita pengguna, dan pilih **satu saja** untuk minggu ini. Setiap hari, bertemu lima menit: apa yang selesai, apa berikutnya, apa hambatannya. Di akhir minggu, tunjukkan hasilnya kepada pengguna sungguhan. Lalu bicarakan: apa yang akan kalian lakukan berbeda?
