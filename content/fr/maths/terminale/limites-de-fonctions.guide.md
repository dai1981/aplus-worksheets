## Que se passe-t-il au bord ?
Étudier une fonction, c’est savoir ce qu’elle devient aux **extrémités** de son ensemble de définition : en +∞, en −∞, près d’une valeur interdite.

!fn -4 8 -4 8 2 2 (2*x+1)/(x-2) x=2 ~2 | f(x) = {2x + 1//x − 2}. La courbe s’approche de deux droites : x = 2 et y = 2.

## Asymptotes
| Limite | Asymptote |
| f(x) → ℓ en ±∞ | horizontale, y = ℓ |
| f(x) → ±∞ en a | verticale, x = a |

Une droite horizontale s’écrit y = …, une verticale x = … . Une courbe peut couper son asymptote horizontale ; elle ne coupe jamais une verticale en laquelle f n’est pas définie.

## Limite en un point : regarde le signe
::: f(x) = {2x + 1//x − 2} en 2
? Limites à gauche et à droite ?
Le numérateur tend vers 5
À droite, x − 2 tend vers 0 par valeurs positives : +∞
À gauche, par valeurs négatives : −∞
= Asymptote verticale x = 2
:::

« 5 sur 0 » n’est jamais une réponse. Un petit tableau du signe du dénominateur évite l’erreur.

## En l’infini : le plus haut degré gagne
Pour un polynôme ou un quotient, factorise par la plus grande puissance de x.

- {3x² − 5//x² + x} → 3.
- {4x − 1//x² + 2} → 0.
- −2x³ + 5x² → −∞ en +∞, et +∞ en −∞.

## Exponentielle et croissances comparées
eˣ → +∞ en +∞, eˣ → 0 en −∞. Et surtout, pour tout entier n :

> {eˣ//xⁿ} → +∞ en +∞, et xⁿeˣ → 0 en −∞

L’exponentielle écrase toutes les puissances. Démonstration pour n = 1 : pour x > 0, une étude de fonction donne eˣ > {x²//2}, donc {eˣ//x} > {x/2}, qui tend vers +∞. Le cas général s’en déduit, et il est exigible.

::: f(x) = (x² − 3x)e^(−x) en +∞
? Limite ?
f(x) = {x²//eˣ} − 3 × {x//eˣ}
Chaque quotient tend vers 0
= 0 : asymptote y = 0
:::

::: g(x) = eˣ − x en +∞
? Forme ∞ − ∞.
g(x) = x × ({eˣ//x} − 1)
La parenthèse tend vers +∞
= +∞
:::

## Composition
Pour e^(−x²) : −x² → −∞, et e^X → 0 quand X → −∞. Donc la limite est 0. Écris la variable intermédiaire X : une ligne qui rapporte des points.

## Gendarmes et comparaison
{cos x//x} : pour x > 0, −{1/x} ≤ {cos x//x} ≤ {1/x}. Limite 0 en +∞. La courbe coupe son asymptote une infinité de fois !

Et x + sin x ≥ x − 1 : limite +∞.

## Méthode complète
1. Ensemble de définition.
2. Limite à **chaque** borne.
3. Forme indéterminée ? Factoriser, conjuguer ou croissances comparées.
4. Traduire par une asymptote.
5. Vérifier avec le tableau de variations : une fonction croissante qui irait de 4 à 1 signale une erreur.

## Asymptotes obliques, en approfondissement
f(x) = x + 1 + {2/x} : f(x) − (x + 1) = {2/x} → 0. La courbe se rapproche de la droite y = x + 1. Le signe de {2/x} dit si elle est au-dessus ou au-dessous.

## Loupe et télescope
Ouvre GeoGebra, trace f(x) = {x²//eˣ}. Sur [0 ; 3], la courbe monte et la puissance semble gagner. Dézoome jusqu’à 20 : tout s’effondre vers 0. Essaie x¹⁰ ÷ eˣ : il faut aller au-delà de 10 pour voir la bosse redescendre, mais elle redescend. Une limite ne se devine pas sur une fenêtre trop petite. Cherche, pour x⁵⁰ ÷ eˣ, où se trouve le sommet : la dérivée te le dira en une ligne.
