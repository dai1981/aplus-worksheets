## Quand le fichier CSV ne suffit plus

Un club range tout dans une seule table : nom de l’élève, téléphone, activité, salle, professeur. Lucie fait escrime **et** théâtre : son téléphone est écrit deux fois. Elle change de numéro, on corrige une ligne, on oublie l’autre. Une base relationnelle évite cela en séparant les sujets.

## Trois tables au lieu d’une

| Eleve | Activite | Inscription |
| id (clé primaire) | code (clé primaire) | id_eleve (clé étrangère) |
| nom | libelle | code_act (clé étrangère) |
| telephone | salle | annee |

- La **clé primaire** identifie une ligne sans ambiguïté.
- La **clé étrangère** renvoie à la clé primaire d’une autre table.

La table du milieu est nécessaire, car un élève a plusieurs activités et une activité plusieurs élèves.

## Lire une requête dans le bon ordre

```sql
SELECT nom, telephone
FROM Eleve
WHERE nom LIKE 'L%'
ORDER BY nom;
```

Tu la lis de haut en bas, mais pense-la ainsi : **d’où** viennent les données (FROM), **lesquelles** garder (WHERE), **quoi** afficher (SELECT), dans quel ordre (ORDER BY).

Le signe % remplace une suite quelconque de caractères. Les textes sont entre apostrophes.

## La jointure, une question de ficelle

```sql
SELECT Eleve.nom, Activite.salle
FROM Eleve
JOIN Inscription
  ON Eleve.id = Inscription.id_eleve
JOIN Activite
  ON Inscription.code_act = Activite.code
WHERE Activite.libelle = 'Escrime';
```

Chaque ON attache deux tables par une clé étrangère et la clé primaire correspondante.

::: Et si l’on oublie le ON ?
? Eleve contient 200 lignes, Inscription 300. Combien de lignes produit un produit sans condition ?
Chaque élève est associé à chaque inscription.
200 × 300 = 60 000.
= 60 000 lignes, presque toutes absurdes. Avec le bon ON : 300.
:::

## Compter et résumer

COUNT, SUM, AVG, MIN, MAX réduisent plusieurs lignes à une seule valeur.

```sql
SELECT COUNT(*)
FROM Inscription
WHERE code_act = 'ESC' AND annee = 2026;
```

`COUNT(DISTINCT id_eleve)` compte les élèves différents, ce qui n’est pas la même chose que le nombre d’inscriptions.

## Modifier, avec la ceinture attachée

| Commande | Exemple |
| ajouter | INSERT INTO Eleve VALUES (7, ’Noé’, ’0600000000’) |
| changer | UPDATE Eleve SET nom = ’Noa’ WHERE id = 7 |
| retirer | DELETE FROM Eleve WHERE id = 7 |

Un UPDATE ou un DELETE **sans WHERE** touche toute la table. Bon réflexe : écris d’abord un SELECT avec la même condition, regarde les lignes, puis remplace SELECT par DELETE.

## Le gardien : le SGBD

Le système de gestion de bases de données refuse ce qui casserait la cohérence.

::: Accepté ou refusé ?
? On veut supprimer l’activité ’ESC’ alors que des élèves y sont inscrits. Et ajouter un élève dont l’id existe déjà ?
Supprimer laisserait des inscriptions vers rien : violation de la clé étrangère.
Deux lignes auraient le même identifiant : violation de la clé primaire.
= Les deux sont refusés.
:::

Donc on supprime d’abord les inscriptions, ensuite l’activité ; et pour créer, on fait l’inverse.

Le SGBD gère aussi les accès simultanés, les droits de chacun et la reprise après une panne. Un simple fichier ne fait rien de tout cela.

## Trois questions, trois traductions

- « Les activités sans élève » : attention, une jointure ordinaire les fait justement **disparaître**.
- « Le nom du plus vieux livre » : MIN donne la date, pas le nom ; il faut une seconde requête, ou une sous-requête.
- « Les élèves qui ne font pas d’escrime » : `libelle != ’Escrime’` garde ceux qui font escrime **et** théâtre. Piège subtil !

## Ta bibliothèque en base

Range tes livres, tes jeux ou tes disques : une table pour les œuvres, une pour les auteurs, une pour les prêts. Dessine le schéma, souligne les clés primaires, trace les flèches des clés étrangères. Puis écris en français cinq questions que ta famille se pose vraiment, dont « qui n’a pas rendu… depuis un mois ? ». Traduis-les en SQL. Celle qui résiste te montrera ce qu’il manque dans ton schéma.
