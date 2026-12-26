## Une aire, un nombre
Pour f continue et positive sur [a ; b], l’intégrale est l’**aire** sous la courbe, en unités d’aire. On note ∫ₐᵇ f(x) dx. Le dx rappelle des rectangles très minces, dont on fait la somme : le signe ∫ est un S allongé.

!draw 330 190 ; p H 40,160 40,140 70,140 70,132 100,132 100,118 130,118 130,98 160,98 160,74 190,74 190,46 220,46 220,160 ; - 70,160 70,140 G 1.4 ; - 100,160 100,132 G 1.4 ; - 130,160 130,118 G 1.4 ; - 160,160 160,98 G 1.4 ; - 190,160 190,74 G 1.4 ; - 220,160 220,46 G 1.4 ; c R 3 "M40,140 C110,134 170,90 220,14" ; - 24,160 300,160 D 2 ; - 30,172 30,10 D 2 ; t 40 178 "a" 16 D ; t 220 178 "b" 16 D ; t 250 24 "f" 18 R ; t 278 100 "rectangles" 14 G ; t 278 118 "sous la courbe" 14 G | Plus les rectangles sont fins, plus leur somme approche l’aire exacte.

## Le théorème fondamental
Pose A(x) = aire sous la courbe entre a et x. Quand x augmente d’un petit h, l’aire gagne à peu près un rectangle f(x) × h. Donc le taux {A(x + h) − A(x)//h} tend vers f(x) : **A′ = f**. L’aire est une primitive !

::: Démonstration, f croissante et h > 0
? Encadre.
h × f(x) ≤ A(x + h) − A(x) ≤ h × f(x + h)
On divise par h : f(x) ≤ taux ≤ f(x + h)
f est continue : f(x + h) → f(x), gendarmes
= A′(x) = f(x)
:::

Conséquence, pour toute primitive F :

> ∫ₐᵇ f(x) dx = F(b) − F(a)

## Calculer
::: ∫₁³ (2x + {1/x}) dx
? Une primitive, puis deux images.
F(x) = x² + ln x
F(3) − F(1) = 9 + ln 3 − 1
= 8 + ln 3 ≈ 9,10
:::

::: ∫₀² xe^(−x²) dx
? Forme u′e^u.
F(x) = −{1/2}e^(−x²)
−{1/2}e^(−4) + {1/2}
= {1/2}(1 − e^(−4)) ≈ 0,49
:::

## Quand f est négative
L’intégrale compte **négativement** les aires sous l’axe. ∫ de sin sur [0 ; 2π] vaut 0, alors que l’aire totale vaut 4. Pour une aire, découpe selon le signe.

Aire **entre deux courbes** : ∫ (celle du dessus − celle du dessous). Entre y = x et y = x² sur [0 ; 1] : {1/2} − {1/3} = {1/6}.

## Propriétés
- **Linéarité** : on sépare les sommes et on sort les constantes.
- **Chasles** : ∫ₐᶜ = ∫ₐᵇ + ∫ᵇᶜ, comme les vecteurs.
- **Positivité** : si f ≤ g, alors ∫ f ≤ ∫ g (avec a ≤ b).

La positivité permet d’encadrer une intégrale que l’on ne sait pas calculer : pour 0 ≤ x ≤ 1, on a 1 ≤ e^(x²) ≤ e, donc l’intégrale de e^(x²) sur [0 ; 1] est entre 1 et e.

## Valeur moyenne
μ = {1//b − a} ∫ₐᵇ f. C’est la hauteur du rectangle de même aire. Pour f(x) = x² sur [0 ; 3] : 9 ÷ 3 = 3, et non {0 + 9//2}.

## Intégration par parties
> ∫ₐᵇ u′v = [uv]ₐᵇ − ∫ₐᵇ uv′

Elle vient de (uv)′ = u′v + uv′, qu’on intègre : trois lignes, exigibles.

::: ∫₀¹ xeˣ dx
? Choisis v = x, u′ = eˣ.
v′ = 1, u = eˣ
[xeˣ]₀¹ − ∫₀¹ eˣ dx = e − (e − 1)
= 1
:::

Règle de choix : prends pour v ce qui se **simplifie** en dérivant (x, ln x).

## Approcher avec Python
```py n
def trapezes(f, a, b, n):
    h = (b - a) / n
    s = (f(a) + f(b)) / 2
    for k in range(1, n):
        s = s + f(a + k * h)
    return h * s

print(round(trapezes(lambda x: 1 / x, 1, 2, 100), 5))
---
0.69315
```

C’est ln 2, à cinq décimales.

## La feuille d’arbre
Pose une feuille d’arbre sur du papier millimétré. Trace son contour, coupe-la en bandes de 1 cm, mesure la hauteur de chaque bande et applique la méthode des **trapèzes**. Compare avec un comptage de carreaux. Puis pèse un carré de papier de 100 cm² et la silhouette découpée dans le même papier : une règle de trois donne l’aire. Trois méthodes, trois valeurs voisines. Laquelle te paraît la plus fiable, et pourquoi ?
