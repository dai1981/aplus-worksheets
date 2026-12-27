## Combien de bleu dans un bonbon ?
Un bonbon bleu contient du bleu patenté V, l’additif E131. La loi fixe une dose maximale par jour et par kilogramme de masse corporelle. Impossible de peser quelques microgrammes de colorant au milieu du sucre. Mais on peut mesurer… sa **couleur**.

Ce chapitre relie trois mondes : la masse (que l’on pèse), la quantité de matière (que la réaction « compte ») et l’absorbance (que l’appareil lit).

## Le carrefour, c’est n
!draw 360 200 ; r 130 78 100 44 #bfe6cb+G 8 ; t 180 100 "n (mol)" 17 K ; r 6 10 104 34 #dcecfb+B 6 ; t 58 27 "masse m" 14 K ; r 250 10 104 34 #dcecfb+B 6 ; t 302 27 "nombre N" 14 K ; r 6 156 104 34 #dcecfb+B 6 ; t 58 173 "solution" 14 K ; r 250 156 104 34 #dcecfb+B 6 ; t 302 173 "gaz" 14 K ; > 84,48 134,76 K ; > 276,48 226,76 K ; > 84,152 134,124 K ; > 276,152 226,124 K ; t 74 72 "÷ M" 14 R ; t 288 72 "÷ N_A" 14 R ; t 70 132 "c × V" 14 R ; t 290 132 "÷ Vm" 14 R | Quatre routes mènent à n. Pour repartir, on fait l’opération inverse.

- **M** (g/mol) : masse molaire, additionnée atome par atome.
- **Vm** (L/mol) : volume molaire d’un gaz, 24 L/mol à 20 °C sous 1 013 hPa, *quel que soit le gaz*.
- **c** (mol/L) : concentration en quantité de matière.

::: Un aérosol d’altitude
? Une bouteille libère 360 L de dioxygène (Vm = 24 L/mol). Quelle masse ?
n = 360 ÷ 24 = 15 mol
m = 15 × 32 = 480
= 480 g
:::

## Deux concentrations, un pont
Concentration en masse Cm (g/L) et concentration en quantité c (mol/L) : **Cm = c × M**.

::: Une perfusion
? Une solution de glucose (M = 180 g/mol) porte la mention 5 %, soit 50 g/L. Concentration en mol/L ?
c = 50 ÷ 180 ≈ 0,28
= 0,28 mol/L
:::

## Pourquoi une solution est colorée
Elle **absorbe** une partie de la lumière blanche. L’œil reçoit le reste : la couleur **complémentaire**, opposée sur le cercle chromatique.

| Solution perçue | Absorption maximale vers |
| jaune | 430 nm, violet |
| magenta | 530 nm, vert |
| bleue (cyan) | 620 nm, orangé-rouge |

On règle le spectrophotomètre sur la longueur d’onde du **maximum** : la mesure y est la plus sensible.

## Le dosage par étalonnage, pas à pas
1. Choisir λ(max) avec le spectre.
2. Faire le **blanc** avec le solvant.
3. Mesurer A pour des solutions étalons.
4. Tracer A selon c : une droite par l’origine, **A = k × c** (loi de Beer-Lambert).
5. Mesurer l’inconnue et lire c.

!fn 0 10 0 1.6 2 0.4 0.15*x .S,5.6,0.84 | Absorbance selon c (µmol/L) pour un bleu alimentaire. S est la solution inconnue.

::: Retour au bonbon
? On dissout le bonbon dans 50 mL d’eau. A = 0,84 et k = 0,15 L/µmol. M(E131) ≈ 560 g/mol. Masse de colorant ?
c = 0,84 ÷ 0,15 = 5,6 µmol/L
n = 5,6 × 0,050 = 0,28 µmol
0,28 × 560 ≈ 157
= environ 157 µg, soit 0,16 mg
:::

## Les limites du modèle
La loi n’est valable que pour des solutions **diluées**, à λ fixée, dans la même cuve. Si l’inconnue sort de la gamme d’étalonnage, on la **dilue**, puis on multiplie par le facteur de dilution. Prolonger la droite « au crayon » est une faute.

## Erreurs qui coûtent le résultat
- Calculer n(O₂) avec 16 g/mol. La molécule contient deux atomes.
- Laisser le volume en mL : 50 mL = 0,050 L.
- Écrire une absorbance avec une unité : elle n’en a **pas**.
- Croire que la solution bleue absorbe le bleu.

## Mini-projet
Avec du sirop de menthe, prépare cinq verres de concentrations connues. Photographie-les devant une feuille blanche. Fais goûter… non, fais **classer** un sixième verre mystère par trois personnes. Quelle est l’incertitude de cette « échelle de teintes » à l’œil ?
