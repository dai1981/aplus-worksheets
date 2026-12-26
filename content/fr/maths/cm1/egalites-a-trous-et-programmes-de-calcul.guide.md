## Le signe = est une balance
Dans 178 − … = 6 × 8, le signe = ne veut pas dire « écris le résultat ici ». Il dit : « des deux côtés, c’est la même valeur ».

!balance 178_−_? 6_×_8 = | À droite, 48. À gauche, il faut donc aussi 48.

::: Trouver le nombre caché
? 178 − … = 6 × 8
À droite : 6 × 8 = 48
À gauche, on enlève quelque chose à 178 pour avoir 48
178 − 48 = 130
= 130
:::

## Défaire ce qui a été fait
| L’égalité | Pour trouver … |
| … + 19 = 250 | 250 − 19 = 231 |
| … − 40 = 85 | 85 + 40 = 125 |
| … × 6 = 90 | 90 ÷ 6 = 15 |
| 200 − … = 65 | 200 − 65 = 135 |

La dernière ligne est la plus surprenante : on **soustrait encore**. Un petit schéma en barre t’aide à le voir.

!barres 200 / ?:enlevé 65:reste | Le nombre enlevé et le reste forment 200.

## Les parenthèses passent en premier
(12 + 8) × 3 : d’abord 20, puis 60. Sans les parenthèses au même endroit, 12 + (8 × 3) donne 12 + 24 = 36. Même nombres, mêmes signes, autre résultat !

## Un programme de calcul, comme une machine
!flow 7 ; + 5 ; × 3 ; 36 | On entre 7. La machine ajoute 5, puis multiplie par 3. Il sort 36.

Exécute les ordres **dans l’ordre donné**. Écris le résultat après chaque étape : 7, 12, 36.

::: La machine à l’envers
? Il est sorti 45. Quel nombre était entré ?
Dernier ordre : × 3. Je fais ÷ 3 : 15
Ordre d’avant : + 5. Je fais − 5 : 10
= 10
:::

On part de la fin et on remplace chaque opération par son contraire.

## Une suite de motifs
Étape 1 : 3 allumettes forment un triangle. Étape 2 : 5 allumettes forment deux triangles collés. Étape 3 : 7 allumettes.

!draw 330 90 ; - 15,75 45,75 K 3 ; - 15,75 30,45 45,75 K 3 ; t 30 22 "1" 15 G ; - 85,75 145,75 K 3 ; - 85,75 115,30 145,75 K 3 ; - 115,30 175,30 145,75 K 3 ; t 130 18 "2" 15 G ; - 210,75 270,75 K 3 ; - 210,75 240,30 270,75 K 3 ; - 240,30 300,30 270,75 K 3 ; - 270,75 325,75 300,30 K 3 ; t 268 18 "3" 15 G | À chaque étape, 2 allumettes de plus.

::: L’étape 10
? Combien d’allumettes ?
Étape 1 : 3
Jusqu’à l’étape 10, il y a 9 étapes, donc 9 fois 2 allumettes de plus
9 × 2 = 18, et 3 du début
= 21 allumettes
:::

Pour 41, 82, 164, 328, la règle est différente : on double. Teste toujours ta règle sur **tous** les nombres donnés, pas seulement les deux premiers.

## Deux inconnues, deux informations
> Léa et Tom ont 54 billes à eux deux. Léa en a 10 de plus que Tom.

!compar Tom:22 Léa:32 | Si on retire les 10 billes en plus, il reste deux parts égales : 44 ÷ 2 = 22.

Tom a 22 billes, Léa 32. Contrôle : 22 + 32 = 54.

## Pourquoi « algèbre » au CM1 ?
Le mot paraît compliqué. Il s’agit simplement de chercher un nombre inconnu. On le remplace par un trou, un carré ou un petit dessin. Les lettres comme *x* arriveront au collège.

## Le magicien des nombres
Proposez ce tour : « Pense à un nombre. Ajoute 4. Double. Enlève 8. Dis-moi le résultat. » Il suffit de prendre la moitié pour retrouver le nombre de départ ! L’enfant l’essaie sur trois nombres, puis cherche **pourquoi** cela marche. Ensuite, il fabrique son propre tour. Inventer un programme qui revient toujours au départ, c’est déjà raisonner comme un mathématicien.
