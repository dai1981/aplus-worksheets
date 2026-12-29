## Bir daha limit almamak için
Tanımla x², x³, {1/x} türevlerini aldın: 2x, 3x², −x⁻². Örüntü: **üs öne, üs bir eksik**. (x^n)′ = n × x^(n − 1).

Neden? (x + h)^n açılımında h’li ilk terim n × x^(n − 1) × h; gerisinde en az h² var, h’ye bölüp 0’a götürünce kaybolur.

| Fonksiyon | Önce yaz | Türev |
| 5x⁴ | – | 20x³ |
| √x | x^(1/2) | {1//2√x} |
| {3//x²} | 3x⁻² | −{6//x³} |
| 7 | – | 0 |

Sabit **toplanınca** kaybolur, **çarpınca** kalır: (x² + 7)′ = 2x, (7x²)′ = 14x.

## Çarpımda ikisi de değişir
Kenarları u ve v olan dikdörtgen büyüyor. Alan artışı: u kenarındaki şerit + v kenarındaki şerit. (uv)′ = u′v + uv′. Köşedeki minik kare ihmal edilir.

::: Neden u′v′ değil?
? x² = x × x
u′v′ = 1 × 1 = 1 ✗
u′v + uv′ = x + x
= 2x ✓
:::

::: Bölüm
? {2x//x² + 1}
{2(x² + 1) − 2x × 2x//(x² + 1)²}
= {2 − 2x²//(x² + 1)²}
:::

Paydaki sıra önemli: **önce payın türevi**. Ters yazarsan işaret döner.

## Zincir: soğanı soymak
(3x + 1)⁵: dış x⁵, iç 3x + 1. Dıştan türev al, içini **dokunmadan** bırak, sonra içtekinin türeviyle çarp: 5(3x + 1)⁴ × 3 = 15(3x + 1)⁴.

Benzetme: dolar litreye, litre kilometreye bağlı. TL/km = TL/L × L/km. Hızlar çarpılır.

::: Kök içi
? √(x² + 9), x = 4’te
{1//2√(x² + 9)} × 2x = {x//√(x² + 9)}
= {4/5}
:::

3’ü (içteki türevi) unutmak bu konunun en yaygın kaybı. Denetim: (2x)² = 4x² → 8x; zincirle 2(2x) × 2 = 8x ✓.

## Önce sadeleştir
{x³ + 2x²//x} için bölüm kuralına gerek yok: x² + 2x (x ≠ 0) → 2x + 2. (x + 1)(x − 1) için de aç: x² − 1.

## Tabloyla soru
f(2) = 3, f′(2) = 5, g(2) = −1, g′(2) = 4.

- (f × g)′(2) = 5 × (−1) + 3 × 4 = 7
- ({f/g})′(2) = {5 × (−1) − 3 × 4//1} = −17

(f ∘ g)′(2) için f′(**g(2)**) gerekir: f′(−1) verilmemiş, bulunamaz.

## Türevin türevi
f″: hızın değişimi. s = 5t² → s′ = 10t, s″ = 10: sabit ivme.

## Hata müzesi
Beş yanlış türev uydur (üs düşmemiş, iç türev unutulmuş, bölümde sıra ters…). Yanlarına yalnız **sayısal denetim** yaz: x = 1 ve x = 1,001 için fonksiyonu hesapla, farkı 0,001’e böl. Ziyaretçiler, denetim sayısına bakıp hangi kuralın çiğnendiğini bulsun. En zor yakalanan hata hangisiydi?
