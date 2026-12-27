## Le tir de basket
Un panier à trois points : 6,75 m, cercle à 3,05 m. Trop plat, le ballon touche le devant du cercle. Trop haut, il faut une vitesse énorme. Entre les deux, il existe une famille de trajectoires parfaites. Tu vas savoir les calculer.

## Position, vitesse, accélération
v = dOM ÷ dt, **a = dv ÷ dt**, coordonnée par coordonnée.

| Mouvement | Accélération |
| rectiligne uniforme | nulle |
| rectiligne uniformément varié | constante, sur la droite |
| circulaire uniforme | **vers le centre**, a = v² ÷ R |

Dans le repère de **Frenet** : a = (dv ÷ dt) sur la tangente + (v² ÷ R) sur la normale.

::: Un virage de Formule 1
? 216 km/h dans un virage de 90 m de rayon. Accélération, en nombre de g ?
216 ÷ 3,6 = 60 m/s
60² ÷ 90 = 40 m/s²
40 ÷ 9,8 ≈ 4,1
= environ 4 g, vers l’intérieur du virage
:::

## Les trois lois
1. **Inertie** : dans un référentiel **galiléen**, si ΣF = 0, le centre de masse a un mouvement rectiligne uniforme (ou reste immobile).
2. **ΣF = m × a**.
3. **Actions réciproques** : F(A→B) = −F(B→A).

## La méthode en cinq lignes
!steps Système et référentiel ; Forces : ici le poids seul ; 2e loi : a = g ; Primitives avec conditions initiales ; Trajectoire : on élimine t | Toujours la même partition.

Pour un projectile lancé de l’origine avec v₀ et l’angle α (axe y vers le haut) :

| | Horizontal | Vertical |
| a | 0 | −g |
| v | v₀ cos α | −g t + v₀ sin α |
| position | v₀ cos α × t | −½ g t² + v₀ sin α × t |

Trajectoire : **y = −g x² ÷ (2 v₀² cos² α) + x tan α** : une parabole.

!fn 0 45 0 20 5 4 0.577*x-0.01633*x^2@0:35.4 1*x-0.0245*x^2@0:40.9 1.732*x-0.049*x^2@0:35.4 | Même vitesse 20 m/s, angles de 30° (la plus basse), 45° et 60°. 30° et 60° ont la **même portée**.

::: Marquer le panier
? Tir à 2,05 m de hauteur, α = 45°, v₀ = 9,1 m/s, g = 9,8. À x = 6,75 m, à quelle hauteur est le ballon ?
Le carré de cos α vaut 0,5 ; 2 × 9,1² × 0,5 ≈ 82,8
9,8 × 6,75² ÷ 82,8 ≈ 5,39
2,05 + 6,75 − 5,39 = 3,41
= 3,41 m : un peu trop haut, le ballon tape derrière le cercle
:::

Au **sommet** : la composante verticale de v s’annule, mais a = g reste. Portée : deuxième annulation de y.

## Dans un champ électrique
Une particule de charge q entre dans un condensateur plan : a = q × E ÷ m, constante. Mêmes équations, même parabole ! On néglige le poids : pour un électron, il est environ cent mille milliards de fois plus petit.

::: Canon à électrons
? Un électron au repos est accéléré par une tension de 2,0 kV. Vitesse de sortie ? (e = 1,6 × 10⁻¹⁹ C, m = 9,1 × 10⁻³¹ kg)
½ m v² = e U
v² = 2 × 1,6 × 10⁻¹⁹ × 2 000 ÷ (9,1 × 10⁻³¹) ≈ 7,0 × 10¹⁴
= v ≈ 2,7 × 10⁷ m/s, environ 9 % de la vitesse de la lumière
:::

## L’énergie en contrôle
Sans frottement, Em est constante : vérifie ta vitesse d’impact avec ½ v² + g y. Si les deux méthodes divergent, cherche l’erreur de signe.

## Copies à éviter
- Oublier de préciser l’orientation de l’axe : le signe de g en dépend.
- Mettre v₀ dans les deux composantes sans cos ni sin.
- « a = 0 au sommet ».
- Constante d’intégration oubliée : hauteur initiale !

## À toi de jouer
Reprends le tir : quelle vitesse v₀ faut-il pour passer exactement à 3,05 m ? Résous l’équation, puis simule les trajectoires dans un tableur en faisant varier α de 40° à 60°. Quel angle demande la plus petite vitesse ?
