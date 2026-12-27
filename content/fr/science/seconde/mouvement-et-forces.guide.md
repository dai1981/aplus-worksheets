## Le palet de curling
La joueuse lâche la pierre. Plus personne ne la touche. Elle glisse pourtant sur 28 mètres. « Quelle force la fait avancer ? » demande un spectateur. **Aucune !**

C’est l’idée la plus difficile de l’année, et la plus belle : un mouvement n’a pas besoin de force pour continuer. Il en faut une pour **changer**.

## Le référentiel, toujours en premier
| Référentiel | Idéal pour… |
| terrestre | une balle, une voiture |
| géocentrique | un satellite, la Lune |
| héliocentrique | les planètes |

Écris-le dans la première phrase de ta copie. Le satellite géostationnaire est **immobile** dans le premier et **circulaire** dans le deuxième.

## Du point au vecteur vitesse
Entre deux positions voisines M et M′, séparées par une durée Δt :

**vecteur vitesse = vecteur MM′ ÷ Δt**

Direction : tangente à la trajectoire. Sens : celui du mouvement. Longueur : proportionnelle à la valeur.

::: Pointage d’une vidéo
? Positions toutes les 0,050 s. M₃M₄ mesure 1,4 cm sur le papier, à l’échelle 1 cm pour 0,20 m. Valeur de v₃ ?
Distance réelle : 1,4 × 0,20 = 0,28 m
0,28 ÷ 0,050 = 5,6
= 5,6 m/s
:::

En Python, on trace ces vecteurs avec une liste d’abscisses et d’ordonnées :

```py
x = [0.0, 0.2, 0.4, 0.6]
y = [0.0, 0.5, 0.8, 0.9]
dt = 0.1
for i in range(3):
    vx = (x[i+1] - x[i]) / dt
    vy = (y[i+1] - y[i]) / dt
    print(round(vx, 1), round(vy, 1))
---
2.0 5.0
2.0 3.0
2.0 1.0
```

La vitesse horizontale est constante, la verticale diminue : c’est un lancer vers le haut et l’avant.

## Modéliser une action
Une force est un vecteur. Les trois à connaître :

- **poids** : P = m × g, vertical, vers le bas ;
- **réaction du support** : perpendiculaire au support s’il n’y a pas de frottement ;
- **tension du fil** : le long du fil.

!draw 360 190 ; - 20,140 340,140 K 4 ; r 150 100 60 40 #7fb7e6+K 4 ; > 180,120 180,182 R ; > 180,120 180,44 B ; > 180,120 262,120 G ; > 180,120 116,120 O ; t 206 176 "P" 16 R ; t 204 52 "R" 16 B ; t 286 118 "T" 16 G ; t 98 118 "f" 16 O | Un traîneau tiré à vitesse constante : R compense P, le frottement f compense la traction T.

La **3e loi de Newton** (actions réciproques) : si A exerce une force sur B, B exerce sur A une force de même valeur, même direction, sens **opposé**.

Et l’attraction : F = G × m_A × m_B ÷ d². Le **poids** en est, à très peu près, l’expression à la surface d’un astre.

## Le principe d’inertie, dans les deux sens
> Si les forces qui s’exercent sur un système se compensent, il est immobile ou en mouvement rectiligne uniforme. Et réciproquement.

::: Trois cas
? Un parachutiste descend droit à 5 m/s constants. Une voiture tourne à 40 km/h constants. Une pomme tombe. Les forces se compensent-elles ?
Rectiligne uniforme : oui.
La direction du vecteur vitesse change : non.
La valeur de la vitesse change : non.
= Oui, non, non
:::

Remarque le deuxième cas : vitesse **constante** au compteur, mais vecteur vitesse qui **tourne**.

## Chute libre
Une bille en chute verticale, sans frottement : seul le poids agit. Entre deux instants, la **variation** du vecteur vitesse est verticale, vers le bas, comme le poids. Force et variation de vitesse ont toujours la même direction et le même sens.

## Ce que le correcteur attend
1. Système, référentiel.
2. Bilan des forces, avec le nom de l’auteur de chacune.
3. Schéma à l’échelle.
4. Citation du principe d’inertie, puis conclusion.

**Interdit** : « la force du mouvement », « la force d’inertie du palet », « il a perdu sa force ».

## Une vidéo, un tableur
Filme un ballon lancé en cloche devant un mur avec un mètre visible. Pointe les positions dans un logiciel gratuit (Tracker, FizziQ). Calcule vx et vy pour chaque intervalle. Laquelle ne change presque pas ? Quelle force explique la variation de l’autre ?
