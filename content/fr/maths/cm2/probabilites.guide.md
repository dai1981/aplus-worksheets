## Dire le hasard avec deux nombres
Au CM1, on disait « probable » ou « peu probable ». Au CM2, on précise : « **2 chances sur 6** ».

::: Un dé à 6 faces
? Quelle est la probabilité d’obtenir 5 ou 6 ?
Issues favorables : 5 et 6, donc 2
Issues possibles : 6, toutes avec la même chance
= 2 chances sur 6
:::

On peut dire aussi « 1 chance sur 3 » : c’est la même probabilité, comme {2/6} = {1/3}.

Cette méthode ne marche que si toutes les issues ont **la même chance**. Avec un dé truqué ou une punaise qu’on lance, compter les cas ne suffit pas.

## Comparer deux jeux
| Sac | Bleues | Total | Chances |
| A | 1 | 2 | 1 sur 2 |
| B | 3 | 8 | 3 sur 8 |

Dans le sac B, il y a plus de boules bleues. Mais 1 sur 2, c’est 4 sur 8, donc plus que 3 sur 8. On choisit le sac A.

## Le hasard n’a pas de mémoire
La pièce est tombée quatre fois sur pile. Au cinquième lancer, combien de chances pour face ? **1 sur 2**, toujours. On dit que les lancers sont **indépendants**. Croire que « face doit rattraper son retard » est l’erreur la plus célèbre au monde.

## Deux expériences à la suite
On lance une pièce deux fois. Quelles issues ? Un arbre évite d’en oublier.

!draw 320 190 ; - 30,95 130,50 B 3 ; - 30,95 130,140 O 3 ; - 146,46 236,22 B 3 ; - 146,54 236,70 O 3 ; - 146,136 236,120 B 3 ; - 146,144 236,168 O 3 ; t 140 56 "P" 18 B ; t 140 146 "F" 18 O ; t 248 28 "P" 18 B ; t 248 76 "F" 18 O ; t 248 126 "P" 18 B ; t 248 174 "F" 18 O ; t 290 28 "PP" 15 D ; t 290 76 "PF" 15 D ; t 290 126 "FP" 15 D ; t 290 174 "FF" 15 D | Chaque chemin de l’arbre est une issue. On les lit du début jusqu’au bout.

Pour deux pièces : PP, PF, FP, FF. **Quatre** issues, pas trois ! « Une pile et une face » arrive de deux façons : 2 chances sur 4. Deux piles : 1 chance sur 4.

## Deux dés dans un tableau
La somme de deux dés : lignes pour le premier, colonnes pour le second. 36 cases.

| + | 1 | 2 | 3 | 4 | 5 | 6 |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 6 | 7 | 8 | 9 | 10 | 11 | 12 |

::: Quelle somme choisir ?
? Combien de chances pour 7 ? Pour 12 ?
Le 7 apparaît dans 6 cases : 6 chances sur 36
Le 12 dans une seule case : 1 chance sur 36
= Je parie sur 7
:::

## Entre 0 et 1
Impossible : 0 chance. Certain : toutes les chances, par exemple 6 sur 6. Toutes les probabilités sont entre les deux. « 7 chances sur 6 » n’existe pas.

## Prévoir n’est pas deviner
Sur 60 lancers de dé, on attend environ 10 fois le 6. En trouver 8 ou 13 n’a rien d’étrange. En trouver 35 rendrait le dé suspect ! Plus on lance, plus les résultats se rapprochent de la prévision.

## Le jeu truqué… ou pas
Proposez cette règle : on lance deux dés, vous gagnez si la somme est 5, 6, 7, 8 ou 9, l’enfant gagne avec les autres sommes. Il en a six (2, 3, 4, 10, 11, 12), vous seulement cinq : il pense être favorisé. Jouez vingt parties ! Puis comptez dans le tableau : 24 cases contre 12. Il corrigera ensuite la règle pour rendre le jeu **équitable**, et il ne regardera plus jamais une loterie de la même façon.
