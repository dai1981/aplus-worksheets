## Çamaşır makinesinin içindeki program

Düğmeye basıyorsun, makine su alıyor, döndürüyor, boşaltıyor, sıkıyor. İçinde küçük bir program var: Su **dolana kadar** beklemek, tamburu **yirmi kez** döndürmek, kapak açıksa **çalışmamak**. Sıra, döngü, koşul: Bildiğin üç yapı.

## Beş aşama

| Aşama | Sorusu | Ürünü |
| analiz | Kim, neye ihtiyaç duyuyor? | istek listesi |
| tasarım | Nasıl görünecek, nasıl çalışacak? | çizim, akış şeması |
| kodlama | Bloklar nasıl dizilecek? | çalışan program |
| test | Nerede bozuluyor? | hata listesi |
| bakım | Zamanla ne değişmeli? | yeni sürüm |

Kodlama ortada durur; acele edip oradan başlayanlar çoğu zaman iki kez çalışır.

## Kutuların yerini değiştirmek

Bir bardakta çay, ötekinde süt var. Yerlerini değiştirmek için ne gerekir? **Üçüncü bardak!**

::: x ile y yer değiştirsin
? x = 3, y = 8 iken “x = y yap, y = x yap” yazınca ne olur?
Birinci satırdan sonra x = 8, eski 3 silindi.
İkinci satırda y = 8 olur.
= İkisi de 8. Önce “yedek = x yap” gerekir.
:::

```blocks
yeşil bayrağa tıklanınca
yedek = x yap
x = y yap
y = yedek yap
```

## İzleme tablosu

```blocks
yeşil bayrağa tıklanınca
puan = 1 yap
4 kez tekrarla
  puan = puan × 2 yap
puanı 3 değiştir
```

| Adım | puan |
| başta | 1 |
| 1. tur | 2 |
| 2. tur | 4 |
| 3. tur | 8 |
| 4. tur | 16 |
| son blok | 19 |

Kafandan tahmin etmek yerine tabloyu doldur. Hata, beklediğin sayı ile yazdığın sayının ayrıldığı ilk satırdadır.

## Kendi bloğunu yap

Aynı beş blok programda üç yerde geçiyorsa onları tek bir ad altında topla: “kare çiz”. Buna **fonksiyon** denir. Düzeltme gerektiğinde üç yer değil, bir yer değişir.

```blocks
tanımla kare çiz (kenar)
4 kez tekrarla
  kenar adım git
  90 derece dön
```

## Koşulları birleştirmek

- “anahtar = 1 **ve** kapıya değiyor”: İkisi de doğruysa kapı açılır.
- “can = 0 **veya** süre = 0”: Biri yeterse oyun biter.
- “**değil** (tuşa basılı)”: Tuş bırakılınca olur.

::: Kapı açılır mı?
? anahtar = 1, kapıya değmiyor. “ve” bağlacıyla?
Birinci koşul doğru, ikincisi yanlış.
= Açılmaz. “veya” kullanılsaydı uzaktan açılırdı!
:::

## Başkasına oynat

Kendi oyununu sen hep doğru oynarsın. Hiç bilmeyen birine ver, sus ve izle. Nerede duraksadı, hangi tuşa boşuna bastı? Üç notunu yaz, yalnız en önemlisini düzelt, yeni sürüme 1.1 adını ver.
