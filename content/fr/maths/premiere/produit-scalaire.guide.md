## Un nombre pour comparer deux directions
Le produit scalaire de deux vecteurs n’est **pas** un vecteur : c’est un nombre. Son signe indique l’angle : positif s’il est aigu, nul s’il est droit, négatif s’il est obtus.

!draw 340 180 ; > 40,140 260,140 B ; > 40,140 170,40 G ; ~ 170,40 170,140 R 2 ; - 170,128 158,128 158,140 D 1.6 ; t 268 160 "B" 17 B ; t 178 34 "C" 17 G ; t 28 156 "A" 17 D ; t 170 162 "H" 17 R ; t 104 162 "AH" 14 R | H est le projeté orthogonal de C sur (AB). Ici §AB · §AC = AB × AH.

## Quatre façons de le calculer
| Je connais | J’utilise |
| longueurs et angle | AB × AC × cos A |
| un projeté | AB × AH, ou −AB × AH |
| des coordonnées | xx′ + yy′ |
| trois longueurs | {1/2}(AB² + AC² − BC²) |

Le talent est de **choisir**. La même figure peut se traiter des quatre façons.

::: ABCD est un rectangle, AB = 6, AD = 4. Calcule §AB · §AC
? Projette.
Le projeté de C sur (AB) est B
§AB · §AC = AB × AB
= 36
:::

Aucun angle, aucune coordonnée. La projection est l’outil des figures.

## Avec des coordonnées
En repère **orthonormé** seulement : §u(2 ; −1) et §v(3 ; 5) donnent 6 − 5 = 1. On additionne les produits, sans croiser. Le déterminant, lui, croise et soustrait : ne confonds pas les deux.

| | Formule | Nul quand |
| produit scalaire | xx′ + yy′ | orthogonaux |
| déterminant | xy′ − yx′ | colinéaires |

## Règles de calcul
Il est symétrique et **bilinéaire** : §u · (§v + §w) = §u · §v + §u · §w, et (k§u) · §v = k(§u · §v). On développe donc comme avec des nombres.

- §u · §u = ‖§u‖².
- ‖§u + §v‖² = ‖§u‖² + 2 §u · §v + ‖§v‖².

Mais on ne simplifie pas : §u · §v = §u · §w n’entraîne pas §v = §w. Et « §u · §v · §w » n’a pas de sens.

## Orthogonalité
::: Pour quelle valeur de m les vecteurs §u(m ; 3) et §v(2 ; m − 5) sont-ils orthogonaux ?
? Écris l’équation.
2m + 3(m − 5) = 0
On développe : 5 × m = 15
= m = 3
:::

Un angle droit dans une figure devient une équation du premier degré.

## Trouver un angle
::: A(1 ; 1), B(5 ; 2), C(3 ; 5)
? Mesure de l’angle en A ?
§AB(4 ; 1), §AC(2 ; 4) : 8 + 4 = 12
AB = √17, AC = √20
cos A = 12 ÷ √340 ≈ 0,651
= Environ 49,4°
:::

## Démontrer avec une décomposition
Dans un carré ABCD de côté a, I est le milieu de [AB] et J celui de [BC]. Montre que (DI) ⊥ (AJ).

§DI = §DA + §AI et §AJ = §AB + §BJ. On développe : §DA · §AB = 0, §DA · §BJ = −a × {a/2}, §AI · §AB = {a/2} × a, §AI · §BJ = 0. Somme : 0. Les droites sont perpendiculaires.

La méthode : introduire des vecteurs portés par les côtés, où l’on sait tout calculer.

## Le travail d’une force
En physique, W = §F · §AB. Tirer une valise avec une poignée inclinée à 60° n’utilise que cos 60° = la moitié de la force. Porter un sac en marchant à plat : force verticale, déplacement horizontal, travail nul. Le bras n’est pas d’accord, mais le bras n’est pas un vecteur.

## Le détecteur d’angle droit
Mesure une étagère, un cadre de porte, un coin de table : deux côtés, puis la diagonale. Calcule {1/2}(AB² + AC² − BC²). Si le résultat est proche de 0, l’angle est droit. Divise-le par AB × AC : tu obtiens cos A, puis l’écart en degrés. Quel est le coin le moins droit de la maison ? Les maçons font ce contrôle, sans le nom, depuis des siècles.
