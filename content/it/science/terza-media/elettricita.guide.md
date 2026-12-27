## La rana e la pila
Bologna, 1780. **Luigi Galvani** tocca con due metalli diversi la zampa di una rana morta, e quella scatta. «Elettricità animale!» A Pavia **Alessandro Volta** non è d’accordo: secondo lui conta il contatto tra i metalli e l’umido. Per dimostrarlo toglie la rana. Impila dischi di rame, zinco e panno bagnato di acqua salata: nel 1800 nasce la **pila**.

!pic it-volta | Ancora oggi la tensione si misura in *volt*.

La discussione fu utile a tutti e due: i nervi usano davvero segnali elettrici.

## Cariche ferme
Strofina un palloncino sul maglione: strappa elettroni alla lana e diventa **negativo**. Attacca il muro, tira i capelli. Uguali si respingono, opposti si attraggono. Il fulmine è la stessa cosa in grande.

## Cariche in cammino: l’acqua aiuta
| Elettricità | Unità | In un tubo d’acqua |
| tensione V | volt | dislivello |
| corrente I | ampere | quanta acqua passa |
| resistenza R | ohm | quanto è stretto il tubo |

**Prima legge di Ohm**: V = R × I. Copri con un dito la lettera che cerchi:

!draw 330 110 ; p Y 165,8 90,100 240,100 ; - 115,68 215,68 K 2 ; - 165,68 165,100 K 2 ; t 165 52 "V" 22 ; t 138 92 "R" 20 ; t 190 92 "I" 20 | V in alto; R e I affiancate si moltiplicano.

::: Quale resistenza?
? Un LED vuole 0,02 A e 2 V. La pila è da 9 V. Quale resistore mettere in serie?
Al resistore restano 9 − 2 = 7 V.
R = V : I = 7 : 0,02 = 350
= 350 Ω. Senza resistore il LED si brucia.
:::

## In fila o in parallelo
!cells noidx in_serie: stessa_corrente la_tensione_si_divide / in_parallelo: stessa_tensione la_corrente_si_divide | Le due regole da tenere a mente.

- Serie: Rtot = R₁ + R₂. Un ostacolo dopo l’altro.
- Parallelo: più strade, resistenza **minore**. Due da 6 Ω diventano 3 Ω.

In casa tutto è in parallelo: 230 V a ogni presa, e se si brucia una lampadina le altre restano accese.

## La bolletta
P = V × I. Con una presa da 230 V e 10 A: 2300 W.

::: Quanto costa?
? Uno scaldabagno da 1200 W sta acceso 2 ore al giorno per 30 giorni. Se un kWh costa 0,30 €, quanto si paga?
1200 W = 1,2 kW
Ore: 2 × 30 = 60
Energia: 1,2 × 60 = 72 kWh
72 × 0,30 = 21,6
= 21,60 €.
:::

Il contatore di molte case scatta sopra i 3 kW circa. Forno, lavatrice e phon insieme? Buio.

## Sicurezza
Il corpo conduce, soprattutto bagnato. Bastano poche decine di **milliampere** attraverso il cuore per rischiare la vita. Il **salvavita** confronta la corrente che entra e quella che esce: se ne manca un po’, stacca in un attimo. Mai apparecchi con le mani bagnate; se qualcuno prende la scossa, prima si stacca la corrente e poi si tocca.

## Idee da raddrizzare
- «La lampadina consuma corrente.» La corrente esce uguale a com’è entrata. Consuma **energia**.
- «Gli elettroni corrono alla velocità della luce.» Vanno a pochi millimetri al secondo; è il segnale che è quasi istantaneo.
- «La pila è un magazzino di elettroni.» È una pompa chimica: li fa girare.

## Limoni al lavoro
Infila in un limone un chiodo zincato e una moneta di rame, senza farli toccare. Con un tester misura la tensione: quasi 1 V. Tre limoni in serie accendono un LED rosso? Il limone non è la fonte: guarda che cosa succede allo zinco.
