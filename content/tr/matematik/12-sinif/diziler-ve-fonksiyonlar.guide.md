## Yalnız tam basamaklarda duran fonksiyon
f(x) = {12/x} bütün pozitif sayılarda yaşar; aₙ = {12/n} ise yalnız n = 1, 2, 3…’te. a₂,₅ diye bir terim yok. Dizi, tanım kümesi **pozitif tam sayılar** olan fonksiyondur.

| Fonksiyonda | Dizide |
| tanım kümesi ℝ ya da aralık | ℤ⁺ |
| f(3) | a₃ |
| sürekli eğri | ayrık noktalar |
| artan | aₙ₊₁ > aₙ |

::: Dizi mi?
? aₙ = {5//n − 4}
n = 4’te tanımsız
= ℤ⁺’da dizi değil
:::

{1//2n − 5} ise dizidir: 2n = 5 yapan tam sayı yok. Fonksiyonda sorun olan yer dizide olmayabilir.

## Açık kural, indirgeme kuralı
- **Açık:** aₙ = 3n + 2. 100. terime doğrudan zıplarsın.
- **İndirgemeli:** a₁ = 5, aₙ₊₁ = aₙ + 3. Her terim öncekinin omzunda.

İkincide başlangıç verilmezse dizi belirsizdir.

::: Adım adım
? a₁ = 3, aₙ₊₁ = 2aₙ − 1. a₅?
3, 5, 9, 17, 33
= 33 (açık kural 2^n + 1)
:::

Açık kuralı nasıl gördük? Terimlerden 1 çıkar: 2, 4, 8, 16, 32.

## Teleskop
aₙ₊₁ = aₙ + n, a₁ = 2. Alt alta yazıp topla: a₂₀ = 2 + (1 + 2 + … + 19) = 2 + 190 = 192. Ara terimler birbirini götürdü. Aynı fikir çarpımda: aₙ₊₁ = {n + 1//n} × aₙ, a₁ = 4 → a₁₀ = 4 × 10 = 40.

## Fibonacci ve altın oran
1, 1, 2, 3, 5, 8, 13, 21, 34… Her terim önceki ikinin toplamı; **iki** başlangıç gerekir. Ardışık oranlar: 1,6; 1,625; 1,615; 1,619… Pozitif çözümü x = 1 + {1/x} olan sayıya, 1,618’e yaklaşır. Ayçiçeği ve kozalak sarmallarını say: çoğunlukla bu sayılardan biri çıkar.

## Artan mı, azalan mı, ne o ne bu mu?
aₙ₊₁ − aₙ farkının işaretine bak. aₙ = {n//n + 1}: fark {1//(n + 1)(n + 2)} > 0, artan. Ama hiçbir terim 1’i geçmez. aₙ = (−1)^n: 1 ile −1 arasında gidip gelir.

aₙ = n² − 7n’de fonksiyonun tepe noktası 3,5; dizide 3,5 yok, en küçük terim **a₃ = a₄ = −12**.

## Birkaç terim yetmez
1, 2, 4, 8, 16 dizisinin sonraki terimi 32 mi? Çember üstünde n nokta alıp hepsini birleştirince oluşan bölge sayısı: 1, 2, 4, 8, 16, **31**. Örüntü görmek varsayım, kural göstermek ispattır.

## Hesap tablosunda dizi
A1’e bir sayı yaz, A2’ye “= 0,5 × A1 + 6” kuralını gir ve aşağı çek. Başlangıcı 0, 12, 100 yap: hepsi aynı sayıya mı gidiyor? Bu sayıyı x = 0,5x + 6 denkleminden bul. 0,5 yerine 1,1 yazınca ne değişti? Bu kuralı düzenli alınan bir ilaca benzetip yorumla.
