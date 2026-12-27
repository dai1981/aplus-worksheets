## Deux énigmes d’un même concert
Pourquoi le *la* du piano et le *la* de la guitare sont-ils différents, alors que la hauteur est la même ? Et pourquoi la lampe du projecteur, à travers une gouttelette de brume, donne-t-elle un arc-en-ciel ?

La première réponse est dans la **forme** du signal, la seconde dans l’**indice** de l’eau.

## Période et fréquence, sur l’écran
Un microphone relié à un oscilloscope montre un motif qui se répète. Sa durée est la **période T**. **f = 1 ÷ T**, avec T en **secondes**.

!fn 0 4 -2 2 1 1 1.5*sin(3.1416*x) | Axe horizontal en millisecondes : un motif complet dure 2 ms.

::: Lire l’oscillogramme
? Quelle est la fréquence ?
T = 2 ms = 0,002 s
1 ÷ 0,002 = 500
= 500 Hz
:::

Pour plus de précision, mesure **plusieurs** motifs : 8 motifs sur 18,2 ms donnent T = 2,275 ms, donc f ≈ 440 Hz.

| Perception | Grandeur physique |
| hauteur | fréquence |
| timbre | **forme** du signal |
| volume | amplitude, intensité |

La vitesse du son dans l’air vaut environ 340 m/s. Échelle des niveaux : +10 dB correspond à une intensité × 10.

## Le spectre, empreinte de la lumière
Un prisme étale la lumière en **spectre**. Chaque couleur pure a sa longueur d’onde : du violet (400 nm) au rouge (800 nm).

| Source | Spectre |
| filament, étoile (cœur) | **continu** ; plus la source est chaude, plus il s’enrichit en bleu |
| gaz sous faible pression, excité | **raies** colorées, propres à chaque élément |

En 1868, dans la lumière du Soleil, l’astronome français Jules **Janssen** observe une raie jaune inconnue. Elle appartient à un élément nouveau, l’**hélium**, trouvé sur Terre bien plus tard.

## Snell-Descartes, au rapporteur
**n₁ × sin i₁ = n₂ × sin i₂.** L’indice n = c ÷ v compare la vitesse dans le vide à celle dans le milieu.

!draw 360 200 ; r 0 100 360 100 #d6e9f8 ; - 0,100 360,100 K 3 ; ~ 180,10 180,192 K 2 ; > 84,20 178,98 O ; > 180,100 226,186 O ; ~ 180,100 270,176 S 2 ; > 182,98 276,20 L ; t 148 46 "i₁" 15 K ; t 196 158 "i₂" 15 K ; t 44 82 "air n = 1,00" 13 K ; t 58 122 "verre n = 1,50" 13 K ; t 312 40 "réfléchi" 13 B ; t 268 144 "sans verre" 12 K | Les angles se mesurent depuis la **normale**, en pointillés.

::: Trouver l’indice
? Un rayon passe de l’air dans un plexiglas : i₁ = 45°, i₂ = 28°. Indice ?
sin 45° ≈ 0,707 et sin 28° ≈ 0,469
0,707 ÷ 0,469 ≈ 1,51
= n ≈ 1,51
:::

Calculatrice en **degrés** ! Et pour trouver un angle, on termine par arcsin (ou sin⁻¹).

La **dispersion** : l’indice du verre dépend un peu de la longueur d’onde. Le violet est plus dévié que le rouge. Voilà le prisme, et l’arc-en-ciel.

## La lentille convergente en trois rayons
!pic fr-lentille | L’image se forme là où les rayons se croisent.

1. Par le **centre optique O** : non dévié.
2. **Parallèle** à l’axe : ressort par le foyer image F′.
3. Par le foyer objet F : ressort parallèle.

**Grandissement γ = A′B′ ÷ AB = OA′ ÷ OA**, négatif si l’image est renversée.

::: L’œil réduit
? Un arbre de 5,0 m à 25 m. L’image se forme à 17 mm de la lentille. Taille de l’image ?
17 ÷ 25 000 = 0,00068
0,00068 × 5 000 mm = 3,4
= 3,4 mm, renversée : le cerveau remet le monde à l’endroit.
:::

## Vérifie ta copie
- T en secondes avant de calculer f.
- Angle avec la normale, **pas** avec la surface.
- De l’air vers l’eau, le rayon se **rapproche** de la normale. Dans l’autre sens, il s’en éloigne.
- Un spectre « de raies » : quelques couleurs sur fond noir, pas un arc-en-ciel rayé.

## Accordeur maison
Remplis cinq verres identiques, de plus en plus. Frappe-les, mesure la fréquence avec une application gratuite (Phyphox). Trace f selon la hauteur d’eau. Comment obtenir un *la* à 440 Hz ?
