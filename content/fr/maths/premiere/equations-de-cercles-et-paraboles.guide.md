## Une distance écrite avec x et y
Le cercle de centre A(a ; b) et de rayon r est l’ensemble des points M tels que AM = r. On élève au carré :

> (x − a)² + (y − b)² = r²

Ce n’est rien d’autre que Pythagore.

!draw 320 210 ; - 20,150 300,150 #999999 1.6 ; - 60,10 60,200 #999999 1.6 ; o 170 100 70 H G ; - 170,100 219,50 R 2.6 ; ~ 170,100 219,100 B 2 ; ~ 219,100 219,50 B 2 ; o 170 100 4 D ; o 219 50 5 D ; t 158 118 "A" 17 D ; t 234 44 "M" 17 D ; t 184 68 "r" 17 R ; t 196 118 "x − a" 13 B ; t 262 80 "y − b" 13 B | Les deux côtés de l’angle droit sont les écarts de coordonnées, l’hypoténuse est le rayon.

## Lire le centre et le rayon
(x + 3)² + (y − 5)² = 20 : centre (−3 ; 5), rayon √20 = 2√5. Deux pièges dans une ligne : le signe, et la racine.

## Retrouver la forme canonique
::: x² + y² − 6x + 10y + 18 = 0
? Est-ce un cercle ?
x² − 6x = (x − 3)² − 9
y² + 10y = (y + 5)² − 25
(x − 3)² + (y + 5)² = 9 + 25 − 18 = 16
= Oui : centre (3 ; −5), rayon 4
:::

Si le nombre de droite est **nul**, l’ensemble est un seul point. S’il est négatif, il est vide : x² + y² + 4 = 0 ne représente rien.

## Écrire une équation
| Données | Démarche |
| centre et rayon | directe |
| centre et un point | r² = distance au carré |
| diamètre [AB] | centre = milieu, ou §MA · §MB = 0 |

::: Diamètre [AB], A(1 ; 2), B(7 ; 4)
? Par le produit scalaire.
(x − 1)(x − 7) + (y − 2)(y − 4) = 0
x² − 8x + 7 + y² − 6y + 8 = 0
= x² + y² − 8x − 6y + 15 = 0
:::

## Dedans, dehors, dessus
Compare AM² à r². Pour le cercle (x − 3)² + (y + 5)² = 16 et M(5 ; −2) : 4 + 9 = 13 < 16. M est à l’intérieur.

## Cercle et droite
::: x² + y² = 25 et y = x + 1
? Points communs ?
x² + (x + 1)² = 25, donc 2x² + 2x − 24 = 0
x² + x − 12 = 0 : x = 3 ou x = −4
= (3 ; 4) et (−4 ; −3)
:::

Δ > 0 : sécante ; Δ = 0 : **tangente** ; Δ < 0 : aucun point. La géométrie et le second degré se rejoignent.

Tangente en un point T du cercle : elle est perpendiculaire au rayon, donc §AT est un vecteur normal.

## La parabole
y = ax² + bx + c a pour axe la **droite** x = −{b/2a} et pour sommet le point de cet axe. Deux points de même hauteur sont symétriques : si f(1) = f(7), l’axe est x = 4, sans formule.

## Définition cachée
La parabole y = {x²//4} est l’ensemble des points situés à égale distance du point F(0 ; 1) et de la droite y = −1. Vérifie avec x = 4 : point (4 ; 4). Distance à la droite : 5. Distance à F : √(16 + 9) = 5. Cette étude est proposée en approfondissement.

## Erreurs
- Rayon 16 au lieu de 4.
- Oublier de retrancher 9 et 25 en complétant les carrés.
- « L’axe est −{b/2a} » : une droite s’écrit x = …

## Plier une parabole
Sur une feuille, trace une droite près du bord bas et marque un point F au-dessus. Plie pour amener la droite **sur** F, marque le pli, déplie. Recommence trente fois en décalant. Les plis enveloppent une courbe : une parabole ! Chaque pli est une médiatrice, et une tangente. Une antenne parabolique utilise cette propriété à l’envers : les ondes parallèles se réfléchissent toutes vers F, là où se trouve le récepteur.
