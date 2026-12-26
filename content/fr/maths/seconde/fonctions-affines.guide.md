## Une seule question : de combien par pas ?
f(x) = mx + p. Quand x augmente de 1, f(x) augmente de **m**. Quand x augmente de 7, f(x) augmente de 7m. Cette régularité caractérise les fonctions affines.

!fn -3 6 -3 9 1 1 -0.5*x+4 ~2*x-1 .A,2,3 .B,0,4 .C,0,-1 | Trait plein : m = −0,5 et p = 4. Pointillés : m = 2 et p = −1. Elles se croisent en (2 ; 3).

## Le taux de variation
m = {f(b) − f(a)//b − a}. Pour une fonction affine, ce quotient est le **même** quels que soient a et b.

::: f(−2) = 11 et f(4) = −1
? Trouve f.
m = (−1 − 11) ÷ (4 − (−2)) = −12 ÷ 6 = −2
f(x) = −2x + p, et f(4) = −1 donne −8 + p = −1
p = 7
Contrôle : f(−2) = 4 + 7 = 11
= f(x) = −2x + 7
:::

## Une série est-elle affine ?
| x | 1 | 3 | 7 | 10 |
| y | 5 | 11 | 23 | 32 |

Taux : 6 ÷ 2 = 3, 12 ÷ 4 = 3, 9 ÷ 3 = 3. Oui, y = 3x + 2. Ne regarde pas seulement les écarts de y : les écarts de x ne sont pas égaux.

## Pourquoi m donne le sens de variation
Si a < b, alors f(b) − f(a) = m(b − a), avec b − a positif. Le signe est celui de m. Donc m > 0 : croissante ; m < 0 : décroissante ; m = 0 : constante. **p n’intervient pas.**

## Signe de mx + p
::: f(x) = −5x − 8
? Quand est-elle positive ?
−5x − 8 = 0 pour x = −{8/5}
m < 0 : positive avant, négative après
= f(x) > 0 sur ]−∞ ; −1,6[
:::

## Lire sur un quadrillage difficile
Choisis deux points **exacts** de la droite, à des croisements du quadrillage, même éloignés. Si l’on monte de 3 pour 4 carreaux vers la droite, m = {3/4}. Attention aux échelles différentes sur les deux axes : lis les valeurs, ne compte pas les carreaux.

## Comparer des offres
> Taxi A : 8 € plus 2,50 € par km. Taxi B : 3 € plus 3,30 € par km.

A(x) ≤ B(x) : 8 + 2,5x ≤ 3 + 3,3x, donc 5 ≤ 0,8x, x ≥ 6,25. Le taxi A est moins cher au-delà de 6,25 km.

## Fonctions affines par morceaux
Un parking : gratuit la première demi-heure, puis 2 € par heure. La courbe est horizontale, puis monte. En Python :

```py n
def tarif(h):
    if h <= 0.5:
        return 0
    else:
        return 2 * (h - 0.5)

print(tarif(0.25), tarif(3))
---
0 5.0
```

La valeur absolue est, elle aussi, affine par morceaux.

## Modèle ou réalité ?
Une fonction affine suppose une évolution constante. Le niveau d’une bougie, un taxi : oui. La taille d’un enfant : non, sinon tu mesurerais 6 m à 80 ans. Un modèle a un **domaine de validité**.

## La fatigue du ressort
Accroche un sachet à un élastique ou à un ressort, ajoute une à une des pièces de 2 € (8,5 g). Mesure la longueur chaque fois. Place les points : ils sont presque alignés. Trouve m (cm par gramme) et p (longueur à vide). Prévois la longueur pour 10 pièces, puis vérifie. À partir d’une certaine charge, la prévision devient mauvaise. Note cette limite : c’est elle qui sépare une belle droite d’un élastique cassé.
