## Deux joueurs de cartes

Le premier reçoit ses cartes une à une et glisse chacune à sa place dans sa main : **insertion**. Le second étale tout, cherche la plus petite, la pose, puis recommence : **sélection**. Les deux finissent triés, mais pas par le même chemin.

## Insertion : la partie gauche est toujours triée

```py
def tri_insertion(t):
    for i in range(1, len(t)):
        x = t[i]
        j = i
        while j > 0 and t[j - 1] > x:
            t[j] = t[j - 1]
            j = j - 1
        t[j] = x
        print(t)

tri_insertion([6, 3, 7, 1])
---
[3, 6, 7, 1]
[3, 6, 7, 1]
[1, 3, 6, 7]
```

On met x de côté, on **décale** les plus grands d’une case, puis on dépose x dans le trou. Le deuxième tour ne change rien : 7 était déjà bien placé.

L’ordre du while compte : `j > 0` d’abord. Sinon, on lirait t[−1], qui existe en Python et donnerait un tri faux sans aucun message.

## Sélection : la partie gauche est définitive

```py
def tri_selection(t):
    for i in range(len(t) - 1):
        k = i
        for j in range(i + 1, len(t)):
            if t[j] < t[k]:
                k = j
        t[i], t[k] = t[k], t[i]
        print(t)

tri_selection([6, 3, 7, 1])
---
[1, 3, 7, 6]
[1, 3, 7, 6]
[1, 3, 6, 7]
```

k est l’**indice** du plus petit, pas sa valeur. Confondre les deux est l’erreur la plus fréquente dans les copies.

## Reconnaître un tri à mi-parcours

::: Quel algorithme ?
? Départ : [8, 5, 9, 2, 4]. Après deux tours : [5, 8, 9, 2, 4]. Insertion ou sélection ?
Avec la sélection, les deux premières cases seraient 2 et 4.
Avec l’insertion, seuls les trois premiers éléments sont triés entre eux.
5, 8, 9 : c’est le cas, et 2, 4 n’ont pas bougé.
= Insertion.
:::

## Compter le travail

Pour la sélection, le nombre de comparaisons ne dépend que de n : (n − 1) + (n − 2) + … + 1, soit {n(n − 1)//2}.

::: Dix, puis vingt éléments
? Combien de comparaisons pour 10 éléments ? Pour 20 ?
10 × 9 ÷ 2 = 45.
20 × 19 ÷ 2 = 190.
= Deux fois plus d’éléments, environ quatre fois plus de comparaisons.
:::

C’est la signature d’un coût **quadratique**.

| Situation | Insertion | Sélection |
| déjà trié | n − 1 comparaisons | n(n − 1)/2 |
| trié à l’envers | n(n − 1)/2 | n(n − 1)/2 |

Sur un tableau presque trié, l’insertion est imbattable. La sélection, elle, ne se laisse jamais émouvoir.

## Prouver que c’est juste

- **Insertion** : après le tour i, les éléments de 0 à i sont triés entre eux.
- **Sélection** : après le tour i, les i + 1 plus petits sont à leur place finale.

Vérifie l’invariant avant la boucle, puis montre qu’un tour le conserve. À la fin, il dit exactement « le tableau est trié ».

## Et sorted, alors ?

Python trie avec un algorithme bien plus rapide sur les grands tableaux. On étudie les deux tris simples pour apprendre à raisonner sur un coût et sur une preuve. En terminale, le tri fusion montrera comment descendre très en dessous de n².

## Un tournoi de tris

Prends dix cartes mélangées et deux personnes. Chacune applique un algorithme, à la lettre, et compte à voix haute ses comparaisons. Recommencez avec des cartes déjà triées, puis triées à l’envers. Notez les six résultats dans un tableau : vous venez de réaliser l’étude expérimentale du meilleur et du pire des cas.
