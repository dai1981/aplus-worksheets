## Vingt questions pour un million

« Pense à un nombre entre 1 et un million, je le trouve en vingt questions. » Ce n’est pas de la magie : à chaque question, on élimine **la moitié** de ce qui reste. C’est la dichotomie, du grec *couper en deux*.

## Condition non négociable

Le tableau doit être **trié**. Dans une bibliothèque où les livres sont en vrac, ouvrir celui du milieu n’apprend rien sur les autres.

```py
def recherche(t, v):
    g, d = 0, len(t) - 1
    while g <= d:
        m = (g + d) // 2
        if t[m] == v:
            return m
        elif t[m] < v:
            g = m + 1
        else:
            d = m - 1
    return -1

t = [2, 5, 8, 12, 19, 23]
print(recherche(t, 19))
---
4
```

## Dérouler sans se tromper

::: Une valeur absente
? On cherche 9 dans [2, 5, 8, 12, 19, 23]. Quelles cases regarde-t-on ?
g = 0, d = 5 : m = 2, on lit 8, trop petit, g passe à 3.
g = 3, d = 5 : m = 4, on lit 19, trop grand, d passe à 3.
g = 3, d = 3 : m = 3, on lit 12, trop grand, d passe à 2.
g dépasse d : la zone est vide.
= Trois lectures, puis −1.
:::

Une colonne pour g, une pour d, une pour m, une pour t[m] : c’est le tableau que le correcteur espère voir.

## Pourquoi m + 1, et pas m ?

Si l’on écrivait `g = m`, avec g = 3 et d = 4, m resterait à 3, et la boucle tournerait pour toujours. Le **variant** d − g doit diminuer **strictement** : c’est lui qui prouve que l’algorithme s’arrête.

## Le coût, en nombre de moitiés

| Taille | Au pire, séquentielle | Au pire, dichotomie |
| 100 | 100 | 7 |
| 1 000 | 1 000 | 10 |
| 1 000 000 | 1 000 000 | 20 |

Doubler la taille n’ajoute qu’**une** étape. On dit que le coût est logarithmique.

Mais trier coûte cher. Pour une seule recherche dans un tableau en désordre, le parcours simple gagne. Pour des milliers de recherches, trier une fois est rentable.

## Changer de famille : les gloutons

Un algorithme **glouton** prend à chaque étape ce qui paraît le mieux, et ne revient jamais en arrière. Rapide, facile à écrire… et pas toujours optimal.

::: Le sac à dos
? Capacité 10 kg. A : 6 kg, 60 €. B : 5 kg, 45 €. C : 5 kg, 45 €. Le glouton choisit d’abord le meilleur prix au kilo. Que rapporte-t-il ?
A vaut 10 € par kilo, B et C valent 9.
Il prend A. Il reste 4 kg : ni B ni C ne passent.
Glouton : 60 €. Or B et C ensemble pèsent 10 kg et valent 90 €.
= 60 €, alors que l’optimum est 90 €.
:::

## Quand le glouton a raison

Avec les pièces et billets en euros, rendre d’abord la plus grande valeur possible donne toujours le minimum de pièces. Avec un système imaginaire de pièces 1, 7 et 10, il échoue : pour 14, il rend 10 + 1 + 1 + 1 + 1, soit cinq pièces, alors que 7 + 7 suffit.

Pour montrer qu’un glouton n’est pas optimal, **un contre-exemple** suffit. Pour montrer qu’il l’est, il faut une démonstration.

## Le conflit des salles

Un gymnase, une journée, beaucoup de clubs. Pour accepter le plus de réservations possible, quelle règle : la plus courte, celle qui commence le plus tôt, ou celle qui **finit** le plus tôt ? La troisième est la bonne : elle laisse le plus de place à la suite. Cherche un contre-exemple aux deux autres.

## Annuaire et portefeuille

Prends un dictionnaire papier et cherche *kaléidoscope* en ouvrant toujours au milieu de ce qui reste. Compte les ouvertures, puis compare au nombre de pages. Ensuite, vide un porte-monnaie : combien de pièces au minimum pour 3,87 € ? Le glouton propose 2 €, 1 €, 50 c, 20 c, 10 c, 5 c, 2 c. Sept pièces. Quelqu’un fait-il mieux ?
