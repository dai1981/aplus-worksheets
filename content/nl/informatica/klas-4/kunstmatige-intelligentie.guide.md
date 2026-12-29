## Appel of tomaat?
Schrijf eens regels op waarmee een computer een appel van een tomaat onderscheidt. Rood? Beide. Rond? Beide. Steeltje? Soms afgevallen. Na tien regels zit er nog een fout in. Laat je de computer duizend foto’s zien met het goede antwoord erbij, dan zoekt hij zelf uit waar het verschil zit.

| | Regels van mensen | Leren van voorbeelden |
| wat stop je erin? | kennis van een expert | data met labels |
| kun je uitleggen waarom? | ja, regel voor regel | vaak lastig |
| goed in | belasting, treintijden | beeld, spraak, taal |

## Kijk naar je buren
!pic nld-buren | Bij k = 3 beslissen de drie dichtstbijzijnde voorbeelden.

De eenvoudigste methode heet **k-nearest neighbours**. Een nieuw stuk fruit krijgt het label dat het vaakst voorkomt bij zijn buren. Neem je k = 1, dan bepaalt één vreemd exemplaar alles. Neem je k heel groot, dan wint gewoon de grootste groep.

## Uit het hoofd geleerd is niet begrepen
!pic nld-traintest | Houd een deel apart dat het model nooit te zien krijgt.

Een leerling die alleen de antwoorden van het oefenexamen kent, haalt daar een 10 op en zakt voor het echte. Bij een model heet dat **overfitting**: 99% goed op de trainingsdata, 60% op nieuwe data.

## 95% goed en toch waardeloos
::: De zeldzame ziekte
? Van 1000 mensen zijn er 50 ziek. Een model zegt altijd “gezond”. Hoe nauwkeurig is het?
950 van de 1000 antwoorden kloppen: 95%.
Van de 50 zieken vindt het er 0.
= 95% nauwkeurig, en onbruikbaar
:::

Kijk daarom naar vier vakjes, niet naar één getal.

| | Model: ziek | Model: gezond |
| echt ziek | terecht alarm | gemist |
| echt gezond | vals alarm | terecht gerust |

Welke fout erger is, hangt af van de situatie. Bij een ziekte is missen erg, bij een spamfilter is een vals alarm vervelender.

## Oneerlijk leren
Een model neemt over wat in de data zit. Zijn er vroeger vooral mannen aangenomen, dan leert het dat mannen de voorkeur hebben. In Nederland werden bij de kinderopvangtoeslag ouders onterecht als fraudeur behandeld. Een van de oorzaken was een computersysteem dat risico’s inschatte en daarbij ook naar nationaliteit keek. De les: vraag altijd welke gegevens een systeem gebruikt, wie het controleert en waar je bezwaar kunt maken.

In de EU geldt de **AI-verordening**. Hoe groter het risico voor mensen, hoe strenger de eisen, en sommige toepassingen zijn verboden.

## Een chatbot weet niet wat hij niet weet
Een taalmodel voorspelt steeds een passend volgend stukje tekst. Dat levert vlotte zinnen op, ook als ze niet kloppen. Vraag je om bronnen, controleer dan of die echt bestaan. Deel geen persoonlijke gegevens, en spreek met je docent af wat je bij een opdracht wel en niet mag gebruiken.

## Train met kaartjes
Teken op twintig kaartjes bladeren van twee soorten bomen. Zet elk kaartje op een vel met assen: lengte en breedte. Leg vijf kaartjes apart en voorspel hun soort met de drie dichtstbijzijnde. Hoeveel had je er goed? Haal daarna één soort bijna helemaal weg en probeer het nog eens.
