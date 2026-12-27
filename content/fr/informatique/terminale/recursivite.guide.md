## Deux miroirs face à face

Dans un miroir, tu vois un miroir, qui contient un miroir… L’image rapetisse jusqu’à devenir invisible. Une fonction récursive fait pareil : elle se confie une version **plus petite** du même problème, jusqu’à un cas si simple qu’il n’y a plus rien à demander.

## Croire avant de vérifier

La méthode tient en deux phrases.

1. Que répondre quand le problème est minuscule ? C’est le **cas de base**.
2. Si un ami me donnait la réponse pour le problème un peu plus petit, que ferais-je ? C’est l’**appel récursif**.

```py
def somme(t):
    if t == []:
        return 0
    return t[0] + somme(t[1:])

print(somme([4, 9, 2]))
---
15
```

La somme d’un tableau, c’est le premier plus la somme du reste. Inutile de dérouler mentalement tous les étages : fais confiance à la fonction pour le reste, comme dans une démonstration par récurrence.

## La pile des appels

Chaque appel attend la réponse du suivant. Python empile les appels en attente, puis dépile en remontant.

```text
somme([4, 9, 2])
  4 + somme([9, 2])
      9 + somme([2])
          2 + somme([])
              0
```

Les additions se font **à la remontée** : 2, puis 11, puis 15.

::: Avant ou après ?
? def f(n) : si n > 0, afficher n puis appeler f(n − 1). Et si l’on inverse les deux instructions ?
Afficher d’abord : 3, 2, 1, on parle en descendant.
Appeler d’abord : rien ne s’affiche avant la fin de la descente.
En remontant : 1, 2, 3.
= Le même code, à l’envers, compte dans l’autre sens.
:::

## Oublier le fond

Sans cas de base, ou avec un cas de base que l’on n’atteint jamais, la pile déborde : `RecursionError`. Python autorise environ mille appels imbriqués. Méfie-toi du test `if n == 0` appelé avec −1 : on s’éloigne du fond au lieu de s’en approcher.

## Deux appels au lieu d’un

```py
def appels(n):
    if n <= 1:
        return 1
    a = appels(n - 1)
    b = appels(n - 2)
    return 1 + a + b

print(appels(10), appels(20))
---
177 21891
```

Cette fonction compte les appels nécessaires au calcul naïf du terme n de la suite de Fibonacci. De 10 à 20, on passe de 177 à près de 22 000. Le même sous-problème est recalculé des milliers de fois. La programmation dynamique, plus tard dans l’année, réglera cela.

## Les tours de Hanoï

Trois piquets, n disques, jamais un grand sur un petit. Pour déplacer n disques : déplace les n − 1 du dessus vers le piquet libre, déplace le grand, ramène les n − 1. C’est fini. La solution tient en trois lignes, alors que la version avec des boucles est redoutable.

::: Combien de mouvements ?
? Si h(n) = 2h(n − 1) + 1 et h(1) = 1, combien pour 5 disques ?
h(2) = 3 et h(3) = 7.
h(4) = 2 × 7 + 1 = 15.
h(5) = 2 × 15 + 1 = 31.
= 31 mouvements, soit 2⁵ − 1.
:::

## Récursif ou itératif ?

| Récursif | Itératif |
| suit la structure du problème | plus économe en mémoire |
| idéal pour les arbres | idéal pour un simple parcours |

Tout programme récursif peut s’écrire avec des boucles, au besoin avec une pile gérée à la main. Choisis la version que tu sais expliquer.

## La lettre dans la lettre

Rangez-vous à cinq. Le premier demande au deuxième : « Combien êtes-vous derrière moi ? » Chacun pose la même question au suivant. Le dernier répond « zéro ». Chaque personne ajoute alors 1 et répond à celle de devant. Personne n’a compté le groupe, et pourtant le premier connaît la réponse. Que se passe-t-il si vous formez un cercle ?
