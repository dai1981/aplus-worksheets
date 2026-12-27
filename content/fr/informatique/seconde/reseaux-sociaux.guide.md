## Vingt-cinq personnes, combien d’amitiés ?

Dessine un point par élève et un trait par amitié : tu obtiens un **graphe**. Les points sont des **sommets**, les traits des **arêtes**. Le dessin peut être étiré ou retourné, le graphe reste le même : seules comptent les relations.

!net Ana=40,90 Bao=120,30 Cléo=120,150 Dina=210,90 Enzo=290,30 Fay=330,140 Ana-Bao Ana-Cléo Bao-Cléo Bao-Dina Cléo-Dina Dina-Enzo Enzo-Fay 370x180 | Six personnes, sept amitiés.

## Compter les liens de deux façons

| Personne | Degré |
| Ana | 2 |
| Bao | 3 |
| Cléo | 3 |
| Dina | 3 |
| Enzo | 2 |
| Fay | 1 |

La somme des degrés vaut 2 + 3 + 3 + 3 + 2 + 1 = 14, soit le **double** du nombre d’arêtes. Normal : chaque trait a deux bouts. Si ta somme est impaire, tu as oublié quelqu’un.

## Distance, écartement, centre

La **distance** entre deux sommets est le plus petit nombre d’arêtes à parcourir. L’**écartement** d’un sommet est sa distance au sommet le plus éloigné. Un **centre** a l’écartement le plus petit ; le **diamètre** est la plus grande distance du graphe, et le **rayon**, l’écartement d’un centre.

::: Trouver le centre
? Dans le graphe ci-dessus, quel est l’écartement d’Ana ? de Dina ?
Ana est à 1 de Bao et Cléo, à 2 de Dina, à 3 d’Enzo, à 4 de Fay : écartement 4.
Dina est à 1 de Bao, Cléo et Enzo, à 2 d’Ana et de Fay : écartement 2.
Personne ne fait mieux que 2.
= Dina est le centre ; le rayon vaut 2 et le diamètre 4.
:::

Dina n’a pas plus d’amis que Bao, mais elle fait le **pont** entre deux groupes. Sans elle, Enzo et Fay sont coupés du reste.

## Le petit monde de Milgram

En 1967, le psychologue Stanley Milgram demande à des Américains de faire parvenir un courrier à un inconnu, uniquement par des connaissances. Les courriers arrivés sont passés par cinq ou six intermédiaires environ. Beaucoup ne sont jamais arrivés, ce que l’on oublie souvent de dire. L’idée est restée : même dans un immense réseau, les distances sont courtes.

## Pourquoi c’est gratuit

Le modèle économique repose surtout sur la **publicité ciblée**. Plus tu restes, plus on affiche d’annonces, et plus on te connaît. L’algorithme de recommandation choisit donc ce qui te retient, et pas forcément ce qui t’informe.

!cycle tu réagis ; ton profil s’affine ; le fil s’adapte ; tu restes | Une boucle qui peut enfermer dans une bulle d’opinions semblables.

## Fournie, observée, déduite

- **Fournie** : ta date de naissance dans le formulaire.
- **Observée** : tu t’arrêtes quatre secondes sur une vidéo de surf.
- **Déduite** : « s’intéresse aux vacances à la mer ».

Tu connais la première, tu devines la deuxième, tu ignores souvent la troisième. Le RGPD te permet de demander une copie de tes données : fais-le une fois, le résultat est instructif.

## Cyberviolence : ce que dit la loi

Le harcèlement est un délit, en ligne comme au lycée, même si chacun n’a envoyé **qu’un seul** message dans une attaque de groupe. Diffuser une image intime sans accord est puni aussi, même si la personne avait accepté la photo. Réflexes : captures d’écran, signalement sur la plateforme, un adulte, et le **3018**.

## Cartographie d’une série

Prends les personnages d’une série ou d’un roman étudié en français. Une arête signifie « ils se parlent au moins une fois ». Calcule les degrés, cherche le centre, puis enlève un personnage : le graphe se coupe-t-il ? Le héros n’est pas toujours celui que l’on croit. Le personnage secondaire qui relie deux familles est parfois irremplaçable.
