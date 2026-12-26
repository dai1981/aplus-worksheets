## Le lien central de l’année
Si toutes les tangentes montent, la courbe monte.

> f′ > 0 sur I ⇒ f croissante sur I. f′ < 0 sur I ⇒ f décroissante sur I.

Étudier une fonction, c’est donc étudier le **signe** de sa dérivée. L’analyse devient de l’algèbre.

## Une étude complète
::: f(x) = x³ − 3x² − 9x + 5 sur ℝ
? Variations et extremums.
f′(x) = 3x² − 6x − 9 = 3(x² − 2x − 3)
Racines : −1 et 3. a > 0 : f′ négative entre elles
f(−1) = −1 − 3 + 9 + 5 = 10
f(3) = 27 − 27 − 27 + 5 = −22
= ↗ jusqu’à −1, ↘ de −1 à 3, ↗ après 3
:::

!draw 340 200 ; r 10 10 320 180 #ffffff ; - 74,10 74,190 D 2 ; - 10,44 330,44 D 2 ; - 10,82 330,82 D 2 ; t 42 32 "x" 16 D ; t 42 69 "f ′(x)" 15 B ; t 42 140 "f(x)" 15 G ; t 92 32 "−∞" 14 D ; t 158 32 "−1" 15 D ; t 240 32 "3" 15 D ; t 314 32 "+∞" 14 D ; t 122 70 "+" 20 G ; t 158 69 "0" 15 B ; t 200 70 "−" 20 R ; t 240 69 "0" 15 B ; t 282 70 "+" 20 G ; > 92,172 142,112 G ; > 172,112 224,164 R ; > 256,164 312,104 G ; t 158 104 "10" 16 G ; t 240 182 "−22" 16 R | Trois lignes : x, le signe de la dérivée, les variations avec les images.

Une vérification gratuite : la flèche entre 10 et −22 doit descendre. Si ton tableau dit le contraire, une erreur se cache dans le signe ou dans les images.

## Extremum : la dérivée doit **changer de signe**
f′(a) = 0 est nécessaire, pas suffisant. Pour x³, f′(0) = 0, mais f′ reste positive de part et d’autre : simple palier. La tangente est horizontale, la fonction continue de monter.

Et 10 n’est qu’un maximum **local** : f(10) = 615.

## Étudier sur un intervalle fermé
Sur [0 ; 5], le maximum peut se trouver au bord. f(0) = 5, f(3) = −22, f(5) = 10. Maximum 10 en 5, minimum −22 en 3. Calcule toujours les images des bornes.

## Un quotient
::: f(x) = x + {4/x} sur ]0 ; +∞[
? Minimum ?
f′(x) = 1 − {4//x²} = {x² − 4//x²} = {(x − 2)(x + 2)//x²}
Sur ]0 ; +∞[, le signe est celui de x − 2
= Minimum 4, atteint en 2
:::

Écris f′ en **un seul** quotient factorisé : sinon, son signe est illisible.

## Parité : la moitié du travail
f(−x) = f(x) : étudie sur [0 ; +∞[, puis complète par symétrie. Le programme place cette idée ici, car elle raccourcit les études.

## Optimiser
> On découpe un carré de côté x aux coins d’une feuille de 12 cm sur 12 cm, puis on plie en boîte.

V(x) = x(12 − 2x)², sur ]0 ; 6[. Développe : 4x³ − 48x² + 144x. V′(x) = 12x² − 96x + 144 = 12(x − 2)(x − 6). Positive avant 2, négative après. Maximum en x = 2 : V(2) = 2 × 64 = 128 cm³.

Quatre étapes : choisir la variable, donner son intervalle, dériver, **répondre en français**.

## Démontrer une inégalité
Montrer que x³ ≥ 3x − 2 pour x ≥ 0 : g(x) = x³ − 3x + 2, g′(x) = 3(x − 1)(x + 1), minimum g(1) = 0. Donc g(x) ≥ 0. Gagné.

## La méthode de Newton
Pour approcher une solution de f(x) = 0, suis la tangente jusqu’à l’axe, recommence.

```py n
x = 2
for k in range(4):
    x = x - (x ** 3 - 2 * x - 2) / (3 * x ** 2 - 2)
    print(round(x, 6))
---
1.8
1.769948
1.769293
1.769292
```

Quatre tours, six décimales. Cet algorithme est au programme et tourne dans ta calculatrice.

## La boîte de céréales
Refais la boîte pliée avec une feuille A4 : 21 × 29,7. V(x) = x(21 − 2x)(29,7 − 2x). La dérivée donne x ≈ 4 cm. Construis trois boîtes, avec x = 2, 4 et 6, remplis-les de riz et compare. Puis mesure un vrai paquet de céréales : utilise-t-il le moins de carton possible ? Non, et de loin : il faut aussi qu’il se voie en rayon.
