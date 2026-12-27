## Des blocs aux lignes

Tu connais déjà les idées : variable, test, boucle. Seule l’écriture change. Python s’écrit au clavier, et chaque signe compte. Au collège, les programmes restent en blocs ; Python est la langue du lycée. Cette page te sert de pont.

| Scratch | Python |
| mettre x à 5 | x = 5 |
| ajouter 2 à x | x = x + 2 |
| dire x | print(x) |
| demander… | input() |

## Un premier programme complet

```py
age = 14
if age < 15:
    print("Tarif réduit")
else:
    print("Plein tarif")
print("Bon film !")
---
Tarif réduit
Bon film !
```

La dernière ligne n’est pas décalée : elle s’exécute dans tous les cas.

## Le décalage remplace la bouche du bloc

En Scratch, le bloc « si » entoure visuellement ce qu’il contient. En Python, ce sont les **deux-points** et les **quatre espaces** qui jouent ce rôle.

```py
for i in range(3):
    print("pas", i)
print("arrivé")
---
pas 0
pas 1
pas 2
arrivé
```

Python commence à compter à 0 : range(3) donne 0, 1, 2. Trois tours, mais jamais la valeur 3.

## Un égal, deux égaux

- **x = 4** est un ordre : range 4 dans x.
- **x == 4** est une question : x vaut-il 4 ?

Dans x = x + 1, on calcule d’abord la droite, puis on range à gauche. En maths, cette égalité serait absurde ; ici, c’est « augmente x de 1 ».

## input donne du texte

```py
# input: 7
n = input("Ton nombre : ")
print(n * 3)
print(int(n) * 3)
---
777
21
```

La première réponse surprend : répéter le texte « 7 » trois fois donne 777. Avec **int**, le texte devient un nombre entier.

## Reste et quotient

::: 100 minutes, en heures
? Que calculent 100 // 60 et 100 % 60 ?
// donne le quotient de la division euclidienne : 1.
% donne le reste : 40.
= 100 minutes, c’est 1 h 40 min.
:::

Le reste est très pratique : n % 2 == 0 teste si n est pair.

## Dessiner avec la tortue

Python possède une cousine du stylo de Scratch.

```py norun
from turtle import *
for i in range(5):
    forward(80)
    left(72)
```

Tu reconnais le pentagone : cinq côtés, et 360 ÷ 5 = 72 degrés à chaque sommet.

## Lire un message d’erreur sans paniquer

| Message | Traduction |
| SyntaxError | il manque souvent les deux-points ou une parenthèse |
| IndentationError | les décalages ne sont pas alignés |
| NameError | ce nom n’existe pas, faute de frappe ? |
| TypeError | tu mélanges texte et nombre |

Lis la **dernière** ligne d’abord, puis le numéro de la ligne fautive. Parfois, l’erreur est juste au-dessus : une parenthèse oubliée se remarque seulement à la ligne suivante.

## Traduire à deux

Choisis un petit script Scratch que tu as aimé. Recopie-le à gauche d’une feuille. À droite, écris la version Python, ligne à ligne, sans ordinateur. Échange avec un camarade, qui joue l’interpréteur : il lit chaque signe et s’arrête à la première erreur. Quand il arrive au bout, tapez le programme pour de vrai.
