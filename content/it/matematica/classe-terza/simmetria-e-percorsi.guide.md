## Ribaltare, non spostare
Quando completi una figura per simmetria, immagina di voltare pagina. Quello che era vicino all’asse resta vicino, quello che era lontano resta lontano.
!cells _ a* b* b! a! _ / c* d* _ _ d! c! noidx | L’asse passa in mezzo, dopo la terza colonna. Verde: la metà data. Arancione: la metà specchiata.
Copiare la metà uguale a destra è l’errore tipico: viene una figura doppia, non una figura simmetrica.
## Il metodo dei quadretti
1. Scegli un vertice.
2. Conta i quadretti fino all’asse.
3. Conta altrettanti quadretti dall’altra parte, sulla stessa riga.
4. Quando hai tutti i vertici, uniscili.
## Quanti assi?
| Figura | Assi |
| rettangolo | 2 |
| quadrato | 4 |
| triangolo con tre lati uguali | 3 |
| cerchio | infiniti |
| parallelogramma storto | nessuno |
Sorpresa: la diagonale del rettangolo non è un asse! Piega un foglio lungo la diagonale e vedrai che gli angoli non combaciano.
## Messaggi per un robot
!cases 7 5 house:B2 ball:F4 B2>B4>F4 | ↑ ↑ → → → →
Un programma lungo si accorcia con «ripeti»: ripeti 2 volte ↑, ripeti 4 volte →. I comandi scritti sono meno, i passi no.
::: Il robot sbadato
? Il robot parte da C2. Il programma è → → ↑ ↑ ← ma doveva arrivare in D3. Quale freccia è di troppo?
→ → arriva in E2, ↑ ↑ in E4, ← in D4.
Doveva essere in D3: una riga in meno.
= una delle due ↑
:::
Trovare e correggere l’errore in un programma si chiama **debug**. Lo fanno ogni giorno anche i programmatori.
## Il percorso di ritorno
Leggi il programma dalla fine e gira ogni freccia: → → ↑ diventa ↓ ← ←.
## Simmetrie in giro
Le facciate di molte chiese italiane sono simmetriche: rosone al centro, portali ai lati. Cerca una foto e trova il dettaglio che rompe la simmetria. Spesso c’è, per esempio un campanile da una parte sola.
## Per chi legge con il bambino
Se il bambino sbaglia le caselle, controllate che legga prima la lettera. Una partita a battaglia navale vale un’intera scheda.
## Prova: la carta traforata
Piega un foglio, fai tre buchi con la punta della matita, apri. Disegna l’asse e misura le distanze di ogni buco. Sono uguali?
