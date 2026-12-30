## Vem är släkt med vem?
Ett släktträd växer uppåt på papperet, men datorns träd växer neråt: roten står högst upp och löven längst ner. Ett träd är en graf utan rundvägar, så det finns alltid precis en väg mellan två noder.

## Sök med höger och vänster
!tree 40(22(15,31),58(47,63)) | Allt till vänster om en nod är mindre, allt till höger är större.
Letar du efter 47 jämför du med 40, går höger, jämför med 58, går vänster. Klart på tre jämförelser, trots att trädet har sju tal.

::: Var hamnar 28?
? Sätt in 28 i trädet ovan.
28 är mindre än 40: vänster till 22.
28 är större än 22: höger till 31.
28 är mindre än 31: vänster, och där är det ledigt.
= Som vänster barn till 31.
:::

## Ordningen vid insättning avgör formen
Sätter du in 1, 2, 3, 4, 5 i den ordningen hamnar alla till höger. Trädet blir en lång kedja, och sökningen blir lika långsam som i en vanlig lista. Riktiga databaser vrider därför trädet rätt då och då.

## Tre promenader genom samma träd
| Ordning | Regel | Resultat |
| preorder | noden, vänster, höger | 40, 22, 15, 31, 58, 47, 63 |
| inorder | vänster, noden, höger | 15, 22, 31, 40, 47, 58, 63 |
| postorder | vänster, höger, noden | 15, 31, 22, 47, 63, 58, 40 |
Kontrollera inorder: den ska komma i storleksordning. Gör den inte det har du ritat fel.

## Hur högt blir det?
Ett fullt träd med höjden 3, räknat i nivåer, rymmer 7 noder. Med 10 nivåer ryms 1 023 och med 20 över en miljon. Tjugo jämförelser räcker alltså långt.

## När trädet inte räcker
!net Malmö=50,120 Lund=130,60 Eslöv=230,60 Hässleholm=320,120 Malmö-Lund Lund-Eslöv Eslöv-Hässleholm Malmö-Hässleholm 370x160 | Här går det att åka runt. Då är det en graf men inget träd.
I en graf måste du minnas var du redan har varit, annars snurrar sökningen i evighet.

## Tolv lappar
Skriv tolv tal på lappar, blanda och sätt in dem i ett sökträd i den ordning du drar dem. Mät höjden. Blanda om och gör om. Vilken ordning ger det lägsta trädet?
