## La question réciproque
eˣ = 5 : quel est x ? L’exponentielle est continue, strictement croissante, de 0 à +∞ : une unique solution existe. On la nomme **ln 5**.

> Pour a > 0 : eˣ = a ⇔ x = ln a

Donc ln(eˣ) = x, e^(ln a) = a, ln 1 = 0, ln e = 1.

!fn -3 6 -3 6 1 1 2.718281828^x ~x .A,0,1 .B,1,0 | L’exponentielle et sa diagonale y = x. La courbe de ln est son reflet : A devient B.

!fn -1 9 -3 3 1 1 ln(x)@0.05:9 .B,1,0 .E,2.72,1 | ln n’existe que pour x > 0. Elle passe par (1 ; 0) et (e ; 1), et monte de plus en plus lentement.

## Transformer les produits en sommes
| Règle | Exemple |
| ln(ab) = ln a + ln b | ln 6 = ln 2 + ln 3 |
| ln({a/b}) = ln a − ln b | ln 0,5 = −ln 2 |
| ln(aⁿ) = n ln a | ln 32 = 5 ln 2 |
| ln √a = {1/2} ln a | ln √3 = {1/2} ln 3 |

Rien pour ln(a + b). Et (ln a)² n’est pas ln(a²).

Avant les calculatrices, on multipliait de grands nombres en **additionnant** des logarithmes lus dans une table. Neper a publié la sienne en 1614.

## Équations : le domaine d’abord
::: ln(x − 2) + ln(x + 1) = ln 10
? Résous.
Il faut x − 2 > 0 et x + 1 > 0 : x > 2
ln[(x − 2)(x + 1)] = ln 10
x² − x − 12 = 0 : x = 4 ou x = −3
−3 n’est pas dans ]2 ; +∞[
= S = &#123;4&#125;
:::

## Inéquations et seuils
::: 0,92ⁿ < 0,1
? À partir de quel n ?
n × ln 0,92 < ln 0,1
ln 0,92 est **négatif** : on divise et le sens change
n > ln 0,1 ÷ ln 0,92 ≈ 27,6
= n = 28
:::

Le changement de sens est la faute la plus chère du chapitre. Un contrôle : 0,92ⁿ diminue, donc il faut n **assez grand**.

## Dérivée, démontrée
::: Pourquoi ln′(x) = {1/x} ?
? On admet que ln est dérivable.
Pour x > 0, e^(ln x) = x
On dérive les deux membres : ln′(x) × e^(ln x) = 1
ln′(x) × x = 1
= ln′(x) = {1//x}
:::

Et (ln u)′ = {u′//u}, avec u > 0.

## Limites
ln x → −∞ en 0, +∞ en +∞. Croissances comparées : {ln x//x} → 0 en +∞, et x ln x → 0 en 0. La seconde se démontre en posant X = −ln x : x ln x = −Xe^(−X), qui tend vers 0.

Ordre de vitesse à retenir : ln x, puis les puissances de x, puis eˣ.

## Une étude classique
f(x) = x − ln x sur ]0 ; +∞[. f′(x) = {x − 1//x}. Minimum en 1 : f(1) = 1. Donc x − ln x ≥ 1, soit ln x ≤ x − 1. En +∞ : f(x) = x(1 − {ln x//x}) → +∞.

## Mesurer avec des logarithmes
Le logarithme décimal, log x = {ln x//ln 10}, compte les puissances de dix. pH, décibels, magnitude des séismes : quand une grandeur s’étale de 1 à un milliard, on prend son log. Dix décibels de plus, c’est une intensité multipliée par **10**.

## Le clavier du piano
Mesure la distance entre deux do voisins sur un piano : toujours la même. Pourtant, les fréquences doublent : 262 Hz, 523, 1 047. Des distances égales pour des rapports égaux : ton oreille entend le **logarithme** ! Une octave compte 12 demi-tons, donc chaque demi-ton multiplie la fréquence par 2^(1/12) ≈ 1,0595. Calcule combien de demi-tons séparent 440 Hz et 660 Hz : 12 × ln 1,5 ÷ ln 2 ≈ 7,02. C’est la quinte, presque parfaite.
