## Le casier et la photo de classe

Un **tableau** ressemble à une rangée de casiers : on peut changer ce qu’il y a dedans. Un **p-uplet** ressemble à une photo : elle réunit plusieurs éléments, mais on ne la modifie plus. Python les écrit avec des crochets et avec des parenthèses.

```py
notes = [12, 15, 9]
point = (3, -2)
notes[2] = 11
print(notes, point[0])
---
[12, 15, 11] 3
```

Essayer `point[0] = 5` déclenche une TypeError. Cette rigidité est utile : elle garantit qu’un point, une date ou une couleur ne changera pas par accident.

## Une fonction qui renvoie deux choses

Avec un p-uplet, une fonction peut donner plusieurs résultats d’un coup.

```py
def bornes(t):
    mini = t[0]
    maxi = t[0]
    for x in t:
        if x < mini:
            mini = x
        if x > maxi:
            maxi = x
    return mini, maxi

a, b = bornes([7, -3, 12, 4])
print(a, b)
---
-3 12
```

On part de `t[0]`, et non de 0 : pour un tableau de nombres tous négatifs, 0 serait un faux maximum.

## Deux façons de parcourir

| Écriture | On obtient |
| for x in t | les valeurs |
| for i in range(len(t)) | les indices |

Choisis la seconde quand la **place** compte : modifier une case, comparer un élément à son voisin.

::: Compter les hausses
? t = [14, 16, 15, 18, 21]. Combien de fois la valeur suivante est-elle plus grande ?
On compare t[i] à t[i + 1], donc i s’arrête à len(t) − 2.
14 à 16 : hausse. 16 à 15 : non.
15 à 18 : hausse. 18 à 21 : hausse.
= 3 hausses. Avec range(len(t)), le dernier tour sortirait du tableau.
:::

## Construire par compréhension

`[x * x for x in range(6) if x % 2 == 0]` se lit : « x au carré, pour x de 0 à 5, si x est pair ». Résultat : [0, 4, 16]. C’est la même chose qu’une boucle avec append, en une ligne. Au-delà d’un filtre et d’un calcul, la boucle redevient plus claire.

## Les tableaux de tableaux

Une grille est un tableau dont chaque élément est une ligne. On écrit d’abord la ligne, ensuite la colonne.

```py
g = [[1, 2, 3], [4, 5, 6]]
print(g[1][2])
print(len(g), len(g[0]))
---
6
2 3
```

`g[1][2]` : deuxième ligne, troisième colonne. En maths, le point (1 ; 2) donne d’abord l’abscisse ; ici, c’est l’inverse. Beaucoup d’images tournées de travers viennent de là.

## Le piège des deux noms

```py
a = [1, 2, 3]
b = a
b.append(4)
print(a)
---
[1, 2, 3, 4]
```

`b = a` ne copie rien. Les deux noms désignent **le même** tableau, comme deux étiquettes collées sur une seule boîte. Pour une vraie copie : `b = list(a)`.

Le même piège se cache dans `[[0] * 3] * 2` : les deux lignes sont une seule et même ligne. Préfère `[[0] * 3 for i in range(2)]`.

## Liste ou tableau ?

Le programme de NSI dit *tableau*, Python dit *list*. En première, on utilise ces listes comme des tableaux. En terminale, le mot *liste* désignera une autre structure, faite de maillons. Garde cette nuance en tête.

## Morpion sur papier

Dessine une grille de 3 × 3 et numérote les lignes et les colonnes à partir de 0. Joue une partie en annonçant tes coups sous la forme `g[ligne][colonne]`. Écris ensuite les trois conditions qui disent « la diagonale descendante est gagnée » : les cases ont le même indice deux fois, (0, 0), (1, 1), (2, 2). Et l’autre diagonale ? La somme des indices vaut toujours 2.
