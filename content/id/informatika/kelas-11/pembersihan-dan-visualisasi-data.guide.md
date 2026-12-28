## Tinggi badan 1.550 cm?
!pic id_kotor

Sebelum menghitung apa pun, bacalah datamu seperti membaca kesaksian. Mana yang mustahil? Mana yang diam? Mana yang dihitung dua kali?

## Mendiagnosis nilai yang aneh
Citra tercatat 1550. Ada tiga kemungkinan:

- salah ketik: seharusnya 155,0
- salah satuan: 1550 **mm**
- data sungguhan yang luar biasa

Untuk tinggi badan, kemungkinan ketiga gugur. Tetapi untuk pendapatan atau curah hujan, nilai yang ekstrem bisa benar dan justru paling penting. **Jangan menghapus pencilan hanya karena mengganggu.** Selidiki, lalu tulis keputusanmu.

## Nilai kosong: empat pilihan
| Tindakan | Akibatnya |
| membuang barisnya | data berkurang, bisa memihak |
| mengisi dengan 0 | rata-rata turun, hampir selalu salah |
| mengisi dengan median | aman, tetapi keragamannya berkurang |
| menandai “tidak ada” | paling jujur |

Tanyakan juga **mengapa** kosong. Kalau siswa yang nilainya rendah malu mengisi angket, rata-rata yang kamu hitung terlalu tinggi, dan tidak ada rumus yang bisa memperbaikinya.

## Membersihkan dengan Python
```py
mentah = ["8A", " 8a", "8 A", "8B", "delapan B", ""]
bersih = []
for k in mentah:
    k = k.upper().replace(" ", "")
    if k == "DELAPANB":
        k = "8B"
    if k != "":
        bersih.append(k)
print(bersih)
print(sorted(set(bersih)))
---
['8A', '8A', '8A', '8B', '8B']
['8A', '8B']
```

`set` menunjukkan nilai apa saja yang ada. Kalau kamu mengharapkan dua kelas dan muncul lima, berarti penulisannya belum seragam.

## Aturan 1,5 kali jangkauan kuartil
::: Apakah 46 pencilan?
? Data waktu tempuh punya kuartil Q₁ = 12 dan Q₃ = 24 menit. Apakah 46 termasuk pencilan?
Jangkauan antarkuartil: 24 − 12 = 12.
Batas atas: 24 + 1,5 × 12 = 42.
46 lebih dari 42.
= ya, 46 perlu diperiksa
:::

“Pencilan” berarti **perlu diperiksa**, bukan “harus dibuang”.

## Grafik menjawab satu pertanyaan
| Pertanyaan | Grafik |
| Bagaimana berubahnya dari waktu ke waktu? | garis |
| Siapa yang paling besar? | batang, diurutkan |
| Berapa bagian dari seluruhnya? | lingkaran, paling banyak lima potong |
| Apakah keduanya berkaitan? | pencar |
| Bagaimana sebarannya? | histogram atau diagram kotak |

Judul yang baik menyebut **temuannya**: “Pengunjung perpustakaan naik dua kali lipat setelah ada pojok komik”, bukan “Grafik pengunjung”.

## Berkaitan belum tentu menyebabkan
Penjualan es dan banyaknya orang yang tenggelam sama-sama naik. Apakah es menyebabkan orang tenggelam? Tidak. Cuaca panas menyebabkan keduanya. Sebelum menulis “menyebabkan”, cari: adakah penyebab ketiga? Mungkinkah arahnya terbalik? Mungkinkah kebetulan?

## Catatan supaya bisa diulang
Simpan data mentahnya **tanpa diubah**. Tulis setiap langkah pembersihan. Orang lain, termasuk dirimu sendiri tiga bulan lagi, harus bisa mengulanginya dan mendapat hasil yang sama.

## Menyelidiki angket kelas
Buat angket tiga pertanyaan dan biarkan orang mengisi dengan bebas, tanpa pilihan. Hitung berapa persen jawabannya harus dibersihkan. Lalu perbaiki angketnya supaya lain kali datanya lebih rapi. Pelajaran apa yang kamu dapat tentang cara **bertanya**?
