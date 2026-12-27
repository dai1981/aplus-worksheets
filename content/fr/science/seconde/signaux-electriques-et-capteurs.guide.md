## Un thermomètre sans mercure
L’imprimante 3D du lycée surveille sa buse, chauffée à 210 °C. Pas de mercure, pas d’aiguille : une perle de deux millimètres dont la **résistance** change avec la température. Un microcontrôleur mesure une tension, calcule, affiche.

*Grandeur physique → capteur → tension → calcul* : ce chapitre suit cette chaîne.

## Les deux lois de Kirchhoff
**Nœuds** : somme des intensités qui arrivent = somme de celles qui repartent.

**Mailles** : le long d’une boucle, la somme algébrique des tensions est nulle.

!draw 360 190 ; - 60,40 300,40 K 3 ; - 60,40 60,150 K 3 ; - 300,40 300,150 K 3 ; - 60,150 300,150 K 3 ; o 60 95 20 W+K ; t 60 95 "G" 15 K ; r 136 30 60 20 W+K 2 ; r 290 72 20 50 W+K 2 ; t 166 18 "R₁" 14 K ; t 330 98 "R₂" 14 K ; > 24,124 24,66 R ; t 24 146 "9,0 V" 13 R ; > 204,66 130,66 B ; t 166 82 "U₁" 14 B ; > 272,124 272,72 B ; t 248 100 "U₂" 14 B | Une flèche tension pointe vers le potentiel le plus haut. Ici : 9,0 = U₁ + U₂.

::: Une maille
? R₁ = 330 Ω, R₂ = 120 Ω. Quelle intensité ? Quelles tensions ?
9,0 = (330 + 120) × I, donc I = 9,0 ÷ 450 = 0,020 A
U₁ = 330 × 0,020 = 6,6 V et U₂ = 120 × 0,020 = 2,4 V
= 20 mA ; 6,6 V et 2,4 V (total : 9,0 V, vérifié)
:::

## Caractéristique d’un dipôle
C’est la courbe U selon I (ou I selon U : **lis les axes**). Droite par l’origine : loi d’Ohm, U = R × I. La pente vaut R si U est en ordonnée.

Pour trouver le courant d’un circuit réel, on trace sur le même graphique les caractéristiques du générateur et du récepteur : leur intersection est le **point de fonctionnement**.

!fn 0 150 0 10 50 2 0.06*x 9-0.03*x | U (V) selon I (mA) : résistance de 60 Ω (montante) et pile réelle (descendante). Elles se croisent à 100 mA, 6 V.

## Trois capteurs résistifs
| Capteur | Grandeur | Quand elle augmente… |
| photorésistance | éclairement | R diminue |
| thermistance CTN | température | R diminue |
| jauge de contrainte | étirement | R augmente |

## Étalonner, puis mesurer
On relève la résistance pour des températures connues :

!trend 0 5 20 0:16.3 10:9.9 20:6.2 30:4.0 40:2.7 | Une thermistance CTN : résistance en kΩ selon la température en °C.

::: Lire la courbe
? Dans une pièce, on mesure 5,0 kΩ. Quelle température, à peu près ?
5,0 est entre 6,2 (20 °C) et 4,0 (30 °C).
(6,2 − 5,0) ÷ (6,2 − 4,0) ≈ 0,55
= environ 25 °C
:::

La courbe n’étant pas une droite, l’interpolation est approximative : on resserre les points autour de la zone utile.

## Le microcontrôleur ne lit que des tensions
D’où l’astuce du **diviseur** : on met le capteur en série avec une résistance fixe et on mesure la tension aux bornes de l’une des deux.

```py
def resistance(u):
    i = (5.0 - u) / 10000
    return u / i

for u in [2.5, 1.0]:
    r = resistance(u)
    print(u, "V ->", round(r), "ohms")
---
2.5 V -> 10000 ohms
1.0 V -> 2500 ohms
```

Ici, l’alimentation est de 5 V et la résistance fixe de 10 000 Ω. Relis la première ligne : *loi des mailles*, puis *loi d’Ohm*. La deuxième : encore la loi d’Ohm. Le programme n’est que le cours, écrit autrement.

## Multimètre : gestes sûrs
- Ampèremètre **en série** : borne mA et COM. Branché en dérivation sur la pile, il grille.
- Voltmètre **en dérivation** : bornes V et COM.
- Ohmmètre : dipôle **débranché**.

## Erreurs relevées en TP
- « R = pente » alors que I est en ordonnée : la pente vaut alors 1 ÷ R.
- 20 mA écrits 20 dans U = R × I.
- « La lampe est ohmique » : sa caractéristique est courbe.

## Projet : l’arrosage intelligent
Imagine un capteur d’humidité dont la résistance vaut 40 kΩ en terre sèche et 5 kΩ en terre humide. Dessine le diviseur (alimentation 5 V, résistance fixe 10 kΩ). Calcule la tension dans les deux cas. Choisis le seuil où la pompe démarre et écris la condition en Python.
