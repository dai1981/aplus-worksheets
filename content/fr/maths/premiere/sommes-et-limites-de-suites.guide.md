## Additionner sans tout écrire
Deux formules, deux **démonstrations** exigibles. Elles tiennent chacune en une idée.

## Première idée : lire à l’envers
!draw 330 170 ; p H+G 20,150 20,130 40,130 40,110 60,110 60,90 80,90 80,70 100,70 100,50 120,50 120,150 ; p Y+O 20,130 20,30 120,30 120,50 100,50 100,70 80,70 80,90 60,90 60,110 40,110 40,130 ; t 92 128 "S" 20 G ; t 50 62 "S" 20 O ; t 70 166 "5" 14 D ; t 134 96 "6" 14 D ; t 236 80 "2 S = 5 × 6" 17 D ; t 236 106 "S = 15" 17 G | Les colonnes vertes contiennent 1, 2, 3, 4 et 5 carreaux. L’escalier orange est le même, retourné : ensemble, un rectangle de 5 sur 6.

::: S = 1 + 2 + … + n
? Démontre la formule.
S = 1 + 2 + … + n
S = n + (n − 1) + … + 1
On additionne colonne par colonne : n colonnes valant n + 1
2S = n(n + 1)
= S = {n(n + 1)//2}
:::

1 + 2 + … + 100 = 100 × 101 ÷ 2 = 5 050.

## Seconde idée : multiplier par q
::: S = 1 + q + q² + … + qⁿ, avec q ≠ 1
? Démontre.
qS = q + q² + … + qⁿ + q^(n+1)
qS − S = q^(n+1) − 1 : tout le milieu disparaît
S(q − 1) = q^(n+1) − 1
= S = {q^(n+1) − 1//q − 1}
:::

L’exposant est n + 1, car il y a n + 1 termes. Pour q = 1, S = n + 1, tout simplement.

## Sommes de termes d’une suite
| Suite | Somme |
| arithmétique | nombre de termes × (premier + dernier) ÷ 2 |
| géométrique | premier × (1 − q^N) ÷ (1 − q), N termes |

::: 7 + 12 + 17 + … + 102
? Compte d’abord les termes.
102 = 7 + 5k, donc k = 19 : il y a 20 termes
20 × (7 + 102) ÷ 2
= 1 090
:::

Compter les termes est l’étape où se perdent les points.

## En situation
> Un marcheur fait 20 km le premier jour, puis 5 % de moins chaque jour. Distance totale en 10 jours ?

20 × (1 − 0,95¹⁰) ÷ 0,05 ≈ 160,5 km. Et s’il marchait éternellement ? 0,95ᴺ devient négligeable : le total approche 20 ÷ 0,05 = **400 km**, sans jamais l’atteindre. Une infinité de termes positifs peut avoir une somme finie.

## Limite : une approche intuitive
En première, on **conjecture** une limite, à partir d’un tableau ou d’un graphique ; la définition précise vient en terminale.

- u_n = n² : dépasse n’importe quel nombre, tend vers +∞.
- u_n = 3 + {1/n} : tend vers 3.
- u_n = 0,9ⁿ : tend vers 0.
- u_n = (−1)ⁿ : pas de limite.

Une suite croissante ne tend pas forcément vers l’infini : 1 − 0,5ⁿ est croissante et reste sous 1.

## Une somme avec Python
```py n
s = 0
for k in range(1, 11):
    s = s + k ** 2
print(s, 10 * 11 * 21 // 6)
---
385 385
```

La seconde valeur vient d’une formule : 1² + 2² + … + n² = {n(n + 1)(2n + 1)//6}. Vérifie-la pour n = 1, 2, 3.

## Réflexes sans calculatrice
1 + 2 + 4 + … + 2ⁿ = 2^(n+1) − 1. Donc la somme jusqu’à 512 vaut 1 023. Et 1 + 3 + 5 + … (n termes impairs) = n² : un joli carré.

## Remplir la bouteille
Verse la moitié d’une bouteille d’eau vide, puis la moitié de ce qui manque, puis encore la moitié… Trace le niveau au feutre à chaque étape. Après 5 versements, il manque {1/32}. Débordera-t-elle un jour ? Non : {1/2} + {1/4} + {1/8} + … vaut 1. Zénon, au Ve siècle avant notre ère, en faisait un paradoxe. Ta bouteille le résout sous tes yeux.
