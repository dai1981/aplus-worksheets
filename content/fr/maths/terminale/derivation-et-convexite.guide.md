## Dériver des poupées gigognes
(g ∘ u)′ = u′ × (g′ ∘ u). On dérive de l’extérieur vers l’intérieur, et l’on **multiplie** par la dérivée de l’intérieur.

| f | f′ |
| uⁿ | n u′ u^(n−1) |
| e^u | u′ e^u |
| √u | {u′//2√u} |
| ln u | {u′//u} |
| cos u | −u′ sin u |

::: f(x) = e^(x²−3x)
? Dérive.
u = x² − 3x, u′ = 2x − 3
= f′(x) = (2x − 3)e^(x²−3x)
:::

::: g(x) = (x² + 1)³ × x
? Un produit qui contient une composée.
g′(x) = 3 × 2x(x² + 1)² × x + (x² + 1)³
Facteur commun (x² + 1)²
= g′(x) = (x² + 1)²(7x² + 1)
:::

## La dérivée seconde
f″ est la dérivée de f′. Si f′ est la vitesse, f″ est l’**accélération**. Une phrase de journal : « la dette augmente, mais moins vite » se traduit par f′ > 0 et f″ < 0.

## Convexe : la courbe sourit
!fn -1 5 -3 6 1 1 0.25*(x-2)^3-0.75*(x-2)+1 .I,2,1 | À gauche de I, la courbe est concave ; à droite, elle est convexe. I est un point d’inflexion.

| | Convexe | Concave |
| f″ | ≥ 0 | ≤ 0 |
| f′ | croissante | décroissante |
| tangentes | en dessous | au-dessus |
| sécantes | au-dessus | en dessous |

::: f(x) = x³ − 6x² + 4x
? Étudie la convexité.
f′(x) = 3x² − 12x + 4, f″(x) = 6x − 12
f″ < 0 avant 2, f″ > 0 après 2
= Concave sur ]−∞ ; 2], convexe sur [2 ; +∞[, inflexion en 2
:::

Au point d’inflexion, la courbe **traverse** sa tangente. Et f″ doit changer de signe : pour x⁴, f″(0) = 0 sans inflexion.

## Démontrer : au-dessus de ses tangentes
::: Si f″ ≥ 0 sur I
? Pose φ(x) = f(x) − [f′(a)(x − a) + f(a)].
φ′(x) = f′(x) − f′(a)
f′ est croissante : φ′ ≤ 0 avant a, φ′ ≥ 0 après a
φ a un minimum en a, et φ(a) = 0
= φ(x) ≥ 0 : la courbe est au-dessus de la tangente
:::

Démonstration exigible. La méthode « étudier la différence » resservira partout.

## Des inégalités gratuites
eˣ est convexe, sa tangente en 0 est y = x + 1. Donc **eˣ ≥ x + 1** pour tout réel x. De même, ln est concave et sa tangente en 1 donne ln x ≤ x − 1. Deux inégalités utiles, sans étude de fonction.

## Étude complète d’une fonction
Limites, dérivée, variations, puis dérivée seconde et inflexions. Pour f(x) = xe^(−x) : f′ = (1 − x)e^(−x), maximum en 1 ; f″ = (x − 2)e^(−x), inflexion en 2. La courbe monte, culmine, descend, puis **freine** sa chute après 2.

## Lire un graphique de f′
Attention à la courbe donnée ! Sur celle de f′ : f est croissante là où elle est au-dessus de l’axe, convexe là où elle **monte**. Beaucoup d’erreurs au bac viennent d’avoir lu f′ comme si c’était f.

## Fautes fréquentes
- (e^(3x))′ sans le facteur 3.
- « Convexe donc croissante » : e^(−x) est convexe et décroissante.
- Confondre f″(x) = 0 et inflexion.

## La courbe d’une épidémie
Retrouve le cumul des cas d’une épidémie de grippe, semaine après semaine, sur le site d’un organisme de santé. Trace-le. Au début, la courbe est convexe : chaque semaine apporte plus de cas que la précédente. Puis elle devient concave. Entre les deux, le point d’inflexion : c’est le fameux **pic**, la semaine où l’on compte le plus de nouveaux cas. Le cumul ne descend jamais ; c’est sa pente qui raconte l’histoire.
