## Des carrés sur les côtés
Construis un carré sur chaque côté d’un triangle rectangle. L’aire du plus grand est **exactement** la somme des deux autres.

!pyth 3 4 | 9 + 16 = 25. Le grand carré a pour côté 5.

Voilà ce que dit le théorème : une histoire d’aires, avant d’être une formule.

## L’énoncé
> Si un triangle ABC est rectangle en A, alors BC² = AB² + AC².

L’**hypoténuse** est le côté opposé à l’angle droit, toujours le plus long. Dans un triangle rectangle en K nommé KLM, c’est [LM] : le côté qui ne contient **pas** la lettre K.

## Une preuve par découpage
Prends quatre triangles identiques de côtés a, b, c. Place-les dans un grand carré de côté a + b : il reste au centre un carré incliné d’aire c². Déplace-les dans les coins : il reste maintenant deux carrés d’aires a² et b². Même grand carré, mêmes triangles, donc **même reste** : c² = a² + b². Fais-le avec du papier, c’est convaincant.

## Chercher l’hypoténuse
::: ABC rectangle en A, AB = 8 cm, AC = 15 cm
? Calcule BC.
**ABC est rectangle en A, donc d’après le théorème de Pythagore** :
BC² = AB² + AC²
BC² = 64 + 225 = 289
BC est une longueur, donc BC = √289
= 17 cm
:::

## Chercher un côté de l’angle droit
::: EFG rectangle en E, FG = 18 cm, EF = 2 cm
? Calcule EG, arrondi au dixième.
FG² = EF² + EG²
324 = 4 + EG²
EG² = 320
EG = √320 ≈ 17,888
= Environ 17,9 cm
:::

J’écris **toujours** l’égalité dans le même sens, avec l’hypoténuse seule. La soustraction arrive ensuite, naturellement.

## Contrôles de bon sens
- L’hypoténuse doit être plus longue que chacun des deux autres côtés.
- Elle doit être plus courte que leur **somme**.
- 8 et 15 donnent 17 : entre 15 et 23. Bien.

Répondre 289 cm au lieu de 17 cm échoue au second contrôle.

## Des triplets utiles
| a | b | c |
| 3 | 4 | 5 |
| 5 | 12 | 13 |
| 8 | 15 | 17 |
| 7 | 24 | 25 |

Et tous leurs multiples : 6, 8, 10 ou 1,5 ; 2 ; 2,5.

## Trouver le triangle rectangle caché
- Diagonale d’un carré de côté 5 : √50 ≈ 7,07.
- Hauteur d’un triangle isocèle : elle coupe la base en deux.
- Échelle contre un mur, rampe, câble : le mur et le sol font l’angle droit.

Une rampe monte de 0,4 m sur 5 m : √(0,16 + 25) = √25,16 ≈ 5,016 m. À peine plus que 5 m !

## Pas de triangle rectangle, pas de Pythagore
Le mot « rectangle » doit apparaître dans l’énoncé, le codage, ou ta démonstration. Sinon, l’égalité est fausse.

## Quelle télévision ?
Un écran de 55 pouces a une **diagonale** de 55 pouces, soit 139,7 cm. Largeur et hauteur sont dans le ratio 16 : 9. Si k est la taille d’une part, (16k)² + (9k)² = 139,7², donc 337k² ≈ 19 516, k ≈ 7,61. Largeur : environ 121,8 cm, hauteur : 68,5 cm. Vérifie avec un mètre ruban, puis calcule si un écran de 65 pouces entrerait dans le salon. Pythagore fait gagner des disputes familiales.
