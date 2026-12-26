## Un classique du brevet
« Choisis un nombre, ajoute 4, multiplie par 3… » Cet exercice revient très souvent aux examens. Il réunit calcul, algèbre et raisonnement, avec quatre questions presque toujours identiques.

!flow x ; x + 4 ; 3(x + 4) ; 3(x + 4) − 12 | Traduis après **chaque** instruction, pas tout à la fin.

## Question 1 : exécuter
Je choisis 5. 5 + 4 = 9, 9 × 3 = 27, 27 − 12 = 15. Écris une ligne par instruction. Avec −2 : 2, puis 6, puis −6. Avec {1/3} : {13/3}, puis 13, puis 1.

## Question 2 : traduire
::: Pour un nombre x
? Quelle expression ?
3(x + 4) − 12
3x + 12 − 12
= 3x
:::

Le programme triple le nombre de départ ! Sans la lettre, on l’aurait seulement **soupçonné**.

Les parenthèses sont nécessaires dès qu’une addition est suivie d’une multiplication. x + 4 × 3 raconterait un autre programme.

## Question 3 : remonter
> Un autre programme : multiplier par 5, ajouter 7. On obtient 42. Quel était le nombre ?

Deux chemins.

- **À rebours** : 42 − 7 = 35, puis 35 ÷ 5 = 7. On inverse l’ordre **et** les opérations.
- **Par équation** : 5x + 7 = 42.

Le premier chemin échoue si x apparaît deux fois dans le programme. L’équation, jamais.

## Question 4 : comparer deux programmes
A : ajouter 3, multiplier par 2. B : multiplier par 5, enlever 6.

::: Pour quel nombre A et B donnent-ils le même résultat ?
? Écris l’équation.
2(x + 3) = 5x − 6
2x + 6 = 5x − 6
12 = 3x
= x = 4, et les deux donnent 14
:::

## Prouver, réfuter, conjecturer
| Mot | Ce que je fais |
| conjecturer | j’essaie des nombres, je devine |
| prouver | je calcule avec x |
| réfuter | je donne un contre-exemple |

« Le résultat est toujours pair. » Teste 1, 2, 3… puis 0,5 : les nombres choisis ne sont pas toujours entiers.

## Avec un carré
« Prends un nombre, élève-le au carré, ajoute le double du nombre, ajoute 1. » x² + 2x + 1. Pour 9 : 100. Pour 4 : 25. Pour 0,5 : 2,25. Toujours un carré ? (x + 1)(x + 1) = x² + 2x + 1. Oui, prouvé.

## Dans un tableur, dans Scratch
Dans la cellule B1, la formule `=3*(A1+4)-12` applique le programme à la valeur de A1. Recopiée vers le bas, elle traite cent nombres. Dans Scratch, une **variable** « nombre » reçoit la réponse, puis change à chaque bloc. Le contenu de la variable à la fin est le résultat.

## Devin d’un soir
Construis un tour : « Pense à un nombre, ajoute 10, multiplie par 4, enlève 8, divise par 4, enlève ton nombre. » Tu annonces : 8. Démontre pourquoi, puis change les nombres pour annoncer 5, 20 ou l’âge de ta grand-mère. Un bon tour contient une étape qui fait disparaître x sans que personne ne le remarque. Laquelle, ici ?
