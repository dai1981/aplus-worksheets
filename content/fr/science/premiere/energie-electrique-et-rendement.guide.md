## Où part l’énergie de ton chargeur ?
Pose la main sur un chargeur en marche : il est tiède. Cette tiédeur, tu la paies, et elle ne charge rien. Toute l’électricité pose la même question : quelle part devient **utile** ?

## Courant : un défilé de charges
**I = Q ÷ Δt.** Un ampère, c’est un coulomb par seconde.

::: Un éclair
? Un éclair transporte 20 C en 2 ms. Intensité moyenne ?
20 ÷ 0,002 = 10 000
= 10 000 A
:::

Dans un métal, les porteurs sont des **électrons**, qui avancent très lentement (moins d’un millimètre par seconde), de la borne − vers la borne +. Le sens **conventionnel** du courant est l’inverse. Dans une solution, ce sont des **ions**.

## Une pile n’est pas parfaite
Mesure la tension d’une pile pendant qu’elle débite : elle baisse. On la modélise par une source idéale **E** en série avec une résistance interne **r**.

**U = E − r × I**

!fn 0 2 0 5 0.5 1 4.5-0.9*x | Caractéristique d’une pile : U (V) selon I (A). Ordonnée à l’origine E = 4,5 V, pente −r = −0,9 V/A.

::: Une lampe sur cette pile
? On branche une lampe équivalente à 8,1 Ω. Intensité ? Tension ?
4,5 − 0,9 × I = 8,1 × I
4,5 ÷ 9,0 = 0,50 A
8,1 × 0,50 = 4,05
= 0,50 A et 4,05 V
:::

## Puissance et énergie
P = U × I (en W) et E = P × Δt (en J, ou en Wh si Δt est en heures).

**Effet Joule** : un conducteur ohmique convertit toute l’énergie reçue en énergie thermique : P = R × I².

::: Le secret des lignes à haute tension
? On transporte 10 MW par une ligne de résistance 5,0 Ω. Pertes à 20 kV, puis à 400 kV ?
I = 10⁷ ÷ (2 × 10⁴) = 500 A, pertes : 5,0 × 500² = 1 250 000 W
I = 10⁷ ÷ (4 × 10⁵) = 25 A, pertes : 5,0 × 25² = 3 125 W
= 1,25 MW contre 3 kW : 400 fois moins
:::

## Le rendement
**η = énergie utile ÷ énergie reçue**, toujours entre 0 et 1, sans unité.

!graph 20 100 moteur_électrique:90 pompe_à_vélo:60 moteur_essence:35 ampoule_LED:40 ancienne_ampoule:5 | Rendement approximatif, en %.

::: Rendement en chaîne
? Une centrale (η = 0,35), le réseau (0,92), un chargeur (0,85), un moteur (0,90). Rendement global ?
0,35 × 0,92 × 0,85 × 0,90 ≈ 0,246
= environ 25 % : les rendements se **multiplient**.
:::

## Et une pompe à chaleur « à 300 % » ?
Elle consomme 1 kWh électrique et apporte 3 kWh de chaleur. Miracle ? Non : elle **puise** 2 kWh dans l’air extérieur. On parle de *coefficient de performance*, pas de rendement. L’énergie est conservée.

## Choisir la bonne formule
| On connaît… | Pour un conducteur ohmique |
| U et I | P = U × I |
| R et I | P = R × I² |
| R et U | P = U² ÷ R |

Pour un moteur, seules U × I (reçue) et R × I² (perdue) ont un sens : U n’est **pas** égal à R × I.

## Contresens fréquents
- « La résistance consomme du courant. » L’intensité est la même avant et après.
- Confondre r (interne) et R (extérieure).
- Pile en court-circuit : I = E ÷ r, énorme ; elle chauffe et peut s’enflammer.
- « Rendement de 1,2 » : relis ton calcul.

## Le rendement de ta bouilloire
Chauffe 1,0 L d’eau froide. Note la puissance sur l’étiquette, la durée, les deux températures. Énergie utile : 4 180 J par litre et par degré. Calcule η. Recommence avec 0,3 L. Pourquoi le résultat change-t-il ?
