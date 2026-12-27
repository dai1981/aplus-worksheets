## Ne jamais refaire deux fois le même calcul

On te demande 1 + 1 + 1 + 1 + 1 + 1. Tu réponds six. On ajoute « + 1 ». Tu réponds sept immédiatement, sans tout recompter : tu as **retenu** le résultat précédent. La programmation dynamique n’est rien d’autre.

## Du gaspillage à la mémoire

Le calcul naïf de Fibonacci recalcule fib(3) à chaque branche. Il y a deux façons d’y remédier.

- **Descendante** (mémoïsation) : on garde la fonction récursive, et l’on note chaque résultat dans un dictionnaire.
- **Ascendante** : on remplit un tableau, du plus petit cas au plus grand.

```py
def fib(n, memo):
    if n in memo:
        return memo[n]
    if n < 2:
        return n
    a = fib(n - 1, memo)
    b = fib(n - 2, memo)
    memo[n] = a + b
    return memo[n]

print(fib(50, {}))
---
12586269025
```

Sans mémoire, ce même calcul demanderait des dizaines de milliards d’appels. Avec elle, moins de cent.

## Le rendu de monnaie, enfin juste

En première, le glouton se trompait parfois. Ici, on se demande : pour rendre s, quelle est la **dernière** pièce ? Il faut essayer chacune, et garder la meilleure.

r(s) = 1 + le plus petit des r(s − p), pour chaque pièce p qui ne dépasse pas s. Et r(0) = 0.

```py
def rendu(pieces, s):
    r = [0] * (s + 1)
    for x in range(1, s + 1):
        meilleur = x
        for p in pieces:
            if p <= x:
                essai = 1 + r[x - p]
                meilleur = min(meilleur, essai)
        r[x] = meilleur
    return r

print(rendu([1, 5, 8], 10))
---
[0, 1, 2, 3, 4, 1, 2, 3, 1, 2, 2]
```

::: Expliquer la dernière case
? Pourquoi 2 pièces pour 10, avec 1, 5 et 8 ?
Dernière pièce 1 : 1 + r(9) = 1 + 2 = 3.
Dernière pièce 5 : 1 + r(5) = 1 + 1 = 2.
Dernière pièce 8 : 1 + r(2) = 1 + 2 = 3.
= Le minimum est 2, avec 5 + 5. Le glouton aurait pris 8 + 1 + 1.
:::

## La plus longue sous-séquence commune

Deux mots, *CARTE* et *CASTOR*. On garde des lettres dans l’ordre, sans qu’elles soient forcément voisines : C, A, T conviennent, donc la longueur est 3. On remplit un tableau à deux dimensions, où chaque case répond pour deux **préfixes**. Même idée, une dimension de plus. Elle sert à comparer deux versions d’un texte ou deux brins d’ADN.

## Glouton, dynamique, diviser pour régner

| Méthode | Sous-problèmes |
| diviser pour régner | séparés, aucun partage |
| programmation dynamique | qui se **recoupent** |
| glouton | un seul choix, sans retour |

La bonne question à se poser : « est-ce que je risque de recalculer la même chose ? »

## Chercher un mot dans un texte

La recherche naïve pose le motif à chaque place et compare de gauche à droite. L’algorithme de **Boyer-Moore**, dans la version simplifiée de Horspool, compare depuis la **droite**, et regarde la lettre du texte sous la fin du motif pour sauter le plus loin possible.

- Lettre absente du motif : on saute de toute sa longueur.
- Lettre présente ailleurs : on aligne sa dernière occurrence.

::: Combien de places essaie-t-on ?
? Motif DOG, texte LE GRAND DOGUE. Le motif a 3 lettres. Que se passe-t-il au début ?
Sous la fin du motif se trouve l’espace, en troisième position.
L’espace n’est pas dans DOG : on saute de 3.
La méthode naïve n’aurait avancé que de 1.
= Plus le motif est long, plus les sauts peuvent être grands.
:::

Résultat étonnant : chercher un mot **long** est souvent plus rapide que chercher un mot court. Il faut d’abord préparer une petite table de décalages, qui ne dépend que du motif.

## Trois fautes classiques

1. Remplir le tableau dans le mauvais ordre : on lit une case encore vide.
2. Oublier la case 0, ou créer s cases au lieu de s + 1.
3. Utiliser un dictionnaire de mémoire, mais oublier d’y **écrire** le résultat.

## L’escalier de la maison

Tu montes un escalier par une ou deux marches à la fois. Combien de façons pour 1 marche ? 2 ? 3 ? 4 ? Écris les nombres sur des papiers posés sur les marches, en te servant toujours des deux papiers précédents : 1, 2, 3, 5, 8… Tu viens de remplir un tableau de programmation dynamique avec tes pieds. Et si l’on autorise aussi trois marches ?
