## Cent copies à classer

Un professeur doit classer cent copies par ordre alphabétique. Il en donne cinquante à une collègue, garde les autres, et chacun fait pareil. À la fin, réunir deux paquets **déjà classés** est un jeu d’enfant : on compare les deux premières copies, on prend la bonne, on recommence. C’est le tri fusion.

## Les trois verbes

!flow diviser en deux ; régner sur chaque moitié ; combiner | On résout les petits problèmes avec la même méthode.

Le cas de base arrive quand il n’y a plus qu’un élément : il est déjà trié.

## Fusionner, le cœur du métier

```py
def fusion(a, b):
    res = []
    i = j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            res.append(a[i])
            i = i + 1
        else:
            res.append(b[j])
            j = j + 1
    return res + a[i:] + b[j:]

def tri(t):
    if len(t) <= 1:
        return t
    m = len(t) // 2
    return fusion(tri(t[:m]), tri(t[m:]))

print(tri([7, 2, 9, 4, 1]))
---
[1, 2, 4, 7, 9]
```

La dernière ligne de `fusion` est souvent oubliée. Quand un paquet est vide, l’autre a encore des éléments : ils sont déjà triés, on les recopie tels quels.

::: Compter les comparaisons
? On fusionne [2, 7] et [1, 4, 9]. Combien de comparaisons ?
2 et 1 : on prend 1. 2 et 4 : on prend 2.
7 et 4 : on prend 4. 7 et 9 : on prend 7.
Le premier paquet est vide, on recopie 9.
= 4 comparaisons pour 5 éléments.
:::

Au plus, il en faut un de moins que le nombre total d’éléments.

## L’arbre des découpes

!tree 7_2_9_4(7_2(7,2),9_4(9,4)) | On découpe en descendant, on fusionne en remontant.

À **chaque étage**, on traite tous les éléments une fois : environ n opérations. Le nombre d’étages est le nombre de fois où l’on peut diviser n par 2, soit log₂(n). D’où le coût en n log₂(n).

::: Un million de noms
? Comparer n² et n log₂(n) pour n = 1 000 000.
log₂(1 000 000) vaut environ 20.
Tri fusion : 20 millions d’opérations.
Tri par insertion au pire : de l’ordre de mille milliards.
= Une fraction de seconde contre des heures.
:::

## La dichotomie, cousine économe

La recherche dichotomique divise aussi, mais ne garde **qu’une** moitié et n’a rien à combiner. Son coût est log₂(n). C’est un bon test de compréhension : combien de sous-problèmes résout-on, et combien coûte la recombinaison ?

| Algorithme | Sous-problèmes | Combiner |
| dichotomie | 1 moitié | rien |
| tri fusion | 2 moitiés | n opérations |

## Tourner une image d’un quart de tour

L’exemple cité par le programme est superbe : on coupe l’image en quatre carrés, on fait tourner chacun d’un quart de tour par la même méthode, puis on déplace les quatre carrés en rond. Le tout sans mémoire supplémentaire importante. L’image doit être carrée, avec un côté qui soit une puissance de 2, sinon les découpes tombent mal.

## Le prix à payer

Le tri fusion fabrique de nouveaux tableaux : il occupe de la mémoire en plus. En échange, son coût ne dépend presque pas de l’ordre de départ, et il est **stable** : avec `<=`, deux éléments égaux gardent leur ordre. Remplace `<=` par `<`, et la stabilité disparaît. Un seul caractère !

## Bien rédiger

1. Énonce ce que renvoie la fonction.
2. Traite le cas de base.
3. Admets que l’appel sur une moitié est correct.
4. Montre que la combinaison donne la bonne réponse.

C’est une démonstration par récurrence, sans le dire.

## Classer la discothèque à quatre

Prenez seize livres. Une personne seule les classe par insertion, une équipe de quatre applique le tri fusion : quatre paquets de quatre, deux fusions, puis une dernière. Chronométrez. L’équipe gagne aussi parce qu’elle travaille **en parallèle** : diviser pour régner convient très bien aux processeurs à plusieurs cœurs.
