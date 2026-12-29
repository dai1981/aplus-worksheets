## Otomat sözleşmesi
Otomatta B4’e basınca ayran çıkıyor. İki kez bastın: bir ayran, bir su. Otomat bozuk! Bir fonksiyon **her girdiye tam olarak bir çıktı** verir. İki farklı tuşun aynı ürünü vermesi ise sorun değil.

- her girdinin çıktısı var (boşta kalan yok)
- hiçbir girdinin iki çıktısı yok

## Düşey doğru testi
Aynı x üstünde iki nokta varsa bir girdi iki çıktı vermiş demektir. Çember bu yüzden fonksiyon grafiği değil; üst yarısı ise olur.

| Bağıntı | Fonksiyon mu? |
| y = x² | evet |
| y² = x | hayır: x = 4 → ±2 |
| x = 3 | hayır |
| y = 3 | evet, sabit |

## Hangi x’lere izin var?
::: En geniş tanım kümesi
? f(x) = {√(x + 2)//x − 5}
Kök: x ≥ −2
Payda: x ≠ 5
= [−2, 5) ∪ (5, ∞)
:::

::: Kök paydada
? g(x) = {1//√(6 − 2x)}
6 − 2x > 0 (0 da olmaz)
= (−∞, 3)
:::

Sadeleştirip karar verme: {x² − 9//x − 3} her yerde x + 3’e eşit **görünür** ama x = 3’te tanımsız.

## Görüntü kümesi
Tanım kümesi x ekseninden, görüntü kümesi y ekseninden okunur. f(x) = x² için [−1, 3]: görüntü [1, 9] **değil**, [0, 9]. Arada 0 var. Uçları yerine koyup bitirmek, yalnız artan ya da azalan fonksiyonda güvenli.

## Birebir ve örten
- **Bire bir:** farklı girdi, farklı çıktı. Yatay doğru grafiği en çok bir kez keser.
- **Örten:** değer kümesinde açıkta eleman yok.

f(x) = x² gerçek sayılarda bire bir değil: f(2) = f(−2). [0, ∞)’a daraltırsan olur. Fonksiyonun kişiliği yalnız kuralına değil, **tanım kümesine** de bağlı.

## Çift ve tek
f(−x) = f(x): çift, y eksenine göre simetrik (x², |x|). f(−x) = −f(x): tek, orijine göre simetrik (x, x³, {1/x}). x² + x? f(−2) = 2, f(2) = 6: ne o ne bu. Sayılardaki “tek değilse çifttir” burada geçmez.

## Hayattan fonksiyon avı
| Girdi → çıktı | Karar |
| kişi → doğum tarihi | fonksiyon |
| doğum tarihi → kişi | değil |
| öğrenci no → öğrenci | fonksiyon, bire bir |
| kitap → yazarı | iki yazarlı kitap varsa değil |

Çevrenden beş eşleme bul; fonksiyon olmayan birini, tanımını değiştirerek fonksiyona çevir (“kitap → **ilk** yazarı” gibi). Bir veri tabanında “anahtar” sütununun neden bire bir olması gerektiğini açıkla.
