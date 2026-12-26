## Pythagore pour tous les triangles
Quand l’angle n’est pas droit, il faut corriger. La correction est un produit scalaire.

> BC² = AB² + AC² − 2 × AB × AC × cos A

Angle droit : cos A = 0, on retrouve Pythagore. Angle aigu : BC est plus court. Angle obtus : cos est négatif, BC est plus long.

## La démonstration
::: Formule d’Al-Kashi
? Écris §BC autrement.
§BC = §BA + §AC = §AC − §AB
BC² = (§AC − §AB) · (§AC − §AB)
BC² = AC² − 2 §AB · §AC + AB²
Et §AB · §AC = AB × AC × cos A
= BC² = AB² + AC² − 2 × AB × AC × cos A
:::

Trois lignes, au programme. L’angle est toujours celui qui est **en face** du côté cherché.

## Calculer un côté
!draw 330 170 ; p H+G 40,140 280,140 130,30 ; t 28 156 "A" 17 D ; t 294 156 "B" 17 D ; t 130 22 "C" 17 D ; t 160 160 "8" 17 B ; t 72 84 "5" 17 B ; t 220 76 "?" 18 R ; c D 1.8 "M66,140 A26,26 0 0 0 57,120" ; t 86 128 "60°" 14 D | Deux côtés et l’angle compris entre eux.

BC² = 64 + 25 − 2 × 8 × 5 × 0,5 = 49, BC = 7. Choisis l’ordre des opérations : le produit **avant** la soustraction.

## Calculer un angle
::: AB = 7, AC = 5, BC = 9
? Angle A ?
81 = 49 + 25 − 70 cos A<!--wrong-->
70 cos A = −7
cos A = −0,1
= A ≈ 95,7°
:::

Avec trois côtés, on obtient les trois angles. Contrôle : leur somme vaut 180°.

## Un produit scalaire nul : un cercle
::: Quels sont les points M tels que §MA · §MB = 0 ?
? Introduis I, milieu de [AB].
(§MI + §IA) · (§MI + §IB), avec §IB = −§IA
MI² − IA²
Donc MI² = IA², soit MI = {AB//2}
= Le cercle de diamètre [AB]
:::

C’est la seconde démonstration du chapitre. Elle dit aussi : depuis tout point du cercle, on voit le diamètre sous un angle droit, le théorème appris en 4e.

Et si §MA · §MB = k ? Alors MI² = k + {AB²//4} : un cercle de centre I, un point, ou rien, selon le signe.

## L’identité du parallélogramme
AC² + BD² = 2(AB² + AD²) dans tout parallélogramme ABCD. Additionne ‖§u + §v‖² et ‖§u − §v‖² : les produits scalaires s’annulent. Vérifie avec un rectangle 3 sur 4, dont les diagonales mesurent 5 : on trouve 50 des deux côtés.

## Quel outil choisir ?
| Données | Outil |
| triangle rectangle | Pythagore, cos, sin, tan |
| deux côtés et l’angle entre eux | Al-Kashi |
| trois côtés | Al-Kashi, à l’envers |
| un côté et deux angles | loi des sinus (approfondissement) |

## Un problème de terrain
> Un bateau parcourt 12 milles vers l’est, tourne de 40° vers le nord, puis parcourt 9 milles. À quelle distance est-il du départ ?

L’angle **du triangle** au point de virage est 180° − 40° = 140°. d² = 144 + 81 − 216 × cos 140° ≈ 390,5. d ≈ 19,8 milles. Le piège est de prendre 40°.

## Se relire
- Résultat d² ou d ?
- BC doit être compris entre |AB − AC| et AB + AC.
- Mode degrés activé.

## Le savant de Samarcande
Al-Kashi travaillait vers 1420 à l’observatoire de Samarcande et a calculé 16 décimales de π. En France, la formule porte son nom ; ailleurs, on dit « loi des cosinus ». Mets-la à l’épreuve : dans un parc, plante trois bâtons formant un grand triangle. Mesure deux côtés en pas et l’angle avec un téléphone. Prévois le troisième côté, puis marche-le. À moins de deux pas d’écart, tu peux signer ta carte.
