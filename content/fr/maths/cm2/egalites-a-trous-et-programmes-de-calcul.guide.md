## Deux paires de parenthèses
(7 + 5) × (20 − 14) : chaque paire est une petite boîte à ouvrir d’abord. 12 × 6 = 72.

12 + (13 × 7) : la boîte donne 91, puis 103. Si on lisait bêtement de gauche à droite, on trouverait 175. Les parenthèses sont là pour l’éviter.

::: Écrire un calcul en une ligne
? 4 enfants ont chacun 3 € et 2 €. On retire 6 €. Combien reste-t-il ?
Chaque enfant : (3 + 2)
Les quatre : 4 × (3 + 2) = 20
20 − 6
= 14 €, et le calcul s’écrit (4 × (3 + 2)) − 6
:::

## Une lettre à la place du trou
En CM2, on peut remplacer ■ par une lettre. ■ − 294 = 241 devient *n* − 294 = 241. La lettre n’est pas une abréviation, c’est **un nombre qu’on ne connaît pas encore**. Pour le trouver, on fait le chemin inverse : 241 + 294 = 535.

| Égalité | Opération inverse | Nombre |
| *n* + 38 = 105 | 105 − 38 | 67 |
| *n* × 7 = 91 | 91 ÷ 7 | 13 |
| *n* ÷ 6 = 14 | 14 × 6 | 84 |
| 300 − *n* = 125 | 300 − 125 | 175 |

## Un programme à trois instructions
!flow n ; + 13 ; − 12 ; + 4 | On obtient 17. Quel était le nombre de départ ?

::: Remonter la machine
? Le résultat est 17.
Avant + 4 : 17 − 4 = 13
Avant − 12 : 13 + 12 = 25
Avant + 13 : 25 − 13 = 12
= 12
:::

On peut aussi remarquer que + 13, − 12 et + 4 font en tout + 5. Alors 17 − 5 = 12. **Résumer un programme** est une belle astuce.

## Les suites : trouver la règle et la prouver
126, 122, 118, 114, 110… On retire 4 à chaque fois.

::: Le 20ᵉ nombre, sans tout écrire
? 126 est le premier. Quel est le vingtième ?
Du premier au vingtième, il y a 19 sauts
19 × 4 = 76
126 − 76 = 50
= 50
:::

L’erreur classique est de compter 20 sauts. Vérifie avec le 2ᵉ nombre : il n’y a qu’**un** saut.

## Des carrés en allumettes
!draw 330 84 ; r 14 20 44 44 none 0 ; r 90 20 44 44 none 0 ; r 134 20 44 44 none 0 ; r 206 20 36 44 none 0 ; r 242 20 36 44 none 0 ; r 278 20 36 44 none 0 ; t 36 80 "4" 15 G ; t 134 80 "7" 15 G ; t 260 80 "10" 15 G | 1 carré : 4 allumettes. 2 carrés : 7. 3 carrés : 10.

Pour 50 carrés : le premier en demande 4, les 49 suivants en demandent 3 chacun. 4 + 49 × 3 = 151.

## Deux nombres cachés
> Tom et Malo ont 190 € en tout. Malo a 4 fois plus d’argent que Tom.

!compar Tom:38 Malo:38x4 | Cinq parts égales pour 190 €. Une part : 190 ÷ 5 = 38 €.

Et si l’énoncé disait « 40 € de plus » ? On enlèverait d’abord 40, puis on partagerait en deux : 75 € et 115 €. Lis bien : **fois** ou **de plus** ?

## Deux balances valent mieux qu’une
Deux cubes et une boule pèsent 13 kg. Un cube et une boule pèsent 8 kg. La différence entre les deux balances, c’est **un cube** : 5 kg. La boule pèse donc 3 kg.

## Le défi du dimanche soir
Chacun invente un programme de trois instructions et donne seulement le nombre d’arrivée. L’autre retrouve le départ. Puis cherchez un programme qui donne **toujours** le double, ou toujours le nombre lui-même. L’enfant commence à raisonner sur tous les nombres à la fois. C’est l’entrée de l’algèbre, et elle se fait très bien sans formule.
