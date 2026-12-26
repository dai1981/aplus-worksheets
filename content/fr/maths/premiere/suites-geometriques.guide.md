## Multiplier toujours par le même nombre
u_(n+1) = q × u_n. C’est la suite des **pourcentages** : une évolution relative constante.

| Évolution | q |
| + 3 % | 1,03 |
| − 12 % | 0,88 |
| doubler | 2 |
| moitié | 0,5 |

## Terme général
u_n = u₀ × qⁿ, et plus largement u_n = u_p × q^(n−p). Idée de la preuve : à chaque pas, un facteur q de plus ; après n pas, n facteurs.

::: u₂ = 12 et u₅ = 96, q réel
? Trouve q et u₀.
De 2 à 5 : 3 pas, q³ = 96 ÷ 12 = 8
q = 2
u₀ = 12 ÷ 4 = 3
= u_n = 3 × 2ⁿ
:::

Avec un nombre **pair** de pas, attention : q² = 9 donne q = 3 ou q = −3.

## Reconnaître
Calcule {u_(n+1)//u_n} si aucun terme n’est nul.

::: u_n = 5 × {3^(n+1)//2ⁿ}
? Géométrique ?
u_n = 15 × {3ⁿ//2ⁿ} = 15 × 1,5ⁿ
= Oui, u₀ = 15 et q = 1,5
:::

u_n = 2ⁿ + 1 ne l’est pas : 2, 3, 5 ont pour quotients 1,5 et environ 1,67.

## Sens de variation
!graph 10 60 u₀:2 u₁:4 u₂:8 u₃:16 u₄:32 u₅:64 | u₀ = 2, q = 2. Les écarts doublent eux aussi.

| | u₀ > 0 | u₀ < 0 |
| q > 1 | croissante | décroissante |
| 0 < q < 1 | décroissante | croissante |
| q < 0 | alternée | alternée |

Comprends la case surprenante : −8, −4, −2, −1 **augmente**, en se rapprochant de 0.

## Arithmétique contre géométrique
> Offre A : 1 800 € par mois, + 60 € chaque année. Offre B : 1 750 €, + 4 % chaque année.

A : 1 800 + 60n. B : 1 750 × 1,04ⁿ. Au bout de 1 an : 1 860 contre 1 820. De 5 ans : 2 100 contre environ 2 129. L’offre B passe devant. Une croissance géométrique finit **toujours** par dépasser une croissance arithmétique, même si elle part de loin.

## Suite arithmético-géométrique
u_(n+1) = 0,8u_n + 30, u₀ = 50 : ni l’une ni l’autre. On pose v_n = u_n − 150, où 150 est la solution de x = 0,8x + 30.

v_(n+1) = 0,8u_n + 30 − 150 = 0,8(u_n − 150) = 0,8v_n. Donc v_n = −100 × 0,8ⁿ, et u_n = 150 − 100 × 0,8ⁿ. L’énoncé te donnera toujours la suite auxiliaire ; à toi de dérouler le calcul.

## Le temps de doublement
```py n
capital, n = 1000, 0
while capital < 2000:
    capital = capital * 1.03
    n = n + 1
print(n)
---
24
```

Règle de tête : divise 70 par le taux. 70 ÷ 3 ≈ 23. Pas mal, sans calculatrice !

## Erreurs qui reviennent
- + 5 % donne 1,05, pas 0,05 ni 1,5.
- 3 × 2ⁿ n’est pas 6ⁿ.
- Deux baisses de 50 % ne ramènent pas à zéro.

## Le café qui refroidit
Mesure la température d’une tasse de thé toutes les 5 minutes, et la température de la pièce. Calcule l’**écart** entre les deux à chaque relevé : 60, 48, 38,5, 31… Divise chaque écart par le précédent. Les quotients tournent autour d’un même nombre, ici 0,8 : l’écart est géométrique, mais pas la température ! Prévois l’heure à laquelle le thé sera à 40 °C, puis vérifie.
