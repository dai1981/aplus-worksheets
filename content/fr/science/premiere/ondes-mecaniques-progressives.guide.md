## La ola
Dans un stade, une vague humaine fait le tour des gradins en une minute. Pourtant, chaque spectateur s’est seulement levé et rassis. Personne n’a voyagé. L’**onde** transporte de l’énergie et de l’information, **sans transport de matière**.

## Deux familles
| | Transversale | Longitudinale |
| vibration | perpendiculaire à la propagation | parallèle |
| exemples | corde, houle (à peu près) | son, ressort comprimé |

Une onde **mécanique** a besoin d’un milieu. La lumière n’en a pas besoin : ce n’est pas une onde mécanique.

## Célérité et retard
**v = d ÷ τ** : τ est le retard entre deux points distants de d.

::: Le séisme et l’alerte
? Une station à 120 km de l’épicentre reçoit les ondes P (6,0 km/s) avant les ondes S (3,5 km/s). De combien de secondes dispose-t-on ?
120 ÷ 6,0 = 20 s
120 ÷ 3,5 ≈ 34 s
= environ 14 s pour arrêter un train ou couper le gaz
:::

La célérité dépend du **milieu** : 340 m/s dans l’air, environ 1 500 dans l’eau, 5 000 dans l’acier. Une corde plus tendue propage plus vite, une corde plus lourde moins vite.

## Double périodicité
Une onde **périodique** se répète dans le temps (**période T**, en s) **et** dans l’espace (**longueur d’onde λ**, en m).

!draw 360 200 ; c B 4 "M20 60C32 20 48 20 60 60S88 100 100 60S128 20 140 60S168 100 180 60" ; - 20,60 184,60 S 2 ; - 20,16 20,104 K 2 ; - 20,124 100,124 R 3 ; - 20,118 20,130 R 3 ; - 100,118 100,130 R 3 ; t 60 142 "T" 18 R ; t 100 178 "un point, au cours du temps" 11 K ; c G 4 "M210 60C222 20 238 20 250 60S278 100 290 60S318 20 330 60" ; - 210,60 350,60 S 2 ; - 210,16 210,104 K 2 ; - 210,124 290,124 R 3 ; - 210,118 210,130 R 3 ; - 290,118 290,130 R 3 ; t 250 142 "λ" 18 R ; t 282 178 "une photo de la corde" 11 K | Deux courbes jumelles, deux axes différents. Lis toujours l’unité en abscisse.

**λ = v × T = v ÷ f** : la distance parcourue pendant une période.

::: Une guitare dans l’eau
? Un son de 440 Hz passe de l’air (340 m/s) à l’eau (1 500 m/s). Que deviennent f et λ ?
f est imposée par la **source** : 440 Hz.
Air : 340 ÷ 440 ≈ 0,77 m
Eau : 1 500 ÷ 440 ≈ 3,4 m
= f inchangée, λ multipliée par 4,4 environ
:::

## Mesurer λ avec précision
Deux points distants de λ vibrent **en phase** : ils font la même chose au même instant. Avec un émetteur d’ultrasons et deux récepteurs, on éloigne l’un jusqu’à retrouver les signaux superposés… **dix fois** de suite.

::: Ultrasons
? 10 λ = 8,5 cm. f = 40 kHz. Célérité ?
λ = 0,85 cm = 0,0085 m
0,0085 × 40 000 = 340
= 340 m/s
:::

L’incertitude sur la règle (1 mm) est divisée par 10 : voilà pourquoi on compte plusieurs longueurs d’onde.

## L’onde sinusoïdale
En un point, y(t) = A × sin(2π t ÷ T + φ). **A** est l’amplitude, **φ** la phase à l’origine. Un petit programme affiche l’élongation :

```py
from math import sin, pi

A = 3.0
T = 0.4
for k in range(5):
    t = k * T / 4
    y = A * sin(2 * pi * t / T)
    print(round(t, 1), "s :", round(y, 1) + 0.0, "cm")
---
0.0 s : 0.0 cm
0.1 s : 3.0 cm
0.2 s : 0.0 cm
0.3 s : -3.0 cm
0.4 s : 0.0 cm
```

Quatre quarts de période : zéro, crête, zéro, creux, zéro.

## Ne confonds pas
- La **célérité** de l’onde et la **vitesse** d’un point du milieu (il oscille sur place).
- L’axe des temps et l’axe des distances.
- « Plus fort » (amplitude) et « plus vite » : crier n’accélère pas le son.

## Expérience de couloir
Deux téléphones avec un chronomètre acoustique (Phyphox) à 5 m l’un de l’autre. Frappe à côté du premier, puis à côté du second. L’application donne la durée. Calcule v. Recommence à 10 m. Quelle mesure est la plus fiable ?
