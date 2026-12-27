## Le même renseignement, deux fois

« La médiathèque ouvre à 10 h le mardi et le vendredi, à 14 h le mercredi. » Un humain comprend, un programme se perd. Range-le en table, et une machine peut répondre à « qu’est-ce qui ouvre avant midi ? »

| jour | ouverture | fermeture |
| mardi | 10:00 | 18:00 |
| mercredi | 14:00 | 19:00 |
| vendredi | 10:00 | 20:00 |

## Le vocabulaire exact

- Une **collection** regroupe des objets de même nature : ici, les jours d’ouverture.
- Un **descripteur** est un nom de colonne : *jour*, *ouverture*.
- Une **valeur** est le contenu d’une case.
- Chaque ligne est un **enregistrement**.

Erreur classique : dire que « 10:00 » est un descripteur. Non, c’est une valeur du descripteur *ouverture*.

## Sous le tableur, un simple texte

```text
jour;ouverture;fermeture
mardi;10:00;18:00
mercredi;14:00;19:00
vendredi;10:00;20:00
```

Voilà un fichier **CSV**. En France, le séparateur est souvent le point-virgule, car la virgule sert déjà aux nombres décimaux. Quand un fichier s’affiche dans une seule colonne, c’est presque toujours que le tableur attend l’autre séparateur.

## Quatre opérations pour presque tout

| Question | Opération |
| seulement les ouvertures à 10 h | filtrer |
| de la plus tôt à la plus tard | trier |
| combien d’heures en tout ? | calculer |
| ajouter l’adresse depuis une autre table | croiser |

::: Dans quel ordre ?
? On veut les trois villes les plus peuplées d’Occitanie. Quelles opérations, et dans quel ordre ?
D’abord filtrer sur la région : on travaille sur moins de lignes.
Ensuite trier par population décroissante.
Enfin garder les trois premières lignes.
= Filtrer, trier, couper.
:::

Couper avant de filtrer donnerait autre chose : parmi les trois plus grandes villes de France, il n’y a peut-être aucune ville d’Occitanie.

## Trier du texte ou des nombres

Si la population est enregistrée comme du **texte**, 95 arrive après 500 : l’ordinateur compare le premier caractère, et 9 vient après 5. Vérifie le type de la colonne avant de croire un tri.

## Métadonnées : la donnée sur la donnée

Un message a un contenu ; son heure d’envoi, son destinataire et sa taille sont des **métadonnées**. Elles paraissent anodines. Pourtant, une liste d’appels sans aucune conversation suffit à deviner qu’une personne a consulté un spécialiste, puis prévenu sa famille.

## Données ouvertes

L’État, les régions et beaucoup de villes publient des **données ouvertes**, par exemple sur *data.gouv.fr* : accidents, prix des carburants, qualité de l’air, arbres d’une commune. Trois questions avant de s’en servir : quelle date, quelle licence, comment les mesures ont-elles été faites ?

## Le nuage a une facture d’électricité

Les données du *cloud* sont dans des **centres de données** : des bâtiments, des serveurs, des disques en double, une climatisation. L’avantage est réel, puisque tu retrouves tes fichiers partout. Le prix aussi : de l’énergie, de l’eau parfois, et la dépendance à une entreprise.

::: Estimer une place
? Une table a 200 000 lignes d’environ 60 caractères. Quelle taille en CSV, avec un octet par caractère ?
200 000 × 60 = 12 000 000 octets.
12 000 000 octets font 12 Mo.
= Environ 12 Mo : cela tient dans une pièce jointe, ou presque.
:::

## Ta première collection

Choisis un sujet que tu connais : les films vus cette année, les arbres de ta rue, les matchs de ton équipe. Fixe **cinq descripteurs** avant de commencer, avec leur type : texte, entier, date, oui/non. Remplis douze lignes, puis pose une question que l’on ne peut pas résoudre d’un coup d’œil. Si la réponse est impossible, il te manque un descripteur : c’est exactement ainsi que l’on apprend à concevoir une table.
