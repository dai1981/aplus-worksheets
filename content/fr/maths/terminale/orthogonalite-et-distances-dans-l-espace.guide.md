## Le produit scalaire, à trois coordonnées
§u · §v = xx′ + yy′ + zz′, en repère orthonormé. Il garde toutes ses règles, et la norme devient √(x² + y² + z²). Diagonale d’un cube de côté 1 : √3.

::: Dans un cube, l’angle entre la diagonale [AG] et l’arête [AB]
? Calcule-le.
§AG(1 ; 1 ; 1), §AB(1 ; 0 ; 0) : produit 1
cos = 1 ÷ (√3 × 1)
= Environ 54,7°
:::

## Droite perpendiculaire à un plan
Une droite est orthogonale à un plan dès qu’elle l’est à **deux droites sécantes** de ce plan. Un poteau est vertical si deux équerres, placées dans deux directions, le confirment. Une seule ne suffit pas.

::: §n(1 ; −1 ; 2), §AB(3 ; 1 ; −1), §AC(2 ; 4 ; 1)
? §n est-il normal au plan (ABC) ?
§n · §AB = 3 − 1 − 2 = 0
§n · §AC = 2 − 4 + 2 = 0
§AB et §AC ne sont pas colinéaires
= Oui
:::

La troisième vérification est souvent oubliée : sans elle, il n’y a pas de plan.

## Équation cartésienne d’un plan
::: Plan passant par A(2 ; 0 ; 1), de vecteur normal §n(1 ; −1 ; 2)
? Démarche du programme.
M est dans le plan ⇔ §AM · §n = 0
1(x − 2) − 1(y − 0) + 2(z − 1) = 0
= x − y + 2z − 4 = 0
:::

Dans l’autre sens, 3x − z + 5 = 0 a pour normal (3 ; 0 ; −1). Le 0 compte : le plan est parallèle à l’axe des y.

## Droite et plan : trouver l’intersection
Remplace x, y, z par leurs expressions en t dans l’équation du plan.

::: d : (1 + t ; 2t ; 3 − t), P : x + y + z − 10 = 0
? Point commun ?
1 + t + 2t + 3 − t − 10 = 0
2t − 6 = 0, donc t = 3<!--wrong-->
= I(4 ; 6 ; 0)
:::

Si t disparaît : soit 0 = 0, la droite est dans le plan ; soit une égalité fausse, elle lui est parallèle.

## Projeté orthogonal et distance
> Distance de M(5 ; 1 ; 6) au plan P : x − y + 2z − 4 = 0 ?

1. Droite passant par M et de directeur §n : (5 + t ; 1 − t ; 6 + 2t).
2. On remplace : 5 + t − 1 + t + 12 + 4t − 4 = 0, soit 6t = −12, t = −2.<!--wrong-->
3. H(3 ; 3 ; 2).
4. MH = √(4 + 4 + 16) = 2√6 ≈ 4,9.

Cette méthode est attendue ; la formule {|ax + by + cz + d|//√(a² + b² + c²)} permet de contrôler : 12 ÷ √6 = 2√6.

## Pourquoi H est-il le plus proche ?
::: Pour tout point N du plan
? Compare MN et MH.
MHN est rectangle en H
MN² = MH² + HN² ≥ MH²
= MH est la plus petite distance
:::

Démonstration exigible, la même qu’en géométrie plane.

## Deux plans
Parallèles si leurs vecteurs normaux sont colinéaires ; **perpendiculaires** si ces vecteurs sont orthogonaux. Sinon, sécants selon une droite, qu’on obtient en posant z = t et en résolvant un système.

## Volume d’un tétraèdre
V = {1/3} × aire de base × hauteur. Le même volume se calcule avec **quatre** bases différentes. Si l’on connaît V et l’aire d’une autre face, on en déduit une distance, sans projeté. Les sujets de bac adorent ce détour.

## Vocabulaire précis
| Mot | S’emploie pour |
| perpendiculaires | droites sécantes à angle droit |
| orthogonales | droites de directions perpendiculaires, sécantes ou non |
| normal | vecteur orthogonal à un plan |

## Le laser et la vitre
Dans une pièce, prends un coin comme origine, mesure la position d’une lampe et celle d’un point du mur ou du sol éclairé. Écris la représentation de ce rayon. Où perce-t-il le plan d’une table, z = 75 ? Calcule, marque le point avec un papier, puis vérifie avec une ficelle tendue. Un moteur de jeu en 3D refait ce calcul pour chaque pixel : droite, plan, point d’intersection. Tu connais maintenant l’équation qui dessine les images.
