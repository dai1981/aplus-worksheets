## Pourquoi plier les genoux
Tu sautes d’un muret. Jambes raides, le choc est violent. Genoux pliés, tu ne sens presque rien. Ta vitesse passe de 4 m/s à 0 dans les deux cas. Ce qui change, c’est la **durée**.

::: Atterrir
? Masse 60 kg, vitesse 4,0 m/s. Somme des forces moyenne pour un arrêt en 0,02 s ? en 0,30 s ?
60 × 4,0 ÷ 0,02 = 12 000 N
60 × 4,0 ÷ 0,30 = 800 N
= 15 fois moins en pliant les genoux
:::

## La relation de l’année
**m × Δv ≈ ΣF × Δt** (en vecteurs)

| Symbole | Signification |
| Δv | variation du **vecteur** vitesse entre deux instants voisins |
| ΣF | somme des forces |
| Δt | courte durée |

Trois informations : Δv a la **direction** de ΣF, le **sens** de ΣF, et une valeur proportionnelle à ΣF, inversement proportionnelle à m. En terminale, Δv ÷ Δt deviendra l’**accélération**.

## Construire Δv
!draw 360 200 ; o 40 150 5 K ; o 110 90 5 K ; o 190 60 5 K ; ~ 40,150 110,90 S 2 ; ~ 110,90 190,60 S 2 ; > 40,150 84,112 B ; > 110,90 164,70 G ; t 46 114 "v₁" 15 B ; t 130 62 "v₂" 15 G ; > 236,150 290,130 G ; > 236,150 280,112 B ; > 280,112 290,128 R ; t 318 114 "Δv" 16 R ; t 270 152 "v₂" 15 G ; t 244 116 "v₁" 15 B ; t 100 184 "trajectoire" 13 K ; t 276 184 "même origine" 13 K | On reporte v₁ et v₂ depuis le même point. Δv va de la pointe de v₁ à la pointe de v₂.

La faute classique : soustraire les **valeurs**. Une voiture qui tourne à 50 km/h constants a une variation de valeur nulle, mais Δv n’est **pas** nul.

## Lire le mouvement dans les forces
| ΣF par rapport à v | Mouvement |
| nulle | rectiligne uniforme ou repos |
| même sens | accéléré |
| sens opposé | ralenti |
| perpendiculaire | il **tourne** |

::: Le satellite
? Un satellite en orbite circulaire a une vitesse de valeur constante. Où pointe Δv ?
Seule force : la gravitation, vers le centre de la Terre.
= Vers le centre. Il tombe sans cesse… à côté de la Terre.
:::

## Le rôle de la masse
::: Lancer de médecine-ball
? La même force totale de 90 N pendant 0,20 s pousse une balle de 0,45 kg puis un ballon lesté de 3,0 kg, au repos. Vitesses ?
90 × 0,20 = 18
18 ÷ 0,45 = 40 m/s
18 ÷ 3,0 = 6 m/s
= 40 m/s et 6 m/s
:::

## Exploiter un pointage avec Python
```py
m = 0.60
dt = 0.040
y = [0.000, 0.110, 0.204, 0.282, 0.345]

v = []
for i in range(4):
    v.append((y[i+1] - y[i]) / dt)

for i in range(3):
    f = m * (v[i+1] - v[i]) / dt
    print(round(f, 1), "N")
---
-6.0 N
-6.0 N
-5.6 N
```

Un ballon de 0,60 kg lancé vers le haut. La somme des forces vaut environ −6 N à chaque instant : c’est son poids (0,60 × 9,8 ≈ 5,9 N), vers le **bas**, pendant toute la montée. Les petits écarts viennent du pointage.

## La méthode complète
1. Système, référentiel supposé galiléen.
2. Bilan des forces, schéma.
3. ΣF, puis direction de Δv.
4. Application numérique, avec Δt en secondes.
5. Critique : l’ordre de grandeur est-il réaliste ?

## Questions pièges
- *Au sommet d’un lancer vertical, ΣF est-elle nulle ?* Non : v = 0, mais le poids agit.
- *Le ballon garde-t-il la force du lanceur ?* Non, dès qu’il quitte la main.
- *La ceinture te pousse-t-elle vers l’avant au freinage ?* Non, vers l’**arrière**.

## L’œuf survivant
Emballe un œuf cru pour une chute de 3 m avec du carton, des pailles, du ruban. Avant l’essai, estime la vitesse d’arrivée (environ 7,7 m/s) et la durée d’arrêt visée. Calcule la force. Quelle amélioration allonge le plus Δt ?
