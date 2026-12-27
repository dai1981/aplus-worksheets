## Ötzi, 5 300 ans
En 1991, deux randonneurs découvrent un corps dans un glacier des Alpes. Accident récent ? L’analyse du carbone 14 répond : l’homme vivait avant la construction des pyramides. Son horloge s’était mise en marche le jour de sa mort.

## Noyaux instables
!draw 360 200 ; > 30,180 344,180 K ; > 30,180 30,12 K ; t 306 196 "protons Z" 12 K ; t 74 14 "neutrons N" 12 K ; - 30,180 180,30 S 2 ; c K 9 "M34 176C90 120 130 82 176 26" ; c K 9 "M176 26C200 0 200 4 204 2" ; t 232 60 "vallée de stabilité" 13 K ; o 84 88 6 B ; t 84 70 "β⁻" 15 B ; o 146 98 6 R ; t 166 112 "β⁺" 15 R ; o 206 22 6 O ; t 232 24 "α" 16 O | Trop de neutrons : β⁻. Trop de protons : β⁺. Trop lourd : α.

| Type | Particule | Effet |
| α | ⁴He | A − 4, Z − 2 |
| β⁻ | électron | Z + 1 |
| β⁺ | positon | Z − 1 |
| γ | photon | désexcitation, ni A ni Z ne changent |

Conservation du **nombre de nucléons** et de la **charge** : ta seule arme pour écrire l’équation.

::: Écrire deux équations
? Le radon 222 (Z = 86) est α. L’iode 131 (Z = 53) est β⁻. Noyaux fils ?
222 − 4 = 218 et 86 − 2 = 84 : polonium 218
131 et 53 + 1 = 54 : xénon 131
= Polonium 218 ; xénon 131
:::

## Du hasard à la loi
On ne sait pas **quand** un noyau donné se désintégrera. Mais pour des milliards, la moyenne est très précise : dN ÷ dt = −λ N, d’où **N = N₀ × e^(−λt)**.

- λ : **constante radioactive**, probabilité par unité de temps.
- **t½ = ln 2 ÷ λ**.
- **Activité** A = λ × N, en **becquerels** (désintégrations par seconde).

```py
import random
random.seed(3)

N = 10000
for minute in range(1, 6):
    restants = 0
    for k in range(N):
        if random.random() > 0.5:
            restants = restants + 1
    N = restants
    ecart = N / (10000 / 2**minute)
    print(minute, 0.9 < ecart < 1.1)
---
1 True
2 True
3 True
4 True
5 True
```

Chaque noyau « joue à pile ou face » toutes les minutes. À chaque tour, il en reste la moitié à 10 % près : voilà t½ = 1 minute.

## Calculer avec la loi
::: Scintigraphie
? Technétium 99m : t½ = 6,0 h. On injecte 600 MBq à 9 h. Activité à 17 h ?
λ = ln 2 ÷ 6,0 ≈ 0,1155 par h
600 × e^(−0,1155 × 8) ≈ 600 × 0,397
= environ 238 MBq (sans compter l’élimination par le corps)
:::

::: Dater au carbone 14
? Vivant : 13,6 désintégrations par minute et par gramme de carbone. Échantillon : 7,1. t½ = 5 730 ans. Âge ?
t = (t½ ÷ ln 2) × ln(A₀ ÷ A)
13,6 ÷ 7,1 ≈ 1,915 et ln 1,915 ≈ 0,650
5 730 ÷ 0,693 × 0,650 ≈ 5 374
= environ 5 400 ans : l’époque d’Ötzi
:::

Au-delà de 50 000 ans, il reste moins de 0,3 % de ¹⁴C : on change d’horloge.

## Se protéger
**Temps** (court), **distance** (grande), **écran** (adapté).

| Rayonnement | Écran suffisant |
| α | feuille de papier, peau |
| β | quelques mm d’aluminium |
| γ | plusieurs cm de plomb, béton |

Un émetteur α est inoffensif à l’extérieur du corps, dangereux s’il est **inhalé** : c’est le problème du radon, qui s’accumule dans les caves des régions granitiques (Bretagne, Massif central, Corse). Le remède : aérer.

La **dose** efficace se mesure en sieverts. En France, on reçoit en moyenne environ 4,5 mSv par an, dont plus d’un tiers d’origine médicale.

## Confusions
- *Irradié* (exposé à un rayonnement) ≠ *contaminé* (substance radioactive sur soi ou en soi).
- Après 10 demi-vies, il reste un millième, pas zéro.
- Bq mesure la source, Sv mesure l’effet.
- Un noyau « vieux » n’est pas plus fragile qu’un « jeune ».

## Dés radioactifs
Lance 60 dés, retire les six, recommence. Trace le nombre de dés restants selon le lancer. Détermine graphiquement la demi-vie, compare avec la théorie : ln 2 ÷ ln 1,2 ≈ 3,8 lancers. Pourquoi ln 1,2 et pas 1/6 ?
