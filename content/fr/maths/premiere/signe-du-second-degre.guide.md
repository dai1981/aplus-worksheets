## Le signe se lit sur la parabole
Avant toute règle, esquisse la courbe : sens de l’ouverture (signe de a), racines éventuelles. Trois secondes, et la réponse est visible.

!fn -4 5 -8 8 1 2 x^2-x-6 .A,-2,0 .B,3,0 | a > 0, racines −2 et 3 : négatif **entre** les racines, positif à l’extérieur.

| Δ | Signe de ax² + bx + c |
| positif | signe de a à l’extérieur des racines, contraire entre elles |
| nul | signe de a, sauf en la racine où il vaut 0 |
| négatif | signe de a partout |

## Pourquoi cette règle ?
Avec f(x) = a(x − x₁)(x − x₂) et x₁ < x₂ : à l’extérieur, les deux parenthèses ont le même signe, leur produit est positif. Entre les racines, elles sont de signes contraires. Le tableau de signes de seconde suffit.

## Résoudre une inéquation
::: −2x² + 5x + 3 ≥ 0
? Résous.
Δ = 25 + 24 = 49, racines −0,5 et 3
a = −2 : négatif à l’extérieur, positif entre les racines
On veut positif ou nul : bornes comprises
= S = [−0,5 ; 3]
:::

Selon l’énoncé, les crochets changent : pour > 0, S = ]−0,5 ; 3[ ; pour < 0, S = ]−∞ ; −0,5[ ∪ ]3 ; +∞[.

## Les cas où il n’y a (presque) rien
| Inéquation | Δ | Solutions |
| x² + x + 1 > 0 | −3 | ℝ |
| x² + x + 1 < 0 | −3 | ∅ |
| x² − 6x + 9 > 0 | 0 | ℝ privé de 3 |
| x² − 6x + 9 ≤ 0 | 0 | &#123;3&#125; |

« Δ < 0 » ne signifie **pas** « pas de solution » pour une inéquation.

## Tout ramener d’un côté
x² > 4x + 5 devient x² − 4x − 5 > 0. Racines −1 et 5. S = ]−∞ ; −1[ ∪ ]5 ; +∞[. Interprétation : la parabole y = x² est au-dessus de la droite y = 4x + 5 à l’extérieur de [−1 ; 5].

## Quotients et produits
{x² − 3x + 2//x − 4} < 0 : racines du haut 1 et 2, valeur interdite 4. Un tableau à trois lignes donne S = ]−∞ ; 1[ ∪ ]2 ; 4[. Teste x = 0 : {2//−4} est négatif, et 0 ∈ S.

## Une étude de position
Pour comparer f(x) = x³ et g(x) = 2x² + 3x, étudie la différence : x³ − 2x² − 3x = x(x² − 2x − 3) = x(x + 1)(x − 3). Le signe d’un trinôme sert ainsi dans presque tous les problèmes d’analyse. Tu le retrouveras au prochain chapitre avec la **dérivée**.

## Rentabilité
> Le bénéfice d’un artisan pour x objets est B(x) = −0,5x² + 40x − 600.

Δ = 1 600 − 1 200 = 400. Racines : {−40 − 20//−1} = 60 et {−40 + 20//−1} = 20. L’activité est rentable **entre 20 et 60 objets**, et le bénéfice maximal est obtenu au milieu, 40 : B(40) = 200 €.

## Contrôle express
Remplace x par un nombre facile de l’intervalle trouvé. Souvent 0 convient : le signe de f(0) est celui de c.

## Trois discriminants en une minute
Demande à quelqu’un de choisir trois nombres a, b, c au hasard entre −5 et 5, a non nul. Tu annonces, sans rien écrire : « deux racines » ou « à voir ». Ton secret : si a et c sont de signes **contraires**, −4ac est positif, donc Δ > 0 à coup sûr. Joue vingt fois et note combien de trinômes ont deux racines, une, aucune. Python peut ensuite faire tous les cas : lequel est le plus rare, et pourquoi ?
