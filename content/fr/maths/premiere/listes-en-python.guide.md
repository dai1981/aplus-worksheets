## La seule nouveauté informatique de l’année
Variables, conditions, boucles, fonctions : c’était la seconde. En première, le programme n’ajoute qu’une notion, la **liste**. Elle sert à garder les termes d’une suite, une série statistique, les résultats d’une simulation.

## Des cases numérotées depuis zéro
!cells 12 7 25 3 18 | L = [12, 7, 25, 3, 18]. Les indices sous les cases vont de 0 à 4.

```py n
L = [12, 7, 25, 3, 18]
print(L[0], L[2], len(L), L[len(L) - 1], L[-1])
---
12 25 5 18 18
```

L[5] provoque « IndexError: list index out of range ». Il y a 5 éléments, mais le dernier indice est 4 : la même subtilité que « de u₀ à u₄, cinq termes ».

## Trois façons de créer
| Méthode | Exemple |
| en extension | [1, 4, 9] |
| par ajouts | L = [], puis append |
| en compréhension | `[k*k for k in range(1, 4)]` |

```py n
A = []
for k in range(5):
    A.append(3 * k + 2)
B = [3 * k + 2 for k in range(5)]
C = [k for k in range(20) if k % 3 == 0]
print(A, A == B)
print(C)
---
[2, 5, 8, 11, 14] True
[0, 3, 6, 9, 12, 15, 18]
```

La compréhension se lit comme une définition d’ensemble : « les 3k + 2, pour k allant de 0 à 4 ».

## Parcourir : par valeur ou par indice
```py n
notes = [12, 8, 15]
for x in notes:
    print(x, end=" ")
print()
for i in range(len(notes)):
    notes[i] = notes[i] + 1
print(notes)
---
12 8 15 
[13, 9, 16]
```

Pour **lire**, la première forme suffit. Pour **modifier**, il faut l’indice.

## Modifier
`L.append(x)` ajoute à la fin. `L.pop()` retire le dernier. `L[2] = 0` remplace. `L + M` colle deux listes : [1, 2] + [3] donne [1, 2, 3], et non une addition terme à terme.

## Suites et listes
```py n
def fibonacci(n):
    L = [1, 1]
    for k in range(2, n):
        L.append(L[k - 1] + L[k - 2])
    return L

print(fibonacci(10))
---
[1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
```

La récurrence u_(n+2) = u_(n+1) + u_n se lit presque mot pour mot. La liste garde la mémoire que deux variables perdraient.

## Statistiques et probabilités
```py n
valeurs = [-3, -1, 7]
probas = [0.5, 0.3, 0.2]
E = sum([valeurs[i] * probas[i] for i in range(3)])
E2 = sum([valeurs[i] ** 2 * probas[i] for i in range(3)])
print(round(E, 2), round(E2 - E ** 2, 2))
---
-0.4 14.44
```

Espérance et variance en deux lignes, pour une loi de trois ou de trois cents valeurs.

## Les algorithmes à savoir écrire
- La somme et la moyenne d’une liste.
- Le maximum : on part de L[0], on compare chacun.
- Le nombre d’éléments qui vérifient une condition.
- La liste des coefficients directeurs de sécantes, quand h diminue.

## Quand ça ne marche pas
| Symptôme | Cause |
| la liste contient None | `L = L.append(x)` : append ne renvoie rien |
| il manque un terme | borne de range |
| IndexError | indice égal à len(L) |
| deux listes changent ensemble | `M = L` ne copie pas |

## La lettre la plus fréquente
Colle un long texte français dans une chaîne, compte les lettres dans une liste de 26 cases, affiche les fréquences. Le « e » domine presque toujours. Compare un article, une recette, un poème. Puis déchiffre un message secret où chaque lettre a été décalée : la plus fréquente est sans doute un e déguisé. Ce projet, suggéré par le programme officiel, a servi à casser de vrais codes. Et si le texte vient de *La Disparition* de Georges Perec ? Ton programme sera très surpris.
