## Trois façons de dire la même chose

« Double les nombres pairs de la liste. » Regarde trois styles, trois **paradigmes**.

```py
t = [3, 4, 7, 10]

res = []
for x in t:
    if x % 2 == 0:
        res.append(2 * x)
print(res)

pair = lambda x: x % 2 == 0
double = lambda x: 2 * x
print(list(map(double, filter(pair, t))))
---
[8, 20]
[8, 20]
```

- **Impératif** : une suite d’ordres qui modifient l’état.
- **Fonctionnel** : on compose des fonctions, sans rien modifier.
- **Objet** : on confie la tâche à un objet, par exemple `serie.doubler_pairs()`.

Python accepte les trois. Un bon programme choisit selon le besoin, parfois dans le même fichier.

## Une fonction dans la poche

En fonctionnel, une fonction est une valeur comme une autre : on peut la ranger dans une variable, la donner en paramètre. Tu l’as déjà fait avec `sorted(table, key=duree)`.

::: Composer
? f ajoute 3, g multiplie par 2. Que donnent g(f(5)) et f(g(5)) ?
g(f(5)) : 5 + 3 = 8, puis 8 × 2 = 16.
f(g(5)) : 5 × 2 = 10, puis 10 + 3 = 13.
= 16 et 13 : l’ordre de composition compte.
:::

Une fonction **pure** donne toujours le même résultat pour les mêmes entrées et ne touche à rien d’autre. Elle est très facile à tester.

## Découper en modules

Un projet sérieux n’est pas un fichier de mille lignes. Un **module** regroupe des fonctions sur un thème, une **API** décrit comment les appeler. Exemple : une bibliothèque de cartes promet une fonction, son nom, ses paramètres, son résultat ; l’intérieur peut changer d’une version à l’autre.

Dans une équipe, l’un écrit le module, l’autre l’utilise, sans attendre : ils se sont mis d’accord sur l’interface.

## Un programme est aussi une donnée

Ton navigateur est téléchargé comme un fichier. Un compilateur lit un programme et en produit un autre. L’interpréteur Python est un programme qui en exécute un. Un antivirus examine des programmes. Il n’y a pas de frontière entre les deux : tout est une suite de bits.

## La question à laquelle aucune machine ne répond

Peut-on écrire une fonction `arret(f, x)` qui dit, **toujours et correctement**, si le programme f s’arrête sur l’entrée x ? En 1936, Turing démontre que non. Voici l’idée.

```text
def paradoxe(f):
    si arret(f, f) :
        boucler indéfiniment
    sinon :
        s'arrêter
```

::: Que fait paradoxe(paradoxe) ?
? On suppose que arret existe. Examiner les deux cas.
Si arret répond « il s’arrête », alors paradoxe boucle : arret s’est trompé.
Si arret répond « il boucle », alors paradoxe s’arrête : trompé aussi.
= Contradiction dans tous les cas : arret ne peut pas exister.
:::

Ce n’est pas une question de puissance. Un ordinateur mille fois plus rapide n’y changerait rien.

## Indécidable ne veut pas dire « on ne sait jamais »

Pour **beaucoup** de programmes, on sait très bien répondre : une boucle for sur dix éléments s’arrête. Ce qui n’existe pas, c’est une méthode unique valable pour **tous**. Ne confonds pas non plus avec un problème *difficile*, que l’on sait résoudre mais en un temps énorme.

| Problème | Nature |
| trier un tableau | calculable, rapide |
| trouver le meilleur itinéraire entre 60 villes | calculable, très long à la main ou à la machine |
| décider l’arrêt de tout programme | non calculable |

## Mise au point : la chasse organisée

Le programme insiste sur une compétence modeste et précieuse : savoir corriger.

1. **Reproduire** la panne avec le plus petit exemple possible.
2. **Lire** le message : type, ligne, puis la suite des appels.
3. **Supposer** une cause, une seule.
4. **Vérifier** avec un affichage ou un assert.
5. **Ajouter un test** pour que l’erreur ne revienne pas.

Quelques suspects habituels : une comparaison de flottants, un indice qui dépasse d’une case, un tableau modifié pendant qu’on le parcourt, deux variables aux noms presque pareils.

## Le barbier et la phrase

Écris sur un papier : « La phrase écrite de l’autre côté est fausse. » De l’autre côté : « La phrase écrite de l’autre côté est vraie. » Laquelle croire ? Cherche ensuite l’histoire du barbier qui rase tous ceux qui ne se rasent pas eux-mêmes : se rase-t-il ? Ces casse-têtes ont le même ressort que la preuve de Turing : quelque chose qui parle **de soi** et se contredit. Raconte-le à table, et regarde qui trouve la faille en premier.
