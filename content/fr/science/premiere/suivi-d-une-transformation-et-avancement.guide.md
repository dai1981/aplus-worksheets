## Un tableau pour ne plus se perdre
Tu connais le réactif limitant depuis la seconde. En première, on te demande la composition **à tout instant**. L’outil : une seule inconnue, l’**avancement x**, en moles. Il compte combien de fois (en moles) la réaction « a tourné ».

## Construire le tableau
Prenons la combustion du propane : C₃H₈ + 5 O₂ → 3 CO₂ + 4 H₂O, avec 0,20 mol de propane et 0,80 mol de dioxygène.

| État | C₃H₈ | O₂ | CO₂ | H₂O |
| x = 0 | 0,20 | 0,80 | 0 | 0 |
| x | 0,20 − x | 0,80 − 5x | 3x | 4x |

- Réactifs : on **retire** (coefficient × x).
- Produits : on **ajoute**.
- Le coefficient multiplie x, jamais la quantité initiale.

::: Avancement maximal
? Quel est le réactif limitant ?
0,20 − x = 0 donne x = 0,20
0,80 − 5x = 0 donne x = 0,16
Le plus petit l’emporte.
= xmax = 0,16 mol, O₂ est limitant
:::

::: Bilan final
? Composition à l’état final, réaction totale ?
C₃H₈ : 0,20 − 0,16 = 0,04
CO₂ : 3 × 0,16 = 0,48
H₂O : 4 × 0,16 = 0,64
= 0,04 mol de propane, 0 de O₂, 0,48 mol de CO₂, 0,64 mol d’eau
:::

## Voir l’avancement
!fn 0 0.16 0 0.8 0.04 0.2 0.8-5*x 0.2-x 3*x | Quantités (mol) selon x (mol) : O₂ s’effondre et atteint zéro le premier, le propane descend doucement, CO₂ monte.

Sur ce graphique, les **pentes** sont les nombres stœchiométriques : −5, −1, +3.

## Mélange stœchiométrique
Tous les réactifs s’annulent pour la **même** valeur de x. Condition : n₀(A) ÷ a = n₀(B) ÷ b.

::: Régler un chalumeau
? Combien de moles de O₂ faut-il exactement pour 0,20 mol de propane ?
0,20 ÷ 1 = n ÷ 5
= 1,0 mol
:::

## Totale ou non totale ?
On mesure l’avancement **final** xf et on le compare à xmax.

| | Totale | Non totale |
| xf | = xmax | plus petit que xmax |
| à la fin | limitant épuisé | il reste **de tout** |
| flèche | → | ⇌ |

**Taux d’avancement** : τ = xf ÷ xmax.

::: Une estérification
? 1,0 mol d’acide et 1,0 mol d’alcool donnent 0,67 mol d’ester (coefficients tous égaux à 1). Totale ?
xmax = 1,0 et xf = 0,67
0,67 ÷ 1,0 = 0,67
= Non totale : τ = 67 %
:::

## Suivre sans arrêter
On suit la transformation par une grandeur liée à x : volume de gaz, absorbance d’un produit coloré, masse perdue. Exemple : un gaz formé en quantité x occupe V = x × Vm. Une simple éprouvette retournée te donne l’avancement !

## Le tableau en Python
Le programme officiel demande de déterminer la composition finale avec un langage de programmation.

```py
def etat_final(nA, nB, a, b):
    xmax = min(nA / a, nB / b)
    return xmax, nA - a * xmax, nB - b * xmax

x, resteA, resteB = etat_final(0.20, 0.80, 1, 5)
print("xmax =", round(x, 2))
print("reste A :", round(resteA, 2))
print("reste B :", round(resteB, 2))
---
xmax = 0.16
reste A : 0.04
reste B : 0.0
```

Toute la chimie tient dans `min`.

## Réflexes d’examen
- Vérifie qu’aucune quantité finale n’est **négative** : sinon, tu as choisi le mauvais xmax.
- Contrôle la masse totale avant et après.
- xmax n’est pas une quantité restante, ni un pourcentage.
- Un excès de réactif ne change **pas** xmax si le limitant reste le même.

## Défi culinaire
Invente l’équation d’une recette (2 œufs + 3 oranges → 1 gâteau). Ouvre ton frigo, dresse le tableau d’avancement avec tes quantités réelles, trouve xmax et les restes. Quel ingrédient acheter pour obtenir un mélange stœchiométrique ?
