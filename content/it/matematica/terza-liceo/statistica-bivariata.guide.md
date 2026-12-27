## Due colonne invece di una
Finora: quanto sono alti gli studenti? Adesso: chi è più alto ha anche le scarpe più grandi? La statistica **bivariata** cerca legami tra due caratteri sulle stesse persone.
| Caratteri | Strumento |
| due qualitativi | tabella a doppia entrata |
| due numerici | nuvola di punti, regressione |
## Tabella: tre domande con tre denominatori
| | Bus | Bici | Totale |
| Maschi | 12 | 18 | 30 |
| Femmine | 18 | 12 | 30 |
| Totale | 30 | 30 | 60 |
- Quanti maschi in bici **su tutti**? {18/60} = 30%. Congiunta.
- **Tra i maschi**, quanti in bici? {18/30} = 60%. Condizionata.
- **Tra chi va in bici**, quanti maschi? {18/30} = 60%. Un’altra condizionata!
La parola «tra» indica il denominatore.
Indipendenza: se il sesso non contasse, in ogni casella ci si aspetterebbe {totale riga · totale colonna//totale} = 15. Qui 12 e 18: c’è un legame.
## La nuvola
!fn 0 8 0 10 1 2 0.9*x+1.2 .,1,2 .,2,3.2 .,3,3.6 .,4,5.1 .,5,5.4 .,6,6.9 .,7,7.3 | La retta passa in mezzo ai punti, non per tutti.
**Prima** disegna, poi calcola. Quattro nuvole con forme completamente diverse possono avere la stessa retta e lo stesso r: lo mostrò lo statistico Anscombe nel 1973.
## Covarianza: il segno è l’idea
Sposta gli assi nel baricentro. Un punto in alto a destra o in basso a sinistra dà un prodotto di scarti positivo; negli altri due quadranti negativo. La somma dice chi vince. Positiva: crescono insieme.
Il valore però dipende dalle unità: in centimetri viene 100 volte quella in metri. Per questo si divide per σ_x · σ_y e si ottiene r, senza unità.
## Minimi quadrati
Tra tutte le rette, quella che rende minima la somma dei **quadrati** delle distanze verticali. Perché verticali? Perché si vuole prevedere y a partire da x. Scambiando i ruoli si trova un’altra retta.
::: Passo per passo
? x: 1, 2, 3, 4; y: 3, 5, 6, 10
Medie: 2,5 e 6
Prodotti degli scarti: 4,5 + 0,5 + 0 + 6 = 11
Quadrati degli scarti di x: 2,25 + 0,25 + 0,25 + 2,25 = 5
b = 11 : 5 = 2,2; a = 6 − 2,2 · 2,5 = 0,5
= y = 2,2x + 0,5
:::
Le due divisioni per n si semplificano: puoi saltarle.
## Leggere r e r²
r = 0,9 dà r² = 0,81: la retta «spiega» l’81% della variabilità di y. r = 0,5 sembra metà strada, ma r² è solo 0,25. E r vicino a 0 dice che non c’è legame **lineare**: una parabola perfetta può avere r = 0.
## Interpolare sì, estrapolare con prudenza
La crescita di un bambino tra 4 e 10 anni è quasi lineare. Prolunga la retta a 30 anni: più di 2 metri e mezzo. Fuori dall’intervallo dei dati la retta non sa niente.
## Causa?
Più pompieri intervengono, più danni ci sono. I pompieri fanno danni? No: c’è la grandezza dell’incendio. Prima di dire «causa», cerca la terza variabile, il verso, il caso. Solo un esperimento controllato può decidere.
## Prova: la vostra nuvola
Misurate in classe statura e lunghezza del piede (o apertura delle braccia). Disegnate la nuvola, calcolate retta e r. Poi prevedete la statura di chi ha lasciato un’impronta di 27 cm. Con quale fiducia?
