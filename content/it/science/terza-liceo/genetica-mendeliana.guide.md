## Il gatto a tre colori è femmina
Se incontri un gatto nero, arancione e bianco, puoi scommettere: è femmina. Non è una leggenda, è genetica. Il gene arancione/nero sta sul cromosoma X. Per avere **entrambi** i colori servono due X. Nelle cellule di una femmina una delle due X si spegne a caso, e nascono le macchie.

## Le tre leggi, con le cause
| Legge | Che cosa dice | Perché (meiosi) |
| dominanza | F1 tutta uguale | un allele basta per il fenotipo |
| segregazione | in F2 3 : 1 | gli omologhi si separano in anafase I |
| assortimento | due caratteri, 9 : 3 : 3 : 1 | le coppie si dispongono a caso in metafase I |

Mendel non sapeva nulla dei cromosomi: li collegarono Sutton e Boveri nel 1902.

## Calcolare senza quadrati enormi
Usa le **frazioni**: eventi indipendenti si moltiplicano, eventi alternativi si sommano.

::: Tre geni insieme
? Incrocio AaBbCc × AaBbCc. Che probabilità c’è di un figlio aabbcc? E A_B_cc?
Per ogni gene: recessivo 1/4, dominante 3/4.
aabbcc: 1/4 · 1/4 · 1/4 = 1/64
A_B_cc: 3/4 · 3/4 · 1/4 = 9/64
= 1/64 e 9/64. Il quadrato avrebbe avuto 64 caselle.
:::

Da dove viene 9 : 3 : 3 : 1? È (3 : 1) moltiplicato per (3 : 1): 3 · 3, 3 · 1, 1 · 3, 1 · 1.

## Il testcross
Un pisello a fiore viola può essere VV o Vv. Per scoprirlo si incrocia con **vv**. Se compare anche un solo figlio bianco, era Vv.

::: Quanti figli per essere sicuri?
? Dal testcross ho 5 figli, tutti viola. Posso concludere che il genitore è VV?
Se fosse Vv, ogni figlio sarebbe viola con probabilità 1/2.
Cinque di fila: (1/2)⁵ = 1/32
= Circa 3 %: molto probabile che sia VV, non certo.
:::

## Oltre Mendel
- **Dominanza incompleta**: bocca di leone rossa × bianca = rosa. In F2 1 : 2 : 1.
- **Codominanza**: gruppo AB, si vedono entrambi.
- **Alleli multipli**: Iᴬ, Iᴮ, i.
- **Poligenia**: altezza, colore della pelle; distribuzione a campana.
- **Pleiotropia**: un gene, molti effetti (anemia falciforme).
- **Epistasi**: un gene ne nasconde un altro (labrador giallo).

!cells Iᴬ i / IᴬIᴮ Iᴮi / Iᴬi ii noidx | Madre gruppo A (Iᴬi, prima riga), padre gruppo B (Iᴮi). I figli: AB, B, A, 0. Tutti e quattro i gruppi da due genitori soli!

## Legati alla X
!draw 330 190 ; r 70 14 30 30 W ; o 210 29 16 W ; o 210 29 5 K ; - 100,29 194,29 K 2 ; - 147,29 147,75 K 2 ; - 55,75 265,75 K 2 ; - 55,75 55,95 K 2 ; - 125,75 125,95 K 2 ; - 195,75 195,95 K 2 ; - 265,75 265,95 K 2 ; r 40 95 30 30 K ; r 110 95 30 30 W ; o 195 111 16 W ; o 195 111 5 K ; o 265 111 16 W ; t 55 146 "malato" 12 ; t 125 146 "sano" 12 ; t 195 146 "portatrice" 12 ; t 265 146 "sana" 12 ; t 165 176 "quadrato = maschio, cerchio = femmina" 12 | Emofilia: padre sano, madre portatrice. Ogni figlio maschio ha 1/2 di probabilità di essere malato.

La regina Vittoria era portatrice: l’emofilia arrivò così alle famiglie reali di Spagna, Prussia e Russia.

::: Leggere un albero
? Due genitori sani hanno una figlia malata. Il carattere può essere dominante? Può essere recessivo legato alla X?
Se fosse dominante, almeno un genitore sarebbe malato: escluso.
Se fosse recessivo su X, la figlia avrebbe due X malate, una dal padre, che sarebbe malato: escluso.
= È **autosomico recessivo**, e i genitori sono entrambi portatori.
:::

## Geni vicini
Se due geni sono sullo **stesso** cromosoma, viaggiano insieme, salvo crossing-over. La percentuale di ricombinanti misura la distanza: 1 % = 1 centimorgan. Così **Morgan**, con i moscerini, disegnò le prime mappe genetiche.

## Errori frequenti
- «Dominante» non significa migliore né più comune.
- Applicare 9 : 3 : 3 : 1 a geni **associati**.
- Scrivere un figlio maschio daltonico «perché lo era il padre»: il padre gli dà la **Y**.

## Laboratorio di dati
In F2 si osservano 315 lisci gialli, 101 rugosi gialli, 108 lisci verdi, 32 rugosi verdi (dati veri di Mendel, 556 semi). Calcola i valori attesi e gli scarti. Ti sembrano compatibili? Cerca che cos’è il test χ².
