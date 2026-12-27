## Frapper à la porte

« Frappe trois fois » : tu sais d’avance combien. « Frappe jusqu’à ce qu’on ouvre » : tu ne sais pas. La première consigne est une boucle à compteur, la seconde une **boucle conditionnelle**. Le bloc Scratch s’appelle **répéter jusqu’à**.

En mathématiques, le programme publié en 2026 place cette boucle en 3e. En technologie, un portail qui se ferme jusqu’au contact en est déjà une. Tu prends donc un peu d’avance, et c’est très utile pour les jeux.

## « Jusqu’à » : la condition arrête

La condition est vérifiée **avant chaque tour**. Tant qu’elle est fausse, on recommence. Dès qu’elle est vraie, on sort.

!chart Début ; loop n_encore_≤_12_? => Ajouter_5_à_n ; Dire_n ; Fin | Tant que n n’a pas dépassé 12, on ajoute 5, puis on repose la question.

::: Dérouler tour par tour
? n vaut 0. Répéter jusqu’à n > 12 : ajouter 5 à n. Que vaut n à la sortie ?
Au départ 0, puis 5 : on continue.
Puis 10 : ce n’est pas plus grand que 12, on continue.
Puis 15 : la condition est vraie, on sort.
= n vaut 15, après 3 tours.
:::

Remarque : n ne vaut pas 12. Une boucle peut **dépasser** la limite, car elle ne regarde qu’entre deux tours.

## Trois surprises

| Situation | Ce qui se passe |
| la condition est vraie dès le départ | zéro tour |
| elle ne devient jamais vraie | la boucle est infinie |
| on teste une égalité et l’on saute par-dessus | infinie aussi |

La troisième est sournoise. Avec « jusqu’à n = 12 » et un pas de 5, n prend 5, 10, 15, 20… et rate 12. Préfère **>** à **=** quand la valeur avance par bonds.

## Trouver l’intrus dans la boucle

```blocks
mettre essais à 0
répéter jusqu’à dé = 6
  mettre dé à nombre aléatoire entre 1 et 6
  ajouter 1 à essais
dire essais
| On lance le dé jusqu’au premier 6, puis on annonce le nombre d’essais.
```

Chaque boucle conditionnelle a besoin d’un bloc qui **fait évoluer** ce que l’on teste. Ici, c’est « mettre dé à… ». Retire-le : dé ne change plus, le lutin compte sans fin. Attention aussi au début : si dé vaut déjà 6 depuis la partie précédente, la boucle ne démarre pas.

## Compter les tours par le calcul

::: L’économie d’un vélo
? Lina a 40 € et ajoute 15 € par semaine. Combien de semaines pour dépasser 120 € ?
Il manque 120 − 40 = 80 €.
80 ÷ 15 est un peu plus grand que 5.
Après 5 semaines : 40 + 75 = 115 €, ce n’est pas assez.
Après 6 semaines : 40 + 90 = 130 €.
= 6 semaines, et elle a 130 €.
:::

Le calcul te donne une prévision, le programme la confirme. S’ils ne sont pas d’accord, cherche d’abord du côté de la limite.

## Choisir la bonne boucle

- Tu connais le nombre de tours : **répéter n fois**.
- Tu connais le signal de fin : **répéter jusqu’à**.
- Cela ne doit jamais s’arrêter : **répéter indéfiniment**, comme un thermostat.

## Répéter une question

Un usage fréquent : redemander tant que la réponse n’est pas acceptable. « Répéter jusqu’à réponse > 0 : demander un nombre positif. » L’utilisateur ne peut plus passer avec −3. On appelle cela contrôler une saisie.

## Le jeu du juste prix

Une personne pense à un nombre entre 1 et 100 et répond « plus » ou « moins ». L’autre propose **jusqu’à** trouver. Notez le nombre d’essais. Puis écrivez le programme à la main : quel bloc avant la boucle, lequel dedans, lequel après ? Pour jouer mieux, proposez toujours le milieu : sept essais suffisent alors à coup sûr.
