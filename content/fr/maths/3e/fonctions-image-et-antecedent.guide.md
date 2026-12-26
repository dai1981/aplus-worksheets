## Une machine qui ne se contredit jamais
On entre un nombre, il en sort **un seul**. Voilà une fonction. On écrit f : x ↦ x² − 3x, ou f(x) = x² − 3x.

!flow 5 ; f ; 10 | f(5) = 25 − 15 = 10. On dit : 10 est l’image de 5, et 5 est un antécédent de 10.

| Phrase | Écriture |
| l’image de 5 est 10 | f(5) = 10 |
| 5 est un antécédent de 10 | f(5) = 10 |

La même égalité se lit dans les deux sens. L’**image** est à droite du signe =, l’antécédent est dans la parenthèse.

## Calculer une image
::: f(x) = x² − 3x ; image de −4
? Calcule.
f(−4) = (−4)² − 3 × (−4)
16 + 12
= 28
:::

Je remplace **chaque** x, avec des parenthèses.

## Chercher des antécédents
::: g(x) = 2x − 9 ; antécédents de 7
? On cherche x tel que g(x) = 7.
2x − 9 = 7
2x = 16
= x = 8
:::

Chercher un antécédent, c’est résoudre une équation. Il peut y en avoir zéro, un, deux ou plus. Pour h(x) = x² : 16 a deux antécédents, 4 et −4 ; −3 n’en a aucun.

## Lire sur une courbe
!fn -3 4 -4 6 1 2 x^2-x-2 .A,3,4 .B,-2,4 .C,1,-2 | Courbe de f(x) = x² − x − 2.

- **Image de 3** : je pars de 3 sur l’axe horizontal, je monte, je lis 4.
- **Antécédents de 4** : je pars de 4 sur l’axe vertical, je vais à gauche et à droite : −2 et 3.
- f(1) = −2 : le point (1 ; −2) est sur la courbe.

Un point (a ; b) est sur la courbe exactement quand f(a) = b.

## Lire dans un tableau
| x | −2 | −1 | 0 | 1 | 2 |
| h(x) | 5 | 2 | 1 | 2 | 5 |

Image de 2 : je cherche 2 dans la **première** ligne, je lis 5. Antécédents de 2 : je cherche 2 dans la **seconde** ligne, je lis −1 et 1. Le tableau ne montre pas forcément tous les antécédents.

## Ce qui n’est pas une fonction
Une courbe en forme de cercle : pour x = 0, deux hauteurs. La machine donnerait deux résultats. Test : aucune droite verticale ne doit couper la courbe plus d’une fois.

## Un modèle a ses limites
La hauteur d’une balle lâchée de 20 m : h(t) = 20 − 5t². h(1) = 15 m. h(2) = 0 : elle touche le sol. h(4) = −60 : le calcul est juste, mais il n’a **aucun sens** physique. La formule ne vaut que pour t entre 0 et 2.

## Au brevet, avec un tableur
En B1, on lit −2 ; en B2, la formule `=B1^2-3*B1`. Recopiée vers la droite, elle donne le tableau de valeurs. Question fréquente : « Quelle formule a été saisie en B2 ? » N’oublie pas le signe = ni le nom de la cellule, et jamais « x ».

## La boîte sans couvercle
Prends une feuille carrée de 20 cm. Découpe un petit carré de côté x à chaque coin, replie : tu obtiens une boîte de volume V(x) = x(20 − 2x)². Calcule V(1), V(2), V(3), V(4), V(5). Trace la courbe. Où est le maximum ? Un peu après 3 cm. Fabrique la meilleure boîte et remplis-la. Tu viens de résoudre un problème d’**optimisation**, sujet central du lycée.
