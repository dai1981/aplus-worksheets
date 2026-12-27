## Contare senza elencare
Quante targhe si possono fare con due lettere, tre cifre, due lettere? Non le scriverai tutte. Il calcolo combinatorio è l’arte di contare **scelte**, non oggetti.
Con 22 lettere utilizzabili: 22² · 10³ · 22² = 234 256 000.
## Tre domande, in quest’ordine
!tree conta_l’ordine?(sì(si_ripete?(sì:_n^k,no:_disposizioni)),no(combinazioni)) | Due domande bastano per scegliere il modello.
La terza: uso **tutti** gli oggetti? Allora sono permutazioni.
Test per l’ordine: scambia due elementi. È un caso diverso? Podio Anna-Bea-Caio e Bea-Anna-Caio: diverso. Terna per un’interrogazione: uguale.
## Dal podio al gruppo
Podio di 3 su 8: 8 · 7 · 6 = 336. Ogni gruppo di 3 persone compare in 3! = 6 podi diversi. Quindi i gruppi sono 336 : 6 = 56. Le combinazioni sono disposizioni **divise** per i riordini. Vale per tutte le ripetizioni: conta come se fossero distinti, poi dividi.
Gli anagrammi di MAMMA: {5!//3! · 2!} = 10.
| Problema | Modello | Conto |
| PIN di 4 cifre | n^k | 10⁴ |
| capitano e vice tra 11 | D | 11 · 10 |
| strette di mano tra 12 | C | {12 · 11//2} |
| ordine di 6 libri | P | 6! |
## Spezzare il problema
«E» moltiplica, «oppure» somma (se i casi non si sovrappongono).
::: Una commissione
? Da 6 ragazze e 5 ragazzi si sceglie un gruppo di 4 con esattamente 2 ragazze.
Ragazze: C(6, 2) = 15
Ragazzi: C(5, 2) = 10
15 · 10
= 150
:::
«Almeno una ragazza»? Tutti meno nessuna: C(11, 4) − C(5, 4) = 330 − 5 = 325. Il contrario è quasi sempre più breve.
## I coefficienti binomiali
C(n, k) = C(n, n − k): scegliere chi va è scegliere chi resta. C(n, k) = C(n − 1, k − 1) + C(n − 1, k): Tizio c’è, oppure no. È la regola del triangolo di Tartaglia. E la somma di una riga è 2ⁿ: tutti i sottoinsiemi.
In (a + b)ⁿ il termine aⁿ⁻ᵏbᵏ compare C(n, k) volte, perché devi scegliere da quali k parentesi prendere b.
## Posti vincolati
Sei amici in fila, Ada e Bo vicini: legali. 5 blocchi: 5! = 120, e dentro il blocco 2 ordini: 240. Non vicini: 720 − 240 = 480. Intorno a un tavolo rotondo la rotazione non conta: (n − 1)!.
## La lotteria
Sestina su 90 numeri: C(90, 6) = 622 614 630. Se giochi una combinazione tre volte a settimana, il tempo medio per vincere è circa 4 milioni di anni. 1-2-3-4-5-6 ha la stessa probabilità di qualunque altra: solo ci sembra strana.
## Il principio dei cassetti
Se metti 13 persone in 12 mesi, due sono nate nello stesso mese. Banale? In una città di 200 000 abitanti almeno due persone hanno lo stesso numero di capelli in testa, perché i capelli sono molti meno di 200 000. Dimostrato, senza contarne uno.
## Prova: percorsi in città
Da casa a scuola: 5 isolati a est e 3 a nord, senza mai tornare indietro. Quanti percorsi? E quanti passano dal bar, che sta a 2 est e 1 nord? Traduci ogni percorso in una parola di E e N.
