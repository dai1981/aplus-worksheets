## Sungai yang memberi peringatan sendiri
Di hulu sungai dipasang alat kecil. Saat air naik, sirene di kampung hilir berbunyi, bahkan ketika semua orang tidur. Tidak ada orang yang menekan tombol.

!pic id_banjir

Setiap sistem seperti ini punya tiga bagian: **merasakan, memutuskan, bertindak**.

## Tubuhmu sebagai robot
| Bagian | Pada manusia | Pada robot |
| merasakan | mata, kulit | sensor cahaya, suhu |
| memutuskan | otak | mikrokontroler |
| bertindak | otot | motor, pompa, lampu |

Cara membedakan sensor dan aktuator: tanyakan **arah informasinya**. Dari dunia ke program? Sensor. Dari program ke dunia? Aktuator.

## Mengukur jarak dengan suara
Sensor ultrasonik mengirim bunyi yang tidak terdengar telinga, lalu menunggu gemanya. Kelelawar melakukan hal yang sama.

::: Berapa jauh dindingnya?
? Gema kembali setelah 0,01 detik. Bunyi merambat sekitar 340 meter per detik. Berapa jarak dindingnya?
Jarak pergi-pulang: 340 × 0,01 = 3,4 meter.
Jarak ke dinding hanya setengahnya: 3,4 : 2 = 1,7.
= 1,7 meter
:::

Lupa membagi dua adalah kesalahan yang paling sering terjadi.

## Program tidak pernah tidur
```blocks
ulangi terus
  atur jarak menjadi baca sensor
  jika jarak < 20 maka
    berhenti
    putar kanan 90 derajat
  jika tidak
    maju
| Mikrokontroler menjalankan putaran ini berkali-kali setiap detik.
```

Kalau pembacaannya ditaruh **di luar** perulangan, robot hanya melihat sekali, lalu menabrak dengan yakin.

## Masalah lampu yang berkedip
Lampu taman diatur: nyala kalau cahaya di bawah 300. Saat senja cahayanya naik turun: 298, 303, 299, 301. Lampunya berkedip-kedip.

Obatnya, pakailah **dua batas**: nyala di bawah 280, mati di atas 320. Di antara keduanya, keadaan terakhir dipertahankan. Kulkas dan AC di rumahmu juga memakai cara ini.

## Sensor bisa salah
Pembacaan 41, 40, 41, 250, 40 cm: yang 250 hampir pasti gangguan. Rata-ratanya 82,4 dan menyesatkan. **Mediannya** 41. Pengetahuan statistik dari kelas 8 ternyata menyelamatkan robotmu.

## Ketika benda terhubung ke internet
Pada **Internet of Things**, data dikirim ke server dan bisa dilihat dari ponsel. Petani tahu sawahnya kering tanpa berjalan ke sana. Tetapi ada pertanyaan baru:

- Bagaimana kalau sinyalnya hilang? Alat yang penting harus tetap bekerja sendiri.
- Siapa yang bisa melihat datanya? Kamera rumah dengan kata sandi bawaan bisa dibuka orang asing.
- Dari mana listriknya? Alat di hulu sungai memakai panel surya dan “tidur” di antara dua pengukuran.

!cycle rasakan ; putuskan ; bertindak ; dunia berubah | Tindakan robot mengubah dunia, lalu sensornya merasakan perubahan itu.

## Rancang penolong di rumah
Pilih satu masalah kecil di rumah, misalnya tandon air yang meluap atau jemuran yang kehujanan. Gambar alatnya, sebutkan sensor dan aktuatornya, lalu tulis programnya dalam bahasa sehari-hari. Terakhir, pikirkan: apa yang terjadi kalau sensornya rusak?
