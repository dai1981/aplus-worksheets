## Önce indirim mi, önce vergi mi?
i(x) = x − 100 (kupon), v(x) = 1,2x (vergi). 600 TL’lik ürün:

- önce kupon: v(i(600)) = 1,2 × 500 = 600
- önce vergi: i(v(600)) = 720 − 100 = 620

Aynı iki işlem, farklı sıra, 20 TL fark. **Bileşke değişmeli değildir.**

(f ∘ g)(x) = f(g(x)): sağdaki **önce** çalışır. x’e en yakın olan ilk makine.

!flow x ; g_makinesi ; f_makinesi ; f(g(x)) | Okunuşu f’den, işleyişi g’den başlar.

## Kural yazmak
f(x) = x² − 3x, g(x) = 2x + 1

(f ∘ g)(x) = (2x + 1)² − 3(2x + 1) = 4x² − 2x − 2

(g ∘ f)(x) = 2(x² − 3x) + 1 = 2x² − 6x + 1

f’deki **her** x’in yerine parantezle birlikte (2x + 1) yaz. 2x + 1² yazan, parantezi evde unutmuş.

(f ∘ g)(x) ile f(x) × g(x) de karışır. ∘ zincir, × çarpma.

## Tanımlı mı?
f(x) = √x, g(x) = x − 5. (f ∘ g)(x) = √(x − 5): x ≥ 5. (g ∘ f)(x) = √x − 5: x ≥ 0. İki koşul: x, g’nin tanım kümesinde **ve** g(x), f’nin tanım kümesinde olmalı.

::: Gizli delik
? f(x) = {1/x}, g(x) = {1//x − 2}
f(g(x)) = x − 2
g, x = 2’de tanımsız
= Tanım: ℝ’den 2 çıkar
:::

Sadeleşmiş kural x − 2 masum görünür ama yolda 2’den geçilemiyordu.

## Parçala
h(x) = √(3x + 1): iç g(x) = 3x + 1, dış f(x) = √x. h(x) = (x² + 1)⁵: iç x² + 1, dış x⁵. Son yapılan işlem **dış** fonksiyondur. Seneye türevde bu göz çok işe yarayacak.

## Bilinmeyeni bulmak
::: f(2x − 1) = 6x + 5
? f(x)?
2x − 1 = t → x = {t + 1//2}
6 × {t + 1//2} + 5 = 3t + 8
= f(x) = 3x + 8
:::

::: Grafikten/tablodan
? g(1) = 4, g(4) = 2, f(4) = 7, f(2) = 0. (f ∘ g)(4)?
g(4) = 2, f(2) = 0
= 0
:::

## Kendisiyle bileşke
f(x) = 0,5x + 3’ü art arda uygula: 0, 3, 4,5, 5,25, 5,625… 6’ya yaklaşıyor. f(6) = 6: **sabit nokta**. İlaç her gün yarısı atılıp 3 birim eklenirse vücutta 6 birimde dengelenir.

## Nitel özellikler
Artan ∘ artan → artan. Artan ∘ azalan → azalan. Azalan ∘ azalan → **artan** (iki kez ters dönmek). İçteki çift ise bileşke çifttir: f(x²) her f için çift.

## Zincir tasarla
Günlük bir işi üç fonksiyonun bileşkesi olarak yaz: (km → litre → TL → ay sonunda kalan para) gibi. Her halkanın tanım kümesini ve birimini belirt; halkaların birimleri birbirine takılıyor mu? Sıra değiştirilse anlamlı kalan bir ikili var mı? Kuponlu alışverişte satıcı hangi sırayı uyguluyor, fişten bul.
