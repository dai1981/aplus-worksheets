## La géométrie devient du calcul
Avec un repère, un alignement se démontre par une multiplication. Plus besoin de figure exacte ; elle reste utile pour **deviner**.

| Objet | Formule |
| vecteur §AB | (x_B − x_A ; y_B − y_A) |
| milieu de [AB] | ({x_A + x_B//2} ; {y_A + y_B//2}) |
| norme de §u(x ; y) | √(x² + y²) |
| déterminant de §u, §v | xy′ − yx′ |

La norme demande un repère **orthonormé**. Le milieu et le déterminant, non.

## Le déterminant, test de colinéarité
::: §u(6 ; −4) et §v(−9 ; 6)
? Colinéaires ?
det = 6 × 6 − (−4) × (−9)
36 − 36 = 0
= Oui, et §v = −1,5§u
:::

Pourquoi cela marche-t-il ? Si §v = k§u, alors x′ = kx et y′ = ky, donc xy′ − yx′ = kxy − kxy = 0. Le produit « en croix » des proportions, écrit sous forme de différence.

Avantage sur les quotients : aucune division, donc aucun problème si une coordonnée vaut 0.

## Alignement et parallélisme
::: A(−3 ; 1), B(1 ; 3), C(9 ; 7)
? Alignés ?
§AB(4 ; 2) et §AC(12 ; 6)
4 × 6 − 2 × 12 = 0
= Oui
:::

Pour le parallélisme de (AB) et (CD), même test avec §AB et §CD. Précise ensuite si les droites sont confondues.

## Trouver un point
> Trouve M sur l’axe des abscisses tel que A(1 ; 4), B(3 ; 1) et M soient alignés.

M(x ; 0). §AB(2 ; −3), §AM(x − 1 ; −4). det : 2 × (−4) − (−3)(x − 1) = −8 + 3x − 3 = 3x − 11. Il est nul pour x = {11/3}. Le problème géométrique est devenu une équation du premier degré.

## Nature d’un triangle ou d’un quadrilatère
1. Parallélogramme : §AB = §DC, ou diagonales de même milieu.
2. Rectangle : en plus, un angle droit par Pythagore, ou AC = BD.
3. Losange : en plus, AB = AD.

::: A(0 ; 0), B(4 ; 2), C(3 ; 4)
? ABC est-il rectangle en B ?
AB² = 16 + 4 = 20, BC² = 1 + 4 = 5, AC² = 9 + 16 = 25
20 + 5 = 25
= Oui, d’après la réciproque de Pythagore
:::

Garde les **carrés** des distances : √20 et √5 n’apportent rien ici.

## En Python
```py n
def det(x, y, x2, y2):
    return x * y2 - y * x2

def alignes(xa, ya, xb, yb, xc, yc):
    return det(xb - xa, yb - ya, xc - xa, yc - ya) == 0

print(alignes(-3, 1, 1, 3, 9, 7))
print(alignes(0, 0, 3, 1, 10, 3))
---
True
False
```

## Erreurs fréquentes
- xy′ + yx′ au lieu de xy′ **−** yx′.
- Mélanger les ordres : §AB avec §CA donne un signe faux, mais un déterminant nul reste nul.
- Oublier les parenthèses : 1 − (−3).

## L’aire cachée
Prends deux vecteurs §u(5 ; 1) et §v(2 ; 4). Leur déterminant : 5 × 4 − 1 × 2 = 18. Dessine le parallélogramme qu’ils portent, sur papier quadrillé, et calcule son aire en découpant : 18 carreaux ! Le déterminant mesure une **aire**. Quand elle est nulle, le parallélogramme est aplati : les vecteurs sont colinéaires. Essaie avec deux autres vecteurs, puis cherche ce que signifie un déterminant négatif.
