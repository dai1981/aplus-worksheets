## Trois visages d’une même fonction
f(x) = 2x² − 12x + 10 s’écrit aussi 2(x − 1)(x − 5), et 2(x − 3)² − 8.

| Forme | Donne immédiatement |
| développée | f(0) = 10 |
| factorisée | les racines 1 et 5 |
| canonique | le sommet (3 ; −8) |

!fn -1 7 -10 12 1 2 2*(x-3)^2-8 .A,1,0 .B,5,0 .S,3,-8 | L’axe de symétrie x = 3 passe au milieu des racines, et par le sommet S.

## Obtenir la forme canonique
::: f(x) = 3x² + 12x + 5
? Complète un carré.
3(x² + 4x) + 5
x² + 4x est le début de (x + 2)² = x² + 4x + 4
3[(x + 2)² − 4] + 5
= 3(x + 2)² − 7
:::

Plus rapide quand on connaît la formule : α = −{b/2a} = −12 ÷ 6 = −2, puis β = f(−2) = 12 − 24 + 5 = −7. Apprends les deux méthodes : la première s’explique, la seconde se vérifie.

## Lire α sans se tromper
a(x − α)² + β : le signe « moins » est dans la formule. Dans 3(x + 2)² − 7, on a x + 2 = x − (−2), donc α = **−2**. β, lui, se lit tel quel.

## Variations
Pour a > 0, la parabole s’ouvre vers le haut : décroissante puis croissante, **minimum** β en α. Pour a < 0, c’est l’inverse, maximum β. Preuve pour a > 0 : (x − α)² ≥ 0, donc f(x) ≥ β, avec égalité en α.

::: f(x) = −x² + 6x + 1
? Maximum ?
α = −6 ÷ (−2) = 3
β = −9 + 18 + 1 = 10
a = −1 est négatif
= Maximum 10, atteint en 3
:::

## Racines : somme et produit
Si f a deux racines x₁ et x₂ : x₁ + x₂ = −{b/a} et x₁x₂ = {c/a}. On le voit en développant a(x − x₁)(x − x₂).

Usage magique : une racine **évidente** donne l’autre. 5x² − 7x + 2 : 1 est racine, car 5 − 7 + 2 = 0. Le produit vaut {2/5}, donc l’autre racine est {2/5}. Aucun calcul de discriminant.

## Retrouver f à partir d’une parabole
- Racines −1 et 4, passant par (0 ; 8) : f(x) = a(x + 1)(x − 4), f(0) = −4a = 8, a = −2.
- Sommet (2 ; 5), passant par (3 ; 7) : f(x) = a(x − 2)² + 5, a + 5 = 7, a = 2.

Choisis la forme selon l’information donnée.

## Optimiser une recette
> Un cinéma vend 200 places à 10 €. Chaque baisse de 1 € attire 40 spectateurs de plus.

R(x) = (10 − x)(200 + 40x), où x est la baisse. Racines : 10 et −5. L’axe passe au **milieu** : x = 2,5. Prix optimal 7,50 €, recette 7,5 × 300 = 2 250 € au lieu de 2 000 €. Les racines suffisent à trouver le sommet !

## Erreurs types
- Oublier a : 2x² − 2x − 4 = **2**(x + 1)(x − 2).
- Écrire « le maximum est (3 ; 10) ». Le maximum est 10.
- 3(x + 2)² n’est pas (3x + 6)².

## Le jet d’eau
Photographie un jet d’eau, ou un ballon lancé, bien de profil. Imprime ou ouvre l’image dans GeoGebra. Place trois points : le départ, le sommet, un troisième. Écris f(x) = a(x − α)² + β avec le sommet et trouve a avec l’autre point. Trace la courbe par-dessus la photo : elle épouse la trajectoire. Galilée l’a compris vers 1638 : un objet lancé, sans frottement, décrit une parabole.
