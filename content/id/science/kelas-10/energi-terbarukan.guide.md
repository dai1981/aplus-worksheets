## Mengikuti 100 joule
Mari kita ikuti 100 joule dari bongkah batu bara sampai menjadi cahaya di kamarmu.

!draw 350 130 ; r 6 30 330 26 S ; r 6 30 125 26 O ; t 66 48 "listrik 38 J" 13 K ; t 236 48 "panas terbuang 62 J" 13 W ; r 6 74 115 26 Y ; t 62 92 "sampai rumah 35" 12 K ; r 6 106 46 20 G ; t 124 121 "cahaya LED: sekitar 14 J" 12 K | Dari 100 J di batu bara. Angka khas, bisa berbeda di setiap pembangkit.

Tidak ada energi yang hilang. Yang hilang adalah **kegunaannya**: sebagian besar menjadi panas suam-suam kuku yang tersebar dan tidak bisa dikumpulkan lagi.

## Efisiensi berantai dikalikan
::: Menghitung seluruh rantai
? Pembangkit 38%, jaringan 92%, lampu LED 40%. Berapa efisiensi totalnya?
0,38 × 0,92 ≈ 0,35.
0,35 × 0,40 = 0,14.
= sekitar 14%
:::

Bukan dirata-rata! Dan pelajarannya: menghemat **1 J di ujung** menghemat sekitar 7 J di awal.

## Rumus untuk membandingkan sumber
| Sumber | Dayanya | Sangat bergantung pada |
| air | P = η × ρ × g × Q × h | debit dan tinggi jatuh |
| angin | P = ½ × η × ρ × A × v³ | **pangkat tiga** kecepatan |
| surya | P = η × I × A | sinar dan luas panel |

::: Mikrohidro untuk sebuah dusun
? Debit 50 L/s jatuh 8 m, efisiensi 60%, g = 10 m/s². Berapa rumah bisa dilayani bila masing-masing 450 W?
50 L/s air bermassa 50 kg setiap sekon.
P = 0,6 × 50 × 10 × 8 = 2.400 W.
2.400 : 450 ≈ 5,3.
= sekitar 5 rumah pada saat bersamaan
:::

Karena v³, angin yang dua kali lebih kencang membawa **delapan** kali daya. Itulah sebabnya kincir didirikan di Sidrap dan Jeneponto, bukan di sembarang pantai.

## Faktor kapasitas: 100 MW yang bukan 100 MW
Panel 100 MW menghasilkan 100 MW hanya pada siang terik. Rata-ratanya sekitar 17%. Panas bumi bisa di atas 80% karena bekerja siang malam. Jadi 100 MW panas bumi menghasilkan energi setahun kira-kira lima kali 100 MW surya. Membandingkan megawatt saja menyesatkan.

## Potensi dan kenyataan Indonesia
Sebagai negara di Cincin Api, kita memiliki sekitar 24 GW potensi panas bumi dan baru memanfaatkan sekitar sepersepuluhnya. Matahari rata-rata 4,5–5 kWh/m² per hari. Kendalanya bukan sumbernya, melainkan modal awal, jaringan antarpulau, penyimpanan, dan tata guna lahan.

## Menyimpan yang tidak mau menunggu
- **Baterai**: cepat, cocok untuk malam hari.
- **Pompa-simpan**: siang air dipompa ke atas, malam diturunkan lagi. Proyek Cisokan memakai ini.
- **Hidrogen**: dibuat dengan elektrolisis, efisiensi pulang-perginya rendah, cocok untuk industri dan kapal.

## Biomassa: netral karbon?
Hanya jika tumbuhan penggantinya benar-benar tumbuh **dan** tidak menebang hutan. Kelapa sawit di lahan gambut yang dikeringkan melepaskan karbon jauh lebih banyak daripada yang dihemat.

## Memeriksa klaim
“Membuat panel surya memerlukan energi lebih banyak daripada yang dihasilkannya.” Waktu balik energinya sekitar 1–2 tahun di daerah tropis, umurnya 25 tahun atau lebih.

“Uranium terbarukan karena tidak menghasilkan CO₂.” Rendah karbon bukan berarti terbarukan.

## Menteri energi selama satu jam
Pulau fiktif: 20.000 penduduk, kebutuhan rata-rata 4 MW, puncak 7 MW pada malam hari. Sekarang memakai solar yang mahal. Pilihan: surya + baterai, angin, mikrohidro, tetap solar. Rancang campurannya, hitung dengan faktor kapasitas, dan jawab satu pertanyaan sulit: **apa yang terjadi pada malam tanpa angin di musim kemarau?**
