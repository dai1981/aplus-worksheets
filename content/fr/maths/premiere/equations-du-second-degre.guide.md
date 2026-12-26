## Avant le discriminant, regarde !
Beaucoup d’équations se résolvent plus vite sans lui.

| Équation | Le bon geste |
| x² = 7 | ± √7 |
| 3x² − 5x = 0 | factoriser par x |
| (x − 2)² = 9 | x − 2 = ± 3 |
| x² − 6x + 9 = 0 | (x − 3)² = 0 |
| 4x² − x − 3 = 0 | racine évidente 1 |
| 2x² − 3x − 4 = 0 | discriminant |

## D’où vient Δ ? La démonstration
::: ax² + bx + c = 0, a ≠ 0
? Pars de la forme canonique.
a[(x + {b//2a})² − {b² − 4ac//4a²}] = 0
On note Δ = b² − 4ac
(x + {b//2a})² = {Δ//4a²}
Δ < 0 : un carré ne peut pas être négatif, aucune solution
Δ = 0 : x = −{b//2a}
= Δ > 0 : x = {−b − √Δ//2a} ou x = {−b + √Δ//2a}
:::

Cette preuve figure au programme. Elle montre que Δ ne tombe pas du ciel : il mesure si le carré est possible.

## Ce que voit la parabole
!fn -3 5 -4 8 1 2 x^2-2*x-3 ~x^2-2*x+3 .A,-1,0 .B,3,0 | Trait plein : Δ = 16, deux points sur l’axe. Pointillés : Δ = −8, la courbe reste au-dessus.

::: 2x² + 3x − 5 = 0
? Résous.
Δ = 9 − 4 × 2 × (−5) = 49, √Δ = 7
x = {−3 − 7//4} = −2,5 ou x = {−3 + 7//4} = 1
Contrôle : le produit −2,5 vaut bien −5 ÷ 2
= S = &#123;−2,5 ; 1&#125;
:::

Le contrôle par somme et produit prend cinq secondes.

## Solutions avec des racines carrées
x² − 8x + 6 = 0 : Δ = 64 − 24 = 40, √40 = 2√10. x = {8 ± 2√10//2} = 4 ± √10. Simplifie **toute** la fraction, pas seulement le premier terme.

## Choisir un paramètre
> Pour quelles valeurs de m l’équation x² + mx + 9 = 0 a-t-elle une seule solution ?

Δ = m² − 36 = 0 : m = 6 ou m = −6. Pour m entre −6 et 6, Δ < 0 : aucune solution.

## Deux nombres, leur somme et leur produit
Somme 13, produit 36 ? Ce sont les solutions de x² − 13x + 36 = 0 : Δ = 169 − 144 = 25, donc 4 et 9. En général : x² − Sx + P = 0. Si Δ < 0, les deux nombres n’existent pas.

## Équations déguisées
- x⁴ − 5x² + 4 = 0 : pose X = x². X = 1 ou X = 4, donc x = ±1 ou ±2.
- x + {6/x} = 5, avec x ≠ 0 : multiplie par x, x² − 5x + 6 = 0, x = 2 ou 3.

## Mettre en équation, puis **trier**
> Un jardin de 8 m sur 5 m est entouré d’une allée de largeur x. L’ensemble mesure 88 m².

(8 + 2x)(5 + 2x) = 88 donne 4x² + 26x − 48 = 0, soit 2x² + 13x − 24 = 0. Δ = 169 + 192 = 361 = 19². x = 1,5 ou x = −8. Une largeur est positive : 1,5 m.

## Les pièges du signe
Avec b = −3 : b² = 9, et −b = 3. Avec c négatif, −4ac devient positif. Écris Δ avec des **parenthèses** autour de chaque valeur.

## Carrés parfaits à connaître
L’épreuve anticipée interdit la calculatrice. Sache que 13² = 169, 14² = 196, 17² = 289, 19² = 361, 21² = 441, 25² = 625.

## La tablette babylonienne
Un scribe d’il y a près de 4 000 ans demandait : « J’ai additionné la surface et le côté de mon carré : {3/4}. » Il répondait : « Prends 1, coupe-le en deux, multiplie {1/2} par {1/2}, ajoute {1/4} à {3/4} : 1. Sa racine est 1. Ôte {1/2} : le côté est {1/2}. » Résous x² + x = {3/4} avec ton discriminant, puis reconnais chacune de ses étapes dans la forme canonique. Pourquoi ne parle-t-il pas de la solution −1,5 ?
