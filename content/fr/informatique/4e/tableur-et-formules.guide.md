## Le ticket de caisse qui se recalcule

Sur une feuille, si le prix du jus change, il faut tout refaire. Dans un tableur, le total se met à jour tout seul, parce que la cellule contient un **calcul**, et non un résultat.

## Le signe égal ouvre la porte

- Tu tapes **3+4** : le tableur affiche 3+4, c’est du texte.
- Tu tapes **=3+4** : il affiche 7.
- Tu tapes **=A1+B1** : il va chercher les deux valeurs.

Dans une formule, le nom de la cellule vaut mieux que le nombre. Si tu écris =2+3 au lieu de =A1+B1, la formule ne suivra pas les changements.

## Une cellule, deux visages

Clique sur une cellule : la **barre de formule** montre ce qui est écrit, la cellule montre ce que cela donne. Pour comprendre le travail de quelqu’un d’autre, regarde toujours la barre.

## Recopier intelligemment

Tu écris =B2*C2 en D2, puis tu tires vers le bas. En D3, le tableur écrit =B3*C3. Il a retenu une idée : « multiplie les deux cellules à ma gauche ».

| | A | B | C | D |
| 1 | Article | Prix | Nombre | Total |
| 2 | cahier | 2,50 | 4 | =B2*C2 |
| 3 | stylo | 1,20 | 5 | =B3*C3 |

::: Le total de la papeterie
? Que valent D2, D3 et leur somme ?
D2 : 2,50 × 4 = 10.
D3 : 1,20 × 5 = 6.
Somme : 10 + 6 = 16.
= 16 €, avec la formule =SOMME(D2:D3).
:::

## Bloquer avec le dollar

La remise est écrite une seule fois, en F1. En recopiant vers le bas, F1 deviendrait F2, puis F3, qui sont vides. On écrit **$F$1** : l’adresse est verrouillée. Le dollar n’a rien à voir avec l’argent, c’est un cadenas.

## Quatre fonctions utiles

| Fonction | Question |
| SOMME(B2:B9) | combien en tout ? |
| MOYENNE(B2:B9) | et si l’on partageait ? |
| MAX(B2:B9) | quel est le plus grand ? |
| NB.SI(B2:B9;">10") | combien dépassent 10 ? |

Les deux-points se lisent « jusqu’à » : B2:B9 contient huit cellules, pas deux.

## Quand le tableur se fâche

- **#DIV/0!** : tu divises par zéro ou par une cellule vide.
- **#NOM?** : une fonction est mal orthographiée.
- **###** : la colonne est trop étroite, rien de grave.
- Un nombre aligné à gauche est souvent du texte. Vérifie la virgule : en France, 2.5 n’est pas toujours compris comme 2,5.

## Un outil de maths

Le tableur teste une idée sur des centaines de nombres. Mets les entiers en colonne A, la formule =A1*A1−A1 en colonne B, et observe : tous les résultats semblent pairs. Le tableur ne **prouve** rien, mais il donne une **conjecture**. La preuve viendra du calcul littéral : n × (n − 1) est le produit de deux entiers qui se suivent.

## Le budget d’une sortie

Choisis une vraie sortie : cinéma, piscine, goûter. Une ligne par dépense, une colonne pour le prix, une pour le nombre de personnes, une pour le total. Change le nombre de personnes et regarde la dernière ligne. À partir de combien d’amis dépasse-t-on 60 € ? Voilà la question qu’une simple calculatrice ne règle pas en un clic.
