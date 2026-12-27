## Un diamant est-il éternel ?
Le diamant devrait se transformer en graphite : la thermodynamique est formelle. Il ne le fait pas… parce que c’est **infiniment lent**. La cinétique répond à une autre question que l’équilibre. Pas *où va-t-on ?* mais *à quelle vitesse ?*

## Lente ou rapide
« Rapide » veut dire : terminée avant qu’on ait pu mesurer. La précipitation du chlorure d’argent est rapide. L’eau oxygénée met des mois à se décomposer dans son flacon.

Trois leviers :

| Facteur | Effet microscopique |
| température | chocs plus fréquents **et** plus efficaces |
| concentration | chocs plus fréquents |
| catalyseur | un autre chemin, avec des étapes plus faciles |

Pour arrêter : la **trempe** (eau glacée, dilution). Tu la pratiques en mettant un plat au congélateur.

## Vitesse volumique et tangente
Vitesse d’apparition d’un produit : **v = d[P] ÷ dt**. Vitesse de disparition d’un réactif : **v = −d[R] ÷ dt**. C’est la **pente de la tangente** (au signe près).

!fn 0 40 0 10 5 2 10*exp(-0.0693*x) 10-0.693*x@0:14.4 .H,10,5 | [R] (mmol/L) selon t (min), avec la tangente à l’origine. Au point H, la moitié a disparu : t½ = 10 min.

::: Vitesse initiale
? La tangente à l’origine passe par (0 ; 10) et (14,4 ; 0). Quelle vitesse initiale ?
10 ÷ 14,4 ≈ 0,69
= 0,69 mmol/L par min
:::

La vitesse diminue au cours du temps, car les réactifs se raréfient.

## L’ordre 1
Si v = k × [R], alors [R] = [R]₀ × e^(−kt), et **t½ = ln 2 ÷ k**, **indépendant** de [R]₀.

Comment le prouver à partir de mesures ? Trois tests équivalents :
1. t½ est le même à 10, à 5 ou à 2 mmol/L.
2. ln[R] selon t est une **droite** de pente −k.
3. v selon [R] est une **droite** passant par l’origine.

::: Un médicament dans le sang
? À 8 h, 6,0 mg/L. À 14 h, 1,5 mg/L. Ordre 1. Demi-vie ? À quelle heure passera-t-on sous 0,40 mg/L ?
6,0 → 3,0 → 1,5 : deux demi-vies en 6 h, donc 3 h chacune.
Il faut 6,0 × e^(−kt) = 0,40, soit kt = ln 15 ≈ 2,71
k = 0,693 ÷ 3 = 0,231 et t = 2,71 ÷ 0,231 ≈ 11,7
= Vers 19 h 40
:::

## Vérifier avec Python
```py
from math import log

t = [0, 5, 10, 15, 20]
c = [8.0, 5.7, 4.0, 2.8, 2.0]
for i in range(1, 5):
    k = log(c[0] / c[i]) / t[i]
    print(t[i], "min : k =", round(k, 3))
---
5 min : k = 0.068
10 min : k = 0.069
15 min : k = 0.07
20 min : k = 0.069
```

k reste constant aux incertitudes près : l’ordre 1 est validé.

## Mécanisme réactionnel
Une équation est un **bilan**. Le **mécanisme** décrit les actes élémentaires réels.

- **Intermédiaire réactionnel** : formé puis consommé.
- **Catalyseur** : consommé puis **régénéré**.
- Une **flèche courbe** part d’un site riche en électrons (doublet) vers un site pauvre (δ⁺).

::: Qui est qui ?
? (1) H₂O₂ + I⁻ → H₂O + IO⁻ ; (2) IO⁻ + H₂O₂ → H₂O + O₂ + I⁻. Bilan, catalyseur, intermédiaire ?
Somme : 2 H₂O₂ → 2 H₂O + O₂
I⁻ entre puis ressort : catalyseur. IO⁻ apparaît puis disparaît.
= Catalyseur : I⁻ ; intermédiaire : IO⁻
:::

## À l’oral, attention
- « Le catalyseur augmente la quantité de produit. » Non : il fait gagner du **temps**.
- « t½, c’est la moitié du temps total. » Non : la transformation n’a pas de fin nette.
- Une vitesse a une **unité** : mol par litre et par seconde (ou min).

## Comprimé contre poudre
Deux verres d’eau à la même température. Un comprimé effervescent entier, un autre écrasé. Puis deux verres, l’un froid, l’autre chaud. Chronomètre. Quel facteur as-tu étudié dans chaque cas ? Lequel n’est **pas** dans le tableau du début ?
