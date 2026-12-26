## Des ombres et une pyramide
On raconte que Thalès a mesuré une pyramide sans y monter : il a comparé son ombre à celle d’un bâton. Les rayons du Soleil sont parallèles, les deux triangles ont la même forme, leurs côtés sont **proportionnels**.

!draw 340 180 ; p H+G 30,150 300,150 230,20 ; - 130,85 265,85 R 3 ; t 232 16 "A" 16 D ; t 18 164 "B" 16 D ; t 312 164 "C" 16 D ; t 118 78 "M" 16 R ; t 280 84 "N" 16 R | Triangles emboîtés : (MN) est parallèle à (BC).

## Écrire les rapports sans se tromper
Les points A, M, B sont alignés, les points A, N, C aussi, et (MN) // (BC). Alors :

{AM/AB} = {AN/AC} = {MN/BC}

En haut, les côtés du **petit** triangle AMN. En bas, ceux du grand triangle ABC. Les lettres se correspondent : M avec B, N avec C, et A reste.

| Correct | À éviter |
| {AM/AB} | {AM/MB} |
| {MN/BC} | {AM/BC} |

MB n’est un côté d’aucun des deux triangles.

## Calculer
::: AM = 4, AB = 10, BC = 15 ; (MN) // (BC)
? Calcule MN.
**D’après le théorème de Thalès** : {4/10} = {MN/15}
MN = 15 × 4 ÷ 10
= 6
:::

Contrôle : MN doit être plus petit que BC, dans le même rapport 0,4.

## Le papillon
!draw 340 185 ; p H+G 100,30 190,30 160,75 ; p Y+O 160,75 280,165 100,165 ; t 88 26 "M" 16 G ; t 204 26 "N" 16 G ; t 184 80 "A" 16 D ; t 296 176 "B" 16 O ; t 84 176 "C" 16 O | A est entre les deux triangles : (MB) et (NC) se coupent en A, et (MN) // (BC).

Les mêmes rapports sont valables. Seule la figure change : cherche toujours le point commun, puis associe M à B et N à C.

## Prouver un parallélisme
::: S, K, T alignés dans cet ordre, S, L, U aussi. SK = 3, ST = 5, SL = 10,8, SU = 18
? (KL) // (TU) ?
{SK/ST} = {3/5} = 0,6
{SL/SU} = 10,8 ÷ 18 = 0,6
Les rapports sont égaux et les points sont alignés dans le même ordre
= D’après la réciproque du théorème de Thalès, (KL) // (TU)
:::

Si les rapports diffèrent, on conclut avec la **contraposée** : les droites ne sont pas parallèles. Calcule les deux rapports séparément, en valeur exacte : 0,33 n’est pas {1/3}.

## Agrandissement
Le triangle ABC est un agrandissement de AMN, de rapport k = AB ÷ AM. Les longueurs sont multipliées par k, les angles sont conservés, l’aire est multipliée par k². Avec k = 2,5, l’aire est multipliée par 6,25.

## Partager un segment sans mesurer
Pour couper [AB] en 7 parts égales : trace une demi-droite depuis A, reporte 7 fois la même ouverture de compas, joins le dernier point à B, puis mène des **parallèles**. Thalès garantit l’égalité, même si AB mesure 10 cm et que 10 ÷ 7 ne tombe pas juste.

## Un problème de brevet
> Gabriel mesure 1,70 m. Il se place à 2 m du sommet de l’ombre d’un arbre, dont l’ombre totale mesure 12 m. L’extrémité des deux ombres coïncide.

Gabriel et l’arbre sont perpendiculaires au sol, donc parallèles **entre eux** : écris cette phrase avant Thalès. {2/12} = {1,7//h}, donc h = 1,7 × 6 = 10,2 m.

## Mesurer un immeuble
Par beau temps, plante un bâton de 1 m, mesure son ombre, puis celle d’un immeuble au même moment. Bâton : ombre 0,8 m. Immeuble : ombre 14,4 m. Hauteur : 14,4 ÷ 0,8 = 18 m. Recommence une heure plus tard : les ombres ont changé, le résultat non. Compare avec le nombre d’étages, environ 3 m chacun. Vingt-six siècles plus tard, la méthode de Thalès n’a pas pris une ride.
