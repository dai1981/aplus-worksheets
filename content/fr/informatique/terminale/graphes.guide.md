## Au-delà de l’arbre

Un arbre interdit les raccourcis et les boucles. Le métro de Lyon, lui, en est plein. Quand les relations sont libres, on parle de **graphe**. En première, tu l’as observé ; en terminale, tu le programmes.

## Dessiner n’est pas stocker

!net A=50,40 B=170,40 C=290,40 D=110,150 E=230,150 A-B B-C A-D B-D B-E C-E 340x190 | Cinq sommets, six arêtes. Le graphe sert d’exemple jusqu’à la fin.

Deux représentations sont au programme.

| | Matrice d’adjacence | Listes de successeurs |
| On note | 1 ou 0 pour chaque paire | les voisins de chacun |
| « A et C voisins ? » | immédiat | parcourir une liste |
| Mémoire | n × n cases | selon les arêtes |

Pour un réseau social d’un million de personnes, la matrice aurait mille milliards de cases, presque toutes à zéro.

::: Lire une matrice
? La ligne de B est 1 0 1 1 1. Que sait-on ? Que devient la matrice si le graphe est orienté ?
Dans l’ordre A, B, C, D, E : B touche A, C, D et E, et pas lui-même.
Le degré est la somme de la ligne : 4.
Sans orientation, la matrice est symétrique ; avec des flèches, elle ne l’est plus en général.
= B est de degré 4.
:::

## Largeur d’abord : une goutte dans l’eau

```py
g = {"A": ["B", "D"],
     "B": ["A", "C", "D", "E"],
     "C": ["B", "E"], "D": ["A", "B"],
     "E": ["B", "C"]}

def largeur(g, s):
    vus = [s]
    file = [s]
    while file != []:
        x = file.pop(0)
        for y in g[x]:
            if y not in vus:
                vus.append(y)
                file.append(y)
    return vus

print(largeur(g, "A"))
---
['A', 'B', 'D', 'C', 'E']
```

On visite d’abord ce qui est à distance 1, puis 2, etc. Voilà pourquoi ce parcours donne le chemin avec le **moins d’arêtes**.

On marque un sommet au moment où il **entre** dans la file. Si l’on attendait sa sortie, il pourrait y entrer plusieurs fois.

## Profondeur d’abord : le labyrinthe

```py
g = {"A": ["B", "D"],
     "B": ["A", "C", "D", "E"],
     "C": ["B", "E"], "D": ["A", "B"],
     "E": ["B", "C"]}

def profondeur(g, s, vus):
    vus.append(s)
    for y in g[s]:
        if y not in vus:
            profondeur(g, y, vus)
    return vus

print(profondeur(g, "A", []))
---
['A', 'B', 'C', 'E', 'D']
```

On s’enfonce tant que c’est possible, puis on revient sur ses pas. La récursivité utilise la pile d’appels : c’est elle, la fameuse pile du parcours en profondeur.

## Retrouver le chemin

Savoir que E est accessible ne dit pas **par où** passer. On garde pour chaque sommet son **prédécesseur**, puis on remonte depuis l’arrivée.

::: Remonter le fil
? Le parcours en largeur depuis A donne : prédécesseur de E = B, prédécesseur de B = A. Quel chemin ?
On part de E et l’on remonte : E, B, A.
On inverse.
= A, B, E : deux arêtes, et aucun chemin n’est plus court.
:::

## Y a-t-il un cycle ?

En profondeur, si l’on tombe sur un sommet déjà vu qui n’est **pas** celui d’où l’on vient, il y a un cycle. Le détail en italique dans les corrigés, c’est ce « pas celui d’où l’on vient » : sinon, chaque arête d’un graphe non orienté passerait pour un cycle.

Application : un tableur qui refuse que A1 dépende de B1 et B1 de A1.

## Pièges de copie

- Oublier de marquer les sommets : la boucle ne finit pas.
- Confondre « le plus court en arêtes » et « le plus court en kilomètres ». Pour des poids, il faut Dijkstra.
- Annoncer un seul ordre de visite sans préciser dans quel ordre on prend les voisins.

## Le labyrinthe du dimanche

Dessine un labyrinthe sur du papier quadrillé. Pose un point à chaque carrefour et à chaque impasse, relie-les : voilà le graphe. Résous-le en profondeur avec un crayon, puis en largeur avec des jetons de couleurs, un étage à la fois. Lequel trouve la sortie le plus vite ? Lequel garantit le trajet le plus court ? Les deux réponses diffèrent souvent.
