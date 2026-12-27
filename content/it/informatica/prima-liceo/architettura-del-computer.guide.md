## Una pizzeria che non dorme mai

Immagina una pizzeria al sabato sera. Il **pizzaiolo** sa fare poche cose, ma in fretta. Accanto ha un **bancone** con gli ingredienti che servono adesso. In fondo c’è la **dispensa**, enorme e lenta da raggiungere. Un cameriere corre avanti e indietro.

| In pizzeria | Nel computer | Che cosa fa |
| pizzaiolo | CPU | esegue le istruzioni |
| bancone | RAM | tiene ciò che serve ora |
| dispensa | SSD o hard disk | conserva tutto anche a locale chiuso |
| cameriere | bus | trasporta |

A fine serata il bancone viene pulito: anche la RAM si svuota quando manca la corrente. Per questo il tema non salvato va perso.

## La CPU vista da vicino

Dentro la CPU ci sono tre parti. L’**unità di controllo** legge l’istruzione e capisce che cosa chiede. L’**ALU** fa i conti e i confronti. I **registri** sono pochissime caselle velocissime: contengono solo i numeri del momento.

Un registro merita un nome: il **program counter**, PC. Contiene l’indirizzo della prossima istruzione, come il dito che tiene il segno su una ricetta.

## Un’istruzione, passo dopo passo

Ecco un piccolo programma in memoria. Ogni cella ha un indirizzo.

| Indirizzo | Contenuto |
| 0 | CARICA 5 |
| 1 | SOMMA 6 |
| 2 | SALVA 7 |
| 5 | 30 |
| 6 | 12 |

Nota: le celle 0–2 contengono istruzioni, le celle 5 e 6 numeri. È la stessa memoria: è l’idea di von Neumann.

1. Il PC vale 0. La CPU preleva CARICA 5 e il PC passa a 1.
2. Decodifica: «copia nell’accumulatore il contenuto della cella 5».
3. Esegue: l’accumulatore vale 30.
4. Preleva SOMMA 6: l’accumulatore vale 42.
5. Preleva SALVA 7: nella cella 7 compare 42.

L’errore tipico è pensare che SOMMA 6 aggiunga il numero 6. Aggiunge **ciò che sta nella cella 6**.

## Perché esistono tante memorie?

Se una memoria veloce costasse poco, ne basterebbe una sola. Invece più è veloce, più costa e meno spazio offre. Si costruisce allora una scala:

!steps registri ; cache ; RAM ; SSD ; hard disk | Da sinistra a destra: più spazio, meno velocità.

La **cache** sta dentro la CPU e conserva una copia dei dati usati da poco. Funziona perché i programmi tornano spesso sugli stessi dati: chi cucina una carbonara riprende le uova più volte.

## Il clock: conta, ma non da solo

Un clock di 3 GHz batte tre miliardi di colpi al secondo. Però due CPU con lo stesso clock possono avere prestazioni diverse: contano anche i **core**, la cache e quanto lavoro si fa a ogni colpo.

::: Quale collo di bottiglia?
? Un portatile ha una buona CPU, 4 GB di RAM e un hard disk. Con venti schede aperte diventa lentissimo. Che cosa conviene cambiare per primo?
La CPU quasi sempre aspetta.
La RAM è piena, quindi il sistema sposta dei dati sul disco e poi li riprende.
Il disco è molto più lento della RAM.
= Aumentare la RAM; poi sostituire l’hard disk con un SSD
:::

## Ingresso, uscita o tutti e due?

- Tastiera, microfono, scanner: **ingresso**, i dati entrano.
- Monitor, casse, stampante: **uscita**.
- Schermo tattile, chiavetta, scheda di rete: **tutti e due**.

Il trucco: chiediti da che parte viaggiano i dati, guardando dal punto di vista del computer.

## Leggere un volantino

«16 GB RAM, 512 GB SSD, 8 core, 3,2 GHz». Prova a tradurlo per una nonna che vuole solo videochiamare: quale numero le interessa davvero? Poi per un amico che monta video. Scrivi due consigli diversi, ognuno con un motivo. Se riesci a spiegarli senza sigle, hai capito l’architettura.
