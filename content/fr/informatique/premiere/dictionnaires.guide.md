## Un vrai dictionnaire, pas une liste de mots

Dans le Robert, tu ne lis pas depuis la page 1 : tu vas directement au mot. Un dictionnaire Python fonctionne ainsi. La **clé** est le mot, la **valeur** est la définition. Aucune place numéro 0, aucune place numéro 1.

```py
stock = {"stylo": 40, "gomme": 12}
stock["cahier"] = 25
stock["gomme"] = stock["gomme"] - 2
print(stock["gomme"], len(stock))
---
10 3
```

La même écriture **crée** une clé absente et **remplace** la valeur d’une clé présente.

## Tableau, p-uplet ou dictionnaire ?

- L’ordre compte et la taille varie : **tableau**.
- Un petit groupe figé : **p-uplet**.
- Chaque valeur porte un nom : **dictionnaire**.

Un élève décrit par `e[3]` est illisible six mois plus tard ; `e["classe"]` ne l’est pas.

## Trois parcours

| Écriture | La variable reçoit |
| for c in d | une clé |
| for v in d.values() | une valeur |
| for c, v in d.items() | les deux |

Oublier `.items()` provoque un message étrange du type « too many values to unpack » : Python essaie de couper la clé en deux.

## Le compteur, exercice roi

```py
def occurrences(texte):
    d = {}
    for lettre in texte:
        if lettre in d:
            d[lettre] = d[lettre] + 1
        else:
            d[lettre] = 1
    return d

print(occurrences("ananas"))
---
{'a': 3, 'n': 2, 's': 1}
```

Sans le test, `d["a"] + 1` échouerait au premier « a », avec une KeyError : on ne peut pas ajouter 1 à une valeur qui n’existe pas encore.

::: Suivre les premiers tours
? Que contient d après les lettres a, n, a ?
Après « a » : la clé n’existe pas, on l’initialise à 1.
Après « n » : même chose pour n.
Après le second « a » : la clé existe, on passe à 2.
= a est associé à 2, et n à 1.
:::

## Chercher par valeur : le chemin lent

Trouver la valeur d’une clé est rapide, même avec un million d’entrées. L’inverse ne l’est pas : pour savoir **qui** a 17, il faut parcourir.

::: La clé du maximum
? scores = {"Ali": 31, "Rose": 45, "Tom": 28}. Comment trouver le nom du vainqueur ?
On garde une meilleure clé, d’abord None.
Ali devient la meilleure, puis Rose, car 45 dépasse 31.
Tom ne change rien.
= On renvoie "Rose", la clé, et non 45.
:::

## Ce qui peut servir de clé

Une clé doit être non modifiable : entier, chaîne, p-uplet. Un tableau est refusé. Cela permet de belles choses : dans un jeu, `{(2, 5): "trésor"}` associe un contenu à une case, sans créer toute la grille vide.

Une clé est **unique**. Deux élèves nommées Emma ? La seconde écrase la première. Choisis plutôt un identifiant, comme un numéro.

## Les photos aussi

Les métadonnées EXIF d’une image sont un excellent exemple du programme : `{"Model": "...", "DateTime": "...", "ISO": 200}`. On ne sait pas d’avance quelles clés seront présentes, donc on teste avec `in` avant de lire.

## Le dictionnaire de la famille

Choisis un vocabulaire que seule ta famille utilise, ou dix mots de ta région : *chocolatine*, *wassingue*, *dégun*. Écris le dictionnaire mot → sens. Puis demande : peut-on faire l’inverse, sens → mot ? Oui, si deux mots n’ont pas le même sens. Sinon, il faudra associer à chaque sens une **liste** de mots. Tu viens de découvrir les valeurs composées.
