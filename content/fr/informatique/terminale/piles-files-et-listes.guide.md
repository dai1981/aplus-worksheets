## Assiettes, caisse et wagons

- Les assiettes propres : on prend la dernière posée. **Pile**.
- La queue à la caisse : le premier arrivé part le premier. **File**.
- Un train : chaque wagon est accroché au suivant. **Liste chaînée**.

Tu utilises ces structures depuis des années : le bouton *Annuler* est une pile, les impressions en attente sont une file.

## Un type abstrait, c’est un contrat

On décrit les opérations avant de choisir comment les programmer.

| Pile | File |
| empiler(x) | enfiler(x) |
| dépiler() | défiler() |
| est_vide() | est_vide() |

Une même interface peut avoir plusieurs implémentations. C’est la grande idée du chapitre.

## La même suite, deux résultats

::: Entrées 4, 7, 9 puis deux sorties
? On ajoute 4, 7, 9, on retire deux fois. Que reste-t-il dans une pile ? Dans une file ?
Pile : 9 sort, puis 7. Il reste 4.
File : 4 sort, puis 7. Il reste 9.
= 4 dans la pile, 9 dans la file.
:::

## Construire une liste, maillon par maillon

```py
class Cellule:
    def __init__(self, valeur, suivante):
        self.valeur = valeur
        self.suivante = suivante

def longueur(c):
    n = 0
    while c is not None:
        n = n + 1
        c = c.suivante
    return n

fin = Cellule(5, None)
lst = Cellule(3, Cellule(8, fin))
print(longueur(lst), lst.suivante.valeur)
---
3 8
```

!net a=50,60,3 b=150,60,8 c=250,60,5 d=335,60,None a>b b>c c>d 370x120 | Chaque cellule connaît sa valeur et l’adresse de la suivante. None marque la fin.

`lst` ne contient pas la liste entière : elle désigne le premier maillon. Perds-le, et tout le train est perdu.

## Insérer sans rien déplacer

Dans un tableau, insérer au début oblige à décaler tous les éléments. Dans une liste chaînée, il suffit d’un maillon : `lst = Cellule(1, lst)`. En revanche, atteindre le centième élément demande de suivre cent liens.

| Opération | Tableau | Liste chaînée |
| lire le i-ème | immédiat | il faut avancer |
| ajouter en tête | tout décaler | immédiat |

::: L’ordre des deux affectations
? On veut insérer la cellule n après la cellule p. Quelles instructions, dans quel ordre ?
D’abord n.suivante = p.suivante : on attrape la suite.
Ensuite p.suivante = n : on raccroche.
Dans l’autre ordre, p.suivante vaut déjà n, et n pointerait vers lui-même.
= On accroche le nouveau wagon avant de décrocher l’ancien.
:::

## Une file avec deux piles

Exercice classique et très élégant. On enfile dans la pile A. Pour défiler, on dépile B ; si B est vide, on y renverse d’abord tout A. Renverser une pile inverse l’ordre : le plus ancien se retrouve au sommet. Déroule-le avec trois verres numérotés.

## Les parenthèses équilibrées

```py
def equilibre(texte):
    pile = []
    for c in texte:
        if c in "([":
            pile.append(c)
        elif c in ")]":
            if pile == []:
                return False
            o = pile.pop()
            if o + c not in ["()", "[]"]:
                return False
    return pile == []

print(equilibre("a[2*(b+1)]"))
print(equilibre("(a[1)]"))
---
True
False
```

Un simple compteur ne verrait pas l’erreur du second texte : il y a bien autant d’ouvrantes que de fermantes, mais mal emboîtées.

## Les erreurs qui reviennent

1. Dépiler une pile vide sans tester.
2. Écrire `while c.suivante is not None` et oublier le dernier maillon.
3. Croire que l’on peut lire le milieu d’une pile : seul le sommet est accessible.

## Trier avec deux piles d’assiettes

Prends six cartes numérotées en pile. Tu disposes d’une seconde pile et d’**une** carte en main. Règle : on ne touche que les sommets. Trie-les. L’astuce est de maintenir la seconde pile triée, en renvoyant des cartes sur la première si nécessaire. Quand tu y parviens à coup sûr, écris la suite d’opérations : tu as le programme.
