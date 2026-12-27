## Le jeu du robot obéissant

Demande à quelqu’un de ta famille de jouer un robot. Il ne comprend que tes mots, au pied de la lettre. Ta mission : lui faire tartiner du pain. Tu dis « mets la confiture sur le pain » ? Le robot pose le pot fermé sur la tranche. Il a parfaitement obéi.

Ce petit jeu montre toute la difficulté d’un algorithme : la personne devine ce que tu veux dire, la machine jamais.

## Une instruction, une seule action

Une bonne instruction répond à trois questions : **quoi**, **combien**, **jusqu’à quand**.

| Trop vague | Précise |
| mets de l’eau | verse 200 mL d’eau |
| attends un peu | attends 3 minutes |
| avance vers la porte | avance de 5 pas |

Pour tester une instruction, demande-toi si deux personnes feraient exactement le même geste.

## Ce qui entre, ce qui sort

Tout algorithme reçoit quelque chose au départ et produit quelque chose à la fin. En classe, on parle d’**entrée** et de **sortie**.

!flow entrée : ingrédients ; étapes dans l’ordre ; sortie : pâte prête | Une recette est un algorithme : elle transforme des ingrédients en plat.

Un programme de calcul fonctionne pareil. L’entrée est le nombre choisi, la sortie est le résultat.

::: Un programme de calcul
? Choisis un nombre. Ajoute 4. Multiplie par 3. Quelle est la sortie si l’entrée est 5 ?
Première étape : 5 + 4 = 9.
Seconde étape : 9 × 3 = 27.
= La sortie est 27.
:::

## Change l’ordre, change le résultat

Garde le même nombre de départ, mais échange les deux étapes.

| Ordre | Calcul | Sortie |
| ajouter, puis multiplier | 9 × 3 | 27 |
| multiplier, puis ajouter | 15 + 4 | 19 |

Dans la vie, c’est pareil : mettre ses chaussures puis ses chaussettes ne donne pas le résultat prévu. Parfois pourtant, l’ordre est libre. Salade ou tomates en premier dans le saladier ? Peu importe. Savoir repérer les étapes **obligées** et les étapes **libres**, c’est déjà raisonner en informaticien.

## Répéter sans tout réécrire

« Fais un nœud, enfile une perle, fais un nœud, enfile une perle… » Pour dix perles, la feuille déborde. On écrit plutôt :

- répéter 10 fois : enfiler une perle, puis faire un nœud ;
- couper le fil.

La dernière ligne est **en dehors** de la répétition. Si tu la mets dedans, tu coupes le fil dix fois !

## Quand le chemin dépend d’une question

Le matin, tu prends un parapluie **si** il pleut. L’algorithme contient alors un test, avec une réponse oui ou non.

!chart Début ; ?pleut-il_? => Prendre_le_parapluie => Prendre_la_casquette ; Fermer_la_porte ; Fin | Les deux branches se rejoignent : dans tous les cas, on ferme la porte.

## Chasse au bug

Un **bug** est une erreur dans l’algorithme. Pour le trouver, exécute les étapes lentement, le doigt sur la ligne, sans jamais « corriger dans ta tête ». Exemple : *verser le lait, ouvrir la bouteille, prendre un bol*. Le doigt s’arrête dès la première ligne : la bouteille est fermée.

- Une étape manque-t-elle ?
- Deux étapes sont-elles inversées ?
- Une répétition s’arrête-t-elle au bon moment ?

## À essayer ce soir

Écris l’algorithme d’un tour de magie, d’un pliage en papier ou d’un pas de danse, en huit étapes au plus. Donne-le à lire à quelqu’un, sans rien ajouter à voix haute. Chaque fois que la personne hésite, souligne la ligne : c’est là que ton texte doit devenir plus précis.
