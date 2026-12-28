## Empat cara menghadapi masalah
Kamu kehilangan kunci di rumah. Kamu bisa memeriksa setiap sudut (**brute force**). Kamu bisa langsung ke tempat yang paling mungkin (**greedy**). Kamu bisa membagi rumah dan mencari bersama adikmu (**divide and conquer**). Atau kamu mencatat sudut yang sudah diperiksa supaya tidak mengulang (**pemrograman dinamis**).

## Greedy: cepat, tetapi buktikan dulu
Untuk kembalian Rp18.000 dengan uang Rp10.000, Rp5.000, Rp2.000, dan Rp1.000, ambil yang terbesar terus-menerus: 10 + 5 + 2 + 1. Empat lembar, dan memang paling sedikit.

Pecahan 1, 3, 4 mengacaukannya. Untuk membuktikan greedy **salah**, cukup satu contoh tandingan. Untuk mempercayai greedy, tidak cukup dengan mencoba banyak contoh.

## Memilih acara di festival
Kamu ingin menonton pertunjukan sebanyak mungkin. Mana yang dipilih lebih dulu?

| Acara | Mulai | Selesai |
| Gamelan | 9 | 12 |
| Tari Saman | 9 | 10 |
| Teater | 10 | 11 |
| Wayang | 11 | 14 |
| Angklung | 12 | 13 |

- Pilih yang **mulai** paling awal? Gamelan bisa menghabiskan pagi.
- Pilih yang **selesai** paling awal? Saman, Teater, lalu Wayang atau Angklung.

::: Berapa acara paling banyak?
? Jalankan aturan “selesai paling awal”.
Saman selesai pukul 10. Teater mulai pukul 10 dan selesai pukul 11.
Berikutnya yang mulai paling cepat pukul 11 dan selesai paling awal: Angklung, pukul 12 sampai 13.
= 3 acara
:::

Untuk masalah ini, greedy dengan aturan itu memang terbukti selalu optimal. Memilih **aturan yang tepat** adalah seninya.

## Divide and conquer: merge sort
!pic id_merge

Kunci kecepatannya ada pada **penggabungan**: dua list yang sudah urut digabung cukup dengan membandingkan yang terdepan. Lapisannya ada log n, setiap lapisan memerlukan n langkah. Jadi O(n log n).

## Pemrograman dinamis: mengisi tabel
Berapa keping paling sedikit untuk nilai n dengan koin 1, 3, 4? Mulailah dari yang kecil.

| Nilai | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| Keping | 0 | 1 | 2 | 1 | 1 | 2 | 2 |

Untuk nilai 6: lihat 6 − 1, 6 − 3, dan 6 − 4. Jumlah kepingnya 2, 1, dan 2. Ambil yang terkecil, tambah satu keping.

```py
def keping(nilai, koin):
    t = [0]
    for n in range(1, nilai + 1):
        t.append(1 + min(t[n - k] for k in koin if k <= n))
    return t

print(keping(6, [1, 3, 4]))
---
[0, 1, 2, 1, 1, 2, 2]
```

Cara ini cocok kalau **submasalah yang sama muncul berkali-kali**. Pada merge sort, setiap potongan berbeda, jadi mencatat tidak ada gunanya.

## Brute force tidak memalukan
Untuk PIN 4 angka ada 10.000 kemungkinan. Komputer mencobanya dalam sekejap. Untuk rute 15 kota, kemungkinannya lebih dari 87 miliar. Hitunglah dulu, baru memutuskan. Brute force juga berguna untuk **memeriksa** algoritmamu yang lebih cerdik pada data kecil.

## Kartu pilihan
| Kalau… | Coba… |
| datanya sangat kecil | brute force |
| pilihan terbaik sekarang tidak merugikan nanti | greedy |
| bisa dibagi menjadi bagian yang terpisah | divide and conquer |
| bagian-bagiannya berulang | pemrograman dinamis |

## Ransel pendaki
Ranselmu muat 10 kg. Barangnya: tenda 6 kg (nilai 30), kompor 5 kg (nilai 25), makanan 5 kg (nilai 24), senter 1 kg (nilai 8). Coba dengan greedy menurut nilai per kilogram, lalu dengan mencoba semua kombinasi. Apakah hasilnya sama? Jelaskan kepada teman mengapa bisa berbeda.
