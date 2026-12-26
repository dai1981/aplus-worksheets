## Même espérance, sensations opposées
Jeu A : gagner 1 € ou perdre 1 €, à pile ou face. Jeu B : gagner 1 000 € ou perdre 1 000 €. E = 0 dans les deux cas. Personne ne les trouve équivalents ! Il manque une mesure du **risque**.

## Définition
> V(X) = p₁(x₁ − E)² + … + p_n(x_n − E)², et σ(X) = √V(X)

::: X vaut 2 (p = 0,3), 5 (p = 0,5), 10 (p = 0,2)
? V et σ ?
E = 0,6 + 2,5 + 2 = 5,1
Écarts : −3,1 ; −0,1 ; 4,9
Carrés : 9,61 ; 0,01 ; 24,01
V = 0,3 × 9,61 + 0,5 × 0,01 + 0,2 × 24,01 = 2,883 + 0,005 + 4,802
= V = 7,69 et σ ≈ 2,77
:::

σ a la même unité que X ; V, non. Si X est en euros, V est en « euros au carré », ce qui ne parle à personne.

## König-Huygens : le raccourci
V(X) = E(X²) − E(X)². Avec l’exemple : E(X²) = 0,3 × 4 + 0,5 × 25 + 0,2 × 100 = 33,7. V = 33,7 − 5,1² = 33,7 − 26,01 = 7,69. Beaucoup moins de soustractions.

::: D’où vient cette formule ?
? Développe (X − E)² = X² − 2E × X + E².
On prend l’espérance, E est un nombre fixe
V = E(X²) − 2E × E(X) + E²
V = E(X²) − 2E² + E²
= V = E(X²) − E(X)²
:::

E(X²) et E(X)² sont deux nombres différents : moyenne des carrés, carré de la moyenne. Une variance **négative** signale toujours leur confusion.

## Transformer la variable
| Transformation | E | V | σ |
| X + b | E + b | V | σ |
| aX | aE | a²V | \|a\|σ |

Décaler ne change pas la dispersion. Multiplier par −3 multiplie V par 9 et σ par 3. Pourquoi a² ? Les écarts sont multipliés par a, donc leurs carrés par a².

## Comparer deux placements
!graph 2 8 A:2 B:7 | Écart type du rendement annuel, en points, pour deux placements imaginaires de même espérance 3 %.

À espérance égale, B promet de plus grands gains **et** de plus grandes pertes. Selon la durée et ta situation, tu ne choisiras pas la même chose.

## Interpréter σ
Pour la moyenne m d’un échantillon de taille n, le programme fait observer que |m − E(X)| ≤ {2σ//√n} dans la grande majorité des cas. Retrouve la même racine carrée qu’en seconde : quatre fois plus de données, deux fois plus de précision.

```py n
from random import choice, seed
seed(4)
mu, sigma, n = 3.5, 1.708, 400
bons = 0
for k in range(500):
    m = sum(choice([1, 2, 3, 4, 5, 6]) for i in range(n)) / n
    if abs(m - mu) <= 2 * sigma / n ** 0.5:
        bons = bons + 1
print(bons / 500 > 0.9)
---
True
```

## Le dé, une fois pour toutes
E = 3,5. E(X²) = {1 + 4 + 9 + 16 + 25 + 36//6} = {91/6}. V = {91/6} − {49/4} = {35/12} ≈ 2,92, σ ≈ 1,71.

## Méthode sans calculatrice
- Range x, p, xp, x²p en quatre lignes.
- Additionne les deux dernières.
- Soustrais le carré.

Avec des valeurs bien choisies, tout tombe juste. Si E est un entier, la définition est souvent aussi rapide.

## La meilleure place à table
Pourquoi des carrés, et pas de simples distances ? Pour un nombre x quelconque, calcule la moyenne des (X − x)² : tu trouves un trinôme en x, x² − 2E × x + E(X²). Son sommet est en x = **E(X)**, et sa valeur minimale est V(X) ! L’espérance est donc le nombre « le plus central » au sens des carrés. Vérifie avec le dé en essayant x = 3, 3,5 et 4. Le second degré vient d’expliquer les statistiques.
