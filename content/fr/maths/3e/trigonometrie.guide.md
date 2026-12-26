## Des rapports qui ne dépendent que de l’angle
Dessine deux triangles rectangles, un petit et un grand, avec le même angle de 35°. Mesure et divise le côté opposé par l’hypoténuse : environ 0,57 dans les deux. C’est Thalès qui l’explique, et cela mérite un nom : le **sinus** de 35°.

!pic fr_trig | Depuis l’angle étudié, on nomme les trois côtés.

## Nommer les côtés
1. L’**hypoténuse** : en face de l’angle droit.
2. Le côté **opposé** : en face de l’angle étudié.
3. Le côté **adjacent** : celui qui reste, il touche l’angle étudié.

Si tu changes d’angle, opposé et adjacent s’échangent. L’hypoténuse, jamais.

| Rapport | Formule | Mémo |
| cosinus | adjacent ÷ hypoténuse | CAH |
| sinus | opposé ÷ hypoténuse | SOH |
| tangente | opposé ÷ adjacent | TOA |

« SOH CAH TOA » : dis ces trois mots à voix haute, ils se retiennent comme une comptine.

## Choisir la bonne formule
Demande : qu’est-ce que je connais ? qu’est-ce que je cherche ? Raye le côté dont on ne parle pas.

::: UVW rectangle en U, angle en V de 40°, VW = 12 cm
? Calcule UW.
UW est opposé à V, VW est l’hypoténuse : sinus
sin 40° = UW ÷ 12
UW = 12 × sin 40°
= Environ 7,7 cm
:::

::: IJK rectangle en I, angle en J de 50°, IK = 9 cm
? Calcule l’hypoténuse JK.
sin 50° = 9 ÷ JK
JK = 9 ÷ sin 50°
= Environ 11,7 cm
:::

L’inconnue est tantôt en haut (on multiplie), tantôt en bas (on divise). Contrôle : l’hypoténuse doit rester la plus longue.

## Trouver un angle
::: PQR rectangle en P, PQ = 5 cm, PR = 9 cm
? Calcule l’angle en Q.
Opposé 9, adjacent 5 : tangente
tan Q = 9 ÷ 5 = 1,8
Touche arctan (ou tan⁻¹)
= Environ 61°
:::

## Deux vérifications de machine
- Mode **degrés** : cos 60° doit afficher 0,5.
- Un cosinus ou un sinus d’angle aigu est toujours entre 0 et 1. « Erreur » après arcsin 1,3 ? Tu as inversé la fraction.

## Deux relations à démontrer
Dans un triangle ABC rectangle en A, d’hypoténuse c et de côtés a (opposé) et b (adjacent) :

(cos)² + (sin)² = {b²/c²} + {a²/c²} = {c²/c²} = 1. C’est **Pythagore** déguisé.

Et sin ÷ cos = {a/c} ÷ {b/c} = {a/b} = tan.

## Deux angles d’un même triangle
L’opposé de l’un est l’adjacent de l’autre. Donc sin 35° = cos 55°. Pour deux angles dont la somme vaut 90°, sinus et cosinus s’échangent.

## Problème : une échelle
> Une échelle de 6 m fait un angle de 75° avec le sol. À quelle hauteur arrive-t-elle ?

6 × sin 75° ≈ 5,8 m. Et son pied est à 6 × cos 75° ≈ 1,55 m du mur. Le conseil de sécurité « un quart de la longueur » vient de là : cos 75° ≈ 0,26.

## Le théodolite en carton
Fixe un rapporteur sur une paille et un fil lesté au centre. Vise le sommet d’un clocher ; le fil indique l’angle. Mesure ta distance au pied, 40 m par exemple, et l’angle, 32°. Hauteur : 40 × tan 32° ≈ 25 m, plus la hauteur de tes yeux ! Compare avec la vraie valeur. Un degré d’erreur change le résultat de près d’un mètre : voilà pourquoi les géomètres soignent tant leurs appareils.
