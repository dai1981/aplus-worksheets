## Tiga janji sebuah sistem
!pic id_cia

Rumah sakit menyimpan rekam medis. **Kerahasiaan** dilanggar kalau tetangga membacanya. **Integritas** dilanggar kalau golongan darah A diam-diam menjadi B. **Ketersediaan** dilanggar kalau dokter tidak bisa membukanya saat darurat.

Ketiganya sering tarik-menarik. Kata sandi 30 karakter menjaga kerahasiaan, tetapi memperlambat dokter. Keamanan yang baik mencari keseimbangan untuk **keadaan yang nyata**.

## Menilai risiko
| Ancaman | Kemungkinan | Dampak |
| laptop dicuri | sedang | besar |
| surel phishing | tinggi | besar |
| gempa merusak server | rendah | besar |
| tetikus rusak | tinggi | kecil |

Tindakannya mengikuti isinya: enkripsi untuk laptop, dua faktor dan pelatihan untuk phishing, cadangan di kota lain untuk gempa, dan satu tetikus cadangan di laci.

Tidak ada anggaran yang cukup untuk semuanya. Dahulukan yang kemungkinan **dan** dampaknya besar.

## Hash menyimpan bukti, bukan isinya
Fungsi hash yang baik punya tiga sifat: mudah dihitung, tidak bisa dibalik, dan sangat sulit menemukan dua masukan dengan hasil yang sama.

```py
import hashlib
for teks in ["kopi", "kopj"]:
    print(hashlib.sha256(teks.encode()).hexdigest()[:16])
print(hashlib.sha256(b"kopi").hexdigest() == hashlib.sha256(b"kopi").hexdigest())
---
5f48a5df5e2ecb12
7001a986deddacf6
True
```

Satu huruf berubah, dan hasilnya sama sekali lain. Tetapi masukan yang sama selalu memberi hasil yang sama. Dengan begitu, unduhanmu bisa diperiksa: kalau hash-nya cocok dengan yang diumumkan, filenya tidak rusak atau diganti.

## Mengapa kata sandi diberi garam?
Kalau dua orang memakai sandi “123456”, hash-nya sama. Penyerang bahkan sudah punya daftar hash untuk jutaan sandi umum. Karena itu server menambahkan **salt**, yaitu teks acak yang berbeda untuk setiap pengguna, sebelum menghitung hash. Daftar tadi menjadi tidak berguna.

## Tabel hash: tetangga yang berbeda tugas
Untuk mencari data dengan cepat, kunci diubah menjadi nomor laci. Dengan h(k) = k mod 7:

::: Ketika laci sudah terisi
? Simpan 30, 12, dan 23 dalam tabel dengan 7 laci. Kalau laci terisi, coba laci berikutnya.
30 mod 7 bersisa 2, masuk laci 2.
12 mod 7 bersisa 5, masuk laci 5.
23 mod 7 bersisa 2. Laci 2 sudah terisi, jadi laci 3.
= 30 di laci 2, 23 di laci 3, 12 di laci 5
:::

!cells – – 30* 23! – 12* – | Jingga: digeser karena tabrakan.

Hash untuk tabel cukup **cepat dan merata**. Hash untuk kata sandi justru sengaja dibuat **lambat**, supaya menebak miliaran kali menjadi mahal. Jangan tertukar.

## Autentikasi dan otorisasi
**Autentikasi** menjawab “siapa kamu?”. **Otorisasi** menjawab “apa yang boleh kamu lakukan?”. Siswa dan guru sama-sama masuk ke e-rapor dengan sandi masing-masing. Tetapi hanya guru yang boleh mengubah nilai.

Aturannya: beri setiap orang hak **sekecil mungkin** yang cukup untuk pekerjaannya. Kalau satu akun dibobol, kerusakannya terbatas.

## Membanjiri pintu
Pada serangan **DDoS**, ribuan perangkat yang sudah terinfeksi meminta halaman bersamaan. Servernya tidak dibobol, hanya kewalahan. Yang diserang adalah ketersediaannya. Kamera rumah dengan sandi bawaan sering menjadi prajuritnya tanpa diketahui pemiliknya.

## Ketika kebocoran terjadi
UU PDP mewajibkan pengelola data memberi tahu pemilik data dan lembaga yang berwenang secara tertulis paling lambat **3 × 24 jam**. Isinya antara lain: data apa yang terungkap, kapan dan bagaimana, serta upaya penanganannya. Menyembunyikan kebocoran memperburuk keadaan, karena korban tidak sempat mengganti sandinya.

## Latihan kebakaran digital
Bersama kelompok, tulis rencana satu halaman: “Akun Instagram OSIS diambil alih orang lain.” Siapa yang dihubungi pertama? Bagaimana membuktikan kepemilikan? Bagaimana memberi tahu pengikut? Lalu periksa: apakah akun itu sekarang sudah memakai dua faktor, dan siapa saja yang tahu sandinya?
