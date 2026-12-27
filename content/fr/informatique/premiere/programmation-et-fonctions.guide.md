## Écrire pour quelqu’un d’autre

Le lecteur le plus probable de ton programme, c’est toi, dans trois mois. Un bon nom, une phrase d’explication et deux tests t’épargneront une soirée.

## Le contrat d’une fonction

```py
def partage(total, n):
    """Renvoie la part et le reste.
    total : entier positif ou nul
    n : entier strictement positif"""
    assert n > 0, "n doit être positif"
    return total // n, total % n

print(partage(50, 8))
---
(6, 2)
```

- La **docstring**, entre triples guillemets, dit ce que fait la fonction, pas comment.
- La **précondition** est ce que l’appelant doit respecter.
- La **postcondition** est ce que la fonction promet en échange.

`assert` arrête le programme si la condition est fausse. Mieux vaut une panne claire tout de suite qu’un résultat faux plus tard.

## Tester, mais pas n’importe quoi

::: Choisir des cas
? On teste une fonction mediane(t) pour des tableaux triés. Quels cas prévoir ?
Un cas ordinaire de longueur impaire : [2, 5, 9] donne 5.
Un cas de longueur paire : [2, 4, 6, 8] donne 5.
Un cas minimal : [7] donne 7.
Un cas avec répétition : [3, 3, 3] donne 3.
= Quatre tests, et une précondition : t n’est pas vide.
:::

```py
def est_pair(n):
    return n % 2 == 0

assert est_pair(0)
assert est_pair(-4)
assert not est_pair(7)
print("tests réussis")
---
tests réussis
```

Note l’élégance de `return n % 2 == 0`. Inutile d’écrire « si vrai, renvoyer True, sinon renvoyer False ».

Des tests réussis montrent que la fonction marche **sur ces cas**. Ils ne prouvent pas qu’elle est toujours juste.

## Ce qui se passe à l’intérieur reste à l’intérieur

```py
x = 10

def f(x):
    x = x + 1
    return x

print(f(3), x)
---
4 10
```

Le x de la fonction est une variable **locale**, une autre boîte qui porte le même nom. Elle disparaît à la sortie. Mais attention : un tableau passé en paramètre est le même tableau, et `t.append(1)` le modifie pour tout le monde. On parle d’**effet de bord**. Mentionne-le dans la docstring, ou travaille sur une copie.

## return arrête tout

Une fonction peut contenir plusieurs return ; le premier atteint la termine. Le piège classique est un return trop décalé :

```py
def contient(t, v):
    for x in t:
        if x == v:
            return True
    return False

print(contient([4, 7, 1], 7))
---
True
```

Si `return False` était aligné avec le if, la fonction répondrait après avoir regardé **un seul** élément.

## Une boucle est-elle juste ?

L’**invariant** est une phrase vraie avant la boucle et après chaque tour.

::: Un maximum bien gardé
? Pour la recherche du maximum d’un tableau, quel est l’invariant ?
Avant la boucle : m vaut t[0], le plus grand du premier élément.
Après chaque tour : m est le plus grand des éléments déjà vus.
À la fin, tous les éléments sont vus.
= « m est le maximum de la partie déjà parcourue. »
:::

Le **variant** est une quantité entière positive qui diminue à chaque tour d’un while : il prouve que la boucle s’arrête.

## Modules et documentation

`from math import sqrt` apporte une fonction déjà testée par des milliers de personnes. Avant de l’utiliser, lis `help(sqrt)` : unité, type attendu, cas interdits. Savoir lire une documentation est une compétence du programme, autant que savoir coder.

## Le relecteur mystère

Écris une fonction de six lignes, sans nom parlant : appelle-la *truc*, avec des paramètres *a* et *b*. Donne-la à un camarade. Combien de temps lui faut-il pour comprendre ? Il te rend une version avec de vrais noms, une docstring et trois tests. Échangez les rôles. Vous ne nommerez plus jamais une variable *x2bis*.
