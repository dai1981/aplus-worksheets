## Une fonction qui donne toutes les pentes
Au lieu de recalculer f′(2), f′(3), f′(4)…, on cherche une formule. Pour f(x) = x², le taux en a vaut 2a + h, donc f′(a) = 2a. La fonction x ↦ 2x donne **toutes** les pentes d’un coup.

## Le formulaire
| f(x) | f′(x) | Sur |
| constante | 0 | ℝ |
| mx + p | m | ℝ |
| xⁿ (n ≥ 1) | nx^(n−1) | ℝ |
| {1/x} | −{1//x²} | x ≠ 0 |
| √x | {1//2√x} | x > 0 |
| eˣ | eˣ | ℝ |

La règle de xⁿ marche aussi pour les exposants négatifs : x^−3 donne −3x^−4.

## Une démonstration : {1/x}
::: Pour a ≠ 0
? Calcule la limite du taux.
{1//a + h} − {1//a} = {a − (a + h)//a(a + h)} = {−h//a(a + h)}
On divise par h : {−1//a(a + h)}
Quand h tend vers 0, le dénominateur tend vers a²
= f′(a) = −{1//a²}
:::

## Sommes et multiples : terme à terme
f(x) = 4x³ − 5x² + 7x − 2 donne f′(x) = 12x² − 10x + 7. La constante disparaît : monter une courbe ne change pas ses pentes.

## Le produit n’est PAS terme à terme
(uv)′ = u′v + uv′. Vérifie sur x × x² = x³ : 1 × x² + x × 2x = 3x². Alors que u′v′ donnerait 2x, faux.

!draw 340 170 ; r 30 20 170 90 #9fd0b4 2 ; r 200 20 40 90 #ffd98a 2 ; r 30 110 170 30 #cfe8ff 2 ; r 200 110 40 30 #eeeeee 2 ; t 115 70 "u × v" 18 G ; t 286 66 "v × Δu" 16 O ; t 115 131 "u × Δv" 16 B ; - 242,62 256,62 O 1.4 ; t 115 14 "u" 15 D ; t 16 70 "v" 15 D ; t 286 130 "minuscule" 12 D | Un rectangle u sur v dont les deux côtés grandissent : l’aire gagne v × Δu plus u × Δv.

::: f(x) = (2x + 1)√x, x > 0
? Dérive.
u = 2x + 1, u′ = 2 ; v = √x, v′ = {1//2√x}
2√x + {2x + 1//2√x} = {4x + 2x + 1//2√x}
= f′(x) = {6x + 1//2√x}
:::

## Quotient
({u//v})′ = {u′v − uv′//v²}. L’ordre compte, à cause du signe moins. Pour l’inverse : ({1//v})′ = −{v′//v²}.

::: f(x) = {3x − 1//x + 2}
? Dérive.
{3(x + 2) − (3x − 1) × 1//(x + 2)²}
= f′(x) = {7//(x + 2)²}
:::

Garde le dénominateur sous forme de carré : son signe est évident, et c’est ce qui servira ensuite.

## Une fonction dans une fonction affine
Si f(x) = g(ax + b), alors f′(x) = **a** × g′(ax + b).

- (5x − 3)⁴ : 5 × 4(5x − 3)³ = 20(5x − 3)³.
- e^(−2x+1) : −2e^(−2x+1).
- √(3x + 4) : {3//2√(3x + 4)}.

Le facteur a est la première chose qu’on oublie.

## Méthode en trois questions
1. Quelle est la **dernière** opération effectuée ? Somme, produit, quotient, ou enchaînement ?
2. Puis-je simplifier avant ? {x³ + 2x//x} = x² + 2 évite un quotient.
3. Quel est l’ensemble de définition ?

## Vérifier sans refaire
Compare f′(1) avec {f(1,001) − f(1)//0,001} à la calculatrice, chez toi. Pour f(x) = {3x − 1//x + 2}, f′(1) = {7/9} ≈ 0,778. Le jour de l’épreuve anticipée, sans machine, relis plutôt u, v, u′, v′ écrits **en colonne** sur ta copie.

## La chasse aux dérivées
Prépare 12 cartes « fonction » et 12 cartes « dérivée », bien mélangées, et joue au memory à deux. Glisse des pièges : x², 2x, 2 forment une chaîne où 2x est à la fois une dérivée et une fonction. Ajoute une carte eˣ… qui forme une paire avec sa jumelle. Celui qui explique la règle utilisée gagne un point de plus.
