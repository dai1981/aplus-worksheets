## Un toboggan pour comprendre
Imagine un parc aquatique. Une pompe monte l’eau, elle descend par des toboggans, revient à la pompe.

| Parc aquatique | Circuit | Grandeur |
| hauteur de la tour | générateur | **tension** U, en volts |
| eau qui passe chaque seconde | courant | **intensité** I, en ampères |
| toboggan étroit | conducteur ohmique | **résistance** R, en ohms |

Plus la tour est haute, plus l’eau file. Plus le tuyau est étroit, moins il en passe. L’image a ses limites, mais elle aide à ne plus confondre U et I.

## Brancher sans griller l’appareil
!draw 360 200 ; - 40,60 100,60 K 3 ; r 100 46 70 28 W+K 2 ; - 170,60 320,60 K 3 ; - 40,60 40,160 K 3 ; - 320,60 320,160 K 3 ; o 250 60 16 W+B ; t 250 60 "A" 15 B ; - 40,160 166,160 K 3 ; - 166,142 166,178 K 3 ; - 178,150 178,170 K 7 ; - 178,160 320,160 K 3 ; - 80,60 80,110 K 2 ; - 80,110 119,110 K 2 ; o 135 110 16 W+O ; t 135 110 "V" 15 O ; - 151,110 190,110 K 2 ; - 190,110 190,60 K 2 ; t 135 34 "R" 15 K ; t 254 32 "en série" 13 B ; t 238 114 "en dérivation" 13 O | L’ampèremètre est sur la route. Le voltmètre est posé sur les deux bornes du dipôle.

Avec un multimètre, on commence par le **plus grand calibre**, puis on descend jusqu’à celui qui est juste au-dessus de la valeur. Un affichage négatif ? Les deux fils sont inversés, rien de grave.

## Les quatre lois à connaître
| | En série | En dérivation |
| intensité | la même partout | I = I₁ + I₂ |
| tension | U = U₁ + U₂ | la même pour chaque branche |

::: Avec 9 V
? Une pile de 9 V alimente en série une DEL (2 V à ses bornes) et une résistance. Tension aux bornes de la résistance ?
U = U(DEL) + U(R)
9 − 2 = 7
= 7 V
:::

::: Deux branches
? Le générateur débite 450 mA. La première branche en prend 280. Et la seconde ?
450 − 280 = 170
= 170 mA
:::

## La loi d’Ohm : U = R × I
On augmente la tension aux bornes d’un conducteur ohmique et on note l’intensité.

| U (V) | 0 | 2 | 4 | 6 | 8 |
| I (mA) | 0 | 20 | 40 | 60 | 80 |

Double la tension, l’intensité double : c’est une **proportionnalité**. Le quotient U ÷ I est toujours le même : 2 ÷ 0,020 = **100 Ω**. Le graphique est une droite passant par l’origine.

!fn 0 100 0 10 20 2 0.1*x | Caractéristique du conducteur : U (V) selon I (mA).

Pour une lampe, la courbe se penche : son filament chauffe et sa résistance change. Elle ne suit pas la loi d’Ohm.

**L’erreur numéro 1** : laisser I en milliampères. 1 mA = 0,001 A.

::: Protéger la DEL
? Suite du premier problème : on veut 20 mA. Quelle résistance choisir ?
I = 0,020 A et U(R) = 7 V
R = 7 ÷ 0,020 = 350
= 350 Ω
:::

## Lire les anneaux
Sur les petites résistances, des couleurs codent la valeur : noir 0, marron 1, rouge 2, orange 3, jaune 4, vert 5, bleu 6, violet 7, gris 8, blanc 9. Les deux premiers anneaux sont des chiffres, le troisième le nombre de zéros. *Jaune, violet, marron* : 4, 7, un zéro → **470 Ω**.

## Ordres de grandeur
Pile ronde 1,5 V ; port USB 5 V ; prise 230 V ; ligne à très haute tension 400 000 V. DEL 20 mA ; phare de voiture 5 A ; plaque de cuisson 30 A. Au-delà d’environ **30 mA** traversant le corps, le cœur peut se dérégler : c’est le seuil des disjoncteurs différentiels.

## Vocabulaire précis
On dit la tension « **aux bornes** » d’un dipôle, l’intensité « **du courant qui traverse** » le dipôle. « La tension qui passe dans la lampe » n’a pas de sens.

Et le courant ne s’use pas : ce que la lampe utilise, c’est de l’**énergie**.

## Un simulateur gratuit
Le simulateur *PhET* « Circuit Construction Kit » existe en français. Monte une pile de 9 V et une résistance. Fais varier R de 10 à 100 Ω par pas de 10, note I, puis calcule R × I sur chaque ligne. Que remarques-tu ?
