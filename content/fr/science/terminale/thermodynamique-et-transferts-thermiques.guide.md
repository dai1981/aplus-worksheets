## La maison passoire
Janvier. Dehors 0 °C, dedans 19 °C. Chez Karim, la chaudière tourne sans arrêt ; chez Lou, dans un immeuble rénové, le radiateur est tiède. Même température, factures opposées. La différence tient en un nombre : la **résistance thermique**.

## Le gaz parfait
**P × V = n × R × T**, avec P en pascals, V en m³, T en **kelvins** (T = θ + 273), R = 8,31.

Au niveau microscopique : pression = chocs sur les parois, température = agitation. Le modèle suppose des entités **ponctuelles** et **sans interaction** : il devient mauvais à haute pression.

::: Un pneu en hiver
? Un pneu est gonflé à 3,0 bar (absolus) à 20 °C. Quelle pression à −10 °C, à volume constant ?
P ÷ T est constant.
3,0 × 263 ÷ 293 ≈ 2,69
= 2,7 bar : on vérifie la pression quand le froid arrive
:::

## Le premier principe
**ΔU = W + Q.** L’énergie interne U varie parce que le système reçoit un travail **W** ou un transfert thermique **Q**.

| Signe | Le système… |
| Q positif | reçoit de la chaleur |
| Q négatif | en cède |

Pour un corps qui ne change pas d’état : **ΔU = m × c × ΔT**.

::: Un mélange dans le lavabo
? 200 g d’eau à 80 °C et 300 g d’eau à 20 °C, sans pertes. Température finale ?
200 × (80 − T) = 300 × (T − 20)
16 000 + 6 000 = 22 000, et à droite 500 fois T
22 000 ÷ 500 = 44
= 44 °C
:::

## Trois modes de transfert
**Conduction** (contact, sans déplacement de matière), **convection** (la matière circule), **rayonnement** (même dans le vide).

**Flux thermique** : Φ = Q ÷ Δt, en watts. À travers une paroi : **Φ = ΔT ÷ R_th**, avec **R_th = e ÷ (λ × S)**.

!draw 360 180 ; r 120 20 40 130 #d9d3c7+K ; r 160 20 60 130 #fbe6a8+K ; r 220 20 20 130 #e9e4da+K ; t 140 164 "béton" 12 K ; t 192 164 "laine" 12 K ; t 246 164 "plâtre" 12 K ; t 60 40 "dehors" 14 K ; t 60 60 "0 °C" 16 B ; t 300 40 "dedans" 14 K ; t 300 60 "19 °C" 16 R ; > 300,100 246,100 R ; > 114,100 60,100 O ; - 120,132 160,128 B 4 ; - 160,128 220,46 B 4 ; - 220,46 240,40 B 4 | La courbe bleue est la température. Elle chute surtout dans l’isolant.

Les résistances de couches accolées **s’additionnent**.

::: Avant et après travaux
? Mur de 60 m². Béton seul : R = 0,0025 K/W. On ajoute 12 cm de laine (λ = 0,040 W par m et par K). ΔT = 19 °C. Flux avant et après ?
Avant : 19 ÷ 0,0025 = 7 600 W
Laine : 0,12 ÷ (0,040 × 60) = 0,05 K/W
Après : 19 ÷ 0,0525 ≈ 362
= De 7 600 à 360 W : vingt fois moins
:::

## Refroidissement : la loi de Newton
Un corps de température T dans un air à T_ext échange un flux Φ = h × S × (T_ext − T). On obtient une équation différentielle du 1er ordre : **dT ÷ dt = −(T − T_ext) ÷ τ**, avec τ = m c ÷ (h S).

Solution : **T(t) = T_ext + (T₀ − T_ext) × e^(−t ÷ τ)**.

!fn 0 60 0 100 10 20 20+70*exp(-x/20) 20+0*x | Un café à 90 °C dans une pièce à 20 °C, τ = 20 min. En abscisse, les minutes.

::: Boire sans se brûler
? Quand le café atteint-il 55 °C ?
20 + 70 × e^(−t ÷ 20) = 55, donc e^(−t ÷ 20) = 0,5
t = 20 × ln 2 ≈ 13,9
= environ 14 min
:::

## Le bilan de la Terre
La Terre reçoit en moyenne 340 W/m² du Soleil et en réfléchit 30 % (**albédo**). Elle émet selon la loi de Stefan-Boltzmann, P = σ T⁴. Sans atmosphère, l’équilibre donnerait −18 °C. L’effet de serre ajoute environ 33 °C ; nos émissions l’augmentent.

## Pièges
- Température en °C dans P V = n R T : résultat absurde.
- Un écart de 1 °C égale un écart de 1 K : inutile de convertir ΔT.
- « Le froid entre » : c’est la chaleur qui **sort**.
- « La laine chauffe » : elle ralentit. Enveloppe un glaçon, il fondra moins vite.

## Mesurer τ
Verse une tasse d’eau très chaude, relève la température toutes les 5 min pendant une heure. Trace ln(T − T_ext) selon t : si c’est une droite, la loi de Newton est vérifiée. Déduis τ. Refais l’expérience avec une soucoupe posée sur la tasse.
