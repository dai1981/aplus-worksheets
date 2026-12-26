## Couper, déplacer, recoller
Un parallélogramme penché a la même aire qu’un rectangle de même base et de même hauteur. Coupe le triangle qui dépasse à gauche, colle-le à droite.

!draw 330 150 ; p H+G 80,120 250,120 250,30 120,30 ; p Y+O 80,120 120,30 120,120 ; p none 0 ; ~ 250,120 290,30 O 2.4 ; ~ 250,30 290,30 O 2.4 ; - 120,30 120,120 R 3 ; - 120,108 132,108 132,120 D 2 ; > 100,136 270,136 O ; t 138 80 "h" 17 R | Le triangle jaune vient combler le trou de droite. Aire = base × hauteur.

Cette idée, découper sans rien perdre, démontre **toutes** les formules de la page.

## La famille
| Figure | Aire | Idée |
| parallélogramme | b × h | rectangle |
| triangle | b × h ÷ 2 | moitié |
| trapèze | (B+b) × h ÷ 2 | deux copies |
| disque | π × r² | secteurs |

Le trapèze : deux copies tête-bêche forment un parallélogramme. Pour le triangle, fais-lui faire un demi-tour autour du milieu d’un côté : les deux morceaux forment un parallélogramme.

## La hauteur, encore elle
::: Parallélogramme de côtés 7 cm et 5 cm, hauteur 4 cm sur le côté de 7 cm
? Aire ? Et l’autre hauteur ?
7 × 4 = 28 cm²
Avec la base 5 : 5 × h = 28
= 28 cm², et l’autre hauteur mesure 5,6 cm
:::

Chaque côté peut servir de base, à condition d’utiliser **sa** hauteur. L’aire ne change pas.

## Le disque
!sectors 16 | On coupe le disque en parts et on les alterne : on obtient presque un rectangle de hauteur r et de base π × r.

::: Disque de diamètre 9 cm
? Aire, exacte puis approchée ?
r = 4,5 cm
Aire exacte : 20,25 × π
Environ 20,25 × 3,14
= Environ 63,6 cm²
:::

La valeur **exacte** garde π. La valeur approchée arrive en dernier.

## Une couronne
Un bassin rond de 3 m de rayon entouré d’une allée de 1 m. Aire de l’allée : π × 4² − π × 3² = 16π − 9π = 7π, environ 22 m². Ne calcule pas π × 1² : l’allée n’est pas un disque.

## Unités
1 m² = 10 000 cm². 40 m² = 400 000 cm². Pour les champs : 1 a = 100 m², 1 ha = 10 000 m², 1 km² = 100 ha.

## Figures composées
1. Je cherche les figures connues, visibles ou cachées.
2. Je code les longueurs manquantes.
3. J’additionne ou je soustrais.
4. Je contrôle avec un rectangle qui entoure tout.

Une aire supérieure à celle du rectangle entourant la figure est forcément fausse.

## Estimer une feuille d’arbre
Pose une feuille d’arbre sur du papier quadrillé à 1 cm. Compte les carreaux entièrement couverts, puis ceux qui sont touchés. L’aire réelle est **entre** ces deux nombres. Recommence avec du papier millimétré : l’encadrement se resserre. Tu viens d’approcher une aire sans aucune formule, comme on le fera au lycée avec les intégrales.
