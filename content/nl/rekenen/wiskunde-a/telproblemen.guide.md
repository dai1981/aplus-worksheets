## Drie vragen vóór je gaat rekenen
Een telprobleem herken je niet aan de getallen maar aan de situatie. Stel steeds deze vragen: is de **volgorde** belangrijk? Mag iets **vaker** voorkomen? Kies ik **alles** of een deel?

!tree volgorde?(ja(herhalen(nᵏ),anders(nPr)),nee(nCr)) | Een keuzeboom voor bijna elke telopgave.

## Van podium naar groepje
Uit 8 lopers worden goud, zilver en brons verdeeld: 8 · 7 · 6 = 336 mogelijkheden. Kies je uit dezelfde 8 lopers er drie voor een interview, dan zijn Noor-Sem-Lina en Lina-Noor-Sem hetzelfde groepje. Elk drietal is 3 · 2 · 1 = 6 keer geteld, dus 336 : 6 = **56**. Dat is precies wat 8 nCr 3 doet.

## Rijtjes met twee soorten
Hoeveel rijtjes van 5 tekens met drie nullen en twee enen bestaan er? Kies alleen de **plaatsen** voor de enen, 2 van de 5. Dat kan op 10 manieren. Dit idee keert terug bij routes in een rooster en bij de binomiale verdeling.

!pic nl_rooster | Elke kortste route bestaat uit een vast aantal stappen naar rechts en omhoog. Je kiest alleen wanneer je omhoog gaat.

## Vakjes invullen
::: Een kenteken
? Hoeveel codes zijn er met 2 verschillende letters (uit 20) gevolgd door 3 cijfers, waarbij het eerste cijfer geen 0 is?
Letters: 20 · 19 = 380
Cijfers: 9 · 10 · 10 = 900
380 · 900
= 342.000 codes
:::

Teken streepjes en zet boven elk streepje hoeveel er mogelijk is. De lastigste eis vul je **als eerste** in.

## En, of, minstens
| Woord | Doe |
| en, daarna | vermenigvuldigen |
| of (kan niet tegelijk) | optellen |
| minstens één | alles min “geen enkele” |

Een groepje van 4 uit 6 jongens en 5 meisjes met precies 2 van elk: 15 · 10 = 150. Met minstens één meisje: 330 − 15 = 315.

## Drie misverstanden
- Een “combinatieslot” is wiskundig geen combinatie, want de volgorde telt juist.
- 0! is 1. Er is één manier om niets op volgorde te zetten.
- 10 nCr 3 en 10 nCr 7 zijn gelijk: wie kiest, laat ook over.

## Onderzoek: de verdwenen kaartvolgorde
Schud een spel van 52 kaarten. Er zijn 52! volgordes, een getal van 68 cijfers. Vergelijk dat met het aantal seconden sinds de oerknal, ongeveer 4 · 10¹⁷. Leg uit waarom jouw volgorde vrijwel zeker nog nooit eerder heeft bestaan. Vanaf hoeveel kaarten zou je een herhaling in één leven wél verwachten?
