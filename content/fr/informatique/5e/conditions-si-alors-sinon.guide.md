## Un aiguillage, pas un carrefour

Devant un aiguillage, un train part à gauche **ou** à droite, jamais des deux côtés. Puis les voies se rejoignent. Le bloc **si… alors… sinon** fait pareil : un seul des deux paquets est exécuté, puis le programme continue.

Un mot sur le calendrier : en mathématiques, le programme de 2026 introduit les instructions conditionnelles en 4e. En technologie, tu rencontres déjà des programmes avec des tests dès la 5e. Cette page te donne donc une bonne avance.

## Une condition se lit comme une question

« nombre > 10 » n’est pas un calcul : c’est une question à laquelle on répond par vrai ou faux.

| nombre | nombre > 10 | nombre = 10 |
| 9 | faux | faux |
| 10 | faux | vrai |
| 11 | vrai | faux |

La ligne du milieu est la plus importante. À la **frontière**, on se trompe facilement. Teste toujours la valeur limite, celle juste avant et celle juste après.

## Lire un script avec deux doigts

```blocks
quand le drapeau vert est cliqué
demander Quel âge as-tu ? et attendre
si réponse > 11 alors
  dire Tarif collège
sinon
  dire Tarif enfant
dire Bonne visite !
| « Bonne visite ! » est après le bloc : tout le monde l’entend.
```

::: Trois visiteurs
? Qu’entendent des visiteurs de 9 ans, 11 ans et 12 ans ?
9 ans : la condition est fausse, tarif enfant.
11 ans : faux aussi, car 11 n’est pas plus grand que 11. Tarif enfant.
12 ans : vrai, tarif collège.
= Puis chacun entend « Bonne visite ! ».
:::

## Avec ou sans « sinon »

Il existe deux blocs. Sans **sinon**, le programme ne fait rien de spécial quand la condition est fausse.

- *Si* le lutin touche le bord, *alors* il fait demi-tour. Rien d’autre à prévoir.
- *Si* la réponse est juste, *alors* dire Bravo, *sinon* dire Essaie encore. Deux réactions sont nécessaires.

Demande-toi : « et si c’est faux, que veut-on voir ? » La réponse te dit quel bloc choisir.

## Trois réponses possibles

Pour trois cas, on emboîte un second test dans la branche **sinon**.

!chart ?note_>_15 => Très_bien => Voir_la_suite ; ?note_>_9 => Acquis => À_revoir | Le second test ne sert que si le premier est faux.

Avec une note de 17, on s’arrête au premier test. Inutile de vérifier ensuite que 17 > 9. L’ordre compte : si l’on commençait par « note > 9 », un 17 serait seulement « Acquis ».

## Tester une fois ou sans arrêt ?

Tu écris « si touche la souris, alors dire Aïe ». Tu lances, tu approches la souris : rien. Le test a eu lieu **une seule fois**, au tout début. Pour surveiller en permanence, place-le dans une boucle **répéter indéfiniment**.

## Autour de toi

Un ascenseur ne ferme pas ses portes si quelqu’un coupe le faisceau. Un lampadaire s’allume si la lumière baisse. Un sas de banque ouvre la seconde porte si la première est fermée. Dans chaque cas, cherche la grandeur mesurée, la valeur limite et les deux réactions.

## Le portier secret

Invente une règle, par exemple « si le prénom a plus de cinq lettres, alors tu passes, sinon tu restes ». Ne la dis pas. Ta famille propose des prénoms et tu réponds seulement « passe » ou « reste ». Les bons joueurs testent vite les prénoms de cinq et six lettres : ils cherchent la frontière. Pour finir, écrivez la règle en langage Scratch sur une feuille.
