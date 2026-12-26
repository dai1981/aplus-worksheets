## Du cercle à la vague
Fais tourner le point M sur le cercle et note sa hauteur à chaque instant : tu dessines la courbe du sinus. Note son abscisse : celle du cosinus.

!fn -4 7 -2 2 1 1 sin(x) ~cos(x) | Trait plein : sin. Pointillés : cos. La même vague, décalée de {π/2}, soit environ 1,57.

## Trois propriétés lisibles sur le cercle
| Propriété | cos | sin |
| période | 2π | 2π |
| parité | paire | impaire |
| valeurs | entre −1 et 1 | entre −1 et 1 |

- cos(−x) = cos x : deux points symétriques par rapport à l’axe horizontal ont la même abscisse.
- sin(−x) = −sin x : leurs hauteurs sont opposées.

Conséquence pratique : étudie sur [0 ; π], complète par symétrie, puis répète la courbe tous les 2π.

## Angles associés
| Angle | cos | sin |
| π − x | −cos x | sin x |
| π + x | −cos x | −sin x |
| {π//2} − x | sin x | cos x |

Ne les apprends pas : dessine x petit, place l’angle associé, lis. Dix secondes, zéro erreur.

::: cos x = 0,8. Que vaut sin({π//2} − x) + cos(π − x) ?
? Utilise le tableau.
sin({π//2} − x) = cos x = 0,8
cos(π − x) = −0,8
= 0
:::

## Résoudre cos x = a
::: cos x = −{√2//2} dans ]−π ; π]
? Combien de solutions ?
On trace la verticale d’abscisse −{√2//2} : deux points
= S = &#123;−{3π//4} ; {3π//4}&#125;
:::

::: sin x = {1/2} dans [0 ; 2π[
? Résous.
On trace l’horizontale de hauteur {1//2} : deux points
{π//6} et π − {π//6}
= S = &#123;{π//6} ; {5π//6}&#125;
:::

Pour cos : deux solutions **opposées**. Pour sin : deux solutions de somme π. Pense « verticale » et « horizontale ».

## Amplitude et position moyenne
f(x) = 4 sin x + 1 : comme sin x va de −1 à 1, f(x) va de −3 à 5. Le nombre 4 est l’**amplitude**, 1 la valeur moyenne. Encadre toujours par étapes : −1 ≤ sin x ≤ 1, −4 ≤ 4 sin x ≤ 4, −3 ≤ f(x) ≤ 5.

## Changer la période
g(x) = sin(2x) fait deux vagues là où sin n’en fait qu’une : sa période est π. Vérifie : g(x + π) = sin(2x + 2π) = sin(2x). En physique, sin({2π//T} × t) a pour période T.

## Montrer une parité
f(x) = x sin x : f(−x) = (−x)(−sin x) = x sin x. Paire. f(x) = x + cos x : f(−x) = −x + cos x, ni f(x) ni −f(x). Ni l’une ni l’autre. Un contre-exemple chiffré suffit : f({π//2}) et f(−{π//2}).

## Et les dérivées ?
sin′ = cos et cos′ = −sin arrivent en terminale. Tu peux déjà le deviner : là où la courbe du sinus est horizontale, en {π//2}, le cosinus vaut 0.

## Les marées
Le niveau de la mer à Saint-Malo se modélise, un jour donné, par h(t) = 6,5 + 4,5 cos(0,5t), t en heures après la pleine mer. Hauteur maximale 11 m, minimale 2 m, période {2π//0,5} = 4π ≈ 12,6 h. (Valeurs simplifiées ; l’amplitude réelle change chaque jour.) Résoudre h(t) > 8 donne les heures où un bateau peut entrer.

## Ta journée en sinus
Cherche les heures de lever et de coucher du soleil dans ta ville le 21 de chaque mois. Calcule les 12 durées du jour, en heures décimales, et trace-les. Quelle belle vague ! Valeur moyenne : environ 12 h. Amplitude : environ 4 h à Paris, moins à Marseille, presque rien en Guyane. Période : 12 mois. Écris la formule. Pourquoi l’amplitude grandit-elle vers le nord ?
