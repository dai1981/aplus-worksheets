## Parler comme un probabiliste
On note A un événement. « Non A » est son **contraire** : il se réalise quand A ne se réalise pas. Deux événements **incompatibles** ne peuvent pas arriver en même temps.

::: Dé à 6 faces. A : « nombre pair ». B : « multiple de 3 »
? Que sont non A, « A ou B », « A et B » ?
non A : 1, 3, 5
A ou B : 2, 3, 4, 6
A et B : 6
= P(non A) = {1/2}, P(A ou B) = {4/6}, P(A et B) = {1/6}
:::

En mathématiques, « ou » veut dire « l’un, l’autre, **ou les deux** ».

## Deux règles
- P(non A) = 1 − P(A).
- Si A et B sont incompatibles, P(A ou B) = P(A) + P(B).

Ici, A et B ne sont pas incompatibles, à cause du 6. On aurait {3/6} + {2/6} = {5/6}, et non {4/6}. On a compté le 6 deux fois.

## Deux dés, trente-six cases
| + | 1 | 2 | 3 | 4 | 5 | 6 |
| 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| 6 | 7 | 8 | 9 | 10 | 11 | 12 |

La somme 7 occupe une diagonale entière : {6/36} = {1/6}. La somme 2, une seule case : {1/36}. Il y a onze sommes possibles, mais elles ne sont **pas** équiprobables.

## L’arbre pondéré
> Une urne contient 4 boules bleues et 2 jaunes. On tire une boule, on la remet, on tire encore.

!draw 330 200 ; - 30,100 130,52 B 3 ; - 30,100 130,148 O 3 ; - 148,46 240,24 B 3 ; - 148,56 240,76 O 3 ; - 148,142 240,124 B 3 ; - 148,152 240,176 O 3 ; t 139 58 "B" 17 B ; t 139 154 "J" 17 O ; t 251 30 "B" 17 B ; t 251 82 "J" 17 O ; t 251 130 "B" 17 B ; t 251 182 "J" 17 O ; t 70 64 "4/6" 14 B ; t 70 144 "2/6" 14 O ; t 190 24 "4/6" 13 B ; t 200 58 "2/6" 13 O ; t 190 124 "4/6" 13 B ; t 200 158 "2/6" 13 O ; t 300 82 "BJ" 14 D ; t 300 130 "JB" 14 D | Les probabilités qui partent d’un même nœud ont une somme de 1.

::: Deux couleurs différentes
? Quelle probabilité ?
Chemin BJ : {4/6} × {2/6} = {8/36}
Chemin JB : {2/6} × {4/6} = {8/36}
{8/36} + {8/36} = {16/36}
= {4/9}
:::

On **multiplie** le long d’un chemin, on **additionne** les chemins. Pourquoi multiplier ? Parce qu’on prend une fraction d’une fraction.

## « Au moins une fois »
Trois lancers de pièce, au moins un pile. Le contraire est « aucun pile » : {1/2} × {1/2} × {1/2} = {1/8}. Réponse : {7/8}. Dès que tu lis « au moins un », pense au contraire.

## Le débat du jeu équitable
Tu gagnes 5 € avec un 6, tu perds 1 € sinon. Sur six parties « moyennes », + 5 − 5 = 0 : le jeu est équitable. À 4 € le gain, tu perds en moyenne. Les jeux d’argent sont **toujours** construits du second côté.

## Les anniversaires
Dans une classe de 25, quelle est la probabilité que deux élèves aient le même anniversaire ? Beaucoup disent « environ 7 % ». La vraie réponse dépasse 56 % ! On calcule le contraire : {364/365} × {363/365} × … jusqu’au 25ᵉ élève. Un tableur le fait en dix secondes. Vérifie dans ta classe, puis dans les autres : une sur deux environ devrait avoir sa paire.
