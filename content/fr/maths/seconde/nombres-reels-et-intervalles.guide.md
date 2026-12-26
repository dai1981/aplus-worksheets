## Des poupées russes
Chaque ensemble contient le précédent : ℕ (0, 1, 2…), ℤ (avec les négatifs), 𝔻 (les décimaux), ℚ (les fractions), ℝ (tous les points de la droite).

!draw 340 190 ; e 170 96 160 88 L B ; e 156 100 126 70 H G ; e 142 104 94 52 Y O ; e 128 108 64 36 #f7d9d9 R ; e 112 112 32 20 #ffffff D ; t 112 118 "ℕ" 17 D ; t 164 114 "ℤ" 17 R ; t 212 110 "𝔻" 17 O ; t 256 106 "ℚ" 17 G ; t 306 102 "ℝ" 17 B | Un nombre se place dans le plus petit ensemble qui le contient.

| Nombre | Plus petit ensemble |
| −{12/4} | ℤ, car il vaut −3 |
| {7/8} | 𝔻, car il vaut 0,875 |
| {2/7} | ℚ |
| √2, π | ℝ |

Simplifie **avant** de répondre : l’écriture ne décide de rien.

## Pourquoi {1/3} n’est pas décimal
::: Raisonnement par l’absurde
? Suppose que {1/3} est décimal.
Alors {1/3} = {a//10ⁿ}, avec a et n entiers
Donc 10ⁿ = 3a : 3 diviserait 10ⁿ
Or la somme des chiffres de 10ⁿ est 1, qui n’est pas un multiple de 3
= Contradiction : {1/3} n’est pas décimal
:::

## Pourquoi √2 n’est pas une fraction
Suppose √2 = {a/b}, irréductible. Alors a² = 2b², donc a² est pair, donc a est pair : a = 2k. On remplace : 4k² = 2b², b² = 2k², donc b est pair aussi. La fraction n’était pas irréductible. **Contradiction.** Cette preuve figure au programme ; elle utilise le chapitre d’arithmétique.

## Les intervalles : des morceaux de droite sans trou
!ineq -5 6 >= -2 | [−2 ; +∞[ : −2 est compris.

| Inégalité | Intervalle | Crochet |
| −2 < x ≤ 5 | ]−2 ; 5] | tourné vers l’extérieur si exclu |
| x ≥ 3 | [3 ; +∞[ | l’infini est toujours exclu |
| x < 0 | ]−∞ ; 0[ | ouvert |

L’intervalle [2 ; 5] contient 2,000 1 et π, pas seulement 2, 3, 4 et 5. La notation &#123;2 ; 5&#125;, avec des accolades, désigne deux nombres.

## Intersection et réunion
::: [2 ; 6[ et ]4 ; 9]
? Donne ∩ et ∪.
Dans les deux à la fois : de 4 exclu à 6 exclu
Dans l’un au moins : de 2 à 9
= ∩ : ]4 ; 6[ et ∪ : [2 ; 9]
:::

Dessine les deux intervalles l’un au-dessus de l’autre, de deux couleurs. Là où les deux couleurs se superposent : l’intersection. Si rien ne se superpose, l’intersection est vide, ∅.

## Encadrer un réel
On écrit 1,414 < √2 < 1,415 : un encadrement d’amplitude 0,001, ou 10^−3. Ce sont deux décimaux qui « coincent » le nombre. En voici une version automatique, par **balayage** :

```py n
x = 1
while x * x < 2:
    x = x + 0.001
print(round(x - 0.001, 3), round(x, 3))
---
1.414 1.415
```

## Erreurs qui coûtent cher
- Écrire 5 < x < 2 : aucun nombre ne convient. L’ordre des bornes compte.
- Confondre « x ∈ [1 ; 4] » et « x ⊂ [1 ; 4] » : un nombre **appartient**, un ensemble **est inclus**.
- Répondre 1,33 pour {4/3}.

## Une fraction cachée
Tout nombre dont l’écriture finit par se répéter est une fraction. Pose x = 0,272727… Alors 100x = 27,2727…, donc 99x = 27 et x = {27/99} = {3/11}. Essaie avec 0,999… : tu obtiendras 1, exactement. Discute-en à table : rares sont ceux qui l’acceptent du premier coup, et l’argument tient pourtant en une ligne.
