## Un cheveu mesuré avec de la lumière
Ton cheveu fait environ 70 µm : une règle est inutile. Place-le dans un faisceau laser. Sur le mur apparaissent des taches alignées. Plus le cheveu est fin, plus elles s’écartent. La lumière vient de mesurer l’invisible, parce qu’elle est une **onde**.

## Avant tout : les décibels
Intensité I (W/m²) et niveau **L = 10 × log(I ÷ I₀)**, avec I₀ = 10⁻¹² W/m².

::: Deux tondeuses
? Une tondeuse : 90 dB. Et deux identiques ?
I double : on ajoute 10 × log 2 ≈ 3
= 93 dB, **pas** 180
:::

**Atténuation** géométrique : quand la distance double, on perd 6 dB. L’atténuation par absorption dépend du matériau traversé.

## Diffraction
Elle devient visible quand l’ouverture (ou l’obstacle) a une taille comparable à λ, ou jusqu’à 100 fois environ pour la lumière.

**θ = λ ÷ a** (demi-largeur angulaire de la tache centrale, en radians). Sur un écran à la distance D, la tache centrale a une largeur **ℓ = 2 λ D ÷ a**.

!draw 360 170 ; > 10,86 84,86 R ; - 92,14 92,72 K 6 ; - 92,100 92,158 K 6 ; - 92,86 306,40 R 2 ; - 92,86 306,132 R 2 ; ~ 92,86 316,86 S 2 ; - 310,14 310,158 K 4 ; - 316,42 316,130 R 7 ; t 62 124 "a" 15 K ; t 194 78 "θ" 15 K ; t 336 86 "ℓ" 16 R ; t 200 150 "D" 15 K ; t 46 68 "laser" 12 R | Schéma de la diffraction par une fente.

::: Le cheveu
? λ = 650 nm, D = 2,00 m, ℓ = 3,7 cm. Diamètre ?
a = 2 λ D ÷ ℓ
2 × 650 × 10⁻⁹ × 2,00 ÷ 0,037 ≈ 7,0 × 10⁻⁵
= 70 µm
:::

## Interférences
Deux ondes **cohérentes** se superposent. Tout dépend de la **différence de marche** δ.

| δ | Résultat |
| k × λ | constructives : maximum |
| (k + ½) × λ | destructives : minimum |

Avec les fentes d’Young : **i = λ × D ÷ b**, où b est l’écart entre les fentes.

::: Quel laser ?
? b = 0,20 mm, D = 1,50 m. Dix interfranges mesurent 3,99 cm. Longueur d’onde ?
i = 3,99 mm
λ = i × b ÷ D = 3,99 × 10⁻³ × 0,20 × 10⁻³ ÷ 1,50 ≈ 5,32 × 10⁻⁷
= 532 nm : un laser vert
:::

::: Lire une bulle de savon
? Une plume de paon ou une bulle est irisée sans pigment. Pourquoi ?
La lumière se réfléchit sur les deux faces d’un film très mince.
Selon l’épaisseur et l’angle, certaines couleurs interfèrent constructivement.
= Couleurs **interférentielles**
:::

Les deux phénomènes se mélangent souvent : les franges d’Young sont visibles **à l’intérieur** de la tache de diffraction.

## L’effet Doppler
!draw 360 170 ; o 214 84 12 none+K ; o 200 84 32 none+K ; o 186 84 52 none+K ; o 172 84 72 none+K ; o 220 84 6 R ; > 228,84 268,84 R ; t 312 84 "aigu" 16 B ; t 46 84 "grave" 16 O ; t 312 106 "λ courte" 12 B ; t 46 106 "λ longue" 12 O | La source avance vers la droite : devant, les fronts d’onde se resserrent.

Pour une source qui s’approche à la vitesse v_S, le décalage vaut environ **Δf ≈ f × v_S ÷ v** (si v_S est petite devant v).

::: Une ambulance
? Sirène à 750 Hz, ambulance à 20 m/s, son à 340 m/s. Fréquence perçue à l’approche ?
750 × 20 ÷ 340 ≈ 44
750 + 44 = 794
= environ 794 Hz, puis 706 Hz en s’éloignant
:::

Applications : radar routier, vitesse du sang (échographie), **expansion de l’Univers**. Les raies des galaxies lointaines sont décalées vers le **rouge** : elles s’éloignent.

::: Une étoile bouge
? La raie de l’hydrogène à 656,30 nm est observée à 656,52 nm. Vitesse ?
Δλ ÷ λ = 0,22 ÷ 656,30 ≈ 3,35 × 10⁻⁴
3,35 × 10⁻⁴ × 3,00 × 10⁸ ≈ 1,0 × 10⁵
= environ 100 km/s, elle s’éloigne
:::

## Tri des formules
- Une **seule** fente, un fil, un trou → diffraction, a.
- **Deux** fentes, un réseau → interférences, b.
- La fréquence **émise** ne change jamais dans l’effet Doppler.
- Convertis tout en mètres avant de diviser.

## Le CD qui diffracte
Éclaire un vieux CD avec la lampe de ton téléphone : des arcs-en-ciel. Les pistes, espacées de 1,6 µm, forment un réseau. Compare avec un DVD (0,74 µm). Les couleurs sont-elles plus ou moins étalées ? Justifie avec une formule.
