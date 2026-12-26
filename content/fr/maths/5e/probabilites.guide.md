## Le vocabulaire, une fois pour toutes
| Mot | Exemple avec un dé |
| expérience aléatoire | lancer le dé |
| issue | obtenir 4 |
| événement | « obtenir un nombre pair » : 2, 4, 6 |
| équiprobabilité | chaque face a la même chance |

Une **issue** est un résultat simple ; un **événement** peut en réunir plusieurs, ou aucune.

## Calculer, si les issues sont équiprobables
::: 9 boules rouges et 7 blanches
? Probabilité de tirer une rouge ?
Issues possibles : 9 + 7 = 16
Issues favorables : 9
= {9/16}, soit 0,5625, ou 56,25 %
:::

{9/7} est l’erreur la plus fréquente : on a comparé les rouges aux blanches, et non au total. Le résultat, plus grand que 1, aurait dû alerter.

## L’échelle des chances
!draw 340 110 ; - 30,60 310,60 D 3 ; - 30,52 30,68 D 3 ; - 170,52 170,68 D 3 ; - 310,52 310,68 D 3 ; o 77 60 6 B ; o 170 60 6 G ; o 263 60 6 O ; t 30 90 "0" 15 D ; t 170 90 "0,5" 15 D ; t 310 90 "1" 15 D ; t 77 40 "un 6 au dé" 13 B ; t 170 24 "pile" 13 G ; t 263 40 "pas de 6" 13 O | « Un 6 » et « pas de 6 » sont contraires : leurs probabilités sont {1/6} et {5/6}.

## Le contraire, un raccourci
Dans un jeu de 32 cartes, probabilité de ne **pas** tirer un as : 1 − {4/32} = {28/32} = {7/8}. Plus rapide que de compter 28 cartes.

## Fréquence observée, probabilité calculée
Un dé lancé 1 000 fois : le 4 sort 204 fois. Fréquence 0,204. La probabilité théorique est environ 0,167. L’écart est important pour 1 000 lancers : on peut **soupçonner** ce dé, sans en être certain.

| Lancers | Nombre de 4 | Fréquence |
| 60 | 14 | 0,233 |
| 600 | 104 | 0,173 |
| 6 000 | 1 011 | 0,169 |

Un dé correct ressemble plutôt à cela : les fréquences se stabilisent.

## Deux lancers ? Dresse la liste
Pièce lancée deux fois : PP, PF, FP, FF. « Au moins un pile » : trois issues sur quatre, {3/4}. Écrire toutes les issues évite de croire qu’il n’y en a que trois.

## Des roues et des surfaces
Une roue a un secteur rouge de 90°, un bleu de 120°, un vert de 150°. Les trois issues ne sont pas équiprobables. P(rouge) = {90/360} = {1/4}. On compare les **angles**.

## Idées fausses à démonter
- « Mon numéro n’est pas sorti depuis longtemps, il va sortir. » Le tirage n’a pas de mémoire.
- « 1, 2, 3, 4, 5, 6 ne sortira jamais au loto. » Cette combinaison a exactement la même chance que la tienne.
- « Une chance sur deux : je gagne ou je perds. » Deux issues ne sont pas toujours équiprobables.

## Les lettres du roman
Choisis une page de roman et compte les 200 premières lettres. Quelle est la fréquence du « e » ? Compare avec un camarade, puis avec une page en anglais. En français, elle tourne autour de 0,15. Les détectives et les espions utilisent ces fréquences pour casser des codes secrets : la lettre la plus fréquente du message codé cache probablement un « e ». Essaie sur un message codé par un ami.
