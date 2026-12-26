## Découper pour mieux compter
Des événements A₁, A₂, …, Aₙ forment une **partition** de l’univers s’ils ne se chevauchent pas et le recouvrent entièrement. Des filières, des usines, des tranches d’âge.

> P(B) = P(A₁) × P_A₁(B) + P(A₂) × P_A₂(B) + …

On additionne **tous** les chemins qui mènent à B. Formule des probabilités totales : nouveauté de première.

::: Trois fournisseurs : 50 %, 30 %, 20 % ; pièces abîmées : 1 %, 2 %, 5 %
? Probabilité qu’une pièce soit abîmée ? Qu’elle vienne du troisième, sachant qu’elle est abîmée ?
0,5 × 0,01 + 0,3 × 0,02 + 0,2 × 0,05 = 0,005 + 0,006 + 0,010
P(abîmée) = 0,021
0,010 ÷ 0,021
= 2,1 %, puis environ 48 %
:::

Le plus petit fournisseur est responsable de presque la moitié des défauts. Une moyenne simple des trois taux (2,7 %) serait fausse : les poids comptent.

## Indépendance : une information inutile
A et B sont indépendants si savoir que A est réalisé ne change rien à la probabilité de B : P_A(B) = P(B). On utilise surtout la forme **P(A ∩ B) = P(A) × P(B)**.

::: Une carte dans un jeu de 32. R : « un roi », C : « un cœur »
? Indépendants ?
P(R) = {4//32} = {1//8}, P(C) = {1//4}
P(R ∩ C) = {1//32}
{1//8} × {1//4} = {1//32}
= Oui
:::

Ajoute un joker, qui n’est ni l’un ni l’autre : {4/33} × {8/33} ≠ {1/33}. L’indépendance est une affaire de nombres, pas d’intuition.

## Ne pas confondre avec incompatible
| | Incompatibles | Indépendants |
| idée | jamais ensemble | sans influence |
| P(A ∩ B) | 0 | P(A) × P(B) |
| pour | l’addition | la multiplication |

Deux événements incompatibles de probabilités non nulles ne sont **jamais** indépendants : si l’un se produit, l’autre devient impossible. Quelle information !

Autre résultat : si A et B sont indépendants, A et B̄ le sont aussi. Preuve : P(A ∩ B̄) = P(A) − P(A)P(B) = P(A)(1 − P(B)).

## Épreuves indépendantes
Lancer un dé puis une pièce, tirer avec remise : le résultat d’une épreuve n’influence pas les autres. On multiplie directement.

## Répéter une épreuve de Bernoulli
Une épreuve à deux issues, succès S (probabilité p) et échec E. En première, on la répète au plus **quatre** fois et on compte les chemins.

::: Un tireur réussit 7 fois sur 10. Il tire 3 fois
? Exactement 2 succès ?
Chemins : SSE, SES, ESS, soit 3 chemins
Chacun : 0,7 × 0,7 × 0,3 = 0,147
3 × 0,147
= 0,441
:::

- Au moins un succès : 1 − 0,3³ = 0,973. Pense au **contraire**.
- Aucun succès : 0,027.

Oublier le facteur 3 est l’erreur la plus fréquente.

## Avec ou sans remise
Sans remise, les tirages ne sont pas indépendants : la seconde branche dépend de la première. Si l’urne contient des milliers de boules, la différence devient négligeable, et l’on fait « comme si ».

## Aire sous une parabole au hasard
```py n
from random import random, seed
seed(2)
dessous = 0
for k in range(100000):
    x, y = random(), random()
    if y < x ** 2:
        dessous = dessous + 1
print(round(dessous / 100000, 2))
---
0.33
```

100 000 points indépendants dans un carré : la proportion sous y = x² approche {1/3}. Cette méthode de **Monte-Carlo** est au programme.

## Les anniversaires
Dans ta classe, deux élèves sont-ils nés le même jour ? Avec 35 élèves, la probabilité dépasse 80 % ! Calcule le contraire : {365/365} × {364/365} × {363/365} × … Fais-le en Python et trouve à partir de combien de personnes on dépasse une chance sur deux. Réponse : 23. Teste sur trois classes du lycée. Le hasard fabrique des coïncidences bien plus souvent que notre intuition ne l’admet.
