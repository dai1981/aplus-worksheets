## Des solides qui finissent en pointe
Une **pyramide** a une base polygonale et des faces latérales triangulaires qui se rejoignent au sommet. Un **cône de révolution** est obtenu en faisant tourner un triangle rectangle autour d’un côté de l’angle droit.

!draw 340 180 ; p L+B 30,140 110,160 160,125 80,30 ; p H+B 30,140 110,160 80,30 ; ~ 30,140 80,112 B 2 ; ~ 80,112 160,125 B 2 ; ~ 80,112 80,30 B 1.6 ; ~ 90,134 80,30 R 2.6 ; t 104 92 "h" 17 R ; e 256 140 56 18 Y O ; - 200,138 256,30 O 2.6 ; - 312,138 256,30 O 2.6 ; - 256,30 256,140 R 2.6 ; - 256,140 312,140 G 2.6 ; t 244 92 "h" 17 R ; t 288 134 "r" 17 G ; t 302 78 "g" 17 O | La hauteur h part du sommet et tombe perpendiculairement sur la base. g est la génératrice du cône.

## Compter
Base à n côtés : n + 1 faces, n + 1 sommets, 2n arêtes. Un **tétraèdre** a 4 faces triangulaires : n’importe laquelle peut servir de base. Une pyramide **régulière** a une base régulière et son sommet au-dessus du centre.

## Le mystère du tiers
V = aire de la base × hauteur ÷ 3. Pourquoi 3 ? Un cube peut se découper en **trois** pyramides identiques ayant un sommet commun. On peut aussi remplir une pyramide de sable et la vider dans le prisme de même base et de même hauteur : il faut trois voyages.

::: Pyramide à base rectangulaire 6 cm × 4 cm, hauteur 10 cm
? Volume ?
Base : 6 × 4 = 24 cm²
24 × 10 ÷ 3
= 80 cm³
:::

## Le cône
::: Rayon 6 cm, hauteur 10 cm
? Valeur exacte, puis arrondie.
Base : π × 6² = 36π
36π × 10 ÷ 3 = 120π
= 120π cm³, environ 377 cm³
:::

Trois verrous : le rayon et non le diamètre, le carré avant le reste, la division par 3.

## La hauteur n’est pas l’arête
| On me donne | Je cherche h avec |
| la génératrice g et le rayon r | g² = h² + r² |
| l’arête latérale et la demi-diagonale | Pythagore aussi |

Cône : g = 13 cm, r = 5 cm. h² = 169 − 25 = 144, donc h = 12 cm. V = π × 25 × 12 ÷ 3 = 100π ≈ 314 cm³.

## À l’envers
V = 6 cm³, aire de la base 3 cm². 6 × 3 ÷ 3 = 6 cm de hauteur. Commence par **multiplier** le volume par 3.

## Le patron du cône
Un disque pour la base et un **secteur** de disque de rayon g. La longueur de l’arc du secteur est égale au périmètre de la base. Pour g = 10 cm et r = 4 cm, le secteur représente {4/10} du disque : un angle de 144°. Ce rapport r ÷ g donne toujours la fraction.

## Mi-hauteur, mi-volume ?
Un verre conique rempli jusqu’à la moitié de sa hauteur contient {1/2} × {1/2} × {1/2} = {1/8} du total. Pour le remplir à moitié en volume, il faut monter à près de 80 % de la hauteur. Voilà pourquoi la dernière gorgée est si petite.

## La pyramide de Khéops
Base carrée d’environ 230 m, hauteur d’origine d’environ 147 m. Volume : 230² × 147 ÷ 3, environ 2,6 millions de m³. On estime qu’il a fallu une vingtaine d’années. Combien de mètres cubes par jour ? Environ 355. Un camion-benne transporte 10 m³. Compare, imagine, puis construis une maquette au 1/2 000 : 11,5 cm de base, 7,35 cm de haut. De quel volume de carton plein aurais-tu besoin ?
