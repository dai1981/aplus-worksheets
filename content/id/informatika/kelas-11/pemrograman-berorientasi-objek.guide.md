## Satu cetakan, banyak kue
Loyang kue menentukan bentuk. Kuenya sendiri bisa berisi cokelat atau keju. **Kelas** adalah loyangnya, **objek** adalah kuenya. Mengubah isi satu kue tidak mengubah kue yang lain.

!pic id_kelas

## Dari data yang tercerai-berai menjadi objek
Tanpa kelas, data sepuluh pemain gim tersebar dalam list nama, list nyawa, dan list skor. Hapus satu nama saja, dan semua urutannya bergeser. Dengan kelas, semua yang menyangkut satu pemain berada **di satu tempat**.

```py
class Pemain:
    def __init__(self, nama):
        self.nama = nama
        self.nyawa = 3
        self.skor = 0

    def kena(self):
        self.nyawa = self.nyawa - 1

    def hidup(self):
        return self.nyawa > 0

a = Pemain("Rara")
b = Pemain("Togar")
a.kena()
a.kena()
print(a.nama, a.nyawa, a.hidup())
print(b.nama, b.nyawa, b.hidup())
---
Rara 1 True
Togar 3 True
```

## Apa sebenarnya self?
Ketika kamu menulis `a.kena()`, Python menjalankannya seperti `Pemain.kena(a)`. Jadi `self` hanyalah nama untuk “objek yang sedang dipanggil”. Karena itu:

- Di **definisi**, self ditulis sebagai parameter pertama.
- Saat **memanggil**, self tidak ditulis.
- `self.skor` menetap di objeknya. `skor` tanpa self hilang begitu metodenya selesai.

## Menjaga pintu: enkapsulasi
Saldo rekening tidak boleh diubah sembarangan. Buatlah metode yang memeriksa dulu.

```py
class Rekening:
    def __init__(self):
        self._saldo = 0

    def setor(self, jumlah):
        if jumlah > 0:
            self._saldo += jumlah

    def tarik(self, jumlah):
        if 0 < jumlah <= self._saldo:
            self._saldo -= jumlah
            return True
        return False

    def saldo(self):
        return self._saldo

r = Rekening()
r.setor(50000)
print(r.tarik(80000), r.saldo())
print(r.tarik(20000), r.saldo())
---
False 50000
True 30000
```

Garis bawah pada `_saldo` adalah pesan untuk programmer lain: jangan sentuh langsung.

## Pewarisan: “adalah sejenis”
Kucing **adalah sejenis** hewan, jadi kelas Kucing boleh mewarisi Hewan. Motor **mempunyai** mesin, tetapi motor bukan sejenis mesin. Untuk hubungan “mempunyai”, simpanlah objek mesin sebagai atribut.

```py
class Hewan:
    def __init__(self, nama):
        self.nama = nama
    def suara(self):
        return "..."
    def kenalan(self):
        return self.nama + ": " + self.suara()

class Ayam(Hewan):
    def suara(self):
        return "kukuruyuk"

class Kambing(Hewan):
    def suara(self):
        return "mbek"

for h in [Ayam("Jago"), Kambing("Putih"), Hewan("Entah")]:
    print(h.kenalan())
---
Jago: kukuruyuk
Putih: mbek
Entah: ...
```

Metode `kenalan` ditulis sekali saja di induknya, tetapi memanggil `suara` yang tepat untuk setiap objek. Inilah **polimorfisme**: satu perintah, tanggapan yang berbeda.

::: Atribut kelas atau atribut objek?
? Banyaknya kaki ayam selalu 2. Nama ayam berbeda-beda. Di mana masing-masing disimpan?
Yang sama untuk semua objek cukup disimpan sekali, di kelasnya.
Yang berbeda disimpan di setiap objek.
= kaki di atribut kelas, nama di atribut objek melalui self
:::

## Menemukan kelas dari cerita
Garis bawahi **kata benda** dan **kata kerja** dalam deskripsi: “Anggota meminjam buku. Buku punya judul dan bisa dikembalikan.” Kata benda menjadi calon kelas atau atribut. Kata kerja menjadi calon metode.

## Kebun binatang kelas
Setiap kelompok menulis satu kelas anak dari Hewan, dengan metode `suara` dan satu metode khusus. Gabungkan semuanya dalam satu file. Apakah perulangan di atas masih bekerja tanpa diubah? Kalau ya, kalian baru saja merasakan manfaat perjanjian yang sama.
