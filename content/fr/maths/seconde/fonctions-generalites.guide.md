## Trois objets à ne pas confondre
- **f** : la fonction, le procédé.
- **f(x)** : un nombre, l’image de x.
- **C** : la courbe, l’ensemble des points (x ; f(x)).

« La fonction f(x) » est un abus que les correcteurs du bac relèvent.

## L’ensemble de définition
Quels nombres peut-on entrer dans la machine ? Deux interdits en seconde.

| Danger | Condition |
| dénominateur | différent de 0 |
| racine carrée | contenu positif ou nul |

::: f(x) = √(x − 4)
? Ensemble de définition ?
x − 4 ≥ 0, donc x ≥ 4
= [4 ; +∞[
:::

::: g(x) = {5//x² − 9}
? Ensemble de définition ?
x² − 9 = 0 pour x = 3 ou x = −3
= ℝ privé de −3 et 3
:::

Le contexte peut restreindre encore : l’aire d’un carré en fonction de son côté se définit sur ]0 ; +∞[.

## Appartenir à la courbe
M(x ; y) est sur C si et **seulement si** y = f(x).

::: f(x) = 2x² − x + 2, A(−2 ; 12), B(3 ; 18)
? Sont-ils sur la courbe ?
f(−2) = 8 + 2 + 2 = 12 : oui
f(3) = 18 − 3 + 2 = 17 : non
= A est sur C, B non
:::

Le dessin ne prouve rien : 17 et 18 se confondent sur un petit écran.

## Résoudre graphiquement
!fn -3 4 -4 6 1 2 x^2-x-2 ~x+1 .A,-1,0 .B,3,4 | Courbe de f et droite d’équation y = x + 1.

- f(x) = 4 : les abscisses des points de hauteur 4.
- f(x) < 0 : les abscisses des points **sous** l’axe, ici ]−1 ; 2[.
- f(x) = x + 1 : les abscisses des points communs, −1 et 3.
- f(x) ≤ x + 1 : là où la courbe est sous la droite, [−1 ; 3].

La réponse est toujours un ensemble d’**abscisses**. On précise « graphiquement », puis on démontre : x² − x − 2 = x + 1 équivaut à x² − 2x − 3 = 0, soit (x + 1)(x − 3) = 0.

## Fenêtre de calculatrice
Une courbe invisible n’est pas une courbe vide. Règle Xmin, Xmax, puis cherche dans le tableau de valeurs les y utiles. Pour f(x) = x² + 200, une fenêtre de −10 à 10 en hauteur n’affiche rien.

## Parité, pour aller plus loin
f est **paire** si f(−x) = f(x) : axe de symétrie vertical. **Impaire** si f(−x) = −f(x) : centre de symétrie à l’origine. Le programme 2026 de seconde ne l’exige plus ; on la retrouve en première avec cosinus et sinus. Les exercices de cette page restent un bon entraînement.

## Ce que dit un algorithme
```py n
def f(x):
    return x ** 2 - 3 * x

for x in range(-1, 5):
    print(x, f(x))
---
-1 4
0 0
1 -2
2 -2
3 0
4 4
```

Une fonction Python avec `return` se comporte comme une fonction mathématique : une entrée, une sortie. Attention, `print` à la place de `return` afficherait sans rien **renvoyer**.

## Enquête sur une courbe inconnue
Demande à un camarade de choisir en secret une fonction simple. Tu peux lui proposer cinq nombres ; il te donne les images. Peux-tu retrouver la formule ? Avec 0, tu obtiens la constante. Avec 1 et −1, tu vois une symétrie éventuelle. Deux fonctions différentes peuvent avoir les mêmes images sur cinq nombres : trouve un exemple. Voilà pourquoi un tableau de valeurs ne **définit** jamais une fonction.
