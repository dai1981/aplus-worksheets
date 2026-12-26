## Le langage du lycée
Python sert dans toutes les matières scientifiques. Le programme de seconde tient en cinq mots : **variable, condition, boucle for, boucle while, fonction**. Tout le reste est du vocabulaire.

## Variables et types
```py n
n = 7
prix = 2.5
nom = "Ada"
majeur = False
print(type(n).__name__, type(prix).__name__, type(nom).__name__, type(majeur).__name__)
---
int float str bool
```

`=` n’est pas une égalité mathématique : `x = x + 1` calcule à droite, puis range à gauche. Le point est le séparateur décimal.

## Suivre un programme : le tableau d’état
```py n
a = 3
b = 5
a = a + b
b = a - b
a = a - b
print(a, b)
---
5 3
```

| Ligne | a | b |
| départ | 3 | 5 |
| a = a + b | 8 | 5 |
| b = a − b | 8 | 3 |
| a = a − b | 5 | 3 |

Les valeurs sont échangées ! Faire ce tableau à la main est la meilleure méthode pour comprendre **et** pour trouver une erreur.

## Conditions
```py n
def signe(x):
    if x > 0:
        return "positif"
    elif x < 0:
        return "négatif"
    else:
        return "nul"

print(signe(-4), signe(0))
---
négatif nul
```

`==` compare, `=` affecte. `!=` veut dire « différent ». Les blocs sont délimités par les **deux-points** et le décalage de quatre espaces.

## Boucle for : on sait combien
```py n
s = 0
for k in range(1, 11):
    s = s + k
print(s)
---
55
```

`range(1, 11)` va de 1 à **10**. `range(5)` donne 0, 1, 2, 3, 4 : cinq valeurs.

## Boucle while : on attend un événement
```py n
epaisseur = 0.1
plis = 0
while epaisseur < 324000:
    epaisseur = epaisseur * 2
    plis = plis + 1
print(plis)
---
22
```

Une feuille de 0,1 mm pliée 22 fois dépasserait la tour Eiffel (324 000 mm). Si la condition ne devient jamais fausse, le programme tourne sans fin : vérifie que quelque chose **change** dans la boucle.

## Fonctions : return ou print ?
`return` renvoie une valeur réutilisable ; `print` ne fait qu’afficher. Écris `return` dans tes fonctions, et `print` seulement pour regarder.

## Hasard et simulation
```py n
from random import randint, seed
seed(1)
six = 0
for i in range(6000):
    if randint(1, 6) == 6:
        six = six + 1
print(900 < six < 1100)
---
True
```

## Lire un message d’erreur
| Message | Cause probable |
| SyntaxError | deux-points ou parenthèse oubliés |
| IndentationError | décalage irrégulier |
| NameError | variable mal écrite ou non définie |
| TypeError | texte et nombre mélangés |

La dernière ligne du message donne la nature, et le numéro indique où regarder.

## Le juste prix
Écris le jeu : l’ordinateur choisit un nombre entre 1 et 1 000, tu proposes, il répond « plus » ou « moins ». Inverse ensuite les rôles : tu choisis, l’ordinateur devine en coupant l’intervalle en deux. En combien d’essais au maximum gagne-t-il ? Dix, car 2¹⁰ = 1 024. C’est la **dichotomie**, la même méthode que pour approcher √2. Fais jouer ta famille contre ton programme : il ne perdra presque jamais.
