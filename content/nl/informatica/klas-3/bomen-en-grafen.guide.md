## Een boom die op zijn kop staat
In de biologie groeit een boom omhoog. In de informatica staat de wortel bovenaan en hangen de bladeren onderaan. Je kent ze al: een stamboom, de mappen op je laptop, het knock-outschema van een toernooi.
!pic nld-boom | Elke knoop, behalve de wortel, heeft precies één ouder.

Een boom is een graaf met twee extra eisen: alles hangt aan elkaar en er zijn geen rondjes. Met n knopen heb je daarom altijd n − 1 kanten.

## Elke knoop is een wegwijzer
In een binaire zoekboom staat bij elke knoop een bordje: kleiner is links, groter is rechts.
!tree 40(20(10,30),60(50,70)) | Zoek 50: groter dan 40, naar rechts. Kleiner dan 60, naar links. Gevonden.

Zeven getallen, en na hoogstens drie keer kijken weet je het. Verdubbel je het aantal getallen, dan komt er in een mooi gevulde boom maar één stap bij.

## Invoegen
::: Waar komt 35?
? Voeg 35 toe aan de boom hierboven.
35 < 40: links. 35 > 20: rechts.
35 > 30: rechts, en die plek is leeg.
= Rechts onder 30
:::

De volgorde van invoegen bepaalt de vorm. Voeg je 1, 2, 3, 4, 5 in, dan gaat alles naar rechts en krijg je een sliert. Die is net zo langzaam als een gewone lijst.

## Drie wandelingen
Loop om de boom heen, langs de linkerkant beginnend, met je hand tegen de takken.

| Wandeling | Je noemt een knoop… | Boom hierboven |
| preorder | als je hem voor het eerst ziet | 40 20 10 30 60 50 70 |
| inorder | als links klaar is | 10 20 30 40 50 60 70 |
| postorder | als alles eronder klaar is | 10 30 20 50 70 60 40 |

Inorder geeft altijd de gesorteerde rij. Is dat niet zo, dan is de boom geen goede zoekboom: een prettige controle.

Postorder gebruik je bij het wissen van mappen: eerst wat erin zit, dan de map zelf.

## Diep of breed door een graaf
In een graaf kunnen wél rondjes zitten. Houd dus bij waar je al was.
- **Diepte-eerst** loopt door tot het niet verder kan en gaat dan terug, zoals in een doolhof met een draad. Dat gaat met een stack.
- **Breedte-eerst** bekijkt eerst alle buren, dan de buren daarvan. Dat gaat met een queue en vindt de route met de minste stappen.

## Maak een beslisboom
Kies acht dieren van de Waddenzee, bijvoorbeeld zeehond, garnaal, scholekster en kwal. Bedenk vragen waarop je alleen ja of nee kunt antwoorden. Probeer elk dier in drie vragen te vinden. Lukt dat bij alle acht, dan is je boom perfect in balans.
