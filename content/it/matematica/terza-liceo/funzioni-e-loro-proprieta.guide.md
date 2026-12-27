## Leggere una funzione come una mappa
Prima di calcolare, fatti cinque domande: dove esiste? È simmetrica? Dove incontra gli assi? Dove è positiva? Dove cresce? In quinta diventeranno lo studio di funzione. Qui impari l’ordine.
## Dominio: un sistema di divieti
Ogni operazione pericolosa aggiunge una condizione, e le condizioni valgono **tutte insieme**.
| Nella formula c’è | Condizione |
| un denominatore D | D ≠ 0 |
| √ di indice pari di A | A ≥ 0 |
| √ di indice dispari | nessuna |
| √ al denominatore | A > 0 (stretto) |
f(x) = {√(9 − x²)//x − 1}: −3 ≤ x ≤ 3 e x ≠ 1.
Attenzione: √({x − 1//x − 2}) e {√(x − 1)//√(x − 2)} **non** hanno lo stesso dominio. La prima accetta anche x ≤ 1, dove numeratore e denominatore sono entrambi negativi o nulli.
## Pari, dispari, nessuna delle due
Sostituisci −x e semplifica. x⁴ − 3x² non cambia: pari. x³ + x cambia segno: dispari. x² + x diventa x² − x: né l’una né l’altra. La maggior parte delle funzioni non ha simmetrie.
Utilità pratica: per una funzione pari studi metà grafico e lo rispecchi.
## Funzione inversa: tornare a casa
Per tornare indietro la strada deve essere unica: serve una funzione **iniettiva**. y = x² non lo è, ma se la restringi a x ≥ 0 sì, e l’inversa è √x.
!fn -1 5 -1 5 1 1 x^2@0:2.3 sqrt(x) x | Verde x², arancio √x: simmetriche rispetto alla bisettrice (blu).
La simmetria nasce dallo scambio (a; b) → (b; a). Dominio e insieme immagine si scambiano. E ricorda: f⁻¹ non è {1/f}.
::: Trovare l’inversa
? f(x) = {2x + 1//x − 3}
y(x − 3) = 2x + 1
yx − 2x = 3y + 1
x = {3y + 1//y − 2}
= f⁻¹(x) = {3x + 1//x − 2}
:::
## Muovere i grafici
Fuori dalla parentesi si agisce sulla y, come ci si aspetta. Dentro si agisce sulla x, **al contrario**.
| Formula | Effetto |
| f(x) + 2 | su di 2 |
| f(x − 2) | a destra di 2 |
| −f(x) | ribaltata sopra-sotto |
| f(−x) | ribaltata destra-sinistra |
| valore assoluto di f(x) | la parte sotto l’asse si rialza |
| f(2x) | compressa verso l’asse y |
Perché al contrario? f(x − 2) in x = 5 vale quanto f in 3: ogni valore arriva due passi più tardi.
## Composizione: l’ordine conta
(g ∘ f)(x) = g(f(x)): agisce prima quella scritta **vicino alla x**. Sconto del 20% e poi buono di 10 €: 0,8x − 10. Prima il buono e poi lo sconto: 0,8(x − 10) = 0,8x − 8. Due euro di differenza!
Il dominio della composta: x nel dominio di f **e** f(x) nel dominio di g.
## Crescente vuol dire che conserva l’ordine
Se a < b implica f(a) < f(b), f è crescente. Allora è iniettiva, quindi invertibile. È il motivo per cui si può applicare una funzione crescente ai due membri di una disequazione senza cambiare il verso.
## Prova: decifra il messaggio
Codifica ogni lettera (A = 1, B = 2…) con f(x) = 3x + 2. Che cosa serve al destinatario per leggere? Perché f(x) = x² − 6x sarebbe un pessimo codice?
