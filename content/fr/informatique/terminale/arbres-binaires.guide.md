## Un arbre qui pousse vers le bas

En informatique, la **racine** est en haut et les **feuilles** en bas. Dans un arbre binaire, chaque nœud a au plus deux enfants, et l’on distingue toujours la gauche de la droite. Un arbre avec un seul enfant à gauche n’est **pas** le même que celui avec un seul enfant à droite.

!tree M(D(B,F),T(R,X)) | Sept nœuds, quatre feuilles, trois niveaux.

## Taille et hauteur

La **taille** est le nombre de nœuds. Pour la **hauteur**, deux conventions coexistent : compter les nœuds de la plus longue branche, ou compter ses liens. Cette page prend la première : un arbre réduit à sa racine a une hauteur de 1. Au bac, l’énoncé précise la sienne ; lis-la avant de répondre.

::: Entre le bâton et le buisson
? Avec 15 nœuds, quelles sont la plus petite et la plus grande hauteur possibles ?
Arbre parfaitement rempli : 1 + 2 + 4 + 8 = 15 nœuds sur 4 niveaux.
Arbre en forme de fil : un nœud par niveau.
= De 4 à 15.
:::

## L’arbre en Python

```py
class Noeud:
    def __init__(self, v, g=None, d=None):
        self.v = v
        self.g = g
        self.d = d

def taille(a):
    if a is None:
        return 0
    return 1 + taille(a.g) + taille(a.d)

def hauteur(a):
    if a is None:
        return 0
    hg = hauteur(a.g)
    hd = hauteur(a.d)
    return 1 + max(hg, hd)

b = Noeud(4, None, Noeud(6))
a = Noeud(9, b, Noeud(12))
print(taille(a), hauteur(a))
---
4 3
```

Les deux fonctions ont la même forme : l’arbre vide, puis « moi, plus mes deux sous-arbres ». Presque tous les exercices suivent ce patron.

## Trois parcours, un même chemin

On fait le tour de l’arbre en le longeant par la gauche. Seul change le moment où l’on **note** le nœud.

| Parcours | Quand noter | Sur l’arbre M |
| préfixe | en arrivant | M D B F T R X |
| infixe | entre les deux enfants | B D F M R T X |
| suffixe | en repartant | B F D R X T M |

Le quatrième, le parcours en **largeur**, lit étage par étage : M, D, T, B, F, R, X. Il utilise une file.

## L’arbre binaire de recherche

Règle : à gauche, tout ce qui est plus petit ; à droite, tout ce qui est plus grand. Et cela vaut pour **tout** le sous-arbre, pas seulement pour l’enfant.

::: Un imposteur
? Racine 20, enfant gauche 10, qui a pour enfant droit 25. Est-ce un ABR ?
25 est plus grand que 10 : localement, tout va bien.
Mais 25 est dans le sous-arbre gauche de 20.
= Non. Le parcours infixe donne 10, 25, 20 : il n’est pas croissant.
:::

Le parcours infixe est donc le meilleur test : ABR si, et seulement si, il est croissant.

## Insérer, chercher

Pour insérer 5 dans l’arbre 9, 4, 12, 6 : plus petit que 9, à gauche ; plus grand que 4, à droite ; plus petit que 6, à gauche. La place est libre, on l’accroche. Un nouveau nœud arrive toujours comme **feuille**.

La recherche suit la même route, et élimine un sous-arbre à chaque pas. Dans un arbre équilibré d’un million de nœuds, vingt comparaisons suffisent.

## L’ordre d’arrivée compte

!tree 4(2(1,3),6(5,7)) | Insertion dans l’ordre 4, 2, 6, 1, 3, 5, 7 : hauteur 3.

Avec les mêmes valeurs insérées dans l’ordre 1, 2, 3, 4, 5, 6, 7, tout part à droite : hauteur 7, et la recherche redevient aussi lente que dans une liste.

## Où sont les arbres dans la vraie vie ?

Les dossiers de ton disque, les balises d’une page HTML, une expression comme (3 + 4) × 5, un tournoi à élimination directe. Pour l’expression, le parcours suffixe donne 3 4 + 5 × : c’est l’ordre dans lequel une machine peut calculer avec une pile.

## Un arbre de cartes à jouer

Tire dix cartes et insère-les une à une sur la table selon la règle de l’ABR. Fais le parcours infixe avec le doigt : les cartes défilent dans l’ordre. Mélange et recommence : la forme change, l’ordre infixe jamais. Cherche ensuite un ordre de tirage qui donne la plus petite hauteur. Avec dix cartes, peut-on descendre à 4 niveaux ?
