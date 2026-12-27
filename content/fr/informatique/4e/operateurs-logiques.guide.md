## Le videur du manège

« Il faut mesurer au moins 1,40 m **et** avoir un ticket. » Le videur vérifie deux choses. S’il en manque une seule, tu restes dehors. « Entrée gratuite pour les élèves **ou** les enfants du personnel » : une seule raison suffit. Ces deux petits mots changent tout.

## Trois opérateurs, trois caractères

- **ET** est sévère : il exige que tout soit vrai.
- **OU** est indulgent : il accepte dès qu’une chose est vraie.
- **NON** est contrariant : il répond l’inverse.

| A | B | A et B | A ou B |
| faux | faux | faux | faux |
| faux | vrai | faux | vrai |
| vrai | faux | faux | vrai |
| vrai | vrai | vrai | vrai |

Dans la colonne ET, il n’y a qu’un seul « vrai ». Dans la colonne OU, un seul « faux ».

## Le « ou » du restaurant n’est pas celui de l’ordinateur

« Fromage ou dessert ? » : tu dois choisir, pas les deux. En informatique, **ou** autorise les deux à la fois. Le « ou » du restaurant existe aussi, il s’appelle *ou exclusif* ; tu le retrouveras au lycée.

## Encadrer une valeur

En maths, on écrit 10 < t < 20. Scratch ne connaît pas cette écriture : il faut **deux** comparaisons reliées par ET.

!draw 360 90 ; - 20,50 340,50 K 2 ; - 120,50 230,50 O 7 ; - 120,40 120,60 K 3 ; - 230,40 230,60 K 3 ; t 120 78 "10" 15 K ; t 230 78 "20" 15 K ; t 175 32 "vrai" 16 O ; t 60 32 "faux" 15 S ; t 290 32 "faux" 15 S | La température doit être à droite de 10 et à gauche de 20.

::: ET ou OU ?
? Une serre doit alerter quand il fait trop froid (moins de 8 °C) ou trop chaud (plus de 30 °C). Que faut-il écrire ? Et que se passerait-il avec l’autre opérateur ?
Aucune température n’est à la fois sous 8 et au-dessus de 30.
Avec ET, la condition serait toujours fausse : jamais d’alerte.
= (t < 8) ou (t > 30)
:::

## Les parenthèses de NON

NON porte sur ce qui le suit. « Non (il pleut et il vente) » ne veut pas dire qu’il fait beau : il peut pleuvoir sans vent.

| Phrase | Son contraire |
| t > 20 | t ≤ 20 |
| il pleut et il vente | il ne pleut pas, ou il ne vente pas |
| lundi ou jeudi | ni lundi, ni jeudi |

Règle : en niant, **ET devient OU**, et OU devient ET. Attention au premier exemple : le contraire de « plus grand » n’est pas « plus petit », car l’égalité existe.

## Évaluer sans se perdre

::: De l’intérieur vers l’extérieur
? x = 12 et y = 5. La condition non ((x > 10) et (y > 10)) est-elle vraie ?
x > 10 est vrai.
y > 10 est faux.
vrai et faux donnent faux.
non faux donne vrai.
= La condition est vraie.
:::

Écris V ou F sous chaque morceau, comme on écrit les résultats partiels d’un calcul à étapes.

## Simplifier un script

Deux « si » emboîtés font souvent le travail d’un seul ET. « Si touche haut pressée, alors si le lutin est au sol, alors sauter » devient « si (touche haut pressée) **et** (au sol) alors sauter ». Moins de lignes, moins d’erreurs. Mais s’il y a un « sinon » différent pour chaque test, garde l’emboîtement.

## Chercher sur le Web, déjà de la logique

Dans beaucoup de moteurs, taper deux mots signifie « l’un et l’autre ». Le mot OR en majuscules élargit la recherche, le signe − retire un mot : *jaguar −voiture*. Tu manipules ET, OU et NON sans le savoir.

## « Qui est-ce ? » en version logique

Reprends le jeu de société ou des photos de famille. Au lieu d’une question simple, chacun doit poser une question avec **et**, **ou** ou **non** : « Porte-t-il un chapeau ou des lunettes ? » Après chaque réponse « non », annonce à voix haute ce que tu sais maintenant. C’est la règle du contraire, en vrai.
