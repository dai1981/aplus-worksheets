## Le trésor de Tycho
Pendant vingt ans, à l’œil nu, Tycho Brahe note la position de Mars. À sa mort, en 1601, Kepler hérite des carnets. Il essaie des cercles. Écart : 8 minutes d’arc, un quart de la Lune. N’importe qui aurait accusé la mesure. Kepler accuse la **théorie**… et trouve l’ellipse.

## Trois lois
!draw 360 200 ; e 180 100 140 80 none+K 0 ; o 266 100 14 #f2b632+K ; t 266 72 "Soleil" 12 K ; o 94 100 4 S ; t 94 80 "autre foyer" 11 S ; p #a9c4ee+B 266,100 316,82 320,100 316,118 ; p #a9c4ee+B 266,100 42,86 40,100 42,114 ; o 320 100 7 G+K ; t 180 192 "aires balayées égales" 13 B ; t 180 134 "vite près du Soleil, lentement loin" 12 K | 1re et 2e lois sur une même figure (très aplatie pour mieux voir).

1. **Orbites** : une ellipse, le Soleil à un foyer.
2. **Aires** : le segment Soleil-planète balaie des aires égales en des durées égales.
3. **Périodes** : **T² ÷ a³ = constante** pour tous les corps qui tournent autour du même astre.

## Newton explique Kepler
On étudie un satellite en orbite **circulaire** de rayon r, dans le référentiel géocentrique. Une seule force, la gravitation.

2e loi : m × a = G M m ÷ r², dirigée vers le centre.
Frenet : a = v² ÷ r, et dv ÷ dt = 0 : le mouvement est donc **uniforme**.

On identifie : v² ÷ r = G M ÷ r², soit **v = √(G M ÷ r)**. La masse du satellite a disparu !

Puis T = 2π r ÷ v donne **T² ÷ r³ = 4π² ÷ (G M)**. Cette démonstration tombe souvent au bac : apprends à la refaire sans modèle.

## r n’est pas h
::: La station spatiale
? h = 400 km, R(Terre) = 6 370 km, G M = 3,99 × 10¹⁴ m³/s². Vitesse et période ?
r = 6 370 + 400 = 6 770 km = 6,77 × 10⁶ m
v = √(3,99 × 10¹⁴ ÷ (6,77 × 10⁶)) ≈ 7 677 m/s
T = 2π × 6,77 × 10⁶ ÷ 7 677 ≈ 5 541 s
= 7,7 km/s et 92 min : seize levers de Soleil par jour
:::

::: Le satellite géostationnaire
? T = 86 164 s (un jour sidéral). Altitude ?
r³ = 3,99 × 10¹⁴ × 86 164² ÷ (4π²) ≈ 7,50 × 10²²
r ≈ 4,22 × 10⁷ m = 42 200 km
42 200 − 6 370 = 35 830
= environ 35 800 km
:::

Trois conditions pour paraître immobile : orbite dans le plan de l’**équateur**, même **sens** que la Terre, T d’un jour **sidéral**. Donc aucun géostationnaire au-dessus de Paris !

## Peser une planète
Il suffit d’une lune.

::: La masse de Jupiter
? Europe : r = 6,71 × 10⁸ m, T = 3,07 × 10⁵ s. G = 6,67 × 10⁻¹¹. Masse de Jupiter ?
M = 4π² r³ ÷ (G T²)
Numérateur : 39,5 × 3,02 × 10²⁶ ≈ 1,19 × 10²⁸
Dénominateur : 6,67 × 10⁻¹¹ × 9,42 × 10¹⁰ ≈ 6,29
1,19 × 10²⁸ ÷ 6,29 ≈ 1,9 × 10²⁷
= 1,9 × 10²⁷ kg, environ 318 Terres
:::

## Vérifier la 3e loi par le calcul
```py
planetes = {
    "Vénus": (0.723, 0.615),
    "Mars": (1.524, 1.881),
    "Jupiter": (5.203, 11.86),
}
for nom in planetes:
    a, T = planetes[nom]
    print(nom, round(T**2 / a**3, 2))
---
Vénus 1.0
Mars 1.0
Jupiter 1.0
```

Avec a en unités astronomiques et T en années, la constante vaut 1 pour le Soleil. Pour les lunes de Jupiter, elle serait différente.

## Contresens
- « Plus haut, donc plus vite. » Non : v diminue comme 1 ÷ √r.
- « Uniforme, donc accélération nulle. » Le vecteur vitesse tourne.
- Appliquer la constante du Soleil à un satellite de la Terre.
- Garder r en kilomètres dans G M ÷ r.

## Suivre Jupiter
Avec des jumelles stabilisées, note chaque soir la position des quatre lunes galiléennes. Au bout de trois semaines, estime la période de Callisto et celle de Ganymède. Compare le rapport des périodes à celui prévu par Kepler (r = 1,88 et 1,07 million de km).
